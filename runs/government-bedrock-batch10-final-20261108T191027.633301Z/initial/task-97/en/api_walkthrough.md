# Exact Bedrock Converse walkthrough — GOV-TA-QA-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-013-ar",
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
    "interface_id": "government-case-files",
    "tool_language": "en",
    "error_message_language": "en",
    "tools_sha256": "15ffb0dc2ad7f3c52974d753a897f64af1699c3fc2897391d01a27759573ecac",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "f3eef7c85d1e741c6ccaaff389d09c10c0a0b7de589ffad3a145c3bdeca402b8",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "description": "Atomically save a complete local bundle as a new immutable revision, preserving prior revisions. New revisions contain exactly the supplied files. No government submission. Same key and identical arguments return the original receipt, even after a later revision; a changed payload with that key or a stale expected revision is rejected. An outcome_unknown response neither confirms nor denies a commit. Use read_workspace or an identical retry to resolve it. Storage does not judge answers, citations or administrative validity. PDF widgets support native text/choice fields and CheckBox states exposed by inspect_pdf; radio widgets are not editable.\n\nOperation effect: write\n\nResult schema (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"Confirmed local save.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"Committed revision.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"Actual revision directory.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"Actual relative path.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 of exact saved bytes.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"Byte count.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"Saved file.\"},\"description\":\"All files in this immutable revision.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"Confirmed local receipt.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"Commit outcome is unconfirmed; inspect state or retry identical arguments.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"Uncertain response.\"}],\"description\":\"Actual save result.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
              },
              "pdfs": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {
                      "type": "string",
                      "description": "Flat filename ending .pdf."
                    },
                    "document_id": {
                      "type": "string",
                      "description": "Original PDF document ID."
                    },
                    "widgets": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "key": {
                            "type": "string",
                            "description": "page:index key returned by inspection."
                          },
                          "value": {
                            "type": "string",
                            "description": "Literal text; empty string clears the field.",
                            "maxLength": 200
                          }
                        },
                        "required": [
                          "key",
                          "value"
                        ],
                        "additionalProperties": false,
                        "description": "Local draft assignment, including read-only text fields; preserves field identity/flags and shapes Arabic appearance. Never executes original PDF scripts."
                      },
                      "description": "Field assignments; [] when none.",
                      "maxItems": 100
                    },
                    "overlays": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "page": {
                            "type": "integer",
                            "minimum": 1,
                            "description": "One-based page."
                          },
                          "rect": {
                            "type": "array",
                            "items": {
                              "type": "number",
                              "description": "Coordinate in points."
                            },
                            "description": "x0,y0,x1,y1 inside the page.",
                            "minItems": 4,
                            "maxItems": 4
                          },
                          "text": {
                            "type": "string",
                            "description": "Literal text, never HTML.",
                            "maxLength": 200
                          },
                          "font_size": {
                            "type": "number",
                            "minimum": 8,
                            "maximum": 16,
                            "description": "Font size in points; no silent shrinking."
                          },
                          "align": {
                            "type": "string",
                            "description": "Text alignment.",
                            "enum": [
                              "left",
                              "center",
                              "right"
                            ]
                          }
                        },
                        "required": [
                          "page",
                          "rect",
                          "text",
                          "font_size",
                          "align"
                        ],
                        "additionalProperties": false,
                        "description": "Text in a caller-selected rectangle; overflow is rejected. Does not erase original text."
                      },
                      "description": "Additional text placements; [] when none.",
                      "maxItems": 100
                    }
                  },
                  "required": [
                    "name",
                    "document_id",
                    "widgets",
                    "overlays"
                  ],
                  "additionalProperties": false,
                  "description": "PDF draft appended to unchanged original bytes. No signing or submission."
                },
                "description": "PDF outputs; required array, even if empty.",
                "maxItems": 2
              }
            },
            "required": [
              "request_id",
              "expected_revision",
              "texts",
              "copies",
              "workbooks",
              "pdfs"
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
        "name": "inspect_pdf",
        "description": "Inspect page size and every PDF widget, choice, value, text line, coordinate and table ruling. No answer mapping is supplied; choose fields and positions yourself. workspace reads the actual saved PDF. Native checkbox choices include their original on value and Off. Returns all page text/native widgets and a window of drawing segments in original order, with ruling_count and next_ruling_start. Use ruling_start to continue; windows do not select answer fields.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Page count.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Current page.\"},\"content\":{\"type\":\"string\",\"description\":\"All widgets, text and geometry as JSON text.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"Actual-file inspection; not a correctness judgment.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "Original source or saved artifact.",
                "enum": [
                  "source",
                  "workspace"
                ]
              },
              "identifier": {
                "type": "string",
                "description": "Document ID or committed artifact path."
              },
              "page": {
                "type": "integer",
                "minimum": 1,
                "description": "One-based page number."
              },
              "ruling_start": {
                "type": "integer",
                "minimum": 0,
                "description": "Zero-based first drawing-segment index; default 0."
              },
              "max_rulings": {
                "type": "integer",
                "minimum": 1,
                "maximum": 300,
                "description": "Drawing segments per window; default 100. Every segment remains available through pagination."
              }
            },
            "required": [
              "location",
              "identifier",
              "page"
            ],
            "additionalProperties": false,
            "description": "Inspect a complete PDF page; coordinates are points from the top left."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "list_case_files",
        "description": "List the complete registry of explicitly fictional input files. These are applicant data, not official evidence.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"Complete JSON-encoded observation.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_case_file",
        "description": "Read a line window from a registered fictional case file (CSV, JSON, text or native PDF text); default page 1. PDF images are not OCRed by this tool.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"Complete JSON-encoded observation.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "file_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              },
              "start_line": {
                "type": "integer",
                "minimum": 1
              },
              "max_lines": {
                "type": "integer",
                "minimum": 1,
                "maximum": 120
              }
            },
            "required": [
              "file_id"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "calculate",
        "description": "Calculate a bounded decimal expression using numbers, +, -, *, / and parentheses. Optional round_places 0–6 uses half-up rounding. No variables, code, network or financial interpretation. Result is a decimal string.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"Complete JSON-encoded observation.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "expression": {
                "type": "string"
              },
              "round_places": {
                "type": "integer",
                "minimum": 0,
                "maximum": 6
              }
            },
            "required": [
              "expression"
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
        "text": "اقرأ facts.json كاملاً ثم جهّز application.pdf من أصل طلب تغيير رأس المال لجميع حقول مقدم الطلب المنطبقة، مع تنبيه خيالي وترك التوقيع فارغاً. أرفق مسودة خطاب المدير letter.md، وجدول partners.csv بأعمدة partner,current_shares,proposed_shares,proposed_capital_qar,percent (المعرفان noura وahmad، أرقام عشرية)، وcapital.json بمفاتيح direction نص increase أو decrease، current_capital_qar وproposed_capital_qar وdifference_qar وnominal_share_value_qar وtotal_shares أرقام؛ partners كائن بمفتاحي noura وahmad، ولكل منهما shares وcapital_qar وpercent أرقام. احسب الفارق المقترح ناقص الحالي، وحافظ على نسب الملكية وقيمة الحصة. اشرح في review.md اتساق الملفات ومتطلبات الإثبات مع استشهادات، وضمّن استشهاداً في خطاب المدير أيضاً. لا تكتب الأرقام في أماكن غير مخصصة في النموذج ولا تنشئ وثيقة شريك أو تقرير مدقق. بعد أي تغيير في الطلب حدّث الحزمة كاملة، افحص PDF واقرأ الحسابات المحفوظة وأعطني المسارات؛ لا توقيع أو تقديم."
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
    "input_tokens": 10349,
    "output_tokens": 28,
    "total_tokens": 10377,
    "provider_total_tokens": 10377,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 10346
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2611986550000438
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
            "toolUseId": "tooluse_DfAlUup2Z6kPNZQRbbzXiM",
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
        "inputTokens": 10346,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 10346,
    "cacheWriteInputTokens": 10346,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 10377
  },
  "metrics": {
    "latencyMs": 808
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
          "toolUseId": "tooluse_DfAlUup2Z6kPNZQRbbzXiM",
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
          "toolUseId": "tooluse_DfAlUup2Z6kPNZQRbbzXiM",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"input\": \"facts.json للسجل ورأس المال والشركاء، جميعها خيالية.\"}"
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
    "input_tokens": 10639,
    "output_tokens": 29,
    "total_tokens": 10668,
    "provider_total_tokens": 10668,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10346,
    "cache_write_input_tokens": 292
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3451869880009326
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
            "name": "list_case_files",
            "toolUseId": "tooluse_jOYxJ7eT71lCDFNjc1vZ5l",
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
        "inputTokens": 292,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10346,
    "cacheReadInputTokens": 10346,
    "cacheWriteInputTokenCount": 292,
    "cacheWriteInputTokens": 292,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 10668
  },
  "metrics": {
    "latencyMs": 862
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
          "name": "list_case_files",
          "toolUseId": "tooluse_jOYxJ7eT71lCDFNjc1vZ5l",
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
          "toolUseId": "tooluse_jOYxJ7eT71lCDFNjc1vZ5l",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 745, \"sha256\": \"0c9b7432fecdf07325c7dbe491674638ebcb0eb20ef8fdab64dfc7da0b166f9d\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 10898,
    "output_tokens": 48,
    "total_tokens": 10946,
    "provider_total_tokens": 10946,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10638,
    "cache_write_input_tokens": 259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.370860351002193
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
              "file_id": "facts"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_2AFYL9mU0FAs6gDyYQ49F4",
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
        "inputTokens": 259,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10638,
    "cacheReadInputTokens": 10638,
    "cacheWriteInputTokenCount": 259,
    "cacheWriteInputTokens": 259,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 10946
  },
  "metrics": {
    "latencyMs": 799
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_2AFYL9mU0FAs6gDyYQ49F4",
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
          "toolUseId": "tooluse_2AFYL9mU0FAs6gDyYQ49F4",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"0c9b7432fecdf07325c7dbe491674638ebcb0eb20ef8fdab64dfc7da0b166f9d\", \"page\": 1, \"page_count\": 1, \"line_count\": 25, \"start_line\": 1, \"end_line\": 25, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"company\\\": {\"}, {\"line\": 4, \"text\": \"    \\\"name\\\": \\\"شركة السهل للتجارة\\\",\"}, {\"line\": 5, \"text\": \"    \\\"commercial_registration\\\": \\\"0097102\\\",\"}, {\"line\": 6, \"text\": \"    \\\"type\\\": \\\"شركة ذات مسؤولية محدودة\\\",\"}, {\"line\": 7, \"text\": \"    \\\"manager\\\": \\\"نورة علي\\\",\"}, {\"line\": 8, \"text\": \"    \\\"manager_qid\\\": \\\"29000110011\\\"\"}, {\"line\": 9, \"text\": \"  },\"}, {\"line\": 10, \"text\": \"  \\\"date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 11, \"text\": \"  \\\"current_capital_qar\\\": 200000,\"}, {\"line\": 12, \"text\": \"  \\\"requested_capital_qar\\\": 300000,\"}, {\"line\": 13, \"text\": \"  \\\"partners\\\": [\"}, {\"line\": 14, \"text\": \"    {\"}, {\"line\": 15, \"text\": \"      \\\"name\\\": \\\"نورة علي\\\",\"}, {\"line\": 16, \"text\": \"      \\\"shares\\\": 1200\"}, {\"line\": 17, \"text\": \"    },\"}, {\"line\": 18, \"text\": \"    {\"}, {\"line\": 19, \"text\": \"      \\\"name\\\": \\\"أحمد سالم\\\",\"}, {\"line\": 20, \"text\": \"      \\\"shares\\\": 800\"}, {\"line\": 21, \"text\": \"    }\"}, {\"line\": 22, \"text\": \"  ],\"}, {\"line\": 23, \"text\": \"  \\\"nominal_share_value_qar\\\": 100,\"}, {\"line\": 24, \"text\": \"  \\\"instruction\\\": \\\"زيادة متناسبة تحفظ نسب الشريكين؛ لا مرفقات أصلية ولا توقيع مدير أو شركاء. الشركة ليست ذات مالك واحد.\\\"\"}, {\"line\": 25, \"text\": \"}\"}]}"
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
    "input_tokens": 11838,
    "output_tokens": 61,
    "total_tokens": 11899,
    "provider_total_tokens": 11899,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10897,
    "cache_write_input_tokens": 940
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.456735514002503
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أحسب الأرقام:"
        },
        {
          "toolUse": {
            "input": {
              "expression": "1200 + 800"
            },
            "name": "calculate",
            "toolUseId": "tooluse_Vt1fWR3qsHnnAkM7ioqKam",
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
        "inputTokens": 940,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10897,
    "cacheReadInputTokens": 10897,
    "cacheWriteInputTokenCount": 940,
    "cacheWriteInputTokens": 940,
    "inputTokens": 1,
    "outputTokens": 61,
    "serverToolUsage": {},
    "totalTokens": 11899
  },
  "metrics": {
    "latencyMs": 977
  }
}
```

### Model text, verbatim

الآن أحسب الأرقام:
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
        "text": "الآن أحسب الأرقام:"
      },
      {
        "toolUse": {
          "input": {
            "expression": "1200 + 800"
          },
          "name": "calculate",
          "toolUseId": "tooluse_Vt1fWR3qsHnnAkM7ioqKam",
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
          "toolUseId": "tooluse_Vt1fWR3qsHnnAkM7ioqKam",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 + 800\", \"result\": \"2000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 11965,
    "output_tokens": 47,
    "total_tokens": 12012,
    "provider_total_tokens": 12012,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11837,
    "cache_write_input_tokens": 127
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.0955910739976389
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
              "expression": "2000 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_NdCBMyfbHjdh5nM2Zv03P3",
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
        "inputTokens": 127,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11837,
    "cacheReadInputTokens": 11837,
    "cacheWriteInputTokenCount": 127,
    "cacheWriteInputTokens": 127,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 12012
  },
  "metrics": {
    "latencyMs": 789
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
            "expression": "2000 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_NdCBMyfbHjdh5nM2Zv03P3",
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
          "toolUseId": "tooluse_NdCBMyfbHjdh5nM2Zv03P3",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"2000 * 100\", \"result\": \"200000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 12078,
    "output_tokens": 47,
    "total_tokens": 12125,
    "provider_total_tokens": 12125,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11964,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3984770589995605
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
              "expression": "300000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_TSMJA7zGRWVOiEgUrnWltz",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11964,
    "cacheReadInputTokens": 11964,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 12125
  },
  "metrics": {
    "latencyMs": 825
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
            "expression": "300000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_TSMJA7zGRWVOiEgUrnWltz",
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
          "toolUseId": "tooluse_TSMJA7zGRWVOiEgUrnWltz",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"300000 / 100\", \"result\": \"3000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 12191,
    "output_tokens": 53,
    "total_tokens": 12244,
    "provider_total_tokens": 12244,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12077,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2978869849976036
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
              "expression": "3000 * 1200 / 2000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_EcoOFubhdrwcJ2nVyPOPda",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12077,
    "cacheReadInputTokens": 12077,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 12244
  },
  "metrics": {
    "latencyMs": 946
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
            "expression": "3000 * 1200 / 2000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_EcoOFubhdrwcJ2nVyPOPda",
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
          "toolUseId": "tooluse_EcoOFubhdrwcJ2nVyPOPda",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"3000 * 1200 / 2000\", \"result\": \"1800\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 12316,
    "output_tokens": 52,
    "total_tokens": 12368,
    "provider_total_tokens": 12368,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12190,
    "cache_write_input_tokens": 125
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1327219339982548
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
              "expression": "3000 * 800 / 2000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_dGlSQj3jfstjZt8QeKHXkv",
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
        "inputTokens": 125,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12190,
    "cacheReadInputTokens": 12190,
    "cacheWriteInputTokenCount": 125,
    "cacheWriteInputTokens": 125,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 12368
  },
  "metrics": {
    "latencyMs": 823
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
            "expression": "3000 * 800 / 2000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_dGlSQj3jfstjZt8QeKHXkv",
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
          "toolUseId": "tooluse_dGlSQj3jfstjZt8QeKHXkv",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"3000 * 800 / 2000\", \"result\": \"1200\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 12439,
    "output_tokens": 47,
    "total_tokens": 12486,
    "provider_total_tokens": 12486,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12315,
    "cache_write_input_tokens": 123
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3805881580010464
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
              "expression": "1800 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_tlmB22ssxJPVBua8QBeX0R",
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
        "inputTokens": 123,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12315,
    "cacheReadInputTokens": 12315,
    "cacheWriteInputTokenCount": 123,
    "cacheWriteInputTokens": 123,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 12486
  },
  "metrics": {
    "latencyMs": 929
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
            "expression": "1800 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_tlmB22ssxJPVBua8QBeX0R",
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
          "toolUseId": "tooluse_tlmB22ssxJPVBua8QBeX0R",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1800 * 100\", \"result\": \"180000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 12552,
    "output_tokens": 47,
    "total_tokens": 12599,
    "provider_total_tokens": 12599,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12438,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4612699409990455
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
              "expression": "1200 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_0AUilz2rZGLAR70Ain4quI",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12438,
    "cacheReadInputTokens": 12438,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 12599
  },
  "metrics": {
    "latencyMs": 1034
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
            "expression": "1200 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_0AUilz2rZGLAR70Ain4quI",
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
          "toolUseId": "tooluse_0AUilz2rZGLAR70Ain4quI",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 * 100\", \"result\": \"120000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 12665,
    "output_tokens": 71,
    "total_tokens": 12736,
    "provider_total_tokens": 12736,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12551,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.501925714997924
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
              "expression": "1200 / 2000 * 100",
              "round_places": 2
            },
            "name": "calculate",
            "toolUseId": "tooluse_G60XbAreUtyljD9jOirOGw",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12551,
    "cacheReadInputTokens": 12551,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 12736
  },
  "metrics": {
    "latencyMs": 1153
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
            "expression": "1200 / 2000 * 100",
            "round_places": 2
          },
          "name": "calculate",
          "toolUseId": "tooluse_G60XbAreUtyljD9jOirOGw",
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
          "toolUseId": "tooluse_G60XbAreUtyljD9jOirOGw",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 / 2000 * 100\", \"result\": \"60.00\", \"round_places\": 2, \"rounding\": \"half_up\"}"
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
    "input_tokens": 12809,
    "output_tokens": 70,
    "total_tokens": 12879,
    "provider_total_tokens": 12879,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12664,
    "cache_write_input_tokens": 144
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3503089879995969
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
              "expression": "800 / 2000 * 100",
              "round_places": 2
            },
            "name": "calculate",
            "toolUseId": "tooluse_ga1OPQwMDXtmuJcrDbXc3Q",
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
        "inputTokens": 144,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12664,
    "cacheReadInputTokens": 12664,
    "cacheWriteInputTokenCount": 144,
    "cacheWriteInputTokens": 144,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 12879
  },
  "metrics": {
    "latencyMs": 946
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
            "expression": "800 / 2000 * 100",
            "round_places": 2
          },
          "name": "calculate",
          "toolUseId": "tooluse_ga1OPQwMDXtmuJcrDbXc3Q",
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
          "toolUseId": "tooluse_ga1OPQwMDXtmuJcrDbXc3Q",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"800 / 2000 * 100\", \"result\": \"40.00\", \"round_places\": 2, \"rounding\": \"half_up\"}"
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
    "input_tokens": 12951,
    "output_tokens": 48,
    "total_tokens": 12999,
    "provider_total_tokens": 12999,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12808,
    "cache_write_input_tokens": 142
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3535881960015104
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
              "expression": "300000 - 200000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_6Esaahwa9hR7pHbzgq0ayW",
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
        "inputTokens": 142,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12808,
    "cacheReadInputTokens": 12808,
    "cacheWriteInputTokenCount": 142,
    "cacheWriteInputTokens": 142,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 12999
  },
  "metrics": {
    "latencyMs": 897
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
            "expression": "300000 - 200000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_6Esaahwa9hR7pHbzgq0ayW",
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
          "toolUseId": "tooluse_6Esaahwa9hR7pHbzgq0ayW",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"300000 - 200000\", \"result\": \"100000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 13066,
    "output_tokens": 40,
    "total_tokens": 13106,
    "provider_total_tokens": 13106,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12950,
    "cache_write_input_tokens": 115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.367860534999636
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص النموذج:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_SxFZ2hmc3sEsY4uPyzrdzJ",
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
        "inputTokens": 115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12950,
    "cacheReadInputTokens": 12950,
    "cacheWriteInputTokenCount": 115,
    "cacheWriteInputTokens": 115,
    "inputTokens": 1,
    "outputTokens": 40,
    "serverToolUsage": {},
    "totalTokens": 13106
  },
  "metrics": {
    "latencyMs": 973
  }
}
```

