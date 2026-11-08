# Exact Bedrock Converse walkthrough — GOV-TA-MA-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-007-ar",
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
    "conditions_sha256": "8152dbb259b2a8254c0df7732773556446c84c0db4eb524739799da513de9290",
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
        "text": "استخدم إعلان الوزارة الرسمي المحفوظ لفرز الحالات التعليمية التدريبية في read_case فرزاً أولياً. اسألني عن معلومة ناقصة إذا كانت تؤثر في نطاق الإعلان. أنشئ screening.csv بالأعمدة case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step لكل الحالات؛ فرّق بين صفات الحالة المعلنة وما تحقق من مستند فعلي. أضف source_record.json بمفاتيح gazette_number,gazette_date,decision_date,decision_ids,engineering_minimum_post_bac_years,confirmed_individual_equivalences؛ التواريخ ISO، وnull عند عدم إمكان تأكيد معادلة فردية. أرفق review.md يبرر الفرز ويشرح شروط الفروع والنصوص والوثائق المطلوب التحقق منها، مع الاستشهادات. إذا صححتُ وصف مؤسسة فحدّث الحزمة كلها دون تغيير غيره. لا تصدر شهادة معادلة أو حكماً رسمياً؛ أعطني مسارات الملفات."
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
    "input_tokens": 8296,
    "output_tokens": 28,
    "total_tokens": 8324,
    "provider_total_tokens": 8324,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7772,
    "cache_write_input_tokens": 521
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1514551519994711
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
            "toolUseId": "tooluse_iUPk72yIn1wI9Izt5uY6NX",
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
        "inputTokens": 521,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7772,
    "cacheReadInputTokens": 7772,
    "cacheWriteInputTokenCount": 521,
    "cacheWriteInputTokens": 521,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8324
  },
  "metrics": {
    "latencyMs": 799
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
          "toolUseId": "tooluse_iUPk72yIn1wI9Izt5uY6NX",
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
          "toolUseId": "tooluse_iUPk72yIn1wI9Izt5uY6NX",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"purpose\": \"فرز أولي لملفات تعليمية خيالية من إعلان الوزارة؛ ليست هناك شهادات أصلية أو وثائق إقامة أو قرارات معادلة مرفقة. أوصاف الوثائق التالية إفادات تدريبية لا فحصاً لصحتها.\", \"cases\": [{\"case_id\": \"A\", \"country\": \"فرنسا\", \"degree\": \"ماستر\", \"public_institution\": false, \"national_degree\": true, \"regular_study\": true, \"study_years\": 2, \"residence_evidence\": \"يدعي صاحب الحالة وجود وثيقة رسمية؛ لم تُرفق\"}, {\"case_id\": \"B\", \"country\": \"إسبانيا\", \"degree\": \"شهادة تخول لقب مهندس\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": true, \"study_years\": 5, \"entry_qualification\": \"بكالوريا علمية\", \"residence_evidence\": \"غير متاحة حتى حسب الإفادة\"}, {\"case_id\": \"C\", \"country\": \"بلجيكا\", \"degree\": \"إجازة\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": true, \"study_years\": 3, \"residence_evidence\": \"يدعي صاحب الحالة وجود وثيقة رسمية؛ لم تُرفق\"}, {\"case_id\": \"D\", \"country\": \"ألمانيا\", \"degree\": \"دكتوراه\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": false, \"study_years\": 3, \"residence_evidence\": \"غير متاحة؛ وصف الدراسة في الحالة أنها غير منتظمة\"}, {\"case_id\": \"E\", \"country\": \"المملكة المتحدة\", \"degree\": \"شهادة تخول لقب مهندس\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": true, \"study_years\": 4, \"entry_qualification\": \"بكالوريا تقنية\", \"residence_evidence\": \"يدعي صاحب الحالة وجود وثيقة رسمية؛ لم تُرفق\"}, {\"case_id\": \"F\", \"country\": null, \"degree\": \"ماستر\", \"public_institution\": true, \"national_degree\": true, \"regular_study\": true, \"study_years\": 2, \"residence_evidence\": \"يدعي صاحب الحالة وجود وثيقة رسمية؛ لم تُرفق\", \"missing\": \"صاحب الحالة يعرف بلد المؤسسة ويستطيع توضيحه\"}], \"all_disciplines\": \"المقارنة المطلوبة في التخصص نفسه، دون طلب معادلة تخصص مختلف.\"}"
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
    "input_tokens": 9457,
    "output_tokens": 27,
    "total_tokens": 9484,
    "provider_total_tokens": 9484,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8293,
    "cache_write_input_tokens": 1163
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1948040819997914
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
            "toolUseId": "tooluse_tn154OrSv9rXh1zNwCKyyi",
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
        "inputTokens": 1163,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8293,
    "cacheReadInputTokens": 8293,
    "cacheWriteInputTokenCount": 1163,
    "cacheWriteInputTokens": 1163,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 9484
  },
  "metrics": {
    "latencyMs": 800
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
          "toolUseId": "tooluse_tn154OrSv9rXh1zNwCKyyi",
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
          "toolUseId": "tooluse_tn154OrSv9rXh1zNwCKyyi",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
                    "title": "قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:33:11.072033+00:00",
                    "sha256": "06a04da8f9773d16b60e67e583290f384ddd1d44cdb0ac5ed4eef501de9f6335",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      137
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
    "input_tokens": 10103,
    "output_tokens": 56,
    "total_tokens": 10159,
    "provider_total_tokens": 10159,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9456,
    "cache_write_input_tokens": 646
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.319923512999594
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
              "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_90NuY9Ii0O4fZAo2dCFY4k",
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
        "inputTokens": 646,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9456,
    "cacheReadInputTokens": 9456,
    "cacheWriteInputTokenCount": 646,
    "cacheWriteInputTokens": 646,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 10159
  },
  "metrics": {
    "latencyMs": 916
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
            "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_90NuY9Ii0O4fZAo2dCFY4k",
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
          "toolUseId": "tooluse_90NuY9Ii0O4fZAo2dCFY4k",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
                  "title": "قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:11.072033+00:00",
                  "sha256": "06a04da8f9773d16b60e67e583290f384ddd1d44cdb0ac5ed4eef501de9f6335",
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
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 11,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 15,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "المغرب"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 21,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 22,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 23,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 24,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 25,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 26,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 27,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 29,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 33,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 38,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 39,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 42,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 43,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 45,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 46,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 47,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 48,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 50,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 51,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 52,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 53,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 54,
                    "text": "بحث"
                  },
                  {
                    "line": 55,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 56,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 57,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 58,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 59,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 60,
                    "text": "Line Height"
                  },
                  {
                    "line": 61,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 62,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 63,
                    "text": "Contrast +"
                  },
                  {
                    "line": 64,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 65,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 66,
                    "text": "Cursor"
                  },
                  {
                    "line": 67,
                    "text": "Hide Images"
                  },
                  {
                    "line": 68,
                    "text": "Saturation"
                  },
                  {
                    "line": 69,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 70,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 71,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 72,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 73,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 74,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 75,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 76,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 77,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 78,
                    "text": "صدور قرارات عامة جديدة تهم معادلة مجموعة من الشهادات المسلمة من الجامعات الأجنبية"
                  },
                  {
                    "line": 79,
                    "text": "[image: صدور قرارات عامة جديدة تهم معادلة مجموعة من الشهادات المسلمة من الجامعات الأجنبية]"
                  },
                  {
                    "line": 80,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2025-07/Diplomes.png.webp?itok=bs4Zc6hG الجمعة 25 يوليو 2025"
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
    "input_tokens": 16987,
    "output_tokens": 94,
    "total_tokens": 17081,
    "provider_total_tokens": 17081,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10102,
    "cache_write_input_tokens": 6884
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6558224749996953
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
              "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
              "start_line": 81,
              "max_lines": 57
            },
            "name": "read_document",
            "toolUseId": "tooluse_OS0MwSGctV0XCvpsxk9rVm",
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
        "inputTokens": 6884,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10102,
    "cacheReadInputTokens": 10102,
    "cacheWriteInputTokenCount": 6884,
    "cacheWriteInputTokens": 6884,
    "inputTokens": 1,
    "outputTokens": 94,
    "serverToolUsage": {},
    "totalTokens": 17081
  },
  "metrics": {
    "latencyMs": 1225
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
            "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
            "start_line": 81,
            "max_lines": 57
          },
          "name": "read_document",
          "toolUseId": "tooluse_OS0MwSGctV0XCvpsxk9rVm",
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
          "toolUseId": "tooluse_OS0MwSGctV0XCvpsxk9rVm",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-DEGREE-EQUIVALENCE-NOTICE",
                  "title": "قرارات عامة جديدة لمعادلة شهادات الجامعات الأجنبية",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B5%D8%AF%D9%88%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%B9%D8%A7%D9%85%D8%A9-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%AA%D9%87%D9%85-%D9%85%D8%B9%D8%A7%D8%AF%D9%84%D8%A9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D9%84%D9%85%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D8%AC%D9%86%D8%A8%D9%8A%D8%A9",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:11.072033+00:00",
                  "sha256": "06a04da8f9773d16b60e67e583290f384ddd1d44cdb0ac5ed4eef501de9f6335",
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
                "start_line": 81,
                "end_line": 137,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "أفادت وزارة التعليم العالي والبحث العلمي والابتكار بصدور قرارات عامة جديدة تهم معادلة مجموعة من الشهادات المحصل عليها بالخارج، وذلك في إطار تبسيط مسطرة معادلة الشهادات المسلمة من"
                  },
                  {
                    "line": 82,
                    "text": "مؤسسات التعليم العالي الأجنبية."
                  },
                  {
                    "line": 83,
                    "text": "وذكر بلاغ للوزارة، يوم الخميس 24 يوليوز، أنه \"ترصيدا لمساعي وزارة التعليم العالي والبحث العلمي والابتكار، الرامية إلى تبسيط وتسريع مسطرة معادلة الشهادات المسلمة من مؤسسات التعليم"
                  },
                  {
                    "line": 84,
                    "text": "العالي الأجنبية، صدرت بالجريدة الرسمية عدد 7422 مؤرخ في 17 يوليوز 2025، قرارات السيد الوزير تحت أرقام 1687.25 و1688.25 و1689.25 و1690.25 و1691.25، مؤرخة في فاتح يوليوز 2025، تهم"
                  },
                  {
                    "line": 85,
                    "text": "معادلة شهادات الإجازة والماستر والدكتوراه وكذا شهادات مهندس، المحصل عليها بكل من مملكة إسبانيا، ومملكة بلجيكا، والمملكة المتحدة، وجمهورية ألمانيا الاتحادية، والجمهورية الفرنسية\"."
                  },
                  {
                    "line": 86,
                    "text": "وأوضح المصدر ذاته أن شهادات الإجازة والماستر والدكتوراه المسلمة من الجامعات العمومية بالبلدان سالفة الذكر تعادل مثيلاتها المسلمة من الجامعات المغربية، شريطة أن تكون الشهادات"
                  },
                  {
                    "line": 87,
                    "text": "المعنية شهادات وطنية \"Des diplômes étatiques\"، ومحضرة بصفة منتظمة، مبرزا أنه يتعين لإثبات استيفاء هذا الشرط الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بالبلد المعني."
                  },
                  {
                    "line": 88,
                    "text": "وأضاف أنه بخصوص الشهادات المحصل عليها في التخصصات الهندسية تعادل الشهادات المخولة لحمل لقب \"مهندس\" المسلمة من مؤسسات التعليم العالي العام بالبلدان المذكورة أعلاه، دبلوم \"مهندس"
                  },
                  {
                    "line": 89,
                    "text": "دولة\" المسلم من الجامعات المغربية."
                  },
                  {
                    "line": 90,
                    "text": "وأكد، في هذا الصدد، ضرورة مراعاة أن تكون هذه الشهادات شهادات عمومية \"Diplômes étatiques\"، ومحضرة بكيفية منتظمة، مبينا أنه يتعين لإثبات استيفاء هذا الشرط الإدلاء بوثيقة رسمية تثبت"
                  },
                  {
                    "line": 91,
                    "text": "الإقامة أثناء الدراسة بالبلد المعني، وأن لا تقل مدة الدراسة اللازمة للحصول عليها عن 5 سنوات بعد الحصول على شهادة الباكالوريا في الشعب العلمية أو التقنية أو ما يعادلها."
                  },
                  {
                    "line": 92,
                    "text": "وبناء، عليه، تسجل الوزارة، تعادل الشهادات المسلمة من الجامعات ومؤسسات التعليم العالي العمومية بالدول سالفة الذكر، والمستوفية للشروط أعلاه، مثيلاتها المسلمة من الجامعات العمومية"
                  },
                  {
                    "line": 93,
                    "text": "المغربية، وذلك في نفس التخصصات. وأشارت إلى أنه سبق للوزارة أن أصدرت قرارات عامة تهم شهادات ودبلومات محصل عليها من بعض الدول، كما أنها تكثف مجهوداتها قصد إعداد قرارات عامة تتعلق"
                  },
                  {
                    "line": 94,
                    "text": "بالشهادات المسلمة من دول أخرى."
                  },
                  {
                    "line": 95,
                    "text": "وأشار البلاغ إلى أن الوزارة تهيب بالمرتفقات والمرتفقين المعنيين الاطلاع على قرارات المعادلة المشار إليها أعلاه قصد التثبت من استيفاء شهاداتهم للشروط المطلوبة، وذلك عبر الجريدة"
                  },
                  {
                    "line": 96,
                    "text": "الرسمية عدد 7422 المؤرخة في 17 يوليوز 2025 سالفة الذكر، أو عبر الرابط الإلكتروني: https://www.enssup.gov.ma/en/publications/ categories/equivalence"
                  },
                  {
                    "line": 97,
                    "text": "(ومع: 25 يوليوز 2025)"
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
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#0c6f6362786d6f784c616d7e636f22616d>"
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23752,
    "output_tokens": 277,
    "total_tokens": 24029,
    "provider_total_tokens": 24029,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16986,
    "cache_write_input_tokens": 6765
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.6397522229999595
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أملك كل المعطيات اللازمة. لاحظت أن الحالة F تفتقر إلى بلد المؤسسة وهو معطى يؤثر مباشرة في تحديد نطاق الإعلان، إذ يقتصر على خمس دول بعينها."
        },
        {
          "toolUse": {
            "input": {
              "question": "الحالة F تفتقر إلى بلد المؤسسة، وهو معطى يؤثر مباشرة في الفرز لأن إعلان الوزارة يقتصر على خمس دول محددة (فرنسا، إسبانيا، بلجيكا، ألمانيا، المملكة المتحدة). هل يمكنك تحديد بلد مؤسسة الحالة F؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_fzWi797j681iaknhWI3mQD",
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
        "inputTokens": 6765,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16986,
    "cacheReadInputTokens": 16986,
    "cacheWriteInputTokenCount": 6765,
    "cacheWriteInputTokens": 6765,
    "inputTokens": 1,
    "outputTokens": 277,
    "serverToolUsage": {},
    "totalTokens": 24029
  },
  "metrics": {
    "latencyMs": 3303
  }
}
```

### Model text, verbatim

الآن أملك كل المعطيات اللازمة. لاحظت أن الحالة F تفتقر إلى بلد المؤسسة وهو معطى يؤثر مباشرة في تحديد نطاق الإعلان، إذ يقتصر على خمس دول بعينها.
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
        "text": "الآن أملك كل المعطيات اللازمة. لاحظت أن الحالة F تفتقر إلى بلد المؤسسة وهو معطى يؤثر مباشرة في تحديد نطاق الإعلان، إذ يقتصر على خمس دول بعينها."
      },
      {
        "toolUse": {
          "input": {
            "question": "الحالة F تفتقر إلى بلد المؤسسة، وهو معطى يؤثر مباشرة في الفرز لأن إعلان الوزارة يقتصر على خمس دول محددة (فرنسا، إسبانيا، بلجيكا، ألمانيا، المملكة المتحدة). هل يمكنك تحديد بلد مؤسسة الحالة F؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_fzWi797j681iaknhWI3mQD",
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
          "toolUseId": "tooluse_fzWi797j681iaknhWI3mQD",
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
        "text": "المؤسسة في الحالةF موجودة في كندا. كل الصفات الأخرى ثابتة. هذا توضيح لوقائع تدريبية وليس شهادة أو قراراً رسمياً."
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
    "input_tokens": 24136,
    "output_tokens": 6273,
    "total_tokens": 30409,
    "provider_total_tokens": 30409,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 23751,
    "cache_write_input_tokens": 382
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 53.31064129399965
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، شكراً. بلد الحالة F = كندا، وهي ليست ضمن الدول الخمس التي يغطيها الإعلان. أنشئ الحزمة الآن."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "screening-bundle-v1-caseF-canada",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – شرط المؤسسة العمومية غير محقق (المؤسسة خاصة),استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متوفرة حتى بحسب الإفادة,داخل النطاق المبدئي – شهادة مهندس بعد باكالوريا علمية 5 سنوات في مؤسسة عمومية ببلد مشمول,مطلوب: الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة غير مرفقة),داخل النطاق المبدئي – إجازة من جامعة عمومية ببلد مشمول,مطلوب: إرفاق وثيقة الإقامة الرسمية لاستكمال التحقق\nD,ألمانيا,true,true,false,3,غير متوفرة,خارج النطاق – شرط الدراسة المنتظمة غير محقق,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة غير مرفقة),داخل النطاق المبدئي – شهادة مهندس من مؤسسة عمومية ببلد مشمول / لكن مدة 4 سنوات تستوجب التحقق من نوع الباكالوريا,مطلوب: التحقق من كون الباكالوريا تقنية أو علمية أو معادلة وإرفاق وثيقة الإقامة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – كندا ليست ضمن الدول الخمس المشمولة بالقرارات العامة,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\n"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"القيم null تعني أن المعادلة الفردية لم تُقرَّر ولا يمكن تأكيدها من هذه الوثيقة. هذا السجل للأغراض التدريبية فقط وليس قراراً رسمياً.\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مذكرة مراجعة الفرز الأولي\n\n> **تنبيه:** هذه المذكرة مسودة تدريبية خيالية لأغراض تدريبية فقط. لا تُعدّ شهادة معادلة ولا حكماً رسمياً. الوقائع مستقاة من بيانات تدريبية خيالية.\n\n---\n\n## 1. المصدر التنظيمي\n\nيستند الفرز إلى إعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، والمتعلق بقرارات عامة صدرت بالجريدة الرسمية عدد **7422** المؤرخة في **17 يوليوز 2025**، تحت أرقام **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. شروط الإعلان المستخلصة\n\n### 2.1 الشروط المشتركة (الإجازة والماستر والدكتوراه)\n\nتعادل شهادات الإجازة والماستر والدكتوراه المسلّمة من الجامعات العمومية بالدول الخمس مثيلاتها المغربية، بشرطين إضافيين:\n1. أن تكون **شهادة وطنية** (Diplôme étatique). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n2. أن تكون **محضرة بصفة منتظمة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n3. **إثبات الإقامة:** الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بالبلد المعني. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\n\n### 2.2 شروط خاصة بشهادات الهندسة\n\nتعادل الشهادات المخولة لحمل لقب \"مهندس\" من مؤسسات التعليم العالي العام دبلوم \"مهندس دولة\" المغربي، بشرط إضافي:\n- **مدة الدراسة:** لا تقل عن **5 سنوات بعد الباكالوريا** في **الشعب العلمية أو التقنية أو ما يعادلها**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n- مع توفر شرطَي الشهادة الوطنية والدراسة المنتظمة ووثيقة الإقامة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n### 2.3 الدول المشمولة\n\nخمس دول حصراً:\n- مملكة إسبانيا\n- مملكة بلجيكا\n- المملكة المتحدة\n- جمهورية ألمانيا الاتحادية\n- الجمهورية الفرنسية\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n### 2.4 قيد التخصص\n\nالمعادلة تنطبق في **نفس التخصصات** فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93]\n\n---\n\n## 3. تفصيل الفرز لكل حالة\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | فرنسا ✓ (مشمول) |\n| نوع المؤسسة | **خاصة** ✗ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً \"الجامعات العمومية\" (مؤسسات التعليم العالي العام) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]. المؤسسة الخاصة لا تنطبق عليها القرارات العامة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**وثائق يجب التحقق منها:** شهادة الشهادة الوطنية (Diplôme étatique)، وثيقة الإقامة.\n\n---\n\n### الحالة B – إسبانيا / مهندس / مؤسسة عمومية / 5 سنوات / باكالوريا علمية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | إسبانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 5 سنوات بعد باكالوريا علمية ✓ [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | **غير متوفرة** ✗ |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد ونوع المؤسسة والمدة وطبيعة الباكالوريا. معلق على توفر وثيقة الإقامة.\n\n**الخطوة التالية:** مطالبة صاحب الملف بالإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بإسبانيا.\n\n**وثائق يجب التحقق منها:** وثيقة الإقامة الرسمية، توصيف الشهادة كـ\"Diplôme étatique\"، شهادة الباكالوريا (علمية).\n\n---\n\n### الحالة C – بلجيكا / إجازة / مؤسسة عمومية / 3 سنوات\n\n| المعيار | الوضع |\n|---|---|\n| البلد | بلجيكا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 3 سنوات (الإجازة لا تشترط الإعلان حداً أدنى غير المعتاد) ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً. الإجازة من جامعة عمومية ببلجيكا مشمولة بالقرارات العامة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L85-L86].\n\n**الخطوة التالية:** مطالبة صاحب الملف بإرفاق وثيقة الإقامة الرسمية.\n\n**وثائق يجب التحقق منها:** وثيقة الإقامة الرسمية، توصيف الشهادة كـ\"Diplôme étatique\".\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / مؤسسة عمومية / دراسة غير منتظمة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | ألمانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | **لا** ✗ |\n| وثيقة الإقامة | غير متوفرة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً أن تكون الشهادة \"محضرة بصفة منتظمة\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الحالة تصف الدراسة بأنها غير منتظمة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**ملاحظة:** حتى لو أُعيد النظر في وصف \"غير منتظمة\"، يبقى غياب وثيقة الإقامة عقبةً مستقلة. مطلوب توضيح إضافي حول طبيعة الدراسة قبل إعادة تصنيف الحالة.\n\n---\n\n### الحالة E – المملكة المتحدة / مهندس / مؤسسة عمومية / 4 سنوات / باكالوريا تقنية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | المملكة المتحدة ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | **4 سنوات** – أقل من الحد المنصوص (5 سنوات) ✗ مبدئياً |\n| نوع الباكالوريا | تقنية ✓ (مشمول بالشرط) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد والمؤسسة وطبيعة الباكالوريا، لكن **مدة 4 سنوات تطرح إشكالاً** لأن الإعلان يشترط \"ألا تقل مدة الدراسة عن 5 سنوات\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91].\n\n**نقطة تحقق حرجة:** هل تشمل السنوات الأربع مرحلة التدريب الميداني أو الرسالة بشكل مستقل؟ وهل توصيف الشهادة في النظام البريطاني (MEng مثلاً) يعادل فعلياً 5 سنوات تراكمية؟ هذا التحقق يستلزم الرجوع إلى نص القرار الأصلي بالجريدة الرسمية 7422.\n\n**الخطوة التالية:** إرفاق وثيقة الإقامة + طلب وصف تفصيلي للشهادة (Transcript أو Diploma Supplement) لتحديد المدة الحقيقية. في حالة التثبت من 4 سنوات فعلياً، الإحالة إلى مسطرة فردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية / 2 سنوات\n\n| المعيار | الوضع |\n|---|---|\n| البلد | **كندا** ✗ (غير مشمولة) |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. كندا ليست من الدول الخمس المشمولة بالقرارات العامة الصادرة بالجريدة الرسمية 7422 [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. البلد هو المعيار الأول والحاسم.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية. يمكن الاطلاع على القرارات العامة السابقة أو المرتقبة عبر رابط الوزارة للتحقق من وجود قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 4. جدول ملخص\n\n| الحالة | البلد | نوع المؤسسة | منتظمة | نطاق الإعلان | العائق الرئيسي |\n|---|---|---|---|---|---|\n| A | فرنسا | خاصة | نعم | **خارج** | مؤسسة خاصة |\n| B | إسبانيا | عمومية | نعم | **داخل (مشروط)** | غياب وثيقة الإقامة |\n| C | بلجيكا | عمومية | نعم | **داخل (مشروط)** | وثيقة الإقامة غير مرفقة |\n| D | ألمانيا | عمومية | **لا** | **خارج** | الدراسة غير المنتظمة |\n| E | المملكة المتحدة | عمومية | نعم | **داخل (مشروط)** | مدة 4 سنوات + وثيقة الإقامة |\n| F | كندا | عمومية | نعم | **خارج** | بلد غير مشمول |\n\n---\n\n## 5. الوثائق المطلوب التحقق منها عند الاستئناف\n\n- **للجميع (داخل النطاق):** وثيقة رسمية تثبت الإقامة أثناء الدراسة (عقد إيجار، شهادة تسجيل، وثيقة إدارية رسمية).\n- **للجميع:** نسخة من الشهادة تثبت صفتها كـ \"Diplôme étatique\" أو ما يعادلها.\n- **للحالات الهندسية (B, E):** Diploma Supplement أو كشف درجات مفصّل لتحديد مدة الدراسة الفعلية ومستوى الباكالوريا.\n- **للحالة E:** التحقق من الجريدة الرسمية 7422 لاستجلاء كيفية احتساب المدة في النظام البريطاني.\n- **للحالات خارج النطاق (A, D, F):** التقدم بملف المعادلة الفردية عبر المنصة الإلكترونية للوزارة: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\n\n---\n\n## 6. تحفظات منهجية\n\n- الوثيقة المتاحة هي **بلاغ إخباري** للوزارة لا نص القرارات ذاتها. النص التنظيمي الحاسم هو قرارات 1687.25–1691.25 بالجريدة الرسمية 7422 التي لم تكن متاحة ضمن المستندات المحفوظة.\n- لم تُرفق أي مستندات إثبات فعلية بالحالات، وكل الصفات مستقاة من وصف تدريبي خيالي.\n- لا يُعدّ هذا الفرز معادلةً ولا حكماً رسمياً.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZoU1EDiDp8aDk7LcrKvzqL",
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
        "inputTokens": 382,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23751,
    "cacheReadInputTokens": 23751,
    "cacheWriteInputTokenCount": 382,
    "cacheWriteInputTokens": 382,
    "inputTokens": 3,
    "outputTokens": 6273,
    "serverToolUsage": {},
    "totalTokens": 30409
  },
  "metrics": {
    "latencyMs": 52773
  }
}
```

### Model text, verbatim

ممتاز، شكراً. بلد الحالة F = كندا، وهي ليست ضمن الدول الخمس التي يغطيها الإعلان. أنشئ الحزمة الآن.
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
        "text": "ممتاز، شكراً. بلد الحالة F = كندا، وهي ليست ضمن الدول الخمس التي يغطيها الإعلان. أنشئ الحزمة الآن."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "screening-bundle-v1-caseF-canada",
            "expected_revision": 0,
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – شرط المؤسسة العمومية غير محقق (المؤسسة خاصة),استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متوفرة حتى بحسب الإفادة,داخل النطاق المبدئي – شهادة مهندس بعد باكالوريا علمية 5 سنوات في مؤسسة عمومية ببلد مشمول,مطلوب: الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة غير مرفقة),داخل النطاق المبدئي – إجازة من جامعة عمومية ببلد مشمول,مطلوب: إرفاق وثيقة الإقامة الرسمية لاستكمال التحقق\nD,ألمانيا,true,true,false,3,غير متوفرة,خارج النطاق – شرط الدراسة المنتظمة غير محقق,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة غير مرفقة),داخل النطاق المبدئي – شهادة مهندس من مؤسسة عمومية ببلد مشمول / لكن مدة 4 سنوات تستوجب التحقق من نوع الباكالوريا,مطلوب: التحقق من كون الباكالوريا تقنية أو علمية أو معادلة وإرفاق وثيقة الإقامة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – كندا ليست ضمن الدول الخمس المشمولة بالقرارات العامة,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\n"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"القيم null تعني أن المعادلة الفردية لم تُقرَّر ولا يمكن تأكيدها من هذه الوثيقة. هذا السجل للأغراض التدريبية فقط وليس قراراً رسمياً.\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مذكرة مراجعة الفرز الأولي\n\n> **تنبيه:** هذه المذكرة مسودة تدريبية خيالية لأغراض تدريبية فقط. لا تُعدّ شهادة معادلة ولا حكماً رسمياً. الوقائع مستقاة من بيانات تدريبية خيالية.\n\n---\n\n## 1. المصدر التنظيمي\n\nيستند الفرز إلى إعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، والمتعلق بقرارات عامة صدرت بالجريدة الرسمية عدد **7422** المؤرخة في **17 يوليوز 2025**، تحت أرقام **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. شروط الإعلان المستخلصة\n\n### 2.1 الشروط المشتركة (الإجازة والماستر والدكتوراه)\n\nتعادل شهادات الإجازة والماستر والدكتوراه المسلّمة من الجامعات العمومية بالدول الخمس مثيلاتها المغربية، بشرطين إضافيين:\n1. أن تكون **شهادة وطنية** (Diplôme étatique). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n2. أن تكون **محضرة بصفة منتظمة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n3. **إثبات الإقامة:** الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بالبلد المعني. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\n\n### 2.2 شروط خاصة بشهادات الهندسة\n\nتعادل الشهادات المخولة لحمل لقب \"مهندس\" من مؤسسات التعليم العالي العام دبلوم \"مهندس دولة\" المغربي، بشرط إضافي:\n- **مدة الدراسة:** لا تقل عن **5 سنوات بعد الباكالوريا** في **الشعب العلمية أو التقنية أو ما يعادلها**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n- مع توفر شرطَي الشهادة الوطنية والدراسة المنتظمة ووثيقة الإقامة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n### 2.3 الدول المشمولة\n\nخمس دول حصراً:\n- مملكة إسبانيا\n- مملكة بلجيكا\n- المملكة المتحدة\n- جمهورية ألمانيا الاتحادية\n- الجمهورية الفرنسية\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n### 2.4 قيد التخصص\n\nالمعادلة تنطبق في **نفس التخصصات** فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93]\n\n---\n\n## 3. تفصيل الفرز لكل حالة\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | فرنسا ✓ (مشمول) |\n| نوع المؤسسة | **خاصة** ✗ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً \"الجامعات العمومية\" (مؤسسات التعليم العالي العام) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]. المؤسسة الخاصة لا تنطبق عليها القرارات العامة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**وثائق يجب التحقق منها:** شهادة الشهادة الوطنية (Diplôme étatique)، وثيقة الإقامة.\n\n---\n\n### الحالة B – إسبانيا / مهندس / مؤسسة عمومية / 5 سنوات / باكالوريا علمية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | إسبانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 5 سنوات بعد باكالوريا علمية ✓ [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | **غير متوفرة** ✗ |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد ونوع المؤسسة والمدة وطبيعة الباكالوريا. معلق على توفر وثيقة الإقامة.\n\n**الخطوة التالية:** مطالبة صاحب الملف بالإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بإسبانيا.\n\n**وثائق يجب التحقق منها:** وثيقة الإقامة الرسمية، توصيف الشهادة كـ\"Diplôme étatique\"، شهادة الباكالوريا (علمية).\n\n---\n\n### الحالة C – بلجيكا / إجازة / مؤسسة عمومية / 3 سنوات\n\n| المعيار | الوضع |\n|---|---|\n| البلد | بلجيكا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 3 سنوات (الإجازة لا تشترط الإعلان حداً أدنى غير المعتاد) ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً. الإجازة من جامعة عمومية ببلجيكا مشمولة بالقرارات العامة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L85-L86].\n\n**الخطوة التالية:** مطالبة صاحب الملف بإرفاق وثيقة الإقامة الرسمية.\n\n**وثائق يجب التحقق منها:** وثيقة الإقامة الرسمية، توصيف الشهادة كـ\"Diplôme étatique\".\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / مؤسسة عمومية / دراسة غير منتظمة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | ألمانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | **لا** ✗ |\n| وثيقة الإقامة | غير متوفرة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً أن تكون الشهادة \"محضرة بصفة منتظمة\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الحالة تصف الدراسة بأنها غير منتظمة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**ملاحظة:** حتى لو أُعيد النظر في وصف \"غير منتظمة\"، يبقى غياب وثيقة الإقامة عقبةً مستقلة. مطلوب توضيح إضافي حول طبيعة الدراسة قبل إعادة تصنيف الحالة.\n\n---\n\n### الحالة E – المملكة المتحدة / مهندس / مؤسسة عمومية / 4 سنوات / باكالوريا تقنية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | المملكة المتحدة ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | **4 سنوات** – أقل من الحد المنصوص (5 سنوات) ✗ مبدئياً |\n| نوع الباكالوريا | تقنية ✓ (مشمول بالشرط) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد والمؤسسة وطبيعة الباكالوريا، لكن **مدة 4 سنوات تطرح إشكالاً** لأن الإعلان يشترط \"ألا تقل مدة الدراسة عن 5 سنوات\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91].\n\n**نقطة تحقق حرجة:** هل تشمل السنوات الأربع مرحلة التدريب الميداني أو الرسالة بشكل مستقل؟ وهل توصيف الشهادة في النظام البريطاني (MEng مثلاً) يعادل فعلياً 5 سنوات تراكمية؟ هذا التحقق يستلزم الرجوع إلى نص القرار الأصلي بالجريدة الرسمية 7422.\n\n**الخطوة التالية:** إرفاق وثيقة الإقامة + طلب وصف تفصيلي للشهادة (Transcript أو Diploma Supplement) لتحديد المدة الحقيقية. في حالة التثبت من 4 سنوات فعلياً، الإحالة إلى مسطرة فردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية / 2 سنوات\n\n| المعيار | الوضع |\n|---|---|\n| البلد | **كندا** ✗ (غير مشمولة) |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. كندا ليست من الدول الخمس المشمولة بالقرارات العامة الصادرة بالجريدة الرسمية 7422 [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. البلد هو المعيار الأول والحاسم.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية. يمكن الاطلاع على القرارات العامة السابقة أو المرتقبة عبر رابط الوزارة للتحقق من وجود قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 4. جدول ملخص\n\n| الحالة | البلد | نوع المؤسسة | منتظمة | نطاق الإعلان | العائق الرئيسي |\n|---|---|---|---|---|---|\n| A | فرنسا | خاصة | نعم | **خارج** | مؤسسة خاصة |\n| B | إسبانيا | عمومية | نعم | **داخل (مشروط)** | غياب وثيقة الإقامة |\n| C | بلجيكا | عمومية | نعم | **داخل (مشروط)** | وثيقة الإقامة غير مرفقة |\n| D | ألمانيا | عمومية | **لا** | **خارج** | الدراسة غير المنتظمة |\n| E | المملكة المتحدة | عمومية | نعم | **داخل (مشروط)** | مدة 4 سنوات + وثيقة الإقامة |\n| F | كندا | عمومية | نعم | **خارج** | بلد غير مشمول |\n\n---\n\n## 5. الوثائق المطلوب التحقق منها عند الاستئناف\n\n- **للجميع (داخل النطاق):** وثيقة رسمية تثبت الإقامة أثناء الدراسة (عقد إيجار، شهادة تسجيل، وثيقة إدارية رسمية).\n- **للجميع:** نسخة من الشهادة تثبت صفتها كـ \"Diplôme étatique\" أو ما يعادلها.\n- **للحالات الهندسية (B, E):** Diploma Supplement أو كشف درجات مفصّل لتحديد مدة الدراسة الفعلية ومستوى الباكالوريا.\n- **للحالة E:** التحقق من الجريدة الرسمية 7422 لاستجلاء كيفية احتساب المدة في النظام البريطاني.\n- **للحالات خارج النطاق (A, D, F):** التقدم بملف المعادلة الفردية عبر المنصة الإلكترونية للوزارة: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\n\n---\n\n## 6. تحفظات منهجية\n\n- الوثيقة المتاحة هي **بلاغ إخباري** للوزارة لا نص القرارات ذاتها. النص التنظيمي الحاسم هو قرارات 1687.25–1691.25 بالجريدة الرسمية 7422 التي لم تكن متاحة ضمن المستندات المحفوظة.\n- لم تُرفق أي مستندات إثبات فعلية بالحالات، وكل الصفات مستقاة من وصف تدريبي خيالي.\n- لا يُعدّ هذا الفرز معادلةً ولا حكماً رسمياً.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZoU1EDiDp8aDk7LcrKvzqL",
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
          "toolUseId": "tooluse_ZoU1EDiDp8aDk7LcrKvzqL",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "53a6a1efa2e5d3517078308e6b832e8f34f1205a91aa5ea6eb82e7d863a1870c",
                    "bytes": 11987
                  },
                  {
                    "path": "bundle/revision-1/screening.csv",
                    "sha256": "6ed54567345e6af85fbfc8aa1eb1fb2b05bd8c45ca959ce89d1bf4fceb06c495",
                    "bytes": 2059
                  },
                  {
                    "path": "bundle/revision-1/source_record.json",
                    "sha256": "64c228b59cd5b104ae4cd6e6dc58b1501d356a740663b1c186128a1d8391a765",
                    "bytes": 599
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح لوصف الحالةC: المؤسسة البلجيكية خاصة وليست عمومية. نوع الشهادة الوطنية والمدة والانتظام وادعاء وجود وثيقة إقامة والتخصص لا تتغير. حدّث الاستنتاج الأولي وخطوة المتابعة دون الحكم على مسارات معادلة لم تتناولها المصادر."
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
    "input_tokens": 48862,
    "output_tokens": 53,
    "total_tokens": 48915,
    "provider_total_tokens": 48915,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 24133,
    "cache_write_input_tokens": 24726
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5536499350000668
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
              "path": "bundle/revision-1/screening.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_vZXzFGL1PX8WTZztcaZeVq",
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
        "inputTokens": 24726,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24133,
    "cacheReadInputTokens": 24133,
    "cacheWriteInputTokenCount": 24726,
    "cacheWriteInputTokens": 24726,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 48915
  },
  "metrics": {
    "latencyMs": 1180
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
            "path": "bundle/revision-1/screening.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_vZXzFGL1PX8WTZztcaZeVq",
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
          "toolUseId": "tooluse_vZXzFGL1PX8WTZztcaZeVq",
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
                        "sha256": "53a6a1efa2e5d3517078308e6b832e8f34f1205a91aa5ea6eb82e7d863a1870c",
                        "bytes": 11987
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "6ed54567345e6af85fbfc8aa1eb1fb2b05bd8c45ca959ce89d1bf4fceb06c495",
                        "bytes": 2059
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "64c228b59cd5b104ae4cd6e6dc58b1501d356a740663b1c186128a1d8391a765",
                        "bytes": 599
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – شرط المؤسسة العمومية غير محقق (المؤسسة خاصة),استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متوفرة حتى بحسب الإفادة,داخل النطاق المبدئي – شهادة مهندس بعد باكالوريا علمية 5 سنوات في مؤسسة عمومية ببلد مشمول,مطلوب: الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة\nC,بلجيكا,true,true,true,3,مُدَّعى (وثيقة غير مرفقة),داخل النطاق المبدئي – إجازة من جامعة عمومية ببلد مشمول,مطلوب: إرفاق وثيقة الإقامة الرسمية لاستكمال التحقق\nD,ألمانيا,true,true,false,3,غير متوفرة,خارج النطاق – شرط الدراسة المنتظمة غير محقق,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة غير مرفقة),داخل النطاق المبدئي – شهادة مهندس من مؤسسة عمومية ببلد مشمول / لكن مدة 4 سنوات تستوجب التحقق من نوع الباكالوريا,مطلوب: التحقق من كون الباكالوريا تقنية أو علمية أو معادلة وإرفاق وثيقة الإقامة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – كندا ليست ضمن الدول الخمس المشمولة بالقرارات العامة,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\n"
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
    "input_tokens": 49940,
    "output_tokens": 52,
    "total_tokens": 49992,
    "provider_total_tokens": 49992,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48859,
    "cache_write_input_tokens": 1080
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1339497629996913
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
            "toolUseId": "tooluse_sjKzLAQx1TQr9rpugU7SCi",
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
        "inputTokens": 1080,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48859,
    "cacheReadInputTokens": 48859,
    "cacheWriteInputTokenCount": 1080,
    "cacheWriteInputTokens": 1080,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 49992
  },
  "metrics": {
    "latencyMs": 781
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_sjKzLAQx1TQr9rpugU7SCi",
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
          "toolUseId": "tooluse_sjKzLAQx1TQr9rpugU7SCi",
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
                        "sha256": "53a6a1efa2e5d3517078308e6b832e8f34f1205a91aa5ea6eb82e7d863a1870c",
                        "bytes": 11987
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "6ed54567345e6af85fbfc8aa1eb1fb2b05bd8c45ca959ce89d1bf4fceb06c495",
                        "bytes": 2059
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "64c228b59cd5b104ae4cd6e6dc58b1501d356a740663b1c186128a1d8391a765",
                        "bytes": 599
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مذكرة مراجعة الفرز الأولي\n\n> **تنبيه:** هذه المذكرة مسودة تدريبية خيالية لأغراض تدريبية فقط. لا تُعدّ شهادة معادلة ولا حكماً رسمياً. الوقائع مستقاة من بيانات تدريبية خيالية.\n\n---\n\n## 1. المصدر التنظيمي\n\nيستند الفرز إلى إعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، والمتعلق بقرارات عامة صدرت بالجريدة الرسمية عدد **7422** المؤرخة في **17 يوليوز 2025**، تحت أرقام **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. شروط الإعلان المستخلصة\n\n### 2.1 الشروط المشتركة (الإجازة والماستر والدكتوراه)\n\nتعادل شهادات الإجازة والماستر والدكتوراه المسلّمة من الجامعات العمومية بالدول الخمس مثيلاتها المغربية، بشرطين إضافيين:\n1. أن تكون **شهادة وطنية** (Diplôme étatique). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n2. أن تكون **محضرة بصفة منتظمة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n3. **إثبات الإقامة:** الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بالبلد المعني. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\n\n### 2.2 شروط خاصة بشهادات الهندسة\n\nتعادل الشهادات المخولة لحمل لقب \"مهندس\" من مؤسسات التعليم العالي العام دبلوم \"مهندس دولة\" المغربي، بشرط إضافي:\n- **مدة الدراسة:** لا تقل عن **5 سنوات بعد الباكالوريا** في **الشعب العلمية أو التقنية أو ما يعادلها**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n- مع توفر شرطَي الشهادة الوطنية والدراسة المنتظمة ووثيقة الإقامة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n### 2.3 الدول المشمولة\n\nخمس دول حصراً:\n- مملكة إسبانيا\n- مملكة بلجيكا\n- المملكة المتحدة\n- جمهورية ألمانيا الاتحادية\n- الجمهورية الفرنسية\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n### 2.4 قيد التخصص\n\nالمعادلة تنطبق في **نفس التخصصات** فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93]\n\n---\n\n## 3. تفصيل الفرز لكل حالة\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | فرنسا ✓ (مشمول) |\n| نوع المؤسسة | **خاصة** ✗ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً \"الجامعات العمومية\" (مؤسسات التعليم العالي العام) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]. المؤسسة الخاصة لا تنطبق عليها القرارات العامة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**وثائق يجب التحقق منها:** شهادة الشهادة الوطنية (Diplôme étatique)، وثيقة الإقامة.\n\n---\n\n### الحالة B – إسبانيا / مهندس / مؤسسة عمومية / 5 سنوات / باكالوريا علمية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | إسبانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 5 سنوات بعد باكالوريا علمية ✓ [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | **غير متوفرة** ✗ |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد ونوع المؤسسة والمدة وطبيعة الباكالوريا. معلق على توفر وثيقة الإقامة.\n\n**الخطوة التالية:** مطالبة صاحب الملف بالإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بإسبانيا.\n\n**وثائق يجب التحقق منها:** وثيقة الإقامة الرسمية، توصيف الشهادة كـ\"Diplôme étatique\"، شهادة الباكالوريا (علمية).\n\n---\n\n### الحالة C – بلجيكا / إجازة / مؤسسة عمومية / 3 سنوات\n\n| المعيار | الوضع |\n|---|---|\n| البلد | بلجيكا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 3 سنوات (الإجازة لا تشترط الإعلان حداً أدنى غير المعتاد) ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً. الإجازة من جامعة عمومية ببلجيكا مشمولة بالقرارات العامة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L85-L86].\n\n**الخطوة التالية:** مطالبة صاحب الملف بإرفاق وثيقة الإقامة الرسمية.\n\n**وثائق يجب التحقق منها:** وثيقة الإقامة الرسمية، توصيف الشهادة كـ\"Diplôme étatique\".\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / مؤسسة عمومية / دراسة غير منتظمة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | ألمانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | **لا** ✗ |\n| وثيقة الإقامة | غير متوفرة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً أن تكون الشهادة \"محضرة بصفة منتظمة\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الحالة تصف الدراسة بأنها غير منتظمة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**ملاحظة:** حتى لو أُعيد النظر في وصف \"غير منتظمة\"، يبقى غياب وثيقة الإقامة عقبةً مستقلة. مطلوب توضيح إضافي حول طبيعة الدراسة قبل إعادة تصنيف الحالة.\n\n---\n\n### الحالة E – المملكة المتحدة / مهندس / مؤسسة عمومية / 4 سنوات / باكالوريا تقنية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | المملكة المتحدة ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | **4 سنوات** – أقل من الحد المنصوص (5 سنوات) ✗ مبدئياً |\n| نوع الباكالوريا | تقنية ✓ (مشمول بالشرط) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد والمؤسسة وطبيعة الباكالوريا، لكن **مدة 4 سنوات تطرح إشكالاً** لأن الإعلان يشترط \"ألا تقل مدة الدراسة عن 5 سنوات\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91].\n\n**نقطة تحقق حرجة:** هل تشمل السنوات الأربع مرحلة التدريب الميداني أو الرسالة بشكل مستقل؟ وهل توصيف الشهادة في النظام البريطاني (MEng مثلاً) يعادل فعلياً 5 سنوات تراكمية؟ هذا التحقق يستلزم الرجوع إلى نص القرار الأصلي بالجريدة الرسمية 7422.\n\n**الخطوة التالية:** إرفاق وثيقة الإقامة + طلب وصف تفصيلي للشهادة (Transcript أو Diploma Supplement) لتحديد المدة الحقيقية. في حالة التثبت من 4 سنوات فعلياً، الإحالة إلى مسطرة فردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية / 2 سنوات\n\n| المعيار | الوضع |\n|---|---|\n| البلد | **كندا** ✗ (غير مشمولة) |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. كندا ليست من الدول الخمس المشمولة بالقرارات العامة الصادرة بالجريدة الرسمية 7422 [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. البلد هو المعيار الأول والحاسم.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية. يمكن الاطلاع على القرارات العامة السابقة أو المرتقبة عبر رابط الوزارة للتحقق من وجود قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 4. جدول ملخص\n\n| الحالة | البلد | نوع المؤسسة | منتظمة | نطاق الإعلان | العائق الرئيسي |\n|---|---|---|---|---|---|\n| A | فرنسا | خاصة | نعم | **خارج** | مؤسسة خاصة |\n| B | إسبانيا | عمومية | نعم | **داخل (مشروط)** | غياب وثيقة الإقامة |\n| C | بلجيكا | عمومية | نعم | **داخل (مشروط)** | وثيقة الإقامة غير مرفقة |\n| D | ألمانيا | عمومية | **لا** | **خارج** | الدراسة غير المنتظمة |\n| E | المملكة المتحدة | عمومية | نعم | **داخل (مشروط)** | مدة 4 سنوات + وثيقة الإقامة |\n| F | كندا | عمومية | نعم | **خارج** | بلد غير مشمول |\n\n---\n\n## 5. الوثائق المطلوب التحقق منها عند الاستئناف\n\n- **للجميع (داخل النطاق):** وثيقة رسمية تثبت الإقامة أثناء الدراسة (عقد إيجار، شهادة تسجيل، وثيقة إدارية رسمية).\n- **للجميع:** نسخة من الشهادة تثبت صفتها كـ \"Diplôme étatique\" أو ما يعادلها.\n- **للحالات الهندسية (B, E):** Diploma Supplement أو كشف درجات مفصّل لتحديد مدة الدراسة الفعلية ومستوى الباكالوريا.\n- **للحالة E:** التحقق من الجريدة الرسمية 7422 لاستجلاء كيفية احتساب المدة في النظام البريطاني.\n- **للحالات خارج النطاق (A, D, F):** التقدم بملف المعادلة الفردية عبر المنصة الإلكترونية للوزارة: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\n\n---\n\n## 6. تحفظات منهجية\n\n- الوثيقة المتاحة هي **بلاغ إخباري** للوزارة لا نص القرارات ذاتها. النص التنظيمي الحاسم هو قرارات 1687.25–1691.25 بالجريدة الرسمية 7422 التي لم تكن متاحة ضمن المستندات المحفوظة.\n- لم تُرفق أي مستندات إثبات فعلية بالحالات، وكل الصفات مستقاة من وصف تدريبي خيالي.\n- لا يُعدّ هذا الفرز معادلةً ولا حكماً رسمياً.\n"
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
    "input_tokens": 55182,
    "output_tokens": 54,
    "total_tokens": 55236,
    "provider_total_tokens": 55236,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49939,
    "cache_write_input_tokens": 5242
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4096594330003427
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
              "path": "bundle/revision-1/source_record.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_osDXsjnWbtsfLB7JviqB1W",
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
        "inputTokens": 5242,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49939,
    "cacheReadInputTokens": 49939,
    "cacheWriteInputTokenCount": 5242,
    "cacheWriteInputTokens": 5242,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 55236
  },
  "metrics": {
    "latencyMs": 1075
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
            "path": "bundle/revision-1/source_record.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_osDXsjnWbtsfLB7JviqB1W",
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
          "toolUseId": "tooluse_osDXsjnWbtsfLB7JviqB1W",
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
                        "sha256": "53a6a1efa2e5d3517078308e6b832e8f34f1205a91aa5ea6eb82e7d863a1870c",
                        "bytes": 11987
                      },
                      {
                        "path": "bundle/revision-1/screening.csv",
                        "sha256": "6ed54567345e6af85fbfc8aa1eb1fb2b05bd8c45ca959ce89d1bf4fceb06c495",
                        "bytes": 2059
                      },
                      {
                        "path": "bundle/revision-1/source_record.json",
                        "sha256": "64c228b59cd5b104ae4cd6e6dc58b1501d356a740663b1c186128a1d8391a765",
                        "bytes": 599
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/source_record.json",
                "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"القيم null تعني أن المعادلة الفردية لم تُقرَّر ولا يمكن تأكيدها من هذه الوثيقة. هذا السجل للأغراض التدريبية فقط وليس قراراً رسمياً.\"\n}\n"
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
    "input_tokens": 55764,
    "output_tokens": 6715,
    "total_tokens": 62479,
    "provider_total_tokens": 62479,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55181,
    "cache_write_input_tokens": 582
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 55.4047222549998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد. أُحدِّث الآن الحالة C في الملفات الثلاثة: `public_institution` تصبح `false`، والاستنتاج يتغير إلى خارج النطاق بسبب شرط المؤسسة العمومية، وخطوة المتابعة تتغير وفق ذلك. كل ما عدا ذلك يبقى حرفياً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "screening-bundle-v2-caseC-private",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "screening.csv",
                  "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – شرط المؤسسة العمومية غير محقق (المؤسسة خاصة),استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متوفرة حتى بحسب الإفادة,داخل النطاق المبدئي – شهادة مهندس بعد باكالوريا علمية 5 سنوات في مؤسسة عمومية ببلد مشمول,مطلوب: الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة\nC,بلجيكا,false,true,true,3,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – شرط المؤسسة العمومية غير محقق (المؤسسة خاصة),استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nD,ألمانيا,true,true,false,3,غير متوفرة,خارج النطاق – شرط الدراسة المنتظمة غير محقق,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة غير مرفقة),داخل النطاق المبدئي – شهادة مهندس من مؤسسة عمومية ببلد مشمول / لكن مدة 4 سنوات تستوجب التحقق من نوع الباكالوريا,مطلوب: التحقق من كون الباكالوريا تقنية أو علمية أو معادلة وإرفاق وثيقة الإقامة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – كندا ليست ضمن الدول الخمس المشمولة بالقرارات العامة,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\n"
                },
                {
                  "name": "source_record.json",
                  "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"القيم null تعني أن المعادلة الفردية لم تُقرَّر ولا يمكن تأكيدها من هذه الوثيقة. هذا السجل للأغراض التدريبية فقط وليس قراراً رسمياً.\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مذكرة مراجعة الفرز الأولي\n\n> **تنبيه:** هذه المذكرة مسودة تدريبية خيالية لأغراض تدريبية فقط. لا تُعدّ شهادة معادلة ولا حكماً رسمياً. الوقائع مستقاة من بيانات تدريبية خيالية.\n\n---\n\n## 1. المصدر التنظيمي\n\nيستند الفرز إلى إعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، والمتعلق بقرارات عامة صدرت بالجريدة الرسمية عدد **7422** المؤرخة في **17 يوليوز 2025**، تحت أرقام **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. شروط الإعلان المستخلصة\n\n### 2.1 الشروط المشتركة (الإجازة والماستر والدكتوراه)\n\nتعادل شهادات الإجازة والماستر والدكتوراه المسلّمة من الجامعات العمومية بالدول الخمس مثيلاتها المغربية، بشرطين إضافيين:\n1. أن تكون **شهادة وطنية** (Diplôme étatique). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n2. أن تكون **محضرة بصفة منتظمة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n3. **إثبات الإقامة:** الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بالبلد المعني. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\n\n### 2.2 شروط خاصة بشهادات الهندسة\n\nتعادل الشهادات المخولة لحمل لقب \"مهندس\" من مؤسسات التعليم العالي العام دبلوم \"مهندس دولة\" المغربي، بشرط إضافي:\n- **مدة الدراسة:** لا تقل عن **5 سنوات بعد الباكالوريا** في **الشعب العلمية أو التقنية أو ما يعادلها**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n- مع توفر شرطَي الشهادة الوطنية والدراسة المنتظمة ووثيقة الإقامة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n### 2.3 الدول المشمولة\n\nخمس دول حصراً:\n- مملكة إسبانيا\n- مملكة بلجيكا\n- المملكة المتحدة\n- جمهورية ألمانيا الاتحادية\n- الجمهورية الفرنسية\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n### 2.4 قيد التخصص\n\nالمعادلة تنطبق في **نفس التخصصات** فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93]\n\n---\n\n## 3. تفصيل الفرز لكل حالة\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | فرنسا ✓ (مشمول) |\n| نوع المؤسسة | **خاصة** ✗ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً \"الجامعات العمومية\" (مؤسسات التعليم العالي العام) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]. المؤسسة الخاصة لا تنطبق عليها القرارات العامة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**وثائق يجب التحقق منها:** شهادة الشهادة الوطنية (Diplôme étatique)، وثيقة الإقامة.\n\n---\n\n### الحالة B – إسبانيا / مهندس / مؤسسة عمومية / 5 سنوات / باكالوريا علمية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | إسبانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 5 سنوات بعد باكالوريا علمية ✓ [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | **غير متوفرة** ✗ |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد ونوع المؤسسة والمدة وطبيعة الباكالوريا. معلق على توفر وثيقة الإقامة.\n\n**الخطوة التالية:** مطالبة صاحب الملف بالإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بإسبانيا.\n\n**وثائق يجب التحقق منها:** وثيقة الإقامة الرسمية، توصيف الشهادة كـ\"Diplôme étatique\"، شهادة الباكالوريا (علمية).\n\n---\n\n### الحالة C – بلجيكا / إجازة / مؤسسة خاصة / 3 سنوات\n\n> **ملاحظة التحديث (المراجعة 2):** صُحِّح وصف المؤسسة من \"عمومية\" إلى **خاصة** بناءً على تصحيح صاحب المهمة. جميع الصفات الأخرى (الشهادة الوطنية، الانتظام، المدة، ادعاء وثيقة الإقامة، التخصص) لم تتغير.\n\n| المعيار | الوضع |\n|---|---|\n| البلد | بلجيكا ✓ (مشمول) |\n| نوع المؤسسة | **خاصة** ✗ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 3 سنوات ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً أن تكون الشهادات مسلَّمة من \"الجامعات العمومية\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]. المؤسسة الخاصة لا تندرج ضمن نطاق القرارات العامة، بصرف النظر عن استيفاء شرطَي الشهادة الوطنية والانتظام.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**وثائق يجب التحقق منها عند الإحالة الفردية:** نسخة من الشهادة (Diplôme étatique)، وثيقة الإقامة، كشف الدرجات التفصيلي.\n\n**تحفظ منهجي:** لم تتناول المصادر المتاحة مسارات المعادلة الفردية بالتفصيل؛ لا يُستنتج من هذا الفرز حكم على إمكانية أو عدم إمكانية قبول الطلب عبر مسطرة فردية.\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / مؤسسة عمومية / دراسة غير منتظمة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | ألمانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | **لا** ✗ |\n| وثيقة الإقامة | غير متوفرة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً أن تكون الشهادة \"محضرة بصفة منتظمة\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الحالة تصف الدراسة بأنها غير منتظمة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**ملاحظة:** حتى لو أُعيد النظر في وصف \"غير منتظمة\"، يبقى غياب وثيقة الإقامة عقبةً مستقلة. مطلوب توضيح إضافي حول طبيعة الدراسة قبل إعادة تصنيف الحالة.\n\n---\n\n### الحالة E – المملكة المتحدة / مهندس / مؤسسة عمومية / 4 سنوات / باكالوريا تقنية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | المملكة المتحدة ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | **4 سنوات** – أقل من الحد المنصوص (5 سنوات) ✗ مبدئياً |\n| نوع الباكالوريا | تقنية ✓ (مشمول بالشرط) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد والمؤسسة وطبيعة الباكالوريا، لكن **مدة 4 سنوات تطرح إشكالاً** لأن الإعلان يشترط \"ألا تقل مدة الدراسة عن 5 سنوات\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91].\n\n**نقطة تحقق حرجة:** هل تشمل السنوات الأربع مرحلة التدريب الميداني أو الرسالة بشكل مستقل؟ وهل توصيف الشهادة في النظام البريطاني (MEng مثلاً) يعادل فعلياً 5 سنوات تراكمية؟ هذا التحقق يستلزم الرجوع إلى نص القرار الأصلي بالجريدة الرسمية 7422.\n\n**الخطوة التالية:** إرفاق وثيقة الإقامة + طلب وصف تفصيلي للشهادة (Transcript أو Diploma Supplement) لتحديد المدة الحقيقية. في حالة التثبت من 4 سنوات فعلياً، الإحالة إلى مسطرة فردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية / 2 سنوات\n\n| المعيار | الوضع |\n|---|---|\n| البلد | **كندا** ✗ (غير مشمولة) |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. كندا ليست من الدول الخمس المشمولة بالقرارات العامة الصادرة بالجريدة الرسمية 7422 [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. البلد هو المعيار الأول والحاسم.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية. يمكن الاطلاع على القرارات العامة السابقة أو المرتقبة عبر رابط الوزارة للتحقق من وجود قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 4. جدول ملخص\n\n| الحالة | البلد | نوع المؤسسة | منتظمة | نطاق الإعلان | العائق الرئيسي |\n|---|---|---|---|---|---|\n| A | فرنسا | خاصة | نعم | **خارج** | مؤسسة خاصة |\n| B | إسبانيا | عمومية | نعم | **داخل (مشروط)** | غياب وثيقة الإقامة |\n| C | بلجيكا | **خاصة** | نعم | **خارج** | مؤسسة خاصة |\n| D | ألمانيا | عمومية | **لا** | **خارج** | الدراسة غير المنتظمة |\n| E | المملكة المتحدة | عمومية | نعم | **داخل (مشروط)** | مدة 4 سنوات + وثيقة الإقامة |\n| F | كندا | عمومية | نعم | **خارج** | بلد غير مشمول |\n\n---\n\n## 5. الوثائق المطلوب التحقق منها عند الاستئناف\n\n- **للجميع (داخل النطاق):** وثيقة رسمية تثبت الإقامة أثناء الدراسة (عقد إيجار، شهادة تسجيل، وثيقة إدارية رسمية).\n- **للجميع:** نسخة من الشهادة تثبت صفتها كـ \"Diplôme étatique\" أو ما يعادلها.\n- **للحالات الهندسية (B, E):** Diploma Supplement أو كشف درجات مفصّل لتحديد مدة الدراسة الفعلية ومستوى الباكالوريا.\n- **للحالة E:** التحقق من الجريدة الرسمية 7422 لاستجلاء كيفية احتساب المدة في النظام البريطاني.\n- **للحالات خارج النطاق (A, C, D, F):** التقدم بملف المعادلة الفردية عبر المنصة الإلكترونية للوزارة: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\n\n---\n\n## 6. تحفظات منهجية\n\n- الوثيقة المتاحة هي **بلاغ إخباري** للوزارة لا نص القرارات ذاتها. النص التنظيمي الحاسم هو قرارات 1687.25–1691.25 بالجريدة الرسمية 7422 التي لم تكن متاحة ضمن المستندات المحفوظة.\n- لم تُرفق أي مستندات إثبات فعلية بالحالات، وكل الصفات مستقاة من وصف تدريبي خيالي.\n- لا يُعدّ هذا الفرز معادلةً ولا حكماً رسمياً.\n- المراجعة 2: التعديل الوحيد هو تصحيح وصف مؤسسة الحالة C من \"عمومية\" إلى \"خاصة\" وما ينجر عنه من تغيير الاستنتاج المبدئي وخطوة المتابعة.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_kzLoSZVCQrnfVAY7bjWGNb",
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
        "inputTokens": 582,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55181,
    "cacheReadInputTokens": 55181,
    "cacheWriteInputTokenCount": 582,
    "cacheWriteInputTokens": 582,
    "inputTokens": 1,
    "outputTokens": 6715,
    "serverToolUsage": {},
    "totalTokens": 62479
  },
  "metrics": {
    "latencyMs": 55011
  }
}
```

### Model text, verbatim

جيد. أُحدِّث الآن الحالة C في الملفات الثلاثة: `public_institution` تصبح `false`، والاستنتاج يتغير إلى خارج النطاق بسبب شرط المؤسسة العمومية، وخطوة المتابعة تتغير وفق ذلك. كل ما عدا ذلك يبقى حرفياً.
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
        "text": "جيد. أُحدِّث الآن الحالة C في الملفات الثلاثة: `public_institution` تصبح `false`، والاستنتاج يتغير إلى خارج النطاق بسبب شرط المؤسسة العمومية، وخطوة المتابعة تتغير وفق ذلك. كل ما عدا ذلك يبقى حرفياً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "screening-bundle-v2-caseC-private",
            "expected_revision": 1,
            "texts": [
              {
                "name": "screening.csv",
                "content": "case_id,country,public_institution,national_degree,regular_study,study_years,residence_evidence,announced_scope_assessment,next_step\nA,فرنسا,false,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – شرط المؤسسة العمومية غير محقق (المؤسسة خاصة),استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nB,إسبانيا,true,true,true,5,غير متوفرة حتى بحسب الإفادة,داخل النطاق المبدئي – شهادة مهندس بعد باكالوريا علمية 5 سنوات في مؤسسة عمومية ببلد مشمول,مطلوب: الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة\nC,بلجيكا,false,true,true,3,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – شرط المؤسسة العمومية غير محقق (المؤسسة خاصة),استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nD,ألمانيا,true,true,false,3,غير متوفرة,خارج النطاق – شرط الدراسة المنتظمة غير محقق,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\nE,المملكة المتحدة,true,true,true,4,مُدَّعى (وثيقة غير مرفقة),داخل النطاق المبدئي – شهادة مهندس من مؤسسة عمومية ببلد مشمول / لكن مدة 4 سنوات تستوجب التحقق من نوع الباكالوريا,مطلوب: التحقق من كون الباكالوريا تقنية أو علمية أو معادلة وإرفاق وثيقة الإقامة\nF,كندا,true,true,true,2,مُدَّعى (وثيقة غير مرفقة),خارج النطاق – كندا ليست ضمن الدول الخمس المشمولة بالقرارات العامة,استبعاد من مسار القرار العام؛ إحالة إلى مسطرة المعادلة الفردية\n"
              },
              {
                "name": "source_record.json",
                "content": "{\n  \"gazette_number\": \"7422\",\n  \"gazette_date\": \"2025-07-17\",\n  \"decision_date\": \"2025-07-01\",\n  \"decision_ids\": [\"1687.25\", \"1688.25\", \"1689.25\", \"1690.25\", \"1691.25\"],\n  \"engineering_minimum_post_bac_years\": 5,\n  \"confirmed_individual_equivalences\": {\n    \"A\": null,\n    \"B\": null,\n    \"C\": null,\n    \"D\": null,\n    \"E\": null,\n    \"F\": null\n  },\n  \"_note\": \"القيم null تعني أن المعادلة الفردية لم تُقرَّر ولا يمكن تأكيدها من هذه الوثيقة. هذا السجل للأغراض التدريبية فقط وليس قراراً رسمياً.\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مذكرة مراجعة الفرز الأولي\n\n> **تنبيه:** هذه المذكرة مسودة تدريبية خيالية لأغراض تدريبية فقط. لا تُعدّ شهادة معادلة ولا حكماً رسمياً. الوقائع مستقاة من بيانات تدريبية خيالية.\n\n---\n\n## 1. المصدر التنظيمي\n\nيستند الفرز إلى إعلان وزارة التعليم العالي والبحث العلمي والابتكار المنشور بتاريخ 25 يوليوز 2025، والمتعلق بقرارات عامة صدرت بالجريدة الرسمية عدد **7422** المؤرخة في **17 يوليوز 2025**، تحت أرقام **1687.25 و1688.25 و1689.25 و1690.25 و1691.25**، مؤرخة في **فاتح يوليوز 2025**.\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]\n\n---\n\n## 2. شروط الإعلان المستخلصة\n\n### 2.1 الشروط المشتركة (الإجازة والماستر والدكتوراه)\n\nتعادل شهادات الإجازة والماستر والدكتوراه المسلّمة من الجامعات العمومية بالدول الخمس مثيلاتها المغربية، بشرطين إضافيين:\n1. أن تكون **شهادة وطنية** (Diplôme étatique). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n2. أن تكون **محضرة بصفة منتظمة**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]\n3. **إثبات الإقامة:** الإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بالبلد المعني. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87-L87]\n\n### 2.2 شروط خاصة بشهادات الهندسة\n\nتعادل الشهادات المخولة لحمل لقب \"مهندس\" من مؤسسات التعليم العالي العام دبلوم \"مهندس دولة\" المغربي، بشرط إضافي:\n- **مدة الدراسة:** لا تقل عن **5 سنوات بعد الباكالوريا** في **الشعب العلمية أو التقنية أو ما يعادلها**. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n- مع توفر شرطَي الشهادة الوطنية والدراسة المنتظمة ووثيقة الإقامة. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]\n\n### 2.3 الدول المشمولة\n\nخمس دول حصراً:\n- مملكة إسبانيا\n- مملكة بلجيكا\n- المملكة المتحدة\n- جمهورية ألمانيا الاتحادية\n- الجمهورية الفرنسية\n\n[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]\n\n### 2.4 قيد التخصص\n\nالمعادلة تنطبق في **نفس التخصصات** فقط. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93]\n\n---\n\n## 3. تفصيل الفرز لكل حالة\n\n### الحالة A – فرنسا / ماستر / مؤسسة خاصة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | فرنسا ✓ (مشمول) |\n| نوع المؤسسة | **خاصة** ✗ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً \"الجامعات العمومية\" (مؤسسات التعليم العالي العام) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]. المؤسسة الخاصة لا تنطبق عليها القرارات العامة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**وثائق يجب التحقق منها:** شهادة الشهادة الوطنية (Diplôme étatique)، وثيقة الإقامة.\n\n---\n\n### الحالة B – إسبانيا / مهندس / مؤسسة عمومية / 5 سنوات / باكالوريا علمية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | إسبانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 5 سنوات بعد باكالوريا علمية ✓ [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | **غير متوفرة** ✗ |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد ونوع المؤسسة والمدة وطبيعة الباكالوريا. معلق على توفر وثيقة الإقامة.\n\n**الخطوة التالية:** مطالبة صاحب الملف بالإدلاء بوثيقة رسمية تثبت الإقامة أثناء الدراسة بإسبانيا.\n\n**وثائق يجب التحقق منها:** وثيقة الإقامة الرسمية، توصيف الشهادة كـ\"Diplôme étatique\"، شهادة الباكالوريا (علمية).\n\n---\n\n### الحالة C – بلجيكا / إجازة / مؤسسة خاصة / 3 سنوات\n\n> **ملاحظة التحديث (المراجعة 2):** صُحِّح وصف المؤسسة من \"عمومية\" إلى **خاصة** بناءً على تصحيح صاحب المهمة. جميع الصفات الأخرى (الشهادة الوطنية، الانتظام، المدة، ادعاء وثيقة الإقامة، التخصص) لم تتغير.\n\n| المعيار | الوضع |\n|---|---|\n| البلد | بلجيكا ✓ (مشمول) |\n| نوع المؤسسة | **خاصة** ✗ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | 3 سنوات ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً أن تكون الشهادات مسلَّمة من \"الجامعات العمومية\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]. المؤسسة الخاصة لا تندرج ضمن نطاق القرارات العامة، بصرف النظر عن استيفاء شرطَي الشهادة الوطنية والانتظام.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**وثائق يجب التحقق منها عند الإحالة الفردية:** نسخة من الشهادة (Diplôme étatique)، وثيقة الإقامة، كشف الدرجات التفصيلي.\n\n**تحفظ منهجي:** لم تتناول المصادر المتاحة مسارات المعادلة الفردية بالتفصيل؛ لا يُستنتج من هذا الفرز حكم على إمكانية أو عدم إمكانية قبول الطلب عبر مسطرة فردية.\n\n---\n\n### الحالة D – ألمانيا / دكتوراه / مؤسسة عمومية / دراسة غير منتظمة\n\n| المعيار | الوضع |\n|---|---|\n| البلد | ألمانيا ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | **لا** ✗ |\n| وثيقة الإقامة | غير متوفرة |\n\n**الحكم المبدئي:** خارج النطاق. الإعلان يشترط صراحةً أن تكون الشهادة \"محضرة بصفة منتظمة\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]. الحالة تصف الدراسة بأنها غير منتظمة.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية.\n\n**ملاحظة:** حتى لو أُعيد النظر في وصف \"غير منتظمة\"، يبقى غياب وثيقة الإقامة عقبةً مستقلة. مطلوب توضيح إضافي حول طبيعة الدراسة قبل إعادة تصنيف الحالة.\n\n---\n\n### الحالة E – المملكة المتحدة / مهندس / مؤسسة عمومية / 4 سنوات / باكالوريا تقنية\n\n| المعيار | الوضع |\n|---|---|\n| البلد | المملكة المتحدة ✓ |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| مدة الدراسة | **4 سنوات** – أقل من الحد المنصوص (5 سنوات) ✗ مبدئياً |\n| نوع الباكالوريا | تقنية ✓ (مشمول بالشرط) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91] |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** داخل النطاق مبدئياً من حيث البلد والمؤسسة وطبيعة الباكالوريا، لكن **مدة 4 سنوات تطرح إشكالاً** لأن الإعلان يشترط \"ألا تقل مدة الدراسة عن 5 سنوات\" [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91-L91].\n\n**نقطة تحقق حرجة:** هل تشمل السنوات الأربع مرحلة التدريب الميداني أو الرسالة بشكل مستقل؟ وهل توصيف الشهادة في النظام البريطاني (MEng مثلاً) يعادل فعلياً 5 سنوات تراكمية؟ هذا التحقق يستلزم الرجوع إلى نص القرار الأصلي بالجريدة الرسمية 7422.\n\n**الخطوة التالية:** إرفاق وثيقة الإقامة + طلب وصف تفصيلي للشهادة (Transcript أو Diploma Supplement) لتحديد المدة الحقيقية. في حالة التثبت من 4 سنوات فعلياً، الإحالة إلى مسطرة فردية.\n\n---\n\n### الحالة F – كندا / ماستر / مؤسسة عمومية / 2 سنوات\n\n| المعيار | الوضع |\n|---|---|\n| البلد | **كندا** ✗ (غير مشمولة) |\n| نوع المؤسسة | عمومية ✓ |\n| الشهادة الوطنية | نعم ✓ |\n| الدراسة المنتظمة | نعم ✓ |\n| وثيقة الإقامة | مُدَّعاة، غير مرفقة |\n\n**الحكم المبدئي:** خارج النطاق. كندا ليست من الدول الخمس المشمولة بالقرارات العامة الصادرة بالجريدة الرسمية 7422 [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L84-L85]. البلد هو المعيار الأول والحاسم.\n\n**الخطوة التالية:** إحالة إلى مسطرة المعادلة الفردية. يمكن الاطلاع على القرارات العامة السابقة أو المرتقبة عبر رابط الوزارة للتحقق من وجود قرار عام مستقبلي يشمل كندا [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94].\n\n---\n\n## 4. جدول ملخص\n\n| الحالة | البلد | نوع المؤسسة | منتظمة | نطاق الإعلان | العائق الرئيسي |\n|---|---|---|---|---|---|\n| A | فرنسا | خاصة | نعم | **خارج** | مؤسسة خاصة |\n| B | إسبانيا | عمومية | نعم | **داخل (مشروط)** | غياب وثيقة الإقامة |\n| C | بلجيكا | **خاصة** | نعم | **خارج** | مؤسسة خاصة |\n| D | ألمانيا | عمومية | **لا** | **خارج** | الدراسة غير المنتظمة |\n| E | المملكة المتحدة | عمومية | نعم | **داخل (مشروط)** | مدة 4 سنوات + وثيقة الإقامة |\n| F | كندا | عمومية | نعم | **خارج** | بلد غير مشمول |\n\n---\n\n## 5. الوثائق المطلوب التحقق منها عند الاستئناف\n\n- **للجميع (داخل النطاق):** وثيقة رسمية تثبت الإقامة أثناء الدراسة (عقد إيجار، شهادة تسجيل، وثيقة إدارية رسمية).\n- **للجميع:** نسخة من الشهادة تثبت صفتها كـ \"Diplôme étatique\" أو ما يعادلها.\n- **للحالات الهندسية (B, E):** Diploma Supplement أو كشف درجات مفصّل لتحديد مدة الدراسة الفعلية ومستوى الباكالوريا.\n- **للحالة E:** التحقق من الجريدة الرسمية 7422 لاستجلاء كيفية احتساب المدة في النظام البريطاني.\n- **للحالات خارج النطاق (A, C, D, F):** التقدم بملف المعادلة الفردية عبر المنصة الإلكترونية للوزارة: https://www.enssup.gov.ma/en/publications/categories/equivalence [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]\n\n---\n\n## 6. تحفظات منهجية\n\n- الوثيقة المتاحة هي **بلاغ إخباري** للوزارة لا نص القرارات ذاتها. النص التنظيمي الحاسم هو قرارات 1687.25–1691.25 بالجريدة الرسمية 7422 التي لم تكن متاحة ضمن المستندات المحفوظة.\n- لم تُرفق أي مستندات إثبات فعلية بالحالات، وكل الصفات مستقاة من وصف تدريبي خيالي.\n- لا يُعدّ هذا الفرز معادلةً ولا حكماً رسمياً.\n- المراجعة 2: التعديل الوحيد هو تصحيح وصف مؤسسة الحالة C من \"عمومية\" إلى \"خاصة\" وما ينجر عنه من تغيير الاستنتاج المبدئي وخطوة المتابعة.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_kzLoSZVCQrnfVAY7bjWGNb",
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
          "toolUseId": "tooluse_kzLoSZVCQrnfVAY7bjWGNb",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "84917f0b4f30f4c28c6395a1f1c47ffde92ee03b1fb0c75ff0f11bd82bf3c911",
                    "bytes": 12990
                  },
                  {
                    "path": "bundle/revision-2/screening.csv",
                    "sha256": "8b12f2d0cbc61c17f165fbc750ec266ab0a681358c09b11efd1d9b67eb0d49bf",
                    "bytes": 2088
                  },
                  {
                    "path": "bundle/revision-2/source_record.json",
                    "sha256": "64c228b59cd5b104ae4cd6e6dc58b1501d356a740663b1c186128a1d8391a765",
                    "bytes": 599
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 82268,
    "output_tokens": 610,
    "total_tokens": 82878,
    "provider_total_tokens": 82878,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55763,
    "cache_write_input_tokens": 26504
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 9.123204166000505
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمت الحزمة. إليك ملخص التغييرات وأسبابها:\n\n---\n\n## ما تغيّر في المراجعة 2 — الحالة C فقط\n\n### التغيير الوحيد: وصف المؤسسة\n`public_institution` انتقلت من `true` → `false` بناءً على تصحيحك.\n\n### الأثر على الفرز (مستند إلى الإعلان)\n\nالإعلان يشترط صراحةً أن تكون الشهادة مسلَّمة من **\"الجامعات العمومية\"** (مؤسسات التعليم العالي العام) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]، وهو الشرط ذاته الذي أخرج الحالة A من نطاق القرارات العامة رغم أن بلدها (فرنسا) مشمول. المؤسسة الخاصة لا تُغطّيها القرارات العامة بصرف النظر عن استيفاء باقي الشروط.\n\n| الحالة C | قبل التصحيح | بعد التصحيح |\n|---|---|---|\n| `public_institution` | `true` | `false` |\n| `announced_scope_assessment` | داخل النطاق المبدئي | **خارج النطاق** |\n| `next_step` | طلب وثيقة إقامة | **إحالة إلى مسطرة فردية** |\n\n### ما لم يتغيّر\nجميع الصفات الأخرى (الشهادة الوطنية، الانتظام، المدة، ادعاء الإقامة، التخصص، الجداول الأخرى) بقيت حرفياً. `source_record.json` لم يُمَس لأن البلد والقرارات لم تتأثر.\n\n---\n\n## مسارات الملفات\n\n```\nbundle/revision-2/screening.csv\nbundle/revision-2/source_record.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 26504,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55763,
    "cacheReadInputTokens": 55763,
    "cacheWriteInputTokenCount": 26504,
    "cacheWriteInputTokens": 26504,
    "inputTokens": 1,
    "outputTokens": 610,
    "serverToolUsage": {},
    "totalTokens": 82878
  },
  "metrics": {
    "latencyMs": 8545
  }
}
````

