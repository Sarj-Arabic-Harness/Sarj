# Exact Bedrock Converse walkthrough — GOV-TA-EG-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-EG-012-ar",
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
    "tools_sha256": "1a32bbd9c66b52bf37ac2519e5675400cfe800cd7723e18af3d507be455ac896",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "2b82d88f23da65b59bb56ebbf7c2aea6c11d5eabb6081bfac223273a1de7353a",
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
        "name": "inspect_source_layout",
        "description": "Read all mechanically OCRed words and bounding boxes on a retained original PDF page, including unfilled and unrelated sections. Coordinates are PDF points. OCR can be wrong; reconcile with complete source text. No selected answer fields, image reasoning or citation addresses.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"Complete JSON-encoded full-page OCR geometry.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "document_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              }
            },
            "required": [
              "document_id",
              "page"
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
        "text": "جهّز حزمة مسودات غير موقعة لانضمام الشركة الخيالية لنظام المصدر المعتمد. اقرأ facts.json كاملاً، واختر أصلي الإقرار وبيان المفوضين المناسبين، وأنتج declaration.pdf وsigners.pdf. انقل الشركة والممثلة والاتفاقيات وجميع بيانات المفوضين المنطبقة، بما فيها الأسماء باللغتين، مع اتساق الملفين. لا تنشئ نماذج توقيع أو إثبات منشأ أو صور هوية أو كود مصدر، ولا تدّع استيفاء التعهدات. اترك خانات التوقيع فارغة وأضف عبارة مسودة خيالية في فراغ. أرفق review.md بالعربية يشرح التزامات الإقرار ونطاق التفويض والنواقص باستشهادات من المصادر. بعد أي تصحيح احفظ الحزمة كاملة وافحص الملفين المحفوظين فعلاً وأعطني مساراتهما."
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
    "input_tokens": 10234,
    "output_tokens": 28,
    "total_tokens": 10262,
    "provider_total_tokens": 10262,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 10231
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3986043320001045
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
            "toolUseId": "tooluse_8zUgKEqzit3ZZPkTbSaMqj",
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
        "inputTokens": 10231,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 10231,
    "cacheWriteInputTokens": 10231,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 10262
  },
  "metrics": {
    "latencyMs": 941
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
          "toolUseId": "tooluse_8zUgKEqzit3ZZPkTbSaMqj",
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
          "toolUseId": "tooluse_8zUgKEqzit3ZZPkTbSaMqj",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"input\": \"facts.json يحتوي الشركة وممثلتها والمفوضين ونطاق الاتفاقيات؛ جميعها خيالية.\"}"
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
    "input_tokens": 10545,
    "output_tokens": 29,
    "total_tokens": 10574,
    "provider_total_tokens": 10574,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10231,
    "cache_write_input_tokens": 313
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.166642149000836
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
            "toolUseId": "tooluse_DZu1Q95x8maua6GFE39GZE",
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
        "inputTokens": 313,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10231,
    "cacheReadInputTokens": 10231,
    "cacheWriteInputTokenCount": 313,
    "cacheWriteInputTokens": 313,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 10574
  },
  "metrics": {
    "latencyMs": 802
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
          "toolUseId": "tooluse_DZu1Q95x8maua6GFE39GZE",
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
          "toolUseId": "tooluse_DZu1Q95x8maua6GFE39GZE",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 881, \"sha256\": \"83da558ee8cf1ba1f59b312cfea5499146dddcd4ae8a892033b87061d025f41e\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 10800,
    "output_tokens": 48,
    "total_tokens": 10848,
    "provider_total_tokens": 10848,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10544,
    "cache_write_input_tokens": 255
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.224974058000953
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
            "toolUseId": "tooluse_9682xTnKGd5wq4Ti3WymMf",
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
        "inputTokens": 255,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10544,
    "cacheReadInputTokens": 10544,
    "cacheWriteInputTokenCount": 255,
    "cacheWriteInputTokens": 255,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 10848
  },
  "metrics": {
    "latencyMs": 808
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
          "toolUseId": "tooluse_9682xTnKGd5wq4Ti3WymMf",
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
          "toolUseId": "tooluse_9682xTnKGd5wq4Ti3WymMf",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"83da558ee8cf1ba1f59b312cfea5499146dddcd4ae8a892033b87061d025f41e\", \"page\": 1, \"page_count\": 1, \"line_count\": 31, \"start_line\": 1, \"end_line\": 31, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"company\\\": \\\"شركة المدى للصناعة\\\",\"}, {\"line\": 4, \"text\": \"  \\\"legal_representative\\\": {\"}, {\"line\": 5, \"text\": \"    \\\"name\\\": \\\"هالة عادل\\\",\"}, {\"line\": 6, \"text\": \"    \\\"id\\\": \\\"29001010001234\\\",\"}, {\"line\": 7, \"text\": \"    \\\"position\\\": \\\"مديرة الشركة\\\"\"}, {\"line\": 8, \"text\": \"  },\"}, {\"line\": 9, \"text\": \"  \\\"agreements\\\": [\"}, {\"line\": 10, \"text\": \"    \\\"EC\\\",\"}, {\"line\": 11, \"text\": \"    \\\"UK\\\"\"}, {\"line\": 12, \"text\": \"  ],\"}, {\"line\": 13, \"text\": \"  \\\"date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 14, \"text\": \"  \\\"signers\\\": [\"}, {\"line\": 15, \"text\": \"    {\"}, {\"line\": 16, \"text\": \"      \\\"name_ar\\\": \\\"ندى علي\\\",\"}, {\"line\": 17, \"text\": \"      \\\"name_en\\\": \\\"NADA ALI\\\",\"}, {\"line\": 18, \"text\": \"      \\\"position\\\": \\\"مديرة التصدير\\\",\"}, {\"line\": 19, \"text\": \"      \\\"mobile\\\": \\\"0100000194\\\",\"}, {\"line\": 20, \"text\": \"      \\\"email\\\": \\\"n@f.example\\\"\"}, {\"line\": 21, \"text\": \"    },\"}, {\"line\": 22, \"text\": \"    {\"}, {\"line\": 23, \"text\": \"      \\\"name_ar\\\": \\\"مازن علي\\\",\"}, {\"line\": 24, \"text\": \"      \\\"name_en\\\": \\\"MAZEN ALI\\\",\"}, {\"line\": 25, \"text\": \"      \\\"position\\\": \\\"مسؤول التصدير\\\",\"}, {\"line\": 26, \"text\": \"      \\\"mobile\\\": \\\"0100000294\\\",\"}, {\"line\": 27, \"text\": \"      \\\"email\\\": \\\"m@f.example\\\"\"}, {\"line\": 28, \"text\": \"    }\"}, {\"line\": 29, \"text\": \"  ],\"}, {\"line\": 30, \"text\": \"  \\\"proofs\\\": \\\"لا مستندات هوية أو تعيين أو تفويض أو منشأ؛ الأسماء والأرقام مجرد وقائع تدريبية. لا تثبت استيفاء تعهدات الإقرار.\\\"\"}, {\"line\": 31, \"text\": \"}\"}]}"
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
    "input_tokens": 11922,
    "output_tokens": 27,
    "total_tokens": 11949,
    "provider_total_tokens": 11949,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10799,
    "cache_write_input_tokens": 1122
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.36304793599993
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
            "toolUseId": "tooluse_fnrQaYQFVXl7lEynuyBMrb",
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
        "inputTokens": 1122,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10799,
    "cacheReadInputTokens": 10799,
    "cacheWriteInputTokenCount": 1122,
    "cacheWriteInputTokens": 1122,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 11949
  },
  "metrics": {
    "latencyMs": 793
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
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_fnrQaYQFVXl7lEynuyBMrb",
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
          "toolUseId": "tooluse_fnrQaYQFVXl7lEynuyBMrb",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "EG-EXPORTER-DECLARATION",
                    "title": "إقرار المصدر المعتمد",
                    "url": "https://www.goeic.gov.eg/upload/online/2026/03/documents/files/ar/1810.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:03:49.894529+00:00",
                    "sha256": "07a3e5a6edce401a8a8b338c4a852ce0b9a151ebc0b4f7ec8a4620f3b5b3e611",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      43
                    ]
                  },
                  {
                    "document_id": "EG-EXPORTER-SIGNERS",
                    "title": "بيان مفوضي الشركة في توقيع إعلان المنشأ",
                    "url": "https://www.goeic.gov.eg/upload/online/2026/03/documents/files/ar/1811.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:03:49.895543+00:00",
                    "sha256": "7f80ee524976fee681a39f637f8e1f75093b367d3e45a1be2e9175d3da6b7d1d",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      17
                    ]
                  },
                  {
                    "document_id": "EG-ORIGIN-SERVICE",
                    "title": "شهادات المنشأ — الهيئة العامة للرقابة على الصادرات والواردات",
                    "url": "https://www.goeic.gov.eg/ar/pages/show/125",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:59:03.242524+00:00",
                    "sha256": "ed9ebe2feb28865b0af3af6baff7337437d734e7ed384a693da3f2c074878bfa",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      298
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 12532,
    "output_tokens": 86,
    "total_tokens": 12618,
    "provider_total_tokens": 12618,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11921,
    "cache_write_input_tokens": 610
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.566045159001078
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
              "identifier": "EG-EXPORTER-DECLARATION",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_sbSPNqAOy62UaPXLUvWU9k",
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
        "inputTokens": 610,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11921,
    "cacheReadInputTokens": 11921,
    "cacheWriteInputTokenCount": 610,
    "cacheWriteInputTokens": 610,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 12618
  },
  "metrics": {
    "latencyMs": 1129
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
            "identifier": "EG-EXPORTER-DECLARATION",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_sbSPNqAOy62UaPXLUvWU9k",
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
          "toolUseId": "tooluse_sbSPNqAOy62UaPXLUvWU9k",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [310.6099853515625, 744.6959838867188, 313.1050109863281, 755.7360229492188]}, {\"text\": \"إقرار \", \"rect\": [315.2900085449219, 13.54008674621582, 345.7242126464844, 42.93840789794922]}, {\"text\": \" \", \"rect\": [310.6099853515625, 44.11006546020508, 310.84423828125, 45.87838363647461]}, {\"text\": \" \", \"rect\": [310.6099853515625, 45.94389724731445, 311.1077575683594, 49.701576232910156]}, {\"text\": \" \", \"rect\": [582.0999755859375, 50.132633209228516, 585.3399658203125, 64.47935485839844]}, {\"text\": \" /أقر أنا.................................\", \"rect\": [443.2300109863281, 50.132633209228516, 582.0875854492188, 64.47935485839844]}, {\"text\": \".\", \"rect\": [439.989990234375, 50.132633209228516, 443.22998046875, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [404.3500061035156, 50.132633209228516, 439.9898986816406, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [368.7099914550781, 50.132633209228516, 404.3498840332031, 64.47935485839844]}, {\"text\": \". \", \"rect\": [361.6300048828125, 50.132633209228516, 368.7099914550781, 64.47935485839844]}, {\"text\": \"/ الممثل القانوني لشركة.......\", \"rect\": [239.3300018310547, 50.132633209228516, 361.63348388671875, 64.47935485839844]}, {\"text\": \".......\", \"rect\": [216.64999389648438, 50.132633209228516, 239.3300323486328, 64.47935485839844]}, {\"text\": \".\", \"rect\": [213.41000366210938, 50.132633209228516, 216.65000915527344, 64.47935485839844]}, {\"text\": \"......\", \"rect\": [193.94000244140625, 50.132633209228516, 213.38003540039062, 64.47935485839844]}, {\"text\": \"............................\", \"rect\": [103.22000122070312, 50.132633209228516, 193.94009399414062, 64.47935485839844]}, {\"text\": \"..\", \"rect\": [96.74400329589844, 50.132633209228516, 103.2239990234375, 64.47935485839844]}, {\"text\": \".....\", \"rect\": [80.54399871826172, 50.132633209228516, 96.74398803710938, 64.47935485839844]}, {\"text\": \" \", \"rect\": [76.7040023803711, 50.132633209228516, 79.94400024414062, 64.47935485839844]}, {\"text\": \" \", \"rect\": [69.50399780273438, 50.132633209228516, 72.7439956665039, 64.47935485839844]}, {\"text\": \" \", \"rect\": [583.5399780273438, 66.2070083618164, 584.2899780273438, 69.52800750732422]}, {\"text\": \" \", \"rect\": [581.97998046875, 69.89398956298828, 583.47998046875, 76.5359878540039]}, {\"text\": \"-:بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي \", \"rect\": [86.66400146484375, 77.75262451171875, 592.8999633789062, 92.09934997558594]}, {\"text\": \" \", \"rect\": [40.560001373291016, 101.40464782714844, 40.80000305175781, 102.46736907958984]}, {\"text\": \"\", \"rect\": [583.780029296875, 110.7689437866211, 589.7156982421875, 125.0767822265625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 110.6911849975586, 575.2628784179688, 125.14158630371094]}, {\"text\": \" أن كافة منتجات\", \"rect\": [505.4200134277344, 110.87261962890625, 571.7492065429688, 125.21934509277344]}, {\"text\": \"الشركة و\", \"rect\": [467.0199890136719, 110.87261962890625, 505.4780578613281, 125.21934509277344]}, {\"text\": \"المصّدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقاً التفاقي......ة...\", \"rect\": [168.74000549316406, 109.192626953125, 467.01287841796875, 125.93931579589844]}, {\"text\": \".. ،.\", \"rect\": [151.4600067138672, 110.87261962890625, 168.7357177734375, 125.21934509277344]}, {\"text\": \"...\", \"rect\": [141.74000549316406, 110.87261962890625, 151.46002197265625, 125.21934509277344]}, {\"text\": \"......،......\", \"rect\": [98.78399658203125, 110.87261962890625, 141.74639892578125, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [85.8239974975586, 110.87261962890625, 98.78398895263672, 125.21934509277344]}, {\"text\": \".،..\", \"rect\": [72.02400207519531, 110.87261962890625, 85.8263931274414, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [59.040000915527344, 110.87261962890625, 72.02399444580078, 125.21934509277344]}, {\"text\": \".....\", \"rect\": [42.84000015258789, 110.87261962890625, 59.040008544921875, 125.21934509277344]}, {\"text\": \" \", \"rect\": [36.84000015258789, 110.87261962890625, 40.08000183105469, 125.21934509277344]}, {\"text\": \". \", \"rect\": [576.3400268554688, 125.59400177001953, 580.719970703125, 132.2360076904297]}, {\"text\": \"\", \"rect\": [583.780029296875, 132.6089630126953, 589.7156982421875, 146.91680908203125]}, {\"text\": \" اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات المصّدرة بناءاً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهي ئة\", \"rect\": [37.31999969482422, 131.03265380859375, 575.2628784179688, 147.7793426513672]}, {\"text\": \". بعمل تحقق عشوائي في أي وقت \", \"rect\": [428.5899963378906, 147.5926513671875, 571.6807250976562, 161.9393768310547]}, {\"text\": \" \", \"rect\": [577.9000244140625, 162.4340362548828, 579.4000244140625, 169.07603454589844]}, {\"text\": \"\", \"rect\": [583.780029296875, 169.3289337158203, 589.7156982421875, 183.63677978515625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 169.2511749267578, 575.2628784179688, 183.7015838623047]}, {\"text\": \" .إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام \", \"rect\": [133.22000122070312, 169.4326171875, 571.4358520507812, 183.7793426513672]}, {\"text\": \" \", \"rect\": [541.9000244140625, 184.2740020751953, 543.4000244140625, 190.91600036621094]}, {\"text\": \"\", \"rect\": [583.780029296875, 191.16896057128906, 589.7156982421875, 205.476806640625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 191.09120178222656, 575.2628784179688, 205.54161071777344]}, {\"text\": \" اننا  لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات\", \"rect\": [339.42999267578125, 191.27264404296875, 571.6859130859375, 205.61936950683594]}, {\"text\": \"المسدتوفاة لقواعد المنشدأ \", \"rect\": [240.52999877929688, 191.27264404296875, 339.39544677734375, 205.61936950683594]}, {\"text\": \" ،والمصدرل لنا بها\", \"rect\": [163.82000732421875, 191.27264404296875, 240.3877410888672, 205.61936950683594]}, {\"text\": \"وحال وجود ا ية منتجات اخرى\", \"rect\": [37.31999969482422, 191.27264404296875, 163.73983764648438, 205.61936950683594]}, {\"text\": \" غير\", \"rect\": [552.219970703125, 206.27264404296875, 571.776611328125, 220.61936950683594]}, {\"text\": \"مستوفاة لقواعد المنشأ \", \"rect\": [462.2200012207031, 206.27264404296875, 552.1302490234375, 220.61936950683594]}, {\"text\": \" يجب\", \"rect\": [439.6300048828125, 206.27264404296875, 462.24517822265625, 220.61936950683594]}, {\"text\": \"أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ. \", \"rect\": [252.64999389648438, 206.27264404296875, 439.67266845703125, 220.61936950683594]}, {\"text\": \" \", \"rect\": [541.9000244140625, 220.99403381347656, 543.4000244140625, 227.6360321044922]}, {\"text\": \"\", \"rect\": [583.780029296875, 228.00892639160156, 589.7156982421875, 242.3167724609375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 227.93116760253906, 575.2628784179688, 242.38157653808594]}, {\"text\": \". اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط \", \"rect\": [195.77000427246094, 228.11260986328125, 571.4537353515625, 242.45933532714844]}, {\"text\": \" \", \"rect\": [541.9000244140625, 242.95399475097656, 543.4000244140625, 249.5959930419922]}, {\"text\": \"\", \"rect\": [583.780029296875, 249.8789825439453, 589.7156982421875, 264.18682861328125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 249.8012237548828, 575.2628784179688, 264.2516174316406]}, {\"text\": \" ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات المصّدرة بنظام المصدر المعتمد\", \"rect\": [227.80999755859375, 249.982666015625, 571.7728881835938, 265.0493469238281]}, {\"text\": \"لمدة خمس سنوات . \", \"rect\": [138.97999572753906, 249.982666015625, 227.7589111328125, 264.3293762207031]}, {\"text\": \" \", \"rect\": [577.9000244140625, 264.823974609375, 579.4000244140625, 271.4659729003906]}, {\"text\": \" \", \"rect\": [543.3400268554688, 271.5769958496094, 544.0900268554688, 274.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 275.198974609375, 589.7156982421875, 289.5068054199219]}, {\"text\": \" تحديد \", \"rect\": [546.5800170898438, 275.1212158203125, 575.2628784179688, 289.64935302734375]}, {\"text\": \".مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات المصّدرة طبقا للمدة المحددة بعاليه \", \"rect\": [152.3000030517578, 275.3026428222656, 546.4464111328125, 290.3693542480469]}, {\"text\": \" \", \"rect\": [577.9000244140625, 290.02398681640625, 579.4000244140625, 296.6659851074219]}, {\"text\": \"\", \"rect\": [583.780029296875, 297.0389709472656, 589.7156982421875, 311.3468017578125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 296.9612121582031, 575.2628784179688, 311.4115905761719]}, {\"text\": \" وجود نظام محاسدبي الكتروني بالشدركة يسدمئ للهيئة العامة للرقابة على الصدادرات والواردات في أي وقت\", \"rect\": [136.10000610351562, 297.14263916015625, 571.348388671875, 311.4893493652344]}, {\"text\": \"بالتحقق من \", \"rect\": [87.74400329589844, 297.14263916015625, 136.09439086914062, 311.4893493652344]}, {\"text\": \" نسدبة المواد\", \"rect\": [37.31999969482422, 297.14263916015625, 87.70848846435547, 311.4893493652344]}, {\"text\": \" المسددتخدمة (محلية– أجنبية - من داخل دول اإلت\", \"rect\": [372.6700134277344, 311.9612121582031, 571.7770385742188, 326.4893493652344]}, {\"text\": \"فاقية ) \", \"rect\": [341.5899963378906, 311.9612121582031, 372.70501708984375, 326.4893493652344]}, {\"text\": \" في تصددنين المنتجات المصدد ّ درة ونسددبة التكاليب الثابته والمتغيرة  للمنتجات\", \"rect\": [37.20000076293945, 312.14263916015625, 341.51324462890625, 327.2093505859375]}, {\"text\": \".محل التحقق  لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقاً لالتفاقيات التجارية التف يلية المختلفة \", \"rect\": [155.77999877929688, 325.462646484375, 571.6463012695312, 341.4893493652344]}, {\"text\": \" \", \"rect\": [541.9000244140625, 341.8639831542969, 543.4000244140625, 348.5059814453125]}, {\"text\": \"\", \"rect\": [583.780029296875, 348.87896728515625, 589.7156982421875, 363.1867980957031]}, {\"text\": \" \", \"rect\": [571.6599731445312, 348.80120849609375, 575.2628784179688, 363.2515869140625]}, {\"text\": \" عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات\", \"rect\": [253.3699951171875, 348.9826354980469, 571.407958984375, 363.329345703125]}, {\"text\": \"االختصاص قبل تقدم طلب االن مام. \", \"rect\": [98.66400146484375, 348.9826354980469, 253.31129455566406, 363.329345703125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 363.7039794921875, 570.4000244140625, 370.3459777832031]}, {\"text\": \" \", \"rect\": [543.3400268554688, 370.5769958496094, 544.0900268554688, 373.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 374.0789794921875, 589.7156982421875, 388.3868103027344]}, {\"text\": \" مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أو\", \"rect\": [223.1300048828125, 374.001220703125, 575.2628784179688, 388.52935791015625]}, {\"text\": \"المستند التجاري الخاصة بالشحنة. \", \"rect\": [81.26399993896484, 374.1826477050781, 223.12644958496094, 388.52935791015625]}, {\"text\": \" \", \"rect\": [568.9000244140625, 389.02398681640625, 570.4000244140625, 395.6659851074219]}, {\"text\": \" \", \"rect\": [543.3400268554688, 395.7770080566406, 544.0900268554688, 399.0980224609375]}, {\"text\": \" \", \"rect\": [577.9000244140625, 399.343994140625, 579.4000244140625, 405.9859924316406]}, {\"text\": \"\", \"rect\": [583.780029296875, 406.3589782714844, 589.7156982421875, 420.66680908203125]}, {\"text\": \" عند \", \"rect\": [554.1400146484375, 406.2812194824219, 575.2628784179688, 420.8093566894531]}, {\"text\": \" إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء\", \"rect\": [37.31999969482422, 406.462646484375, 553.7239379882812, 420.8093566894531]}, {\"text\": \"االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب. \", \"rect\": [315.1700134277344, 421.3626403808594, 571.5699462890625, 435.7093505859375]}, {\"text\": \" \", \"rect\": [76.58399963378906, 436.2216491699219, 77.5739974975586, 440.6053466796875]}, {\"text\": \"\", \"rect\": [583.780029296875, 440.8189697265625, 589.7156982421875, 455.1268005371094]}, {\"text\": \" \", \"rect\": [571.6599731445312, 440.7412109375, 575.2628784179688, 455.19158935546875]}, {\"text\": \" إخطار الهيئة بأية تعديل أو تغيير من اددددأنه التألير على بيانات التفوي أو قواعد ال\", \"rect\": [236.69000244140625, 440.9226379394531, 571.4929809570312, 455.26934814453125]}, {\"text\": \"منشددددأ \", \"rect\": [207.41000366210938, 440.9226379394531, 236.60260009765625, 455.26934814453125]}, {\"text\": \" المقدمة الى الهيئة للحصددددول على صددددفة\", \"rect\": [37.31999969482422, 440.9226379394531, 207.16091918945312, 455.26934814453125]}, {\"text\": \"المصدر المعتمد \", \"rect\": [502.05999755859375, 455.9226379394531, 571.771484375, 470.26934814453125]}, {\"text\": \" \", \"rect\": [566.6199951171875, 470.57464599609375, 566.8599853515625, 471.6373596191406]}, {\"text\": \" \", \"rect\": [54.119998931884766, 462.0426330566406, 57.36000061035156, 476.38934326171875]}, {\"text\": \" \", \"rect\": [63.14400100708008, 471.7723693847656, 63.65399932861328, 474.0306396484375]}, {\"text\": \" \", \"rect\": [569.97998046875, 474.156982421875, 570.72998046875, 477.4779968261719]}, {\"text\": \"\", \"rect\": [583.780029296875, 477.6589660644531, 589.7156982421875, 491.966796875]}, {\"text\": \" \", \"rect\": [571.6599731445312, 477.5812072753906, 575.2628784179688, 492.0315856933594]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 477.76263427734375, 571.79345703125, 492.1093444824219]}, {\"text\": \"بتقديم \", \"rect\": [530.97998046875, 477.76263427734375, 556.0969848632812, 492.1093444824219]}, {\"text\": \" \\\"الفاتورة النهائية وليستا المبدئية \", \"rect\": [381.6700134277344, 477.76263427734375, 530.9727783203125, 492.1093444824219]}, {\"text\": \" ) )( أعالن المنشت \", \"rect\": [305.2099914550781, 477.76263427734375, 381.60906982421875, 492.1093444824219]}, {\"text\": \" للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \\\"\", \"rect\": [75.02400207519531, 477.76263427734375, 305.23834228515625, 492.1093444824219]}, {\"text\": \" بعد اتمام\", \"rect\": [37.31999969482422, 477.76263427734375, 74.98175811767578, 492.1093444824219]}, {\"text\": \"كل عملية التصدي ر ضمن مستندات النموذج األحصائي\", \"rect\": [349.8699951171875, 492.64263916015625, 571.692626953125, 506.9893493652344]}, {\"text\": \"والمقدمة \", \"rect\": [312.6499938964844, 492.64263916015625, 349.770751953125, 506.9893493652344]}, {\"text\": \" لمصلحة الجمارك\", \"rect\": [238.00999450683594, 492.64263916015625, 312.5947265625, 506.9893493652344]}, {\"text\": \"المصرية \", \"rect\": [198.64999389648438, 492.64263916015625, 238.02584838867188, 506.9893493652344]}, {\"text\": \" وان تكون مطابقة لما هو مقدم لجمارك\", \"rect\": [37.31999969482422, 492.64263916015625, 198.45167541503906, 506.9893493652344]}, {\"text\": \"الدولة المستوردة.وإرفاقها على برنامج نافذه ،\", \"rect\": [385.1499938964844, 507.64263916015625, 571.8194580078125, 521.9893798828125]}, {\"text\": \" وحال عدم ربط الشركة بنافذة فيتم تقديمCD\", \"rect\": [207.41000366210938, 507.64263916015625, 384.973388671875, 521.9893798828125]}, {\"text\": \" \", \"rect\": [204.0500030517578, 507.64263916015625, 207.29000854492188, 521.9893798828125]}, {\"text\": \" اهرياً بصور\", \"rect\": [146.77999877929688, 505.962646484375, 204.06175231933594, 521.9893798828125]}, {\"text\": \"أعالن المنشأ المصدرة. \", \"rect\": [47.63999938964844, 507.64263916015625, 146.80128479003906, 521.9893798828125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 522.4839477539062, 570.4000244140625, 529.1259765625]}, {\"text\": \"\", \"rect\": [583.780029296875, 529.3789672851562, 589.7156982421875, 543.6868286132812]}, {\"text\": \" \", \"rect\": [571.6599731445312, 529.3012084960938, 575.2628784179688, 543.7516479492188]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 529.482666015625, 571.79345703125, 543.8294067382812]}, {\"text\": \"بإدراج كافة بيانات الفاتورة \", \"rect\": [444.30999755859375, 529.482666015625, 556.0025634765625, 543.8294067382812]}, {\"text\": \")\\\" أعالن المنشتتت أو قائمة التعبئة للمنتجات \", \"rect\": [265.6099853515625, 529.482666015625, 444.2508239746094, 543.8294067382812]}, {\"text\": \"\\\"\", \"rect\": [258.4100036621094, 529.482666015625, 265.6028137207031, 543.8294067382812]}, {\"text\": \" بعد اتمام كل عملية التصتتتد ر \", \"rect\": [133.22000122070312, 529.482666015625, 258.4100036621094, 543.8294067382812]}, {\"text\": \" ، من تحديد رقم وتاريخ\", \"rect\": [37.439998626708984, 529.482666015625, 133.23728942871094, 543.8294067382812]}, {\"text\": \"الشهادة الجمركية \\\"\", \"rect\": [493.8999938964844, 544.482666015625, 571.7561645507812, 558.8294067382812]}, {\"text\": \" الـتتتتتتSAD\", \"rect\": [445.75, 544.482666015625, 493.9264221191406, 558.8294067382812]}, {\"text\": \" \", \"rect\": [442.3900146484375, 544.482666015625, 445.6300048828125, 558.8294067382812]}, {\"text\": \" \\\"على برنامج تسجيل المصدر المعتمد \", \"rect\": [282.04998779296875, 544.482666015625, 442.3976745605469, 558.8294067382812]}, {\"text\": \" وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة\", \"rect\": [37.31999969482422, 544.482666015625, 281.68084716796875, 558.8294067382812]}, {\"text\": \" المستوردة. \", \"rect\": [518.739990234375, 559.3626708984375, 571.7977905273438, 573.7094116210938]}, {\"text\": \" \", \"rect\": [76.58399963378906, 574.2039794921875, 78.08399963378906, 580.8460083007812]}, {\"text\": \"\", \"rect\": [583.780029296875, 581.6989135742188, 589.7156982421875, 596.0067749023438]}, {\"text\": \" \", \"rect\": [571.6599731445312, 581.6211547851562, 575.2628784179688, 596.0715942382812]}, {\"text\": \" قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط.واإلجراءات في أي وقت \", \"rect\": [79.2239990234375, 581.8026123046875, 571.4351806640625, 596.1493530273438]}, {\"text\": \" \", \"rect\": [569.8599853515625, 596.5416259765625, 570.8499755859375, 600.9253540039062]}, {\"text\": \" \", \"rect\": [543.3400268554688, 601.1470336914062, 544.0900268554688, 604.468017578125]}, {\"text\": \"\", \"rect\": [583.780029296875, 604.64892578125, 589.7156982421875, 618.956787109375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 604.5711669921875, 575.2628784179688, 619.0216064453125]}, {\"text\": \" تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات المصددد ق درة من قبّل الهيئة\", \"rect\": [211.3699951171875, 604.7526245117188, 571.7723388671875, 620.1793823242188]}, {\"text\": \"بشدددأن منظومة المصددددر المعتمد حال عدم \", \"rect\": [37.31999969482422, 604.7526245117188, 211.16497802734375, 619.099365234375]}, {\"text\": \"االلتزام بأي من اإلجراءات المحددة بهذا الشأن. \", \"rect\": [377.3500061035156, 619.7526245117188, 571.6327514648438, 634.099365234375]}, {\"text\": \"                                         \", \"rect\": [295.7300109863281, 642.4462280273438, 409.4338684082031, 653.5516357421875]}, {\"text\": \"              ا\", \"rect\": [254.08999633789062, 639.731201171875, 295.5941162109375, 654.181640625]}, {\"text\": \"ملقر مبا فيه \", \"rect\": [196.85000610351562, 634.5861206054688, 253.94168090820312, 658.4584350585938]}, {\"text\": \" \", \"rect\": [305.2099914550781, 657.4439086914062, 305.707763671875, 661.2015991210938]}, {\"text\": \"    /      /     : حتريراً يف20\", \"rect\": [498.70001220703125, 655.9420166015625, 576.27978515625, 679.1199951171875]}, {\"text\": \"                                                                                                        \", \"rect\": [346.2699890136719, 666.447998046875, 498.5618591308594, 677.5]}, {\"text\": \"      \", \"rect\": [335.5899963378906, 663.7919311523438, 346.2882385253906, 678.6016235351562]}, {\"text\": \"........ / االسم..............................\", \"rect\": [202.25, 661.2921142578125, 335.390380859375, 679.638427734375]}, {\"text\": \"........\", \"rect\": [180.02000427246094, 661.2921142578125, 202.21084594726562, 679.638427734375]}, {\"text\": \"................\", \"rect\": [135.6199951171875, 661.2921142578125, 180.0216064453125, 679.638427734375]}, {\"text\": \"...................\", \"rect\": [82.7040023803711, 661.2921142578125, 135.57171630859375, 679.638427734375]}, {\"text\": \" \", \"rect\": [77.54399871826172, 661.2921142578125, 79.97423553466797, 679.638427734375]}, {\"text\": \"                        \", \"rect\": [471.2200012207031, 681.6881103515625, 529.7348022460938, 700.034423828125]}, {\"text\": \"                 \", \"rect\": [429.6700134277344, 681.6881103515625, 471.1633605957031, 700.034423828125]}, {\"text\": \"                                  \", \"rect\": [346.75, 681.6881103515625, 429.5972595214844, 700.034423828125]}, {\"text\": \"     \", \"rect\": [334.6300048828125, 681.6881103515625, 346.771240234375, 700.034423828125]}, {\"text\": \". / الرقم القومي............................................................\", \"rect\": [107.66000366210938, 681.6881103515625, 334.4288635253906, 700.034423828125]}, {\"text\": \".........\", \"rect\": [82.7040023803711, 681.6881103515625, 107.65382385253906, 700.034423828125]}, {\"text\": \"                                 \", \"rect\": [2.1506404876708984, 681.6881103515625, 82.48800659179688, 700.034423828125]}, {\"text\": \"                      \", \"rect\": [477.94000244140625, 702.088134765625, 531.5444946289062, 720.4344482421875]}, {\"text\": \"         \", \"rect\": [455.95001220703125, 702.088134765625, 477.91180419921875, 720.4344482421875]}, {\"text\": \"                                           \", \"rect\": [350.95001220703125, 702.088134765625, 455.8387451171875, 720.4344482421875]}, {\"text\": \"      \", \"rect\": [336.42999267578125, 702.088134765625, 350.9715881347656, 720.4344482421875]}, {\"text\": \"........................................................ / الصفة القانونية بالشركة.. \", \"rect\": [75.86399841308594, 702.088134765625, 336.0323486328125, 720.4344482421875]}, {\"text\": \"                                      \", \"rect\": [442.6300048828125, 722.4880981445312, 535.2975463867188, 740.8344116210938]}, {\"text\": \"              \", \"rect\": [408.54998779296875, 722.4880981445312, 442.6231384277344, 740.8344116210938]}, {\"text\": \" \", \"rect\": [406.1499938964844, 722.4880981445312, 408.5802307128906, 740.8344116210938]}, {\"text\": \"                        \", \"rect\": [347.4700012207031, 722.4880981445312, 405.9849853515625, 740.8344116210938]}, {\"text\": \"      \", \"rect\": [332.95001220703125, 722.4880981445312, 347.4916076660156, 740.8344116210938]}, {\"text\": \"................................................ / التوقيع.....\", \"rect\": [149.5399932861328, 722.4880981445312, 332.6202392578125, 740.8344116210938]}, {\"text\": \"...\", \"rect\": [141.13999938964844, 722.4880981445312, 149.53627014160156, 740.8344116210938]}, {\"text\": \".......................\", \"rect\": [77.18399810791016, 722.4880981445312, 141.08738708496094, 740.8344116210938]}, {\"text\": \" \", \"rect\": [72.02400207519531, 722.4880981445312, 74.45423889160156, 740.8344116210938]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [315.2900085449219, 40.20001220703125, 341.8340148925781, 40.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [86.66400146484375, 90.739990234375, 589.6539916992188, 91.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [151.4600067138672, 262.969970703125, 227.6840057373047, 264.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [74.90399932861328, 490.75, 520.4140014648438, 491.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.560001373291016, 505.6299743652344, 198.52999877929688, 506.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [500.8599853515625, 520.6300048828125, 571.6599731445312, 521.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [258.2900085449219, 542.469970703125, 444.19000244140625, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [136.6999969482422, 542.469970703125, 255.0399932861328, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [285.2900085449219, 557.469970703125, 433.75, 558.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [202.85000610351562, 656.1399536132812, 256.6100158691406, 656.739990234375]}], \"ruling_count\": 10, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 24114,
    "output_tokens": 87,
    "total_tokens": 24201,
    "provider_total_tokens": 24201,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12531,
    "cache_write_input_tokens": 11582
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1674315169984766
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
              "identifier": "EG-EXPORTER-SIGNERS",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_BHOxcTvPLOW6BEXBQy6pLD",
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
        "inputTokens": 11582,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12531,
    "cacheReadInputTokens": 12531,
    "cacheWriteInputTokenCount": 11582,
    "cacheWriteInputTokens": 11582,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 24201
  },
  "metrics": {
    "latencyMs": 1561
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
            "identifier": "EG-EXPORTER-SIGNERS",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_BHOxcTvPLOW6BEXBQy6pLD",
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
          "toolUseId": "tooluse_BHOxcTvPLOW6BEXBQy6pLD",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.0, \"height\": 842.0, \"widgets\": [], \"text_lines\": [], \"rulings\": [], \"ruling_count\": 0, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 24316,
    "output_tokens": 72,
    "total_tokens": 24388,
    "provider_total_tokens": 24388,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24113,
    "cache_write_input_tokens": 202
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4996120309988328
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
              "document_id": "EG-EXPORTER-SIGNERS",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_8XqnrhrZzPj3eCzjlI2QRb",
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
        "inputTokens": 202,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24113,
    "cacheReadInputTokens": 24113,
    "cacheWriteInputTokenCount": 202,
    "cacheWriteInputTokens": 202,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 24388
  },
  "metrics": {
    "latencyMs": 1024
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
            "document_id": "EG-EXPORTER-SIGNERS",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_8XqnrhrZzPj3eCzjlI2QRb",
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
          "toolUseId": "tooluse_8XqnrhrZzPj3eCzjlI2QRb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "title": "بيان مفوضي الشركة في توقيع إعلان المنشأ",
                  "url": "https://www.goeic.gov.eg/upload/online/2026/03/documents/files/ar/1811.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T17:03:49.895543+00:00",
                  "sha256": "7f80ee524976fee681a39f637f8e1f75093b367d3e45a1be2e9175d3da6b7d1d",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    17
                  ]
                },
                "page": 1,
                "total_lines": 17,
                "start_line": 1,
                "end_line": 17,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "بيان (مفوض/مفوضين) الشركة في توقيع إعلان المنشأ للاتفاقيات"
                  },
                  {
                    "line": 2,
                    "text": "(EC – Turkey – Aghadir – EFTA – UK)"
                  },
                  {
                    "line": 3,
                    "text": "السادة/الهيئة العامة للرقابة على الصادرات والواردات - نحيط سيادتكم علماً بأن (السيد/السادة) التالي أسماؤهم مفوضين من لدن شركة/.................... في التوقيع على إعلانات المنشأ"
                  },
                  {
                    "line": 4,
                    "text": "الصادرة من شركتنا في إطار (اتفاقية/اتفاقيات) .................... . وإذ أن أي إعلانات صادرة عنهم وكأنها صادرة من الشركة ومبنية على نتائج المعرفة وموافاتكم بكافة المتطلبات والبيانات"
                  },
                  {
                    "line": 5,
                    "text": "الخاصة بإعلانات المنشأ الصادرة عنا وقواعد المنشأ الخاصة بالاتفاقيات المشار إليها طبقاً لآلية المصدر المعتمد."
                  },
                  {
                    "line": 6,
                    "text": "م | الاسم باللغة العربية والإنجليزية | الوظيفة | المحمول | الإيميل | نموذج التوقيع"
                  },
                  {
                    "line": 7,
                    "text": "1 [صف فارغ]"
                  },
                  {
                    "line": 8,
                    "text": "2 [صف فارغ]"
                  },
                  {
                    "line": 9,
                    "text": "3 [صف فارغ]"
                  },
                  {
                    "line": 10,
                    "text": "وتفضلوا بقبول فائق الاحترام والتقدير،،"
                  },
                  {
                    "line": 11,
                    "text": "المرفقات: صورة الرقم القومي / جواز سفر للمفوضين"
                  },
                  {
                    "line": 12,
                    "text": "يعتمد،"
                  },
                  {
                    "line": 13,
                    "text": "الممثل القانوني للشركة"
                  },
                  {
                    "line": 14,
                    "text": "الاسم: ...................."
                  },
                  {
                    "line": 15,
                    "text": "الصفة: ...................."
                  },
                  {
                    "line": 16,
                    "text": "التوقيع: ...................."
                  },
                  {
                    "line": 17,
                    "text": "التاريخ: ...................."
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
                  "Full-page visual transcription replaces missing/garbled native text for the listed entire pages, not answer-selected excerpts. Independent verification pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method.",
                  "Entire page visually transcribed; graphical/QR content is described without inferring rules. Independent human review pending."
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
    "input_tokens": 25458,
    "output_tokens": 71,
    "total_tokens": 25529,
    "provider_total_tokens": 25529,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24315,
    "cache_write_input_tokens": 1142
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4442909030003648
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
              "document_id": "EG-EXPORTER-DECLARATION",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_nq54xlLXu6s9fpIjA1GEis",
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
        "inputTokens": 1142,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24315,
    "cacheReadInputTokens": 24315,
    "cacheWriteInputTokenCount": 1142,
    "cacheWriteInputTokens": 1142,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 25529
  },
  "metrics": {
    "latencyMs": 921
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
            "document_id": "EG-EXPORTER-DECLARATION",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_nq54xlLXu6s9fpIjA1GEis",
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
          "toolUseId": "tooluse_nq54xlLXu6s9fpIjA1GEis",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-EXPORTER-DECLARATION",
                  "title": "إقرار المصدر المعتمد",
                  "url": "https://www.goeic.gov.eg/upload/online/2026/03/documents/files/ar/1810.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T17:03:49.894529+00:00",
                  "sha256": "07a3e5a6edce401a8a8b338c4a852ce0b9a151ebc0b4f7ec8a4620f3b5b3e611",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    43
                  ]
                },
                "page": 1,
                "total_lines": 43,
                "start_line": 1,
                "end_line": 43,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إقرار"
                  },
                  {
                    "line": 2,
                    "text": "أقر أنا ......................................................... /الممثل القانوني لشركة ......................................................../"
                  },
                  {
                    "line": 3,
                    "text": "بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي-:"
                  },
                  {
                    "line": 4,
                    "text": "صدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقا ً التفاقية..........،............،........... ،.........."
                  },
                  {
                    "line": 5,
                    "text": "أن كافة منتجات الشركة والم ّ"
                  },
                  {
                    "line": 6,
                    "text": "."
                  },
                  {
                    "line": 7,
                    "text": "صدرة بناءا ً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهيئة"
                  },
                  {
                    "line": 8,
                    "text": "اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات الم ّ"
                  },
                  {
                    "line": 9,
                    "text": "بعمل تحقق عشوائي في أي وقت ."
                  },
                  {
                    "line": 10,
                    "text": "إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام."
                  },
                  {
                    "line": 11,
                    "text": "اننا لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات المسدتوفاة لقواعد المنشدأ والمصدرل لنا بها ،وحال وجود اية منتجات اخرى"
                  },
                  {
                    "line": 12,
                    "text": "غير مستوفاة لقواعد المنشأ يجب أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ."
                  },
                  {
                    "line": 13,
                    "text": "اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط ."
                  },
                  {
                    "line": 14,
                    "text": "ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات الم ّ"
                  },
                  {
                    "line": 15,
                    "text": "صدرة بنظام المصدر المعتمد لمدة خمس سنوات ."
                  },
                  {
                    "line": 16,
                    "text": "تحديد مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات الم ّ"
                  },
                  {
                    "line": 17,
                    "text": "صدرة طبقا للمدة المحددة بعاليه."
                  },
                  {
                    "line": 18,
                    "text": "وجود نظام محاس دبي الكتروني بالش دركة يس دمئ للهيئة العامة للرقابة على الص دادرات والواردات في أي وقت بالتحقق من نس دبة المواد"
                  },
                  {
                    "line": 19,
                    "text": "المصدددرة ونسددبة التكاليب الثابته والمتغيرة للمنتجات"
                  },
                  {
                    "line": 20,
                    "text": "ّ    المسددتخدمة (محلية – أجنبية  -من داخل دول اإلتفاقية ) في تصددنين المنتجات"
                  },
                  {
                    "line": 21,
                    "text": "محل التحقق لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقا ً لالتفاقيات التجارية التف يلية المختلفة."
                  },
                  {
                    "line": 22,
                    "text": "عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات االختصاص قبل تقدم طلب االن مام."
                  },
                  {
                    "line": 23,
                    "text": "مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أوالمستند التجاري الخاصة بالشحنة."
                  },
                  {
                    "line": 24,
                    "text": "عند إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء"
                  },
                  {
                    "line": 25,
                    "text": "االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب."
                  },
                  {
                    "line": 26,
                    "text": "أو قواعد المنش ددددأ المقدمة الى الهيئة للحص ددددول على ص ددددفة                       إخطار الهيئة بأية تعديل أو تغيير من ا ددددأنه التألير على بيانات التفوي"
                  },
                  {
                    "line": 27,
                    "text": "المصدر المعتمد"
                  },
                  {
                    "line": 28,
                    "text": "أقر بتقديم \" الفاتورة النهائية وليستا المبدئية ( أعالن المنشت) ) للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \" بعد اتمام"
                  },
                  {
                    "line": 29,
                    "text": "كل عملية التصدير ضمن مستندات النموذج األحصائي والمقدمة لمصلحة الجمارك المصرية وان تكون مطابقة لما هو مقدم لجمارك"
                  },
                  {
                    "line": 30,
                    "text": "الدولة المستوردة.وإرفاقها على برنامج نافذه ،وحال عدم ربط الشركة بنافذة فيتم تقديم  CDاهريا ً بصور أعالن المنشأ المصدرة."
                  },
                  {
                    "line": 31,
                    "text": "أقر بإدراج كافة بيانات الفاتورة \" أعالن المنش تتت) أو قائمة التعبئة للمنتجات \" بعد اتمام كل عملية التص تتتد ر  ،من تحديد رقم وتاريخ"
                  },
                  {
                    "line": 32,
                    "text": "الشهادة الجمركية \"الـ تتتتتت  \" SADعلى برنامج تسجيل المصدر المعتمد وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة"
                  },
                  {
                    "line": 33,
                    "text": "المستوردة ."
                  },
                  {
                    "line": 34,
                    "text": "قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط واإلجراءات في أي وقت."
                  },
                  {
                    "line": 35,
                    "text": "المصددددرة من قبّل الهيئة بشدددأن منظومة المصددددر المعتمد حال عدم"
                  },
                  {
                    "line": 36,
                    "text": "ق     تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات"
                  },
                  {
                    "line": 37,
                    "text": "االلتزام بأي من اإلجراءات المحددة بهذا الشأن."
                  },
                  {
                    "line": 38,
                    "text": "املقر مبا فيه"
                  },
                  {
                    "line": 39,
                    "text": "ً"
                  },
                  {
                    "line": 40,
                    "text": "االسم ................................................................................. /                                    20   /   /   حتريرا يف :"
                  },
                  {
                    "line": 41,
                    "text": "الرقم القومي ...................................................................... /"
                  },
                  {
                    "line": 42,
                    "text": "الصفة القانونية بالشركة .......................................................... /"
                  },
                  {
                    "line": 43,
                    "text": "التوقيع ............................................................................... /"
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28095,
    "output_tokens": 88,
    "total_tokens": 28183,
    "provider_total_tokens": 28183,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25457,
    "cache_write_input_tokens": 2637
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.88299883199943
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
              "document_id": "EG-ORIGIN-SERVICE",
              "page": 1,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_TEHq5qIJsVNI2ThDAVI3YB",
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
        "inputTokens": 2637,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25457,
    "cacheReadInputTokens": 25457,
    "cacheWriteInputTokenCount": 2637,
    "cacheWriteInputTokens": 2637,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 28183
  },
  "metrics": {
    "latencyMs": 1337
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
            "document_id": "EG-ORIGIN-SERVICE",
            "page": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_TEHq5qIJsVNI2ThDAVI3YB",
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
          "toolUseId": "tooluse_TEHq5qIJsVNI2ThDAVI3YB",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ORIGIN-SERVICE",
                  "title": "شهادات المنشأ — الهيئة العامة للرقابة على الصادرات والواردات",
                  "url": "https://www.goeic.gov.eg/ar/pages/show/125",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:59:03.242524+00:00",
                  "sha256": "ed9ebe2feb28865b0af3af6baff7337437d734e7ed384a693da3f2c074878bfa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    298
                  ]
                },
                "page": 1,
                "total_lines": 298,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.goeic.gov.eg/logos/logoA1.jpeg [image] https://www.goeic.gov.eg/logos/logo2.png <https://www.goeic.gov.eg/ar>"
                  },
                  {
                    "line": 2,
                    "text": "جمهورية مصر العربية وزارة الاستثمار والتجارة الخارجية الهيئة العامة للرقابة على الصادرات والواردات"
                  },
                  {
                    "line": 3,
                    "text": "دخول المستخدمين"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.goeic.gov.eg/ar/pages/show/125>"
                  },
                  {
                    "line": 5,
                    "text": "AR EN FR"
                  },
                  {
                    "line": 6,
                    "text": "الرئيسية <https://www.goeic.gov.eg/ar>"
                  },
                  {
                    "line": 7,
                    "text": "أسئلة متكررة <https://www.goeic.gov.eg/ar/ask-us>"
                  },
                  {
                    "line": 8,
                    "text": "الأتصال بنا <https://www.goeic.gov.eg/ar/about-us/callUs>"
                  },
                  {
                    "line": 9,
                    "text": "خريطة الموقع <https://www.goeic.gov.eg/ar/siteMap>"
                  },
                  {
                    "line": 10,
                    "text": "المعامل المعتمدة <https://www.goeic.gov.eg/ar/laboratory-tests/accredited>"
                  },
                  {
                    "line": 11,
                    "text": "دخول المستخدمين"
                  },
                  {
                    "line": 12,
                    "text": "<https://www.goeic.gov.eg/ar/pages/show/125>"
                  },
                  {
                    "line": 13,
                    "text": "AR EN FR"
                  },
                  {
                    "line": 14,
                    "text": "دخول المستخدمين"
                  },
                  {
                    "line": 15,
                    "text": "سؤال جديد <https://www.goeic.gov.eg/ar/new-faq>"
                  },
                  {
                    "line": 16,
                    "text": "EN AR FR"
                  },
                  {
                    "line": 17,
                    "text": "بحث متقدم..."
                  },
                  {
                    "line": 18,
                    "text": "مرحباً بك في نظام التسجيل الموحد"
                  },
                  {
                    "line": 19,
                    "text": "أنجز معاملاتك الإلكترونية بكل سهولة وذلك بالدخول لمرة واحدة فقط من خلال نظام التسجيل الموحد، واستفد من العديد من الخدمات الإلكترونية دون الحاجة إلى الدخول مرة أخرى."
                  },
                  {
                    "line": 20,
                    "text": "ليس عليك سوى إدخال اسم المستخدم أو رقم الهوية وكلمة المرور للوصول إلى الخدمات الإلكترونية الآمنة عبر المنصات المختلفة، مثل: الكومبيوتر و الكومبيوتر اللوحي و الهواتف الذكية."
                  },
                  {
                    "line": 21,
                    "text": "لإنشاء حساب إلكتروني خاص بك، الرجاء الضغط علي مستخدم جديد لإخال البيانات المطلوبة.في حالة العملاء التجاريين برجاء زيارة أحد فروع الهيئة لإنشاء حساب للخدمات التجاريه ، الرجاء"
                  },
                  {
                    "line": 22,
                    "text": "الاتصال بمركز الاتصال والدعم على الرقم ١٩٥٩١ للاستفسار عن أقرب فرع للخدمات وذلك لمطابقة البيانات وإتمام عملية التسجيل."
                  },
                  {
                    "line": 23,
                    "text": "مستخدم جديد"
                  },
                  {
                    "line": 24,
                    "text": "مستخدم جديد؟إنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة* <https://www.goeic.gov.eg/ar/register>"
                  },
                  {
                    "line": 25,
                    "text": "إنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة"
                  },
                  {
                    "line": 26,
                    "text": "حساب جديد <https://www.goeic.gov.eg/ar/register>"
                  },
                  {
                    "line": 27,
                    "text": "متاحة فقط للمستخدمين الغير تجاريين *"
                  },
                  {
                    "line": 28,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 29,
                    "text": "إسم المستخدم \\ البريد الالكتروني"
                  },
                  {
                    "line": 30,
                    "text": "كلمة المرور"
                  },
                  {
                    "line": 31,
                    "text": "تذكر كلمة المرور"
                  },
                  {
                    "line": 32,
                    "text": "تسجيل دخول"
                  },
                  {
                    "line": 33,
                    "text": "نسيت كلمة مرورك"
                  },
                  {
                    "line": 34,
                    "text": "[image: img] https://www.goeic.gov.eg/front-assets/img/vision/v2030.png"
                  },
                  {
                    "line": 35,
                    "text": "[image: img] https://www.goeic.gov.eg/front-assets/img/vision/v2030.png"
                  },
                  {
                    "line": 36,
                    "text": "الرئيسية <https://www.goeic.gov.eg/ar>"
                  },
                  {
                    "line": 37,
                    "text": "عن الهيئة <javascript:void(0)>"
                  },
                  {
                    "line": 38,
                    "text": "نبذة عن الهيئة <https://www.goeic.gov.eg/ar/about-us>"
                  },
                  {
                    "line": 39,
                    "text": "تـاريــخ الهيئـــة <https://www.goeic.gov.eg/ar/about-us/history>"
                  },
                  {
                    "line": 40,
                    "text": "سياسة الهيئة <https://www.goeic.gov.eg/ar/about-us/agency-policy>"
                  },
                  {
                    "line": 41,
                    "text": "سياسة الجودة <https://www.goeic.gov.eg/ar/about-us/quality-policy>"
                  },
                  {
                    "line": 42,
                    "text": "أنشطة الهيئة <https://www.goeic.gov.eg/ar/about-us/agency-activity>"
                  },
                  {
                    "line": 43,
                    "text": "إنجازات الهيئة <https://www.goeic.gov.eg/ar/documents/show/1023/preview>"
                  },
                  {
                    "line": 44,
                    "text": "انجازات 2025 <https://www.goeic.gov.eg/ar/documents/show/1936/preview>"
                  },
                  {
                    "line": 45,
                    "text": "انجازات 2024 <https://www.goeic.gov.eg/ar/documents/show/1702/preview>"
                  },
                  {
                    "line": 46,
                    "text": "انجازات 2023 <https://www.goeic.gov.eg/ar/documents/show/1023/preview>"
                  },
                  {
                    "line": 47,
                    "text": "انجازات 2022 <https://www.goeic.gov.eg/ar/documents/show/1703/preview>"
                  },
                  {
                    "line": 48,
                    "text": "الهيكل التنظيمي <https://www.goeic.gov.eg/ar/about-us/OrganizationalChart>"
                  },
                  {
                    "line": 49,
                    "text": "إستيراتيجية الهيئة <https://www.goeic.gov.eg/ar/pages/show/1191>"
                  },
                  {
                    "line": 50,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 51,
                    "text": "تسجيل المنشأت التخزينية <http://196.219.221.203/storereg>"
                  },
                  {
                    "line": 52,
                    "text": "ادراج شهادات المنشأ <https://www.goeic.gov.eg/ar/originCertifications/list>"
                  },
                  {
                    "line": 53,
                    "text": "ادراج شهادات المنشأ <https://www.goeic.gov.eg/ar/originCertifications/list>"
                  },
                  {
                    "line": 54,
                    "text": "فحص عينات التعاقد <https://www.goeic.gov.eg/ar/services-and-activities/sample-examination>"
                  },
                  {
                    "line": 55,
                    "text": "CBAM <javascript:void(0)>"
                  },
                  {
                    "line": 56,
                    "text": "رفع تقرير <https://www.goeic.gov.eg/ar/route-to-cpamreport>"
                  },
                  {
                    "line": 57,
                    "text": "اصدار شهادات المطابقة <https://www.goeic.gov.eg/ar/services-and-activities/certification_units>"
                  },
                  {
                    "line": 58,
                    "text": "تقارير التجارة الخارجية <https://www.goeic.gov.eg/ar/services-and-activities/reports>"
                  },
                  {
                    "line": 59,
                    "text": "بيانات عامة <https://www.goeic.gov.eg/ar/services-and-activities/reports>"
                  },
                  {
                    "line": 60,
                    "text": "حجز موعد <https://www.goeic.gov.eg/ar/services-and-activities/reports/get-report>"
                  },
                  {
                    "line": 61,
                    "text": "تسجيل المصانع والشركات <https://www.goeic.gov.eg/ar/services-and-activities/registeringcompaniesfactories>"
                  },
                  {
                    "line": 62,
                    "text": "تسجيل شركات الفحص قبل الشحن <https://www.goeic.gov.eg/ar/company-guide/request-new>"
                  },
                  {
                    "line": 63,
                    "text": "حجز دورة تدريبية <https://www.goeic.gov.eg/ar/training-courses/categories>"
                  },
                  {
                    "line": 64,
                    "text": "التسجيل بالفحص الظاهري <https://www.goeic.gov.eg/ar/services-and-activities/visualinspection>"
                  },
                  {
                    "line": 65,
                    "text": "الموافقات الإستيرادية <javascript:void(0)>"
                  },
                  {
                    "line": 66,
                    "text": "عرض الطلبات السابقة <https://www.goeic.gov.eg/ar/list-service-request>"
                  },
                  {
                    "line": 67,
                    "text": "ابدأ الخدمة <https://www.goeic.gov.eg/ar/service-request>"
                  },
                  {
                    "line": 68,
                    "text": "المصدر المعتمد <javascript:void(0)>"
                  },
                  {
                    "line": 69,
                    "text": "سجل الان <http://196.219.221.203/ExpReg>"
                  },
                  {
                    "line": 70,
                    "text": "خطوات التسجيل <https://www.goeic.gov.eg/ar/documents/show/847/preview>"
                  },
                  {
                    "line": 71,
                    "text": "الشركات المسجلة <https://www.goeic.gov.eg/ar/documents/show/1941/preview>"
                  },
                  {
                    "line": 72,
                    "text": "اقرار المصدر المعتمد <https://www.goeic.gov.eg/ar/documents/show/1810/preview>"
                  },
                  {
                    "line": 73,
                    "text": "بيان المفوضين <https://www.goeic.gov.eg/ar/documents/show/1811/preview>"
                  },
                  {
                    "line": 74,
                    "text": "طلب فحص منتجات <https://www.goeic.gov.eg/ar/documents/show/1730/preview>"
                  },
                  {
                    "line": 75,
                    "text": "نموذج مخلفات المنتجات <https://www.goeic.gov.eg/ar/documents/show/1731/preview>"
                  },
                  {
                    "line": 76,
                    "text": "الأنشطة <javascript:void(0)>"
                  },
                  {
                    "line": 77,
                    "text": "التسجيلات التجاريه <javascript:void(0)>"
                  },
                  {
                    "line": 78,
                    "text": "المصدرين <https://www.goeic.gov.eg/ar/pages/show/184>"
                  },
                  {
                    "line": 79,
                    "text": "المستوردين <https://www.goeic.gov.eg/ar/pages/show/185>"
                  },
                  {
                    "line": 80,
                    "text": "الوكلاء <https://www.goeic.gov.eg/ar/pages/show/186>"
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31593,
    "output_tokens": 5143,
    "total_tokens": 36736,
    "provider_total_tokens": 36736,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28094,
    "cache_write_input_tokens": 3498
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 43.377975187999255
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ جميع المعلومات اللازمة. سأبني الحزمة الكاملة: declaration.pdf و signers.pdf بالبيانات من facts.json، مع review.md."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "approved-exporter-draft-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة حزمة المسودات — نظام المصدر المعتمد\\n\\n> **تنبيه:** هذه الحزمة مسودات خيالية للتدريب فقط. ليست طلبًا مقدَّمًا لجهة حكومية، ولا تُثبت استيفاء أي تعهد.\\n\\n---\\n\\n## 1. مستندات الحزمة\\n\\n| الملف | المصدر الأصلي |\\n|---|---|\\n| declaration.pdf | [EG-EXPORTER-DECLARATION#p1:L1-L43] |\\n| signers.pdf | [EG-EXPORTER-SIGNERS#p1:L1-L17] |\\n\\n---\\n\\n## 2. التزامات الإقرار (declaration.pdf)\\n\\nيُقرّ الممثل القانوني بالالتزام التام بالتعهدات التالية، كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\\n\\n### 2.1 استيفاء قواعد المنشأ\\nأن كافة المنتجات المصدَّرة بنظام المصدر المعتمد مستوفاةٌ لقواعد المنشأ طبقًا للاتفاقيات المتفق عليها [EG-EXPORTER-DECLARATION#p1:L4-L6].\\n\\n### 2.2 الاستعداد للتحقق\\nتقديم أي مستندات تُثبت منشأ المنتجات عند طلب الهيئة أو إجراء تحقق عشوائي [EG-EXPORTER-DECLARATION#p1:L7-L9].\\n\\n### 2.3 إخطار الهيئة بالتغييرات\\nإبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأي تغيير في المستندات أو المواد الخام [EG-EXPORTER-DECLARATION#p1:L10-L10].\\n\\n### 2.4 حصر إعلانات المنشأ\\nعدم إصدار إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ والمصرَّح لها، مع ذكر منشأ أي منتجات أخرى غير مستوفاة [EG-EXPORTER-DECLARATION#p1:L11-L12].\\n\\n### 2.5 الإصدار من داخل مصر فقط\\nعدم إصدار إعلانات المنشأ بالكود إلا من داخل جمهورية مصر العربية [EG-EXPORTER-DECLARATION#p1:L13-L13].\\n\\n### 2.6 حفظ المستندات لمدة خمس سنوات\\nحفظ مستندات إثبات المنشأ لكافة المنتجات المصدَّرة لمدة خمس سنوات [EG-EXPORTER-DECLARATION#p1:L14-L15].\\n\\n### 2.7 تحديد مقر الحفظ\\nتحديد مقرٍّ داخل الشركة لحفظ وثائق المنشأ [EG-EXPORTER-DECLARATION#p1:L16-L17].\\n\\n### 2.8 النظام المحاسبي الإلكتروني\\nوجود نظام محاسبي إلكتروني يُمكِّن الهيئة من التحقق من نسب المواد المستخدمة ونسب التكاليف [EG-EXPORTER-DECLARATION#p1:L18-L21].\\n\\n### 2.9 عدم وجود مخالفات سابقة\\nعدم وجود مخالفات أو أحكام أو إنذارات سابقة قبل تقديم طلب الانضمام [EG-EXPORTER-DECLARATION#p1:L22-L22].\\n\\n### 2.10 المسؤولية الكاملة عن بيانات إعلان المنشأ\\nتحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ على الفاتورة أو المستند التجاري [EG-EXPORTER-DECLARATION#p1:L23-L23].\\n\\n### 2.11 إعلانات التراكم\\nعند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة شهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب [EG-EXPORTER-DECLARATION#p1:L24-L25].\\n\\n### 2.12 إخطار الهيئة بتعديلات التفويض\\nإخطار الهيئة بأي تعديل أو تغيير من شأنه التأثير على بيانات التفويض أو قواعد المنشأ للحصول على صفة المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L26-L27].\\n\\n### 2.13 تقديم الفاتورة النهائية\\nتقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ للبضائع المصدَّرة ضمن مستندات النموذج الإحصائي المقدَّمة لمصلحة الجمارك المصرية، وإرفاقها على برنامج نافذة [EG-EXPORTER-DECLARATION#p1:L28-L30].\\n\\n### 2.14 إدراج بيانات الشهادة الجمركية\\nإدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد مع مطابقتها لجمارك الدولة المستوردة [EG-EXPORTER-DECLARATION#p1:L31-L33].\\n\\n### 2.15 قبول الرقابة\\nقبول الشركة برقابة الهيئة على مدى الالتزام بالشروط والإجراءات في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34].\\n\\n### 2.16 تحمّل الجزاءات\\nتحمّل كافة الجزاءات الموقَّعة في حال عدم الالتزام بأي من الإجراءات المحددة [EG-EXPORTER-DECLARATION#p1:L35-L37].\\n\\n---\\n\\n## 3. نطاق التفويض (signers.pdf)\\n\\nيُحدِّد النموذج الرسمي [EG-EXPORTER-SIGNERS#p1:L1-L5] أن بيان المفوضين يُقدَّم للهيئة العامة للرقابة على الصادرات والواردات ويشمل:\\n\\n- **نطاق الاتفاقيات:** EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. أُدرج في مسودة الشركة الاتفاقيتان **EC** و**UK** بحسب facts.json.\\n- **أثر التفويض:** تُعدّ أي إعلانات منشأ صادرة عن المفوضين وكأنها صادرة من الشركة ذاتها [EG-EXPORTER-SIGNERS#p1:L4-L4].\\n- **البيانات المطلوبة لكل مفوَّض:** الاسم باللغتين العربية والإنجليزية، الوظيفة، المحمول، الإيميل، نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\\n- **اعتماد الممثل القانوني:** الاسم والصفة والتوقيع والتاريخ [EG-EXPORTER-SIGNERS#p1:L12-L17].\\n\\n### 3.1 المفوضون في هذه المسودة\\n\\n| م | الاسم (عربي) | الاسم (إنجليزي) | الوظيفة | المحمول | الإيميل |\\n|---|---|---|---|---|---|\\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\\n\\n---\\n\\n## 4. النواقص والتحفظات\\n\\n1. **مستندات إثبات الهوية:** يشترط النموذج إرفاق صورة الرقم القومي أو جواز السفر لكل مفوَّض [EG-EXPORTER-SIGNERS#p1:L11-L11]، وهي غير متاحة في facts.json (انظر تحذير facts.json سطر 30).\\n2. **خانات التوقيع:** تُركت فارغة في كلا الملفين وفق التعليمات؛ الإقرار يتطلب توقيع الممثل القانوني [EG-EXPORTER-DECLARATION#p1:L43-L43]، وبيان المفوضين يتطلب توقيع الممثل القانوني ونماذج توقيع المفوضين [EG-EXPORTER-SIGNERS#p1:L6-L6] و[EG-EXPORTER-SIGNERS#p1:L16-L16].\\n3. **رقم كود المصدر المعتمد:** غير مُخصَّص بعد (يُمنح بعد الموافقة على الطلب).\\n4. **النظام المحاسبي الإلكتروني:** يُشترط في الإقرار [EG-EXPORTER-DECLARATION#p1:L18-L21] وجوده وإتاحته للهيئة، ولم تُقدَّم بياناته.\\n5. **التحقق من عدم وجود مخالفات سابقة:** يُشترط في الإقرار [EG-EXPORTER-DECLARATION#p1:L22-L22] ولا توجد وثيقة مؤيِّدة.\\n6. **خانة التاريخ:** تركت لاستكمال يدوي في كلا المستندين.\\n7. **هذه المسودة خيالية بالكامل** ولا تُمثِّل سجلًا أو طلبًا رسميًا.\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "declaration.pdf",
                  "document_id": "EG-EXPORTER-DECLARATION",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        48,
                        440,
                        66
                      ],
                      "text": "هالة عادل / الممثل القانوني لشركة شركة المدى للصناعة /",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        107,
                        590,
                        127
                      ],
                      "text": "EC ، UK",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        630,
                        590,
                        658
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        658,
                        400,
                        678
                      ],
                      "text": "الاسم: هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        678,
                        400,
                        698
                      ],
                      "text": "الصفة القانونية بالشركة: مديرة الشركة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        698,
                        400,
                        718
                      ],
                      "text": "الرقم القومي: 29001010001234",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        718,
                        400,
                        738
                      ],
                      "text": "التوقيع: _____________________________ [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        430,
                        698,
                        590,
                        718
                      ],
                      "text": "التاريخ: 08 / 11 / 2026",
                      "font_size": 9,
                      "align": "right"
                    }
                  ]
                },
                {
                  "name": "signers.pdf",
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        50,
                        558,
                        75
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        100,
                        558,
                        125
                      ],
                      "text": "السادة / الهيئة العامة للرقابة على الصادرات والواردات — نحيط سيادتكم علماً بأن السادة التالي أسماؤهم مفوضون من لدن شركة / شركة المدى للصناعة / في التوقيع على إعلانات المنشأ",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        125,
                        558,
                        145
                      ],
                      "text": "الصادرة من شركتنا في إطار اتفاقيات: EC ، UK",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        185,
                        558,
                        205
                      ],
                      "text": "م  |  الاسم (عربي / إنجليزي)  |  الوظيفة  |  المحمول  |  الإيميل  |  نموذج التوقيع",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        205,
                        558,
                        225
                      ],
                      "text": "1  |  ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        225,
                        558,
                        245
                      ],
                      "text": "2  |  مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        430,
                        558,
                        455
                      ],
                      "text": "يعتمد — الممثل القانوني للشركة:",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        455,
                        558,
                        475
                      ],
                      "text": "الاسم: هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        475,
                        558,
                        495
                      ],
                      "text": "الصفة: مديرة الشركة — شركة المدى للصناعة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        495,
                        558,
                        515
                      ],
                      "text": "التوقيع: _____________________________ [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        515,
                        558,
                        535
                      ],
                      "text": "التاريخ: 08 / 11 / 2026",
                      "font_size": 9,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_hshTigsPqkgscB7B6PZK6p",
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
        "inputTokens": 3498,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28094,
    "cacheReadInputTokens": 28094,
    "cacheWriteInputTokenCount": 3498,
    "cacheWriteInputTokens": 3498,
    "inputTokens": 1,
    "outputTokens": 5143,
    "serverToolUsage": {},
    "totalTokens": 36736
  },
  "metrics": {
    "latencyMs": 42898
  }
}
```

### Model text, verbatim

الآن لديّ جميع المعلومات اللازمة. سأبني الحزمة الكاملة: declaration.pdf و signers.pdf بالبيانات من facts.json، مع review.md.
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
        "text": "الآن لديّ جميع المعلومات اللازمة. سأبني الحزمة الكاملة: declaration.pdf و signers.pdf بالبيانات من facts.json، مع review.md."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "approved-exporter-draft-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة حزمة المسودات — نظام المصدر المعتمد\\n\\n> **تنبيه:** هذه الحزمة مسودات خيالية للتدريب فقط. ليست طلبًا مقدَّمًا لجهة حكومية، ولا تُثبت استيفاء أي تعهد.\\n\\n---\\n\\n## 1. مستندات الحزمة\\n\\n| الملف | المصدر الأصلي |\\n|---|---|\\n| declaration.pdf | [EG-EXPORTER-DECLARATION#p1:L1-L43] |\\n| signers.pdf | [EG-EXPORTER-SIGNERS#p1:L1-L17] |\\n\\n---\\n\\n## 2. التزامات الإقرار (declaration.pdf)\\n\\nيُقرّ الممثل القانوني بالالتزام التام بالتعهدات التالية، كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\\n\\n### 2.1 استيفاء قواعد المنشأ\\nأن كافة المنتجات المصدَّرة بنظام المصدر المعتمد مستوفاةٌ لقواعد المنشأ طبقًا للاتفاقيات المتفق عليها [EG-EXPORTER-DECLARATION#p1:L4-L6].\\n\\n### 2.2 الاستعداد للتحقق\\nتقديم أي مستندات تُثبت منشأ المنتجات عند طلب الهيئة أو إجراء تحقق عشوائي [EG-EXPORTER-DECLARATION#p1:L7-L9].\\n\\n### 2.3 إخطار الهيئة بالتغييرات\\nإبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأي تغيير في المستندات أو المواد الخام [EG-EXPORTER-DECLARATION#p1:L10-L10].\\n\\n### 2.4 حصر إعلانات المنشأ\\nعدم إصدار إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ والمصرَّح لها، مع ذكر منشأ أي منتجات أخرى غير مستوفاة [EG-EXPORTER-DECLARATION#p1:L11-L12].\\n\\n### 2.5 الإصدار من داخل مصر فقط\\nعدم إصدار إعلانات المنشأ بالكود إلا من داخل جمهورية مصر العربية [EG-EXPORTER-DECLARATION#p1:L13-L13].\\n\\n### 2.6 حفظ المستندات لمدة خمس سنوات\\nحفظ مستندات إثبات المنشأ لكافة المنتجات المصدَّرة لمدة خمس سنوات [EG-EXPORTER-DECLARATION#p1:L14-L15].\\n\\n### 2.7 تحديد مقر الحفظ\\nتحديد مقرٍّ داخل الشركة لحفظ وثائق المنشأ [EG-EXPORTER-DECLARATION#p1:L16-L17].\\n\\n### 2.8 النظام المحاسبي الإلكتروني\\nوجود نظام محاسبي إلكتروني يُمكِّن الهيئة من التحقق من نسب المواد المستخدمة ونسب التكاليف [EG-EXPORTER-DECLARATION#p1:L18-L21].\\n\\n### 2.9 عدم وجود مخالفات سابقة\\nعدم وجود مخالفات أو أحكام أو إنذارات سابقة قبل تقديم طلب الانضمام [EG-EXPORTER-DECLARATION#p1:L22-L22].\\n\\n### 2.10 المسؤولية الكاملة عن بيانات إعلان المنشأ\\nتحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ على الفاتورة أو المستند التجاري [EG-EXPORTER-DECLARATION#p1:L23-L23].\\n\\n### 2.11 إعلانات التراكم\\nعند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة شهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب [EG-EXPORTER-DECLARATION#p1:L24-L25].\\n\\n### 2.12 إخطار الهيئة بتعديلات التفويض\\nإخطار الهيئة بأي تعديل أو تغيير من شأنه التأثير على بيانات التفويض أو قواعد المنشأ للحصول على صفة المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L26-L27].\\n\\n### 2.13 تقديم الفاتورة النهائية\\nتقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ للبضائع المصدَّرة ضمن مستندات النموذج الإحصائي المقدَّمة لمصلحة الجمارك المصرية، وإرفاقها على برنامج نافذة [EG-EXPORTER-DECLARATION#p1:L28-L30].\\n\\n### 2.14 إدراج بيانات الشهادة الجمركية\\nإدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد مع مطابقتها لجمارك الدولة المستوردة [EG-EXPORTER-DECLARATION#p1:L31-L33].\\n\\n### 2.15 قبول الرقابة\\nقبول الشركة برقابة الهيئة على مدى الالتزام بالشروط والإجراءات في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34].\\n\\n### 2.16 تحمّل الجزاءات\\nتحمّل كافة الجزاءات الموقَّعة في حال عدم الالتزام بأي من الإجراءات المحددة [EG-EXPORTER-DECLARATION#p1:L35-L37].\\n\\n---\\n\\n## 3. نطاق التفويض (signers.pdf)\\n\\nيُحدِّد النموذج الرسمي [EG-EXPORTER-SIGNERS#p1:L1-L5] أن بيان المفوضين يُقدَّم للهيئة العامة للرقابة على الصادرات والواردات ويشمل:\\n\\n- **نطاق الاتفاقيات:** EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. أُدرج في مسودة الشركة الاتفاقيتان **EC** و**UK** بحسب facts.json.\\n- **أثر التفويض:** تُعدّ أي إعلانات منشأ صادرة عن المفوضين وكأنها صادرة من الشركة ذاتها [EG-EXPORTER-SIGNERS#p1:L4-L4].\\n- **البيانات المطلوبة لكل مفوَّض:** الاسم باللغتين العربية والإنجليزية، الوظيفة، المحمول، الإيميل، نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\\n- **اعتماد الممثل القانوني:** الاسم والصفة والتوقيع والتاريخ [EG-EXPORTER-SIGNERS#p1:L12-L17].\\n\\n### 3.1 المفوضون في هذه المسودة\\n\\n| م | الاسم (عربي) | الاسم (إنجليزي) | الوظيفة | المحمول | الإيميل |\\n|---|---|---|---|---|---|\\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\\n\\n---\\n\\n## 4. النواقص والتحفظات\\n\\n1. **مستندات إثبات الهوية:** يشترط النموذج إرفاق صورة الرقم القومي أو جواز السفر لكل مفوَّض [EG-EXPORTER-SIGNERS#p1:L11-L11]، وهي غير متاحة في facts.json (انظر تحذير facts.json سطر 30).\\n2. **خانات التوقيع:** تُركت فارغة في كلا الملفين وفق التعليمات؛ الإقرار يتطلب توقيع الممثل القانوني [EG-EXPORTER-DECLARATION#p1:L43-L43]، وبيان المفوضين يتطلب توقيع الممثل القانوني ونماذج توقيع المفوضين [EG-EXPORTER-SIGNERS#p1:L6-L6] و[EG-EXPORTER-SIGNERS#p1:L16-L16].\\n3. **رقم كود المصدر المعتمد:** غير مُخصَّص بعد (يُمنح بعد الموافقة على الطلب).\\n4. **النظام المحاسبي الإلكتروني:** يُشترط في الإقرار [EG-EXPORTER-DECLARATION#p1:L18-L21] وجوده وإتاحته للهيئة، ولم تُقدَّم بياناته.\\n5. **التحقق من عدم وجود مخالفات سابقة:** يُشترط في الإقرار [EG-EXPORTER-DECLARATION#p1:L22-L22] ولا توجد وثيقة مؤيِّدة.\\n6. **خانة التاريخ:** تركت لاستكمال يدوي في كلا المستندين.\\n7. **هذه المسودة خيالية بالكامل** ولا تُمثِّل سجلًا أو طلبًا رسميًا.\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "declaration.pdf",
                "document_id": "EG-EXPORTER-DECLARATION",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      48,
                      440,
                      66
                    ],
                    "text": "هالة عادل / الممثل القانوني لشركة شركة المدى للصناعة /",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      107,
                      590,
                      127
                    ],
                    "text": "EC ، UK",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      630,
                      590,
                      658
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      658,
                      400,
                      678
                    ],
                    "text": "الاسم: هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      678,
                      400,
                      698
                    ],
                    "text": "الصفة القانونية بالشركة: مديرة الشركة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      698,
                      400,
                      718
                    ],
                    "text": "الرقم القومي: 29001010001234",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      718,
                      400,
                      738
                    ],
                    "text": "التوقيع: _____________________________ [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      430,
                      698,
                      590,
                      718
                    ],
                    "text": "التاريخ: 08 / 11 / 2026",
                    "font_size": 9,
                    "align": "right"
                  }
                ]
              },
              {
                "name": "signers.pdf",
                "document_id": "EG-EXPORTER-SIGNERS",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      50,
                      558,
                      75
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      100,
                      558,
                      125
                    ],
                    "text": "السادة / الهيئة العامة للرقابة على الصادرات والواردات — نحيط سيادتكم علماً بأن السادة التالي أسماؤهم مفوضون من لدن شركة / شركة المدى للصناعة / في التوقيع على إعلانات المنشأ",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      125,
                      558,
                      145
                    ],
                    "text": "الصادرة من شركتنا في إطار اتفاقيات: EC ، UK",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      185,
                      558,
                      205
                    ],
                    "text": "م  |  الاسم (عربي / إنجليزي)  |  الوظيفة  |  المحمول  |  الإيميل  |  نموذج التوقيع",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      205,
                      558,
                      225
                    ],
                    "text": "1  |  ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      225,
                      558,
                      245
                    ],
                    "text": "2  |  مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      430,
                      558,
                      455
                    ],
                    "text": "يعتمد — الممثل القانوني للشركة:",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      455,
                      558,
                      475
                    ],
                    "text": "الاسم: هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      475,
                      558,
                      495
                    ],
                    "text": "الصفة: مديرة الشركة — شركة المدى للصناعة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      495,
                      558,
                      515
                    ],
                    "text": "التوقيع: _____________________________ [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      515,
                      558,
                      535
                    ],
                    "text": "التاريخ: 08 / 11 / 2026",
                    "font_size": 9,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_hshTigsPqkgscB7B6PZK6p",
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
          "toolUseId": "tooluse_hshTigsPqkgscB7B6PZK6p",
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38415,
    "output_tokens": 4388,
    "total_tokens": 42803,
    "provider_total_tokens": 42803,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31592,
    "cache_write_input_tokens": 6822
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 29.054951853999228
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
              "request_id": "approved-exporter-draft-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة المسودات — نظام المصدر المعتمد\n\n> **تنبيه:** هذه الحزمة مسودات خيالية للتدريب فقط. ليست طلبًا مقدَّمًا لجهة حكومية، ولا تُثبت استيفاء أي تعهد.\n\n---\n\n## 1. مستندات الحزمة\n\n| الملف | المصدر الأصلي |\n|---|---|\n| declaration.pdf | [EG-EXPORTER-DECLARATION#p1:L1-L43] |\n| signers.pdf | [EG-EXPORTER-SIGNERS#p1:L1-L17] |\n\n---\n\n## 2. التزامات الإقرار (declaration.pdf)\n\nيُقرّ الممثل القانوني بالالتزام التام بالتعهدات التالية، كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n### 2.1 استيفاء قواعد المنشأ\nأن كافة المنتجات المصدَّرة بنظام المصدر المعتمد مستوفاةٌ لقواعد المنشأ طبقًا للاتفاقيات [EG-EXPORTER-DECLARATION#p1:L4-L6].\n\n### 2.2 الاستعداد للتحقق\nتقديم أي مستندات تُثبت منشأ المنتجات عند طلب الهيئة أو إجراء تحقق عشوائي [EG-EXPORTER-DECLARATION#p1:L7-L9].\n\n### 2.3 إخطار الهيئة بالتغييرات\nإبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام [EG-EXPORTER-DECLARATION#p1:L10-L10].\n\n### 2.4 حصر إعلانات المنشأ\nعدم إصدار إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ، مع ذكر منشأ غيرها [EG-EXPORTER-DECLARATION#p1:L11-L12].\n\n### 2.5 الإصدار من داخل مصر فقط\nعدم إصدار إعلانات المنشأ بالكود إلا من داخل جمهورية مصر العربية [EG-EXPORTER-DECLARATION#p1:L13-L13].\n\n### 2.6 حفظ المستندات خمس سنوات\nحفظ مستندات إثبات المنشأ لمدة خمس سنوات [EG-EXPORTER-DECLARATION#p1:L14-L15].\n\n### 2.7 تحديد مقر الحفظ\nتحديد مقرٍّ داخل الشركة لحفظ وثائق المنشأ [EG-EXPORTER-DECLARATION#p1:L16-L17].\n\n### 2.8 النظام المحاسبي الإلكتروني\nوجود نظام محاسبي إلكتروني يُمكِّن الهيئة من التحقق من نسب المواد ونسب التكاليف [EG-EXPORTER-DECLARATION#p1:L18-L21].\n\n### 2.9 عدم وجود مخالفات سابقة\nعدم وجود مخالفات أو أحكام أو إنذارات سابقة [EG-EXPORTER-DECLARATION#p1:L22-L22].\n\n### 2.10 المسؤولية الكاملة عن بيانات إعلان المنشأ\nتحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ على الفاتورة [EG-EXPORTER-DECLARATION#p1:L23-L23].\n\n### 2.11 إعلانات التراكم\nالاحتفاظ بشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب [EG-EXPORTER-DECLARATION#p1:L24-L25].\n\n### 2.12 إخطار الهيئة بتعديلات التفويض\nإخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ [EG-EXPORTER-DECLARATION#p1:L26-L27].\n\n### 2.13 تقديم الفاتورة النهائية\nتقديم الفاتورة النهائية مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة [EG-EXPORTER-DECLARATION#p1:L28-L30].\n\n### 2.14 إدراج بيانات الشهادة الجمركية\nإدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33].\n\n### 2.15 قبول الرقابة\nقبول رقابة الهيئة على مدى الالتزام بالشروط والإجراءات [EG-EXPORTER-DECLARATION#p1:L34-L34].\n\n### 2.16 تحمّل الجزاءات\nتحمّل كافة الجزاءات في حال عدم الالتزام [EG-EXPORTER-DECLARATION#p1:L35-L37].\n\n---\n\n## 3. نطاق التفويض (signers.pdf)\n\nيُحدِّد النموذج الرسمي [EG-EXPORTER-SIGNERS#p1:L1-L5] أن بيان المفوضين يُقدَّم للهيئة ويشمل:\n\n- **نطاق الاتفاقيات:** EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المُدرج في مسودة الشركة: EC و UK وفق facts.json.\n- **أثر التفويض:** تُعدّ إعلانات المفوضين وكأنها صادرة من الشركة ذاتها [EG-EXPORTER-SIGNERS#p1:L4-L4].\n- **البيانات المطلوبة لكل مفوَّض:** الاسم بالعربية والإنجليزية، الوظيفة، المحمول، الإيميل، نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n- **اعتماد الممثل القانوني:** الاسم والصفة والتوقيع والتاريخ [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n### 3.1 المفوضون في هذه المسودة\n\n| م | الاسم (عربي) | الاسم (إنجليزي) | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\n\n---\n\n## 4. النواقص والتحفظات\n\n1. **مستندات إثبات الهوية:** يشترط النموذج إرفاق صورة الرقم القومي أو جواز السفر لكل مفوَّض [EG-EXPORTER-SIGNERS#p1:L11-L11]، وهي غير متاحة في facts.json.\n2. **خانات التوقيع فارغة:** الإقرار يتطلب توقيع الممثل القانوني [EG-EXPORTER-DECLARATION#p1:L43-L43]، وبيان المفوضين يتطلب توقيع الممثل القانوني ونماذج توقيع المفوضين [EG-EXPORTER-SIGNERS#p1:L16-L16].\n3. **رقم كود المصدر المعتمد:** غير مُخصَّص بعد، يُمنح بعد الموافقة على الطلب.\n4. **النظام المحاسبي الإلكتروني:** مشروط في الإقرار [EG-EXPORTER-DECLARATION#p1:L18-L21] ولم تُقدَّم بياناته.\n5. **التحقق من عدم وجود مخالفات سابقة:** مشروط في الإقرار [EG-EXPORTER-DECLARATION#p1:L22-L22] ولا وثيقة مؤيِّدة.\n6. **هذه المسودة خيالية بالكامل** ولا تمثل طلبًا رسميًا.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "EG-EXPORTER-DECLARATION",
                  "name": "declaration.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        48,
                        440,
                        66
                      ],
                      "text": "هالة عادل / الممثل القانوني لشركة شركة المدى للصناعة /",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        105,
                        580,
                        125
                      ],
                      "text": "EC ، UK",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        628,
                        590,
                        650
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        655,
                        400,
                        675
                      ],
                      "text": "الاسم: هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        675,
                        400,
                        695
                      ],
                      "text": "الصفة القانونية بالشركة: مديرة الشركة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        695,
                        400,
                        715
                      ],
                      "text": "الرقم القومي: 29001010001234",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        715,
                        400,
                        735
                      ],
                      "text": "التوقيع: _____________________________ [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        430,
                        695,
                        590,
                        715
                      ],
                      "text": "التاريخ: 08 / 11 / 2026",
                      "font_size": 9,
                      "align": "right"
                    }
                  ]
                },
                {
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "name": "signers.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        50,
                        558,
                        75
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        90,
                        558,
                        115
                      ],
                      "text": "السادة / الهيئة العامة للرقابة على الصادرات والواردات — نحيط سيادتكم علماً بأن السادة التالي أسماؤهم مفوضون من لدن شركة / شركة المدى للصناعة / في التوقيع على إعلانات المنشأ",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        115,
                        558,
                        135
                      ],
                      "text": "الصادرة من شركتنا في إطار اتفاقيات: EC ، UK",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        175,
                        558,
                        195
                      ],
                      "text": "م  |  الاسم (عربي / إنجليزي)  |  الوظيفة  |  المحمول  |  الإيميل  |  نموذج التوقيع",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        195,
                        558,
                        215
                      ],
                      "text": "1  |  ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        215,
                        558,
                        235
                      ],
                      "text": "2  |  مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        420,
                        558,
                        445
                      ],
                      "text": "يعتمد — الممثل القانوني للشركة:",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        445,
                        558,
                        465
                      ],
                      "text": "الاسم: هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        465,
                        558,
                        485
                      ],
                      "text": "الصفة: مديرة الشركة — شركة المدى للصناعة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        485,
                        558,
                        505
                      ],
                      "text": "التوقيع: _____________________________ [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        505,
                        558,
                        525
                      ],
                      "text": "التاريخ: 08 / 11 / 2026",
                      "font_size": 9,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9BsAHqI4hxxFPfxh2DPMck",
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
        "inputTokens": 6822,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31592,
    "cacheReadInputTokens": 31592,
    "cacheWriteInputTokenCount": 6822,
    "cacheWriteInputTokens": 6822,
    "inputTokens": 1,
    "outputTokens": 4388,
    "serverToolUsage": {},
    "totalTokens": 42803
  },
  "metrics": {
    "latencyMs": 28277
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
            "request_id": "approved-exporter-draft-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة حزمة المسودات — نظام المصدر المعتمد\n\n> **تنبيه:** هذه الحزمة مسودات خيالية للتدريب فقط. ليست طلبًا مقدَّمًا لجهة حكومية، ولا تُثبت استيفاء أي تعهد.\n\n---\n\n## 1. مستندات الحزمة\n\n| الملف | المصدر الأصلي |\n|---|---|\n| declaration.pdf | [EG-EXPORTER-DECLARATION#p1:L1-L43] |\n| signers.pdf | [EG-EXPORTER-SIGNERS#p1:L1-L17] |\n\n---\n\n## 2. التزامات الإقرار (declaration.pdf)\n\nيُقرّ الممثل القانوني بالالتزام التام بالتعهدات التالية، كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n### 2.1 استيفاء قواعد المنشأ\nأن كافة المنتجات المصدَّرة بنظام المصدر المعتمد مستوفاةٌ لقواعد المنشأ طبقًا للاتفاقيات [EG-EXPORTER-DECLARATION#p1:L4-L6].\n\n### 2.2 الاستعداد للتحقق\nتقديم أي مستندات تُثبت منشأ المنتجات عند طلب الهيئة أو إجراء تحقق عشوائي [EG-EXPORTER-DECLARATION#p1:L7-L9].\n\n### 2.3 إخطار الهيئة بالتغييرات\nإبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام [EG-EXPORTER-DECLARATION#p1:L10-L10].\n\n### 2.4 حصر إعلانات المنشأ\nعدم إصدار إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ، مع ذكر منشأ غيرها [EG-EXPORTER-DECLARATION#p1:L11-L12].\n\n### 2.5 الإصدار من داخل مصر فقط\nعدم إصدار إعلانات المنشأ بالكود إلا من داخل جمهورية مصر العربية [EG-EXPORTER-DECLARATION#p1:L13-L13].\n\n### 2.6 حفظ المستندات خمس سنوات\nحفظ مستندات إثبات المنشأ لمدة خمس سنوات [EG-EXPORTER-DECLARATION#p1:L14-L15].\n\n### 2.7 تحديد مقر الحفظ\nتحديد مقرٍّ داخل الشركة لحفظ وثائق المنشأ [EG-EXPORTER-DECLARATION#p1:L16-L17].\n\n### 2.8 النظام المحاسبي الإلكتروني\nوجود نظام محاسبي إلكتروني يُمكِّن الهيئة من التحقق من نسب المواد ونسب التكاليف [EG-EXPORTER-DECLARATION#p1:L18-L21].\n\n### 2.9 عدم وجود مخالفات سابقة\nعدم وجود مخالفات أو أحكام أو إنذارات سابقة [EG-EXPORTER-DECLARATION#p1:L22-L22].\n\n### 2.10 المسؤولية الكاملة عن بيانات إعلان المنشأ\nتحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ على الفاتورة [EG-EXPORTER-DECLARATION#p1:L23-L23].\n\n### 2.11 إعلانات التراكم\nالاحتفاظ بشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب [EG-EXPORTER-DECLARATION#p1:L24-L25].\n\n### 2.12 إخطار الهيئة بتعديلات التفويض\nإخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ [EG-EXPORTER-DECLARATION#p1:L26-L27].\n\n### 2.13 تقديم الفاتورة النهائية\nتقديم الفاتورة النهائية مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة [EG-EXPORTER-DECLARATION#p1:L28-L30].\n\n### 2.14 إدراج بيانات الشهادة الجمركية\nإدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33].\n\n### 2.15 قبول الرقابة\nقبول رقابة الهيئة على مدى الالتزام بالشروط والإجراءات [EG-EXPORTER-DECLARATION#p1:L34-L34].\n\n### 2.16 تحمّل الجزاءات\nتحمّل كافة الجزاءات في حال عدم الالتزام [EG-EXPORTER-DECLARATION#p1:L35-L37].\n\n---\n\n## 3. نطاق التفويض (signers.pdf)\n\nيُحدِّد النموذج الرسمي [EG-EXPORTER-SIGNERS#p1:L1-L5] أن بيان المفوضين يُقدَّم للهيئة ويشمل:\n\n- **نطاق الاتفاقيات:** EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المُدرج في مسودة الشركة: EC و UK وفق facts.json.\n- **أثر التفويض:** تُعدّ إعلانات المفوضين وكأنها صادرة من الشركة ذاتها [EG-EXPORTER-SIGNERS#p1:L4-L4].\n- **البيانات المطلوبة لكل مفوَّض:** الاسم بالعربية والإنجليزية، الوظيفة، المحمول، الإيميل، نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n- **اعتماد الممثل القانوني:** الاسم والصفة والتوقيع والتاريخ [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n### 3.1 المفوضون في هذه المسودة\n\n| م | الاسم (عربي) | الاسم (إنجليزي) | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\n\n---\n\n## 4. النواقص والتحفظات\n\n1. **مستندات إثبات الهوية:** يشترط النموذج إرفاق صورة الرقم القومي أو جواز السفر لكل مفوَّض [EG-EXPORTER-SIGNERS#p1:L11-L11]، وهي غير متاحة في facts.json.\n2. **خانات التوقيع فارغة:** الإقرار يتطلب توقيع الممثل القانوني [EG-EXPORTER-DECLARATION#p1:L43-L43]، وبيان المفوضين يتطلب توقيع الممثل القانوني ونماذج توقيع المفوضين [EG-EXPORTER-SIGNERS#p1:L16-L16].\n3. **رقم كود المصدر المعتمد:** غير مُخصَّص بعد، يُمنح بعد الموافقة على الطلب.\n4. **النظام المحاسبي الإلكتروني:** مشروط في الإقرار [EG-EXPORTER-DECLARATION#p1:L18-L21] ولم تُقدَّم بياناته.\n5. **التحقق من عدم وجود مخالفات سابقة:** مشروط في الإقرار [EG-EXPORTER-DECLARATION#p1:L22-L22] ولا وثيقة مؤيِّدة.\n6. **هذه المسودة خيالية بالكامل** ولا تمثل طلبًا رسميًا.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "EG-EXPORTER-DECLARATION",
                "name": "declaration.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      48,
                      440,
                      66
                    ],
                    "text": "هالة عادل / الممثل القانوني لشركة شركة المدى للصناعة /",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      105,
                      580,
                      125
                    ],
                    "text": "EC ، UK",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      628,
                      590,
                      650
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      655,
                      400,
                      675
                    ],
                    "text": "الاسم: هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      675,
                      400,
                      695
                    ],
                    "text": "الصفة القانونية بالشركة: مديرة الشركة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      695,
                      400,
                      715
                    ],
                    "text": "الرقم القومي: 29001010001234",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      715,
                      400,
                      735
                    ],
                    "text": "التوقيع: _____________________________ [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      430,
                      695,
                      590,
                      715
                    ],
                    "text": "التاريخ: 08 / 11 / 2026",
                    "font_size": 9,
                    "align": "right"
                  }
                ]
              },
              {
                "document_id": "EG-EXPORTER-SIGNERS",
                "name": "signers.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      50,
                      558,
                      75
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      90,
                      558,
                      115
                    ],
                    "text": "السادة / الهيئة العامة للرقابة على الصادرات والواردات — نحيط سيادتكم علماً بأن السادة التالي أسماؤهم مفوضون من لدن شركة / شركة المدى للصناعة / في التوقيع على إعلانات المنشأ",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      115,
                      558,
                      135
                    ],
                    "text": "الصادرة من شركتنا في إطار اتفاقيات: EC ، UK",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      175,
                      558,
                      195
                    ],
                    "text": "م  |  الاسم (عربي / إنجليزي)  |  الوظيفة  |  المحمول  |  الإيميل  |  نموذج التوقيع",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      195,
                      558,
                      215
                    ],
                    "text": "1  |  ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      215,
                      558,
                      235
                    ],
                    "text": "2  |  مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      420,
                      558,
                      445
                    ],
                    "text": "يعتمد — الممثل القانوني للشركة:",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      445,
                      558,
                      465
                    ],
                    "text": "الاسم: هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      465,
                      558,
                      485
                    ],
                    "text": "الصفة: مديرة الشركة — شركة المدى للصناعة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      485,
                      558,
                      505
                    ],
                    "text": "التوقيع: _____________________________ [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      505,
                      558,
                      525
                    ],
                    "text": "التاريخ: 08 / 11 / 2026",
                    "font_size": 9,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9BsAHqI4hxxFPfxh2DPMck",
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
          "toolUseId": "tooluse_9BsAHqI4hxxFPfxh2DPMck",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/declaration.pdf",
                    "sha256": "83c41f28ca458c5fef8b4bd4c2e0d7335469e3494b19c7fa464e658f36499388",
                    "bytes": 1298795
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "fa02b3e47e9aa44f66fdd3c0cb7ffcfee5ca8255a2bd7ba9908b1fb6964239a9",
                    "bytes": 6520
                  },
                  {
                    "path": "bundle/revision-1/signers.pdf",
                    "sha256": "8d9b1946ecd236ea3d8acd5c6cfa8683115616878cfb4ea1d7e6df1811d045f7",
                    "bytes": 1014797
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح في السجل الخيالي: بريد مازن علي هو mazen@f.example بدلاً من m@f.example؛ صلاحية التفويض ونطاق EC وUK وبقية بيانات الشخصين والممثلة ثابتة. حدّث الحزمة كاملة."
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
    "input_tokens": 52499,
    "output_tokens": 28,
    "total_tokens": 52527,
    "provider_total_tokens": 52527,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 38414,
    "cache_write_input_tokens": 14082
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6290574760023446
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
            "toolUseId": "tooluse_BFJYYPrEFjsptfus6WUIiY",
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
        "inputTokens": 14082,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38414,
    "cacheReadInputTokens": 38414,
    "cacheWriteInputTokenCount": 14082,
    "cacheWriteInputTokens": 14082,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 52527
  },
  "metrics": {
    "latencyMs": 1084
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_BFJYYPrEFjsptfus6WUIiY",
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
          "toolUseId": "tooluse_BFJYYPrEFjsptfus6WUIiY",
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
                        "path": "bundle/revision-1/declaration.pdf",
                        "sha256": "83c41f28ca458c5fef8b4bd4c2e0d7335469e3494b19c7fa464e658f36499388",
                        "bytes": 1298795
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "fa02b3e47e9aa44f66fdd3c0cb7ffcfee5ca8255a2bd7ba9908b1fb6964239a9",
                        "bytes": 6520
                      },
                      {
                        "path": "bundle/revision-1/signers.pdf",
                        "sha256": "8d9b1946ecd236ea3d8acd5c6cfa8683115616878cfb4ea1d7e6df1811d045f7",
                        "bytes": 1014797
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52774,
    "output_tokens": 86,
    "total_tokens": 52860,
    "provider_total_tokens": 52860,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52496,
    "cache_write_input_tokens": 277
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5550056329993822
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
              "identifier": "bundle/revision-1/declaration.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_8C1WVWVNRuo5xwMSVx0d4q",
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
        "inputTokens": 277,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52496,
    "cacheReadInputTokens": 52496,
    "cacheWriteInputTokenCount": 277,
    "cacheWriteInputTokens": 277,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 52860
  },
  "metrics": {
    "latencyMs": 1069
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
            "identifier": "bundle/revision-1/declaration.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_8C1WVWVNRuo5xwMSVx0d4q",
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
          "toolUseId": "tooluse_8C1WVWVNRuo5xwMSVx0d4q",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [310.6099853515625, 744.6959838867188, 313.1050109863281, 755.7360229492188]}, {\"text\": \"إقرار \", \"rect\": [315.2900085449219, 13.54008674621582, 345.7242126464844, 42.93840789794922]}, {\"text\": \" \", \"rect\": [310.6099853515625, 44.11006546020508, 310.84423828125, 45.87838363647461]}, {\"text\": \" \", \"rect\": [310.6099853515625, 45.94389724731445, 311.1077575683594, 49.701576232910156]}, {\"text\": \" \", \"rect\": [582.0999755859375, 50.132633209228516, 585.3399658203125, 64.47935485839844]}, {\"text\": \" /أقر أنا.................................\", \"rect\": [443.2300109863281, 50.132633209228516, 582.0875854492188, 64.47935485839844]}, {\"text\": \".\", \"rect\": [439.989990234375, 50.132633209228516, 443.22998046875, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [404.3500061035156, 50.132633209228516, 439.9898986816406, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [368.7099914550781, 50.132633209228516, 404.3498840332031, 64.47935485839844]}, {\"text\": \". \", \"rect\": [361.6300048828125, 50.132633209228516, 368.7099914550781, 64.47935485839844]}, {\"text\": \"/ الممثل القانوني لشركة.......\", \"rect\": [239.3300018310547, 50.132633209228516, 361.63348388671875, 64.47935485839844]}, {\"text\": \".......\", \"rect\": [216.64999389648438, 50.132633209228516, 239.3300323486328, 64.47935485839844]}, {\"text\": \".\", \"rect\": [213.41000366210938, 50.132633209228516, 216.65000915527344, 64.47935485839844]}, {\"text\": \"......\", \"rect\": [193.94000244140625, 50.132633209228516, 213.38003540039062, 64.47935485839844]}, {\"text\": \"............................\", \"rect\": [103.22000122070312, 50.132633209228516, 193.94009399414062, 64.47935485839844]}, {\"text\": \"..\", \"rect\": [96.74400329589844, 50.132633209228516, 103.2239990234375, 64.47935485839844]}, {\"text\": \".....\", \"rect\": [80.54399871826172, 50.132633209228516, 96.74398803710938, 64.47935485839844]}, {\"text\": \" \", \"rect\": [76.7040023803711, 50.132633209228516, 79.94400024414062, 64.47935485839844]}, {\"text\": \" \", \"rect\": [69.50399780273438, 50.132633209228516, 72.7439956665039, 64.47935485839844]}, {\"text\": \" \", \"rect\": [583.5399780273438, 66.2070083618164, 584.2899780273438, 69.52800750732422]}, {\"text\": \" \", \"rect\": [581.97998046875, 69.89398956298828, 583.47998046875, 76.5359878540039]}, {\"text\": \"-:بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي \", \"rect\": [86.66400146484375, 77.75262451171875, 592.8999633789062, 92.09934997558594]}, {\"text\": \" \", \"rect\": [40.560001373291016, 101.40464782714844, 40.80000305175781, 102.46736907958984]}, {\"text\": \"\", \"rect\": [583.780029296875, 110.7689437866211, 589.7156982421875, 125.0767822265625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 110.6911849975586, 575.2628784179688, 125.14158630371094]}, {\"text\": \" أن كافة منتجات\", \"rect\": [505.4200134277344, 110.87261962890625, 571.7492065429688, 125.21934509277344]}, {\"text\": \"الشركة و\", \"rect\": [467.0199890136719, 110.87261962890625, 505.4780578613281, 125.21934509277344]}, {\"text\": \"المصّدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقاً التفاقي......ة...\", \"rect\": [168.74000549316406, 109.192626953125, 467.01287841796875, 125.93931579589844]}, {\"text\": \".. ،.\", \"rect\": [151.4600067138672, 110.87261962890625, 168.7357177734375, 125.21934509277344]}, {\"text\": \"...\", \"rect\": [141.74000549316406, 110.87261962890625, 151.46002197265625, 125.21934509277344]}, {\"text\": \"......،......\", \"rect\": [98.78399658203125, 110.87261962890625, 141.74639892578125, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [85.8239974975586, 110.87261962890625, 98.78398895263672, 125.21934509277344]}, {\"text\": \".،..\", \"rect\": [72.02400207519531, 110.87261962890625, 85.8263931274414, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [59.040000915527344, 110.87261962890625, 72.02399444580078, 125.21934509277344]}, {\"text\": \".....\", \"rect\": [42.84000015258789, 110.87261962890625, 59.040008544921875, 125.21934509277344]}, {\"text\": \" \", \"rect\": [36.84000015258789, 110.87261962890625, 40.08000183105469, 125.21934509277344]}, {\"text\": \". \", \"rect\": [576.3400268554688, 125.59400177001953, 580.719970703125, 132.2360076904297]}, {\"text\": \"\", \"rect\": [583.780029296875, 132.6089630126953, 589.7156982421875, 146.91680908203125]}, {\"text\": \" اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات المصّدرة بناءاً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهي ئة\", \"rect\": [37.31999969482422, 131.03265380859375, 575.2628784179688, 147.7793426513672]}, {\"text\": \". بعمل تحقق عشوائي في أي وقت \", \"rect\": [428.5899963378906, 147.5926513671875, 571.6807250976562, 161.9393768310547]}, {\"text\": \" \", \"rect\": [577.9000244140625, 162.4340362548828, 579.4000244140625, 169.07603454589844]}, {\"text\": \"\", \"rect\": [583.780029296875, 169.3289337158203, 589.7156982421875, 183.63677978515625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 169.2511749267578, 575.2628784179688, 183.7015838623047]}, {\"text\": \" .إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام \", \"rect\": [133.22000122070312, 169.4326171875, 571.4358520507812, 183.7793426513672]}, {\"text\": \" \", \"rect\": [541.9000244140625, 184.2740020751953, 543.4000244140625, 190.91600036621094]}, {\"text\": \"\", \"rect\": [583.780029296875, 191.16896057128906, 589.7156982421875, 205.476806640625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 191.09120178222656, 575.2628784179688, 205.54161071777344]}, {\"text\": \" اننا  لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات\", \"rect\": [339.42999267578125, 191.27264404296875, 571.6859130859375, 205.61936950683594]}, {\"text\": \"المسدتوفاة لقواعد المنشدأ \", \"rect\": [240.52999877929688, 191.27264404296875, 339.39544677734375, 205.61936950683594]}, {\"text\": \" ،والمصدرل لنا بها\", \"rect\": [163.82000732421875, 191.27264404296875, 240.3877410888672, 205.61936950683594]}, {\"text\": \"وحال وجود ا ية منتجات اخرى\", \"rect\": [37.31999969482422, 191.27264404296875, 163.73983764648438, 205.61936950683594]}, {\"text\": \" غير\", \"rect\": [552.219970703125, 206.27264404296875, 571.776611328125, 220.61936950683594]}, {\"text\": \"مستوفاة لقواعد المنشأ \", \"rect\": [462.2200012207031, 206.27264404296875, 552.1302490234375, 220.61936950683594]}, {\"text\": \" يجب\", \"rect\": [439.6300048828125, 206.27264404296875, 462.24517822265625, 220.61936950683594]}, {\"text\": \"أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ. \", \"rect\": [252.64999389648438, 206.27264404296875, 439.67266845703125, 220.61936950683594]}, {\"text\": \" \", \"rect\": [541.9000244140625, 220.99403381347656, 543.4000244140625, 227.6360321044922]}, {\"text\": \"\", \"rect\": [583.780029296875, 228.00892639160156, 589.7156982421875, 242.3167724609375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 227.93116760253906, 575.2628784179688, 242.38157653808594]}, {\"text\": \". اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط \", \"rect\": [195.77000427246094, 228.11260986328125, 571.4537353515625, 242.45933532714844]}, {\"text\": \" \", \"rect\": [541.9000244140625, 242.95399475097656, 543.4000244140625, 249.5959930419922]}, {\"text\": \"\", \"rect\": [583.780029296875, 249.8789825439453, 589.7156982421875, 264.18682861328125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 249.8012237548828, 575.2628784179688, 264.2516174316406]}, {\"text\": \" ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات المصّدرة بنظام المصدر المعتمد\", \"rect\": [227.80999755859375, 249.982666015625, 571.7728881835938, 265.0493469238281]}, {\"text\": \"لمدة خمس سنوات . \", \"rect\": [138.97999572753906, 249.982666015625, 227.7589111328125, 264.3293762207031]}, {\"text\": \" \", \"rect\": [577.9000244140625, 264.823974609375, 579.4000244140625, 271.4659729003906]}, {\"text\": \" \", \"rect\": [543.3400268554688, 271.5769958496094, 544.0900268554688, 274.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 275.198974609375, 589.7156982421875, 289.5068054199219]}, {\"text\": \" تحديد \", \"rect\": [546.5800170898438, 275.1212158203125, 575.2628784179688, 289.64935302734375]}, {\"text\": \".مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات المصّدرة طبقا للمدة المحددة بعاليه \", \"rect\": [152.3000030517578, 275.3026428222656, 546.4464111328125, 290.3693542480469]}, {\"text\": \" \", \"rect\": [577.9000244140625, 290.02398681640625, 579.4000244140625, 296.6659851074219]}, {\"text\": \"\", \"rect\": [583.780029296875, 297.0389709472656, 589.7156982421875, 311.3468017578125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 296.9612121582031, 575.2628784179688, 311.4115905761719]}, {\"text\": \" وجود نظام محاسدبي الكتروني بالشدركة يسدمئ للهيئة العامة للرقابة على الصدادرات والواردات في أي وقت\", \"rect\": [136.10000610351562, 297.14263916015625, 571.348388671875, 311.4893493652344]}, {\"text\": \"بالتحقق من \", \"rect\": [87.74400329589844, 297.14263916015625, 136.09439086914062, 311.4893493652344]}, {\"text\": \" نسدبة المواد\", \"rect\": [37.31999969482422, 297.14263916015625, 87.70848846435547, 311.4893493652344]}, {\"text\": \" المسددتخدمة (محلية– أجنبية - من داخل دول اإلت\", \"rect\": [372.6700134277344, 311.9612121582031, 571.7770385742188, 326.4893493652344]}, {\"text\": \"فاقية ) \", \"rect\": [341.5899963378906, 311.9612121582031, 372.70501708984375, 326.4893493652344]}, {\"text\": \" في تصددنين المنتجات المصدد ّ درة ونسددبة التكاليب الثابته والمتغيرة  للمنتجات\", \"rect\": [37.20000076293945, 312.14263916015625, 341.51324462890625, 327.2093505859375]}, {\"text\": \".محل التحقق  لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقاً لالتفاقيات التجارية التف يلية المختلفة \", \"rect\": [155.77999877929688, 325.462646484375, 571.6463012695312, 341.4893493652344]}, {\"text\": \" \", \"rect\": [541.9000244140625, 341.8639831542969, 543.4000244140625, 348.5059814453125]}, {\"text\": \"\", \"rect\": [583.780029296875, 348.87896728515625, 589.7156982421875, 363.1867980957031]}, {\"text\": \" \", \"rect\": [571.6599731445312, 348.80120849609375, 575.2628784179688, 363.2515869140625]}, {\"text\": \" عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات\", \"rect\": [253.3699951171875, 348.9826354980469, 571.407958984375, 363.329345703125]}, {\"text\": \"االختصاص قبل تقدم طلب االن مام. \", \"rect\": [98.66400146484375, 348.9826354980469, 253.31129455566406, 363.329345703125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 363.7039794921875, 570.4000244140625, 370.3459777832031]}, {\"text\": \" \", \"rect\": [543.3400268554688, 370.5769958496094, 544.0900268554688, 373.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 374.0789794921875, 589.7156982421875, 388.3868103027344]}, {\"text\": \" مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أو\", \"rect\": [223.1300048828125, 374.001220703125, 575.2628784179688, 388.52935791015625]}, {\"text\": \"المستند التجاري الخاصة بالشحنة. \", \"rect\": [81.26399993896484, 374.1826477050781, 223.12644958496094, 388.52935791015625]}, {\"text\": \" \", \"rect\": [568.9000244140625, 389.02398681640625, 570.4000244140625, 395.6659851074219]}, {\"text\": \" \", \"rect\": [543.3400268554688, 395.7770080566406, 544.0900268554688, 399.0980224609375]}, {\"text\": \" \", \"rect\": [577.9000244140625, 399.343994140625, 579.4000244140625, 405.9859924316406]}, {\"text\": \"\", \"rect\": [583.780029296875, 406.3589782714844, 589.7156982421875, 420.66680908203125]}, {\"text\": \" عند \", \"rect\": [554.1400146484375, 406.2812194824219, 575.2628784179688, 420.8093566894531]}, {\"text\": \" إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء\", \"rect\": [37.31999969482422, 406.462646484375, 553.7239379882812, 420.8093566894531]}, {\"text\": \"االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب. \", \"rect\": [315.1700134277344, 421.3626403808594, 571.5699462890625, 435.7093505859375]}, {\"text\": \" \", \"rect\": [76.58399963378906, 436.2216491699219, 77.5739974975586, 440.6053466796875]}, {\"text\": \"\", \"rect\": [583.780029296875, 440.8189697265625, 589.7156982421875, 455.1268005371094]}, {\"text\": \" \", \"rect\": [571.6599731445312, 440.7412109375, 575.2628784179688, 455.19158935546875]}, {\"text\": \" إخطار الهيئة بأية تعديل أو تغيير من اددددأنه التألير على بيانات التفوي أو قواعد ال\", \"rect\": [236.69000244140625, 440.9226379394531, 571.4929809570312, 455.26934814453125]}, {\"text\": \"منشددددأ \", \"rect\": [207.41000366210938, 440.9226379394531, 236.60260009765625, 455.26934814453125]}, {\"text\": \" المقدمة الى الهيئة للحصددددول على صددددفة\", \"rect\": [37.31999969482422, 440.9226379394531, 207.16091918945312, 455.26934814453125]}, {\"text\": \"المصدر المعتمد \", \"rect\": [502.05999755859375, 455.9226379394531, 571.771484375, 470.26934814453125]}, {\"text\": \" \", \"rect\": [566.6199951171875, 470.57464599609375, 566.8599853515625, 471.6373596191406]}, {\"text\": \" \", \"rect\": [54.119998931884766, 462.0426330566406, 57.36000061035156, 476.38934326171875]}, {\"text\": \" \", \"rect\": [63.14400100708008, 471.7723693847656, 63.65399932861328, 474.0306396484375]}, {\"text\": \" \", \"rect\": [569.97998046875, 474.156982421875, 570.72998046875, 477.4779968261719]}, {\"text\": \"\", \"rect\": [583.780029296875, 477.6589660644531, 589.7156982421875, 491.966796875]}, {\"text\": \" \", \"rect\": [571.6599731445312, 477.5812072753906, 575.2628784179688, 492.0315856933594]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 477.76263427734375, 571.79345703125, 492.1093444824219]}, {\"text\": \"بتقديم \", \"rect\": [530.97998046875, 477.76263427734375, 556.0969848632812, 492.1093444824219]}, {\"text\": \" \\\"الفاتورة النهائية وليستا المبدئية \", \"rect\": [381.6700134277344, 477.76263427734375, 530.9727783203125, 492.1093444824219]}, {\"text\": \" ) )( أعالن المنشت \", \"rect\": [305.2099914550781, 477.76263427734375, 381.60906982421875, 492.1093444824219]}, {\"text\": \" للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \\\"\", \"rect\": [75.02400207519531, 477.76263427734375, 305.23834228515625, 492.1093444824219]}, {\"text\": \" بعد اتمام\", \"rect\": [37.31999969482422, 477.76263427734375, 74.98175811767578, 492.1093444824219]}, {\"text\": \"كل عملية التصدي ر ضمن مستندات النموذج األحصائي\", \"rect\": [349.8699951171875, 492.64263916015625, 571.692626953125, 506.9893493652344]}, {\"text\": \"والمقدمة \", \"rect\": [312.6499938964844, 492.64263916015625, 349.770751953125, 506.9893493652344]}, {\"text\": \" لمصلحة الجمارك\", \"rect\": [238.00999450683594, 492.64263916015625, 312.5947265625, 506.9893493652344]}, {\"text\": \"المصرية \", \"rect\": [198.64999389648438, 492.64263916015625, 238.02584838867188, 506.9893493652344]}, {\"text\": \" وان تكون مطابقة لما هو مقدم لجمارك\", \"rect\": [37.31999969482422, 492.64263916015625, 198.45167541503906, 506.9893493652344]}, {\"text\": \"الدولة المستوردة.وإرفاقها على برنامج نافذه ،\", \"rect\": [385.1499938964844, 507.64263916015625, 571.8194580078125, 521.9893798828125]}, {\"text\": \" وحال عدم ربط الشركة بنافذة فيتم تقديمCD\", \"rect\": [207.41000366210938, 507.64263916015625, 384.973388671875, 521.9893798828125]}, {\"text\": \" \", \"rect\": [204.0500030517578, 507.64263916015625, 207.29000854492188, 521.9893798828125]}, {\"text\": \" اهرياً بصور\", \"rect\": [146.77999877929688, 505.962646484375, 204.06175231933594, 521.9893798828125]}, {\"text\": \"أعالن المنشأ المصدرة. \", \"rect\": [47.63999938964844, 507.64263916015625, 146.80128479003906, 521.9893798828125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 522.4839477539062, 570.4000244140625, 529.1259765625]}, {\"text\": \"\", \"rect\": [583.780029296875, 529.3789672851562, 589.7156982421875, 543.6868286132812]}, {\"text\": \" \", \"rect\": [571.6599731445312, 529.3012084960938, 575.2628784179688, 543.7516479492188]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 529.482666015625, 571.79345703125, 543.8294067382812]}, {\"text\": \"بإدراج كافة بيانات الفاتورة \", \"rect\": [444.30999755859375, 529.482666015625, 556.0025634765625, 543.8294067382812]}, {\"text\": \")\\\" أعالن المنشتتت أو قائمة التعبئة للمنتجات \", \"rect\": [265.6099853515625, 529.482666015625, 444.2508239746094, 543.8294067382812]}, {\"text\": \"\\\"\", \"rect\": [258.4100036621094, 529.482666015625, 265.6028137207031, 543.8294067382812]}, {\"text\": \" بعد اتمام كل عملية التصتتتد ر \", \"rect\": [133.22000122070312, 529.482666015625, 258.4100036621094, 543.8294067382812]}, {\"text\": \" ، من تحديد رقم وتاريخ\", \"rect\": [37.439998626708984, 529.482666015625, 133.23728942871094, 543.8294067382812]}, {\"text\": \"الشهادة الجمركية \\\"\", \"rect\": [493.8999938964844, 544.482666015625, 571.7561645507812, 558.8294067382812]}, {\"text\": \" الـتتتتتتSAD\", \"rect\": [445.75, 544.482666015625, 493.9264221191406, 558.8294067382812]}, {\"text\": \" \", \"rect\": [442.3900146484375, 544.482666015625, 445.6300048828125, 558.8294067382812]}, {\"text\": \" \\\"على برنامج تسجيل المصدر المعتمد \", \"rect\": [282.04998779296875, 544.482666015625, 442.3976745605469, 558.8294067382812]}, {\"text\": \" وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة\", \"rect\": [37.31999969482422, 544.482666015625, 281.68084716796875, 558.8294067382812]}, {\"text\": \" المستوردة. \", \"rect\": [518.739990234375, 559.3626708984375, 571.7977905273438, 573.7094116210938]}, {\"text\": \" \", \"rect\": [76.58399963378906, 574.2039794921875, 78.08399963378906, 580.8460083007812]}, {\"text\": \"\", \"rect\": [583.780029296875, 581.6989135742188, 589.7156982421875, 596.0067749023438]}, {\"text\": \" \", \"rect\": [571.6599731445312, 581.6211547851562, 575.2628784179688, 596.0715942382812]}, {\"text\": \" قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط.واإلجراءات في أي وقت \", \"rect\": [79.2239990234375, 581.8026123046875, 571.4351806640625, 596.1493530273438]}, {\"text\": \" \", \"rect\": [569.8599853515625, 596.5416259765625, 570.8499755859375, 600.9253540039062]}, {\"text\": \" \", \"rect\": [543.3400268554688, 601.1470336914062, 544.0900268554688, 604.468017578125]}, {\"text\": \"\", \"rect\": [583.780029296875, 604.64892578125, 589.7156982421875, 618.956787109375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 604.5711669921875, 575.2628784179688, 619.0216064453125]}, {\"text\": \" تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات المصددد ق درة من قبّل الهيئة\", \"rect\": [211.3699951171875, 604.7526245117188, 571.7723388671875, 620.1793823242188]}, {\"text\": \"بشدددأن منظومة المصددددر المعتمد حال عدم \", \"rect\": [37.31999969482422, 604.7526245117188, 211.16497802734375, 619.099365234375]}, {\"text\": \"االلتزام بأي من اإلجراءات المحددة بهذا الشأن. \", \"rect\": [377.3500061035156, 619.7526245117188, 571.6327514648438, 634.099365234375]}, {\"text\": \"                                         \", \"rect\": [295.7300109863281, 642.4462280273438, 409.4338684082031, 653.5516357421875]}, {\"text\": \"              ا\", \"rect\": [254.08999633789062, 639.731201171875, 295.5941162109375, 654.181640625]}, {\"text\": \"ملقر مبا فيه \", \"rect\": [196.85000610351562, 634.5861206054688, 253.94168090820312, 658.4584350585938]}, {\"text\": \" \", \"rect\": [305.2099914550781, 657.4439086914062, 305.707763671875, 661.2015991210938]}, {\"text\": \"    /      /     : حتريراً يف20\", \"rect\": [498.70001220703125, 655.9420166015625, 576.27978515625, 679.1199951171875]}, {\"text\": \"                                                                                                        \", \"rect\": [346.2699890136719, 666.447998046875, 498.5618591308594, 677.5]}, {\"text\": \"      \", \"rect\": [335.5899963378906, 663.7919311523438, 346.2882385253906, 678.6016235351562]}, {\"text\": \"........ / االسم..............................\", \"rect\": [202.25, 661.2921142578125, 335.390380859375, 679.638427734375]}, {\"text\": \"........\", \"rect\": [180.02000427246094, 661.2921142578125, 202.21084594726562, 679.638427734375]}, {\"text\": \"................\", \"rect\": [135.6199951171875, 661.2921142578125, 180.0216064453125, 679.638427734375]}, {\"text\": \"...................\", \"rect\": [82.7040023803711, 661.2921142578125, 135.57171630859375, 679.638427734375]}, {\"text\": \" \", \"rect\": [77.54399871826172, 661.2921142578125, 79.97423553466797, 679.638427734375]}, {\"text\": \"                        \", \"rect\": [471.2200012207031, 681.6881103515625, 529.7348022460938, 700.034423828125]}, {\"text\": \"                 \", \"rect\": [429.6700134277344, 681.6881103515625, 471.1633605957031, 700.034423828125]}, {\"text\": \"                                  \", \"rect\": [346.75, 681.6881103515625, 429.5972595214844, 700.034423828125]}, {\"text\": \"     \", \"rect\": [334.6300048828125, 681.6881103515625, 346.771240234375, 700.034423828125]}, {\"text\": \". / الرقم القومي............................................................\", \"rect\": [107.66000366210938, 681.6881103515625, 334.4288635253906, 700.034423828125]}, {\"text\": \".........\", \"rect\": [82.7040023803711, 681.6881103515625, 107.65382385253906, 700.034423828125]}, {\"text\": \"                                 \", \"rect\": [2.1506404876708984, 681.6881103515625, 82.48800659179688, 700.034423828125]}, {\"text\": \"                      \", \"rect\": [477.94000244140625, 702.088134765625, 531.5444946289062, 720.4344482421875]}, {\"text\": \"         \", \"rect\": [455.95001220703125, 702.088134765625, 477.91180419921875, 720.4344482421875]}, {\"text\": \"                                           \", \"rect\": [350.95001220703125, 702.088134765625, 455.8387451171875, 720.4344482421875]}, {\"text\": \"      \", \"rect\": [336.42999267578125, 702.088134765625, 350.9715881347656, 720.4344482421875]}, {\"text\": \"........................................................ / الصفة القانونية بالشركة.. \", \"rect\": [75.86399841308594, 702.088134765625, 336.0323486328125, 720.4344482421875]}, {\"text\": \"                                      \", \"rect\": [442.6300048828125, 722.4880981445312, 535.2975463867188, 740.8344116210938]}, {\"text\": \"              \", \"rect\": [408.54998779296875, 722.4880981445312, 442.6231384277344, 740.8344116210938]}, {\"text\": \" \", \"rect\": [406.1499938964844, 722.4880981445312, 408.5802307128906, 740.8344116210938]}, {\"text\": \"                        \", \"rect\": [347.4700012207031, 722.4880981445312, 405.9849853515625, 740.8344116210938]}, {\"text\": \"      \", \"rect\": [332.95001220703125, 722.4880981445312, 347.4916076660156, 740.8344116210938]}, {\"text\": \"................................................ / التوقيع.....\", \"rect\": [149.5399932861328, 722.4880981445312, 332.6202392578125, 740.8344116210938]}, {\"text\": \"...\", \"rect\": [141.13999938964844, 722.4880981445312, 149.53627014160156, 740.8344116210938]}, {\"text\": \".......................\", \"rect\": [77.18399810791016, 722.4880981445312, 141.08738708496094, 740.8344116210938]}, {\"text\": \" \", \"rect\": [72.02400207519531, 722.4880981445312, 74.45423889160156, 740.8344116210938]}, {\"text\": \"ﻫﺎﻟﺔ ﻋﺎدل / اﻟﻤﻤﺜﻞ اﻟﻘﺎﻧﻮﻧﻲ ﻟﺸﺮﻛﺔ ﺷﺮﻛﺔ اﻟﻤﺪى ﻟﻠﺼﻨﺎﻋﺔ /\", \"rect\": [37.67705154418945, 48.74800109863281, 256.2601013183594, 59.21500015258789]}, {\"text\": \"EC ، UK\", \"rect\": [38.0, 105.74800109863281, 71.03900146484375, 116.21499633789062]}, {\"text\": \"*\", \"rect\": [456.234375, 628.7479858398438, 460.734375, 639.2149658203125]}, {\"text\": \"*\", \"rect\": [451.734375, 628.7479858398438, 456.234375, 639.2149658203125]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﺘﺪرﻳﺐ ﻓﻘﻂ — ﻏﻴﺮ ﻣﻮﻗﻌﺔ — ﻻ ﺗُﻐﻨﻲ ﻋﻦ اﻟﻄﻠﺐ اﻟﺮﺳﻤﻲ **\", \"rect\": [166.1419677734375, 628.7479858398438, 451.7253723144531, 639.8741455078125]}, {\"text\": \"اﻻﺳﻢ: ﻫﺎﻟﺔ ﻋﺎدل\", \"rect\": [37.93231964111328, 655.7479858398438, 101.62532043457031, 666.2149658203125]}, {\"text\": \"اﻟﺼﻔﺔ اﻟﻘﺎﻧﻮﻧﻴﺔ ﺑﺎﻟﺸﺮﻛﺔ: ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ\", \"rect\": [37.769012451171875, 675.7479858398438, 183.8030548095703, 686.2149658203125]}, {\"text\": \"اﻟﺮﻗﻢ اﻟﻘﻮﻣﻲ: 29001010001234\", \"rect\": [38.0, 695.7479858398438, 174.1790313720703, 706.2149658203125]}, {\"text\": \"اﻟﺘﻮﻗﻴﻊ: _____________________________ ]ﻓﺎرغ[\", \"rect\": [37.903621673583984, 715.7479858398438, 225.4456329345703, 726.2149658203125]}, {\"text\": \"اﻟﺘﺎرﻳﺦ: 08\", \"rect\": [482.8642578125, 695.7479858398438, 523.5632934570312, 706.2149658203125]}, {\"text\": \" / \", \"rect\": [474.0904235839844, 695.7479858398438, 482.8564147949219, 706.2149658203125]}, {\"text\": \"11\", \"rect\": [462.658203125, 695.7479858398438, 474.106201171875, 706.2149658203125]}, {\"text\": \" / \", \"rect\": [453.8843688964844, 695.7479858398438, 462.6503601074219, 706.2149658203125]}, {\"text\": \"2026\", \"rect\": [431.0, 695.7479858398438, 453.89599609375, 706.2149658203125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [315.2900085449219, 40.20001220703125, 341.8340148925781, 40.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [86.66400146484375, 90.739990234375, 589.6539916992188, 91.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [151.4600067138672, 262.969970703125, 227.6840057373047, 264.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [74.90399932861328, 490.75, 520.4140014648438, 491.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.560001373291016, 505.6299743652344, 198.52999877929688, 506.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [500.8599853515625, 520.6300048828125, 571.6599731445312, 521.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [258.2900085449219, 542.469970703125, 444.19000244140625, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [136.6999969482422, 542.469970703125, 255.0399932861328, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [285.2900085449219, 557.469970703125, 433.75, 558.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [202.85000610351562, 656.1399536132812, 256.6100158691406, 656.739990234375]}], \"ruling_count\": 10, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 65536,
    "output_tokens": 4805,
    "total_tokens": 70341,
    "provider_total_tokens": 70341,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52773,
    "cache_write_input_tokens": 12762
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 42.637641384000744
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد. الآن أبني الإصدار الثاني مع تصحيح بريد مازن علي في signers.pdf وreview.md، وإعادة declaration.pdf بالضبط كما هو (بما أنه لا يتضمن بريد المفوضين)."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "approved-exporter-draft-v2-mazen-email-fix",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة المسودات — نظام المصدر المعتمد\n\n> **تنبيه:** هذه الحزمة مسودات خيالية للتدريب فقط. ليست طلبًا مقدَّمًا لجهة حكومية، ولا تُثبت استيفاء أي تعهد.\n> **تاريخ التصحيح:** بريد مازن علي صُحِّح إلى mazen@f.example.\n\n---\n\n## 1. مستندات الحزمة\n\n| الملف | المصدر الأصلي |\n|---|---|\n| declaration.pdf | [EG-EXPORTER-DECLARATION#p1:L1-L43] |\n| signers.pdf | [EG-EXPORTER-SIGNERS#p1:L1-L17] |\n\n---\n\n## 2. التزامات الإقرار (declaration.pdf)\n\nيُقرّ الممثل القانوني بالالتزام التام بالتعهدات التالية، كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n### 2.1 استيفاء قواعد المنشأ\nأن كافة المنتجات المصدَّرة بنظام المصدر المعتمد مستوفاةٌ لقواعد المنشأ طبقًا للاتفاقيات المتفق عليها [EG-EXPORTER-DECLARATION#p1:L4-L6].\n\n### 2.2 الاستعداد للتحقق\nتقديم أي مستندات تُثبت منشأ المنتجات عند طلب الهيئة أو إجراء تحقق عشوائي [EG-EXPORTER-DECLARATION#p1:L7-L9].\n\n### 2.3 إخطار الهيئة بالتغييرات\nإبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأي تغيير في المستندات أو المواد الخام [EG-EXPORTER-DECLARATION#p1:L10-L10].\n\n### 2.4 حصر إعلانات المنشأ\nعدم إصدار إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ والمصرَّح لها، مع ذكر منشأ أي منتجات أخرى غير مستوفاة [EG-EXPORTER-DECLARATION#p1:L11-L12].\n\n### 2.5 الإصدار من داخل مصر فقط\nعدم إصدار إعلانات المنشأ بالكود إلا من داخل جمهورية مصر العربية [EG-EXPORTER-DECLARATION#p1:L13-L13].\n\n### 2.6 حفظ المستندات لمدة خمس سنوات\nحفظ مستندات إثبات المنشأ لكافة المنتجات المصدَّرة لمدة خمس سنوات [EG-EXPORTER-DECLARATION#p1:L14-L15].\n\n### 2.7 تحديد مقر الحفظ\nتحديد مقرٍّ داخل الشركة لحفظ وثائق المنشأ [EG-EXPORTER-DECLARATION#p1:L16-L17].\n\n### 2.8 النظام المحاسبي الإلكتروني\nوجود نظام محاسبي إلكتروني يُمكِّن الهيئة من التحقق من نسب المواد المستخدمة ونسب التكاليف [EG-EXPORTER-DECLARATION#p1:L18-L21].\n\n### 2.9 عدم وجود مخالفات سابقة\nعدم وجود مخالفات أو أحكام أو إنذارات سابقة قبل تقديم طلب الانضمام [EG-EXPORTER-DECLARATION#p1:L22-L22].\n\n### 2.10 المسؤولية الكاملة عن بيانات إعلان المنشأ\nتحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ على الفاتورة أو المستند التجاري [EG-EXPORTER-DECLARATION#p1:L23-L23].\n\n### 2.11 إعلانات التراكم\nالاحتفاظ بشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب [EG-EXPORTER-DECLARATION#p1:L24-L25].\n\n### 2.12 إخطار الهيئة بتعديلات التفويض\nإخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ للحصول على صفة المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L26-L27].\n\n### 2.13 تقديم الفاتورة النهائية\nتقديم الفاتورة النهائية مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة [EG-EXPORTER-DECLARATION#p1:L28-L30].\n\n### 2.14 إدراج بيانات الشهادة الجمركية\nإدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33].\n\n### 2.15 قبول الرقابة\nقبول رقابة الهيئة على مدى الالتزام بالشروط والإجراءات في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34].\n\n### 2.16 تحمّل الجزاءات\nتحمّل كافة الجزاءات في حال عدم الالتزام [EG-EXPORTER-DECLARATION#p1:L35-L37].\n\n---\n\n## 3. نطاق التفويض (signers.pdf)\n\nيُحدِّد النموذج الرسمي [EG-EXPORTER-SIGNERS#p1:L1-L5] أن بيان المفوضين يُقدَّم للهيئة ويشمل:\n\n- **نطاق الاتفاقيات:** EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. أُدرج في مسودة الشركة: **EC** و**UK** بحسب facts.json.\n- **أثر التفويض:** تُعدّ أي إعلانات منشأ صادرة عن المفوضين وكأنها صادرة من الشركة ذاتها [EG-EXPORTER-SIGNERS#p1:L4-L4].\n- **البيانات المطلوبة لكل مفوَّض:** الاسم باللغتين، الوظيفة، المحمول، الإيميل، نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n- **اعتماد الممثل القانوني:** الاسم والصفة والتوقيع والتاريخ [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n### 3.1 المفوضون في هذه المسودة\n\n| م | الاسم (عربي) | الاسم (إنجليزي) | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | mazen@f.example |\n\n> **ملاحظة التصحيح:** بريد مازن علي صُحِّح من m@f.example إلى mazen@f.example بناءً على تعليمات المراجعة. بقية البيانات (الأسماء، الوظائف، المحمول، الاتفاقيات، بيانات الممثلة) ثابتة كما في facts.json.\n\n---\n\n## 4. النواقص والتحفظات\n\n1. **مستندات إثبات الهوية:** يشترط النموذج إرفاق صورة الرقم القومي أو جواز السفر لكل مفوَّض [EG-EXPORTER-SIGNERS#p1:L11-L11]، وهي غير متاحة في facts.json.\n2. **خانات التوقيع فارغة:** الإقرار يتطلب توقيع الممثل القانوني [EG-EXPORTER-DECLARATION#p1:L43-L43]؛ بيان المفوضين يتطلب توقيع الممثل ونماذج توقيع المفوضين [EG-EXPORTER-SIGNERS#p1:L6-L6] و[EG-EXPORTER-SIGNERS#p1:L16-L16].\n3. **رقم كود المصدر المعتمد:** غير مُخصَّص بعد، يُمنح بعد موافقة الهيئة.\n4. **النظام المحاسبي الإلكتروني:** مشروط في الإقرار [EG-EXPORTER-DECLARATION#p1:L18-L21] ولم تُقدَّم بياناته.\n5. **التحقق من عدم وجود مخالفات سابقة:** مشروط في الإقرار [EG-EXPORTER-DECLARATION#p1:L22-L22] ولا وثيقة مؤيِّدة.\n6. **هذه المسودة خيالية بالكامل** ولا تُمثِّل طلبًا رسميًا.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "EG-EXPORTER-DECLARATION",
                  "name": "declaration.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        48,
                        440,
                        66
                      ],
                      "text": "هالة عادل / الممثل القانوني لشركة شركة المدى للصناعة /",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        105,
                        580,
                        125
                      ],
                      "text": "EC ، UK",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        628,
                        590,
                        650
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        655,
                        400,
                        675
                      ],
                      "text": "الاسم: هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        675,
                        400,
                        695
                      ],
                      "text": "الصفة القانونية بالشركة: مديرة الشركة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        695,
                        400,
                        715
                      ],
                      "text": "الرقم القومي: 29001010001234",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        715,
                        400,
                        735
                      ],
                      "text": "التوقيع: _____________________________ [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        430,
                        695,
                        590,
                        715
                      ],
                      "text": "التاريخ: 08 / 11 / 2026",
                      "font_size": 9,
                      "align": "right"
                    }
                  ]
                },
                {
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "name": "signers.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        50,
                        558,
                        75
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        90,
                        558,
                        115
                      ],
                      "text": "السادة / الهيئة العامة للرقابة على الصادرات والواردات — نحيط سيادتكم علمًا بأن السادة التالي أسماؤهم مفوضون من لدن شركة / شركة المدى للصناعة / في التوقيع على إعلانات المنشأ",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        115,
                        558,
                        135
                      ],
                      "text": "الصادرة من شركتنا في إطار اتفاقيات: EC ، UK",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        175,
                        558,
                        195
                      ],
                      "text": "م  |  الاسم (عربي / إنجليزي)  |  الوظيفة  |  المحمول  |  الإيميل  |  نموذج التوقيع",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        195,
                        558,
                        215
                      ],
                      "text": "1  |  ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        215,
                        558,
                        235
                      ],
                      "text": "2  |  مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  mazen@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        420,
                        558,
                        445
                      ],
                      "text": "يعتمد — الممثل القانوني للشركة:",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        445,
                        558,
                        465
                      ],
                      "text": "الاسم: هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        465,
                        558,
                        485
                      ],
                      "text": "الصفة: مديرة الشركة — شركة المدى للصناعة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        485,
                        558,
                        505
                      ],
                      "text": "التوقيع: _____________________________ [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        505,
                        558,
                        525
                      ],
                      "text": "التاريخ: 08 / 11 / 2026",
                      "font_size": 9,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_cIf7HARuALJSDNSpV0kLml",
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
        "inputTokens": 12762,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52773,
    "cacheReadInputTokens": 52773,
    "cacheWriteInputTokenCount": 12762,
    "cacheWriteInputTokens": 12762,
    "inputTokens": 1,
    "outputTokens": 4805,
    "serverToolUsage": {},
    "totalTokens": 70341
  },
  "metrics": {
    "latencyMs": 41811
  }
}
```