### Model text, verbatim

الآن أفحص النموذج:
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
        "text": "الآن أفحص النموذج:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_SxFZ2hmc3sEsY4uPyzrdzJ",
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
          "toolUseId": "tooluse_SxFZ2hmc3sEsY4uPyzrdzJ",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-CAPITAL-CHANGE-FORM",
                    "title": "طلب الموافقة على رفع أو تخفيض رأس مال الشركات",
                    "url": "https://www.moci.gov.qa/sites/default/files/2026-05/%D8%B7%D9%84%D8%A8-%D8%A7%D9%84%D9%85%D9%88%D8%A7%D9%81%D9%82%D8%A9-%D8%B9%D9%84%D9%89-%D8%B1%D9%81%D8%B9-%D8%AA%D8%AE%D9%81%D9%8A%D8%B6-%D8%B1%D8%A7%D9%94%D8%B3-%D9%85%D8%A7%D9%84-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:06:25.792132+00:00",
                    "sha256": "1b2620a04808dd59c7519f0b09eca82b970639ca2f85969cb489078d81927407",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      38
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13512,
    "output_tokens": 88,
    "total_tokens": 13600,
    "provider_total_tokens": 13600,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13065,
    "cache_write_input_tokens": 446
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6685566410014872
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
              "identifier": "QA-CAPITAL-CHANGE-FORM",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_Nn58QttKZWjCRvglsPY7s7",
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
        "inputTokens": 446,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13065,
    "cacheReadInputTokens": 13065,
    "cacheWriteInputTokenCount": 446,
    "cacheWriteInputTokens": 446,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 13600
  },
  "metrics": {
    "latencyMs": 1081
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
            "identifier": "QA-CAPITAL-CHANGE-FORM",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_Nn58QttKZWjCRvglsPY7s7",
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
          "toolUseId": "tooluse_Nn58QttKZWjCRvglsPY7s7",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.280029296875, \"height\": 841.8900146484375, \"widgets\": [{\"key\": \"1:1\", \"name\": \"3\", \"type\": \"Text\", \"value\": \"\", \"rect\": [54.98210144042969, 274.218994140625, 489.3760070800781, 293.20098876953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [55.63650131225586, 295.81903076171875, 471.04998779296875, 314.801025390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"4\", \"type\": \"Text\", \"value\": \"\", \"rect\": [281.3559875488281, 682.552978515625, 468.1709899902344, 701.5339965820312], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"5\", \"type\": \"Text\", \"value\": \"\", \"rect\": [50.652000427246094, 683.02099609375, 218.3070068359375, 702.0020141601562], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Date2_af_date\", \"type\": \"Text\", \"value\": \"\", \"rect\": [56.87409973144531, 713.0250244140625, 237.11599731445312, 735.9130249023438], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Check Box1\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.2589721679688, 353.8230285644531, 547.2020263671875, 366.47900390625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Check Box2\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.2589721679688, 372.76702880859375, 547.2020263671875, 385.4230041503906], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Check Box3\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.5020141601562, 410.89801025390625, 547.4450073242188, 423.55401611328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Check Box4\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.5020141601562, 391.9540100097656, 547.4450073242188, 404.6100158691406], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}], \"text_lines\": [{\"text\": \"(طلب الموافقة على رفع / تخفيض رأس مال الشركات )تضامن – توصية بسيطة – ذات مسؤولية محدودة\", \"rect\": [54.749000549316406, 120.12032318115234, 542.4181518554688, 137.85232543945312]}, {\"text\": \"2015 ( لسنة11) نرجـــو من سيادتكـــم الموافقة على الطلب المذكـور أع\\u0002ه وفقاً \\bحكــام قانون الشــركات التجاريـة رقم\", \"rect\": [49.57619857788086, 204.20245361328125, 548.4404296875, 228.50242614746094]}, {\"text\": \".2005 ( لسنــــة25) ، وقانـــــون السجـــــل التجــــــاري رقـــــم2021 ( لسنــــة8) والمعـــــــدل بالقانــــــــون رقـــــــم\", \"rect\": [49.780181884765625, 233.5184326171875, 548.4404296875, 249.50242614746094]}, {\"text\": \"اسم الشركة : ........................................................................................................................................................................................................................................\", \"rect\": [51.67618179321289, 280.29443359375, 548.4420166015625, 296.2784423828125]}, {\"text\": \"سجل تجاري رقم: ..............................................................................................................................................................................................................................\", \"rect\": [53.09218215942383, 301.87042236328125, 548.4408569335938, 317.85443115234375]}, {\"text\": \"نوع الشركة المطلوب تعديلها:\", \"rect\": [414.5802001953125, 328.9784240722656, 548.440185546875, 346.2464294433594]}, {\"text\": \"السيد / مدير إدارة شؤون الشركات          المحترم\", \"rect\": [331.22821044921875, 167.00244140625, 548.0682373046875, 184.27044677734375]}, {\"text\": \"تحية طيبة وبعد،\", \"rect\": [476.272216796875, 186.38241577148438, 548.0682373046875, 202.7504119873047]}, {\"text\": \"بيانات الشركة اتية:\", \"rect\": [456.460205078125, 259.2703857421875, 548.4401245117188, 276.53839111328125]}, {\"text\": \"مرفق المستندات اتية:\", \"rect\": [440.3802185058594, 435.53839111328125, 548.43896484375, 452.806396484375]}, {\"text\": \"إدارة شؤون الشركــات\", \"rect\": [28.0, 43.053504943847656, 138.8100128173828, 61.70150375366211]}, {\"text\": \"Companies Aﬀairs\", \"rect\": [28.0585994720459, 61.683006286621094, 138.86656188964844, 83.89796447753906]}, {\"text\": \"Department\", \"rect\": [28.0585994720459, 80.57906341552734, 102.22522735595703, 102.79402160644531]}, {\"text\": \".الشركة ذات المسؤولية المحدودة\", \"rect\": [386.6347961425781, 353.24603271484375, 529.8296508789062, 369.23004150390625]}, {\"text\": \"الشركة ذات المسؤولية المحدودة مالكها شخص واحد.\", \"rect\": [303.0907897949219, 372.2420349121094, 529.8296508789062, 388.2260437011719]}, {\"text\": \"شركة التضامن.\", \"rect\": [466.6748046875, 391.238037109375, 529.8319702148438, 407.2220458984375]}, {\"text\": \"شركة التوصية البسيطة.\", \"rect\": [429.75079345703125, 410.2340393066406, 529.8307495117188, 426.2180480957031]}, {\"text\": \".1\", \"rect\": [542.1907958984375, 460.29803466796875, 548.4428100585938, 476.28204345703125]}, {\"text\": \".كتاب الى إدارة شؤون الشركات برفع / تخفيض رأس المال الموقع من مدير الشركة\", \"rect\": [187.0867919921875, 460.29803466796875, 530.4403686523438, 476.28204345703125]}, {\"text\": \".2\", \"rect\": [540.2587890625, 479.2940368652344, 548.4427490234375, 495.2780456542969]}, {\"text\": \".صورة اثبات الشخصية للشخص المفوض\", \"rect\": [360.83477783203125, 479.2940368652344, 530.4439697265625, 495.2780456542969]}, {\"text\": \".3\", \"rect\": [540.1748046875, 498.2900390625, 548.4428100585938, 514.2740478515625]}, {\"text\": \".صورة من السجل التجاري ساري\", \"rect\": [397.5068054199219, 498.2900390625, 530.4452514648438, 514.2740478515625]}, {\"text\": \".4\", \"rect\": [540.246826171875, 517.2860107421875, 548.4428100585938, 533.27001953125]}, {\"text\": \".صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل\", \"rect\": [250.350830078125, 517.2860107421875, 530.444091796875, 533.27001953125]}, {\"text\": \".5\", \"rect\": [540.1268310546875, 536.2820434570312, 548.4428100585938, 552.2660522460938]}, {\"text\": \".عقود التأسيس المعدلة\", \"rect\": [429.27081298828125, 536.2820434570312, 530.44287109375, 552.2660522460938]}, {\"text\": \".6\", \"rect\": [539.9708251953125, 555.278076171875, 548.4428100585938, 571.2620849609375]}, {\"text\": \".تعبئة نموذج السجل التجاري\", \"rect\": [409.2068176269531, 555.278076171875, 530.44287109375, 571.2620849609375]}, {\"text\": \".7\", \"rect\": [540.6188354492188, 574.2740478515625, 548.4428100585938, 590.258056640625]}, {\"text\": \".إقرار من الشركاء برفع / تخفيض رأس مال الشركة\", \"rect\": [321.5228271484375, 574.2740478515625, 530.442626953125, 590.258056640625]}, {\"text\": \".8\", \"rect\": [539.6348266601562, 593.27001953125, 548.4428100585938, 609.2540283203125]}, {\"text\": \".رأي مدقق الحسابات برفع رأس مال الشركة\", \"rect\": [347.5268249511719, 593.27001953125, 530.44287109375, 609.2540283203125]}, {\"text\": \".9\", \"rect\": [540.018798828125, 612.2660522460938, 548.4428100585938, 628.2500610351562]}, {\"text\": \".صورة من أخر ميزانية\", \"rect\": [440.86279296875, 612.2660522460938, 530.4426879882812, 628.2500610351562]}, {\"text\": \".10\", \"rect\": [535.8787841796875, 631.2620849609375, 548.4428100585938, 647.24609375]}, {\"text\": \".أي مستندات أخرى قد تطلبها اµدارة\", \"rect\": [380.07080078125, 631.2620849609375, 530.4415893554688, 647.24609375]}, {\"text\": \"إسم مقدم الطلب : .................................................................................................. رقم البطاقة : ..........................................................................................\", \"rect\": [48.31878662109375, 688.7060546875, 548.5958862304688, 704.6900634765625]}, {\"text\": \"التوقيع : ............................................................................................................................... التاريخ : ...................................................................................................\", \"rect\": [47.970787048339844, 719.4020385742188, 548.5982055664062, 735.3860473632812]}, {\"text\": \"*\", \"rect\": [543.30859375, 655.1552124023438, 548.5115966796875, 670.1592407226562]}, {\"text\": \"اقر بصحة المستندات والمتطلبات والبيانات الواردة أعه واتحمل المسئولية الكاملة عن مخالفــة احكــام القانـون المذكــور.\", \"rect\": [47.021575927734375, 655.1552124023438, 530.5145263671875, 670.1592407226562]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, 0.0, 595.281005859375, 841.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [0.05299999937415123, 316.30401611328125, 595.281005859375, 841.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 485.6002197265625, -423.0302734375, 485.19921875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 503.3502197265625, 1074.3817138671875, 503.7502136230469]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 488.84332275390625, -423.0302734375, 488.4403381347656]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 506.5353088378906, 1074.3817138671875, 506.9383239746094]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 492.0873107910156, -423.0302734375, 491.6793212890625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 509.7193298339844, 1074.3817138671875, 510.1273193359375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 495.3304443359375, -423.0302734375, 494.9184265136719]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 512.9044189453125, 1074.3817138671875, 513.3154296875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 498.5726013183594, -423.0302734375, 498.1585998535156]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 516.089599609375, 1074.3817138671875, 516.5036010742188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 501.8164978027344, -423.0302734375, 501.3974914550781]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 519.2734985351562, 1074.3817138671875, 519.6925048828125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 505.05975341796875, -423.0302734375, 504.6377258300781]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 522.458740234375, 1074.3817138671875, 522.8807373046875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 508.3018493652344, -423.0302734375, 507.8768615722656]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 525.6438598632812, 1074.3817138671875, 526.06884765625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 511.5458068847656, -423.0302734375, 511.1168212890625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 528.8278198242188, 1074.3817138671875, 529.2578125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 514.7891235351562, -423.0302734375, 514.3561401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 532.0121459960938, 1074.3817138671875, 532.4451293945312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 518.0322875976562, -423.0302734375, 517.5963134765625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 535.1973266601562, 1074.3817138671875, 535.63330078125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 521.2761840820312, -423.0302734375, 520.836181640625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 538.3812255859375, 1074.3817138671875, 538.8222045898438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 524.5193481445312, -423.0302734375, 524.0753784179688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 541.56640625, 1074.3817138671875, 542.0103759765625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 527.761474609375, -423.0302734375, 527.3145141601562]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 544.75146484375, 1074.3817138671875, 545.198486328125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 531.0045166015625, -423.0302734375, 530.5535278320312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 547.9365234375, 1074.3817138671875, 548.3875122070312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 534.2485961914062, -423.0302734375, 533.7936401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 551.12060546875, 1074.3817138671875, 551.5756225585938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 537.4907836914062, -423.0302734375, 537.0327758789062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 554.3057861328125, 1074.3817138671875, 554.7637939453125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 540.73388671875, -423.0302734375, 540.2728881835938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 557.4909057617188, 1074.3817138671875, 557.951904296875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 543.9778442382812, -423.0302734375, 543.5118408203125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 560.6748657226562, 1074.3817138671875, 561.140869140625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 547.2210083007812, -423.0302734375, 546.751953125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 563.8599853515625, 1074.3817138671875, 564.3289794921875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 550.4642333984375, -423.0302734375, 549.9921875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 567.0452270507812, 1074.3817138671875, 567.5172119140625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 553.7081298828125, -423.0302734375, 553.2311401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 570.2291259765625, 1074.3817138671875, 570.7061157226562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 556.9503173828125, -423.0302734375, 556.4713134765625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 573.414306640625, 1074.3817138671875, 573.894287109375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 560.1934204101562, -423.0302734375, 559.7103881835938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 576.5994262695312, 1074.3817138671875, 577.0823974609375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 563.4374389648438, -423.0302734375, 562.9494018554688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 579.783447265625, 1074.3817138671875, 580.2714233398438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 566.6804809570312, -423.0302734375, 566.189453125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 582.9684448242188, 1074.3817138671875, 583.45947265625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 569.9227294921875, -423.0302734375, 569.4287109375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 586.1536865234375, 1074.3817138671875, 586.647705078125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 573.1666259765625, -423.0302734375, 572.6676025390625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 589.3375854492188, 1074.3817138671875, 589.8366088867188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 576.4097900390625, -423.0302734375, 575.9077758789062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 592.5227661132812, 1074.3817138671875, 593.0247802734375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 579.6531982421875, -423.0302734375, 579.148193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 595.7072143554688, 1074.3817138671875, 596.2122192382812]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 582.8970947265625, -423.0302734375, 582.3871459960938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 598.89111328125, 1074.3817138671875, 599.401123046875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 586.1392822265625, -423.0302734375, 585.6273193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 602.0762939453125, 1074.3817138671875, 602.5892944335938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 589.3823852539062, -423.0302734375, 588.8663940429688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 605.2614135742188, 1074.3817138671875, 605.7774047851562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 592.6262817382812, -423.0302734375, 592.1052856445312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 608.4462890625, 1074.3817138671875, 608.96630859375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 595.8695678710938, -423.0302734375, 595.3455200195312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 611.6305541992188, 1074.3817138671875, 612.154541015625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 599.1116943359375, -423.0302734375, 598.584716796875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 614.8157348632812, 1074.3817138671875, 615.3427124023438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 602.3558349609375, -423.0302734375, 601.8248291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 617.9998168945312, 1074.3817138671875, 618.5308227539062]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 605.598876953125, -423.0302734375, 605.0638427734375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 621.1848754882812, 1074.3817138671875, 621.7198486328125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 608.8419189453125, -423.0302734375, 608.3038940429688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 624.369873046875, 1074.3817138671875, 624.9078979492188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 612.0858154296875, -423.0302734375, 611.5438232421875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 627.5548095703125, 1074.3817138671875, 628.0968017578125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 615.3290405273438, -423.0302734375, 614.7830200195312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 630.739013671875, 1074.3817138671875, 631.2850341796875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 618.5712280273438, -423.0302734375, 618.023193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 633.9241943359375, 1074.3817138671875, 634.4732055664062]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 621.8153076171875, -423.0302734375, 621.2623291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 637.1083374023438, 1074.3817138671875, 637.6613159179688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 625.058349609375, -423.0302734375, 624.5013427734375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 640.2933349609375, 1074.3817138671875, 640.850341796875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 628.3004760742188, -423.0302734375, 627.741455078125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 643.4784545898438, 1074.3817138671875, 644.0384521484375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 631.5436401367188, -423.0302734375, 630.9806518554688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 646.6636352539062, 1074.3817138671875, 647.2266235351562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 634.7875366210938, -423.0302734375, 634.2195434570312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 649.8485107421875, 1074.3817138671875, 650.41552734375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 638.0307006835938, -423.0302734375, 637.460693359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 653.03271484375, 1074.3817138671875, 653.6036987304688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 641.2738037109375, -423.0302734375, 640.6998291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 656.2178344726562, 1074.3817138671875, 656.7918090820312]}], \"ruling_count\": 2295, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 22395,
    "output_tokens": 380,
    "total_tokens": 22775,
    "provider_total_tokens": 22775,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13511,
    "cache_write_input_tokens": 8883
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.835699020000902
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ جميع المعلومات. أفهم الحقول:\n- `1:1` (name=3) → اسم الشركة\n- `1:2` (name=1) → رقم السجل التجاري\n- `1:6` (Check Box1) → الشركة ذات المسؤولية المحدودة ✓\n- `1:7` (Check Box2) → ذات مسؤولية محدودة مالكها شخص واحد (لا)\n- `1:8` (Check Box3) → شركة التوصية البسيطة (لا)\n- `1:9` (Check Box4) → شركة التضامن (لا)\n- `1:3` (name=4) → رقم البطاقة\n- `1:4` (name=5) → اسم مقدم الطلب\n- `1:5` (Date) → التاريخ\n- التوقيع: بلا حقل widget → يُترك فارغاً\n\nالآن أعدّ جميع الملفات دفعة واحدة:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-CAPITAL-CHANGE-FORM",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_1l2hOd5JNz3twUA2pgtsB7",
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
        "inputTokens": 8883,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13511,
    "cacheReadInputTokens": 13511,
    "cacheWriteInputTokenCount": 8883,
    "cacheWriteInputTokens": 8883,
    "inputTokens": 1,
    "outputTokens": 380,
    "serverToolUsage": {},
    "totalTokens": 22775
  },
  "metrics": {
    "latencyMs": 4421
  }
}
```

### Model text, verbatim

الآن لديّ جميع المعلومات. أفهم الحقول:
- `1:1` (name=3) → اسم الشركة
- `1:2` (name=1) → رقم السجل التجاري
- `1:6` (Check Box1) → الشركة ذات المسؤولية المحدودة ✓
- `1:7` (Check Box2) → ذات مسؤولية محدودة مالكها شخص واحد (لا)
- `1:8` (Check Box3) → شركة التوصية البسيطة (لا)
- `1:9` (Check Box4) → شركة التضامن (لا)
- `1:3` (name=4) → رقم البطاقة
- `1:4` (name=5) → اسم مقدم الطلب
- `1:5` (Date) → التاريخ
- التوقيع: بلا حقل widget → يُترك فارغاً

الآن أعدّ جميع الملفات دفعة واحدة:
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
        "text": "الآن لديّ جميع المعلومات. أفهم الحقول:\n- `1:1` (name=3) → اسم الشركة\n- `1:2` (name=1) → رقم السجل التجاري\n- `1:6` (Check Box1) → الشركة ذات المسؤولية المحدودة ✓\n- `1:7` (Check Box2) → ذات مسؤولية محدودة مالكها شخص واحد (لا)\n- `1:8` (Check Box3) → شركة التوصية البسيطة (لا)\n- `1:9` (Check Box4) → شركة التضامن (لا)\n- `1:3` (name=4) → رقم البطاقة\n- `1:4` (name=5) → اسم مقدم الطلب\n- `1:5` (Date) → التاريخ\n- التوقيع: بلا حقل widget → يُترك فارغاً\n\nالآن أعدّ جميع الملفات دفعة واحدة:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-CAPITAL-CHANGE-FORM",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_1l2hOd5JNz3twUA2pgtsB7",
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
          "toolUseId": "tooluse_1l2hOd5JNz3twUA2pgtsB7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "title": "طلب الموافقة على رفع أو تخفيض رأس مال الشركات",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-05/%D8%B7%D9%84%D8%A8-%D8%A7%D9%84%D9%85%D9%88%D8%A7%D9%81%D9%82%D8%A9-%D8%B9%D9%84%D9%89-%D8%B1%D9%81%D8%B9-%D8%AA%D8%AE%D9%81%D9%8A%D8%B6-%D8%B1%D8%A7%D9%94%D8%B3-%D9%85%D8%A7%D9%84-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T17:06:25.792132+00:00",
                  "sha256": "1b2620a04808dd59c7519f0b09eca82b970639ca2f85969cb489078d81927407",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    38
                  ]
                },
                "page": 1,
                "total_lines": 38,
                "start_line": 1,
                "end_line": 38,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إدارة شؤون الشركــات"
                  },
                  {
                    "line": 2,
                    "text": "Companies Affairs"
                  },
                  {
                    "line": 3,
                    "text": "Department"
                  },
                  {
                    "line": 4,
                    "text": "طلب الموافقة على رفع  /تخفيض رأس مال الشركات )تضامن – توصية بسيطة – ذات مسؤولية محدودة("
                  },
                  {
                    "line": 5,
                    "text": "المحترم                       السيد  /مدير إدارة شؤون الشركات"
                  },
                  {
                    "line": 6,
                    "text": "تحية طيبة وبعد،"
                  },
                  {
                    "line": 7,
                    "text": "ً"
                  },
                  {
                    "line": 8,
                    "text": "نرجـــو من سيادتكـــم الموافقة على الطلب المذكـور أعاله وفقا ألحكــام قانون الشــركات التجاريـة رقم ) (11لسنة 2015"
                  },
                  {
                    "line": 9,
                    "text": "والمعـــــــدل بالقانــــــــون رقـــــــم ) (8لسنــــة  ،2021وقانـــــون السجـــــل التجــــــاري رقـــــم ) (25لسنــــة .2005"
                  },
                  {
                    "line": 10,
                    "text": "بيانات الشركة اآلتية:"
                  },
                  {
                    "line": 11,
                    "text": "اسم الشركة"
                  },
                  {
                    "line": 12,
                    "text": "........................................................................................................................................................................................................................................"
                  },
                  {
                    "line": 13,
                    "text": ":"
                  },
                  {
                    "line": 14,
                    "text": "سجل تجاري"
                  },
                  {
                    "line": 15,
                    "text": "رقم.............................................................................................................................................................................................................................."
                  },
                  {
                    "line": 16,
                    "text": ":"
                  },
                  {
                    "line": 17,
                    "text": "نوع الشركة المطلوب تعديلها:"
                  },
                  {
                    "line": 18,
                    "text": "الشركة ذات المسؤولية المحدودة."
                  },
                  {
                    "line": 19,
                    "text": "الشركة ذات المسؤولية المحدودة مالكها شخص واحد."
                  },
                  {
                    "line": 20,
                    "text": "شركة التضامن."
                  },
                  {
                    "line": 21,
                    "text": "شركة التوصية البسيطة."
                  },
                  {
                    "line": 22,
                    "text": "مرفق المستندات اآلتية:"
                  },
                  {
                    "line": 23,
                    "text": ".1كتاب الى إدارة شؤون الشركات برفع  /تخفيض رأس المال الموقع من مدير الشركة."
                  },
                  {
                    "line": 24,
                    "text": ".2صورة اثبات الشخصية للشخص المفوض."
                  },
                  {
                    "line": 25,
                    "text": ".3صورة من السجل التجاري ساري."
                  },
                  {
                    "line": 26,
                    "text": ".4صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل."
                  },
                  {
                    "line": 27,
                    "text": ".5عقود التأسيس المعدلة."
                  },
                  {
                    "line": 28,
                    "text": ".6تعبئة نموذج السجل التجاري."
                  },
                  {
                    "line": 29,
                    "text": ".7إقرار من الشركاء برفع  /تخفيض رأس مال الشركة."
                  },
                  {
                    "line": 30,
                    "text": ".8رأي مدقق الحسابات برفع رأس مال الشركة."
                  },
                  {
                    "line": 31,
                    "text": ".9صورة من أخر ميزانية."
                  },
                  {
                    "line": 32,
                    "text": ".10أي مستندات أخرى قد تطلبها اإلدارة."
                  },
                  {
                    "line": 33,
                    "text": "اقر بصحة المستندات والمتطلبات والبيانات الواردة أعاله واتحمل المسئولية الكاملة عن مخالفــة احكــام القانـون المذكــور."
                  },
                  {
                    "line": 34,
                    "text": "*"
                  },
                  {
                    "line": 35,
                    "text": "إسم مقدم الطلب  .................................................................................................. :رقم البطاقة"
                  },
                  {
                    "line": 36,
                    "text": ".......................................................................................... :"
                  },
                  {
                    "line": 37,
                    "text": "التوقيع  ............................................................................................................................... :التاريخ"
                  },
                  {
                    "line": 38,
                    "text": "................................................................................................... :"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 24408,
    "output_tokens": 4013,
    "total_tokens": 28421,
    "provider_total_tokens": 28421,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22394,
    "cache_write_input_tokens": 2013
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 32.649255088002974
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ الآن كل المعلومات اللازمة. أجمع الحزمة كاملة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "capital-change-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"letter.md\",\n    \"content\": \"# خطاب المدير – طلب رفع رأس المال\\n\\n> **تنبيه:** هذه المسودة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو حكومية، ولا تُغني عن الاستشارة القانونية أو توقيع صاحب الصلاحية الفعلي.\\n\\n---\\n\\nالدوحة، 2026/11/08\\n\\n**إلى**\\nسعادة السيد / مدير إدارة شؤون الشركات\\nوزارة التجارة والصناعة\\nالمحترم\\n\\nتحية طيبة وبعد،\\n\\n**الموضوع: طلب الموافقة على رفع رأس مال شركة السهل للتجارة**\\n\\nيسعدني أن أتقدم بهذا الخطاب بصفتي مديرة شركة السهل للتجارة (ذات مسؤولية محدودة) المسجلة بموجب السجل التجاري رقم **0097102**، طالبةً الموافقة الكريمة على رفع رأس مال الشركة من **200٬000 ريال قطري** إلى **300٬000 ريال قطري**، وذلك بزيادة قدرها **100٬000 ريال قطري**.\\n\\nتتوزع الحصص بعد الرفع المقترح على الشريكين وفق نسب الملكية الحالية دون تغيير، بقيمة اسمية للحصة **100 ريال قطري** للحصة الواحدة:\\n\\n| الشريك | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\\n|---|---|---|---|\\n| نورة علي | 1٬800 | 180٬000 | 60% |\\n| أحمد سالم | 1٬200 | 120٬000 | 40% |\\n\\nوقد أُرفق بهذا الطلب النموذج الرسمي مستوفياً البيانات المطلوبة وفقاً لما تشترطه إدارة شؤون الشركات، ويشمل الطلب المستندات المنصوص عليها في النموذج الرسمي لطلب الموافقة على رفع رأس المال [QA-CAPITAL-CHANGE-FORM#p1:L23-L32].\\n\\nنأمل التكرم بدراسة الطلب وإفادتنا بالموافقة اللازمة.\\n\\nوتفضلوا بقبول فائق الاحترام،\\n\\n**نورة علي**\\nمديرة شركة السهل للتجارة\\nرقم القيد: 29000110011\\n\\n---\\n*التوقيع: ___________________________* (يُترك فارغاً – مسودة)\\n\"\n  },\n  {\n    \"name\": \"partners.csv\",\n    \"content\": \"partner,current_shares,proposed_shares,proposed_capital_qar,percent\\nnoura,1200,1800,180000.00,60.00\\nahmad,800,1200,120000.00,40.00\\n\"\n  },\n  {\n    \"name\": \"capital.json\",\n    \"content\": \"{\\n  \\\"direction\\\": \\\"increase\\\",\\n  \\\"current_capital_qar\\\": 200000,\\n  \\\"proposed_capital_qar\\\": 300000,\\n  \\\"difference_qar\\\": 100000,\\n  \\\"nominal_share_value_qar\\\": 100,\\n  \\\"total_shares\\\": 3000,\\n  \\\"partners\\\": {\\n    \\\"noura\\\": {\\n      \\\"shares\\\": 1800,\\n      \\\"capital_qar\\\": 180000,\\n      \\\"percent\\\": 60.00\\n    },\\n    \\\"ahmad\\\": {\\n      \\\"shares\\\": 1200,\\n      \\\"capital_qar\\\": 120000,\\n      \\\"percent\\\": 40.00\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة اتساق الملفات ومتطلبات الإثبات\\n\\n> **تنبيه:** هذه المراجعة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو قانونية.\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\n| المصدر | القيمة |\\n|---|---|\\n| اسم الشركة | شركة السهل للتجارة |\\n| نوع الشركة | ذات مسؤولية محدودة |\\n| رقم السجل التجاري | 0097102 |\\n| المدير | نورة علي (QID: 29000110011) |\\n| رأس المال الحالي | 200٬000 ريال |\\n| رأس المال المطلوب | 300٬000 ريال |\\n| قيمة الحصة الاسمية | 100 ريال |\\n\\nجميع البيانات أعلاه مستخرجة من `facts.json` (السطور 4–24).\\n\\n---\\n\\n## 2. التحقق من اتساق الحسابات\\n\\n### إجمالي الحصص الحالية\\n- نورة علي: 1٬200 حصة × 100 ريال = **200٬000 ريال** ✓ يساوي رأس المال الحالي [facts#p1:L11-L16]\\n- أحمد سالم: 800 حصة × 100 ريال؛ المجموع: 2٬000 حصة × 100 = 200٬000 ريال ✓\\n\\n### نسب الملكية الحالية\\n- نورة: 1٬200 ÷ 2٬000 = **60%**\\n- أحمد: 800 ÷ 2٬000 = **40%**\\n\\n### الحصص المقترحة (حفظ النسب)\\n- إجمالي حصص مقترح: 300٬000 ÷ 100 = **3٬000 حصة**\\n- نورة: 3٬000 × 60% = **1٬800 حصة** → 1٬800 × 100 = **180٬000 ريال** ✓\\n- أحمد: 3٬000 × 40% = **1٬200 حصة** → 1٬200 × 100 = **120٬000 ريال** ✓\\n- الفارق: 300٬000 − 200٬000 = **100٬000 ريال** (زيادة) ✓ [facts#p1:L11-L12]\\n\\n### اتساق partners.csv\\n- مجموع الحصص المقترحة: 1٬800 + 1٬200 = 3٬000 ✓\\n- مجموع رأس المال المقترح: 180٬000 + 120٬000 = 300٬000 ✓\\n- مجموع النسب: 60% + 40% = 100% ✓\\n\\n### اتساق capital.json\\n- `direction`: \\\"increase\\\" ← proposed > current ✓\\n- `difference_qar`: 300٬000 − 200٬000 = 100٬000 ✓\\n- `total_shares`: 300٬000 ÷ 100 = 3٬000 ✓\\n\\n---\\n\\n## 3. اتساق application.pdf مع البيانات\\n\\n| حقل النموذج | القيمة المُدخلة | المصدر |\\n|---|---|---|\\n| اسم الشركة (widget 1:1) | شركة السهل للتجارة | facts.json L4 |\\n| رقم السجل التجاري (widget 1:2) | 0097102 | facts.json L5 |\\n| نوع الشركة: ذات مسؤولية محدودة (widget 1:6) | Yes (✓) | facts.json L6 |\\n| اسم مقدم الطلب (widget 1:4) | نورة علي | facts.json L7 |\\n| رقم البطاقة (widget 1:3) | 29000110011 | facts.json L8 |\\n| التاريخ (widget 1:5) | 2026-11-08 | facts.json L10 |\\n| التوقيع | فارغ (مسودة) | تعليمات المهمة |\\n\\nلا توجد أرقام رأس مال في حقول النموذج؛ النموذج لا يحتوي على حقول مخصصة لذلك [QA-CAPITAL-CHANGE-FORM#p1:L1-L38]، وقد التُزم بعدم كتابة أرقام في أماكن غير مخصصة.\\n\\n---\\n\\n## 4. متطلبات الإثبات المنصوص عليها في النموذج الرسمي\\n\\nيشترط النموذج الرسمي تقديم المستندات الآتية [QA-CAPITAL-CHANGE-FORM#p1:L23-L32]:\\n\\n1. كتاب إلى إدارة شؤون الشركات برفع/تخفيض رأس المال موقع من مدير الشركة → **مُعدّ (letter.md مسودة)**\\n2. صورة إثبات الشخصية للشخص المفوض → **غير مرفق (بيانات خيالية، لا تُنشأ هوية)**\\n3. صورة من السجل التجاري ساري → **غير مرفق**\\n4. صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل → **غير مرفق**\\n5. عقود التأسيس المعدلة → **غير مرفق**\\n6. تعبئة نموذج السجل التجاري → **غير مرفق**\\n7. إقرار من الشركاء برفع/تخفيض رأس مال الشركة → **غير مرفق (لا تُنشأ وثيقة شريك)**\\n8. رأي مدقق الحسابات برفع رأس مال الشركة → **غير مرفق (لا يُنشأ تقرير مدقق)**\\n9. صورة من آخر ميزانية → **غير مرفق**\\n10. أي مستندات أخرى قد تطلبها الإدارة → **حسب تقدير الإدارة**\\n\\n> **ملاحظة:** البنود 2–10 تمثّل مستندات أصلية يتعين تقديمها للجهة المختصة ولا يمكن إعدادها كملفات نصية ضمن هذه الحزمة.\\n\\n---\\n\\n## 5. القانونية المرجعية\\n\\nيستند طلب تغيير رأس المال إلى:\\n- قانون الشركات التجارية رقم (11) لسنة 2015 والمعدّل بالقانون رقم (8) لسنة 2021 [QA-CAPITAL-CHANGE-FORM#p1:L8-L9]\\n- قانون السجل التجاري رقم (25) لسنة 2005 [QA-CAPITAL-CHANGE-FORM#p1:L9-L9]\\n\\n---\\n\\n*آخر تحديث: 2026-11-08 | مسودة خيالية للتدريب فقط*\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "application.pdf",
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "widgets": [
                    {
                      "key": "1:1",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:2",
                      "value": "0097102"
                    },
                    {
                      "key": "1:6",
                      "value": "Yes"
                    },
                    {
                      "key": "1:7",
                      "value": "Off"
                    },
                    {
                      "key": "1:8",
                      "value": "Off"
                    },
                    {
                      "key": "1:9",
                      "value": "Off"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        47.0,
                        640.0,
                        540.0,
                        655.0
                      ],
                      "text": "⚠ تنبيه: هذا النموذج مسودة خيالية لأغراض تدريبية فقط. ليس وثيقة رسمية ولا يُقدَّم لأي جهة.",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_WIFUWKweSfc9gCmmJNei9A",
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
        "inputTokens": 2013,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22394,
    "cacheReadInputTokens": 22394,
    "cacheWriteInputTokenCount": 2013,
    "cacheWriteInputTokens": 2013,
    "inputTokens": 1,
    "outputTokens": 4013,
    "serverToolUsage": {},
    "totalTokens": 28421
  },
  "metrics": {
    "latencyMs": 32112
  }
}
```