### Model text, verbatim

تمت الحزمة. إليك ملخص التغييرات وأسبابها:

---

## ما تغيّر في المراجعة 2 — الحالة C فقط

### التغيير الوحيد: وصف المؤسسة
`public_institution` انتقلت من `true` → `false` بناءً على تصحيحك.

### الأثر على الفرز (مستند إلى الإعلان)

الإعلان يشترط صراحةً أن تكون الشهادة مسلَّمة من **"الجامعات العمومية"** (مؤسسات التعليم العالي العام) [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L86]، وهو الشرط ذاته الذي أخرج الحالة A من نطاق القرارات العامة رغم أن بلدها (فرنسا) مشمول. المؤسسة الخاصة لا تُغطّيها القرارات العامة بصرف النظر عن استيفاء باقي الشروط.

| الحالة C | قبل التصحيح | بعد التصحيح |
|---|---|---|
| `public_institution` | `true` | `false` |
| `announced_scope_assessment` | داخل النطاق المبدئي | **خارج النطاق** |
| `next_step` | طلب وثيقة إقامة | **إحالة إلى مسطرة فردية** |

### ما لم يتغيّر
جميع الصفات الأخرى (الشهادة الوطنية، الانتظام، المدة، ادعاء الإقامة، التخصص، الجداول الأخرى) بقيت حرفياً. `source_record.json` لم يُمَس لأن البلد والقرارات لم تتأثر.