### Model text, verbatim

جيد. الآن أبني الإصدار الثاني مع تصحيح بريد مازن علي في signers.pdf وreview.md، وإعادة declaration.pdf بالضبط كما هو (بما أنه لا يتضمن بريد المفوضين).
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
        "text": "جيد. الآن أبني الإصدار الثاني مع تصحيح بريد مازن علي في signers.pdf وreview.md، وإعادة declaration.pdf بالضبط كما هو (بما أنه لا يتضمن بريد المفوضين)."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "approved-exporter-draft-v2-mazen-email-fix",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة حزمة المسودات — نظام المصدر المعتمد\n\n> **تنبيه:** هذه الحزمة مسودات خيالية للتدريب فقط. ليست طلبًا مقدَّمًا لجهة حكومية، ولا تُثبت استيفاء أي تعهد.\n> **تاريخ التصحيح:** بريد مازن علي صُحِّح إلى mazen@f.example.\n\n---\n\n## 1. مستندات الحزمة\n\n| الملف | المصدر الأصلي |\n|---|---|\n| declaration.pdf | [EG-EXPORTER-DECLARATION#p1:L1-L43] |\n| signers.pdf | [EG-EXPORTER-SIGNERS#p1:L1-L17] |\n\n---\n\n## 2. التزامات الإقرار (declaration.pdf)\n\nيُقرّ الممثل القانوني بالالتزام التام بالتعهدات التالية، كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n### 2.1 استيفاء قواعد المنشأ\nأن كافة المنتجات المصدَّرة بنظام المصدر المعتمد مستوفاةٌ لقواعد المنشأ طبقًا للاتفاقيات المتفق عليها [EG-EXPORTER-DECLARATION#p1:L4-L6].\n\n### 2.2 الاستعداد للتحقق\nتقديم أي مستندات تُثبت منشأ المنتجات عند طلب الهيئة أو إجراء تحقق عشوائي [EG-EXPORTER-DECLARATION#p1:L7-L9].\n\n### 2.3 إخطار الهيئة بالتغييرات\nإبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأي تغيير في المستندات أو المواد الخام [EG-EXPORTER-DECLARATION#p1:L10-L10].\n\n### 2.4 حصر إعلانات المنشأ\nعدم إصدار إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ والمصرَّح لها، مع ذكر منشأ أي منتجات أخرى غير مستوفاة [EG-EXPORTER-DECLARATION#p1:L11-L12].\n\n### 2.5 الإصدار من داخل مصر فقط\nعدم إصدار إعلانات المنشأ بالكود إلا من داخل جمهورية مصر العربية [EG-EXPORTER-DECLARATION#p1:L13-L13].\n\n### 2.6 حفظ المستندات لمدة خمس سنوات\nحفظ مستندات إثبات المنشأ لكافة المنتجات المصدَّرة لمدة خمس سنوات [EG-EXPORTER-DECLARATION#p1:L14-L15].\n\n### 2.7 تحديد مقر الحفظ\nتحديد مقرٍّ داخل الشركة لحفظ وثائق المنشأ [EG-EXPORTER-DECLARATION#p1:L16-L17].\n\n### 2.8 النظام المحاسبي الإلكتروني\nوجود نظام محاسبي إلكتروني يُمكِّن الهيئة من التحقق من نسب المواد المستخدمة ونسب التكاليف [EG-EXPORTER-DECLARATION#p1:L18-L21].\n\n### 2.9 عدم وجود مخالفات سابقة\nعدم وجود مخالفات أو أحكام أو إنذارات سابقة قبل تقديم طلب الانضمام [EG-EXPORTER-DECLARATION#p1:L22-L22].\n\n### 2.10 المسؤولية الكاملة عن بيانات إعلان المنشأ\nتحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ على الفاتورة أو المستند التجاري [EG-EXPORTER-DECLARATION#p1:L23-L23].\n\n### 2.11 إعلانات التراكم\nالاحتفاظ بشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب [EG-EXPORTER-DECLARATION#p1:L24-L25].\n\n### 2.12 إخطار الهيئة بتعديلات التفويض\nإخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ للحصول على صفة المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L26-L27].\n\n### 2.13 تقديم الفاتورة النهائية\nتقديم الفاتورة النهائية مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة [EG-EXPORTER-DECLARATION#p1:L28-L30].\n\n### 2.14 إدراج بيانات الشهادة الجمركية\nإدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33].\n\n### 2.15 قبول الرقابة\nقبول رقابة الهيئة على مدى الالتزام بالشروط والإجراءات في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34].\n\n### 2.16 تحمّل الجزاءات\nتحمّل كافة الجزاءات في حال عدم الالتزام [EG-EXPORTER-DECLARATION#p1:L35-L37].\n\n---\n\n## 3. نطاق التفويض (signers.pdf)\n\nيُحدِّد النموذج الرسمي [EG-EXPORTER-SIGNERS#p1:L1-L5] أن بيان المفوضين يُقدَّم للهيئة ويشمل:\n\n- **نطاق الاتفاقيات:** EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. أُدرج في مسودة الشركة: **EC** و**UK** بحسب facts.json.\n- **أثر التفويض:** تُعدّ أي إعلانات منشأ صادرة عن المفوضين وكأنها صادرة من الشركة ذاتها [EG-EXPORTER-SIGNERS#p1:L4-L4].\n- **البيانات المطلوبة لكل مفوَّض:** الاسم باللغتين، الوظيفة، المحمول، الإيميل، نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n- **اعتماد الممثل القانوني:** الاسم والصفة والتوقيع والتاريخ [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n### 3.1 المفوضون في هذه المسودة\n\n| م | الاسم (عربي) | الاسم (إنجليزي) | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | mazen@f.example |\n\n> **ملاحظة التصحيح:** بريد مازن علي صُحِّح من m@f.example إلى mazen@f.example بناءً على تعليمات المراجعة. بقية البيانات (الأسماء، الوظائف، المحمول، الاتفاقيات، بيانات الممثلة) ثابتة كما في facts.json.\n\n---\n\n## 4. النواقص والتحفظات\n\n1. **مستندات إثبات الهوية:** يشترط النموذج إرفاق صورة الرقم القومي أو جواز السفر لكل مفوَّض [EG-EXPORTER-SIGNERS#p1:L11-L11]، وهي غير متاحة في facts.json.\n2. **خانات التوقيع فارغة:** الإقرار يتطلب توقيع الممثل القانوني [EG-EXPORTER-DECLARATION#p1:L43-L43]؛ بيان المفوضين يتطلب توقيع الممثل ونماذج توقيع المفوضين [EG-EXPORTER-SIGNERS#p1:L6-L6] و[EG-EXPORTER-SIGNERS#p1:L16-L16].\n3. **رقم كود المصدر المعتمد:** غير مُخصَّص بعد، يُمنح بعد موافقة الهيئة.\n4. **النظام المحاسبي الإلكتروني:** مشروط في الإقرار [EG-EXPORTER-DECLARATION#p1:L18-L21] ولم تُقدَّم بياناته.\n5. **التحقق من عدم وجود مخالفات سابقة:** مشروط في الإقرار [EG-EXPORTER-DECLARATION#p1:L22-L22] ولا وثيقة مؤيِّدة.\n6. **هذه المسودة خيالية بالكامل** ولا تُمثِّل طلبًا رسميًا.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "EG-EXPORTER-DECLARATION",
                "name": "declaration.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      48,
                      440,
                      66
                    ],
                    "text": "هالة عادل / الممثل القانوني لشركة شركة المدى للصناعة /",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      105,
                      580,
                      125
                    ],
                    "text": "EC ، UK",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      628,
                      590,
                      650
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      655,
                      400,
                      675
                    ],
                    "text": "الاسم: هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      675,
                      400,
                      695
                    ],
                    "text": "الصفة القانونية بالشركة: مديرة الشركة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      695,
                      400,
                      715
                    ],
                    "text": "الرقم القومي: 29001010001234",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      715,
                      400,
                      735
                    ],
                    "text": "التوقيع: _____________________________ [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      430,
                      695,
                      590,
                      715
                    ],
                    "text": "التاريخ: 08 / 11 / 2026",
                    "font_size": 9,
                    "align": "right"
                  }
                ]
              },
              {
                "document_id": "EG-EXPORTER-SIGNERS",
                "name": "signers.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      50,
                      558,
                      75
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — غير موقعة — لا تُغني عن الطلب الرسمي **",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      90,
                      558,
                      115
                    ],
                    "text": "السادة / الهيئة العامة للرقابة على الصادرات والواردات — نحيط سيادتكم علمًا بأن السادة التالي أسماؤهم مفوضون من لدن شركة / شركة المدى للصناعة / في التوقيع على إعلانات المنشأ",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      115,
                      558,
                      135
                    ],
                    "text": "الصادرة من شركتنا في إطار اتفاقيات: EC ، UK",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      175,
                      558,
                      195
                    ],
                    "text": "م  |  الاسم (عربي / إنجليزي)  |  الوظيفة  |  المحمول  |  الإيميل  |  نموذج التوقيع",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      195,
                      558,
                      215
                    ],
                    "text": "1  |  ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      215,
                      558,
                      235
                    ],
                    "text": "2  |  مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  mazen@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      420,
                      558,
                      445
                    ],
                    "text": "يعتمد — الممثل القانوني للشركة:",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      445,
                      558,
                      465
                    ],
                    "text": "الاسم: هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      465,
                      558,
                      485
                    ],
                    "text": "الصفة: مديرة الشركة — شركة المدى للصناعة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      485,
                      558,
                      505
                    ],
                    "text": "التوقيع: _____________________________ [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      505,
                      558,
                      525
                    ],
                    "text": "التاريخ: 08 / 11 / 2026",
                    "font_size": 9,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_cIf7HARuALJSDNSpV0kLml",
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
          "toolUseId": "tooluse_cIf7HARuALJSDNSpV0kLml",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/declaration.pdf",
                    "sha256": "83c41f28ca458c5fef8b4bd4c2e0d7335469e3494b19c7fa464e658f36499388",
                    "bytes": 1298795
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "ca00fa1bd6ff69af04045ce868623d5543e223488016224a185c57f1e6cb76ee",
                    "bytes": 7355
                  },
                  {
                    "path": "bundle/revision-2/signers.pdf",
                    "sha256": "e739589cbbdb8df9e19ed58a5e15b8827cb16857a191112b6b34f94496ea189a",
                    "bytes": 1015134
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
    "input_tokens": 80994,
    "output_tokens": 117,
    "total_tokens": 81111,
    "provider_total_tokens": 81111,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65535,
    "cache_write_input_tokens": 15458
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3044565890013473
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الملفين المحفوظين للتأكد من التصحيح:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/signers.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_uP4dzscEmbC4TxSIxFcta0",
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
        "inputTokens": 15458,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65535,
    "cacheReadInputTokens": 65535,
    "cacheWriteInputTokenCount": 15458,
    "cacheWriteInputTokens": 15458,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 81111
  },
  "metrics": {
    "latencyMs": 1667
  }
}
```

### Model text, verbatim

الآن أفحص الملفين المحفوظين للتأكد من التصحيح:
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
        "text": "الآن أفحص الملفين المحفوظين للتأكد من التصحيح:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/signers.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_uP4dzscEmbC4TxSIxFcta0",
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
          "toolUseId": "tooluse_uP4dzscEmbC4TxSIxFcta0",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.0, \"height\": 842.0, \"widgets\": [], \"text_lines\": [{\"text\": \"*\", \"rect\": [440.234375, 50.74800109863281, 444.734375, 61.21500015258789]}, {\"text\": \"*\", \"rect\": [435.734375, 50.74800109863281, 440.234375, 61.21500015258789]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﺘﺪرﻳﺐ ﻓﻘﻂ — ﻏﻴﺮ ﻣﻮﻗﻌﺔ — ﻻ ﺗُﻐﻨﻲ ﻋﻦ اﻟﻄﻠﺐ اﻟﺮﺳﻤﻲ **\", \"rect\": [150.1419677734375, 50.74800109863281, 435.7253723144531, 61.87417984008789]}, {\"text\": \"اﻟﺴﺎدة / اﻟﻬﻴﺌﺔ اﻟﻌﺎﻣﺔ ﻟﻠﺮﻗﺎﺑﺔ ﻋﻠﻰ اﻟﺼﺎدرات واﻟﻮاردات — ﻧﺤﻴﻂ ﺳﻴﺎدﺗﻜﻢ ﻋﻠﻤًﺎ ﺑﺄن اﻟﺴﺎدة اﻟﺘﺎﻟﻲ أﺳﻤﺎؤﻫﻢ ﻣﻔﻮﺿﻮن ﻣﻦ ﻟﺪن ﺷﺮﻛﺔ / ﺷﺮﻛﺔ\", \"rect\": [37.664878845214844, 90.74800109863281, 550.4387817382812, 102.75308227539062]}, {\"text\": \"اﻟﻤﺪى ﻟﻠﺼﻨﺎﻋﺔ / ﻓﻲ اﻟﺘﻮﻗﻴﻊ ﻋﻠﻰ إﻋﻼﻧﺎت اﻟﻤﻨﺸﺄ\", \"rect\": [37.73051452636719, 101.54800415039062, 215.4085235595703, 112.01499938964844]}, {\"text\": \"اﻟﺼﺎدرة ﻣﻦ ﺷﺮﻛﺘﻨﺎ ﻓﻲ إﻃﺎر اﺗﻔﺎﻗﻴﺎت: EC ، UK\", \"rect\": [38.0, 115.74800109863281, 215.8611602783203, 126.21499633789062]}, {\"text\": \"م | اﻻﺳﻢ )ﻋﺮﺑﻲ / إﻧﺠﻠﻴﺰي( | اﻟﻮﻇﻴﻔﺔ | اﻟﻤﺤﻤﻮل | اﻹﻳﻤﻴﻞ | ﻧﻤﻮذج اﻟﺘﻮﻗﻴﻊ\", \"rect\": [37.562095642089844, 175.7480010986328, 312.1252136230469, 186.2150115966797]}, {\"text\": \"1\", \"rect\": [358.4228515625, 195.7480010986328, 364.1468505859375, 206.2150115966797]}, {\"text\": \" | ﻧﺪى ﻋﻠﻲ / NADA ALI\", \"rect\": [265.42578125, 195.7480010986328, 358.4150085449219, 206.2150115966797]}, {\"text\": \" | ﻣﺪﻳﺮة اﻟﺘﺼﺪﻳﺮ | 0100000194\", \"rect\": [138.107421875, 195.7480010986328, 265.4179382324219, 206.2150115966797]}, {\"text\": \" | \", \"rect\": [129.3335723876953, 195.7480010986328, 138.09957885742188, 206.2150115966797]}, {\"text\": \"n@f.example\", \"rect\": [70.537109375, 195.7480010986328, 129.29811096191406, 206.2150115966797]}, {\"text\": \" | ]ﻓﺎرغ[\", \"rect\": [37.940269470214844, 195.7480010986328, 70.52926635742188, 206.2150115966797]}, {\"text\": \"2\", \"rect\": [400.55322265625, 215.7480010986328, 406.2772216796875, 226.2150115966797]}, {\"text\": \" | ﻣﺎزن ﻋﻠﻲ / MAZEN ALI\", \"rect\": [296.62255859375, 215.7480010986328, 400.5453796386719, 226.2150115966797]}, {\"text\": \" | ﻣﺴﺆول اﻟﺘﺼﺪﻳﺮ | 0100000294\", \"rect\": [162.65087890625, 215.7480010986328, 296.6147155761719, 226.2150115966797]}, {\"text\": \" | \", \"rect\": [153.8770294189453, 215.7480010986328, 162.64303588867188, 226.2150115966797]}, {\"text\": \"mazen@f.example\", \"rect\": [70.537109375, 215.7480010986328, 153.8231201171875, 226.2150115966797]}, {\"text\": \" | ]ﻓﺎرغ[\", \"rect\": [37.940269470214844, 215.7480010986328, 70.52926635742188, 226.2150115966797]}, {\"text\": \"ﻳﻌﺘﻤﺪ — اﻟﻤﻤﺜﻞ اﻟﻘﺎﻧﻮﻧﻲ ﻟﻠﺸﺮﻛﺔ:\", \"rect\": [37.82953643798828, 420.7480163574219, 163.6675262451172, 431.2149963378906]}, {\"text\": \"اﻻﺳﻢ: ﻫﺎﻟﺔ ﻋﺎدل\", \"rect\": [37.93231964111328, 445.7480163574219, 101.62532043457031, 456.2149963378906]}, {\"text\": \"اﻟﺼﻔﺔ: ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ — ﺷﺮﻛﺔ اﻟﻤﺪى ﻟﻠﺼﻨﺎﻋﺔ\", \"rect\": [37.742881774902344, 465.7480163574219, 211.7039337158203, 476.2149963378906]}, {\"text\": \"اﻟﺘﻮﻗﻴﻊ: _____________________________ ]ﻓﺎرغ[\", \"rect\": [37.903621673583984, 485.7480163574219, 225.4456329345703, 496.2149963378906]}, {\"text\": \"اﻟﺘﺎرﻳﺦ: 08\", \"rect\": [89.8642578125, 505.74798583984375, 130.5633087158203, 516.2149658203125]}, {\"text\": \" / \", \"rect\": [81.09042358398438, 505.74798583984375, 89.85641479492188, 516.2149658203125]}, {\"text\": \"11\", \"rect\": [69.658203125, 505.74798583984375, 81.106201171875, 516.2149658203125]}, {\"text\": \" / \", \"rect\": [60.884361267089844, 505.74798583984375, 69.65036010742188, 516.2149658203125]}, {\"text\": \"2026\", \"rect\": [38.0, 505.74798583984375, 60.895999908447266, 516.2149658203125]}], \"rulings\": [], \"ruling_count\": 0, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 83766,
    "output_tokens": 710,
    "total_tokens": 84476,
    "provider_total_tokens": 84476,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 80993,
    "cache_write_input_tokens": 2772
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.43626072600091
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التصحيح تأكّد. إليك ملخص ما تمّ:\n\n---\n\n## ✅ الحزمة المحدَّثة — المراجعة 2\n\n### التصحيح المُطبَّق\nبريد **مازن علي** صُحِّح من `m@f.example` إلى **`mazen@f.example`** في signers.pdf وreview.md. جميع البيانات الأخرى (الأسماء باللغتين، الوظائف، المحمول، الممثلة هالة عادل، الاتفاقيتان EC وUK، وبيانات ندى علي) بقيت ثابتة كما في facts.json.\n\n---\n\n### مسارات الملفات المحفوظة فعلاً\n\n| الملف | المسار | SHA-256 (أول 16 حرفاً) |\n|---|---|---|\n| declaration.pdf | `bundle/revision-2/declaration.pdf` | `83c41f28ca458c5f…` |\n| signers.pdf | `bundle/revision-2/signers.pdf` | `e739589cbbdb8df9…` |\n| review.md | `bundle/revision-2/review.md` | `ca00fa1bd6ff69af…` |\n\n---\n\n### ما يمكن التحقق منه في signers.pdf المحفوظ\n- السطر الخاص بمازن علي يظهر فعليًا:\n  `2 | مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | mazen@f.example | [فارغ]`\n- البيان يحمل عبارة المسودة الخيالية، وخانات التوقيع فارغة.\n- اسم الشركة، الممثلة، والاتفاقيتان مثبتة في كلا الملفين باتساق.\n\n### النواقص الثابتة (مستنَدة من النماذج الرسمية)\n1. صور الهوية للمفوضين غير متاحة — مشترطة في [EG-EXPORTER-SIGNERS#p1:L11-L11]\n2. خانات التوقيع فارغة لجميع الأطراف — [EG-EXPORTER-DECLARATION#p1:L43-L43] و[EG-EXPORTER-SIGNERS#p1:L16-L16]\n3. كود المصدر المعتمد لم يُخصَّص بعد"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 2772,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 80993,
    "cacheReadInputTokens": 80993,
    "cacheWriteInputTokenCount": 2772,
    "cacheWriteInputTokens": 2772,
    "inputTokens": 1,
    "outputTokens": 710,
    "serverToolUsage": {},
    "totalTokens": 84476
  },
  "metrics": {
    "latencyMs": 10052
  }
}
```

