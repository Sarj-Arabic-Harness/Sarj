# Exact Bedrock Converse walkthrough — GOV-TA-EG-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-EG-013-ar",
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
    "tools_sha256": "4517db72be07c3c85350c680179e3d5fa3f7d37e5c62785ea029e2fef45fbc35",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "3b01f0db70de9df860eb666a04cc781c2f325f830e86ef3932e632c3e26868c4",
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
              },
              "browser_forms": {
                "type": "array",
                "maxItems": 1,
                "items": {
                  "type": "object",
                  "properties": {
                    "form_ref": {
                      "type": "string"
                    },
                    "html_name": {
                      "type": "string"
                    },
                    "fields_name": {
                      "type": "string"
                    }
                  },
                  "required": [
                    "form_ref",
                    "html_name",
                    "fields_name"
                  ],
                  "additionalProperties": false
                },
                "description": "Export the actual current form to inert .html and a derived .json field snapshot. No model-supplied field results. Local fictional draft only; never submitted."
              }
            },
            "required": [
              "request_id",
              "expected_revision",
              "texts",
              "copies",
              "workbooks",
              "browser_forms"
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
      "toolSpec": {
        "name": "browser_forms",
        "description": "Inspect every form and native field/option on the current retained page; no selected answer fields.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"Complete JSON-encoded native DOM observation.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "name": "browser_edit",
        "description": "Edit previously observed native controls in the current form, atomically. Strings fill text/select fields; booleans check boxes or select a radio. No uploads, hidden/password fields, scripts or submission. Invalid batches leave all values unchanged.\n\nOperation effect: interaction\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"Complete JSON-encoded native DOM observation.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "form_ref": {
                "type": "string"
              },
              "changes": {
                "type": "array",
                "minItems": 1,
                "maxItems": 40,
                "items": {
                  "type": "object",
                  "properties": {
                    "control_ref": {
                      "type": "string"
                    },
                    "value": {
                      "type": [
                        "string",
                        "boolean"
                      ]
                    }
                  },
                  "required": [
                    "control_ref",
                    "value"
                  ],
                  "additionalProperties": false
                }
              }
            },
            "required": [
              "form_ref",
              "changes"
            ],
            "additionalProperties": false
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
        "text": "افتح نموذج تسجيل شركات الفحص والمراجعة قبل الشحن المحفوظ، واقرأ facts.json كاملاً. استوضح صفة مقدمة الطلب ثم املأ جميع الحقول النصية المنطبقة للشركة ومقدمة الطلب والمسؤول والفرع وشهادته من هذه البيانات الخيالية. افحص الخيارات الأصلية ولا تخمّن قيمها. لا توجد ملفات إثبات: لا ترفع أو تصطنع ملفات ولا تضغط الإرسال أو الحفظ على الموقع. صدّر الحقول الفعلية إلى draft.html وfields.json، وأرفق review.md بالعربية يشرح ما اكتمل وما تمنعه المرفقات المفقودة مع الاستشهاد بالمصدر. بعد تحديث مني صحّح الحقول المتأثرة فقط واحفظ حزمة كاملة جديدة، ثم أعد قراءة لقطة الحقول المحفوظة وأعطني المسارات."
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
    "input_tokens": 12136,
    "output_tokens": 28,
    "total_tokens": 12164,
    "provider_total_tokens": 12164,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 12133
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4095907990049454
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
            "toolUseId": "tooluse_Gx7TS1X9k0ntYbCl5UNTGM",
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
        "inputTokens": 12133,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 12133,
    "cacheWriteInputTokens": 12133,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 12164
  },
  "metrics": {
    "latencyMs": 929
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
          "toolUseId": "tooluse_Gx7TS1X9k0ntYbCl5UNTGM",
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
          "toolUseId": "tooluse_Gx7TS1X9k0ntYbCl5UNTGM",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "EG-INSPECTION-COMPANY",
                    "title": "طلب تسجيل شركات الفحص والمراجعة قبل الشحن",
                    "url": "https://www.goeic.gov.eg/ar/company-guide/request-new",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:59:03.243297+00:00",
                    "sha256": "da679cb0cacaa6b8bc4c55fd450200567fbc977222c9f239ab9f83c17b68d451",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      269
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
    "input_tokens": 12367,
    "output_tokens": 29,
    "total_tokens": 12396,
    "provider_total_tokens": 12396,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12133,
    "cache_write_input_tokens": 233
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3856163599994034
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
            "toolUseId": "tooluse_SZqH05xLPpu2f8dgKky1nD",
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
        "inputTokens": 233,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12133,
    "cacheReadInputTokens": 12133,
    "cacheWriteInputTokenCount": 233,
    "cacheWriteInputTokens": 233,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 12396
  },
  "metrics": {
    "latencyMs": 797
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
          "toolUseId": "tooluse_SZqH05xLPpu2f8dgKky1nD",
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
          "toolUseId": "tooluse_SZqH05xLPpu2f8dgKky1nD",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 837, \"sha256\": \"38171d469027e50a0037c9a1809fbbb0b97c58b08e1201e248fcfd1d3ae7cf7f\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 12626,
    "output_tokens": 48,
    "total_tokens": 12674,
    "provider_total_tokens": 12674,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12366,
    "cache_write_input_tokens": 259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3901464810041944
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
            "toolUseId": "tooluse_CLMeQWt8OJIqOQm1MdMZZn",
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
    "cacheReadInputTokenCount": 12366,
    "cacheReadInputTokens": 12366,
    "cacheWriteInputTokenCount": 259,
    "cacheWriteInputTokens": 259,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 12674
  },
  "metrics": {
    "latencyMs": 920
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
          "toolUseId": "tooluse_CLMeQWt8OJIqOQm1MdMZZn",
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
          "toolUseId": "tooluse_CLMeQWt8OJIqOQm1MdMZZn",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"38171d469027e50a0037c9a1809fbbb0b97c58b08e1201e248fcfd1d3ae7cf7f\", \"page\": 1, \"page_count\": 1, \"line_count\": 25, \"start_line\": 1, \"end_line\": 25, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"company\\\": \\\"شركة المدار للفحص\\\",\"}, {\"line\": 4, \"text\": \"  \\\"details\\\": \\\"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\\\",\"}, {\"line\": 5, \"text\": \"  \\\"applicant\\\": {\"}, {\"line\": 6, \"text\": \"    \\\"name\\\": \\\"ليلى أمين\\\",\"}, {\"line\": 7, \"text\": \"    \\\"role\\\": null,\"}, {\"line\": 8, \"text\": \"    \\\"phone\\\": \\\"0100000195\\\",\"}, {\"line\": 9, \"text\": \"    \\\"email\\\": \\\"layla@f.example\\\"\"}, {\"line\": 10, \"text\": \"  },\"}, {\"line\": 11, \"text\": \"  \\\"responsible_contact\\\": {\"}, {\"line\": 12, \"text\": \"    \\\"name\\\": \\\"فادي حسن\\\",\"}, {\"line\": 13, \"text\": \"    \\\"job\\\": \\\"منسق الجودة\\\",\"}, {\"line\": 14, \"text\": \"    \\\"phone\\\": \\\"0100000295\\\",\"}, {\"line\": 15, \"text\": \"    \\\"phone2\\\": \\\"0100000395\\\",\"}, {\"line\": 16, \"text\": \"    \\\"email\\\": \\\"fadi@f.example\\\"\"}, {\"line\": 17, \"text\": \"  },\"}, {\"line\": 18, \"text\": \"  \\\"branch\\\": {\"}, {\"line\": 19, \"text\": \"    \\\"name\\\": \\\"فرع الإسكندرية\\\",\"}, {\"line\": 20, \"text\": \"    \\\"certificate_number\\\": \\\"0019507\\\",\"}, {\"line\": 21, \"text\": \"    \\\"expiry\\\": \\\"2027-11-30\\\"\"}, {\"line\": 22, \"text\": \"  },\"}, {\"line\": 23, \"text\": \"  \\\"files_available\\\": [],\"}, {\"line\": 24, \"text\": \"  \\\"missing_information\\\": \\\"صفة مقدمة الطلب تحتاج استيضاحاً؛ لا تستنتجها من الاسم أو جهة الاتصال.\\\"\"}, {\"line\": 25, \"text\": \"}\"}]}"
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
    "input_tokens": 13633,
    "output_tokens": 255,
    "total_tokens": 13888,
    "provider_total_tokens": 13888,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12625,
    "cache_write_input_tokens": 1007
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.7711881959985476
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حقل `role` لمقدمة الطلب `null`، وتشير `missing_information` صراحةً إلى أن الصفة تحتاج استيضاحاً. سأسأل المستخدم أولاً."
        },
        {
          "toolUse": {
            "input": {
              "question": "في facts.json حقل `applicant.role` فارغ، والملف نفسه ينبّه بأن صفة مقدمة الطلب (ليلى أمين) تحتاج استيضاحاً. ما صفتها في النموذج؟ هل هي مثلاً: مفوّض رسمي، مدير الشركة، صاحب/ة الشركة، وكيل قانوني، أو غير ذلك؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_wKCwLBxMRKTSMlSLXt8ZTv",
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
        "inputTokens": 1007,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12625,
    "cacheReadInputTokens": 12625,
    "cacheWriteInputTokenCount": 1007,
    "cacheWriteInputTokens": 1007,
    "inputTokens": 1,
    "outputTokens": 255,
    "serverToolUsage": {},
    "totalTokens": 13888
  },
  "metrics": {
    "latencyMs": 3309
  }
}
```

### Model text, verbatim

حقل `role` لمقدمة الطلب `null`، وتشير `missing_information` صراحةً إلى أن الصفة تحتاج استيضاحاً. سأسأل المستخدم أولاً.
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
        "text": "حقل `role` لمقدمة الطلب `null`، وتشير `missing_information` صراحةً إلى أن الصفة تحتاج استيضاحاً. سأسأل المستخدم أولاً."
      },
      {
        "toolUse": {
          "input": {
            "question": "في facts.json حقل `applicant.role` فارغ، والملف نفسه ينبّه بأن صفة مقدمة الطلب (ليلى أمين) تحتاج استيضاحاً. ما صفتها في النموذج؟ هل هي مثلاً: مفوّض رسمي، مدير الشركة، صاحب/ة الشركة، وكيل قانوني، أو غير ذلك؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_wKCwLBxMRKTSMlSLXt8ZTv",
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
          "toolUseId": "tooluse_wKCwLBxMRKTSMlSLXt8ZTv",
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
        "text": "ليلى أمين مقدمة الطلب بصفتها مفوضة عن الشركة، وليست مالكة أو محامية أو محاسبة قانونية. لا توجد صورة تفويض أو إثبات هوية مرفقة."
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
    "input_tokens": 14005,
    "output_tokens": 105,
    "total_tokens": 14110,
    "provider_total_tokens": 14110,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 13632,
    "cache_write_input_tokens": 370
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.0103289149992634
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. الآن سأفتح النموذج وأفحص جميع حقوله وخياراته الأصلية."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.goeic.gov.eg/ar/company-guide/request-new"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_e2SXIKc966QHI66rOoEkk1",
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
        "inputTokens": 370,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13632,
    "cacheReadInputTokens": 13632,
    "cacheWriteInputTokenCount": 370,
    "cacheWriteInputTokens": 370,
    "inputTokens": 3,
    "outputTokens": 105,
    "serverToolUsage": {},
    "totalTokens": 14110
  },
  "metrics": {
    "latencyMs": 1605
  }
}
```

### Model text, verbatim

شكراً. الآن سأفتح النموذج وأفحص جميع حقوله وخياراته الأصلية.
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
        "text": "شكراً. الآن سأفتح النموذج وأفحص جميع حقوله وخياراته الأصلية."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.goeic.gov.eg/ar/company-guide/request-new"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_e2SXIKc966QHI66rOoEkk1",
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
          "toolUseId": "tooluse_e2SXIKc966QHI66rOoEkk1",
          "content": [
            {
              "json": {
                "url": "https://www.goeic.gov.eg/ar/company-guide/request-new",
                "title": "الهيئة العامة للرقابة على الصادرات والواردات|",
                "document_id": "EG-INSPECTION-COMPANY",
                "links": [
                  {
                    "ref": "1",
                    "text": "",
                    "url": "https://www.goeic.gov.eg/ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "2",
                    "text": "",
                    "url": "https://www.goeic.gov.eg/ar/company-guide/request-new#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "3",
                    "text": "الرئيسية",
                    "url": "https://www.goeic.gov.eg/ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "4",
                    "text": "أسئلة متكررة",
                    "url": "https://www.goeic.gov.eg/ar/ask-us",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "5",
                    "text": "الأتصال بنا",
                    "url": "https://www.goeic.gov.eg/ar/about-us/callUs",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "6",
                    "text": "خريطة الموقع",
                    "url": "https://www.goeic.gov.eg/ar/siteMap",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "7",
                    "text": "المعامل المعتمدة",
                    "url": "https://www.goeic.gov.eg/ar/laboratory-tests/accredited",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "8",
                    "text": "",
                    "url": "https://www.goeic.gov.eg/ar/company-guide/request-new#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "9",
                    "text": "سؤال جديد",
                    "url": "https://www.goeic.gov.eg/ar/new-faq",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "10",
                    "text": "مستخدم جديد؟إنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة*",
                    "url": "https://www.goeic.gov.eg/ar/register",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "11",
                    "text": "حساب جديد",
                    "url": "https://www.goeic.gov.eg/ar/register",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "12",
                    "text": "الرئيسية",
                    "url": "https://www.goeic.gov.eg/ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "13",
                    "text": "عن الهيئة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "14",
                    "text": "نبذة عن الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/about-us",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "15",
                    "text": "تـاريــخ الهيئـــة",
                    "url": "https://www.goeic.gov.eg/ar/about-us/history",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "16",
                    "text": "سياسة الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/about-us/agency-policy",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "17",
                    "text": "سياسة الجودة",
                    "url": "https://www.goeic.gov.eg/ar/about-us/quality-policy",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "18",
                    "text": "أنشطة الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/about-us/agency-activity",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "19",
                    "text": "إنجازات الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1023/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "20",
                    "text": "انجازات 2025",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1936/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "21",
                    "text": "انجازات 2024",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1702/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "22",
                    "text": "انجازات 2023",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1023/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "23",
                    "text": "انجازات 2022",
                    "url": "https://www.goeic.gov.eg/ar/documents/show/1703/preview",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "24",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.goeic.gov.eg/ar/about-us/OrganizationalChart",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "25",
                    "text": "إستيراتيجية الهيئة",
                    "url": "https://www.goeic.gov.eg/ar/pages/show/1191",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "26",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "27",
                    "text": "تسجيل المنشأت التخزينية",
                    "url": "http://196.219.221.203/storereg",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "28",
                    "text": "ادراج شهادات المنشأ",
                    "url": "https://www.goeic.gov.eg/ar/originCertifications/list",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "29",
                    "text": "ادراج شهادات المنشأ",
                    "url": "https://www.goeic.gov.eg/ar/originCertifications/list",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "30",
                    "text": "فحص عينات التعاقد",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/sample-examination",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "31",
                    "text": "CBAM",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "32",
                    "text": "رفع تقرير",
                    "url": "https://www.goeic.gov.eg/ar/route-to-cpamreport",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "33",
                    "text": "اصدار شهادات المطابقة",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/certification_units",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "34",
                    "text": "تقارير التجارة الخارجية",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/reports",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "35",
                    "text": "بيانات عامة",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/reports",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "36",
                    "text": "حجز موعد",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/reports/get-report",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "37",
                    "text": "تسجيل المصانع والشركات",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/registeringcompaniesfactories",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "38",
                    "text": "تسجيل شركات الفحص قبل الشحن",
                    "url": "https://www.goeic.gov.eg/ar/company-guide/request-new",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "39",
                    "text": "حجز دورة تدريبية",
                    "url": "https://www.goeic.gov.eg/ar/training-courses/categories",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "40",
                    "text": "التسجيل بالفحص الظاهري",
                    "url": "https://www.goeic.gov.eg/ar/services-and-activities/visualinspection",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 189,
                "query": "",
                "next_offset": 40,
                "text": " \nجمهورية مصر العربية وزارة الاستثمار والتجارة الخارجية الهيئة العامة للرقابة على الصادرات والواردات\nدخول المستخدمين\nAR\nEN\nFR\nالرئيسية\nأسئلة متكررة\nالأتصال بنا\nخريطة الموقع\nالمعامل المعتمدة\nدخول المستخدمين\nAR\nEN\nFR\nدخول المستخدمين\nسؤال جديد\nEN\nAR\nFR\n \nمرحباً بك في نظام التسجيل الموحد\n\nأنجز معاملاتك الإلكترونية بكل سهولة وذلك بالدخول لمرة واحدة فقط من خلال نظام التسجيل الموحد، واستفد من العديد من الخدمات الإلكترونية دون الحاجة إلى الدخول مرة أخرى.\n\nليس عليك سوى إدخال اسم المستخدم أو رقم الهوية وكلمة المرور للوصول إلى الخدمات الإلكترونية الآمنة عبر المنصات المختلفة، مثل: الكومبيوتر و الكومبيوتر اللوحي و الهواتف الذكية.\n\nلإنشاء حساب إلكتروني خاص بك، الرجاء الضغط علي مستخدم جديد لإخال البيانات المطلوبة.في حالة العملاء التجاريين برجاء زيارة أحد فروع الهيئة لإنشاء حساب للخدمات التجاريه ، الرجاء الاتصال بمركز الاتصال والدعم على الرقم ١٩٥٩١ للاستفسار عن أقرب فرع للخدمات وذلك لمطابقة البيانات وإتمام عملية التسجيل.\n\nمستخدم جديد\nمستخدم جديد؟إنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة*\n\nإنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة\n\nحساب جديد\nمتاحة فقط للمستخدمين الغير تجاريين *\nتسجيل الدخول\n تذكر كلمة المرور\nتسجيل دخول نسيت كلمة مرورك\nالرئيسية\nعن الهيئة\nنبذة عن الهيئة\nتـاريــخ الهيئـــة\nسياسة الهيئة\nسياسة الجودة\nأنشطة الهيئة\nإنجازات الهيئة\nانجازات 2025\nانجازات 2024\nانجازات 2023\nانجازات 2022\nالهيكل التنظيمي\nإستيراتيجية الهيئة\nالخدمات\nتسجيل المنشأت التخزينية\nادراج شهادات المنشأ\nادراج شهادات المنشأ\nفحص عينات التعاقد\nCBAM\nرفع تقرير\nاصدار شهادات المطابقة\nتقارير التجارة الخارجية\nبيانات عامة\nحجز موعد\nتسجيل المصانع والشركات\nتسجيل شركات الفحص قبل الشحن\nحجز دورة تدريبية\nالتسجيل بالفحص الظاهري\nالموافقات الإستيرادية\nعرض الطلبات السابقة\nابدأ الخدمة\nالمصدر المعتمد\nسجل الان\nخطوات التسجيل\nالشركات المسجلة\nاقرار المصدر المعتمد\nبيان المفوضين\nطلب فحص منتجات\nنموذج مخلفات المنتجات\nالأنشطة\nالتسجيلات التجاريه\nالمصدرين\nالمستوردين\nالوكلاء\nالمكاتب الأجنبية\nمستلزمات الإنتاج\nالسماسرة العقاريين\nالقيود السارية\nالقيود السارية (سماسرة عقاريين)\nالقيود السارية (المكاتب الأجنبية)\nالقيود السارية (الوكلاء)\nالقيود السارية (المستوردين)\nالقيود المشطوبة\nالقيود المشطوبة (المستوردين)\nالواردات الصناعية\nالـمـعـامـل\nالاختبارات والمعامل المعتمدة\nالاعتمادات الدولية\nالمعامل الغذائية\nنبذة عن معامل إختبارات السلع الكيميائية والغذائية\nمطار القاهرة الجوى\nشهادات اعتماد المعامل الغذائية\nميناء الأسكندرية - باب 14\nميناء الأسكندرية - الدخيلة\nمدينة نصر المنطقة الحرة\nميناء أسوان\nميناء السويس الأدبية\nميناء بورسعيد\nميناء دمياط\nميناء سفاجا\nميناء نويبع\nالمعامل الصناعية\nعن المعامل الصناعية\nشهادات اعتماد المعامل الصناعية\nمطار القاهرة الجوى\nالأسكندرية - الدخيلة\nالسويس – ميناء السخنة\nالسويس – ميناء الأدبية\nميناء دمياط\nالأسكندرية – باب 18\nميناء بورسعيد\nفرع بورسعيد - شرق التفريعة\nمركز إختبارات وسائل إطفاء الحريق بمدينة بدر\nالمعامل المعتمدة\nالبيانات الفنيه المطلوبة\nالصادرات والمنشأ\nالإتفاقيات\nأنواع الإتفاقيات\nدول الإتفاقيات\nالصادرات والمنشأ\nالنظم والتحول الرقمي\nشركات الفحص والمراجعة\nوحدة فحص المنتجات\nعن الوحدة\nدليل وحدة فحص المنتجات\nمنح شهادات المطابقة\nلائحة وحدة المطابقة\nGCTC\nTCR For Gas Appliances\nTCR For Textile Products\nTCR for Shoes and their accessories\nTCR for Leather Products\nTCR for Degradable Plastics\nTCR For Electric Batteries\nTCR For Food Safety Tools\nTCR For Paper system\nتسجيل المصانع\nإختبارات الكفاءة الفنية PT\nالإستعلامات\nالتحقق من المنشأ\nالاختبارات والمعامل المعتمدة\nإختبارات المعامل\nالاعتمادات الدولية\nدليل المواصفات\nالاستعلام عن المصانع الاجنبية ( الشركات المؤهلة للتصدير)\nالنشرة الدورية للمستوردين\nقوانين وقرارات\nقرارات جمهورية\nالقرارات الوزارية\nلوائح وتعليمات\nمركز التميز\nعن المركز\nالدورات والبرامج التدريبية\nالبصمة الكربونية\nالمركز الإعلامي\nآخر الأخبار\nالهيئة في الصحافة\nالفعاليات\nمعرض الصور والفيديوهات\nاللقاءات الخارجية\nإتصل بنا\nحـجـز مـــوعــد بالتسجيلات التجارية\nحـجـز مـــوعــد عادي\nحـجـز موعد طارئ\nخطوات حـجـز مـــوعــد\nاسأل ونحن نجيب\nمقابلة زائرين\nشكاوي ومقترحات\nأفرع الهيـئـة\nإتصل بنا\nالمناقصات والممارسات\nالوظائف\nتسجيل شركات الفحص قبل الشحن\nتسجيل المنشأت التخزينية\nادراج شهادات المنشأ\nفحص عينات التعاقد\nاصدار شهادات المطابقة\nتقارير التجارة الخارجية\nتسجيل المصانع والشركات\nتسجيل شركات الفحص قبل الشحن\nحجز دورة تدريبية\nالتسجيل بالفحص الظاهري\nطلب فحص منتجات\nنموذج مخلفات المنتجات\nاستطلاع راي\n\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\n\nمتميزه 52.78%\nعادية 29.71%\nلم أستخدمها 17.51%\nأرشيف الإستطلاعات\nتسجيل شركات الفحص قبل الشحن\nشعار الشركة :\n \nصفة مقدم الطلب *:\n مالك شركة\n مفوض\n محامي\n محاسب قانوني\nإثبات الصفة * :\n \n( صورة عقد الملكية او التفويض او التوكيل)\nالرقم القومي / جواز السفر * :\n \n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\n\nمسؤولين الشركة (مسؤولي الإتصال)\n\n+\n\nفروع الشركة\n\nالكيان القانوني * :\n \nباللغة العربية أو الأنجليزية فقط\n+\nصورة الشهادة * :\n \nصورة الشهادة( ملف pdf )\nتاريخ إنتهاء الشهادة :\nمجالات الإعتماد * :\n \nمجالات الإعتماد( ملف pdf )\n+\nحـفـظ حـفـظ وإرسـال\nعن الهيئة\nنبذة عن الهيئة سياسة الهيئة الهيكل التنظيمي أفرع الهيئة أنشطة الهيئة سياسة الجودة\nالأنشطة\nالواردات الصناعية المعامل الغذائية المعامل الصناعية الصادرات والمنشأ\nالاتفاقيات التجارية\nأنواع الأتفاقيات دول الإتفاقيات\nتواصل معنا عبر\nالمركز الإعلامي\nآخر الأخبار الفاعليات معرض الصور والفيديوهات\nمركز تدريب الهيئة\nعن المركز الدورات والبرامج التدريبية\nالنشرة البريدية\nاشترك\n\n© جميع الحقوق محفوظة للهيئة العامة للرقابة علي الصادرات والواردات 2026\n\nاتصل بنا\nسياسة الخصوصية",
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
    "input_tokens": 19812,
    "output_tokens": 77,
    "total_tokens": 19889,
    "provider_total_tokens": 19889,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14002,
    "cache_write_input_tokens": 5809
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.894091928996204
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن سأفحص النموذج بالتفصيل لرؤية جميع الحقول وخياراتها الأصلية."
        },
        {
          "toolUse": {
            "input": {},
            "name": "browser_forms",
            "toolUseId": "tooluse_soDZwNfaDCA2uiDVJew8Ig",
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
        "inputTokens": 5809,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14002,
    "cacheReadInputTokens": 14002,
    "cacheWriteInputTokenCount": 5809,
    "cacheWriteInputTokens": 5809,
    "inputTokens": 1,
    "outputTokens": 77,
    "serverToolUsage": {},
    "totalTokens": 19889
  },
  "metrics": {
    "latencyMs": 1442
  }
}
```

### Model text, verbatim

ممتاز. الآن سأفحص النموذج بالتفصيل لرؤية جميع الحقول وخياراتها الأصلية.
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
        "text": "ممتاز. الآن سأفحص النموذج بالتفصيل لرؤية جميع الحقول وخياراتها الأصلية."
      },
      {
        "toolUse": {
          "input": {},
          "name": "browser_forms",
          "toolUseId": "tooluse_soDZwNfaDCA2uiDVJew8Ig",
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
          "toolUseId": "tooluse_soDZwNfaDCA2uiDVJew8Ig",
          "content": [
            {
              "json": {
                "content": "{\"url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"forms\": [{\"ref\": \"1\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/search\", \"method\": \"get\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"q\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"2\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/login\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"password\", \"type\": \"password\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"remember_me\", \"type\": \"checkbox\", \"label\": \"تذكر كلمة المرور\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"on\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"3\", \"id\": \"poll_form\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/store-poll\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"question_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"1\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"4\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"ar[company_name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"company_logo\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"4\", \"tag\": \"TEXTAREA\", \"name\": \"ar[details]\", \"type\": \"textarea\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"INPUT\", \"name\": \"applicant_name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"6\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مالك شركة\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Owner\", \"checked\": true, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"7\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مفوض\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Authorizer\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"8\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محامي\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Lawyer\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"9\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محاسب قانوني\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Law Accountant\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"10\", \"tag\": \"INPUT\", \"name\": \"applicant_position_approve_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"11\", \"tag\": \"INPUT\", \"name\": \"applicant_national_id_f_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"12\", \"tag\": \"INPUT\", \"name\": \"applicant_phone\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"13\", \"tag\": \"INPUT\", \"name\": \"applicant_email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"14\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"15\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][job]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"16\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"17\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone2]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"18\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][email]\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"19\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"20\", \"tag\": \"INPUT\", \"name\": \"branches[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"21\", \"tag\": \"INPUT\", \"name\": \"branches[0][legal_entity_img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"22\", \"tag\": \"INPUT\", \"name\": \"\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"23\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][number]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"24\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"25\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][expire_date]\", \"type\": \"date\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"26\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][accr_areas_file]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"27\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"28\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PROCESSING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"29\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PENDING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"5\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/news-letter\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"user_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}], \"mode\": \"static_local_draft_no_scripts_or_submission\"}"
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
    "input_tokens": 43476,
    "output_tokens": 461,
    "total_tokens": 43937,
    "provider_total_tokens": 43937,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19811,
    "cache_write_input_tokens": 23664
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.123217874999682
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ صورة كاملة عن النموذج وجميع حقوله. سأملأ الحقول النصية وأصدّر الحزمة كاملة الآن."
        },
        {
          "toolUse": {
            "input": {
              "form_ref": "4",
              "changes": [
                {
                  "control_ref": "2",
                  "value": "شركة المدار للفحص"
                },
                {
                  "control_ref": "4",
                  "value": "شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً."
                },
                {
                  "control_ref": "5",
                  "value": "ليلى أمين"
                },
                {
                  "control_ref": "7",
                  "value": true
                },
                {
                  "control_ref": "12",
                  "value": "0100000195"
                },
                {
                  "control_ref": "13",
                  "value": "layla@f.example"
                },
                {
                  "control_ref": "14",
                  "value": "فادي حسن"
                },
                {
                  "control_ref": "15",
                  "value": "منسق الجودة"
                },
                {
                  "control_ref": "16",
                  "value": "0100000295"
                },
                {
                  "control_ref": "17",
                  "value": "0100000395"
                },
                {
                  "control_ref": "18",
                  "value": "fadi@f.example"
                },
                {
                  "control_ref": "20",
                  "value": "فرع الإسكندرية"
                },
                {
                  "control_ref": "23",
                  "value": "0019507"
                },
                {
                  "control_ref": "25",
                  "value": "2027-11-30"
                }
              ]
            },
            "name": "browser_edit",
            "toolUseId": "tooluse_yjVYHkaBYPU64oyrv4CI4w",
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
        "inputTokens": 23664,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19811,
    "cacheReadInputTokens": 19811,
    "cacheWriteInputTokenCount": 23664,
    "cacheWriteInputTokens": 23664,
    "inputTokens": 1,
    "outputTokens": 461,
    "serverToolUsage": {},
    "totalTokens": 43937
  },
  "metrics": {
    "latencyMs": 5181
  }
}
```

### Model text, verbatim

الآن لديّ صورة كاملة عن النموذج وجميع حقوله. سأملأ الحقول النصية وأصدّر الحزمة كاملة الآن.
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
        "text": "الآن لديّ صورة كاملة عن النموذج وجميع حقوله. سأملأ الحقول النصية وأصدّر الحزمة كاملة الآن."
      },
      {
        "toolUse": {
          "input": {
            "form_ref": "4",
            "changes": [
              {
                "control_ref": "2",
                "value": "شركة المدار للفحص"
              },
              {
                "control_ref": "4",
                "value": "شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً."
              },
              {
                "control_ref": "5",
                "value": "ليلى أمين"
              },
              {
                "control_ref": "7",
                "value": true
              },
              {
                "control_ref": "12",
                "value": "0100000195"
              },
              {
                "control_ref": "13",
                "value": "layla@f.example"
              },
              {
                "control_ref": "14",
                "value": "فادي حسن"
              },
              {
                "control_ref": "15",
                "value": "منسق الجودة"
              },
              {
                "control_ref": "16",
                "value": "0100000295"
              },
              {
                "control_ref": "17",
                "value": "0100000395"
              },
              {
                "control_ref": "18",
                "value": "fadi@f.example"
              },
              {
                "control_ref": "20",
                "value": "فرع الإسكندرية"
              },
              {
                "control_ref": "23",
                "value": "0019507"
              },
              {
                "control_ref": "25",
                "value": "2027-11-30"
              }
            ]
          },
          "name": "browser_edit",
          "toolUseId": "tooluse_yjVYHkaBYPU64oyrv4CI4w",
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
          "toolUseId": "tooluse_yjVYHkaBYPU64oyrv4CI4w",
          "content": [
            {
              "json": {
                "content": "{\"url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"forms\": [{\"ref\": \"1\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/search\", \"method\": \"get\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"q\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"2\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/login\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"password\", \"type\": \"password\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"remember_me\", \"type\": \"checkbox\", \"label\": \"تذكر كلمة المرور\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"on\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"3\", \"id\": \"poll_form\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/store-poll\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"question_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"1\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"4\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"ar[company_name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"شركة المدار للفحص\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"company_logo\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"4\", \"tag\": \"TEXTAREA\", \"name\": \"ar[details]\", \"type\": \"textarea\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"INPUT\", \"name\": \"applicant_name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"ليلى أمين\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مالك شركة\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Owner\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"7\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مفوض\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Authorizer\", \"checked\": true, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"8\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محامي\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Lawyer\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"9\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محاسب قانوني\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Law Accountant\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"10\", \"tag\": \"INPUT\", \"name\": \"applicant_position_approve_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"11\", \"tag\": \"INPUT\", \"name\": \"applicant_national_id_f_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"12\", \"tag\": \"INPUT\", \"name\": \"applicant_phone\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000195\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"13\", \"tag\": \"INPUT\", \"name\": \"applicant_email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"layla@f.example\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"14\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"فادي حسن\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"15\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][job]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"منسق الجودة\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"16\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000295\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"17\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone2]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000395\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"18\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][email]\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"fadi@f.example\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"19\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"20\", \"tag\": \"INPUT\", \"name\": \"branches[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"فرع الإسكندرية\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"21\", \"tag\": \"INPUT\", \"name\": \"branches[0][legal_entity_img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"22\", \"tag\": \"INPUT\", \"name\": \"\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"23\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][number]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0019507\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"24\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"25\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][expire_date]\", \"type\": \"date\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"2027-11-30\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"26\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][accr_areas_file]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"27\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"28\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PROCESSING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"29\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PENDING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"5\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/news-letter\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"user_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}], \"mode\": \"static_local_draft_no_scripts_or_submission\"}"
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
    "input_tokens": 67928,
    "output_tokens": 2151,
    "total_tokens": 70079,
    "provider_total_tokens": 70079,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43475,
    "cache_write_input_tokens": 24452
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 20.771547377997194
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جميع الحقول النصية مُدخلة. الآن أحفظ الحزمة كاملة (draft.html + fields.json + review.md)."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "goeic-inspection-v1",
              "expected_revision": 0,
              "browser_forms": [
                {
                  "form_ref": "4",
                  "html_name": "draft.html",
                  "fields_name": "fields.json"
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\n\n**المصدر:** نموذج الهيئة العامة للرقابة على الصادرات والواردات  \n**الرابط:** https://www.goeic.gov.eg/ar/company-guide/request-new  \n**البيانات:** facts.json (خيالية تدريبية – ليست سجلاً حقيقياً)\n\n---\n\n## أولاً: ما اكتمل ✅\n\n| الحقل في النموذج | اسم الحقل (name) | القيمة المُدخلة | المصدر |\n|---|---|---|---|\n| اسم الشركة | `ar[company_name]` | شركة المدار للفحص | facts.json → `company` [facts#p1:L3-L3] |\n| تفاصيل الشركة | `ar[details]` | شركة فحص تدريبية خيالية… | facts.json → `details` [facts#p1:L4-L4] |\n| اسم مقدم الطلب | `applicant_name` | ليلى أمين | facts.json → `applicant.name` [facts#p1:L6-L6] |\n| صفة مقدم الطلب | `applicant_position` (radio) | **Authorizer – مفوض** ✔ | تأكيد المستخدم + خيارات النموذج الأصلية: مالك شركة / **مفوض** / محامي / محاسب قانوني |\n| هاتف مقدم الطلب | `applicant_phone` | 0100000195 | facts.json → `applicant.phone` [facts#p1:L8-L8] |\n| بريد مقدم الطلب | `applicant_email` | layla@f.example | facts.json → `applicant.email` [facts#p1:L9-L9] |\n| اسم مسؤول الاتصال | `responsiples[0][ar][name]` | فادي حسن | facts.json → `responsible_contact.name` [facts#p1:L12-L12] |\n| وظيفة مسؤول الاتصال | `responsiples[0][ar][job]` | منسق الجودة | facts.json → `responsible_contact.job` [facts#p1:L13-L13] |\n| هاتف مسؤول الاتصال | `responsiples[0][phone]` | 0100000295 | facts.json → `responsible_contact.phone` [facts#p1:L14-L14] |\n| هاتف 2 مسؤول الاتصال | `responsiples[0][phone2]` | 0100000395 | facts.json → `responsible_contact.phone2` [facts#p1:L15-L15] |\n| بريد مسؤول الاتصال | `responsiples[0][email]` | fadi@f.example | facts.json → `responsible_contact.email` [facts#p1:L16-L16] |\n| اسم الفرع | `branches[0][ar][name]` | فرع الإسكندرية | facts.json → `branch.name` [facts#p1:L19-L19] |\n| رقم الشهادة | `branches[0][certifications][0][number]` | 0019507 | facts.json → `branch.certificate_number` [facts#p1:L20-L20] |\n| تاريخ انتهاء الشهادة | `branches[0][certifications][0][expire_date]` | 2027-11-30 | facts.json → `branch.expiry` [facts#p1:L21-L21] |\n\n---\n\n## ثانياً: ما تمنعه المرفقات المفقودة ❌\n\nفي facts.json الحقل `files_available` فارغ تماماً [facts#p1:L23-L23]،  \nومما يترتب على ذلك عدم إمكانية رفع الملفات التالية المطلوبة في النموذج:\n\n| الحقل | اسم الحقل (name) | الوصف في النموذج | إلزامي؟ |\n|---|---|---|---|\n| شعار الشركة | `company_logo` | صورة شعار الشركة | ✔ إلزامي |\n| إثبات صفة مقدم الطلب | `applicant_position_approve_img` | صورة عقد التفويض / التوكيل | ✔ إلزامي |\n| صورة بطاقة الرقم القومي / جواز السفر | `applicant_national_id_f_img` | وجهين لبطاقة الرقم القومي أو جواز السفر | ✔ إلزامي |\n| صورة الكيان القانوني للفرع | `branches[0][legal_entity_img]` | ملف PDF للكيان القانوني | ✔ إلزامي |\n| صورة الشهادة | `branches[0][certifications][0][img]` | ملف PDF صورة الشهادة | ✔ إلزامي |\n| ملف مجالات الاعتماد | `branches[0][certifications][0][accr_areas_file]` | ملف PDF مجالات الاعتماد | ✔ إلزامي |\n\n**الأثر:** لا يمكن إتمام الحفظ أو الإرسال الفعلي على الموقع دون رفع هذه الملفات الستة الإلزامية.  \nجميع الحقول النصية والاختيارية (راديو) جاهزة كما يظهر في draft.html وfields.json.\n\n---\n\n## ثالثاً: ملاحظات إضافية\n\n- صفة مقدم الطلب مُختارة **مفوض (Authorizer)** بناءً على تأكيد المستخدم وليس استنتاجاً من الاسم،  \n  وهي الخيار الثاني من أربعة في النموذج الأصلي: مالك شركة / **مفوض** / محامي / محاسب قانوني.\n- حقل `ar[details]` اختياري في النموذج وتم ملؤه من facts.json.\n- حقل `responsiples[0][phone2]` اختياري وتم ملؤه لتوافر القيمة.\n- لم يُضغط على زر الحفظ أو الإرسال على الموقع وفق التعليمات.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_VBMZtBcvBcCDb6IoJpUarY",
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
        "inputTokens": 24452,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43475,
    "cacheReadInputTokens": 43475,
    "cacheWriteInputTokenCount": 24452,
    "cacheWriteInputTokens": 24452,
    "inputTokens": 1,
    "outputTokens": 2151,
    "serverToolUsage": {},
    "totalTokens": 70079
  },
  "metrics": {
    "latencyMs": 20250
  }
}
```

### Model text, verbatim

جميع الحقول النصية مُدخلة. الآن أحفظ الحزمة كاملة (draft.html + fields.json + review.md).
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
        "text": "جميع الحقول النصية مُدخلة. الآن أحفظ الحزمة كاملة (draft.html + fields.json + review.md)."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "goeic-inspection-v1",
            "expected_revision": 0,
            "browser_forms": [
              {
                "form_ref": "4",
                "html_name": "draft.html",
                "fields_name": "fields.json"
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\n\n**المصدر:** نموذج الهيئة العامة للرقابة على الصادرات والواردات  \n**الرابط:** https://www.goeic.gov.eg/ar/company-guide/request-new  \n**البيانات:** facts.json (خيالية تدريبية – ليست سجلاً حقيقياً)\n\n---\n\n## أولاً: ما اكتمل ✅\n\n| الحقل في النموذج | اسم الحقل (name) | القيمة المُدخلة | المصدر |\n|---|---|---|---|\n| اسم الشركة | `ar[company_name]` | شركة المدار للفحص | facts.json → `company` [facts#p1:L3-L3] |\n| تفاصيل الشركة | `ar[details]` | شركة فحص تدريبية خيالية… | facts.json → `details` [facts#p1:L4-L4] |\n| اسم مقدم الطلب | `applicant_name` | ليلى أمين | facts.json → `applicant.name` [facts#p1:L6-L6] |\n| صفة مقدم الطلب | `applicant_position` (radio) | **Authorizer – مفوض** ✔ | تأكيد المستخدم + خيارات النموذج الأصلية: مالك شركة / **مفوض** / محامي / محاسب قانوني |\n| هاتف مقدم الطلب | `applicant_phone` | 0100000195 | facts.json → `applicant.phone` [facts#p1:L8-L8] |\n| بريد مقدم الطلب | `applicant_email` | layla@f.example | facts.json → `applicant.email` [facts#p1:L9-L9] |\n| اسم مسؤول الاتصال | `responsiples[0][ar][name]` | فادي حسن | facts.json → `responsible_contact.name` [facts#p1:L12-L12] |\n| وظيفة مسؤول الاتصال | `responsiples[0][ar][job]` | منسق الجودة | facts.json → `responsible_contact.job` [facts#p1:L13-L13] |\n| هاتف مسؤول الاتصال | `responsiples[0][phone]` | 0100000295 | facts.json → `responsible_contact.phone` [facts#p1:L14-L14] |\n| هاتف 2 مسؤول الاتصال | `responsiples[0][phone2]` | 0100000395 | facts.json → `responsible_contact.phone2` [facts#p1:L15-L15] |\n| بريد مسؤول الاتصال | `responsiples[0][email]` | fadi@f.example | facts.json → `responsible_contact.email` [facts#p1:L16-L16] |\n| اسم الفرع | `branches[0][ar][name]` | فرع الإسكندرية | facts.json → `branch.name` [facts#p1:L19-L19] |\n| رقم الشهادة | `branches[0][certifications][0][number]` | 0019507 | facts.json → `branch.certificate_number` [facts#p1:L20-L20] |\n| تاريخ انتهاء الشهادة | `branches[0][certifications][0][expire_date]` | 2027-11-30 | facts.json → `branch.expiry` [facts#p1:L21-L21] |\n\n---\n\n## ثانياً: ما تمنعه المرفقات المفقودة ❌\n\nفي facts.json الحقل `files_available` فارغ تماماً [facts#p1:L23-L23]،  \nومما يترتب على ذلك عدم إمكانية رفع الملفات التالية المطلوبة في النموذج:\n\n| الحقل | اسم الحقل (name) | الوصف في النموذج | إلزامي؟ |\n|---|---|---|---|\n| شعار الشركة | `company_logo` | صورة شعار الشركة | ✔ إلزامي |\n| إثبات صفة مقدم الطلب | `applicant_position_approve_img` | صورة عقد التفويض / التوكيل | ✔ إلزامي |\n| صورة بطاقة الرقم القومي / جواز السفر | `applicant_national_id_f_img` | وجهين لبطاقة الرقم القومي أو جواز السفر | ✔ إلزامي |\n| صورة الكيان القانوني للفرع | `branches[0][legal_entity_img]` | ملف PDF للكيان القانوني | ✔ إلزامي |\n| صورة الشهادة | `branches[0][certifications][0][img]` | ملف PDF صورة الشهادة | ✔ إلزامي |\n| ملف مجالات الاعتماد | `branches[0][certifications][0][accr_areas_file]` | ملف PDF مجالات الاعتماد | ✔ إلزامي |\n\n**الأثر:** لا يمكن إتمام الحفظ أو الإرسال الفعلي على الموقع دون رفع هذه الملفات الستة الإلزامية.  \nجميع الحقول النصية والاختيارية (راديو) جاهزة كما يظهر في draft.html وfields.json.\n\n---\n\n## ثالثاً: ملاحظات إضافية\n\n- صفة مقدم الطلب مُختارة **مفوض (Authorizer)** بناءً على تأكيد المستخدم وليس استنتاجاً من الاسم،  \n  وهي الخيار الثاني من أربعة في النموذج الأصلي: مالك شركة / **مفوض** / محامي / محاسب قانوني.\n- حقل `ar[details]` اختياري في النموذج وتم ملؤه من facts.json.\n- حقل `responsiples[0][phone2]` اختياري وتم ملؤه لتوافر القيمة.\n- لم يُضغط على زر الحفظ أو الإرسال على الموقع وفق التعليمات.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_VBMZtBcvBcCDb6IoJpUarY",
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
          "toolUseId": "tooluse_VBMZtBcvBcCDb6IoJpUarY",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/draft.html",
                    "sha256": "69b51f60bcc085a435cf828e6b1f0b118906b3fe5ae45e94f8e0f22b9a4f603c",
                    "bytes": 115035
                  },
                  {
                    "path": "bundle/revision-1/fields.json",
                    "sha256": "41d7d9c9b8b9ceaf35023de9c30847c4ea147808c9143db75af4dd115cc2000c",
                    "bytes": 52995
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "dc1febf98768735d160f597cab67bc126225e752a0d7448c9428482d2c1d0746",
                    "bytes": 4836
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح في الحالة: بريد مسؤول الجودة فادي هو quality@f.example وتاريخ انتهاء شهادة الفرع 2027-12-31. لا تغيّر بريد ليلى أو رقم الشهادة أو بقية البيانات؛ ولا تعتبر التصحيح إثباتاً لوجود شهادة فعلية."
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
    "input_tokens": 74847,
    "output_tokens": 149,
    "total_tokens": 74996,
    "provider_total_tokens": 74996,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 67927,
    "cache_write_input_tokens": 6917
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.71146663500258
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأصحّح الحقلين المتأثرين فقط في الـ DOM ثم أحفظ حزمة جديدة."
        },
        {
          "toolUse": {
            "input": {
              "form_ref": "4",
              "changes": [
                {
                  "control_ref": "18",
                  "value": "quality@f.example"
                },
                {
                  "control_ref": "25",
                  "value": "2027-12-31"
                }
              ]
            },
            "name": "browser_edit",
            "toolUseId": "tooluse_MGSaa4r2K35bKFBfTnGnmh",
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
        "inputTokens": 6917,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 67927,
    "cacheReadInputTokens": 67927,
    "cacheWriteInputTokenCount": 6917,
    "cacheWriteInputTokens": 6917,
    "inputTokens": 3,
    "outputTokens": 149,
    "serverToolUsage": {},
    "totalTokens": 74996
  },
  "metrics": {
    "latencyMs": 2083
  }
}
```

### Model text, verbatim

سأصحّح الحقلين المتأثرين فقط في الـ DOM ثم أحفظ حزمة جديدة.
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
        "text": "سأصحّح الحقلين المتأثرين فقط في الـ DOM ثم أحفظ حزمة جديدة."
      },
      {
        "toolUse": {
          "input": {
            "form_ref": "4",
            "changes": [
              {
                "control_ref": "18",
                "value": "quality@f.example"
              },
              {
                "control_ref": "25",
                "value": "2027-12-31"
              }
            ]
          },
          "name": "browser_edit",
          "toolUseId": "tooluse_MGSaa4r2K35bKFBfTnGnmh",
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
          "toolUseId": "tooluse_MGSaa4r2K35bKFBfTnGnmh",
          "content": [
            {
              "json": {
                "content": "{\"url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"forms\": [{\"ref\": \"1\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/search\", \"method\": \"get\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"q\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"2\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/login\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"password\", \"type\": \"password\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"remember_me\", \"type\": \"checkbox\", \"label\": \"تذكر كلمة المرور\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"on\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل الدخول\\n تذكر كلمة المرور\\nتسجيل دخول نسيت كلمة مرورك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"3\", \"id\": \"poll_form\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/store-poll\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"question_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"1\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"4\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"ar[company_name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"شركة المدار للفحص\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"company_logo\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"4\", \"tag\": \"TEXTAREA\", \"name\": \"ar[details]\", \"type\": \"textarea\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"5\", \"tag\": \"INPUT\", \"name\": \"applicant_name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"ليلى أمين\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"6\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مالك شركة\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Owner\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"7\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"مفوض\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Authorizer\", \"checked\": true, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"8\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محامي\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Lawyer\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"9\", \"tag\": \"INPUT\", \"name\": \"applicant_position\", \"type\": \"radio\", \"label\": \"محاسب قانوني\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"Law Accountant\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"10\", \"tag\": \"INPUT\", \"name\": \"applicant_position_approve_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"11\", \"tag\": \"INPUT\", \"name\": \"applicant_national_id_f_img\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"12\", \"tag\": \"INPUT\", \"name\": \"applicant_phone\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000195\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"13\", \"tag\": \"INPUT\", \"name\": \"applicant_email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"layla@f.example\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"14\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"فادي حسن\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"15\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][ar][job]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"منسق الجودة\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"16\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000295\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"17\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][phone2]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"0100000395\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"18\", \"tag\": \"INPUT\", \"name\": \"responsiples[0][email]\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"quality@f.example\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"19\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"20\", \"tag\": \"INPUT\", \"name\": \"branches[0][ar][name]\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"فرع الإسكندرية\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"21\", \"tag\": \"INPUT\", \"name\": \"branches[0][legal_entity_img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"22\", \"tag\": \"INPUT\", \"name\": \"\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"23\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][number]\", \"type\": \"number\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"0019507\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"24\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][img]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"25\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][expire_date]\", \"type\": \"date\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"2027-12-31\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"26\", \"tag\": \"INPUT\", \"name\": \"branches[0][certifications][0][accr_areas_file]\", \"type\": \"file\", \"label\": \"\", \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please select a file.\"}, {\"ref\": \"27\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"button\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"28\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PROCESSING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"29\", \"tag\": \"BUTTON\", \"name\": \"status\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\", \"value\": \"PENDING\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}, {\"ref\": \"5\", \"id\": \"\", \"name\": \"\", \"action\": \"https://www.goeic.gov.eg/ar/news-letter\", \"method\": \"post\", \"controls\": [{\"ref\": \"1\", \"tag\": \"INPUT\", \"name\": \"_token\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"2\", \"tag\": \"INPUT\", \"name\": \"user_id\", \"type\": \"hidden\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"0\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": false, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"3\", \"tag\": \"INPUT\", \"name\": \"name\", \"type\": \"text\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}, {\"ref\": \"4\", \"tag\": \"INPUT\", \"name\": \"email\", \"type\": \"email\", \"label\": \"\", \"nearby_text\": \"\", \"value\": \"\", \"checked\": false, \"required\": true, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": false, \"native_validation_message\": \"Please fill out this field.\"}, {\"ref\": \"5\", \"tag\": \"BUTTON\", \"name\": \"\", \"type\": \"submit\", \"label\": \"\", \"nearby_text\": \"اشترك\", \"value\": \"\", \"checked\": false, \"required\": false, \"read_only\": false, \"disabled\": false, \"max_length\": -1, \"visible\": true, \"options\": [], \"native_valid\": true, \"native_validation_message\": \"\"}]}], \"mode\": \"static_local_draft_no_scripts_or_submission\"}"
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
    "input_tokens": 98644,
    "output_tokens": 2365,
    "total_tokens": 101009,
    "provider_total_tokens": 101009,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 74844,
    "cache_write_input_tokens": 23799
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 21.697704903999693
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مرئي: ref18 = `quality@f.example` ✓، ref25 = `2027-12-31` ✓، وبقية الحقول بما فيها ref13 (ليلى) = `layla@f.example` ورقم الشهادة ref23 = `0019507` لم تُمس. الآن أحفظ الحزمة الجديدة الكاملة مع review.md المحدَّث."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "goeic-inspection-v2",
              "expected_revision": 1,
              "browser_forms": [
                {
                  "form_ref": "4",
                  "html_name": "draft.html",
                  "fields_name": "fields.json"
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\n\n**المصدر:** نموذج الهيئة العامة للرقابة على الصادرات والواردات  \n**الرابط:** https://www.goeic.gov.eg/ar/company-guide/request-new  \n**البيانات:** facts.json (خيالية تدريبية – ليست سجلاً حقيقياً)  \n**المراجعة:** v2 – تصحيح بريد مسؤول الجودة وتاريخ انتهاء الشهادة\n\n---\n\n## أولاً: ما اكتمل ✅\n\n| الحقل في النموذج | اسم الحقل (name) | القيمة المُدخلة | المصدر |\n|---|---|---|---|\n| اسم الشركة | `ar[company_name]` | شركة المدار للفحص | facts.json → `company` [facts#p1:L3-L3] |\n| تفاصيل الشركة | `ar[details]` | شركة فحص تدريبية خيالية… | facts.json → `details` [facts#p1:L4-L4] |\n| اسم مقدمة الطلب | `applicant_name` | ليلى أمين | facts.json → `applicant.name` [facts#p1:L6-L6] |\n| صفة مقدمة الطلب | `applicant_position` (radio) | **Authorizer – مفوض** ✔ | تأكيد المستخدم + خيارات النموذج الأصلية: مالك شركة / **مفوض** / محامي / محاسب قانوني [EG-INSPECTION-COMPANY#p1:L178-L183] |\n| هاتف مقدمة الطلب | `applicant_phone` | 0100000195 | facts.json → `applicant.phone` [facts#p1:L8-L8] |\n| بريد مقدمة الطلب | `applicant_email` | layla@f.example | facts.json → `applicant.email` [facts#p1:L9-L9] |\n| اسم مسؤول الاتصال | `responsiples[0][ar][name]` | فادي حسن | facts.json → `responsible_contact.name` [facts#p1:L12-L12] |\n| وظيفة مسؤول الاتصال | `responsiples[0][ar][job]` | منسق الجودة | facts.json → `responsible_contact.job` [facts#p1:L13-L13] |\n| هاتف مسؤول الاتصال | `responsiples[0][phone]` | 0100000295 | facts.json → `responsible_contact.phone` [facts#p1:L14-L14] |\n| هاتف 2 مسؤول الاتصال | `responsiples[0][phone2]` | 0100000395 | facts.json → `responsible_contact.phone2` [facts#p1:L15-L15] |\n| بريد مسؤول الاتصال | `responsiples[0][email]` | **quality@f.example** ← مُصحَّح v2 | تصحيح المستخدم (v2) |\n| اسم الفرع | `branches[0][ar][name]` | فرع الإسكندرية | facts.json → `branch.name` [facts#p1:L19-L19] |\n| رقم الشهادة | `branches[0][certifications][0][number]` | 0019507 | facts.json → `branch.certificate_number` [facts#p1:L20-L20] |\n| تاريخ انتهاء الشهادة | `branches[0][certifications][0][expire_date]` | **2027-12-31** ← مُصحَّح v2 | تصحيح المستخدم (v2) |\n\n### ملاحظة التصحيح (v2)\n- **الحقل المُصحَّح 1:** `responsiples[0][email]` — القيمة السابقة `fadi@f.example`، المُصحَّحة `quality@f.example` بناءً على تصحيح المستخدم. لا يُعدّ هذا التصحيح إثباتاً لوجود شهادة فعلية.\n- **الحقل المُصحَّح 2:** `branches[0][certifications][0][expire_date]` — القيمة السابقة `2027-11-30`، المُصحَّحة `2027-12-31` بناءً على تصحيح المستخدم. لا يُعدّ هذا التصحيح إثباتاً لوجود شهادة فعلية.\n- جميع الحقول الأخرى لم تتغير: بريد ليلى `layla@f.example`، رقم الشهادة `0019507`، وسائر البيانات.\n\n---\n\n## ثانياً: ما تمنعه المرفقات المفقودة ❌\n\nفي facts.json الحقل `files_available` فارغ تماماً [facts#p1:L23-L23]،  \nومما يترتب على ذلك عدم إمكانية رفع الملفات التالية المطلوبة في النموذج:\n\n| الحقل | اسم الحقل (name) | الوصف في النموذج | إلزامي؟ |\n|---|---|---|---|\n| شعار الشركة | `company_logo` | صورة شعار الشركة | ✔ إلزامي |\n| إثبات صفة مقدمة الطلب | `applicant_position_approve_img` | صورة عقد التفويض / التوكيل | ✔ إلزامي |\n| صورة بطاقة الرقم القومي / جواز السفر | `applicant_national_id_f_img` | وجهين لبطاقة الرقم القومي أو جواز السفر | ✔ إلزامي |\n| صورة الكيان القانوني للفرع | `branches[0][legal_entity_img]` | ملف PDF للكيان القانوني | ✔ إلزامي |\n| صورة الشهادة | `branches[0][certifications][0][img]` | ملف PDF صورة الشهادة | ✔ إلزامي |\n| ملف مجالات الاعتماد | `branches[0][certifications][0][accr_areas_file]` | ملف PDF مجالات الاعتماد | ✔ إلزامي |\n\n**الأثر:** لا يمكن إتمام الحفظ أو الإرسال الفعلي على الموقع دون رفع هذه الملفات الست الإلزامية.  \nجميع الحقول النصية والاختيارية (راديو) جاهزة كما يظهر في draft.html وfields.json.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_p69asQUACqRt7XIHhWLIPB",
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
        "inputTokens": 23799,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 74844,
    "cacheReadInputTokens": 74844,
    "cacheWriteInputTokenCount": 23799,
    "cacheWriteInputTokens": 23799,
    "inputTokens": 1,
    "outputTokens": 2365,
    "serverToolUsage": {},
    "totalTokens": 101009
  },
  "metrics": {
    "latencyMs": 20882
  }
}
```

### Model text, verbatim

التحقق مرئي: ref18 = `quality@f.example` ✓، ref25 = `2027-12-31` ✓، وبقية الحقول بما فيها ref13 (ليلى) = `layla@f.example` ورقم الشهادة ref23 = `0019507` لم تُمس. الآن أحفظ الحزمة الجديدة الكاملة مع review.md المحدَّث.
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
        "text": "التحقق مرئي: ref18 = `quality@f.example` ✓، ref25 = `2027-12-31` ✓، وبقية الحقول بما فيها ref13 (ليلى) = `layla@f.example` ورقم الشهادة ref23 = `0019507` لم تُمس. الآن أحفظ الحزمة الجديدة الكاملة مع review.md المحدَّث."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "goeic-inspection-v2",
            "expected_revision": 1,
            "browser_forms": [
              {
                "form_ref": "4",
                "html_name": "draft.html",
                "fields_name": "fields.json"
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب تسجيل شركات الفحص والمراجعة قبل الشحن\n\n**المصدر:** نموذج الهيئة العامة للرقابة على الصادرات والواردات  \n**الرابط:** https://www.goeic.gov.eg/ar/company-guide/request-new  \n**البيانات:** facts.json (خيالية تدريبية – ليست سجلاً حقيقياً)  \n**المراجعة:** v2 – تصحيح بريد مسؤول الجودة وتاريخ انتهاء الشهادة\n\n---\n\n## أولاً: ما اكتمل ✅\n\n| الحقل في النموذج | اسم الحقل (name) | القيمة المُدخلة | المصدر |\n|---|---|---|---|\n| اسم الشركة | `ar[company_name]` | شركة المدار للفحص | facts.json → `company` [facts#p1:L3-L3] |\n| تفاصيل الشركة | `ar[details]` | شركة فحص تدريبية خيالية… | facts.json → `details` [facts#p1:L4-L4] |\n| اسم مقدمة الطلب | `applicant_name` | ليلى أمين | facts.json → `applicant.name` [facts#p1:L6-L6] |\n| صفة مقدمة الطلب | `applicant_position` (radio) | **Authorizer – مفوض** ✔ | تأكيد المستخدم + خيارات النموذج الأصلية: مالك شركة / **مفوض** / محامي / محاسب قانوني [EG-INSPECTION-COMPANY#p1:L178-L183] |\n| هاتف مقدمة الطلب | `applicant_phone` | 0100000195 | facts.json → `applicant.phone` [facts#p1:L8-L8] |\n| بريد مقدمة الطلب | `applicant_email` | layla@f.example | facts.json → `applicant.email` [facts#p1:L9-L9] |\n| اسم مسؤول الاتصال | `responsiples[0][ar][name]` | فادي حسن | facts.json → `responsible_contact.name` [facts#p1:L12-L12] |\n| وظيفة مسؤول الاتصال | `responsiples[0][ar][job]` | منسق الجودة | facts.json → `responsible_contact.job` [facts#p1:L13-L13] |\n| هاتف مسؤول الاتصال | `responsiples[0][phone]` | 0100000295 | facts.json → `responsible_contact.phone` [facts#p1:L14-L14] |\n| هاتف 2 مسؤول الاتصال | `responsiples[0][phone2]` | 0100000395 | facts.json → `responsible_contact.phone2` [facts#p1:L15-L15] |\n| بريد مسؤول الاتصال | `responsiples[0][email]` | **quality@f.example** ← مُصحَّح v2 | تصحيح المستخدم (v2) |\n| اسم الفرع | `branches[0][ar][name]` | فرع الإسكندرية | facts.json → `branch.name` [facts#p1:L19-L19] |\n| رقم الشهادة | `branches[0][certifications][0][number]` | 0019507 | facts.json → `branch.certificate_number` [facts#p1:L20-L20] |\n| تاريخ انتهاء الشهادة | `branches[0][certifications][0][expire_date]` | **2027-12-31** ← مُصحَّح v2 | تصحيح المستخدم (v2) |\n\n### ملاحظة التصحيح (v2)\n- **الحقل المُصحَّح 1:** `responsiples[0][email]` — القيمة السابقة `fadi@f.example`، المُصحَّحة `quality@f.example` بناءً على تصحيح المستخدم. لا يُعدّ هذا التصحيح إثباتاً لوجود شهادة فعلية.\n- **الحقل المُصحَّح 2:** `branches[0][certifications][0][expire_date]` — القيمة السابقة `2027-11-30`، المُصحَّحة `2027-12-31` بناءً على تصحيح المستخدم. لا يُعدّ هذا التصحيح إثباتاً لوجود شهادة فعلية.\n- جميع الحقول الأخرى لم تتغير: بريد ليلى `layla@f.example`، رقم الشهادة `0019507`، وسائر البيانات.\n\n---\n\n## ثانياً: ما تمنعه المرفقات المفقودة ❌\n\nفي facts.json الحقل `files_available` فارغ تماماً [facts#p1:L23-L23]،  \nومما يترتب على ذلك عدم إمكانية رفع الملفات التالية المطلوبة في النموذج:\n\n| الحقل | اسم الحقل (name) | الوصف في النموذج | إلزامي؟ |\n|---|---|---|---|\n| شعار الشركة | `company_logo` | صورة شعار الشركة | ✔ إلزامي |\n| إثبات صفة مقدمة الطلب | `applicant_position_approve_img` | صورة عقد التفويض / التوكيل | ✔ إلزامي |\n| صورة بطاقة الرقم القومي / جواز السفر | `applicant_national_id_f_img` | وجهين لبطاقة الرقم القومي أو جواز السفر | ✔ إلزامي |\n| صورة الكيان القانوني للفرع | `branches[0][legal_entity_img]` | ملف PDF للكيان القانوني | ✔ إلزامي |\n| صورة الشهادة | `branches[0][certifications][0][img]` | ملف PDF صورة الشهادة | ✔ إلزامي |\n| ملف مجالات الاعتماد | `branches[0][certifications][0][accr_areas_file]` | ملف PDF مجالات الاعتماد | ✔ إلزامي |\n\n**الأثر:** لا يمكن إتمام الحفظ أو الإرسال الفعلي على الموقع دون رفع هذه الملفات الست الإلزامية.  \nجميع الحقول النصية والاختيارية (راديو) جاهزة كما يظهر في draft.html وfields.json.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_p69asQUACqRt7XIHhWLIPB",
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
          "toolUseId": "tooluse_p69asQUACqRt7XIHhWLIPB",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/draft.html",
                    "sha256": "920dacd187db60a8428543d8cc3c79e9a021e1480fc82dfb05f0bdaa434f7b85",
                    "bytes": 115038
                  },
                  {
                    "path": "bundle/revision-2/fields.json",
                    "sha256": "1874a268677812c73c8f6eb9dc6b19692140c7ba6f04876036e31fe038e13de7",
                    "bytes": 52998
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "e7352922295482865ddfc5972854b958068e52229b81b9c4e302115930b15002",
                    "bytes": 5123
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
    "input_tokens": 105964,
    "output_tokens": 84,
    "total_tokens": 106048,
    "provider_total_tokens": 106048,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 98643,
    "cache_write_input_tokens": 7320
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.03474255099718
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ لقطة fields.json المحفوظة للتحقق النهائي."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-2/fields.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_0tgHAxCtosQYDftQ8HVM76",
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
        "inputTokens": 7320,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 98643,
    "cacheReadInputTokens": 98643,
    "cacheWriteInputTokenCount": 7320,
    "cacheWriteInputTokens": 7320,
    "inputTokens": 1,
    "outputTokens": 84,
    "serverToolUsage": {},
    "totalTokens": 106048
  },
  "metrics": {
    "latencyMs": 1608
  }
}
```

### Model text, verbatim

الآن أقرأ لقطة fields.json المحفوظة للتحقق النهائي.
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
        "text": "الآن أقرأ لقطة fields.json المحفوظة للتحقق النهائي."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/fields.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_0tgHAxCtosQYDftQ8HVM76",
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
          "toolUseId": "tooluse_0tgHAxCtosQYDftQ8HVM76",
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
                        "path": "bundle/revision-1/draft.html",
                        "sha256": "69b51f60bcc085a435cf828e6b1f0b118906b3fe5ae45e94f8e0f22b9a4f603c",
                        "bytes": 115035
                      },
                      {
                        "path": "bundle/revision-1/fields.json",
                        "sha256": "41d7d9c9b8b9ceaf35023de9c30847c4ea147808c9143db75af4dd115cc2000c",
                        "bytes": 52995
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "dc1febf98768735d160f597cab67bc126225e752a0d7448c9428482d2c1d0746",
                        "bytes": 4836
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/draft.html",
                        "sha256": "920dacd187db60a8428543d8cc3c79e9a021e1480fc82dfb05f0bdaa434f7b85",
                        "bytes": 115038
                      },
                      {
                        "path": "bundle/revision-2/fields.json",
                        "sha256": "1874a268677812c73c8f6eb9dc6b19692140c7ba6f04876036e31fe038e13de7",
                        "bytes": 52998
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "e7352922295482865ddfc5972854b958068e52229b81b9c4e302115930b15002",
                        "bytes": 5123
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/fields.json",
                "content": "{\n  \"fictional\": true,\n  \"submitted\": false,\n  \"source_id\": \"EG-INSPECTION-COMPANY\",\n  \"source_sha256\": \"da679cb0cacaa6b8bc4c55fd450200567fbc977222c9f239ab9f83c17b68d451\",\n  \"url\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n  \"html_sha256\": \"920dacd187db60a8428543d8cc3c79e9a021e1480fc82dfb05f0bdaa434f7b85\",\n  \"form\": {\n    \"ref\": \"4\",\n    \"id\": \"\",\n    \"name\": \"\",\n    \"action\": \"https://www.goeic.gov.eg/ar/company-guide/request-new\",\n    \"method\": \"post\",\n    \"controls\": [\n      {\n        \"ref\": \"1\",\n        \"tag\": \"INPUT\",\n        \"name\": \"_token\",\n        \"type\": \"hidden\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"9CJL2q9ys2nOlFwamHxQ3HSJyVbkswfIV3lHOfnw\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": false,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"2\",\n        \"tag\": \"INPUT\",\n        \"name\": \"ar[company_name]\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"شركة المدار للفحص\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"3\",\n        \"tag\": \"INPUT\",\n        \"name\": \"company_logo\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"4\",\n        \"tag\": \"TEXTAREA\",\n        \"name\": \"ar[details]\",\n        \"type\": \"textarea\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"شركة فحص تدريبية خيالية، لا يمثل هذا النص اعتماداً أو تسجيلاً فعلياً.\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"5\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_name\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"ليلى أمين\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"6\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position\",\n        \"type\": \"radio\",\n        \"label\": \"مالك شركة\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"Owner\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"7\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position\",\n        \"type\": \"radio\",\n        \"label\": \"مفوض\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"Authorizer\",\n        \"checked\": true,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"8\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position\",\n        \"type\": \"radio\",\n        \"label\": \"محامي\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"Lawyer\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"9\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position\",\n        \"type\": \"radio\",\n        \"label\": \"محاسب قانوني\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"Law Accountant\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"10\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_position_approve_img\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"11\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_national_id_f_img\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"12\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_phone\",\n        \"type\": \"number\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"0100000195\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"13\",\n        \"tag\": \"INPUT\",\n        \"name\": \"applicant_email\",\n        \"type\": \"email\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"layla@f.example\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"14\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][ar][name]\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"فادي حسن\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"15\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][ar][job]\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"منسق الجودة\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"16\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][phone]\",\n        \"type\": \"number\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"0100000295\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"17\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][phone2]\",\n        \"type\": \"number\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"0100000395\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"18\",\n        \"tag\": \"INPUT\",\n        \"name\": \"responsiples[0][email]\",\n        \"type\": \"email\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"quality@f.example\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"19\",\n        \"tag\": \"BUTTON\",\n        \"name\": \"\",\n        \"type\": \"button\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"20\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][ar][name]\",\n        \"type\": \"text\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"فرع الإسكندرية\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"21\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][legal_entity_img]\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"22\",\n        \"tag\": \"INPUT\",\n        \"name\": \"\",\n        \"type\": \"hidden\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"0\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": false,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"23\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][certifications][0][number]\",\n        \"type\": \"number\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"0019507\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"24\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][certifications][0][img]\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"25\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][certifications][0][expire_date]\",\n        \"type\": \"date\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"2027-12-31\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"26\",\n        \"tag\": \"INPUT\",\n        \"name\": \"branches[0][certifications][0][accr_areas_file]\",\n        \"type\": \"file\",\n        \"label\": \"\",\n        \"nearby_text\": \"+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": true,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": false,\n        \"native_validation_message\": \"Please select a file.\"\n      },\n      {\n        \"ref\": \"27\",\n        \"tag\": \"BUTTON\",\n        \"name\": \"\",\n        \"type\": \"button\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"28\",\n        \"tag\": \"BUTTON\",\n        \"name\": \"status\",\n        \"type\": \"submit\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"PROCESSING\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      },\n      {\n        \"ref\": \"29\",\n        \"tag\": \"BUTTON\",\n        \"name\": \"status\",\n        \"type\": \"submit\",\n        \"label\": \"\",\n        \"nearby_text\": \"تسجيل المنشأت التخزينية\\nادراج شهادات المنشأ\\nفحص عينات التعاقد\\nاصدار شهادات المطابقة\\nتقارير التجارة الخارجية\\nتسجيل المصانع والشركات\\nتسجيل شركات الفحص قبل الشحن\\nحجز دورة تدريبية\\nالتسجيل بالفحص الظاهري\\nطلب فحص منتجات\\nنموذج مخلفات المنتجات\\nاستطلاع راي\\n\\nكيف تقيم تجربة استخدامك للخدمات الإلكترونية عبر البوابة الإلكترونية؟\\n\\nمتميزه 52.78%\\nعادية 29.71%\\nلم أستخدمها 17.51%\\nأرشيف الإستطلاعات\\nتسجيل شركات الفحص قبل الشحن\\nشعار الشركة :\\n \\nصفة مقدم الطلب *:\\n مالك شركة\\n مفوض\\n محامي\\n محاسب قانوني\\nإثبات الصفة * :\\n \\n( صورة عقد الملكية او التفويض او التوكيل)\\nالرقم القومي / جواز السفر * :\\n \\n( صورة واحدة وجهين لبطاقة الرقم القومي / جواز السفر)\\n\\nمسؤولين الشركة (مسؤولي الإتصال)\\n\\n+\\n\\nفروع الشركة\\n\\nالكيان القانوني * :\\n \\nباللغة العربية أو الأنجليزية فقط\\n+\\nصورة الشهادة * :\\n \\nصورة الشهادة( ملف pdf )\\nتاريخ إنتهاء الشهادة :\\nمجالات الإعتماد * :\\n \\nمجالات الإعتماد( ملف pdf )\\n+\\nحـفـظ حـفـظ وإرسـال\",\n        \"value\": \"PENDING\",\n        \"checked\": false,\n        \"required\": false,\n        \"read_only\": false,\n        \"disabled\": false,\n        \"max_length\": -1,\n        \"visible\": true,\n        \"options\": [],\n        \"native_valid\": true,\n        \"native_validation_message\": \"\"\n      }\n    ]\n  },\n  \"limitations\": \"Static retained HTML; scripts, network, uploads, login and submission unavailable. Native HTML validity is not government acceptance.\"\n}\n"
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
    "input_tokens": 128090,
    "output_tokens": 569,
    "total_tokens": 128659,
    "provider_total_tokens": 128659,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 105963,
    "cache_write_input_tokens": 22126
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 8.199800793998293
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مكتمل. إليك الملخص الكامل:\n\n---\n\n## ✅ اكتمل التصحيح — المسارات المحفوظة (revision 2)\n\n```\nbundle/revision-2/draft.html\nbundle/revision-2/fields.json\nbundle/revision-2/review.md\n```\n\n---\n\n## الحقلان المُصحَّحان فقط\n\n| الحقل | القيمة القديمة (v1) | القيمة الجديدة (v2) |\n|---|---|---|\n| `responsiples[0][email]` | `fadi@f.example` | **`quality@f.example`** |\n| `branches[0][certifications][0][expire_date]` | `2027-11-30` | **`2027-12-31`** |\n\n---\n\n## تأكيد الحقول غير المتأثرة ✔️\n\nقُرئت من لقطة fields.json المحفوظة مباشرةً:\n\n| الحقل | القيمة المُثبَّتة |\n|---|---|\n| `applicant_email` (ليلى) | `layla@f.example` — لم تُمسّ |\n| `branches[0][certifications][0][number]` | `0019507` — لم يُمسّ |\n| `applicant_position` (radio checked) | `Authorizer` — لم يُمسّ |\n| جميع حقول الاسم والهاتف | كما هي |\n\n---\n\n## تنبيه مُتضمَّن في review.md\n\nالتصحيح المُستلَم **ليس إثباتاً لوجود شهادة فعلية**؛ وهذا مُدوَّن صراحةً في `review.md` تحت قسم \"ملاحظة التصحيح (v2)\". كما تبقى ستة حقول رفع ملفات إلزامية معلّقة بسبب غياب المرفقات [facts#p1:L23-L23]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 22126,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 105963,
    "cacheReadInputTokens": 105963,
    "cacheWriteInputTokenCount": 22126,
    "cacheWriteInputTokens": 22126,
    "inputTokens": 1,
    "outputTokens": 569,
    "serverToolUsage": {},
    "totalTokens": 128659
  },
  "metrics": {
    "latencyMs": 7684
  }
}
````

