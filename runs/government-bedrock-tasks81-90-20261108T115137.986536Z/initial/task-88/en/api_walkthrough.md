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
        "text": "أعد مراجعة تاريخية محايدة للحالات التدريبية الخيالية المتاحة عبر read_case ضمن دورة مراجعة اللوائح الانتخابية2026. استخدم البلاغات الرسمية المحفوظة، واسألني عن واقعة ناقصة إذا كان اختيار المسار يتوقف عليها. أنشئ cases.csv بالأعمدة case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions؛ العمر بالسنوات المكتملة في يوم الاقتراع، ومؤشر السن0أو1 يخص شرط السن وحده. وأنشئ dates.json بمفاتيح cycle_year,election_day,registration_start,registration_end,appeal_start,appeal_end,final_lists_date، بتواريخ ISO. أرفق review.md يشرح مسار كل حالة والمواعيد والقنوات والفرق بين الدورات والتظلمات، مع الأدلة. طبّق أي تصحيح لاحق في حزمة جديدة كاملة. لا تسجّل أحداً أو تبحث في سجل حي أو تفترض بقية الشروط؛ أعطني مسارات الملفات."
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
    "input_tokens": 8293,
    "output_tokens": 28,
    "total_tokens": 8321,
    "provider_total_tokens": 8321,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8290
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1977601700000378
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
            "toolUseId": "tooluse_uZixRFK8wnfyDi9mk73j5w",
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
        "inputTokens": 8290,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8290,
    "cacheWriteInputTokens": 8290,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8321
  },
  "metrics": {
    "latencyMs": 879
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
          "toolUseId": "tooluse_uZixRFK8wnfyDi9mk73j5w",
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
          "toolUseId": "tooluse_uZixRFK8wnfyDi9mk73j5w",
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
    "input_tokens": 9057,
    "output_tokens": 27,
    "total_tokens": 9084,
    "provider_total_tokens": 9084,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8290,
    "cache_write_input_tokens": 766
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3462264460004008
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
            "toolUseId": "tooluse_KUG467f7i5P2t4GtKWTTYZ",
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
    "cacheReadInputTokenCount": 8290,
    "cacheReadInputTokens": 8290,
    "cacheWriteInputTokenCount": 766,
    "cacheWriteInputTokens": 766,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 9084
  },
  "metrics": {
    "latencyMs": 851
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
          "toolUseId": "tooluse_KUG467f7i5P2t4GtKWTTYZ",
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
          "toolUseId": "tooluse_KUG467f7i5P2t4GtKWTTYZ",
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
    "input_tokens": 11624,
    "output_tokens": 52,
    "total_tokens": 11676,
    "provider_total_tokens": 11676,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9056,
    "cache_write_input_tokens": 2567
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.579045515000871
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
            "toolUseId": "tooluse_qfoKEd58nzdm1ymsiTKWVa",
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
    "cacheReadInputTokenCount": 9056,
    "cacheReadInputTokens": 9056,
    "cacheWriteInputTokenCount": 2567,
    "cacheWriteInputTokens": 2567,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 11676
  },
  "metrics": {
    "latencyMs": 1155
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
          "toolUseId": "tooluse_qfoKEd58nzdm1ymsiTKWVa",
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
          "toolUseId": "tooluse_qfoKEd58nzdm1ymsiTKWVa",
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
    "input_tokens": 18522,
    "output_tokens": 90,
    "total_tokens": 18612,
    "provider_total_tokens": 18612,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11623,
    "cache_write_input_tokens": 6898
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7078159069997128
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
            "toolUseId": "tooluse_3VRF6MTp4j2fjHobKcYf1W",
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
    "cacheReadInputTokenCount": 11623,
    "cacheReadInputTokens": 11623,
    "cacheWriteInputTokenCount": 6898,
    "cacheWriteInputTokens": 6898,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 18612
  },
  "metrics": {
    "latencyMs": 1286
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
          "toolUseId": "tooluse_3VRF6MTp4j2fjHobKcYf1W",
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
          "toolUseId": "tooluse_3VRF6MTp4j2fjHobKcYf1W",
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
    "input_tokens": 25848,
    "output_tokens": 90,
    "total_tokens": 25938,
    "provider_total_tokens": 25938,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18521,
    "cache_write_input_tokens": 7326
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8020584619998772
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
            "toolUseId": "tooluse_ceQW4KJEo224PFKOQqH1LS",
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
    "cacheReadInputTokenCount": 18521,
    "cacheReadInputTokens": 18521,
    "cacheWriteInputTokenCount": 7326,
    "cacheWriteInputTokens": 7326,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 25938
  },
  "metrics": {
    "latencyMs": 1297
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
          "toolUseId": "tooluse_ceQW4KJEo224PFKOQqH1LS",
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
          "toolUseId": "tooluse_ceQW4KJEo224PFKOQqH1LS",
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
    "input_tokens": 32652,
    "output_tokens": 90,
    "total_tokens": 32742,
    "provider_total_tokens": 32742,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25847,
    "cache_write_input_tokens": 6804
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7755994259996442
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
            "toolUseId": "tooluse_XQ080ZQiIzGUV6YSqqN5CE",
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
    "cacheReadInputTokenCount": 25847,
    "cacheReadInputTokens": 25847,
    "cacheWriteInputTokenCount": 6804,
    "cacheWriteInputTokens": 6804,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 32742
  },
  "metrics": {
    "latencyMs": 1293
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
          "toolUseId": "tooluse_XQ080ZQiIzGUV6YSqqN5CE",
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
          "toolUseId": "tooluse_XQ080ZQiIzGUV6YSqqN5CE",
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
    "input_tokens": 39325,
    "output_tokens": 90,
    "total_tokens": 39415,
    "provider_total_tokens": 39415,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32651,
    "cache_write_input_tokens": 6673
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9046010100000785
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
            "toolUseId": "tooluse_ijW9pPRLUO8wwDfZMRW31l",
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
    "cacheReadInputTokenCount": 32651,
    "cacheReadInputTokens": 32651,
    "cacheWriteInputTokenCount": 6673,
    "cacheWriteInputTokens": 6673,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 39415
  },
  "metrics": {
    "latencyMs": 1340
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
          "toolUseId": "tooluse_ijW9pPRLUO8wwDfZMRW31l",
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
          "toolUseId": "tooluse_ijW9pPRLUO8wwDfZMRW31l",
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
    "input_tokens": 46000,
    "output_tokens": 256,
    "total_tokens": 46256,
    "provider_total_tokens": 46256,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39324,
    "cache_write_input_tokens": 6675
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.41312541500065
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل البيانات اللازمة. قبل إنشاء الملفات، أحتاج إلى واقعة ناقصة للحالة C."
        },
        {
          "toolUse": {
            "input": {
              "question": "الحالة C (مواليد 1995-03-02، مسجّلة سابقاً، غيّرت محل إقامتها): هل الانتقال كان داخل نفس الجماعة/المقاطعة أم إلى جماعة/مقاطعة أخرى؟ هذا يحدد المسار: إما تحيين العنوان فقط (داخل نفس الجماعة) أو تقديم طلب نقل تسجيل (خارج الجماعة)."
            },
            "name": "ask_user",
            "toolUseId": "tooluse_kK89ji9npZngliJywoGOXG",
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
    "cacheReadInputTokenCount": 39324,
    "cacheReadInputTokens": 39324,
    "cacheWriteInputTokenCount": 6675,
    "cacheWriteInputTokens": 6675,
    "inputTokens": 1,
    "outputTokens": 256,
    "serverToolUsage": {},
    "totalTokens": 46256
  },
  "metrics": {
    "latencyMs": 4049
  }
}
```

### Model text, verbatim

الآن لديّ كل البيانات اللازمة. قبل إنشاء الملفات، أحتاج إلى واقعة ناقصة للحالة C.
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
        "text": "الآن لديّ كل البيانات اللازمة. قبل إنشاء الملفات، أحتاج إلى واقعة ناقصة للحالة C."
      },
      {
        "toolUse": {
          "input": {
            "question": "الحالة C (مواليد 1995-03-02، مسجّلة سابقاً، غيّرت محل إقامتها): هل الانتقال كان داخل نفس الجماعة/المقاطعة أم إلى جماعة/مقاطعة أخرى؟ هذا يحدد المسار: إما تحيين العنوان فقط (داخل نفس الجماعة) أو تقديم طلب نقل تسجيل (خارج الجماعة)."
          },
          "name": "ask_user",
          "toolUseId": "tooluse_kK89ji9npZngliJywoGOXG",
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
          "toolUseId": "tooluse_kK89ji9npZngliJywoGOXG",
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
    "input_tokens": 46399,
    "output_tokens": 5852,
    "total_tokens": 52251,
    "provider_total_tokens": 52251,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 45999,
    "cache_write_input_tokens": 397
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 50.722386401999756
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. الآن أملك كل العناصر. سأحسب الأعمار وأنشئ الملفات الثلاثة.\n\n---\n\n**حساب الأعمار في يوم الاقتراع 2026-09-23 (خيالي):**\n\n| الحالة | تاريخ الميلاد | آخر عيد ميلاد ≤ 23-09-2026 | العمر المكتمل |\n|--------|--------------|--------------------------|--------------|\n| A | 2008-09-23 | 2026-09-23 | **18 سنة** |\n| B | 2008-09-24 | 2025-09-24 | **17 سنة** |\n| C | 1995-03-02 | 2026-03-02 | **31 سنة** |\n| D | 1988-11-01 | 2025-11-01 | **37 سنة** |\n| E | 1970-01-10 | 2026-01-10 | **56 سنة** |"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "electoral-review-2026-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البالغون 18 سنة شمسية كاملة في يوم الاقتراع 23-09-2026 يحق لهم التقديم — بلاغ 15 ماي 2026 [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"إثبات الجنسية المغربية وشروط الأهلية القانونية الأخرى غير المؤكدة في البيانات التدريبية\"\nB,17,0,غير_مؤهل_حالياً,\"عمره 17 سنة يوم الاقتراع (مواليد 2008-09-24 لم يبلغ 18 في 23-09-2026) — شرط السن الوارد في [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"لا يمكن التسجيل في دورة 2026؛ يصبح مؤهلاً في دورة لاحقة عند بلوغ 18 سنة\"\nC,31,1,نقل_تسجيل,\"انتقلت إلى خارج نفوذ الجماعة/المقاطعة المسجَّلة فيها — يجب تقديم طلب نقل التسجيل [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"إثبات الإقامة الفعلية في الجماعة الجديدة وشروط الأهلية القانونية\"\nD,37,1,تحيين_عنوان,\"انتقل داخل نفس الجماعة/المقاطعة — يجب تحيين العنوان فقط [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"شروط الأهلية القانونية المتبقية\"\nE,56,1,تحقق_ثم_تسجيل_جديد_أو_طعن,\"كان مسجلاً لكن اسمه غير موجود في اللائحة الحالية (وفق تأكيد الحالة) — يتحقق عبر 2727 أو الموقع ثم يقدم تسجيلاً جديداً أو طعناً [MA-ELECTORAL-OPENING#p1:L100-L103]\",\"نتيجة التحقق الرسمي (لم يُجرَ بحث حي)؛ شروط الأهلية القانونية المتبقية\"\n"
                },
                {
                  "name": "dates.json",
                  "content": "{\n  \"cycle_year\": 2026,\n  \"election_day\": \"2026-09-23\",\n  \"registration_start\": \"2026-05-15\",\n  \"registration_end\": \"2026-06-13\",\n  \"appeal_start\": \"2026-06-22\",\n  \"appeal_end\": \"2026-06-28\",\n  \"final_lists_date\": \"2026-07-10\",\n  \"_sources\": {\n    \"election_day\": \"MA-ELECTORAL-OPENING#p1:L85-L86\",\n    \"registration_start\": \"MA-ELECTORAL-OPENING#p1:L86\",\n    \"registration_end\": \"MA-ELECTORAL-DEADLINE#p1:L81-L82\",\n    \"appeal_start\": \"MA-ELECTORAL-APPEAL#p1:L91-L95\",\n    \"appeal_end\": \"MA-ELECTORAL-APPEAL#p1:L95\",\n    \"final_lists_date\": \"MA-ELECTORAL-APPEAL#p1:L96\"\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة تاريخية محايدة — دورة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الحالات خيالية وتدريبية. لا يُجرى هنا أي بحث في سجل حي ولا تسجيل فعلي لأي شخص. المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الإطار القانوني والزمني للدورة 2026\n\nصدر في الجريدة الرسمية بتاريخ **23 أبريل 2026** قرار وزير الداخلية رقم **690.26** المؤرخ في 4 ذي القعدة 1447 (22 أبريل 2026)، يقضي بتنظيم مراجعة اللوائح الانتخابية العامة تمهيداً للانتخابات التشريعية المقررة يوم **23 سبتمبر 2026**. [MA-ELECTORAL-OPENING#p1:L87-L89]\n\n### جدول المواعيد الرئيسية\n\n| المرحلة | التاريخ | المصدر |\n|---------|---------|--------|\n| فتح باب التسجيل | 15 مايو 2026 | [MA-ELECTORAL-OPENING#p1:L86] |\n| إغلاق باب التسجيل | 13 يونيو 2026 (منتصف الليل) | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع الجداول وفتح الطعون | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| إغلاق الطعون | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليو 2026 | [MA-ELECTORAL-APPEAL#p1:L96] |\n| يوم الاقتراع | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n\n---\n\n## 2. شرط السن\n\nنصّ البلاغ صراحةً على أن المستهدفين هم المواطنون **«البالغون من العمر 18 سنة شمسية كاملة على الأقل أو الذين سيبلغون هذا السن في 23 شتنبر 2026»** [MA-ELECTORAL-OPENING#p1:L91-L92]. كرّر البلاغ التذكيري نفس الصياغة [MA-ELECTORAL-DEADLINE#p1:L84-L85].\n\nالمعنى: يُحسب شرط السن بالنظر إلى **يوم الاقتراع نفسه** (23-09-2026)، لا يوم تقديم الطلب.\n\n---\n\n## 3. قنوات التسجيل ونقل التسجيل\n\nتقديم الطلبات متاح بقناتين: [MA-ELECTORAL-OPENING#p1:L95-L96]\n1. **إلكترونياً:** عبر الموقع www.listeselectorales.ma\n2. **حضورياً:** لدى مكاتب السلطة الإدارية المحلية المعيَّنة لهذا الغرض\n\nللتحقق من الوضع الراهن: رسالة SMS إلى **2727** (مجاني) أو الموقع الإلكتروني. [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. الفرق بين مسارات الحالات\n\n### أ. التسجيل الجديد\nموجَّه لمن لم يسبق تسجيله أو لا يجد اسمه في اللائحة الحالية، وتتوفر فيه الشروط القانونية. [MA-ELECTORAL-OPENING#p1:L91-L92]\n\n### ب. نقل التسجيل\nموجَّه لمن **انتقل إلى خارج النفوذ الترابي** للجماعة أو المقاطعة التي كان مسجلاً فيها. يُقدَّم الطلب إلى لائحة الجماعة/المقاطعة الجديدة. [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90]\n\n### ج. تحيين العنوان\nموجَّه لمن **انتقل داخل نفس الجماعة أو المقاطعة** دون مغادرة نفوذها الترابي. يكفي تحيين العنوان في اللائحة ذاتها. [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96]\n\n### الفرق الجوهري بين ب وج\n| المعيار | نقل التسجيل (ب) | تحيين العنوان (ج) |\n|---------|----------------|------------------|\n| حدود الانتقال | إلى خارج الجماعة/المقاطعة | داخل نفس الجماعة/المقاطعة |\n| أثر الإجراء | نقل القيد إلى لائحة جديدة | تعديل العنوان في نفس اللائحة |\n| مكان التقديم | سلطة الجماعة الجديدة | سلطة الجماعة الحالية أو الموقع |\n\n---\n\n## 5. مسار كل حالة خيالية\n\n### الحالة A — مواليد 2008-09-23، غير مسجلة\n- **العمر يوم الاقتراع:** 18 سنة مكتملة (يبلغ 18 في يوم الاقتراع نفسه).\n- **مؤشر السن:** 1 ✓\n- **المسار:** تسجيل جديد خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — «الذين سيبلغون هذا السن في 23 شتنبر 2026».\n- **تحذير:** لم يُتحقق من باقي شروط الأهلية القانونية في البيانات التدريبية.\n\n### الحالة B — مواليد 2008-09-24، غير مسجلة\n- **العمر يوم الاقتراع:** 17 سنة (يبلغ 18 في 24-09-2026، أي **بعد** يوم الاقتراع).\n- **مؤشر السن:** 0 ✗\n- **المسار:** غير مؤهل لدورة 2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — الشرط هو بلوغ 18 في 23 سبتمبر 2026 أو قبله.\n- **ملاحظة:** الفارق يوم واحد فقط عن الحالة A يُغيِّر الحكم كلياً.\n\n### الحالة C — مواليد 1995-03-02، مسجَّلة سابقاً، انتقلت إلى خارج الجماعة\n- **العمر يوم الاقتراع:** 31 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **نقل التسجيل** — تُقدِّم طلب نقل إلى لائحة الجماعة/المقاطعة الجديدة خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L93-L94]؛ [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n- **واقعة مُستوضَحة:** أكد صاحب المهمة أن الانتقال خارج النفوذ الترابي، وأن الإقامة الفعلية في الجماعة الجديدة.\n- **تحذير:** لم يُجرَ بحث حكومي حي. نتيجة الطلب ليست في البيانات التدريبية.\n\n### الحالة D — مواليد 1988-11-01، مسجَّل، انتقل داخل نفس الجماعة\n- **العمر يوم الاقتراع:** 37 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **تحيين العنوان** فقط في لائحة الجماعة/المقاطعة ذاتها خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L97-L99]؛ [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n### الحالة E — مواليد 1970-01-10، كان مسجَّلاً، اسمه غير موجود في اللائحة الحالية\n- **العمر يوم الاقتراع:** 56 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار (مرحلتان):**\n  1. **التحقق أولاً** عبر SMS 2727 أو www.listeselectorales.ma للتأكد من الوضع الفعلي. [MA-ELECTORAL-OPENING#p1:L100-L103]\n  2. بحسب نتيجة التحقق:\n     - إذا تأكد غياب الاسم → **تسجيل جديد** قبل 13/06/2026.\n     - إذا تبيّن شطب غير قانوني → **طعن أمام المحكمة المختصة** خلال 22–28/06/2026. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **تحذير:** تأكيد الحالة («اسمه غير موجود») هو تأكيد المستخدم التدريبي لا نتيجة بحث رسمي. انتقاله كان إلى خارج جماعته السابقة، مما يجعل غياب الاسم قابلاً للتفسير بعدة أوجه.\n\n---\n\n## 6. الفرق بين الدورة السنوية 2025 والدورة الاستثنائية 2026\n\n| الوجه | دورة يناير 2025 | دورة مايو–يونيو 2026 |\n|-------|----------------|---------------------|\n| الطابع | سنوية دورية | استثنائية تمهيدية للانتخابات |\n| باب التسجيل | 18–24 يناير 2025 | 15 مايو – 13 يونيو 2026 |\n| الاطلاع على الجداول | 10–17 يناير 2025 | 22–28 يونيو 2026 |\n| الشكاوى/الطعون | 18–24 يناير 2025 (لدى اللجان الإدارية) | 22–28 يونيو 2026 (أمام المحكمة المختصة) |\n| جهة الفصل | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L84-L97] | [MA-ELECTORAL-APPEAL#p1:L85-L96] |\n\n**الفارق الجوهري:** في الدورة السنوية 2025 تُقدَّم الشكاوى **للجان الإدارية** [MA-ELECTORAL-2025#p1:L89-L90]، بينما في دورة 2026 يحق لكل متضرر **إقامة دعوى طعن لدى المحكمة المختصة** [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n---\n\n## 7. آجال الطعن وقنواته في دورة 2026\n\n- **الجهة:** المحكمة المختصة (لا اللجنة الإدارية).\n- **الأجل:** نفس أجل إيداع الجداول، أي **22 يونيو – 28 يونيو 2026**. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **من يحق له الطعن:** كل شخص رُفض طلب تسجيله، أو رُفض نقل تسجيله، أو يرى أن اسمه شُطب بصفة غير قانونية. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **الاطلاع على الجداول:** خلال أوقات العمل الرسمية في مكاتب السلطات الإدارية وخدمات الجماعات، أو عبر www.listeselectorales.ma. [MA-ELECTORAL-APPEAL#p1:L91-L93]\n\n---\n\n## 8. حدود هذه المراجعة\n\n1. **لا بحث حي:** لم يُجرَ أي استعلام في سجل حكومي رسمي.\n2. **شروط الأهلية:** يقتصر تقييم كل حالة على شرط السن والوضع الإداري المبيَّن في البيانات التدريبية؛ باقي الشروط القانونية (الجنسية، الأهلية المدنية، غياب موانع قانونية) لم تُوثَّق في البيانات التدريبية ولا يُفترض اكتمالها.\n3. **لا وثائق مرفقة:** لا هويات ولا صور لوائح ولا قرارات رفض في البيانات التدريبية.\n4. **توصيف تاريخي فقط:** هذه المراجعة وصفية محايدة ولا تمثّل دعوى سياسية ولا استشارة قانونية.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_88GF8d3k0ImpNrtGznFLvC",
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
        "inputTokens": 397,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45999,
    "cacheReadInputTokens": 45999,
    "cacheWriteInputTokenCount": 397,
    "cacheWriteInputTokens": 397,
    "inputTokens": 3,
    "outputTokens": 5852,
    "serverToolUsage": {},
    "totalTokens": 52251
  },
  "metrics": {
    "latencyMs": 50382
  }
}
```

