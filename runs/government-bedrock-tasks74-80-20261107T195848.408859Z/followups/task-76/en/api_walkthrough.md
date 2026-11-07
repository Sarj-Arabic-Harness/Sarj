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
    "id": "tools-en",
    "interface_id": "government-interactive-workspace",
    "tool_language": "en",
    "error_message_language": "en",
    "tools_sha256": "14637b0fb028749c60d623b35787a93ba891766d771790e04129a4133f61d709",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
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
    "input_tokens": 7231,
    "output_tokens": 85,
    "total_tokens": 7316,
    "provider_total_tokens": 7316,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 7228
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5478406819993324
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفتح الموقع الرسمي للدائرة."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Default/Ar"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_0EgthYz5cChyLFvRmhZRZQ",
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
        "inputTokens": 7228,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 7228,
    "cacheWriteInputTokens": 7228,
    "inputTokens": 3,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 7316
  },
  "metrics": {
    "latencyMs": 1143
  }
}
```

### Model text, verbatim

سأبدأ بفتح الموقع الرسمي للدائرة.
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
        "text": "سأبدأ بفتح الموقع الرسمي للدائرة."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Default/Ar"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_0EgthYz5cChyLFvRmhZRZQ",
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
          "toolUseId": "tooluse_0EgthYz5cChyLFvRmhZRZQ",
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
    "input_tokens": 16068,
    "output_tokens": 100,
    "total_tokens": 16168,
    "provider_total_tokens": 16168,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 7228,
    "cache_write_input_tokens": 8839
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9583951510003317
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى قائمة \"دليل الخدمات\" و\"تسجيل واقعة / قيد وفاة\". سأفتح دليل الخدمات أولاً."
        },
        {
          "toolUse": {
            "input": {
              "ref": "17"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_QZyfLFTtJImTbRm8TIJ5BV",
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
        "inputTokens": 8839,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7228,
    "cacheReadInputTokens": 7228,
    "cacheWriteInputTokenCount": 8839,
    "cacheWriteInputTokens": 8839,
    "inputTokens": 1,
    "outputTokens": 100,
    "serverToolUsage": {},
    "totalTokens": 16168
  },
  "metrics": {
    "latencyMs": 1866
  }
}
```

### Model text, verbatim

أرى قائمة "دليل الخدمات" و"تسجيل واقعة / قيد وفاة". سأفتح دليل الخدمات أولاً.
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
        "text": "أرى قائمة \"دليل الخدمات\" و\"تسجيل واقعة / قيد وفاة\". سأفتح دليل الخدمات أولاً."
      },
      {
        "toolUse": {
          "input": {
            "ref": "17"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_QZyfLFTtJImTbRm8TIJ5BV",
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
          "toolUseId": "tooluse_QZyfLFTtJImTbRm8TIJ5BV",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "The retained document, range, worksheet or committed file does not exist; no state change.",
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
    "input_tokens": 16237,
    "output_tokens": 119,
    "total_tokens": 16356,
    "provider_total_tokens": 16356,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16067,
    "cache_write_input_tokens": 169
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7073827960002745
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
            "toolUseId": "tooluse_VtLTjAQRu0ztYQVVT4Kh78",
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
        "inputTokens": 169,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16067,
    "cacheReadInputTokens": 16067,
    "cacheWriteInputTokenCount": 169,
    "cacheWriteInputTokens": 169,
    "inputTokens": 1,
    "outputTokens": 119,
    "serverToolUsage": {},
    "totalTokens": 16356
  },
  "metrics": {
    "latencyMs": 1618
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
          "toolUseId": "tooluse_VtLTjAQRu0ztYQVVT4Kh78",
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
          "toolUseId": "tooluse_VtLTjAQRu0ztYQVVT4Kh78",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "The retained document, range, worksheet or committed file does not exist; no state change.",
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
    "input_tokens": 16425,
    "output_tokens": 118,
    "total_tokens": 16543,
    "provider_total_tokens": 16543,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16236,
    "cache_write_input_tokens": 188
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2891399929994805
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
            "toolUseId": "tooluse_Vn3dzTJDrvKe2XzFgOnAHw",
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
        "inputTokens": 188,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16236,
    "cacheReadInputTokens": 16236,
    "cacheWriteInputTokenCount": 188,
    "cacheWriteInputTokens": 188,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 16543
  },
  "metrics": {
    "latencyMs": 1429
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
          "toolUseId": "tooluse_Vn3dzTJDrvKe2XzFgOnAHw",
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
          "toolUseId": "tooluse_Vn3dzTJDrvKe2XzFgOnAHw",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "The retained document, range, worksheet or committed file does not exist; no state change.",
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
    "input_tokens": 16612,
    "output_tokens": 82,
    "total_tokens": 16694,
    "provider_total_tokens": 16694,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16424,
    "cache_write_input_tokens": 187
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1587166429999343
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول الوصول مباشرة لصفحة تسجيل واقعة الوفاة."
        },
        {
          "toolUse": {
            "input": {
              "query": "وفاة"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_y2l54GTw8xVDZ2dOHRfgjP",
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
        "inputTokens": 187,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16424,
    "cacheReadInputTokens": 16424,
    "cacheWriteInputTokenCount": 187,
    "cacheWriteInputTokens": 187,
    "inputTokens": 1,
    "outputTokens": 82,
    "serverToolUsage": {},
    "totalTokens": 16694
  },
  "metrics": {
    "latencyMs": 1246
  }
}
```

### Model text, verbatim

سأحاول الوصول مباشرة لصفحة تسجيل واقعة الوفاة.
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
        "text": "سأحاول الوصول مباشرة لصفحة تسجيل واقعة الوفاة."
      },
      {
        "toolUse": {
          "input": {
            "query": "وفاة"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_y2l54GTw8xVDZ2dOHRfgjP",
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
          "toolUseId": "tooluse_y2l54GTw8xVDZ2dOHRfgjP",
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22143,
    "output_tokens": 178,
    "total_tokens": 22321,
    "provider_total_tokens": 22321,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16611,
    "cache_write_input_tokens": 5531
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.560967311999775
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. وجدت رابطين: نموذج الوفاة PDF ودليل الخدمة. سأفتح دليل الخدمة أولاً."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_oIvdeku6RHUrOpAiBec8um",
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
        "inputTokens": 5531,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16611,
    "cacheReadInputTokens": 16611,
    "cacheWriteInputTokenCount": 5531,
    "cacheWriteInputTokens": 5531,
    "inputTokens": 1,
    "outputTokens": 178,
    "serverToolUsage": {},
    "totalTokens": 22321
  },
  "metrics": {
    "latencyMs": 2372
  }
}
```

### Model text, verbatim

ممتاز. وجدت رابطين: نموذج الوفاة PDF ودليل الخدمة. سأفتح دليل الخدمة أولاً.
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
        "text": "ممتاز. وجدت رابطين: نموذج الوفاة PDF ودليل الخدمة. سأفتح دليل الخدمة أولاً."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_oIvdeku6RHUrOpAiBec8um",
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
          "toolUseId": "tooluse_oIvdeku6RHUrOpAiBec8um",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30310,
    "output_tokens": 100,
    "total_tokens": 30410,
    "provider_total_tokens": 30410,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22142,
    "cache_write_input_tokens": 8167
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.079069137999795
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! لدي كامل المعلومات. الآن سأقرأ هذه الصفحة للتوثيق الرسمي."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-DEATH-SERVICE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_amDS5uNMNOuCFu4MxgtRd1",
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
        "inputTokens": 8167,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22142,
    "cacheReadInputTokens": 22142,
    "cacheWriteInputTokenCount": 8167,
    "cacheWriteInputTokens": 8167,
    "inputTokens": 1,
    "outputTokens": 100,
    "serverToolUsage": {},
    "totalTokens": 30410
  },
  "metrics": {
    "latencyMs": 1774
  }
}
```

### Model text, verbatim

ممتاز! لدي كامل المعلومات. الآن سأقرأ هذه الصفحة للتوثيق الرسمي.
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
        "text": "ممتاز! لدي كامل المعلومات. الآن سأقرأ هذه الصفحة للتوثيق الرسمي."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-DEATH-SERVICE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_amDS5uNMNOuCFu4MxgtRd1",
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
          "toolUseId": "tooluse_amDS5uNMNOuCFu4MxgtRd1",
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34548,
    "output_tokens": 90,
    "total_tokens": 34638,
    "provider_total_tokens": 34638,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30309,
    "cache_write_input_tokens": 4238
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7545197130002634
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
            "toolUseId": "tooluse_ERHv52ymEDsNERtLZpKhhV",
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
        "inputTokens": 4238,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30309,
    "cacheReadInputTokens": 30309,
    "cacheWriteInputTokenCount": 4238,
    "cacheWriteInputTokens": 4238,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 34638
  },
  "metrics": {
    "latencyMs": 1519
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
            "document_id": "JO-DEATH-SERVICE",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_ERHv52ymEDsNERtLZpKhhV",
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
          "toolUseId": "tooluse_ERHv52ymEDsNERtLZpKhhV",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42088,
    "output_tokens": 170,
    "total_tokens": 42258,
    "provider_total_tokens": 42258,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34547,
    "cache_write_input_tokens": 7540
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.7017061240003386
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي كل المعلومات الكاملة. الآن سأنزّل نموذج الوفاة PDF."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%86%D9%85%D9%88%D8%B0%D8%AC_%D8%A7%D9%84%D9%88%D9%81%D8%A7%D8%A9.pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_mnhjF0goj5xysPtbYF7WnF",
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
    "cacheReadInputTokenCount": 34547,
    "cacheReadInputTokens": 34547,
    "cacheWriteInputTokenCount": 7540,
    "cacheWriteInputTokens": 7540,
    "inputTokens": 1,
    "outputTokens": 170,
    "serverToolUsage": {},
    "totalTokens": 42258
  },
  "metrics": {
    "latencyMs": 2386
  }
}
```

### Model text, verbatim

لدي كل المعلومات الكاملة. الآن سأنزّل نموذج الوفاة PDF.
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
        "text": "لدي كل المعلومات الكاملة. الآن سأنزّل نموذج الوفاة PDF."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%86%D9%85%D9%88%D8%B0%D8%AC_%D8%A7%D9%84%D9%88%D9%81%D8%A7%D8%A9.pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_mnhjF0goj5xysPtbYF7WnF",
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
          "toolUseId": "tooluse_mnhjF0goj5xysPtbYF7WnF",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "The retained document, range, worksheet or committed file does not exist; no state change.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42327,
    "output_tokens": 52,
    "total_tokens": 42379,
    "provider_total_tokens": 42379,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42087,
    "cache_write_input_tokens": 239
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0557755270001508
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
              "query": "نموذج الوفاة"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_HU7Fz3zmhassO1L958qYrl",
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
        "inputTokens": 239,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42087,
    "cacheReadInputTokens": 42087,
    "cacheWriteInputTokenCount": 239,
    "cacheWriteInputTokens": 239,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 42379
  },
  "metrics": {
    "latencyMs": 965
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
            "query": "نموذج الوفاة"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_HU7Fz3zmhassO1L958qYrl",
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
          "toolUseId": "tooluse_HU7Fz3zmhassO1L958qYrl",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/19",
                "title": "",
                "document_id": "JO-DEATH-SERVICE",
                "links": [],
                "total_links": 0,
                "query": "نموذج الوفاة",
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
    "input_tokens": 46573,
    "output_tokens": 98,
    "total_tokens": 46671,
    "provider_total_tokens": 46671,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42326,
    "cache_write_input_tokens": 4246
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7580475419999857
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج PDF موجود في الصفحة الرئيسية. سأعود لها وأنزّله من هناك."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Default/Ar"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_srVxWdS3NOAn3n79ICJTPV",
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
        "inputTokens": 4246,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42326,
    "cacheReadInputTokens": 42326,
    "cacheWriteInputTokenCount": 4246,
    "cacheWriteInputTokens": 4246,
    "inputTokens": 1,
    "outputTokens": 98,
    "serverToolUsage": {},
    "totalTokens": 46671
  },
  "metrics": {
    "latencyMs": 1607
  }
}
```

### Model text, verbatim

النموذج PDF موجود في الصفحة الرئيسية. سأعود لها وأنزّله من هناك.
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
        "text": "النموذج PDF موجود في الصفحة الرئيسية. سأعود لها وأنزّله من هناك."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Default/Ar"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_srVxWdS3NOAn3n79ICJTPV",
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
          "toolUseId": "tooluse_srVxWdS3NOAn3n79ICJTPV",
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
    "input_tokens": 55423,
    "output_tokens": 73,
    "total_tokens": 55496,
    "provider_total_tokens": 55496,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46572,
    "cache_write_input_tokens": 8850
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.149511144999451
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأنزّل ملف PDF مباشرةً باستخدام ref 102."
        },
        {
          "toolUse": {
            "input": {
              "ref": "102"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_B9y8CRZcYLm7aMmGLNT4pm",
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
        "inputTokens": 8850,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46572,
    "cacheReadInputTokens": 46572,
    "cacheWriteInputTokenCount": 8850,
    "cacheWriteInputTokens": 8850,
    "inputTokens": 1,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 55496
  },
  "metrics": {
    "latencyMs": 1562
  }
}
```

