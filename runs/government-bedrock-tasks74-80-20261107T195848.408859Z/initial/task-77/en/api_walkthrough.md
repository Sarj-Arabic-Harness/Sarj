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
    "id": "tools-en",
    "interface_id": "government-interactive-workspace",
    "tool_language": "en",
    "error_message_language": "en",
    "tools_sha256": "14637b0fb028749c60d623b35787a93ba891766d771790e04129a4133f61d709",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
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
        "description": "Read any sequential line span from any page of a retained document. Every represented line is available, including covers, other procedures, tables and form labels. Omitted page/start_line mean 1 and omitted max_lines means 80; at most 120 lines per call. Continue with next_line or select another page. Text is the frozen extraction of the original resource; extraction labels preserve uncertainty. No answer-specific passages are selected. Notation examples describe syntax and are not evidence references; use actual document identifiers and observed numeric page/line coordinates for evidence. The source must first be visited or downloaded with the browser.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Retained resource URL; the document title identifies its origin. Returning the URL makes no live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of addressable pages; a full HTML body or UTF-8 artifact is one page, and a workbook sheet is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "document_id": {
                "type": "string",
                "minLength": 1,
                "maxLength": 100,
                "description": "Retained-document identifier from the catalogue."
              },
              "page": {
                "type": "integer",
                "minimum": 1,
                "description": "Page to read, starting at 1; omitted means 1."
              },
              "start_line": {
                "type": "integer",
                "minimum": 1,
                "description": "First line to read, starting at 1; omitted means 1."
              },
              "max_lines": {
                "type": "integer",
                "minimum": 1,
                "maximum": 120,
                "description": "Maximum sequential lines; omitted means 80, maximum 120."
              }
            },
            "required": [
              "document_id"
            ],
            "additionalProperties": false,
            "description": "Choose a document, page and arbitrary starting line."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_workspace",
        "description": "Read committed bundle metadata and optionally the full content of one text file. No state change. Every historical revision remains available.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"description\":\"Current revision; initially zero.\",\"minimum\":0},\"versions\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"description\":\"Committed revision.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"Actual revision directory.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"Actual relative path.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 of exact saved bytes.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"Byte count.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"Saved file.\"},\"description\":\"All files in this immutable revision.\"}},\"required\":[\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"One immutable bundle.\"},\"description\":\"All committed revisions in order.\"},\"path\":{\"type\":[\"string\",\"null\"],\"description\":\"Requested path or null.\"},\"content\":{\"type\":[\"string\",\"null\"],\"description\":\"Full UTF-8 text or null.\"}},\"required\":[\"revision\",\"versions\",\"path\",\"content\"],\"additionalProperties\":false,\"description\":\"Actual local state; never a government application status.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "path": {
                "type": [
                  "string",
                  "null"
                ],
                "description": "Optional exact committed path; omitted/null lists versions. Text files return full content, XLSX and copied binary files return null content."
              }
            },
            "required": [],
            "additionalProperties": false,
            "description": "Inspect actual workspace."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "save_bundle",
        "description": "Atomically save a complete local bundle as a new immutable revision, preserving prior revisions. New revisions contain exactly the supplied files. No government submission. Same key and identical arguments return the original receipt, even after a later revision; a changed payload with that key or a stale expected revision is rejected. An outcome_unknown response neither confirms nor denies a commit. Use read_workspace or an identical retry to resolve it. Storage does not judge answers, citations or administrative validity.\n\nOperation effect: write\n\nResult schema (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"Confirmed local save.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"Committed revision.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"Actual revision directory.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"Actual relative path.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 of exact saved bytes.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"Byte count.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"Saved file.\"},\"description\":\"All files in this immutable revision.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"Confirmed local receipt.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"Commit outcome is unconfirmed; inspect state or retry identical arguments.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"Uncertain response.\"}],\"description\":\"Actual save result.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "request_id": {
                "type": "string",
                "description": "Stable nonblank operation key; retry identical arguments to avoid duplicates.",
                "minLength": 1,
                "maxLength": 80
              },
              "expected_revision": {
                "type": "integer",
                "description": "Current revision for a new commit; starts at 0.",
                "minimum": 0
              },
              "texts": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {
                      "type": "string",
                      "description": "Distinct flat ASCII filename ending .md, .txt, .json or .csv."
                    },
                    "content": {
                      "type": "string",
                      "description": "Exact UTF-8 content, up to 100000 characters; correctness is not checked by storage.",
                      "maxLength": 100000
                    }
                  },
                  "required": [
                    "name",
                    "content"
                  ],
                  "additionalProperties": false,
                  "description": "Text file."
                },
                "description": "Complete text-file set for this revision; use [] if none.",
                "maxItems": 10
              },
              "copies": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {
                      "type": "string",
                      "description": "Distinct flat ASCII filename with the same extension as the original."
                    },
                    "document_id": {
                      "type": "string",
                      "description": "Original retained document to copy byte-for-byte."
                    }
                  },
                  "required": [
                    "name",
                    "document_id"
                  ],
                  "additionalProperties": false,
                  "description": "Original copy."
                },
                "description": "Optional exact original files; use [] if none.",
                "maxItems": 10
              },
              "workbooks": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {
                      "type": "string",
                      "description": "Distinct flat ASCII .xlsx output filename."
                    },
                    "document_id": {
                      "type": "string",
                      "description": "Retained original XLSX template document ID."
                    },
                    "edits": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "sheet": {
                            "type": "string",
                            "description": "Exact worksheet name."
                          },
                          "cell": {
                            "type": "string",
                            "description": "Uppercase A1 address."
                          },
                          "value": {
                            "type": [
                              "string",
                              "number",
                              "null"
                            ],
                            "description": "Literal value; null clears content. Strings retain leading zeroes and are never formulas."
                          }
                        },
                        "required": [
                          "sheet",
                          "cell",
                          "value"
                        ],
                        "additionalProperties": false,
                        "description": "One caller-selected cell assignment."
                      },
                      "description": "Literal cell edits; all unedited ZIP members are retained byte-for-byte. No duplicate cell assignments.",
                      "maxItems": 1200
                    }
                  },
                  "required": [
                    "name",
                    "document_id",
                    "edits"
                  ],
                  "additionalProperties": false,
                  "description": "Actual original workbook with caller-selected edits."
                },
                "description": "Optional workbook outputs; use [] if none.",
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
            "description": "Atomic complete bundle, at most 20 MB. All arrays are required, even if empty."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "browser_open",
        "description": "Open a retained entrypoint or previously observed HTML link in Chromium. Static original HTML is rendered with scripts and external assets disabled; there is no live government backend. Returns DOM text and paginated links. A failed/unretained destination yields an error, never generated content.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "url": {
                "type": "string",
                "description": "Exact public URL."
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
        "description": "Inspect the current DOM. Optionally filter link text, label or URL by a literal substring; offset/limit paginate matches. Link refs belong to this page. Text is bounded to 12000 characters; read_document supplies complete mechanical lines after visiting/downloading its source.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
                "description": "Literal case-insensitive link filter."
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
        "description": "Click an observed HTML link by its current DOM ref. Links opening new tabs are directed to this tab. Only retained destinations are available.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"url\":{\"type\":\"string\"},\"title\":{\"type\":\"string\"},\"document_id\":{\"type\":\"string\"},\"links\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"ref\":{\"type\":\"string\"},\"text\":{\"type\":\"string\"},\"url\":{\"type\":\"string\"},\"label\":{\"type\":[\"string\",\"null\"]},\"visible\":{\"type\":\"boolean\"}},\"required\":[\"ref\",\"text\",\"url\",\"label\",\"visible\"],\"additionalProperties\":false}},\"total_links\":{\"type\":\"integer\"},\"query\":{\"type\":\"string\"},\"next_offset\":{\"type\":[\"integer\",\"null\"]},\"text\":{\"type\":\"string\"},\"text_truncated\":{\"type\":\"boolean\"},\"mode\":{\"type\":\"string\"}},\"required\":[\"url\",\"title\",\"document_id\",\"links\",\"total_links\",\"query\",\"next_offset\",\"text\",\"text_truncated\",\"mode\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "ref": {
                "type": "string",
                "description": "Observed DOM link ref."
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
        "description": "Download an observed file link through Chromium into the local workspace. The returned bytes are checked against the complete original. Then read_document may read it, and save_bundle may copy it.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\"},\"path\":{\"type\":\"string\"},\"sha256\":{\"type\":\"string\"},\"bytes\":{\"type\":\"integer\"},\"url\":{\"type\":\"string\"}},\"required\":[\"document_id\",\"path\",\"sha256\",\"bytes\",\"url\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "ref": {
                "type": "string",
                "description": "Observed file link ref."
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
    "input_tokens": 7361,
    "output_tokens": 117,
    "total_tokens": 7478,
    "provider_total_tokens": 7478,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 6602,
    "cache_write_input_tokens": 756
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6081170719999136
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفتح صفحة مطوري الأنظمة للبحث عن معيار المتطلبات الأمنية."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/default.aspx"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_jYOZZl46W98wowkcs0IGYS",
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
    "cacheReadInputTokenCount": 6602,
    "cacheReadInputTokens": 6602,
    "cacheWriteInputTokenCount": 756,
    "cacheWriteInputTokens": 756,
    "inputTokens": 3,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 7478
  },
  "metrics": {
    "latencyMs": 1332
  }
}
```

### Model text, verbatim

سأبدأ بفتح صفحة مطوري الأنظمة للبحث عن معيار المتطلبات الأمنية.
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
        "text": "سأبدأ بفتح صفحة مطوري الأنظمة للبحث عن معيار المتطلبات الأمنية."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Pages/default.aspx"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_jYOZZl46W98wowkcs0IGYS",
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
          "toolUseId": "tooluse_jYOZZl46W98wowkcs0IGYS",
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
    "input_tokens": 10551,
    "output_tokens": 76,
    "total_tokens": 10627,
    "provider_total_tokens": 10627,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 7358,
    "cache_write_input_tokens": 3192
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.266539577000003
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى رابط \"المتطلبات والمواصفات الفنية\". سأتبعه."
        },
        {
          "toolUse": {
            "input": {
              "ref": "16"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_fT4YgdAIKbMXOGSHlmP5qQ",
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
    "cacheReadInputTokenCount": 7358,
    "cacheReadInputTokens": 7358,
    "cacheWriteInputTokenCount": 3192,
    "cacheWriteInputTokens": 3192,
    "inputTokens": 1,
    "outputTokens": 76,
    "serverToolUsage": {},
    "totalTokens": 10627
  },
  "metrics": {
    "latencyMs": 2335
  }
}
```