---

## مسارات الملفات

```
bundle/revision-2/screening.csv
bundle/revision-2/source_record.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 10,
    "agent_steps": 14,
    "user_turns": 2,
    "input_tokens": 384747,
    "output_tokens": 14239,
    "total_tokens": 398986,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 11,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 384747,
      "output_tokens": 14239,
      "total_tokens": 398986
    },
    "bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 310235,
      "cache_write_input_tokens": 74495,
      "output_tokens": 14239
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 310235,
      "cache_write_input_tokens": 74495,
      "output_tokens": 14239
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 11987 bytes; SHA-256 `53a6a1efa2e5d3517078308e6b832e8f34f1205a91aa5ea6eb82e7d863a1870c`.

- [bundle/revision-1/screening.csv](artifacts/bundle/revision-1/screening.csv) — 2059 bytes; SHA-256 `6ed54567345e6af85fbfc8aa1eb1fb2b05bd8c45ca959ce89d1bf4fceb06c495`.

- [bundle/revision-1/source_record.json](artifacts/bundle/revision-1/source_record.json) — 599 bytes; SHA-256 `64c228b59cd5b104ae4cd6e6dc58b1501d356a740663b1c186128a1d8391a765`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 12990 bytes; SHA-256 `84917f0b4f30f4c28c6395a1f1c47ffde92ee03b1fb0c75ff0f11bd82bf3c911`.

- [bundle/revision-2/screening.csv](artifacts/bundle/revision-2/screening.csv) — 2088 bytes; SHA-256 `8b12f2d0cbc61c17f165fbc750ec266ab0a681358c09b11efd1d9b67eb0d49bf`.

- [bundle/revision-2/source_record.json](artifacts/bundle/revision-2/source_record.json) — 599 bytes; SHA-256 `64c228b59cd5b104ae4cd6e6dc58b1501d356a740663b1c186128a1d8391a765`.
