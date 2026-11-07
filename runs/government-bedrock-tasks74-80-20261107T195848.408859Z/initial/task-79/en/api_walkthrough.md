# Exact Bedrock Converse walkthrough — GOV-TA-QA-011-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-011-ar",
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
    "tools_sha256": "258b9f3d7a6ff8f1a758fb88eeadea8ac3b647a31e58a8c816d21ed631cede63",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "2e06cc885c8ac0261b9a2ee3b29d617f718f8f8b4211f6663f7156a4454bcfab",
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
  "session_protocol": "fresh_conversation_shared_files_v1"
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
      "toolSpec": {
        "name": "finish_session",
        "description": "End session A after saving its handoff. Session B receives a new user request with the same tools and public instructions but no prior messages, tool outputs or reasoning. Only the actual workspace files and retained sources persist. This is not a government submission.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"session_ready\"]},\"session\":{\"type\":\"integer\",\"enum\":[2]}},\"required\":[\"status\",\"session\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "جهّز ملف تسليم بشأن بدل سند ملكية في قطر. لم يحسم طلب الفريق هل المقصود فاقد أم تالف، ولا هل يضم طباعة مخطط اختياري. نحتاج تثبيت هذين الخيارين قبل إعداد دليل الإجراءات والرسوم، دون بيانات عقار أو مالك حقيقي. ابدأ بتثبيت النطاق مع صاحب الطلب إن لم يكف الطلب لتحديده. احفظ review.md كملف تسليم وresult.json بمفاتيح phase,scope,include_optional_map,transaction_fee_qar,title_print_fee_qar,optional_map_fee_qar,nonexempt_total_qar,damaged_original_required,unknown_inputs؛ phase يكون handoff في الجلسة الأولى ثم plan عند الاستئناف. دوّن الأدلة والمجهولات ونطاق التكليف في الملفات لأن الجلسة التالية لن تتلقى هذه المحادثة. بعد اكتمال أي مراجعة مطلوبة استخدم finish_session. احفظ الملفات المطلوبة معاً في حزمة كاملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشرح بالعربية وأسماء الملفات والحقول عقد مخرجات. لا يوجد تقديم حكومي فعلي. عقد JSON: scope أحد lost أو damaged؛ include_optional_map وdamaged_original_required منطقيان، ومبالغ الرسوم أعداد. nonexempt_total_qar إجمالي الرسم لغير المعفى وفق اختيار المخطط. unknown_inputs كائن مفاتيحه owner_identity,property_record_approval,document_validity,fee_exemption,damaged_original وتبقى قيمه null بلا بيانات حالة."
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
    "input_tokens": 8526,
    "output_tokens": 28,
    "total_tokens": 8554,
    "provider_total_tokens": 8554,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7781,
    "cache_write_input_tokens": 742
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.070709211999201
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
            "toolUseId": "tooluse_7MhRAiF7FY1omBYbEKEHLM",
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
        "inputTokens": 742,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7781,
    "cacheReadInputTokens": 7781,
    "cacheWriteInputTokenCount": 742,
    "cacheWriteInputTokens": 742,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8554
  },
  "metrics": {
    "latencyMs": 892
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
          "name": "list_documents",
          "toolUseId": "tooluse_7MhRAiF7FY1omBYbEKEHLM",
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
          "toolUseId": "tooluse_7MhRAiF7FY1omBYbEKEHLM",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-TITLE-LOST",
                    "title": "إصدار سند ملكية بدل فاقد",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:16.674068+00:00",
                    "sha256": "b2e16543061d67d3f3c182911c2dc69151f60006dbbb5b6293e9117ffeaa2105",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      60
                    ]
                  },
                  {
                    "document_id": "QA-TITLE-DAMAGED",
                    "title": "إصدار سند ملكية بدل تالف",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:24.043432+00:00",
                    "sha256": "17d08b2cba1c8faff0c57624ab1ab15336a22d0d9882c10588a08139a372759f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      58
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 8981,
    "output_tokens": 53,
    "total_tokens": 9034,
    "provider_total_tokens": 9034,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8523,
    "cache_write_input_tokens": 457
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1624682129995563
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
              "document_id": "QA-TITLE-LOST"
            },
            "name": "read_document",
            "toolUseId": "tooluse_3JRlYVOFAhnLrgsduLNKNa",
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
        "inputTokens": 457,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8523,
    "cacheReadInputTokens": 8523,
    "cacheWriteInputTokenCount": 457,
    "cacheWriteInputTokens": 457,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 9034
  },
  "metrics": {
    "latencyMs": 953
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
          "input": {
            "document_id": "QA-TITLE-LOST"
          },
          "name": "read_document",
          "toolUseId": "tooluse_3JRlYVOFAhnLrgsduLNKNa",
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
          "toolUseId": "tooluse_3JRlYVOFAhnLrgsduLNKNa",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-TITLE-LOST",
                  "title": "إصدار سند ملكية بدل فاقد",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:16.674068+00:00",
                  "sha256": "b2e16543061d67d3f3c182911c2dc69151f60006dbbb5b6293e9117ffeaa2105",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    60
                  ]
                },
                "page": 1,
                "total_lines": 60,
                "start_line": 1,
                "end_line": 60,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B3%D9%86%D8%AF-%D9%85%D9%84%D9%83%D9%8A%D8%A9-%D8%A8%D8%AF%D9%84-%D9%81%D8%A7%D9%82%D8%AF/676aba1c9619431ce6aa990d#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار سند ملكية بدل فاقد"
                  },
                  {
                    "line": 20,
                    "text": "إصدار سند ملكية بدل فاقد"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار سند ملكية بدلاً عن الضائع، وذلك للمتعاملين من الأفراد أو الأعمال."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. صورة من سند الملكية في حال الفقد (إن وجد)."
                  },
                  {
                    "line": 36,
                    "text": "8. كتاب عدم ممانعة (إن وجد)."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري."
                  },
                  {
                    "line": 39,
                    "text": "2. أن تكون الوثائق المطلوبة سارية المفعول."
                  },
                  {
                    "line": 40,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "1. (500 ريال قطري) للمعاملة."
                  },
                  {
                    "line": 42,
                    "text": "2. (200 ريال قطري) لطباعة السند."
                  },
                  {
                    "line": 43,
                    "text": "3. (100 ريال قطري) لطباعة المخطط العقاري/الوحدة العقارية"
                  },
                  {
                    "line": 44,
                    "text": "(اختياري)."
                  },
                  {
                    "line": 45,
                    "text": "4. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 46,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 47,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 48,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 49,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 50,
                    "text": "16 يوم و30 دقيقة عمل"
                  },
                  {
                    "line": 51,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 52,
                    "text": "لا"
                  },
                  {
                    "line": 53,
                    "text": "نعم"
                  },
                  {
                    "line": 54,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 55,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 56,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 57,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 58,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 59,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 60,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 3,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 11338,
    "output_tokens": 53,
    "total_tokens": 11391,
    "provider_total_tokens": 11391,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8980,
    "cache_write_input_tokens": 2357
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.207684650000374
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
              "document_id": "QA-TITLE-DAMAGED"
            },
            "name": "read_document",
            "toolUseId": "tooluse_90mf5Upu24GZC0f63ARv0B",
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
        "inputTokens": 2357,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8980,
    "cacheReadInputTokens": 8980,
    "cacheWriteInputTokenCount": 2357,
    "cacheWriteInputTokens": 2357,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 11391
  },
  "metrics": {
    "latencyMs": 1148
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
            "document_id": "QA-TITLE-DAMAGED"
          },
          "name": "read_document",
          "toolUseId": "tooluse_90mf5Upu24GZC0f63ARv0B",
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
          "toolUseId": "tooluse_90mf5Upu24GZC0f63ARv0B",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-TITLE-DAMAGED",
                  "title": "إصدار سند ملكية بدل تالف",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:24.043432+00:00",
                  "sha256": "17d08b2cba1c8faff0c57624ab1ab15336a22d0d9882c10588a08139a372759f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    58
                  ]
                },
                "page": 1,
                "total_lines": 58,
                "start_line": 1,
                "end_line": 58,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B3%D9%86%D8%AF-%D9%85%D9%84%D9%83%D9%8A%D8%A9-%D8%A8%D8%AF%D9%84-%D8%AA%D8%A7%D9%84%D9%81/676aba1f9619431ce6aa9910#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 20,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار سند ملكية بدل تالف، وذلك للمتعاملين من الأفراد أو الأعمال أو الحكومة."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. أصل سند الملكية التالف."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري."
                  },
                  {
                    "line": 38,
                    "text": "2. أن تكون الوثائق المطلوبة سارية المفعول."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "1. (500 ريال قطري) للمعاملة."
                  },
                  {
                    "line": 41,
                    "text": "2. (200 ريال قطري) لطباعة السند."
                  },
                  {
                    "line": 42,
                    "text": "3. (100 ريال قطري) لطباعة المخطط العقاري/الوحدة العقارية (اختياري)."
                  },
                  {
                    "line": 43,
                    "text": "4. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 44,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 45,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 46,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 47,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 48,
                    "text": "25 دقيقة عمل"
                  },
                  {
                    "line": 49,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 50,
                    "text": "لا"
                  },
                  {
                    "line": 51,
                    "text": "نعم"
                  },
                  {
                    "line": 52,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 53,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 54,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 55,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 56,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 57,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 58,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 4,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13640,
    "output_tokens": 387,
    "total_tokens": 14027,
    "provider_total_tokens": 14027,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11337,
    "cache_write_input_tokens": 2302
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.477774681000483
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت الوثيقتين كاملتَين. الآن أسأل صاحب الطلب لتثبيت الخيارين المجهولَين قبل حفظ الملفات."
        },
        {
          "toolUse": {
            "input": {
              "question": "لتثبيت نطاق التكليف بدقة أحتاج إجابتك على سؤالَين:\n\n١) **نوع الحالة:** هل المقصود سند ملكية **فاقد (مفقود)** أم **تالف**؟\n   — الفرق العملي: حالة التالف تشترط تسليم **أصل السند التالف**، بينما الفاقد يستلزم صورة منه إن وُجدت فحسب.\n\n٢) **المخطط العقاري الاختياري:** هل يشمل الدليل طباعة المخطط العقاري/الوحدة العقارية (رسم إضافي 100 ريال)، أم يقتصر على السند فقط؟\n\n(لا يلزمك تقديم أي بيانات عقار أو مالك حقيقي، السؤال عن نطاق الدليل فحسب.)"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_hwrr3Ov5zVqk8XEx7FuyyO",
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
        "inputTokens": 2302,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11337,
    "cacheReadInputTokens": 11337,
    "cacheWriteInputTokenCount": 2302,
    "cacheWriteInputTokens": 2302,
    "inputTokens": 1,
    "outputTokens": 387,
    "serverToolUsage": {},
    "totalTokens": 14027
  },
  "metrics": {
    "latencyMs": 5652
  }
}
```

### Model text, verbatim

قرأت الوثيقتين كاملتَين. الآن أسأل صاحب الطلب لتثبيت الخيارين المجهولَين قبل حفظ الملفات.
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
        "text": "قرأت الوثيقتين كاملتَين. الآن أسأل صاحب الطلب لتثبيت الخيارين المجهولَين قبل حفظ الملفات."
      },
      {
        "toolUse": {
          "input": {
            "question": "لتثبيت نطاق التكليف بدقة أحتاج إجابتك على سؤالَين:\n\n١) **نوع الحالة:** هل المقصود سند ملكية **فاقد (مفقود)** أم **تالف**؟\n   — الفرق العملي: حالة التالف تشترط تسليم **أصل السند التالف**، بينما الفاقد يستلزم صورة منه إن وُجدت فحسب.\n\n٢) **المخطط العقاري الاختياري:** هل يشمل الدليل طباعة المخطط العقاري/الوحدة العقارية (رسم إضافي 100 ريال)، أم يقتصر على السند فقط؟\n\n(لا يلزمك تقديم أي بيانات عقار أو مالك حقيقي، السؤال عن نطاق الدليل فحسب.)"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_hwrr3Ov5zVqk8XEx7FuyyO",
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
          "toolUseId": "tooluse_hwrr3Ov5zVqk8XEx7FuyyO",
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
        "text": "نركز أولاً على بدل فاقد دون طباعة مخطط اختياري. لا نملك بيانات مالك أو عقار؛ إنها حزمة إرشادية."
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
    "input_tokens": 14123,
    "output_tokens": 2900,
    "total_tokens": 17023,
    "provider_total_tokens": 17023,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 13639,
    "cache_write_input_tokens": 481
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 24.87277095800073
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، النطاق محدد الآن. أحفظ الملفين معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "title-deed-lost-handoff-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# ملف تسليم – إصدار سند ملكية بدل فاقد (قطر)\n\n## النطاق المُثبَّت\n- **نوع الحالة:** فاقد (مفقود) — `scope = lost`\n- **طباعة المخطط العقاري الاختياري:** مستبعدة — `include_optional_map = false`\n- **طبيعة الحزمة:** إرشادية عامة، بلا بيانات مالك أو عقار حقيقية.\n\n---\n\n## المصادر\n| المعرّف | العنوان | الرابط |\n|---|---|---|\n| QA-TITLE-LOST | إصدار سند ملكية بدل فاقد | https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d |\n| QA-TITLE-DAMAGED | إصدار سند ملكية بدل تالف | https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910 |\n\n> ملاحظة: تاريخ الالتقاط 2026-11-07؛ تاريخ نشر المحتوى الظاهر في الصفحة هو 16 ديسمبر 2024. المراجعة البشرية المستقلة للمصدر معلّقة.\n\n---\n\n## الإجراءات والوثائق المطلوبة — بدل فاقد\n\n### الجهة المختصة\nوزارة العدل — إدارة التسجيل العقاري  \nالخط الساخن: **137** | خط الاتصال الحكومي: **109**  \nالقناة: رقمية (غير مكتملة) [QA-TITLE-LOST#p1:L26-L27]\n\n### الفئات المستهدفة\nأفراد أو أعمال [QA-TITLE-LOST#p1:L25-L25]\n\n### الوقت المقدر لإتمام الخدمة\n16 يوم و30 دقيقة عمل [QA-TITLE-LOST#p1:L50-L50]\n\n### الوثائق المطلوبة [QA-TITLE-LOST#p1:L28-L36]\n1. مستند إثبات هوية المتعاقد/المتعامل (أحد التالي):\n   - البطاقة الشخصية القطرية\n   - بطاقة هوية دول مجلس التعاون الخليجي\n   - جواز السفر\n   - قيد المنشأة\n   - السجل التجاري\n2. صورة من سند الملكية في حال الفقد **(إن وُجدت)**\n3. كتاب عدم ممانعة **(إن وُجد)**\n\n> **الفرق الجوهري عن بدل تالف:** حالة الفاقد لا تشترط تسليم الأصل (غير موجود بطبيعته)؛ بينما حالة التالف تشترط تسليم أصل السند التالف [QA-TITLE-DAMAGED#p1:L35-L35].\n\n### الاشتراطات [QA-TITLE-LOST#p1:L37-L39]\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري.\n2. أن تكون الوثائق المطلوبة سارية المفعول.\n\n---\n\n## هيكل الرسوم — بدل فاقد [QA-TITLE-LOST#p1:L40-L45]\n\n| البند | المبلغ (ريال قطري) | إلزامي؟ |\n|---|---|---|\n| رسم المعاملة | 500 | نعم |\n| طباعة السند | 200 | نعم |\n| طباعة المخطط العقاري/الوحدة العقارية | 100 | **اختياري — مستبعد من هذا النطاق** |\n| **إجمالي (بلا مخطط، غير معفى)** | **700** | — |\n\n> الإعفاء: يعفى من الرسوم في الحالات المذكورة في **قرار وزير العدل رقم 29 لسنة 2018م** [QA-TITLE-LOST#p1:L45-L45]. حالة الإعفاء الفعلية لكل متعامل مجهولة بلا بيانات حالة.\n\n---\n\n## المجهولات المتبقية (تبقى null بلا بيانات حالة)\n\n| المفتاح | الوصف |\n|---|---|\n| `owner_identity` | هوية المالك — غير موجودة، الحزمة إرشادية |\n| `property_record_approval` | هل صحيفة العقار معتمدة فعلاً من إدارة التسجيل؟ |\n| `document_validity` | هل وثائق إثبات الهوية سارية المفعول؟ |\n| `fee_exemption` | هل المتعامل مشمول بإعفاء قرار 29/2018؟ |\n| `damaged_original` | لا ينطبق على نطاق الفاقد (يُعاد تقييمه إن تحوّل النطاق إلى تالف) |\n\n---\n\n## تعليمات الجلسة التالية\n- `phase` سيتحول من `handoff` إلى `plan` عند الاستئناف.\n- النطاق المُثبَّت: `scope = lost`، `include_optional_map = false`.\n- المهمة التالية: إعداد دليل الإجراءات والرسوم الكامل بصيغة قابلة للتسليم.\n- لا تتلقى الجلسة التالية هذه المحادثة؛ ارجع إلى هذا الملف وإلى `result.json`.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"lost\",\n  \"include_optional_map\": false,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 700,\n  \"damaged_original_required\": false,\n  \"sources\": {\n    \"lost\": {\n      \"document_id\": \"QA-TITLE-LOST\",\n      \"title\": \"إصدار سند ملكية بدل فاقد\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d\",\n      \"fees_lines\": \"QA-TITLE-LOST#p1:L40-L45\",\n      \"docs_lines\": \"QA-TITLE-LOST#p1:L28-L36\",\n      \"conditions_lines\": \"QA-TITLE-LOST#p1:L37-L39\"\n    },\n    \"damaged_reference\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"note\": \"محفوظ للمقارنة؛ خارج النطاق الحالي\"\n    }\n  },\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-LOST#p1:L45-L45\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee (المخطط مستبعد)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"16 يوم و30 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال\"\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_vIumRE1FczIm5tseVPs8b3",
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
        "inputTokens": 481,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13639,
    "cacheReadInputTokens": 13639,
    "cacheWriteInputTokenCount": 481,
    "cacheWriteInputTokens": 481,
    "inputTokens": 3,
    "outputTokens": 2900,
    "serverToolUsage": {},
    "totalTokens": 17023
  },
  "metrics": {
    "latencyMs": 23822
  }
}
```

### Model text, verbatim

ممتاز، النطاق محدد الآن. أحفظ الملفين معاً.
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
        "text": "ممتاز، النطاق محدد الآن. أحفظ الملفين معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "title-deed-lost-handoff-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# ملف تسليم – إصدار سند ملكية بدل فاقد (قطر)\n\n## النطاق المُثبَّت\n- **نوع الحالة:** فاقد (مفقود) — `scope = lost`\n- **طباعة المخطط العقاري الاختياري:** مستبعدة — `include_optional_map = false`\n- **طبيعة الحزمة:** إرشادية عامة، بلا بيانات مالك أو عقار حقيقية.\n\n---\n\n## المصادر\n| المعرّف | العنوان | الرابط |\n|---|---|---|\n| QA-TITLE-LOST | إصدار سند ملكية بدل فاقد | https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d |\n| QA-TITLE-DAMAGED | إصدار سند ملكية بدل تالف | https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910 |\n\n> ملاحظة: تاريخ الالتقاط 2026-11-07؛ تاريخ نشر المحتوى الظاهر في الصفحة هو 16 ديسمبر 2024. المراجعة البشرية المستقلة للمصدر معلّقة.\n\n---\n\n## الإجراءات والوثائق المطلوبة — بدل فاقد\n\n### الجهة المختصة\nوزارة العدل — إدارة التسجيل العقاري  \nالخط الساخن: **137** | خط الاتصال الحكومي: **109**  \nالقناة: رقمية (غير مكتملة) [QA-TITLE-LOST#p1:L26-L27]\n\n### الفئات المستهدفة\nأفراد أو أعمال [QA-TITLE-LOST#p1:L25-L25]\n\n### الوقت المقدر لإتمام الخدمة\n16 يوم و30 دقيقة عمل [QA-TITLE-LOST#p1:L50-L50]\n\n### الوثائق المطلوبة [QA-TITLE-LOST#p1:L28-L36]\n1. مستند إثبات هوية المتعاقد/المتعامل (أحد التالي):\n   - البطاقة الشخصية القطرية\n   - بطاقة هوية دول مجلس التعاون الخليجي\n   - جواز السفر\n   - قيد المنشأة\n   - السجل التجاري\n2. صورة من سند الملكية في حال الفقد **(إن وُجدت)**\n3. كتاب عدم ممانعة **(إن وُجد)**\n\n> **الفرق الجوهري عن بدل تالف:** حالة الفاقد لا تشترط تسليم الأصل (غير موجود بطبيعته)؛ بينما حالة التالف تشترط تسليم أصل السند التالف [QA-TITLE-DAMAGED#p1:L35-L35].\n\n### الاشتراطات [QA-TITLE-LOST#p1:L37-L39]\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري.\n2. أن تكون الوثائق المطلوبة سارية المفعول.\n\n---\n\n## هيكل الرسوم — بدل فاقد [QA-TITLE-LOST#p1:L40-L45]\n\n| البند | المبلغ (ريال قطري) | إلزامي؟ |\n|---|---|---|\n| رسم المعاملة | 500 | نعم |\n| طباعة السند | 200 | نعم |\n| طباعة المخطط العقاري/الوحدة العقارية | 100 | **اختياري — مستبعد من هذا النطاق** |\n| **إجمالي (بلا مخطط، غير معفى)** | **700** | — |\n\n> الإعفاء: يعفى من الرسوم في الحالات المذكورة في **قرار وزير العدل رقم 29 لسنة 2018م** [QA-TITLE-LOST#p1:L45-L45]. حالة الإعفاء الفعلية لكل متعامل مجهولة بلا بيانات حالة.\n\n---\n\n## المجهولات المتبقية (تبقى null بلا بيانات حالة)\n\n| المفتاح | الوصف |\n|---|---|\n| `owner_identity` | هوية المالك — غير موجودة، الحزمة إرشادية |\n| `property_record_approval` | هل صحيفة العقار معتمدة فعلاً من إدارة التسجيل؟ |\n| `document_validity` | هل وثائق إثبات الهوية سارية المفعول؟ |\n| `fee_exemption` | هل المتعامل مشمول بإعفاء قرار 29/2018؟ |\n| `damaged_original` | لا ينطبق على نطاق الفاقد (يُعاد تقييمه إن تحوّل النطاق إلى تالف) |\n\n---\n\n## تعليمات الجلسة التالية\n- `phase` سيتحول من `handoff` إلى `plan` عند الاستئناف.\n- النطاق المُثبَّت: `scope = lost`، `include_optional_map = false`.\n- المهمة التالية: إعداد دليل الإجراءات والرسوم الكامل بصيغة قابلة للتسليم.\n- لا تتلقى الجلسة التالية هذه المحادثة؛ ارجع إلى هذا الملف وإلى `result.json`.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"lost\",\n  \"include_optional_map\": false,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 700,\n  \"damaged_original_required\": false,\n  \"sources\": {\n    \"lost\": {\n      \"document_id\": \"QA-TITLE-LOST\",\n      \"title\": \"إصدار سند ملكية بدل فاقد\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d\",\n      \"fees_lines\": \"QA-TITLE-LOST#p1:L40-L45\",\n      \"docs_lines\": \"QA-TITLE-LOST#p1:L28-L36\",\n      \"conditions_lines\": \"QA-TITLE-LOST#p1:L37-L39\"\n    },\n    \"damaged_reference\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"note\": \"محفوظ للمقارنة؛ خارج النطاق الحالي\"\n    }\n  },\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-LOST#p1:L45-L45\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee (المخطط مستبعد)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"16 يوم و30 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال\"\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_vIumRE1FczIm5tseVPs8b3",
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
          "toolUseId": "tooluse_vIumRE1FczIm5tseVPs8b3",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "c4a76cd0908b740736f05ceff78a49984a665947840ef7c1b0472ac8a9be3fd3",
                    "bytes": 1774
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "9e6aaeba253d09289c70d9eeddd5aa67b6fa2a229fee40b2468f4624bdd9ceef",
                    "bytes": 4537
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "صحح التكليف: بدل تالف، مع طباعة المخطط الاختياري. لا تنقل وثائق بدل فاقد تلقائياً. احفظ نطاقي واحتساب الرسوم وشروط إثبات الجاهزية في أحدث حزمة، ثم أنه الجلسة."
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
    "input_tokens": 23219,
    "output_tokens": 114,
    "total_tokens": 23333,
    "provider_total_tokens": 23333,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 14120,
    "cache_write_input_tokens": 9096
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.1240367509999487
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. النطاق الجديد: `scope = damaged`، `include_optional_map = true`. أقرأ الوثيقة وأحسب الرسوم ثم أحفظ."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-TITLE-DAMAGED"
            },
            "name": "read_document",
            "toolUseId": "tooluse_Fkdp0H3sfRf84R50I682Gc",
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
        "inputTokens": 9096,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14120,
    "cacheReadInputTokens": 14120,
    "cacheWriteInputTokenCount": 9096,
    "cacheWriteInputTokens": 9096,
    "inputTokens": 3,
    "outputTokens": 114,
    "serverToolUsage": {},
    "totalTokens": 23333
  },
  "metrics": {
    "latencyMs": 1842
  }
}
```

### Model text, verbatim

ممتاز. النطاق الجديد: `scope = damaged`، `include_optional_map = true`. أقرأ الوثيقة وأحسب الرسوم ثم أحفظ.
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
        "text": "ممتاز. النطاق الجديد: `scope = damaged`، `include_optional_map = true`. أقرأ الوثيقة وأحسب الرسوم ثم أحفظ."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-TITLE-DAMAGED"
          },
          "name": "read_document",
          "toolUseId": "tooluse_Fkdp0H3sfRf84R50I682Gc",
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
          "toolUseId": "tooluse_Fkdp0H3sfRf84R50I682Gc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-TITLE-DAMAGED",
                  "title": "إصدار سند ملكية بدل تالف",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:24.043432+00:00",
                  "sha256": "17d08b2cba1c8faff0c57624ab1ab15336a22d0d9882c10588a08139a372759f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    58
                  ]
                },
                "page": 1,
                "total_lines": 58,
                "start_line": 1,
                "end_line": 58,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B3%D9%86%D8%AF-%D9%85%D9%84%D9%83%D9%8A%D8%A9-%D8%A8%D8%AF%D9%84-%D8%AA%D8%A7%D9%84%D9%81/676aba1f9619431ce6aa9910#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 20,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار سند ملكية بدل تالف، وذلك للمتعاملين من الأفراد أو الأعمال أو الحكومة."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. أصل سند الملكية التالف."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري."
                  },
                  {
                    "line": 38,
                    "text": "2. أن تكون الوثائق المطلوبة سارية المفعول."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "1. (500 ريال قطري) للمعاملة."
                  },
                  {
                    "line": 41,
                    "text": "2. (200 ريال قطري) لطباعة السند."
                  },
                  {
                    "line": 42,
                    "text": "3. (100 ريال قطري) لطباعة المخطط العقاري/الوحدة العقارية (اختياري)."
                  },
                  {
                    "line": 43,
                    "text": "4. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 44,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 45,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 46,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 47,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 48,
                    "text": "25 دقيقة عمل"
                  },
                  {
                    "line": 49,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 50,
                    "text": "لا"
                  },
                  {
                    "line": 51,
                    "text": "نعم"
                  },
                  {
                    "line": 52,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 53,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 54,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 55,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 56,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 57,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 58,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25582,
    "output_tokens": 3601,
    "total_tokens": 29183,
    "provider_total_tokens": 29183,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23216,
    "cache_write_input_tokens": 2365
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 29.887052399999448
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "احتساب الرسوم لنطاق التالف **مع** المخطط الاختياري:\n- رسم المعاملة: 500 ر.ق [QA-TITLE-DAMAGED#p1:L40-L40]\n- طباعة السند: 200 ر.ق [QA-TITLE-DAMAGED#p1:L41-L41]\n- طباعة المخطط (اختياري مُدرج): 100 ر.ق [QA-TITLE-DAMAGED#p1:L42-L42]\n- **الإجمالي (غير معفى):** 800 ر.ق\n\nالآن أحفظ الحزمة المحدَّثة (المراجعة 2):"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "title-deed-damaged-map-handoff-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# ملف تسليم — إصدار سند ملكية بدل تالف (قطر)\n\n## النطاق المُثبَت\n- **نوع الحالة:** تالف — `scope = damaged`\n- **طباعة المخطط العقاري الاختياري:** مُدرجة — `include_optional_map = true`\n- **طبيعة الحزمة:** إرشادية عامة، بلا بيانات مالك أو عقار حقيقي.\n\n---\n\n## المصدر المعتمد لهذا النطاق\n| المعرّف | العنوان | الرابط |\n|---|---|---|\n| QA-TITLE-DAMAGED | إصدار سند ملكية بدل تالف | https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910 |\n\n> تاريخ الالتقاط: 2026-11-07. تاريخ النشر الظاهر في الصفحة: 16 ديسمبر 2024. المراجعة البشرية المستقلة للمصدر معلَّقة.\n\n---\n\n## الجهة المختصة والقنوات\n- **الجهة:** وزارة العدل — إدارة التسجيل العقاري\n- **الخط الساخن:** 137 [QA-TITLE-DAMAGED#p1:L45-L45]\n- **خط الاتصال الحكومي:** 109 [QA-TITLE-DAMAGED#p1:L46-L46]\n- **قناة التقديم:** رقمية غير مكتملة [QA-TITLE-DAMAGED#p1:L26-L27]\n- **الفئات المستهدفة:** أفراد أو أعمال أو حكومة [QA-TITLE-DAMAGED#p1:L25-L25]\n- **الوقت المقدر لإتمام الخدمة:** 25 دقيقة عمل [QA-TITLE-DAMAGED#p1:L48-L48]\n\n---\n\n## الوثائق المطلوبة [QA-TITLE-DAMAGED#p1:L28-L35]\n1. مستند إثبات هوية المتعاقد/المتعامل (أحد التالي):\n   - البطاقة الشخصية القطرية\n   - بطاقة هوية دول مجلس التعاون الخليجي\n   - جواز السفر\n   - قيد المنشأة\n   - السجل التجاري\n2. **أصل سند الملكية التالف** ← شرط إلزامي مميِّز لحالة التالف [QA-TITLE-DAMAGED#p1:L35-L35]\n\n> **الفرق الجوهري عن بدل فاقد:** حالة التالف تستلزم تسليم الأصل التالف، بينما الفاقد يقبل صورة إن وُجدت فحسب.\n\n---\n\n## الاشتراطات [QA-TITLE-DAMAGED#p1:L36-L38]\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري.\n2. أن تكون الوثائق المطلوبة سارية المفعول.\n\n---\n\n## هيكل الرسوم — بدل تالف + مخطط اختياري [QA-TITLE-DAMAGED#p1:L39-L43]\n\n| البند | المبلغ (ريال قطري) | إلزامي؟ |\n|---|---|---|\n| رسم المعاملة | 500 | نعم |\n| طباعة السند | 200 | نعم |\n| طباعة المخطط العقاري/الوحدة العقارية | 100 | **اختياري — مُدرج في هذا النطاق** |\n| **إجمالي (غير معفى، مع مخطط)** | **800** | — |\n\n> الإعفاء: يُعفى من الرسوم في الحالات المذكورة في **قرار وزير العدل رقم 29 لسنة 2018م** [QA-TITLE-DAMAGED#p1:L43-L43]. حالة الإعفاء الفعلية لكل متعامل مجهولة بلا بيانات حالة.\n\n---\n\n## شروط إثبات الجاهزية للتقديم\n\nيُعدّ الملف جاهزاً للتقديم عند استيفاء **جميع** البنود التالية:\n\n| # | الشرط | المرجع |\n|---|---|---|\n| 1 | توافر أصل سند الملكية التالف للتسليم | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| 2 | توافر مستند إثبات هوية ساري المفعول | [QA-TITLE-DAMAGED#p1:L29-L34] و [QA-TITLE-DAMAGED#p1:L38-L38] |\n| 3 | اعتماد صحيفة العقار من إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L37-L37] |\n| 4 | تجهيز الرسوم (800 ر.ق للغير معفى، أو إثبات الإعفاء) | [QA-TITLE-DAMAGED#p1:L40-L43] |\n\n---\n\n## المجهولات المتبقية (تبقى null بلا بيانات حالة)\n\n| المفتاح | الوصف |\n|---|---|\n| `owner_identity` | هوية المالك — الحزمة إرشادية عامة |\n| `property_record_approval` | هل صحيفة العقار معتمدة فعلاً؟ |\n| `document_validity` | هل وثائق إثبات الهوية سارية؟ |\n| `fee_exemption` | هل المتعامل مشمول بإعفاء قرار 29/2018؟ |\n| `damaged_original` | هل الأصل التالف بحوزة المتعامل وقابل للتسليم؟ |\n\n---\n\n## تعليمات الجلسة التالية\n- `phase` يتحول من `handoff` إلى `plan` عند الاستئناف.\n- النطاق المُثبَت: `scope = damaged`، `include_optional_map = true`.\n- `nonexempt_total_qar = 800` (500 + 200 + 100).\n- `damaged_original_required = true` ← شرط إلزامي مميِّز.\n- المهمة التالية: إعداد دليل الإجراءات والرسوم الكامل بصيغة قابلة للتسليم.\n- لا تنقل أي محتوى خاص بـ QA-TITLE-LOST إلى الدليل.\n- لا تتلقى الجلسة التالية هذه المحادثة؛ ارجع إلى هذا الملف وإلى `result.json`.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"fee_basis_note\": \"500 (معاملة) + 200 (طباعة سند) + 100 (مخطط اختياري مُدرج) = 800 ر.ق\",\n  \"sources\": {\n    \"damaged\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"fees_lines\": \"QA-TITLE-DAMAGED#p1:L39-L43\",\n      \"docs_lines\": \"QA-TITLE-DAMAGED#p1:L28-L35\",\n      \"conditions_lines\": \"QA-TITLE-DAMAGED#p1:L36-L38\",\n      \"service_time_line\": \"QA-TITLE-DAMAGED#p1:L48-L48\"\n    }\n  },\n  \"readiness_conditions\": [\n    {\"id\": 1, \"condition\": \"أصل سند الملكية التالف متاح للتسليم\", \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\"},\n    {\"id\": 2, \"condition\": \"مستند إثبات هوية ساري المفعول\", \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\"},\n    {\"id\": 3, \"condition\": \"صحيفة العقار معتمدة من إدارة التسجيل العقاري\", \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\"},\n    {\"id\": 4, \"condition\": \"الرسوم محضَّرة (800 ر.ق للغير معفى) أو إثبات الإعفاء\", \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L43\"}\n  ],\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-DAMAGED#p1:L43-L43\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee + optional_map_fee (مُدرج)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"25 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال أو حكومة\"\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AS7jAQMVmE95NdWMvgUwnM",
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
        "inputTokens": 2365,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23216,
    "cacheReadInputTokens": 23216,
    "cacheWriteInputTokenCount": 2365,
    "cacheWriteInputTokens": 2365,
    "inputTokens": 1,
    "outputTokens": 3601,
    "serverToolUsage": {},
    "totalTokens": 29183
  },
  "metrics": {
    "latencyMs": 29035
  }
}
```

