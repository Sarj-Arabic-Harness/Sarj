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
    "output_tokens": 60,
    "total_tokens": 7291,
    "provider_total_tokens": 7291,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 7228
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.502642761000061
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
              "url": "https://www.cspd.gov.jo/Default/Ar"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_E1SWSjoXeTuFW3IWVii2IH",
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
    "outputTokens": 60,
    "serverToolUsage": {},
    "totalTokens": 7291
  },
  "metrics": {
    "latencyMs": 945
  }
}
```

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
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Default/Ar"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_E1SWSjoXeTuFW3IWVii2IH",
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
          "toolUseId": "tooluse_E1SWSjoXeTuFW3IWVii2IH",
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
    "input_tokens": 16043,
    "output_tokens": 114,
    "total_tokens": 16157,
    "provider_total_tokens": 16157,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 7228,
    "cache_write_input_tokens": 8814
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.2942339689998335
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى رابط \"دليل النماذج\" ورابط \"تسجيل واقعة / قيد وفاة\" في دليل الخدمات. سأبدأ بدليل الخدمات للوفاة:"
        },
        {
          "toolUse": {
            "input": {
              "ref": "17"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_K21D3PJukEnB29eFPOsvbC",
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
        "inputTokens": 8814,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7228,
    "cacheReadInputTokens": 7228,
    "cacheWriteInputTokenCount": 8814,
    "cacheWriteInputTokens": 8814,
    "inputTokens": 1,
    "outputTokens": 114,
    "serverToolUsage": {},
    "totalTokens": 16157
  },
  "metrics": {
    "latencyMs": 2018
  }
}
```

### Model text, verbatim

أرى رابط "دليل النماذج" ورابط "تسجيل واقعة / قيد وفاة" في دليل الخدمات. سأبدأ بدليل الخدمات للوفاة:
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
        "text": "أرى رابط \"دليل النماذج\" ورابط \"تسجيل واقعة / قيد وفاة\" في دليل الخدمات. سأبدأ بدليل الخدمات للوفاة:"
      },
      {
        "toolUse": {
          "input": {
            "ref": "17"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_K21D3PJukEnB29eFPOsvbC",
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
          "toolUseId": "tooluse_K21D3PJukEnB29eFPOsvbC",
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
    "input_tokens": 16226,
    "output_tokens": 119,
    "total_tokens": 16345,
    "provider_total_tokens": 16345,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16042,
    "cache_write_input_tokens": 183
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2741450289995555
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
            "toolUseId": "tooluse_p0DF9O4N8pvD9m02Vz5ktZ",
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
        "inputTokens": 183,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16042,
    "cacheReadInputTokens": 16042,
    "cacheWriteInputTokenCount": 183,
    "cacheWriteInputTokens": 183,
    "inputTokens": 1,
    "outputTokens": 119,
    "serverToolUsage": {},
    "totalTokens": 16345
  },
  "metrics": {
    "latencyMs": 1490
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
          "toolUseId": "tooluse_p0DF9O4N8pvD9m02Vz5ktZ",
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
          "toolUseId": "tooluse_p0DF9O4N8pvD9m02Vz5ktZ",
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
    "input_tokens": 16414,
    "output_tokens": 118,
    "total_tokens": 16532,
    "provider_total_tokens": 16532,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16225,
    "cache_write_input_tokens": 188
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.523992403000193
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
            "toolUseId": "tooluse_QBcRZPcbrBREPgyl4d2PUP",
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
    "cacheReadInputTokenCount": 16225,
    "cacheReadInputTokens": 16225,
    "cacheWriteInputTokenCount": 188,
    "cacheWriteInputTokens": 188,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 16532
  },
  "metrics": {
    "latencyMs": 1291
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
          "toolUseId": "tooluse_QBcRZPcbrBREPgyl4d2PUP",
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
          "toolUseId": "tooluse_QBcRZPcbrBREPgyl4d2PUP",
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
    "input_tokens": 16601,
    "output_tokens": 47,
    "total_tokens": 16648,
    "provider_total_tokens": 16648,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16413,
    "cache_write_input_tokens": 187
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0224802669999917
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
            "toolUseId": "tooluse_MzBCH7ORjoJZhf0s6Tayft",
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
    "cacheReadInputTokenCount": 16413,
    "cacheReadInputTokens": 16413,
    "cacheWriteInputTokenCount": 187,
    "cacheWriteInputTokens": 187,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 16648
  },
  "metrics": {
    "latencyMs": 937
  }
}
```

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
        "toolUse": {
          "input": {
            "query": "وفاة"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_MzBCH7ORjoJZhf0s6Tayft",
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
          "toolUseId": "tooluse_MzBCH7ORjoJZhf0s6Tayft",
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
    "input_tokens": 22097,
    "output_tokens": 86,
    "total_tokens": 22183,
    "provider_total_tokens": 22183,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16600,
    "cache_write_input_tokens": 5496
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5591573230003632
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت الرابطين. سأفتح صفحة دليل خدمة تسجيل الوفاة أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "ref": "108"
            },
            "name": "browser_follow",
            "toolUseId": "tooluse_dxUZ2Oc1g9yrjpTFVMqzri",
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
    "cacheReadInputTokenCount": 16600,
    "cacheReadInputTokens": 16600,
    "cacheWriteInputTokenCount": 5496,
    "cacheWriteInputTokens": 5496,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 22183
  },
  "metrics": {
    "latencyMs": 1612
  }
}
```

### Model text, verbatim

وجدت الرابطين. سأفتح صفحة دليل خدمة تسجيل الوفاة أولاً:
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
        "text": "وجدت الرابطين. سأفتح صفحة دليل خدمة تسجيل الوفاة أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "ref": "108"
          },
          "name": "browser_follow",
          "toolUseId": "tooluse_dxUZ2Oc1g9yrjpTFVMqzri",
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
          "toolUseId": "tooluse_dxUZ2Oc1g9yrjpTFVMqzri",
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
    "input_tokens": 30172,
    "output_tokens": 145,
    "total_tokens": 30317,
    "provider_total_tokens": 30317,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22096,
    "cache_write_input_tokens": 8075
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.403279788999498
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! الصفحة تحتوي على معلومات تفصيلية كاملة. الآن سأقرأها كوثيقة لأستخرج النصوص الدقيقة مع أرقام السطور:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-DEATH-SERVICE",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_1Lhyfv3EbBnd6SH3Td0fGg",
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
        "inputTokens": 8075,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22096,
    "cacheReadInputTokens": 22096,
    "cacheWriteInputTokenCount": 8075,
    "cacheWriteInputTokens": 8075,
    "inputTokens": 1,
    "outputTokens": 145,
    "serverToolUsage": {},
    "totalTokens": 30317
  },
  "metrics": {
    "latencyMs": 2375
  }
}
```

### Model text, verbatim

ممتاز! الصفحة تحتوي على معلومات تفصيلية كاملة. الآن سأقرأها كوثيقة لأستخرج النصوص الدقيقة مع أرقام السطور:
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
        "text": "ممتاز! الصفحة تحتوي على معلومات تفصيلية كاملة. الآن سأقرأها كوثيقة لأستخرج النصوص الدقيقة مع أرقام السطور:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-DEATH-SERVICE",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_1Lhyfv3EbBnd6SH3Td0fGg",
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
          "toolUseId": "tooluse_1Lhyfv3EbBnd6SH3Td0fGg",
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
    "input_tokens": 36671,
    "output_tokens": 90,
    "total_tokens": 36761,
    "provider_total_tokens": 36761,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30171,
    "cache_write_input_tokens": 6499
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.1042958850002833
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
              "start_line": 121,
              "max_lines": 84
            },
            "name": "read_document",
            "toolUseId": "tooluse_Wo8a4Lf8wrZ2kzDfHdyqFt",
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
        "inputTokens": 6499,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30171,
    "cacheReadInputTokens": 30171,
    "cacheWriteInputTokenCount": 6499,
    "cacheWriteInputTokens": 6499,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 36761
  },
  "metrics": {
    "latencyMs": 1689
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
            "start_line": 121,
            "max_lines": 84
          },
          "name": "read_document",
          "toolUseId": "tooluse_Wo8a4Lf8wrZ2kzDfHdyqFt",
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
          "toolUseId": "tooluse_Wo8a4Lf8wrZ2kzDfHdyqFt",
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
                "start_line": 121,
                "end_line": 204,
                "next_line": null,
                "lines": [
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
                  },
                  {
                    "line": 201,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 202,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 203,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 204,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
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
    "input_tokens": 42129,
    "output_tokens": 93,
    "total_tokens": 42222,
    "provider_total_tokens": 42222,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36670,
    "cache_write_input_tokens": 5458
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9386145059997943
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن جميع البيانات. الآن سأنزّل نموذج الوفاة:"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Default/Ar"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_H5HBAFvRF1ukNSxyTLWcuY",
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
        "inputTokens": 5458,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36670,
    "cacheReadInputTokens": 36670,
    "cacheWriteInputTokenCount": 5458,
    "cacheWriteInputTokens": 5458,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 42222
  },
  "metrics": {
    "latencyMs": 1542
  }
}
```

