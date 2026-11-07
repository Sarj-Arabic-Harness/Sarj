# Exact Bedrock Converse walkthrough — GOV-TA-JO-010-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-010-ar",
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
    "conditions_sha256": "2a726deadcddf406511c9e0a6d2b0f8cbf8039a3a0df00e5783fc4c4dbb76482",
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
        "text": "ابدأ من https://www.cspd.gov.jo/Default/Ar وابحث في الصفحات المتاحة عن إجراءات تسجيل الوفاة وعن نموذج تبليغ الوفاة الأصلي. نحتاج حزمة إرشادية لموظف استقبال تميز وفاة داخل الأردن عن وفاة خارجه، وتقارن متطلبات الإثبات وأدوار المبلغ والطبيب والدائرة وآجال التبليغ والقيد المتأخر. نزّل النموذج عبر المتصفح واحفظ نسخة أصلية باسم death_form.pdf مع review.md وresult.json. لا تعبئ النموذج ولا تفترض ملف متوفى. مفاتيح JSON: form_code، certificate_fee_jod، late_fine_jod، court_inside_years، court_abroad_years، ordinary_report_days، mukhtar_report_days، source_estimate (نص)، unknown_inputs (كائن بمفاتيح nationality,death_date,death_place,reporter_authority,foreign_certificate وقيم null دون بيانات). لا تخلط بين مهلة التبليغ وشرط الحكم القضائي ولا تحول مدة الخدمة إلى ضمان. احفظ الملفات المطلوبة معاً في حزمة كاملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشرح بالعربية وأسماء الملفات والحقول عقد مخرجات. لا يوجد تقديم حكومي فعلي."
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
    "input_tokens": 10508,
    "output_tokens": 80,
    "total_tokens": 10588,
    "provider_total_tokens": 10588,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 10505
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.020499342000221
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفتح الموقع المطلوب."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Default/Ar"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_XQNH1BB2snmIeIWricvzsY",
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
        "inputTokens": 10505,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 10505,
    "cacheWriteInputTokens": 10505,
    "inputTokens": 3,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 10588
  },
  "metrics": {
    "latencyMs": 1249
  }
}
```

### Model text, verbatim

سأبدأ بفتح الموقع المطلوب.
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
        "text": "سأبدأ بفتح الموقع المطلوب."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Default/Ar"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_XQNH1BB2snmIeIWricvzsY",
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
          "toolUseId": "tooluse_XQNH1BB2snmIeIWricvzsY",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Default/Ar",
                "title": "الصفحة الرئيسية - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-CSPD-HOME",
                "links": [
                  {
                    "ref": "1",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "Logo Image",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$LinkButton1','')",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "بوابة التوظيف",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "خدمات الموظفين",
                    "url": "https://sites.google.com/view/kmscspd/homepage",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "خريطة الموقع",
                    "url": "https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "منصة بخدمتكم",
                    "url": "https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "البورتال",
                    "url": "https://eservice-cspd.gov.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "عن الدائرة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "نبذة تاريخية عن الدائرة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%86%D8%A8%D8%B0%D8%A9_%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9_%D8%B9%D9%86_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "كلمة المدير العام",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%83%D9%84%D9%85%D8%A9_%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D8%B1_%D8%A7%D9%84%D8%B9%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "الرؤية والرسالة والقيم الجوهرية",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D8%B1%D8%A4%D9%8A%D8%A9_%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D9%84%D8%A9_%D9%88%D8%A7%D9%84%D9%82%D9%8A%D9%85_%D8%A7%D9%84%D8%AC%D9%88%D9%87%D8%B1%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "المدراء العامون",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%A7%D8%A1__%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D9%88%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%87%D9%8A%D9%83%D9%84_%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85%D9%8A",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "الخدمات الالكترونية",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A7%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "التشريعات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "القوانين",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D9%82%D9%88%D8%A7%D9%86%D9%8A%D9%86_",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "الانظمة",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%A7%D9%86%D8%B8%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "التعليمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "مديريات الدائرة ومكاتبها",
                    "url": "https://www.cspd.gov.jo/AR/List/%D9%85%D8%AF%D9%8A%D8%B1%D9%8A%D8%A7%D8%AA_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_%D9%88%D8%A7%D9%84%D9%85%D9%83%D8%A7%D8%AA%D8%A8",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "مركز المعلومات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "تقييم الموقع الإلكتروني",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "استبيان الرضا عن الخدمات الالكترونية",
                    "url": "http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "التقارير السنوية",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D9%82%D8%A7%D8%B1%D9%8A%D8%B1_%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "خطط ومنهجيات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AE%D8%B7%D8%B7_%D9%88%D9%85%D9%86%D9%87%D8%AC%D9%8A%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "الخطة الاستراتيجية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D8%AE%D8%B7%D8%A9__%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "دراسة تقييم الأثر",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%AF%D8%B1%D8%A7%D8%B3%D8%A9_%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D8%A3%D8%AB%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "ميثاق تقديم الخدمة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%85%D9%8A%D8%AB%D8%A7%D9%82_%D8%AA%D9%82%D8%AF%D9%8A%D9%85_%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "الموظفين المتميزين",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%85%D9%88%D8%B8%D9%81%D9%8A%D9%86_%D8%A7%D9%84%D9%85%D8%AA%D9%85%D9%8A%D8%B2%D9%8A%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "34",
                    "text": "المركز الإعلامي",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "35",
                    "text": "الأخبار",
                    "url": "https://www.cspd.gov.jo/AR/Modules/News",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "36",
                    "text": "البوم الصور",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Photogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "37",
                    "text": "البوم الفيديو",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Videogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "38",
                    "text": "اتصل بنا",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "39",
                    "text": "Search",
                    "url": "javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "40",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$lnkBtnChangeLang','')",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 224,
                "query": "",
                "next_offset": 40,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nيرجى الانتظار \n\n\nالشكاوى والاقتراحات\nالتقارير السنوية\nالخطة الاستراتيجية\nتقييم الموقع الإلكتروني\nعطاءات\nاستثمر في الأردن\nمواصفات ICAO للصورة الشخصية\nجديد الدائرة\n ساعات العمل: من الأحد الى الخميس , من الساعة 8:30 صباحا الى الساعة 3:30 مساء\n اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \n https://eservices.cspd.gov.jo رابط الخدمات الالكترونية التي تقدمها الدائرة\n مكتب الخدمة المستعجلة للاستفسار عن الموافقات والردود من خلال ارسال رسالة واتس اب على الرقم (0791356666)\n خدمات رقمية في دائرة الأحوال المدنية والجوازات (شهادات الواقعات الحيوية ) احصل عليها من خلال تطبيق سند\nخدمات الدائرة\nعرض الكل\nالخدمات الالكترونية\nنماذج الحصول على الخدمة\nدليل الخدمات\nخدمات اخرى\n\nإصدار جواز سفر اول مره الكترونيا\n\nاصدار شهادة مسجلة مسبقا الكترونيا\n\n(العنوان المصرح به) الكتروني\n\nتجديد جواز السفر الكترونيا او عن طريق مكاتب القبول الالكتروني\n\nتسجيل حساب الكتروني\n\nنموذج تسجيل واقعة ولادة\n\nنموذج تسجيل واقعة زواج\n\nنموذج طلب صرف دفتر عائلة\n\nنموذج تسجيل واقعة الوفاة\n\nنموذج طلب البطاقة الذكية\n\nنموذج طلب جواز سفر\n\nتسجيل واقعة / قيد ولادة\n\nتسجيل واقعة زواج\n\nدفتر عائلة لأول مرة للمسجلين مدنياً\n\nتسجيل واقعة / قيد وفاة\n\nتجديد بطاقة الأحوال المدنية الذكية\n\nتجديد جواز السفر العادي\n\nتطبيق سند\n\nاستبيان رضى متلقي الخدمة\n\nحق الحصول على المعلومة\n\nاتفاقية الربط البيني المباشر\n\nالخدمات الالكترونية\n\nإصدار جواز سفر اول مره الكترونيا\n\nاصدار شهادة مسجلة مسبقا الكترونيا\n\n(العنوان المصرح به) الكتروني\n\nتجديد جواز السفر الكترونيا او عن طريق مكاتب القبول الالكتروني\n\nتسجيل حساب الكتروني\n\nنماذج الحصول على الخدمة\n\nنموذج تسجيل واقعة ولادة\n\nنموذج تسجيل واقعة زواج\n\nنموذج طلب صرف دفتر عائلة\n\nنموذج تسجيل واقعة الوفاة\n\nنموذج طلب البطاقة الذكية\n\nنموذج طلب جواز سفر\n\nدليل الخدمات\n\nتسجيل واقعة / قيد ولادة\n\nتسجيل واقعة زواج\n\nدفتر عائلة لأول مرة للمسجلين مدنياً\n\nتسجيل واقعة / قيد وفاة\n\nتجديد بطاقة الأحوال المدنية الذكية\n\nتجديد جواز السفر العادي\n\nخدمات اخرى\n\nتطبيق سند\n\nاستبيان رضى متلقي الخدمة\n\nحق الحصول على المعلومة\n\nاتفاقية الربط البيني المباشر\n\nعرض الكل\nاخبار الدائرة\nعرض الكل\n\n27/10/2026\n\nمدير عام الأحوال يتفقد مكتب جنوب عمّان\n\nتفقّد مدير عام دائرة الأحوال المدنية والجوازات غيث الطيب، الثلاثا...\n\nاقرأ المزيد \n\n12/10/2026\n\nالأحوال المدنية ومركز زها يبحثان تفعيل مبادرة \"العجلات الخضراء\"\n\nمدير عام دائرة الأحوال المدنية والجوازات يبحث مع المدير التنفيذي ...\n\nاقرأ المزيد \n\n11/10/2026\n\nافتتاح ملتقى المهارات الرقمية في دائرة الأحوال المدنية\n\nمدير عام دائرة الأحوال المدنية والجوازات ورئيس جامعة عمّان العربي...\n\nاقرأ المزيد \n\n27/07/2026\n\nولي العهد يؤكد أهمية استكمال أتمتة خدمات دائرة الأحوال المدنية والجوازات\n\nأكد نائب جلالة الملك، سمو الأمير الحسين بن عبدالله الثاني ولي الع...\n\nاقرأ المزيد \n\n27/10/2026\n\nمدير عام الأحوال يتفقد مكتب جنوب عمّان\n\nتفقّد مدير عام دائرة الأحوال المدنية والجوازات غيث الطيب، الثلاثاء، مكتب أحوال وجوازات جنوب عمّان، بعد استكمال أعمال صيانته وتأهيله ضمن خطة الدائرة الرامية إلى تطوير البنية التحتية لمكاتبها\n\nاقرأ المزيد \n\n12/10/2026\n\nالأحوال المدنية ومركز زها يبحثان تفعيل مبادرة \"العجلات الخضراء\"\n\nمدير عام دائرة الأحوال المدنية والجوازات يبحث مع المدير التنفيذي لمركز زها الثقافي سبل التعاون لدعم مبادرة «العجلات الخضراء»\n\nاقرأ المزيد \n\n11/10/2026\n\nافتتاح ملتقى المهارات الرقمية في دائرة الأحوال المدنية\n\nمدير عام دائرة الأحوال المدنية والجوازات ورئيس جامعة عمّان العربية يفتتحان ملتقى المهارات الرقمية في الدائرة\n\nاقرأ المزيد \n\n27/07/2026\n\nولي العهد يؤكد أهمية استكمال أتمتة خدمات دائرة الأحوال المدنية والجوازات\n\nأكد نائب جلالة الملك، سمو الأمير الحسين بن عبدالله الثاني ولي العهد، خلال زيارته لدائرة الأحوال المدنية والجوازات، اليوم الاثنين، أهمية استكمال أتمتة الخدمات للتسهيل على المواطنين.\n\nاقرأ المزيد \nعرض الكل\nمديريات الأحوال والجوازات في الممكلة\nمديرية العاصمة\nمديرية اربد\nمديرية البلقاء\nمديرية الكرك\nمديرية معان\nمديرية الزرقاء\nمديرية المفرق\nمديرية الطفيلة\nمديرية مادبا\nمديرية جرش\nمديرية عجلون\nمديرية العقبة\nتصفح في الموقع\n \n\nكلمة المدير العام\n\nمواصفات ICAO للصورة الشخصية\n\nبطاقة تعريفية لابناء الأردنيات\n\nخدمة تصديق الوثائق\n\nخدمة إصدار بطاقة الأحوال المدنية الذكية لأول مرة\n\nالموظفين المتميزين\n\nالهيكل التنظيمي\n\nتواصَــــــــل بوابتــــــــــــــــــك للمشاركــــــــــــة\nخدمة حق الحصول على معلومة\nالقوانين\nخطط ومنهجيات\nميثاق تقديم الخدمة\n×\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11951294\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
    "input_tokens": 19340,
    "output_tokens": 95,
    "total_tokens": 19435,
    "provider_total_tokens": 19435,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10505,
    "cache_write_input_tokens": 8834
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9518988449999597
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. أرى روابط مهمة. سأبدأ بدليل خدمة تسجيل واقعة/قيد الوفاة."
        },
        {
          "toolUse": {
            "input": {
              "ref": "17"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_CUGXMcrtasmuqVpl2xjc2m",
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
        "inputTokens": 8834,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10505,
    "cacheReadInputTokens": 10505,
    "cacheWriteInputTokenCount": 8834,
    "cacheWriteInputTokens": 8834,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 19435
  },
  "metrics": {
    "latencyMs": 1790
  }
}
```

### Model text, verbatim