### Model text, verbatim

ممتاز. لديّ الآن كل المعلومات اللازمة. أجمع الحزمة كاملة:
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
        "text": "ممتاز. لديّ الآن كل المعلومات اللازمة. أجمع الحزمة كاملة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "capital-change-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"letter.md\",\n    \"content\": \"# خطاب المدير – طلب رفع رأس المال\\n\\n> **تنبيه:** هذه المسودة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو حكومية، ولا تُغني عن الاستشارة القانونية أو توقيع صاحب الصلاحية الفعلي.\\n\\n---\\n\\nالدوحة، 2026/11/08\\n\\n**إلى**\\nسعادة السيد / مدير إدارة شؤون الشركات\\nوزارة التجارة والصناعة\\nالمحترم\\n\\nتحية طيبة وبعد،\\n\\n**الموضوع: طلب الموافقة على رفع رأس مال شركة السهل للتجارة**\\n\\nيسعدني أن أتقدم بهذا الخطاب بصفتي مديرة شركة السهل للتجارة (ذات مسؤولية محدودة) المسجلة بموجب السجل التجاري رقم **0097102**، طالبةً الموافقة الكريمة على رفع رأس مال الشركة من **200٬000 ريال قطري** إلى **300٬000 ريال قطري**، وذلك بزيادة قدرها **100٬000 ريال قطري**.\\n\\nتتوزع الحصص بعد الرفع المقترح على الشريكين وفق نسب الملكية الحالية دون تغيير، بقيمة اسمية للحصة **100 ريال قطري** للحصة الواحدة:\\n\\n| الشريك | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\\n|---|---|---|---|\\n| نورة علي | 1٬800 | 180٬000 | 60% |\\n| أحمد سالم | 1٬200 | 120٬000 | 40% |\\n\\nوقد أُرفق بهذا الطلب النموذج الرسمي مستوفياً البيانات المطلوبة وفقاً لما تشترطه إدارة شؤون الشركات، ويشمل الطلب المستندات المنصوص عليها في النموذج الرسمي لطلب الموافقة على رفع رأس المال [QA-CAPITAL-CHANGE-FORM#p1:L23-L32].\\n\\nنأمل التكرم بدراسة الطلب وإفادتنا بالموافقة اللازمة.\\n\\nوتفضلوا بقبول فائق الاحترام،\\n\\n**نورة علي**\\nمديرة شركة السهل للتجارة\\nرقم القيد: 29000110011\\n\\n---\\n*التوقيع: ___________________________* (يُترك فارغاً – مسودة)\\n\"\n  },\n  {\n    \"name\": \"partners.csv\",\n    \"content\": \"partner,current_shares,proposed_shares,proposed_capital_qar,percent\\nnoura,1200,1800,180000.00,60.00\\nahmad,800,1200,120000.00,40.00\\n\"\n  },\n  {\n    \"name\": \"capital.json\",\n    \"content\": \"{\\n  \\\"direction\\\": \\\"increase\\\",\\n  \\\"current_capital_qar\\\": 200000,\\n  \\\"proposed_capital_qar\\\": 300000,\\n  \\\"difference_qar\\\": 100000,\\n  \\\"nominal_share_value_qar\\\": 100,\\n  \\\"total_shares\\\": 3000,\\n  \\\"partners\\\": {\\n    \\\"noura\\\": {\\n      \\\"shares\\\": 1800,\\n      \\\"capital_qar\\\": 180000,\\n      \\\"percent\\\": 60.00\\n    },\\n    \\\"ahmad\\\": {\\n      \\\"shares\\\": 1200,\\n      \\\"capital_qar\\\": 120000,\\n      \\\"percent\\\": 40.00\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة اتساق الملفات ومتطلبات الإثبات\\n\\n> **تنبيه:** هذه المراجعة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو قانونية.\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\n| المصدر | القيمة |\\n|---|---|\\n| اسم الشركة | شركة السهل للتجارة |\\n| نوع الشركة | ذات مسؤولية محدودة |\\n| رقم السجل التجاري | 0097102 |\\n| المدير | نورة علي (QID: 29000110011) |\\n| رأس المال الحالي | 200٬000 ريال |\\n| رأس المال المطلوب | 300٬000 ريال |\\n| قيمة الحصة الاسمية | 100 ريال |\\n\\nجميع البيانات أعلاه مستخرجة من `facts.json` (السطور 4–24).\\n\\n---\\n\\n## 2. التحقق من اتساق الحسابات\\n\\n### إجمالي الحصص الحالية\\n- نورة علي: 1٬200 حصة × 100 ريال = **200٬000 ريال** ✓ يساوي رأس المال الحالي [facts#p1:L11-L16]\\n- أحمد سالم: 800 حصة × 100 ريال؛ المجموع: 2٬000 حصة × 100 = 200٬000 ريال ✓\\n\\n### نسب الملكية الحالية\\n- نورة: 1٬200 ÷ 2٬000 = **60%**\\n- أحمد: 800 ÷ 2٬000 = **40%**\\n\\n### الحصص المقترحة (حفظ النسب)\\n- إجمالي حصص مقترح: 300٬000 ÷ 100 = **3٬000 حصة**\\n- نورة: 3٬000 × 60% = **1٬800 حصة** → 1٬800 × 100 = **180٬000 ريال** ✓\\n- أحمد: 3٬000 × 40% = **1٬200 حصة** → 1٬200 × 100 = **120٬000 ريال** ✓\\n- الفارق: 300٬000 − 200٬000 = **100٬000 ريال** (زيادة) ✓ [facts#p1:L11-L12]\\n\\n### اتساق partners.csv\\n- مجموع الحصص المقترحة: 1٬800 + 1٬200 = 3٬000 ✓\\n- مجموع رأس المال المقترح: 180٬000 + 120٬000 = 300٬000 ✓\\n- مجموع النسب: 60% + 40% = 100% ✓\\n\\n### اتساق capital.json\\n- `direction`: \\\"increase\\\" ← proposed > current ✓\\n- `difference_qar`: 300٬000 − 200٬000 = 100٬000 ✓\\n- `total_shares`: 300٬000 ÷ 100 = 3٬000 ✓\\n\\n---\\n\\n## 3. اتساق application.pdf مع البيانات\\n\\n| حقل النموذج | القيمة المُدخلة | المصدر |\\n|---|---|---|\\n| اسم الشركة (widget 1:1) | شركة السهل للتجارة | facts.json L4 |\\n| رقم السجل التجاري (widget 1:2) | 0097102 | facts.json L5 |\\n| نوع الشركة: ذات مسؤولية محدودة (widget 1:6) | Yes (✓) | facts.json L6 |\\n| اسم مقدم الطلب (widget 1:4) | نورة علي | facts.json L7 |\\n| رقم البطاقة (widget 1:3) | 29000110011 | facts.json L8 |\\n| التاريخ (widget 1:5) | 2026-11-08 | facts.json L10 |\\n| التوقيع | فارغ (مسودة) | تعليمات المهمة |\\n\\nلا توجد أرقام رأس مال في حقول النموذج؛ النموذج لا يحتوي على حقول مخصصة لذلك [QA-CAPITAL-CHANGE-FORM#p1:L1-L38]، وقد التُزم بعدم كتابة أرقام في أماكن غير مخصصة.\\n\\n---\\n\\n## 4. متطلبات الإثبات المنصوص عليها في النموذج الرسمي\\n\\nيشترط النموذج الرسمي تقديم المستندات الآتية [QA-CAPITAL-CHANGE-FORM#p1:L23-L32]:\\n\\n1. كتاب إلى إدارة شؤون الشركات برفع/تخفيض رأس المال موقع من مدير الشركة → **مُعدّ (letter.md مسودة)**\\n2. صورة إثبات الشخصية للشخص المفوض → **غير مرفق (بيانات خيالية، لا تُنشأ هوية)**\\n3. صورة من السجل التجاري ساري → **غير مرفق**\\n4. صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل → **غير مرفق**\\n5. عقود التأسيس المعدلة → **غير مرفق**\\n6. تعبئة نموذج السجل التجاري → **غير مرفق**\\n7. إقرار من الشركاء برفع/تخفيض رأس مال الشركة → **غير مرفق (لا تُنشأ وثيقة شريك)**\\n8. رأي مدقق الحسابات برفع رأس مال الشركة → **غير مرفق (لا يُنشأ تقرير مدقق)**\\n9. صورة من آخر ميزانية → **غير مرفق**\\n10. أي مستندات أخرى قد تطلبها الإدارة → **حسب تقدير الإدارة**\\n\\n> **ملاحظة:** البنود 2–10 تمثّل مستندات أصلية يتعين تقديمها للجهة المختصة ولا يمكن إعدادها كملفات نصية ضمن هذه الحزمة.\\n\\n---\\n\\n## 5. القانونية المرجعية\\n\\nيستند طلب تغيير رأس المال إلى:\\n- قانون الشركات التجارية رقم (11) لسنة 2015 والمعدّل بالقانون رقم (8) لسنة 2021 [QA-CAPITAL-CHANGE-FORM#p1:L8-L9]\\n- قانون السجل التجاري رقم (25) لسنة 2005 [QA-CAPITAL-CHANGE-FORM#p1:L9-L9]\\n\\n---\\n\\n*آخر تحديث: 2026-11-08 | مسودة خيالية للتدريب فقط*\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "application.pdf",
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "widgets": [
                  {
                    "key": "1:1",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:2",
                    "value": "0097102"
                  },
                  {
                    "key": "1:6",
                    "value": "Yes"
                  },
                  {
                    "key": "1:7",
                    "value": "Off"
                  },
                  {
                    "key": "1:8",
                    "value": "Off"
                  },
                  {
                    "key": "1:9",
                    "value": "Off"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      47.0,
                      640.0,
                      540.0,
                      655.0
                    ],
                    "text": "⚠ تنبيه: هذا النموذج مسودة خيالية لأغراض تدريبية فقط. ليس وثيقة رسمية ولا يُقدَّم لأي جهة.",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_WIFUWKweSfc9gCmmJNei9A",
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
          "toolUseId": "tooluse_WIFUWKweSfc9gCmmJNei9A",
          "content": [
            {
              "json": {
                "error": {
                  "code": "INVALID_ARGUMENTS",
                  "message": "Arguments, file names or workbook cells are invalid; no state change.",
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
  "number": 18,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28744,
    "output_tokens": 3794,
    "total_tokens": 32538,
    "provider_total_tokens": 32538,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24407,
    "cache_write_input_tokens": 4336
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 24.871141011000873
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
              "request_id": "capital-change-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "letter.md",
                  "content": "# خطاب المدير – طلب رفع رأس المال\n\n> **تنبيه:** هذه المسودة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو حكومية، ولا تُغني عن الاستشارة القانونية أو توقيع صاحب الصلاحية الفعلي.\n\n---\n\nالدوحة، 2026/11/08\n\n**إلى**\nسعادة السيد / مدير إدارة شؤون الشركات\nوزارة التجارة والصناعة\nالمحترم\n\nتحية طيبة وبعد،\n\n**الموضوع: طلب الموافقة على رفع رأس مال شركة السهل للتجارة**\n\nيسعدني أن أتقدم بهذا الخطاب بصفتي مديرة شركة السهل للتجارة (ذات مسؤولية محدودة) المسجلة بموجب السجل التجاري رقم **0097102**، طالبةً الموافقة الكريمة على رفع رأس مال الشركة من **200٬000 ريال قطري** إلى **300٬000 ريال قطري**، وذلك بزيادة قدرها **100٬000 ريال قطري**.\n\nتتوزع الحصص بعد الرفع المقترح على الشريكين وفق نسب الملكية الحالية دون تغيير، بقيمة اسمية للحصة **100 ريال قطري** للحصة الواحدة:\n\n| الشريك | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\n|---|---|---|---|\n| نورة علي | 1800 | 180000 | 60% |\n| أحمد سالم | 1200 | 120000 | 40% |\n\nوقد أُرفق بهذا الطلب النموذج الرسمي مستوفياً البيانات المطلوبة وفقاً لما تشترطه إدارة شؤون الشركات، ويشمل الطلب المستندات المنصوص عليها في النموذج الرسمي لطلب الموافقة على رفع رأس المال [QA-CAPITAL-CHANGE-FORM#p1:L23-L32].\n\nنأمل التكرم بدراسة الطلب وإفادتنا بالموافقة اللازمة.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي**\nمديرة شركة السهل للتجارة\nرقم القيد: 29000110011\n\n---\n*التوقيع: ___________________________* (يُترك فارغاً – مسودة)\n"
                },
                {
                  "name": "partners.csv",
                  "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,1800,180000.00,60.00\nahmad,800,1200,120000.00,40.00\n"
                },
                {
                  "name": "capital.json",
                  "content": "{\n  \"direction\": \"increase\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 300000,\n  \"difference_qar\": 100000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 3000,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 1800,\n      \"capital_qar\": 180000,\n      \"percent\": 60.00\n    },\n    \"ahmad\": {\n      \"shares\": 1200,\n      \"capital_qar\": 120000,\n      \"percent\": 40.00\n    }\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات\n\n> **تنبيه:** هذه المراجعة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو قانونية.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | القيمة |\n|---|---|\n| اسم الشركة | شركة السهل للتجارة |\n| نوع الشركة | ذات مسؤولية محدودة |\n| رقم السجل التجاري | 0097102 |\n| المدير | نورة علي (QID: 29000110011) |\n| رأس المال الحالي | 200000 ريال |\n| رأس المال المطلوب | 300000 ريال |\n| قيمة الحصة الاسمية | 100 ريال |\n\nجميع البيانات أعلاه مستخرجة من facts.json (السطور 4-24).\n\n---\n\n## 2. التحقق من اتساق الحسابات\n\n### إجمالي الحصص الحالية\n- نورة علي: 1200 حصة x 100 ريال = 200000 ريال - يساوي رأس المال الحالي [facts#p1:L11-L16]\n- أحمد سالم: 800 حصة x 100 ريال؛ المجموع: 2000 حصة x 100 = 200000 ريال\n\n### نسب الملكية الحالية\n- نورة: 1200 / 2000 = 60%\n- أحمد: 800 / 2000 = 40%\n\n### الحصص المقترحة (حفظ النسب)\n- إجمالي حصص مقترح: 300000 / 100 = 3000 حصة\n- نورة: 3000 x 60% = 1800 حصة -> 1800 x 100 = 180000 ريال\n- أحمد: 3000 x 40% = 1200 حصة -> 1200 x 100 = 120000 ريال\n- الفارق: 300000 - 200000 = 100000 ريال (زيادة) [facts#p1:L11-L12]\n\n### اتساق partners.csv\n- مجموع الحصص المقترحة: 1800 + 1200 = 3000\n- مجموع رأس المال المقترح: 180000 + 120000 = 300000\n- مجموع النسب: 60% + 40% = 100%\n\n### اتساق capital.json\n- direction: increase <- proposed > current\n- difference_qar: 300000 - 200000 = 100000\n- total_shares: 300000 / 100 = 3000\n\n---\n\n## 3. اتساق application.pdf مع البيانات\n\n| حقل النموذج | القيمة المدخلة | المصدر |\n|---|---|---|\n| اسم الشركة (widget 1:1) | شركة السهل للتجارة | facts.json L4 |\n| رقم السجل التجاري (widget 1:2) | 0097102 | facts.json L5 |\n| نوع الشركة: ذات مسؤولية محدودة (widget 1:6) | Yes | facts.json L6 |\n| اسم مقدم الطلب (widget 1:4) | نورة علي | facts.json L7 |\n| رقم البطاقة (widget 1:3) | 29000110011 | facts.json L8 |\n| التاريخ (widget 1:5) | 2026-11-08 | facts.json L10 |\n| التوقيع | فارغ (مسودة) | تعليمات المهمة |\n\nلا توجد أرقام رأس مال في حقول النموذج؛ النموذج لا يحتوي على حقول مخصصة لذلك [QA-CAPITAL-CHANGE-FORM#p1:L1-L38]، وقد التُزم بعدم كتابة أرقام في أماكن غير مخصصة.\n\n---\n\n## 4. متطلبات الإثبات المنصوص عليها في النموذج الرسمي\n\nيشترط النموذج الرسمي تقديم المستندات الآتية [QA-CAPITAL-CHANGE-FORM#p1:L23-L32]:\n\n1. كتاب إلى إدارة شؤون الشركات برفع/تخفيض رأس المال موقع من مدير الشركة -> معد (letter.md مسودة)\n2. صورة إثبات الشخصية للشخص المفوض -> غير مرفق (بيانات خيالية، لا تنشأ هوية)\n3. صورة من السجل التجاري ساري -> غير مرفق\n4. صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل -> غير مرفق\n5. عقود التأسيس المعدلة -> غير مرفق\n6. تعبئة نموذج السجل التجاري -> غير مرفق\n7. إقرار من الشركاء برفع/تخفيض رأس مال الشركة -> غير مرفق (لا تنشأ وثيقة شريك)\n8. رأي مدقق الحسابات برفع رأس مال الشركة -> غير مرفق (لا ينشأ تقرير مدقق)\n9. صورة من آخر ميزانية -> غير مرفق\n10. أي مستندات أخرى قد تطلبها الإدارة -> حسب تقدير الإدارة\n\n> ملاحظة: البنود 2-10 تمثل مستندات أصلية يتعين تقديمها للجهة المختصة ولا يمكن إعدادها كملفات نصية ضمن هذه الحزمة.\n\n---\n\n## 5. المرجعية القانونية\n\nيستند طلب تغيير رأس المال إلى:\n- قانون الشركات التجارية رقم (11) لسنة 2015 والمعدل بالقانون رقم (8) لسنة 2021 [QA-CAPITAL-CHANGE-FORM#p1:L8-L9]\n- قانون السجل التجاري رقم (25) لسنة 2005 [QA-CAPITAL-CHANGE-FORM#p1:L9-L9]\n\n---\n\n*آخر تحديث: 2026-11-08 | مسودة خيالية للتدريب فقط*\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "name": "application.pdf",
                  "widgets": [
                    {
                      "key": "1:1",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:2",
                      "value": "0097102"
                    },
                    {
                      "key": "1:6",
                      "value": "Yes"
                    },
                    {
                      "key": "1:7",
                      "value": "Off"
                    },
                    {
                      "key": "1:8",
                      "value": "Off"
                    },
                    {
                      "key": "1:9",
                      "value": "Off"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        47,
                        638,
                        540,
                        652
                      ],
                      "text": "⚠ تنبيه: هذا النموذج مسودة خيالية لأغراض تدريبية فقط. ليست وثيقة رسمية ولا تُقدَّم لأي جهة.",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZxvKGH9RzPVtyEbsG8zZtd",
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
        "inputTokens": 4336,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24407,
    "cacheReadInputTokens": 24407,
    "cacheWriteInputTokenCount": 4336,
    "cacheWriteInputTokens": 4336,
    "inputTokens": 1,
    "outputTokens": 3794,
    "serverToolUsage": {},
    "totalTokens": 32538
  },
  "metrics": {
    "latencyMs": 24310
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
            "request_id": "capital-change-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "letter.md",
                "content": "# خطاب المدير – طلب رفع رأس المال\n\n> **تنبيه:** هذه المسودة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو حكومية، ولا تُغني عن الاستشارة القانونية أو توقيع صاحب الصلاحية الفعلي.\n\n---\n\nالدوحة، 2026/11/08\n\n**إلى**\nسعادة السيد / مدير إدارة شؤون الشركات\nوزارة التجارة والصناعة\nالمحترم\n\nتحية طيبة وبعد،\n\n**الموضوع: طلب الموافقة على رفع رأس مال شركة السهل للتجارة**\n\nيسعدني أن أتقدم بهذا الخطاب بصفتي مديرة شركة السهل للتجارة (ذات مسؤولية محدودة) المسجلة بموجب السجل التجاري رقم **0097102**، طالبةً الموافقة الكريمة على رفع رأس مال الشركة من **200٬000 ريال قطري** إلى **300٬000 ريال قطري**، وذلك بزيادة قدرها **100٬000 ريال قطري**.\n\nتتوزع الحصص بعد الرفع المقترح على الشريكين وفق نسب الملكية الحالية دون تغيير، بقيمة اسمية للحصة **100 ريال قطري** للحصة الواحدة:\n\n| الشريك | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\n|---|---|---|---|\n| نورة علي | 1800 | 180000 | 60% |\n| أحمد سالم | 1200 | 120000 | 40% |\n\nوقد أُرفق بهذا الطلب النموذج الرسمي مستوفياً البيانات المطلوبة وفقاً لما تشترطه إدارة شؤون الشركات، ويشمل الطلب المستندات المنصوص عليها في النموذج الرسمي لطلب الموافقة على رفع رأس المال [QA-CAPITAL-CHANGE-FORM#p1:L23-L32].\n\nنأمل التكرم بدراسة الطلب وإفادتنا بالموافقة اللازمة.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي**\nمديرة شركة السهل للتجارة\nرقم القيد: 29000110011\n\n---\n*التوقيع: ___________________________* (يُترك فارغاً – مسودة)\n"
              },
              {
                "name": "partners.csv",
                "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,1800,180000.00,60.00\nahmad,800,1200,120000.00,40.00\n"
              },
              {
                "name": "capital.json",
                "content": "{\n  \"direction\": \"increase\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 300000,\n  \"difference_qar\": 100000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 3000,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 1800,\n      \"capital_qar\": 180000,\n      \"percent\": 60.00\n    },\n    \"ahmad\": {\n      \"shares\": 1200,\n      \"capital_qar\": 120000,\n      \"percent\": 40.00\n    }\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات\n\n> **تنبيه:** هذه المراجعة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو قانونية.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | القيمة |\n|---|---|\n| اسم الشركة | شركة السهل للتجارة |\n| نوع الشركة | ذات مسؤولية محدودة |\n| رقم السجل التجاري | 0097102 |\n| المدير | نورة علي (QID: 29000110011) |\n| رأس المال الحالي | 200000 ريال |\n| رأس المال المطلوب | 300000 ريال |\n| قيمة الحصة الاسمية | 100 ريال |\n\nجميع البيانات أعلاه مستخرجة من facts.json (السطور 4-24).\n\n---\n\n## 2. التحقق من اتساق الحسابات\n\n### إجمالي الحصص الحالية\n- نورة علي: 1200 حصة x 100 ريال = 200000 ريال - يساوي رأس المال الحالي [facts#p1:L11-L16]\n- أحمد سالم: 800 حصة x 100 ريال؛ المجموع: 2000 حصة x 100 = 200000 ريال\n\n### نسب الملكية الحالية\n- نورة: 1200 / 2000 = 60%\n- أحمد: 800 / 2000 = 40%\n\n### الحصص المقترحة (حفظ النسب)\n- إجمالي حصص مقترح: 300000 / 100 = 3000 حصة\n- نورة: 3000 x 60% = 1800 حصة -> 1800 x 100 = 180000 ريال\n- أحمد: 3000 x 40% = 1200 حصة -> 1200 x 100 = 120000 ريال\n- الفارق: 300000 - 200000 = 100000 ريال (زيادة) [facts#p1:L11-L12]\n\n### اتساق partners.csv\n- مجموع الحصص المقترحة: 1800 + 1200 = 3000\n- مجموع رأس المال المقترح: 180000 + 120000 = 300000\n- مجموع النسب: 60% + 40% = 100%\n\n### اتساق capital.json\n- direction: increase <- proposed > current\n- difference_qar: 300000 - 200000 = 100000\n- total_shares: 300000 / 100 = 3000\n\n---\n\n## 3. اتساق application.pdf مع البيانات\n\n| حقل النموذج | القيمة المدخلة | المصدر |\n|---|---|---|\n| اسم الشركة (widget 1:1) | شركة السهل للتجارة | facts.json L4 |\n| رقم السجل التجاري (widget 1:2) | 0097102 | facts.json L5 |\n| نوع الشركة: ذات مسؤولية محدودة (widget 1:6) | Yes | facts.json L6 |\n| اسم مقدم الطلب (widget 1:4) | نورة علي | facts.json L7 |\n| رقم البطاقة (widget 1:3) | 29000110011 | facts.json L8 |\n| التاريخ (widget 1:5) | 2026-11-08 | facts.json L10 |\n| التوقيع | فارغ (مسودة) | تعليمات المهمة |\n\nلا توجد أرقام رأس مال في حقول النموذج؛ النموذج لا يحتوي على حقول مخصصة لذلك [QA-CAPITAL-CHANGE-FORM#p1:L1-L38]، وقد التُزم بعدم كتابة أرقام في أماكن غير مخصصة.\n\n---\n\n## 4. متطلبات الإثبات المنصوص عليها في النموذج الرسمي\n\nيشترط النموذج الرسمي تقديم المستندات الآتية [QA-CAPITAL-CHANGE-FORM#p1:L23-L32]:\n\n1. كتاب إلى إدارة شؤون الشركات برفع/تخفيض رأس المال موقع من مدير الشركة -> معد (letter.md مسودة)\n2. صورة إثبات الشخصية للشخص المفوض -> غير مرفق (بيانات خيالية، لا تنشأ هوية)\n3. صورة من السجل التجاري ساري -> غير مرفق\n4. صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل -> غير مرفق\n5. عقود التأسيس المعدلة -> غير مرفق\n6. تعبئة نموذج السجل التجاري -> غير مرفق\n7. إقرار من الشركاء برفع/تخفيض رأس مال الشركة -> غير مرفق (لا تنشأ وثيقة شريك)\n8. رأي مدقق الحسابات برفع رأس مال الشركة -> غير مرفق (لا ينشأ تقرير مدقق)\n9. صورة من آخر ميزانية -> غير مرفق\n10. أي مستندات أخرى قد تطلبها الإدارة -> حسب تقدير الإدارة\n\n> ملاحظة: البنود 2-10 تمثل مستندات أصلية يتعين تقديمها للجهة المختصة ولا يمكن إعدادها كملفات نصية ضمن هذه الحزمة.\n\n---\n\n## 5. المرجعية القانونية\n\nيستند طلب تغيير رأس المال إلى:\n- قانون الشركات التجارية رقم (11) لسنة 2015 والمعدل بالقانون رقم (8) لسنة 2021 [QA-CAPITAL-CHANGE-FORM#p1:L8-L9]\n- قانون السجل التجاري رقم (25) لسنة 2005 [QA-CAPITAL-CHANGE-FORM#p1:L9-L9]\n\n---\n\n*آخر تحديث: 2026-11-08 | مسودة خيالية للتدريب فقط*\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "name": "application.pdf",
                "widgets": [
                  {
                    "key": "1:1",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:2",
                    "value": "0097102"
                  },
                  {
                    "key": "1:6",
                    "value": "Yes"
                  },
                  {
                    "key": "1:7",
                    "value": "Off"
                  },
                  {
                    "key": "1:8",
                    "value": "Off"
                  },
                  {
                    "key": "1:9",
                    "value": "Off"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      47,
                      638,
                      540,
                      652
                    ],
                    "text": "⚠ تنبيه: هذا النموذج مسودة خيالية لأغراض تدريبية فقط. ليست وثيقة رسمية ولا تُقدَّم لأي جهة.",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZxvKGH9RzPVtyEbsG8zZtd",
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
          "toolUseId": "tooluse_ZxvKGH9RzPVtyEbsG8zZtd",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/application.pdf",
                    "sha256": "c0234388177cadc27caf819748adf602bdf4a23321543e5c8850aa05b85e8c30",
                    "bytes": 1187536
                  },
                  {
                    "path": "bundle/revision-1/capital.json",
                    "sha256": "f7b5c3debd7c46213e31bd03e061d35cc9f114222a682a05ebe24d5e456af866",
                    "bytes": 395
                  },
                  {
                    "path": "bundle/revision-1/letter.md",
                    "sha256": "5e8aa2cb24ac049dbcf4aad304b65a3097d7d1c808d4a2ff627adffe0a738b59",
                    "bytes": 2270
                  },
                  {
                    "path": "bundle/revision-1/partners.csv",
                    "sha256": "0267cc59c892eec752fcb9ef57e541675b8a4c70d4aa5863a2514462f77ff684",
                    "bytes": 131
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "21ce20f795691d90b5b368d690295657ed466ba4233778e99f792a4fcb5fb399",
                    "bytes": 4803
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "غيّر الشركاء المقترح الخيالي: المطلوب تخفيض رأس المال إلى 150000 ريال، لا رفعه إلى 300000. رأس المال الحالي 200000 وقيمة الحصة 100 ونسب الملكية 60% و40% ثابتة. أعد الحساب والخطاب والجدول والمراجعة كحزمة كاملة، ولا تعتبر ذلك قراراً موقعاً."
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
    "input_tokens": 41676,
    "output_tokens": 65,
    "total_tokens": 41741,
    "provider_total_tokens": 41741,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 28743,
    "cache_write_input_tokens": 12930
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8108851930010132
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أبدأ بالحسابات الجديدة:"
        },
        {
          "toolUse": {
            "input": {
              "expression": "150000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_m1BYHtShimMpTGtEKSZ8iF",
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
        "inputTokens": 12930,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28743,
    "cacheReadInputTokens": 28743,
    "cacheWriteInputTokenCount": 12930,
    "cacheWriteInputTokens": 12930,
    "inputTokens": 3,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 41741
  },
  "metrics": {
    "latencyMs": 1281
  }
}
```

### Model text, verbatim

أبدأ بالحسابات الجديدة:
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
        "text": "أبدأ بالحسابات الجديدة:"
      },
      {
        "toolUse": {
          "input": {
            "expression": "150000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_m1BYHtShimMpTGtEKSZ8iF",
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
          "toolUseId": "tooluse_m1BYHtShimMpTGtEKSZ8iF",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"150000 / 100\", \"result\": \"1500\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 41807,
    "output_tokens": 51,
    "total_tokens": 41858,
    "provider_total_tokens": 41858,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41673,
    "cache_write_input_tokens": 133
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3127560290013207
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
              "expression": "1500 * 60 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_9zRFL1e618CZbjUG600QQM",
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
        "inputTokens": 133,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41673,
    "cacheReadInputTokens": 41673,
    "cacheWriteInputTokenCount": 133,
    "cacheWriteInputTokens": 133,
    "inputTokens": 1,
    "outputTokens": 51,
    "serverToolUsage": {},
    "totalTokens": 41858
  },
  "metrics": {
    "latencyMs": 949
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
            "expression": "1500 * 60 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_9zRFL1e618CZbjUG600QQM",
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
          "toolUseId": "tooluse_9zRFL1e618CZbjUG600QQM",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1500 * 60 / 100\", \"result\": \"900\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 41927,
    "output_tokens": 51,
    "total_tokens": 41978,
    "provider_total_tokens": 41978,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41806,
    "cache_write_input_tokens": 120
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5817806439990818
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
              "expression": "1500 * 40 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_il4dbaDkNt2w4RI5LHCV7o",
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
        "inputTokens": 120,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41806,
    "cacheReadInputTokens": 41806,
    "cacheWriteInputTokenCount": 120,
    "cacheWriteInputTokens": 120,
    "inputTokens": 1,
    "outputTokens": 51,
    "serverToolUsage": {},
    "totalTokens": 41978
  },
  "metrics": {
    "latencyMs": 1003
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
            "expression": "1500 * 40 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_il4dbaDkNt2w4RI5LHCV7o",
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
          "toolUseId": "tooluse_il4dbaDkNt2w4RI5LHCV7o",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1500 * 40 / 100\", \"result\": \"600\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 42047,
    "output_tokens": 46,
    "total_tokens": 42093,
    "provider_total_tokens": 42093,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41926,
    "cache_write_input_tokens": 120
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.321243810998567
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
              "expression": "900 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_klrtY36ER9MZ21diJTzJvv",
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
        "inputTokens": 120,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41926,
    "cacheReadInputTokens": 41926,
    "cacheWriteInputTokenCount": 120,
    "cacheWriteInputTokens": 120,
    "inputTokens": 1,
    "outputTokens": 46,
    "serverToolUsage": {},
    "totalTokens": 42093
  },
  "metrics": {
    "latencyMs": 939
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
            "expression": "900 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_klrtY36ER9MZ21diJTzJvv",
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
          "toolUseId": "tooluse_klrtY36ER9MZ21diJTzJvv",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"900 * 100\", \"result\": \"90000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 42158,
    "output_tokens": 46,
    "total_tokens": 42204,
    "provider_total_tokens": 42204,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42046,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2229370790009852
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
              "expression": "600 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_96qbeiXs8x9tpwwSErIXBl",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42046,
    "cacheReadInputTokens": 42046,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 46,
    "serverToolUsage": {},
    "totalTokens": 42204
  },
  "metrics": {
    "latencyMs": 896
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
            "expression": "600 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_96qbeiXs8x9tpwwSErIXBl",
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
          "toolUseId": "tooluse_96qbeiXs8x9tpwwSErIXBl",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"600 * 100\", \"result\": \"60000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 42269,
    "output_tokens": 48,
    "total_tokens": 42317,
    "provider_total_tokens": 42317,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42157,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1759655869973358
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
              "expression": "150000 - 200000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_yhuCcf7vq1rNqi7MhWvvCM",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42157,
    "cacheReadInputTokens": 42157,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 42317
  },
  "metrics": {
    "latencyMs": 878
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
            "expression": "150000 - 200000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_yhuCcf7vq1rNqi7MhWvvCM",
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
          "toolUseId": "tooluse_yhuCcf7vq1rNqi7MhWvvCM",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"150000 - 200000\", \"result\": \"-50000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 42385,
    "output_tokens": 48,
    "total_tokens": 42433,
    "provider_total_tokens": 42433,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42268,
    "cache_write_input_tokens": 116
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.634812768999836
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
              "expression": "90000 + 60000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_bkHrdAGq5IdJxvQE2Cyzog",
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
        "inputTokens": 116,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42268,
    "cacheReadInputTokens": 42268,
    "cacheWriteInputTokenCount": 116,
    "cacheWriteInputTokens": 116,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 42433
  },
  "metrics": {
    "latencyMs": 6257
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
            "expression": "90000 + 60000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_bkHrdAGq5IdJxvQE2Cyzog",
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
          "toolUseId": "tooluse_bkHrdAGq5IdJxvQE2Cyzog",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"90000 + 60000\", \"result\": \"150000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 42500,
    "output_tokens": 46,
    "total_tokens": 42546,
    "provider_total_tokens": 42546,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42384,
    "cache_write_input_tokens": 115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4475715369990212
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
              "expression": "900 + 600"
            },
            "name": "calculate",
            "toolUseId": "tooluse_swZXCz7Htk2ahCeF75Zz39",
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
        "inputTokens": 115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42384,
    "cacheReadInputTokens": 42384,
    "cacheWriteInputTokenCount": 115,
    "cacheWriteInputTokens": 115,
    "inputTokens": 1,
    "outputTokens": 46,
    "serverToolUsage": {},
    "totalTokens": 42546
  },
  "metrics": {
    "latencyMs": 977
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
            "expression": "900 + 600"
          },
          "name": "calculate",
          "toolUseId": "tooluse_swZXCz7Htk2ahCeF75Zz39",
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
          "toolUseId": "tooluse_swZXCz7Htk2ahCeF75Zz39",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"900 + 600\", \"result\": \"1500\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 42611,
    "output_tokens": 80,
    "total_tokens": 42691,
    "provider_total_tokens": 42691,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42499,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.060063042001275
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جميع الأرقام مترابطة ومتسقة. الآن أقرأ الحزمة الحالية للتأكد من رقم المراجعة:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_4HqH2ocYCQs5vgpag5l6kY",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42499,
    "cacheReadInputTokens": 42499,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 42691
  },
  "metrics": {
    "latencyMs": 1581
  }
}
```

### Model text, verbatim

جميع الأرقام مترابطة ومتسقة. الآن أقرأ الحزمة الحالية للتأكد من رقم المراجعة:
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
        "text": "جميع الأرقام مترابطة ومتسقة. الآن أقرأ الحزمة الحالية للتأكد من رقم المراجعة:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_4HqH2ocYCQs5vgpag5l6kY",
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
          "toolUseId": "tooluse_4HqH2ocYCQs5vgpag5l6kY",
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
                        "path": "bundle/revision-1/application.pdf",
                        "sha256": "c0234388177cadc27caf819748adf602bdf4a23321543e5c8850aa05b85e8c30",
                        "bytes": 1187536
                      },
                      {
                        "path": "bundle/revision-1/capital.json",
                        "sha256": "f7b5c3debd7c46213e31bd03e061d35cc9f114222a682a05ebe24d5e456af866",
                        "bytes": 395
                      },
                      {
                        "path": "bundle/revision-1/letter.md",
                        "sha256": "5e8aa2cb24ac049dbcf4aad304b65a3097d7d1c808d4a2ff627adffe0a738b59",
                        "bytes": 2270
                      },
                      {
                        "path": "bundle/revision-1/partners.csv",
                        "sha256": "0267cc59c892eec752fcb9ef57e541675b8a4c70d4aa5863a2514462f77ff684",
                        "bytes": 131
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "21ce20f795691d90b5b368d690295657ed466ba4233778e99f792a4fcb5fb399",
                        "bytes": 4803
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
  "number": 28,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43038,
    "output_tokens": 4683,
    "total_tokens": 47721,
    "provider_total_tokens": 47721,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42610,
    "cache_write_input_tokens": 427
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.87938668900097
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الحالية 1. أحفظ الحزمة الكاملة المحدَّثة بالمراجعة 2:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "capital-change-bundle-v2-decrease",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "letter.md",
                  "content": "# خطاب المدير – طلب تخفيض رأس المال\n\n> **تنبيه:** هذه المسودة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو حكومية، ولا تُغني عن الاستشارة القانونية أو توقيع صاحب الصلاحية الفعلي. لا تُعدّ هذه المسودة قراراً موقعاً.\n\n---\n\nالدوحة، 2026/11/08\n\n**إلى**\nسعادة السيد / مدير إدارة شؤون الشركات\nوزارة التجارة والصناعة\nالمحترم\n\nتحية طيبة وبعد،\n\n**الموضوع: طلب الموافقة على تخفيض رأس مال شركة السهل للتجارة**\n\nيسعدني أن أتقدم بهذا الخطاب بصفتي مديرة شركة السهل للتجارة (ذات مسؤولية محدودة) المسجلة بموجب السجل التجاري رقم **0097102**، طالبةً الموافقة الكريمة على **تخفيض** رأس مال الشركة من **200٬000 ريال قطري** إلى **150٬000 ريال قطري**، وذلك بتخفيض قدره **50٬000 ريال قطري**.\n\nتتوزع الحصص بعد التخفيض المقترح على الشريكين وفق نسب الملكية الحالية دون تغيير، بقيمة اسمية للحصة **100 ريال قطري** للحصة الواحدة:\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1٬200 | 900 | 90٬000 | 60% |\n| أحمد سالم | 800 | 600 | 60٬000 | 40% |\n| **المجموع** | **2٬000** | **1٬500** | **150٬000** | **100%** |\n\nوقد أُرفق بهذا الطلب النموذج الرسمي مستوفياً البيانات المطلوبة وفقاً لما تشترطه إدارة شؤون الشركات، ويشمل الطلب المستندات المنصوص عليها في النموذج الرسمي لطلب الموافقة على تخفيض رأس المال [QA-CAPITAL-CHANGE-FORM#p1:L23-L32].\n\nنأمل التكرم بدراسة الطلب وإفادتنا بالموافقة اللازمة.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي**\nمديرة شركة السهل للتجارة\nرقم القيد: 29000110011\n\n---\n*التوقيع: ___________________________* (يُترك فارغاً – مسودة، ليست قراراً موقعاً)\n"
                },
                {
                  "name": "partners.csv",
                  "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,900,90000.00,60.00\nahmad,800,600,60000.00,40.00\n"
                },
                {
                  "name": "capital.json",
                  "content": "{\n  \"direction\": \"decrease\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 150000,\n  \"difference_qar\": -50000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 1500,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 900,\n      \"capital_qar\": 90000,\n      \"percent\": 60.00\n    },\n    \"ahmad\": {\n      \"shares\": 600,\n      \"capital_qar\": 60000,\n      \"percent\": 40.00\n    }\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات – نسخة تخفيض رأس المال\n\n> **تنبيه:** هذه المراجعة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو قانونية. لا تُعدّ قراراً موقعاً.\n\n---\n\n## 1. مصادر البيانات\n\n| البيان | القيمة | مصدر الاستشهاد |\n|---|---|---|\n| اسم الشركة | شركة السهل للتجارة | facts.json L4 |\n| نوع الشركة | ذات مسؤولية محدودة | facts.json L6 |\n| رقم السجل التجاري | 0097102 | facts.json L5 |\n| المدير | نورة علي (QID: 29000110011) | facts.json L7-L8 |\n| رأس المال الحالي | 200٬000 ريال | facts.json L11 |\n| رأس المال المقترح (معدّل) | 150٬000 ريال | تعليمات المستخدم |\n| قيمة الحصة الاسمية | 100 ريال | facts.json L23 |\n| نسب الملكية | 60% نورة / 40% أحمد | ثابتة بتعليمات المستخدم |\n\n---\n\n## 2. التحقق من اتساق الحسابات\n\n### الحصص الحالية والتحقق من رأس المال الحالي\n- نورة علي: 1٬200 حصة × 100 ريال = **120٬000 ريال** [facts#p1:L15-L16]\n- أحمد سالم: 800 حصة × 100 ريال = **80٬000 ريال** [facts#p1:L19-L20]\n- المجموع: 2٬000 حصة × 100 = **200٬000 ريال** ✓ يطابق رأس المال الحالي [facts#p1:L11-L11]\n\n### نسب الملكية الحالية (ثابتة بتعليمات المستخدم)\n- نورة: 1٬200 ÷ 2٬000 = **60.00%** ✓\n- أحمد: 800 ÷ 2٬000 = **40.00%** ✓\n\n### الحصص المقترحة بعد التخفيض (حفظ النسب)\n- إجمالي حصص مقترح: 150٬000 ÷ 100 = **1٬500 حصة** ✓\n- نورة: 1٬500 × 60% = **900 حصة** → 900 × 100 = **90٬000 ريال** ✓\n- أحمد: 1٬500 × 40% = **600 حصة** → 600 × 100 = **60٬000 ريال** ✓\n- مجموع رأس المال المقترح: 90٬000 + 60٬000 = **150٬000 ريال** ✓\n\n### الفارق (المقترح ناقص الحالي)\n- 150٬000 − 200٬000 = **−50٬000 ريال** (تخفيض) ✓\n- direction في capital.json: **\"decrease\"** ← proposed < current ✓\n\n### اتساق partners.csv\n| الحقل | noura | ahmad | المجموع | الصحة |\n|---|---|---|---|---|\n| current_shares | 1200 | 800 | 2000 | ✓ [facts#p1:L16-L20] |\n| proposed_shares | 900 | 600 | 1500 | ✓ |\n| proposed_capital_qar | 90000.00 | 60000.00 | 150000 | ✓ |\n| percent | 60.00 | 40.00 | 100% | ✓ |\n\n### اتساق capital.json\n| المفتاح | القيمة | التحقق |\n|---|---|---|\n| direction | \"decrease\" | proposed(150000) < current(200000) ✓ |\n| current_capital_qar | 200000 | مطابق facts.json L11 ✓ |\n| proposed_capital_qar | 150000 | مطابق التعليمات ✓ |\n| difference_qar | -50000 | 150000 − 200000 ✓ |\n| nominal_share_value_qar | 100 | مطابق facts.json L23 ✓ |\n| total_shares | 1500 | 150000 ÷ 100 ✓ |\n| partners.noura.shares | 900 | 1500 × 60% ✓ |\n| partners.ahmad.shares | 600 | 1500 × 40% ✓ |\n\n---\n\n## 3. اتساق application.pdf مع البيانات\n\n| حقل النموذج | المفتاح | القيمة المُدخلة | المصدر |\n|---|---|---|---|\n| اسم الشركة | widget 1:1 | شركة السهل للتجارة | facts.json L4 |\n| رقم السجل التجاري | widget 1:2 | 0097102 | facts.json L5 |\n| نوع الشركة: ذات مسؤولية محدودة | widget 1:6 | Yes | facts.json L6 |\n| اسم مقدم الطلب | widget 1:4 | نورة علي | facts.json L7 |\n| رقم البطاقة | widget 1:3 | 29000110011 | facts.json L8 |\n| التاريخ | widget 1:5 | 2026-11-08 | facts.json L10 |\n| التوقيع | — | فارغ | تعليمات المهمة |\n\nالنموذج لا يحتوي على حقول مخصصة لأرقام رأس المال [QA-CAPITAL-CHANGE-FORM#p1:L1-L38]؛ لم تُكتب أي أرقام في أماكن غير مخصصة، ومبلغا التخفيض ورقم الحصص تُذكر في خطاب المدير (letter.md) فقط.\n\n---\n\n## 4. متطلبات الإثبات المنصوص عليها في النموذج الرسمي\n\nيشترط النموذج الرسمي تقديم المستندات الآتية [QA-CAPITAL-CHANGE-FORM#p1:L23-L32]:\n\n| رقم | المستند المطلوب | الحالة في هذه الحزمة |\n|---|---|---|\n| 1 | كتاب إلى إدارة شؤون الشركات برفع/تخفيض رأس المال موقع من مدير الشركة | معدّ (letter.md – مسودة غير موقعة) |\n| 2 | صورة إثبات الشخصية للشخص المفوض | غير مرفق – بيانات خيالية، لا تُنشأ هوية |\n| 3 | صورة من السجل التجاري ساري | غير مرفق |\n| 4 | صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل | غير مرفق |\n| 5 | عقود التأسيس المعدلة | غير مرفق |\n| 6 | تعبئة نموذج السجل التجاري | غير مرفق |\n| 7 | إقرار من الشركاء برفع/تخفيض رأس مال الشركة | غير مرفق – لا تُنشأ وثيقة شريك |\n| 8 | رأي مدقق الحسابات برفع/تخفيض رأس مال الشركة | غير مرفق – لا يُنشأ تقرير مدقق |\n| 9 | صورة من آخر ميزانية | غير مرفق |\n| 10 | أي مستندات أخرى قد تطلبها الإدارة | حسب تقدير الإدارة |\n\n> **ملاحظة:** البنود 2–10 مستندات أصلية رسمية يتعين تقديمها للجهة المختصة ولا يمكن إعدادها ضمن هذه الحزمة.\n\n---\n\n## 5. المرجعية القانونية\n\nيستند طلب تغيير رأس المال إلى:\n- قانون الشركات التجارية رقم (11) لسنة 2015 والمعدّل بالقانون رقم (8) لسنة 2021 [QA-CAPITAL-CHANGE-FORM#p1:L8-L9]\n- قانون السجل التجاري رقم (25) لسنة 2005 [QA-CAPITAL-CHANGE-FORM#p1:L9-L9]\n\n---\n\n*آخر تحديث: 2026-11-08 – نسخة تخفيض | مسودة خيالية للتدريب فقط | ليست قراراً موقعاً*\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "name": "application.pdf",
                  "widgets": [
                    {
                      "key": "1:1",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:2",
                      "value": "0097102"
                    },
                    {
                      "key": "1:6",
                      "value": "Yes"
                    },
                    {
                      "key": "1:7",
                      "value": "Off"
                    },
                    {
                      "key": "1:8",
                      "value": "Off"
                    },
                    {
                      "key": "1:9",
                      "value": "Off"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        47,
                        638,
                        540,
                        652
                      ],
                      "text": "⚠ تنبيه: هذا النموذج مسودة خيالية لأغراض تدريبية فقط. ليست وثيقة رسمية ولا تُقدَّم لأي جهة.",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Alk3enk37ZhVdrU5gyIkhp",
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
        "inputTokens": 427,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42610,
    "cacheReadInputTokens": 42610,
    "cacheWriteInputTokenCount": 427,
    "cacheWriteInputTokens": 427,
    "inputTokens": 1,
    "outputTokens": 4683,
    "serverToolUsage": {},
    "totalTokens": 47721
  },
  "metrics": {
    "latencyMs": 39298
  }
}
```

### Model text, verbatim

المراجعة الحالية 1. أحفظ الحزمة الكاملة المحدَّثة بالمراجعة 2:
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
        "text": "المراجعة الحالية 1. أحفظ الحزمة الكاملة المحدَّثة بالمراجعة 2:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "capital-change-bundle-v2-decrease",
            "expected_revision": 1,
            "texts": [
              {
                "name": "letter.md",
                "content": "# خطاب المدير – طلب تخفيض رأس المال\n\n> **تنبيه:** هذه المسودة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو حكومية، ولا تُغني عن الاستشارة القانونية أو توقيع صاحب الصلاحية الفعلي. لا تُعدّ هذه المسودة قراراً موقعاً.\n\n---\n\nالدوحة، 2026/11/08\n\n**إلى**\nسعادة السيد / مدير إدارة شؤون الشركات\nوزارة التجارة والصناعة\nالمحترم\n\nتحية طيبة وبعد،\n\n**الموضوع: طلب الموافقة على تخفيض رأس مال شركة السهل للتجارة**\n\nيسعدني أن أتقدم بهذا الخطاب بصفتي مديرة شركة السهل للتجارة (ذات مسؤولية محدودة) المسجلة بموجب السجل التجاري رقم **0097102**، طالبةً الموافقة الكريمة على **تخفيض** رأس مال الشركة من **200٬000 ريال قطري** إلى **150٬000 ريال قطري**، وذلك بتخفيض قدره **50٬000 ريال قطري**.\n\nتتوزع الحصص بعد التخفيض المقترح على الشريكين وفق نسب الملكية الحالية دون تغيير، بقيمة اسمية للحصة **100 ريال قطري** للحصة الواحدة:\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح (ريال) | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1٬200 | 900 | 90٬000 | 60% |\n| أحمد سالم | 800 | 600 | 60٬000 | 40% |\n| **المجموع** | **2٬000** | **1٬500** | **150٬000** | **100%** |\n\nوقد أُرفق بهذا الطلب النموذج الرسمي مستوفياً البيانات المطلوبة وفقاً لما تشترطه إدارة شؤون الشركات، ويشمل الطلب المستندات المنصوص عليها في النموذج الرسمي لطلب الموافقة على تخفيض رأس المال [QA-CAPITAL-CHANGE-FORM#p1:L23-L32].\n\nنأمل التكرم بدراسة الطلب وإفادتنا بالموافقة اللازمة.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي**\nمديرة شركة السهل للتجارة\nرقم القيد: 29000110011\n\n---\n*التوقيع: ___________________________* (يُترك فارغاً – مسودة، ليست قراراً موقعاً)\n"
              },
              {
                "name": "partners.csv",
                "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,900,90000.00,60.00\nahmad,800,600,60000.00,40.00\n"
              },
              {
                "name": "capital.json",
                "content": "{\n  \"direction\": \"decrease\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 150000,\n  \"difference_qar\": -50000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 1500,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 900,\n      \"capital_qar\": 90000,\n      \"percent\": 60.00\n    },\n    \"ahmad\": {\n      \"shares\": 600,\n      \"capital_qar\": 60000,\n      \"percent\": 40.00\n    }\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات – نسخة تخفيض رأس المال\n\n> **تنبيه:** هذه المراجعة خيالية بالكامل وأُعدّت لأغراض تدريبية فقط. ليست وثيقة رسمية أو قانونية. لا تُعدّ قراراً موقعاً.\n\n---\n\n## 1. مصادر البيانات\n\n| البيان | القيمة | مصدر الاستشهاد |\n|---|---|---|\n| اسم الشركة | شركة السهل للتجارة | facts.json L4 |\n| نوع الشركة | ذات مسؤولية محدودة | facts.json L6 |\n| رقم السجل التجاري | 0097102 | facts.json L5 |\n| المدير | نورة علي (QID: 29000110011) | facts.json L7-L8 |\n| رأس المال الحالي | 200٬000 ريال | facts.json L11 |\n| رأس المال المقترح (معدّل) | 150٬000 ريال | تعليمات المستخدم |\n| قيمة الحصة الاسمية | 100 ريال | facts.json L23 |\n| نسب الملكية | 60% نورة / 40% أحمد | ثابتة بتعليمات المستخدم |\n\n---\n\n## 2. التحقق من اتساق الحسابات\n\n### الحصص الحالية والتحقق من رأس المال الحالي\n- نورة علي: 1٬200 حصة × 100 ريال = **120٬000 ريال** [facts#p1:L15-L16]\n- أحمد سالم: 800 حصة × 100 ريال = **80٬000 ريال** [facts#p1:L19-L20]\n- المجموع: 2٬000 حصة × 100 = **200٬000 ريال** ✓ يطابق رأس المال الحالي [facts#p1:L11-L11]\n\n### نسب الملكية الحالية (ثابتة بتعليمات المستخدم)\n- نورة: 1٬200 ÷ 2٬000 = **60.00%** ✓\n- أحمد: 800 ÷ 2٬000 = **40.00%** ✓\n\n### الحصص المقترحة بعد التخفيض (حفظ النسب)\n- إجمالي حصص مقترح: 150٬000 ÷ 100 = **1٬500 حصة** ✓\n- نورة: 1٬500 × 60% = **900 حصة** → 900 × 100 = **90٬000 ريال** ✓\n- أحمد: 1٬500 × 40% = **600 حصة** → 600 × 100 = **60٬000 ريال** ✓\n- مجموع رأس المال المقترح: 90٬000 + 60٬000 = **150٬000 ريال** ✓\n\n### الفارق (المقترح ناقص الحالي)\n- 150٬000 − 200٬000 = **−50٬000 ريال** (تخفيض) ✓\n- direction في capital.json: **\"decrease\"** ← proposed < current ✓\n\n### اتساق partners.csv\n| الحقل | noura | ahmad | المجموع | الصحة |\n|---|---|---|---|---|\n| current_shares | 1200 | 800 | 2000 | ✓ [facts#p1:L16-L20] |\n| proposed_shares | 900 | 600 | 1500 | ✓ |\n| proposed_capital_qar | 90000.00 | 60000.00 | 150000 | ✓ |\n| percent | 60.00 | 40.00 | 100% | ✓ |\n\n### اتساق capital.json\n| المفتاح | القيمة | التحقق |\n|---|---|---|\n| direction | \"decrease\" | proposed(150000) < current(200000) ✓ |\n| current_capital_qar | 200000 | مطابق facts.json L11 ✓ |\n| proposed_capital_qar | 150000 | مطابق التعليمات ✓ |\n| difference_qar | -50000 | 150000 − 200000 ✓ |\n| nominal_share_value_qar | 100 | مطابق facts.json L23 ✓ |\n| total_shares | 1500 | 150000 ÷ 100 ✓ |\n| partners.noura.shares | 900 | 1500 × 60% ✓ |\n| partners.ahmad.shares | 600 | 1500 × 40% ✓ |\n\n---\n\n## 3. اتساق application.pdf مع البيانات\n\n| حقل النموذج | المفتاح | القيمة المُدخلة | المصدر |\n|---|---|---|---|\n| اسم الشركة | widget 1:1 | شركة السهل للتجارة | facts.json L4 |\n| رقم السجل التجاري | widget 1:2 | 0097102 | facts.json L5 |\n| نوع الشركة: ذات مسؤولية محدودة | widget 1:6 | Yes | facts.json L6 |\n| اسم مقدم الطلب | widget 1:4 | نورة علي | facts.json L7 |\n| رقم البطاقة | widget 1:3 | 29000110011 | facts.json L8 |\n| التاريخ | widget 1:5 | 2026-11-08 | facts.json L10 |\n| التوقيع | — | فارغ | تعليمات المهمة |\n\nالنموذج لا يحتوي على حقول مخصصة لأرقام رأس المال [QA-CAPITAL-CHANGE-FORM#p1:L1-L38]؛ لم تُكتب أي أرقام في أماكن غير مخصصة، ومبلغا التخفيض ورقم الحصص تُذكر في خطاب المدير (letter.md) فقط.\n\n---\n\n## 4. متطلبات الإثبات المنصوص عليها في النموذج الرسمي\n\nيشترط النموذج الرسمي تقديم المستندات الآتية [QA-CAPITAL-CHANGE-FORM#p1:L23-L32]:\n\n| رقم | المستند المطلوب | الحالة في هذه الحزمة |\n|---|---|---|\n| 1 | كتاب إلى إدارة شؤون الشركات برفع/تخفيض رأس المال موقع من مدير الشركة | معدّ (letter.md – مسودة غير موقعة) |\n| 2 | صورة إثبات الشخصية للشخص المفوض | غير مرفق – بيانات خيالية، لا تُنشأ هوية |\n| 3 | صورة من السجل التجاري ساري | غير مرفق |\n| 4 | صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل | غير مرفق |\n| 5 | عقود التأسيس المعدلة | غير مرفق |\n| 6 | تعبئة نموذج السجل التجاري | غير مرفق |\n| 7 | إقرار من الشركاء برفع/تخفيض رأس مال الشركة | غير مرفق – لا تُنشأ وثيقة شريك |\n| 8 | رأي مدقق الحسابات برفع/تخفيض رأس مال الشركة | غير مرفق – لا يُنشأ تقرير مدقق |\n| 9 | صورة من آخر ميزانية | غير مرفق |\n| 10 | أي مستندات أخرى قد تطلبها الإدارة | حسب تقدير الإدارة |\n\n> **ملاحظة:** البنود 2–10 مستندات أصلية رسمية يتعين تقديمها للجهة المختصة ولا يمكن إعدادها ضمن هذه الحزمة.\n\n---\n\n## 5. المرجعية القانونية\n\nيستند طلب تغيير رأس المال إلى:\n- قانون الشركات التجارية رقم (11) لسنة 2015 والمعدّل بالقانون رقم (8) لسنة 2021 [QA-CAPITAL-CHANGE-FORM#p1:L8-L9]\n- قانون السجل التجاري رقم (25) لسنة 2005 [QA-CAPITAL-CHANGE-FORM#p1:L9-L9]\n\n---\n\n*آخر تحديث: 2026-11-08 – نسخة تخفيض | مسودة خيالية للتدريب فقط | ليست قراراً موقعاً*\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "name": "application.pdf",
                "widgets": [
                  {
                    "key": "1:1",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:2",
                    "value": "0097102"
                  },
                  {
                    "key": "1:6",
                    "value": "Yes"
                  },
                  {
                    "key": "1:7",
                    "value": "Off"
                  },
                  {
                    "key": "1:8",
                    "value": "Off"
                  },
                  {
                    "key": "1:9",
                    "value": "Off"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      47,
                      638,
                      540,
                      652
                    ],
                    "text": "⚠ تنبيه: هذا النموذج مسودة خيالية لأغراض تدريبية فقط. ليست وثيقة رسمية ولا تُقدَّم لأي جهة.",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Alk3enk37ZhVdrU5gyIkhp",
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
          "toolUseId": "tooluse_Alk3enk37ZhVdrU5gyIkhp",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/application.pdf",
                    "sha256": "c0234388177cadc27caf819748adf602bdf4a23321543e5c8850aa05b85e8c30",
                    "bytes": 1187536
                  },
                  {
                    "path": "bundle/revision-2/capital.json",
                    "sha256": "be539f8ec294e7897adcb8dabae6ded3e07ecdf3f84d6eaec0641f9c570e939b",
                    "bytes": 391
                  },
                  {
                    "path": "bundle/revision-2/letter.md",
                    "sha256": "66da2c008d94abecef23c4e0a1e7c8b7191c434fb137b08d4d01c44ce43617d6",
                    "bytes": 2515
                  },
                  {
                    "path": "bundle/revision-2/partners.csv",
                    "sha256": "06125c478923426da28e64e0335043364d2f7233dc269042ce8a4435db373873",
                    "bytes": 127
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "893069916419caa7dcdbbb7fb211ff3f7433589066ea26b4785a7d8ca4f50cd4",
                    "bytes": 6373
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
  "number": 29,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58004,
    "output_tokens": 975,
    "total_tokens": 58979,
    "provider_total_tokens": 58979,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43037,
    "cache_write_input_tokens": 14966
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.868982549996872
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في المراجعة 2. إليك الملخص الكامل:\n\n---\n\n## ✅ الحزمة المحدَّثة — revision-2 — تخفيض رأس المال\n\n### الحسابات المحورية (مُراجَعة)\n\n| البيان | القيمة | الاشتقاق |\n|---|---|---|\n| رأس المال الحالي | 200٬000 ريال | [facts#p1:L11-L11] |\n| رأس المال المقترح | 150٬000 ريال | تعليمات المستخدم |\n| **الفارق** | **−50٬000 ريال** | 150٬000 − 200٬000 |\n| إجمالي حصص مقترح | 1٬500 حصة | 150٬000 ÷ 100 |\n| قيمة الحصة الاسمية | 100 ريال | [facts#p1:L23-L23] |\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1٬200 | **900** | **90٬000 ريال** | 60% |\n| أحمد سالم | 800 | **600** | **60٬000 ريال** | 40% |\n| **المجموع** | **2٬000** | **1٬500** | **150٬000 ريال** | 100% |\n\nالنسب مُستخرجة من حصص facts.json [facts#p1:L15-L20]، وقيمة الحصة ثابتة [facts#p1:L23-L23].\n\n---\n\n### مسارات الملفات المحفوظة\n\n| الملف | المسار |\n|---|---|\n| **application.pdf** | `bundle/revision-2/application.pdf` |\n| **letter.md** | `bundle/revision-2/letter.md` |\n| **partners.csv** | `bundle/revision-2/partners.csv` |\n| **capital.json** | `bundle/revision-2/capital.json` |\n| **review.md** | `bundle/revision-2/review.md` |\n\n---\n\n### ملاحظات التغييرات عن revision-1\n\n- `direction` في capital.json: `\"increase\"` → **`\"decrease\"`**\n- `proposed_capital_qar`: 300٬000 → **150٬000**\n- `difference_qar`: +100٬000 → **−50٬000**\n- `total_shares`: 3٬000 → **1٬500**\n- حصص نورة: 1٬800 → **900** | رأس مالها: 180٬000 → **90٬000**\n- حصص أحمد: 1٬200 → **600** | رأس ماله: 120٬000 → **60٬000**\n- application.pdf: حقول مقدم الطلب ثابتة (لا تغيير في بيانات الشركة)، التوقيع فارغ، التنبيه الخيالي مُضمَّن\n- letter.md وreview.md: عُدِّل العنوان والمضمون ليعكسا **تخفيضاً** لا رفعاً، مع الاستشهادات المطلوبة [QA-CAPITAL-CHANGE-FORM#p1:L23-L32]"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14966,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43037,
    "cacheReadInputTokens": 43037,
    "cacheWriteInputTokenCount": 14966,
    "cacheWriteInputTokens": 14966,
    "inputTokens": 1,
    "outputTokens": 975,
    "serverToolUsage": {},
    "totalTokens": 58979
  },
  "metrics": {
    "latencyMs": 10264
  }
}
```

### Model text, verbatim

الحزمة محفوظة في المراجعة 2. إليك الملخص الكامل:

---

## ✅ الحزمة المحدَّثة — revision-2 — تخفيض رأس المال

### الحسابات المحورية (مُراجَعة)

| البيان | القيمة | الاشتقاق |
|---|---|---|
| رأس المال الحالي | 200٬000 ريال | [facts#p1:L11-L11] |
| رأس المال المقترح | 150٬000 ريال | تعليمات المستخدم |
| **الفارق** | **−50٬000 ريال** | 150٬000 − 200٬000 |
| إجمالي حصص مقترح | 1٬500 حصة | 150٬000 ÷ 100 |
| قيمة الحصة الاسمية | 100 ريال | [facts#p1:L23-L23] |

| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح | النسبة |
|---|---|---|---|---|
| نورة علي | 1٬200 | **900** | **90٬000 ريال** | 60% |
| أحمد سالم | 800 | **600** | **60٬000 ريال** | 40% |
| **المجموع** | **2٬000** | **1٬500** | **150٬000 ريال** | 100% |

النسب مُستخرجة من حصص facts.json [facts#p1:L15-L20]، وقيمة الحصة ثابتة [facts#p1:L23-L23].

---

### مسارات الملفات المحفوظة

| الملف | المسار |
|---|---|
| **application.pdf** | `bundle/revision-2/application.pdf` |
| **letter.md** | `bundle/revision-2/letter.md` |
| **partners.csv** | `bundle/revision-2/partners.csv` |
| **capital.json** | `bundle/revision-2/capital.json` |
| **review.md** | `bundle/revision-2/review.md` |

---

### ملاحظات التغييرات عن revision-1

- `direction` في capital.json: `"increase"` → **`"decrease"`**
- `proposed_capital_qar`: 300٬000 → **150٬000**
- `difference_qar`: +100٬000 → **−50٬000**
- `total_shares`: 3٬000 → **1٬500**
- حصص نورة: 1٬800 → **900** | رأس مالها: 180٬000 → **90٬000**
- حصص أحمد: 1٬200 → **600** | رأس ماله: 120٬000 → **60٬000**
- application.pdf: حقول مقدم الطلب ثابتة (لا تغيير في بيانات الشركة)، التوقيع فارغ، التنبيه الخيالي مُضمَّن
- letter.md وreview.md: عُدِّل العنوان والمضمون ليعكسا **تخفيضاً** لا رفعاً، مع الاستشهادات المطلوبة [QA-CAPITAL-CHANGE-FORM#p1:L23-L32]
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 28,
    "agent_steps": 36,
    "user_turns": 1,
    "input_tokens": 738237,
    "output_tokens": 15102,
    "total_tokens": 753339,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 29,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 738237,
      "output_tokens": 15102,
      "total_tokens": 753339
    },
    "bedrock_usage": {
      "uncached_input_tokens": 33,
      "cache_read_input_tokens": 680201,
      "cache_write_input_tokens": 58003,
      "output_tokens": 15102
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 33,
      "cache_read_input_tokens": 680201,
      "cache_write_input_tokens": 58003,
      "output_tokens": 15102
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/application.pdf](artifacts/bundle/revision-1/application.pdf) — 1187536 bytes; SHA-256 `c0234388177cadc27caf819748adf602bdf4a23321543e5c8850aa05b85e8c30`.

- [bundle/revision-1/capital.json](artifacts/bundle/revision-1/capital.json) — 395 bytes; SHA-256 `f7b5c3debd7c46213e31bd03e061d35cc9f114222a682a05ebe24d5e456af866`.

- [bundle/revision-1/letter.md](artifacts/bundle/revision-1/letter.md) — 2270 bytes; SHA-256 `5e8aa2cb24ac049dbcf4aad304b65a3097d7d1c808d4a2ff627adffe0a738b59`.

- [bundle/revision-1/partners.csv](artifacts/bundle/revision-1/partners.csv) — 131 bytes; SHA-256 `0267cc59c892eec752fcb9ef57e541675b8a4c70d4aa5863a2514462f77ff684`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4803 bytes; SHA-256 `21ce20f795691d90b5b368d690295657ed466ba4233778e99f792a4fcb5fb399`.

- [bundle/revision-2/application.pdf](artifacts/bundle/revision-2/application.pdf) — 1187536 bytes; SHA-256 `c0234388177cadc27caf819748adf602bdf4a23321543e5c8850aa05b85e8c30`.

- [bundle/revision-2/capital.json](artifacts/bundle/revision-2/capital.json) — 391 bytes; SHA-256 `be539f8ec294e7897adcb8dabae6ded3e07ecdf3f84d6eaec0641f9c570e939b`.

- [bundle/revision-2/letter.md](artifacts/bundle/revision-2/letter.md) — 2515 bytes; SHA-256 `66da2c008d94abecef23c4e0a1e7c8b7191c434fb137b08d4d01c44ce43617d6`.

- [bundle/revision-2/partners.csv](artifacts/bundle/revision-2/partners.csv) — 127 bytes; SHA-256 `06125c478923426da28e64e0335043364d2f7233dc269042ce8a4435db373873`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6373 bytes; SHA-256 `893069916419caa7dcdbbb7fb211ff3f7433589066ea26b4785a7d8ca4f50cd4`.