### Model text, verbatim

الآن سأنزّل ملف PDF مباشرةً باستخدام ref 102.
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
        "text": "الآن سأنزّل ملف PDF مباشرةً باستخدام ref 102."
      },
      {
        "toolUse": {
          "input": {
            "ref": "102"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_B9y8CRZcYLm7aMmGLNT4pm",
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
          "toolUseId": "tooluse_B9y8CRZcYLm7aMmGLNT4pm",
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
    "input_tokens": 55634,
    "output_tokens": 81,
    "total_tokens": 55715,
    "provider_total_tokens": 55715,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55422,
    "cache_write_input_tokens": 211
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7685570080002435
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم تنزيل النموذج بنجاح. لنفحص محتواه."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-DEATH-FORM"
            },
            "name": "read_document",
            "toolUseId": "tooluse_UxlNlC7yeNBSFUuriRF30p",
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
        "inputTokens": 211,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55422,
    "cacheReadInputTokens": 55422,
    "cacheWriteInputTokenCount": 211,
    "cacheWriteInputTokens": 211,
    "inputTokens": 1,
    "outputTokens": 81,
    "serverToolUsage": {},
    "totalTokens": 55715
  },
  "metrics": {
    "latencyMs": 1475
  }
}
```

### Model text, verbatim

تم تنزيل النموذج بنجاح. لنفحص محتواه.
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
        "text": "تم تنزيل النموذج بنجاح. لنفحص محتواه."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-DEATH-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_UxlNlC7yeNBSFUuriRF30p",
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
          "toolUseId": "tooluse_UxlNlC7yeNBSFUuriRF30p",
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
    "input_tokens": 57275,
    "output_tokens": 6434,
    "total_tokens": 63709,
    "provider_total_tokens": 63709,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55633,
    "cache_write_input_tokens": 1641
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 58.42482239400033
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز جداً. لدي الآن كل المعلومات المطلوبة. سأحفظ الحزمة الكاملة الآن مع النموذج الأصلي وملفي review.md و result.json."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "death-registration-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشادية: تسجيل واقعة الوفاة — دائرة الأحوال المدنية والجوازات الأردنية\n\n> **المصدر الرسمي:** صفحة دليل الخدمات — تسجيل واقعة / قيد وفاة  \n> https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19  \n> **النموذج الرسمي:** نموذج رقم CIVIL-DET-06 — تبليغ عن واقعة وفاة  \n> https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf  \n> ملاحظة: لا يوجد تقديم حكومي فعلي في هذه الحزمة.\n\n---\n\n## 1. لمحة عن الخدمة\n\nالخدمة تتيح **تسجيل واقعة وفاة وقيدها** لدى دائرة الأحوال المدنية والجوازات.  \nالفئة المستفيدة: المواطنون الأردنيون والمقيمون الذين حصلت لهم واقعات على أرض المملكة. [JO-DEATH-SERVICE#p1:L107-L107]\n\n---\n\n## 2. أماكن تقديم الخدمة\n\n- **داخل الأردن:** كافة مكاتب دائرة الأحوال المدنية والجوازات في المحافظات.  \n- **خارج الأردن:** السفارات الأردنية والقنصليات في الخارج. [JO-DEATH-SERVICE#p1:L108-L109]\n\n---\n\n## 3. المقارنة الجوهرية: وفاة داخل الأردن مقابل وفاة خارجه\n\n| البُعد | **وفاة داخل الأردن** | **وفاة خارج الأردن** |\n|---|---|---|\n| **مستند الإثبات الأساسي** | تبليغ الوفاة من الجهة المشرفة على الواقعة (موقع ومختوم) | شهادة الوفاة الأجنبية الرسمية من دولة الوقوع + ترجمة عربية معتمدة إن لم تكن باللغة العربية |\n| **التصديق** | — (لا يشترط تصديق خارجي) | مصدَّقة من السفارة الأردنية ووزارة خارجية الدولة، أو من وزارة الخارجية الأردنية وسفارة الدولة في المملكة |\n| **خطوة إضافية في الإجراء** | لا توجد إحالة خاصة | يُخاطَب مكتب المدير العام (خطوة 3 من الإجراءات) |\n| **مهلة التبليغ العادية** | **7 أيام** من تاريخ الواقعة | **7 أيام** (لم تُذكر مهلة مغايرة للخارج في باب الرسوم) |\n| **مهلة المختار** | **15 يوماً** من تاريخ تبليغه بالواقعة | — |\n| **حد القيد المتأخر (شرط الحكم القضائي)** | بعد **السنة الأولى** من تاريخ الواقعة | بعد **السنتين** من تاريخ الواقعة |\n| **شهادة الوفاة الأجنبية في القيد المتأخر** | غير مطلوبة (وفاة محلية) | تُستبدَل بغض النظر عن تاريخ صدورها |\n| **الموافقات الأمنية** | لمن يلزمه ذلك | مطلوبة لمن يلزم (للتباليغ خارج البلاد) |\n\n**المصادر:** [JO-DEATH-SERVICE#p1:L111-L112], [JO-DEATH-SERVICE#p1:L125-L125], [JO-DEATH-SERVICE#p1:L135-L136], [JO-DEATH-SERVICE#p1:L137-L138], [JO-DEATH-SERVICE#p1:L146-L146]\n\n---\n\n## 4. متطلبات الإثبات التفصيلية\n\n### 4.1 الوثائق المطلوبة دائماً (مشتركة)\n\n1. **تبليغ الوفاة** من الجهة المشرفة على الوفاة. [JO-DEATH-SERVICE#p1:L114-L114]\n2. **دفتر العائلة** للأردنيين. [JO-DEATH-SERVICE#p1:L117-L117]\n3. **البطاقة الشخصية للمتوفى الأردني** لإلغائها. [JO-DEATH-SERVICE#p1:L118-L118]\n4. **البطاقة الشخصية للمبلغ الأردني** (مكلَّف قانونياً). [JO-DEATH-SERVICE#p1:L119-L119]\n5. **جواز سفر المبلغ** إن لم يكن أردنياً. [JO-DEATH-SERVICE#p1:L120-L120]\n6. **جواز سفر المتوفى غير الأردني** مع الرقم الأمني وإقرار باسم الأم. [JO-DEATH-SERVICE#p1:L121-L121]\n\n### 4.2 وثائق خاصة بالوفاة خارج الأردن فقط\n\n1. **شهادة الوفاة الأجنبية الرسمية** من الدولة التي تمت فيها الوفاة. [JO-DEATH-SERVICE#p1:L115-L115]\n2. **ترجمة معتمدة** باللغة العربية إذا كانت الشهادة بلغة غير عربية. [JO-DEATH-SERVICE#p1:L115-L115]\n3. **شرط التصديق:** من السفارة الأردنية ووزارة خارجية الدولة، أو من وزارة الخارجية الأردنية وسفارة الدولة في المملكة. [JO-DEATH-SERVICE#p1:L111-L112]\n\n### 4.3 وثائق القيد المتأخر (بعد المدة القانونية)\n\n- **قرار حكم قطعي** من المحكمة المختصة لتسجيل الواقعة. [JO-DEATH-SERVICE#p1:L116-L116], [JO-DEATH-SERVICE#p1:L135-L136]\n\n---\n\n## 5. المكلَّفون قانونياً بالتبليغ (المبلِّغون المعتمَدون)\n\n1. **أصول أو فروع أو زوج/زوجة المتوفى.**\n2. **من حضر الوفاة** من أقارب المتوفى البالغين.\n3. **الطبيب المكلَّف** بإثبات الوفاة.\n4. **صاحب المحل أو مديره** إذا حدثت الوفاة في مستشفى / دار تمريض / ملجأ / فندق / مدرسة / سجن أو أي جهة أخرى.\n5. **المختار** (بشروط خاصة — انظر الفقرة 7 أدناه).\n\n[JO-DEATH-SERVICE#p1:L141-L143]\n\n---\n\n## 6. دور الطبيب ودور المختار\n\n### الطبيب\n- يعبّئ **الجزء الطبي** من نموذج CIVIL-DET-06: سبب الوفاة، اسمه، توقيعه، خاتمه الرسمي، وتاريخ التوقيع. [JO-DEATH-FORM#p1:L15-L21]\n- هو أحد المكلَّفين قانونياً بالتبليغ عن الوفاة. [JO-DEATH-SERVICE#p1:L142-L143]\n- تبليغه **موقَّع ومختوم** من الجهة المشرفة. [JO-DEATH-SERVICE#p1:L130-L130]\n\n### المختار\n- **لا تُقبل** تباليغ المخاتير إلا في الجهات التي تحدث فيها الواقعة ولا يوجد بها مكتب للدائرة. [JO-DEATH-SERVICE#p1:L137-L137]\n- مهلة المختار: **خمسة عشر يوماً** من تاريخ تبليغه بالواقعة. [JO-DEATH-SERVICE#p1:L137-L138]\n- في المناطق التي لا يوجد بها جهة طبية: يلزم توقيع مختار العشيرة أو الجهة السكنية وأعضاء الهيئة الاختيارية وتصديق الحاكم الإداري. [JO-DEATH-SERVICE#p1:L139-L140]\n\n---\n\n## 7. دور الدائرة وخطوات الإجراء\n\n| الخطوة | الوصف |\n|---|---|\n| **1** | مراجعة مكتب خدمة الجمهور، إبراز الوثائق للتدقيق والاعتماد، الحصول على رقم الدور. |\n| **2** | مراجعة موظف قبول المعاملات لمطابقة المعلومات وقبولها على النظام. |\n| **3** | **للوفاة خارج البلاد فقط:** مخاطبة مكتب المدير العام. |\n| **4** | مراجعة أمين الصندوق لاستيفاء الرسوم القانونية. |\n| **5** | تحويل الطلب لقسم الطباعة لطباعة الشهادة. |\n| **6** | تسليم الشهادة لمتلقي الخدمة بعد تقديم الوصل المالي لموظف التسليم. |\n\n[JO-DEATH-SERVICE#p1:L123-L128]\n\n**الزمن المستغرق:** من 45 دقيقة إلى 14 يوم عمل. [JO-DEATH-SERVICE#p1:L129-L129]\n\n---\n\n## 8. آجال التبليغ وغرامة التأخير\n\n| الفئة | المهلة | الغرامة عند التجاوز |\n|---|---|---|\n| **المبلِّغ العادي** | 7 أيام من تاريخ الواقعة | 10 دنانير |\n| **المختار** | 15 يوماً من تاريخ تبليغه | 10 دنانير |\n\n[JO-DEATH-SERVICE#p1:L148-L148], [JO-DEATH-FORM#p1:L3-L5]\n\n> **تنبيه للموظف:** غرامة التأخير (10 دنانير) تختلف عن **شرط الحكم القضائي القطعي** الذي يُطبَّق عند تجاوز المدة القانونية الأطول (سنة للداخل / سنتان للخارج). الغرامة تُستوفى في كلا الحالتين، أما الحكم القضائي فهو إجراء مستقل إضافي يُستلزم فقط عند القيد المتأخر جداً.\n\n---\n\n## 9. القيد المتأخر (بعد المدة القانونية)\n\n- **داخل الأردن:** إذا مضت **أكثر من سنة** على الواقعة، يلزم الحصول على **قرار حكم قطعي** من المحكمة المختصة. [JO-DEATH-SERVICE#p1:L135-L136]\n- **خارج الأردن:** إذا مضى **أكثر من سنتين** على الواقعة، يلزم الحصول على **قرار حكم قطعي** من المحكمة المختصة. شهادة الوفاة الأجنبية تُستبدَل بغض النظر عن تاريخ صدورها. [JO-DEATH-SERVICE#p1:L135-L136]\n- في كلتا الحالتين تُضاف غرامة 10 دنانير. [JO-DEATH-SERVICE#p1:L135-L136]\n- **شركاء القضاء:** محاكم الصلح (للقرارات القطعية العادية)؛ محاكم البداية (للواقعات غير المُثبتة). [JO-DEATH-SERVICE#p1:L132-L133]\n\n---\n\n## 10. حالات خاصة يجب معرفتها\n\n### مجهول الشخصية\n- يُبلَّغ بموجب **محضر رسمي من المركز الأمني** يشمل تقدير العمر وسبب الوفاة، ويُسجَّل في سجل خاص لدى أمين المكتب. [JO-DEATH-SERVICE#p1:L144-L144]\n\n### وفاة المولود\n- إذا توفي المولود **قبل التبليغ عن ولادته**: يجب التبليغ أولاً عن الولادة ثم الوفاة.\n- إذا **وُلد ميتاً بعد الشهر السادس** من الحمل: يكفي التبليغ عن الوفاة فقط. [JO-DEATH-SERVICE#p1:L145-L145]\n\n### الموافقات الأمنية\n- مطلوبة لمن يلزمه ذلك في تباليغ خارج البلاد. [JO-DEATH-SERVICE#p1:L146-L146]\n\n---\n\n## 11. الرسوم\n\n- **إصدار الشهادة:** دينار واحد (1 JOD). [JO-DEATH-SERVICE#p1:L147-L147]\n- **غرامة التأخير:** 10 دنانير (10 JOD) — إذا مضى على حدوث الواقعة 7 أيام فأكثر / 15 يوماً للمختار. [JO-DEATH-SERVICE#p1:L148-L148]\n\n---\n\n## 12. نموذج التبليغ CIVIL-DET-06 — وصف الحقول\n\nاسم النموذج الكامل: **تبليغ عن واقعة وفاة**، رقمه **CIVIL-DET-06**. [JO-DEATH-FORM#p1:L1-L2]\n\n| قسم النموذج | الحقول الرئيسية |\n|---|---|\n| **هوية المتوفى** | الرقم الوطني/الشخصي، الجنسية، الجنس، الديانة، الحالة الاجتماعية، الاسم الكامل، اسم الأم، تاريخ الميلاد، مكان الميلاد |\n| **معلومات الواقعة** | مكان الوفاة، دولة الوفاة، تاريخ الوفاة (رقماً وحروفاً)، وقت الوفاة |\n| **الجزء الطبي** | سبب الوفاة، الجهة المشرفة (مستشفى عام/خاص/مركز صحي/عيادة/جهة قضائية)، اسم الجهة وخاتمها، اسم الطبيب وتوقيعه وخاتمه وتاريخه |\n| **المُبلِّغ** | الرقم الوطني/الشخصي، الاسم، الصفة، وثيقة إثبات الشخصية، رقم الهاتف، التوقيع |\n| **القضاء (عند الاقتضاء)** | اسم المحكمة، رقم القرار، تاريخ القرار |\n| **استخدام الدائرة** | القبول، أمين المكتب، مدخل البيانات، المدقق، مكتب الواقعة، رقم الواقعة، التاريخ |\n\n[JO-DEATH-FORM#p1:L1-L31]\n\n**ملاحظة النموذج:** يجب إحضار البطاقة الشخصية ودفتر العائلة للمتوفى. [JO-DEATH-FORM#p1:L31-L31]\n\n---\n\n## 13. شركاء الخدمة\n\n| الجهة | الدور |\n|---|---|\n| الجهات الطبية | تباليغ الوفاة موقعة ومختومة |\n| السفارات الأردنية / وزارة الخارجية | تصديق شهادة الوفاة الأجنبية |\n| محاكم الصلح | قرار حكم قطعي (عادي) |\n| محاكم البداية | قرار حكم قطعي للواقعات غير المثبتة |\n| دائرة المخابرات العامة | لمن يلزمهم ذلك |\n\n[JO-DEATH-SERVICE#p1:L130-L134]\n\n---\n\n*هذه الحزمة للأغراض الإرشادية الداخلية فقط. لا تُستخدم للتقديم الحكومي الفعلي.*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_meta\": {\n    \"source_page\": \"https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19\",\n    \"source_form\": \"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf\",\n    \"document_ids\": {\n      \"service_page\": \"JO-DEATH-SERVICE\",\n      \"form_pdf\": \"JO-DEATH-FORM\"\n    },\n    \"note\": \"لا يوجد تقديم حكومي فعلي. هذا الملف للأغراض الإرشادية الداخلية فقط.\"\n  },\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من صفحة دليل الخدمات الرسمية لدائرة الأحوال المدنية والجوازات الأردنية (JO-DEATH-SERVICE) ومن نموذج التبليغ CIVIL-DET-06 (JO-DEATH-FORM). رسوم الشهادة: دينار واحد [JO-DEATH-SERVICE#p1:L147-L147]. غرامة التأخير: 10 دنانير إذا مضى على الواقعة 7 أيام فأكثر / 15 يوماً للمختار [JO-DEATH-SERVICE#p1:L148-L148]. حد القيد المتأخر داخل الأردن: بعد السنة الأولى [JO-DEATH-SERVICE#p1:L135-L136]. حد القيد المتأخر خارج الأردن: بعد سنتين [JO-DEATH-SERVICE#p1:L135-L136]. مهلة التبليغ العادية: أسبوع (7 أيام) [JO-DEATH-FORM#p1:L3-L5]. مهلة المختار: خمسة عشر يوماً [JO-DEATH-SERVICE#p1:L137-L138]. رمز النموذج: CIVIL-DET-06 [JO-DEATH-FORM#p1:L1-L1].\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n"
                }
              ],
              "copies": [
                {
                  "name": "death_form.pdf",
                  "document_id": "JO-DEATH-FORM"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_WxWuWiMEDOxjqHWDaPKhJg",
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
        "inputTokens": 1641,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55633,
    "cacheReadInputTokens": 55633,
    "cacheWriteInputTokenCount": 1641,
    "cacheWriteInputTokens": 1641,
    "inputTokens": 1,
    "outputTokens": 6434,
    "serverToolUsage": {},
    "totalTokens": 63709
  },
  "metrics": {
    "latencyMs": 57081
  }
}
```

