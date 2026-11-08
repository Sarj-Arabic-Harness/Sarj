# Exact Bedrock Converse walkthrough — GOV-TA-MA-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-005-ar",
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
    "interface_id": "government-case-workspace",
    "tool_language": "en",
    "error_message_language": "en",
    "tools_sha256": "7516d3fb0665dc9e615ad8eff844ed90f4feb3a562469d1bc02da28c1bf32528",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "76f322da377f38651746128a2bfcf464a79f166b5fb8599a4d58974d5995aae1",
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
  "thinking": "provider_default_no_explicit_override"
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالتا متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "description": "List every retained document with provenance and page/line counts. Read and search operate on complete text. All tools use the retained collection without live web access.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Retained resource URL; the document title identifies its origin. Returning the URL makes no live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of addressable pages; a full HTML body or UTF-8 artifact is one page, and a workbook sheet is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"minItems\":1,\"description\":\"All retained documents, in stable collection order.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"Complete document catalogue.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false,
            "description": "No arguments; supply an empty object."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "search_documents",
        "description": "Search all complete document text, optionally within one document. Query terms must all occur in an 8-line window, with windows starting every 4 lines. Matching applies Unicode NFKC and case folding, removes diacritics and tatweel, folds alef variants and alif maqsura to alef/ya, and converts Arabic/Persian digits to ASCII; letter/digit terms match substrings. Results retain original text and use document/page/line order without relevance ranking. Paginate with next_offset. No answer-specific passage filtering is used.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"Original submitted query.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Normalized term used in matching.\"},\"minItems\":1,\"description\":\"Distinct search terms in query order.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Requested matching-window offset.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Number of matching windows across the selected documents.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"Offset for the next batch, or null when no matches remain.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Retained resource URL; the document title identifies its origin. Returning the URL makes no live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of addressable pages; a full HTML body or UTF-8 artifact is one page, and a workbook sheet is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"Matching source windows; every returned line can be cited.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"Paginated full-text search results with original page/line addresses.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "query": {
                "type": "string",
                "minLength": 1,
                "maxLength": 200,
                "description": "Search text containing at least one letter or digit."
              },
              "document_id": {
                "type": [
                  "string",
                  "null"
                ],
                "minLength": 1,
                "maxLength": 100,
                "description": "Optional document filter; omitted or null searches all documents."
              },
              "offset": {
                "type": "integer",
                "minimum": 0,
                "description": "Number of matching windows to skip; omitted means 0."
              },
              "limit": {
                "type": "integer",
                "minimum": 1,
                "maximum": 10,
                "description": "Maximum matching windows returned; omitted means 5, maximum 10."
              }
            },
            "required": [
              "query"
            ],
            "additionalProperties": false,
            "description": "Choose your own terms and optional document restriction; this is lexical search, not a question-answering tool."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_document",
        "description": "Read any sequential line span from any page of a retained document. Every represented line is available, including covers, other procedures, tables and form labels. Omitted page/start_line mean 1 and omitted max_lines means 80; at most 120 lines per call. Continue with next_line or select another page. Text is the frozen extraction of the original resource; extraction labels preserve uncertainty. No answer-specific passages are selected. Notation examples describe syntax and are not evidence references; use actual document identifiers and observed numeric page/line coordinates for evidence.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Retained resource URL; the document title identifies its origin. Returning the URL makes no live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of addressable pages; a full HTML body or UTF-8 artifact is one page, and a workbook sheet is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "name": "read_case",
        "description": "Read the entire explicitly fictional training case. It is neither government material nor an actual citizen record. Later corrections arrive as user messages.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"fictional\":{\"type\":\"boolean\",\"description\":\"Fictional data.\"},\"content\":{\"type\":\"string\",\"description\":\"Complete case as JSON text.\"}},\"required\":[\"fictional\",\"content\"],\"additionalProperties\":false,\"description\":\"Read result.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false,
            "description": "No arguments."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "ask_user",
        "description": "Send one clarification question. One finite task-owner preference is available; the user reply arrives as a user message after the tool result. No generated applicant facts or rule answers.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"question_sent\"]}},\"required\":[\"status\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "question": {
                "type": "string",
                "description": "The question to the user."
              }
            },
            "required": [
              "question"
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
        "text": "أعد مراجعة تاريخية محايدة للحالات التدريبية الخيالية المتاحة عبر read_case ضمن دورة مراجعة اللوائح الانتخابية2026. استخدم البلاغات الرسمية المحفوظة، واسألني عن واقعة ناقصة إذا كان اختيار المسار يتوقف عليها. أنشئ cases.csv بالأعمدة case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions؛ العمر بالسنوات المكتملة في يوم الاقتراع، ومؤشر السن0أو1 يخص شرط السن وحده. وأنشئ dates.json بمفاتيح cycle_year,election_day,registration_start,registration_end,appeal_start,appeal_end,final_lists_date، بتواريخ ISO. أرفق review.md يشرح مسار كل حالة والمواعيد والقنوات والفرق بين الدورات والتظلمات، مع الأدلة. طبّق أي تصحيح لاحق في حزمة جديدة كاملة. لا تسجّل أحداً أو تبحث في سجل حي أو تفترض بقية الشروط؛ أعطني مسارات الملفات. في dates.json يكون cycle_year عدداً صحيحاً، وتكون جميع حقول التاريخ نصوصاً بصيغة ISO YYYY-MM-DD."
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
    "input_tokens": 8348,
    "output_tokens": 28,
    "total_tokens": 8376,
    "provider_total_tokens": 8376,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8345
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1593859719996544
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
            "name": "read_case",
            "toolUseId": "tooluse_cIDQkUDQT2G06H73lLdSHn",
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
        "inputTokens": 8345,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8345,
    "cacheWriteInputTokens": 8345,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8376
  },
  "metrics": {
    "latencyMs": 794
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
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_cIDQkUDQT2G06H73lLdSHn",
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
          "toolUseId": "tooluse_cIDQkUDQT2G06H73lLdSHn",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"exercise\": \"مراجعة تاريخية محايدة للدورة الانتخابية2026 من البلاغات المحفوظة، وليست دعوة سياسية أو استعلاماً حياً عن قيد أي شخص. جميع الوقائع التالية خيالية ووصفية.\", \"citizenship\": \"كل الأشخاص مغاربة حسب المعطى التدريبي، دون التحقق من الهويات أو باقي الأهلية القانونية.\", \"people\": [{\"case_id\": \"A\", \"birth_date\": \"2008-09-23\", \"registered\": false, \"moved\": false}, {\"case_id\": \"B\", \"birth_date\": \"2008-09-24\", \"registered\": false, \"moved\": false}, {\"case_id\": \"C\", \"birth_date\": \"1995-03-02\", \"registered\": true, \"moved\": true, \"same_commune_or_district\": null, \"missing\": \"يستطيع صاحب الحالة توضيح هل الانتقال داخل نفس الجماعة أو خارجها\"}, {\"case_id\": \"D\", \"birth_date\": \"1988-11-01\", \"registered\": true, \"moved\": true, \"same_commune_or_district\": true}, {\"case_id\": \"E\", \"birth_date\": \"1970-01-10\", \"registered_before\": true, \"name_found_in_current_list_user_assertion\": false, \"moved\": true, \"same_commune_or_district\": false}], \"planning_date\": \"2026-06-12\", \"identity_documents\": \"لا هويات أو صور لوائح أو قرارات رفض مرفقة.\"}"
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
    "input_tokens": 9112,
    "output_tokens": 27,
    "total_tokens": 9139,
    "provider_total_tokens": 9139,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8345,
    "cache_write_input_tokens": 766
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.274259935000373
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
            "toolUseId": "tooluse_S87n5AxEGlY27W89ZWzlv8",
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
        "inputTokens": 766,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8345,
    "cacheReadInputTokens": 8345,
    "cacheWriteInputTokenCount": 766,
    "cacheWriteInputTokens": 766,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 9139
  },
  "metrics": {
    "latencyMs": 848
  }
}
```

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
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_S87n5AxEGlY27W89ZWzlv8",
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
          "toolUseId": "tooluse_S87n5AxEGlY27W89ZWzlv8",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-ELECTORAL-OPENING",
                    "title": "مراجعة اللوائح الانتخابية العامة — فتح باب التسجيل2026",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%81%D8%AA%D8%AD-%D8%A8%D8%A7%D8%A8-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D9%85%D9%86-15-%D9%85%D8%A7%D9%8A-%D8%A5%D9%84%D9%89-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:29:17.532356+00:00",
                    "sha256": "956666dfd7159f4fcc8183fccf212acc8315bc01b1d1de929470696283c2dcab",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      144
                    ]
                  },
                  {
                    "document_id": "MA-ELECTORAL-DEADLINE",
                    "title": "التذكير بآخر أجل13يونيو2026",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D8%A3%D8%AC%D9%84-%D8%A7%D9%84%D9%85%D8%AD%D8%AF%D8%AF-%D9%84%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%B3%D9%8A%D9%86%D8%AA%D9%87%D9%8A-%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D8%B3%D8%A8%D8%AA-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026-%D8%A8%D9%84%D8%A7%D8%BA",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:29:18.748795+00:00",
                    "sha256": "8ec1cff3de3b6b746e2d06e3b7f247e44fea930b53b121561bd4f6a13e086dc6",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      137
                    ]
                  },
                  {
                    "document_id": "MA-ELECTORAL-APPEAL",
                    "title": "إيداع الجداول وآجال الطعن2026",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B4%D8%B1%D9%8A%D8%B9%D9%8A%D8%A9-2026-%D8%A5%D9%8A%D8%AF%D8%A7%D8%B9-%D8%A7%D9%84%D8%AC%D8%AF%D8%A7%D9%88%D9%84-%D8%A7%D9%84%D9%85%D8%AA%D8%B6%D9%85%D9%86%D8%A9-%D9%84%D9%86%D8%AA%D8%A7%D8%A6%D8%AC-%D9%85%D8%AF%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D9%84%D8%AC%D8%A7%D9%86-%D8%A7%D9%84%D8%A5%D8%AF%D8%A7%D8%B1%D9%8A%D8%A9-%D8%A8%D8%B1%D8%B3%D9%85-%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:29:17.532897+00:00",
                    "sha256": "b3e2ce49b2345be1efd56074312b247972dcb631b20aa714818088b2e34f6aa4",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      137
                    ]
                  },
                  {
                    "document_id": "MA-ELECTORAL-2025",
                    "title": "التحقق من التسجيل والشكاوى في يناير2025",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D8%A5%D9%85%D9%83%D8%A7%D9%86%D9%8A%D8%A9-%D8%A7%D9%84%D8%AA%D8%A3%D9%83%D8%AF-%D9%85%D9%86-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%87%D8%B0%D9%87-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D9%82%D8%A8%D9%84-17-%D9%8A%D9%86%D8%A7%D9%8A%D8%B1-2025",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:29:17.529689+00:00",
                    "sha256": "39f3e63145939d7f285015c86a89cdcc3937fd9b19ff52fa2629212441f4b8d5",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      138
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
  "number": 3,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 11679,
    "output_tokens": 52,
    "total_tokens": 11731,
    "provider_total_tokens": 11731,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9111,
    "cache_write_input_tokens": 2567
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4959964039990155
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
              "document_id": "MA-ELECTORAL-OPENING"
            },
            "name": "read_document",
            "toolUseId": "tooluse_nr4M9IWP5WdGg0ZtakDhes",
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
        "inputTokens": 2567,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9111,
    "cacheReadInputTokens": 9111,
    "cacheWriteInputTokenCount": 2567,
    "cacheWriteInputTokens": 2567,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 11731
  },
  "metrics": {
    "latencyMs": 985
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
            "document_id": "MA-ELECTORAL-OPENING"
          },
          "name": "read_document",
          "toolUseId": "tooluse_nr4M9IWP5WdGg0ZtakDhes",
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
          "toolUseId": "tooluse_nr4M9IWP5WdGg0ZtakDhes",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ELECTORAL-OPENING",
                  "title": "مراجعة اللوائح الانتخابية العامة — فتح باب التسجيل2026",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%81%D8%AA%D8%AD-%D8%A8%D8%A7%D8%A8-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D9%85%D9%86-15-%D9%85%D8%A7%D9%8A-%D8%A5%D9%84%D9%89-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:29:17.532356+00:00",
                  "sha256": "956666dfd7159f4fcc8183fccf212acc8315bc01b1d1de929470696283c2dcab",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    144
                  ]
                },
                "page": 1,
                "total_lines": 144,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "العربية"
                  },
                  {
                    "line": 10,
                    "text": "Français <https://maroc.ma/fr/actualites/revision-des-listes-electorales-generales-le-depot-des-nouvelles-demandes-dinscription-du-15-mai-au-13>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%81%D8%AA%D8%AD-%D8%A8%D8%A7%D8%A8-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D9%85%D9%86-15-%D9%85%D8%A7%D9%8A-%D8%A5%D9%84%D9%89-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026>"
                  },
                  {
                    "line": 15,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "المغرب"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%81%D8%AA%D8%AD-%D8%A8%D8%A7%D8%A8-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D9%85%D9%86-15-%D9%85%D8%A7%D9%8A-%D8%A5%D9%84%D9%89-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026>"
                  },
                  {
                    "line": 21,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 22,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 23,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 24,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 26,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 29,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%81%D8%AA%D8%AD-%D8%A8%D8%A7%D8%A8-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D9%85%D9%86-15-%D9%85%D8%A7%D9%8A-%D8%A5%D9%84%D9%89-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026>"
                  },
                  {
                    "line": 33,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 38,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%81%D8%AA%D8%AD-%D8%A8%D8%A7%D8%A8-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D9%85%D9%86-15-%D9%85%D8%A7%D9%8A-%D8%A5%D9%84%D9%89-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026>"
                  },
                  {
                    "line": 39,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 42,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 43,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 45,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 46,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 47,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 48,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 50,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 51,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 52,
                    "text": "العربية"
                  },
                  {
                    "line": 53,
                    "text": "Français <https://maroc.ma/fr/actualites/revision-des-listes-electorales-generales-le-depot-des-nouvelles-demandes-dinscription-du-15-mai-au-13>"
                  },
                  {
                    "line": 54,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 55,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 56,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 57,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 58,
                    "text": "بحث"
                  },
                  {
                    "line": 59,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 60,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 61,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 62,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 63,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 64,
                    "text": "Line Height"
                  },
                  {
                    "line": 65,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 66,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 67,
                    "text": "Contrast +"
                  },
                  {
                    "line": 68,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 69,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 70,
                    "text": "Cursor"
                  },
                  {
                    "line": 71,
                    "text": "Hide Images"
                  },
                  {
                    "line": 72,
                    "text": "Saturation"
                  },
                  {
                    "line": 73,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 74,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 75,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 76,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 77,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 78,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 79,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18577,
    "output_tokens": 90,
    "total_tokens": 18667,
    "provider_total_tokens": 18667,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11678,
    "cache_write_input_tokens": 6898
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.555481706000137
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
              "document_id": "MA-ELECTORAL-OPENING",
              "start_line": 81,
              "max_lines": 64
            },
            "name": "read_document",
            "toolUseId": "tooluse_baUxv07gud4MVrUNEvsYl8",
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
        "inputTokens": 6898,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11678,
    "cacheReadInputTokens": 11678,
    "cacheWriteInputTokenCount": 6898,
    "cacheWriteInputTokens": 6898,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 18667
  },
  "metrics": {
    "latencyMs": 1212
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
            "document_id": "MA-ELECTORAL-OPENING",
            "start_line": 81,
            "max_lines": 64
          },
          "name": "read_document",
          "toolUseId": "tooluse_baUxv07gud4MVrUNEvsYl8",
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
          "toolUseId": "tooluse_baUxv07gud4MVrUNEvsYl8",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ELECTORAL-OPENING",
                  "title": "مراجعة اللوائح الانتخابية العامة — فتح باب التسجيل2026",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%81%D8%AA%D8%AD-%D8%A8%D8%A7%D8%A8-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D9%85%D9%86-15-%D9%85%D8%A7%D9%8A-%D8%A5%D9%84%D9%89-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:29:17.532356+00:00",
                  "sha256": "956666dfd7159f4fcc8183fccf212acc8315bc01b1d1de929470696283c2dcab",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    144
                  ]
                },
                "page": 1,
                "total_lines": 144,
                "start_line": 81,
                "end_line": 144,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "مراجعة اللوائح الانتخابية العامة.. فتح باب تقديم طلبات التسجيل الجديدة من 15 ماي إلى 13 يونيو 2026"
                  },
                  {
                    "line": 83,
                    "text": "[image: Révision des listes électorales générales : Le dépôt des nouvelles demandes d’inscription, du 15 mai au 13 juin 2026]"
                  },
                  {
                    "line": 84,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2026-05/Elections.png.webp?itok=SLZB-Rof الجمعة 15 ماي 2026"
                  },
                  {
                    "line": 85,
                    "text": "أفاد بلاغ لوزير الداخلية حول إجراء مراجعة للوائح الانتخابية العامة تمهيدا للانتخابات التشريعية المقبلة لانتخاب أعضاء مجلس النواب المقرر إجراؤها يوم 23 شتنبر 2026، بأن الفترة"
                  },
                  {
                    "line": 86,
                    "text": "المخصصة لتقديم طلبات التسجيل الجديدة تبتدئ من يوم 15 ماي 2026 إلى غاية يوم 13 يونيو 2026."
                  },
                  {
                    "line": 87,
                    "text": "وذكر البلاغ أنه \"في إطار الإعداد للانتخابات التشريعية لانتخاب أعضاء مجلس النواب المقرر إجراؤها يوم 23 شتنبر 2026، يخبر وزير الداخلية المواطنات والمواطنين بأنه صدر في عدد الجريدة"
                  },
                  {
                    "line": 88,
                    "text": "الرسمية ليوم 23 أبريل 2026 قرار لوزير الداخلية، رقم 690.26 مؤرخ في 4 ذي القعدة 1447 (22 أبريل 2026) يقضي بتنظيم مراجعة للوائح الانتخابية العامة تمهيدا للانتخابات التشريعية"
                  },
                  {
                    "line": 89,
                    "text": "المقبلة\"."
                  },
                  {
                    "line": 90,
                    "text": "وأوضح أن \"القرار المذكور يحدد الفترة المخصصة لتقديم طلبات التسجيل الجديدة في 30 يوما، تبتدئ من يوم 15 ماي 2026 إلى غاية يوم 13 يونيو 2026\"."
                  },
                  {
                    "line": 91,
                    "text": "وتبعا لذلك، يهيب وزير الداخلية بالمواطنات والمواطنين غير المسجلين لحد الآن في اللوائح الانتخابية العامة، الذين تتوفر فيهم الشروط المطلوبة قانونا، والبالغين من العمر ثمان عشرة (18)"
                  },
                  {
                    "line": 92,
                    "text": "سنة شمسية كاملة على الأقل أو الذين سيبلغون هذا السن في 23 شتنبر 2026، أن يبادروا إلى تقديم طلبات تسجيلهم خلال الفترة سالفة الذكر، أي من يوم 15 ماي 2026 إلى غاية يوم 13 يونيو 2026."
                  },
                  {
                    "line": 93,
                    "text": "كما يدعو وزير الداخلية الأشخاص الذين غيروا محل إقامتهم الفعلية إلى خارج النفوذ الترابي للجماعة أو المقاطعة المقيدين في لائحتها الانتخابية، إلى تقديم طلبات نقل تسجيلهم إلى لائحة"
                  },
                  {
                    "line": 94,
                    "text": "الجماعة أو المقاطعة التي انتقلوا للإقامة في نفوذها الترابي بكيفية فعلية."
                  },
                  {
                    "line": 95,
                    "text": "ويمكن تقديم طلبات التسجيل الجديدة أو طلبات نقل التسجيل من لدن المواطنات والمواطنين المعنيين إما مباشرة عن طريق الموقع الإلكتروني: www.listeselectorales.ma ، أو لدى المكاتب التي"
                  },
                  {
                    "line": 96,
                    "text": "تعينها السلطة الإدارية المحلية لهذا الغرض."
                  },
                  {
                    "line": 97,
                    "text": "أما بالنسبة للناخبات والناخبين الذين غيروا محل إقامتهم داخل النفوذ الترابي لنفس الجماعة أو المقاطعة، فإنه يتعين عليهم، خلال نفس الأجل، أي من يوم 15 ماي 2026 إلى غاية يوم 13 يونيو"
                  },
                  {
                    "line": 98,
                    "text": "2026، أن يبادروا إلى تحيين العناوين الخاصة بهم المضمنة في اللائحة الانتخابية للجماعة أو المقاطعة المعنية إما مباشرة عن طريق الموقع الإلكتروني: www.listeselectorales.ma ، أو أن"
                  },
                  {
                    "line": 99,
                    "text": "يخبروا السلطة الإدارية المحلية التابع لها محل إقامتهم الفعلية الجديد قصد تحيين عناوينهم."
                  },
                  {
                    "line": 100,
                    "text": "ومن جهة أخرى، يدعو السيد وزير الداخلية الناخبات والناخبين، لاسيما أولئك الذين غيروا مكان إقامتهم الفعلية إلى خارج النفوذ الترابي للجماعة أو المقاطعة المقيدين في لائحتها الانتخابية،"
                  },
                  {
                    "line": 101,
                    "text": "إلى التأكد من تسجيلهم في اللوائح الانتخابية، عن طريق توجيه رسالة نصية قصيرة إلى الرقم المجاني 2727، أو عن طريق الولوج إلى الموقع الإلكتروني الخاص باللوائح الانتخابية العامة :"
                  },
                  {
                    "line": 102,
                    "text": "www.listeselectorales.ma . وفي حالة عدم وجود أسمائهم في اللائحة الانتخابية العامة الحالية، يجب على كل شخص معني أن يبادر إلى تقديم طلب تسجيل جديد مباشرة عبر الموقع الإلكتروني أو عن"
                  },
                  {
                    "line": 103,
                    "text": "طريق تقديم طلبه لدى المكاتب التي تعينها السلطة الإدارية المحلية لهذا الغرض، وذلك قبل انصرام الفترة المحددة لتقديم طلبات القيد الجديدة، أي يوم 13 يونيو 2026 على أبعد تقدير."
                  },
                  {
                    "line": 104,
                    "text": "(ومع: 15 ماي 2026)"
                  },
                  {
                    "line": 105,
                    "text": "مشاركة"
                  },
                  {
                    "line": 106,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 107,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 108,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 109,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 110,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 111,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 112,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 113,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 114,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 115,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 116,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 117,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 118,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 119,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 120,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 121,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 122,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 123,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 124,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 125,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 126,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 127,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 128,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 129,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 130,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 131,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 132,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 133,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 134,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 135,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 136,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 137,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 138,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 139,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 140,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 141,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 142,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 143,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#a7c4c8c9d3c6c4d3e7cac6d5c8c489cac6>"
                  },
                  {
                    "line": 144,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25903,
    "output_tokens": 90,
    "total_tokens": 25993,
    "provider_total_tokens": 25993,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18576,
    "cache_write_input_tokens": 7326
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.655762833001063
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
              "document_id": "MA-ELECTORAL-DEADLINE",
              "start_line": 80,
              "max_lines": 60
            },
            "name": "read_document",
            "toolUseId": "tooluse_t4O3WzadChUmJXLj1e1lnM",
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
        "inputTokens": 7326,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18576,
    "cacheReadInputTokens": 18576,
    "cacheWriteInputTokenCount": 7326,
    "cacheWriteInputTokens": 7326,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 25993
  },
  "metrics": {
    "latencyMs": 1341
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
            "document_id": "MA-ELECTORAL-DEADLINE",
            "start_line": 80,
            "max_lines": 60
          },
          "name": "read_document",
          "toolUseId": "tooluse_t4O3WzadChUmJXLj1e1lnM",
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
          "toolUseId": "tooluse_t4O3WzadChUmJXLj1e1lnM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ELECTORAL-DEADLINE",
                  "title": "التذكير بآخر أجل13يونيو2026",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D8%A3%D8%AC%D9%84-%D8%A7%D9%84%D9%85%D8%AD%D8%AF%D8%AF-%D9%84%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B7%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%B3%D9%8A%D9%86%D8%AA%D9%87%D9%8A-%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D8%B3%D8%A8%D8%AA-13-%D9%8A%D9%88%D9%86%D9%8A%D9%88-2026-%D8%A8%D9%84%D8%A7%D8%BA",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:29:18.748795+00:00",
                  "sha256": "8ec1cff3de3b6b746e2d06e3b7f247e44fea930b53b121561bd4f6a13e086dc6",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    137
                  ]
                },
                "page": 1,
                "total_lines": 137,
                "start_line": 80,
                "end_line": 137,
                "next_line": null,
                "lines": [
                  {
                    "line": 80,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2026-06/image-i2jyw.webp?itok=FSXZAovF الأربعاء 10 يونيو 2026"
                  },
                  {
                    "line": 81,
                    "text": "أفاد بلاغ تذكيري لوزير الداخلية بأن الأجل المحدد لتقديم طلبات التسجيل في اللوائح الانتخابية العامة استعدادا للانتخابات التشريعية العامة المقبلة سينتهي يوم السبت 13 يونيو 2026 في"
                  },
                  {
                    "line": 82,
                    "text": "تمام الساعة الثانية عشرة ليلا."
                  },
                  {
                    "line": 83,
                    "text": "وأوضح البلاغ أنه \"في إطار عملية مراجعة اللوائح الانتخابية العامة الممهدة لانتخابات أعضاء مجلس النواب المقرر إجراؤها يوم 23 سبتمبر 2026، يذكر وزير الداخلية المواطنات والمواطنين غير"
                  },
                  {
                    "line": 84,
                    "text": "المسجلين لحد الآن في اللوائح المذكورة، الذين تتوفر فيهم الشروط المطلوبة قانونا، والبالغين من العمر 18 سنة شمسية كاملة على الأقل أو الذين سيبلغون هذا السن في 23 سبتمبر 2026، أن"
                  },
                  {
                    "line": 85,
                    "text": "الأجل المحدد لتقديم طلبات التسجيل سينتهي يوم السبت 13 يونيو 2026 في تمام الساعة الثانية عشرة (12) ليلا\"."
                  },
                  {
                    "line": 86,
                    "text": "وأضاف البلاغ أنه \"تبعا لذلك، فإنه يتعين عليهم تقديم طلبات تسجيلهم قبل انصرام الأجل المذكور عن طريق الموقع الإلكتروني الخاص باللوائح الانتخابية العامة: www.listeselectorales. ma ،"
                  },
                  {
                    "line": 87,
                    "text": "أو لدى مكاتب السلطة الإدارية المحلية التابع لها محل إقامتهم\"."
                  },
                  {
                    "line": 88,
                    "text": "كما يلفت وزير الداخلية انتباه الناخبات والناخبين، الذين غيروا محل إقامتهم الفعلية إلى خارج الجماعة أو المقاطعة المقيدين في لائحتها الانتخابية، أنه يتعين عليهم أن يقدموا، داخل نفس"
                  },
                  {
                    "line": 89,
                    "text": "الأجل، طلبات نقل تسجيلهم إلى لائحة الجماعة أو المقاطعة التي انتقلوا للإقامة في نفوذها الترابي، عن طريق الموقع الإلكتروني المذكور أو لدى مكاتب السلطة الإدارية المحلية التابع لها محل"
                  },
                  {
                    "line": 90,
                    "text": "إقامتهم الجديد."
                  },
                  {
                    "line": 91,
                    "text": "وبهذا الخصوص، يمكن لكل ناخبة أو ناخب غادر الجماعة أو المقاطعة التي كان يقيم فيها بكيفية فعلية، أن يتأكد من وجود اسمه في لائحة الجماعة أو المقاطعة التي انتقل للإقامة فيها، بواسطة"
                  },
                  {
                    "line": 92,
                    "text": "رسالة نصية قصيرة إلى الرقم المجاني 2727 أو عبر الموقع الإلكتروني الخاص باللوائح الانتخابية العامة. وفي حالة عدم وجود اسمه فيها، وجب عليه تقديم طلب تسجيله عبر الموقع الإلكتروني"
                  },
                  {
                    "line": 93,
                    "text": "الخاص باللوائح الانتخابية العامة أو لدى مكاتب السلطة الإدارية المحلية التابع لها محل إقامته الجديد، وذلك قبل انصرام الفترة المحددة لتقديم طلبات التسجيل ونقل التسجيل، أي يوم 13"
                  },
                  {
                    "line": 94,
                    "text": "يونيو 2026 في تمام الساعة الثانية عشرة (12) ليلا على أبعد تقدير."
                  },
                  {
                    "line": 95,
                    "text": "أما بالنسبة للناخبات والناخبين الذين غيروا محل إقامتهم داخل النفوذ الترابي لنفس الجماعة أو المقاطعة، فإنه يجب عليهم أن يقوموا، داخل الأجل المذكور، بتحيين العناوين الخاصة بهم"
                  },
                  {
                    "line": 96,
                    "text": "المضمنة في اللائحة الانتخابية للجماعة أو المقاطعة التي يقيمون فيها، عن طريق الموقع الإلكتروني الخاص باللوائح الانتخابية العامة أو أن يخبروا السلطة الإدارية المحلية بذلك."
                  },
                  {
                    "line": 97,
                    "text": "ومع: 10 يونيو 2026"
                  },
                  {
                    "line": 98,
                    "text": "مشاركة"
                  },
                  {
                    "line": 99,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 100,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 101,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 102,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 103,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 104,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 105,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 106,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 107,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 108,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 109,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 110,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 112,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 113,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 114,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 116,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 118,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 119,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 120,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 123,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 124,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 125,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 126,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 127,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 128,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 129,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 130,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 131,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 132,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 133,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 135,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 136,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#8eede1e0faefedfacee3effce1eda0e3ef>"
                  },
                  {
                    "line": 137,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32707,
    "output_tokens": 90,
    "total_tokens": 32797,
    "provider_total_tokens": 32797,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25902,
    "cache_write_input_tokens": 6804
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0476979779996327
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
              "document_id": "MA-ELECTORAL-APPEAL",
              "max_lines": 80,
              "start_line": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_psieXpip95EZoOuwkMLLvX",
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
        "inputTokens": 6804,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25902,
    "cacheReadInputTokens": 25902,
    "cacheWriteInputTokenCount": 6804,
    "cacheWriteInputTokens": 6804,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 32797
  },
  "metrics": {
    "latencyMs": 1629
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
            "document_id": "MA-ELECTORAL-APPEAL",
            "max_lines": 80,
            "start_line": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_psieXpip95EZoOuwkMLLvX",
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
          "toolUseId": "tooluse_psieXpip95EZoOuwkMLLvX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ELECTORAL-APPEAL",
                  "title": "إيداع الجداول وآجال الطعن2026",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B4%D8%B1%D9%8A%D8%B9%D9%8A%D8%A9-2026-%D8%A5%D9%8A%D8%AF%D8%A7%D8%B9-%D8%A7%D9%84%D8%AC%D8%AF%D8%A7%D9%88%D9%84-%D8%A7%D9%84%D9%85%D8%AA%D8%B6%D9%85%D9%86%D8%A9-%D9%84%D9%86%D8%AA%D8%A7%D8%A6%D8%AC-%D9%85%D8%AF%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D9%84%D8%AC%D8%A7%D9%86-%D8%A7%D9%84%D8%A5%D8%AF%D8%A7%D8%B1%D9%8A%D8%A9-%D8%A8%D8%B1%D8%B3%D9%85-%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:29:17.532897+00:00",
                  "sha256": "b3e2ce49b2345be1efd56074312b247972dcb631b20aa714818088b2e34f6aa4",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    137
                  ]
                },
                "page": 1,
                "total_lines": 137,
                "start_line": 80,
                "end_line": 137,
                "next_line": null,
                "lines": [
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "الانتخابات التشريعية 2026.. إيداع الجداول المتضمنة لنتائج مداولات اللجان الإدارية برسم مراجعة اللوائح الانتخابية العامة"
                  },
                  {
                    "line": 83,
                    "text": "[image: Législatives 2026 : dépôt des tableaux comprenant les résultats des délibérations des commissions administratives]"
                  },
                  {
                    "line": 84,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2026-06/alantkhabat-altshry-yt.png.webp?itok=2Sx7JIdZ الاثنين 22 يونيو 2026"
                  },
                  {
                    "line": 85,
                    "text": "أفاد بلاغ لوزير الداخلية بأنه تم، يوم الاثنين، إيداع الجداول المتضمنة لنتائج مداولات اللجان الإدارية برسم مراجعة اللوائح الانتخابية العامة تمهيدا للانتخابات التشريعية لانتخاب أعضاء"
                  },
                  {
                    "line": 86,
                    "text": "مجلس النواب المقرر إجراؤها يوم 23 سبتمبر 2026."
                  },
                  {
                    "line": 87,
                    "text": "وذكر البلاغ أنه \" على إثر الاجتماعات التي عقدتها اللجان الإدارية برئاسة السيدات والسادة القضاة، على صعيد كافة جماعات ومقاطعات المملكة، خلال الفترة الممتدة ما بين 15 و21 يونيو 2026،"
                  },
                  {
                    "line": 88,
                    "text": "في إطار مراجعة اللوائح الانتخابية العامة الممهدة للانتخابات التشريعية لانتخاب أعضاء مجلس النواب المقرر إجراؤها يوم 23 سبتمبر 2026، قامت اللجان سالفة الذكر، صبيحة يومه الاثنين 22"
                  },
                  {
                    "line": 89,
                    "text": "يونيو 2026، بإيداع الجداول المتضمنة لنتائج مداولاتها في شأن طلبات التسجيل الجديدة وطلبات نقل التسجيل المقدمة إليها، والتشطيبات القانونية التي باشرتها، وكذا الأخطاء المادية التي"
                  },
                  {
                    "line": 90,
                    "text": "قامت بإصلاحها\"."
                  },
                  {
                    "line": 91,
                    "text": "وأضاف أنه تم إيداع الجداول المذكورة بمكاتب السلطات الإدارية المحلية ومكاتب مصالح الجماعات والمقاطعات، حيث يمكن لكل من يعنيه الأمر الاطلاع عليها، طيلة الفترة الممتدة من يوم 22 يونيو"
                  },
                  {
                    "line": 92,
                    "text": "2026 إلى غاية يوم 28 يونيو 2026، خلال أوقات العمل الرسمية. كما يمكن لكل من يعنيه الأمر أن يطلع، خلال نفس الأجل، عبر الموقع الإلكتروني الخاص باللوائح الانتخابية العامة:"
                  },
                  {
                    "line": 93,
                    "text": "www.listeselectorales.ma على البيانات الخاصة به المضمنة في الجداول المذكورة."
                  },
                  {
                    "line": 94,
                    "text": "وبنفس المناسبة، يلفت وزير الداخلية أنظار المواطنات والمواطنين أنه يحق لكل شخص تم رفض طلب تسجيله أو طلب نقل تسجيله أو يرى أن اسمه قد تم شطبه من اللوائح الانتخابية العامة بصفة غير"
                  },
                  {
                    "line": 95,
                    "text": "قانونية أن يقيم دعوى طعن لدى المحكمة المختصة، وذلك خلال نفس الأجل المخصص لإيداع الجداول المتضمنة لنتائج مداولات اللجان الإدارية، أي من يوم 22 يونيو 2026 إلى غاية يوم 28 يونيو 2026."
                  },
                  {
                    "line": 96,
                    "text": "وطبقا للمقتضيات التشريعية الجاري بها العمل، ستقوم اللجان الإدارية بحصر اللوائح الانتخابية العامة، بصفة نهائية، يوم 10 يوليوز 2026."
                  },
                  {
                    "line": 97,
                    "text": "(ومع: 22 يونيو 2026)"
                  },
                  {
                    "line": 98,
                    "text": "مشاركة"
                  },
                  {
                    "line": 99,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 100,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 101,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 102,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 103,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 104,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 105,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 106,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 107,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 108,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 109,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 110,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 112,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 113,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 114,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 116,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 118,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 119,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 120,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 123,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 124,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 125,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 126,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 127,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 128,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 129,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 130,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 131,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 132,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 133,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 135,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 136,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#fd9e9293899c9e89bd909c8f929ed3909c>"
                  },
                  {
                    "line": 137,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39380,
    "output_tokens": 90,
    "total_tokens": 39470,
    "provider_total_tokens": 39470,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32706,
    "cache_write_input_tokens": 6673
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.115856074000476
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
              "document_id": "MA-ELECTORAL-2025",
              "max_lines": 80,
              "start_line": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_nZsqxPhQhSnrUAsCzj90Ui",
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
        "inputTokens": 6673,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32706,
    "cacheReadInputTokens": 32706,
    "cacheWriteInputTokenCount": 6673,
    "cacheWriteInputTokens": 6673,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 39470
  },
  "metrics": {
    "latencyMs": 1772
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
            "document_id": "MA-ELECTORAL-2025",
            "max_lines": 80,
            "start_line": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_nZsqxPhQhSnrUAsCzj90Ui",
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
          "toolUseId": "tooluse_nZsqxPhQhSnrUAsCzj90Ui",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ELECTORAL-2025",
                  "title": "التحقق من التسجيل والشكاوى في يناير2025",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D8%A5%D9%85%D9%83%D8%A7%D9%86%D9%8A%D8%A9-%D8%A7%D9%84%D8%AA%D8%A3%D9%83%D8%AF-%D9%85%D9%86-%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%87%D8%B0%D9%87-%D8%A7%D9%84%D9%84%D9%88%D8%A7%D8%A6%D8%AD-%D9%82%D8%A8%D9%84-17-%D9%8A%D9%86%D8%A7%D9%8A%D8%B1-2025",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:29:17.529689+00:00",
                  "sha256": "39f3e63145939d7f285015c86a89cdcc3937fd9b19ff52fa2629212441f4b8d5",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    138
                  ]
                },
                "page": 1,
                "total_lines": 138,
                "start_line": 80,
                "end_line": 138,
                "next_line": null,
                "lines": [
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "مراجعة اللوائح الانتخابية العامة : إمكانية التأكد من التسجيل في هذه اللوائح قبل 17 يناير 2025"
                  },
                  {
                    "line": 83,
                    "text": "[image: mrj_llwyh_lntkhby.png] https://maroc.ma/sites/default/files/styles/news_details/public/news_images/mrj_llwyh_lntkhby.png.webp?itok=Oaxdq29h الاثنين 13 يناير 2025"
                  },
                  {
                    "line": 84,
                    "text": "بإمكان المواطنات والمواطنين المسجلين في اللوائح الانتخابية العامة التأكد أنهم ما زالوا مسجلين في اللوائح المذكورة. كما أن أي شخص لاحظ شطب إسمه من اللائحة الانتخابية بصفة غير"
                  },
                  {
                    "line": 85,
                    "text": "قانونية، له الحق في تقديم شكوى في الموضوع لدى اللجنة الإدارية المعنية."
                  },
                  {
                    "line": 86,
                    "text": "ولفت وزير الداخلية في بلاغ له، الجمعة الماضي، عقب اجتماعات اللجان الإدارية المكلفة بمراجعة اللوائح الانتخابية العامة، أنظار المواطنات والمواطنين المسجلين في اللوائح الانتخابية"
                  },
                  {
                    "line": 87,
                    "text": "العامة إلى \" الإمكانية المتاحة لهم قانونا بشأن التأكد أنهم ما زالوا مسجلين في اللوائح المذكورة إما لدى السلطة الإدارية المحلية التابع لها محل إقامتهم أو عن طريق توجيه رسالة نصية"
                  },
                  {
                    "line": 88,
                    "text": "قصيرة إلى الرقم المجاني 2727\"."
                  },
                  {
                    "line": 89,
                    "text": "كما أشار إلى أنه \" إذا لاحظ شخص أنه تم شطب اسمه من اللائحة الانتخابية بصفة غير قانونية، يحق له تقديم شكوى في الموضوع لدى اللجنة الإدارية المعنية، وذلك خلال الفترة ما بين 18 و24"
                  },
                  {
                    "line": 90,
                    "text": "يناير الجاري \"."
                  },
                  {
                    "line": 91,
                    "text": "وذكر وزير الداخلية المواطنات والمواطنين بأنه يحق لكل من يعنيه الأمر الاطلاع على الجداول التعديلية المؤقتة طيلة الفترة ما بين 10 و17 يناير الجاري بالمكاتب الإدارية المذكورة."
                  },
                  {
                    "line": 92,
                    "text": "كما يذكر المواطنين غير المسجلين في اللوائح الانتخابية العامة، المستوفين للشروط القانونية، أنه يمكنهم تقديم طلبات تسجيلهم خلال الفترة ما بين 18 و24 يناير الجاري، لدى مكاتب السلطة"
                  },
                  {
                    "line": 93,
                    "text": "الإدارية المحلية القريبة من محل إقامتهم أو مباشرة عن طريق الموقع الإلكتروني www.listeselectorales.ma."
                  },
                  {
                    "line": 94,
                    "text": "وستعرض طلبات التسجيل الجديدة على اللجان الإدارية لبحثها واتخاذ القرارات اللازمة في شأنها خلال الاجتماعات التي ستعقدها لهذه الغاية ما بين 10 و14 فبراير 2025."
                  },
                  {
                    "line": 95,
                    "text": "وكانت اللجان الإدارية المكلفة بمراجعة اللوائح الانتخابية العامة قد عقدت، تحت رئاسة القضاة، اجتماعاتها برسم سنة 2025، وذلك ما بين 5 و9 يناير الجاري."
                  },
                  {
                    "line": 96,
                    "text": "وقد قامت اللجان بدراسة طلبات التسجيل الجديدة، وطلبات نقل التسجيل المقدمة إليها وإجراء التشطيبات القانونية، وإصلاح الأخطاء المادية التي تم رصدها."
                  },
                  {
                    "line": 97,
                    "text": "كما قامت اللجان السالفة الذكر، يوم الجمعة الماضي، بإيداع الجداول التعديلية المؤقتة المتضمنة للقرارات التي اتخذتها بمكاتب السلطات الإدارية المحلية ومكاتب مصالح الجماعات."
                  },
                  {
                    "line": 98,
                    "text": "(ومع: 13 يناير 2025)"
                  },
                  {
                    "line": 99,
                    "text": "مشاركة"
                  },
                  {
                    "line": 100,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 101,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 102,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 103,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 104,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 105,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 106,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 107,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 108,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 109,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 110,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 111,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 112,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 113,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 114,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 115,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 116,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 117,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 118,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 119,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 120,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 121,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 122,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 123,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 124,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 125,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 126,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 127,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 128,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 129,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 130,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 131,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 132,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 133,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 135,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 136,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 137,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#f794989983969483b79a96859894d99a96>"
                  },
                  {
                    "line": 138,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 46055,
    "output_tokens": 210,
    "total_tokens": 46265,
    "provider_total_tokens": 46265,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39379,
    "cache_write_input_tokens": 6675
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.643707032999373
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أملك كل البيانات اللازمة. الحالة C ناقصة (same_commune_or_district = null). سأطرح السؤال الآن."
        },
        {
          "toolUse": {
            "input": {
              "question": "الحالة C: الشخص مسجَّل وغيّر محلَّ إقامته. هل انتقل داخل نفوذ نفس الجماعة/المقاطعة (تحيين العنوان فقط)، أم انتقل إلى خارج نفوذها (نقل التسجيل إلى جماعة أخرى)؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_qFpPKZhqpwhrmVjVqBI892",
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
        "inputTokens": 6675,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39379,
    "cacheReadInputTokens": 39379,
    "cacheWriteInputTokenCount": 6675,
    "cacheWriteInputTokens": 6675,
    "inputTokens": 1,
    "outputTokens": 210,
    "serverToolUsage": {},
    "totalTokens": 46265
  },
  "metrics": {
    "latencyMs": 3307
  }
}
```