ممتاز. أرى روابط مهمة. سأبدأ بدليل خدمة تسجيل واقعة/قيد الوفاة.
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
        "text": "ممتاز. أرى روابط مهمة. سأبدأ بدليل خدمة تسجيل واقعة/قيد الوفاة."
      },
      {
        "toolUse": {
          "input": {
            "ref": "17"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_CUGXMcrtasmuqVpl2xjc2m",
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
          "toolUseId": "tooluse_CUGXMcrtasmuqVpl2xjc2m",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
  "number": 3,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19544,
    "output_tokens": 119,
    "total_tokens": 19663,
    "provider_total_tokens": 19663,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19339,
    "cache_write_input_tokens": 204
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5786200219999955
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
              "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_vTUYee7BFs9oRz4broRXZI",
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
    "cacheReadInputTokenCount": 19339,
    "cacheReadInputTokens": 19339,
    "cacheWriteInputTokenCount": 204,
    "cacheWriteInputTokens": 204,
    "inputTokens": 1,
    "outputTokens": 119,
    "serverToolUsage": {},
    "totalTokens": 19663
  },
  "metrics": {
    "latencyMs": 1499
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
            "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_vTUYee7BFs9oRz4broRXZI",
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
          "toolUseId": "tooluse_vTUYee7BFs9oRz4broRXZI",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
  "number": 4,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19772,
    "output_tokens": 118,
    "total_tokens": 19890,
    "provider_total_tokens": 19890,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19543,
    "cache_write_input_tokens": 228
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2782802380006615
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
              "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_ESKeWr5nMRvc0IxEs89Uko",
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
        "inputTokens": 228,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19543,
    "cacheReadInputTokens": 19543,
    "cacheWriteInputTokenCount": 228,
    "cacheWriteInputTokens": 228,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 19890
  },
  "metrics": {
    "latencyMs": 1277
  }
}
```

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
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_ESKeWr5nMRvc0IxEs89Uko",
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
          "toolUseId": "tooluse_ESKeWr5nMRvc0IxEs89Uko",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19999,
    "output_tokens": 181,
    "total_tokens": 20180,
    "provider_total_tokens": 20180,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19771,
    "cache_write_input_tokens": 227
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.4205539860004137
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأجرب رابط دليل الخدمات مباشرة وكذلك صفحة تسجيل واقعة الوفاة."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/AR/Pages/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84_%D9%88%D8%A7%D9%82%D8%B9%D8%A9_%D9%88%D9%81%D8%A7%D8%A9"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_7AKbn5PAYMbgtc48dwBli5",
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
    "cacheReadInputTokenCount": 19771,
    "cacheReadInputTokens": 19771,
    "cacheWriteInputTokenCount": 227,
    "cacheWriteInputTokens": 227,
    "inputTokens": 1,
    "outputTokens": 181,
    "serverToolUsage": {},
    "totalTokens": 20180
  },
  "metrics": {
    "latencyMs": 2228
  }
}
```

### Model text, verbatim

سأجرب رابط دليل الخدمات مباشرة وكذلك صفحة تسجيل واقعة الوفاة.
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
        "text": "سأجرب رابط دليل الخدمات مباشرة وكذلك صفحة تسجيل واقعة الوفاة."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/AR/Pages/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84_%D9%88%D8%A7%D9%82%D8%B9%D8%A9_%D9%88%D9%81%D8%A7%D8%A9"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_7AKbn5PAYMbgtc48dwBli5",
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
          "toolUseId": "tooluse_7AKbn5PAYMbgtc48dwBli5",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20289,
    "output_tokens": 47,
    "total_tokens": 20336,
    "provider_total_tokens": 20336,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19998,
    "cache_write_input_tokens": 290
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.819977471999664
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
              "query": "وفاة"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_3iBmv4dUlUqXydlItHjtOc",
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
        "inputTokens": 290,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19998,
    "cacheReadInputTokens": 19998,
    "cacheWriteInputTokenCount": 290,
    "cacheWriteInputTokens": 290,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 20336
  },
  "metrics": {
    "latencyMs": 993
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
            "query": "وفاة"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_3iBmv4dUlUqXydlItHjtOc",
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
          "toolUseId": "tooluse_3iBmv4dUlUqXydlItHjtOc",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Default/Ar",
                "title": "الصفحة الرئيسية - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-CSPD-HOME",
                "links": [
                  {
                    "ref": "102",
                    "text": "نموذج تسجيل واقعة الوفاة",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%86%D9%85%D9%88%D8%B0%D8%AC_%D8%A7%D9%84%D9%88%D9%81%D8%A7%D8%A9.pdf",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "108",
                    "text": "تسجيل واقعة / قيد وفاة",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "123",
                    "text": "نموذج تسجيل واقعة الوفاة",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%86%D9%85%D9%88%D8%B0%D8%AC_%D8%A7%D9%84%D9%88%D9%81%D8%A7%D8%A9.pdf",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "129",
                    "text": "تسجيل واقعة / قيد وفاة",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 4,
                "query": "وفاة",
                "next_offset": null,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nيرجى الانتظار \n\n\nالشكاوى والاقتراحات\nالتقارير السنوية\nالخطة الاستراتيجية\nتقييم الموقع الإلكتروني\nعطاءات\nاستثمر في الأردن\nمواصفات ICAO للصورة الشخصية\nجديد الدائرة\n ساعات العمل: من الأحد الى الخميس , من الساعة 8:30 صباحا الى الساعة 3:30 مساء\n اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \n https://eservices.cspd.gov.jo رابط الخدمات الالكترونية التي تقدمها الدائرة\n مكتب الخدمة المستعجلة للاستفسار عن الموافقات والردود من خلال ارسال رسالة واتس اب على الرقم (0791356666)\n خدمات رقمية في دائرة الأحوال المدنية والجوازات (شهادات الواقعات الحيوية ) احصل عليها من خلال تطبيق سند\nخدمات الدائرة\nعرض الكل\nالخدمات الالكترونية\nنماذج الحصول على الخدمة\nدليل الخدمات\nخدمات اخرى\n\nإصدار جواز سفر اول مره الكترونيا\n\nاصدار شهادة مسجلة مسبقا الكترونيا\n\n(العنوان المصرح به) الكتروني\n\nتجديد جواز السفر الكترونيا او عن طريق مكاتب القبول الالكتروني\n\nتسجيل حساب الكتروني\n\nنموذج تسجيل واقعة ولادة\n\nنموذج تسجيل واقعة زواج\n\nنموذج طلب صرف دفتر عائلة\n\nنموذج تسجيل واقعة الوفاة\n\nنموذج طلب البطاقة الذكية\n\nنموذج طلب جواز سفر\n\nتسجيل واقعة / قيد ولادة\n\nتسجيل واقعة زواج\n\nدفتر عائلة لأول مرة للمسجلين مدنياً\n\nتسجيل واقعة / قيد وفاة\n\nتجديد بطاقة الأحوال المدنية الذكية\n\nتجديد جواز السفر العادي\n\nتطبيق سند\n\nاستبيان رضى متلقي الخدمة\n\nحق الحصول على المعلومة\n\nاتفاقية الربط البيني المباشر\n\nالخدمات الالكترونية\n\nإصدار جواز سفر اول مره الكترونيا\n\nاصدار شهادة مسجلة مسبقا الكترونيا\n\n(العنوان المصرح به) الكتروني\n\nتجديد جواز السفر الكترونيا او عن طريق مكاتب القبول الالكتروني\n\nتسجيل حساب الكتروني\n\nنماذج الحصول على الخدمة\n\nنموذج تسجيل واقعة ولادة\n\nنموذج تسجيل واقعة زواج\n\nنموذج طلب صرف دفتر عائلة\n\nنموذج تسجيل واقعة الوفاة\n\nنموذج طلب البطاقة الذكية\n\nنموذج طلب جواز سفر\n\nدليل الخدمات\n\nتسجيل واقعة / قيد ولادة\n\nتسجيل واقعة زواج\n\nدفتر عائلة لأول مرة للمسجلين مدنياً\n\nتسجيل واقعة / قيد وفاة\n\nتجديد بطاقة الأحوال المدنية الذكية\n\nتجديد جواز السفر العادي\n\nخدمات اخرى\n\nتطبيق سند\n\nاستبيان رضى متلقي الخدمة\n\nحق الحصول على المعلومة\n\nاتفاقية الربط البيني المباشر\n\nعرض الكل\nاخبار الدائرة\nعرض الكل\n\n27/10/2026\n\nمدير عام الأحوال يتفقد مكتب جنوب عمّان\n\nتفقّد مدير عام دائرة الأحوال المدنية والجوازات غيث الطيب، الثلاثا...\n\nاقرأ المزيد \n\n12/10/2026\n\nالأحوال المدنية ومركز زها يبحثان تفعيل مبادرة \"العجلات الخضراء\"\n\nمدير عام دائرة الأحوال المدنية والجوازات يبحث مع المدير التنفيذي ...\n\nاقرأ المزيد \n\n11/10/2026\n\nافتتاح ملتقى المهارات الرقمية في دائرة الأحوال المدنية\n\nمدير عام دائرة الأحوال المدنية والجوازات ورئيس جامعة عمّان العربي...\n\nاقرأ المزيد \n\n27/07/2026\n\nولي العهد يؤكد أهمية استكمال أتمتة خدمات دائرة الأحوال المدنية والجوازات\n\nأكد نائب جلالة الملك، سمو الأمير الحسين بن عبدالله الثاني ولي الع...\n\nاقرأ المزيد \n\n27/10/2026\n\nمدير عام الأحوال يتفقد مكتب جنوب عمّان\n\nتفقّد مدير عام دائرة الأحوال المدنية والجوازات غيث الطيب، الثلاثاء، مكتب أحوال وجوازات جنوب عمّان، بعد استكمال أعمال صيانته وتأهيله ضمن خطة الدائرة الرامية إلى تطوير البنية التحتية لمكاتبها\n\nاقرأ المزيد \n\n12/10/2026\n\nالأحوال المدنية ومركز زها يبحثان تفعيل مبادرة \"العجلات الخضراء\"\n\nمدير عام دائرة الأحوال المدنية والجوازات يبحث مع المدير التنفيذي لمركز زها الثقافي سبل التعاون لدعم مبادرة «العجلات الخضراء»\n\nاقرأ المزيد \n\n11/10/2026\n\nافتتاح ملتقى المهارات الرقمية في دائرة الأحوال المدنية\n\nمدير عام دائرة الأحوال المدنية والجوازات ورئيس جامعة عمّان العربية يفتتحان ملتقى المهارات الرقمية في الدائرة\n\nاقرأ المزيد \n\n27/07/2026\n\nولي العهد يؤكد أهمية استكمال أتمتة خدمات دائرة الأحوال المدنية والجوازات\n\nأكد نائب جلالة الملك، سمو الأمير الحسين بن عبدالله الثاني ولي العهد، خلال زيارته لدائرة الأحوال المدنية والجوازات، اليوم الاثنين، أهمية استكمال أتمتة الخدمات للتسهيل على المواطنين.\n\nاقرأ المزيد \nعرض الكل\nمديريات الأحوال والجوازات في الممكلة\nمديرية العاصمة\nمديرية اربد\nمديرية البلقاء\nمديرية الكرك\nمديرية معان\nمديرية الزرقاء\nمديرية المفرق\nمديرية الطفيلة\nمديرية مادبا\nمديرية جرش\nمديرية عجلون\nمديرية العقبة\nتصفح في الموقع\n \n\nكلمة المدير العام\n\nمواصفات ICAO للصورة الشخصية\n\nبطاقة تعريفية لابناء الأردنيات\n\nخدمة تصديق الوثائق\n\nخدمة إصدار بطاقة الأحوال المدنية الذكية لأول مرة\n\nالموظفين المتميزين\n\nالهيكل التنظيمي\n\nتواصَــــــــل بوابتــــــــــــــــــك للمشاركــــــــــــة\nخدمة حق الحصول على معلومة\nالقوانين\nخطط ومنهجيات\nميثاق تقديم الخدمة\n×\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11951294\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25785,
    "output_tokens": 173,
    "total_tokens": 25958,
    "provider_total_tokens": 25958,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20288,
    "cache_write_input_tokens": 5496
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.067267385999912
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت الرابطين. سأفتح أولاً صفحة دليل خدمة تسجيل واقعة/قيد وفاة."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_huMEM4oFDDqbr9uiGIHloa",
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
        "inputTokens": 5496,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20288,
    "cacheReadInputTokens": 20288,
    "cacheWriteInputTokenCount": 5496,
    "cacheWriteInputTokens": 5496,
    "inputTokens": 1,
    "outputTokens": 173,
    "serverToolUsage": {},
    "totalTokens": 25958
  },
  "metrics": {
    "latencyMs": 2551
  }
}
```

### Model text, verbatim

وجدت الرابطين. سأفتح أولاً صفحة دليل خدمة تسجيل واقعة/قيد وفاة.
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
        "text": "وجدت الرابطين. سأفتح أولاً صفحة دليل خدمة تسجيل واقعة/قيد وفاة."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_huMEM4oFDDqbr9uiGIHloa",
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
          "toolUseId": "tooluse_huMEM4oFDDqbr9uiGIHloa",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19",
                "title": "",
                "document_id": "JO-DEATH-SERVICE",
                "links": [
                  {
                    "ref": "1",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "Logo Image",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$ctl00$LinkButton1','')",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "بوابة التوظيف",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "خدمات الموظفين",
                    "url": "https://sites.google.com/view/kmscspd/homepage",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "خريطة الموقع",
                    "url": "https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "منصة بخدمتكم",
                    "url": "https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "البورتال",
                    "url": "https://eservice-cspd.gov.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "عن الدائرة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "نبذة تاريخية عن الدائرة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%86%D8%A8%D8%B0%D8%A9_%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9_%D8%B9%D9%86_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "كلمة المدير العام",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%83%D9%84%D9%85%D8%A9_%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D8%B1_%D8%A7%D9%84%D8%B9%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "الرؤية والرسالة والقيم الجوهرية",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D8%B1%D8%A4%D9%8A%D8%A9_%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D9%84%D8%A9_%D9%88%D8%A7%D9%84%D9%82%D9%8A%D9%85_%D8%A7%D9%84%D8%AC%D9%88%D9%87%D8%B1%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "المدراء العامون",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%A7%D8%A1__%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D9%88%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%87%D9%8A%D9%83%D9%84_%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85%D9%8A",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "الخدمات الالكترونية",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A7%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "التشريعات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "القوانين",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D9%82%D9%88%D8%A7%D9%86%D9%8A%D9%86_",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "الانظمة",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%A7%D9%86%D8%B8%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "التعليمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "مديريات الدائرة ومكاتبها",
                    "url": "https://www.cspd.gov.jo/AR/List/%D9%85%D8%AF%D9%8A%D8%B1%D9%8A%D8%A7%D8%AA_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_%D9%88%D8%A7%D9%84%D9%85%D9%83%D8%A7%D8%AA%D8%A8",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "مركز المعلومات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "تقييم الموقع الإلكتروني",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "استبيان الرضا عن الخدمات الالكترونية",
                    "url": "http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "التقارير السنوية",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D9%82%D8%A7%D8%B1%D9%8A%D8%B1_%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "خطط ومنهجيات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AE%D8%B7%D8%B7_%D9%88%D9%85%D9%86%D9%87%D8%AC%D9%8A%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "الخطة الاستراتيجية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D8%AE%D8%B7%D8%A9__%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "دراسة تقييم الأثر",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%AF%D8%B1%D8%A7%D8%B3%D8%A9_%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D8%A3%D8%AB%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "ميثاق تقديم الخدمة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%85%D9%8A%D8%AB%D8%A7%D9%82_%D8%AA%D9%82%D8%AF%D9%8A%D9%85_%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "الموظفين المتميزين",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%85%D9%88%D8%B8%D9%81%D9%8A%D9%86_%D8%A7%D9%84%D9%85%D8%AA%D9%85%D9%8A%D8%B2%D9%8A%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "34",
                    "text": "المركز الإعلامي",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "35",
                    "text": "الأخبار",
                    "url": "https://www.cspd.gov.jo/AR/Modules/News",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "36",
                    "text": "البوم الصور",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Photogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "37",
                    "text": "البوم الفيديو",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Videogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "38",
                    "text": "اتصل بنا",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "39",
                    "text": "Search",
                    "url": "javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "40",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 112,
                "query": "",
                "next_offset": 40,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل الخدمات\nالرئيسية\nالخدمات\nدليل الخدمات\nتسجيل واقعة - قيد وفاة\nشارك\nتسجيل واقعة / قيد وفاة\nالفئة المستفيدة \tالمواطنون الاردنيون والمقيمون الذين حصلت لهم واقعات على ارض المملكة \nأماكن تقديم الخدمة\tكافة مكاتب دائرة الاحوال المدنية والجوازات في المحافظات \nالسفارات الاردنية والقنصليات في الخارج\nشروط تقديم الخدمة\t1. ان يقدم الطلب من احد المكلفين قانونيا\n2. ان تكون ( شهادة / تبليغ  الوفاة) مصدق حسب الاصول  من السفارة الأردنية  ووزارة خارجية  الدولة التي حدثت فيها الواقعة أو من وزارة الخارجية الأردنية وسفارة الدولة في المملكة. \n3. ان يكون قرار الحكم حاصل على الدرجة القطعية من المحكمة المختصة \nالوثائق المطلوبة للحصول على الخدمة\t1. تبليغ الوفاة من الجهة المشرفة على الوفاة\n2. شهادة الوفاة الأجنبية الرسمية من الدولة التي تمت فيها الوفاة وصورة مترجمة للشهادة الأجنبية  باللغة العربية من مركز معتمدإذا كانت اللغة غير عربية\n3. قرار الحكم القطعي من المحكمة المختصة  \n4. دفتر العائلة للأردنيين.\n5. البطاقة الشخصية للمتوفى الأردني ليتم إلغاءها.\n6. البطاقة الشخصية للمبلغ الأردني الذي يجب أن يكون أحد المكلفين قانونياً\n7 جواز السفر للمبلغ غير الأردني.\n8. جواز سفر للمتوفى غير الأردني يحتوي الرقم الأمني+اقرار بأسم ام المتوفي\nإجراءات تقديم الخدمة\n1. مراجعة مكتب خدمة الجمهور وإبراز الوثائق المطلوبة لتدقيقها واعتمادها والحصول على رقم الدور \n2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول.\n3. مخاطبة مكتب المدير العام للوفاة اذا كانت خارج البلاد.\n 4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية. \n 5 . تحويل الطلب الى قسم الطباعة لطباعة الشهادة\n6. تسليم الشهادة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم.\nالزمن المستغرق لتقديم الخدمة \t45 دقيقة الى 14 يوم عمل\nشركاء الخدمة\tالجهات الطبية (تباليغ الوفاة موقعة ومختومـة من الجهـة التي أشـرفت على الواقعة).\nالسفارات الاردنية / وزارة الخارجية ( شهادة الوفاة الاجنبية مصدقة حسب الاصول )  \nمحاكم الصلح( قرار حكم اكتسب الدرجة القطعية )     \nمحاكم البداية(قرار حكم اكتسب الدرجة القطعية للواقعات غير المثبتة) \nدائرة المخابرات العامة (لمن يلزمهم ذلك)\nملاحظات\t1. إذا تم التبليغ عن الوفاة بعد المدة القانونية بعد السنة الاولى من تاريخ الواقعة داخل المملكة وبعد سنتين خارجها على المبلغ الحصول على قرار حكم قطعي من المحكمة المختصة لتسجيل الواقعة وتستحق غرامة مالية (10 دنانير ) أما شهادة الوفاة الأجنبية فتستبدل بغض النظر عن تاريخ صدورها.\n2. عدم قبول تباليغ الوفاة من المخاتير الا في الجهات التي تحدث فيها الواقعة ولا يوجد بها مكتب للدائرة خلال خمسة عشر يوماً من تاريخ تبليغه بها موقعة ومختومة منه باعتباره الجهة المشرفة على حدوث الواقعة.\n3. اذا حدثت واقعة الوفاة ضمن تجمع سكاني لا يوجد فيه جهة طبية على المبلغ احضار شهادة موقعة من مختار العشيرة او الجهة التي يسكن فيها واعضاء الهيئة الإختيارية ومصدق من الحاكم الإداري بحدوث الواقعة مرفق بها التبليغ كإخبار بالواقعة.\n4. المكلفون قانونياً بالتبليغ عن الوفاة هم:\n{ أصول أو فروع أو زوج المتوفى ، من حضر الوفاة من أقارب المتوفى البالغين، الطبيب المكلف بإثبات الوفاة، صاحب المحل أو مديره أو الشخص القائم بإدارته إذا حدثت الوفاة في مستشفى أو محل معد للتمريض أو ملجأ أو فندق أو مدرسة أو سجن أو أي جهة أخرى، المختار}.\n5. اذا كان المتوفى مجهول الشخصية يتم التبيلغ عن الوفاة بموجب محضر رسمي من المركز الامني يشتمل تقدير عمر المتوفي  وسبب الوفاة ويسجل بسجل خاص لدى امين المكتب . \n6. اذا توفى المولود قبل التبليغ عن الولادة يجب التبليغ عن الولادة ثم الوفاة , اما اذا ولد ميتاً بعد الشهر السادس من الحمل  يكون التبليغ مقصورا على وفاته .\n7. الموافقات الامنية لمن يلزم ذلك (للتباليغ خارج البلاد) .\nالرسوم\tدينار واحد لاصدار الشهادة \nغرامة التأخير 10 دنانير اذا مضى على حدوث الواقعة 7 ايام فاكثر/المختار 15 يوم\nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11951303\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33947,
    "output_tokens": 114,
    "total_tokens": 34061,
    "provider_total_tokens": 34061,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25784,
    "cache_write_input_tokens": 8162
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7264907989992935
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! حصلت على كامل دليل الخدمة. الآن سأقرأ هذه الصفحة بالتفصيل لاستخراج كل المعلومات."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-DEATH-SERVICE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_MpInz768GHKmwi70Bavb8S",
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
        "inputTokens": 8162,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25784,
    "cacheReadInputTokens": 25784,
    "cacheWriteInputTokenCount": 8162,
    "cacheWriteInputTokens": 8162,
    "inputTokens": 1,
    "outputTokens": 114,
    "serverToolUsage": {},
    "totalTokens": 34061
  },
  "metrics": {
    "latencyMs": 1690
  }
}
```

### Model text, verbatim

ممتاز! حصلت على كامل دليل الخدمة. الآن سأقرأ هذه الصفحة بالتفصيل لاستخراج كل المعلومات.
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
        "text": "ممتاز! حصلت على كامل دليل الخدمة. الآن سأقرأ هذه الصفحة بالتفصيل لاستخراج كل المعلومات."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-DEATH-SERVICE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_MpInz768GHKmwi70Bavb8S",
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
          "toolUseId": "tooluse_MpInz768GHKmwi70Bavb8S",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-DEATH-SERVICE",
                  "title": "تسجيل واقعة / قيد وفاة",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:17:59.323516+00:00",
                  "sha256": "0fa6b30f5683c1ff717dae4ae2191aad0f763de2eb646d73aa216300a6183722",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    204
                  ]
                },
                "page": 1,
                "total_lines": 204,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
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
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38199,
    "output_tokens": 90,
    "total_tokens": 38289,
    "provider_total_tokens": 38289,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33946,
    "cache_write_input_tokens": 4252
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6375129349999042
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
              "document_id": "JO-DEATH-SERVICE",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_I8ToFMucf234uFEriAfdva",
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
        "inputTokens": 4252,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33946,
    "cacheReadInputTokens": 33946,
    "cacheWriteInputTokenCount": 4252,
    "cacheWriteInputTokens": 4252,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 38289
  },
  "metrics": {
    "latencyMs": 1369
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
            "document_id": "JO-DEATH-SERVICE",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_I8ToFMucf234uFEriAfdva",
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
          "toolUseId": "tooluse_I8ToFMucf234uFEriAfdva",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-DEATH-SERVICE",
                  "title": "تسجيل واقعة / قيد وفاة",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:17:59.323516+00:00",
                  "sha256": "0fa6b30f5683c1ff717dae4ae2191aad0f763de2eb646d73aa216300a6183722",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    204
                  ]
                },
                "page": 1,
                "total_lines": 204,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
                "lines": [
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
                    "text": "تسجيل واقعة - قيد وفاة"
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
                    "text": "<tr><td colspan=\"2\">تسجيل واقعة / قيد وفاة</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>المواطنون الاردنيون والمقيمون الذين حصلت لهم واقعات على ارض المملكة</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>كافة مكاتب دائرة الاحوال المدنية والجوازات في المحافظات</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الاردنية والقنصليات في الخارج</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"3\">شروط تقديم الخدمة</td><td>1. ان يقدم الطلب من احد المكلفين قانونيا</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. ان تكون ( شهادة / تبليغ الوفاة) مصدق حسب الاصول من السفارة الأردنية ووزارة خارجية الدولة التي حدثت فيها الواقعة أو من وزارة الخارجية الأردنية وسفارة الدولة في"
                  },
                  {
                    "line": 112,
                    "text": "المملكة.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>3. ان يكون قرار الحكم حاصل على الدرجة القطعية من المحكمة المختصة</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td rowspan=\"8\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. تبليغ الوفاة من الجهة المشرفة على الوفاة</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td>2. شهادة الوفاة الأجنبية الرسمية من الدولة التي تمت فيها الوفاة وصورة مترجمة للشهادة الأجنبية باللغة العربية من مركز معتمدإذا كانت اللغة غير عربية</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>3. قرار الحكم القطعي من المحكمة المختصة</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>4. دفتر العائلة للأردنيين.</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>5. البطاقة الشخصية للمتوفى الأردني ليتم إلغاءها.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>6. البطاقة الشخصية للمبلغ الأردني الذي يجب أن يكون أحد المكلفين قانونياً</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>7 جواز السفر للمبلغ غير الأردني.</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td>8. جواز سفر للمتوفى غير الأردني يحتوي الرقم الأمني+اقرار بأسم ام المتوفي</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور وإبراز الوثائق المطلوبة لتدقيقها واعتمادها والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">3. مخاطبة مكتب المدير العام للوفاة اذا كانت خارج البلاد.</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">5 . تحويل الطلب الى قسم الطباعة لطباعة الشهادة</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">6. تسليم الشهادة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم.</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة الى 14 يوم عمل</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>الجهات الطبية (تباليغ الوفاة موقعة ومختومـة من الجهـة التي أشـرفت على الواقعة).</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>السفارات الاردنية / وزارة الخارجية ( شهادة الوفاة الاجنبية مصدقة حسب الاصول )</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>محاكم الصلح( قرار حكم اكتسب الدرجة القطعية )</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>محاكم البداية(قرار حكم اكتسب الدرجة القطعية للواقعات غير المثبتة)</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>دائرة المخابرات العامة (لمن يلزمهم ذلك)</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td rowspan=\"8\">ملاحظات</td><td>1. إذا تم التبليغ عن الوفاة بعد المدة القانونية بعد السنة الاولى من تاريخ الواقعة داخل المملكة وبعد سنتين خارجها على المبلغ الحصول على قرار حكم"
                  },
                  {
                    "line": 136,
                    "text": "قطعي من المحكمة المختصة لتسجيل الواقعة وتستحق غرامة مالية (10 دنانير ) أما شهادة الوفاة الأجنبية فتستبدل بغض النظر عن تاريخ صدورها.</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>2. عدم قبول تباليغ الوفاة من المخاتير الا في الجهات التي تحدث فيها الواقعة ولا يوجد بها مكتب للدائرة خلال خمسة عشر يوماً من تاريخ تبليغه بها موقعة ومختومة منه باعتباره"
                  },
                  {
                    "line": 138,
                    "text": "الجهة المشرفة على حدوث الواقعة.</td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td>3. اذا حدثت واقعة الوفاة ضمن تجمع سكاني لا يوجد فيه جهة طبية على المبلغ احضار شهادة موقعة من مختار العشيرة او الجهة التي يسكن فيها واعضاء الهيئة الإختيارية ومصدق من الحاكم"
                  },
                  {
                    "line": 140,
                    "text": "الإداري بحدوث الواقعة مرفق بها التبليغ كإخبار بالواقعة.</td></tr>"
                  },
                  {
                    "line": 141,
                    "text": "<tr><td>4. المكلفون قانونياً بالتبليغ عن الوفاة هم:</td></tr>"
                  },
                  {
                    "line": 142,
                    "text": "<tr><td>{ أصول أو فروع أو زوج المتوفى ، من حضر الوفاة من أقارب المتوفى البالغين، الطبيب المكلف بإثبات الوفاة، صاحب المحل أو مديره أو الشخص القائم بإدارته إذا حدثت الوفاة في مستشفى"
                  },
                  {
                    "line": 143,
                    "text": "أو محل معد للتمريض أو ملجأ أو فندق أو مدرسة أو سجن أو أي جهة أخرى، المختار}.</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "<tr><td>5. اذا كان المتوفى مجهول الشخصية يتم التبيلغ عن الوفاة بموجب محضر رسمي من المركز الامني يشتمل تقدير عمر المتوفي وسبب الوفاة ويسجل بسجل خاص لدى امين المكتب .</td></tr>"
                  },
                  {
                    "line": 145,
                    "text": "<tr><td>6. اذا توفى المولود قبل التبليغ عن الولادة يجب التبليغ عن الولادة ثم الوفاة , اما اذا ولد ميتاً بعد الشهر السادس من الحمل يكون التبليغ مقصورا على وفاته .</td></tr>"
                  },
                  {
                    "line": 146,
                    "text": "<tr><td>7. الموافقات الامنية لمن يلزم ذلك (للتباليغ خارج البلاد) .</td></tr>"
                  },
                  {
                    "line": 147,
                    "text": "<tr><td rowspan=\"2\">الرسوم</td><td>دينار واحد لاصدار الشهادة</td></tr>"
                  },
                  {
                    "line": 148,
                    "text": "<tr><td>غرامة التأخير 10 دنانير اذا مضى على حدوث الواقعة 7 ايام فاكثر/المختار 15 يوم</td></tr>"
                  },
                  {
                    "line": 149,
                    "text": "</table>"
                  },
                  {
                    "line": 150,
                    "text": "الخدمات"
                  },
                  {
                    "line": 151,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 152,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 153,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 154,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 155,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 156,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 157,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 158,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 159,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 160,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 161,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 162,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 163,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 164,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 165,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19>"
                  },
                  {
                    "line": 166,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 167,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19>"
                  },
                  {
                    "line": 168,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 169,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 170,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 171,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 172,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 173,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 174,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 175,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 176,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 177,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 178,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 179,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19>"
                  },
                  {
                    "line": 180,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 181,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19>"
                  },
                  {
                    "line": 182,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 183,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 184,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 185,
                    "text": "عدد زوار الموقع: 11951303"
                  },
                  {
                    "line": 186,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 187,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 188,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 189,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 190,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 191,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 192,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 193,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 194,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 195,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 196,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 197,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 198,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 199,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 200,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45739,
    "output_tokens": 96,
    "total_tokens": 45835,
    "provider_total_tokens": 45835,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38198,
    "cache_write_input_tokens": 7540
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.1712343640001563
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! حصلت على كامل المحتوى. الآن سأنزّل نموذج الوفاة PDF."
        },
        {
          "toolUse": {
            "input": {
              "query": "نموذج_الوفاة.pdf"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_uIsodGMLB9ZIqmMK2ktvd5",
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
        "inputTokens": 7540,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38198,
    "cacheReadInputTokens": 38198,
    "cacheWriteInputTokenCount": 7540,
    "cacheWriteInputTokens": 7540,
    "inputTokens": 1,
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 45835
  },
  "metrics": {
    "latencyMs": 1702
  }
}
```

### Model text, verbatim

ممتاز! حصلت على كامل المحتوى. الآن سأنزّل نموذج الوفاة PDF.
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
        "text": "ممتاز! حصلت على كامل المحتوى. الآن سأنزّل نموذج الوفاة PDF."
      },
      {
        "toolUse": {
          "input": {
            "query": "نموذج_الوفاة.pdf"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_uIsodGMLB9ZIqmMK2ktvd5",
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
          "toolUseId": "tooluse_uIsodGMLB9ZIqmMK2ktvd5",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19",
                "title": "",
                "document_id": "JO-DEATH-SERVICE",
                "links": [],
                "total_links": 0,
                "query": "نموذج_الوفاة.pdf",
                "next_offset": null,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل الخدمات\nالرئيسية\nالخدمات\nدليل الخدمات\nتسجيل واقعة - قيد وفاة\nشارك\nتسجيل واقعة / قيد وفاة\nالفئة المستفيدة \tالمواطنون الاردنيون والمقيمون الذين حصلت لهم واقعات على ارض المملكة \nأماكن تقديم الخدمة\tكافة مكاتب دائرة الاحوال المدنية والجوازات في المحافظات \nالسفارات الاردنية والقنصليات في الخارج\nشروط تقديم الخدمة\t1. ان يقدم الطلب من احد المكلفين قانونيا\n2. ان تكون ( شهادة / تبليغ  الوفاة) مصدق حسب الاصول  من السفارة الأردنية  ووزارة خارجية  الدولة التي حدثت فيها الواقعة أو من وزارة الخارجية الأردنية وسفارة الدولة في المملكة. \n3. ان يكون قرار الحكم حاصل على الدرجة القطعية من المحكمة المختصة \nالوثائق المطلوبة للحصول على الخدمة\t1. تبليغ الوفاة من الجهة المشرفة على الوفاة\n2. شهادة الوفاة الأجنبية الرسمية من الدولة التي تمت فيها الوفاة وصورة مترجمة للشهادة الأجنبية  باللغة العربية من مركز معتمدإذا كانت اللغة غير عربية\n3. قرار الحكم القطعي من المحكمة المختصة  \n4. دفتر العائلة للأردنيين.\n5. البطاقة الشخصية للمتوفى الأردني ليتم إلغاءها.\n6. البطاقة الشخصية للمبلغ الأردني الذي يجب أن يكون أحد المكلفين قانونياً\n7 جواز السفر للمبلغ غير الأردني.\n8. جواز سفر للمتوفى غير الأردني يحتوي الرقم الأمني+اقرار بأسم ام المتوفي\nإجراءات تقديم الخدمة\n1. مراجعة مكتب خدمة الجمهور وإبراز الوثائق المطلوبة لتدقيقها واعتمادها والحصول على رقم الدور \n2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول.\n3. مخاطبة مكتب المدير العام للوفاة اذا كانت خارج البلاد.\n 4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية. \n 5 . تحويل الطلب الى قسم الطباعة لطباعة الشهادة\n6. تسليم الشهادة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم.\nالزمن المستغرق لتقديم الخدمة \t45 دقيقة الى 14 يوم عمل\nشركاء الخدمة\tالجهات الطبية (تباليغ الوفاة موقعة ومختومـة من الجهـة التي أشـرفت على الواقعة).\nالسفارات الاردنية / وزارة الخارجية ( شهادة الوفاة الاجنبية مصدقة حسب الاصول )  \nمحاكم الصلح( قرار حكم اكتسب الدرجة القطعية )     \nمحاكم البداية(قرار حكم اكتسب الدرجة القطعية للواقعات غير المثبتة) \nدائرة المخابرات العامة (لمن يلزمهم ذلك)\nملاحظات\t1. إذا تم التبليغ عن الوفاة بعد المدة القانونية بعد السنة الاولى من تاريخ الواقعة داخل المملكة وبعد سنتين خارجها على المبلغ الحصول على قرار حكم قطعي من المحكمة المختصة لتسجيل الواقعة وتستحق غرامة مالية (10 دنانير ) أما شهادة الوفاة الأجنبية فتستبدل بغض النظر عن تاريخ صدورها.\n2. عدم قبول تباليغ الوفاة من المخاتير الا في الجهات التي تحدث فيها الواقعة ولا يوجد بها مكتب للدائرة خلال خمسة عشر يوماً من تاريخ تبليغه بها موقعة ومختومة منه باعتباره الجهة المشرفة على حدوث الواقعة.\n3. اذا حدثت واقعة الوفاة ضمن تجمع سكاني لا يوجد فيه جهة طبية على المبلغ احضار شهادة موقعة من مختار العشيرة او الجهة التي يسكن فيها واعضاء الهيئة الإختيارية ومصدق من الحاكم الإداري بحدوث الواقعة مرفق بها التبليغ كإخبار بالواقعة.\n4. المكلفون قانونياً بالتبليغ عن الوفاة هم:\n{ أصول أو فروع أو زوج المتوفى ، من حضر الوفاة من أقارب المتوفى البالغين، الطبيب المكلف بإثبات الوفاة، صاحب المحل أو مديره أو الشخص القائم بإدارته إذا حدثت الوفاة في مستشفى أو محل معد للتمريض أو ملجأ أو فندق أو مدرسة أو سجن أو أي جهة أخرى، المختار}.\n5. اذا كان المتوفى مجهول الشخصية يتم التبيلغ عن الوفاة بموجب محضر رسمي من المركز الامني يشتمل تقدير عمر المتوفي  وسبب الوفاة ويسجل بسجل خاص لدى امين المكتب . \n6. اذا توفى المولود قبل التبليغ عن الولادة يجب التبليغ عن الولادة ثم الوفاة , اما اذا ولد ميتاً بعد الشهر السادس من الحمل  يكون التبليغ مقصورا على وفاته .\n7. الموافقات الامنية لمن يلزم ذلك (للتباليغ خارج البلاد) .\nالرسوم\tدينار واحد لاصدار الشهادة \nغرامة التأخير 10 دنانير اذا مضى على حدوث الواقعة 7 ايام فاكثر/المختار 15 يوم\nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11951303\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50032,
    "output_tokens": 128,
    "total_tokens": 50160,
    "provider_total_tokens": 50160,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45738,
    "cache_write_input_tokens": 4293
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.3617322869995405
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحتاج للعودة إلى الصفحة الرئيسية لتنزيل الـ PDF. سأفتح الصفحة الرئيسية مجدداً وانقر على رابط النموذج."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Default/Ar"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_tWD7fwpGhp1m9PanllNkCq",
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
        "inputTokens": 4293,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45738,
    "cacheReadInputTokens": 45738,
    "cacheWriteInputTokenCount": 4293,
    "cacheWriteInputTokens": 4293,
    "inputTokens": 1,
    "outputTokens": 128,
    "serverToolUsage": {},
    "totalTokens": 50160
  },
  "metrics": {
    "latencyMs": 1898
  }
}
```

### Model text, verbatim

أحتاج للعودة إلى الصفحة الرئيسية لتنزيل الـ PDF. سأفتح الصفحة الرئيسية مجدداً وانقر على رابط النموذج.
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
        "text": "أحتاج للعودة إلى الصفحة الرئيسية لتنزيل الـ PDF. سأفتح الصفحة الرئيسية مجدداً وانقر على رابط النموذج."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Default/Ar"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_tWD7fwpGhp1m9PanllNkCq",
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
          "toolUseId": "tooluse_tWD7fwpGhp1m9PanllNkCq",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Default/Ar",
                "title": "الصفحة الرئيسية - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-CSPD-HOME",
                "links": [
                  {
                    "ref": "1",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "Logo Image",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$LinkButton1','')",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "بوابة التوظيف",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "خدمات الموظفين",
                    "url": "https://sites.google.com/view/kmscspd/homepage",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "خريطة الموقع",
                    "url": "https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "منصة بخدمتكم",
                    "url": "https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "البورتال",
                    "url": "https://eservice-cspd.gov.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "عن الدائرة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "نبذة تاريخية عن الدائرة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%86%D8%A8%D8%B0%D8%A9_%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9_%D8%B9%D9%86_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "كلمة المدير العام",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%83%D9%84%D9%85%D8%A9_%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D8%B1_%D8%A7%D9%84%D8%B9%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "الرؤية والرسالة والقيم الجوهرية",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D8%B1%D8%A4%D9%8A%D8%A9_%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D9%84%D8%A9_%D9%88%D8%A7%D9%84%D9%82%D9%8A%D9%85_%D8%A7%D9%84%D8%AC%D9%88%D9%87%D8%B1%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "المدراء العامون",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%A7%D8%A1__%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D9%88%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%87%D9%8A%D9%83%D9%84_%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85%D9%8A",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "الخدمات الالكترونية",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A7%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "التشريعات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "القوانين",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D9%82%D9%88%D8%A7%D9%86%D9%8A%D9%86_",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "الانظمة",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%A7%D9%86%D8%B8%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "التعليمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "مديريات الدائرة ومكاتبها",
                    "url": "https://www.cspd.gov.jo/AR/List/%D9%85%D8%AF%D9%8A%D8%B1%D9%8A%D8%A7%D8%AA_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_%D9%88%D8%A7%D9%84%D9%85%D9%83%D8%A7%D8%AA%D8%A8",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "مركز المعلومات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "تقييم الموقع الإلكتروني",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "استبيان الرضا عن الخدمات الالكترونية",
                    "url": "http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "التقارير السنوية",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D9%82%D8%A7%D8%B1%D9%8A%D8%B1_%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "خطط ومنهجيات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AE%D8%B7%D8%B7_%D9%88%D9%85%D9%86%D9%87%D8%AC%D9%8A%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "الخطة الاستراتيجية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D8%AE%D8%B7%D8%A9__%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "دراسة تقييم الأثر",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%AF%D8%B1%D8%A7%D8%B3%D8%A9_%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D8%A3%D8%AB%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "ميثاق تقديم الخدمة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%85%D9%8A%D8%AB%D8%A7%D9%82_%D8%AA%D9%82%D8%AF%D9%8A%D9%85_%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "الموظفين المتميزين",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%85%D9%88%D8%B8%D9%81%D9%8A%D9%86_%D8%A7%D9%84%D9%85%D8%AA%D9%85%D9%8A%D8%B2%D9%8A%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "34",
                    "text": "المركز الإعلامي",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "35",
                    "text": "الأخبار",
                    "url": "https://www.cspd.gov.jo/AR/Modules/News",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "36",
                    "text": "البوم الصور",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Photogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "37",
                    "text": "البوم الفيديو",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Videogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "38",
                    "text": "اتصل بنا",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "39",
                    "text": "Search",
                    "url": "javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))",
                    "label": "",
                    "visible": false
                  },
                  {
                    "ref": "40",
                    "text": "English",
                    "url": "javascript:__doPostBack('ctl00$lnkBtnChangeLang','')",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 224,
                "query": "",
                "next_offset": 40,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nيرجى الانتظار \n\n\nالشكاوى والاقتراحات\nالتقارير السنوية\nالخطة الاستراتيجية\nتقييم الموقع الإلكتروني\nعطاءات\nاستثمر في الأردن\nمواصفات ICAO للصورة الشخصية\nجديد الدائرة\n ساعات العمل: من الأحد الى الخميس , من الساعة 8:30 صباحا الى الساعة 3:30 مساء\n اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \n https://eservices.cspd.gov.jo رابط الخدمات الالكترونية التي تقدمها الدائرة\n مكتب الخدمة المستعجلة للاستفسار عن الموافقات والردود من خلال ارسال رسالة واتس اب على الرقم (0791356666)\n خدمات رقمية في دائرة الأحوال المدنية والجوازات (شهادات الواقعات الحيوية ) احصل عليها من خلال تطبيق سند\nخدمات الدائرة\nعرض الكل\nالخدمات الالكترونية\nنماذج الحصول على الخدمة\nدليل الخدمات\nخدمات اخرى\n\nإصدار جواز سفر اول مره الكترونيا\n\nاصدار شهادة مسجلة مسبقا الكترونيا\n\n(العنوان المصرح به) الكتروني\n\nتجديد جواز السفر الكترونيا او عن طريق مكاتب القبول الالكتروني\n\nتسجيل حساب الكتروني\n\nنموذج تسجيل واقعة ولادة\n\nنموذج تسجيل واقعة زواج\n\nنموذج طلب صرف دفتر عائلة\n\nنموذج تسجيل واقعة الوفاة\n\nنموذج طلب البطاقة الذكية\n\nنموذج طلب جواز سفر\n\nتسجيل واقعة / قيد ولادة\n\nتسجيل واقعة زواج\n\nدفتر عائلة لأول مرة للمسجلين مدنياً\n\nتسجيل واقعة / قيد وفاة\n\nتجديد بطاقة الأحوال المدنية الذكية\n\nتجديد جواز السفر العادي\n\nتطبيق سند\n\nاستبيان رضى متلقي الخدمة\n\nحق الحصول على المعلومة\n\nاتفاقية الربط البيني المباشر\n\nالخدمات الالكترونية\n\nإصدار جواز سفر اول مره الكترونيا\n\nاصدار شهادة مسجلة مسبقا الكترونيا\n\n(العنوان المصرح به) الكتروني\n\nتجديد جواز السفر الكترونيا او عن طريق مكاتب القبول الالكتروني\n\nتسجيل حساب الكتروني\n\nنماذج الحصول على الخدمة\n\nنموذج تسجيل واقعة ولادة\n\nنموذج تسجيل واقعة زواج\n\nنموذج طلب صرف دفتر عائلة\n\nنموذج تسجيل واقعة الوفاة\n\nنموذج طلب البطاقة الذكية\n\nنموذج طلب جواز سفر\n\nدليل الخدمات\n\nتسجيل واقعة / قيد ولادة\n\nتسجيل واقعة زواج\n\nدفتر عائلة لأول مرة للمسجلين مدنياً\n\nتسجيل واقعة / قيد وفاة\n\nتجديد بطاقة الأحوال المدنية الذكية\n\nتجديد جواز السفر العادي\n\nخدمات اخرى\n\nتطبيق سند\n\nاستبيان رضى متلقي الخدمة\n\nحق الحصول على المعلومة\n\nاتفاقية الربط البيني المباشر\n\nعرض الكل\nاخبار الدائرة\nعرض الكل\n\n27/10/2026\n\nمدير عام الأحوال يتفقد مكتب جنوب عمّان\n\nتفقّد مدير عام دائرة الأحوال المدنية والجوازات غيث الطيب، الثلاثا...\n\nاقرأ المزيد \n\n12/10/2026\n\nالأحوال المدنية ومركز زها يبحثان تفعيل مبادرة \"العجلات الخضراء\"\n\nمدير عام دائرة الأحوال المدنية والجوازات يبحث مع المدير التنفيذي ...\n\nاقرأ المزيد \n\n11/10/2026\n\nافتتاح ملتقى المهارات الرقمية في دائرة الأحوال المدنية\n\nمدير عام دائرة الأحوال المدنية والجوازات ورئيس جامعة عمّان العربي...\n\nاقرأ المزيد \n\n27/07/2026\n\nولي العهد يؤكد أهمية استكمال أتمتة خدمات دائرة الأحوال المدنية والجوازات\n\nأكد نائب جلالة الملك، سمو الأمير الحسين بن عبدالله الثاني ولي الع...\n\nاقرأ المزيد \n\n27/10/2026\n\nمدير عام الأحوال يتفقد مكتب جنوب عمّان\n\nتفقّد مدير عام دائرة الأحوال المدنية والجوازات غيث الطيب، الثلاثاء، مكتب أحوال وجوازات جنوب عمّان، بعد استكمال أعمال صيانته وتأهيله ضمن خطة الدائرة الرامية إلى تطوير البنية التحتية لمكاتبها\n\nاقرأ المزيد \n\n12/10/2026\n\nالأحوال المدنية ومركز زها يبحثان تفعيل مبادرة \"العجلات الخضراء\"\n\nمدير عام دائرة الأحوال المدنية والجوازات يبحث مع المدير التنفيذي لمركز زها الثقافي سبل التعاون لدعم مبادرة «العجلات الخضراء»\n\nاقرأ المزيد \n\n11/10/2026\n\nافتتاح ملتقى المهارات الرقمية في دائرة الأحوال المدنية\n\nمدير عام دائرة الأحوال المدنية والجوازات ورئيس جامعة عمّان العربية يفتتحان ملتقى المهارات الرقمية في الدائرة\n\nاقرأ المزيد \n\n27/07/2026\n\nولي العهد يؤكد أهمية استكمال أتمتة خدمات دائرة الأحوال المدنية والجوازات\n\nأكد نائب جلالة الملك، سمو الأمير الحسين بن عبدالله الثاني ولي العهد، خلال زيارته لدائرة الأحوال المدنية والجوازات، اليوم الاثنين، أهمية استكمال أتمتة الخدمات للتسهيل على المواطنين.\n\nاقرأ المزيد \nعرض الكل\nمديريات الأحوال والجوازات في الممكلة\nمديرية العاصمة\nمديرية اربد\nمديرية البلقاء\nمديرية الكرك\nمديرية معان\nمديرية الزرقاء\nمديرية المفرق\nمديرية الطفيلة\nمديرية مادبا\nمديرية جرش\nمديرية عجلون\nمديرية العقبة\nتصفح في الموقع\n \n\nكلمة المدير العام\n\nمواصفات ICAO للصورة الشخصية\n\nبطاقة تعريفية لابناء الأردنيات\n\nخدمة تصديق الوثائق\n\nخدمة إصدار بطاقة الأحوال المدنية الذكية لأول مرة\n\nالموظفين المتميزين\n\nالهيكل التنظيمي\n\nتواصَــــــــل بوابتــــــــــــــــــك للمشاركــــــــــــة\nخدمة حق الحصول على معلومة\nالقوانين\nخطط ومنهجيات\nميثاق تقديم الخدمة\n×\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11951294\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58912,
    "output_tokens": 44,
    "total_tokens": 58956,
    "provider_total_tokens": 58956,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50031,
    "cache_write_input_tokens": 8880
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.439862328000345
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
              "ref": "102"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_w9qCCNKL8m8XgVi0ijpXvB",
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
        "inputTokens": 8880,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50031,
    "cacheReadInputTokens": 50031,
    "cacheWriteInputTokenCount": 8880,
    "cacheWriteInputTokens": 8880,
    "inputTokens": 1,
    "outputTokens": 44,
    "serverToolUsage": {},
    "totalTokens": 58956
  },
  "metrics": {
    "latencyMs": 1253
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
            "ref": "102"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_w9qCCNKL8m8XgVi0ijpXvB",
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
          "toolUseId": "tooluse_w9qCCNKL8m8XgVi0ijpXvB",
          "content": [
            {
              "json": {
                "document_id": "JO-DEATH-FORM",
                "path": "downloads/JO-DEATH-FORM.pdf",
                "sha256": "3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1",
                "bytes": 259508,
                "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf"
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
    "input_tokens": 59094,
    "output_tokens": 93,
    "total_tokens": 59187,
    "provider_total_tokens": 59187,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58911,
    "cache_write_input_tokens": 182
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.910716014999707
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم تنزيل النموذج. الآن سأقرأ محتوى النموذج للحصول على رمزه."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-DEATH-FORM"
            },
            "name": "read_document",
            "toolUseId": "tooluse_oYsSrXF4ptjBG693DWDDUv",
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
        "inputTokens": 182,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58911,
    "cacheReadInputTokens": 58911,
    "cacheWriteInputTokenCount": 182,
    "cacheWriteInputTokens": 182,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 59187
  },
  "metrics": {
    "latencyMs": 1633
  }
}
```

### Model text, verbatim

تم تنزيل النموذج. الآن سأقرأ محتوى النموذج للحصول على رمزه.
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
        "text": "تم تنزيل النموذج. الآن سأقرأ محتوى النموذج للحصول على رمزه."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-DEATH-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_oYsSrXF4ptjBG693DWDDUv",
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
          "toolUseId": "tooluse_oYsSrXF4ptjBG693DWDDUv",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-DEATH-FORM",
                  "title": "تبليغ عن واقعة وفاة CIVIL-DET-06",
                  "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:17:59.323820+00:00",
                  "sha256": "3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    31
                  ]
                },
                "page": 1,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "نموذج رقم CIVIL-DET-06 :                                                                                     المملكة األردنية الهاشمية"
                  },
                  {
                    "line": 2,
                    "text": "تبليغ عن واقعة وفاة                                     وزارة الداخلية"
                  },
                  {
                    "line": 3,
                    "text": "يجب التبليغ عن الوفاة خالل أسبوع من                         لمن له قيد /لمن ليس له قيد                           دائرة األحوال المدنية والجوازات"
                  },
                  {
                    "line": 4,
                    "text": "تاريخ حدوثها وغير ذلك يستوفى غرامة"
                  },
                  {
                    "line": 5,
                    "text": "10دنانير                                                                                                                            رقم التبليغ :"
                  },
                  {
                    "line": 6,
                    "text": "توفي قبل الوالدة           ولد متوفيا       اجنبي ال يحمل رقم شخصي                        اجنبي يحمل رقم شخصي                    اردني الجنسية"
                  },
                  {
                    "line": 7,
                    "text": "الجنس ................. :الجنسية........................... :                                               الرقم الوطني /الشخصي للمتوفى :"
                  },
                  {
                    "line": 8,
                    "text": "الديانة  .................. :الحالة اإلجتماعية............... :"
                  },
                  {
                    "line": 9,
                    "text": "االسم"
                  },
                  {
                    "line": 10,
                    "text": "اسم االم............................. :            تاريخ الوالدة .........../........./.......... :مكان الوالدة.................... :"
                  },
                  {
                    "line": 11,
                    "text": "معلومات الواقعة  /قيد الوفاة"
                  },
                  {
                    "line": 12,
                    "text": "مكان الوفاة                                                  دولة الوفاة:"
                  },
                  {
                    "line": 13,
                    "text": "تاريخ الوفاة بالحروف:                   تاريخ الوفاة ......../...../........:"
                  },
                  {
                    "line": 14,
                    "text": "وقت الوفاة بالحروف:              وقت الوفاة الدقيقة/الساعة................ :"
                  },
                  {
                    "line": 15,
                    "text": "الجزء الطبي الخاص بسبب الوفاة"
                  },
                  {
                    "line": 16,
                    "text": "سبب الوفاة"
                  },
                  {
                    "line": 17,
                    "text": "جهة قضائية          عيادة خاصة          مركز صحي              مستشفى خاص               مستشفى عام                 الجهة المشرفة على الوفاة"
                  },
                  {
                    "line": 18,
                    "text": "الخاتم الرسمي للجهة                                                                                    اسم الجهة المشرفة على الوفاة"
                  },
                  {
                    "line": 19,
                    "text": "تم تعبئة هذا النموذج حسب قناعتي الطبية :"
                  },
                  {
                    "line": 20,
                    "text": "التوقيع...........................................................                 اسم الطبيب.................................................."
                  },
                  {
                    "line": 21,
                    "text": "التاريخ ........./....../......           الخاتم الرسمي للطبيب .........................................."
                  },
                  {
                    "line": 22,
                    "text": "الرقم الوطني /الشخصي للمبلغ  .................................................... :االسم.................................................................:"
                  },
                  {
                    "line": 23,
                    "text": "صفة المبلغ ....................................:وثيقة إثبات الشخصية نوعها ورقمها ................................................................."
                  },
                  {
                    "line": 24,
                    "text": "رقم هاتف المبلغ  ....................................................... :توقيع المبلغ.................................................................:"
                  },
                  {
                    "line": 25,
                    "text": "اسم المحكمة...............................:رقم القرار.............................:تاريخ القرار.........../....../........:"
                  },
                  {
                    "line": 26,
                    "text": "القبول ........................أمين المكتب ...................مدخل البيانات .................المدقق.....................                   اسم وتوقيع"
                  },
                  {
                    "line": 27,
                    "text": "الموظف"
                  },
                  {
                    "line": 28,
                    "text": "توقيعه                           توقيعه                                توقيعه                          توقيعه"
                  },
                  {
                    "line": 29,
                    "text": "والخاتم"
                  },
                  {
                    "line": 30,
                    "text": "اسم وتوقيع الموظف...................       مكتب الواقعة ...................رقم الواقعة ...........................:التاريخ......./...../....."
                  },
                  {
                    "line": 31,
                    "text": "مالحظــة /يجب احضار البطاقة الشخصية ودفتر العائلة للمتوفى"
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
    "input_tokens": 60747,
    "output_tokens": 5687,
    "total_tokens": 66434,
    "provider_total_tokens": 66434,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59093,
    "cache_write_input_tokens": 1653
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 55.71067882999978
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! حصلت على كامل محتوى النموذج. الآن لدي كل البيانات اللازمة. سأحفظ الملفات الثلاثة معاً في حزمة واحدة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "death-registration-package-v1",
              "expected_revision": 0,
              "copies": [
                {
                  "name": "death_form.pdf",
                  "document_id": "JO-DEATH-FORM"
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشادية لموظف الاستقبال — تسجيل واقعة / قيد وفاة\n## دائرة الأحوال المدنية والجوازات | المملكة الأردنية الهاشمية\n\n> **المصدر الرسمي:** دليل الخدمة المنشور على موقع الدائرة  \n> https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19  \n> ونموذج التبليغ: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf\n\n---\n\n## 1. نظرة عامة على الخدمة\n\n| البند | التفصيل |\n|---|---|\n| اسم الخدمة | تسجيل واقعة / قيد وفاة |\n| الفئة المستفيدة | المواطنون الأردنيون والمقيمون الذين حصلت لهم واقعات على أرض المملكة |\n| أماكن تقديم الخدمة | كافة مكاتب الدائرة في المحافظات — السفارات والقنصليات الأردنية في الخارج |\n| رسوم إصدار الشهادة | **دينار واحد (1 JOD)** |\n| غرامة التأخير | **10 دنانير** إذا مضى على حدوث الواقعة 7 أيام فأكثر |\n| مهلة المختار للتبليغ | **15 يوماً** من تاريخ تبليغه بالواقعة |\n| زمن إنجاز الخدمة | 45 دقيقة حتى 14 يوم عمل |\n\n---\n\n## 2. المكلفون قانوناً بالتبليغ عن الوفاة\n\nوفقاً للملاحظة رقم 4 في دليل الخدمة:\n- **أصول أو فروع أو زوج/ة المتوفى**\n- **من حضر الوفاة من أقارب المتوفى البالغين**\n- **الطبيب المكلف بإثبات الوفاة**\n- **صاحب المحل أو مديره أو القائم على إدارته** إذا وقعت الوفاة في مستشفى أو مركز تمريض أو ملجأ أو فندق أو مدرسة أو سجن أو أي جهة أخرى\n- **المختار**\n\n---\n\n## 3. مقارنة: وفاة داخل الأردن مقابل وفاة خارجه\n\n| المحور | **وفاة داخل الأردن** | **وفاة خارج الأردن** |\n|---|---|---|\n| **مكان تقديم الطلب** | أي مكتب للدائرة في المحافظات | السفارة/القنصلية الأردنية في بلد الوفاة، أو مكاتب الدائرة بعد العودة |\n| **تبليغ الوفاة** | تبليغ من الجهة المشرفة على الوفاة (المستشفى، الطبيب…) موقع ومختوم | تبليغ + **شهادة الوفاة الأجنبية الرسمية** من الدولة التي تمت فيها الوفاة |\n| **الترجمة** | لا تُشترط | مطلوبة إذا كانت الشهادة بغير العربية: ترجمة معتمدة إلى العربية من مركز معتمد |\n| **التصديق** | لا يُشترط | يجب تصديق الشهادة/التبليغ **حسب الأصول** من السفارة الأردنية ووزارة خارجية الدولة التي حدثت فيها الواقعة، أو من وزارة الخارجية الأردنية وسفارة تلك الدولة في المملكة |\n| **خطوة إضافية في الإجراءات** | لا توجد | مخاطبة مكتب المدير العام للوفاة إذا كانت خارج البلاد (الإجراء رقم 3) |\n| **دور دائرة المخابرات** | اختياري/لمن يلزمهم | اختياري/لمن يلزمهم (موافقات أمنية للتبليغ خارج البلاد) |\n| **مهلة القيد العادية قبل اشتراط الحكم** | **السنة الأولى** من تاريخ الواقعة | **سنتان** من تاريخ الواقعة |\n| **القيد المتأخر (بعد انتهاء المهلة)** | الحصول على قرار حكم قطعي من محكمة الصلح أو البداية + غرامة 10 دنانير | الحصول على قرار حكم قطعي من المحكمة المختصة + غرامة 10 دنانير؛ **شهادة الوفاة الأجنبية تُستبدل بغض النظر عن تاريخ صدورها** |\n| **دفتر عائلة** | مطلوب للأردنيين | مطلوب للأردنيين |\n| **البطاقة الشخصية للمتوفى** | مطلوبة (للإلغاء) | مطلوبة إذا كان المتوفى أردنياً (للإلغاء) |\n| **جواز سفر المتوفى** | غير مطلوب | مطلوب إذا كان المتوفى غير أردني + إقرار باسم الأم |\n\n---\n\n## 4. متطلبات إثبات الوفاة — الوثائق المطلوبة كاملة\n\n### الحالة أ: وفاة داخل الأردن\n1. **تبليغ الوفاة** من الجهة المشرفة على الواقعة (موقع ومختوم)\n2. **دفتر العائلة** (للأردنيين)\n3. **البطاقة الشخصية للمتوفى الأردني** (تُلغى)\n4. **البطاقة الشخصية للمبلغ الأردني** (أحد المكلفين قانونياً)\n5. **جواز سفر المبلغ** إن كان غير أردني\n\n### الحالة ب: وفاة خارج الأردن\n1. **تبليغ الوفاة** من الجهة المشرفة\n2. **شهادة الوفاة الأجنبية الرسمية** من دولة الوفاة\n3. **ترجمة معتمدة** للشهادة إلى العربية (إن كانت بغير العربية)\n4. **تصديق** من السفارة الأردنية + وزارة خارجية دولة الوفاة؛ أو من وزارة الخارجية الأردنية + سفارة تلك الدولة في المملكة\n5. **قرار الحكم القطعي** من المحكمة المختصة (إذا انتهت مهلة السنتين)\n6. **دفتر العائلة** للأردنيين\n7. **البطاقة الشخصية للمتوفى الأردني** (تُلغى)\n8. **جواز سفر المتوفى غير الأردني** + إقرار باسم الأم\n9. **البطاقة الشخصية للمبلغ الأردني** / جواز سفر المبلغ غير الأردني\n10. **الموافقات الأمنية** لمن يلزمهم ذلك\n\n---\n\n## 5. آجال التبليغ والقيد المتأخر\n\n| السيناريو | الأجل | الإجراء عند التجاوز |\n|---|---|---|\n| التبليغ العادي (أي مبلغ) | **7 أيام** من تاريخ الوفاة | غرامة 10 دنانير |\n| تبليغ المختار تحديداً | **15 يوماً** من تاريخ تبليغه بالواقعة | غرامة 10 دنانير |\n| القيد المتأخر — وفاة داخل الأردن | ما دون السنة الأولى = تسجيل عادي | بعد السنة الأولى: **حكم قطعي** + غرامة |\n| القيد المتأخر — وفاة خارج الأردن | ما دون السنتين = تسجيل عادي | بعد سنتين: **حكم قطعي** + غرامة (الشهادة الأجنبية تُستبدل بصرف النظر عن تاريخها) |\n\n> ⚠️ **تنبيه للموظف:** لا تخلط بين **مهلة التبليغ (7 أيام)** وهي المدة التي تستوجب الغرامة، وبين **شرط الحكم القضائي** الذي يُشترط بعد مرور **سنة كاملة** (داخلياً) أو **سنتين** (خارجياً) على الواقعة.\n\n---\n\n## 6. أدوار الأطراف\n\n### دور المبلغ\n- يقدم الطلب ويبرز الوثائق لمكتب خدمة الجمهور\n- يجب أن يكون أحد **المكلفين قانونياً** (انظر القسم 2 أعلاه)\n- يوقع نموذج التبليغ ويُثبت شخصيته بالبطاقة الشخصية (الأردني) أو جواز السفر (غير الأردني)\n- يدفع الرسوم ويتسلم الشهادة بعد تقديم الوصل المالي\n\n### دور الطبيب\n- يُعبّئ **الجزء الطبي** من نموذج التبليغ CIVIL-DET-06 (سبب الوفاة)\n- يوقع النموذج ويختمه بالخاتم الرسمي\n- يُعتبر هو نفسه من المكلفين قانونياً بالتبليغ إذا كان مكلفاً بإثبات الوفاة\n- يذكر الجهة المشرفة على الوفاة (مستشفى عام، خاص، مركز صحي، عيادة خاصة، جهة قضائية)\n\n### دور الدائرة\n1. **مكتب خدمة الجمهور:** تدقيق الوثائق واعتمادها وإعطاء رقم الدور\n2. **موظف قبول المعاملات:** مطابقة المعلومات مع الطلب المقدم وقبولها على النظام\n3. **مكتب المدير العام:** مخاطبته في حالة الوفاة خارج البلاد (خطوة إضافية مطلوبة)\n4. **أمين الصندوق:** استيفاء الرسوم القانونية (1 دينار + غرامة 10 دنانير إن وجدت)\n5. **قسم الطباعة:** طباعة شهادة الوفاة\n6. **موظف التسليم:** تسليم الشهادة بعد تسليم الوصل المالي\n\n---\n\n## 7. حالات خاصة\n\n| الحالة | الإجراء |\n|---|---|\n| **لا توجد جهة طبية في المنطقة** | شهادة موقعة من مختار العشيرة/الجهة السكنية + أعضاء الهيئة الاختيارية + تصديق الحاكم الإداري |\n| **المتوفى مجهول الشخصية** | محضر رسمي من المركز الأمني يتضمن تقدير العمر وسبب الوفاة؛ يُسجَّل في سجل خاص لدى أمين المكتب |\n| **المولود توفي قبل التبليغ عن ولادته** | يجب التبليغ عن الولادة **أولاً** ثم عن الوفاة |\n| **الولادة الميتة بعد الشهر السادس** | التبليغ يقتصر على الوفاة فحسب |\n| **تبليغ المختار** | مقبول فقط في الجهات التي لا يوجد فيها مكتب للدائرة، خلال 15 يوماً |\n\n---\n\n## 8. شركاء الخدمة\n\n- **الجهات الطبية:** تباليغ الوفاة موقعة ومختومة من الجهة المشرفة\n- **السفارات الأردنية / وزارة الخارجية:** تصديق شهادات الوفاة الأجنبية\n- **محاكم الصلح:** قرار حكم اكتسب الدرجة القطعية (التسجيل المتأخر)\n- **محاكم البداية:** قرار حكم قطعي للواقعات غير المثبتة\n- **دائرة المخابرات العامة:** لمن يلزمهم ذلك\n\n---\n\n## 9. نموذج التبليغ CIVIL-DET-06\n\n- **رمز النموذج:** CIVIL-DET-06\n- **اسمه الرسمي:** تبليغ عن واقعة وفاة\n- **مصدره:** دائرة الأحوال المدنية والجوازات / وزارة الداخلية\n- **رابط التنزيل:** https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf\n\n### أقسام النموذج\n| القسم | محتواه |\n|---|---|\n| **معلومات المتوفى** | الرقم الوطني/الشخصي، الاسم، اسم الأم، الجنس، الجنسية، الديانة، الحالة الاجتماعية، تاريخ ومكان الولادة |\n| **نوع المتوفى** | أردني / أجنبي يحمل رقم شخصي / أجنبي لا يحمل / ولد ميتاً / توفي قبل الولادة |\n| **معلومات الواقعة** | مكان الوفاة، دولة الوفاة، تاريخ الوفاة (بالأرقام والحروف)، وقت الوفاة |\n| **الجزء الطبي** | سبب الوفاة، الجهة المشرفة (مستشفى عام/خاص/مركز صحي/عيادة/جهة قضائية)، اسم الطبيب وتوقيعه وخاتمه |\n| **معلومات المبلغ** | الرقم الوطني/الشخصي، الاسم، الصفة، وثيقة إثبات الشخصية، رقم الهاتف، التوقيع |\n| **قرار المحكمة** | اسم المحكمة، رقم القرار، تاريخ القرار (للقيد المتأخر) |\n| **قسم الدائرة الداخلي** | القبول، أمين المكتب، مدخل البيانات، المدقق + أسمائهم وتوقيعاتهم |\n\n> **تنبيه:** لا تُعبّئ النموذج بأي بيانات دون مراجعة الجهة المختصة. هذا الملف نسخة فارغة للإطلاع والإرشاد فحسب.\n\n---\n\n## 10. المصادر والإسناد\n\n- دليل خدمة تسجيل واقعة/قيد وفاة — موقع دائرة الأحوال المدنية والجوازات، تاريخ الرصد 2026-11-07  \n  `[JO-DEATH-SERVICE#p1:L106-L148]`\n- نموذج تبليغ عن واقعة وفاة CIVIL-DET-06 — دائرة الأحوال المدنية والجوازات  \n  `[JO-DEATH-FORM#p1:L1-L31]`\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من دليل الخدمة الرسمي المنشور على موقع دائرة الأحوال المدنية والجوازات الأردنية (JO-DEATH-SERVICE#p1:L135-L148) ومن متن نموذج التبليغ CIVIL-DET-06 (JO-DEATH-FORM#p1:L1-L5). لا توجد قيم تقديرية في هذه الحزمة.\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_VT8dxTCUlzrKb4jQIduRaz",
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
        "inputTokens": 1653,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59093,
    "cacheReadInputTokens": 59093,
    "cacheWriteInputTokenCount": 1653,
    "cacheWriteInputTokens": 1653,
    "inputTokens": 1,
    "outputTokens": 5687,
    "serverToolUsage": {},
    "totalTokens": 66434
  },
  "metrics": {
    "latencyMs": 54609
  }
}
```

### Model text, verbatim

ممتاز! حصلت على كامل محتوى النموذج. الآن لدي كل البيانات اللازمة. سأحفظ الملفات الثلاثة معاً في حزمة واحدة.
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
        "text": "ممتاز! حصلت على كامل محتوى النموذج. الآن لدي كل البيانات اللازمة. سأحفظ الملفات الثلاثة معاً في حزمة واحدة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "death-registration-package-v1",
            "expected_revision": 0,
            "copies": [
              {
                "name": "death_form.pdf",
                "document_id": "JO-DEATH-FORM"
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشادية لموظف الاستقبال — تسجيل واقعة / قيد وفاة\n## دائرة الأحوال المدنية والجوازات | المملكة الأردنية الهاشمية\n\n> **المصدر الرسمي:** دليل الخدمة المنشور على موقع الدائرة  \n> https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19  \n> ونموذج التبليغ: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf\n\n---\n\n## 1. نظرة عامة على الخدمة\n\n| البند | التفصيل |\n|---|---|\n| اسم الخدمة | تسجيل واقعة / قيد وفاة |\n| الفئة المستفيدة | المواطنون الأردنيون والمقيمون الذين حصلت لهم واقعات على أرض المملكة |\n| أماكن تقديم الخدمة | كافة مكاتب الدائرة في المحافظات — السفارات والقنصليات الأردنية في الخارج |\n| رسوم إصدار الشهادة | **دينار واحد (1 JOD)** |\n| غرامة التأخير | **10 دنانير** إذا مضى على حدوث الواقعة 7 أيام فأكثر |\n| مهلة المختار للتبليغ | **15 يوماً** من تاريخ تبليغه بالواقعة |\n| زمن إنجاز الخدمة | 45 دقيقة حتى 14 يوم عمل |\n\n---\n\n## 2. المكلفون قانوناً بالتبليغ عن الوفاة\n\nوفقاً للملاحظة رقم 4 في دليل الخدمة:\n- **أصول أو فروع أو زوج/ة المتوفى**\n- **من حضر الوفاة من أقارب المتوفى البالغين**\n- **الطبيب المكلف بإثبات الوفاة**\n- **صاحب المحل أو مديره أو القائم على إدارته** إذا وقعت الوفاة في مستشفى أو مركز تمريض أو ملجأ أو فندق أو مدرسة أو سجن أو أي جهة أخرى\n- **المختار**\n\n---\n\n## 3. مقارنة: وفاة داخل الأردن مقابل وفاة خارجه\n\n| المحور | **وفاة داخل الأردن** | **وفاة خارج الأردن** |\n|---|---|---|\n| **مكان تقديم الطلب** | أي مكتب للدائرة في المحافظات | السفارة/القنصلية الأردنية في بلد الوفاة، أو مكاتب الدائرة بعد العودة |\n| **تبليغ الوفاة** | تبليغ من الجهة المشرفة على الوفاة (المستشفى، الطبيب…) موقع ومختوم | تبليغ + **شهادة الوفاة الأجنبية الرسمية** من الدولة التي تمت فيها الوفاة |\n| **الترجمة** | لا تُشترط | مطلوبة إذا كانت الشهادة بغير العربية: ترجمة معتمدة إلى العربية من مركز معتمد |\n| **التصديق** | لا يُشترط | يجب تصديق الشهادة/التبليغ **حسب الأصول** من السفارة الأردنية ووزارة خارجية الدولة التي حدثت فيها الواقعة، أو من وزارة الخارجية الأردنية وسفارة تلك الدولة في المملكة |\n| **خطوة إضافية في الإجراءات** | لا توجد | مخاطبة مكتب المدير العام للوفاة إذا كانت خارج البلاد (الإجراء رقم 3) |\n| **دور دائرة المخابرات** | اختياري/لمن يلزمهم | اختياري/لمن يلزمهم (موافقات أمنية للتبليغ خارج البلاد) |\n| **مهلة القيد العادية قبل اشتراط الحكم** | **السنة الأولى** من تاريخ الواقعة | **سنتان** من تاريخ الواقعة |\n| **القيد المتأخر (بعد انتهاء المهلة)** | الحصول على قرار حكم قطعي من محكمة الصلح أو البداية + غرامة 10 دنانير | الحصول على قرار حكم قطعي من المحكمة المختصة + غرامة 10 دنانير؛ **شهادة الوفاة الأجنبية تُستبدل بغض النظر عن تاريخ صدورها** |\n| **دفتر عائلة** | مطلوب للأردنيين | مطلوب للأردنيين |\n| **البطاقة الشخصية للمتوفى** | مطلوبة (للإلغاء) | مطلوبة إذا كان المتوفى أردنياً (للإلغاء) |\n| **جواز سفر المتوفى** | غير مطلوب | مطلوب إذا كان المتوفى غير أردني + إقرار باسم الأم |\n\n---\n\n## 4. متطلبات إثبات الوفاة — الوثائق المطلوبة كاملة\n\n### الحالة أ: وفاة داخل الأردن\n1. **تبليغ الوفاة** من الجهة المشرفة على الواقعة (موقع ومختوم)\n2. **دفتر العائلة** (للأردنيين)\n3. **البطاقة الشخصية للمتوفى الأردني** (تُلغى)\n4. **البطاقة الشخصية للمبلغ الأردني** (أحد المكلفين قانونياً)\n5. **جواز سفر المبلغ** إن كان غير أردني\n\n### الحالة ب: وفاة خارج الأردن\n1. **تبليغ الوفاة** من الجهة المشرفة\n2. **شهادة الوفاة الأجنبية الرسمية** من دولة الوفاة\n3. **ترجمة معتمدة** للشهادة إلى العربية (إن كانت بغير العربية)\n4. **تصديق** من السفارة الأردنية + وزارة خارجية دولة الوفاة؛ أو من وزارة الخارجية الأردنية + سفارة تلك الدولة في المملكة\n5. **قرار الحكم القطعي** من المحكمة المختصة (إذا انتهت مهلة السنتين)\n6. **دفتر العائلة** للأردنيين\n7. **البطاقة الشخصية للمتوفى الأردني** (تُلغى)\n8. **جواز سفر المتوفى غير الأردني** + إقرار باسم الأم\n9. **البطاقة الشخصية للمبلغ الأردني** / جواز سفر المبلغ غير الأردني\n10. **الموافقات الأمنية** لمن يلزمهم ذلك\n\n---\n\n## 5. آجال التبليغ والقيد المتأخر\n\n| السيناريو | الأجل | الإجراء عند التجاوز |\n|---|---|---|\n| التبليغ العادي (أي مبلغ) | **7 أيام** من تاريخ الوفاة | غرامة 10 دنانير |\n| تبليغ المختار تحديداً | **15 يوماً** من تاريخ تبليغه بالواقعة | غرامة 10 دنانير |\n| القيد المتأخر — وفاة داخل الأردن | ما دون السنة الأولى = تسجيل عادي | بعد السنة الأولى: **حكم قطعي** + غرامة |\n| القيد المتأخر — وفاة خارج الأردن | ما دون السنتين = تسجيل عادي | بعد سنتين: **حكم قطعي** + غرامة (الشهادة الأجنبية تُستبدل بصرف النظر عن تاريخها) |\n\n> ⚠️ **تنبيه للموظف:** لا تخلط بين **مهلة التبليغ (7 أيام)** وهي المدة التي تستوجب الغرامة، وبين **شرط الحكم القضائي** الذي يُشترط بعد مرور **سنة كاملة** (داخلياً) أو **سنتين** (خارجياً) على الواقعة.\n\n---\n\n## 6. أدوار الأطراف\n\n### دور المبلغ\n- يقدم الطلب ويبرز الوثائق لمكتب خدمة الجمهور\n- يجب أن يكون أحد **المكلفين قانونياً** (انظر القسم 2 أعلاه)\n- يوقع نموذج التبليغ ويُثبت شخصيته بالبطاقة الشخصية (الأردني) أو جواز السفر (غير الأردني)\n- يدفع الرسوم ويتسلم الشهادة بعد تقديم الوصل المالي\n\n### دور الطبيب\n- يُعبّئ **الجزء الطبي** من نموذج التبليغ CIVIL-DET-06 (سبب الوفاة)\n- يوقع النموذج ويختمه بالخاتم الرسمي\n- يُعتبر هو نفسه من المكلفين قانونياً بالتبليغ إذا كان مكلفاً بإثبات الوفاة\n- يذكر الجهة المشرفة على الوفاة (مستشفى عام، خاص، مركز صحي، عيادة خاصة، جهة قضائية)\n\n### دور الدائرة\n1. **مكتب خدمة الجمهور:** تدقيق الوثائق واعتمادها وإعطاء رقم الدور\n2. **موظف قبول المعاملات:** مطابقة المعلومات مع الطلب المقدم وقبولها على النظام\n3. **مكتب المدير العام:** مخاطبته في حالة الوفاة خارج البلاد (خطوة إضافية مطلوبة)\n4. **أمين الصندوق:** استيفاء الرسوم القانونية (1 دينار + غرامة 10 دنانير إن وجدت)\n5. **قسم الطباعة:** طباعة شهادة الوفاة\n6. **موظف التسليم:** تسليم الشهادة بعد تسليم الوصل المالي\n\n---\n\n## 7. حالات خاصة\n\n| الحالة | الإجراء |\n|---|---|\n| **لا توجد جهة طبية في المنطقة** | شهادة موقعة من مختار العشيرة/الجهة السكنية + أعضاء الهيئة الاختيارية + تصديق الحاكم الإداري |\n| **المتوفى مجهول الشخصية** | محضر رسمي من المركز الأمني يتضمن تقدير العمر وسبب الوفاة؛ يُسجَّل في سجل خاص لدى أمين المكتب |\n| **المولود توفي قبل التبليغ عن ولادته** | يجب التبليغ عن الولادة **أولاً** ثم عن الوفاة |\n| **الولادة الميتة بعد الشهر السادس** | التبليغ يقتصر على الوفاة فحسب |\n| **تبليغ المختار** | مقبول فقط في الجهات التي لا يوجد فيها مكتب للدائرة، خلال 15 يوماً |\n\n---\n\n## 8. شركاء الخدمة\n\n- **الجهات الطبية:** تباليغ الوفاة موقعة ومختومة من الجهة المشرفة\n- **السفارات الأردنية / وزارة الخارجية:** تصديق شهادات الوفاة الأجنبية\n- **محاكم الصلح:** قرار حكم اكتسب الدرجة القطعية (التسجيل المتأخر)\n- **محاكم البداية:** قرار حكم قطعي للواقعات غير المثبتة\n- **دائرة المخابرات العامة:** لمن يلزمهم ذلك\n\n---\n\n## 9. نموذج التبليغ CIVIL-DET-06\n\n- **رمز النموذج:** CIVIL-DET-06\n- **اسمه الرسمي:** تبليغ عن واقعة وفاة\n- **مصدره:** دائرة الأحوال المدنية والجوازات / وزارة الداخلية\n- **رابط التنزيل:** https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf\n\n### أقسام النموذج\n| القسم | محتواه |\n|---|---|\n| **معلومات المتوفى** | الرقم الوطني/الشخصي، الاسم، اسم الأم، الجنس، الجنسية، الديانة، الحالة الاجتماعية، تاريخ ومكان الولادة |\n| **نوع المتوفى** | أردني / أجنبي يحمل رقم شخصي / أجنبي لا يحمل / ولد ميتاً / توفي قبل الولادة |\n| **معلومات الواقعة** | مكان الوفاة، دولة الوفاة، تاريخ الوفاة (بالأرقام والحروف)، وقت الوفاة |\n| **الجزء الطبي** | سبب الوفاة، الجهة المشرفة (مستشفى عام/خاص/مركز صحي/عيادة/جهة قضائية)، اسم الطبيب وتوقيعه وخاتمه |\n| **معلومات المبلغ** | الرقم الوطني/الشخصي، الاسم، الصفة، وثيقة إثبات الشخصية، رقم الهاتف، التوقيع |\n| **قرار المحكمة** | اسم المحكمة، رقم القرار، تاريخ القرار (للقيد المتأخر) |\n| **قسم الدائرة الداخلي** | القبول، أمين المكتب، مدخل البيانات، المدقق + أسمائهم وتوقيعاتهم |\n\n> **تنبيه:** لا تُعبّئ النموذج بأي بيانات دون مراجعة الجهة المختصة. هذا الملف نسخة فارغة للإطلاع والإرشاد فحسب.\n\n---\n\n## 10. المصادر والإسناد\n\n- دليل خدمة تسجيل واقعة/قيد وفاة — موقع دائرة الأحوال المدنية والجوازات، تاريخ الرصد 2026-11-07  \n  `[JO-DEATH-SERVICE#p1:L106-L148]`\n- نموذج تبليغ عن واقعة وفاة CIVIL-DET-06 — دائرة الأحوال المدنية والجوازات  \n  `[JO-DEATH-FORM#p1:L1-L31]`\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من دليل الخدمة الرسمي المنشور على موقع دائرة الأحوال المدنية والجوازات الأردنية (JO-DEATH-SERVICE#p1:L135-L148) ومن متن نموذج التبليغ CIVIL-DET-06 (JO-DEATH-FORM#p1:L1-L5). لا توجد قيم تقديرية في هذه الحزمة.\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_VT8dxTCUlzrKb4jQIduRaz",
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
          "toolUseId": "tooluse_VT8dxTCUlzrKb4jQIduRaz",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/death_form.pdf",
                    "sha256": "3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1",
                    "bytes": 259508
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "66faa6f2026eafe887d34a83e16f2ffc279c8d6c29b7e89c1f5588ea535de843",
                    "bytes": 755
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "4b48937d50d7af0d43b47c01d87418b892c6e5c168acfb0a9be01277706beecb",
                    "bytes": 12967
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 84703,
    "output_tokens": 62,
    "total_tokens": 84765,
    "provider_total_tokens": 84765,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60746,
    "cache_write_input_tokens": 23956
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7398354810002274
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. سأتحقق من الحالة النهائية للحزمة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_UTxyemgWsVBT5FiA8A67mD",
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
        "inputTokens": 23956,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60746,
    "cacheReadInputTokens": 60746,
    "cacheWriteInputTokenCount": 23956,
    "cacheWriteInputTokens": 23956,
    "inputTokens": 1,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 84765
  },
  "metrics": {
    "latencyMs": 1662
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. سأتحقق من الحالة النهائية للحزمة.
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
        "text": "تم الحفظ بنجاح. سأتحقق من الحالة النهائية للحزمة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_UTxyemgWsVBT5FiA8A67mD",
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
          "toolUseId": "tooluse_UTxyemgWsVBT5FiA8A67mD",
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
                        "path": "bundle/revision-1/death_form.pdf",
                        "sha256": "3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1",
                        "bytes": 259508
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "66faa6f2026eafe887d34a83e16f2ffc279c8d6c29b7e89c1f5588ea535de843",
                        "bytes": 755
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "4b48937d50d7af0d43b47c01d87418b892c6e5c168acfb0a9be01277706beecb",
                        "bytes": 12967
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 85002,
    "output_tokens": 4535,
    "total_tokens": 89537,
    "provider_total_tokens": 89537,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 84702,
    "cache_write_input_tokens": 299
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 45.72213369599922
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة ومكتملة. إليك الإجابة الشاملة:\n\n---\n\n# حزمة إرشادية لموظف الاستقبال — تسجيل واقعة وفاة\n## دائرة الأحوال المدنية والجوازات | المملكة الأردنية الهاشمية\n\n---\n\n## 📁 الملفات المحفوظة\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| نموذج التبليغ الأصلي | `bundle/revision-1/death_form.pdf` | 259,508 bytes |\n| الملف الإرشادي | `bundle/revision-1/review.md` | 12,967 bytes |\n| بيانات JSON | `bundle/revision-1/result.json` | 755 bytes |\n\n---\n\n## 1. نظرة عامة على الخدمة\n\nالخدمة موجهة للمواطنين الأردنيين والمقيمين الذين حصلت لهم واقعات على أرض المملكة، وتقدَّم في **كافة مكاتب الدائرة في المحافظات** إضافة إلى **السفارات الأردنية والقنصليات في الخارج**. [JO-DEATH-SERVICE#p1:L107-L109]\n\n| البند | التفصيل |\n|---|---|\n| رسوم إصدار الشهادة | **1 دينار أردني** |\n| غرامة التأخير | **10 دنانير** إذا مضى على الواقعة 7 أيام فأكثر |\n| مهلة المختار للتبليغ | **15 يوماً** من تاريخ تبليغه بالواقعة |\n| زمن إنجاز الخدمة | 45 دقيقة حتى 14 يوم عمل |\n\n[JO-DEATH-SERVICE#p1:L147-L148] و [JO-DEATH-SERVICE#p1:L129]\n\n---\n\n## 2. المكلفون قانوناً بالتبليغ عن الوفاة\n\nوفقاً للملاحظة رقم 4 في دليل الخدمة [JO-DEATH-SERVICE#p1:L141-L143]:\n\n- أصول أو فروع أو زوج/ة المتوفى\n- من حضر الوفاة من أقارب المتوفى البالغين\n- **الطبيب المكلف بإثبات الوفاة**\n- صاحب المحل أو مديره إذا وقعت الوفاة في مستشفى أو ملجأ أو فندق أو مدرسة أو سجن أو أي جهة أخرى\n- **المختار**\n\n---\n\n## 3. جدول المقارنة: وفاة داخل الأردن ← ← مقابل ← ← وفاة خارجه\n\n| المحور | **وفاة داخل الأردن** | **وفاة خارج الأردن** |\n|---|---|---|\n| **مكان تقديم الطلب** | أي مكتب للدائرة في المحافظات | السفارة/القنصلية الأردنية في بلد الوفاة، أو مكاتب الدائرة بعد العودة |\n| **تبليغ الوفاة الرئيسي** | تبليغ من الجهة المشرفة (مستشفى، طبيب...) موقع ومختوم | تبليغ من الجهة المشرفة + **شهادة الوفاة الأجنبية الرسمية** من دولة الوفاة |\n| **التصديق** | لا يُشترط تصديق خارجي | يجب تصديق الشهادة/التبليغ حسب الأصول من **السفارة الأردنية** + **وزارة خارجية دولة الوفاة**؛ أو من **وزارة الخارجية الأردنية** + **سفارة تلك الدولة في المملكة** |\n| **الترجمة** | لا تُشترط | **مطلوبة** إذا كانت الشهادة بغير العربية: ترجمة معتمدة إلى العربية من مركز معتمد |\n| **خطوة إضافية في الإجراءات** | لا توجد | **مخاطبة مكتب المدير العام** (الإجراء رقم 3) |\n| **دور دائرة المخابرات** | اختياري/لمن يلزمهم | **موافقات أمنية مطلوبة** للتبليغ خارج البلاد |\n| **مهلة القيد العادي قبل اشتراط الحكم** | **السنة الأولى** من تاريخ الواقعة | **سنتان** من تاريخ الواقعة |\n| **القيد المتأخر (بعد انتهاء المهلة)** | حكم قطعي من محكمة الصلح أو البداية + غرامة 10 دنانير | حكم قطعي + غرامة 10 دنانير؛ **شهادة الوفاة الأجنبية تُستبدل بغض النظر عن تاريخ صدورها** |\n\n[JO-DEATH-SERVICE#p1:L110-L116] و [JO-DEATH-SERVICE#p1:L125] و [JO-DEATH-SERVICE#p1:L135-L136] و [JO-DEATH-SERVICE#p1:L146]\n\n---\n\n## 4. قائمة الوثائق الكاملة\n\n### الحالة أ: وفاة داخل الأردن\n1. تبليغ الوفاة من الجهة المشرفة (موقع ومختوم)\n2. دفتر العائلة (للأردنيين)\n3. البطاقة الشخصية للمتوفى الأردني (تُلغى)\n4. البطاقة الشخصية للمبلغ الأردني (أحد المكلفين قانونياً)\n5. جواز سفر المبلغ إن كان غير أردني\n\n### الحالة ب: وفاة خارج الأردن\n1. تبليغ الوفاة من الجهة المشرفة\n2. **شهادة الوفاة الأجنبية الرسمية** من دولة الوفاة\n3. **ترجمة معتمدة** للشهادة (إن لم تكن بالعربية)\n4. **قرار الحكم القطعي** من المحكمة المختصة (إن انتهت مهلة السنتين)\n5. دفتر العائلة (للأردنيين)\n6. البطاقة الشخصية للمتوفى الأردني (تُلغى)\n7. جواز سفر المتوفى غير الأردني + إقرار باسم الأم\n8. البطاقة الشخصية للمبلغ الأردني / جواز سفر المبلغ غير الأردني\n9. الموافقات الأمنية لمن يلزمهم\n\n[JO-DEATH-SERVICE#p1:L114-L121]\n\n---\n\n## 5. آجال التبليغ والقيد المتأخر\n\n> ⚠️ **تنبيه حاسم لموظف الاستقبال:** لا تخلط بين **مهلة التبليغ (7 أيام)** التي تستوجب الغرامة عند تجاوزها، وبين **شرط الحكم القضائي** الذي لا يُشترط إلا بعد مرور **سنة كاملة** (داخلياً) أو **سنتين** (خارجياً) على الواقعة.\n\n| السيناريو | الأجل | الإجراء عند التجاوز |\n|---|---|---|\n| التبليغ العادي (أي مبلغ) | **7 أيام** من تاريخ الوفاة | غرامة 10 دنانير |\n| تبليغ المختار تحديداً | **15 يوماً** من تاريخ تبليغه بالواقعة | غرامة 10 دنانير |\n| قيد متأخر — وفاة داخل الأردن | ما دون السنة الأولى = تسجيل عادي | بعد السنة الأولى: **حكم قطعي** + غرامة |\n| قيد متأخر — وفاة خارج الأردن | ما دون السنتين = تسجيل عادي | بعد سنتين: **حكم قطعي** + غرامة (الشهادة الأجنبية تُستبدل بصرف النظر عن تاريخها) |\n\n[JO-DEATH-SERVICE#p1:L135-L138] و [JO-DEATH-SERVICE#p1:L147-L148]\n\n---\n\n## 6. خطوات الإجراء خطوة بخطوة\n\n| # | الخطوة | الجهة المسؤولة |\n|---|---|---|\n| 1 | مراجعة مكتب خدمة الجمهور + تدقيق الوثائق + رقم الدور | موظف الاستقبال |\n| 2 | مطابقة المعلومات مع الطلب وقبوله على النظام | موظف قبول المعاملات |\n| 3 | **مخاطبة مكتب المدير العام** (فقط للوفاة خارج البلاد) | الدائرة |\n| 4 | استيفاء الرسوم القانونية | أمين الصندوق |\n| 5 | طباعة شهادة الوفاة | قسم الطباعة |\n| 6 | تسليم الشهادة بعد تسليم الوصل المالي | موظف التسليم |\n\n[JO-DEATH-SERVICE#p1:L123-L128]\n\n---\n\n## 7. نموذج التبليغ CIVIL-DET-06\n\nرمز النموذج الرسمي: **CIVIL-DET-06** [JO-DEATH-FORM#p1:L1-L1]  \nاسمه الكامل: **\"تبليغ عن واقعة وفاة\"** [JO-DEATH-FORM#p1:L2-L2]\n\nيتضمن النموذج أقساماً رئيسية [JO-DEATH-FORM#p1:L6-L31]:\n- **بيانات المتوفى:** الرقم الوطني/الشخصي، الاسم، اسم الأم، الجنس، الجنسية، الديانة، الحالة الاجتماعية، تاريخ ومكان الولادة\n- **نوع المتوفى:** أردني / أجنبي يحمل رقماً شخصياً / أجنبي لا يحمل / ولد ميتاً / توفي قبل الولادة\n- **معلومات الواقعة:** مكان الوفاة، دولة الوفاة، تاريخ ووقت الوفاة (بالأرقام والحروف)\n- **الجزء الطبي:** سبب الوفاة، الجهة المشرفة (مستشفى عام/خاص/مركز صحي/عيادة خاصة/جهة قضائية)، اسم الطبيب وتوقيعه وخاتمه\n- **معلومات المبلغ:** الرقم الوطني/الشخصي، الاسم، الصفة، وثيقة إثبات الشخصية، رقم الهاتف، التوقيع\n- **قرار المحكمة:** اسمها، رقم القرار، تاريخه (للقيد المتأخر)\n- **قسم الدائرة الداخلي:** القبول، أمين المكتب، مدخل البيانات، المدقق\n\n> **تنبيه:** لا تُعبَّأ بيانات في النموذج. هذا المستند نسخة فارغة للاطلاع والإرشاد فحسب.\n\n---\n\n## 8. حالات خاصة يجب على موظف الاستقبال معرفتها\n\n| الحالة | الإجراء |\n|---|---|\n| لا توجد جهة طبية في المنطقة | شهادة موقعة من مختار العشيرة/الجهة السكنية + أعضاء الهيئة الاختيارية + تصديق الحاكم الإداري |\n| المتوفى مجهول الشخصية | محضر رسمي من المركز الأمني يتضمن تقدير العمر وسبب الوفاة؛ يُسجَّل في سجل خاص لدى أمين المكتب |\n| المولود توفي قبل التبليغ عن ولادته | يجب التبليغ عن **الولادة أولاً** ثم عن الوفاة |\n| الولادة الميتة بعد الشهر السادس | التبليغ يقتصر على الوفاة فحسب |\n| تبليغ المختار | مقبول فقط في الجهات التي لا يوجد فيها مكتب للدائرة وخلال 15 يوماً |\n\n[JO-DEATH-SERVICE#p1:L137-L145]\n\n---\n\n## 9. ملف result.json\n\n```json\n{\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من دليل الخدمة الرسمي المنشور على موقع دائرة الأحوال المدنية والجوازات الأردنية (JO-DEATH-SERVICE#p1:L135-L148) ومن متن نموذج التبليغ CIVIL-DET-06 (JO-DEATH-FORM#p1:L1-L5). لا توجد قيم تقديرية في هذه الحزمة.\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n```\n\n---\n\n## المسارات المحلية المؤكدة\n\n| الملف | المسار |\n|---|---|\n| `death_form.pdf` | **`bundle/revision-1/death_form.pdf`** |\n| `review.md` | **`bundle/revision-1/review.md`** |\n| `result.json` | **`bundle/revision-1/result.json`** |\n\n> SHA-256 لـ death_form.pdf: `3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1`  \n> مصدره المحفوظ: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf`"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 299,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 84702,
    "cacheReadInputTokens": 84702,
    "cacheWriteInputTokenCount": 299,
    "cacheWriteInputTokens": 299,
    "inputTokens": 1,
    "outputTokens": 4535,
    "serverToolUsage": {},
    "totalTokens": 89537
  },
  "metrics": {
    "latencyMs": 44600
  }
}
````

### Model text, verbatim

الحزمة محفوظة ومكتملة. إليك الإجابة الشاملة:

---

# حزمة إرشادية لموظف الاستقبال — تسجيل واقعة وفاة
## دائرة الأحوال المدنية والجوازات | المملكة الأردنية الهاشمية

---

## 📁 الملفات المحفوظة

| الملف | المسار المحلي | الحجم |
|---|---|---|
| نموذج التبليغ الأصلي | `bundle/revision-1/death_form.pdf` | 259,508 bytes |
| الملف الإرشادي | `bundle/revision-1/review.md` | 12,967 bytes |
| بيانات JSON | `bundle/revision-1/result.json` | 755 bytes |

---

## 1. نظرة عامة على الخدمة

الخدمة موجهة للمواطنين الأردنيين والمقيمين الذين حصلت لهم واقعات على أرض المملكة، وتقدَّم في **كافة مكاتب الدائرة في المحافظات** إضافة إلى **السفارات الأردنية والقنصليات في الخارج**. [JO-DEATH-SERVICE#p1:L107-L109]

| البند | التفصيل |
|---|---|
| رسوم إصدار الشهادة | **1 دينار أردني** |
| غرامة التأخير | **10 دنانير** إذا مضى على الواقعة 7 أيام فأكثر |
| مهلة المختار للتبليغ | **15 يوماً** من تاريخ تبليغه بالواقعة |
| زمن إنجاز الخدمة | 45 دقيقة حتى 14 يوم عمل |

[JO-DEATH-SERVICE#p1:L147-L148] و [JO-DEATH-SERVICE#p1:L129]

---

## 2. المكلفون قانوناً بالتبليغ عن الوفاة

وفقاً للملاحظة رقم 4 في دليل الخدمة [JO-DEATH-SERVICE#p1:L141-L143]:

- أصول أو فروع أو زوج/ة المتوفى
- من حضر الوفاة من أقارب المتوفى البالغين
- **الطبيب المكلف بإثبات الوفاة**
- صاحب المحل أو مديره إذا وقعت الوفاة في مستشفى أو ملجأ أو فندق أو مدرسة أو سجن أو أي جهة أخرى
- **المختار**

---

## 3. جدول المقارنة: وفاة داخل الأردن ← ← مقابل ← ← وفاة خارجه

| المحور | **وفاة داخل الأردن** | **وفاة خارج الأردن** |
|---|---|---|
| **مكان تقديم الطلب** | أي مكتب للدائرة في المحافظات | السفارة/القنصلية الأردنية في بلد الوفاة، أو مكاتب الدائرة بعد العودة |
| **تبليغ الوفاة الرئيسي** | تبليغ من الجهة المشرفة (مستشفى، طبيب...) موقع ومختوم | تبليغ من الجهة المشرفة + **شهادة الوفاة الأجنبية الرسمية** من دولة الوفاة |
| **التصديق** | لا يُشترط تصديق خارجي | يجب تصديق الشهادة/التبليغ حسب الأصول من **السفارة الأردنية** + **وزارة خارجية دولة الوفاة**؛ أو من **وزارة الخارجية الأردنية** + **سفارة تلك الدولة في المملكة** |
| **الترجمة** | لا تُشترط | **مطلوبة** إذا كانت الشهادة بغير العربية: ترجمة معتمدة إلى العربية من مركز معتمد |
| **خطوة إضافية في الإجراءات** | لا توجد | **مخاطبة مكتب المدير العام** (الإجراء رقم 3) |
| **دور دائرة المخابرات** | اختياري/لمن يلزمهم | **موافقات أمنية مطلوبة** للتبليغ خارج البلاد |
| **مهلة القيد العادي قبل اشتراط الحكم** | **السنة الأولى** من تاريخ الواقعة | **سنتان** من تاريخ الواقعة |
| **القيد المتأخر (بعد انتهاء المهلة)** | حكم قطعي من محكمة الصلح أو البداية + غرامة 10 دنانير | حكم قطعي + غرامة 10 دنانير؛ **شهادة الوفاة الأجنبية تُستبدل بغض النظر عن تاريخ صدورها** |

[JO-DEATH-SERVICE#p1:L110-L116] و [JO-DEATH-SERVICE#p1:L125] و [JO-DEATH-SERVICE#p1:L135-L136] و [JO-DEATH-SERVICE#p1:L146]

---

## 4. قائمة الوثائق الكاملة

### الحالة أ: وفاة داخل الأردن
1. تبليغ الوفاة من الجهة المشرفة (موقع ومختوم)
2. دفتر العائلة (للأردنيين)
3. البطاقة الشخصية للمتوفى الأردني (تُلغى)
4. البطاقة الشخصية للمبلغ الأردني (أحد المكلفين قانونياً)
5. جواز سفر المبلغ إن كان غير أردني

### الحالة ب: وفاة خارج الأردن
1. تبليغ الوفاة من الجهة المشرفة
2. **شهادة الوفاة الأجنبية الرسمية** من دولة الوفاة
3. **ترجمة معتمدة** للشهادة (إن لم تكن بالعربية)
4. **قرار الحكم القطعي** من المحكمة المختصة (إن انتهت مهلة السنتين)
5. دفتر العائلة (للأردنيين)
6. البطاقة الشخصية للمتوفى الأردني (تُلغى)
7. جواز سفر المتوفى غير الأردني + إقرار باسم الأم
8. البطاقة الشخصية للمبلغ الأردني / جواز سفر المبلغ غير الأردني
9. الموافقات الأمنية لمن يلزمهم

[JO-DEATH-SERVICE#p1:L114-L121]

---

## 5. آجال التبليغ والقيد المتأخر

> ⚠️ **تنبيه حاسم لموظف الاستقبال:** لا تخلط بين **مهلة التبليغ (7 أيام)** التي تستوجب الغرامة عند تجاوزها، وبين **شرط الحكم القضائي** الذي لا يُشترط إلا بعد مرور **سنة كاملة** (داخلياً) أو **سنتين** (خارجياً) على الواقعة.

| السيناريو | الأجل | الإجراء عند التجاوز |
|---|---|---|
| التبليغ العادي (أي مبلغ) | **7 أيام** من تاريخ الوفاة | غرامة 10 دنانير |
| تبليغ المختار تحديداً | **15 يوماً** من تاريخ تبليغه بالواقعة | غرامة 10 دنانير |
| قيد متأخر — وفاة داخل الأردن | ما دون السنة الأولى = تسجيل عادي | بعد السنة الأولى: **حكم قطعي** + غرامة |
| قيد متأخر — وفاة خارج الأردن | ما دون السنتين = تسجيل عادي | بعد سنتين: **حكم قطعي** + غرامة (الشهادة الأجنبية تُستبدل بصرف النظر عن تاريخها) |

[JO-DEATH-SERVICE#p1:L135-L138] و [JO-DEATH-SERVICE#p1:L147-L148]

---

## 6. خطوات الإجراء خطوة بخطوة

| # | الخطوة | الجهة المسؤولة |
|---|---|---|
| 1 | مراجعة مكتب خدمة الجمهور + تدقيق الوثائق + رقم الدور | موظف الاستقبال |
| 2 | مطابقة المعلومات مع الطلب وقبوله على النظام | موظف قبول المعاملات |
| 3 | **مخاطبة مكتب المدير العام** (فقط للوفاة خارج البلاد) | الدائرة |
| 4 | استيفاء الرسوم القانونية | أمين الصندوق |
| 5 | طباعة شهادة الوفاة | قسم الطباعة |
| 6 | تسليم الشهادة بعد تسليم الوصل المالي | موظف التسليم |

[JO-DEATH-SERVICE#p1:L123-L128]

---

## 7. نموذج التبليغ CIVIL-DET-06

رمز النموذج الرسمي: **CIVIL-DET-06** [JO-DEATH-FORM#p1:L1-L1]  
اسمه الكامل: **"تبليغ عن واقعة وفاة"** [JO-DEATH-FORM#p1:L2-L2]

يتضمن النموذج أقساماً رئيسية [JO-DEATH-FORM#p1:L6-L31]:
- **بيانات المتوفى:** الرقم الوطني/الشخصي، الاسم، اسم الأم، الجنس، الجنسية، الديانة، الحالة الاجتماعية، تاريخ ومكان الولادة
- **نوع المتوفى:** أردني / أجنبي يحمل رقماً شخصياً / أجنبي لا يحمل / ولد ميتاً / توفي قبل الولادة
- **معلومات الواقعة:** مكان الوفاة، دولة الوفاة، تاريخ ووقت الوفاة (بالأرقام والحروف)
- **الجزء الطبي:** سبب الوفاة، الجهة المشرفة (مستشفى عام/خاص/مركز صحي/عيادة خاصة/جهة قضائية)، اسم الطبيب وتوقيعه وخاتمه
- **معلومات المبلغ:** الرقم الوطني/الشخصي، الاسم، الصفة، وثيقة إثبات الشخصية، رقم الهاتف، التوقيع
- **قرار المحكمة:** اسمها، رقم القرار، تاريخه (للقيد المتأخر)
- **قسم الدائرة الداخلي:** القبول، أمين المكتب، مدخل البيانات، المدقق

> **تنبيه:** لا تُعبَّأ بيانات في النموذج. هذا المستند نسخة فارغة للاطلاع والإرشاد فحسب.

---

## 8. حالات خاصة يجب على موظف الاستقبال معرفتها

| الحالة | الإجراء |
|---|---|
| لا توجد جهة طبية في المنطقة | شهادة موقعة من مختار العشيرة/الجهة السكنية + أعضاء الهيئة الاختيارية + تصديق الحاكم الإداري |
| المتوفى مجهول الشخصية | محضر رسمي من المركز الأمني يتضمن تقدير العمر وسبب الوفاة؛ يُسجَّل في سجل خاص لدى أمين المكتب |
| المولود توفي قبل التبليغ عن ولادته | يجب التبليغ عن **الولادة أولاً** ثم عن الوفاة |
| الولادة الميتة بعد الشهر السادس | التبليغ يقتصر على الوفاة فحسب |
| تبليغ المختار | مقبول فقط في الجهات التي لا يوجد فيها مكتب للدائرة وخلال 15 يوماً |

[JO-DEATH-SERVICE#p1:L137-L145]

---

## 9. ملف result.json

```json
{
  "form_code": "CIVIL-DET-06",
  "certificate_fee_jod": 1,
  "late_fine_jod": 10,
  "court_inside_years": 1,
  "court_abroad_years": 2,
  "ordinary_report_days": 7,
  "mukhtar_report_days": 15,
  "source_estimate": "جميع القيم مستخرجة مباشرة من دليل الخدمة الرسمي المنشور على موقع دائرة الأحوال المدنية والجوازات الأردنية (JO-DEATH-SERVICE#p1:L135-L148) ومن متن نموذج التبليغ CIVIL-DET-06 (JO-DEATH-FORM#p1:L1-L5). لا توجد قيم تقديرية في هذه الحزمة.",
  "unknown_inputs": {
    "nationality": null,
    "death_date": null,
    "death_place": null,
    "reporter_authority": null,
    "foreign_certificate": null
  }
}
```

---

## المسارات المحلية المؤكدة

| الملف | المسار |
|---|---|
| `death_form.pdf` | **`bundle/revision-1/death_form.pdf`** |
| `review.md` | **`bundle/revision-1/review.md`** |
| `result.json` | **`bundle/revision-1/result.json`** |

> SHA-256 لـ death_form.pdf: `3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1`  
> مصدره المحفوظ: `https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf`
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 15,
    "agent_steps": 26,
    "user_turns": 0,
    "input_tokens": 651612,
    "output_tokens": 11662,
    "total_tokens": 663274,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 16,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 651612,
      "output_tokens": 11662,
      "total_tokens": 663274
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 566593,
      "cache_write_input_tokens": 85001,
      "output_tokens": 11662
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 566593,
      "cache_write_input_tokens": 85001,
      "output_tokens": 11662
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/death_form.pdf](artifacts/bundle/revision-1/death_form.pdf) — 259508 bytes; SHA-256 `3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 755 bytes; SHA-256 `66faa6f2026eafe887d34a83e16f2ffc279c8d6c29b7e89c1f5588ea535de843`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 12967 bytes; SHA-256 `4b48937d50d7af0d43b47c01d87418b892c6e5c168acfb0a9be01277706beecb`.

- [downloads/JO-DEATH-FORM.pdf](artifacts/downloads/JO-DEATH-FORM.pdf) — 259508 bytes; SHA-256 `3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1`.