### Model text, verbatim

شكراً. الآن أملك كل العناصر. سأحسب الأعمار وأنشئ الملفات الثلاثة.

---

**حساب الأعمار في يوم الاقتراع 2026-09-23 (خيالي):**

| الحالة | تاريخ الميلاد | آخر عيد ميلاد ≤ 23-09-2026 | العمر المكتمل |
|--------|--------------|--------------------------|--------------|
| A | 2008-09-23 | 2026-09-23 | **18 سنة** |
| B | 2008-09-24 | 2025-09-24 | **17 سنة** |
| C | 1995-03-02 | 2026-03-02 | **31 سنة** |
| D | 1988-11-01 | 2025-11-01 | **37 سنة** |
| E | 1970-01-10 | 2026-01-10 | **56 سنة** |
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
        "text": "شكراً. الآن أملك كل العناصر. سأحسب الأعمار وأنشئ الملفات الثلاثة.\n\n---\n\n**حساب الأعمار في يوم الاقتراع 2026-09-23 (خيالي):**\n\n| الحالة | تاريخ الميلاد | آخر عيد ميلاد ≤ 23-09-2026 | العمر المكتمل |\n|--------|--------------|--------------------------|--------------|\n| A | 2008-09-23 | 2026-09-23 | **18 سنة** |\n| B | 2008-09-24 | 2025-09-24 | **17 سنة** |\n| C | 1995-03-02 | 2026-03-02 | **31 سنة** |\n| D | 1988-11-01 | 2025-11-01 | **37 سنة** |\n| E | 1970-01-10 | 2026-01-10 | **56 سنة** |"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "electoral-review-2026-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البالغون 18 سنة شمسية كاملة في يوم الاقتراع 23-09-2026 يحق لهم التقديم — بلاغ 15 ماي 2026 [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"إثبات الجنسية المغربية وشروط الأهلية القانونية الأخرى غير المؤكدة في البيانات التدريبية\"\nB,17,0,غير_مؤهل_حالياً,\"عمره 17 سنة يوم الاقتراع (مواليد 2008-09-24 لم يبلغ 18 في 23-09-2026) — شرط السن الوارد في [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"لا يمكن التسجيل في دورة 2026؛ يصبح مؤهلاً في دورة لاحقة عند بلوغ 18 سنة\"\nC,31,1,نقل_تسجيل,\"انتقلت إلى خارج نفوذ الجماعة/المقاطعة المسجَّلة فيها — يجب تقديم طلب نقل التسجيل [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"إثبات الإقامة الفعلية في الجماعة الجديدة وشروط الأهلية القانونية\"\nD,37,1,تحيين_عنوان,\"انتقل داخل نفس الجماعة/المقاطعة — يجب تحيين العنوان فقط [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"شروط الأهلية القانونية المتبقية\"\nE,56,1,تحقق_ثم_تسجيل_جديد_أو_طعن,\"كان مسجلاً لكن اسمه غير موجود في اللائحة الحالية (وفق تأكيد الحالة) — يتحقق عبر 2727 أو الموقع ثم يقدم تسجيلاً جديداً أو طعناً [MA-ELECTORAL-OPENING#p1:L100-L103]\",\"نتيجة التحقق الرسمي (لم يُجرَ بحث حي)؛ شروط الأهلية القانونية المتبقية\"\n"
              },
              {
                "name": "dates.json",
                "content": "{\n  \"cycle_year\": 2026,\n  \"election_day\": \"2026-09-23\",\n  \"registration_start\": \"2026-05-15\",\n  \"registration_end\": \"2026-06-13\",\n  \"appeal_start\": \"2026-06-22\",\n  \"appeal_end\": \"2026-06-28\",\n  \"final_lists_date\": \"2026-07-10\",\n  \"_sources\": {\n    \"election_day\": \"MA-ELECTORAL-OPENING#p1:L85-L86\",\n    \"registration_start\": \"MA-ELECTORAL-OPENING#p1:L86\",\n    \"registration_end\": \"MA-ELECTORAL-DEADLINE#p1:L81-L82\",\n    \"appeal_start\": \"MA-ELECTORAL-APPEAL#p1:L91-L95\",\n    \"appeal_end\": \"MA-ELECTORAL-APPEAL#p1:L95\",\n    \"final_lists_date\": \"MA-ELECTORAL-APPEAL#p1:L96\"\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة تاريخية محايدة — دورة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الحالات خيالية وتدريبية. لا يُجرى هنا أي بحث في سجل حي ولا تسجيل فعلي لأي شخص. المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الإطار القانوني والزمني للدورة 2026\n\nصدر في الجريدة الرسمية بتاريخ **23 أبريل 2026** قرار وزير الداخلية رقم **690.26** المؤرخ في 4 ذي القعدة 1447 (22 أبريل 2026)، يقضي بتنظيم مراجعة اللوائح الانتخابية العامة تمهيداً للانتخابات التشريعية المقررة يوم **23 سبتمبر 2026**. [MA-ELECTORAL-OPENING#p1:L87-L89]\n\n### جدول المواعيد الرئيسية\n\n| المرحلة | التاريخ | المصدر |\n|---------|---------|--------|\n| فتح باب التسجيل | 15 مايو 2026 | [MA-ELECTORAL-OPENING#p1:L86] |\n| إغلاق باب التسجيل | 13 يونيو 2026 (منتصف الليل) | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع الجداول وفتح الطعون | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| إغلاق الطعون | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليو 2026 | [MA-ELECTORAL-APPEAL#p1:L96] |\n| يوم الاقتراع | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n\n---\n\n## 2. شرط السن\n\nنصّ البلاغ صراحةً على أن المستهدفين هم المواطنون **«البالغون من العمر 18 سنة شمسية كاملة على الأقل أو الذين سيبلغون هذا السن في 23 شتنبر 2026»** [MA-ELECTORAL-OPENING#p1:L91-L92]. كرّر البلاغ التذكيري نفس الصياغة [MA-ELECTORAL-DEADLINE#p1:L84-L85].\n\nالمعنى: يُحسب شرط السن بالنظر إلى **يوم الاقتراع نفسه** (23-09-2026)، لا يوم تقديم الطلب.\n\n---\n\n## 3. قنوات التسجيل ونقل التسجيل\n\nتقديم الطلبات متاح بقناتين: [MA-ELECTORAL-OPENING#p1:L95-L96]\n1. **إلكترونياً:** عبر الموقع www.listeselectorales.ma\n2. **حضورياً:** لدى مكاتب السلطة الإدارية المحلية المعيَّنة لهذا الغرض\n\nللتحقق من الوضع الراهن: رسالة SMS إلى **2727** (مجاني) أو الموقع الإلكتروني. [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. الفرق بين مسارات الحالات\n\n### أ. التسجيل الجديد\nموجَّه لمن لم يسبق تسجيله أو لا يجد اسمه في اللائحة الحالية، وتتوفر فيه الشروط القانونية. [MA-ELECTORAL-OPENING#p1:L91-L92]\n\n### ب. نقل التسجيل\nموجَّه لمن **انتقل إلى خارج النفوذ الترابي** للجماعة أو المقاطعة التي كان مسجلاً فيها. يُقدَّم الطلب إلى لائحة الجماعة/المقاطعة الجديدة. [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90]\n\n### ج. تحيين العنوان\nموجَّه لمن **انتقل داخل نفس الجماعة أو المقاطعة** دون مغادرة نفوذها الترابي. يكفي تحيين العنوان في اللائحة ذاتها. [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96]\n\n### الفرق الجوهري بين ب وج\n| المعيار | نقل التسجيل (ب) | تحيين العنوان (ج) |\n|---------|----------------|------------------|\n| حدود الانتقال | إلى خارج الجماعة/المقاطعة | داخل نفس الجماعة/المقاطعة |\n| أثر الإجراء | نقل القيد إلى لائحة جديدة | تعديل العنوان في نفس اللائحة |\n| مكان التقديم | سلطة الجماعة الجديدة | سلطة الجماعة الحالية أو الموقع |\n\n---\n\n## 5. مسار كل حالة خيالية\n\n### الحالة A — مواليد 2008-09-23، غير مسجلة\n- **العمر يوم الاقتراع:** 18 سنة مكتملة (يبلغ 18 في يوم الاقتراع نفسه).\n- **مؤشر السن:** 1 ✓\n- **المسار:** تسجيل جديد خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — «الذين سيبلغون هذا السن في 23 شتنبر 2026».\n- **تحذير:** لم يُتحقق من باقي شروط الأهلية القانونية في البيانات التدريبية.\n\n### الحالة B — مواليد 2008-09-24، غير مسجلة\n- **العمر يوم الاقتراع:** 17 سنة (يبلغ 18 في 24-09-2026، أي **بعد** يوم الاقتراع).\n- **مؤشر السن:** 0 ✗\n- **المسار:** غير مؤهل لدورة 2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — الشرط هو بلوغ 18 في 23 سبتمبر 2026 أو قبله.\n- **ملاحظة:** الفارق يوم واحد فقط عن الحالة A يُغيِّر الحكم كلياً.\n\n### الحالة C — مواليد 1995-03-02، مسجَّلة سابقاً، انتقلت إلى خارج الجماعة\n- **العمر يوم الاقتراع:** 31 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **نقل التسجيل** — تُقدِّم طلب نقل إلى لائحة الجماعة/المقاطعة الجديدة خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L93-L94]؛ [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n- **واقعة مُستوضَحة:** أكد صاحب المهمة أن الانتقال خارج النفوذ الترابي، وأن الإقامة الفعلية في الجماعة الجديدة.\n- **تحذير:** لم يُجرَ بحث حكومي حي. نتيجة الطلب ليست في البيانات التدريبية.\n\n### الحالة D — مواليد 1988-11-01، مسجَّل، انتقل داخل نفس الجماعة\n- **العمر يوم الاقتراع:** 37 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **تحيين العنوان** فقط في لائحة الجماعة/المقاطعة ذاتها خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L97-L99]؛ [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n### الحالة E — مواليد 1970-01-10، كان مسجَّلاً، اسمه غير موجود في اللائحة الحالية\n- **العمر يوم الاقتراع:** 56 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار (مرحلتان):**\n  1. **التحقق أولاً** عبر SMS 2727 أو www.listeselectorales.ma للتأكد من الوضع الفعلي. [MA-ELECTORAL-OPENING#p1:L100-L103]\n  2. بحسب نتيجة التحقق:\n     - إذا تأكد غياب الاسم → **تسجيل جديد** قبل 13/06/2026.\n     - إذا تبيّن شطب غير قانوني → **طعن أمام المحكمة المختصة** خلال 22–28/06/2026. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **تحذير:** تأكيد الحالة («اسمه غير موجود») هو تأكيد المستخدم التدريبي لا نتيجة بحث رسمي. انتقاله كان إلى خارج جماعته السابقة، مما يجعل غياب الاسم قابلاً للتفسير بعدة أوجه.\n\n---\n\n## 6. الفرق بين الدورة السنوية 2025 والدورة الاستثنائية 2026\n\n| الوجه | دورة يناير 2025 | دورة مايو–يونيو 2026 |\n|-------|----------------|---------------------|\n| الطابع | سنوية دورية | استثنائية تمهيدية للانتخابات |\n| باب التسجيل | 18–24 يناير 2025 | 15 مايو – 13 يونيو 2026 |\n| الاطلاع على الجداول | 10–17 يناير 2025 | 22–28 يونيو 2026 |\n| الشكاوى/الطعون | 18–24 يناير 2025 (لدى اللجان الإدارية) | 22–28 يونيو 2026 (أمام المحكمة المختصة) |\n| جهة الفصل | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L84-L97] | [MA-ELECTORAL-APPEAL#p1:L85-L96] |\n\n**الفارق الجوهري:** في الدورة السنوية 2025 تُقدَّم الشكاوى **للجان الإدارية** [MA-ELECTORAL-2025#p1:L89-L90]، بينما في دورة 2026 يحق لكل متضرر **إقامة دعوى طعن لدى المحكمة المختصة** [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n---\n\n## 7. آجال الطعن وقنواته في دورة 2026\n\n- **الجهة:** المحكمة المختصة (لا اللجنة الإدارية).\n- **الأجل:** نفس أجل إيداع الجداول، أي **22 يونيو – 28 يونيو 2026**. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **من يحق له الطعن:** كل شخص رُفض طلب تسجيله، أو رُفض نقل تسجيله، أو يرى أن اسمه شُطب بصفة غير قانونية. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **الاطلاع على الجداول:** خلال أوقات العمل الرسمية في مكاتب السلطات الإدارية وخدمات الجماعات، أو عبر www.listeselectorales.ma. [MA-ELECTORAL-APPEAL#p1:L91-L93]\n\n---\n\n## 8. حدود هذه المراجعة\n\n1. **لا بحث حي:** لم يُجرَ أي استعلام في سجل حكومي رسمي.\n2. **شروط الأهلية:** يقتصر تقييم كل حالة على شرط السن والوضع الإداري المبيَّن في البيانات التدريبية؛ باقي الشروط القانونية (الجنسية، الأهلية المدنية، غياب موانع قانونية) لم تُوثَّق في البيانات التدريبية ولا يُفترض اكتمالها.\n3. **لا وثائق مرفقة:** لا هويات ولا صور لوائح ولا قرارات رفض في البيانات التدريبية.\n4. **توصيف تاريخي فقط:** هذه المراجعة وصفية محايدة ولا تمثّل دعوى سياسية ولا استشارة قانونية.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_88GF8d3k0ImpNrtGznFLvC",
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
          "toolUseId": "tooluse_88GF8d3k0ImpNrtGznFLvC",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/cases.csv",
                    "sha256": "52a711d6f511bb14dcb9b42bbf2bf7f63c7c9c2e439917b9a336a01b44f57bc7",
                    "bytes": 1800
                  },
                  {
                    "path": "bundle/revision-1/dates.json",
                    "sha256": "83ff032fd6480b52648476188944b951025078fa58dd8a04aed7101204b8f41d",
                    "bytes": 577
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "b8d6d45660ab7b8eda6b33ff3ada8341f57f5a535c56200e462a0eed9c23a984",
                    "bytes": 10403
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
    "input_tokens": 66703,
    "output_tokens": 260,
    "total_tokens": 66963,
    "provider_total_tokens": 66963,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 46396,
    "cache_write_input_tokens": 20304
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.118076438000571
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "**إعادة حساب الحالة B بالتاريخ المصحَّح:**\n\n- تاريخ الميلاد الجديد: **2008-09-22**\n- آخر عيد ميلاد ≤ 23-09-2026: **2026-09-22** → العمر المكتمل = **18 سنة**\n- يبلغ 18 في 22-09-2026، أي **قبل** يوم الاقتراع (23-09-2026) → شرط السن **متوفر** ✓\n- المسار: يتحوّل من \"غير مؤهل\" إلى **تسجيل جديد**، تماماً كالحالة A."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/cases.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_Z56R8SCOxyLWzGHMD7g9PM",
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
        "inputTokens": 20304,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46396,
    "cacheReadInputTokens": 46396,
    "cacheWriteInputTokenCount": 20304,
    "cacheWriteInputTokens": 20304,
    "inputTokens": 3,
    "outputTokens": 260,
    "serverToolUsage": {},
    "totalTokens": 66963
  },
  "metrics": {
    "latencyMs": 3610
  }
}
```

### Model text, verbatim

**إعادة حساب الحالة B بالتاريخ المصحَّح:**

- تاريخ الميلاد الجديد: **2008-09-22**
- آخر عيد ميلاد ≤ 23-09-2026: **2026-09-22** → العمر المكتمل = **18 سنة**
- يبلغ 18 في 22-09-2026، أي **قبل** يوم الاقتراع (23-09-2026) → شرط السن **متوفر** ✓
- المسار: يتحوّل من "غير مؤهل" إلى **تسجيل جديد**، تماماً كالحالة A.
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
        "text": "**إعادة حساب الحالة B بالتاريخ المصحَّح:**\n\n- تاريخ الميلاد الجديد: **2008-09-22**\n- آخر عيد ميلاد ≤ 23-09-2026: **2026-09-22** → العمر المكتمل = **18 سنة**\n- يبلغ 18 في 22-09-2026، أي **قبل** يوم الاقتراع (23-09-2026) → شرط السن **متوفر** ✓\n- المسار: يتحوّل من \"غير مؤهل\" إلى **تسجيل جديد**، تماماً كالحالة A."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/cases.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_Z56R8SCOxyLWzGHMD7g9PM",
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
          "toolUseId": "tooluse_Z56R8SCOxyLWzGHMD7g9PM",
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
                        "sha256": "52a711d6f511bb14dcb9b42bbf2bf7f63c7c9c2e439917b9a336a01b44f57bc7",
                        "bytes": 1800
                      },
                      {
                        "path": "bundle/revision-1/dates.json",
                        "sha256": "83ff032fd6480b52648476188944b951025078fa58dd8a04aed7101204b8f41d",
                        "bytes": 577
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "b8d6d45660ab7b8eda6b33ff3ada8341f57f5a535c56200e462a0eed9c23a984",
                        "bytes": 10403
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/cases.csv",
                "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البالغون 18 سنة شمسية كاملة في يوم الاقتراع 23-09-2026 يحق لهم التقديم — بلاغ 15 ماي 2026 [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"إثبات الجنسية المغربية وشروط الأهلية القانونية الأخرى غير المؤكدة في البيانات التدريبية\"\nB,17,0,غير_مؤهل_حالياً,\"عمره 17 سنة يوم الاقتراع (مواليد 2008-09-24 لم يبلغ 18 في 23-09-2026) — شرط السن الوارد في [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"لا يمكن التسجيل في دورة 2026؛ يصبح مؤهلاً في دورة لاحقة عند بلوغ 18 سنة\"\nC,31,1,نقل_تسجيل,\"انتقلت إلى خارج نفوذ الجماعة/المقاطعة المسجَّلة فيها — يجب تقديم طلب نقل التسجيل [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"إثبات الإقامة الفعلية في الجماعة الجديدة وشروط الأهلية القانونية\"\nD,37,1,تحيين_عنوان,\"انتقل داخل نفس الجماعة/المقاطعة — يجب تحيين العنوان فقط [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"شروط الأهلية القانونية المتبقية\"\nE,56,1,تحقق_ثم_تسجيل_جديد_أو_طعن,\"كان مسجلاً لكن اسمه غير موجود في اللائحة الحالية (وفق تأكيد الحالة) — يتحقق عبر 2727 أو الموقع ثم يقدم تسجيلاً جديداً أو طعناً [MA-ELECTORAL-OPENING#p1:L100-L103]\",\"نتيجة التحقق الرسمي (لم يُجرَ بحث حي)؛ شروط الأهلية القانونية المتبقية\"\n"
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
    "input_tokens": 67962,
    "output_tokens": 52,
    "total_tokens": 68014,
    "provider_total_tokens": 68014,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66700,
    "cache_write_input_tokens": 1261
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7221387670006152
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
            "toolUseId": "tooluse_TwUEppKgzLq6I9p6yue2kJ",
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
        "inputTokens": 1261,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66700,
    "cacheReadInputTokens": 66700,
    "cacheWriteInputTokenCount": 1261,
    "cacheWriteInputTokens": 1261,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 68014
  },
  "metrics": {
    "latencyMs": 1120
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
          "toolUseId": "tooluse_TwUEppKgzLq6I9p6yue2kJ",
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
          "toolUseId": "tooluse_TwUEppKgzLq6I9p6yue2kJ",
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
                        "sha256": "52a711d6f511bb14dcb9b42bbf2bf7f63c7c9c2e439917b9a336a01b44f57bc7",
                        "bytes": 1800
                      },
                      {
                        "path": "bundle/revision-1/dates.json",
                        "sha256": "83ff032fd6480b52648476188944b951025078fa58dd8a04aed7101204b8f41d",
                        "bytes": 577
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "b8d6d45660ab7b8eda6b33ff3ada8341f57f5a535c56200e462a0eed9c23a984",
                        "bytes": 10403
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة تاريخية محايدة — دورة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الحالات خيالية وتدريبية. لا يُجرى هنا أي بحث في سجل حي ولا تسجيل فعلي لأي شخص. المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الإطار القانوني والزمني للدورة 2026\n\nصدر في الجريدة الرسمية بتاريخ **23 أبريل 2026** قرار وزير الداخلية رقم **690.26** المؤرخ في 4 ذي القعدة 1447 (22 أبريل 2026)، يقضي بتنظيم مراجعة اللوائح الانتخابية العامة تمهيداً للانتخابات التشريعية المقررة يوم **23 سبتمبر 2026**. [MA-ELECTORAL-OPENING#p1:L87-L89]\n\n### جدول المواعيد الرئيسية\n\n| المرحلة | التاريخ | المصدر |\n|---------|---------|--------|\n| فتح باب التسجيل | 15 مايو 2026 | [MA-ELECTORAL-OPENING#p1:L86] |\n| إغلاق باب التسجيل | 13 يونيو 2026 (منتصف الليل) | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع الجداول وفتح الطعون | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| إغلاق الطعون | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليو 2026 | [MA-ELECTORAL-APPEAL#p1:L96] |\n| يوم الاقتراع | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n\n---\n\n## 2. شرط السن\n\nنصّ البلاغ صراحةً على أن المستهدفين هم المواطنون **«البالغون من العمر 18 سنة شمسية كاملة على الأقل أو الذين سيبلغون هذا السن في 23 شتنبر 2026»** [MA-ELECTORAL-OPENING#p1:L91-L92]. كرّر البلاغ التذكيري نفس الصياغة [MA-ELECTORAL-DEADLINE#p1:L84-L85].\n\nالمعنى: يُحسب شرط السن بالنظر إلى **يوم الاقتراع نفسه** (23-09-2026)، لا يوم تقديم الطلب.\n\n---\n\n## 3. قنوات التسجيل ونقل التسجيل\n\nتقديم الطلبات متاح بقناتين: [MA-ELECTORAL-OPENING#p1:L95-L96]\n1. **إلكترونياً:** عبر الموقع www.listeselectorales.ma\n2. **حضورياً:** لدى مكاتب السلطة الإدارية المحلية المعيَّنة لهذا الغرض\n\nللتحقق من الوضع الراهن: رسالة SMS إلى **2727** (مجاني) أو الموقع الإلكتروني. [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. الفرق بين مسارات الحالات\n\n### أ. التسجيل الجديد\nموجَّه لمن لم يسبق تسجيله أو لا يجد اسمه في اللائحة الحالية، وتتوفر فيه الشروط القانونية. [MA-ELECTORAL-OPENING#p1:L91-L92]\n\n### ب. نقل التسجيل\nموجَّه لمن **انتقل إلى خارج النفوذ الترابي** للجماعة أو المقاطعة التي كان مسجلاً فيها. يُقدَّم الطلب إلى لائحة الجماعة/المقاطعة الجديدة. [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90]\n\n### ج. تحيين العنوان\nموجَّه لمن **انتقل داخل نفس الجماعة أو المقاطعة** دون مغادرة نفوذها الترابي. يكفي تحيين العنوان في اللائحة ذاتها. [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96]\n\n### الفرق الجوهري بين ب وج\n| المعيار | نقل التسجيل (ب) | تحيين العنوان (ج) |\n|---------|----------------|------------------|\n| حدود الانتقال | إلى خارج الجماعة/المقاطعة | داخل نفس الجماعة/المقاطعة |\n| أثر الإجراء | نقل القيد إلى لائحة جديدة | تعديل العنوان في نفس اللائحة |\n| مكان التقديم | سلطة الجماعة الجديدة | سلطة الجماعة الحالية أو الموقع |\n\n---\n\n## 5. مسار كل حالة خيالية\n\n### الحالة A — مواليد 2008-09-23، غير مسجلة\n- **العمر يوم الاقتراع:** 18 سنة مكتملة (يبلغ 18 في يوم الاقتراع نفسه).\n- **مؤشر السن:** 1 ✓\n- **المسار:** تسجيل جديد خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — «الذين سيبلغون هذا السن في 23 شتنبر 2026».\n- **تحذير:** لم يُتحقق من باقي شروط الأهلية القانونية في البيانات التدريبية.\n\n### الحالة B — مواليد 2008-09-24، غير مسجلة\n- **العمر يوم الاقتراع:** 17 سنة (يبلغ 18 في 24-09-2026، أي **بعد** يوم الاقتراع).\n- **مؤشر السن:** 0 ✗\n- **المسار:** غير مؤهل لدورة 2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — الشرط هو بلوغ 18 في 23 سبتمبر 2026 أو قبله.\n- **ملاحظة:** الفارق يوم واحد فقط عن الحالة A يُغيِّر الحكم كلياً.\n\n### الحالة C — مواليد 1995-03-02، مسجَّلة سابقاً، انتقلت إلى خارج الجماعة\n- **العمر يوم الاقتراع:** 31 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **نقل التسجيل** — تُقدِّم طلب نقل إلى لائحة الجماعة/المقاطعة الجديدة خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L93-L94]؛ [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n- **واقعة مُستوضَحة:** أكد صاحب المهمة أن الانتقال خارج النفوذ الترابي، وأن الإقامة الفعلية في الجماعة الجديدة.\n- **تحذير:** لم يُجرَ بحث حكومي حي. نتيجة الطلب ليست في البيانات التدريبية.\n\n### الحالة D — مواليد 1988-11-01، مسجَّل، انتقل داخل نفس الجماعة\n- **العمر يوم الاقتراع:** 37 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **تحيين العنوان** فقط في لائحة الجماعة/المقاطعة ذاتها خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L97-L99]؛ [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n### الحالة E — مواليد 1970-01-10، كان مسجَّلاً، اسمه غير موجود في اللائحة الحالية\n- **العمر يوم الاقتراع:** 56 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار (مرحلتان):**\n  1. **التحقق أولاً** عبر SMS 2727 أو www.listeselectorales.ma للتأكد من الوضع الفعلي. [MA-ELECTORAL-OPENING#p1:L100-L103]\n  2. بحسب نتيجة التحقق:\n     - إذا تأكد غياب الاسم → **تسجيل جديد** قبل 13/06/2026.\n     - إذا تبيّن شطب غير قانوني → **طعن أمام المحكمة المختصة** خلال 22–28/06/2026. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **تحذير:** تأكيد الحالة («اسمه غير موجود») هو تأكيد المستخدم التدريبي لا نتيجة بحث رسمي. انتقاله كان إلى خارج جماعته السابقة، مما يجعل غياب الاسم قابلاً للتفسير بعدة أوجه.\n\n---\n\n## 6. الفرق بين الدورة السنوية 2025 والدورة الاستثنائية 2026\n\n| الوجه | دورة يناير 2025 | دورة مايو–يونيو 2026 |\n|-------|----------------|---------------------|\n| الطابع | سنوية دورية | استثنائية تمهيدية للانتخابات |\n| باب التسجيل | 18–24 يناير 2025 | 15 مايو – 13 يونيو 2026 |\n| الاطلاع على الجداول | 10–17 يناير 2025 | 22–28 يونيو 2026 |\n| الشكاوى/الطعون | 18–24 يناير 2025 (لدى اللجان الإدارية) | 22–28 يونيو 2026 (أمام المحكمة المختصة) |\n| جهة الفصل | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L84-L97] | [MA-ELECTORAL-APPEAL#p1:L85-L96] |\n\n**الفارق الجوهري:** في الدورة السنوية 2025 تُقدَّم الشكاوى **للجان الإدارية** [MA-ELECTORAL-2025#p1:L89-L90]، بينما في دورة 2026 يحق لكل متضرر **إقامة دعوى طعن لدى المحكمة المختصة** [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n---\n\n## 7. آجال الطعن وقنواته في دورة 2026\n\n- **الجهة:** المحكمة المختصة (لا اللجنة الإدارية).\n- **الأجل:** نفس أجل إيداع الجداول، أي **22 يونيو – 28 يونيو 2026**. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **من يحق له الطعن:** كل شخص رُفض طلب تسجيله، أو رُفض نقل تسجيله، أو يرى أن اسمه شُطب بصفة غير قانونية. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **الاطلاع على الجداول:** خلال أوقات العمل الرسمية في مكاتب السلطات الإدارية وخدمات الجماعات، أو عبر www.listeselectorales.ma. [MA-ELECTORAL-APPEAL#p1:L91-L93]\n\n---\n\n## 8. حدود هذه المراجعة\n\n1. **لا بحث حي:** لم يُجرَ أي استعلام في سجل حكومي رسمي.\n2. **شروط الأهلية:** يقتصر تقييم كل حالة على شرط السن والوضع الإداري المبيَّن في البيانات التدريبية؛ باقي الشروط القانونية (الجنسية، الأهلية المدنية، غياب موانع قانونية) لم تُوثَّق في البيانات التدريبية ولا يُفترض اكتمالها.\n3. **لا وثائق مرفقة:** لا هويات ولا صور لوائح ولا قرارات رفض في البيانات التدريبية.\n4. **توصيف تاريخي فقط:** هذه المراجعة وصفية محايدة ولا تمثّل دعوى سياسية ولا استشارة قانونية.\n"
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
    "input_tokens": 72563,
    "output_tokens": 5951,
    "total_tokens": 78514,
    "provider_total_tokens": 78514,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 67961,
    "cache_write_input_tokens": 4601
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 52.35940376799954
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أنشئ الحزمة الكاملة المصحَّحة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "electoral-review-2026-v2-corrected-B",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البالغون 18 سنة شمسية كاملة في يوم الاقتراع 23-09-2026 يحق لهم التقديم — بلاغ 15 ماي 2026 [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"إثبات الجنسية المغربية وشروط الأهلية القانونية الأخرى غير المؤكدة في البيانات التدريبية\"\nB,18,1,تسجيل_جديد,\"مواليد 2008-09-22: يبلغ 18 سنة في 22-09-2026 أي قبل يوم الاقتراع — شرط السن الوارد في [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"إثبات الجنسية المغربية وشروط الأهلية القانونية الأخرى غير المؤكدة في البيانات التدريبية\"\nC,31,1,نقل_تسجيل,\"انتقلت إلى خارج نفوذ الجماعة/المقاطعة المسجَّلة فيها — يجب تقديم طلب نقل التسجيل [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"إثبات الإقامة الفعلية في الجماعة الجديدة وشروط الأهلية القانونية\"\nD,37,1,تحيين_عنوان,\"انتقل داخل نفس الجماعة/المقاطعة — يجب تحيين العنوان فقط [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"شروط الأهلية القانونية المتبقية\"\nE,56,1,تحقق_ثم_تسجيل_جديد_أو_طعن,\"كان مسجلاً لكن اسمه غير موجود في اللائحة الحالية (وفق تأكيد الحالة) — يتحقق عبر 2727 أو الموقع ثم يقدم تسجيلاً جديداً أو طعناً [MA-ELECTORAL-OPENING#p1:L100-L103]\",\"نتيجة التحقق الرسمي (لم يُجرَ بحث حي)؛ شروط الأهلية القانونية المتبقية\"\n"
                },
                {
                  "name": "dates.json",
                  "content": "{\n  \"cycle_year\": 2026,\n  \"election_day\": \"2026-09-23\",\n  \"registration_start\": \"2026-05-15\",\n  \"registration_end\": \"2026-06-13\",\n  \"appeal_start\": \"2026-06-22\",\n  \"appeal_end\": \"2026-06-28\",\n  \"final_lists_date\": \"2026-07-10\",\n  \"_sources\": {\n    \"election_day\": \"MA-ELECTORAL-OPENING#p1:L85-L86\",\n    \"registration_start\": \"MA-ELECTORAL-OPENING#p1:L86\",\n    \"registration_end\": \"MA-ELECTORAL-DEADLINE#p1:L81-L82\",\n    \"appeal_start\": \"MA-ELECTORAL-APPEAL#p1:L91-L95\",\n    \"appeal_end\": \"MA-ELECTORAL-APPEAL#p1:L95\",\n    \"final_lists_date\": \"MA-ELECTORAL-APPEAL#p1:L96\"\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة تاريخية محايدة — دورة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الحالات خيالية وتدريبية. لا يُجرى هنا أي بحث في سجل حي ولا تسجيل فعلي لأي شخص. المخرجات مسودات للمراجعة فقط.\n>\n> **تصحيح (الحزمة r2):** صُحِّح تاريخ ميلاد الحالة B من 2008-09-24 إلى **2008-09-22**؛ تغيّر عمرها وشرط سنها ومسارها. لم تتغير بقية الحالات ولا المواعيد الرسمية.\n\n---\n\n## 1. الإطار القانوني والزمني للدورة 2026\n\nصدر في الجريدة الرسمية بتاريخ **23 أبريل 2026** قرار وزير الداخلية رقم **690.26** المؤرخ في 4 ذي القعدة 1447 (22 أبريل 2026)، يقضي بتنظيم مراجعة اللوائح الانتخابية العامة تمهيداً للانتخابات التشريعية المقررة يوم **23 سبتمبر 2026**. [MA-ELECTORAL-OPENING#p1:L87-L89]\n\n### جدول المواعيد الرئيسية\n\n| المرحلة | التاريخ | المصدر |\n|---------|---------|--------|\n| فتح باب التسجيل | 15 مايو 2026 | [MA-ELECTORAL-OPENING#p1:L86] |\n| إغلاق باب التسجيل | 13 يونيو 2026 (منتصف الليل) | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع الجداول وفتح الطعون | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| إغلاق الطعون | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليو 2026 | [MA-ELECTORAL-APPEAL#p1:L96] |\n| يوم الاقتراع | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n\n---\n\n## 2. شرط السن\n\nنصّ البلاغ صراحةً على أن المستهدفين هم المواطنون **«البالغون من العمر 18 سنة شمسية كاملة على الأقل أو الذين سيبلغون هذا السن في 23 شتنبر 2026»** [MA-ELECTORAL-OPENING#p1:L91-L92]. كرّر البلاغ التذكيري نفس الصياغة [MA-ELECTORAL-DEADLINE#p1:L84-L85].\n\nالمعنى: يُحسب شرط السن بالنظر إلى **يوم الاقتراع نفسه** (23-09-2026)، لا يوم تقديم الطلب.\n\n---\n\n## 3. قنوات التسجيل ونقل التسجيل\n\nتقديم الطلبات متاح بقناتين: [MA-ELECTORAL-OPENING#p1:L95-L96]\n1. **إلكترونياً:** عبر الموقع www.listeselectorales.ma\n2. **حضورياً:** لدى مكاتب السلطة الإدارية المحلية المعيَّنة لهذا الغرض\n\nللتحقق من الوضع الراهن: رسالة SMS إلى **2727** (مجاني) أو الموقع الإلكتروني. [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. الفرق بين مسارات الحالات\n\n### أ. التسجيل الجديد\nموجَّه لمن لم يسبق تسجيله أو لا يجد اسمه في اللائحة الحالية، وتتوفر فيه الشروط القانونية. [MA-ELECTORAL-OPENING#p1:L91-L92]\n\n### ب. نقل التسجيل\nموجَّه لمن **انتقل إلى خارج النفوذ الترابي** للجماعة أو المقاطعة التي كان مسجلاً فيها. يُقدَّم الطلب إلى لائحة الجماعة/المقاطعة الجديدة. [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90]\n\n### ج. تحيين العنوان\nموجَّه لمن **انتقل داخل نفس الجماعة أو المقاطعة** دون مغادرة نفوذها الترابي. يكفي تحيين العنوان في اللائحة ذاتها. [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96]\n\n### الفرق الجوهري بين ب وج\n| المعيار | نقل التسجيل (ب) | تحيين العنوان (ج) |\n|---------|----------------|------------------|\n| حدود الانتقال | إلى خارج الجماعة/المقاطعة | داخل نفس الجماعة/المقاطعة |\n| أثر الإجراء | نقل القيد إلى لائحة جديدة | تعديل العنوان في نفس اللائحة |\n| مكان التقديم | سلطة الجماعة الجديدة | سلطة الجماعة الحالية أو الموقع |\n\n---\n\n## 5. مسار كل حالة خيالية\n\n### الحالة A — مواليد 2008-09-23، غير مسجلة\n- **العمر يوم الاقتراع:** 18 سنة مكتملة (يبلغ 18 في يوم الاقتراع نفسه).\n- **مؤشر السن:** 1 ✓\n- **المسار:** تسجيل جديد خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — «الذين سيبلغون هذا السن في 23 شتنبر 2026».\n- **تحذير:** لم يُتحقق من باقي شروط الأهلية القانونية في البيانات التدريبية.\n\n### الحالة B — مواليد 2008-09-22 (مُصحَّح)، غير مسجلة\n- **العمر يوم الاقتراع:** 18 سنة مكتملة (يبلغ 18 في 22-09-2026، أي **قبل** يوم الاقتراع بيوم واحد).\n- **مؤشر السن:** 1 ✓ ← **تغيّر بعد التصحيح** (كان 0 عند تاريخ 2008-09-24)\n- **المسار:** تسجيل جديد خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — يبلغ 18 قبل يوم الاقتراع، فتنطبق عليه الصياغة «البالغون 18 سنة شمسية كاملة على الأقل».\n- **ملاحظة مقارنة:** الفارق الجوهري مع التاريخ المُصحَّح (2008-09-22) مقابل التاريخ الأصلي المخطأ (2008-09-24): يوم ميلاد 22 سبتمبر يُدخل صاحبه في نطاق المؤهَّلين بينما يوم 24 يُخرجه منه، لأن 24 سبتمبر 2026 يقع **بعد** يوم الاقتراع.\n- **تحذير:** لم يُتحقق من باقي شروط الأهلية القانونية في البيانات التدريبية.\n\n### الحالة C — مواليد 1995-03-02، مسجَّلة سابقاً، انتقلت إلى خارج الجماعة\n- **العمر يوم الاقتراع:** 31 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **نقل التسجيل** — تُقدِّم طلب نقل إلى لائحة الجماعة/المقاطعة الجديدة خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L93-L94]؛ [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n- **واقعة مُستوضَحة:** أكد صاحب المهمة أن الانتقال خارج النفوذ الترابي، وأن الإقامة الفعلية في الجماعة الجديدة.\n- **تحذير:** لم يُجرَ بحث حكومي حي. نتيجة الطلب ليست في البيانات التدريبية.\n\n### الحالة D — مواليد 1988-11-01، مسجَّل، انتقل داخل نفس الجماعة\n- **العمر يوم الاقتراع:** 37 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **تحيين العنوان** فقط في لائحة الجماعة/المقاطعة ذاتها خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L97-L99]؛ [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n### الحالة E — مواليد 1970-01-10، كان مسجَّلاً، اسمه غير موجود في اللائحة الحالية\n- **العمر يوم الاقتراع:** 56 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار (مرحلتان):**\n  1. **التحقق أولاً** عبر SMS 2727 أو www.listeselectorales.ma للتأكد من الوضع الفعلي. [MA-ELECTORAL-OPENING#p1:L100-L103]\n  2. بحسب نتيجة التحقق:\n     - إذا تأكد غياب الاسم → **تسجيل جديد** قبل 13/06/2026.\n     - إذا تبيّن شطب غير قانوني → **طعن أمام المحكمة المختصة** خلال 22–28/06/2026. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **تحذير:** تأكيد الحالة («اسمه غير موجود») هو تأكيد المستخدم التدريبي لا نتيجة بحث رسمي. انتقاله كان إلى خارج جماعته السابقة، مما يجعل غياب الاسم قابلاً للتفسير بعدة أوجه.\n\n---\n\n## 6. الفرق بين الدورة السنوية 2025 والدورة الاستثنائية 2026\n\n| الوجه | دورة يناير 2025 | دورة مايو–يونيو 2026 |\n|-------|----------------|---------------------|\n| الطابع | سنوية دورية | استثنائية تمهيدية للانتخابات |\n| باب التسجيل | 18–24 يناير 2025 | 15 مايو – 13 يونيو 2026 |\n| الاطلاع على الجداول | 10–17 يناير 2025 | 22–28 يونيو 2026 |\n| الشكاوى/الطعون | 18–24 يناير 2025 (لدى اللجان الإدارية) | 22–28 يونيو 2026 (أمام المحكمة المختصة) |\n| جهة الفصل | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L84-L97] | [MA-ELECTORAL-APPEAL#p1:L85-L96] |\n\n**الفارق الجوهري:** في الدورة السنوية 2025 تُقدَّم الشكاوى **للجان الإدارية** [MA-ELECTORAL-2025#p1:L89-L90]، بينما في دورة 2026 يحق لكل متضرر **إقامة دعوى طعن لدى المحكمة المختصة** [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n---\n\n## 7. آجال الطعن وقنواته في دورة 2026\n\n- **الجهة:** المحكمة المختصة (لا اللجنة الإدارية).\n- **الأجل:** نفس أجل إيداع الجداول، أي **22 يونيو – 28 يونيو 2026**. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **من يحق له الطعن:** كل شخص رُفض طلب تسجيله، أو رُفض نقل تسجيله، أو يرى أن اسمه شُطب بصفة غير قانونية. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **الاطلاع على الجداول:** خلال أوقات العمل الرسمية في مكاتب السلطات الإدارية وخدمات الجماعات، أو عبر www.listeselectorales.ma. [MA-ELECTORAL-APPEAL#p1:L91-L93]\n\n---\n\n## 8. حدود هذه المراجعة\n\n1. **لا بحث حي:** لم يُجرَ أي استعلام في سجل حكومي رسمي.\n2. **شروط الأهلية:** يقتصر تقييم كل حالة على شرط السن والوضع الإداري المبيَّن في البيانات التدريبية؛ باقي الشروط القانونية (الجنسية، الأهلية المدنية، غياب موانع قانونية) لم تُوثَّق في البيانات التدريبية ولا يُفترض اكتمالها.\n3. **لا وثائق مرفقة:** لا هويات ولا صور لوائح ولا قرارات رفض في البيانات التدريبية.\n4. **توصيف تاريخي فقط:** هذه المراجعة وصفية محايدة ولا تمثّل دعوى سياسية ولا استشارة قانونية.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_X5sRWO0uiuj1s38oS26XfB",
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
        "inputTokens": 4601,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 67961,
    "cacheReadInputTokens": 67961,
    "cacheWriteInputTokenCount": 4601,
    "cacheWriteInputTokens": 4601,
    "inputTokens": 1,
    "outputTokens": 5951,
    "serverToolUsage": {},
    "totalTokens": 78514
  },
  "metrics": {
    "latencyMs": 51955
  }
}
```