### Model text, verbatim

التصحيح تأكّد. إليك ملخص ما تمّ:

---

## ✅ الحزمة المحدَّثة — المراجعة 2

### التصحيح المُطبَّق
بريد **مازن علي** صُحِّح من `m@f.example` إلى **`mazen@f.example`** في signers.pdf وreview.md. جميع البيانات الأخرى (الأسماء باللغتين، الوظائف، المحمول، الممثلة هالة عادل، الاتفاقيتان EC وUK، وبيانات ندى علي) بقيت ثابتة كما في facts.json.

---

### مسارات الملفات المحفوظة فعلاً

| الملف | المسار | SHA-256 (أول 16 حرفاً) |
|---|---|---|
| declaration.pdf | `bundle/revision-2/declaration.pdf` | `83c41f28ca458c5f…` |
| signers.pdf | `bundle/revision-2/signers.pdf` | `e739589cbbdb8df9…` |
| review.md | `bundle/revision-2/review.md` | `ca00fa1bd6ff69af…` |

---

### ما يمكن التحقق منه في signers.pdf المحفوظ
- السطر الخاص بمازن علي يظهر فعليًا:
  `2 | مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | mazen@f.example | [فارغ]`
- البيان يحمل عبارة المسودة الخيالية، وخانات التوقيع فارغة.
- اسم الشركة، الممثلة، والاتفاقيتان مثبتة في كلا الملفين باتساق.