### Model text, verbatim

لدي الآن جميع البيانات. الآن سأنزّل نموذج الوفاة:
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
        "text": "لدي الآن جميع البيانات. الآن سأنزّل نموذج الوفاة:"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Default/Ar"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_H5HBAFvRF1ukNSxyTLWcuY",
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
          "toolUseId": "tooluse_H5HBAFvRF1ukNSxyTLWcuY",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50974,
    "output_tokens": 70,
    "total_tokens": 51044,
    "provider_total_tokens": 51044,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42128,
    "cache_write_input_tokens": 8845
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.648689589999776
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأنزّل نموذج الوفاة PDF مباشرة:"
        },
        {
          "toolUse": {
            "input": {
              "ref": "102"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_BdZSVf8YP7RkX4BGmsHp1D",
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
        "inputTokens": 8845,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42128,
    "cacheReadInputTokens": 42128,
    "cacheWriteInputTokenCount": 8845,
    "cacheWriteInputTokens": 8845,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 51044
  },
  "metrics": {
    "latencyMs": 1485
  }
}
```

### Model text, verbatim

الآن سأنزّل نموذج الوفاة PDF مباشرة:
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
        "text": "الآن سأنزّل نموذج الوفاة PDF مباشرة:"
      },
      {
        "toolUse": {
          "input": {
            "ref": "102"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_BdZSVf8YP7RkX4BGmsHp1D",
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
          "toolUseId": "tooluse_BdZSVf8YP7RkX4BGmsHp1D",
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51182,
    "output_tokens": 114,
    "total_tokens": 51296,
    "provider_total_tokens": 51296,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50973,
    "cache_write_input_tokens": 208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.0553990779999367
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم تنزيل النموذج بنجاح. لنقرأ محتواه لاستخراج رمز النموذج:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-DEATH-FORM",
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_fy2dUwqyBJ8kvbW9XIBkQZ",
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
        "inputTokens": 208,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50973,
    "cacheReadInputTokens": 50973,
    "cacheWriteInputTokenCount": 208,
    "cacheWriteInputTokens": 208,
    "inputTokens": 1,
    "outputTokens": 114,
    "serverToolUsage": {},
    "totalTokens": 51296
  },
  "metrics": {
    "latencyMs": 1745
  }
}
```

### Model text, verbatim

تم تنزيل النموذج بنجاح. لنقرأ محتواه لاستخراج رمز النموذج:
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
        "text": "تم تنزيل النموذج بنجاح. لنقرأ محتواه لاستخراج رمز النموذج:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-DEATH-FORM",
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_fy2dUwqyBJ8kvbW9XIBkQZ",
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
          "toolUseId": "tooluse_fy2dUwqyBJ8kvbW9XIBkQZ",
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52856,
    "output_tokens": 5615,
    "total_tokens": 58471,
    "provider_total_tokens": 58471,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51181,
    "cache_write_input_tokens": 1674
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 52.69006555299984
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! الآن لديّ جميع المعلومات المطلوبة. سأحفظ الآن الحزمة الكاملة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "death-registration-bundle-v1",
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
                  "content": "# حزمة إرشادية لموظف الاستقبال — تسجيل واقعة الوفاة\n**المصدر:** دائرة الأحوال المدنية والجوازات — الأردن  \n**مرجع دليل الخدمات:** https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19  \n**مرجع النموذج:** https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf  \n**ملاحظة:** هذه الحزمة للأغراض الإرشادية فقط ولا تُمثّل تقديماً حكومياً فعلياً.\n\n---\n\n## 1. النموذج الرسمي\n\n| البيان | التفصيل |\n|--------|----------|\n| **رقم النموذج** | CIVIL-DET-06 |\n| **اسمه الرسمي** | تبليغ عن واقعة وفاة |\n| **الجهة المُصدِرة** | دائرة الأحوال المدنية والجوازات — وزارة الداخلية |\n\n> المصدر: [JO-DEATH-FORM#p1:L1-L2] — عنوان النموذج وترويسته\n\n---\n\n## 2. الفئة المستفيدة وأماكن التقديم\n\n- **الفئة المستفيدة:** المواطنون الأردنيون والمقيمون الذين حصلت لهم واقعات على أرض المملكة.\n- **أماكن التقديم:** كافة مكاتب دائرة الأحوال المدنية والجوازات في المحافظات، أو السفارات الأردنية والقنصليات في الخارج.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L107-L109]\n\n---\n\n## 3. من هو المكلّف قانونياً بالتبليغ؟\n\nوفق الصفحة الرسمية، المكلّفون هم:\n1. أصول أو فروع أو زوج المتوفى.\n2. من حضر الوفاة من أقارب المتوفى البالغين.\n3. **الطبيب المكلّف بإثبات الوفاة.**\n4. صاحب المحل أو مديره إذا حدثت الوفاة في مستشفى أو ملجأ أو فندق أو سجن أو أي جهة أخرى.\n5. **المختار** (في حالات بعينها — انظر القيد أدناه).\n\n> المصدر: [JO-DEATH-SERVICE#p1:L141-L143]\n\n---\n\n## 4. آجال التبليغ وغرامة التأخير\n\n| الحالة | الأجل المقرر | الغرامة عند التجاوز |\n|--------|--------------|----------------------|\n| **التبليغ العادي (داخل/خارج)** | خلال **7 أيام** من تاريخ الواقعة | **10 دنانير** |\n| **تبليغ المختار** | خلال **15 يوماً** من تاريخ علمه بالواقعة | 10 دنانير |\n\n> المصدر: [JO-DEATH-FORM#p1:L3-L5] و [JO-DEATH-SERVICE#p1:L148]\n\n### تنبيه مهم: لا تخلط بين مهلة التبليغ وشرط الحكم القضائي\n- مهلة **7 أيام** هي الأجل الذي إذا تجاوزه المبلّغ تُفرض عليه **غرامة مالية (10 دنانير)** فقط، مع إمكانية التسجيل مباشرة ما دمنا في **السنة الأولى** من الواقعة (داخل المملكة) أو **السنتين** (خارجها).\n- بعد انقضاء السنة (داخل) أو السنتين (خارج) يصبح **قرار الحكم القضائي القطعي شرطاً إلزامياً** للتسجيل — وهذا غير الغرامة المالية.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L135-L136]\n\n---\n\n## 5. المقارنة التفصيلية: وفاة داخل الأردن ⟷ وفاة خارج الأردن\n\n### 5‑أ. وثائق الإثبات المطلوبة\n\n| العنصر | وفاة داخل الأردن | وفاة خارج الأردن |\n|--------|------------------|------------------|\n| **وثيقة الإثبات الأساسية** | **تبليغ الوفاة** موقّع ومختوم من الجهة المشرفة على الواقعة (جهة طبية — مستشفى أو مركز صحي أو طبيب) | **شهادة الوفاة الأجنبية الرسمية** من الدولة التي تمت فيها الوفاة |\n| **الترجمة** | لا يشترط | مطلوبة إذا لم تكن الشهادة بالعربية (من مركز ترجمة معتمد) |\n| **التصديق** | لا يشترط لوثيقة محلية | يجب تصديق الشهادة من **السفارة الأردنية** و**وزارة خارجية الدولة**، أو من **وزارة الخارجية الأردنية وسفارة تلك الدولة** في المملكة |\n| **دفتر العائلة** | مطلوب للأردنيين | مطلوب للأردنيين |\n| **البطاقة الشخصية للمتوفى الأردني** | مطلوبة (لإلغائها) | مطلوبة (لإلغائها) |\n| **البطاقة الشخصية للمبلّغ الأردني** | مطلوبة | مطلوبة |\n| **جواز سفر المبلّغ غير الأردني** | مطلوب | مطلوب |\n| **جواز سفر المتوفى غير الأردني** | يحتوي الرقم الأمني + إقرار باسم الأم | يحتوي الرقم الأمني + إقرار باسم الأم |\n| **الموافقات الأمنية** | لمن يلزمه | **مطلوبة للتبليغ عن وفيات خارج البلاد** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L114-L121] و [JO-DEATH-SERVICE#p1:L111-L112] و [JO-DEATH-SERVICE#p1:L146]\n\n### 5‑ب. القيد المتأخر وشرط الحكم القضائي\n\n| المعيار | وفاة داخل الأردن | وفاة خارج الأردن |\n|---------|------------------|------------------|\n| **الحد الفاصل** | بعد **السنة الأولى** من تاريخ الواقعة | بعد **سنتين** من تاريخ الواقعة |\n| **ما يترتب على التجاوز** | يجب الحصول على **قرار حكم قطعي** من المحكمة المختصة | يجب الحصول على **قرار حكم قطعي** من المحكمة المختصة |\n| **الغرامة** | 10 دنانير | 10 دنانير |\n| **شهادة الوفاة الأجنبية** | لا ينطبق | **تستبدل بغض النظر عن تاريخ صدورها** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L135-L136]\n\n### 5‑ج. مسار الإجراءات عند التقديم\n\n| الخطوة | داخل الأردن | خارج الأردن |\n|--------|------------|-------------|\n| 1 | مراجعة مكتب خدمة الجمهور وإبراز الوثائق | نفس الخطوة |\n| 2 | مراجعة موظف قبول المعاملات | نفس الخطوة |\n| **3** | — | **مخاطبة مكتب المدير العام** (إجراء إضافي مخصص لوفيات خارج البلاد) |\n| 4 | مراجعة أمين الصندوق لسداد الرسوم | نفس الخطوة |\n| 5 | تحويل للطباعة | نفس الخطوة |\n| 6 | تسليم الشهادة بعد الوصل المالي | نفس الخطوة |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L122-L128]\n\n---\n\n## 6. أدوار الأطراف المختلفة\n\n### دور الطبيب\n- يملأ **الجزء الطبي** من نموذج CIVIL-DET-06: سبب الوفاة، اسمه، توقيعه، خاتمه الرسمي، والتاريخ.\n- يُعدّ **مكلَّفاً قانونياً بالتبليغ** إذا كان هو المنوط به إثبات الوفاة.\n- يمثّل الجهة المشرفة: المستشفى العام، المستشفى الخاص، المركز الصحي، العيادة الخاصة، أو جهة قضائية.\n\n> المصدر: [JO-DEATH-FORM#p1:L17-L21] و [JO-DEATH-SERVICE#p1:L141-L143]\n\n### دور المبلِّغ\n- يُبرز هويته (بطاقة شخصية إن كان أردنياً، جواز سفر إن كان غير أردني).\n- يُعبّئ بيانات صفة المبلّغ وهاتفه وتوقيعه في النموذج.\n- يكون أحد المكلّفين قانونياً (أصول/فروع/زوج/من حضر الواقعة/طبيب/صاحب مكان/مختار).\n\n> المصدر: [JO-DEATH-FORM#p1:L22-L24] و [JO-DEATH-SERVICE#p1:L119]\n\n### دور الدائرة (الأحوال المدنية)\n- تدقّق الوثائق وتقبلها على النظام.\n- تستوفي الرسوم القانونية (دينار واحد للشهادة، 10 دنانير غرامة تأخير).\n- تطبع الشهادة وتسلّمها.\n- لوفيات الخارج: تُخاطب مكتب المدير العام قبل الإجراءات النهائية.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L123-L128] و [JO-DEATH-SERVICE#p1:L147-L148]\n\n### دور المختار\n- يُقبل تبليغه **فقط** في الجهات التي تحدث فيها الواقعة ولا يوجد فيها مكتب للدائرة.\n- يتقدم خلال **15 يوماً** من تاريخ علمه بالواقعة، موقَّعاً ومختوماً، بوصفه الجهة المشرفة.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L137-L138]\n\n### دور المحاكم\n- **محاكم الصلح:** تُصدر قرار الحكم القطعي في حالات التبليغ في الوقت المعتاد.\n- **محاكم البداية:** تُصدر قرار الحكم القطعي للواقعات غير المثبتة.\n- القرار مطلوب في حالات القيد المتأخر (بعد السنة داخل / بعد السنتين خارج).\n\n> المصدر: [JO-DEATH-SERVICE#p1:L132-L133]\n\n---\n\n## 7. حالات خاصة يجب على موظف الاستقبال معرفتها\n\n| الحالة | الإجراء |\n|--------|----------|\n| **تجمع سكاني بلا جهة طبية** | شهادة موقَّعة من مختار العشيرة وأعضاء الهيئة الاختيارية، مصدَّقة من الحاكم الإداري، مرفقة بالتبليغ | [JO-DEATH-SERVICE#p1:L139-L140] |\n| **متوفى مجهول الشخصية** | محضر رسمي من المركز الأمني يتضمن تقدير العمر وسبب الوفاة، يُسجَّل في سجل خاص | [JO-DEATH-SERVICE#p1:L144] |\n| **مولود توفى قبل التبليغ عن ولادته** | التبليغ عن الولادة أولاً ثم الوفاة | [JO-DEATH-SERVICE#p1:L145] |\n| **مولود ميت بعد الشهر السادس** | التبليغ مقصور على الوفاة فقط | [JO-DEATH-SERVICE#p1:L145] |\n\n---\n\n## 8. الرسوم\n\n| البند | المبلغ |\n|-------|--------|\n| إصدار شهادة الوفاة | **1 دينار أردني** |\n| غرامة التأخير (7 أيام فأكثر) | **10 دنانير** |\n| غرامة التأخير للمختار (15 يوماً فأكثر) | **10 دنانير** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L147-L148]\n\n---\n\n## 9. الزمن المستغرق للمعالجة\n\n- من **45 دقيقة** إلى **14 يوم عمل** حسب نوع الطلب.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L129]\n\n---\n\n## 10. ملخص سريع للاستقبال (بطاقة مرجعية)\n\n```\n╔══════════════════════════════════════════════════════════════════╗\n║         السؤال الأول: أين حدثت الوفاة؟                         ║\n╠══════════════════╦═══════════════════════════════════════════════╣\n║ داخل الأردن      ║ خارج الأردن                                   ║\n╠══════════════════╬═══════════════════════════════════════════════╣\n║ تبليغ طبي محلي  ║ شهادة وفاة أجنبية رسمية + ترجمة معتمدة       ║\n║ موقع مختوم      ║ + تصديق سفارة أردنية + خارجية الدولة          ║\n╠══════════════════╬═══════════════════════════════════════════════╣\n║ أجل التبليغ:     ║ أجل التبليغ:                                   ║\n║ 7 أيام (غرامة   ║ 7 أيام (غرامة 10 د بعدها)                     ║\n║ 10 د بعدها)     ║ مخاطبة مكتب المدير العام إلزامية              ║\n╠══════════════════╬═══════════════════════════════════════════════╣\n║ قيد متأخر:       ║ قيد متأخر:                                     ║\n║ بعد سنة →       ║ بعد سنتين →                                    ║\n║ حكم قضائي قطعي  ║ حكم قضائي قطعي                                ║\n║                  ║ (الشهادة الأجنبية تستبدل بغض النظر)           ║\n╚══════════════════╩═══════════════════════════════════════════════╝\n```\n\n---\n\n*المراجع الأساسية: JO-DEATH-SERVICE (دليل خدمة تسجيل الوفاة)، JO-DEATH-FORM (نموذج CIVIL-DET-06)*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من صفحة دليل الخدمات الرسمية لدائرة الأحوال المدنية والجوازات الأردنية (JO-DEATH-SERVICE) ومن النموذج الرسمي CIVIL-DET-06 (JO-DEATH-FORM). لا توجد قيم مقدَّرة؛ جميعها موثَّقة نصياً من المصدر.\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_qd1Kespyx8LaE5Y8eeVqBf",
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
        "inputTokens": 1674,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51181,
    "cacheReadInputTokens": 51181,
    "cacheWriteInputTokenCount": 1674,
    "cacheWriteInputTokens": 1674,
    "inputTokens": 1,
    "outputTokens": 5615,
    "serverToolUsage": {},
    "totalTokens": 58471
  },
  "metrics": {
    "latencyMs": 51512
  }
}
````