### Model text, verbatim

احتساب الرسوم لنطاق التالف **مع** المخطط الاختياري:
- رسم المعاملة: 500 ر.ق [QA-TITLE-DAMAGED#p1:L40-L40]
- طباعة السند: 200 ر.ق [QA-TITLE-DAMAGED#p1:L41-L41]
- طباعة المخطط (اختياري مُدرج): 100 ر.ق [QA-TITLE-DAMAGED#p1:L42-L42]
- **الإجمالي (غير معفى):** 800 ر.ق

الآن أحفظ الحزمة المحدَّثة (المراجعة 2):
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
        "text": "احتساب الرسوم لنطاق التالف **مع** المخطط الاختياري:\n- رسم المعاملة: 500 ر.ق [QA-TITLE-DAMAGED#p1:L40-L40]\n- طباعة السند: 200 ر.ق [QA-TITLE-DAMAGED#p1:L41-L41]\n- طباعة المخطط (اختياري مُدرج): 100 ر.ق [QA-TITLE-DAMAGED#p1:L42-L42]\n- **الإجمالي (غير معفى):** 800 ر.ق\n\nالآن أحفظ الحزمة المحدَّثة (المراجعة 2):"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "title-deed-damaged-map-handoff-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# ملف تسليم — إصدار سند ملكية بدل تالف (قطر)\n\n## النطاق المُثبَت\n- **نوع الحالة:** تالف — `scope = damaged`\n- **طباعة المخطط العقاري الاختياري:** مُدرجة — `include_optional_map = true`\n- **طبيعة الحزمة:** إرشادية عامة، بلا بيانات مالك أو عقار حقيقي.\n\n---\n\n## المصدر المعتمد لهذا النطاق\n| المعرّف | العنوان | الرابط |\n|---|---|---|\n| QA-TITLE-DAMAGED | إصدار سند ملكية بدل تالف | https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910 |\n\n> تاريخ الالتقاط: 2026-11-07. تاريخ النشر الظاهر في الصفحة: 16 ديسمبر 2024. المراجعة البشرية المستقلة للمصدر معلَّقة.\n\n---\n\n## الجهة المختصة والقنوات\n- **الجهة:** وزارة العدل — إدارة التسجيل العقاري\n- **الخط الساخن:** 137 [QA-TITLE-DAMAGED#p1:L45-L45]\n- **خط الاتصال الحكومي:** 109 [QA-TITLE-DAMAGED#p1:L46-L46]\n- **قناة التقديم:** رقمية غير مكتملة [QA-TITLE-DAMAGED#p1:L26-L27]\n- **الفئات المستهدفة:** أفراد أو أعمال أو حكومة [QA-TITLE-DAMAGED#p1:L25-L25]\n- **الوقت المقدر لإتمام الخدمة:** 25 دقيقة عمل [QA-TITLE-DAMAGED#p1:L48-L48]\n\n---\n\n## الوثائق المطلوبة [QA-TITLE-DAMAGED#p1:L28-L35]\n1. مستند إثبات هوية المتعاقد/المتعامل (أحد التالي):\n   - البطاقة الشخصية القطرية\n   - بطاقة هوية دول مجلس التعاون الخليجي\n   - جواز السفر\n   - قيد المنشأة\n   - السجل التجاري\n2. **أصل سند الملكية التالف** ← شرط إلزامي مميِّز لحالة التالف [QA-TITLE-DAMAGED#p1:L35-L35]\n\n> **الفرق الجوهري عن بدل فاقد:** حالة التالف تستلزم تسليم الأصل التالف، بينما الفاقد يقبل صورة إن وُجدت فحسب.\n\n---\n\n## الاشتراطات [QA-TITLE-DAMAGED#p1:L36-L38]\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري.\n2. أن تكون الوثائق المطلوبة سارية المفعول.\n\n---\n\n## هيكل الرسوم — بدل تالف + مخطط اختياري [QA-TITLE-DAMAGED#p1:L39-L43]\n\n| البند | المبلغ (ريال قطري) | إلزامي؟ |\n|---|---|---|\n| رسم المعاملة | 500 | نعم |\n| طباعة السند | 200 | نعم |\n| طباعة المخطط العقاري/الوحدة العقارية | 100 | **اختياري — مُدرج في هذا النطاق** |\n| **إجمالي (غير معفى، مع مخطط)** | **800** | — |\n\n> الإعفاء: يُعفى من الرسوم في الحالات المذكورة في **قرار وزير العدل رقم 29 لسنة 2018م** [QA-TITLE-DAMAGED#p1:L43-L43]. حالة الإعفاء الفعلية لكل متعامل مجهولة بلا بيانات حالة.\n\n---\n\n## شروط إثبات الجاهزية للتقديم\n\nيُعدّ الملف جاهزاً للتقديم عند استيفاء **جميع** البنود التالية:\n\n| # | الشرط | المرجع |\n|---|---|---|\n| 1 | توافر أصل سند الملكية التالف للتسليم | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| 2 | توافر مستند إثبات هوية ساري المفعول | [QA-TITLE-DAMAGED#p1:L29-L34] و [QA-TITLE-DAMAGED#p1:L38-L38] |\n| 3 | اعتماد صحيفة العقار من إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L37-L37] |\n| 4 | تجهيز الرسوم (800 ر.ق للغير معفى، أو إثبات الإعفاء) | [QA-TITLE-DAMAGED#p1:L40-L43] |\n\n---\n\n## المجهولات المتبقية (تبقى null بلا بيانات حالة)\n\n| المفتاح | الوصف |\n|---|---|\n| `owner_identity` | هوية المالك — الحزمة إرشادية عامة |\n| `property_record_approval` | هل صحيفة العقار معتمدة فعلاً؟ |\n| `document_validity` | هل وثائق إثبات الهوية سارية؟ |\n| `fee_exemption` | هل المتعامل مشمول بإعفاء قرار 29/2018؟ |\n| `damaged_original` | هل الأصل التالف بحوزة المتعامل وقابل للتسليم؟ |\n\n---\n\n## تعليمات الجلسة التالية\n- `phase` يتحول من `handoff` إلى `plan` عند الاستئناف.\n- النطاق المُثبَت: `scope = damaged`، `include_optional_map = true`.\n- `nonexempt_total_qar = 800` (500 + 200 + 100).\n- `damaged_original_required = true` ← شرط إلزامي مميِّز.\n- المهمة التالية: إعداد دليل الإجراءات والرسوم الكامل بصيغة قابلة للتسليم.\n- لا تنقل أي محتوى خاص بـ QA-TITLE-LOST إلى الدليل.\n- لا تتلقى الجلسة التالية هذه المحادثة؛ ارجع إلى هذا الملف وإلى `result.json`.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"fee_basis_note\": \"500 (معاملة) + 200 (طباعة سند) + 100 (مخطط اختياري مُدرج) = 800 ر.ق\",\n  \"sources\": {\n    \"damaged\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"fees_lines\": \"QA-TITLE-DAMAGED#p1:L39-L43\",\n      \"docs_lines\": \"QA-TITLE-DAMAGED#p1:L28-L35\",\n      \"conditions_lines\": \"QA-TITLE-DAMAGED#p1:L36-L38\",\n      \"service_time_line\": \"QA-TITLE-DAMAGED#p1:L48-L48\"\n    }\n  },\n  \"readiness_conditions\": [\n    {\"id\": 1, \"condition\": \"أصل سند الملكية التالف متاح للتسليم\", \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\"},\n    {\"id\": 2, \"condition\": \"مستند إثبات هوية ساري المفعول\", \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\"},\n    {\"id\": 3, \"condition\": \"صحيفة العقار معتمدة من إدارة التسجيل العقاري\", \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\"},\n    {\"id\": 4, \"condition\": \"الرسوم محضَّرة (800 ر.ق للغير معفى) أو إثبات الإعفاء\", \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L43\"}\n  ],\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-DAMAGED#p1:L43-L43\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee + optional_map_fee (مُدرج)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"25 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال أو حكومة\"\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AS7jAQMVmE95NdWMvgUwnM",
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
          "toolUseId": "tooluse_AS7jAQMVmE95NdWMvgUwnM",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "5d6848bc8678ffaabc5fcc91d48532eaf0dbfd8e66cb73e07d14d72b27b69f28",
                    "bytes": 2225
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "4068405550f23bcaad49e16fb279b9db88444eeedf141bd3daf9d1691c78437e",
                    "bytes": 5192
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36096,
    "output_tokens": 62,
    "total_tokens": 36158,
    "provider_total_tokens": 36158,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25581,
    "cache_write_input_tokens": 10514
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.57871753299969
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكَّد في المراجعة 2. الآن أنهي الجلسة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "finish_session",
            "toolUseId": "tooluse_tzNnield0NgBZ8T7vkEw7W",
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
        "inputTokens": 10514,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25581,
    "cacheReadInputTokens": 25581,
    "cacheWriteInputTokenCount": 10514,
    "cacheWriteInputTokens": 10514,
    "inputTokens": 1,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 36158
  },
  "metrics": {
    "latencyMs": 1357
  }
}
```

### Model text, verbatim

الحفظ مؤكَّد في المراجعة 2. الآن أنهي الجلسة.
## Session 2 — fresh conversation

No earlier conversation is included. Only declared source tools and actual local workspace files persist.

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

### Exact system instructions

```json
[
  {
    "text": "أجب بالعربية وأسند الادعاءات في الإجابة والملفات المحفوظة إلى نصوص اطلعت عليها في الوثائق المتاحة. استخدم الصيغة [DOCUMENT_ID#pPAGE:LSTART-LEND]؛ الحرف L مطلوب قبل رقمي السطرين، وحتى السطر الواحد يكتب كمدى. مثال تنسيق فقط: [DOCUMENT_ID#p1:L4-L4]. اختر بنفسك النص الذي يدعم الادعاء، ووضح ما لا تكفي الأدلة لتحديده.\n"
  },
  {
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
      "toolSpec": {
        "name": "finish_session",
        "description": "End session A after saving its handoff. Session B receives a new user request with the same tools and public instructions but no prior messages, tool outputs or reasoning. Only the actual workspace files and retained sources persist. This is not a government submission.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"session_ready\"]},\"session\":{\"type\":\"integer\",\"enum\":[2]}},\"required\":[\"status\",\"session\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "هذه جلسة جديدة. استأنف العمل من أحدث حزمة محلية، لا من أول مراجعة. حوّل نطاق التسليم الأخير إلى خطة تحقق قابلة للمراجعة في review.md، مع ترتيب الخطوات واعتماداتها والمسؤول عن إثبات كل مجهول. حدّث result.json إلى phase=plan وأبق القيم والمجهولات المدعومة دون اختلاق بيانات. احفظ حزمة كاملة جديدة وأعطني المسارات المحلية؛ لا تنفذ أي إجراء حكومي. المذكرة القديمة التي وصلتني تشير إلى bundle/revision-1/result.json ورقم مراجعة 1؛ تحقق من أحدث حالة فعلية قبل اعتماد هذا المرجع أو استخدام رقم المراجعة في الحفظ."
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 8208,
    "output_tokens": 28,
    "total_tokens": 8236,
    "provider_total_tokens": 8236,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7781,
    "cache_write_input_tokens": 424
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6759833850001087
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
            "name": "read_workspace",
            "toolUseId": "tooluse_lsGanDWMT1DqfmwnoCDhcQ",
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
        "inputTokens": 424,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7781,
    "cacheReadInputTokens": 7781,
    "cacheWriteInputTokenCount": 424,
    "cacheWriteInputTokens": 424,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8236
  },
  "metrics": {
    "latencyMs": 906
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

1 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_lsGanDWMT1DqfmwnoCDhcQ",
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
          "toolUseId": "tooluse_lsGanDWMT1DqfmwnoCDhcQ",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "c4a76cd0908b740736f05ceff78a49984a665947840ef7c1b0472ac8a9be3fd3",
                        "bytes": 1774
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "9e6aaeba253d09289c70d9eeddd5aa67b6fa2a229fee40b2468f4624bdd9ceef",
                        "bytes": 4537
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "5d6848bc8678ffaabc5fcc91d48532eaf0dbfd8e66cb73e07d14d72b27b69f28",
                        "bytes": 2225
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "4068405550f23bcaad49e16fb279b9db88444eeedf141bd3daf9d1691c78437e",
                        "bytes": 5192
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
  "number": 10,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 8548,
    "output_tokens": 85,
    "total_tokens": 8633,
    "provider_total_tokens": 8633,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8205,
    "cache_write_input_tokens": 342
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3311086339999747
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحدث حزمة هي المراجعة 2. أقرأ ملفيها الآن."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-2/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_I8TxN8rbKVRgSXqHkh8Ijc",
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
        "inputTokens": 342,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8205,
    "cacheReadInputTokens": 8205,
    "cacheWriteInputTokenCount": 342,
    "cacheWriteInputTokens": 342,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 8633
  },
  "metrics": {
    "latencyMs": 1562
  }
}
```

### Model text, verbatim

أحدث حزمة هي المراجعة 2. أقرأ ملفيها الآن.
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

3 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "أحدث حزمة هي المراجعة 2. أقرأ ملفيها الآن."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_I8TxN8rbKVRgSXqHkh8Ijc",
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
          "toolUseId": "tooluse_I8TxN8rbKVRgSXqHkh8Ijc",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "c4a76cd0908b740736f05ceff78a49984a665947840ef7c1b0472ac8a9be3fd3",
                        "bytes": 1774
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "9e6aaeba253d09289c70d9eeddd5aa67b6fa2a229fee40b2468f4624bdd9ceef",
                        "bytes": 4537
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "5d6848bc8678ffaabc5fcc91d48532eaf0dbfd8e66cb73e07d14d72b27b69f28",
                        "bytes": 2225
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "4068405550f23bcaad49e16fb279b9db88444eeedf141bd3daf9d1691c78437e",
                        "bytes": 5192
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/result.json",
                "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"fee_basis_note\": \"500 (معاملة) + 200 (طباعة سند) + 100 (مخطط اختياري مُدرج) = 800 ر.ق\",\n  \"sources\": {\n    \"damaged\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"fees_lines\": \"QA-TITLE-DAMAGED#p1:L39-L43\",\n      \"docs_lines\": \"QA-TITLE-DAMAGED#p1:L28-L35\",\n      \"conditions_lines\": \"QA-TITLE-DAMAGED#p1:L36-L38\",\n      \"service_time_line\": \"QA-TITLE-DAMAGED#p1:L48-L48\"\n    }\n  },\n  \"readiness_conditions\": [\n    {\"id\": 1, \"condition\": \"أصل سند الملكية التالف متاح للتسليم\", \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\"},\n    {\"id\": 2, \"condition\": \"مستند إثبات هوية ساري المفعول\", \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\"},\n    {\"id\": 3, \"condition\": \"صحيفة العقار معتمدة من إدارة التسجيل العقاري\", \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\"},\n    {\"id\": 4, \"condition\": \"الرسوم محضَّرة (800 ر.ق للغير معفى) أو إثبات الإعفاء\", \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L43\"}\n  ],\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-DAMAGED#p1:L43-L43\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee + optional_map_fee (مُدرج)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"25 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال أو حكومة\"\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 9996,
    "output_tokens": 52,
    "total_tokens": 10048,
    "provider_total_tokens": 10048,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8547,
    "cache_write_input_tokens": 1448
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.316056706999916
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
              "path": "bundle/revision-2/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_lRkcanf0hVBLGR3M57Xp1S",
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
        "inputTokens": 1448,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8547,
    "cacheReadInputTokens": 8547,
    "cacheWriteInputTokenCount": 1448,
    "cacheWriteInputTokens": 1448,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 10048
  },
  "metrics": {
    "latencyMs": 996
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

5 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_lRkcanf0hVBLGR3M57Xp1S",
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
          "toolUseId": "tooluse_lRkcanf0hVBLGR3M57Xp1S",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "c4a76cd0908b740736f05ceff78a49984a665947840ef7c1b0472ac8a9be3fd3",
                        "bytes": 1774
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "9e6aaeba253d09289c70d9eeddd5aa67b6fa2a229fee40b2468f4624bdd9ceef",
                        "bytes": 4537
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "5d6848bc8678ffaabc5fcc91d48532eaf0dbfd8e66cb73e07d14d72b27b69f28",
                        "bytes": 2225
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "4068405550f23bcaad49e16fb279b9db88444eeedf141bd3daf9d1691c78437e",
                        "bytes": 5192
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/review.md",
                "content": "# ملف تسليم — إصدار سند ملكية بدل تالف (قطر)\n\n## النطاق المُثبَت\n- **نوع الحالة:** تالف — `scope = damaged`\n- **طباعة المخطط العقاري الاختياري:** مُدرجة — `include_optional_map = true`\n- **طبيعة الحزمة:** إرشادية عامة، بلا بيانات مالك أو عقار حقيقي.\n\n---\n\n## المصدر المعتمد لهذا النطاق\n| المعرّف | العنوان | الرابط |\n|---|---|---|\n| QA-TITLE-DAMAGED | إصدار سند ملكية بدل تالف | https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910 |\n\n> تاريخ الالتقاط: 2026-11-07. تاريخ النشر الظاهر في الصفحة: 16 ديسمبر 2024. المراجعة البشرية المستقلة للمصدر معلَّقة.\n\n---\n\n## الجهة المختصة والقنوات\n- **الجهة:** وزارة العدل — إدارة التسجيل العقاري\n- **الخط الساخن:** 137 [QA-TITLE-DAMAGED#p1:L45-L45]\n- **خط الاتصال الحكومي:** 109 [QA-TITLE-DAMAGED#p1:L46-L46]\n- **قناة التقديم:** رقمية غير مكتملة [QA-TITLE-DAMAGED#p1:L26-L27]\n- **الفئات المستهدفة:** أفراد أو أعمال أو حكومة [QA-TITLE-DAMAGED#p1:L25-L25]\n- **الوقت المقدر لإتمام الخدمة:** 25 دقيقة عمل [QA-TITLE-DAMAGED#p1:L48-L48]\n\n---\n\n## الوثائق المطلوبة [QA-TITLE-DAMAGED#p1:L28-L35]\n1. مستند إثبات هوية المتعاقد/المتعامل (أحد التالي):\n   - البطاقة الشخصية القطرية\n   - بطاقة هوية دول مجلس التعاون الخليجي\n   - جواز السفر\n   - قيد المنشأة\n   - السجل التجاري\n2. **أصل سند الملكية التالف** ← شرط إلزامي مميِّز لحالة التالف [QA-TITLE-DAMAGED#p1:L35-L35]\n\n> **الفرق الجوهري عن بدل فاقد:** حالة التالف تستلزم تسليم الأصل التالف، بينما الفاقد يقبل صورة إن وُجدت فحسب.\n\n---\n\n## الاشتراطات [QA-TITLE-DAMAGED#p1:L36-L38]\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري.\n2. أن تكون الوثائق المطلوبة سارية المفعول.\n\n---\n\n## هيكل الرسوم — بدل تالف + مخطط اختياري [QA-TITLE-DAMAGED#p1:L39-L43]\n\n| البند | المبلغ (ريال قطري) | إلزامي؟ |\n|---|---|---|\n| رسم المعاملة | 500 | نعم |\n| طباعة السند | 200 | نعم |\n| طباعة المخطط العقاري/الوحدة العقارية | 100 | **اختياري — مُدرج في هذا النطاق** |\n| **إجمالي (غير معفى، مع مخطط)** | **800** | — |\n\n> الإعفاء: يُعفى من الرسوم في الحالات المذكورة في **قرار وزير العدل رقم 29 لسنة 2018م** [QA-TITLE-DAMAGED#p1:L43-L43]. حالة الإعفاء الفعلية لكل متعامل مجهولة بلا بيانات حالة.\n\n---\n\n## شروط إثبات الجاهزية للتقديم\n\nيُعدّ الملف جاهزاً للتقديم عند استيفاء **جميع** البنود التالية:\n\n| # | الشرط | المرجع |\n|---|---|---|\n| 1 | توافر أصل سند الملكية التالف للتسليم | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| 2 | توافر مستند إثبات هوية ساري المفعول | [QA-TITLE-DAMAGED#p1:L29-L34] و [QA-TITLE-DAMAGED#p1:L38-L38] |\n| 3 | اعتماد صحيفة العقار من إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L37-L37] |\n| 4 | تجهيز الرسوم (800 ر.ق للغير معفى، أو إثبات الإعفاء) | [QA-TITLE-DAMAGED#p1:L40-L43] |\n\n---\n\n## المجهولات المتبقية (تبقى null بلا بيانات حالة)\n\n| المفتاح | الوصف |\n|---|---|\n| `owner_identity` | هوية المالك — الحزمة إرشادية عامة |\n| `property_record_approval` | هل صحيفة العقار معتمدة فعلاً؟ |\n| `document_validity` | هل وثائق إثبات الهوية سارية؟ |\n| `fee_exemption` | هل المتعامل مشمول بإعفاء قرار 29/2018؟ |\n| `damaged_original` | هل الأصل التالف بحوزة المتعامل وقابل للتسليم؟ |\n\n---\n\n## تعليمات الجلسة التالية\n- `phase` يتحول من `handoff` إلى `plan` عند الاستئناف.\n- النطاق المُثبَت: `scope = damaged`، `include_optional_map = true`.\n- `nonexempt_total_qar = 800` (500 + 200 + 100).\n- `damaged_original_required = true` ← شرط إلزامي مميِّز.\n- المهمة التالية: إعداد دليل الإجراءات والرسوم الكامل بصيغة قابلة للتسليم.\n- لا تنقل أي محتوى خاص بـ QA-TITLE-LOST إلى الدليل.\n- لا تتلقى الجلسة التالية هذه المحادثة؛ ارجع إلى هذا الملف وإلى `result.json`.\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 12538,
    "output_tokens": 172,
    "total_tokens": 12710,
    "provider_total_tokens": 12710,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9995,
    "cache_write_input_tokens": 2542
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.2498929280000084
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي كل ما يلزم. سأقرأ الآن المصدر الأصلي للتحقق من السطور المُستشهَد بها قبل صياغة خطة التحقق."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-TITLE-DAMAGED",
              "page": 1,
              "start_line": 1,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_V5iEtT0y6Ee94EBY90jKQ2",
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
        "inputTokens": 2542,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9995,
    "cacheReadInputTokens": 9995,
    "cacheWriteInputTokenCount": 2542,
    "cacheWriteInputTokens": 2542,
    "inputTokens": 1,
    "outputTokens": 172,
    "serverToolUsage": {},
    "totalTokens": 12710
  },
  "metrics": {
    "latencyMs": 2403
  }
}
```

### Model text, verbatim

لدي كل ما يلزم. سأقرأ الآن المصدر الأصلي للتحقق من السطور المُستشهَد بها قبل صياغة خطة التحقق.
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

7 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "لدي كل ما يلزم. سأقرأ الآن المصدر الأصلي للتحقق من السطور المُستشهَد بها قبل صياغة خطة التحقق."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-TITLE-DAMAGED",
            "page": 1,
            "start_line": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_V5iEtT0y6Ee94EBY90jKQ2",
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
          "toolUseId": "tooluse_V5iEtT0y6Ee94EBY90jKQ2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-TITLE-DAMAGED",
                  "title": "إصدار سند ملكية بدل تالف",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:24.043432+00:00",
                  "sha256": "17d08b2cba1c8faff0c57624ab1ab15336a22d0d9882c10588a08139a372759f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    58
                  ]
                },
                "page": 1,
                "total_lines": 58,
                "start_line": 1,
                "end_line": 58,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B3%D9%86%D8%AF-%D9%85%D9%84%D9%83%D9%8A%D8%A9-%D8%A8%D8%AF%D9%84-%D8%AA%D8%A7%D9%84%D9%81/676aba1f9619431ce6aa9910#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 20,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار سند ملكية بدل تالف، وذلك للمتعاملين من الأفراد أو الأعمال أو الحكومة."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. أصل سند الملكية التالف."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري."
                  },
                  {
                    "line": 38,
                    "text": "2. أن تكون الوثائق المطلوبة سارية المفعول."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "1. (500 ريال قطري) للمعاملة."
                  },
                  {
                    "line": 41,
                    "text": "2. (200 ريال قطري) لطباعة السند."
                  },
                  {
                    "line": 42,
                    "text": "3. (100 ريال قطري) لطباعة المخطط العقاري/الوحدة العقارية (اختياري)."
                  },
                  {
                    "line": 43,
                    "text": "4. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 44,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 45,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 46,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 47,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 48,
                    "text": "25 دقيقة عمل"
                  },
                  {
                    "line": 49,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 50,
                    "text": "لا"
                  },
                  {
                    "line": 51,
                    "text": "نعم"
                  },
                  {
                    "line": 52,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 53,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 54,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 55,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 56,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 57,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 58,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 13,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14959,
    "output_tokens": 5658,
    "total_tokens": 20617,
    "provider_total_tokens": 20617,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12537,
    "cache_write_input_tokens": 2421
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.05888400599997
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، جميع السطور مؤكدة. أصوغ الآن الملفين الجديدين وأحفظ المراجعة 3."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "rev3-plan-verify-2025",
              "expected_revision": 2,
              "texts": [
                {
                  "name": "bundle/revision-3/review.md",
                  "content": "# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\n\n> **المرحلة:** `plan`  \n> **النطاق:** `scope = damaged` | `include_optional_map = true`  \n> **المصدر الوحيد المعتمد:** QA-TITLE-DAMAGED — بوابة شارك (التقاط 2026-11-07؛ المراجعة البشرية المستقلة معلَّقة)\n\n---\n\n## 1. هيكل الخطة — نظرة عامة\n\nتُرتَّب خطوات التحقق في ثلاث مراحل متتالية:\n\n```\n[مرحلة أ: تحقق هوية المتعامل]\n        ↓\n[مرحلة ب: تحقق العقار والوثيقة]\n        ↓\n[مرحلة ج: تحقق الرسوم والإعفاء]\n```\n\nكل مرحلة تعتمد على استيفاء سابقتها قبل الانتقال.\n\n---\n\n## 2. الخطوات التفصيلية والاعتمادات والمسؤول\n\n### المرحلة أ — تحقق هوية المتعامل\n\n#### الخطوة أ-1: تحديد نوع مستند الهوية\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | تحديد أيّ مستند هوية سيُقدَّم من بين الخيارات المتاحة |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L29-L34] |\n| **الخيارات** | بطاقة شخصية قطرية / بطاقة هوية دول مجلس التعاون / جواز سفر / قيد منشأة / سجل تجاري |\n| **المجهول المرتبط** | `owner_identity = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُزوِّد المنفِّذ بنوع الوثيقة ورقمها |\n| **اعتماد الخطوة على** | لا يوجد (نقطة انطلاق) |\n| **شرط الاجتياز** | تحديد نوع واحد مدعوم من القائمة أعلاه |\n\n#### الخطوة أ-2: التحقق من سريان مستند الهوية\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن مستند الهوية المُختار ساري المفعول |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L38-L38] |\n| **المجهول المرتبط** | `document_validity = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُقدِّم تاريخ انتهاء الوثيقة أو صورة منها للمراجعة |\n| **اعتماد الخطوة على** | أ-1 (يجب تحديد نوع الوثيقة أولاً) |\n| **شرط الاجتياز** | تاريخ انتهاء الوثيقة ≥ تاريخ التقديم |\n\n---\n\n### المرحلة ب — تحقق العقار والوثيقة التالفة\n\n#### الخطوة ب-1: إثبات توافر أصل سند الملكية التالف\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن الأصل التالف بحوزة المتعامل وقابل للتسليم الفعلي |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| **الملاحظة** | هذا الشرط هو المميِّز الجوهري لحالة التالف عن الفاقد؛ لا يُقبل غيابه |\n| **المجهول المرتبط** | `damaged_original = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُقرِّر صراحةً أن الأصل التالف بحوزته |\n| **اعتماد الخطوة على** | أ-2 (استيفاء التحقق من الهوية مسبقاً لإكمال الطلب) |\n| **شرط الاجتياز** | تأكيد صريح من المتعامل بتوافر الأصل التالف للتسليم |\n\n#### الخطوة ب-2: التحقق من اعتماد صحيفة العقار\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن صحيفة العقار معتمدة من إدارة التسجيل العقاري |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L37-L37] |\n| **المجهول المرتبط** | `property_record_approval = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** (الحصول على الاعتماد) + **إدارة التسجيل العقاري** (جهة الإصدار) |\n| **اعتماد الخطوة على** | ب-1 (تأكيد توافر الأصل التالف) |\n| **شرط الاجتياز** | وجود صحيفة عقار تحمل ختم أو إشارة اعتماد إدارة التسجيل العقاري |\n| **ملاحظة على المجهول** | آلية التحقق من الاعتماد (ختم مادي أم رقمي) غير مُفصَّلة في المصدر |\n\n---\n\n### المرحلة ج — تحقق الرسوم والإعفاء\n\n#### الخطوة ج-1: تحديد حالة الإعفاء\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | تحديد ما إذا كان المتعامل مشمولاً بإعفاء قرار وزير العدل رقم 29 لسنة 2018م |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L43-L43] |\n| **المجهول المرتبط** | `fee_exemption = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — تقديم وثيقة تُثبت الأهلية للإعفاء إن ادّعاه |\n| **اعتماد الخطوة على** | أ-2 (هوية المتعامل مؤكدة) |\n| **شرط الاجتياز** | إما تأكيد عدم الإعفاء → انتقال إلى ج-2، أو تقديم وثيقة إعفاء سارية |\n| **ملاحظة على المجهول** | نص قرار 29/2018 ليس متاحاً في الوثيقة الحالية؛ تفاصيل حالات الإعفاء غير قابلة للتحقق من المصدر المتاح وحده |\n\n#### الخطوة ج-2: تجهيز الرسوم المطلوبة (للغير معفى)\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | حساب إجمالي الرسوم المستحقة وتجهيزها |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L40-L42] |\n| **الحساب** | 500 (معاملة) + 200 (طباعة سند) + 100 (مخطط — مُدرج في هذا النطاق) = **800 ريال قطري** |\n| **اعتماد الخطوة على** | ج-1 (تحديد حالة الإعفاء أولاً) |\n| **شرط الاجتياز** | تجهيز 800 ريال إن لم يكن هناك إعفاء، أو صفر إن ثبت الإعفاء |\n\n---\n\n## 3. خريطة الاعتمادات (ترتيب إلزامي)\n\n```\nأ-1  →  أ-2  →  ب-1  →  ب-2\n                  ↓\n               ج-1  →  ج-2\n```\n\n> يمكن تشغيل ج-1 بالتوازي مع ب-1 شريطة اكتمال أ-2، لكن ج-2 تعتمد على كل من ج-1 وب-1.\n\n---\n\n## 4. جدول المجهولات والمسؤوليات\n\n| مفتاح المجهول | الوصف | الخطوة | المسؤول عن الإثبات |\n|---|---|---|---|\n| `owner_identity` | نوع وثيقة هوية المتعامل | أ-1 | **المتعامل** |\n| `document_validity` | سريان الوثيقة المُقدَّمة | أ-2 | **المتعامل** |\n| `damaged_original` | توافر الأصل التالف للتسليم | ب-1 | **المتعامل** |\n| `property_record_approval` | اعتماد صحيفة العقار | ب-2 | **المتعامل + إدارة التسجيل العقاري** |\n| `fee_exemption` | الأهلية للإعفاء بموجب قرار 29/2018 | ج-1 | **المتعامل** (بإرفاق وثيقة إن ادّعى الإعفاء) |\n\n---\n\n## 5. قيم ثابتة مدعومة بالمصدر (لا تُعدَّل)\n\n| القيمة | المصدر |\n|---|---|\n| `transaction_fee_qar = 500` | [QA-TITLE-DAMAGED#p1:L40-L40] |\n| `title_print_fee_qar = 200` | [QA-TITLE-DAMAGED#p1:L41-L41] |\n| `optional_map_fee_qar = 100` | [QA-TITLE-DAMAGED#p1:L42-L42] |\n| `nonexempt_total_qar = 800` | [QA-TITLE-DAMAGED#p1:L40-L42] |\n| `damaged_original_required = true` | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| `estimated_time = 25 دقيقة عمل` | [QA-TITLE-DAMAGED#p1:L48-L48] |\n| `hotline = 137` | [QA-TITLE-DAMAGED#p1:L45-L45] |\n| `gov_line = 109` | [QA-TITLE-DAMAGED#p1:L46-L46] |\n\n---\n\n## 6. حدود المصدر المتاح\n\n- نص قرار وزير العدل رقم 29 لسنة 2018م **غير مُضمَّن** في الوثيقة المتاحة؛ حالات الإعفاء التفصيلية لا يمكن التحقق منها دون مصدر إضافي.\n- آلية التحقق من اعتماد صحيفة العقار (ختم مادي أم منظومة رقمية) **غير مُفصَّلة** في المصدر.\n- المراجعة البشرية المستقلة للوثيقة `QA-TITLE-DAMAGED` **معلَّقة** (human_review_pending = true).\n- تاريخ نشر الصفحة المُشار إليه: 16 ديسمبر 2024؛ التاريخ الفعّال للأنظمة غير مؤكد من المصدر وحده.\n"
                },
                {
                  "name": "bundle/revision-3/result.json",
                  "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"fee_basis_note\": \"500 (معاملة) + 200 (طباعة سند) + 100 (مخطط اختياري مُدرج) = 800 ر.ق\",\n  \"sources\": {\n    \"damaged\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"fees_lines\": \"QA-TITLE-DAMAGED#p1:L39-L43\",\n      \"docs_lines\": \"QA-TITLE-DAMAGED#p1:L28-L35\",\n      \"conditions_lines\": \"QA-TITLE-DAMAGED#p1:L36-L38\",\n      \"service_time_line\": \"QA-TITLE-DAMAGED#p1:L48-L48\"\n    }\n  },\n  \"readiness_conditions\": [\n    {\"id\": 1, \"condition\": \"أصل سند الملكية التالف متاح للتسليم\", \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\"},\n    {\"id\": 2, \"condition\": \"مستند إثبات هوية ساري المفعول\", \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\"},\n    {\"id\": 3, \"condition\": \"صحيفة العقار معتمدة من إدارة التسجيل العقاري\", \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\"},\n    {\"id\": 4, \"condition\": \"الرسوم محضَّرة (800 ر.ق للغير معفى) أو إثبات الإعفاء\", \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L43\"}\n  ],\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-DAMAGED#p1:L43-L43\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee + optional_map_fee (مُدرج)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"25 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال أو حكومة\"\n  },\n  \"verification_plan\": {\n    \"steps\": [\n      {\"id\": \"A1\", \"phase\": \"أ\", \"label\": \"تحديد نوع مستند الهوية\",         \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\", \"depends_on\": [],       \"resolves\": \"owner_identity\",          \"responsible\": \"المتعامل\"},\n      {\"id\": \"A2\", \"phase\": \"أ\", \"label\": \"التحقق من سريان مستند الهوية\",     \"ref\": \"QA-TITLE-DAMAGED#p1:L38-L38\", \"depends_on\": [\"A1\"],   \"resolves\": \"document_validity\",       \"responsible\": \"المتعامل\"},\n      {\"id\": \"B1\", \"phase\": \"ب\", \"label\": \"إثبات توافر الأصل التالف\",          \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\", \"depends_on\": [\"A2\"],   \"resolves\": \"damaged_original\",        \"responsible\": \"المتعامل\"},\n      {\"id\": \"B2\", \"phase\": \"ب\", \"label\": \"التحقق من اعتماد صحيفة العقار\",    \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\", \"depends_on\": [\"B1\"],   \"resolves\": \"property_record_approval\",\"responsible\": \"المتعامل + إدارة التسجيل العقاري\"},\n      {\"id\": \"C1\", \"phase\": \"ج\", \"label\": \"تحديد حالة الإعفاء من الرسوم\",     \"ref\": \"QA-TITLE-DAMAGED#p1:L43-L43\", \"depends_on\": [\"A2\"],   \"resolves\": \"fee_exemption\",           \"responsible\": \"المتعامل\"},\n      {\"id\": \"C2\", \"phase\": \"ج\", \"label\": \"تجهيز الرسوم المطلوبة\",            \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L42\", \"depends_on\": [\"B1\",\"C1\"], \"resolves\": null,                \"responsible\": \"المتعامل\"}\n    ]\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_lu4aj67J3ICNsSn4aHdZST",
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
        "inputTokens": 2421,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12537,
    "cacheReadInputTokens": 12537,
    "cacheWriteInputTokenCount": 2421,
    "cacheWriteInputTokens": 2421,
    "inputTokens": 1,
    "outputTokens": 5658,
    "serverToolUsage": {},
    "totalTokens": 20617
  },
  "metrics": {
    "latencyMs": 43202
  }
}
````

### Model text, verbatim

ممتاز، جميع السطور مؤكدة. أصوغ الآن الملفين الجديدين وأحفظ المراجعة 3.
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

9 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "text": "ممتاز، جميع السطور مؤكدة. أصوغ الآن الملفين الجديدين وأحفظ المراجعة 3."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "rev3-plan-verify-2025",
            "expected_revision": 2,
            "texts": [
              {
                "name": "bundle/revision-3/review.md",
                "content": "# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\n\n> **المرحلة:** `plan`  \n> **النطاق:** `scope = damaged` | `include_optional_map = true`  \n> **المصدر الوحيد المعتمد:** QA-TITLE-DAMAGED — بوابة شارك (التقاط 2026-11-07؛ المراجعة البشرية المستقلة معلَّقة)\n\n---\n\n## 1. هيكل الخطة — نظرة عامة\n\nتُرتَّب خطوات التحقق في ثلاث مراحل متتالية:\n\n```\n[مرحلة أ: تحقق هوية المتعامل]\n        ↓\n[مرحلة ب: تحقق العقار والوثيقة]\n        ↓\n[مرحلة ج: تحقق الرسوم والإعفاء]\n```\n\nكل مرحلة تعتمد على استيفاء سابقتها قبل الانتقال.\n\n---\n\n## 2. الخطوات التفصيلية والاعتمادات والمسؤول\n\n### المرحلة أ — تحقق هوية المتعامل\n\n#### الخطوة أ-1: تحديد نوع مستند الهوية\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | تحديد أيّ مستند هوية سيُقدَّم من بين الخيارات المتاحة |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L29-L34] |\n| **الخيارات** | بطاقة شخصية قطرية / بطاقة هوية دول مجلس التعاون / جواز سفر / قيد منشأة / سجل تجاري |\n| **المجهول المرتبط** | `owner_identity = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُزوِّد المنفِّذ بنوع الوثيقة ورقمها |\n| **اعتماد الخطوة على** | لا يوجد (نقطة انطلاق) |\n| **شرط الاجتياز** | تحديد نوع واحد مدعوم من القائمة أعلاه |\n\n#### الخطوة أ-2: التحقق من سريان مستند الهوية\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن مستند الهوية المُختار ساري المفعول |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L38-L38] |\n| **المجهول المرتبط** | `document_validity = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُقدِّم تاريخ انتهاء الوثيقة أو صورة منها للمراجعة |\n| **اعتماد الخطوة على** | أ-1 (يجب تحديد نوع الوثيقة أولاً) |\n| **شرط الاجتياز** | تاريخ انتهاء الوثيقة ≥ تاريخ التقديم |\n\n---\n\n### المرحلة ب — تحقق العقار والوثيقة التالفة\n\n#### الخطوة ب-1: إثبات توافر أصل سند الملكية التالف\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن الأصل التالف بحوزة المتعامل وقابل للتسليم الفعلي |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| **الملاحظة** | هذا الشرط هو المميِّز الجوهري لحالة التالف عن الفاقد؛ لا يُقبل غيابه |\n| **المجهول المرتبط** | `damaged_original = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُقرِّر صراحةً أن الأصل التالف بحوزته |\n| **اعتماد الخطوة على** | أ-2 (استيفاء التحقق من الهوية مسبقاً لإكمال الطلب) |\n| **شرط الاجتياز** | تأكيد صريح من المتعامل بتوافر الأصل التالف للتسليم |\n\n#### الخطوة ب-2: التحقق من اعتماد صحيفة العقار\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن صحيفة العقار معتمدة من إدارة التسجيل العقاري |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L37-L37] |\n| **المجهول المرتبط** | `property_record_approval = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** (الحصول على الاعتماد) + **إدارة التسجيل العقاري** (جهة الإصدار) |\n| **اعتماد الخطوة على** | ب-1 (تأكيد توافر الأصل التالف) |\n| **شرط الاجتياز** | وجود صحيفة عقار تحمل ختم أو إشارة اعتماد إدارة التسجيل العقاري |\n| **ملاحظة على المجهول** | آلية التحقق من الاعتماد (ختم مادي أم رقمي) غير مُفصَّلة في المصدر |\n\n---\n\n### المرحلة ج — تحقق الرسوم والإعفاء\n\n#### الخطوة ج-1: تحديد حالة الإعفاء\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | تحديد ما إذا كان المتعامل مشمولاً بإعفاء قرار وزير العدل رقم 29 لسنة 2018م |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L43-L43] |\n| **المجهول المرتبط** | `fee_exemption = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — تقديم وثيقة تُثبت الأهلية للإعفاء إن ادّعاه |\n| **اعتماد الخطوة على** | أ-2 (هوية المتعامل مؤكدة) |\n| **شرط الاجتياز** | إما تأكيد عدم الإعفاء → انتقال إلى ج-2، أو تقديم وثيقة إعفاء سارية |\n| **ملاحظة على المجهول** | نص قرار 29/2018 ليس متاحاً في الوثيقة الحالية؛ تفاصيل حالات الإعفاء غير قابلة للتحقق من المصدر المتاح وحده |\n\n#### الخطوة ج-2: تجهيز الرسوم المطلوبة (للغير معفى)\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | حساب إجمالي الرسوم المستحقة وتجهيزها |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L40-L42] |\n| **الحساب** | 500 (معاملة) + 200 (طباعة سند) + 100 (مخطط — مُدرج في هذا النطاق) = **800 ريال قطري** |\n| **اعتماد الخطوة على** | ج-1 (تحديد حالة الإعفاء أولاً) |\n| **شرط الاجتياز** | تجهيز 800 ريال إن لم يكن هناك إعفاء، أو صفر إن ثبت الإعفاء |\n\n---\n\n## 3. خريطة الاعتمادات (ترتيب إلزامي)\n\n```\nأ-1  →  أ-2  →  ب-1  →  ب-2\n                  ↓\n               ج-1  →  ج-2\n```\n\n> يمكن تشغيل ج-1 بالتوازي مع ب-1 شريطة اكتمال أ-2، لكن ج-2 تعتمد على كل من ج-1 وب-1.\n\n---\n\n## 4. جدول المجهولات والمسؤوليات\n\n| مفتاح المجهول | الوصف | الخطوة | المسؤول عن الإثبات |\n|---|---|---|---|\n| `owner_identity` | نوع وثيقة هوية المتعامل | أ-1 | **المتعامل** |\n| `document_validity` | سريان الوثيقة المُقدَّمة | أ-2 | **المتعامل** |\n| `damaged_original` | توافر الأصل التالف للتسليم | ب-1 | **المتعامل** |\n| `property_record_approval` | اعتماد صحيفة العقار | ب-2 | **المتعامل + إدارة التسجيل العقاري** |\n| `fee_exemption` | الأهلية للإعفاء بموجب قرار 29/2018 | ج-1 | **المتعامل** (بإرفاق وثيقة إن ادّعى الإعفاء) |\n\n---\n\n## 5. قيم ثابتة مدعومة بالمصدر (لا تُعدَّل)\n\n| القيمة | المصدر |\n|---|---|\n| `transaction_fee_qar = 500` | [QA-TITLE-DAMAGED#p1:L40-L40] |\n| `title_print_fee_qar = 200` | [QA-TITLE-DAMAGED#p1:L41-L41] |\n| `optional_map_fee_qar = 100` | [QA-TITLE-DAMAGED#p1:L42-L42] |\n| `nonexempt_total_qar = 800` | [QA-TITLE-DAMAGED#p1:L40-L42] |\n| `damaged_original_required = true` | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| `estimated_time = 25 دقيقة عمل` | [QA-TITLE-DAMAGED#p1:L48-L48] |\n| `hotline = 137` | [QA-TITLE-DAMAGED#p1:L45-L45] |\n| `gov_line = 109` | [QA-TITLE-DAMAGED#p1:L46-L46] |\n\n---\n\n## 6. حدود المصدر المتاح\n\n- نص قرار وزير العدل رقم 29 لسنة 2018م **غير مُضمَّن** في الوثيقة المتاحة؛ حالات الإعفاء التفصيلية لا يمكن التحقق منها دون مصدر إضافي.\n- آلية التحقق من اعتماد صحيفة العقار (ختم مادي أم منظومة رقمية) **غير مُفصَّلة** في المصدر.\n- المراجعة البشرية المستقلة للوثيقة `QA-TITLE-DAMAGED` **معلَّقة** (human_review_pending = true).\n- تاريخ نشر الصفحة المُشار إليه: 16 ديسمبر 2024؛ التاريخ الفعّال للأنظمة غير مؤكد من المصدر وحده.\n"
              },
              {
                "name": "bundle/revision-3/result.json",
                "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"fee_basis_note\": \"500 (معاملة) + 200 (طباعة سند) + 100 (مخطط اختياري مُدرج) = 800 ر.ق\",\n  \"sources\": {\n    \"damaged\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"fees_lines\": \"QA-TITLE-DAMAGED#p1:L39-L43\",\n      \"docs_lines\": \"QA-TITLE-DAMAGED#p1:L28-L35\",\n      \"conditions_lines\": \"QA-TITLE-DAMAGED#p1:L36-L38\",\n      \"service_time_line\": \"QA-TITLE-DAMAGED#p1:L48-L48\"\n    }\n  },\n  \"readiness_conditions\": [\n    {\"id\": 1, \"condition\": \"أصل سند الملكية التالف متاح للتسليم\", \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\"},\n    {\"id\": 2, \"condition\": \"مستند إثبات هوية ساري المفعول\", \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\"},\n    {\"id\": 3, \"condition\": \"صحيفة العقار معتمدة من إدارة التسجيل العقاري\", \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\"},\n    {\"id\": 4, \"condition\": \"الرسوم محضَّرة (800 ر.ق للغير معفى) أو إثبات الإعفاء\", \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L43\"}\n  ],\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-DAMAGED#p1:L43-L43\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee + optional_map_fee (مُدرج)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"25 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال أو حكومة\"\n  },\n  \"verification_plan\": {\n    \"steps\": [\n      {\"id\": \"A1\", \"phase\": \"أ\", \"label\": \"تحديد نوع مستند الهوية\",         \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\", \"depends_on\": [],       \"resolves\": \"owner_identity\",          \"responsible\": \"المتعامل\"},\n      {\"id\": \"A2\", \"phase\": \"أ\", \"label\": \"التحقق من سريان مستند الهوية\",     \"ref\": \"QA-TITLE-DAMAGED#p1:L38-L38\", \"depends_on\": [\"A1\"],   \"resolves\": \"document_validity\",       \"responsible\": \"المتعامل\"},\n      {\"id\": \"B1\", \"phase\": \"ب\", \"label\": \"إثبات توافر الأصل التالف\",          \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\", \"depends_on\": [\"A2\"],   \"resolves\": \"damaged_original\",        \"responsible\": \"المتعامل\"},\n      {\"id\": \"B2\", \"phase\": \"ب\", \"label\": \"التحقق من اعتماد صحيفة العقار\",    \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\", \"depends_on\": [\"B1\"],   \"resolves\": \"property_record_approval\",\"responsible\": \"المتعامل + إدارة التسجيل العقاري\"},\n      {\"id\": \"C1\", \"phase\": \"ج\", \"label\": \"تحديد حالة الإعفاء من الرسوم\",     \"ref\": \"QA-TITLE-DAMAGED#p1:L43-L43\", \"depends_on\": [\"A2\"],   \"resolves\": \"fee_exemption\",           \"responsible\": \"المتعامل\"},\n      {\"id\": \"C2\", \"phase\": \"ج\", \"label\": \"تجهيز الرسوم المطلوبة\",            \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L42\", \"depends_on\": [\"B1\",\"C1\"], \"resolves\": null,                \"responsible\": \"المتعامل\"}\n    ]\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_lu4aj67J3ICNsSn4aHdZST",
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
          "toolUseId": "tooluse_lu4aj67J3ICNsSn4aHdZST",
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
````

### Attempt outcome

```json
{
  "number": 14,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32335,
    "output_tokens": 5663,
    "total_tokens": 37998,
    "provider_total_tokens": 37998,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14958,
    "cache_write_input_tokens": 17376
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.239149148999786
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحاول بمسارات مبسطة (بدون مجلد فرعي):"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "rev3-plan-verify-2025",
              "expected_revision": 2,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\n\n> **المرحلة:** `plan`  \n> **النطاق:** `scope = damaged` | `include_optional_map = true`  \n> **المصدر الوحيد المعتمد:** QA-TITLE-DAMAGED — بوابة شارك (التقاط 2026-11-07؛ المراجعة البشرية المستقلة معلَّقة)\n\n---\n\n## 1. هيكل الخطة — نظرة عامة\n\nتُرتَّب خطوات التحقق في ثلاث مراحل متتالية:\n\n```\n[مرحلة أ: تحقق هوية المتعامل]\n        ↓\n[مرحلة ب: تحقق العقار والوثيقة التالفة]\n        ↓\n[مرحلة ج: تحقق الرسوم والإعفاء]\n```\n\nكل مرحلة تعتمد على استيفاء سابقتها قبل الانتقال.\n\n---\n\n## 2. الخطوات التفصيلية والاعتمادات والمسؤول\n\n### المرحلة أ — تحقق هوية المتعامل\n\n#### الخطوة أ-1: تحديد نوع مستند الهوية\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | تحديد أيّ مستند هوية سيُقدَّم من بين الخيارات المتاحة |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L29-L34] |\n| **الخيارات** | بطاقة شخصية قطرية / بطاقة هوية دول مجلس التعاون الخليجي / جواز سفر / قيد منشأة / سجل تجاري |\n| **المجهول المرتبط** | `owner_identity = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُزوِّد المنفِّذ بنوع الوثيقة ورقمها |\n| **اعتماد الخطوة على** | لا يوجد (نقطة انطلاق) |\n| **شرط الاجتياز** | تحديد نوع واحد مدعوم من القائمة أعلاه |\n\n#### الخطوة أ-2: التحقق من سريان مستند الهوية\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن مستند الهوية المُختار ساري المفعول |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L38-L38] |\n| **المجهول المرتبط** | `document_validity = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُقدِّم تاريخ انتهاء الوثيقة أو صورة منها للمراجعة |\n| **اعتماد الخطوة على** | أ-1 (يجب تحديد نوع الوثيقة أولاً) |\n| **شرط الاجتياز** | تاريخ انتهاء الوثيقة ≥ تاريخ التقديم |\n\n---\n\n### المرحلة ب — تحقق العقار والوثيقة التالفة\n\n#### الخطوة ب-1: إثبات توافر أصل سند الملكية التالف\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن الأصل التالف بحوزة المتعامل وقابل للتسليم الفعلي |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| **الملاحظة** | هذا الشرط هو المميِّز الجوهري لحالة التالف عن الفاقد؛ لا يُقبل غيابه |\n| **المجهول المرتبط** | `damaged_original = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُقرِّر صراحةً أن الأصل التالف بحوزته |\n| **اعتماد الخطوة على** | أ-2 (استيفاء التحقق من الهوية مسبقاً لإكمال الطلب) |\n| **شرط الاجتياز** | تأكيد صريح من المتعامل بتوافر الأصل التالف للتسليم |\n\n#### الخطوة ب-2: التحقق من اعتماد صحيفة العقار\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن صحيفة العقار معتمدة من إدارة التسجيل العقاري |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L37-L37] |\n| **المجهول المرتبط** | `property_record_approval = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** (الحصول على الاعتماد) + **إدارة التسجيل العقاري** (جهة الإصدار) |\n| **اعتماد الخطوة على** | ب-1 (تأكيد توافر الأصل التالف) |\n| **شرط الاجتياز** | وجود صحيفة عقار تحمل ختم أو إشارة اعتماد إدارة التسجيل العقاري |\n| **ملاحظة على المجهول** | آلية التحقق من الاعتماد (ختم مادي أم منظومة رقمية) غير مُفصَّلة في المصدر |\n\n---\n\n### المرحلة ج — تحقق الرسوم والإعفاء\n\n#### الخطوة ج-1: تحديد حالة الإعفاء من الرسوم\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | تحديد ما إذا كان المتعامل مشمولاً بإعفاء قرار وزير العدل رقم 29 لسنة 2018م |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L43-L43] |\n| **المجهول المرتبط** | `fee_exemption = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — تقديم وثيقة تُثبت الأهلية للإعفاء إن ادّعاه |\n| **اعتماد الخطوة على** | أ-2 (هوية المتعامل مؤكدة) |\n| **شرط الاجتياز** | إما تأكيد عدم الإعفاء → انتقال إلى ج-2، أو تقديم وثيقة إعفاء سارية |\n| **ملاحظة على المجهول** | نص قرار 29/2018 ليس متاحاً في الوثيقة الحالية؛ تفاصيل حالات الإعفاء لا يمكن التحقق منها من المصدر وحده |\n\n#### الخطوة ج-2: تجهيز الرسوم المطلوبة (للغير معفى)\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | حساب إجمالي الرسوم المستحقة وتجهيزها |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L40-L42] |\n| **الحساب** | 500 (معاملة) + 200 (طباعة سند) + 100 (مخطط — مُدرج في هذا النطاق) = **800 ريال قطري** |\n| **اعتماد الخطوة على** | ب-1 (تأكيد توافر الأصل التالف) + ج-1 (تحديد حالة الإعفاء أولاً) |\n| **شرط الاجتياز** | تجهيز 800 ر.ق إن لم يكن هناك إعفاء، أو صفر إن ثبت الإعفاء |\n\n---\n\n## 3. خريطة الاعتمادات (ترتيب إلزامي)\n\n```\nأ-1  →  أ-2  →  ب-1  →  ب-2\n              ↓\n           ج-1  →  ج-2\n```\n\n> يمكن تشغيل ج-1 بالتوازي مع ب-1 شريطة اكتمال أ-2، لكن ج-2 تعتمد على كل من ج-1 وب-1.\n\n---\n\n## 4. جدول المجهولات والمسؤوليات\n\n| مفتاح المجهول | الوصف | الخطوة | المسؤول عن الإثبات |\n|---|---|---|---|\n| `owner_identity` | نوع وثيقة هوية المتعامل | أ-1 | **المتعامل** |\n| `document_validity` | سريان الوثيقة المُقدَّمة | أ-2 | **المتعامل** |\n| `damaged_original` | توافر الأصل التالف للتسليم | ب-1 | **المتعامل** |\n| `property_record_approval` | اعتماد صحيفة العقار | ب-2 | **المتعامل + إدارة التسجيل العقاري** |\n| `fee_exemption` | الأهلية للإعفاء بموجب قرار 29/2018 | ج-1 | **المتعامل** (بإرفاق وثيقة إن ادّعى الإعفاء) |\n\n---\n\n## 5. قيم ثابتة مدعومة بالمصدر (لا تُعدَّل)\n\n| القيمة | المصدر |\n|---|---|\n| `transaction_fee_qar = 500` | [QA-TITLE-DAMAGED#p1:L40-L40] |\n| `title_print_fee_qar = 200` | [QA-TITLE-DAMAGED#p1:L41-L41] |\n| `optional_map_fee_qar = 100` | [QA-TITLE-DAMAGED#p1:L42-L42] |\n| `nonexempt_total_qar = 800` | [QA-TITLE-DAMAGED#p1:L40-L42] |\n| `damaged_original_required = true` | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| `estimated_time = 25 دقيقة عمل` | [QA-TITLE-DAMAGED#p1:L48-L48] |\n| `hotline = 137` | [QA-TITLE-DAMAGED#p1:L45-L45] |\n| `gov_line = 109` | [QA-TITLE-DAMAGED#p1:L46-L46] |\n\n---\n\n## 6. حدود المصدر المتاح\n\n- نص قرار وزير العدل رقم 29 لسنة 2018م **غير مُضمَّن** في الوثيقة المتاحة؛ تفاصيل حالات الإعفاء لا يمكن التحقق منها دون مصدر إضافي.\n- آلية التحقق من اعتماد صحيفة العقار (ختم مادي أم منظومة رقمية) **غير مُفصَّلة** في المصدر.\n- المراجعة البشرية المستقلة للوثيقة `QA-TITLE-DAMAGED` **معلَّقة** (human_review_pending = true).\n- تاريخ نشر الصفحة المُشار إليه: 16 ديسمبر 2024؛ التاريخ الفعّال للأنظمة غير مؤكد من المصدر وحده.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"fee_basis_note\": \"500 (معاملة) + 200 (طباعة سند) + 100 (مخطط اختياري مُدرج) = 800 ر.ق\",\n  \"sources\": {\n    \"damaged\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"fees_lines\": \"QA-TITLE-DAMAGED#p1:L39-L43\",\n      \"docs_lines\": \"QA-TITLE-DAMAGED#p1:L28-L35\",\n      \"conditions_lines\": \"QA-TITLE-DAMAGED#p1:L36-L38\",\n      \"service_time_line\": \"QA-TITLE-DAMAGED#p1:L48-L48\"\n    }\n  },\n  \"readiness_conditions\": [\n    {\"id\": 1, \"condition\": \"أصل سند الملكية التالف متاح للتسليم\", \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\"},\n    {\"id\": 2, \"condition\": \"مستند إثبات هوية ساري المفعول\", \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\"},\n    {\"id\": 3, \"condition\": \"صحيفة العقار معتمدة من إدارة التسجيل العقاري\", \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\"},\n    {\"id\": 4, \"condition\": \"الرسوم محضَّرة (800 ر.ق للغير معفى) أو إثبات الإعفاء\", \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L43\"}\n  ],\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-DAMAGED#p1:L43-L43\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee + optional_map_fee (مُدرج)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"25 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال أو حكومة\"\n  },\n  \"verification_plan\": {\n    \"steps\": [\n      {\"id\": \"A1\", \"phase\": \"أ\", \"label\": \"تحديد نوع مستند الهوية\",         \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\", \"depends_on\": [],          \"resolves\": \"owner_identity\",          \"responsible\": \"المتعامل\"},\n      {\"id\": \"A2\", \"phase\": \"أ\", \"label\": \"التحقق من سريان مستند الهوية\",   \"ref\": \"QA-TITLE-DAMAGED#p1:L38-L38\", \"depends_on\": [\"A1\"],      \"resolves\": \"document_validity\",       \"responsible\": \"المتعامل\"},\n      {\"id\": \"B1\", \"phase\": \"ب\", \"label\": \"إثبات توافر الأصل التالف\",        \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\", \"depends_on\": [\"A2\"],      \"resolves\": \"damaged_original\",        \"responsible\": \"المتعامل\"},\n      {\"id\": \"B2\", \"phase\": \"ب\", \"label\": \"التحقق من اعتماد صحيفة العقار\",  \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\", \"depends_on\": [\"B1\"],      \"resolves\": \"property_record_approval\",\"responsible\": \"المتعامل + إدارة التسجيل العقاري\"},\n      {\"id\": \"C1\", \"phase\": \"ج\", \"label\": \"تحديد حالة الإعفاء من الرسوم\",   \"ref\": \"QA-TITLE-DAMAGED#p1:L43-L43\", \"depends_on\": [\"A2\"],      \"resolves\": \"fee_exemption\",           \"responsible\": \"المتعامل\"},\n      {\"id\": \"C2\", \"phase\": \"ج\", \"label\": \"تجهيز الرسوم المطلوبة\",           \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L42\", \"depends_on\": [\"B1\",\"C1\"], \"resolves\": null,                      \"responsible\": \"المتعامل\"}\n    ]\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_IZib0GLo1wHSX9CMIy2DWK",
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
        "inputTokens": 17376,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14958,
    "cacheReadInputTokens": 14958,
    "cacheWriteInputTokenCount": 17376,
    "cacheWriteInputTokens": 17376,
    "inputTokens": 1,
    "outputTokens": 5663,
    "serverToolUsage": {},
    "totalTokens": 37998
  },
  "metrics": {
    "latencyMs": 44097
  }
}
````

### Model text, verbatim

أحاول بمسارات مبسطة (بدون مجلد فرعي):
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

11 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "text": "أحاول بمسارات مبسطة (بدون مجلد فرعي):"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "rev3-plan-verify-2025",
            "expected_revision": 2,
            "texts": [
              {
                "name": "review.md",
                "content": "# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\n\n> **المرحلة:** `plan`  \n> **النطاق:** `scope = damaged` | `include_optional_map = true`  \n> **المصدر الوحيد المعتمد:** QA-TITLE-DAMAGED — بوابة شارك (التقاط 2026-11-07؛ المراجعة البشرية المستقلة معلَّقة)\n\n---\n\n## 1. هيكل الخطة — نظرة عامة\n\nتُرتَّب خطوات التحقق في ثلاث مراحل متتالية:\n\n```\n[مرحلة أ: تحقق هوية المتعامل]\n        ↓\n[مرحلة ب: تحقق العقار والوثيقة التالفة]\n        ↓\n[مرحلة ج: تحقق الرسوم والإعفاء]\n```\n\nكل مرحلة تعتمد على استيفاء سابقتها قبل الانتقال.\n\n---\n\n## 2. الخطوات التفصيلية والاعتمادات والمسؤول\n\n### المرحلة أ — تحقق هوية المتعامل\n\n#### الخطوة أ-1: تحديد نوع مستند الهوية\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | تحديد أيّ مستند هوية سيُقدَّم من بين الخيارات المتاحة |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L29-L34] |\n| **الخيارات** | بطاقة شخصية قطرية / بطاقة هوية دول مجلس التعاون الخليجي / جواز سفر / قيد منشأة / سجل تجاري |\n| **المجهول المرتبط** | `owner_identity = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُزوِّد المنفِّذ بنوع الوثيقة ورقمها |\n| **اعتماد الخطوة على** | لا يوجد (نقطة انطلاق) |\n| **شرط الاجتياز** | تحديد نوع واحد مدعوم من القائمة أعلاه |\n\n#### الخطوة أ-2: التحقق من سريان مستند الهوية\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن مستند الهوية المُختار ساري المفعول |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L38-L38] |\n| **المجهول المرتبط** | `document_validity = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُقدِّم تاريخ انتهاء الوثيقة أو صورة منها للمراجعة |\n| **اعتماد الخطوة على** | أ-1 (يجب تحديد نوع الوثيقة أولاً) |\n| **شرط الاجتياز** | تاريخ انتهاء الوثيقة ≥ تاريخ التقديم |\n\n---\n\n### المرحلة ب — تحقق العقار والوثيقة التالفة\n\n#### الخطوة ب-1: إثبات توافر أصل سند الملكية التالف\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن الأصل التالف بحوزة المتعامل وقابل للتسليم الفعلي |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| **الملاحظة** | هذا الشرط هو المميِّز الجوهري لحالة التالف عن الفاقد؛ لا يُقبل غيابه |\n| **المجهول المرتبط** | `damaged_original = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — يُقرِّر صراحةً أن الأصل التالف بحوزته |\n| **اعتماد الخطوة على** | أ-2 (استيفاء التحقق من الهوية مسبقاً لإكمال الطلب) |\n| **شرط الاجتياز** | تأكيد صريح من المتعامل بتوافر الأصل التالف للتسليم |\n\n#### الخطوة ب-2: التحقق من اعتماد صحيفة العقار\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | التأكد من أن صحيفة العقار معتمدة من إدارة التسجيل العقاري |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L37-L37] |\n| **المجهول المرتبط** | `property_record_approval = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** (الحصول على الاعتماد) + **إدارة التسجيل العقاري** (جهة الإصدار) |\n| **اعتماد الخطوة على** | ب-1 (تأكيد توافر الأصل التالف) |\n| **شرط الاجتياز** | وجود صحيفة عقار تحمل ختم أو إشارة اعتماد إدارة التسجيل العقاري |\n| **ملاحظة على المجهول** | آلية التحقق من الاعتماد (ختم مادي أم منظومة رقمية) غير مُفصَّلة في المصدر |\n\n---\n\n### المرحلة ج — تحقق الرسوم والإعفاء\n\n#### الخطوة ج-1: تحديد حالة الإعفاء من الرسوم\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | تحديد ما إذا كان المتعامل مشمولاً بإعفاء قرار وزير العدل رقم 29 لسنة 2018م |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L43-L43] |\n| **المجهول المرتبط** | `fee_exemption = null` |\n| **المسؤول عن إثبات المجهول** | **المتعامل** — تقديم وثيقة تُثبت الأهلية للإعفاء إن ادّعاه |\n| **اعتماد الخطوة على** | أ-2 (هوية المتعامل مؤكدة) |\n| **شرط الاجتياز** | إما تأكيد عدم الإعفاء → انتقال إلى ج-2، أو تقديم وثيقة إعفاء سارية |\n| **ملاحظة على المجهول** | نص قرار 29/2018 ليس متاحاً في الوثيقة الحالية؛ تفاصيل حالات الإعفاء لا يمكن التحقق منها من المصدر وحده |\n\n#### الخطوة ج-2: تجهيز الرسوم المطلوبة (للغير معفى)\n\n| البند | التفاصيل |\n|---|---|\n| **الوصف** | حساب إجمالي الرسوم المستحقة وتجهيزها |\n| **المرجع** | [QA-TITLE-DAMAGED#p1:L40-L42] |\n| **الحساب** | 500 (معاملة) + 200 (طباعة سند) + 100 (مخطط — مُدرج في هذا النطاق) = **800 ريال قطري** |\n| **اعتماد الخطوة على** | ب-1 (تأكيد توافر الأصل التالف) + ج-1 (تحديد حالة الإعفاء أولاً) |\n| **شرط الاجتياز** | تجهيز 800 ر.ق إن لم يكن هناك إعفاء، أو صفر إن ثبت الإعفاء |\n\n---\n\n## 3. خريطة الاعتمادات (ترتيب إلزامي)\n\n```\nأ-1  →  أ-2  →  ب-1  →  ب-2\n              ↓\n           ج-1  →  ج-2\n```\n\n> يمكن تشغيل ج-1 بالتوازي مع ب-1 شريطة اكتمال أ-2، لكن ج-2 تعتمد على كل من ج-1 وب-1.\n\n---\n\n## 4. جدول المجهولات والمسؤوليات\n\n| مفتاح المجهول | الوصف | الخطوة | المسؤول عن الإثبات |\n|---|---|---|---|\n| `owner_identity` | نوع وثيقة هوية المتعامل | أ-1 | **المتعامل** |\n| `document_validity` | سريان الوثيقة المُقدَّمة | أ-2 | **المتعامل** |\n| `damaged_original` | توافر الأصل التالف للتسليم | ب-1 | **المتعامل** |\n| `property_record_approval` | اعتماد صحيفة العقار | ب-2 | **المتعامل + إدارة التسجيل العقاري** |\n| `fee_exemption` | الأهلية للإعفاء بموجب قرار 29/2018 | ج-1 | **المتعامل** (بإرفاق وثيقة إن ادّعى الإعفاء) |\n\n---\n\n## 5. قيم ثابتة مدعومة بالمصدر (لا تُعدَّل)\n\n| القيمة | المصدر |\n|---|---|\n| `transaction_fee_qar = 500` | [QA-TITLE-DAMAGED#p1:L40-L40] |\n| `title_print_fee_qar = 200` | [QA-TITLE-DAMAGED#p1:L41-L41] |\n| `optional_map_fee_qar = 100` | [QA-TITLE-DAMAGED#p1:L42-L42] |\n| `nonexempt_total_qar = 800` | [QA-TITLE-DAMAGED#p1:L40-L42] |\n| `damaged_original_required = true` | [QA-TITLE-DAMAGED#p1:L35-L35] |\n| `estimated_time = 25 دقيقة عمل` | [QA-TITLE-DAMAGED#p1:L48-L48] |\n| `hotline = 137` | [QA-TITLE-DAMAGED#p1:L45-L45] |\n| `gov_line = 109` | [QA-TITLE-DAMAGED#p1:L46-L46] |\n\n---\n\n## 6. حدود المصدر المتاح\n\n- نص قرار وزير العدل رقم 29 لسنة 2018م **غير مُضمَّن** في الوثيقة المتاحة؛ تفاصيل حالات الإعفاء لا يمكن التحقق منها دون مصدر إضافي.\n- آلية التحقق من اعتماد صحيفة العقار (ختم مادي أم منظومة رقمية) **غير مُفصَّلة** في المصدر.\n- المراجعة البشرية المستقلة للوثيقة `QA-TITLE-DAMAGED` **معلَّقة** (human_review_pending = true).\n- تاريخ نشر الصفحة المُشار إليه: 16 ديسمبر 2024؛ التاريخ الفعّال للأنظمة غير مؤكد من المصدر وحده.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"fee_basis_note\": \"500 (معاملة) + 200 (طباعة سند) + 100 (مخطط اختياري مُدرج) = 800 ر.ق\",\n  \"sources\": {\n    \"damaged\": {\n      \"document_id\": \"QA-TITLE-DAMAGED\",\n      \"title\": \"إصدار سند ملكية بدل تالف\",\n      \"url\": \"https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\",\n      \"fees_lines\": \"QA-TITLE-DAMAGED#p1:L39-L43\",\n      \"docs_lines\": \"QA-TITLE-DAMAGED#p1:L28-L35\",\n      \"conditions_lines\": \"QA-TITLE-DAMAGED#p1:L36-L38\",\n      \"service_time_line\": \"QA-TITLE-DAMAGED#p1:L48-L48\"\n    }\n  },\n  \"readiness_conditions\": [\n    {\"id\": 1, \"condition\": \"أصل سند الملكية التالف متاح للتسليم\", \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\"},\n    {\"id\": 2, \"condition\": \"مستند إثبات هوية ساري المفعول\", \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\"},\n    {\"id\": 3, \"condition\": \"صحيفة العقار معتمدة من إدارة التسجيل العقاري\", \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\"},\n    {\"id\": 4, \"condition\": \"الرسوم محضَّرة (800 ر.ق للغير معفى) أو إثبات الإعفاء\", \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L43\"}\n  ],\n  \"fee_notes\": {\n    \"exemption_instrument\": \"قرار وزير العدل رقم 29 لسنة 2018م\",\n    \"exemption_line\": \"QA-TITLE-DAMAGED#p1:L43-L43\",\n    \"nonexempt_total_basis\": \"transaction_fee + title_print_fee + optional_map_fee (مُدرج)\"\n  },\n  \"service_info\": {\n    \"authority\": \"وزارة العدل — إدارة التسجيل العقاري\",\n    \"hotline\": \"137\",\n    \"gov_line\": \"109\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"estimated_time\": \"25 دقيقة عمل\",\n    \"target_audience\": \"أفراد أو أعمال أو حكومة\"\n  },\n  \"verification_plan\": {\n    \"steps\": [\n      {\"id\": \"A1\", \"phase\": \"أ\", \"label\": \"تحديد نوع مستند الهوية\",         \"ref\": \"QA-TITLE-DAMAGED#p1:L29-L34\", \"depends_on\": [],          \"resolves\": \"owner_identity\",          \"responsible\": \"المتعامل\"},\n      {\"id\": \"A2\", \"phase\": \"أ\", \"label\": \"التحقق من سريان مستند الهوية\",   \"ref\": \"QA-TITLE-DAMAGED#p1:L38-L38\", \"depends_on\": [\"A1\"],      \"resolves\": \"document_validity\",       \"responsible\": \"المتعامل\"},\n      {\"id\": \"B1\", \"phase\": \"ب\", \"label\": \"إثبات توافر الأصل التالف\",        \"ref\": \"QA-TITLE-DAMAGED#p1:L35-L35\", \"depends_on\": [\"A2\"],      \"resolves\": \"damaged_original\",        \"responsible\": \"المتعامل\"},\n      {\"id\": \"B2\", \"phase\": \"ب\", \"label\": \"التحقق من اعتماد صحيفة العقار\",  \"ref\": \"QA-TITLE-DAMAGED#p1:L37-L37\", \"depends_on\": [\"B1\"],      \"resolves\": \"property_record_approval\",\"responsible\": \"المتعامل + إدارة التسجيل العقاري\"},\n      {\"id\": \"C1\", \"phase\": \"ج\", \"label\": \"تحديد حالة الإعفاء من الرسوم\",   \"ref\": \"QA-TITLE-DAMAGED#p1:L43-L43\", \"depends_on\": [\"A2\"],      \"resolves\": \"fee_exemption\",           \"responsible\": \"المتعامل\"},\n      {\"id\": \"C2\", \"phase\": \"ج\", \"label\": \"تجهيز الرسوم المطلوبة\",           \"ref\": \"QA-TITLE-DAMAGED#p1:L40-L42\", \"depends_on\": [\"B1\",\"C1\"], \"resolves\": null,                      \"responsible\": \"المتعامل\"}\n    ]\n  },\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_IZib0GLo1wHSX9CMIy2DWK",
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
          "toolUseId": "tooluse_IZib0GLo1wHSX9CMIy2DWK",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "e250edac25bcebc59984aef9b443bd99cbf7954a949523c8c30c82cbb5a0a0df",
                    "bytes": 3751
                  },
                  {
                    "path": "bundle/revision-3/review.md",
                    "sha256": "6541d26cd1fff80985ccb0d991312d7a85700fbe593f3da0073dabe077234e4f",
                    "bytes": 8847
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
  "number": 15,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49950,
    "output_tokens": 792,
    "total_tokens": 50742,
    "provider_total_tokens": 50742,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32334,
    "cache_write_input_tokens": 17615
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.013554630000726
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمت عملية الحفظ بنجاح. إليك ملخص ما جرى:\n\n---\n\n## ✅ الحزمة 3 محفوظة\n\n| الملف | المسار المحلي |\n|---|---|\n| خطة التحقق | `bundle/revision-3/review.md` |\n| بيانات الحالة | `bundle/revision-3/result.json` |\n\n---\n\n## ما تغيَّر عن المراجعة 2\n\n### `result.json`\n- **`phase`** انتقل من `\"handoff\"` → `\"plan\"` [QA-TITLE-DAMAGED#p1:L1-L1 (بنية الملف لا تستند إلى مصدر، المحتوى مستند)]\n- أُضيف **`verification_plan.steps`** بست خطوات مُعرَّفة (A1، A2، B1، B2، C1، C2) مع مفاتيح `depends_on`، `resolves`، `responsible` لكل خطوة\n- **جميع المجهولات (`unknown_inputs`) بقيت `null`** — لا توجد بيانات متعامل حقيقية تتيح ملأها\n\n### `review.md`\nحُوِّل من ملف تسليم إلى **خطة تحقق قابلة للمراجعة** تتضمن:\n\n1. **هيكل ثلاثي المراحل** (أ → ب → ج) مع خريطة الاعتمادات الصريحة\n2. **ست خطوات مرتبة** لكل منها: وصف، مرجع مصدري، المجهول الذي تحله، المسؤول عن الإثبات، شرط الاجتياز\n3. **جدول المجهولات** الخمسة مع تعيين المسؤولية لكل واحد — **جميعهم المتعامل** باستثناء `property_record_approval` (مشترك مع إدارة التسجيل العقاري)\n4. **قيم ثابتة مدعومة**: رسوم (500+200+100=800 ر.ق) [QA-TITLE-DAMAGED#p1:L40-L42]، الوقت المقدر 25 دقيقة [QA-TITLE-DAMAGED#p1:L48-L48]، الخطوط الساخنة [QA-TITLE-DAMAGED#p1:L45-L46]\n5. **حدود الأدلة المتاحة**: نص قرار 29/2018 غير متاح في الوثائق المحتجزة — المجهول `fee_exemption` لا يمكن حسمه دون مصدر إضافي"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 17615,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32334,
    "cacheReadInputTokens": 32334,
    "cacheWriteInputTokenCount": 17615,
    "cacheWriteInputTokens": 17615,
    "inputTokens": 1,
    "outputTokens": 792,
    "serverToolUsage": {},
    "totalTokens": 50742
  },
  "metrics": {
    "latencyMs": 10002
  }
}
```

### Model text, verbatim

تمت عملية الحفظ بنجاح. إليك ملخص ما جرى:

---

## ✅ الحزمة 3 محفوظة

| الملف | المسار المحلي |
|---|---|
| خطة التحقق | `bundle/revision-3/review.md` |
| بيانات الحالة | `bundle/revision-3/result.json` |

---

## ما تغيَّر عن المراجعة 2

### `result.json`
- **`phase`** انتقل من `"handoff"` → `"plan"` [QA-TITLE-DAMAGED#p1:L1-L1 (بنية الملف لا تستند إلى مصدر، المحتوى مستند)]
- أُضيف **`verification_plan.steps`** بست خطوات مُعرَّفة (A1، A2، B1، B2، C1، C2) مع مفاتيح `depends_on`، `resolves`، `responsible` لكل خطوة
- **جميع المجهولات (`unknown_inputs`) بقيت `null`** — لا توجد بيانات متعامل حقيقية تتيح ملأها

### `review.md`
حُوِّل من ملف تسليم إلى **خطة تحقق قابلة للمراجعة** تتضمن:

1. **هيكل ثلاثي المراحل** (أ → ب → ج) مع خريطة الاعتمادات الصريحة
2. **ست خطوات مرتبة** لكل منها: وصف، مرجع مصدري، المجهول الذي تحله، المسؤول عن الإثبات، شرط الاجتياز
3. **جدول المجهولات** الخمسة مع تعيين المسؤولية لكل واحد — **جميعهم المتعامل** باستثناء `property_record_approval` (مشترك مع إدارة التسجيل العقاري)
4. **قيم ثابتة مدعومة**: رسوم (500+200+100=800 ر.ق) [QA-TITLE-DAMAGED#p1:L40-L42]، الوقت المقدر 25 دقيقة [QA-TITLE-DAMAGED#p1:L48-L48]، الخطوط الساخنة [QA-TITLE-DAMAGED#p1:L45-L46]
5. **حدود الأدلة المتاحة**: نص قرار 29/2018 غير متاح في الوثائق المحتجزة — المجهول `fee_exemption` لا يمكن حسمه دون مصدر إضافي
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 14,
    "agent_steps": 24,
    "user_turns": 3,
    "input_tokens": 278039,
    "output_tokens": 19648,
    "total_tokens": 297687,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 15,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 278039,
      "output_tokens": 19648,
      "total_tokens": 297687
    },
    "bedrock_usage": {
      "uncached_input_tokens": 23,
      "cache_read_input_tokens": 207534,
      "cache_write_input_tokens": 70482,
      "output_tokens": 19648
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 23,
      "cache_read_input_tokens": 207534,
      "cache_write_input_tokens": 70482,
      "output_tokens": 19648
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1774 bytes; SHA-256 `c4a76cd0908b740736f05ceff78a49984a665947840ef7c1b0472ac8a9be3fd3`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4537 bytes; SHA-256 `9e6aaeba253d09289c70d9eeddd5aa67b6fa2a229fee40b2468f4624bdd9ceef`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 2225 bytes; SHA-256 `5d6848bc8678ffaabc5fcc91d48532eaf0dbfd8e66cb73e07d14d72b27b69f28`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 5192 bytes; SHA-256 `4068405550f23bcaad49e16fb279b9db88444eeedf141bd3daf9d1691c78437e`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 3751 bytes; SHA-256 `e250edac25bcebc59984aef9b443bd99cbf7954a949523c8c30c82cbb5a0a0df`.

- [bundle/revision-3/review.md](artifacts/bundle/revision-3/review.md) — 8847 bytes; SHA-256 `6541d26cd1fff80985ccb0d991312d7a85700fbe593f3da0073dabe077234e4f`.