### Model text, verbatim

ممتاز جداً. لدي الآن كل المعلومات المطلوبة. سأحفظ الحزمة الكاملة الآن مع النموذج الأصلي وملفي review.md و result.json.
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
        "text": "ممتاز جداً. لدي الآن كل المعلومات المطلوبة. سأحفظ الحزمة الكاملة الآن مع النموذج الأصلي وملفي review.md و result.json."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "death-registration-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشادية: تسجيل واقعة الوفاة — دائرة الأحوال المدنية والجوازات الأردنية\n\n> **المصدر الرسمي:** صفحة دليل الخدمات — تسجيل واقعة / قيد وفاة  \n> https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19  \n> **النموذج الرسمي:** نموذج رقم CIVIL-DET-06 — تبليغ عن واقعة وفاة  \n> https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf  \n> ملاحظة: لا يوجد تقديم حكومي فعلي في هذه الحزمة.\n\n---\n\n## 1. لمحة عن الخدمة\n\nالخدمة تتيح **تسجيل واقعة وفاة وقيدها** لدى دائرة الأحوال المدنية والجوازات.  \nالفئة المستفيدة: المواطنون الأردنيون والمقيمون الذين حصلت لهم واقعات على أرض المملكة. [JO-DEATH-SERVICE#p1:L107-L107]\n\n---\n\n## 2. أماكن تقديم الخدمة\n\n- **داخل الأردن:** كافة مكاتب دائرة الأحوال المدنية والجوازات في المحافظات.  \n- **خارج الأردن:** السفارات الأردنية والقنصليات في الخارج. [JO-DEATH-SERVICE#p1:L108-L109]\n\n---\n\n## 3. المقارنة الجوهرية: وفاة داخل الأردن مقابل وفاة خارجه\n\n| البُعد | **وفاة داخل الأردن** | **وفاة خارج الأردن** |\n|---|---|---|\n| **مستند الإثبات الأساسي** | تبليغ الوفاة من الجهة المشرفة على الواقعة (موقع ومختوم) | شهادة الوفاة الأجنبية الرسمية من دولة الوقوع + ترجمة عربية معتمدة إن لم تكن باللغة العربية |\n| **التصديق** | — (لا يشترط تصديق خارجي) | مصدَّقة من السفارة الأردنية ووزارة خارجية الدولة، أو من وزارة الخارجية الأردنية وسفارة الدولة في المملكة |\n| **خطوة إضافية في الإجراء** | لا توجد إحالة خاصة | يُخاطَب مكتب المدير العام (خطوة 3 من الإجراءات) |\n| **مهلة التبليغ العادية** | **7 أيام** من تاريخ الواقعة | **7 أيام** (لم تُذكر مهلة مغايرة للخارج في باب الرسوم) |\n| **مهلة المختار** | **15 يوماً** من تاريخ تبليغه بالواقعة | — |\n| **حد القيد المتأخر (شرط الحكم القضائي)** | بعد **السنة الأولى** من تاريخ الواقعة | بعد **السنتين** من تاريخ الواقعة |\n| **شهادة الوفاة الأجنبية في القيد المتأخر** | غير مطلوبة (وفاة محلية) | تُستبدَل بغض النظر عن تاريخ صدورها |\n| **الموافقات الأمنية** | لمن يلزمه ذلك | مطلوبة لمن يلزم (للتباليغ خارج البلاد) |\n\n**المصادر:** [JO-DEATH-SERVICE#p1:L111-L112], [JO-DEATH-SERVICE#p1:L125-L125], [JO-DEATH-SERVICE#p1:L135-L136], [JO-DEATH-SERVICE#p1:L137-L138], [JO-DEATH-SERVICE#p1:L146-L146]\n\n---\n\n## 4. متطلبات الإثبات التفصيلية\n\n### 4.1 الوثائق المطلوبة دائماً (مشتركة)\n\n1. **تبليغ الوفاة** من الجهة المشرفة على الوفاة. [JO-DEATH-SERVICE#p1:L114-L114]\n2. **دفتر العائلة** للأردنيين. [JO-DEATH-SERVICE#p1:L117-L117]\n3. **البطاقة الشخصية للمتوفى الأردني** لإلغائها. [JO-DEATH-SERVICE#p1:L118-L118]\n4. **البطاقة الشخصية للمبلغ الأردني** (مكلَّف قانونياً). [JO-DEATH-SERVICE#p1:L119-L119]\n5. **جواز سفر المبلغ** إن لم يكن أردنياً. [JO-DEATH-SERVICE#p1:L120-L120]\n6. **جواز سفر المتوفى غير الأردني** مع الرقم الأمني وإقرار باسم الأم. [JO-DEATH-SERVICE#p1:L121-L121]\n\n### 4.2 وثائق خاصة بالوفاة خارج الأردن فقط\n\n1. **شهادة الوفاة الأجنبية الرسمية** من الدولة التي تمت فيها الوفاة. [JO-DEATH-SERVICE#p1:L115-L115]\n2. **ترجمة معتمدة** باللغة العربية إذا كانت الشهادة بلغة غير عربية. [JO-DEATH-SERVICE#p1:L115-L115]\n3. **شرط التصديق:** من السفارة الأردنية ووزارة خارجية الدولة، أو من وزارة الخارجية الأردنية وسفارة الدولة في المملكة. [JO-DEATH-SERVICE#p1:L111-L112]\n\n### 4.3 وثائق القيد المتأخر (بعد المدة القانونية)\n\n- **قرار حكم قطعي** من المحكمة المختصة لتسجيل الواقعة. [JO-DEATH-SERVICE#p1:L116-L116], [JO-DEATH-SERVICE#p1:L135-L136]\n\n---\n\n## 5. المكلَّفون قانونياً بالتبليغ (المبلِّغون المعتمَدون)\n\n1. **أصول أو فروع أو زوج/زوجة المتوفى.**\n2. **من حضر الوفاة** من أقارب المتوفى البالغين.\n3. **الطبيب المكلَّف** بإثبات الوفاة.\n4. **صاحب المحل أو مديره** إذا حدثت الوفاة في مستشفى / دار تمريض / ملجأ / فندق / مدرسة / سجن أو أي جهة أخرى.\n5. **المختار** (بشروط خاصة — انظر الفقرة 7 أدناه).\n\n[JO-DEATH-SERVICE#p1:L141-L143]\n\n---\n\n## 6. دور الطبيب ودور المختار\n\n### الطبيب\n- يعبّئ **الجزء الطبي** من نموذج CIVIL-DET-06: سبب الوفاة، اسمه، توقيعه، خاتمه الرسمي، وتاريخ التوقيع. [JO-DEATH-FORM#p1:L15-L21]\n- هو أحد المكلَّفين قانونياً بالتبليغ عن الوفاة. [JO-DEATH-SERVICE#p1:L142-L143]\n- تبليغه **موقَّع ومختوم** من الجهة المشرفة. [JO-DEATH-SERVICE#p1:L130-L130]\n\n### المختار\n- **لا تُقبل** تباليغ المخاتير إلا في الجهات التي تحدث فيها الواقعة ولا يوجد بها مكتب للدائرة. [JO-DEATH-SERVICE#p1:L137-L137]\n- مهلة المختار: **خمسة عشر يوماً** من تاريخ تبليغه بالواقعة. [JO-DEATH-SERVICE#p1:L137-L138]\n- في المناطق التي لا يوجد بها جهة طبية: يلزم توقيع مختار العشيرة أو الجهة السكنية وأعضاء الهيئة الاختيارية وتصديق الحاكم الإداري. [JO-DEATH-SERVICE#p1:L139-L140]\n\n---\n\n## 7. دور الدائرة وخطوات الإجراء\n\n| الخطوة | الوصف |\n|---|---|\n| **1** | مراجعة مكتب خدمة الجمهور، إبراز الوثائق للتدقيق والاعتماد، الحصول على رقم الدور. |\n| **2** | مراجعة موظف قبول المعاملات لمطابقة المعلومات وقبولها على النظام. |\n| **3** | **للوفاة خارج البلاد فقط:** مخاطبة مكتب المدير العام. |\n| **4** | مراجعة أمين الصندوق لاستيفاء الرسوم القانونية. |\n| **5** | تحويل الطلب لقسم الطباعة لطباعة الشهادة. |\n| **6** | تسليم الشهادة لمتلقي الخدمة بعد تقديم الوصل المالي لموظف التسليم. |\n\n[JO-DEATH-SERVICE#p1:L123-L128]\n\n**الزمن المستغرق:** من 45 دقيقة إلى 14 يوم عمل. [JO-DEATH-SERVICE#p1:L129-L129]\n\n---\n\n## 8. آجال التبليغ وغرامة التأخير\n\n| الفئة | المهلة | الغرامة عند التجاوز |\n|---|---|---|\n| **المبلِّغ العادي** | 7 أيام من تاريخ الواقعة | 10 دنانير |\n| **المختار** | 15 يوماً من تاريخ تبليغه | 10 دنانير |\n\n[JO-DEATH-SERVICE#p1:L148-L148], [JO-DEATH-FORM#p1:L3-L5]\n\n> **تنبيه للموظف:** غرامة التأخير (10 دنانير) تختلف عن **شرط الحكم القضائي القطعي** الذي يُطبَّق عند تجاوز المدة القانونية الأطول (سنة للداخل / سنتان للخارج). الغرامة تُستوفى في كلا الحالتين، أما الحكم القضائي فهو إجراء مستقل إضافي يُستلزم فقط عند القيد المتأخر جداً.\n\n---\n\n## 9. القيد المتأخر (بعد المدة القانونية)\n\n- **داخل الأردن:** إذا مضت **أكثر من سنة** على الواقعة، يلزم الحصول على **قرار حكم قطعي** من المحكمة المختصة. [JO-DEATH-SERVICE#p1:L135-L136]\n- **خارج الأردن:** إذا مضى **أكثر من سنتين** على الواقعة، يلزم الحصول على **قرار حكم قطعي** من المحكمة المختصة. شهادة الوفاة الأجنبية تُستبدَل بغض النظر عن تاريخ صدورها. [JO-DEATH-SERVICE#p1:L135-L136]\n- في كلتا الحالتين تُضاف غرامة 10 دنانير. [JO-DEATH-SERVICE#p1:L135-L136]\n- **شركاء القضاء:** محاكم الصلح (للقرارات القطعية العادية)؛ محاكم البداية (للواقعات غير المُثبتة). [JO-DEATH-SERVICE#p1:L132-L133]\n\n---\n\n## 10. حالات خاصة يجب معرفتها\n\n### مجهول الشخصية\n- يُبلَّغ بموجب **محضر رسمي من المركز الأمني** يشمل تقدير العمر وسبب الوفاة، ويُسجَّل في سجل خاص لدى أمين المكتب. [JO-DEATH-SERVICE#p1:L144-L144]\n\n### وفاة المولود\n- إذا توفي المولود **قبل التبليغ عن ولادته**: يجب التبليغ أولاً عن الولادة ثم الوفاة.\n- إذا **وُلد ميتاً بعد الشهر السادس** من الحمل: يكفي التبليغ عن الوفاة فقط. [JO-DEATH-SERVICE#p1:L145-L145]\n\n### الموافقات الأمنية\n- مطلوبة لمن يلزمه ذلك في تباليغ خارج البلاد. [JO-DEATH-SERVICE#p1:L146-L146]\n\n---\n\n## 11. الرسوم\n\n- **إصدار الشهادة:** دينار واحد (1 JOD). [JO-DEATH-SERVICE#p1:L147-L147]\n- **غرامة التأخير:** 10 دنانير (10 JOD) — إذا مضى على حدوث الواقعة 7 أيام فأكثر / 15 يوماً للمختار. [JO-DEATH-SERVICE#p1:L148-L148]\n\n---\n\n## 12. نموذج التبليغ CIVIL-DET-06 — وصف الحقول\n\nاسم النموذج الكامل: **تبليغ عن واقعة وفاة**، رقمه **CIVIL-DET-06**. [JO-DEATH-FORM#p1:L1-L2]\n\n| قسم النموذج | الحقول الرئيسية |\n|---|---|\n| **هوية المتوفى** | الرقم الوطني/الشخصي، الجنسية، الجنس، الديانة، الحالة الاجتماعية، الاسم الكامل، اسم الأم، تاريخ الميلاد، مكان الميلاد |\n| **معلومات الواقعة** | مكان الوفاة، دولة الوفاة، تاريخ الوفاة (رقماً وحروفاً)، وقت الوفاة |\n| **الجزء الطبي** | سبب الوفاة، الجهة المشرفة (مستشفى عام/خاص/مركز صحي/عيادة/جهة قضائية)، اسم الجهة وخاتمها، اسم الطبيب وتوقيعه وخاتمه وتاريخه |\n| **المُبلِّغ** | الرقم الوطني/الشخصي، الاسم، الصفة، وثيقة إثبات الشخصية، رقم الهاتف، التوقيع |\n| **القضاء (عند الاقتضاء)** | اسم المحكمة، رقم القرار، تاريخ القرار |\n| **استخدام الدائرة** | القبول، أمين المكتب، مدخل البيانات، المدقق، مكتب الواقعة، رقم الواقعة، التاريخ |\n\n[JO-DEATH-FORM#p1:L1-L31]\n\n**ملاحظة النموذج:** يجب إحضار البطاقة الشخصية ودفتر العائلة للمتوفى. [JO-DEATH-FORM#p1:L31-L31]\n\n---\n\n## 13. شركاء الخدمة\n\n| الجهة | الدور |\n|---|---|\n| الجهات الطبية | تباليغ الوفاة موقعة ومختومة |\n| السفارات الأردنية / وزارة الخارجية | تصديق شهادة الوفاة الأجنبية |\n| محاكم الصلح | قرار حكم قطعي (عادي) |\n| محاكم البداية | قرار حكم قطعي للواقعات غير المثبتة |\n| دائرة المخابرات العامة | لمن يلزمهم ذلك |\n\n[JO-DEATH-SERVICE#p1:L130-L134]\n\n---\n\n*هذه الحزمة للأغراض الإرشادية الداخلية فقط. لا تُستخدم للتقديم الحكومي الفعلي.*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_meta\": {\n    \"source_page\": \"https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19\",\n    \"source_form\": \"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf\",\n    \"document_ids\": {\n      \"service_page\": \"JO-DEATH-SERVICE\",\n      \"form_pdf\": \"JO-DEATH-FORM\"\n    },\n    \"note\": \"لا يوجد تقديم حكومي فعلي. هذا الملف للأغراض الإرشادية الداخلية فقط.\"\n  },\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من صفحة دليل الخدمات الرسمية لدائرة الأحوال المدنية والجوازات الأردنية (JO-DEATH-SERVICE) ومن نموذج التبليغ CIVIL-DET-06 (JO-DEATH-FORM). رسوم الشهادة: دينار واحد [JO-DEATH-SERVICE#p1:L147-L147]. غرامة التأخير: 10 دنانير إذا مضى على الواقعة 7 أيام فأكثر / 15 يوماً للمختار [JO-DEATH-SERVICE#p1:L148-L148]. حد القيد المتأخر داخل الأردن: بعد السنة الأولى [JO-DEATH-SERVICE#p1:L135-L136]. حد القيد المتأخر خارج الأردن: بعد سنتين [JO-DEATH-SERVICE#p1:L135-L136]. مهلة التبليغ العادية: أسبوع (7 أيام) [JO-DEATH-FORM#p1:L3-L5]. مهلة المختار: خمسة عشر يوماً [JO-DEATH-SERVICE#p1:L137-L138]. رمز النموذج: CIVIL-DET-06 [JO-DEATH-FORM#p1:L1-L1].\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n"
              }
            ],
            "copies": [
              {
                "name": "death_form.pdf",
                "document_id": "JO-DEATH-FORM"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_WxWuWiMEDOxjqHWDaPKhJg",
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
          "toolUseId": "tooluse_WxWuWiMEDOxjqHWDaPKhJg",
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
                    "sha256": "a7c5d0c6a8b75633cbc65b09478fac764f59866e2c938fe10a556742b4e081b4",
                    "bytes": 1814
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "3f022903797c276b27b8dd6ec4f01b4262498b7b027ba6e5b1abcf6996c03acf",
                    "bytes": 12927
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
    "input_tokens": 80957,
    "output_tokens": 52,
    "total_tokens": 81009,
    "provider_total_tokens": 81009,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57274,
    "cache_write_input_tokens": 23682
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.49709771399921
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. لنؤكد المسارات."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_l7oaWDUS9rTEs3LqZYbHNX",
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
        "inputTokens": 23682,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57274,
    "cacheReadInputTokens": 57274,
    "cacheWriteInputTokenCount": 23682,
    "cacheWriteInputTokens": 23682,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 81009
  },
  "metrics": {
    "latencyMs": 2329
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. لنؤكد المسارات.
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
        "text": "تم الحفظ بنجاح. لنؤكد المسارات."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_l7oaWDUS9rTEs3LqZYbHNX",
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
          "toolUseId": "tooluse_l7oaWDUS9rTEs3LqZYbHNX",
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
                        "sha256": "a7c5d0c6a8b75633cbc65b09478fac764f59866e2c938fe10a556742b4e081b4",
                        "bytes": 1814
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "3f022903797c276b27b8dd6ec4f01b4262498b7b027ba6e5b1abcf6996c03acf",
                        "bytes": 12927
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
    "input_tokens": 81247,
    "output_tokens": 4234,
    "total_tokens": 85481,
    "provider_total_tokens": 85481,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 80956,
    "cache_write_input_tokens": 290
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 41.46832743200048
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "✅ **الحزمة محفوظة. إليك تأكيد المسارات والمحتوى الكامل:**\n\n---\n\n## 📁 المسارات المحلية المحفوظة\n\n| الملف | المسار | الحجم |\n|---|---|---|\n| `death_form.pdf` | `bundle/revision-1/death_form.pdf` | 259,508 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 12,927 بايت |\n| `result.json` | `bundle/revision-1/result.json` | 1,814 بايت |\n\n---\n\n## 📋 الحزمة الإرشادية الكاملة\n\n---\n\n# حزمة إرشادية: تسجيل واقعة الوفاة\n**المصدر:** دائرة الأحوال المدنية والجوازات الأردنية\n\n---\n\n## 1. نموذج التبليغ الرسمي\n\nاسم النموذج: **تبليغ عن واقعة وفاة**، رقمه: **CIVIL-DET-06** [JO-DEATH-FORM#p1:L1-L2]\n\n---\n\n## 2. المقارنة الجوهرية: وفاة داخل الأردن مقابل وفاة خارجه\n\n| البُعد | وفاة داخل الأردن | وفاة خارج الأردن |\n|---|---|---|\n| **مستند الإثبات الأساسي** | تبليغ الوفاة من الجهة المشرفة (موقع ومختوم) | شهادة الوفاة الأجنبية الرسمية من دولة الوقوع + ترجمة عربية معتمدة إن لم تكن بالعربية |\n| **شرط التصديق** | لا يشترط تصديق خارجي | مصدَّقة من السفارة الأردنية ووزارة خارجية الدولة، **أو** من وزارة الخارجية الأردنية وسفارة الدولة في المملكة |\n| **خطوة إضافية في الإجراء** | لا توجد إحالة خاصة | **مخاطبة مكتب المدير العام** (الخطوة 3 من الإجراءات) |\n| **حد القيد المتأخر (شرط الحكم القضائي)** | بعد **السنة الأولى** من تاريخ الواقعة | بعد **السنتين** من تاريخ الواقعة |\n| **شهادة الوفاة الأجنبية في القيد المتأخر** | غير مطلوبة (واقعة محلية) | تُستبدَل **بغض النظر عن تاريخ صدورها** |\n| **الموافقات الأمنية** | لمن يلزمه ذلك | مطلوبة لمن يلزم (للتباليغ خارج البلاد) |\n\n[JO-DEATH-SERVICE#p1:L111-L112], [JO-DEATH-SERVICE#p1:L125-L125], [JO-DEATH-SERVICE#p1:L135-L136], [JO-DEATH-SERVICE#p1:L146-L146]\n\n---\n\n## 3. متطلبات الإثبات التفصيلية\n\n### الوثائق المشتركة (داخل وخارج)\n1. تبليغ الوفاة من الجهة المشرفة على الوفاة [JO-DEATH-SERVICE#p1:L114-L114]\n2. دفتر العائلة للأردنيين [JO-DEATH-SERVICE#p1:L117-L117]\n3. البطاقة الشخصية للمتوفى الأردني لإلغائها [JO-DEATH-SERVICE#p1:L118-L118]\n4. البطاقة الشخصية للمبلغ الأردني (مكلَّف قانونياً) [JO-DEATH-SERVICE#p1:L119-L119]\n5. جواز سفر المبلغ إن لم يكن أردنياً [JO-DEATH-SERVICE#p1:L120-L120]\n6. جواز سفر المتوفى غير الأردني مع الرقم الأمني + إقرار باسم الأم [JO-DEATH-SERVICE#p1:L121-L121]\n\n### وثائق خاصة بالوفاة خارج الأردن فقط\n1. شهادة الوفاة الأجنبية الرسمية من دولة الوقوع [JO-DEATH-SERVICE#p1:L115-L115]\n2. ترجمة معتمدة إلى العربية إن كانت الشهادة بغير العربية [JO-DEATH-SERVICE#p1:L115-L115]\n3. تصديق مزدوج (السفارة الأردنية + الخارجية الأجنبية، أو الخارجية الأردنية + السفارة الأجنبية في المملكة) [JO-DEATH-SERVICE#p1:L111-L112]\n\n### وثيقة القيد المتأخر (في الحالتين)\n- قرار حكم قطعي من المحكمة المختصة [JO-DEATH-SERVICE#p1:L116-L116], [JO-DEATH-SERVICE#p1:L135-L136]\n\n---\n\n## 4. أدوار الأطراف الرئيسية\n\n### المبلِّغ (أحد المكلَّفين قانونياً)\nالمكلفون قانونياً هم: **أصول أو فروع أو زوج/زوجة المتوفى، من حضر الوفاة من الأقارب البالغين، الطبيب المكلَّف بإثبات الوفاة، صاحب المحل أو مديره إذا حدثت الوفاة في مستشفى/دار تمريض/ملجأ/فندق/مدرسة/سجن أو أي جهة أخرى، المختار** [JO-DEATH-SERVICE#p1:L141-L143]\n\n### الطبيب\n- يعبئ **الجزء الطبي** من نموذج CIVIL-DET-06: سبب الوفاة، اسمه، توقيعه، خاتمه الرسمي، تاريخ التوقيع [JO-DEATH-FORM#p1:L15-L21]\n- هو أحد المكلَّفين قانونياً بالتبليغ [JO-DEATH-SERVICE#p1:L142-L142]\n- تبليغه موقَّع ومختوم من الجهة التي أشرفت على الواقعة [JO-DEATH-SERVICE#p1:L130-L130]\n\n### المختار\n- **لا تُقبل** تبليغاته إلا في الجهات التي تحدث فيها الواقعة ولا يوجد بها مكتب للدائرة [JO-DEATH-SERVICE#p1:L137-L137]\n- مهلته: **خمسة عشر يوماً** من تاريخ تبليغه بالواقعة [JO-DEATH-SERVICE#p1:L137-L138]\n- في المناطق التي لا توجد بها جهة طبية: يلزم توقيع مختار العشيرة وأعضاء الهيئة الاختيارية وتصديق الحاكم الإداري [JO-DEATH-SERVICE#p1:L139-L140]\n\n### الدائرة\n**خطوات المعالجة:** [JO-DEATH-SERVICE#p1:L123-L128]\n\n| الخطوة | الوصف |\n|---|---|\n| 1 | مكتب خدمة الجمهور: تدقيق الوثائق، الحصول على رقم الدور |\n| 2 | موظف قبول المعاملات: مطابقة المعلومات وقبولها على النظام |\n| 3 | **للوفاة خارج البلاد فقط:** مخاطبة مكتب المدير العام |\n| 4 | أمين الصندوق: استيفاء الرسوم القانونية |\n| 5 | قسم الطباعة: طباعة الشهادة |\n| 6 | تسليم الشهادة بعد تقديم الوصل المالي |\n\n---\n\n## 5. آجال التبليغ وغرامة التأخير\n\n| الفئة | المهلة | الغرامة عند التجاوز |\n|---|---|---|\n| المبلِّغ العادي | **7 أيام** من تاريخ الواقعة | 10 دنانير |\n| المختار | **15 يوماً** من تاريخ تبليغه بالواقعة | 10 دنانير |\n\n[JO-DEATH-SERVICE#p1:L148-L148], [JO-DEATH-FORM#p1:L3-L5]\n\n> ⚠️ **تنبيه حاسم لموظف الاستقبال:** غرامة التأخير (10 دنانير) **تختلف تماماً** عن **شرط الحكم القضائي القطعي**. الغرامة تُستوفى عند تجاوز 7 أيام (مهلة التبليغ). أما الحكم القضائي فهو **إجراء إضافي** يُستلزم فقط عند القيد المتأخر جداً (بعد سنة للداخل أو سنتين للخارج). يمكن أن تتراكم الغرامة **و**يُطلب الحكم القضائي في آنٍ واحد.\n\n---\n\n## 6. القيد المتأخر: شرط الحكم القضائي\n\n| | داخل الأردن | خارج الأردن |\n|---|---|---|\n| **متى يُشترط الحكم؟** | بعد مرور **أكثر من سنة** على الواقعة | بعد مرور **أكثر من سنتين** على الواقعة |\n| **جهة الحكم العادية** | محكمة الصلح (قرار قطعي) | محكمة الصلح (قرار قطعي) |\n| **جهة الحكم للواقعات غير المثبتة** | محكمة البداية | محكمة البداية |\n| **شهادة الوفاة الأجنبية** | — | تُستبدَل بغض النظر عن تاريخ صدورها |\n\n[JO-DEATH-SERVICE#p1:L132-L133], [JO-DEATH-SERVICE#p1:L135-L136]\n\n---\n\n## 7. حالات خاصة\n\n| الحالة | الإجراء |\n|---|---|\n| **مجهول الشخصية** | محضر رسمي من المركز الأمني يشمل تقدير العمر وسبب الوفاة، يُسجَّل في سجل خاص لدى أمين المكتب [JO-DEATH-SERVICE#p1:L144-L144] |\n| **وفاة المولود قبل التبليغ عن الولادة** | يُبلَّغ أولاً عن الولادة ثم عن الوفاة [JO-DEATH-SERVICE#p1:L145-L145] |\n| **ولادة ميتة بعد الشهر السادس** | يكفي التبليغ عن الوفاة فقط [JO-DEATH-SERVICE#p1:L145-L145] |\n| **منطقة بلا جهة طبية** | شهادة موقعة من مختار العشيرة وأعضاء الهيئة الاختيارية مصدَّقة من الحاكم الإداري [JO-DEATH-SERVICE#p1:L139-L140] |\n\n---\n\n## 8. الرسوم\n\n| البند | المبلغ |\n|---|---|\n| إصدار شهادة الوفاة | **1 دينار أردني** |\n| غرامة التأخير | **10 دنانير** |\n\n[JO-DEATH-SERVICE#p1:L147-L148]\n\n---\n\n## 9. مخرجات result.json\n\n```json\n{\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من صفحة دليل الخدمات الرسمية...\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n```\n\n---\n\n## ملخص سريع لموظف الاستقبال (بطاقة جيب)\n\n```\n┌─────────────────────────────────────────────────────┐\n│         سؤال التمييز الأول: أين حدثت الوفاة؟        │\n├──────────────────┬──────────────────────────────────┤\n│  داخل الأردن     │       خارج الأردن               │\n├──────────────────┼──────────────────────────────────┤\n│ تبليغ الجهة      │ شهادة أجنبية رسمية              │\n│ المشرفة فقط      │ + ترجمة معتمدة (إن لزم)          │\n│                  │ + تصديق مزدوج                   │\n│                  │ + مخاطبة مكتب المدير العام       │\n├──────────────────┼──────────────────────────────────┤\n│ حكم قضائي:       │ حكم قضائي:                      │\n│ بعد سنة          │ بعد سنتين                       │\n├──────────────────┴──────────────────────────────────┤\n│ المهلة للجميع: 7 أيام │ المختار: 15 يوماً           │\n│ الغرامة: 10 دنانير    │ الشهادة: 1 دينار            │\n└─────────────────────────────────────────────────────┘\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 290,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 80956,
    "cacheReadInputTokens": 80956,
    "cacheWriteInputTokenCount": 290,
    "cacheWriteInputTokens": 290,
    "inputTokens": 1,
    "outputTokens": 4234,
    "serverToolUsage": {},
    "totalTokens": 85481
  },
  "metrics": {
    "latencyMs": 40307
  }
}
````