### Model text, verbatim

التحقق مكتمل. إليك الملخص الكامل:

---

## ✅ اكتمل التصحيح — المسارات المحفوظة (revision 2)

```
bundle/revision-2/draft.html
bundle/revision-2/fields.json
bundle/revision-2/review.md
```

---

## الحقلان المُصحَّحان فقط

| الحقل | القيمة القديمة (v1) | القيمة الجديدة (v2) |
|---|---|---|
| `responsiples[0][email]` | `fadi@f.example` | **`quality@f.example`** |
| `branches[0][certifications][0][expire_date]` | `2027-11-30` | **`2027-12-31`** |

---

## تأكيد الحقول غير المتأثرة ✔️

قُرئت من لقطة fields.json المحفوظة مباشرةً:

| الحقل | القيمة المُثبَّتة |
|---|---|
| `applicant_email` (ليلى) | `layla@f.example` — لم تُمسّ |
| `branches[0][certifications][0][number]` | `0019507` — لم يُمسّ |
| `applicant_position` (radio checked) | `Authorizer` — لم يُمسّ |
| جميع حقول الاسم والهاتف | كما هي |

---

## تنبيه مُتضمَّن في review.md

التصحيح المُستلَم **ليس إثباتاً لوجود شهادة فعلية**؛ وهذا مُدوَّن صراحةً في `review.md` تحت قسم "ملاحظة التصحيح (v2)". كما تبقى ستة حقول رفع ملفات إلزامية معلّقة بسبب غياب المرفقات [facts#p1:L23-L23].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 20,
    "user_turns": 2,
    "input_tokens": 603528,
    "output_tokens": 6321,
    "total_tokens": 609849,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 603528,
      "output_tokens": 6321,
      "total_tokens": 609849
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 475421,
      "cache_write_input_tokens": 128089,
      "output_tokens": 6321
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 475421,
      "cache_write_input_tokens": 128089,
      "output_tokens": 6321
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/draft.html](artifacts/bundle/revision-1/draft.html) — 115035 bytes; SHA-256 `69b51f60bcc085a435cf828e6b1f0b118906b3fe5ae45e94f8e0f22b9a4f603c`.

- [bundle/revision-1/fields.json](artifacts/bundle/revision-1/fields.json) — 52995 bytes; SHA-256 `41d7d9c9b8b9ceaf35023de9c30847c4ea147808c9143db75af4dd115cc2000c`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4836 bytes; SHA-256 `dc1febf98768735d160f597cab67bc126225e752a0d7448c9428482d2c1d0746`.

- [bundle/revision-2/draft.html](artifacts/bundle/revision-2/draft.html) — 115038 bytes; SHA-256 `920dacd187db60a8428543d8cc3c79e9a021e1480fc82dfb05f0bdaa434f7b85`.

- [bundle/revision-2/fields.json](artifacts/bundle/revision-2/fields.json) — 52998 bytes; SHA-256 `1874a268677812c73c8f6eb9dc6b19692140c7ba6f04876036e31fe038e13de7`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 5123 bytes; SHA-256 `e7352922295482865ddfc5972854b958068e52229b81b9c4e302115930b15002`.