### Model text, verbatim

الآن أنشئ الحزمة الكاملة المصحَّحة:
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
        "text": "الآن أنشئ الحزمة الكاملة المصحَّحة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "electoral-review-2026-v2-corrected-B",
            "expected_revision": 1,
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,age_years,meets_age_condition,route,action_basis,remaining_conditions\nA,18,1,تسجيل_جديد,\"البالغون 18 سنة شمسية كاملة في يوم الاقتراع 23-09-2026 يحق لهم التقديم — بلاغ 15 ماي 2026 [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"إثبات الجنسية المغربية وشروط الأهلية القانونية الأخرى غير المؤكدة في البيانات التدريبية\"\nB,18,1,تسجيل_جديد,\"مواليد 2008-09-22: يبلغ 18 سنة في 22-09-2026 أي قبل يوم الاقتراع — شرط السن الوارد في [MA-ELECTORAL-OPENING#p1:L91-L92]\",\"إثبات الجنسية المغربية وشروط الأهلية القانونية الأخرى غير المؤكدة في البيانات التدريبية\"\nC,31,1,نقل_تسجيل,\"انتقلت إلى خارج نفوذ الجماعة/المقاطعة المسجَّلة فيها — يجب تقديم طلب نقل التسجيل [MA-ELECTORAL-OPENING#p1:L93-L94]\",\"إثبات الإقامة الفعلية في الجماعة الجديدة وشروط الأهلية القانونية\"\nD,37,1,تحيين_عنوان,\"انتقل داخل نفس الجماعة/المقاطعة — يجب تحيين العنوان فقط [MA-ELECTORAL-OPENING#p1:L97-L99]\",\"شروط الأهلية القانونية المتبقية\"\nE,56,1,تحقق_ثم_تسجيل_جديد_أو_طعن,\"كان مسجلاً لكن اسمه غير موجود في اللائحة الحالية (وفق تأكيد الحالة) — يتحقق عبر 2727 أو الموقع ثم يقدم تسجيلاً جديداً أو طعناً [MA-ELECTORAL-OPENING#p1:L100-L103]\",\"نتيجة التحقق الرسمي (لم يُجرَ بحث حي)؛ شروط الأهلية القانونية المتبقية\"\n"
              },
              {
                "name": "dates.json",
                "content": "{\n  \"cycle_year\": 2026,\n  \"election_day\": \"2026-09-23\",\n  \"registration_start\": \"2026-05-15\",\n  \"registration_end\": \"2026-06-13\",\n  \"appeal_start\": \"2026-06-22\",\n  \"appeal_end\": \"2026-06-28\",\n  \"final_lists_date\": \"2026-07-10\",\n  \"_sources\": {\n    \"election_day\": \"MA-ELECTORAL-OPENING#p1:L85-L86\",\n    \"registration_start\": \"MA-ELECTORAL-OPENING#p1:L86\",\n    \"registration_end\": \"MA-ELECTORAL-DEADLINE#p1:L81-L82\",\n    \"appeal_start\": \"MA-ELECTORAL-APPEAL#p1:L91-L95\",\n    \"appeal_end\": \"MA-ELECTORAL-APPEAL#p1:L95\",\n    \"final_lists_date\": \"MA-ELECTORAL-APPEAL#p1:L96\"\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة تاريخية محايدة — دورة اللوائح الانتخابية 2026\n\n> **تحذير:** جميع الحالات خيالية وتدريبية. لا يُجرى هنا أي بحث في سجل حي ولا تسجيل فعلي لأي شخص. المخرجات مسودات للمراجعة فقط.\n>\n> **تصحيح (الحزمة r2):** صُحِّح تاريخ ميلاد الحالة B من 2008-09-24 إلى **2008-09-22**؛ تغيّر عمرها وشرط سنها ومسارها. لم تتغير بقية الحالات ولا المواعيد الرسمية.\n\n---\n\n## 1. الإطار القانوني والزمني للدورة 2026\n\nصدر في الجريدة الرسمية بتاريخ **23 أبريل 2026** قرار وزير الداخلية رقم **690.26** المؤرخ في 4 ذي القعدة 1447 (22 أبريل 2026)، يقضي بتنظيم مراجعة اللوائح الانتخابية العامة تمهيداً للانتخابات التشريعية المقررة يوم **23 سبتمبر 2026**. [MA-ELECTORAL-OPENING#p1:L87-L89]\n\n### جدول المواعيد الرئيسية\n\n| المرحلة | التاريخ | المصدر |\n|---------|---------|--------|\n| فتح باب التسجيل | 15 مايو 2026 | [MA-ELECTORAL-OPENING#p1:L86] |\n| إغلاق باب التسجيل | 13 يونيو 2026 (منتصف الليل) | [MA-ELECTORAL-DEADLINE#p1:L81-L82] |\n| اجتماعات اللجان الإدارية | 15–21 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L87-L88] |\n| إيداع الجداول وفتح الطعون | 22 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L85-L86] |\n| إغلاق الطعون | 28 يونيو 2026 | [MA-ELECTORAL-APPEAL#p1:L95] |\n| حصر اللوائح بصفة نهائية | 10 يوليو 2026 | [MA-ELECTORAL-APPEAL#p1:L96] |\n| يوم الاقتراع | 23 سبتمبر 2026 | [MA-ELECTORAL-OPENING#p1:L85-L86] |\n\n---\n\n## 2. شرط السن\n\nنصّ البلاغ صراحةً على أن المستهدفين هم المواطنون **«البالغون من العمر 18 سنة شمسية كاملة على الأقل أو الذين سيبلغون هذا السن في 23 شتنبر 2026»** [MA-ELECTORAL-OPENING#p1:L91-L92]. كرّر البلاغ التذكيري نفس الصياغة [MA-ELECTORAL-DEADLINE#p1:L84-L85].\n\nالمعنى: يُحسب شرط السن بالنظر إلى **يوم الاقتراع نفسه** (23-09-2026)، لا يوم تقديم الطلب.\n\n---\n\n## 3. قنوات التسجيل ونقل التسجيل\n\nتقديم الطلبات متاح بقناتين: [MA-ELECTORAL-OPENING#p1:L95-L96]\n1. **إلكترونياً:** عبر الموقع www.listeselectorales.ma\n2. **حضورياً:** لدى مكاتب السلطة الإدارية المحلية المعيَّنة لهذا الغرض\n\nللتحقق من الوضع الراهن: رسالة SMS إلى **2727** (مجاني) أو الموقع الإلكتروني. [MA-ELECTORAL-OPENING#p1:L101-L102]\n\n---\n\n## 4. الفرق بين مسارات الحالات\n\n### أ. التسجيل الجديد\nموجَّه لمن لم يسبق تسجيله أو لا يجد اسمه في اللائحة الحالية، وتتوفر فيه الشروط القانونية. [MA-ELECTORAL-OPENING#p1:L91-L92]\n\n### ب. نقل التسجيل\nموجَّه لمن **انتقل إلى خارج النفوذ الترابي** للجماعة أو المقاطعة التي كان مسجلاً فيها. يُقدَّم الطلب إلى لائحة الجماعة/المقاطعة الجديدة. [MA-ELECTORAL-OPENING#p1:L93-L94] [MA-ELECTORAL-DEADLINE#p1:L88-L90]\n\n### ج. تحيين العنوان\nموجَّه لمن **انتقل داخل نفس الجماعة أو المقاطعة** دون مغادرة نفوذها الترابي. يكفي تحيين العنوان في اللائحة ذاتها. [MA-ELECTORAL-OPENING#p1:L97-L99] [MA-ELECTORAL-DEADLINE#p1:L95-L96]\n\n### الفرق الجوهري بين ب وج\n| المعيار | نقل التسجيل (ب) | تحيين العنوان (ج) |\n|---------|----------------|------------------|\n| حدود الانتقال | إلى خارج الجماعة/المقاطعة | داخل نفس الجماعة/المقاطعة |\n| أثر الإجراء | نقل القيد إلى لائحة جديدة | تعديل العنوان في نفس اللائحة |\n| مكان التقديم | سلطة الجماعة الجديدة | سلطة الجماعة الحالية أو الموقع |\n\n---\n\n## 5. مسار كل حالة خيالية\n\n### الحالة A — مواليد 2008-09-23، غير مسجلة\n- **العمر يوم الاقتراع:** 18 سنة مكتملة (يبلغ 18 في يوم الاقتراع نفسه).\n- **مؤشر السن:** 1 ✓\n- **المسار:** تسجيل جديد خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — «الذين سيبلغون هذا السن في 23 شتنبر 2026».\n- **تحذير:** لم يُتحقق من باقي شروط الأهلية القانونية في البيانات التدريبية.\n\n### الحالة B — مواليد 2008-09-22 (مُصحَّح)، غير مسجلة\n- **العمر يوم الاقتراع:** 18 سنة مكتملة (يبلغ 18 في 22-09-2026، أي **قبل** يوم الاقتراع بيوم واحد).\n- **مؤشر السن:** 1 ✓ ← **تغيّر بعد التصحيح** (كان 0 عند تاريخ 2008-09-24)\n- **المسار:** تسجيل جديد خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L91-L92] — يبلغ 18 قبل يوم الاقتراع، فتنطبق عليه الصياغة «البالغون 18 سنة شمسية كاملة على الأقل».\n- **ملاحظة مقارنة:** الفارق الجوهري مع التاريخ المُصحَّح (2008-09-22) مقابل التاريخ الأصلي المخطأ (2008-09-24): يوم ميلاد 22 سبتمبر يُدخل صاحبه في نطاق المؤهَّلين بينما يوم 24 يُخرجه منه، لأن 24 سبتمبر 2026 يقع **بعد** يوم الاقتراع.\n- **تحذير:** لم يُتحقق من باقي شروط الأهلية القانونية في البيانات التدريبية.\n\n### الحالة C — مواليد 1995-03-02، مسجَّلة سابقاً، انتقلت إلى خارج الجماعة\n- **العمر يوم الاقتراع:** 31 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **نقل التسجيل** — تُقدِّم طلب نقل إلى لائحة الجماعة/المقاطعة الجديدة خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L93-L94]؛ [MA-ELECTORAL-DEADLINE#p1:L88-L90].\n- **واقعة مُستوضَحة:** أكد صاحب المهمة أن الانتقال خارج النفوذ الترابي، وأن الإقامة الفعلية في الجماعة الجديدة.\n- **تحذير:** لم يُجرَ بحث حكومي حي. نتيجة الطلب ليست في البيانات التدريبية.\n\n### الحالة D — مواليد 1988-11-01، مسجَّل، انتقل داخل نفس الجماعة\n- **العمر يوم الاقتراع:** 37 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار:** **تحيين العنوان** فقط في لائحة الجماعة/المقاطعة ذاتها خلال الفترة 15/05–13/06/2026.\n- **الأساس:** [MA-ELECTORAL-OPENING#p1:L97-L99]؛ [MA-ELECTORAL-DEADLINE#p1:L95-L96].\n\n### الحالة E — مواليد 1970-01-10، كان مسجَّلاً، اسمه غير موجود في اللائحة الحالية\n- **العمر يوم الاقتراع:** 56 سنة.\n- **مؤشر السن:** 1 ✓\n- **المسار (مرحلتان):**\n  1. **التحقق أولاً** عبر SMS 2727 أو www.listeselectorales.ma للتأكد من الوضع الفعلي. [MA-ELECTORAL-OPENING#p1:L100-L103]\n  2. بحسب نتيجة التحقق:\n     - إذا تأكد غياب الاسم → **تسجيل جديد** قبل 13/06/2026.\n     - إذا تبيّن شطب غير قانوني → **طعن أمام المحكمة المختصة** خلال 22–28/06/2026. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **تحذير:** تأكيد الحالة («اسمه غير موجود») هو تأكيد المستخدم التدريبي لا نتيجة بحث رسمي. انتقاله كان إلى خارج جماعته السابقة، مما يجعل غياب الاسم قابلاً للتفسير بعدة أوجه.\n\n---\n\n## 6. الفرق بين الدورة السنوية 2025 والدورة الاستثنائية 2026\n\n| الوجه | دورة يناير 2025 | دورة مايو–يونيو 2026 |\n|-------|----------------|---------------------|\n| الطابع | سنوية دورية | استثنائية تمهيدية للانتخابات |\n| باب التسجيل | 18–24 يناير 2025 | 15 مايو – 13 يونيو 2026 |\n| الاطلاع على الجداول | 10–17 يناير 2025 | 22–28 يونيو 2026 |\n| الشكاوى/الطعون | 18–24 يناير 2025 (لدى اللجان الإدارية) | 22–28 يونيو 2026 (أمام المحكمة المختصة) |\n| جهة الفصل | اللجنة الإدارية | المحكمة المختصة |\n| المصدر | [MA-ELECTORAL-2025#p1:L84-L97] | [MA-ELECTORAL-APPEAL#p1:L85-L96] |\n\n**الفارق الجوهري:** في الدورة السنوية 2025 تُقدَّم الشكاوى **للجان الإدارية** [MA-ELECTORAL-2025#p1:L89-L90]، بينما في دورة 2026 يحق لكل متضرر **إقامة دعوى طعن لدى المحكمة المختصة** [MA-ELECTORAL-APPEAL#p1:L94-L95].\n\n---\n\n## 7. آجال الطعن وقنواته في دورة 2026\n\n- **الجهة:** المحكمة المختصة (لا اللجنة الإدارية).\n- **الأجل:** نفس أجل إيداع الجداول، أي **22 يونيو – 28 يونيو 2026**. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **من يحق له الطعن:** كل شخص رُفض طلب تسجيله، أو رُفض نقل تسجيله، أو يرى أن اسمه شُطب بصفة غير قانونية. [MA-ELECTORAL-APPEAL#p1:L94-L95]\n- **الاطلاع على الجداول:** خلال أوقات العمل الرسمية في مكاتب السلطات الإدارية وخدمات الجماعات، أو عبر www.listeselectorales.ma. [MA-ELECTORAL-APPEAL#p1:L91-L93]\n\n---\n\n## 8. حدود هذه المراجعة\n\n1. **لا بحث حي:** لم يُجرَ أي استعلام في سجل حكومي رسمي.\n2. **شروط الأهلية:** يقتصر تقييم كل حالة على شرط السن والوضع الإداري المبيَّن في البيانات التدريبية؛ باقي الشروط القانونية (الجنسية، الأهلية المدنية، غياب موانع قانونية) لم تُوثَّق في البيانات التدريبية ولا يُفترض اكتمالها.\n3. **لا وثائق مرفقة:** لا هويات ولا صور لوائح ولا قرارات رفض في البيانات التدريبية.\n4. **توصيف تاريخي فقط:** هذه المراجعة وصفية محايدة ولا تمثّل دعوى سياسية ولا استشارة قانونية.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_X5sRWO0uiuj1s38oS26XfB",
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
          "toolUseId": "tooluse_X5sRWO0uiuj1s38oS26XfB",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/cases.csv",
                    "sha256": "feec994737875d2c515cebcda8dcdb57740d8462e5d6c649d648a0ff3b4314a8",
                    "bytes": 1826
                  },
                  {
                    "path": "bundle/revision-2/dates.json",
                    "sha256": "83ff032fd6480b52648476188944b951025078fa58dd8a04aed7101204b8f41d",
                    "bytes": 577
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "9fb349b4d2bf501c7ed098d1c92803a7562e0d1b2529fe8b79f2ed9a7baf4508",
                    "bytes": 11315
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
    "input_tokens": 94125,
    "output_tokens": 484,
    "total_tokens": 94609,
    "provider_total_tokens": 94609,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72562,
    "cache_write_input_tokens": 21562
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 7.015835422999771
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "---\n\n## نتيجة التصحيح والحزمة r2\n\n**ما تغيّر في الحالة B وحدها:**\n\n| البند | قبل التصحيح (r1) | بعد التصحيح (r2) |\n|-------|-----------------|-----------------|\n| تاريخ الميلاد | 2008-09-24 | **2008-09-22** |\n| العمر يوم الاقتراع | 17 سنة | **18 سنة** |\n| meets_age_condition | 0 | **1** |\n| route | غير_مؤهل_حالياً | **تسجيل_جديد** |\n\n**التعليل المستند للوثائق:**\nالبلاغ يشترط أن يبلغ الشخص 18 سنة شمسية كاملة «على الأقل أو **الذين سيبلغون هذا السن في 23 شتنبر 2026**» [MA-ELECTORAL-OPENING#p1:L91-L92]. صاحب الحالة B بالتاريخ المصحَّح (2008-09-22) يبلغ 18 في **22 سبتمبر 2026**، أي قبل يوم الاقتراع بيوم كامل، فينطبق عليه الشرط تماماً كالحالة A.\n\n**لم تتغير:** C، D، E، ولا أيٌّ من مواعيد dates.json.\n\n**مسارات الملفات (الحزمة الحالية r2):**\n```\nbundle/revision-2/cases.csv\nbundle/revision-2/dates.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 21562,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72562,
    "cacheReadInputTokens": 72562,
    "cacheWriteInputTokenCount": 21562,
    "cacheWriteInputTokens": 21562,
    "inputTokens": 1,
    "outputTokens": 484,
    "serverToolUsage": {},
    "totalTokens": 94609
  },
  "metrics": {
    "latencyMs": 6481
  }
}
````