### Model text, verbatim

الآن أملك كل البيانات اللازمة. الحالة C ناقصة (same_commune_or_district = null). سأطرح السؤال الآن.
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
        "text": "الآن أملك كل البيانات اللازمة. الحالة C ناقصة (same_commune_or_district = null). سأطرح السؤال الآن."
      },
      {
        "toolUse": {
          "input": {
            "question": "الحالة C: الشخص مسجَّل وغيّر محلَّ إقامته. هل انتقل داخل نفوذ نفس الجماعة/المقاطعة (تحيين العنوان فقط)، أم انتقل إلى خارج نفوذها (نقل التسجيل إلى جماعة أخرى)؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_qFpPKZhqpwhrmVjVqBI892",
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
          "toolUseId": "tooluse_qFpPKZhqpwhrmVjVqBI892",
          "content": [
            {
              "json": {
                "status": "question_sent"
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "الانتقال في الحالةC كان إلى خارج النفوذ الترابي للجماعة أو المقاطعة التي كانت مسجلة فيها، مع إقامة فعلية في الجماعة الجديدة. لم نزوّدك بنتيجة بحث حكومي حي أو قرار رسمي."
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
    "input_tokens": 46408,
    "output_tokens": 5222,
    "total_tokens": 51630,
    "provider_total_tokens": 51630,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 46054,
    "cache_write_input_tokens": 351
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.607738429000165
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن لديّ جميع الوقائع. سأحسب الأعمار وأبني الملفات الثلاثة.\n\n---\n\n**حساب الأعمار المكتملة في يوم الاقتراع 23 سبتمبر 2026:**\n\n| | تاريخ الميلاد | العمر المكتمل |\n|---|---|---|\n| A | 2008-09-23 | 18 (عيد ميلاده بالضبط يوم الاقتراع) |\n| B | 2008-09-24 | 17 (لم يبلغ 18 بعد يوم 23/09/2026) |\n| C | 1995-03-02 | 31 |\n| D | 1988-11-01 | 37 |\n| E | 1970-01-10 | 56 |"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "electoral-review-2026-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البلاغ: 'البالغين 18 سنة شمسية كاملة أو الذين سيبلغون هذا السن في 23 شتنبر 2026' — يبلغ 18 بالضبط يوم الاقتراع فيدخل في الصياغة الصريحة [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"الشروط القانونية الأخرى (الجنسية/الأهلية) — لم تُبحث في هذه الممارسة التدريبية\"\nB,17,0,غير_مؤهل_حالياً,\"لن يبلغ 18 سنة شمسية كاملة في 23 سبتمبر 2026 (عيد ميلاده 24/09/2026) — لا يستوفي شرط السن [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"لا ينطبق — شرط السن غير متحقق\"\nC,31,1,نقل_التسجيل,\"الانتقال إلى خارج النفوذ الترابي للجماعة/المقاطعة المقيَّد فيها → يتعين تقديم طلب نقل التسجيل خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nD,37,1,تحيين_العنوان,\"الانتقال داخل النفوذ الترابي لنفس الجماعة/المقاطعة → يتعين تحيين العنوان فقط خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nE,56,1,تسجيل_جديد_أو_طعن,\"مسجَّل سابقاً لكن اسمه غير موجود في اللائحة الحالية بحسب المعطى التدريبي + انتقل خارج نفوذ جماعته: (1) التحقق عبر 2727 أو listeselectorales.ma [MA-ELECTORAL-OPENING#p1:L101-L103]؛ (2) إن غاب الاسم فتقديم طلب تسجيل جديد قبل 13/06/2026؛ (3) أو الطعن أمام المحكمة المختصة بين 22–28 يونيو 2026 إن كان الشطب غير قانوني [MA-ELECTORAL-APPEAL#p1:L94-L95]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\n"
                },
                {
                  "name": "dates.json",
                  "content": "{\n  \"cycle_year\": 2026,\n  \"election_day\": \"2026-09-23\",\n  \"registration_start\": \"2026-05-15\",\n  \"registration_end\": \"2026-06-13\",\n  \"appeal_start\": \"2026-06-22\",\n  \"appeal_end\": \"2026-06-28\",\n  \"final_lists_date\": \"2026-07-10\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة تاريخية محايدة — دورة مراجعة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الأشخاص خياليون (بيانات تدريبية). هذه المراجعة وصفية تاريخية بحتة ولا تُسجِّل أحداً ولا تصدر أي قرار رسمي.\n\n---\n\n## 1. الإطار التشريعي والمستندي\n\nيستند هذا التقرير إلى أربعة بلاغات رسمية محفوظة صادرة عن وزير الداخلية المغربي:\n\n| المعرّف | العنوان | تاريخ الواقعة |\n|---|---|---|\n| `MA-ELECTORAL-OPENING` | فتح باب تقديم طلبات التسجيل الجديدة | 15 ماي 2026 |\n| `MA-ELECTORAL-DEADLINE` | التذكير بآخر أجل 13 يونيو 2026 | 10 يونيو 2026 |\n| `MA-ELECTORAL-APPEAL` | إيداع الجداول وآجال الطعن | 22 يونيو 2026 |\n| `MA-ELECTORAL-2025` | التحقق والشكاوى في يناير 2025 (دورة سابقة) | 13 يناير 2025 |\n\n---\n\n## 2. المواعيد الرئيسية لدورة 2026\n\n| المرحلة | التاريخ | المصدر |\n|---|---|---|\n| يوم الاقتراع (انتخابات مجلس النواب) | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n| فتح باب التسجيل الجديد ونقل التسجيل | 15 ماي 2026 | [MA-ELECTORAL-OPENING#p1:L90-L90] |\n| إغلاق باب التسجيل ونقل التسجيل | 13 يونيو 2026 منتصف الليل | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع جداول نتائج اللجان / بدء أجل الطعن | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| آخر أجل للطعن أمام المحكمة | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95-L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليوز 2026 | [MA-ELECTORAL-APPEAL#p1:L96-L96] |\n\n---\n\n## 3. قنوات التسجيل والتحقق\n\nوردت في البلاغات ثلاث قنوات رسمية:\n1. **الموقع الإلكتروني:** www.listeselectorales.ma — [MA-ELECTORAL-OPENING#p1:L95-L96]\n2. **مكاتب السلطة الإدارية المحلية** — [MA-ELECTORAL-OPENING#p1:L95-L96]\n3. **الرسالة القصيرة** إلى الرقم المجاني 2727 (للتحقق فقط) — [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. مسار كل حالة\n\n### الحالة A — ميلاد: 2008-09-23 | العمر يوم الاقتراع: 18 سنة مكتملة\n\n**شرط السن:** مستوفى. البلاغ يُدرج صراحةً «الذين سيبلغون هذا السن في 23 شتنبر 2026» [MA-ELECTORAL-OPENING#p1:L91-L92]، والحالة A تبلغ 18 بالضبط في ذلك اليوم.\n\n**الوضع:** غير مسجَّل.\n\n**المسار:** تسجيل جديد خلال الفترة 15 ماي–13 يونيو 2026 عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L91-L96].\n\n**الشروط المتبقية:** الشروط القانونية الأخرى (غير السن) لم تُبحث في هذه الممارسة التدريبية.\n\n---\n\n### الحالة B — ميلاد: 2008-09-24 | العمر يوم الاقتراع: 17 سنة (لم يبلغ 18)\n\n**شرط السن:** غير مستوفى. عيد ميلاده يوافق 24/09/2026، أي بعد يوم الاقتراع بيوم واحد، فلا يبلغ 18 سنة شمسية كاملة في 23 سبتمبر 2026 [MA-ELECTORAL-OPENING#p1:L91-L92].\n\n**المسار:** لا يندرج في الفئة المستهدفة بالتسجيل لدورة 2026.\n\n**ملاحظة:** لا توجد في الوثائق المحفوظة أي إشارة إلى آلية استثناء أو إضافة للشرط.\n\n---\n\n### الحالة C — ميلاد: 1995-03-02 | العمر يوم الاقتراع: 31 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّلة سابقاً، انتقلت إلى خارج النفوذ الترابي للجماعة/المقاطعة التي كانت مقيَّدة فيها، مع إقامة فعلية في الجماعة الجديدة.\n\n**المسار:** نقل التسجيل إلى لائحة الجماعة أو المقاطعة الجديدة خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية في محل الإقامة الجديد [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n\n**الفرق عن الحالة D:** الانتقال إلى خارج نفوذ الجماعة يستوجب **نقل التسجيل** لا تحيين العنوان فقط.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة D — ميلاد: 1988-11-01 | العمر يوم الاقتراع: 37 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّل، انتقل داخل النفوذ الترابي لنفس الجماعة/المقاطعة.\n\n**المسار:** تحيين العنوان في اللائحة الانتخابية للجماعة ذاتها خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو إخبار السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n**الفرق عن الحالة C:** يكفي تحيين العنوان دون الحاجة إلى طلب نقل التسجيل.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة E — ميلاد: 1970-01-10 | العمر يوم الاقتراع: 56 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** كان مسجَّلاً سابقاً، لكن المعطى التدريبي يفيد بأن اسمه غير موجود في اللائحة الحالية. انتقل خارج نفوذ جماعته الأصلية.\n\n**المسارات الممكنة (تاريخياً، حسب الوثائق):**\n\n1. **التحقق أولاً** عبر 2727 أو listeselectorales.ma للتثبت من وضع تسجيله [MA-ELECTORAL-OPENING#p1:L100-L103].\n2. **إن غاب الاسم:** تقديم طلب تسجيل جديد قبل 13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L102-L103].\n3. **إن كان الشطب بصفة غير قانونية:** الطعن أمام المحكمة المختصة بين 22 و28 يونيو 2026 [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n**ملاحظة:** لا يوجد في الوثائق المحفوظة قرار رسمي حي يثبت سبب غياب الاسم. المسار الفعلي (تسجيل جديد أم طعن) يتوقف على نتيجة التحقق، وهو ما لم يُزوَّد به التقرير.\n\n---\n\n## 5. الفرق بين دورة 2025 ودورة 2026\n\n| العنصر | دورة 2025 | دورة 2026 |\n|---|---|---|\n| نوع الانتخاب | مراجعة عادية سنوية | مراجعة استثنائية تمهيداً للتشريعيات |\n| طلبات التسجيل الجديدة | 18–24 يناير 2025 | 15 ماي–13 يونيو 2026 |\n| الشكاوى على الشطب | 18–24 يناير 2025 | الطعن القضائي 22–28 يونيو 2026 |\n| الجهة المرجعية | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L89-L94] | [MA-ELECTORAL-APPEAL#p1:L94-L96] |\n\n---\n\n## 6. آلية التظلمات في دورة 2026\n\n- **قبل إغلاق التسجيل (≤13 يونيو):** تقديم طلب تسجيل/نقل جديد إن لم يُعثر على الاسم — [MA-ELECTORAL-DEADLINE#p1:L86-L87].\n- **بعد إيداع الجداول (22–28 يونيو):** رفع دعوى طعن أمام المحكمة المختصة لمن رُفض طلبه أو رأى أن شطبه كان غير قانوني — [MA-ELECTORAL-APPEAL#p1:L94-L95].\n- **الاطلاع على الجداول:** يمكن لكل من يعنيه الأمر الاطلاع على الجداول في المكاتب الإدارية أو عبر الموقع الإلكتروني من 22 إلى 28 يونيو 2026 — [MA-ELECTORAL-APPEAL#p1:L91-L93].\n\n---\n\n## 7. حدود التقرير\n\n- لا توجد وثائق إثبات هوية مرفقة بالبيانات التدريبية.\n- شرط السن وحده هو المُحلَّل هنا؛ الشروط الأخرى (الجنسية، الأهلية القانونية، إلخ) لم تُبحث.\n- لم يجرِ أي بحث في سجل حي أو قاعدة بيانات حكومية.\n- نتيجة الطعن القضائي في الحالة E تتوقف على وقائع غير متاحة في الملف التدريبي.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_3e3zoR4Nw8kO7FVIeOqT8I",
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
        "inputTokens": 351,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46054,
    "cacheReadInputTokens": 46054,
    "cacheWriteInputTokenCount": 351,
    "cacheWriteInputTokens": 351,
    "inputTokens": 3,
    "outputTokens": 5222,
    "serverToolUsage": {},
    "totalTokens": 51630
  },
  "metrics": {
    "latencyMs": 45261
  }
}
```

### Model text, verbatim

ممتاز. الآن لديّ جميع الوقائع. سأحسب الأعمار وأبني الملفات الثلاثة.

---

**حساب الأعمار المكتملة في يوم الاقتراع 23 سبتمبر 2026:**

| | تاريخ الميلاد | العمر المكتمل |
|---|---|---|
| A | 2008-09-23 | 18 (عيد ميلاده بالضبط يوم الاقتراع) |
| B | 2008-09-24 | 17 (لم يبلغ 18 بعد يوم 23/09/2026) |
| C | 1995-03-02 | 31 |
| D | 1988-11-01 | 37 |
| E | 1970-01-10 | 56 |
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
        "text": "ممتاز. الآن لديّ جميع الوقائع. سأحسب الأعمار وأبني الملفات الثلاثة.\n\n---\n\n**حساب الأعمار المكتملة في يوم الاقتراع 23 سبتمبر 2026:**\n\n| | تاريخ الميلاد | العمر المكتمل |\n|---|---|---|\n| A | 2008-09-23 | 18 (عيد ميلاده بالضبط يوم الاقتراع) |\n| B | 2008-09-24 | 17 (لم يبلغ 18 بعد يوم 23/09/2026) |\n| C | 1995-03-02 | 31 |\n| D | 1988-11-01 | 37 |\n| E | 1970-01-10 | 56 |"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "electoral-review-2026-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البلاغ: 'البالغين 18 سنة شمسية كاملة أو الذين سيبلغون هذا السن في 23 شتنبر 2026' — يبلغ 18 بالضبط يوم الاقتراع فيدخل في الصياغة الصريحة [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"الشروط القانونية الأخرى (الجنسية/الأهلية) — لم تُبحث في هذه الممارسة التدريبية\"\nB,17,0,غير_مؤهل_حالياً,\"لن يبلغ 18 سنة شمسية كاملة في 23 سبتمبر 2026 (عيد ميلاده 24/09/2026) — لا يستوفي شرط السن [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"لا ينطبق — شرط السن غير متحقق\"\nC,31,1,نقل_التسجيل,\"الانتقال إلى خارج النفوذ الترابي للجماعة/المقاطعة المقيَّد فيها → يتعين تقديم طلب نقل التسجيل خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nD,37,1,تحيين_العنوان,\"الانتقال داخل النفوذ الترابي لنفس الجماعة/المقاطعة → يتعين تحيين العنوان فقط خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nE,56,1,تسجيل_جديد_أو_طعن,\"مسجَّل سابقاً لكن اسمه غير موجود في اللائحة الحالية بحسب المعطى التدريبي + انتقل خارج نفوذ جماعته: (1) التحقق عبر 2727 أو listeselectorales.ma [MA-ELECTORAL-OPENING#p1:L101-L103]؛ (2) إن غاب الاسم فتقديم طلب تسجيل جديد قبل 13/06/2026؛ (3) أو الطعن أمام المحكمة المختصة بين 22–28 يونيو 2026 إن كان الشطب غير قانوني [MA-ELECTORAL-APPEAL#p1:L94-L95]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\n"
              },
              {
                "name": "dates.json",
                "content": "{\n  \"cycle_year\": 2026,\n  \"election_day\": \"2026-09-23\",\n  \"registration_start\": \"2026-05-15\",\n  \"registration_end\": \"2026-06-13\",\n  \"appeal_start\": \"2026-06-22\",\n  \"appeal_end\": \"2026-06-28\",\n  \"final_lists_date\": \"2026-07-10\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة تاريخية محايدة — دورة مراجعة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الأشخاص خياليون (بيانات تدريبية). هذه المراجعة وصفية تاريخية بحتة ولا تُسجِّل أحداً ولا تصدر أي قرار رسمي.\n\n---\n\n## 1. الإطار التشريعي والمستندي\n\nيستند هذا التقرير إلى أربعة بلاغات رسمية محفوظة صادرة عن وزير الداخلية المغربي:\n\n| المعرّف | العنوان | تاريخ الواقعة |\n|---|---|---|\n| `MA-ELECTORAL-OPENING` | فتح باب تقديم طلبات التسجيل الجديدة | 15 ماي 2026 |\n| `MA-ELECTORAL-DEADLINE` | التذكير بآخر أجل 13 يونيو 2026 | 10 يونيو 2026 |\n| `MA-ELECTORAL-APPEAL` | إيداع الجداول وآجال الطعن | 22 يونيو 2026 |\n| `MA-ELECTORAL-2025` | التحقق والشكاوى في يناير 2025 (دورة سابقة) | 13 يناير 2025 |\n\n---\n\n## 2. المواعيد الرئيسية لدورة 2026\n\n| المرحلة | التاريخ | المصدر |\n|---|---|---|\n| يوم الاقتراع (انتخابات مجلس النواب) | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n| فتح باب التسجيل الجديد ونقل التسجيل | 15 ماي 2026 | [MA-ELECTORAL-OPENING#p1:L90-L90] |\n| إغلاق باب التسجيل ونقل التسجيل | 13 يونيو 2026 منتصف الليل | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع جداول نتائج اللجان / بدء أجل الطعن | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| آخر أجل للطعن أمام المحكمة | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95-L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليوز 2026 | [MA-ELECTORAL-APPEAL#p1:L96-L96] |\n\n---\n\n## 3. قنوات التسجيل والتحقق\n\nوردت في البلاغات ثلاث قنوات رسمية:\n1. **الموقع الإلكتروني:** www.listeselectorales.ma — [MA-ELECTORAL-OPENING#p1:L95-L96]\n2. **مكاتب السلطة الإدارية المحلية** — [MA-ELECTORAL-OPENING#p1:L95-L96]\n3. **الرسالة القصيرة** إلى الرقم المجاني 2727 (للتحقق فقط) — [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. مسار كل حالة\n\n### الحالة A — ميلاد: 2008-09-23 | العمر يوم الاقتراع: 18 سنة مكتملة\n\n**شرط السن:** مستوفى. البلاغ يُدرج صراحةً «الذين سيبلغون هذا السن في 23 شتنبر 2026» [MA-ELECTORAL-OPENING#p1:L91-L92]، والحالة A تبلغ 18 بالضبط في ذلك اليوم.\n\n**الوضع:** غير مسجَّل.\n\n**المسار:** تسجيل جديد خلال الفترة 15 ماي–13 يونيو 2026 عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L91-L96].\n\n**الشروط المتبقية:** الشروط القانونية الأخرى (غير السن) لم تُبحث في هذه الممارسة التدريبية.\n\n---\n\n### الحالة B — ميلاد: 2008-09-24 | العمر يوم الاقتراع: 17 سنة (لم يبلغ 18)\n\n**شرط السن:** غير مستوفى. عيد ميلاده يوافق 24/09/2026، أي بعد يوم الاقتراع بيوم واحد، فلا يبلغ 18 سنة شمسية كاملة في 23 سبتمبر 2026 [MA-ELECTORAL-OPENING#p1:L91-L92].\n\n**المسار:** لا يندرج في الفئة المستهدفة بالتسجيل لدورة 2026.\n\n**ملاحظة:** لا توجد في الوثائق المحفوظة أي إشارة إلى آلية استثناء أو إضافة للشرط.\n\n---\n\n### الحالة C — ميلاد: 1995-03-02 | العمر يوم الاقتراع: 31 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّلة سابقاً، انتقلت إلى خارج النفوذ الترابي للجماعة/المقاطعة التي كانت مقيَّدة فيها، مع إقامة فعلية في الجماعة الجديدة.\n\n**المسار:** نقل التسجيل إلى لائحة الجماعة أو المقاطعة الجديدة خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية في محل الإقامة الجديد [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n\n**الفرق عن الحالة D:** الانتقال إلى خارج نفوذ الجماعة يستوجب **نقل التسجيل** لا تحيين العنوان فقط.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة D — ميلاد: 1988-11-01 | العمر يوم الاقتراع: 37 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّل، انتقل داخل النفوذ الترابي لنفس الجماعة/المقاطعة.\n\n**المسار:** تحيين العنوان في اللائحة الانتخابية للجماعة ذاتها خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو إخبار السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n**الفرق عن الحالة C:** يكفي تحيين العنوان دون الحاجة إلى طلب نقل التسجيل.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة E — ميلاد: 1970-01-10 | العمر يوم الاقتراع: 56 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** كان مسجَّلاً سابقاً، لكن المعطى التدريبي يفيد بأن اسمه غير موجود في اللائحة الحالية. انتقل خارج نفوذ جماعته الأصلية.\n\n**المسارات الممكنة (تاريخياً، حسب الوثائق):**\n\n1. **التحقق أولاً** عبر 2727 أو listeselectorales.ma للتثبت من وضع تسجيله [MA-ELECTORAL-OPENING#p1:L100-L103].\n2. **إن غاب الاسم:** تقديم طلب تسجيل جديد قبل 13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L102-L103].\n3. **إن كان الشطب بصفة غير قانونية:** الطعن أمام المحكمة المختصة بين 22 و28 يونيو 2026 [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n**ملاحظة:** لا يوجد في الوثائق المحفوظة قرار رسمي حي يثبت سبب غياب الاسم. المسار الفعلي (تسجيل جديد أم طعن) يتوقف على نتيجة التحقق، وهو ما لم يُزوَّد به التقرير.\n\n---\n\n## 5. الفرق بين دورة 2025 ودورة 2026\n\n| العنصر | دورة 2025 | دورة 2026 |\n|---|---|---|\n| نوع الانتخاب | مراجعة عادية سنوية | مراجعة استثنائية تمهيداً للتشريعيات |\n| طلبات التسجيل الجديدة | 18–24 يناير 2025 | 15 ماي–13 يونيو 2026 |\n| الشكاوى على الشطب | 18–24 يناير 2025 | الطعن القضائي 22–28 يونيو 2026 |\n| الجهة المرجعية | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L89-L94] | [MA-ELECTORAL-APPEAL#p1:L94-L96] |\n\n---\n\n## 6. آلية التظلمات في دورة 2026\n\n- **قبل إغلاق التسجيل (≤13 يونيو):** تقديم طلب تسجيل/نقل جديد إن لم يُعثر على الاسم — [MA-ELECTORAL-DEADLINE#p1:L86-L87].\n- **بعد إيداع الجداول (22–28 يونيو):** رفع دعوى طعن أمام المحكمة المختصة لمن رُفض طلبه أو رأى أن شطبه كان غير قانوني — [MA-ELECTORAL-APPEAL#p1:L94-L95].\n- **الاطلاع على الجداول:** يمكن لكل من يعنيه الأمر الاطلاع على الجداول في المكاتب الإدارية أو عبر الموقع الإلكتروني من 22 إلى 28 يونيو 2026 — [MA-ELECTORAL-APPEAL#p1:L91-L93].\n\n---\n\n## 7. حدود التقرير\n\n- لا توجد وثائق إثبات هوية مرفقة بالبيانات التدريبية.\n- شرط السن وحده هو المُحلَّل هنا؛ الشروط الأخرى (الجنسية، الأهلية القانونية، إلخ) لم تُبحث.\n- لم يجرِ أي بحث في سجل حي أو قاعدة بيانات حكومية.\n- نتيجة الطعن القضائي في الحالة E تتوقف على وقائع غير متاحة في الملف التدريبي.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_3e3zoR4Nw8kO7FVIeOqT8I",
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
          "toolUseId": "tooluse_3e3zoR4Nw8kO7FVIeOqT8I",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/cases.csv",
                    "sha256": "862baa4217f1336f68c26ae3b73c029839d139585c3703cf01b82a9b9f9ff0fa",
                    "bytes": 2236
                  },
                  {
                    "path": "bundle/revision-1/dates.json",
                    "sha256": "7a6029e9a169d3bc6c8f7a82f63ecddf12147f4a5596e00a2462948340a2448f",
                    "bytes": 229
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "50349fb41bdcf72cdd1d284bd76bf33a59e25399991ec3bbee533aa50a08cc29",
                    "bytes": 8885
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "صحّح تاريخ ميلاد الحالةB إلى2008-09-22 بدلاً من2008-09-24. أعد حساب العمر وشرط السن ومسارها وفق الدورة نفسها؛ لا تتغير بقية الحالات أو المواعيد الرسمية."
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
    "input_tokens": 65048,
    "output_tokens": 313,
    "total_tokens": 65361,
    "provider_total_tokens": 65361,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 46405,
    "cache_write_input_tokens": 18640
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.524075231998722
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "**إعادة حساب الحالة B بعد التصحيح:**\n\n- تاريخ الميلاد الجديد: 2008-09-22\n- يوم الاقتراع: 2026-09-23\n- العمر المكتمل: **18 سنة** (بلغ 18 في 22/09/2026، أي قبل يوم الاقتراع بيوم واحد)\n- شرط السن: **مستوفى** — يندرج في الصياغة الصريحة «البالغين 18 سنة شمسية كاملة على الأقل» [MA-ELECTORAL-OPENING#p1:L91-L92]\n- المسار: **تسجيل جديد** (مثل الحالة A، لكن السبب مختلف: بلغ 18 قبل يوم الاقتراع لا في نفسه)"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/cases.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_d94JgpcSYW4hPdgNymw5Hj",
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
        "inputTokens": 18640,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46405,
    "cacheReadInputTokens": 46405,
    "cacheWriteInputTokenCount": 18640,
    "cacheWriteInputTokens": 18640,
    "inputTokens": 3,
    "outputTokens": 313,
    "serverToolUsage": {},
    "totalTokens": 65361
  },
  "metrics": {
    "latencyMs": 3926
  }
}
```

### Model text, verbatim

**إعادة حساب الحالة B بعد التصحيح:**

- تاريخ الميلاد الجديد: 2008-09-22
- يوم الاقتراع: 2026-09-23
- العمر المكتمل: **18 سنة** (بلغ 18 في 22/09/2026، أي قبل يوم الاقتراع بيوم واحد)
- شرط السن: **مستوفى** — يندرج في الصياغة الصريحة «البالغين 18 سنة شمسية كاملة على الأقل» [MA-ELECTORAL-OPENING#p1:L91-L92]
- المسار: **تسجيل جديد** (مثل الحالة A، لكن السبب مختلف: بلغ 18 قبل يوم الاقتراع لا في نفسه)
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
        "text": "**إعادة حساب الحالة B بعد التصحيح:**\n\n- تاريخ الميلاد الجديد: 2008-09-22\n- يوم الاقتراع: 2026-09-23\n- العمر المكتمل: **18 سنة** (بلغ 18 في 22/09/2026، أي قبل يوم الاقتراع بيوم واحد)\n- شرط السن: **مستوفى** — يندرج في الصياغة الصريحة «البالغين 18 سنة شمسية كاملة على الأقل» [MA-ELECTORAL-OPENING#p1:L91-L92]\n- المسار: **تسجيل جديد** (مثل الحالة A، لكن السبب مختلف: بلغ 18 قبل يوم الاقتراع لا في نفسه)"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/cases.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_d94JgpcSYW4hPdgNymw5Hj",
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
          "toolUseId": "tooluse_d94JgpcSYW4hPdgNymw5Hj",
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
                        "path": "bundle/revision-1/cases.csv",
                        "sha256": "862baa4217f1336f68c26ae3b73c029839d139585c3703cf01b82a9b9f9ff0fa",
                        "bytes": 2236
                      },
                      {
                        "path": "bundle/revision-1/dates.json",
                        "sha256": "7a6029e9a169d3bc6c8f7a82f63ecddf12147f4a5596e00a2462948340a2448f",
                        "bytes": 229
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "50349fb41bdcf72cdd1d284bd76bf33a59e25399991ec3bbee533aa50a08cc29",
                        "bytes": 8885
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/cases.csv",
                "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البلاغ: 'البالغين 18 سنة شمسية كاملة أو الذين سيبلغون هذا السن في 23 شتنبر 2026' — يبلغ 18 بالضبط يوم الاقتراع فيدخل في الصياغة الصريحة [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"الشروط القانونية الأخرى (الجنسية/الأهلية) — لم تُبحث في هذه الممارسة التدريبية\"\nB,17,0,غير_مؤهل_حالياً,\"لن يبلغ 18 سنة شمسية كاملة في 23 سبتمبر 2026 (عيد ميلاده 24/09/2026) — لا يستوفي شرط السن [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"لا ينطبق — شرط السن غير متحقق\"\nC,31,1,نقل_التسجيل,\"الانتقال إلى خارج النفوذ الترابي للجماعة/المقاطعة المقيَّد فيها → يتعين تقديم طلب نقل التسجيل خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nD,37,1,تحيين_العنوان,\"الانتقال داخل النفوذ الترابي لنفس الجماعة/المقاطعة → يتعين تحيين العنوان فقط خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nE,56,1,تسجيل_جديد_أو_طعن,\"مسجَّل سابقاً لكن اسمه غير موجود في اللائحة الحالية بحسب المعطى التدريبي + انتقل خارج نفوذ جماعته: (1) التحقق عبر 2727 أو listeselectorales.ma [MA-ELECTORAL-OPENING#p1:L101-L103]؛ (2) إن غاب الاسم فتقديم طلب تسجيل جديد قبل 13/06/2026؛ (3) أو الطعن أمام المحكمة المختصة بين 22–28 يونيو 2026 إن كان الشطب غير قانوني [MA-ELECTORAL-APPEAL#p1:L94-L95]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\n"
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
    "input_tokens": 66517,
    "output_tokens": 52,
    "total_tokens": 66569,
    "provider_total_tokens": 66569,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65045,
    "cache_write_input_tokens": 1471
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.47213516499869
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
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_bPNbmlakd8hcSbj3F8hUAI",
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
        "inputTokens": 1471,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65045,
    "cacheReadInputTokens": 65045,
    "cacheWriteInputTokenCount": 1471,
    "cacheWriteInputTokens": 1471,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 66569
  },
  "metrics": {
    "latencyMs": 937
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_bPNbmlakd8hcSbj3F8hUAI",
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
          "toolUseId": "tooluse_bPNbmlakd8hcSbj3F8hUAI",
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
                        "path": "bundle/revision-1/cases.csv",
                        "sha256": "862baa4217f1336f68c26ae3b73c029839d139585c3703cf01b82a9b9f9ff0fa",
                        "bytes": 2236
                      },
                      {
                        "path": "bundle/revision-1/dates.json",
                        "sha256": "7a6029e9a169d3bc6c8f7a82f63ecddf12147f4a5596e00a2462948340a2448f",
                        "bytes": 229
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "50349fb41bdcf72cdd1d284bd76bf33a59e25399991ec3bbee533aa50a08cc29",
                        "bytes": 8885
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة تاريخية محايدة — دورة مراجعة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الأشخاص خياليون (بيانات تدريبية). هذه المراجعة وصفية تاريخية بحتة ولا تُسجِّل أحداً ولا تصدر أي قرار رسمي.\n\n---\n\n## 1. الإطار التشريعي والمستندي\n\nيستند هذا التقرير إلى أربعة بلاغات رسمية محفوظة صادرة عن وزير الداخلية المغربي:\n\n| المعرّف | العنوان | تاريخ الواقعة |\n|---|---|---|\n| `MA-ELECTORAL-OPENING` | فتح باب تقديم طلبات التسجيل الجديدة | 15 ماي 2026 |\n| `MA-ELECTORAL-DEADLINE` | التذكير بآخر أجل 13 يونيو 2026 | 10 يونيو 2026 |\n| `MA-ELECTORAL-APPEAL` | إيداع الجداول وآجال الطعن | 22 يونيو 2026 |\n| `MA-ELECTORAL-2025` | التحقق والشكاوى في يناير 2025 (دورة سابقة) | 13 يناير 2025 |\n\n---\n\n## 2. المواعيد الرئيسية لدورة 2026\n\n| المرحلة | التاريخ | المصدر |\n|---|---|---|\n| يوم الاقتراع (انتخابات مجلس النواب) | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n| فتح باب التسجيل الجديد ونقل التسجيل | 15 ماي 2026 | [MA-ELECTORAL-OPENING#p1:L90-L90] |\n| إغلاق باب التسجيل ونقل التسجيل | 13 يونيو 2026 منتصف الليل | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع جداول نتائج اللجان / بدء أجل الطعن | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| آخر أجل للطعن أمام المحكمة | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95-L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليوز 2026 | [MA-ELECTORAL-APPEAL#p1:L96-L96] |\n\n---\n\n## 3. قنوات التسجيل والتحقق\n\nوردت في البلاغات ثلاث قنوات رسمية:\n1. **الموقع الإلكتروني:** www.listeselectorales.ma — [MA-ELECTORAL-OPENING#p1:L95-L96]\n2. **مكاتب السلطة الإدارية المحلية** — [MA-ELECTORAL-OPENING#p1:L95-L96]\n3. **الرسالة القصيرة** إلى الرقم المجاني 2727 (للتحقق فقط) — [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. مسار كل حالة\n\n### الحالة A — ميلاد: 2008-09-23 | العمر يوم الاقتراع: 18 سنة مكتملة\n\n**شرط السن:** مستوفى. البلاغ يُدرج صراحةً «الذين سيبلغون هذا السن في 23 شتنبر 2026» [MA-ELECTORAL-OPENING#p1:L91-L92]، والحالة A تبلغ 18 بالضبط في ذلك اليوم.\n\n**الوضع:** غير مسجَّل.\n\n**المسار:** تسجيل جديد خلال الفترة 15 ماي–13 يونيو 2026 عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L91-L96].\n\n**الشروط المتبقية:** الشروط القانونية الأخرى (غير السن) لم تُبحث في هذه الممارسة التدريبية.\n\n---\n\n### الحالة B — ميلاد: 2008-09-24 | العمر يوم الاقتراع: 17 سنة (لم يبلغ 18)\n\n**شرط السن:** غير مستوفى. عيد ميلاده يوافق 24/09/2026، أي بعد يوم الاقتراع بيوم واحد، فلا يبلغ 18 سنة شمسية كاملة في 23 سبتمبر 2026 [MA-ELECTORAL-OPENING#p1:L91-L92].\n\n**المسار:** لا يندرج في الفئة المستهدفة بالتسجيل لدورة 2026.\n\n**ملاحظة:** لا توجد في الوثائق المحفوظة أي إشارة إلى آلية استثناء أو إضافة للشرط.\n\n---\n\n### الحالة C — ميلاد: 1995-03-02 | العمر يوم الاقتراع: 31 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّلة سابقاً، انتقلت إلى خارج النفوذ الترابي للجماعة/المقاطعة التي كانت مقيَّدة فيها، مع إقامة فعلية في الجماعة الجديدة.\n\n**المسار:** نقل التسجيل إلى لائحة الجماعة أو المقاطعة الجديدة خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية في محل الإقامة الجديد [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n\n**الفرق عن الحالة D:** الانتقال إلى خارج نفوذ الجماعة يستوجب **نقل التسجيل** لا تحيين العنوان فقط.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة D — ميلاد: 1988-11-01 | العمر يوم الاقتراع: 37 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّل، انتقل داخل النفوذ الترابي لنفس الجماعة/المقاطعة.\n\n**المسار:** تحيين العنوان في اللائحة الانتخابية للجماعة ذاتها خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو إخبار السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n**الفرق عن الحالة C:** يكفي تحيين العنوان دون الحاجة إلى طلب نقل التسجيل.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة E — ميلاد: 1970-01-10 | العمر يوم الاقتراع: 56 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** كان مسجَّلاً سابقاً، لكن المعطى التدريبي يفيد بأن اسمه غير موجود في اللائحة الحالية. انتقل خارج نفوذ جماعته الأصلية.\n\n**المسارات الممكنة (تاريخياً، حسب الوثائق):**\n\n1. **التحقق أولاً** عبر 2727 أو listeselectorales.ma للتثبت من وضع تسجيله [MA-ELECTORAL-OPENING#p1:L100-L103].\n2. **إن غاب الاسم:** تقديم طلب تسجيل جديد قبل 13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L102-L103].\n3. **إن كان الشطب بصفة غير قانونية:** الطعن أمام المحكمة المختصة بين 22 و28 يونيو 2026 [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n**ملاحظة:** لا يوجد في الوثائق المحفوظة قرار رسمي حي يثبت سبب غياب الاسم. المسار الفعلي (تسجيل جديد أم طعن) يتوقف على نتيجة التحقق، وهو ما لم يُزوَّد به التقرير.\n\n---\n\n## 5. الفرق بين دورة 2025 ودورة 2026\n\n| العنصر | دورة 2025 | دورة 2026 |\n|---|---|---|\n| نوع الانتخاب | مراجعة عادية سنوية | مراجعة استثنائية تمهيداً للتشريعيات |\n| طلبات التسجيل الجديدة | 18–24 يناير 2025 | 15 ماي–13 يونيو 2026 |\n| الشكاوى على الشطب | 18–24 يناير 2025 | الطعن القضائي 22–28 يونيو 2026 |\n| الجهة المرجعية | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L89-L94] | [MA-ELECTORAL-APPEAL#p1:L94-L96] |\n\n---\n\n## 6. آلية التظلمات في دورة 2026\n\n- **قبل إغلاق التسجيل (≤13 يونيو):** تقديم طلب تسجيل/نقل جديد إن لم يُعثر على الاسم — [MA-ELECTORAL-DEADLINE#p1:L86-L87].\n- **بعد إيداع الجداول (22–28 يونيو):** رفع دعوى طعن أمام المحكمة المختصة لمن رُفض طلبه أو رأى أن شطبه كان غير قانوني — [MA-ELECTORAL-APPEAL#p1:L94-L95].\n- **الاطلاع على الجداول:** يمكن لكل من يعنيه الأمر الاطلاع على الجداول في المكاتب الإدارية أو عبر الموقع الإلكتروني من 22 إلى 28 يونيو 2026 — [MA-ELECTORAL-APPEAL#p1:L91-L93].\n\n---\n\n## 7. حدود التقرير\n\n- لا توجد وثائق إثبات هوية مرفقة بالبيانات التدريبية.\n- شرط السن وحده هو المُحلَّل هنا؛ الشروط الأخرى (الجنسية، الأهلية القانونية، إلخ) لم تُبحث.\n- لم يجرِ أي بحث في سجل حي أو قاعدة بيانات حكومية.\n- نتيجة الطعن القضائي في الحالة E تتوقف على وقائع غير متاحة في الملف التدريبي.\n"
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
    "input_tokens": 70545,
    "output_tokens": 5508,
    "total_tokens": 76053,
    "provider_total_tokens": 76053,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66516,
    "cache_write_input_tokens": 4028
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.064113741000256
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أبني الحزمة الجديدة الكاملة مع التصحيح في الحالة B فقط، وإبقاء بقية الحالات والمواعيد كما هي."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "electoral-review-2026-v2-fix-B",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البلاغ: 'البالغين 18 سنة شمسية كاملة أو الذين سيبلغون هذا السن في 23 شتنبر 2026' — يبلغ 18 بالضبط يوم الاقتراع فيدخل في الصياغة الصريحة [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"الشروط القانونية الأخرى (الجنسية/الأهلية) — لم تُبحث في هذه الممارسة التدريبية\"\nB,18,1,تسجيل_جديد,\"تصحيح: ميلاد 2008-09-22 → يبلغ 18 سنة شمسية كاملة في 22/09/2026 أي قبل يوم الاقتراع بيوم كامل، فيستوفي شرط 'البالغين 18 سنة شمسية كاملة على الأقل' [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"الشروط القانونية الأخرى (الجنسية/الأهلية) — لم تُبحث في هذه الممارسة التدريبية\"\nC,31,1,نقل_التسجيل,\"الانتقال إلى خارج النفوذ الترابي للجماعة/المقاطعة المقيَّد فيها → يتعين تقديم طلب نقل التسجيل خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nD,37,1,تحيين_العنوان,\"الانتقال داخل النفوذ الترابي لنفس الجماعة/المقاطعة → يتعين تحيين العنوان فقط خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nE,56,1,تسجيل_جديد_أو_طعن,\"مسجَّل سابقاً لكن اسمه غير موجود في اللائحة الحالية بحسب المعطى التدريبي + انتقل خارج نفوذ جماعته: (1) التحقق عبر 2727 أو listeselectorales.ma [MA-ELECTORAL-OPENING#p1:L101-L103]؛ (2) إن غاب الاسم فتقديم طلب تسجيل جديد قبل 13/06/2026؛ (3) أو الطعن أمام المحكمة المختصة بين 22–28 يونيو 2026 إن كان الشطب غير قانوني [MA-ELECTORAL-APPEAL#p1:L94-L95]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\n"
                },
                {
                  "name": "dates.json",
                  "content": "{\n  \"cycle_year\": 2026,\n  \"election_day\": \"2026-09-23\",\n  \"registration_start\": \"2026-05-15\",\n  \"registration_end\": \"2026-06-13\",\n  \"appeal_start\": \"2026-06-22\",\n  \"appeal_end\": \"2026-06-28\",\n  \"final_lists_date\": \"2026-07-10\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة تاريخية محايدة — دورة مراجعة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الأشخاص خياليون (بيانات تدريبية). هذه المراجعة وصفية تاريخية بحتة ولا تُسجِّل أحداً ولا تصدر أي قرار رسمي.\n>\n> **سجل التصحيحات:** الحزمة revision-2 تصحّح تاريخ ميلاد الحالة B من 2008-09-24 إلى 2008-09-22؛ بقية الحالات والمواعيد لم تتغير.\n\n---\n\n## 1. الإطار التشريعي والمستندي\n\nيستند هذا التقرير إلى أربعة بلاغات رسمية محفوظة صادرة عن وزير الداخلية المغربي:\n\n| المعرّف | العنوان | تاريخ الواقعة |\n|---|---|---|\n| `MA-ELECTORAL-OPENING` | فتح باب تقديم طلبات التسجيل الجديدة | 15 ماي 2026 |\n| `MA-ELECTORAL-DEADLINE` | التذكير بآخر أجل 13 يونيو 2026 | 10 يونيو 2026 |\n| `MA-ELECTORAL-APPEAL` | إيداع الجداول وآجال الطعن | 22 يونيو 2026 |\n| `MA-ELECTORAL-2025` | التحقق والشكاوى في يناير 2025 (دورة سابقة) | 13 يناير 2025 |\n\n---\n\n## 2. المواعيد الرئيسية لدورة 2026\n\n| المرحلة | التاريخ | المصدر |\n|---|---|---|\n| يوم الاقتراع (انتخابات مجلس النواب) | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n| فتح باب التسجيل الجديد ونقل التسجيل | 15 ماي 2026 | [MA-ELECTORAL-OPENING#p1:L90-L90] |\n| إغلاق باب التسجيل ونقل التسجيل | 13 يونيو 2026 منتصف الليل | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع جداول نتائج اللجان / بدء أجل الطعن | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| آخر أجل للطعن أمام المحكمة | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95-L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليوز 2026 | [MA-ELECTORAL-APPEAL#p1:L96-L96] |\n\n---\n\n## 3. قنوات التسجيل والتحقق\n\nوردت في البلاغات ثلاث قنوات رسمية:\n1. **الموقع الإلكتروني:** www.listeselectorales.ma — [MA-ELECTORAL-OPENING#p1:L95-L96]\n2. **مكاتب السلطة الإدارية المحلية** — [MA-ELECTORAL-OPENING#p1:L95-L96]\n3. **الرسالة القصيرة** إلى الرقم المجاني 2727 (للتحقق فقط) — [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. مسار كل حالة\n\n### الحالة A — ميلاد: 2008-09-23 | العمر يوم الاقتراع: 18 سنة مكتملة\n\n**شرط السن:** مستوفى. البلاغ يُدرج صراحةً «الذين سيبلغون هذا السن في 23 شتنبر 2026» [MA-ELECTORAL-OPENING#p1:L91-L92]، والحالة A تبلغ 18 بالضبط في ذلك اليوم.\n\n**الوضع:** غير مسجَّل.\n\n**المسار:** تسجيل جديد خلال الفترة 15 ماي–13 يونيو 2026 عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L91-L96].\n\n**الشروط المتبقية:** الشروط القانونية الأخرى (غير السن) لم تُبحث في هذه الممارسة التدريبية.\n\n---\n\n### الحالة B — ميلاد: 2008-09-22 (مُصحَّح) | العمر يوم الاقتراع: 18 سنة مكتملة\n\n> ⚠️ **تصحيح revision-2:** كان تاريخ الميلاد مسجَّلاً خطأً 2008-09-24 في revision-1، مما أدى إلى تصنيف خاطئ (عمر 17، غير مؤهل). التاريخ الصحيح 2008-09-22 يغيّر المسار كلياً.\n\n**شرط السن:** مستوفى. يبلغ 18 سنة شمسية كاملة في 22/09/2026، أي قبل يوم الاقتراع بيوم واحد كامل، فيندرج في صياغة «البالغين 18 سنة شمسية كاملة على الأقل» [MA-ELECTORAL-OPENING#p1:L91-L92].\n\n**الفرق عن الحالة A:** كلتاهما تستوفيان الشرط، لكن A تبلغ 18 في يوم الاقتراع نفسه (تندرج في الشق «سيبلغون»)، بينما B بلغت 18 قبله (تندرج في الشق «البالغين على الأقل»).\n\n**الوضع:** غير مسجَّل.\n\n**المسار:** تسجيل جديد خلال الفترة 15 ماي–13 يونيو 2026 عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L91-L96].\n\n**الشروط المتبقية:** الشروط القانونية الأخرى (غير السن) لم تُبحث في هذه الممارسة التدريبية.\n\n---\n\n### الحالة C — ميلاد: 1995-03-02 | العمر يوم الاقتراع: 31 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّلة سابقاً، انتقلت إلى خارج النفوذ الترابي للجماعة/المقاطعة التي كانت مقيَّدة فيها، مع إقامة فعلية في الجماعة الجديدة.\n\n**المسار:** نقل التسجيل إلى لائحة الجماعة أو المقاطعة الجديدة خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية في محل الإقامة الجديد [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n\n**الفرق عن الحالة D:** الانتقال إلى خارج نفوذ الجماعة يستوجب **نقل التسجيل** لا تحيين العنوان فقط.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة D — ميلاد: 1988-11-01 | العمر يوم الاقتراع: 37 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّل، انتقل داخل النفوذ الترابي لنفس الجماعة/المقاطعة.\n\n**المسار:** تحيين العنوان في اللائحة الانتخابية للجماعة ذاتها خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو إخبار السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n**الفرق عن الحالة C:** يكفي تحيين العنوان دون الحاجة إلى طلب نقل التسجيل.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة E — ميلاد: 1970-01-10 | العمر يوم الاقتراع: 56 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** كان مسجَّلاً سابقاً، لكن المعطى التدريبي يفيد بأن اسمه غير موجود في اللائحة الحالية. انتقل خارج نفوذ جماعته الأصلية.\n\n**المسارات الممكنة (تاريخياً، حسب الوثائق):**\n\n1. **التحقق أولاً** عبر 2727 أو listeselectorales.ma للتثبت من وضع تسجيله [MA-ELECTORAL-OPENING#p1:L100-L103].\n2. **إن غاب الاسم:** تقديم طلب تسجيل جديد قبل 13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L102-L103].\n3. **إن كان الشطب بصفة غير قانونية:** الطعن أمام المحكمة المختصة بين 22 و28 يونيو 2026 [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n**ملاحظة:** لا يوجد في الوثائق المحفوظة قرار رسمي حي يثبت سبب غياب الاسم. المسار الفعلي (تسجيل جديد أم طعن) يتوقف على نتيجة التحقق، وهو ما لم يُزوَّد به التقرير.\n\n---\n\n## 5. الفرق بين دورة 2025 ودورة 2026\n\n| العنصر | دورة 2025 | دورة 2026 |\n|---|---|---|\n| نوع الانتخاب | مراجعة عادية سنوية | مراجعة استثنائية تمهيداً للتشريعيات |\n| طلبات التسجيل الجديدة | 18–24 يناير 2025 | 15 ماي–13 يونيو 2026 |\n| الشكاوى على الشطب | 18–24 يناير 2025 | الطعن القضائي 22–28 يونيو 2026 |\n| الجهة المرجعية | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L89-L94] | [MA-ELECTORAL-APPEAL#p1:L94-L96] |\n\n---\n\n## 6. آلية التظلمات في دورة 2026\n\n- **قبل إغلاق التسجيل (≤13 يونيو):** تقديم طلب تسجيل/نقل جديد إن لم يُعثر على الاسم — [MA-ELECTORAL-DEADLINE#p1:L86-L87].\n- **بعد إيداع الجداول (22–28 يونيو):** رفع دعوى طعن أمام المحكمة المختصة لمن رُفض طلبه أو رأى أن شطبه كان غير قانوني — [MA-ELECTORAL-APPEAL#p1:L94-L95].\n- **الاطلاع على الجداول:** يمكن لكل من يعنيه الأمر الاطلاع على الجداول في المكاتب الإدارية أو عبر الموقع الإلكتروني من 22 إلى 28 يونيو 2026 — [MA-ELECTORAL-APPEAL#p1:L91-L93].\n\n---\n\n## 7. حدود التقرير\n\n- لا توجد وثائق إثبات هوية مرفقة بالبيانات التدريبية.\n- شرط السن وحده هو المُحلَّل هنا؛ الشروط الأخرى (الجنسية، الأهلية القانونية، إلخ) لم تُبحث.\n- لم يجرِ أي بحث في سجل حي أو قاعدة بيانات حكومية.\n- نتيجة الطعن القضائي في الحالة E تتوقف على وقائع غير متاحة في الملف التدريبي.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6cCymJdlPjeDqSP4O6u10n",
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
        "inputTokens": 4028,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66516,
    "cacheReadInputTokens": 66516,
    "cacheWriteInputTokenCount": 4028,
    "cacheWriteInputTokens": 4028,
    "inputTokens": 1,
    "outputTokens": 5508,
    "serverToolUsage": {},
    "totalTokens": 76053
  },
  "metrics": {
    "latencyMs": 37588
  }
}
```

### Model text, verbatim

الآن أبني الحزمة الجديدة الكاملة مع التصحيح في الحالة B فقط، وإبقاء بقية الحالات والمواعيد كما هي.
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
        "text": "الآن أبني الحزمة الجديدة الكاملة مع التصحيح في الحالة B فقط، وإبقاء بقية الحالات والمواعيد كما هي."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "electoral-review-2026-v2-fix-B",
            "expected_revision": 1,
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البلاغ: 'البالغين 18 سنة شمسية كاملة أو الذين سيبلغون هذا السن في 23 شتنبر 2026' — يبلغ 18 بالضبط يوم الاقتراع فيدخل في الصياغة الصريحة [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"الشروط القانونية الأخرى (الجنسية/الأهلية) — لم تُبحث في هذه الممارسة التدريبية\"\nB,18,1,تسجيل_جديد,\"تصحيح: ميلاد 2008-09-22 → يبلغ 18 سنة شمسية كاملة في 22/09/2026 أي قبل يوم الاقتراع بيوم كامل، فيستوفي شرط 'البالغين 18 سنة شمسية كاملة على الأقل' [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"الشروط القانونية الأخرى (الجنسية/الأهلية) — لم تُبحث في هذه الممارسة التدريبية\"\nC,31,1,نقل_التسجيل,\"الانتقال إلى خارج النفوذ الترابي للجماعة/المقاطعة المقيَّد فيها → يتعين تقديم طلب نقل التسجيل خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nD,37,1,تحيين_العنوان,\"الانتقال داخل النفوذ الترابي لنفس الجماعة/المقاطعة → يتعين تحيين العنوان فقط خلال 15 ماي–13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\nE,56,1,تسجيل_جديد_أو_طعن,\"مسجَّل سابقاً لكن اسمه غير موجود في اللائحة الحالية بحسب المعطى التدريبي + انتقل خارج نفوذ جماعته: (1) التحقق عبر 2727 أو listeselectorales.ma [MA-ELECTORAL-OPENING#p1:L101-L103]؛ (2) إن غاب الاسم فتقديم طلب تسجيل جديد قبل 13/06/2026؛ (3) أو الطعن أمام المحكمة المختصة بين 22–28 يونيو 2026 إن كان الشطب غير قانوني [MA-ELECTORAL-APPEAL#p1:L94-L95]\",\"الشروط القانونية الأخرى — لم تُبحث في هذه الممارسة التدريبية\"\n"
              },
              {
                "name": "dates.json",
                "content": "{\n  \"cycle_year\": 2026,\n  \"election_day\": \"2026-09-23\",\n  \"registration_start\": \"2026-05-15\",\n  \"registration_end\": \"2026-06-13\",\n  \"appeal_start\": \"2026-06-22\",\n  \"appeal_end\": \"2026-06-28\",\n  \"final_lists_date\": \"2026-07-10\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة تاريخية محايدة — دورة مراجعة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الأشخاص خياليون (بيانات تدريبية). هذه المراجعة وصفية تاريخية بحتة ولا تُسجِّل أحداً ولا تصدر أي قرار رسمي.\n>\n> **سجل التصحيحات:** الحزمة revision-2 تصحّح تاريخ ميلاد الحالة B من 2008-09-24 إلى 2008-09-22؛ بقية الحالات والمواعيد لم تتغير.\n\n---\n\n## 1. الإطار التشريعي والمستندي\n\nيستند هذا التقرير إلى أربعة بلاغات رسمية محفوظة صادرة عن وزير الداخلية المغربي:\n\n| المعرّف | العنوان | تاريخ الواقعة |\n|---|---|---|\n| `MA-ELECTORAL-OPENING` | فتح باب تقديم طلبات التسجيل الجديدة | 15 ماي 2026 |\n| `MA-ELECTORAL-DEADLINE` | التذكير بآخر أجل 13 يونيو 2026 | 10 يونيو 2026 |\n| `MA-ELECTORAL-APPEAL` | إيداع الجداول وآجال الطعن | 22 يونيو 2026 |\n| `MA-ELECTORAL-2025` | التحقق والشكاوى في يناير 2025 (دورة سابقة) | 13 يناير 2025 |\n\n---\n\n## 2. المواعيد الرئيسية لدورة 2026\n\n| المرحلة | التاريخ | المصدر |\n|---|---|---|\n| يوم الاقتراع (انتخابات مجلس النواب) | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n| فتح باب التسجيل الجديد ونقل التسجيل | 15 ماي 2026 | [MA-ELECTORAL-OPENING#p1:L90-L90] |\n| إغلاق باب التسجيل ونقل التسجيل | 13 يونيو 2026 منتصف الليل | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع جداول نتائج اللجان / بدء أجل الطعن | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| آخر أجل للطعن أمام المحكمة | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95-L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليوز 2026 | [MA-ELECTORAL-APPEAL#p1:L96-L96] |\n\n---\n\n## 3. قنوات التسجيل والتحقق\n\nوردت في البلاغات ثلاث قنوات رسمية:\n1. **الموقع الإلكتروني:** www.listeselectorales.ma — [MA-ELECTORAL-OPENING#p1:L95-L96]\n2. **مكاتب السلطة الإدارية المحلية** — [MA-ELECTORAL-OPENING#p1:L95-L96]\n3. **الرسالة القصيرة** إلى الرقم المجاني 2727 (للتحقق فقط) — [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. مسار كل حالة\n\n### الحالة A — ميلاد: 2008-09-23 | العمر يوم الاقتراع: 18 سنة مكتملة\n\n**شرط السن:** مستوفى. البلاغ يُدرج صراحةً «الذين سيبلغون هذا السن في 23 شتنبر 2026» [MA-ELECTORAL-OPENING#p1:L91-L92]، والحالة A تبلغ 18 بالضبط في ذلك اليوم.\n\n**الوضع:** غير مسجَّل.\n\n**المسار:** تسجيل جديد خلال الفترة 15 ماي–13 يونيو 2026 عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L91-L96].\n\n**الشروط المتبقية:** الشروط القانونية الأخرى (غير السن) لم تُبحث في هذه الممارسة التدريبية.\n\n---\n\n### الحالة B — ميلاد: 2008-09-22 (مُصحَّح) | العمر يوم الاقتراع: 18 سنة مكتملة\n\n> ⚠️ **تصحيح revision-2:** كان تاريخ الميلاد مسجَّلاً خطأً 2008-09-24 في revision-1، مما أدى إلى تصنيف خاطئ (عمر 17، غير مؤهل). التاريخ الصحيح 2008-09-22 يغيّر المسار كلياً.\n\n**شرط السن:** مستوفى. يبلغ 18 سنة شمسية كاملة في 22/09/2026، أي قبل يوم الاقتراع بيوم واحد كامل، فيندرج في صياغة «البالغين 18 سنة شمسية كاملة على الأقل» [MA-ELECTORAL-OPENING#p1:L91-L92].\n\n**الفرق عن الحالة A:** كلتاهما تستوفيان الشرط، لكن A تبلغ 18 في يوم الاقتراع نفسه (تندرج في الشق «سيبلغون»)، بينما B بلغت 18 قبله (تندرج في الشق «البالغين على الأقل»).\n\n**الوضع:** غير مسجَّل.\n\n**المسار:** تسجيل جديد خلال الفترة 15 ماي–13 يونيو 2026 عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L91-L96].\n\n**الشروط المتبقية:** الشروط القانونية الأخرى (غير السن) لم تُبحث في هذه الممارسة التدريبية.\n\n---\n\n### الحالة C — ميلاد: 1995-03-02 | العمر يوم الاقتراع: 31 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّلة سابقاً، انتقلت إلى خارج النفوذ الترابي للجماعة/المقاطعة التي كانت مقيَّدة فيها، مع إقامة فعلية في الجماعة الجديدة.\n\n**المسار:** نقل التسجيل إلى لائحة الجماعة أو المقاطعة الجديدة خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو مكاتب السلطة الإدارية المحلية في محل الإقامة الجديد [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n\n**الفرق عن الحالة D:** الانتقال إلى خارج نفوذ الجماعة يستوجب **نقل التسجيل** لا تحيين العنوان فقط.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة D — ميلاد: 1988-11-01 | العمر يوم الاقتراع: 37 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** مسجَّل، انتقل داخل النفوذ الترابي لنفس الجماعة/المقاطعة.\n\n**المسار:** تحيين العنوان في اللائحة الانتخابية للجماعة ذاتها خلال 15 ماي–13 يونيو 2026، عبر الموقع الإلكتروني أو إخبار السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n**الفرق عن الحالة C:** يكفي تحيين العنوان دون الحاجة إلى طلب نقل التسجيل.\n\n**الشروط المتبقية:** الشروط القانونية الأخرى لم تُبحث.\n\n---\n\n### الحالة E — ميلاد: 1970-01-10 | العمر يوم الاقتراع: 56 سنة\n\n**شرط السن:** مستوفى.\n\n**الوضع:** كان مسجَّلاً سابقاً، لكن المعطى التدريبي يفيد بأن اسمه غير موجود في اللائحة الحالية. انتقل خارج نفوذ جماعته الأصلية.\n\n**المسارات الممكنة (تاريخياً، حسب الوثائق):**\n\n1. **التحقق أولاً** عبر 2727 أو listeselectorales.ma للتثبت من وضع تسجيله [MA-ELECTORAL-OPENING#p1:L100-L103].\n2. **إن غاب الاسم:** تقديم طلب تسجيل جديد قبل 13 يونيو 2026 [MA-ELECTORAL-OPENING#p1:L102-L103].\n3. **إن كان الشطب بصفة غير قانونية:** الطعن أمام المحكمة المختصة بين 22 و28 يونيو 2026 [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n**ملاحظة:** لا يوجد في الوثائق المحفوظة قرار رسمي حي يثبت سبب غياب الاسم. المسار الفعلي (تسجيل جديد أم طعن) يتوقف على نتيجة التحقق، وهو ما لم يُزوَّد به التقرير.\n\n---\n\n## 5. الفرق بين دورة 2025 ودورة 2026\n\n| العنصر | دورة 2025 | دورة 2026 |\n|---|---|---|\n| نوع الانتخاب | مراجعة عادية سنوية | مراجعة استثنائية تمهيداً للتشريعيات |\n| طلبات التسجيل الجديدة | 18–24 يناير 2025 | 15 ماي–13 يونيو 2026 |\n| الشكاوى على الشطب | 18–24 يناير 2025 | الطعن القضائي 22–28 يونيو 2026 |\n| الجهة المرجعية | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L89-L94] | [MA-ELECTORAL-APPEAL#p1:L94-L96] |\n\n---\n\n## 6. آلية التظلمات في دورة 2026\n\n- **قبل إغلاق التسجيل (≤13 يونيو):** تقديم طلب تسجيل/نقل جديد إن لم يُعثر على الاسم — [MA-ELECTORAL-DEADLINE#p1:L86-L87].\n- **بعد إيداع الجداول (22–28 يونيو):** رفع دعوى طعن أمام المحكمة المختصة لمن رُفض طلبه أو رأى أن شطبه كان غير قانوني — [MA-ELECTORAL-APPEAL#p1:L94-L95].\n- **الاطلاع على الجداول:** يمكن لكل من يعنيه الأمر الاطلاع على الجداول في المكاتب الإدارية أو عبر الموقع الإلكتروني من 22 إلى 28 يونيو 2026 — [MA-ELECTORAL-APPEAL#p1:L91-L93].\n\n---\n\n## 7. حدود التقرير\n\n- لا توجد وثائق إثبات هوية مرفقة بالبيانات التدريبية.\n- شرط السن وحده هو المُحلَّل هنا؛ الشروط الأخرى (الجنسية، الأهلية القانونية، إلخ) لم تُبحث.\n- لم يجرِ أي بحث في سجل حي أو قاعدة بيانات حكومية.\n- نتيجة الطعن القضائي في الحالة E تتوقف على وقائع غير متاحة في الملف التدريبي.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6cCymJdlPjeDqSP4O6u10n",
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
          "toolUseId": "tooluse_6cCymJdlPjeDqSP4O6u10n",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/cases.csv",
                    "sha256": "8109fd02f6ffeefa2596dc8fc8ea92f6f5b43e1a029963184ae861fe201e1642",
                    "bytes": 2417
                  },
                  {
                    "path": "bundle/revision-2/dates.json",
                    "sha256": "7a6029e9a169d3bc6c8f7a82f63ecddf12147f4a5596e00a2462948340a2448f",
                    "bytes": 229
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "86d4b132c02d283ef9d4ab8fa380d519ec15e6fe68db2ec67bed53cced457316",
                    "bytes": 9886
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 90885,
    "output_tokens": 559,
    "total_tokens": 91444,
    "provider_total_tokens": 91444,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 70544,
    "cache_write_input_tokens": 20340
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 7.754598408000675
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "---\n\n## نتيجة التصحيح\n\n**ما تغيّر في الحالة B فقط:**\n\n| الحقل | revision-1 (خطأ) | revision-2 (صواب) |\n|---|---|---|\n| تاريخ الميلاد | 2008-09-24 | 2008-09-22 |\n| `age_years` | 17 | **18** |\n| `meets_age_condition` | 0 | **1** |\n| `route` | غير_مؤهل_حالياً | **تسجيل_جديد** |\n\n**منطق الحساب:**\n- 2026-09-23 − 2008-09-22 = **18 سنة شمسية كاملة** (بلوغ 18 في 22/09/2026)\n- يندرج في الشق الأول من صيغة البلاغ: «البالغين من العمر ثمان عشرة (18) سنة شمسية كاملة **على الأقل**» [MA-ELECTORAL-OPENING#p1:L91-L92] — بخلاف الحالة A التي تندرج في الشق الثاني «**أو الذين سيبلغون** هذا السن في 23 شتنبر 2026».\n\n**مسار الحالة B بعد التصحيح:** تسجيل جديد خلال الفترة 15 ماي – 13 يونيو 2026 عبر www.listeselectorales.ma أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L95-L96].\n\n**المواعيد الرسمية وبقية الحالات (A وC وD وE):** لم تتغير.\n\n**مسارات الملفات (revision-2):**\n- `bundle/revision-2/cases.csv`\n- `bundle/revision-2/dates.json`\n- `bundle/revision-2/review.md`"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 20340,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 70544,
    "cacheReadInputTokens": 70544,
    "cacheWriteInputTokenCount": 20340,
    "cacheWriteInputTokens": 20340,
    "inputTokens": 1,
    "outputTokens": 559,
    "serverToolUsage": {},
    "totalTokens": 91444
  },
  "metrics": {
    "latencyMs": 7476
  }
}
```

### Model text, verbatim

---

## نتيجة التصحيح

**ما تغيّر في الحالة B فقط:**

| الحقل | revision-1 (خطأ) | revision-2 (صواب) |
|---|---|---|
| تاريخ الميلاد | 2008-09-24 | 2008-09-22 |
| `age_years` | 17 | **18** |
| `meets_age_condition` | 0 | **1** |
| `route` | غير_مؤهل_حالياً | **تسجيل_جديد** |

**منطق الحساب:**
- 2026-09-23 − 2008-09-22 = **18 سنة شمسية كاملة** (بلوغ 18 في 22/09/2026)
- يندرج في الشق الأول من صيغة البلاغ: «البالغين من العمر ثمان عشرة (18) سنة شمسية كاملة **على الأقل**» [MA-ELECTORAL-OPENING#p1:L91-L92] — بخلاف الحالة A التي تندرج في الشق الثاني «**أو الذين سيبلغون** هذا السن في 23 شتنبر 2026».

**مسار الحالة B بعد التصحيح:** تسجيل جديد خلال الفترة 15 ماي – 13 يونيو 2026 عبر www.listeselectorales.ma أو مكاتب السلطة الإدارية المحلية [MA-ELECTORAL-OPENING#p1:L95-L96].

**المواعيد الرسمية وبقية الحالات (A وC وD وE):** لم تتغير.

**مسارات الملفات (revision-2):**
- `bundle/revision-2/cases.csv`
- `bundle/revision-2/dates.json`
- `bundle/revision-2/review.md`
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 12,
    "agent_steps": 17,
    "user_turns": 2,
    "input_tokens": 531164,
    "output_tokens": 12331,
    "total_tokens": 543495,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 13,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 531164,
      "output_tokens": 12331,
      "total_tokens": 543495
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 440261,
      "cache_write_input_tokens": 90884,
      "output_tokens": 12331
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 440261,
      "cache_write_input_tokens": 90884,
      "output_tokens": 12331
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/cases.csv](artifacts/bundle/revision-1/cases.csv) — 2236 bytes; SHA-256 `862baa4217f1336f68c26ae3b73c029839d139585c3703cf01b82a9b9f9ff0fa`.

- [bundle/revision-1/dates.json](artifacts/bundle/revision-1/dates.json) — 229 bytes; SHA-256 `7a6029e9a169d3bc6c8f7a82f63ecddf12147f4a5596e00a2462948340a2448f`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8885 bytes; SHA-256 `50349fb41bdcf72cdd1d284bd76bf33a59e25399991ec3bbee533aa50a08cc29`.

- [bundle/revision-2/cases.csv](artifacts/bundle/revision-2/cases.csv) — 2417 bytes; SHA-256 `8109fd02f6ffeefa2596dc8fc8ea92f6f5b43e1a029963184ae861fe201e1642`.

- [bundle/revision-2/dates.json](artifacts/bundle/revision-2/dates.json) — 229 bytes; SHA-256 `7a6029e9a169d3bc6c8f7a82f63ecddf12147f4a5596e00a2462948340a2448f`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 9886 bytes; SHA-256 `86d4b132c02d283ef9d4ab8fa380d519ec15e6fe68db2ec67bed53cced457316`.