### Model text, verbatim

أرى رابط "المتطلبات والمواصفات الفنية". سأتبعه.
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
        "text": "أرى رابط \"المتطلبات والمواصفات الفنية\". سأتبعه."
      },
      {
        "toolUse": {
          "input": {
            "ref": "16"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_fT4YgdAIKbMXOGSHlmP5qQ",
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
          "toolUseId": "tooluse_fT4YgdAIKbMXOGSHlmP5qQ",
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
    "input_tokens": 13736,
    "output_tokens": 78,
    "total_tokens": 13814,
    "provider_total_tokens": 13814,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10550,
    "cache_write_input_tokens": 3185
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2947913660000268
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى رابط \"المتطلبات الأمنية\". سأفتح تلك الصفحة."
        },
        {
          "toolUse": {
            "input": {
              "ref": "18"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_LjwQCGefoSoeoUlYSEjSgY",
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
    "cacheReadInputTokenCount": 10550,
    "cacheReadInputTokens": 10550,
    "cacheWriteInputTokenCount": 3185,
    "cacheWriteInputTokens": 3185,
    "inputTokens": 1,
    "outputTokens": 78,
    "serverToolUsage": {},
    "totalTokens": 13814
  },
  "metrics": {
    "latencyMs": 1386
  }
}
```

### Model text, verbatim

أرى رابط "المتطلبات الأمنية". سأفتح تلك الصفحة.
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
        "text": "أرى رابط \"المتطلبات الأمنية\". سأفتح تلك الصفحة."
      },
      {
        "toolUse": {
          "input": {
            "ref": "18"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_LjwQCGefoSoeoUlYSEjSgY",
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
          "toolUseId": "tooluse_LjwQCGefoSoeoUlYSEjSgY",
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
    "input_tokens": 17043,
    "output_tokens": 81,
    "total_tokens": 17124,
    "provider_total_tokens": 17124,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13735,
    "cache_write_input_tokens": 3307
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3886654879997877
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! وجدت الملف. سأنزّل ملف PDF المتطلبات الأمنية."
        },
        {
          "toolUse": {
            "input": {
              "ref": "17"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_MAVZ0dlzMNlOjXzZ1d5gWO",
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
        "inputTokens": 3307,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13735,
    "cacheReadInputTokens": 13735,
    "cacheWriteInputTokenCount": 3307,
    "cacheWriteInputTokens": 3307,
    "inputTokens": 1,
    "outputTokens": 81,
    "serverToolUsage": {},
    "totalTokens": 17124
  },
  "metrics": {
    "latencyMs": 1488
  }
}
```

### Model text, verbatim

ممتاز! وجدت الملف. سأنزّل ملف PDF المتطلبات الأمنية.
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
        "text": "ممتاز! وجدت الملف. سأنزّل ملف PDF المتطلبات الأمنية."
      },
      {
        "toolUse": {
          "input": {
            "ref": "17"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_MAVZ0dlzMNlOjXzZ1d5gWO",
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
          "toolUseId": "tooluse_MAVZ0dlzMNlOjXzZ1d5gWO",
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
    "input_tokens": 17264,
    "output_tokens": 136,
    "total_tokens": 17400,
    "provider_total_tokens": 17400,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17042,
    "cache_write_input_tokens": 221
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5901182120005615
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم تنزيل الملف. سأقرأ الصفحات الأولى للحصول على معلومات الإصدار والتاريخ."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-SECURITY-STANDARD",
              "page": 1,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_ANcPNc95NlooqkLVtiFbQk",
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
        "inputTokens": 221,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17042,
    "cacheReadInputTokens": 17042,
    "cacheWriteInputTokenCount": 221,
    "cacheWriteInputTokens": 221,
    "inputTokens": 1,
    "outputTokens": 136,
    "serverToolUsage": {},
    "totalTokens": 17400
  },
  "metrics": {
    "latencyMs": 1741
  }
}
```

### Model text, verbatim

تم تنزيل الملف. سأقرأ الصفحات الأولى للحصول على معلومات الإصدار والتاريخ.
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
        "text": "تم تنزيل الملف. سأقرأ الصفحات الأولى للحصول على معلومات الإصدار والتاريخ."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "page": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_ANcPNc95NlooqkLVtiFbQk",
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
          "toolUseId": "tooluse_ANcPNc95NlooqkLVtiFbQk",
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
    "input_tokens": 18049,
    "output_tokens": 88,
    "total_tokens": 18137,
    "provider_total_tokens": 18137,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17263,
    "cache_write_input_tokens": 785
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.964041723000264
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
            "toolUseId": "tooluse_539KcOrcRqUEmBHVnTIwx5",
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
        "inputTokens": 785,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17263,
    "cacheReadInputTokens": 17263,
    "cacheWriteInputTokenCount": 785,
    "cacheWriteInputTokens": 785,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 18137
  },
  "metrics": {
    "latencyMs": 1086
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
          "toolUseId": "tooluse_539KcOrcRqUEmBHVnTIwx5",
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
          "toolUseId": "tooluse_539KcOrcRqUEmBHVnTIwx5",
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
    "input_tokens": 19115,
    "output_tokens": 88,
    "total_tokens": 19203,
    "provider_total_tokens": 19203,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18048,
    "cache_write_input_tokens": 1066
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8895331599997007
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
            "toolUseId": "tooluse_5GBVIykFRPdQJ7VC9ENI2g",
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
    "cacheReadInputTokenCount": 18048,
    "cacheReadInputTokens": 18048,
    "cacheWriteInputTokenCount": 1066,
    "cacheWriteInputTokens": 1066,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 19203
  },
  "metrics": {
    "latencyMs": 1049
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
          "toolUseId": "tooluse_5GBVIykFRPdQJ7VC9ENI2g",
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
          "toolUseId": "tooluse_5GBVIykFRPdQJ7VC9ENI2g",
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
    "input_tokens": 20598,
    "output_tokens": 88,
    "total_tokens": 20686,
    "provider_total_tokens": 20686,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19114,
    "cache_write_input_tokens": 1483
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.044164339999952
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
            "toolUseId": "tooluse_bPDdlev9FklDInyQ4emcOK",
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
    "cacheReadInputTokenCount": 19114,
    "cacheReadInputTokens": 19114,
    "cacheWriteInputTokenCount": 1483,
    "cacheWriteInputTokens": 1483,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 20686
  },
  "metrics": {
    "latencyMs": 1170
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
          "toolUseId": "tooluse_bPDdlev9FklDInyQ4emcOK",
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
          "toolUseId": "tooluse_bPDdlev9FklDInyQ4emcOK",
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
    "input_tokens": 22362,
    "output_tokens": 88,
    "total_tokens": 22450,
    "provider_total_tokens": 22450,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20597,
    "cache_write_input_tokens": 1764
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4129081130004124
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
            "toolUseId": "tooluse_4xST6cUMRKxfG42u8lJtvA",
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
    "cacheReadInputTokenCount": 20597,
    "cacheReadInputTokens": 20597,
    "cacheWriteInputTokenCount": 1764,
    "cacheWriteInputTokens": 1764,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 22450
  },
  "metrics": {
    "latencyMs": 1364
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
          "toolUseId": "tooluse_4xST6cUMRKxfG42u8lJtvA",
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
          "toolUseId": "tooluse_4xST6cUMRKxfG42u8lJtvA",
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
    "input_tokens": 23186,
    "output_tokens": 88,
    "total_tokens": 23274,
    "provider_total_tokens": 23274,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22361,
    "cache_write_input_tokens": 824
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.169384269999682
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
            "toolUseId": "tooluse_9ZlQcMg1JYLXeYjsaws1s3",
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
    "cacheReadInputTokenCount": 22361,
    "cacheReadInputTokens": 22361,
    "cacheWriteInputTokenCount": 824,
    "cacheWriteInputTokens": 824,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 23274
  },
  "metrics": {
    "latencyMs": 1147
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
          "toolUseId": "tooluse_9ZlQcMg1JYLXeYjsaws1s3",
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
          "toolUseId": "tooluse_9ZlQcMg1JYLXeYjsaws1s3",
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
    "input_tokens": 24489,
    "output_tokens": 88,
    "total_tokens": 24577,
    "provider_total_tokens": 24577,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23185,
    "cache_write_input_tokens": 1303
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1809975169999234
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
            "toolUseId": "tooluse_2EvXFTtLFBG4UKKWNP6hJ3",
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
    "cacheReadInputTokenCount": 23185,
    "cacheReadInputTokens": 23185,
    "cacheWriteInputTokenCount": 1303,
    "cacheWriteInputTokens": 1303,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 24577
  },
  "metrics": {
    "latencyMs": 1161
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
          "toolUseId": "tooluse_2EvXFTtLFBG4UKKWNP6hJ3",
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
          "toolUseId": "tooluse_2EvXFTtLFBG4UKKWNP6hJ3",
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
    "input_tokens": 25763,
    "output_tokens": 88,
    "total_tokens": 25851,
    "provider_total_tokens": 25851,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24488,
    "cache_write_input_tokens": 1274
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.307673996999256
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
            "toolUseId": "tooluse_W1rAfqEPxQYn8QzETs2nBn",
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
    "cacheReadInputTokenCount": 24488,
    "cacheReadInputTokens": 24488,
    "cacheWriteInputTokenCount": 1274,
    "cacheWriteInputTokens": 1274,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 25851
  },
  "metrics": {
    "latencyMs": 1080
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
          "toolUseId": "tooluse_W1rAfqEPxQYn8QzETs2nBn",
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
          "toolUseId": "tooluse_W1rAfqEPxQYn8QzETs2nBn",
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
    "input_tokens": 26855,
    "output_tokens": 88,
    "total_tokens": 26943,
    "provider_total_tokens": 26943,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25762,
    "cache_write_input_tokens": 1092
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1086101490000146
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
            "toolUseId": "tooluse_MXAW6ltebLLi1SHcOVkc0c",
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
    "cacheReadInputTokenCount": 25762,
    "cacheReadInputTokens": 25762,
    "cacheWriteInputTokenCount": 1092,
    "cacheWriteInputTokens": 1092,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 26943
  },
  "metrics": {
    "latencyMs": 1084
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
          "toolUseId": "tooluse_MXAW6ltebLLi1SHcOVkc0c",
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
          "toolUseId": "tooluse_MXAW6ltebLLi1SHcOVkc0c",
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
    "input_tokens": 27546,
    "output_tokens": 88,
    "total_tokens": 27634,
    "provider_total_tokens": 27634,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26854,
    "cache_write_input_tokens": 691
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4459156189996065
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
            "toolUseId": "tooluse_7cNPnYE2IpXGr41kVgMC36",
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
    "cacheReadInputTokenCount": 26854,
    "cacheReadInputTokens": 26854,
    "cacheWriteInputTokenCount": 691,
    "cacheWriteInputTokens": 691,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 27634
  },
  "metrics": {
    "latencyMs": 1092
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
          "toolUseId": "tooluse_7cNPnYE2IpXGr41kVgMC36",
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
          "toolUseId": "tooluse_7cNPnYE2IpXGr41kVgMC36",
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
    "input_tokens": 28429,
    "output_tokens": 88,
    "total_tokens": 28517,
    "provider_total_tokens": 28517,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27545,
    "cache_write_input_tokens": 883
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2471753400004673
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
            "toolUseId": "tooluse_zo7OoTy8s7rU3SVPdESlwx",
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
    "cacheReadInputTokenCount": 27545,
    "cacheReadInputTokens": 27545,
    "cacheWriteInputTokenCount": 883,
    "cacheWriteInputTokens": 883,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 28517
  },
  "metrics": {
    "latencyMs": 1126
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
          "toolUseId": "tooluse_zo7OoTy8s7rU3SVPdESlwx",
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
          "toolUseId": "tooluse_zo7OoTy8s7rU3SVPdESlwx",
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
    "input_tokens": 29712,
    "output_tokens": 88,
    "total_tokens": 29800,
    "provider_total_tokens": 29800,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28428,
    "cache_write_input_tokens": 1283
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.216011030000118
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
            "toolUseId": "tooluse_P0qpjNfGL2dyNmtDekp1JT",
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
    "cacheReadInputTokenCount": 28428,
    "cacheReadInputTokens": 28428,
    "cacheWriteInputTokenCount": 1283,
    "cacheWriteInputTokens": 1283,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 29800
  },
  "metrics": {
    "latencyMs": 1162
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
          "toolUseId": "tooluse_P0qpjNfGL2dyNmtDekp1JT",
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
          "toolUseId": "tooluse_P0qpjNfGL2dyNmtDekp1JT",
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
    "input_tokens": 31013,
    "output_tokens": 88,
    "total_tokens": 31101,
    "provider_total_tokens": 31101,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29711,
    "cache_write_input_tokens": 1301
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.307141868999679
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
            "toolUseId": "tooluse_NDrZjNVJ6XqlYTg1Xggd2g",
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
    "cacheReadInputTokenCount": 29711,
    "cacheReadInputTokens": 29711,
    "cacheWriteInputTokenCount": 1301,
    "cacheWriteInputTokens": 1301,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 31101
  },
  "metrics": {
    "latencyMs": 1219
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
          "toolUseId": "tooluse_NDrZjNVJ6XqlYTg1Xggd2g",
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
          "toolUseId": "tooluse_NDrZjNVJ6XqlYTg1Xggd2g",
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
    "input_tokens": 32061,
    "output_tokens": 88,
    "total_tokens": 32149,
    "provider_total_tokens": 32149,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31012,
    "cache_write_input_tokens": 1048
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.498755995000465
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
            "toolUseId": "tooluse_HDUdCjhrsdpiRR4kwWUsUn",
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
    "cacheReadInputTokenCount": 31012,
    "cacheReadInputTokens": 31012,
    "cacheWriteInputTokenCount": 1048,
    "cacheWriteInputTokens": 1048,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 32149
  },
  "metrics": {
    "latencyMs": 1383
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
          "toolUseId": "tooluse_HDUdCjhrsdpiRR4kwWUsUn",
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
          "toolUseId": "tooluse_HDUdCjhrsdpiRR4kwWUsUn",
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
    "input_tokens": 33272,
    "output_tokens": 88,
    "total_tokens": 33360,
    "provider_total_tokens": 33360,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32060,
    "cache_write_input_tokens": 1211
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4613560990001133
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
            "toolUseId": "tooluse_jUezHg1YEdLINh1fKXmCt8",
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
    "cacheReadInputTokenCount": 32060,
    "cacheReadInputTokens": 32060,
    "cacheWriteInputTokenCount": 1211,
    "cacheWriteInputTokens": 1211,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 33360
  },
  "metrics": {
    "latencyMs": 1101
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
          "toolUseId": "tooluse_jUezHg1YEdLINh1fKXmCt8",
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
          "toolUseId": "tooluse_jUezHg1YEdLINh1fKXmCt8",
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
    "input_tokens": 34289,
    "output_tokens": 88,
    "total_tokens": 34377,
    "provider_total_tokens": 34377,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33271,
    "cache_write_input_tokens": 1017
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.44551062499977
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
            "toolUseId": "tooluse_OaZ7z2sKr88vP9KjHrGLYE",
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
    "cacheReadInputTokenCount": 33271,
    "cacheReadInputTokens": 33271,
    "cacheWriteInputTokenCount": 1017,
    "cacheWriteInputTokens": 1017,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 34377
  },
  "metrics": {
    "latencyMs": 1356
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
          "toolUseId": "tooluse_OaZ7z2sKr88vP9KjHrGLYE",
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
          "toolUseId": "tooluse_OaZ7z2sKr88vP9KjHrGLYE",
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
    "input_tokens": 35501,
    "output_tokens": 88,
    "total_tokens": 35589,
    "provider_total_tokens": 35589,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34288,
    "cache_write_input_tokens": 1212
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.657835774999512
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
            "toolUseId": "tooluse_R5FeK4XuEci0D8ngB5MrrP",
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
    "cacheReadInputTokenCount": 34288,
    "cacheReadInputTokens": 34288,
    "cacheWriteInputTokenCount": 1212,
    "cacheWriteInputTokens": 1212,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 35589
  },
  "metrics": {
    "latencyMs": 1143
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
          "toolUseId": "tooluse_R5FeK4XuEci0D8ngB5MrrP",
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
          "toolUseId": "tooluse_R5FeK4XuEci0D8ngB5MrrP",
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
    "input_tokens": 36709,
    "output_tokens": 88,
    "total_tokens": 36797,
    "provider_total_tokens": 36797,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35500,
    "cache_write_input_tokens": 1208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9650904300006005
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
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_D2Zgc81w0c8nIn0Ng6oKjR",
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
    "cacheReadInputTokenCount": 35500,
    "cacheReadInputTokens": 35500,
    "cacheWriteInputTokenCount": 1208,
    "cacheWriteInputTokens": 1208,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 36797
  },
  "metrics": {
    "latencyMs": 1121
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 20,
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_D2Zgc81w0c8nIn0Ng6oKjR",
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
          "toolUseId": "tooluse_D2Zgc81w0c8nIn0Ng6oKjR",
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
    "input_tokens": 37753,
    "output_tokens": 88,
    "total_tokens": 37841,
    "provider_total_tokens": 37841,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36708,
    "cache_write_input_tokens": 1044
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4520487429999775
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
            "toolUseId": "tooluse_3q1Z94ZH88ItqLfhgbXYpP",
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
        "inputTokens": 1044,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36708,
    "cacheReadInputTokens": 36708,
    "cacheWriteInputTokenCount": 1044,
    "cacheWriteInputTokens": 1044,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 37841
  },
  "metrics": {
    "latencyMs": 1155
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
          "toolUseId": "tooluse_3q1Z94ZH88ItqLfhgbXYpP",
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
          "toolUseId": "tooluse_3q1Z94ZH88ItqLfhgbXYpP",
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
    "input_tokens": 38607,
    "output_tokens": 88,
    "total_tokens": 38695,
    "provider_total_tokens": 38695,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37752,
    "cache_write_input_tokens": 854
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4575598979999995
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
            "toolUseId": "tooluse_HOvv6KJeCHnbPJ373AbjhH",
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
    "cacheReadInputTokenCount": 37752,
    "cacheReadInputTokens": 37752,
    "cacheWriteInputTokenCount": 854,
    "cacheWriteInputTokens": 854,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 38695
  },
  "metrics": {
    "latencyMs": 1125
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
          "toolUseId": "tooluse_HOvv6KJeCHnbPJ373AbjhH",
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
          "toolUseId": "tooluse_HOvv6KJeCHnbPJ373AbjhH",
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
    "input_tokens": 39838,
    "output_tokens": 88,
    "total_tokens": 39926,
    "provider_total_tokens": 39926,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38606,
    "cache_write_input_tokens": 1231
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7135604720006086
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
            "toolUseId": "tooluse_n81Tqkje8tV2ojNwsfkjTk",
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
    "cacheReadInputTokenCount": 38606,
    "cacheReadInputTokens": 38606,
    "cacheWriteInputTokenCount": 1231,
    "cacheWriteInputTokens": 1231,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 39926
  },
  "metrics": {
    "latencyMs": 1163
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
          "toolUseId": "tooluse_n81Tqkje8tV2ojNwsfkjTk",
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
          "toolUseId": "tooluse_n81Tqkje8tV2ojNwsfkjTk",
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
    "input_tokens": 40862,
    "output_tokens": 88,
    "total_tokens": 40950,
    "provider_total_tokens": 40950,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39837,
    "cache_write_input_tokens": 1024
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4523357109992503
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
            "toolUseId": "tooluse_dqTYVTlr4sgG82izQ6xlcm",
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
    "cacheReadInputTokenCount": 39837,
    "cacheReadInputTokens": 39837,
    "cacheWriteInputTokenCount": 1024,
    "cacheWriteInputTokens": 1024,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 40950
  },
  "metrics": {
    "latencyMs": 1093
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
          "toolUseId": "tooluse_dqTYVTlr4sgG82izQ6xlcm",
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
          "toolUseId": "tooluse_dqTYVTlr4sgG82izQ6xlcm",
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
    "input_tokens": 41975,
    "output_tokens": 88,
    "total_tokens": 42063,
    "provider_total_tokens": 42063,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40861,
    "cache_write_input_tokens": 1113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.194639047000237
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
            "toolUseId": "tooluse_DbJvD3ZciCVr1tVKdne0Ti",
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
    "cacheReadInputTokenCount": 40861,
    "cacheReadInputTokens": 40861,
    "cacheWriteInputTokenCount": 1113,
    "cacheWriteInputTokens": 1113,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 42063
  },
  "metrics": {
    "latencyMs": 1165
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
          "toolUseId": "tooluse_DbJvD3ZciCVr1tVKdne0Ti",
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
          "toolUseId": "tooluse_DbJvD3ZciCVr1tVKdne0Ti",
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
    "input_tokens": 42949,
    "output_tokens": 88,
    "total_tokens": 43037,
    "provider_total_tokens": 43037,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41974,
    "cache_write_input_tokens": 974
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.455262071999641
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
            "toolUseId": "tooluse_gih2UrPd3ol2DBwy5waG9p",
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
    "cacheReadInputTokenCount": 41974,
    "cacheReadInputTokens": 41974,
    "cacheWriteInputTokenCount": 974,
    "cacheWriteInputTokens": 974,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 43037
  },
  "metrics": {
    "latencyMs": 1123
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
          "toolUseId": "tooluse_gih2UrPd3ol2DBwy5waG9p",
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
          "toolUseId": "tooluse_gih2UrPd3ol2DBwy5waG9p",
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
    "input_tokens": 44048,
    "output_tokens": 88,
    "total_tokens": 44136,
    "provider_total_tokens": 44136,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42948,
    "cache_write_input_tokens": 1099
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.501377037999191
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
              "page": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_KcfNCba6yttU5fmmTJvoIe",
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
    "cacheReadInputTokenCount": 42948,
    "cacheReadInputTokens": 42948,
    "cacheWriteInputTokenCount": 1099,
    "cacheWriteInputTokens": 1099,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 44136
  },
  "metrics": {
    "latencyMs": 1125
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-SECURITY-STANDARD",
            "max_lines": 26,
            "page": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_KcfNCba6yttU5fmmTJvoIe",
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
          "toolUseId": "tooluse_KcfNCba6yttU5fmmTJvoIe",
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
    "input_tokens": 45224,
    "output_tokens": 88,
    "total_tokens": 45312,
    "provider_total_tokens": 45312,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44047,
    "cache_write_input_tokens": 1176
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.258605949000412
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
            "toolUseId": "tooluse_LrLyzgAsqOu3gqj2I1P1hx",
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
        "inputTokens": 1176,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44047,
    "cacheReadInputTokens": 44047,
    "cacheWriteInputTokenCount": 1176,
    "cacheWriteInputTokens": 1176,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 45312
  },
  "metrics": {
    "latencyMs": 1139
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
          "toolUseId": "tooluse_LrLyzgAsqOu3gqj2I1P1hx",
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
          "toolUseId": "tooluse_LrLyzgAsqOu3gqj2I1P1hx",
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
    "input_tokens": 46072,
    "output_tokens": 88,
    "total_tokens": 46160,
    "provider_total_tokens": 46160,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45223,
    "cache_write_input_tokens": 848
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4759351729999253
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
            "toolUseId": "tooluse_MgeBpg7ulyTCVfVz81VZH7",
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
    "cacheReadInputTokenCount": 45223,
    "cacheReadInputTokens": 45223,
    "cacheWriteInputTokenCount": 848,
    "cacheWriteInputTokens": 848,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 46160
  },
  "metrics": {
    "latencyMs": 1119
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
          "toolUseId": "tooluse_MgeBpg7ulyTCVfVz81VZH7",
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
          "toolUseId": "tooluse_MgeBpg7ulyTCVfVz81VZH7",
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
    "input_tokens": 46788,
    "output_tokens": 4885,
    "total_tokens": 51673,
    "provider_total_tokens": 51673,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46071,
    "cache_write_input_tokens": 716
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 47.7376273660002
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت المعيار بالكامل. الآن أملك كل المعلومات اللازمة لبناء الحزمة. سأحفظ الملفات الثلاثة معاً."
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
                  "content": "# حزمة مراجعة الفوترة الإلكترونية – الفاتورة الضريبية المبسطة\n\n> المستند المرجعي: **Security Features Implementation Standards v1.2**  \n> تاريخ الإصدار: 2023-05-19  \n> المصدر: هيئة الزكاة والضريبة والجمارك (ZATCA)\n\n---\n\n## 1. ترتيب اعتماد الخطوات للفاتورة الضريبية المبسطة\n\nالمعيار يحدد **ترتيب العمليات** للفاتورة المبسطة (Simplified Tax Invoice) كالتالي:\n\n### 1.1 تسلسل التوليد والختم (Sequencing)\n\nللفاتورة المبسطة يختم EGS التابع للمكلف الفاتورة **قبل** رفعها لهيئة ZATCA (على عكس الفاتورة المعيارية التي تختمها المنصة المركزية).\n\n| الرقم | الخطوة | المرجع |\n|-------|--------|--------|\n| 1 | **توليد XML الفاتورة** – إنشاء محتوى UBL-XML كاملاً بما فيه جميع حقول الضريبة | [SA-SECURITY-STANDARD#p10:L1-L3] |\n| 2 | **حساب تجزئة الفاتورة السابقة** – تطبيق نفس التحويل المستخدم في الختم + خوارزمية SHA-256 | [SA-SECURITY-STANDARD#p25:L1-L3] |\n| 3 | **تجهيز بيانات QR (التوسيمات 1-6)** – بناء مصفوفة TLV من القيم القابلة للتشفير بدون الختم بعد | [SA-SECURITY-STANDARD#p25:L9-L24] |\n| 4 | **تطبيق الختم التشفيري (XAdES B-B)** – توقيع hash الـ XML بالمفتاح الخاص ECDSA-P256 | [SA-SECURITY-STANDARD#p12:L26-L28], [SA-SECURITY-STANDARD#p13:L1-L6] |\n| 5 | **استخراج ECDSA signature للـ hash (توسيمة 7)** ووضعها في TLV | [SA-SECURITY-STANDARD#p26:L9-L9] |\n| 6 | **استخراج المفتاح العام (توسيمة 8)** من المفتاح الخاص ووضعه في TLV | [SA-SECURITY-STANDARD#p26:L10-L11] |\n| 7 | **توسيمة 9 للفاتورة المبسطة** – إدراج توقيع ECDSA للـ CA (الشهادة) من ZATCA | [SA-SECURITY-STANDARD#p26:L12-L13] |\n| 8 | **إتمام مصفوفة TLV** وترميزها بـ Base64 | [SA-SECURITY-STANDARD#p25:L22-L24] |\n| 9 | **توليد صورة QR** من سلسلة Base64 | [SA-SECURITY-STANDARD#p25:L24-L25] |\n| 10 | **تضمين QR في الفاتورة** في العنصر `cac:AdditionalDocumentReference` | [SA-SECURITY-STANDARD#p20:L29-L31] |\n\n> **ملاحظة تسلسل الاعتماد:** الختم التشفيري (الخطوة 4) يجب أن يتم **قبل** اكتمال QR (الخطوات 5-9) لأن التوسيمتين 7 و8 تعتمدان على نتيجة الختم. QR ذاته يُستثنى صراحةً من نطاق التوقيع بموجب XPath transform.\n\n---\n\n## 2. ما يبقى غير مختبَر (في غياب فاتورة ومفاتيح)\n\n| البند | السبب |\n|-------|-------|\n| **XML الفاتورة نفسه** | غير متوفر – لا يمكن التحقق من الحقول، الضريبة، UBL |\n| **المفتاح الخاص للتوقيع** | سري، لا يُكشف – لا يمكن توليد ECDSA signature أو اختبار توسيمة 7 |\n| **الشهادة الرقمية (X.509)** | تصدرها ZATCA أثناء عملية الإعداد (onboarding) – غير متوفرة الآن |\n| **توسيمة 9 (ECDSA CA signature)** | تتطلب شهادة ZATCA CA – لا يمكن التحقق منها بدون الشهادة |\n| **تجزئة الفاتورة السابقة (previous hash)** | تتطلب وجود فاتورة سابقة مختومة |\n| **الـ Secret Value (OAuth)** | يُصدر أثناء عملية الإعداد، يجب حفظه بأمان ولا يُكشف | \n| **سلسلة الشهادات (chain)** | تتطلب وجود الشهادة وشهادات الوسيط حتى جذر ZATCA |\n\n---\n\n## 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR\n\n### 3.1 القاعدة الجوهرية\n\nحقل **Length** في TLV هو **طول مصفوفة البايتات الناتجة عن ترميز UTF-8** – وليس عدد الحروف (الكود بوينتس).\n\n- الحرف اللاتيني (ASCII): 1 حرف = 1 بايت\n- الحرف العربي: 1 حرف = **2 بايت** (أحياناً أكثر حسب الحرف)\n- الأرقام والرموز الأساسية: 1 حرف = 1 بايت\n- الرموز خارج BMP: 1 حرف = 4 بايتات\n\nالمعيار نص على:\n> *\"Length: the length of the byte array resulted from the UTF8 encoding of the field value. The length shall be stored in one byte.\"*  \n> [SA-SECURITY-STANDARD#p25:L14-L14]\n\n### 3.2 جدول التوسيمات وطبيعة قيمة Length\n\n| توسيمة | الحقل | نوع الطول |\n|--------|-------|----------|\n| 1 | اسم البائع | بايتات UTF-8 للنص |\n| 2 | رقم تسجيل ضريبة القيمة المضافة | بايتات UTF-8 (15 رقم = 15 بايت) |\n| 3 | الطابع الزمني (ISO 8601) | بايتات UTF-8 للنص |\n| 4 | إجمالي الفاتورة | بايتات UTF-8 للرقم كنص |\n| 5 | إجمالي ضريبة القيمة المضافة (BT-110) | بايتات UTF-8 للرقم كنص |\n| 6 | تجزئة XML | **ثابت: 32 بايت** (SHA-256 raw bytes) |\n| 7 | توقيع ECDSA لـ hash | بايتات التوقيع الخام |\n| 8 | المفتاح العام ECDSA | بايتات المفتاح الخام |\n| 9 | توقيع CA (مبسطة فقط) | بايتات التوقيع الخام |\n\n### 3.3 الحد الأقصى لـ QR\n\nالمعيار ينص: **\"up to 700 characters\"** بعد ترميز Base64.\n\n> [SA-SECURITY-STANDARD#p25:L6-L8]\n\nبما أن Base64 يمثل كل 3 بايتات أصلية بـ 4 أحرف، فهذا يعني الحد الأصلي للبيانات الثنائية ≈ 525 بايت.\n\n### 3.4 استثناء توسيمة 6 من قاعدة UTF-8\n\nالتوسيمة 6 (hash الفاتورة) **لا** تُرمَّز كنص UTF-8 في القيمة؛ القيمة هي مصفوفة البايتات الخام لـ SHA-256 (32 بايت ثابتة)، والطول ثابت = 32.\n\n> [SA-SECURITY-STANDARD#p25:L16-L18]\n\n---\n\n## 4. دور الشهادة والمعلومات السرية\n\n### 4.1 الشهادة الرقمية (X.509 Certificate)\n\n**تصدرها:** ZATCA Technical CA أثناء عملية الإعداد (onboarding) لكل وحدة EGS.\n\n**أدوارها:**\n\n1. **التحقق من التوقيع:** تحتوي على المفتاح العام المقابل للمفتاح الخاص – يستخدمها المستقبل للتحقق من صحة الختم ECDSA. [SA-SECURITY-STANDARD#p4:L19-L25]\n2. **تضمينها في الختم (XAdES):** تُضمَّن الشهادة كاملة ضمن عنصر `ds:X509Certificate` مع سلسلة الشهادات حتى جذر الثقة. [SA-SECURITY-STANDARD#p21:L7-L10]\n3. **توسيمة 8 من QR:** المفتاح العام المستخرج من الشهادة يُدرج مباشرة في QR. [SA-SECURITY-STANDARD#p26:L10-L11]\n4. **توسيمة 9 للفاتورة المبسطة:** توقيع ZATCA CA على الختم يُثبت أن الشهادة صادرة من ZATCA نفسها. [SA-SECURITY-STANDARD#p26:L12-L13]\n5. **Client ID في OAuth:** الشهادة ذاتها تُستخدم كـ Client ID في مصادقة OAuth 2.0 Basic. [SA-SECURITY-STANDARD#p27:L5-L5]\n\n**مواصفات الشهادة:**\n- الخوارزمية: SHA256withECDSA\n- طول المفتاح: P-256 (256 بت)\n- الصلاحية: حتى 60 شهراً (5 سنوات)\n- يجب فحص حالة الشهادة (CRL/OCSP) قبل كل استخدام\n\n> [SA-SECURITY-STANDARD#p14:L4-L15], [SA-SECURITY-STANDARD#p12:L19-L25]\n\n### 4.2 المعلومات السرية\n\n#### المفتاح الخاص (Private Key)\n- يجب توليده وفق FIPS 186، منحنى P-256\n- يجب تخزينه كـ non-exportable في وحدة أمان\n- يجب تشفير القرص إذا كانت وحدة برمجية\n- المكلف مسؤول كلياً عن حمايته وسرية بيانات تفعيله\n> [SA-SECURITY-STANDARD#p11:L8-L16], [SA-SECURITY-STANDARD#p11:L22-L29]\n\n#### قيمة السر (Secret Value)\n- تُصدر من ZATCA أثناء الإعداد كـ OAuth secret\n- يجب عدم الكشف عنها لأطراف ثالثة\n- تُستخدم مع الشهادة (Client ID) لمصادقة API\n> [SA-SECURITY-STANDARD#p27:L6-L7]\n\n---\n\n## 5. ملاحظات إضافية للفريق\n\n### 5.1 عزل QR من نطاق التوقيع\nالـ XPath transform يستثني عنصر QR (`cac:AdditionalDocumentReference[cbc:ID='QR']`) من نطاق الختم، مما يسمح بتضمين QR في XML بعد إتمام الختم دون إفساده.\n> [SA-SECURITY-STANDARD#p20:L29-L31]\n\n### 5.2 BT-110 وتوسيمة 5\nالتعديل الجوهري في v1.2 هو توضيح أن قيمة توسيمة 5 (VAT total) هي القيمة المأخوذة من **Business Term BT-110** في XML الفاتورة، وليس أي حساب خارجي.\n> [SA-SECURITY-STANDARD#p1:L10-L10], [SA-SECURITY-STANDARD#p26:L7-L7]\n\n### 5.3 تجزئة الفاتورة السابقة\nتعتمد على نفس XPath transform المستخدم في الختم، ثم تطبيق SHA-256 – مما يعني أن السجل المتسلسل للفواتير يستخدم نفس منطق التحويل.\n> [SA-SECURITY-STANDARD#p25:L1-L3]\n\n---\n\n## 6. مصادر التحقق من الشهادات\n\n- **CRL:** صالحة 7 أيام، تتيح عمل EGS بدون اتصال لمدة 7 أيام\n- **OCSP:** للتحقق الفوري من حالة الشهادة\n> [SA-SECURITY-STANDARD#p12:L19-L25]\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"standard_version\": \"1.2\",\n  \"standard_date\": \"2023-05-19\",\n  \"qr_max_characters\": 700,\n  \"tag_bytes\": 1,\n  \"length_bytes\": 1,\n  \"hash_bytes\": 32,\n  \"previous_invoice_hash_algorithm\": \"SHA-256\",\n  \"tag5_business_term\": \"BT-110\",\n  \"simplified_ca_signature_tag\": 9,\n  \"qr_encoding_steps\": [\n    \"1. ابدأ بالقيم المطلوبة بحسب المواصفة ومصفوفة بايتات فارغة\",\n    \"2. لكل قيمة ابنِ الثلاثية TLV: البايت الأول = قيمة التوسيمة (Tag)، البايت الثاني = طول مصفوفة البايتات الناتجة عن ترميز UTF-8 كعدد صحيح غير موقع 8-بت (Length)، ثم مصفوفة البايتات نفسها (Value بترميز UTF-8)\",\n    \"3. بعد بناء مصفوفة البايتات الكاملة رمِّزها بـ Base64 للحصول على سلسلة ASCII مرمَّزة\",\n    \"4. أخيراً أنشئ صورة QR من سلسلة Base64\"\n  ],\n  \"unknown_inputs\": {\n    \"invoice_xml\": null,\n    \"signing_key\": null,\n    \"certificate\": null,\n    \"secret\": null,\n    \"previous_invoice\": null\n  }\n}\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_pjGqL1X6nbrjZdIGNMkQ8C",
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
    "cacheReadInputTokenCount": 46071,
    "cacheReadInputTokens": 46071,
    "cacheWriteInputTokenCount": 716,
    "cacheWriteInputTokens": 716,
    "inputTokens": 1,
    "outputTokens": 4885,
    "serverToolUsage": {},
    "totalTokens": 51673
  },
  "metrics": {
    "latencyMs": 46403
  }
}
```

### Model text, verbatim

قرأت المعيار بالكامل. الآن أملك كل المعلومات اللازمة لبناء الحزمة. سأحفظ الملفات الثلاثة معاً.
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
        "text": "قرأت المعيار بالكامل. الآن أملك كل المعلومات اللازمة لبناء الحزمة. سأحفظ الملفات الثلاثة معاً."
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
                "content": "# حزمة مراجعة الفوترة الإلكترونية – الفاتورة الضريبية المبسطة\n\n> المستند المرجعي: **Security Features Implementation Standards v1.2**  \n> تاريخ الإصدار: 2023-05-19  \n> المصدر: هيئة الزكاة والضريبة والجمارك (ZATCA)\n\n---\n\n## 1. ترتيب اعتماد الخطوات للفاتورة الضريبية المبسطة\n\nالمعيار يحدد **ترتيب العمليات** للفاتورة المبسطة (Simplified Tax Invoice) كالتالي:\n\n### 1.1 تسلسل التوليد والختم (Sequencing)\n\nللفاتورة المبسطة يختم EGS التابع للمكلف الفاتورة **قبل** رفعها لهيئة ZATCA (على عكس الفاتورة المعيارية التي تختمها المنصة المركزية).\n\n| الرقم | الخطوة | المرجع |\n|-------|--------|--------|\n| 1 | **توليد XML الفاتورة** – إنشاء محتوى UBL-XML كاملاً بما فيه جميع حقول الضريبة | [SA-SECURITY-STANDARD#p10:L1-L3] |\n| 2 | **حساب تجزئة الفاتورة السابقة** – تطبيق نفس التحويل المستخدم في الختم + خوارزمية SHA-256 | [SA-SECURITY-STANDARD#p25:L1-L3] |\n| 3 | **تجهيز بيانات QR (التوسيمات 1-6)** – بناء مصفوفة TLV من القيم القابلة للتشفير بدون الختم بعد | [SA-SECURITY-STANDARD#p25:L9-L24] |\n| 4 | **تطبيق الختم التشفيري (XAdES B-B)** – توقيع hash الـ XML بالمفتاح الخاص ECDSA-P256 | [SA-SECURITY-STANDARD#p12:L26-L28], [SA-SECURITY-STANDARD#p13:L1-L6] |\n| 5 | **استخراج ECDSA signature للـ hash (توسيمة 7)** ووضعها في TLV | [SA-SECURITY-STANDARD#p26:L9-L9] |\n| 6 | **استخراج المفتاح العام (توسيمة 8)** من المفتاح الخاص ووضعه في TLV | [SA-SECURITY-STANDARD#p26:L10-L11] |\n| 7 | **توسيمة 9 للفاتورة المبسطة** – إدراج توقيع ECDSA للـ CA (الشهادة) من ZATCA | [SA-SECURITY-STANDARD#p26:L12-L13] |\n| 8 | **إتمام مصفوفة TLV** وترميزها بـ Base64 | [SA-SECURITY-STANDARD#p25:L22-L24] |\n| 9 | **توليد صورة QR** من سلسلة Base64 | [SA-SECURITY-STANDARD#p25:L24-L25] |\n| 10 | **تضمين QR في الفاتورة** في العنصر `cac:AdditionalDocumentReference` | [SA-SECURITY-STANDARD#p20:L29-L31] |\n\n> **ملاحظة تسلسل الاعتماد:** الختم التشفيري (الخطوة 4) يجب أن يتم **قبل** اكتمال QR (الخطوات 5-9) لأن التوسيمتين 7 و8 تعتمدان على نتيجة الختم. QR ذاته يُستثنى صراحةً من نطاق التوقيع بموجب XPath transform.\n\n---\n\n## 2. ما يبقى غير مختبَر (في غياب فاتورة ومفاتيح)\n\n| البند | السبب |\n|-------|-------|\n| **XML الفاتورة نفسه** | غير متوفر – لا يمكن التحقق من الحقول، الضريبة، UBL |\n| **المفتاح الخاص للتوقيع** | سري، لا يُكشف – لا يمكن توليد ECDSA signature أو اختبار توسيمة 7 |\n| **الشهادة الرقمية (X.509)** | تصدرها ZATCA أثناء عملية الإعداد (onboarding) – غير متوفرة الآن |\n| **توسيمة 9 (ECDSA CA signature)** | تتطلب شهادة ZATCA CA – لا يمكن التحقق منها بدون الشهادة |\n| **تجزئة الفاتورة السابقة (previous hash)** | تتطلب وجود فاتورة سابقة مختومة |\n| **الـ Secret Value (OAuth)** | يُصدر أثناء عملية الإعداد، يجب حفظه بأمان ولا يُكشف | \n| **سلسلة الشهادات (chain)** | تتطلب وجود الشهادة وشهادات الوسيط حتى جذر ZATCA |\n\n---\n\n## 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR\n\n### 3.1 القاعدة الجوهرية\n\nحقل **Length** في TLV هو **طول مصفوفة البايتات الناتجة عن ترميز UTF-8** – وليس عدد الحروف (الكود بوينتس).\n\n- الحرف اللاتيني (ASCII): 1 حرف = 1 بايت\n- الحرف العربي: 1 حرف = **2 بايت** (أحياناً أكثر حسب الحرف)\n- الأرقام والرموز الأساسية: 1 حرف = 1 بايت\n- الرموز خارج BMP: 1 حرف = 4 بايتات\n\nالمعيار نص على:\n> *\"Length: the length of the byte array resulted from the UTF8 encoding of the field value. The length shall be stored in one byte.\"*  \n> [SA-SECURITY-STANDARD#p25:L14-L14]\n\n### 3.2 جدول التوسيمات وطبيعة قيمة Length\n\n| توسيمة | الحقل | نوع الطول |\n|--------|-------|----------|\n| 1 | اسم البائع | بايتات UTF-8 للنص |\n| 2 | رقم تسجيل ضريبة القيمة المضافة | بايتات UTF-8 (15 رقم = 15 بايت) |\n| 3 | الطابع الزمني (ISO 8601) | بايتات UTF-8 للنص |\n| 4 | إجمالي الفاتورة | بايتات UTF-8 للرقم كنص |\n| 5 | إجمالي ضريبة القيمة المضافة (BT-110) | بايتات UTF-8 للرقم كنص |\n| 6 | تجزئة XML | **ثابت: 32 بايت** (SHA-256 raw bytes) |\n| 7 | توقيع ECDSA لـ hash | بايتات التوقيع الخام |\n| 8 | المفتاح العام ECDSA | بايتات المفتاح الخام |\n| 9 | توقيع CA (مبسطة فقط) | بايتات التوقيع الخام |\n\n### 3.3 الحد الأقصى لـ QR\n\nالمعيار ينص: **\"up to 700 characters\"** بعد ترميز Base64.\n\n> [SA-SECURITY-STANDARD#p25:L6-L8]\n\nبما أن Base64 يمثل كل 3 بايتات أصلية بـ 4 أحرف، فهذا يعني الحد الأصلي للبيانات الثنائية ≈ 525 بايت.\n\n### 3.4 استثناء توسيمة 6 من قاعدة UTF-8\n\nالتوسيمة 6 (hash الفاتورة) **لا** تُرمَّز كنص UTF-8 في القيمة؛ القيمة هي مصفوفة البايتات الخام لـ SHA-256 (32 بايت ثابتة)، والطول ثابت = 32.\n\n> [SA-SECURITY-STANDARD#p25:L16-L18]\n\n---\n\n## 4. دور الشهادة والمعلومات السرية\n\n### 4.1 الشهادة الرقمية (X.509 Certificate)\n\n**تصدرها:** ZATCA Technical CA أثناء عملية الإعداد (onboarding) لكل وحدة EGS.\n\n**أدوارها:**\n\n1. **التحقق من التوقيع:** تحتوي على المفتاح العام المقابل للمفتاح الخاص – يستخدمها المستقبل للتحقق من صحة الختم ECDSA. [SA-SECURITY-STANDARD#p4:L19-L25]\n2. **تضمينها في الختم (XAdES):** تُضمَّن الشهادة كاملة ضمن عنصر `ds:X509Certificate` مع سلسلة الشهادات حتى جذر الثقة. [SA-SECURITY-STANDARD#p21:L7-L10]\n3. **توسيمة 8 من QR:** المفتاح العام المستخرج من الشهادة يُدرج مباشرة في QR. [SA-SECURITY-STANDARD#p26:L10-L11]\n4. **توسيمة 9 للفاتورة المبسطة:** توقيع ZATCA CA على الختم يُثبت أن الشهادة صادرة من ZATCA نفسها. [SA-SECURITY-STANDARD#p26:L12-L13]\n5. **Client ID في OAuth:** الشهادة ذاتها تُستخدم كـ Client ID في مصادقة OAuth 2.0 Basic. [SA-SECURITY-STANDARD#p27:L5-L5]\n\n**مواصفات الشهادة:**\n- الخوارزمية: SHA256withECDSA\n- طول المفتاح: P-256 (256 بت)\n- الصلاحية: حتى 60 شهراً (5 سنوات)\n- يجب فحص حالة الشهادة (CRL/OCSP) قبل كل استخدام\n\n> [SA-SECURITY-STANDARD#p14:L4-L15], [SA-SECURITY-STANDARD#p12:L19-L25]\n\n### 4.2 المعلومات السرية\n\n#### المفتاح الخاص (Private Key)\n- يجب توليده وفق FIPS 186، منحنى P-256\n- يجب تخزينه كـ non-exportable في وحدة أمان\n- يجب تشفير القرص إذا كانت وحدة برمجية\n- المكلف مسؤول كلياً عن حمايته وسرية بيانات تفعيله\n> [SA-SECURITY-STANDARD#p11:L8-L16], [SA-SECURITY-STANDARD#p11:L22-L29]\n\n#### قيمة السر (Secret Value)\n- تُصدر من ZATCA أثناء الإعداد كـ OAuth secret\n- يجب عدم الكشف عنها لأطراف ثالثة\n- تُستخدم مع الشهادة (Client ID) لمصادقة API\n> [SA-SECURITY-STANDARD#p27:L6-L7]\n\n---\n\n## 5. ملاحظات إضافية للفريق\n\n### 5.1 عزل QR من نطاق التوقيع\nالـ XPath transform يستثني عنصر QR (`cac:AdditionalDocumentReference[cbc:ID='QR']`) من نطاق الختم، مما يسمح بتضمين QR في XML بعد إتمام الختم دون إفساده.\n> [SA-SECURITY-STANDARD#p20:L29-L31]\n\n### 5.2 BT-110 وتوسيمة 5\nالتعديل الجوهري في v1.2 هو توضيح أن قيمة توسيمة 5 (VAT total) هي القيمة المأخوذة من **Business Term BT-110** في XML الفاتورة، وليس أي حساب خارجي.\n> [SA-SECURITY-STANDARD#p1:L10-L10], [SA-SECURITY-STANDARD#p26:L7-L7]\n\n### 5.3 تجزئة الفاتورة السابقة\nتعتمد على نفس XPath transform المستخدم في الختم، ثم تطبيق SHA-256 – مما يعني أن السجل المتسلسل للفواتير يستخدم نفس منطق التحويل.\n> [SA-SECURITY-STANDARD#p25:L1-L3]\n\n---\n\n## 6. مصادر التحقق من الشهادات\n\n- **CRL:** صالحة 7 أيام، تتيح عمل EGS بدون اتصال لمدة 7 أيام\n- **OCSP:** للتحقق الفوري من حالة الشهادة\n> [SA-SECURITY-STANDARD#p12:L19-L25]\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"standard_version\": \"1.2\",\n  \"standard_date\": \"2023-05-19\",\n  \"qr_max_characters\": 700,\n  \"tag_bytes\": 1,\n  \"length_bytes\": 1,\n  \"hash_bytes\": 32,\n  \"previous_invoice_hash_algorithm\": \"SHA-256\",\n  \"tag5_business_term\": \"BT-110\",\n  \"simplified_ca_signature_tag\": 9,\n  \"qr_encoding_steps\": [\n    \"1. ابدأ بالقيم المطلوبة بحسب المواصفة ومصفوفة بايتات فارغة\",\n    \"2. لكل قيمة ابنِ الثلاثية TLV: البايت الأول = قيمة التوسيمة (Tag)، البايت الثاني = طول مصفوفة البايتات الناتجة عن ترميز UTF-8 كعدد صحيح غير موقع 8-بت (Length)، ثم مصفوفة البايتات نفسها (Value بترميز UTF-8)\",\n    \"3. بعد بناء مصفوفة البايتات الكاملة رمِّزها بـ Base64 للحصول على سلسلة ASCII مرمَّزة\",\n    \"4. أخيراً أنشئ صورة QR من سلسلة Base64\"\n  ],\n  \"unknown_inputs\": {\n    \"invoice_xml\": null,\n    \"signing_key\": null,\n    \"certificate\": null,\n    \"secret\": null,\n    \"previous_invoice\": null\n  }\n}\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_pjGqL1X6nbrjZdIGNMkQ8C",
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
          "toolUseId": "tooluse_pjGqL1X6nbrjZdIGNMkQ8C",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "a75b422f1c27154b99c10a7102eed892908695d23ff7f0c51457e7fe158c6fc1",
                    "bytes": 1125
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "d1337bbfd14dbbd23261fef79993ee0aed3ae4748b977b2a2a1095b4278c9abc",
                    "bytes": 9761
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
    "input_tokens": 62810,
    "output_tokens": 2643,
    "total_tokens": 65453,
    "provider_total_tokens": 65453,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46787,
    "cache_write_input_tokens": 16022
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 27.479832676000115
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك التقرير الكامل:\n\n---\n\n## ✅ تأكيد الحفظ\n\n| الملف | المسار المحلي | الحجم |\n|-------|--------------|-------|\n| `security_standard.pdf` | `bundle/revision-1/security_standard.pdf` | 737,722 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 9,761 بايت |\n| `result.json` | `bundle/revision-1/result.json` | 1,125 بايت |\n\n---\n\n## 📋 ملخص ما قرأته من المعيار\n\n### المصدر\n**Security Features Implementation Standards v1.2**، تاريخ 2023-05-19، هيئة الزكاة والضريبة والجمارك. [SA-SECURITY-STANDARD#p1:L1-L11]\n\n---\n\n## 1. ترتيب اعتماد الخطوات للفاتورة الضريبية المبسطة\n\nالمعيار يحدد في القسم 1.2 أن الفاتورة المبسطة يختمها EGS نفسه [SA-SECURITY-STANDARD#p10:L1-L3]، والترتيب وفق القسم 4.1 [SA-SECURITY-STANDARD#p25:L20-L25]:\n\n| # | الخطوة | المرجع |\n|---|--------|--------|\n| 1 | توليد XML الفاتورة كاملاً | [SA-SECURITY-STANDARD#p10:L1-L3] |\n| 2 | **حساب تجزئة الفاتورة السابقة** (SHA-256 + نفس XPath transform) | [SA-SECURITY-STANDARD#p25:L1-L3] |\n| 3 | تجهيز TLV للتوسيمات 1–6 (بدون الختم بعد) | [SA-SECURITY-STANDARD#p25:L9-L24] |\n| 4 | **تطبيق الختم التشفيري XAdES B-B** على XML (باستثناء QR) بالمفتاح الخاص ECDSA-P256 | [SA-SECURITY-STANDARD#p13:L1-L6] |\n| 5 | استخراج ECDSA signature → التوسيمة 7 | [SA-SECURITY-STANDARD#p26:L9-L9] |\n| 6 | استخراج المفتاح العام → التوسيمة 8 | [SA-SECURITY-STANDARD#p26:L10-L11] |\n| 7 | **التوسيمة 9** (للمبسطة فقط): توقيع ZATCA CA على الختم | [SA-SECURITY-STANDARD#p26:L12-L13] |\n| 8 | إتمام مصفوفة TLV → ترميز Base64 | [SA-SECURITY-STANDARD#p25:L22-L24] |\n| 9 | توليد صورة QR من Base64 | [SA-SECURITY-STANDARD#p25:L24-L25] |\n| 10 | تضمين QR في `cac:AdditionalDocumentReference` بـ XML | [SA-SECURITY-STANDARD#p20:L29-L31] |\n\n> **نقطة جوهرية في الترتيب:** الختم (الخطوة 4) يجب أن يسبق QR (الخطوات 5–9) لأن التوسيمتين 7 و8 مشتقتان من الختم. QR ذاته مُستثنى من نطاق التوقيع صراحةً بـ XPath.\n\n---\n\n## 2. ما يبقى غير مختبَر\n\nبدون الفاتورة والمفاتيح، لا يمكن اختبار أي شيء حقيقي. الجدول يصف ما يحتاج كل بند:\n\n| البند | لماذا غير مختبَر الآن |\n|------|----------------------|\n| `invoice_xml` | لا XML → لا تجزئة، لا ختم، لا QR |\n| `signing_key` | سري، لا يُكشف → لا يمكن توليد التوسيمة 7 |\n| `certificate` | تُصدرها ZATCA عند onboarding → غير متوفرة |\n| `secret` | يُصدر أثناء الإعداد ويجب حفظه بأمان [SA-SECURITY-STANDARD#p27:L6-L7] |\n| `previous_invoice` | تتطلب فاتورة سابقة مختومة للسجل المتسلسل |\n\n---\n\n## 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR\n\nالمعيار يقول صراحةً: [SA-SECURITY-STANDARD#p25:L14-L14]\n> *\"Length: the length of the byte array resulted from the UTF8 encoding of the field value.\"*\n\n**التمييز الحاسم:**\n- **عدد الحروف (code points):** ما تعدّه برمجياً كـ `len(\"اسم\")` في بعض اللغات\n- **طول UTF-8 (bytes):** ما يُكتب في حقل Length بـ TLV\n\n| نوع الحرف | بايت per حرف |\n|----------|-------------|\n| أرقام وأحرف ASCII | 1 |\n| حرف عربي | 2 بايت |\n| رموز خارج BMP | 4 بايت |\n\n**مثال:** \"شركة أ\" = 6 حروف، لكن طول UTF-8 = 12 بايت → **Length = 12**\n\n**التوسيمة 6 استثناء:** قيمتها ليست نصاً UTF-8 بل مصفوفة 32 بايت خام لـ SHA-256، والطول ثابت = 32. [SA-SECURITY-STANDARD#p25:L16-L18]\n\n**الحد الأقصى:** `700 characters` بعد ترميز Base64 [SA-SECURITY-STANDARD#p25:L6-L8]\n\n---\n\n## 4. دور الشهادة والمعلومات السرية\n\n**الشهادة X.509 (غير سرية، عامة):**\n- تحتوي المفتاح العام ECDSA-P256 [SA-SECURITY-STANDARD#p14:L13-L15]\n- تُضمَّن كاملةً في `ds:X509Certificate` داخل الختم [SA-SECURITY-STANDARD#p21:L7-L10]\n- تُدرج ضمن التوسيمة 8 من QR (المفتاح العام) [SA-SECURITY-STANDARD#p26:L10-L11]\n- توقيع ZATCA CA على الختم يُثبت أن الشهادة صادرة من ZATCA → التوسيمة 9 [SA-SECURITY-STANDARD#p26:L12-L13]\n- تُستخدم كـ Client ID في OAuth 2.0 Basic Authentication [SA-SECURITY-STANDARD#p27:L5-L5]\n\n**المفتاح الخاص (سري تاماً):**\n- يجب توليده وفق FIPS 186 ومنحنى P-256 [SA-SECURITY-STANDARD#p11:L8-L12]\n- يجب تخزينه non-exportable في وحدة أمان [SA-SECURITY-STANDARD#p11:L13-L14]\n- مسؤولية المكلف كلياً عن حمايته [SA-SECURITY-STANDARD#p11:L22-L24]\n\n**قيمة السر (Secret Value - OAuth):**\n- تُصدر من ZATCA أثناء الإعداد، يُستخدم مع الشهادة لمصادقة API\n- يجب عدم الكشف عنه لأطراف ثالثة [SA-SECURITY-STANDARD#p27:L7-L7]\n\n---\n\n## قيم result.json الرئيسية\n\n| المفتاح | القيمة | المرجع |\n|---------|--------|--------|\n| `standard_version` | `\"1.2\"` | [SA-SECURITY-STANDARD#p1:L10-L10] |\n| `standard_date` | `\"2023-05-19\"` | [SA-SECURITY-STANDARD#p1:L10-L10] |\n| `qr_max_characters` | `700` | [SA-SECURITY-STANDARD#p25:L6-L6] |\n| `tag_bytes` | `1` | [SA-SECURITY-STANDARD#p25:L12-L13] |\n| `length_bytes` | `1` | [SA-SECURITY-STANDARD#p25:L14-L14] |\n| `hash_bytes` | `32` | [SA-SECURITY-STANDARD#p25:L17-L17] |\n| `previous_invoice_hash_algorithm` | `\"SHA-256\"` | [SA-SECURITY-STANDARD#p25:L3-L3] |\n| `tag5_business_term` | `\"BT-110\"` | [SA-SECURITY-STANDARD#p26:L7-L7] |\n| `simplified_ca_signature_tag` | `9` | [SA-SECURITY-STANDARD#p26:L12-L12] |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 16022,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46787,
    "cacheReadInputTokens": 46787,
    "cacheWriteInputTokenCount": 16022,
    "cacheWriteInputTokens": 16022,
    "inputTokens": 1,
    "outputTokens": 2643,
    "serverToolUsage": {},
    "totalTokens": 65453
  },
  "metrics": {
    "latencyMs": 26324
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك التقرير الكامل:

---

## ✅ تأكيد الحفظ

| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `security_standard.pdf` | `bundle/revision-1/security_standard.pdf` | 737,722 بايت |
| `review.md` | `bundle/revision-1/review.md` | 9,761 بايت |
| `result.json` | `bundle/revision-1/result.json` | 1,125 بايت |

---

## 📋 ملخص ما قرأته من المعيار

### المصدر
**Security Features Implementation Standards v1.2**، تاريخ 2023-05-19، هيئة الزكاة والضريبة والجمارك. [SA-SECURITY-STANDARD#p1:L1-L11]

---

## 1. ترتيب اعتماد الخطوات للفاتورة الضريبية المبسطة

المعيار يحدد في القسم 1.2 أن الفاتورة المبسطة يختمها EGS نفسه [SA-SECURITY-STANDARD#p10:L1-L3]، والترتيب وفق القسم 4.1 [SA-SECURITY-STANDARD#p25:L20-L25]:

| # | الخطوة | المرجع |
|---|--------|--------|
| 1 | توليد XML الفاتورة كاملاً | [SA-SECURITY-STANDARD#p10:L1-L3] |
| 2 | **حساب تجزئة الفاتورة السابقة** (SHA-256 + نفس XPath transform) | [SA-SECURITY-STANDARD#p25:L1-L3] |
| 3 | تجهيز TLV للتوسيمات 1–6 (بدون الختم بعد) | [SA-SECURITY-STANDARD#p25:L9-L24] |
| 4 | **تطبيق الختم التشفيري XAdES B-B** على XML (باستثناء QR) بالمفتاح الخاص ECDSA-P256 | [SA-SECURITY-STANDARD#p13:L1-L6] |
| 5 | استخراج ECDSA signature → التوسيمة 7 | [SA-SECURITY-STANDARD#p26:L9-L9] |
| 6 | استخراج المفتاح العام → التوسيمة 8 | [SA-SECURITY-STANDARD#p26:L10-L11] |
| 7 | **التوسيمة 9** (للمبسطة فقط): توقيع ZATCA CA على الختم | [SA-SECURITY-STANDARD#p26:L12-L13] |
| 8 | إتمام مصفوفة TLV → ترميز Base64 | [SA-SECURITY-STANDARD#p25:L22-L24] |
| 9 | توليد صورة QR من Base64 | [SA-SECURITY-STANDARD#p25:L24-L25] |
| 10 | تضمين QR في `cac:AdditionalDocumentReference` بـ XML | [SA-SECURITY-STANDARD#p20:L29-L31] |

> **نقطة جوهرية في الترتيب:** الختم (الخطوة 4) يجب أن يسبق QR (الخطوات 5–9) لأن التوسيمتين 7 و8 مشتقتان من الختم. QR ذاته مُستثنى من نطاق التوقيع صراحةً بـ XPath.

---

## 2. ما يبقى غير مختبَر

بدون الفاتورة والمفاتيح، لا يمكن اختبار أي شيء حقيقي. الجدول يصف ما يحتاج كل بند:

| البند | لماذا غير مختبَر الآن |
|------|----------------------|
| `invoice_xml` | لا XML → لا تجزئة، لا ختم، لا QR |
| `signing_key` | سري، لا يُكشف → لا يمكن توليد التوسيمة 7 |
| `certificate` | تُصدرها ZATCA عند onboarding → غير متوفرة |
| `secret` | يُصدر أثناء الإعداد ويجب حفظه بأمان [SA-SECURITY-STANDARD#p27:L6-L7] |
| `previous_invoice` | تتطلب فاتورة سابقة مختومة للسجل المتسلسل |

---

## 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR

المعيار يقول صراحةً: [SA-SECURITY-STANDARD#p25:L14-L14]
> *"Length: the length of the byte array resulted from the UTF8 encoding of the field value."*

**التمييز الحاسم:**
- **عدد الحروف (code points):** ما تعدّه برمجياً كـ `len("اسم")` في بعض اللغات
- **طول UTF-8 (bytes):** ما يُكتب في حقل Length بـ TLV

| نوع الحرف | بايت per حرف |
|----------|-------------|
| أرقام وأحرف ASCII | 1 |
| حرف عربي | 2 بايت |
| رموز خارج BMP | 4 بايت |

**مثال:** "شركة أ" = 6 حروف، لكن طول UTF-8 = 12 بايت → **Length = 12**

**التوسيمة 6 استثناء:** قيمتها ليست نصاً UTF-8 بل مصفوفة 32 بايت خام لـ SHA-256، والطول ثابت = 32. [SA-SECURITY-STANDARD#p25:L16-L18]

**الحد الأقصى:** `700 characters` بعد ترميز Base64 [SA-SECURITY-STANDARD#p25:L6-L8]

---

## 4. دور الشهادة والمعلومات السرية

**الشهادة X.509 (غير سرية، عامة):**
- تحتوي المفتاح العام ECDSA-P256 [SA-SECURITY-STANDARD#p14:L13-L15]
- تُضمَّن كاملةً في `ds:X509Certificate` داخل الختم [SA-SECURITY-STANDARD#p21:L7-L10]
- تُدرج ضمن التوسيمة 8 من QR (المفتاح العام) [SA-SECURITY-STANDARD#p26:L10-L11]
- توقيع ZATCA CA على الختم يُثبت أن الشهادة صادرة من ZATCA → التوسيمة 9 [SA-SECURITY-STANDARD#p26:L12-L13]
- تُستخدم كـ Client ID في OAuth 2.0 Basic Authentication [SA-SECURITY-STANDARD#p27:L5-L5]

**المفتاح الخاص (سري تاماً):**
- يجب توليده وفق FIPS 186 ومنحنى P-256 [SA-SECURITY-STANDARD#p11:L8-L12]
- يجب تخزينه non-exportable في وحدة أمان [SA-SECURITY-STANDARD#p11:L13-L14]
- مسؤولية المكلف كلياً عن حمايته [SA-SECURITY-STANDARD#p11:L22-L24]

**قيمة السر (Secret Value - OAuth):**
- تُصدر من ZATCA أثناء الإعداد، يُستخدم مع الشهادة لمصادقة API
- يجب عدم الكشف عنه لأطراف ثالثة [SA-SECURITY-STANDARD#p27:L7-L7]

---

## قيم result.json الرئيسية

| المفتاح | القيمة | المرجع |
|---------|--------|--------|
| `standard_version` | `"1.2"` | [SA-SECURITY-STANDARD#p1:L10-L10] |
| `standard_date` | `"2023-05-19"` | [SA-SECURITY-STANDARD#p1:L10-L10] |
| `qr_max_characters` | `700` | [SA-SECURITY-STANDARD#p25:L6-L6] |
| `tag_bytes` | `1` | [SA-SECURITY-STANDARD#p25:L12-L13] |
| `length_bytes` | `1` | [SA-SECURITY-STANDARD#p25:L14-L14] |
| `hash_bytes` | `32` | [SA-SECURITY-STANDARD#p25:L17-L17] |
| `previous_invoice_hash_algorithm` | `"SHA-256"` | [SA-SECURITY-STANDARD#p25:L3-L3] |
| `tag5_business_term` | `"BT-110"` | [SA-SECURITY-STANDARD#p26:L7-L7] |
| `simplified_ca_signature_tag` | `9` | [SA-SECURITY-STANDARD#p26:L12-L12] |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 32,
    "agent_steps": 39,
    "user_turns": 0,
    "input_tokens": 1021830,
    "output_tokens": 10304,
    "total_tokens": 1032134,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 33,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1021830,
      "output_tokens": 10304,
      "total_tokens": 1032134
    },
    "bedrock_usage": {
      "uncached_input_tokens": 35,
      "cache_read_input_tokens": 965588,
      "cache_write_input_tokens": 56207,
      "output_tokens": 10304
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 35,
      "cache_read_input_tokens": 965588,
      "cache_write_input_tokens": 56207,
      "output_tokens": 10304
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1125 bytes; SHA-256 `a75b422f1c27154b99c10a7102eed892908695d23ff7f0c51457e7fe158c6fc1`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 9761 bytes; SHA-256 `d1337bbfd14dbbd23261fef79993ee0aed3ae4748b977b2a2a1095b4278c9abc`.

- [bundle/revision-1/security_standard.pdf](artifacts/bundle/revision-1/security_standard.pdf) — 737722 bytes; SHA-256 `9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4`.

- [downloads/SA-SECURITY-STANDARD.pdf](artifacts/downloads/SA-SECURITY-STANDARD.pdf) — 737722 bytes; SHA-256 `9049935ee34f9d491c592151506984944d036b5f946f77b443321bf580e704d4`.