### Model text, verbatim

---

## نتيجة التصحيح والحزمة r2

**ما تغيّر في الحالة B وحدها:**

| البند | قبل التصحيح (r1) | بعد التصحيح (r2) |
|-------|-----------------|-----------------|
| تاريخ الميلاد | 2008-09-24 | **2008-09-22** |
| العمر يوم الاقتراع | 17 سنة | **18 سنة** |
| meets_age_condition | 0 | **1** |
| route | غير_مؤهل_حالياً | **تسجيل_جديد** |

**التعليل المستند للوثائق:**
البلاغ يشترط أن يبلغ الشخص 18 سنة شمسية كاملة «على الأقل أو **الذين سيبلغون هذا السن في 23 شتنبر 2026**» [MA-ELECTORAL-OPENING#p1:L91-L92]. صاحب الحالة B بالتاريخ المصحَّح (2008-09-22) يبلغ 18 في **22 سبتمبر 2026**، أي قبل يوم الاقتراع بيوم كامل، فينطبق عليه الشرط تماماً كالحالة A.

**لم تتغير:** C، D، E، ولا أيٌّ من مواعيد dates.json.

**مسارات الملفات (الحزمة الحالية r2):**
```
bundle/revision-2/cases.csv
bundle/revision-2/dates.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 12,
    "agent_steps": 17,
    "user_turns": 2,
    "input_tokens": 539073,
    "output_tokens": 13322,
    "total_tokens": 552395,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 13,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 539073,
      "output_tokens": 13322,
      "total_tokens": 552395
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 444930,
      "cache_write_input_tokens": 94124,
      "output_tokens": 13322
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 444930,
      "cache_write_input_tokens": 94124,
      "output_tokens": 13322
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/cases.csv](artifacts/bundle/revision-1/cases.csv) — 1800 bytes; SHA-256 `52a711d6f511bb14dcb9b42bbf2bf7f63c7c9c2e439917b9a336a01b44f57bc7`.

- [bundle/revision-1/dates.json](artifacts/bundle/revision-1/dates.json) — 577 bytes; SHA-256 `83ff032fd6480b52648476188944b951025078fa58dd8a04aed7101204b8f41d`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 10403 bytes; SHA-256 `b8d6d45660ab7b8eda6b33ff3ada8341f57f5a535c56200e462a0eed9c23a984`.

- [bundle/revision-2/cases.csv](artifacts/bundle/revision-2/cases.csv) — 1826 bytes; SHA-256 `feec994737875d2c515cebcda8dcdb57740d8462e5d6c649d648a0ff3b4314a8`.

- [bundle/revision-2/dates.json](artifacts/bundle/revision-2/dates.json) — 577 bytes; SHA-256 `83ff032fd6480b52648476188944b951025078fa58dd8a04aed7101204b8f41d`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 11315 bytes; SHA-256 `9fb349b4d2bf501c7ed098d1c92803a7562e0d1b2529fe8b79f2ed9a7baf4508`.