### Model text, verbatim

ممتاز! الآن لديّ جميع المعلومات المطلوبة. سأحفظ الآن الحزمة الكاملة:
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

````json
[
  {
    "content": [
      {
        "text": "ممتاز! الآن لديّ جميع المعلومات المطلوبة. سأحفظ الآن الحزمة الكاملة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "death-registration-bundle-v1",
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
                "content": "# حزمة إرشادية لموظف الاستقبال — تسجيل واقعة الوفاة\n**المصدر:** دائرة الأحوال المدنية والجوازات — الأردن  \n**مرجع دليل الخدمات:** https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/19  \n**مرجع النموذج:** https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_الوفاة.pdf  \n**ملاحظة:** هذه الحزمة للأغراض الإرشادية فقط ولا تُمثّل تقديماً حكومياً فعلياً.\n\n---\n\n## 1. النموذج الرسمي\n\n| البيان | التفصيل |\n|--------|----------|\n| **رقم النموذج** | CIVIL-DET-06 |\n| **اسمه الرسمي** | تبليغ عن واقعة وفاة |\n| **الجهة المُصدِرة** | دائرة الأحوال المدنية والجوازات — وزارة الداخلية |\n\n> المصدر: [JO-DEATH-FORM#p1:L1-L2] — عنوان النموذج وترويسته\n\n---\n\n## 2. الفئة المستفيدة وأماكن التقديم\n\n- **الفئة المستفيدة:** المواطنون الأردنيون والمقيمون الذين حصلت لهم واقعات على أرض المملكة.\n- **أماكن التقديم:** كافة مكاتب دائرة الأحوال المدنية والجوازات في المحافظات، أو السفارات الأردنية والقنصليات في الخارج.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L107-L109]\n\n---\n\n## 3. من هو المكلّف قانونياً بالتبليغ؟\n\nوفق الصفحة الرسمية، المكلّفون هم:\n1. أصول أو فروع أو زوج المتوفى.\n2. من حضر الوفاة من أقارب المتوفى البالغين.\n3. **الطبيب المكلّف بإثبات الوفاة.**\n4. صاحب المحل أو مديره إذا حدثت الوفاة في مستشفى أو ملجأ أو فندق أو سجن أو أي جهة أخرى.\n5. **المختار** (في حالات بعينها — انظر القيد أدناه).\n\n> المصدر: [JO-DEATH-SERVICE#p1:L141-L143]\n\n---\n\n## 4. آجال التبليغ وغرامة التأخير\n\n| الحالة | الأجل المقرر | الغرامة عند التجاوز |\n|--------|--------------|----------------------|\n| **التبليغ العادي (داخل/خارج)** | خلال **7 أيام** من تاريخ الواقعة | **10 دنانير** |\n| **تبليغ المختار** | خلال **15 يوماً** من تاريخ علمه بالواقعة | 10 دنانير |\n\n> المصدر: [JO-DEATH-FORM#p1:L3-L5] و [JO-DEATH-SERVICE#p1:L148]\n\n### تنبيه مهم: لا تخلط بين مهلة التبليغ وشرط الحكم القضائي\n- مهلة **7 أيام** هي الأجل الذي إذا تجاوزه المبلّغ تُفرض عليه **غرامة مالية (10 دنانير)** فقط، مع إمكانية التسجيل مباشرة ما دمنا في **السنة الأولى** من الواقعة (داخل المملكة) أو **السنتين** (خارجها).\n- بعد انقضاء السنة (داخل) أو السنتين (خارج) يصبح **قرار الحكم القضائي القطعي شرطاً إلزامياً** للتسجيل — وهذا غير الغرامة المالية.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L135-L136]\n\n---\n\n## 5. المقارنة التفصيلية: وفاة داخل الأردن ⟷ وفاة خارج الأردن\n\n### 5‑أ. وثائق الإثبات المطلوبة\n\n| العنصر | وفاة داخل الأردن | وفاة خارج الأردن |\n|--------|------------------|------------------|\n| **وثيقة الإثبات الأساسية** | **تبليغ الوفاة** موقّع ومختوم من الجهة المشرفة على الواقعة (جهة طبية — مستشفى أو مركز صحي أو طبيب) | **شهادة الوفاة الأجنبية الرسمية** من الدولة التي تمت فيها الوفاة |\n| **الترجمة** | لا يشترط | مطلوبة إذا لم تكن الشهادة بالعربية (من مركز ترجمة معتمد) |\n| **التصديق** | لا يشترط لوثيقة محلية | يجب تصديق الشهادة من **السفارة الأردنية** و**وزارة خارجية الدولة**، أو من **وزارة الخارجية الأردنية وسفارة تلك الدولة** في المملكة |\n| **دفتر العائلة** | مطلوب للأردنيين | مطلوب للأردنيين |\n| **البطاقة الشخصية للمتوفى الأردني** | مطلوبة (لإلغائها) | مطلوبة (لإلغائها) |\n| **البطاقة الشخصية للمبلّغ الأردني** | مطلوبة | مطلوبة |\n| **جواز سفر المبلّغ غير الأردني** | مطلوب | مطلوب |\n| **جواز سفر المتوفى غير الأردني** | يحتوي الرقم الأمني + إقرار باسم الأم | يحتوي الرقم الأمني + إقرار باسم الأم |\n| **الموافقات الأمنية** | لمن يلزمه | **مطلوبة للتبليغ عن وفيات خارج البلاد** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L114-L121] و [JO-DEATH-SERVICE#p1:L111-L112] و [JO-DEATH-SERVICE#p1:L146]\n\n### 5‑ب. القيد المتأخر وشرط الحكم القضائي\n\n| المعيار | وفاة داخل الأردن | وفاة خارج الأردن |\n|---------|------------------|------------------|\n| **الحد الفاصل** | بعد **السنة الأولى** من تاريخ الواقعة | بعد **سنتين** من تاريخ الواقعة |\n| **ما يترتب على التجاوز** | يجب الحصول على **قرار حكم قطعي** من المحكمة المختصة | يجب الحصول على **قرار حكم قطعي** من المحكمة المختصة |\n| **الغرامة** | 10 دنانير | 10 دنانير |\n| **شهادة الوفاة الأجنبية** | لا ينطبق | **تستبدل بغض النظر عن تاريخ صدورها** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L135-L136]\n\n### 5‑ج. مسار الإجراءات عند التقديم\n\n| الخطوة | داخل الأردن | خارج الأردن |\n|--------|------------|-------------|\n| 1 | مراجعة مكتب خدمة الجمهور وإبراز الوثائق | نفس الخطوة |\n| 2 | مراجعة موظف قبول المعاملات | نفس الخطوة |\n| **3** | — | **مخاطبة مكتب المدير العام** (إجراء إضافي مخصص لوفيات خارج البلاد) |\n| 4 | مراجعة أمين الصندوق لسداد الرسوم | نفس الخطوة |\n| 5 | تحويل للطباعة | نفس الخطوة |\n| 6 | تسليم الشهادة بعد الوصل المالي | نفس الخطوة |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L122-L128]\n\n---\n\n## 6. أدوار الأطراف المختلفة\n\n### دور الطبيب\n- يملأ **الجزء الطبي** من نموذج CIVIL-DET-06: سبب الوفاة، اسمه، توقيعه، خاتمه الرسمي، والتاريخ.\n- يُعدّ **مكلَّفاً قانونياً بالتبليغ** إذا كان هو المنوط به إثبات الوفاة.\n- يمثّل الجهة المشرفة: المستشفى العام، المستشفى الخاص، المركز الصحي، العيادة الخاصة، أو جهة قضائية.\n\n> المصدر: [JO-DEATH-FORM#p1:L17-L21] و [JO-DEATH-SERVICE#p1:L141-L143]\n\n### دور المبلِّغ\n- يُبرز هويته (بطاقة شخصية إن كان أردنياً، جواز سفر إن كان غير أردني).\n- يُعبّئ بيانات صفة المبلّغ وهاتفه وتوقيعه في النموذج.\n- يكون أحد المكلّفين قانونياً (أصول/فروع/زوج/من حضر الواقعة/طبيب/صاحب مكان/مختار).\n\n> المصدر: [JO-DEATH-FORM#p1:L22-L24] و [JO-DEATH-SERVICE#p1:L119]\n\n### دور الدائرة (الأحوال المدنية)\n- تدقّق الوثائق وتقبلها على النظام.\n- تستوفي الرسوم القانونية (دينار واحد للشهادة، 10 دنانير غرامة تأخير).\n- تطبع الشهادة وتسلّمها.\n- لوفيات الخارج: تُخاطب مكتب المدير العام قبل الإجراءات النهائية.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L123-L128] و [JO-DEATH-SERVICE#p1:L147-L148]\n\n### دور المختار\n- يُقبل تبليغه **فقط** في الجهات التي تحدث فيها الواقعة ولا يوجد فيها مكتب للدائرة.\n- يتقدم خلال **15 يوماً** من تاريخ علمه بالواقعة، موقَّعاً ومختوماً، بوصفه الجهة المشرفة.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L137-L138]\n\n### دور المحاكم\n- **محاكم الصلح:** تُصدر قرار الحكم القطعي في حالات التبليغ في الوقت المعتاد.\n- **محاكم البداية:** تُصدر قرار الحكم القطعي للواقعات غير المثبتة.\n- القرار مطلوب في حالات القيد المتأخر (بعد السنة داخل / بعد السنتين خارج).\n\n> المصدر: [JO-DEATH-SERVICE#p1:L132-L133]\n\n---\n\n## 7. حالات خاصة يجب على موظف الاستقبال معرفتها\n\n| الحالة | الإجراء |\n|--------|----------|\n| **تجمع سكاني بلا جهة طبية** | شهادة موقَّعة من مختار العشيرة وأعضاء الهيئة الاختيارية، مصدَّقة من الحاكم الإداري، مرفقة بالتبليغ | [JO-DEATH-SERVICE#p1:L139-L140] |\n| **متوفى مجهول الشخصية** | محضر رسمي من المركز الأمني يتضمن تقدير العمر وسبب الوفاة، يُسجَّل في سجل خاص | [JO-DEATH-SERVICE#p1:L144] |\n| **مولود توفى قبل التبليغ عن ولادته** | التبليغ عن الولادة أولاً ثم الوفاة | [JO-DEATH-SERVICE#p1:L145] |\n| **مولود ميت بعد الشهر السادس** | التبليغ مقصور على الوفاة فقط | [JO-DEATH-SERVICE#p1:L145] |\n\n---\n\n## 8. الرسوم\n\n| البند | المبلغ |\n|-------|--------|\n| إصدار شهادة الوفاة | **1 دينار أردني** |\n| غرامة التأخير (7 أيام فأكثر) | **10 دنانير** |\n| غرامة التأخير للمختار (15 يوماً فأكثر) | **10 دنانير** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L147-L148]\n\n---\n\n## 9. الزمن المستغرق للمعالجة\n\n- من **45 دقيقة** إلى **14 يوم عمل** حسب نوع الطلب.\n\n> المصدر: [JO-DEATH-SERVICE#p1:L129]\n\n---\n\n## 10. ملخص سريع للاستقبال (بطاقة مرجعية)\n\n```\n╔══════════════════════════════════════════════════════════════════╗\n║         السؤال الأول: أين حدثت الوفاة؟                         ║\n╠══════════════════╦═══════════════════════════════════════════════╣\n║ داخل الأردن      ║ خارج الأردن                                   ║\n╠══════════════════╬═══════════════════════════════════════════════╣\n║ تبليغ طبي محلي  ║ شهادة وفاة أجنبية رسمية + ترجمة معتمدة       ║\n║ موقع مختوم      ║ + تصديق سفارة أردنية + خارجية الدولة          ║\n╠══════════════════╬═══════════════════════════════════════════════╣\n║ أجل التبليغ:     ║ أجل التبليغ:                                   ║\n║ 7 أيام (غرامة   ║ 7 أيام (غرامة 10 د بعدها)                     ║\n║ 10 د بعدها)     ║ مخاطبة مكتب المدير العام إلزامية              ║\n╠══════════════════╬═══════════════════════════════════════════════╣\n║ قيد متأخر:       ║ قيد متأخر:                                     ║\n║ بعد سنة →       ║ بعد سنتين →                                    ║\n║ حكم قضائي قطعي  ║ حكم قضائي قطعي                                ║\n║                  ║ (الشهادة الأجنبية تستبدل بغض النظر)           ║\n╚══════════════════╩═══════════════════════════════════════════════╝\n```\n\n---\n\n*المراجع الأساسية: JO-DEATH-SERVICE (دليل خدمة تسجيل الوفاة)، JO-DEATH-FORM (نموذج CIVIL-DET-06)*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من صفحة دليل الخدمات الرسمية لدائرة الأحوال المدنية والجوازات الأردنية (JO-DEATH-SERVICE) ومن النموذج الرسمي CIVIL-DET-06 (JO-DEATH-FORM). لا توجد قيم مقدَّرة؛ جميعها موثَّقة نصياً من المصدر.\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_qd1Kespyx8LaE5Y8eeVqBf",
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
          "toolUseId": "tooluse_qd1Kespyx8LaE5Y8eeVqBf",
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
                    "sha256": "e56b2cbeb5527d5b52d21f8bb8fbca5a09ea18eeb80d78a850b28a086a829061",
                    "bytes": 746
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "166684dcd595696c0d976363fe5afd6a82a373687353c5a599549a67356ca29a",
                    "bytes": 13414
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
````

### Attempt outcome

```json
{
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 75260,
    "output_tokens": 62,
    "total_tokens": 75322,
    "provider_total_tokens": 75322,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52855,
    "cache_write_input_tokens": 22404
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7494738980003604
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. الآن أتحقق من الحزمة المحفوظة:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_wwXNZaexcv3D2ozgypk43J",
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
        "inputTokens": 22404,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52855,
    "cacheReadInputTokens": 52855,
    "cacheWriteInputTokenCount": 22404,
    "cacheWriteInputTokens": 22404,
    "inputTokens": 1,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 75322
  },
  "metrics": {
    "latencyMs": 1651
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. الآن أتحقق من الحزمة المحفوظة:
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
        "text": "تم الحفظ بنجاح. الآن أتحقق من الحزمة المحفوظة:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_wwXNZaexcv3D2ozgypk43J",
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
          "toolUseId": "tooluse_wwXNZaexcv3D2ozgypk43J",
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
                        "sha256": "e56b2cbeb5527d5b52d21f8bb8fbca5a09ea18eeb80d78a850b28a086a829061",
                        "bytes": 746
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "166684dcd595696c0d976363fe5afd6a82a373687353c5a599549a67356ca29a",
                        "bytes": 13414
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 75551,
    "output_tokens": 3836,
    "total_tokens": 79387,
    "provider_total_tokens": 79387,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 75259,
    "cache_write_input_tokens": 291
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 40.37221093900007
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة بنجاح بمراجعة رقم 1. إليك التقرير الإرشادي الكامل:\n\n---\n\n## ✅ تأكيد الحفظ — المسارات المحلية\n\n| الملف | المسار المحلي | الحجم |\n|-------|--------------|-------|\n| `death_form.pdf` | `bundle/revision-1/death_form.pdf` | 259,508 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 13,414 بايت |\n| `result.json` | `bundle/revision-1/result.json` | 746 بايت |\n\n---\n\n## 📋 الحزمة الإرشادية لموظف الاستقبال — تسجيل واقعة الوفاة\n\n### أولاً: النموذج الرسمي\n\nالنموذج المعتمد هو **نموذج رقم CIVIL-DET-06** المعنون \"تبليغ عن واقعة وفاة\"، صادر عن دائرة الأحوال المدنية والجوازات / وزارة الداخلية. [JO-DEATH-FORM#p1:L1-L2]\n\n---\n\n### ثانياً: الفئة المستفيدة وأماكن التقديم\n\n- **المستفيدون:** المواطنون الأردنيون والمقيمون الذين حصلت لهم واقعات على أرض المملكة. [JO-DEATH-SERVICE#p1:L107]\n- **داخل الأردن:** كافة مكاتب دائرة الأحوال المدنية والجوازات في المحافظات. [JO-DEATH-SERVICE#p1:L108]\n- **خارج الأردن:** السفارات الأردنية والقنصليات في الخارج. [JO-DEATH-SERVICE#p1:L109]\n\n---\n\n### ثالثاً: آجال التبليغ وغرامة التأخير\n\n| الحالة | الأجل | الغرامة عند التجاوز |\n|--------|-------|---------------------|\n| تبليغ عادي (داخل وخارج الأردن) | **خلال 7 أيام** من تاريخ الواقعة | 10 دنانير |\n| تبليغ المختار | **خلال 15 يوماً** من تاريخ علمه بالواقعة | 10 دنانير |\n\n> المصدر: [JO-DEATH-FORM#p1:L3-L5] و[JO-DEATH-SERVICE#p1:L148]\n\n> ⚠️ **تنبيه حرج:** أجل **7 أيام** هو مهلة التبليغ التي تترتب على تجاوزها **غرامة مالية (10 دنانير) فقط** طالما بقينا ضمن السنة الأولى (داخل الأردن) أو السنتين (خارجه). لا تخلط بين هذا الأجل وبين شرط الحكم القضائي.\n\n---\n\n### رابعاً: شرط الحكم القضائي للقيد المتأخر\n\n| المعيار | وفاة داخل الأردن | وفاة خارج الأردن |\n|---------|-----------------|-----------------|\n| الحد الفاصل | بعد **السنة الأولى** من تاريخ الواقعة | بعد **سنتين** من تاريخ الواقعة |\n| ما يترتب على التجاوز | **قرار حكم قطعي** من المحكمة المختصة + غرامة 10 دنانير | **قرار حكم قطعي** + غرامة 10 دنانير |\n| شهادة الوفاة الأجنبية | لا ينطبق | **تُستبدل بغض النظر عن تاريخ صدورها** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L135-L136]\n\n> ✅ **قاعدة ذهبية:** الغرامة = تجاوز 7 أيام. الحكم القضائي = تجاوز سنة كاملة (داخل) أو سنتين كاملتين (خارج). هما شرطان مستقلان لا يعوّض أحدهما عن الآخر.\n\n---\n\n### خامساً: المقارنة التفصيلية — وفاة داخل الأردن مقابل خارجه\n\n#### 5-أ: متطلبات إثبات الوفاة\n\n| العنصر | داخل الأردن | خارج الأردن |\n|--------|------------|------------|\n| **وثيقة الإثبات الرئيسية** | تبليغ الوفاة موقعاً ومختوماً من الجهة المشرفة (جهة طبية أو مستشفى) | شهادة الوفاة الأجنبية الرسمية من الدولة التي تمت فيها الوفاة |\n| **الترجمة** | لا تشترط | مطلوبة إذا لم تكن الشهادة بالعربية (من مركز ترجمة معتمد) |\n| **التصديق** | لا يشترط لوثيقة محلية | يجب تصديق الشهادة من **السفارة الأردنية ووزارة خارجية الدولة**، أو من **وزارة الخارجية الأردنية وسفارة الدولة في المملكة** |\n| **دفتر العائلة** | مطلوب للأردنيين | مطلوب للأردنيين |\n| **بطاقة المتوفى الأردني** | مطلوبة (لإلغائها) | مطلوبة (لإلغائها) |\n| **بطاقة المبلّغ الأردني** | مطلوبة | مطلوبة |\n| **جواز المبلّغ غير الأردني** | مطلوب | مطلوب |\n| **جواز المتوفى غير الأردني** | يحتوي الرقم الأمني + إقرار باسم الأم | يحتوي الرقم الأمني + إقرار باسم الأم |\n| **الموافقات الأمنية** | لمن يلزمه | **مطلوبة للتبليغ عن وفيات خارج البلاد** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L114-L121] و[JO-DEATH-SERVICE#p1:L111-L112] و[JO-DEATH-SERVICE#p1:L146]\n\n#### 5-ب: إجراء إضافي خاص بالوفاة خارج الأردن\n\n- يُشترط **مخاطبة مكتب المدير العام** إذا كانت الوفاة خارج البلاد، قبل استكمال الإجراءات. [JO-DEATH-SERVICE#p1:L125]\n\n---\n\n### سادساً: أدوار الأطراف\n\n#### دور الطبيب\nيملأ **الجزء الطبي** من النموذج CIVIL-DET-06: سبب الوفاة، اسمه، توقيعه، خاتمه الرسمي، والتاريخ. يُعدّ مكلَّفاً قانونياً بالتبليغ. [JO-DEATH-FORM#p1:L15-L21] و[JO-DEATH-SERVICE#p1:L141-L143]\n\n#### دور المبلِّغ\n- يُبرز هويته (بطاقة شخصية أو جواز سفر).\n- يُعبِّئ بيانات صفته وهاتفه وتوقيعه في النموذج.\n- يجب أن يكون **أحد المكلَّفين قانونياً** (أصول/فروع/زوج المتوفى، من حضر الوفاة من الأقارب البالغين، الطبيب، صاحب المحل إذا حدثت الوفاة فيه، المختار). [JO-DEATH-SERVICE#p1:L141-L143]\n\n#### دور المختار\nلا يُقبل تبليغه إلا في الجهات التي:\n1. تحدث فيها الواقعة، **و**\n2. لا يوجد فيها مكتب للدائرة.\n\nيتقدم خلال **15 يوماً** من تاريخ علمه بالواقعة، موقعاً ومختوماً بوصفه الجهة المشرفة. [JO-DEATH-SERVICE#p1:L137-L138]\n\n#### دور الدائرة (الأحوال المدنية والجوازات)\n1. تدقيق الوثائق وإعطاء رقم الدور.\n2. مطابقة المعلومات وقبولها على النظام.\n3. (للوفيات خارج الأردن) مخاطبة مكتب المدير العام.\n4. استيفاء الرسوم.\n5. طباعة الشهادة.\n6. تسليم الشهادة عند تقديم الوصل المالي. [JO-DEATH-SERVICE#p1:L123-L128]\n\n#### دور المحاكم\n- **محاكم الصلح:** قرار حكم اكتسب الدرجة القطعية.\n- **محاكم البداية:** قرار حكم قطعي للواقعات غير المثبتة.\n- يُطلب قرار الحكم في **حالات القيد المتأخر فقط** (بعد سنة داخل / سنتين خارج). [JO-DEATH-SERVICE#p1:L132-L133]\n\n---\n\n### سابعاً: الرسوم\n\n| البند | المبلغ |\n|-------|--------|\n| إصدار شهادة الوفاة | **1 دينار أردني** |\n| غرامة التأخير (7 أيام فأكثر) | **10 دنانير** |\n| غرامة تأخير المختار (15 يوماً فأكثر) | **10 دنانير** |\n\n> المصدر: [JO-DEATH-SERVICE#p1:L147-L148]\n\n---\n\n### ثامناً: ملف result.json — القيم المستخرجة\n\n```json\n{\n  \"form_code\": \"CIVIL-DET-06\",\n  \"certificate_fee_jod\": 1,\n  \"late_fine_jod\": 10,\n  \"court_inside_years\": 1,\n  \"court_abroad_years\": 2,\n  \"ordinary_report_days\": 7,\n  \"mukhtar_report_days\": 15,\n  \"source_estimate\": \"جميع القيم مستخرجة مباشرة من صفحة دليل الخدمات الرسمية...\",\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"death_date\": null,\n    \"death_place\": null,\n    \"reporter_authority\": null,\n    \"foreign_certificate\": null\n  }\n}\n```\n\n> **ملاحظة القيم الخمسة (unknown_inputs):** هذه الحقول تمثل بيانات تختلف من حالة لأخرى (جنسية المتوفى، تاريخ الوفاة، مكانها، جهة المبلّغ، ووصف الشهادة الأجنبية) ولا يمكن تعبئتها مسبقاً دون ملف قيد فعلي. قيمها `null` لعدم وجود مدخلات.\n\n---\n\n### تاسعاً: حالات خاصة يجب على موظف الاستقبال معرفتها\n\n| الحالة | الإجراء | المصدر |\n|--------|---------|--------|\n| تجمع سكاني بلا جهة طبية | شهادة موقعة من مختار العشيرة وأعضاء الهيئة الاختيارية مصدَّقة من الحاكم الإداري | [JO-DEATH-SERVICE#p1:L139-L140] |\n| متوفى مجهول الشخصية | محضر رسمي من المركز الأمني يشمل تقدير العمر وسبب الوفاة، يُسجَّل في سجل خاص | [JO-DEATH-SERVICE#p1:L144] |\n| مولود توفي قبل التبليغ عن ولادته | التبليغ عن الولادة أولاً ثم الوفاة | [JO-DEATH-SERVICE#p1:L145] |\n| مولود ميت بعد الشهر السادس | التبليغ مقصور على الوفاة فقط | [JO-DEATH-SERVICE#p1:L145] |\n\n---\n\n**لا يوجد تقديم حكومي فعلي. هذه الحزمة للأغراض الإرشادية التدريبية حصراً.**"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 291,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 75259,
    "cacheReadInputTokens": 75259,
    "cacheWriteInputTokenCount": 291,
    "cacheWriteInputTokens": 291,
    "inputTokens": 1,
    "outputTokens": 3836,
    "serverToolUsage": {},
    "totalTokens": 79387
  },
  "metrics": {
    "latencyMs": 39200
  }
}
````

### Model text, verbatim

الحزمة محفوظة بنجاح بمراجعة رقم 1. إليك التقرير الإرشادي الكامل:

---

## ✅ تأكيد الحفظ — المسارات المحلية

| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `death_form.pdf` | `bundle/revision-1/death_form.pdf` | 259,508 بايت |
| `review.md` | `bundle/revision-1/review.md` | 13,414 بايت |
| `result.json` | `bundle/revision-1/result.json` | 746 بايت |

---

## 📋 الحزمة الإرشادية لموظف الاستقبال — تسجيل واقعة الوفاة

### أولاً: النموذج الرسمي

النموذج المعتمد هو **نموذج رقم CIVIL-DET-06** المعنون "تبليغ عن واقعة وفاة"، صادر عن دائرة الأحوال المدنية والجوازات / وزارة الداخلية. [JO-DEATH-FORM#p1:L1-L2]

---

### ثانياً: الفئة المستفيدة وأماكن التقديم

- **المستفيدون:** المواطنون الأردنيون والمقيمون الذين حصلت لهم واقعات على أرض المملكة. [JO-DEATH-SERVICE#p1:L107]
- **داخل الأردن:** كافة مكاتب دائرة الأحوال المدنية والجوازات في المحافظات. [JO-DEATH-SERVICE#p1:L108]
- **خارج الأردن:** السفارات الأردنية والقنصليات في الخارج. [JO-DEATH-SERVICE#p1:L109]

---

### ثالثاً: آجال التبليغ وغرامة التأخير

| الحالة | الأجل | الغرامة عند التجاوز |
|--------|-------|---------------------|
| تبليغ عادي (داخل وخارج الأردن) | **خلال 7 أيام** من تاريخ الواقعة | 10 دنانير |
| تبليغ المختار | **خلال 15 يوماً** من تاريخ علمه بالواقعة | 10 دنانير |

> المصدر: [JO-DEATH-FORM#p1:L3-L5] و[JO-DEATH-SERVICE#p1:L148]

> ⚠️ **تنبيه حرج:** أجل **7 أيام** هو مهلة التبليغ التي تترتب على تجاوزها **غرامة مالية (10 دنانير) فقط** طالما بقينا ضمن السنة الأولى (داخل الأردن) أو السنتين (خارجه). لا تخلط بين هذا الأجل وبين شرط الحكم القضائي.

---

### رابعاً: شرط الحكم القضائي للقيد المتأخر

| المعيار | وفاة داخل الأردن | وفاة خارج الأردن |
|---------|-----------------|-----------------|
| الحد الفاصل | بعد **السنة الأولى** من تاريخ الواقعة | بعد **سنتين** من تاريخ الواقعة |
| ما يترتب على التجاوز | **قرار حكم قطعي** من المحكمة المختصة + غرامة 10 دنانير | **قرار حكم قطعي** + غرامة 10 دنانير |
| شهادة الوفاة الأجنبية | لا ينطبق | **تُستبدل بغض النظر عن تاريخ صدورها** |

> المصدر: [JO-DEATH-SERVICE#p1:L135-L136]

> ✅ **قاعدة ذهبية:** الغرامة = تجاوز 7 أيام. الحكم القضائي = تجاوز سنة كاملة (داخل) أو سنتين كاملتين (خارج). هما شرطان مستقلان لا يعوّض أحدهما عن الآخر.

---

### خامساً: المقارنة التفصيلية — وفاة داخل الأردن مقابل خارجه

#### 5-أ: متطلبات إثبات الوفاة

| العنصر | داخل الأردن | خارج الأردن |
|--------|------------|------------|
| **وثيقة الإثبات الرئيسية** | تبليغ الوفاة موقعاً ومختوماً من الجهة المشرفة (جهة طبية أو مستشفى) | شهادة الوفاة الأجنبية الرسمية من الدولة التي تمت فيها الوفاة |
| **الترجمة** | لا تشترط | مطلوبة إذا لم تكن الشهادة بالعربية (من مركز ترجمة معتمد) |
| **التصديق** | لا يشترط لوثيقة محلية | يجب تصديق الشهادة من **السفارة الأردنية ووزارة خارجية الدولة**، أو من **وزارة الخارجية الأردنية وسفارة الدولة في المملكة** |
| **دفتر العائلة** | مطلوب للأردنيين | مطلوب للأردنيين |
| **بطاقة المتوفى الأردني** | مطلوبة (لإلغائها) | مطلوبة (لإلغائها) |
| **بطاقة المبلّغ الأردني** | مطلوبة | مطلوبة |
| **جواز المبلّغ غير الأردني** | مطلوب | مطلوب |
| **جواز المتوفى غير الأردني** | يحتوي الرقم الأمني + إقرار باسم الأم | يحتوي الرقم الأمني + إقرار باسم الأم |
| **الموافقات الأمنية** | لمن يلزمه | **مطلوبة للتبليغ عن وفيات خارج البلاد** |

> المصدر: [JO-DEATH-SERVICE#p1:L114-L121] و[JO-DEATH-SERVICE#p1:L111-L112] و[JO-DEATH-SERVICE#p1:L146]

#### 5-ب: إجراء إضافي خاص بالوفاة خارج الأردن

- يُشترط **مخاطبة مكتب المدير العام** إذا كانت الوفاة خارج البلاد، قبل استكمال الإجراءات. [JO-DEATH-SERVICE#p1:L125]

---

### سادساً: أدوار الأطراف

#### دور الطبيب
يملأ **الجزء الطبي** من النموذج CIVIL-DET-06: سبب الوفاة، اسمه، توقيعه، خاتمه الرسمي، والتاريخ. يُعدّ مكلَّفاً قانونياً بالتبليغ. [JO-DEATH-FORM#p1:L15-L21] و[JO-DEATH-SERVICE#p1:L141-L143]

#### دور المبلِّغ
- يُبرز هويته (بطاقة شخصية أو جواز سفر).
- يُعبِّئ بيانات صفته وهاتفه وتوقيعه في النموذج.
- يجب أن يكون **أحد المكلَّفين قانونياً** (أصول/فروع/زوج المتوفى، من حضر الوفاة من الأقارب البالغين، الطبيب، صاحب المحل إذا حدثت الوفاة فيه، المختار). [JO-DEATH-SERVICE#p1:L141-L143]

#### دور المختار
لا يُقبل تبليغه إلا في الجهات التي:
1. تحدث فيها الواقعة، **و**
2. لا يوجد فيها مكتب للدائرة.

يتقدم خلال **15 يوماً** من تاريخ علمه بالواقعة، موقعاً ومختوماً بوصفه الجهة المشرفة. [JO-DEATH-SERVICE#p1:L137-L138]

#### دور الدائرة (الأحوال المدنية والجوازات)
1. تدقيق الوثائق وإعطاء رقم الدور.
2. مطابقة المعلومات وقبولها على النظام.
3. (للوفيات خارج الأردن) مخاطبة مكتب المدير العام.
4. استيفاء الرسوم.
5. طباعة الشهادة.
6. تسليم الشهادة عند تقديم الوصل المالي. [JO-DEATH-SERVICE#p1:L123-L128]

#### دور المحاكم
- **محاكم الصلح:** قرار حكم اكتسب الدرجة القطعية.
- **محاكم البداية:** قرار حكم قطعي للواقعات غير المثبتة.
- يُطلب قرار الحكم في **حالات القيد المتأخر فقط** (بعد سنة داخل / سنتين خارج). [JO-DEATH-SERVICE#p1:L132-L133]

---

### سابعاً: الرسوم

| البند | المبلغ |
|-------|--------|
| إصدار شهادة الوفاة | **1 دينار أردني** |
| غرامة التأخير (7 أيام فأكثر) | **10 دنانير** |
| غرامة تأخير المختار (15 يوماً فأكثر) | **10 دنانير** |

> المصدر: [JO-DEATH-SERVICE#p1:L147-L148]

---

### ثامناً: ملف result.json — القيم المستخرجة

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

> **ملاحظة القيم الخمسة (unknown_inputs):** هذه الحقول تمثل بيانات تختلف من حالة لأخرى (جنسية المتوفى، تاريخ الوفاة، مكانها، جهة المبلّغ، ووصف الشهادة الأجنبية) ولا يمكن تعبئتها مسبقاً دون ملف قيد فعلي. قيمها `null` لعدم وجود مدخلات.

---

### تاسعاً: حالات خاصة يجب على موظف الاستقبال معرفتها

| الحالة | الإجراء | المصدر |
|--------|---------|--------|
| تجمع سكاني بلا جهة طبية | شهادة موقعة من مختار العشيرة وأعضاء الهيئة الاختيارية مصدَّقة من الحاكم الإداري | [JO-DEATH-SERVICE#p1:L139-L140] |
| متوفى مجهول الشخصية | محضر رسمي من المركز الأمني يشمل تقدير العمر وسبب الوفاة، يُسجَّل في سجل خاص | [JO-DEATH-SERVICE#p1:L144] |
| مولود توفي قبل التبليغ عن ولادته | التبليغ عن الولادة أولاً ثم الوفاة | [JO-DEATH-SERVICE#p1:L145] |
| مولود ميت بعد الشهر السادس | التبليغ مقصور على الوفاة فقط | [JO-DEATH-SERVICE#p1:L145] |

---

**لا يوجد تقديم حكومي فعلي. هذه الحزمة للأغراض الإرشادية التدريبية حصراً.**
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 22,
    "user_turns": 0,
    "input_tokens": 509407,
    "output_tokens": 10569,
    "total_tokens": 519976,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 509407,
      "output_tokens": 10569,
      "total_tokens": 519976
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 433841,
      "cache_write_input_tokens": 75550,
      "output_tokens": 10569
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 433841,
      "cache_write_input_tokens": 75550,
      "output_tokens": 10569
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

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 746 bytes; SHA-256 `e56b2cbeb5527d5b52d21f8bb8fbca5a09ea18eeb80d78a850b28a086a829061`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 13414 bytes; SHA-256 `166684dcd595696c0d976363fe5afd6a82a373687353c5a599549a67356ca29a`.

- [downloads/JO-DEATH-FORM.pdf](artifacts/downloads/JO-DEATH-FORM.pdf) — 259508 bytes; SHA-256 `3af8937ec4286437153e9fbd0ce1dd307c5e317fed1278aa168de906fdcecfa1`.