### Model text, verbatim

✅ **الحزمة محفوظة. إليك تأكيد المسارات والمحتوى الكامل:**

---

## 📁 المسارات المحلية المحفوظة

| الملف | المسار | الحجم |
|---|---|---|
| `death_form.pdf` | `bundle/revision-1/death_form.pdf` | 259,508 بايت |
| `review.md` | `bundle/revision-1/review.md` | 12,927 بايت |
| `result.json` | `bundle/revision-1/result.json` | 1,814 بايت |

---

## 📋 الحزمة الإرشادية الكاملة

---

# حزمة إرشادية: تسجيل واقعة الوفاة
**المصدر:** دائرة الأحوال المدنية والجوازات الأردنية

---

## 1. نموذج التبليغ الرسمي

اسم النموذج: **تبليغ عن واقعة وفاة**، رقمه: **CIVIL-DET-06** [JO-DEATH-FORM#p1:L1-L2]

---

## 2. المقارنة الجوهرية: وفاة داخل الأردن مقابل وفاة خارجه

| البُعد | وفاة داخل الأردن | وفاة خارج الأردن |
|---|---|---|
| **مستند الإثبات الأساسي** | تبليغ الوفاة من الجهة المشرفة (موقع ومختوم) | شهادة الوفاة الأجنبية الرسمية من دولة الوقوع + ترجمة عربية معتمدة إن لم تكن بالعربية |
| **شرط التصديق** | لا يشترط تصديق خارجي | مصدَّقة من السفارة الأردنية ووزارة خارجية الدولة، **أو** من وزارة الخارجية الأردنية وسفارة الدولة في المملكة |
| **خطوة إضافية في الإجراء** | لا توجد إحالة خاصة | **مخاطبة مكتب المدير العام** (الخطوة 3 من الإجراءات) |
| **حد القيد المتأخر (شرط الحكم القضائي)** | بعد **السنة الأولى** من تاريخ الواقعة | بعد **السنتين** من تاريخ الواقعة |
| **شهادة الوفاة الأجنبية في القيد المتأخر** | غير مطلوبة (واقعة محلية) | تُستبدَل **بغض النظر عن تاريخ صدورها** |
| **الموافقات الأمنية** | لمن يلزمه ذلك | مطلوبة لمن يلزم (للتباليغ خارج البلاد) |

[JO-DEATH-SERVICE#p1:L111-L112], [JO-DEATH-SERVICE#p1:L125-L125], [JO-DEATH-SERVICE#p1:L135-L136], [JO-DEATH-SERVICE#p1:L146-L146]

---

## 3. متطلبات الإثبات التفصيلية

### الوثائق المشتركة (داخل وخارج)
1. تبليغ الوفاة من الجهة المشرفة على الوفاة [JO-DEATH-SERVICE#p1:L114-L114]
2. دفتر العائلة للأردنيين [JO-DEATH-SERVICE#p1:L117-L117]
3. البطاقة الشخصية للمتوفى الأردني لإلغائها [JO-DEATH-SERVICE#p1:L118-L118]
4. البطاقة الشخصية للمبلغ الأردني (مكلَّف قانونياً) [JO-DEATH-SERVICE#p1:L119-L119]
5. جواز سفر المبلغ إن لم يكن أردنياً [JO-DEATH-SERVICE#p1:L120-L120]
6. جواز سفر المتوفى غير الأردني مع الرقم الأمني + إقرار باسم الأم [JO-DEATH-SERVICE#p1:L121-L121]

### وثائق خاصة بالوفاة خارج الأردن فقط
1. شهادة الوفاة الأجنبية الرسمية من دولة الوقوع [JO-DEATH-SERVICE#p1:L115-L115]
2. ترجمة معتمدة إلى العربية إن كانت الشهادة بغير العربية [JO-DEATH-SERVICE#p1:L115-L115]
3. تصديق مزدوج (السفارة الأردنية + الخارجية الأجنبية، أو الخارجية الأردنية + السفارة الأجنبية في المملكة) [JO-DEATH-SERVICE#p1:L111-L112]

### وثيقة القيد المتأخر (في الحالتين)
- قرار حكم قطعي من المحكمة المختصة [JO-DEATH-SERVICE#p1:L116-L116], [JO-DEATH-SERVICE#p1:L135-L136]

---

## 4. أدوار الأطراف الرئيسية

### المبلِّغ (أحد المكلَّفين قانونياً)
المكلفون قانونياً هم: **أصول أو فروع أو زوج/زوجة المتوفى، من حضر الوفاة من الأقارب البالغين، الطبيب المكلَّف بإثبات الوفاة، صاحب المحل أو مديره إذا حدثت الوفاة في مستشفى/دار تمريض/ملجأ/فندق/مدرسة/سجن أو أي جهة أخرى، المختار** [JO-DEATH-SERVICE#p1:L141-L143]

### الطبيب
- يعبئ **الجزء الطبي** من نموذج CIVIL-DET-06: سبب الوفاة، اسمه، توقيعه، خاتمه الرسمي، تاريخ التوقيع [JO-DEATH-FORM#p1:L15-L21]
- هو أحد المكلَّفين قانونياً بالتبليغ [JO-DEATH-SERVICE#p1:L142-L142]
- تبليغه موقَّع ومختوم من الجهة التي أشرفت على الواقعة [JO-DEATH-SERVICE#p1:L130-L130]

### المختار
- **لا تُقبل** تبليغاته إلا في الجهات التي تحدث فيها الواقعة ولا يوجد بها مكتب للدائرة [JO-DEATH-SERVICE#p1:L137-L137]
- مهلته: **خمسة عشر يوماً** من تاريخ تبليغه بالواقعة [JO-DEATH-SERVICE#p1:L137-L138]
- في المناطق التي لا توجد بها جهة طبية: يلزم توقيع مختار العشيرة وأعضاء الهيئة الاختيارية وتصديق الحاكم الإداري [JO-DEATH-SERVICE#p1:L139-L140]

### الدائرة
**خطوات المعالجة:** [JO-DEATH-SERVICE#p1:L123-L128]

| الخطوة | الوصف |
|---|---|
| 1 | مكتب خدمة الجمهور: تدقيق الوثائق، الحصول على رقم الدور |
| 2 | موظف قبول المعاملات: مطابقة المعلومات وقبولها على النظام |
| 3 | **للوفاة خارج البلاد فقط:** مخاطبة مكتب المدير العام |
| 4 | أمين الصندوق: استيفاء الرسوم القانونية |
| 5 | قسم الطباعة: طباعة الشهادة |
| 6 | تسليم الشهادة بعد تقديم الوصل المالي |

---

## 5. آجال التبليغ وغرامة التأخير

| الفئة | المهلة | الغرامة عند التجاوز |
|---|---|---|
| المبلِّغ العادي | **7 أيام** من تاريخ الواقعة | 10 دنانير |
| المختار | **15 يوماً** من تاريخ تبليغه بالواقعة | 10 دنانير |

[JO-DEATH-SERVICE#p1:L148-L148], [JO-DEATH-FORM#p1:L3-L5]

> ⚠️ **تنبيه حاسم لموظف الاستقبال:** غرامة التأخير (10 دنانير) **تختلف تماماً** عن **شرط الحكم القضائي القطعي**. الغرامة تُستوفى عند تجاوز 7 أيام (مهلة التبليغ). أما الحكم القضائي فهو **إجراء إضافي** يُستلزم فقط عند القيد المتأخر جداً (بعد سنة للداخل أو سنتين للخارج). يمكن أن تتراكم الغرامة **و**يُطلب الحكم القضائي في آنٍ واحد.

---

## 6. القيد المتأخر: شرط الحكم القضائي

| | داخل الأردن | خارج الأردن |
|---|---|---|
| **متى يُشترط الحكم؟** | بعد مرور **أكثر من سنة** على الواقعة | بعد مرور **أكثر من سنتين** على الواقعة |
| **جهة الحكم العادية** | محكمة الصلح (قرار قطعي) | محكمة الصلح (قرار قطعي) |
| **جهة الحكم للواقعات غير المثبتة** | محكمة البداية | محكمة البداية |
| **شهادة الوفاة الأجنبية** | — | تُستبدَل بغض النظر عن تاريخ صدورها |

[JO-DEATH-SERVICE#p1:L132-L133], [JO-DEATH-SERVICE#p1:L135-L136]

---

## 7. حالات خاصة

| الحالة | الإجراء |
|---|---|
| **مجهول الشخصية** | محضر رسمي من المركز الأمني يشمل تقدير العمر وسبب الوفاة، يُسجَّل في سجل خاص لدى أمين المكتب [JO-DEATH-SERVICE#p1:L144-L144] |
| **وفاة المولود قبل التبليغ عن الولادة** | يُبلَّغ أولاً عن الولادة ثم عن الوفاة [JO-DEATH-SERVICE#p1:L145-L145] |
| **ولادة ميتة بعد الشهر السادس** | يكفي التبليغ عن الوفاة فقط [JO-DEATH-SERVICE#p1:L145-L145] |
| **منطقة بلا جهة طبية** | شهادة موقعة من مختار العشيرة وأعضاء الهيئة الاختيارية مصدَّقة من الحاكم الإداري [JO-DEATH-SERVICE#p1:L139-L140] |

---

## 8. الرسوم

| البند | المبلغ |
|---|---|
| إصدار شهادة الوفاة | **1 دينار أردني** |
| غرامة التأخير | **10 دنانير** |

[JO-DEATH-SERVICE#p1:L147-L148]

---

## 9. مخرجات result.json

```json
{
  "form_code": "CIVIL-DET-06",
  "certificate_fee_jod": 1,
  "late_fine_jod": 10,
  "court_inside_years": 1,
  "court_abroad_years": 2,
  "ordinary_report_days": 7,
  "mukhtar_report_days": 15,
  "source_estimate": "جميع القيم مستخرجة مباشرة من صفحة دليل الخدمات الرسمية...",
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

## ملخص سريع لموظف الاستقبال (بطاقة جيب)

```
┌─────────────────────────────────────────────────────┐
│         سؤال التمييز الأول: أين حدثت الوفاة؟        │
├──────────────────┬──────────────────────────────────┤
│  داخل الأردن     │       خارج الأردن               │
├──────────────────┼──────────────────────────────────┤
│ تبليغ الجهة      │ شهادة أجنبية رسمية              │
│ المشرفة فقط      │ + ترجمة معتمدة (إن لزم)          │
│                  │ + تصديق مزدوج                   │
│                  │ + مخاطبة مكتب المدير العام       │
├──────────────────┼──────────────────────────────────┤
│ حكم قضائي:       │ حكم قضائي:                      │
│ بعد سنة          │ بعد سنتين                       │
├──────────────────┴──────────────────────────────────┤
│ المهلة للجميع: 7 أيام │ المختار: 15 يوماً           │
│ الغرامة: 10 دنانير    │ الشهادة: 1 دينار            │
└─────────────────────────────────────────────────────┘
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 15,
    "agent_steps": 27,
    "user_turns": 0,
    "input_tokens": 621098,
    "output_tokens": 12066,
    "total_tokens": 633164,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 16,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 621098,
      "output_tokens": 12066,
      "total_tokens": 633164
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 539834,
      "cache_write_input_tokens": 81246,
      "output_tokens": 12066
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 539834,
      "cache_write_input_tokens": 81246,
      "output_tokens": 12066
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

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1814 bytes; SHA-256 `a7c5d0c6a8b75633cbc65b09478fac764f59866e2c938fe10a556742b4e081b4`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 12927 bytes; SHA-256 `3f022903797c276b27b8dd6ec4f01b4262498b7b027ba6e5b1abcf6996c03acf`.

- [downloads/JO-DEATH-FORM.pdf](artifacts/downloads/JO-DEATH-FORM.pdf) — 259508 bytes; SHA-256 `3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1`.