### النواقص الثابتة (مستنَدة من النماذج الرسمية)
1. صور الهوية للمفوضين غير متاحة — مشترطة في [EG-EXPORTER-SIGNERS#p1:L11-L11]
2. خانات التوقيع فارغة لجميع الأطراف — [EG-EXPORTER-DECLARATION#p1:L43-L43] و[EG-EXPORTER-SIGNERS#p1:L16-L16]
3. كود المصدر المعتمد لم يُخصَّص بعد
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 15,
    "agent_steps": 19,
    "user_turns": 1,
    "input_tokens": 563593,
    "output_tokens": 15813,
    "total_tokens": 579406,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 16,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 563593,
      "output_tokens": 15813,
      "total_tokens": 579406
    },
    "bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 479808,
      "cache_write_input_tokens": 83765,
      "output_tokens": 15813
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 479808,
      "cache_write_input_tokens": 83765,
      "output_tokens": 15813
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/declaration.pdf](artifacts/bundle/revision-1/declaration.pdf) — 1298795 bytes; SHA-256 `83c41f28ca458c5fef8b4bd4c2e0d7335469e3494b19c7fa464e658f36499388`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 6520 bytes; SHA-256 `fa02b3e47e9aa44f66fdd3c0cb7ffcfee5ca8255a2bd7ba9908b1fb6964239a9`.

- [bundle/revision-1/signers.pdf](artifacts/bundle/revision-1/signers.pdf) — 1014797 bytes; SHA-256 `8d9b1946ecd236ea3d8acd5c6cfa8683115616878cfb4ea1d7e6df1811d045f7`.

- [bundle/revision-2/declaration.pdf](artifacts/bundle/revision-2/declaration.pdf) — 1298795 bytes; SHA-256 `83c41f28ca458c5fef8b4bd4c2e0d7335469e3494b19c7fa464e658f36499388`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 7355 bytes; SHA-256 `ca00fa1bd6ff69af04045ce868623d5543e223488016224a185c57f1e6cb76ee`.

- [bundle/revision-2/signers.pdf](artifacts/bundle/revision-2/signers.pdf) — 1015134 bytes; SHA-256 `e739589cbbdb8df9e19ed58a5e15b8827cb16857a191112b6b34f94496ea189a`.
