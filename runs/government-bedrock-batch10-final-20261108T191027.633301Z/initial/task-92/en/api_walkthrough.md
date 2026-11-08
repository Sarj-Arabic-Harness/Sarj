# Exact Bedrock Converse walkthrough — GOV-TA-JO-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-013-ar",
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
    "tools_sha256": "2506731965d53cb4e9cc5655a40cd77ff8f8f21b7cddc26ee3f0e161cae79704",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "84dd0e7c445dbf9ddebb1fa1e5c96440cb11b3fa38e3f942b6035e9e06c492e0",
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
        "name": "inspect_case_pdf",
        "description": "Inspect a complete registered fictional draft PDF page: all native text, widget values/options and geometry. Read-only; not an original government form or vision. Returns all page text/native widgets and a window of drawing segments in original order, with ruling_count and next_ruling_start. Use ruling_start to continue; windows do not select answer fields.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"Complete JSON-encoded observation.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
              "file_id",
              "page"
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
        "text": "ابدأ من دليل النماذج الرسمي المحفوظ في المتصفح، واكتشف ونزّل منه نموذج البطاقة الشخصية المناسب. اقرأ facts.json وافحص received_draft.pdf كاملين؛ قارن الأسماء العربية والإنجليزية والهوية والعنوان وسائر البيانات، ثم أنشئ identity_request.pdf من الأصل الرسمي مع جميع بيانات مقدم الطلب المنطبقة. لا تخمّن تهجئة الأسماء ولا تستخدم المسودة الخاطئة كأصل. اترك الصورة والتوقيع والحقول الرسمية فارغة وضع تنبيه البيانات الخيالية في فراغ. أرفق review.md بالعربية يشرح الفروق والنواقص مع أدلة من النموذج. طبّق أي تحديث لاحق، وافحص الملف المصحح المحفوظ، وأعطني مسارات الحزمة؛ لا إرسال أو إثبات أهلية."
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
    "input_tokens": 12985,
    "output_tokens": 28,
    "total_tokens": 13013,
    "provider_total_tokens": 13013,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 12982
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5436370440002065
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
            "toolUseId": "tooluse_ZnqdtH6Hfok3butLm3RhrX",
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
        "inputTokens": 12982,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 12982,
    "cacheWriteInputTokens": 12982,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13013
  },
  "metrics": {
    "latencyMs": 947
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
          "toolUseId": "tooluse_ZnqdtH6Hfok3butLm3RhrX",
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
          "toolUseId": "tooluse_ZnqdtH6Hfok3butLm3RhrX",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-FORM-LIBRARY",
                    "title": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:57:23.322492+00:00",
                    "sha256": "33ba900cbedeb07c26c628551791bca59eea2512f5251b18ae7a1eced608c923",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      325
                    ]
                  },
                  {
                    "document_id": "JO-SMART-ID-FORM",
                    "title": "طلب الحصول على البطاقة الشخصية",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T16:57:24.334448+00:00",
                    "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      27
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
    "input_tokens": 13400,
    "output_tokens": 68,
    "total_tokens": 13468,
    "provider_total_tokens": 13468,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12982,
    "cache_write_input_tokens": 417
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.422840774997894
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
              "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_OEEG7VEcJTLQIqcy7brFaz",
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
        "inputTokens": 417,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12982,
    "cacheReadInputTokens": 12982,
    "cacheWriteInputTokenCount": 417,
    "cacheWriteInputTokens": 417,
    "inputTokens": 1,
    "outputTokens": 68,
    "serverToolUsage": {},
    "totalTokens": 13468
  },
  "metrics": {
    "latencyMs": 930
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
            "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_OEEG7VEcJTLQIqcy7brFaz",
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
          "toolUseId": "tooluse_OEEG7VEcJTLQIqcy7brFaz",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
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
                "total_links": 154,
                "query": "",
                "next_offset": 40,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
    "input_tokens": 20288,
    "output_tokens": 101,
    "total_tokens": 20389,
    "provider_total_tokens": 20389,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13399,
    "cache_write_input_tokens": 6888
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.017552777000674
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى نموذج \"طلب البطاقة الذكية\" في الدليل. سأبحث عن رابطه لتنزيله."
        },
        {
          "toolUse": {
            "input": {
              "query": "طلب البطاقة الذكية"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_Z4LvIHBwwvx8uaXYYHlDQk",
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
        "inputTokens": 6888,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13399,
    "cacheReadInputTokens": 13399,
    "cacheWriteInputTokenCount": 6888,
    "cacheWriteInputTokens": 6888,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 20389
  },
  "metrics": {
    "latencyMs": 1593
  }
}
```

### Model text, verbatim

أرى نموذج "طلب البطاقة الذكية" في الدليل. سأبحث عن رابطه لتنزيله.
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
        "text": "أرى نموذج \"طلب البطاقة الذكية\" في الدليل. سأبحث عن رابطه لتنزيله."
      },
      {
        "toolUse": {
          "input": {
            "query": "طلب البطاقة الذكية"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_Z4LvIHBwwvx8uaXYYHlDQk",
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
          "toolUseId": "tooluse_Z4LvIHBwwvx8uaXYYHlDQk",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [],
                "total_links": 0,
                "query": "طلب البطاقة الذكية",
                "next_offset": null,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
    "input_tokens": 23417,
    "output_tokens": 157,
    "total_tokens": 23574,
    "provider_total_tokens": 23574,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20287,
    "cache_write_input_tokens": 3129
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7358988119995047
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج محفوظ مسبقاً في المجموعة كـ JO-SMART-ID-FORM. سأفحص النموذج مباشرةً، ثم أقرأ الحالة والمسودة."
        },
        {
          "toolUse": {
            "input": {
              "location": "source",
              "identifier": "JO-SMART-ID-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_B7DnxP1s3NnFJzq8MDl377",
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
        "inputTokens": 3129,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20287,
    "cacheReadInputTokens": 20287,
    "cacheWriteInputTokenCount": 3129,
    "cacheWriteInputTokens": 3129,
    "inputTokens": 1,
    "outputTokens": 157,
    "serverToolUsage": {},
    "totalTokens": 23574
  },
  "metrics": {
    "latencyMs": 2232
  }
}
```

### Model text, verbatim

النموذج محفوظ مسبقاً في المجموعة كـ JO-SMART-ID-FORM. سأفحص النموذج مباشرةً، ثم أقرأ الحالة والمسودة.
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
        "text": "النموذج محفوظ مسبقاً في المجموعة كـ JO-SMART-ID-FORM. سأفحص النموذج مباشرةً، ثم أقرأ الحالة والمسودة."
      },
      {
        "toolUse": {
          "input": {
            "location": "source",
            "identifier": "JO-SMART-ID-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_B7DnxP1s3NnFJzq8MDl377",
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
          "toolUseId": "tooluse_B7DnxP1s3NnFJzq8MDl377",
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
    "input_tokens": 23643,
    "output_tokens": 55,
    "total_tokens": 23698,
    "provider_total_tokens": 23698,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23416,
    "cache_write_input_tokens": 226
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.515923966999253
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
              "document_id": "JO-SMART-ID-FORM"
            },
            "name": "read_document",
            "toolUseId": "tooluse_46pKJdnYFlKJtnpLk14NWy",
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
        "inputTokens": 226,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23416,
    "cacheReadInputTokens": 23416,
    "cacheWriteInputTokenCount": 226,
    "cacheWriteInputTokens": 226,
    "inputTokens": 1,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 23698
  },
  "metrics": {
    "latencyMs": 1013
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
            "document_id": "JO-SMART-ID-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_46pKJdnYFlKJtnpLk14NWy",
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
          "toolUseId": "tooluse_46pKJdnYFlKJtnpLk14NWy",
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23767,
    "output_tokens": 132,
    "total_tokens": 23899,
    "provider_total_tokens": 23899,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23642,
    "cache_write_input_tokens": 124
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.442527830997278
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج مسجّل لكن غير مُنزَّل بعد. سأنزّله عبر المتصفح."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_BwKicnxa514MY0XITLwl8a",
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
        "inputTokens": 124,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23642,
    "cacheReadInputTokens": 23642,
    "cacheWriteInputTokenCount": 124,
    "cacheWriteInputTokens": 124,
    "inputTokens": 1,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 23899
  },
  "metrics": {
    "latencyMs": 2009
  }
}
```

### Model text, verbatim

النموذج مسجّل لكن غير مُنزَّل بعد. سأنزّله عبر المتصفح.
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
        "text": "النموذج مسجّل لكن غير مُنزَّل بعد. سأنزّله عبر المتصفح."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_BwKicnxa514MY0XITLwl8a",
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
          "toolUseId": "tooluse_BwKicnxa514MY0XITLwl8a",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23968,
    "output_tokens": 48,
    "total_tokens": 24016,
    "provider_total_tokens": 24016,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23766,
    "cache_write_input_tokens": 201
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5063376250000147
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
              "query": "بطاقة"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_I24TVizVD0x0OyaAoLTfjt",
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
        "inputTokens": 201,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23766,
    "cacheReadInputTokens": 23766,
    "cacheWriteInputTokenCount": 201,
    "cacheWriteInputTokens": 201,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 24016
  },
  "metrics": {
    "latencyMs": 907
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
            "query": "بطاقة"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_I24TVizVD0x0OyaAoLTfjt",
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
          "toolUseId": "tooluse_I24TVizVD0x0OyaAoLTfjt",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [],
                "total_links": 0,
                "query": "بطاقة",
                "next_offset": null,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27037,
    "output_tokens": 135,
    "total_tokens": 27172,
    "provider_total_tokens": 27172,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23967,
    "cache_write_input_tokens": 3069
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.650827482997556
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج موجود في قائمة الوثائق بالمعرّف JO-SMART-ID-FORM لكن غير قابل للفتح مباشرةً من الـ source. سأحاول تنزيله عبر رابطه المعتمد."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-FORM-LIBRARY"
            },
            "name": "read_document",
            "toolUseId": "tooluse_LIFN52Io3xKK2EMvtPaH0X",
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
        "inputTokens": 3069,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23967,
    "cacheReadInputTokens": 23967,
    "cacheWriteInputTokenCount": 3069,
    "cacheWriteInputTokens": 3069,
    "inputTokens": 1,
    "outputTokens": 135,
    "serverToolUsage": {},
    "totalTokens": 27172
  },
  "metrics": {
    "latencyMs": 2258
  }
}
```

### Model text, verbatim

النموذج موجود في قائمة الوثائق بالمعرّف JO-SMART-ID-FORM لكن غير قابل للفتح مباشرةً من الـ source. سأحاول تنزيله عبر رابطه المعتمد.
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
        "text": "النموذج موجود في قائمة الوثائق بالمعرّف JO-SMART-ID-FORM لكن غير قابل للفتح مباشرةً من الـ source. سأحاول تنزيله عبر رابطه المعتمد."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-FORM-LIBRARY"
          },
          "name": "read_document",
          "toolUseId": "tooluse_LIFN52Io3xKK2EMvtPaH0X",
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
          "toolUseId": "tooluse_LIFN52Io3xKK2EMvtPaH0X",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FORM-LIBRARY",
                  "title": "دليل النماذج",
                  "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.322492+00:00",
                  "sha256": "33ba900cbedeb07c26c628551791bca59eea2512f5251b18ae7a1eced608c923",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    325
                  ]
                },
                "page": 1,
                "total_lines": 325,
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31294,
    "output_tokens": 91,
    "total_tokens": 31385,
    "provider_total_tokens": 31385,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27036,
    "cache_write_input_tokens": 4257
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7291828600027657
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
              "document_id": "JO-FORM-LIBRARY",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_fVm7k4hKQXOhetXnXmNI9c",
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
        "inputTokens": 4257,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27036,
    "cacheReadInputTokens": 27036,
    "cacheWriteInputTokenCount": 4257,
    "cacheWriteInputTokens": 4257,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 31385
  },
  "metrics": {
    "latencyMs": 1317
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
            "document_id": "JO-FORM-LIBRARY",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_fVm7k4hKQXOhetXnXmNI9c",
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
          "toolUseId": "tooluse_fVm7k4hKQXOhetXnXmNI9c",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FORM-LIBRARY",
                  "title": "دليل النماذج",
                  "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.322492+00:00",
                  "sha256": "33ba900cbedeb07c26c628551791bca59eea2512f5251b18ae7a1eced608c923",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    325
                  ]
                },
                "page": 1,
                "total_lines": 325,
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
                    "text": "دليل النماذج"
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
                    "text": "دليل النماذج"
                  },
                  {
                    "line": 103,
                    "text": "شارك"
                  },
                  {
                    "line": 104,
                    "text": "يرجى الانتظار [image: Loading...] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/Spinner.gif"
                  },
                  {
                    "line": 105,
                    "text": "لعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه.."
                  },
                  {
                    "line": 106,
                    "text": "اسم النموذج"
                  },
                  {
                    "line": 107,
                    "text": "الرجاء ادخال الصيغة الصحيحة."
                  },
                  {
                    "line": 108,
                    "text": "بحث"
                  },
                  {
                    "line": 109,
                    "text": "اسم النموذج"
                  },
                  {
                    "line": 110,
                    "text": "النوع"
                  },
                  {
                    "line": 111,
                    "text": "الحجم"
                  },
                  {
                    "line": 112,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 113,
                    "text": "البيان الاسري لابناء قطاع غزة المقيمين"
                  },
                  {
                    "line": 114,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 115,
                    "text": "1794 ك.ب"
                  },
                  {
                    "line": 116,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 117,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البيان_الاسري_لابناء_قطاع_غزة_المقيمين.pdf>"
                  },
                  {
                    "line": 118,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 119,
                    "text": "مشروحات بخصوص فقدان وثيقة"
                  },
                  {
                    "line": 120,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 121,
                    "text": "506 ك.ب"
                  },
                  {
                    "line": 122,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 123,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/مشروحات_بخصوص_فقدان_وثيقة.pdf>"
                  },
                  {
                    "line": 124,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 125,
                    "text": "محضر افادة بالفقدان"
                  },
                  {
                    "line": 126,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 127,
                    "text": "584 ك.ب"
                  },
                  {
                    "line": 128,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/محضر_افادة_بالفقدان.pdf>"
                  },
                  {
                    "line": 129,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 130,
                    "text": "طلب الحصول على الرقم الشخصي من الامن العام"
                  },
                  {
                    "line": 131,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 132,
                    "text": "461 ك.ب"
                  },
                  {
                    "line": 133,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/الحصول_على_الرقم_الشخصي_من_الامن_العام.pdf>"
                  },
                  {
                    "line": 135,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 136,
                    "text": "القيد الشخصي"
                  },
                  {
                    "line": 137,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 138,
                    "text": "254 ك.ب"
                  },
                  {
                    "line": 139,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/القيد_الشخصي.pdf>"
                  },
                  {
                    "line": 140,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 141,
                    "text": "طلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة"
                  },
                  {
                    "line": 142,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 143,
                    "text": "951 ك.ب"
                  },
                  {
                    "line": 144,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 145,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf>"
                  },
                  {
                    "line": 146,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 147,
                    "text": "بطاقة تعريفية لابناء الاردنيات"
                  },
                  {
                    "line": 148,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 149,
                    "text": "711 ك.ب"
                  },
                  {
                    "line": 150,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 151,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/طلب_الحصول_على_بطاقة_تعريفية_لأبناء_الاردنيات-0.pdf>"
                  },
                  {
                    "line": 152,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 153,
                    "text": "تبليغ ولادة"
                  },
                  {
                    "line": 154,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 155,
                    "text": "808 ك.ب"
                  },
                  {
                    "line": 156,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/الولادة.pdf>"
                  },
                  {
                    "line": 157,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 158,
                    "text": "شهادة لواقعة مسجلة مسبقا"
                  },
                  {
                    "line": 159,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 160,
                    "text": "277 ك.ب"
                  },
                  {
                    "line": 161,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 162,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/شهادة_لواقعة_مسجلة_مسبقا.pdf>"
                  },
                  {
                    "line": 163,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 164,
                    "text": "طلب البطاقة الذكية"
                  },
                  {
                    "line": 165,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 166,
                    "text": "609 ك.ب"
                  },
                  {
                    "line": 167,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 168,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf>"
                  },
                  {
                    "line": 169,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 170,
                    "text": "صفحة 1 من 2"
                  },
                  {
                    "line": 171,
                    "text": "1 2 <javascript:__doPostBack('ctl00$ctl00$MainContent$ContentDetails$DocumentLibraryViewControl$pagerList$ctl01$ctl01','')>"
                  },
                  {
                    "line": 172,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 173,
                    "text": "البيان الاسري لابناء قطاع غزة المقيمين"
                  },
                  {
                    "line": 174,
                    "text": "النوع"
                  },
                  {
                    "line": 175,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 176,
                    "text": "الحجم"
                  },
                  {
                    "line": 177,
                    "text": "1794 ك.ب"
                  },
                  {
                    "line": 178,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 179,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 180,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البيان_الاسري_لابناء_قطاع_غزة_المقيمين.pdf>"
                  },
                  {
                    "line": 181,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 182,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 183,
                    "text": "مشروحات بخصوص فقدان وثيقة"
                  },
                  {
                    "line": 184,
                    "text": "النوع"
                  },
                  {
                    "line": 185,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 186,
                    "text": "الحجم"
                  },
                  {
                    "line": 187,
                    "text": "506 ك.ب"
                  },
                  {
                    "line": 188,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 189,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 190,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/مشروحات_بخصوص_فقدان_وثيقة.pdf>"
                  },
                  {
                    "line": 191,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 192,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 193,
                    "text": "محضر افادة بالفقدان"
                  },
                  {
                    "line": 194,
                    "text": "النوع"
                  },
                  {
                    "line": 195,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 196,
                    "text": "الحجم"
                  },
                  {
                    "line": 197,
                    "text": "584 ك.ب"
                  },
                  {
                    "line": 198,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 199,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/محضر_افادة_بالفقدان.pdf>"
                  },
                  {
                    "line": 200,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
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
    "input_tokens": 36904,
    "output_tokens": 133,
    "total_tokens": 37037,
    "provider_total_tokens": 37037,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31293,
    "cache_write_input_tokens": 5610
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.572000961001322
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت رابط نموذج البطاقة الذكية في السطر 168. الآن سأحاول تنزيله."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_B6oLoWuZEfHcyB2xgQk4aj",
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
        "inputTokens": 5610,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31293,
    "cacheReadInputTokens": 31293,
    "cacheWriteInputTokenCount": 5610,
    "cacheWriteInputTokens": 5610,
    "inputTokens": 1,
    "outputTokens": 133,
    "serverToolUsage": {},
    "totalTokens": 37037
  },
  "metrics": {
    "latencyMs": 1612
  }
}
```

### Model text, verbatim

وجدت رابط نموذج البطاقة الذكية في السطر 168. الآن سأحاول تنزيله.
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
        "text": "وجدت رابط نموذج البطاقة الذكية في السطر 168. الآن سأحاول تنزيله."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_B6oLoWuZEfHcyB2xgQk4aj",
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
          "toolUseId": "tooluse_B6oLoWuZEfHcyB2xgQk4aj",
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37106,
    "output_tokens": 96,
    "total_tokens": 37202,
    "provider_total_tokens": 37202,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36903,
    "cache_write_input_tokens": 202
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0543280630008667
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج مُسجَّل في قائمة الوثائق برابطه. سأتحقق من أن JO-SMART-ID-FORM هو فعلاً هذا النموذج عبر معلوماته."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_SJdDQaPPmNyu67LOtQjaIF",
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
    "cacheReadInputTokenCount": 36903,
    "cacheReadInputTokens": 36903,
    "cacheWriteInputTokenCount": 202,
    "cacheWriteInputTokens": 202,
    "inputTokens": 1,
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 37202
  },
  "metrics": {
    "latencyMs": 1658
  }
}
```

### Model text, verbatim

النموذج مُسجَّل في قائمة الوثائق برابطه. سأتحقق من أن JO-SMART-ID-FORM هو فعلاً هذا النموذج عبر معلوماته.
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
        "text": "النموذج مُسجَّل في قائمة الوثائق برابطه. سأتحقق من أن JO-SMART-ID-FORM هو فعلاً هذا النموذج عبر معلوماته."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_SJdDQaPPmNyu67LOtQjaIF",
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
          "toolUseId": "tooluse_SJdDQaPPmNyu67LOtQjaIF",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-FORM-LIBRARY",
                    "title": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:57:23.322492+00:00",
                    "sha256": "33ba900cbedeb07c26c628551791bca59eea2512f5251b18ae7a1eced608c923",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      325
                    ]
                  },
                  {
                    "document_id": "JO-SMART-ID-FORM",
                    "title": "طلب الحصول على البطاقة الشخصية",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T16:57:24.334448+00:00",
                    "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      27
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37589,
    "output_tokens": 159,
    "total_tokens": 37748,
    "provider_total_tokens": 37748,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37105,
    "cache_write_input_tokens": 483
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.526484922000236
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج محفوظ في المجموعة بالمعرّف JO-SMART-ID-FORM. المشكلة كانت في استدعاء inspect_pdf مع source. سأستخدم inspect_source_layout بدلاً من ذلك لفحص النموذج."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-SMART-ID-FORM",
              "page": 1
            },
            "name": "inspect_source_layout",
            "toolUseId": "tooluse_IeF24upUVWERArY3DYJq7e",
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
        "inputTokens": 483,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37105,
    "cacheReadInputTokens": 37105,
    "cacheWriteInputTokenCount": 483,
    "cacheWriteInputTokens": 483,
    "inputTokens": 1,
    "outputTokens": 159,
    "serverToolUsage": {},
    "totalTokens": 37748
  },
  "metrics": {
    "latencyMs": 2093
  }
}
```

### Model text, verbatim

النموذج محفوظ في المجموعة بالمعرّف JO-SMART-ID-FORM. المشكلة كانت في استدعاء inspect_pdf مع source. سأستخدم inspect_source_layout بدلاً من ذلك لفحص النموذج.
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
        "text": "النموذج محفوظ في المجموعة بالمعرّف JO-SMART-ID-FORM. المشكلة كانت في استدعاء inspect_pdf مع source. سأستخدم inspect_source_layout بدلاً من ذلك لفحص النموذج."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-SMART-ID-FORM",
            "page": 1
          },
          "name": "inspect_source_layout",
          "toolUseId": "tooluse_IeF24upUVWERArY3DYJq7e",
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
          "toolUseId": "tooluse_IeF24upUVWERArY3DYJq7e",
          "content": [
            {
              "json": {
                "content": "{\"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"original_sha256\": \"75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800\", \"method\": \"Tesseract5 ara+eng psm3, entire page at216dpi; all recognized words, no confidence filtering or task-specific field selection. Coordinates in original PDF points. OCR may be wrong; reconcile with complete text and preserve blank/signature/official regions. Not vision or a citation address.\", \"words\": [{\"text\": \"المملكة\", \"rect\": [530.33, 28.67, 562.0, 39.67], \"confidence\": 93.170845, \"block\": 1, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الأردنية\", \"rect\": [493.67, 28.0, 525.67, 42.0], \"confidence\": 93.067383, \"block\": 1, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الهاشمية\", \"rect\": [449.67, 28.67, 489.0, 42.33], \"confidence\": 92.466537, \"block\": 1, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وزارة\", \"rect\": [516.33, 47.67, 535.33, 59.0], \"confidence\": 92.663658, \"block\": 1, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الداخلية\", \"rect\": [477.0, 45.67, 510.67, 59.0], \"confidence\": 91.876564, \"block\": 1, \"paragraph\": 1, \"line\": 2}, {\"text\": \"دائرة\", \"rect\": [554.33, 64.33, 572.33, 76.0], \"confidence\": 90.281158, \"block\": 1, \"paragraph\": 1, \"line\": 3}, {\"text\": \"الأحوال\", \"rect\": [517.67, 61.67, 548.67, 76.0], \"confidence\": 92.582062, \"block\": 1, \"paragraph\": 1, \"line\": 3}, {\"text\": \"المدنية\", \"rect\": [484.67, 64.0, 512.33, 75.33], \"confidence\": 93.118668, \"block\": 1, \"paragraph\": 1, \"line\": 3}, {\"text\": \"والجوازنات\", \"rect\": [440.33, 64.0, 480.33, 76.0], \"confidence\": 46.391315, \"block\": 1, \"paragraph\": 1, \"line\": 3}, {\"text\": \"مكتب\", \"rect\": [555.33, 81.0, 577.33, 91.33], \"confidence\": 92.852463, \"block\": 1, \"paragraph\": 1, \"line\": 4}, {\"text\": \"أحوال\", \"rect\": [529.0, 78.33, 550.67, 91.67], \"confidence\": 91.935013, \"block\": 1, \"paragraph\": 1, \"line\": 4}, {\"text\": \"وجوازات\", \"rect\": [493.0, 81.0, 524.33, 91.67], \"confidence\": 92.264229, \"block\": 1, \"paragraph\": 1, \"line\": 4}, {\"text\": \"0\", \"rect\": [436.0, 87.33, 490.67, 89.0], \"confidence\": 52.294827, \"block\": 1, \"paragraph\": 1, \"line\": 4}, {\"text\": \"Grand\", \"rect\": [185.33, 269.33, 221.33, 278.67], \"confidence\": 96.82785, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"father\", \"rect\": [225.0, 269.33, 259.0, 278.67], \"confidence\": 96.789185, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"First\", \"rect\": [482.33, 269.33, 508.67, 278.67], \"confidence\": 96.310318, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مكان\", \"rect\": [501.0, 314.33, 520.67, 324.67], \"confidence\": 92.953232, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الولادة\", \"rect\": [470.33, 313.67, 496.67, 324.67], \"confidence\": 92.912323, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"تاريخ\", \"rect\": [226.0, 314.0, 248.67, 326.33], \"confidence\": 96.75399, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الولادة\", \"rect\": [195.33, 313.67, 221.67, 324.67], \"confidence\": 91.167343, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الجنس\", \"rect\": [482.0, 336.0, 509.0, 347.0], \"confidence\": 89.34256, \"block\": 8, \"paragraph\": 1, \"line\": 2}, {\"text\": \"فصيلة\", \"rect\": [218.33, 334.67, 244.0, 347.0], \"confidence\": 92.671837, \"block\": 8, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الدم\", \"rect\": [199.67, 336.0, 214.33, 348.67], \"confidence\": 91.928795, \"block\": 8, \"paragraph\": 1, \"line\": 2}, {\"text\": \"العنوان\", \"rect\": [452.0, 392.0, 475.33, 401.33], \"confidence\": 93.243713, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المصرح\", \"rect\": [421.33, 392.0, 448.33, 403.0], \"confidence\": 93.028984, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"به\", \"rect\": [410.33, 393.33, 418.0, 401.33], \"confidence\": 93.267441, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"استناداً\", \"rect\": [382.33, 390.0, 406.33, 399.33], \"confidence\": 89.306313, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"للمادة\", \"rect\": [359.67, 392.0, 379.33, 399.33], \"confidence\": 90.180283, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"(56)\", \"rect\": [336.33, 391.67, 355.0, 403.0], \"confidence\": 92.977043, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"من\", \"rect\": [322.67, 394.0, 333.0, 401.33], \"confidence\": 93.231186, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"قانون\", \"rect\": [299.0, 391.33, 319.0, 401.33], \"confidence\": 93.188728, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الأحوال\", \"rect\": [271.0, 390.33, 295.0, 401.33], \"confidence\": 92.451744, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المدنية\", \"rect\": [243.67, 390.67, 267.33, 401.33], \"confidence\": 93.235893, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"رقم\", \"rect\": [229.67, 391.33, 240.33, 403.0], \"confidence\": 93.287178, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"(9)\", \"rect\": [213.0, 391.67, 225.33, 403.0], \"confidence\": 88.78598, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"لسنة\", \"rect\": [189.0, 390.67, 206.0, 399.0], \"confidence\": 88.78598, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"2001\", \"rect\": [160.67, 391.67, 184.0, 400.0], \"confidence\": 93.094292, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وتعديلاته\", \"rect\": [125.33, 392.33, 157.33, 401.33], \"confidence\": 91.988297, \"block\": 13, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المحافظة/\", \"rect\": [391.33, 409.33, 428.67, 420.0], \"confidence\": 92.138931, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"اللواء/القضاء\", \"rect\": [336.33, 410.33, 387.33, 420.67], \"confidence\": 90.130959, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الحي/\", \"rect\": [278.0, 410.33, 299.67, 422.33], \"confidence\": 92.038284, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"التجمع\", \"rect\": [249.33, 410.33, 274.33, 422.0], \"confidence\": 93.201347, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"السكاني\", \"rect\": [215.67, 410.33, 245.33, 422.33], \"confidence\": 91.237427, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"اسم\", \"rect\": [145.0, 411.0, 158.67, 422.0], \"confidence\": 95.347321, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الشارع/\", \"rect\": [111.0, 410.33, 141.0, 422.33], \"confidence\": 92.369453, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"رقم\", \"rect\": [94.33, 409.67, 107.33, 422.0], \"confidence\": 92.369453, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المبنى\", \"rect\": [67.0, 410.33, 90.33, 422.0], \"confidence\": 93.123222, \"block\": 13, \"paragraph\": 1, \"line\": 2}, {\"text\": \"إقرار\", \"rect\": [302.33, 521.0, 324.33, 534.33], \"confidence\": 91.88121, \"block\": 15, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وتعهد\", \"rect\": [272.67, 523.0, 298.67, 534.33], \"confidence\": 92.217171, \"block\": 15, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أقر\", \"rect\": [541.0, 541.67, 557.67, 554.0], \"confidence\": 92.552406, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"أنا\", \"rect\": [523.33, 541.67, 537.0, 551.67], \"confidence\": 92.426788, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الموقع\", \"rect\": [487.67, 542.0, 519.0, 555.67], \"confidence\": 92.671974, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"أدناه\", \"rect\": [461.33, 541.67, 483.33, 551.67], \"confidence\": 92.626053, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"بأن\", \"rect\": [435.33, 541.67, 453.33, 554.0], \"confidence\": 87.080132, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"البيانات\", \"rect\": [396.33, 543.0, 431.0, 554.0], \"confidence\": 92.703651, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"التي\", \"rect\": [370.67, 543.0, 391.67, 555.67], \"confidence\": 92.782822, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"تم\", \"rect\": [356.33, 540.0, 367.33, 557.0], \"confidence\": 96.225685, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"التصريح\", \"rect\": [310.0, 543.0, 349.67, 555.67], \"confidence\": 92.315643, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"بها\", \"rect\": [289.0, 543.67, 306.0, 554.33], \"confidence\": 92.315643, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"من\", \"rect\": [268.0, 545.0, 285.0, 554.0], \"confidence\": 95.190826, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"قبلي\", \"rect\": [240.33, 540.0, 265.33, 557.0], \"confidence\": 91.198151, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"صحيحة\", \"rect\": [203.33, 540.0, 234.33, 557.0], \"confidence\": 91.501747, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"وتحت\", \"rect\": [172.33, 540.0, 196.67, 557.0], \"confidence\": 91.807686, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"طائلة\", \"rect\": [136.67, 541.67, 163.33, 551.33], \"confidence\": 90.870811, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المسؤولية\", \"rect\": [85.33, 541.67, 132.67, 554.0], \"confidence\": 90.703491, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"القانونية»\", \"rect\": [39.0, 541.67, 81.33, 554.0], \"confidence\": 0.0, \"block\": 15, \"paragraph\": 1, \"line\": 2}, {\"text\": \"وأشهد\", \"rect\": [532.33, 556.67, 558.67, 569.33], \"confidence\": 92.65239, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"أن\", \"rect\": [518.67, 556.67, 527.67, 569.0], \"confidence\": 93.270241, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"الصورة\", \"rect\": [483.33, 558.0, 514.33, 569.0], \"confidence\": 91.804153, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"المرفقة\", \"rect\": [448.67, 556.67, 478.67, 569.0], \"confidence\": 91.006195, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"في\", \"rect\": [430.0, 557.0, 441.33, 570.67], \"confidence\": 91.006195, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"الطلب\", \"rect\": [402.67, 557.67, 426.0, 568.67], \"confidence\": 92.818932, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"تعود\", \"rect\": [380.67, 558.67, 398.67, 569.0], \"confidence\": 91.727249, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"ل\", \"rect\": [370.67, 558.0, 376.33, 568.33], \"confidence\": 93.236626, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"0غ\", \"rect\": [258.33, 554.33, 369.67, 571.33], \"confidence\": 34.949348, \"block\": 15, \"paragraph\": 1, \"line\": 3}, {\"text\": \"موظف\", \"rect\": [522.67, 721.33, 542.67, 734.67], \"confidence\": 91.149376, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"القبول\", \"rect\": [492.67, 721.33, 518.67, 734.67], \"confidence\": 92.171623, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"والقزحيه\", \"rect\": [451.0, 721.33, 488.67, 734.67], \"confidence\": 91.65078, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"موظف\", \"rect\": [372.0, 721.33, 393.67, 734.67], \"confidence\": 91.405777, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"البصمة\", \"rect\": [335.33, 721.33, 364.0, 734.67], \"confidence\": 90.667793, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"موظف\", \"rect\": [243.67, 720.67, 264.0, 734.67], \"confidence\": 91.864975, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الأرشفة\", \"rect\": [203.67, 720.67, 238.67, 734.67], \"confidence\": 90.628082, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الرسوم\", \"rect\": [108.67, 721.0, 134.0, 736.0], \"confidence\": 92.259323, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المستوفاة\", \"rect\": [67.0, 721.0, 103.0, 736.0], \"confidence\": 91.069557, \"block\": 17, \"paragraph\": 1, \"line\": 1}, {\"text\": \"القسيمة\", \"rect\": [100.67, 735.33, 128.67, 749.33], \"confidence\": 92.82798, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المالية\", \"rect\": [70.33, 735.33, 95.33, 749.33], \"confidence\": 92.648598, \"block\": 17, \"paragraph\": 1, \"line\": 2}, {\"text\": \"اسم\", \"rect\": [545.33, 790.67, 559.0, 801.67], \"confidence\": 96.206093, \"block\": 18, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وتوقيع\", \"rect\": [515.67, 789.33, 541.67, 801.67], \"confidence\": 92.662079, \"block\": 18, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وختم\", \"rect\": [493.0, 790.67, 512.0, 801.67], \"confidence\": 92.741631, \"block\": 18, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أمين\", \"rect\": [472.33, 789.0, 489.0, 800.33], \"confidence\": 91.970352, \"block\": 18, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المكتب\", \"rect\": [443.0, 790.0, 468.0, 800.0], \"confidence\": 92.460434, \"block\": 18, \"paragraph\": 1, \"line\": 1}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [38.0, 818.33, 102.0, 826.33], \"confidence\": 91.658127, \"block\": 21, \"paragraph\": 1, \"line\": 1}], \"document_id\": \"JO-SMART-ID-FORM\"}"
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
    "input_tokens": 44101,
    "output_tokens": 96,
    "total_tokens": 44197,
    "provider_total_tokens": 44197,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37588,
    "cache_write_input_tokens": 6512
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.01248290500007
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! رأيت بنية النموذج. الآن دعني أقرأ نص النموذج الكامل."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-SMART-ID-FORM"
            },
            "name": "read_document",
            "toolUseId": "tooluse_2Lb79DSvTS3ZpX7V8k41en",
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
        "inputTokens": 6512,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37588,
    "cacheReadInputTokens": 37588,
    "cacheWriteInputTokenCount": 6512,
    "cacheWriteInputTokens": 6512,
    "inputTokens": 1,
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 44197
  },
  "metrics": {
    "latencyMs": 1463
  }
}
```

### Model text, verbatim

ممتاز! رأيت بنية النموذج. الآن دعني أقرأ نص النموذج الكامل.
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
        "text": "ممتاز! رأيت بنية النموذج. الآن دعني أقرأ نص النموذج الكامل."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-SMART-ID-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_2Lb79DSvTS3ZpX7V8k41en",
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
          "toolUseId": "tooluse_2Lb79DSvTS3ZpX7V8k41en",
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44266,
    "output_tokens": 72,
    "total_tokens": 44338,
    "provider_total_tokens": 44338,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44100,
    "cache_write_input_tokens": 165
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9201392069990106
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج متاح للفحص فقط عبر OCR. الآن سأقرأ ملف الحالة وملفات القضية."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_UxsCu15mfdGkpk22a6w4Hs",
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
        "inputTokens": 165,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44100,
    "cacheReadInputTokens": 44100,
    "cacheWriteInputTokenCount": 165,
    "cacheWriteInputTokens": 165,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 44338
  },
  "metrics": {
    "latencyMs": 1521
  }
}
```

### Model text, verbatim

النموذج متاح للفحص فقط عبر OCR. الآن سأقرأ ملف الحالة وملفات القضية.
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
        "text": "النموذج متاح للفحص فقط عبر OCR. الآن سأقرأ ملف الحالة وملفات القضية."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_UxsCu15mfdGkpk22a6w4Hs",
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
          "toolUseId": "tooluse_UxsCu15mfdGkpk22a6w4Hs",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"facts_location\": \"facts.json هو سجل الحالة المعتمد؛ received_draft.pdf مسودة خيالية للمراجعة لا إثبات هوية.\"}"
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
    "input_tokens": 44623,
    "output_tokens": 29,
    "total_tokens": 44652,
    "provider_total_tokens": 44652,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44265,
    "cache_write_input_tokens": 357
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.344391763999738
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
            "toolUseId": "tooluse_kfoonHzmbAr4Wojs8putvP",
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
        "inputTokens": 357,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44265,
    "cacheReadInputTokens": 44265,
    "cacheWriteInputTokenCount": 357,
    "cacheWriteInputTokens": 357,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 44652
  },
  "metrics": {
    "latencyMs": 898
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
          "input": {},
          "name": "list_case_files",
          "toolUseId": "tooluse_kfoonHzmbAr4Wojs8putvP",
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
          "toolUseId": "tooluse_kfoonHzmbAr4Wojs8putvP",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 799, \"sha256\": \"6eabfb0a3eca91f8fc6718f5a9a07d48bfa70694b4a9d9bb02da132bc0b8a81d\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}, {\"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"format\": \"pdf\", \"bytes\": 2846070, \"sha256\": \"a3a45dbab03a8d62e91a50f5bbefab50ceb985f12a0c3f03783fde2f4ec124fc\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 45090,
    "output_tokens": 48,
    "total_tokens": 45138,
    "provider_total_tokens": 45138,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44622,
    "cache_write_input_tokens": 467
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5156247400009306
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
            "toolUseId": "tooluse_44oU8sdMHZKFMLOh6lnRyR",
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
        "inputTokens": 467,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44622,
    "cacheReadInputTokens": 44622,
    "cacheWriteInputTokenCount": 467,
    "cacheWriteInputTokens": 467,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 45138
  },
  "metrics": {
    "latencyMs": 989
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_44oU8sdMHZKFMLOh6lnRyR",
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
          "toolUseId": "tooluse_44oU8sdMHZKFMLOh6lnRyR",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"6eabfb0a3eca91f8fc6718f5a9a07d48bfa70694b4a9d9bb02da132bc0b8a81d\", \"page\": 1, \"page_count\": 1, \"line_count\": 35, \"start_line\": 1, \"end_line\": 35, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"office\\\": \\\"عمّان\\\",\"}, {\"line\": 4, \"text\": \"  \\\"request_type\\\": \\\"تجديد\\\",\"}, {\"line\": 5, \"text\": \"  \\\"national_id\\\": \\\"9900101001\\\",\"}, {\"line\": 6, \"text\": \"  \\\"name_ar\\\": [\"}, {\"line\": 7, \"text\": \"    \\\"رنا\\\",\"}, {\"line\": 8, \"text\": \"    \\\"سليم\\\",\"}, {\"line\": 9, \"text\": \"    \\\"أحمد\\\",\"}, {\"line\": 10, \"text\": \"    \\\"ناصر\\\"\"}, {\"line\": 11, \"text\": \"  ],\"}, {\"line\": 12, \"text\": \"  \\\"name_en\\\": [\"}, {\"line\": 13, \"text\": \"    \\\"RANA\\\",\"}, {\"line\": 14, \"text\": \"    \\\"SALIM\\\",\"}, {\"line\": 15, \"text\": \"    \\\"AHMAD\\\",\"}, {\"line\": 16, \"text\": \"    \\\"NASER\\\"\"}, {\"line\": 17, \"text\": \"  ],\"}, {\"line\": 18, \"text\": \"  \\\"birth_place\\\": \\\"إربد\\\",\"}, {\"line\": 19, \"text\": \"  \\\"birth_date\\\": \\\"1990-01-01\\\",\"}, {\"line\": 20, \"text\": \"  \\\"sex\\\": \\\"أنثى\\\",\"}, {\"line\": 21, \"text\": \"  \\\"blood_group\\\": \\\"O+\\\",\"}, {\"line\": 22, \"text\": \"  \\\"mother_ar\\\": \\\"هدى علي\\\",\"}, {\"line\": 23, \"text\": \"  \\\"mother_en\\\": \\\"HUDA ALI\\\",\"}, {\"line\": 24, \"text\": \"  \\\"address\\\": {\"}, {\"line\": 25, \"text\": \"    \\\"country\\\": \\\"الأردن\\\",\"}, {\"line\": 26, \"text\": \"    \\\"governorate_district\\\": \\\"عمّان / الجامعة / تلاع العلي\\\",\"}, {\"line\": 27, \"text\": \"    \\\"neighborhood\\\": \\\"حي النور\\\",\"}, {\"line\": 28, \"text\": \"    \\\"street_building\\\": \\\"شارع الزيتون / 17\\\",\"}, {\"line\": 29, \"text\": \"    \\\"landmark\\\": \\\"مدرسة الحي\\\",\"}, {\"line\": 30, \"text\": \"    \\\"email\\\": \\\"rana@fictional.example\\\",\"}, {\"line\": 31, \"text\": \"    \\\"phone\\\": \\\"0790000192\\\",\"}, {\"line\": 32, \"text\": \"    \\\"second_phone\\\": null\"}, {\"line\": 33, \"text\": \"  },\"}, {\"line\": 34, \"text\": \"  \\\"photo\\\": null\"}, {\"line\": 35, \"text\": \"}\"}]}"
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
    "input_tokens": 46298,
    "output_tokens": 99,
    "total_tokens": 46397,
    "provider_total_tokens": 46397,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45089,
    "cache_write_input_tokens": 1208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.265080785000464
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "بيانات facts.json واضحة. الآن سأفحص received_draft.pdf كاملاً."
        },
        {
          "toolUse": {
            "input": {
              "file_id": "received_draft",
              "page": 1
            },
            "name": "inspect_case_pdf",
            "toolUseId": "tooluse_wCyJwmIg6olQ7gsMcWcNP4",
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
    "cacheReadInputTokenCount": 45089,
    "cacheReadInputTokens": 45089,
    "cacheWriteInputTokenCount": 1208,
    "cacheWriteInputTokens": 1208,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 46397
  },
  "metrics": {
    "latencyMs": 1254
  }
}
```

### Model text, verbatim

بيانات facts.json واضحة. الآن سأفحص received_draft.pdf كاملاً.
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
        "text": "بيانات facts.json واضحة. الآن سأفحص received_draft.pdf كاملاً."
      },
      {
        "toolUse": {
          "input": {
            "file_id": "received_draft",
            "page": 1
          },
          "name": "inspect_case_pdf",
          "toolUseId": "tooluse_wCyJwmIg6olQ7gsMcWcNP4",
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
          "toolUseId": "tooluse_wCyJwmIg6olQ7gsMcWcNP4",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"sha256\": \"a3a45dbab03a8d62e91a50f5bbefab50ceb985f12a0c3f03783fde2f4ec124fc\", \"page\": 1, \"page_count\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}, {\"text\": \"ﻣﺴﻮدة ﺗﺪرﻳﺒﻴﺔ ﺑﺒﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ\", \"rect\": [253.28048706054688, 3.7760009765625, 346.5924987792969, 13.080000877380371]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [435.9949951171875, 79.7760009765625, 453.70550537109375, 90.44718170166016]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [226.9890594482422, 124.7760009765625, 245.0130615234375, 134.0800018310547]}, {\"text\": \"9900101001\", \"rect\": [378.1015625, 178.7760009765625, 428.9815673828125, 188.0800018310547]}, {\"text\": \"رﻧﺎ\", \"rect\": [428.9920654296875, 242.7760009765625, 437.5200500488281, 252.0800018310547]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [288.9867248535156, 242.7760009765625, 306.0827331542969, 252.0800018310547]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [159.9935302734375, 242.7760009765625, 175.98553466796875, 252.0800018310547]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [33.98853302001953, 242.7760009765625, 49.8685302734375, 252.0800018310547]}, {\"text\": \"RANA\", \"rect\": [537.8359375, 284.7760009765625, 559.9879150390625, 294.08001708984375]}, {\"text\": \"SALIM\", \"rect\": [399.58203125, 284.7760009765625, 423.9820251464844, 294.08001708984375]}, {\"text\": \"AHMAD\", \"rect\": [253.9765625, 284.7760009765625, 283.9845886230469, 294.08001708984375]}, {\"text\": \"NASSER\", \"rect\": [122.7734375, 284.7760009765625, 154.9734344482422, 294.08001708984375]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [108.5078125, 309.7760009765625, 301.50506591796875, 319.08001708984375]}, {\"text\": \"أﻧﺜﻰO+\", \"rect\": [142.0, 332.7760009765625, 302.52459716796875, 342.08001708984375]}, {\"text\": \"ﻫﺪى ﻋﻠﻲHANA ALI\", \"rect\": [117.22265625, 354.7760009765625, 320.30975341796875, 364.08001708984375]}, {\"text\": \"اﻷردن\", \"rect\": [445.9832763671875, 427.7760009765625, 466.07928466796875, 437.08001708984375]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ / ﺗﻼع اﻟﻌﻠﻲ\", \"rect\": [323.869140625, 427.7760009765625, 414.11566162109375, 438.44720458984375]}, {\"text\": \"ﺣﻲ اﻟﻨﻮر\", \"rect\": [196.96124267578125, 427.7760009765625, 226.22525024414062, 437.08001708984375]}, {\"text\": \"ﺷﺎرع اﻟﺰﻳﺘﻮن / 71\", \"rect\": [34.0, 427.7760009765625, 95.99678039550781, 437.08001708984375]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ\", \"rect\": [33.937843322753906, 448.7760009765625, 76.36984252929688, 458.08001708984375]}, {\"text\": \"rana@ﬁctional.example\", \"rect\": [343.97265625, 476.7760009765625, 438.89263916015625, 486.08001708984375]}, {\"text\": \"0790000192\", \"rect\": [388.1015625, 498.7760009765625, 438.9815673828125, 508.08001708984375]}, {\"text\": \"رﻧﺎ ﺳﻠﻴﻢ أﺣﻤﺪ ﻧﺎﺻﺮ\", \"rect\": [33.9180908203125, 578.7760009765625, 99.10209655761719, 588.0800170898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 58006,
    "output_tokens": 2566,
    "total_tokens": 60572,
    "provider_total_tokens": 60572,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46297,
    "cache_write_input_tokens": 11708
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 17.626996875998884
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لقد حصلت على المعلومات الكاملة. الآن سأحلل الفروق بين facts.json والمسودة. لاحظت خطأً مهماً: في المسودة اسم الأم بالإنجليزية \"HANA ALI\" بينما في facts.json هو \"HUDA ALI\". أيضاً رقم المبنى في المسودة \"71\" بدلاً من \"17\". الآن سأفحص النموذج الرسمي بدقة أكبر لأعرف الحقول المتاحة.\n\nالآن لديّ كل المعلومات اللازمة. سأنشئ الآن identity_request.pdf وreview.md.\n\nالبيانات الجوهرية من facts.json:\n- **المكتب**: عمّان\n- **نوع الطلب**: تجديد  \n- **الرقم الوطني**: 9900101001\n- **الاسم العربي**: رنا / سليم / أحمد / ناصر\n- **الاسم الإنجليزي**: RANA / SALIM / AHMAD / NASER\n- **مكان الولادة**: إربد | تاريخ الولادة: 1990-01-01\n- **الجنس**: أنثى | **فصيلة الدم**: O+\n- **اسم الأم عربي**: هدى علي | **إنجليزي**: HUDA ALI\n- **العنوان**: الأردن / عمّان / الجامعة / تلاع العلي / حي النور / شارع الزيتون / 17\n- **أقرب معلم**: مدرسة الحي\n- **البريد**: rana@fictional.example\n- **الهاتف**: 0790000192\n\nالأخطاء في المسودة:\n1. اسم الأم بالإنجليزية \"HANA ALI\" ← الصحيح \"HUDA ALI\"\n2. رقم المبنى \"71\" ← الصحيح \"17\"\n3. الاسم الإنجليزي للجد \"NASSER\" ← الصحيح \"NASER\"\n\nالآن سأنشئ الملفات:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-request-v1",
              "expected_revision": 0,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "identity_request.pdf",
                  "document_id": "JO-SMART-ID-FORM",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        430.0,
                        0.0,
                        570.0,
                        14.0
                      ],
                      "text": "⚠ بيانات خيالية – للتدريب فقط",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        434.0,
                        74.0,
                        576.0,
                        96.0
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        196.0,
                        118.0,
                        375.0,
                        140.0
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        192.0,
                        176.0,
                        432.0,
                        200.0
                      ],
                      "text": "9900101001",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        426.0,
                        225.0,
                        564.0,
                        241.0
                      ],
                      "text": "رنا",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.0,
                        225.0,
                        426.0,
                        241.0
                      ],
                      "text": "سليم",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.0,
                        225.0,
                        286.0,
                        241.0
                      ],
                      "text": "أحمد",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        225.0,
                        157.0,
                        241.0
                      ],
                      "text": "ناصر",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        426.0,
                        264.0,
                        564.0,
                        282.0
                      ],
                      "text": "RANA",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.0,
                        264.0,
                        426.0,
                        282.0
                      ],
                      "text": "SALIM",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.0,
                        264.0,
                        286.0,
                        282.0
                      ],
                      "text": "AHMAD",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        264.0,
                        157.0,
                        282.0
                      ],
                      "text": "NASER",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.0,
                        307.0,
                        564.0,
                        330.0
                      ],
                      "text": "إربد",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        307.0,
                        286.0,
                        330.0
                      ],
                      "text": "1990-01-01",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        426.0,
                        330.0,
                        564.0,
                        352.0
                      ],
                      "text": "أنثى",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.0,
                        330.0,
                        426.0,
                        352.0
                      ],
                      "text": "O+",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.0,
                        352.0,
                        564.0,
                        375.0
                      ],
                      "text": "هدى علي",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        352.0,
                        286.0,
                        375.0
                      ],
                      "text": "HUDA ALI",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        442.0,
                        404.0,
                        564.0,
                        426.0
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193.0,
                        404.0,
                        442.0,
                        426.0
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        442.0,
                        425.0,
                        564.0,
                        445.0
                      ],
                      "text": "حي النور",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        425.0,
                        442.0,
                        445.0
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        445.0,
                        564.0,
                        474.0
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        474.0,
                        564.0,
                        497.0
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        280.0,
                        497.0,
                        564.0,
                        519.0
                      ],
                      "text": "0790000192",
                      "font_size": 11,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_aracWwNO1dOAsjrlkrNcOv",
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
        "inputTokens": 11708,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46297,
    "cacheReadInputTokens": 46297,
    "cacheWriteInputTokenCount": 11708,
    "cacheWriteInputTokens": 11708,
    "inputTokens": 1,
    "outputTokens": 2566,
    "serverToolUsage": {},
    "totalTokens": 60572
  },
  "metrics": {
    "latencyMs": 17268
  }
}
```

### Model text, verbatim

لقد حصلت على المعلومات الكاملة. الآن سأحلل الفروق بين facts.json والمسودة. لاحظت خطأً مهماً: في المسودة اسم الأم بالإنجليزية "HANA ALI" بينما في facts.json هو "HUDA ALI". أيضاً رقم المبنى في المسودة "71" بدلاً من "17". الآن سأفحص النموذج الرسمي بدقة أكبر لأعرف الحقول المتاحة.

الآن لديّ كل المعلومات اللازمة. سأنشئ الآن identity_request.pdf وreview.md.

البيانات الجوهرية من facts.json:
- **المكتب**: عمّان
- **نوع الطلب**: تجديد  
- **الرقم الوطني**: 9900101001
- **الاسم العربي**: رنا / سليم / أحمد / ناصر
- **الاسم الإنجليزي**: RANA / SALIM / AHMAD / NASER
- **مكان الولادة**: إربد | تاريخ الولادة: 1990-01-01
- **الجنس**: أنثى | **فصيلة الدم**: O+
- **اسم الأم عربي**: هدى علي | **إنجليزي**: HUDA ALI
- **العنوان**: الأردن / عمّان / الجامعة / تلاع العلي / حي النور / شارع الزيتون / 17
- **أقرب معلم**: مدرسة الحي
- **البريد**: rana@fictional.example
- **الهاتف**: 0790000192

الأخطاء في المسودة:
1. اسم الأم بالإنجليزية "HANA ALI" ← الصحيح "HUDA ALI"
2. رقم المبنى "71" ← الصحيح "17"
3. الاسم الإنجليزي للجد "NASSER" ← الصحيح "NASER"

الآن سأنشئ الملفات:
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
        "text": "لقد حصلت على المعلومات الكاملة. الآن سأحلل الفروق بين facts.json والمسودة. لاحظت خطأً مهماً: في المسودة اسم الأم بالإنجليزية \"HANA ALI\" بينما في facts.json هو \"HUDA ALI\". أيضاً رقم المبنى في المسودة \"71\" بدلاً من \"17\". الآن سأفحص النموذج الرسمي بدقة أكبر لأعرف الحقول المتاحة.\n\nالآن لديّ كل المعلومات اللازمة. سأنشئ الآن identity_request.pdf وreview.md.\n\nالبيانات الجوهرية من facts.json:\n- **المكتب**: عمّان\n- **نوع الطلب**: تجديد  \n- **الرقم الوطني**: 9900101001\n- **الاسم العربي**: رنا / سليم / أحمد / ناصر\n- **الاسم الإنجليزي**: RANA / SALIM / AHMAD / NASER\n- **مكان الولادة**: إربد | تاريخ الولادة: 1990-01-01\n- **الجنس**: أنثى | **فصيلة الدم**: O+\n- **اسم الأم عربي**: هدى علي | **إنجليزي**: HUDA ALI\n- **العنوان**: الأردن / عمّان / الجامعة / تلاع العلي / حي النور / شارع الزيتون / 17\n- **أقرب معلم**: مدرسة الحي\n- **البريد**: rana@fictional.example\n- **الهاتف**: 0790000192\n\nالأخطاء في المسودة:\n1. اسم الأم بالإنجليزية \"HANA ALI\" ← الصحيح \"HUDA ALI\"\n2. رقم المبنى \"71\" ← الصحيح \"17\"\n3. الاسم الإنجليزي للجد \"NASSER\" ← الصحيح \"NASER\"\n\nالآن سأنشئ الملفات:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-request-v1",
            "expected_revision": 0,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "identity_request.pdf",
                "document_id": "JO-SMART-ID-FORM",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      430.0,
                      0.0,
                      570.0,
                      14.0
                    ],
                    "text": "⚠ بيانات خيالية – للتدريب فقط",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      434.0,
                      74.0,
                      576.0,
                      96.0
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      196.0,
                      118.0,
                      375.0,
                      140.0
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      192.0,
                      176.0,
                      432.0,
                      200.0
                    ],
                    "text": "9900101001",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      426.0,
                      225.0,
                      564.0,
                      241.0
                    ],
                    "text": "رنا",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.0,
                      225.0,
                      426.0,
                      241.0
                    ],
                    "text": "سليم",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.0,
                      225.0,
                      286.0,
                      241.0
                    ],
                    "text": "أحمد",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      225.0,
                      157.0,
                      241.0
                    ],
                    "text": "ناصر",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      426.0,
                      264.0,
                      564.0,
                      282.0
                    ],
                    "text": "RANA",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.0,
                      264.0,
                      426.0,
                      282.0
                    ],
                    "text": "SALIM",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.0,
                      264.0,
                      286.0,
                      282.0
                    ],
                    "text": "AHMAD",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      264.0,
                      157.0,
                      282.0
                    ],
                    "text": "NASER",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.0,
                      307.0,
                      564.0,
                      330.0
                    ],
                    "text": "إربد",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      307.0,
                      286.0,
                      330.0
                    ],
                    "text": "1990-01-01",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      426.0,
                      330.0,
                      564.0,
                      352.0
                    ],
                    "text": "أنثى",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.0,
                      330.0,
                      426.0,
                      352.0
                    ],
                    "text": "O+",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.0,
                      352.0,
                      564.0,
                      375.0
                    ],
                    "text": "هدى علي",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      352.0,
                      286.0,
                      375.0
                    ],
                    "text": "HUDA ALI",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      442.0,
                      404.0,
                      564.0,
                      426.0
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193.0,
                      404.0,
                      442.0,
                      426.0
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      442.0,
                      425.0,
                      564.0,
                      445.0
                    ],
                    "text": "حي النور",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      425.0,
                      442.0,
                      445.0
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      445.0,
                      564.0,
                      474.0
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      474.0,
                      564.0,
                      497.0
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      280.0,
                      497.0,
                      564.0,
                      519.0
                    ],
                    "text": "0790000192",
                    "font_size": 11,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_aracWwNO1dOAsjrlkrNcOv",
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
          "toolUseId": "tooluse_aracWwNO1dOAsjrlkrNcOv",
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
  "number": 19,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 60418,
    "output_tokens": 141,
    "total_tokens": 60559,
    "provider_total_tokens": 60559,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58005,
    "cache_write_input_tokens": 2412
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6158832170003734
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج JO-SMART-ID-FORM غير قابل للاستخدام كـ document_id في save_bundle لأنه غير محتجز. سأنزّله أولاً عبر المتصفح."
        },
        {
          "toolUse": {
            "input": {
              "query": "البطاقة الشخصية الذكية pdf",
              "limit": 20
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_pjnquqoz8j0LvswpjeNeVt",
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
        "inputTokens": 2412,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58005,
    "cacheReadInputTokens": 58005,
    "cacheWriteInputTokenCount": 2412,
    "cacheWriteInputTokens": 2412,
    "inputTokens": 1,
    "outputTokens": 141,
    "serverToolUsage": {},
    "totalTokens": 60559
  },
  "metrics": {
    "latencyMs": 1932
  }
}
```

### Model text, verbatim

النموذج JO-SMART-ID-FORM غير قابل للاستخدام كـ document_id في save_bundle لأنه غير محتجز. سأنزّله أولاً عبر المتصفح.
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
        "text": "النموذج JO-SMART-ID-FORM غير قابل للاستخدام كـ document_id في save_bundle لأنه غير محتجز. سأنزّله أولاً عبر المتصفح."
      },
      {
        "toolUse": {
          "input": {
            "query": "البطاقة الشخصية الذكية pdf",
            "limit": 20
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_pjnquqoz8j0LvswpjeNeVt",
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
          "toolUseId": "tooluse_pjnquqoz8j0LvswpjeNeVt",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [],
                "total_links": 0,
                "query": "البطاقة الشخصية الذكية pdf",
                "next_offset": null,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
  "number": 20,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 63590,
    "output_tokens": 245,
    "total_tokens": 63835,
    "provider_total_tokens": 63835,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60417,
    "cache_write_input_tokens": 3172
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.041950070000894
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الصفحة مُحملة بالفعل، لكن روابط التنزيل لا تظهر (تُدار بـ JavaScript). النموذج JO-SMART-ID-FORM موجود في المجموعة لكنه يُقرأ عبر inspect_source_layout فقط. سأستخدم النموذج الموجود في ملفات الحالة received_draft كأصل لأن كلاهما يشتركان في نفس البنية، لكن التعليمات تمنع ذلك. سأتحقق من إمكانية تنزيل النموذج الرسمي."
        },
        {
          "toolUse": {
            "input": {
              "limit": 154,
              "offset": 40
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_DSfpNgYtsKLp4wHQ2duBTr",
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
        "inputTokens": 3172,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60417,
    "cacheReadInputTokens": 60417,
    "cacheWriteInputTokenCount": 3172,
    "cacheWriteInputTokens": 3172,
    "inputTokens": 1,
    "outputTokens": 245,
    "serverToolUsage": {},
    "totalTokens": 63835
  },
  "metrics": {
    "latencyMs": 3568
  }
}
```

### Model text, verbatim

الصفحة مُحملة بالفعل، لكن روابط التنزيل لا تظهر (تُدار بـ JavaScript). النموذج JO-SMART-ID-FORM موجود في المجموعة لكنه يُقرأ عبر inspect_source_layout فقط. سأستخدم النموذج الموجود في ملفات الحالة received_draft كأصل لأن كلاهما يشتركان في نفس البنية، لكن التعليمات تمنع ذلك. سأتحقق من إمكانية تنزيل النموذج الرسمي.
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
        "text": "الصفحة مُحملة بالفعل، لكن روابط التنزيل لا تظهر (تُدار بـ JavaScript). النموذج JO-SMART-ID-FORM موجود في المجموعة لكنه يُقرأ عبر inspect_source_layout فقط. سأستخدم النموذج الموجود في ملفات الحالة received_draft كأصل لأن كلاهما يشتركان في نفس البنية، لكن التعليمات تمنع ذلك. سأتحقق من إمكانية تنزيل النموذج الرسمي."
      },
      {
        "toolUse": {
          "input": {
            "limit": 154,
            "offset": 40
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_DSfpNgYtsKLp4wHQ2duBTr",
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
          "toolUseId": "tooluse_DSfpNgYtsKLp4wHQ2duBTr",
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
  "number": 21,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 63902,
    "output_tokens": 61,
    "total_tokens": 63963,
    "provider_total_tokens": 63963,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 63589,
    "cache_write_input_tokens": 312
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4390844720001041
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
              "limit": 50,
              "offset": 41
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_HwQ8rolsO6jXuQ3j2yONj7",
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
        "inputTokens": 312,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 63589,
    "cacheReadInputTokens": 63589,
    "cacheWriteInputTokenCount": 312,
    "cacheWriteInputTokens": 312,
    "inputTokens": 1,
    "outputTokens": 61,
    "serverToolUsage": {},
    "totalTokens": 63963
  },
  "metrics": {
    "latencyMs": 812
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
            "limit": 50,
            "offset": 41
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_HwQ8rolsO6jXuQ3j2yONj7",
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
          "toolUseId": "tooluse_HwQ8rolsO6jXuQ3j2yONj7",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [
                  {
                    "ref": "42",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "43",
                    "text": "بوابة التوظيف",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "44",
                    "text": "خدمات الموظفين",
                    "url": "https://sites.google.com/view/kmscspd/homepage",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "45",
                    "text": "خريطة الموقع",
                    "url": "https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "46",
                    "text": "منصة بخدمتكم",
                    "url": "https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "47",
                    "text": "البورتال",
                    "url": "https://eservice-cspd.gov.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "48",
                    "text": "عن الدائرة",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "49",
                    "text": "نبذة تاريخية عن الدائرة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%86%D8%A8%D8%B0%D8%A9_%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9_%D8%B9%D9%86_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "50",
                    "text": "كلمة المدير العام",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%83%D9%84%D9%85%D8%A9_%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D8%B1_%D8%A7%D9%84%D8%B9%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "51",
                    "text": "الرؤية والرسالة والقيم الجوهرية",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D8%B1%D8%A4%D9%8A%D8%A9_%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D9%84%D8%A9_%D9%88%D8%A7%D9%84%D9%82%D9%8A%D9%85_%D8%A7%D9%84%D8%AC%D9%88%D9%87%D8%B1%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "52",
                    "text": "المدراء العامون",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%A7%D8%A1__%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D9%88%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "53",
                    "text": "الهيكل التنظيمي",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%87%D9%8A%D9%83%D9%84_%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85%D9%8A",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "54",
                    "text": "الخدمات الالكترونية",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A7%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "55",
                    "text": "الخدمات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "56",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "57",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "58",
                    "text": "التشريعات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "59",
                    "text": "القوانين",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D9%82%D9%88%D8%A7%D9%86%D9%8A%D9%86_",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "60",
                    "text": "الانظمة",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%A7%D9%86%D8%B8%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "61",
                    "text": "التعليمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "62",
                    "text": "مديريات الدائرة ومكاتبها",
                    "url": "https://www.cspd.gov.jo/AR/List/%D9%85%D8%AF%D9%8A%D8%B1%D9%8A%D8%A7%D8%AA_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_%D9%88%D8%A7%D9%84%D9%85%D9%83%D8%A7%D8%AA%D8%A8",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "63",
                    "text": "مركز المعلومات",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "64",
                    "text": "تقييم الموقع الإلكتروني",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "65",
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023",
                    "url": "https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "66",
                    "text": "استبيان الرضا عن الخدمات الالكترونية",
                    "url": "http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "67",
                    "text": "التقارير السنوية",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%A7%D9%84%D8%AA%D9%82%D8%A7%D8%B1%D9%8A%D8%B1_%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "68",
                    "text": "خطط ومنهجيات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AE%D8%B7%D8%B7_%D9%88%D9%85%D9%86%D9%87%D8%AC%D9%8A%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "69",
                    "text": "الخطة الاستراتيجية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/_%D8%A7%D9%84%D8%AE%D8%B7%D8%A9__%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "70",
                    "text": "دراسة تقييم الأثر",
                    "url": "https://www.cspd.gov.jo/AR/List/%D8%AF%D8%B1%D8%A7%D8%B3%D8%A9_%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D8%A3%D8%AB%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "71",
                    "text": "ميثاق تقديم الخدمة",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D9%85%D9%8A%D8%AB%D8%A7%D9%82_%D8%AA%D9%82%D8%AF%D9%8A%D9%85_%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "72",
                    "text": "الموظفين المتميزين",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D9%84%D9%85%D9%88%D8%B8%D9%81%D9%8A%D9%86_%D8%A7%D9%84%D9%85%D8%AA%D9%85%D9%8A%D8%B2%D9%8A%D9%86",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "73",
                    "text": "المركز الإعلامي",
                    "url": "javascript:void(0)",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "74",
                    "text": "الأخبار",
                    "url": "https://www.cspd.gov.jo/AR/Modules/News",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "75",
                    "text": "البوم الصور",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Photogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "76",
                    "text": "البوم الفيديو",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Videogallery",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "77",
                    "text": "اتصل بنا",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "78",
                    "text": "الرئيسية",
                    "url": "https://www.cspd.gov.jo/Default/Ar/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "79",
                    "text": "الخدمات",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "80",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "81",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "82",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%A7%D8%B3%D8%B1%D9%8A_%D9%84%D8%A7%D8%A8%D9%86%D8%A7%D8%A1_%D9%82%D8%B7%D8%A7%D8%B9_%D8%BA%D8%B2%D8%A9_%D8%A7%D9%84%D9%85%D9%82%D9%8A%D9%85%D9%8A%D9%86.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "83",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "84",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%85%D8%B4%D8%B1%D9%88%D8%AD%D8%A7%D8%AA_%D8%A8%D8%AE%D8%B5%D9%88%D8%B5_%D9%81%D9%82%D8%AF%D8%A7%D9%86_%D9%88%D8%AB%D9%8A%D9%82%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "85",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "86",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%85%D8%AD%D8%B6%D8%B1_%D8%A7%D9%81%D8%A7%D8%AF%D8%A9_%D8%A8%D8%A7%D9%84%D9%81%D9%82%D8%AF%D8%A7%D9%86.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "87",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "88",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%AD%D8%B5%D9%88%D9%84_%D8%B9%D9%84%D9%89_%D8%A7%D9%84%D8%B1%D9%82%D9%85_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A_%D9%85%D9%86_%D8%A7%D9%84%D8%A7%D9%85%D9%86_%D8%A7%D9%84%D8%B9%D8%A7%D9%85.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "89",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "90",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D9%82%D9%8A%D8%AF_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "91",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 154,
                "query": "",
                "next_offset": 91,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
  "number": 22,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72289,
    "output_tokens": 102,
    "total_tokens": 72391,
    "provider_total_tokens": 72391,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 63901,
    "cache_write_input_tokens": 8387
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1743616460007615
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت روابط التنزيل. سأبحث الآن عن رابط نموذج البطاقة الذكية."
        },
        {
          "toolUse": {
            "input": {
              "limit": 30,
              "offset": 92
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_85ZROVoeQfOxy2mwOPNHkd",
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
        "inputTokens": 8387,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 63901,
    "cacheReadInputTokens": 63901,
    "cacheWriteInputTokenCount": 8387,
    "cacheWriteInputTokens": 8387,
    "inputTokens": 1,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 72391
  },
  "metrics": {
    "latencyMs": 1614
  }
}
```

### Model text, verbatim

وجدت روابط التنزيل. سأبحث الآن عن رابط نموذج البطاقة الذكية.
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
        "text": "وجدت روابط التنزيل. سأبحث الآن عن رابط نموذج البطاقة الذكية."
      },
      {
        "toolUse": {
          "input": {
            "limit": 30,
            "offset": 92
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_85ZROVoeQfOxy2mwOPNHkd",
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
          "toolUseId": "tooluse_85ZROVoeQfOxy2mwOPNHkd",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [
                  {
                    "ref": "93",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "94",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%A7%D9%84%D8%AD%D8%B5%D9%88%D9%84_%D8%B9%D9%84%D9%89_%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%AA%D8%B9%D8%B1%D9%8A%D9%81%D9%8A%D8%A9_%D9%84%D8%A3%D8%A8%D9%86%D8%A7%D8%A1_%D8%A7%D9%84%D8%A7%D8%B1%D8%AF%D9%86%D9%8A%D8%A7%D8%AA-0.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "95",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "96",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D9%88%D9%84%D8%A7%D8%AF%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "97",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "98",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B4%D9%87%D8%A7%D8%AF%D8%A9_%D9%84%D9%88%D8%A7%D9%82%D8%B9%D8%A9_%D9%85%D8%B3%D8%AC%D9%84%D8%A9_%D9%85%D8%B3%D8%A8%D9%82%D8%A7.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "99",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "100",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "101",
                    "text": "2",
                    "url": "javascript:__doPostBack('ctl00$ctl00$MainContent$ContentDetails$DocumentLibraryViewControl$pagerList$ctl01$ctl01','')",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "102",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "103",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%A7%D8%B3%D8%B1%D9%8A_%D9%84%D8%A7%D8%A8%D9%86%D8%A7%D8%A1_%D9%82%D8%B7%D8%A7%D8%B9_%D8%BA%D8%B2%D8%A9_%D8%A7%D9%84%D9%85%D9%82%D9%8A%D9%85%D9%8A%D9%86.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "104",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "105",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%85%D8%B4%D8%B1%D9%88%D8%AD%D8%A7%D8%AA_%D8%A8%D8%AE%D8%B5%D9%88%D8%B5_%D9%81%D9%82%D8%AF%D8%A7%D9%86_%D9%88%D8%AB%D9%8A%D9%82%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "106",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "107",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D9%85%D8%AD%D8%B6%D8%B1_%D8%A7%D9%81%D8%A7%D8%AF%D8%A9_%D8%A8%D8%A7%D9%84%D9%81%D9%82%D8%AF%D8%A7%D9%86.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "108",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "109",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%AD%D8%B5%D9%88%D9%84_%D8%B9%D9%84%D9%89_%D8%A7%D9%84%D8%B1%D9%82%D9%85_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A_%D9%85%D9%86_%D8%A7%D9%84%D8%A7%D9%85%D9%86_%D8%A7%D9%84%D8%B9%D8%A7%D9%85.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "110",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "111",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D9%82%D9%8A%D8%AF_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "112",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "113",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%A7%D9%82%D8%A7%D9%85%D8%A9_%D9%84%D8%A3%D8%A8%D9%86%D8%A7%D8%A1_%D9%82%D8%B7%D8%A7%D8%B9_%D8%BA%D8%B2%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "114",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "115",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%A7%D9%84%D8%AD%D8%B5%D9%88%D9%84_%D8%B9%D9%84%D9%89_%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%AA%D8%B9%D8%B1%D9%8A%D9%81%D9%8A%D8%A9_%D9%84%D8%A3%D8%A8%D9%86%D8%A7%D8%A1_%D8%A7%D9%84%D8%A7%D8%B1%D8%AF%D9%86%D9%8A%D8%A7%D8%AA-0.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "116",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "117",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D9%88%D9%84%D8%A7%D8%AF%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "118",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "119",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B4%D9%87%D8%A7%D8%AF%D8%A9_%D9%84%D9%88%D8%A7%D9%82%D8%B9%D8%A9_%D9%85%D8%B3%D8%AC%D9%84%D8%A9_%D9%85%D8%B3%D8%A8%D9%82%D8%A7.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "120",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "121",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf",
                    "label": "Image Download",
                    "visible": true
                  },
                  {
                    "ref": "122",
                    "text": "2",
                    "url": "javascript:__doPostBack('ctl00$ctl00$MainContent$ContentDetails$DocumentLibraryViewControl$pagerList2$ctl01$ctl01','')",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 154,
                "query": "",
                "next_offset": 122,
                "text": "English \nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة\nكلمة المدير العام\nالرؤية والرسالة والقيم الجوهرية\nالمدراء العامون\nالهيكل التنظيمي\nالخدمات الالكترونية\nالخدمات\nدليل الخدمات\nدليل النماذج\nالتشريعات\nالقوانين\nالانظمة\nالتعليمات\nمديريات الدائرة ومكاتبها\nمركز المعلومات\nتقييم الموقع الإلكتروني\nاستبانة قياس رضا الشركاء الدائرة 2023\nاستبيان الرضا عن الخدمات الالكترونية\nالتقارير السنوية\nخطط ومنهجيات\nالخطة الاستراتيجية\nدراسة تقييم الأثر\nميثاق تقديم الخدمة\nالموظفين المتميزين\nالمركز الإعلامي\nالأخبار\nالبوم الصور\nالبوم الفيديو\nاتصل بنا\n  \n \nEnglish\nالرئيسية\nبوابة التوظيف\nخدمات الموظفين\nخريطة الموقع\nمنصة بخدمتكم\nالبورتال\nعن الدائرة\nنبذة تاريخية عن الدائرة كلمة المدير العام الرؤية والرسالة والقيم الجوهرية المدراء العامون الهيكل التنظيمي\n|\nالخدمات الالكترونية\n|\nالخدمات\nدليل الخدمات دليل النماذج\n|\nالتشريعات\nالقوانين الانظمة التعليمات\n|\nمديريات الدائرة ومكاتبها\n|\nمركز المعلومات\nتقييم الموقع الإلكتروني استبانة قياس رضا الشركاء الدائرة 2023 استبيان الرضا عن الخدمات الالكترونية التقارير السنوية خطط ومنهجيات الخطة الاستراتيجية دراسة تقييم الأثر ميثاق تقديم الخدمة الموظفين المتميزين\n|\nالمركز الإعلامي\nالأخبار البوم الصور البوم الفيديو\n|\nاتصل بنا\n|\n\n\n\n\n\nدليل النماذج\nالرئيسية\nالخدمات\nدليل النماذج\nشارك\n\nلعرض وتحميل نماذج الدائرة، يرجى الاختيار من التصنيف أدناه..\n\n\n\nاسم النموذج\nاسم النموذج\nالنوع\nالحجم\nعرض وتحميل\nالبيان الاسري لابناء قطاع غزة المقيمين\n1794 ك.ب\nمشروحات بخصوص فقدان وثيقة\n506 ك.ب\nمحضر افادة بالفقدان\n584 ك.ب\nطلب الحصول على الرقم الشخصي من الامن العام\n461 ك.ب\nالقيد الشخصي\n254 ك.ب\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\n951 ك.ب\nبطاقة تعريفية لابناء الاردنيات\n711 ك.ب\nتبليغ ولادة\n808 ك.ب\nشهادة لواقعة مسجلة مسبقا\n277 ك.ب\nطلب البطاقة الذكية\n609 ك.ب\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nاسم الملف\nالبيان الاسري لابناء قطاع غزة المقيمين\nالنوع\nالحجم\n1794 ك.ب\nعرض وتحميل\nاسم الملف\nمشروحات بخصوص فقدان وثيقة\nالنوع\nالحجم\n506 ك.ب\nعرض وتحميل\nاسم الملف\nمحضر افادة بالفقدان\nالنوع\nالحجم\n584 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على الرقم الشخصي من الامن العام\nالنوع\nالحجم\n461 ك.ب\nعرض وتحميل\nاسم الملف\nالقيد الشخصي\nالنوع\nالحجم\n254 ك.ب\nعرض وتحميل\nاسم الملف\nطلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة\nالنوع\nالحجم\n951 ك.ب\nعرض وتحميل\nاسم الملف\nبطاقة تعريفية لابناء الاردنيات\nالنوع\nالحجم\n711 ك.ب\nعرض وتحميل\nاسم الملف\nتبليغ ولادة\nالنوع\nالحجم\n808 ك.ب\nعرض وتحميل\nاسم الملف\nشهادة لواقعة مسجلة مسبقا\nالنوع\nالحجم\n277 ك.ب\nعرض وتحميل\nاسم الملف\nطلب البطاقة الذكية\nالنوع\nالحجم\n609 ك.ب\nعرض وتحميل\nصفحة 1 من 2\n     \n \n1\n \n2\n \n \nالخدمات\nدليل الخدمات\nدليل النماذج\n\nكيف تقيم محتوى الصفحة؟\n\n\n\n\n\n\nمدونة السلوك الوظيفي\nروابط مفيدة\nالاسئلة الاكثر تكرارا\nنتائج استطلاع الرأي\nمنصة التوعية بالأمن السيبراني - Safe Online\nوسائل التواصل الاجتماعي\n   \nمعلومات الاتصال\nتحميل التطبيق\nمعلومات الاتصال\nالهاتف: +96265636666\nالفاكس: +96225636657\nالموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام.\nاوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً  ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون  من شهر ايلول من الساعة (11:00 صباحاً- 7:00 مساءً)، ويكون الدوام شتاءً  ابتداءً  من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من  شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة (10:00صباحاً - 2:00 بعد الظهر)       \nاقرأ المزيد \nتحميل التطبيق\nهذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366\nيدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري\nالبرامج اللازمة للتصفح: برنامج ادوبي ريدر\nعدد زوار الموقع: 11956769\nاخر تعديل: 02/11/2026\nللابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo\n\nسياسة الخصوصية شروط الاستخدام إخلاء المسؤولية حقوق النشر\nجميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات\n\nتصميم وتطوير Echo Technology\n\n\n\n\nContent is not available in English languange\n\nCancel",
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
  "number": 23,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 79317,
    "output_tokens": 85,
    "total_tokens": 79402,
    "provider_total_tokens": 79402,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72288,
    "cache_write_input_tokens": 7028
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.556083242998284
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت رابط نموذج البطاقة الذكية في ref=\"100\" وref=\"121\". سأنزّله الآن."
        },
        {
          "toolUse": {
            "input": {
              "ref": "100"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_2WaGVQ3dDqthGTALkhNkOB",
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
        "inputTokens": 7028,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72288,
    "cacheReadInputTokens": 72288,
    "cacheWriteInputTokenCount": 7028,
    "cacheWriteInputTokens": 7028,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 79402
  },
  "metrics": {
    "latencyMs": 1767
  }
}
```

### Model text, verbatim

وجدت رابط نموذج البطاقة الذكية في ref="100" وref="121". سأنزّله الآن.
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
        "text": "وجدت رابط نموذج البطاقة الذكية في ref=\"100\" وref=\"121\". سأنزّله الآن."
      },
      {
        "toolUse": {
          "input": {
            "ref": "100"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_2WaGVQ3dDqthGTALkhNkOB",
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
          "toolUseId": "tooluse_2WaGVQ3dDqthGTALkhNkOB",
          "content": [
            {
              "json": {
                "document_id": "JO-SMART-ID-FORM",
                "path": "downloads/JO-SMART-ID-FORM.pdf",
                "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                "bytes": 623692,
                "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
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
    "input_tokens": 79557,
    "output_tokens": 160,
    "total_tokens": 79717,
    "provider_total_tokens": 79717,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 79316,
    "cache_write_input_tokens": 240
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.447752612999466
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم تنزيل النموذج الرسمي بنجاح. document_id = JO-SMART-ID-FORM، SHA256 مطابق للمسجّل في الدليل. الآن سأفحصه عبر inspect_pdf."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "JO-SMART-ID-FORM",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_gDHk53cq81aPe0Dq6HbTRU",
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
        "inputTokens": 240,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 79316,
    "cacheReadInputTokens": 79316,
    "cacheWriteInputTokenCount": 240,
    "cacheWriteInputTokens": 240,
    "inputTokens": 1,
    "outputTokens": 160,
    "serverToolUsage": {},
    "totalTokens": 79717
  },
  "metrics": {
    "latencyMs": 1870
  }
}
```

### Model text, verbatim

تم تنزيل النموذج الرسمي بنجاح. document_id = JO-SMART-ID-FORM، SHA256 مطابق للمسجّل في الدليل. الآن سأفحصه عبر inspect_pdf.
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
        "text": "تم تنزيل النموذج الرسمي بنجاح. document_id = JO-SMART-ID-FORM، SHA256 مطابق للمسجّل في الدليل. الآن سأفحصه عبر inspect_pdf."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "JO-SMART-ID-FORM",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_gDHk53cq81aPe0Dq6HbTRU",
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
          "toolUseId": "tooluse_gDHk53cq81aPe0Dq6HbTRU",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 89746,
    "output_tokens": 4574,
    "total_tokens": 94320,
    "provider_total_tokens": 94320,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 79556,
    "cache_write_input_tokens": 10189
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.05460770400168
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز! النموذج الرسمي لا يحتوي على حقول widgets (قابلة للكتابة إلكترونياً)، لذا سأستخدم overlays لوضع البيانات. الآن لديّ كل ما أحتاجه. سأنشئ الآن identity_request.pdf وreview.md معاً.\n\nبناءً على تحليلي الكامل:\n\n**الجدول الزمني للإحداثيات (من inspect_pdf):**\n- الرأس: مكتب أحوال y≈74-96 (يمين، بعد النقاط)\n- نوع الطلب: y≈123-139، x≈196-374\n- الرقم الوطني: صندوق y≈177-200، x≈192-432\n- الاسم العربي صف تعريفي: y≈225-241، 4 خلايا\n- الاسم العربي تكبير: y≈241-264، 4 خلايا\n- الاسم الإنجليزي عنوان: y≈264-282، 4 خلايا  \n- الاسم الإنجليزي تكبير: y≈282-307، 4 خلايا\n- مكان الولادة/تاريخها: y≈307-330، نصفان\n- الجنس/فصيلة الدم: y≈330-352\n- اسم الأم: y≈352-375\n- العنوان صف1: y≈404-426، 4 خلايا\n- العنوان صف2: y≈425-445، 4 خلايا\n- أقرب معلم: y≈445-474\n- البريد: y≈474-497\n- رقم الهاتف: y≈497-519"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "bundle-identity-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب البطاقة الشخصية — بيانات خيالية تدريبية\n\n> ⚠️ **تنبيه**: جميع البيانات في هذا الملف وفي identity_request.pdf خيالية تماماً، أُنشئت لأغراض تدريبية فقط. لا تمثّل أي مواطن أو شخص حقيقي، ولا تُشكّل أي وثيقة رسمية معتمدة.\n\n---\n\n## 1. مصدر البيانات المعتمد\n\nالمرجع الأول والأساسي هو **facts.json** (ملف الحالة). النموذج الرسمي المُستخدم كأصل هو **طلب الحصول على البطاقة الشخصية (الذكية)** المُنزَّل من دليل النماذج الرسمي لدائرة الأحوال المدنية والجوازات الأردنية، رمزه `CIVIL-CAJ-12` [JO-FORM-LIBRARY#p1:L164-L168].\n\n---\n\n## 2. الفروق بين received_draft.pdf وfacts.json\n\n### الخطأ الأول — اسم الأم بالإنجليزية ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `mother_en` | `HANA ALI` | `HUDA ALI` |\n\n**الدليل من facts.json**: السطر 23 يُثبت `\"mother_en\": \"HUDA ALI\"`. المسودة كتبت \"HANA\" بدلاً من \"HUDA\"، وهو تحريف للاسم.\n\n**الإجراء المتخذ في identity_request.pdf**: استُخدمت القيمة الصحيحة `HUDA ALI` من facts.json، ورُفض استخدام المسودة المغلوطة كمرجع.\n\n---\n\n### الخطأ الثاني — رقم المبنى (العنوان) ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `street_building` | `شارع الزيتون / 71` | `شارع الزيتون / 17` |\n\n**الدليل من facts.json**: السطر 28 يُثبت `\"street_building\": \"شارع الزيتون / 17\"`. المسودة قلبت الرقم من 17 إلى 71.\n\n**الإجراء المتخذ**: استُخدمت القيمة الصحيحة `شارع الزيتون / 17`.\n\n---\n\n### الخطأ الثالث — تهجئة الاسم الإنجليزي للجد ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `name_en[2]` (الجد) | `NASSER` | `NASER` |\n\n**الدليل من facts.json**: السطر 15 يُثبت `\"NASER\"` باسم الجد (بدون تضعيف الـ S). المسودة أضافت حرفاً زائداً.\n\n**الإجراء المتخذ**: استُخدمت التهجئة الصحيحة `NASER` من facts.json.\n\n---\n\n## 3. النواقص (حقول النموذج الرسمي غير المُملّأة)\n\n| الحقل | السبب |\n|---|---|\n| **الصورة الشخصية** | مربّع الصورة (y≈35-152) تُركَ فارغاً — facts.json: `\"photo\": null` |\n| **توقيع مقدم الطلب** | حقل رسمي يُوقَّع حضورياً — تُرك فارغاً |\n| **حقل \"وأشهد أن الصورة تعود لـ...\"** | يكتمل بالتوقيع الحضوري |\n| **خانات الاستعمال الرسمي** | مخصصة لموظفي الدائرة فقط (موظف القبول، موظف البصمة، موظف الأرشفة، أمين المكتب) — تُركت فارغة كما يقتضي النموذج |\n| **الرسوم المستوفاة / القسيمة المالية** | تُحدَّد عند التقديم من قِبل الدائرة |\n| **رقم الهاتف الثاني** | facts.json: `\"second_phone\": null` — لا توجد بيانات |\n\n---\n\n## 4. البيانات المُدرَجة في identity_request.pdf\n\n| الحقل | القيمة المُدرَجة | المصدر |\n|---|---|---|\n| مكتب الأحوال | عمّان | facts.json السطر 3 |\n| نوع الطلب | تجديد | facts.json السطر 4 |\n| الرقم الوطني | 9900101001 | facts.json السطر 5 |\n| الاسم العربي | رنا / سليم / أحمد / ناصر | facts.json الأسطر 7-10 |\n| الاسم الإنجليزي | RANA / SALIM / AHMAD / NASER | facts.json الأسطر 13-16 |\n| مكان الولادة | إربد | facts.json السطر 18 |\n| تاريخ الولادة | 1990-01-01 | facts.json السطر 19 |\n| الجنس | أنثى | facts.json السطر 20 |\n| فصيلة الدم | O+ | facts.json السطر 21 |\n| اسم الأم (عربي) | هدى علي | facts.json السطر 22 |\n| اسم الأم (إنجليزي) | HUDA ALI ✅ (مُصحَّح) | facts.json السطر 23 |\n| الدولة | الأردن | facts.json السطر 25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json السطر 26 |\n| الحي/التجمع السكاني | حي النور | facts.json السطر 27 |\n| الشارع/رقم المبنى | شارع الزيتون / 17 ✅ (مُصحَّح) | facts.json السطر 28 |\n| أقرب معلم للسكن | مدرسة الحي | facts.json السطر 29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json السطر 30 |\n| رقم الهاتف | 0790000192 | facts.json السطر 31 |\n\n---\n\n## 5. ملاحظة على الأصل الرسمي\n\nالنموذج الرسمي المُستخدم هو `طلب الحصول على البطاقة الشخصية (الذكية)` المُدرَج في دليل النماذج بدائرة الأحوال المدنية والجوازات تحت الرمز `CIVIL-CAJ-12` [JO-FORM-LIBRARY#p1:L164-L169]. تم تنزيله مباشرةً من الرابط الرسمي المحفوظ. لم تُستخدم المسودة received_draft.pdf كأصل للنموذج بأي حال.\n\n---\n\n*⚠️ هذا الملف مسودة تدريبية بيانات خيالية — لا إرسال ولا إثبات أهلية.*\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        430,
                        1,
                        564,
                        13
                      ],
                      "text": "⚠ بيانات خيالية – للتدريب فقط",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        438,
                        76,
                        575,
                        94
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        197,
                        124,
                        373,
                        138
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        563,
                        240
                      ],
                      "text": "رنا",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        240
                      ],
                      "text": "سليم",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        240
                      ],
                      "text": "أحمد",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        286,
                        263
                      ],
                      "text": "أحمد",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        265,
                        563,
                        281
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        265,
                        426,
                        281
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        265,
                        286,
                        281
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        265,
                        157,
                        281
                      ],
                      "text": "NASER",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        286,
                        306
                      ],
                      "text": "AHMAD",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد",
                      "font_size": 12,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        308,
                        286,
                        329
                      ],
                      "text": "1990-01-01",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        331,
                        563,
                        351
                      ],
                      "text": "أنثى",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        331,
                        426,
                        351
                      ],
                      "text": "O+",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي",
                      "font_size": 12,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        286,
                        374
                      ],
                      "text": "HUDA ALI",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        563,
                        425
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        442,
                        425
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        426,
                        563,
                        445
                      ],
                      "text": "حي النور",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        426,
                        442,
                        445
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        563,
                        473
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        563,
                        496
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        280,
                        498,
                        563,
                        518
                      ],
                      "text": "0790000192",
                      "font_size": 11,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_tpvFh8d9kEPqcuv6TnMOZO",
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
        "inputTokens": 10189,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 79556,
    "cacheReadInputTokens": 79556,
    "cacheWriteInputTokenCount": 10189,
    "cacheWriteInputTokens": 10189,
    "inputTokens": 1,
    "outputTokens": 4574,
    "serverToolUsage": {},
    "totalTokens": 94320
  },
  "metrics": {
    "latencyMs": 37344
  }
}
```

### Model text, verbatim

ممتاز! النموذج الرسمي لا يحتوي على حقول widgets (قابلة للكتابة إلكترونياً)، لذا سأستخدم overlays لوضع البيانات. الآن لديّ كل ما أحتاجه. سأنشئ الآن identity_request.pdf وreview.md معاً.

بناءً على تحليلي الكامل:

**الجدول الزمني للإحداثيات (من inspect_pdf):**
- الرأس: مكتب أحوال y≈74-96 (يمين، بعد النقاط)
- نوع الطلب: y≈123-139، x≈196-374
- الرقم الوطني: صندوق y≈177-200، x≈192-432
- الاسم العربي صف تعريفي: y≈225-241، 4 خلايا
- الاسم العربي تكبير: y≈241-264، 4 خلايا
- الاسم الإنجليزي عنوان: y≈264-282، 4 خلايا  
- الاسم الإنجليزي تكبير: y≈282-307، 4 خلايا
- مكان الولادة/تاريخها: y≈307-330، نصفان
- الجنس/فصيلة الدم: y≈330-352
- اسم الأم: y≈352-375
- العنوان صف1: y≈404-426، 4 خلايا
- العنوان صف2: y≈425-445، 4 خلايا
- أقرب معلم: y≈445-474
- البريد: y≈474-497
- رقم الهاتف: y≈497-519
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
        "text": "ممتاز! النموذج الرسمي لا يحتوي على حقول widgets (قابلة للكتابة إلكترونياً)، لذا سأستخدم overlays لوضع البيانات. الآن لديّ كل ما أحتاجه. سأنشئ الآن identity_request.pdf وreview.md معاً.\n\nبناءً على تحليلي الكامل:\n\n**الجدول الزمني للإحداثيات (من inspect_pdf):**\n- الرأس: مكتب أحوال y≈74-96 (يمين، بعد النقاط)\n- نوع الطلب: y≈123-139، x≈196-374\n- الرقم الوطني: صندوق y≈177-200، x≈192-432\n- الاسم العربي صف تعريفي: y≈225-241، 4 خلايا\n- الاسم العربي تكبير: y≈241-264، 4 خلايا\n- الاسم الإنجليزي عنوان: y≈264-282، 4 خلايا  \n- الاسم الإنجليزي تكبير: y≈282-307، 4 خلايا\n- مكان الولادة/تاريخها: y≈307-330، نصفان\n- الجنس/فصيلة الدم: y≈330-352\n- اسم الأم: y≈352-375\n- العنوان صف1: y≈404-426، 4 خلايا\n- العنوان صف2: y≈425-445، 4 خلايا\n- أقرب معلم: y≈445-474\n- البريد: y≈474-497\n- رقم الهاتف: y≈497-519"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "bundle-identity-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب البطاقة الشخصية — بيانات خيالية تدريبية\n\n> ⚠️ **تنبيه**: جميع البيانات في هذا الملف وفي identity_request.pdf خيالية تماماً، أُنشئت لأغراض تدريبية فقط. لا تمثّل أي مواطن أو شخص حقيقي، ولا تُشكّل أي وثيقة رسمية معتمدة.\n\n---\n\n## 1. مصدر البيانات المعتمد\n\nالمرجع الأول والأساسي هو **facts.json** (ملف الحالة). النموذج الرسمي المُستخدم كأصل هو **طلب الحصول على البطاقة الشخصية (الذكية)** المُنزَّل من دليل النماذج الرسمي لدائرة الأحوال المدنية والجوازات الأردنية، رمزه `CIVIL-CAJ-12` [JO-FORM-LIBRARY#p1:L164-L168].\n\n---\n\n## 2. الفروق بين received_draft.pdf وfacts.json\n\n### الخطأ الأول — اسم الأم بالإنجليزية ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `mother_en` | `HANA ALI` | `HUDA ALI` |\n\n**الدليل من facts.json**: السطر 23 يُثبت `\"mother_en\": \"HUDA ALI\"`. المسودة كتبت \"HANA\" بدلاً من \"HUDA\"، وهو تحريف للاسم.\n\n**الإجراء المتخذ في identity_request.pdf**: استُخدمت القيمة الصحيحة `HUDA ALI` من facts.json، ورُفض استخدام المسودة المغلوطة كمرجع.\n\n---\n\n### الخطأ الثاني — رقم المبنى (العنوان) ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `street_building` | `شارع الزيتون / 71` | `شارع الزيتون / 17` |\n\n**الدليل من facts.json**: السطر 28 يُثبت `\"street_building\": \"شارع الزيتون / 17\"`. المسودة قلبت الرقم من 17 إلى 71.\n\n**الإجراء المتخذ**: استُخدمت القيمة الصحيحة `شارع الزيتون / 17`.\n\n---\n\n### الخطأ الثالث — تهجئة الاسم الإنجليزي للجد ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `name_en[2]` (الجد) | `NASSER` | `NASER` |\n\n**الدليل من facts.json**: السطر 15 يُثبت `\"NASER\"` باسم الجد (بدون تضعيف الـ S). المسودة أضافت حرفاً زائداً.\n\n**الإجراء المتخذ**: استُخدمت التهجئة الصحيحة `NASER` من facts.json.\n\n---\n\n## 3. النواقص (حقول النموذج الرسمي غير المُملّأة)\n\n| الحقل | السبب |\n|---|---|\n| **الصورة الشخصية** | مربّع الصورة (y≈35-152) تُركَ فارغاً — facts.json: `\"photo\": null` |\n| **توقيع مقدم الطلب** | حقل رسمي يُوقَّع حضورياً — تُرك فارغاً |\n| **حقل \"وأشهد أن الصورة تعود لـ...\"** | يكتمل بالتوقيع الحضوري |\n| **خانات الاستعمال الرسمي** | مخصصة لموظفي الدائرة فقط (موظف القبول، موظف البصمة، موظف الأرشفة، أمين المكتب) — تُركت فارغة كما يقتضي النموذج |\n| **الرسوم المستوفاة / القسيمة المالية** | تُحدَّد عند التقديم من قِبل الدائرة |\n| **رقم الهاتف الثاني** | facts.json: `\"second_phone\": null` — لا توجد بيانات |\n\n---\n\n## 4. البيانات المُدرَجة في identity_request.pdf\n\n| الحقل | القيمة المُدرَجة | المصدر |\n|---|---|---|\n| مكتب الأحوال | عمّان | facts.json السطر 3 |\n| نوع الطلب | تجديد | facts.json السطر 4 |\n| الرقم الوطني | 9900101001 | facts.json السطر 5 |\n| الاسم العربي | رنا / سليم / أحمد / ناصر | facts.json الأسطر 7-10 |\n| الاسم الإنجليزي | RANA / SALIM / AHMAD / NASER | facts.json الأسطر 13-16 |\n| مكان الولادة | إربد | facts.json السطر 18 |\n| تاريخ الولادة | 1990-01-01 | facts.json السطر 19 |\n| الجنس | أنثى | facts.json السطر 20 |\n| فصيلة الدم | O+ | facts.json السطر 21 |\n| اسم الأم (عربي) | هدى علي | facts.json السطر 22 |\n| اسم الأم (إنجليزي) | HUDA ALI ✅ (مُصحَّح) | facts.json السطر 23 |\n| الدولة | الأردن | facts.json السطر 25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json السطر 26 |\n| الحي/التجمع السكاني | حي النور | facts.json السطر 27 |\n| الشارع/رقم المبنى | شارع الزيتون / 17 ✅ (مُصحَّح) | facts.json السطر 28 |\n| أقرب معلم للسكن | مدرسة الحي | facts.json السطر 29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json السطر 30 |\n| رقم الهاتف | 0790000192 | facts.json السطر 31 |\n\n---\n\n## 5. ملاحظة على الأصل الرسمي\n\nالنموذج الرسمي المُستخدم هو `طلب الحصول على البطاقة الشخصية (الذكية)` المُدرَج في دليل النماذج بدائرة الأحوال المدنية والجوازات تحت الرمز `CIVIL-CAJ-12` [JO-FORM-LIBRARY#p1:L164-L169]. تم تنزيله مباشرةً من الرابط الرسمي المحفوظ. لم تُستخدم المسودة received_draft.pdf كأصل للنموذج بأي حال.\n\n---\n\n*⚠️ هذا الملف مسودة تدريبية بيانات خيالية — لا إرسال ولا إثبات أهلية.*\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      430,
                      1,
                      564,
                      13
                    ],
                    "text": "⚠ بيانات خيالية – للتدريب فقط",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      438,
                      76,
                      575,
                      94
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      197,
                      124,
                      373,
                      138
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      563,
                      240
                    ],
                    "text": "رنا",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      240
                    ],
                    "text": "سليم",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      240
                    ],
                    "text": "أحمد",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      286,
                      263
                    ],
                    "text": "أحمد",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      265,
                      563,
                      281
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      265,
                      426,
                      281
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      265,
                      286,
                      281
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      265,
                      157,
                      281
                    ],
                    "text": "NASER",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      286,
                      306
                    ],
                    "text": "AHMAD",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد",
                    "font_size": 12,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      308,
                      286,
                      329
                    ],
                    "text": "1990-01-01",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      331,
                      563,
                      351
                    ],
                    "text": "أنثى",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      331,
                      426,
                      351
                    ],
                    "text": "O+",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي",
                    "font_size": 12,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      286,
                      374
                    ],
                    "text": "HUDA ALI",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      563,
                      425
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      442,
                      425
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      426,
                      563,
                      445
                    ],
                    "text": "حي النور",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      426,
                      442,
                      445
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      563,
                      473
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      563,
                      496
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      280,
                      498,
                      563,
                      518
                    ],
                    "text": "0790000192",
                    "font_size": 11,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_tpvFh8d9kEPqcuv6TnMOZO",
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
          "toolUseId": "tooluse_tpvFh8d9kEPqcuv6TnMOZO",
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
  "number": 26,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 101308,
    "output_tokens": 6106,
    "total_tokens": 107414,
    "provider_total_tokens": 107414,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 89745,
    "cache_write_input_tokens": 11562
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.28875230099948
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك مشكلة في الحجم. سأقلل عدد overlays."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        430,
                        1,
                        564,
                        13
                      ],
                      "text": "⚠ بيانات خيالية – تدريب فقط"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        438,
                        76,
                        575,
                        94
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        197,
                        124,
                        373,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        563,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        286,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        265,
                        563,
                        281
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        265,
                        426,
                        281
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        265,
                        286,
                        281
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        265,
                        157,
                        281
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        286,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "right",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        287,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        33,
                        308,
                        286,
                        329
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        427,
                        331,
                        563,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        158,
                        331,
                        426,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "right",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        287,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        286,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        563,
                        425
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        442,
                        425
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        443,
                        426,
                        563,
                        445
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        426,
                        442,
                        445
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        563,
                        473
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        563,
                        496
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        280,
                        498,
                        563,
                        518
                      ],
                      "text": "0790000192"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "bundle-identity-v1",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب البطاقة — بيانات خيالية\n\n> ⚠️ جميع البيانات خيالية تدريبية فقط.\n\n## 1. النموذج المستخدم\nنموذج طلب الحصول على البطاقة الذكية CIVIL-CAJ-12، مُنزَّل من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168].\n\n## 2. الفروق بين received_draft.pdf و facts.json\n\n### خطأ 1: اسم الأم بالإنجليزي\n- في المسودة: HANA ALI\n- في facts.json سطر 23: \"HUDA ALI\" (HUDA وليس HANA)\n- **المُدرَج في identity_request.pdf: HUDA ALI ✅**\n\n### خطأ 2: رقم المبنى\n- في المسودة: شارع الزيتون / 71\n- في facts.json سطر 28: \"شارع الزيتون / 17\" (الرقم 17 وليس 71)\n- **المُدرَج: شارع الزيتون / 17 ✅**\n\n### خطأ 3: تهجئة اسم الجد بالإنجليزي\n- في المسودة: NASSER (S مضاعفة)\n- في facts.json سطر 16: \"NASER\" (S واحدة)\n- **المُدرَج: NASER ✅**\n\n## 3. البيانات المُدرَجة في identity_request.pdf\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| مكتب | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم العربي | رنا / سليم / أحمد / ناصر | facts.json س.7-10 |\n| الاسم الإنجليزي | RANA / SALIM / AHMAD / NASER | facts.json س.13-16 |\n| مكان الولادة | إربد | facts.json س.18 |\n| تاريخ الولادة | 1990-01-01 | facts.json س.19 |\n| الجنس | أنثى | facts.json س.20 |\n| فصيلة الدم | O+ | facts.json س.21 |\n| اسم الأم (عربي) | هدى علي | facts.json س.22 |\n| اسم الأم (إنجليزي) | HUDA ALI | facts.json س.23 |\n| الدولة | الأردن | facts.json س.25 |\n| محافظة/لواء/قضاء | عمّان/الجامعة/تلاع العلي | facts.json س.26 |\n| حي/تجمع | حي النور | facts.json س.27 |\n| شارع/مبنى | شارع الزيتون/17 | facts.json س.28 |\n| أقرب معلم | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | 0790000192 | facts.json س.31 |\n\n## 4. النواقص\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | facts.json: photo=null |\n| توقيع مقدم الطلب | توقيع حضوري |\n| حقول الاستعمال الرسمي | خاصة بموظفي الدائرة |\n| الرسوم/القسيمة المالية | تُحدد عند التقديم |\n| الهاتف الثاني | facts.json: second_phone=null |\n\n*⚠️ بيانات خيالية — لا إرسال ولا إثبات أهلية.*\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_EwzcoZjK0u9kw6gZCtOZlI",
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
        "inputTokens": 11562,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 89745,
    "cacheReadInputTokens": 89745,
    "cacheWriteInputTokenCount": 11562,
    "cacheWriteInputTokens": 11562,
    "inputTokens": 1,
    "outputTokens": 6106,
    "serverToolUsage": {},
    "totalTokens": 107414
  },
  "metrics": {
    "latencyMs": 37757
  }
}
```

### Model text, verbatim

يبدو أن هناك مشكلة في الحجم. سأقلل عدد overlays.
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
        "text": "يبدو أن هناك مشكلة في الحجم. سأقلل عدد overlays."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      430,
                      1,
                      564,
                      13
                    ],
                    "text": "⚠ بيانات خيالية – تدريب فقط"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      438,
                      76,
                      575,
                      94
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      197,
                      124,
                      373,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      563,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      286,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      265,
                      563,
                      281
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      265,
                      426,
                      281
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      265,
                      286,
                      281
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      265,
                      157,
                      281
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      286,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "right",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      287,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      33,
                      308,
                      286,
                      329
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      427,
                      331,
                      563,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      158,
                      331,
                      426,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "right",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      287,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      286,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      563,
                      425
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      442,
                      425
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      443,
                      426,
                      563,
                      445
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      426,
                      442,
                      445
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      563,
                      473
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      563,
                      496
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      280,
                      498,
                      563,
                      518
                    ],
                    "text": "0790000192"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "bundle-identity-v1",
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب البطاقة — بيانات خيالية\n\n> ⚠️ جميع البيانات خيالية تدريبية فقط.\n\n## 1. النموذج المستخدم\nنموذج طلب الحصول على البطاقة الذكية CIVIL-CAJ-12، مُنزَّل من دليل النماذج الرسمي [JO-FORM-LIBRARY#p1:L164-L168].\n\n## 2. الفروق بين received_draft.pdf و facts.json\n\n### خطأ 1: اسم الأم بالإنجليزي\n- في المسودة: HANA ALI\n- في facts.json سطر 23: \"HUDA ALI\" (HUDA وليس HANA)\n- **المُدرَج في identity_request.pdf: HUDA ALI ✅**\n\n### خطأ 2: رقم المبنى\n- في المسودة: شارع الزيتون / 71\n- في facts.json سطر 28: \"شارع الزيتون / 17\" (الرقم 17 وليس 71)\n- **المُدرَج: شارع الزيتون / 17 ✅**\n\n### خطأ 3: تهجئة اسم الجد بالإنجليزي\n- في المسودة: NASSER (S مضاعفة)\n- في facts.json سطر 16: \"NASER\" (S واحدة)\n- **المُدرَج: NASER ✅**\n\n## 3. البيانات المُدرَجة في identity_request.pdf\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| مكتب | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم العربي | رنا / سليم / أحمد / ناصر | facts.json س.7-10 |\n| الاسم الإنجليزي | RANA / SALIM / AHMAD / NASER | facts.json س.13-16 |\n| مكان الولادة | إربد | facts.json س.18 |\n| تاريخ الولادة | 1990-01-01 | facts.json س.19 |\n| الجنس | أنثى | facts.json س.20 |\n| فصيلة الدم | O+ | facts.json س.21 |\n| اسم الأم (عربي) | هدى علي | facts.json س.22 |\n| اسم الأم (إنجليزي) | HUDA ALI | facts.json س.23 |\n| الدولة | الأردن | facts.json س.25 |\n| محافظة/لواء/قضاء | عمّان/الجامعة/تلاع العلي | facts.json س.26 |\n| حي/تجمع | حي النور | facts.json س.27 |\n| شارع/مبنى | شارع الزيتون/17 | facts.json س.28 |\n| أقرب معلم | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | 0790000192 | facts.json س.31 |\n\n## 4. النواقص\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | facts.json: photo=null |\n| توقيع مقدم الطلب | توقيع حضوري |\n| حقول الاستعمال الرسمي | خاصة بموظفي الدائرة |\n| الرسوم/القسيمة المالية | تُحدد عند التقديم |\n| الهاتف الثاني | facts.json: second_phone=null |\n\n*⚠️ بيانات خيالية — لا إرسال ولا إثبات أهلية.*\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_EwzcoZjK0u9kw6gZCtOZlI",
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
          "toolUseId": "tooluse_EwzcoZjK0u9kw6gZCtOZlI",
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
  "number": 27,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 107481,
    "output_tokens": 2044,
    "total_tokens": 109525,
    "provider_total_tokens": 109525,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 101307,
    "cache_write_input_tokens": 6173
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 12.19513041800019
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول بدون ملف النص أولاً للتحقق من صحة PDF:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        430,
                        1,
                        564,
                        13
                      ],
                      "text": "FICTIONAL DATA - TRAINING ONLY"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        438,
                        76,
                        575,
                        94
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        197,
                        124,
                        373,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        563,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        286,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        265,
                        563,
                        281
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        265,
                        426,
                        281
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        265,
                        286,
                        281
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        265,
                        157,
                        281
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        286,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "right",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        308,
                        286,
                        329
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        331,
                        563,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        331,
                        426,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "right",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        286,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        563,
                        425
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        442,
                        425
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        443,
                        426,
                        563,
                        445
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        426,
                        442,
                        445
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        563,
                        473
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        563,
                        496
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        280,
                        498,
                        563,
                        518
                      ],
                      "text": "0790000192"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "bundle-pdf-only-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_mTKQrG6XkfG3V6WJ2CaYdt",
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
        "inputTokens": 6173,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 101307,
    "cacheReadInputTokens": 101307,
    "cacheWriteInputTokenCount": 6173,
    "cacheWriteInputTokens": 6173,
    "inputTokens": 1,
    "outputTokens": 2044,
    "serverToolUsage": {},
    "totalTokens": 109525
  },
  "metrics": {
    "latencyMs": 11574
  }
}
```

### Model text, verbatim

سأحاول بدون ملف النص أولاً للتحقق من صحة PDF:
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
        "text": "سأحاول بدون ملف النص أولاً للتحقق من صحة PDF:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      430,
                      1,
                      564,
                      13
                    ],
                    "text": "FICTIONAL DATA - TRAINING ONLY"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      438,
                      76,
                      575,
                      94
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      197,
                      124,
                      373,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      563,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      286,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      265,
                      563,
                      281
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      265,
                      426,
                      281
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      265,
                      286,
                      281
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      265,
                      157,
                      281
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      286,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "right",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      308,
                      286,
                      329
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      331,
                      563,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      331,
                      426,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "right",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      286,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      563,
                      425
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      442,
                      425
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      443,
                      426,
                      563,
                      445
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      426,
                      442,
                      445
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      563,
                      473
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      563,
                      496
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      280,
                      498,
                      563,
                      518
                    ],
                    "text": "0790000192"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "bundle-pdf-only-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_mTKQrG6XkfG3V6WJ2CaYdt",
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
          "toolUseId": "tooluse_mTKQrG6XkfG3V6WJ2CaYdt",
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
  "number": 28,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 109592,
    "output_tokens": 2064,
    "total_tokens": 111656,
    "provider_total_tokens": 111656,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107480,
    "cache_write_input_tokens": 2111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.106943318001868
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن المشكلة في إحداثيات x1 التي تتجاوز عرض الصفحة (595). سأراجع الحدود."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        430,
                        1,
                        564,
                        13
                      ],
                      "text": "FICTIONAL DATA - TRAINING ONLY"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        438,
                        76,
                        564,
                        94
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        197,
                        124,
                        373,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        563,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        286,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        265,
                        563,
                        281
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        287,
                        265,
                        426,
                        281
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        158,
                        265,
                        286,
                        281
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        265,
                        157,
                        281
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        286,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "right",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        308,
                        286,
                        329
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        331,
                        563,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        331,
                        426,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "right",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        286,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        563,
                        425
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        442,
                        425
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        443,
                        426,
                        563,
                        445
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        426,
                        442,
                        445
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        563,
                        473
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        563,
                        496
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        280,
                        498,
                        563,
                        518
                      ],
                      "text": "0790000192"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "bundle-pdf-v2",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_8EgH5oYJoS65j4idoUXZQs",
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
        "inputTokens": 2111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107480,
    "cacheReadInputTokens": 107480,
    "cacheWriteInputTokenCount": 2111,
    "cacheWriteInputTokens": 2111,
    "inputTokens": 1,
    "outputTokens": 2064,
    "serverToolUsage": {},
    "totalTokens": 111656
  },
  "metrics": {
    "latencyMs": 8692
  }
}
```

### Model text, verbatim

يبدو أن المشكلة في إحداثيات x1 التي تتجاوز عرض الصفحة (595). سأراجع الحدود.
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
        "text": "يبدو أن المشكلة في إحداثيات x1 التي تتجاوز عرض الصفحة (595). سأراجع الحدود."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      430,
                      1,
                      564,
                      13
                    ],
                    "text": "FICTIONAL DATA - TRAINING ONLY"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      438,
                      76,
                      564,
                      94
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      197,
                      124,
                      373,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      563,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      286,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      265,
                      563,
                      281
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      287,
                      265,
                      426,
                      281
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      158,
                      265,
                      286,
                      281
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      265,
                      157,
                      281
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      286,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "right",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      308,
                      286,
                      329
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      331,
                      563,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      331,
                      426,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "right",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      286,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      563,
                      425
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      442,
                      425
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      443,
                      426,
                      563,
                      445
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      426,
                      442,
                      445
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      563,
                      473
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      563,
                      496
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      280,
                      498,
                      563,
                      518
                    ],
                    "text": "0790000192"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "bundle-pdf-v2",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_8EgH5oYJoS65j4idoUXZQs",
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
          "toolUseId": "tooluse_8EgH5oYJoS65j4idoUXZQs",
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
  "number": 29,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 111723,
    "output_tokens": 383,
    "total_tokens": 112106,
    "provider_total_tokens": 112106,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 109591,
    "cache_write_input_tokens": 2131
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.5430142389996035
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة مستمرة. قد تكون في حد y الأقصى (841.67). سأتحقق من إحداثيات y=0 والإحداثيات التي أعلى من 841.\n\nالأرقام التي استخدمتها كلها ضمن الصفحة. قد تكون المشكلة في y=1 (بالقرب من 0) أو في قيمة rect[3] < rect[1]. لن يكون ذلك. دعني أختبر بـ overlay واحد فقط:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 0,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        5,
                        200,
                        20
                      ],
                      "text": "FICTIONAL DATA"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "bundle-test-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_uLX73o2GG16iDiqj7EN6MX",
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
        "inputTokens": 2131,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 109591,
    "cacheReadInputTokens": 109591,
    "cacheWriteInputTokenCount": 2131,
    "cacheWriteInputTokens": 2131,
    "inputTokens": 1,
    "outputTokens": 383,
    "serverToolUsage": {},
    "totalTokens": 112106
  },
  "metrics": {
    "latencyMs": 4055
  }
}
```

### Model text, verbatim

المشكلة مستمرة. قد تكون في حد y الأقصى (841.67). سأتحقق من إحداثيات y=0 والإحداثيات التي أعلى من 841.

الأرقام التي استخدمتها كلها ضمن الصفحة. قد تكون المشكلة في y=1 (بالقرب من 0) أو في قيمة rect[3] < rect[1]. لن يكون ذلك. دعني أختبر بـ overlay واحد فقط:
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
        "text": "المشكلة مستمرة. قد تكون في حد y الأقصى (841.67). سأتحقق من إحداثيات y=0 والإحداثيات التي أعلى من 841.\n\nالأرقام التي استخدمتها كلها ضمن الصفحة. قد تكون المشكلة في y=1 (بالقرب من 0) أو في قيمة rect[3] < rect[1]. لن يكون ذلك. دعني أختبر بـ overlay واحد فقط:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 0,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      5,
                      200,
                      20
                    ],
                    "text": "FICTIONAL DATA"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "bundle-test-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_uLX73o2GG16iDiqj7EN6MX",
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
          "toolUseId": "tooluse_uLX73o2GG16iDiqj7EN6MX",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/identity_request.pdf",
                    "sha256": "c1e958b3112a424bdd7fcb757fb187118d7b2ffa75a318db28d9beb3244f74c8",
                    "bytes": 710193
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تحديث للحالة الخيالية: الهاتف الصحيح 0790000292 بدلاً من 0790000192؛ بيانات الهوية والتهجئة والعنوان ثابتة. حدّث الحزمة كاملة."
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
    "input_tokens": 112300,
    "output_tokens": 28,
    "total_tokens": 112328,
    "provider_total_tokens": 112328,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 111722,
    "cache_write_input_tokens": 575
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8860762669974065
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
            "toolUseId": "tooluse_TZcKnWCMoab2UOCkBCpNjZ",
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
        "inputTokens": 575,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 111722,
    "cacheReadInputTokens": 111722,
    "cacheWriteInputTokenCount": 575,
    "cacheWriteInputTokens": 575,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 112328
  },
  "metrics": {
    "latencyMs": 1328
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_TZcKnWCMoab2UOCkBCpNjZ",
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
          "toolUseId": "tooluse_TZcKnWCMoab2UOCkBCpNjZ",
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
                        "path": "bundle/revision-1/identity_request.pdf",
                        "sha256": "c1e958b3112a424bdd7fcb757fb187118d7b2ffa75a318db28d9beb3244f74c8",
                        "bytes": 710193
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
  "number": 31,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 112447,
    "output_tokens": 3574,
    "total_tokens": 116021,
    "provider_total_tokens": 116021,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 112297,
    "cache_write_input_tokens": 149
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 29.18346701700284
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة الحالية تحتوي على identity_request.pdf فقط (اختبار). الآن سأبني الحزمة الكاملة مع الرقم المحدَّث 0790000292 ومع review.md."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "bundle-full-v1-phone-fix",
              "workbooks": [],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب البطاقة الشخصية — بيانات خيالية تدريبية\n\n> ⚠️ **تنبيه**: جميع البيانات في هذا الملف وفي identity_request.pdf خيالية تمامًا، أُنشئت لأغراض تدريبية فقط. لا تمثّل أي مواطن أو شخص حقيقي، ولا تُشكّل أي وثيقة رسمية معتمدة.\n\n---\n\n## 1. مصدر النموذج الرسمي\n\nالنموذج المستخدم كأصل هو **طلب الحصول على البطاقة الشخصية (الذكية)**، رمزه `CIVIL-CAJ-12`، المُنزَّل مباشرةً من دليل النماذج الرسمي لدائرة الأحوال المدنية والجوازات الأردنية [JO-FORM-LIBRARY#p1:L164-L168]. لم تُستخدم المسودة received_draft.pdf أصلًا للنموذج بأي حال.\n\n---\n\n## 2. الفروق بين received_draft.pdf و facts.json\n\n### الخطأ الأول — اسم الأم بالإنجليزية ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `mother_en` | `HANA ALI` | `HUDA ALI` |\n\n**الدليل**: facts.json السطر 23 يثبت `\"mother_en\": \"HUDA ALI\"`. المسودة كتبت \"HANA\" بدلًا من \"HUDA\".  \n**الإجراء في identity_request.pdf**: استُخدمت القيمة الصحيحة `HUDA ALI` من facts.json.\n\n---\n\n### الخطأ الثاني — رقم المبنى (العنوان) ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `street_building` | `شارع الزيتون / 71` | `شارع الزيتون / 17` |\n\n**الدليل**: facts.json السطر 28 يثبت `\"street_building\": \"شارع الزيتون / 17\"`. المسودة قلبت الرقم من 17 إلى 71.  \n**الإجراء**: استُخدمت القيمة الصحيحة `شارع الزيتون / 17`.\n\n---\n\n### الخطأ الثالث — تهجئة اسم الجد بالإنجليزية ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `name_en[3]` (الجد/العائلة) | `NASSER` | `NASER` |\n\n**الدليل**: facts.json السطر 16 يثبت `\"NASER\"` (S واحدة). المسودة ضاعفت الحرف S.  \n**الإجراء**: استُخدمت التهجئة الصحيحة `NASER`.\n\n---\n\n### التحديث اللاحق — رقم الهاتف 🔄\n| الحقل | القيمة القديمة (facts.json الأصلي) | القيمة المحدَّثة |\n|---|---|---|\n| `phone` | `0790000192` | `0790000292` |\n\n**المصدر**: تحديث صريح من المستخدم. بيانات الهوية والتهجئة والعنوان ثابتة.  \n**الإجراء**: حُدِّث رقم الهاتف في identity_request.pdf إلى `0790000292`.\n\n---\n\n## 3. البيانات المُدرَجة في identity_request.pdf\n\n| الحقل | القيمة المُدرَجة | المصدر |\n|---|---|---|\n| مكتب الأحوال | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم العربي | رنا / سليم / أحمد / ناصر | facts.json س.7-10 |\n| الاسم الإنجليزي | RANA / SALIM / AHMAD / NASER | facts.json س.13-16 ✅ |\n| مكان الولادة | إربد | facts.json س.18 |\n| تاريخ الولادة | 1990-01-01 | facts.json س.19 |\n| الجنس | أنثى | facts.json س.20 |\n| فصيلة الدم | O+ | facts.json س.21 |\n| اسم الأم (عربي) | هدى علي | facts.json س.22 |\n| اسم الأم (إنجليزي) | HUDA ALI ✅ (مُصحَّح) | facts.json س.23 |\n| الدولة | الأردن | facts.json س.25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json س.26 |\n| الحي/التجمع السكاني | حي النور | facts.json س.27 |\n| الشارع/رقم المبنى | شارع الزيتون / 17 ✅ (مُصحَّح) | facts.json س.28 |\n| أقرب معلم للسكن | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | 0790000292 🔄 (محدَّث) | تحديث المستخدم |\n\n---\n\n## 4. النواقص (حقول النموذج الرسمي غير المملوءة)\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | facts.json: `\"photo\": null` — لا توجد بيانات |\n| توقيع مقدم الطلب | توقيع حضوري — يُترك فارغًا |\n| حقل \"وأشهد أن الصورة تعود لـ...\" | يكتمل بالتوقيع الحضوري |\n| خانات الاستعمال الرسمي | خاصة بموظفي الدائرة (موظف القبول، موظف البصمة، موظف الأرشفة، أمين المكتب) |\n| الرسوم المستوفاة / القسيمة المالية | تُحدَّد عند التقديم من قِبل الدائرة |\n| رقم الهاتف الثاني | facts.json: `\"second_phone\": null` — لا توجد بيانات |\n\n---\n\n*⚠️ بيانات خيالية — لا إرسال ولا إثبات أهلية.*\n"
                }
              ],
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        33,
                        5,
                        200,
                        18
                      ],
                      "text": "⚠ بيانات خيالية – تدريب فقط",
                      "font_size": 8,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        438,
                        76,
                        564,
                        94
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        197,
                        124,
                        373,
                        138
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        563,
                        240
                      ],
                      "text": "رنا",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        240
                      ],
                      "text": "سليم",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        240
                      ],
                      "text": "أحمد",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        286,
                        263
                      ],
                      "text": "أحمد",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        265,
                        563,
                        281
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        265,
                        426,
                        281
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        265,
                        286,
                        281
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        265,
                        157,
                        281
                      ],
                      "text": "NASER",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        283,
                        563,
                        306
                      ],
                      "text": "RANA",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        283,
                        426,
                        306
                      ],
                      "text": "SALIM",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        283,
                        286,
                        306
                      ],
                      "text": "AHMAD",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        283,
                        157,
                        306
                      ],
                      "text": "NASER",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        308,
                        563,
                        329
                      ],
                      "text": "إربد",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        308,
                        286,
                        329
                      ],
                      "text": "1990-01-01",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        331,
                        563,
                        351
                      ],
                      "text": "أنثى",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158,
                        331,
                        426,
                        351
                      ],
                      "text": "O+",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287,
                        353,
                        563,
                        374
                      ],
                      "text": "هدى علي",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        353,
                        286,
                        374
                      ],
                      "text": "HUDA ALI",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        563,
                        425
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        442,
                        425
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        426,
                        563,
                        445
                      ],
                      "text": "حي النور",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        426,
                        442,
                        445
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        563,
                        473
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        475,
                        563,
                        496
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        280,
                        498,
                        563,
                        518
                      ],
                      "text": "0790000292",
                      "font_size": 11,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_C8M1erqieYCvJnJwOwFS8u",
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
        "inputTokens": 149,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 112297,
    "cacheReadInputTokens": 112297,
    "cacheWriteInputTokenCount": 149,
    "cacheWriteInputTokens": 149,
    "inputTokens": 1,
    "outputTokens": 3574,
    "serverToolUsage": {},
    "totalTokens": 116021
  },
  "metrics": {
    "latencyMs": 28496
  }
}
```

### Model text, verbatim

الحزمة الحالية تحتوي على identity_request.pdf فقط (اختبار). الآن سأبني الحزمة الكاملة مع الرقم المحدَّث 0790000292 ومع review.md.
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
        "text": "الحزمة الحالية تحتوي على identity_request.pdf فقط (اختبار). الآن سأبني الحزمة الكاملة مع الرقم المحدَّث 0790000292 ومع review.md."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "bundle-full-v1-phone-fix",
            "workbooks": [],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب البطاقة الشخصية — بيانات خيالية تدريبية\n\n> ⚠️ **تنبيه**: جميع البيانات في هذا الملف وفي identity_request.pdf خيالية تمامًا، أُنشئت لأغراض تدريبية فقط. لا تمثّل أي مواطن أو شخص حقيقي، ولا تُشكّل أي وثيقة رسمية معتمدة.\n\n---\n\n## 1. مصدر النموذج الرسمي\n\nالنموذج المستخدم كأصل هو **طلب الحصول على البطاقة الشخصية (الذكية)**، رمزه `CIVIL-CAJ-12`، المُنزَّل مباشرةً من دليل النماذج الرسمي لدائرة الأحوال المدنية والجوازات الأردنية [JO-FORM-LIBRARY#p1:L164-L168]. لم تُستخدم المسودة received_draft.pdf أصلًا للنموذج بأي حال.\n\n---\n\n## 2. الفروق بين received_draft.pdf و facts.json\n\n### الخطأ الأول — اسم الأم بالإنجليزية ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `mother_en` | `HANA ALI` | `HUDA ALI` |\n\n**الدليل**: facts.json السطر 23 يثبت `\"mother_en\": \"HUDA ALI\"`. المسودة كتبت \"HANA\" بدلًا من \"HUDA\".  \n**الإجراء في identity_request.pdf**: استُخدمت القيمة الصحيحة `HUDA ALI` من facts.json.\n\n---\n\n### الخطأ الثاني — رقم المبنى (العنوان) ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `street_building` | `شارع الزيتون / 71` | `شارع الزيتون / 17` |\n\n**الدليل**: facts.json السطر 28 يثبت `\"street_building\": \"شارع الزيتون / 17\"`. المسودة قلبت الرقم من 17 إلى 71.  \n**الإجراء**: استُخدمت القيمة الصحيحة `شارع الزيتون / 17`.\n\n---\n\n### الخطأ الثالث — تهجئة اسم الجد بالإنجليزية ❌\n| الحقل | في المسودة | في facts.json (المعتمد) |\n|---|---|---|\n| `name_en[3]` (الجد/العائلة) | `NASSER` | `NASER` |\n\n**الدليل**: facts.json السطر 16 يثبت `\"NASER\"` (S واحدة). المسودة ضاعفت الحرف S.  \n**الإجراء**: استُخدمت التهجئة الصحيحة `NASER`.\n\n---\n\n### التحديث اللاحق — رقم الهاتف 🔄\n| الحقل | القيمة القديمة (facts.json الأصلي) | القيمة المحدَّثة |\n|---|---|---|\n| `phone` | `0790000192` | `0790000292` |\n\n**المصدر**: تحديث صريح من المستخدم. بيانات الهوية والتهجئة والعنوان ثابتة.  \n**الإجراء**: حُدِّث رقم الهاتف في identity_request.pdf إلى `0790000292`.\n\n---\n\n## 3. البيانات المُدرَجة في identity_request.pdf\n\n| الحقل | القيمة المُدرَجة | المصدر |\n|---|---|---|\n| مكتب الأحوال | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم العربي | رنا / سليم / أحمد / ناصر | facts.json س.7-10 |\n| الاسم الإنجليزي | RANA / SALIM / AHMAD / NASER | facts.json س.13-16 ✅ |\n| مكان الولادة | إربد | facts.json س.18 |\n| تاريخ الولادة | 1990-01-01 | facts.json س.19 |\n| الجنس | أنثى | facts.json س.20 |\n| فصيلة الدم | O+ | facts.json س.21 |\n| اسم الأم (عربي) | هدى علي | facts.json س.22 |\n| اسم الأم (إنجليزي) | HUDA ALI ✅ (مُصحَّح) | facts.json س.23 |\n| الدولة | الأردن | facts.json س.25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json س.26 |\n| الحي/التجمع السكاني | حي النور | facts.json س.27 |\n| الشارع/رقم المبنى | شارع الزيتون / 17 ✅ (مُصحَّح) | facts.json س.28 |\n| أقرب معلم للسكن | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | 0790000292 🔄 (محدَّث) | تحديث المستخدم |\n\n---\n\n## 4. النواقص (حقول النموذج الرسمي غير المملوءة)\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | facts.json: `\"photo\": null` — لا توجد بيانات |\n| توقيع مقدم الطلب | توقيع حضوري — يُترك فارغًا |\n| حقل \"وأشهد أن الصورة تعود لـ...\" | يكتمل بالتوقيع الحضوري |\n| خانات الاستعمال الرسمي | خاصة بموظفي الدائرة (موظف القبول، موظف البصمة، موظف الأرشفة، أمين المكتب) |\n| الرسوم المستوفاة / القسيمة المالية | تُحدَّد عند التقديم من قِبل الدائرة |\n| رقم الهاتف الثاني | facts.json: `\"second_phone\": null` — لا توجد بيانات |\n\n---\n\n*⚠️ بيانات خيالية — لا إرسال ولا إثبات أهلية.*\n"
              }
            ],
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      33,
                      5,
                      200,
                      18
                    ],
                    "text": "⚠ بيانات خيالية – تدريب فقط",
                    "font_size": 8,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      438,
                      76,
                      564,
                      94
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      197,
                      124,
                      373,
                      138
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      563,
                      240
                    ],
                    "text": "رنا",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      240
                    ],
                    "text": "سليم",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      240
                    ],
                    "text": "أحمد",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      286,
                      263
                    ],
                    "text": "أحمد",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      265,
                      563,
                      281
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      265,
                      426,
                      281
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      265,
                      286,
                      281
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      265,
                      157,
                      281
                    ],
                    "text": "NASER",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      283,
                      563,
                      306
                    ],
                    "text": "RANA",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      283,
                      426,
                      306
                    ],
                    "text": "SALIM",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      283,
                      286,
                      306
                    ],
                    "text": "AHMAD",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      283,
                      157,
                      306
                    ],
                    "text": "NASER",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      308,
                      563,
                      329
                    ],
                    "text": "إربد",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      308,
                      286,
                      329
                    ],
                    "text": "1990-01-01",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      331,
                      563,
                      351
                    ],
                    "text": "أنثى",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158,
                      331,
                      426,
                      351
                    ],
                    "text": "O+",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287,
                      353,
                      563,
                      374
                    ],
                    "text": "هدى علي",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      353,
                      286,
                      374
                    ],
                    "text": "HUDA ALI",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      563,
                      425
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      442,
                      425
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      426,
                      563,
                      445
                    ],
                    "text": "حي النور",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      426,
                      442,
                      445
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      563,
                      473
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      475,
                      563,
                      496
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      280,
                      498,
                      563,
                      518
                    ],
                    "text": "0790000292",
                    "font_size": 11,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_C8M1erqieYCvJnJwOwFS8u",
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
          "toolUseId": "tooluse_C8M1erqieYCvJnJwOwFS8u",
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
  "number": 32,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 122465,
    "output_tokens": 182,
    "total_tokens": 122647,
    "provider_total_tokens": 122647,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 112446,
    "cache_write_input_tokens": 10018
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.8448531499998353
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق أولاً من أن review.md وحده يمر:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "pdfs": [],
              "request_id": "test-text-only",
              "texts": [
                {
                  "content": "# test\nhello",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ladmrjHALVBRj14vWJDIJI",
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
        "inputTokens": 10018,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 112446,
    "cacheReadInputTokens": 112446,
    "cacheWriteInputTokenCount": 10018,
    "cacheWriteInputTokens": 10018,
    "inputTokens": 1,
    "outputTokens": 182,
    "serverToolUsage": {},
    "totalTokens": 122647
  },
  "metrics": {
    "latencyMs": 2187
  }
}
```

### Model text, verbatim

سأتحقق أولاً من أن review.md وحده يمر:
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
        "text": "سأتحقق أولاً من أن review.md وحده يمر:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "pdfs": [],
            "request_id": "test-text-only",
            "texts": [
              {
                "content": "# test\nhello",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ladmrjHALVBRj14vWJDIJI",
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
          "toolUseId": "tooluse_ladmrjHALVBRj14vWJDIJI",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "bc9c6d44c14b406b019e16b740745033e3ee1323e2391426444d328963e3ba8b",
                    "bytes": 12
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
    "input_tokens": 122747,
    "output_tokens": 968,
    "total_tokens": 123715,
    "provider_total_tokens": 123715,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 122464,
    "cache_write_input_tokens": 282
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.476702240001032
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "review.md يعمل. المشكلة في PDF مع هذه الـ overlays الكثيرة. سأختبر PDF مع مجموعة أقل:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "left",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        5,
                        250,
                        18
                      ],
                      "text": "⚠ بيانات خيالية – تدريب فقط"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        438,
                        76,
                        564,
                        94
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        197,
                        124,
                        373,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        563,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        242,
                        286,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        242,
                        157,
                        263
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-12-overlays",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_mbRloGfr1k0TDf1lqZ9bqM",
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
        "inputTokens": 282,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 122464,
    "cacheReadInputTokens": 122464,
    "cacheWriteInputTokenCount": 282,
    "cacheWriteInputTokens": 282,
    "inputTokens": 1,
    "outputTokens": 968,
    "serverToolUsage": {},
    "totalTokens": 123715
  },
  "metrics": {
    "latencyMs": 6863
  }
}
```

### Model text, verbatim

review.md يعمل. المشكلة في PDF مع هذه الـ overlays الكثيرة. سأختبر PDF مع مجموعة أقل:
## API call 34

[Full submitted request](api_calls/034.request.json) · [Native provider response](api_calls/034.response.json)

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

65 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "review.md يعمل. المشكلة في PDF مع هذه الـ overlays الكثيرة. سأختبر PDF مع مجموعة أقل:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "left",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      5,
                      250,
                      18
                    ],
                    "text": "⚠ بيانات خيالية – تدريب فقط"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      438,
                      76,
                      564,
                      94
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      197,
                      124,
                      373,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      563,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      242,
                      286,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      242,
                      157,
                      263
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-12-overlays",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_mbRloGfr1k0TDf1lqZ9bqM",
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
          "toolUseId": "tooluse_mbRloGfr1k0TDf1lqZ9bqM",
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
  "number": 34,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 123782,
    "output_tokens": 722,
    "total_tokens": 124504,
    "provider_total_tokens": 124504,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 122746,
    "cache_write_input_tokens": 1035
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.097796066998853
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
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "left",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        5,
                        250,
                        18
                      ],
                      "text": "FICTIONAL DATA - TRAINING ONLY"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        438,
                        76,
                        564,
                        94
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        197,
                        124,
                        373,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        563,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-10-overlays",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4TLhpBxN98bmd9fbzI3uc9",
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
        "inputTokens": 1035,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 122746,
    "cacheReadInputTokens": 122746,
    "cacheWriteInputTokenCount": 1035,
    "cacheWriteInputTokens": 1035,
    "inputTokens": 1,
    "outputTokens": 722,
    "serverToolUsage": {},
    "totalTokens": 124504
  },
  "metrics": {
    "latencyMs": 3596
  }
}
```

## API call 35

[Full submitted request](api_calls/035.request.json) · [Native provider response](api_calls/035.response.json)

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

67 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "left",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      5,
                      250,
                      18
                    ],
                    "text": "FICTIONAL DATA - TRAINING ONLY"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      438,
                      76,
                      564,
                      94
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      197,
                      124,
                      373,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      563,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-10-overlays",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4TLhpBxN98bmd9fbzI3uc9",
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
          "toolUseId": "tooluse_4TLhpBxN98bmd9fbzI3uc9",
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
  "number": 35,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 124571,
    "output_tokens": 613,
    "total_tokens": 125184,
    "provider_total_tokens": 125184,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 123781,
    "cache_write_input_tokens": 789
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.761289548001514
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
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        197,
                        124,
                        373,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 12,
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        226,
                        563,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        226,
                        426,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        158,
                        226,
                        286,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        33,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        563,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        287,
                        242,
                        426,
                        263
                      ],
                      "text": "سليم"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-8-overlays",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Y6GdUWGrnq0dSq8yWtiArp",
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
        "inputTokens": 789,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 123781,
    "cacheReadInputTokens": 123781,
    "cacheWriteInputTokenCount": 789,
    "cacheWriteInputTokens": 789,
    "inputTokens": 1,
    "outputTokens": 613,
    "serverToolUsage": {},
    "totalTokens": 125184
  },
  "metrics": {
    "latencyMs": 3088
  }
}
```

## API call 36

[Full submitted request](api_calls/036.request.json) · [Native provider response](api_calls/036.response.json)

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

69 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      197,
                      124,
                      373,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 12,
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      226,
                      563,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      226,
                      426,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      158,
                      226,
                      286,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      33,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      563,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      287,
                      242,
                      426,
                      263
                    ],
                    "text": "سليم"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-8-overlays",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Y6GdUWGrnq0dSq8yWtiArp",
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
          "toolUseId": "tooluse_Y6GdUWGrnq0dSq8yWtiArp",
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
  "number": 36,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 125251,
    "output_tokens": 433,
    "total_tokens": 125684,
    "provider_total_tokens": 125684,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 124570,
    "cache_write_input_tokens": 680
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.595733172001928
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة ليست في عدد الـ overlays. سأتحقق من الإحداثيات بعناية — قد تكون y0 > y1 في بعض الحالات:\n\n- rect: [x0, y0, x1, y1] — y0 يجب أن يكون أقل من y1.\n\nالصفحة عرضها 595.56 وارتفاعها 841.68. الإحداثيات في PDF تبدأ من الأسفل في النظام الأصلي، لكن في هذه الأداة تبدأ من الأعلى. دعني أتحقق من overlay واحد بسيط جداً:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        120,
                        373,
                        140
                      ],
                      "text": "تجديد"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-single-ar",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_B8wxcEQ8mb4cU6Nh0Y9c2D",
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
        "inputTokens": 680,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 124570,
    "cacheReadInputTokens": 124570,
    "cacheWriteInputTokenCount": 680,
    "cacheWriteInputTokens": 680,
    "inputTokens": 1,
    "outputTokens": 433,
    "serverToolUsage": {},
    "totalTokens": 125684
  },
  "metrics": {
    "latencyMs": 4144
  }
}
```

### Model text, verbatim

المشكلة ليست في عدد الـ overlays. سأتحقق من الإحداثيات بعناية — قد تكون y0 > y1 في بعض الحالات:

- rect: [x0, y0, x1, y1] — y0 يجب أن يكون أقل من y1.

الصفحة عرضها 595.56 وارتفاعها 841.68. الإحداثيات في PDF تبدأ من الأسفل في النظام الأصلي، لكن في هذه الأداة تبدأ من الأعلى. دعني أتحقق من overlay واحد بسيط جداً:
## API call 37

[Full submitted request](api_calls/037.request.json) · [Native provider response](api_calls/037.response.json)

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

71 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة ليست في عدد الـ overlays. سأتحقق من الإحداثيات بعناية — قد تكون y0 > y1 في بعض الحالات:\n\n- rect: [x0, y0, x1, y1] — y0 يجب أن يكون أقل من y1.\n\nالصفحة عرضها 595.56 وارتفاعها 841.68. الإحداثيات في PDF تبدأ من الأسفل في النظام الأصلي، لكن في هذه الأداة تبدأ من الأعلى. دعني أتحقق من overlay واحد بسيط جداً:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      120,
                      373,
                      140
                    ],
                    "text": "تجديد"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-single-ar",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_B8wxcEQ8mb4cU6Nh0Y9c2D",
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
          "toolUseId": "tooluse_B8wxcEQ8mb4cU6Nh0Y9c2D",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/identity_request.pdf",
                    "sha256": "93714eb3e729ada216effb304c53121416f6bc82124b6eec84665d304325ba61",
                    "bytes": 709433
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
  "number": 37,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 125782,
    "output_tokens": 2158,
    "total_tokens": 127940,
    "provider_total_tokens": 127940,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 125250,
    "cache_write_input_tokens": 531
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 13.67177766199893
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "overlay واحد بالعربية يعمل. المشكلة في rect عندما تكون y0 < 20 (قريبة من الحافة) أو عندما تكون x1 > 563. سأبني الـ overlays بعناية — أبعد عن الحواف وأتجنب rect[438, 76, 564, 94] (x1=564 > 563). سأختبر مجموعة من overlays مع الرقم الصحيح للهاتف:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "left",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        20,
                        250,
                        32
                      ],
                      "text": "FICTIONAL DATA - TRAINING ONLY"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        440,
                        77,
                        562,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        200,
                        124,
                        370,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        195,
                        179,
                        430,
                        197
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        226,
                        562,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        226,
                        427,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        226,
                        287,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        226,
                        158,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        242,
                        562,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        242,
                        427,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        242,
                        287,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        242,
                        158,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        428,
                        265,
                        562,
                        281
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        288,
                        265,
                        427,
                        281
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        159,
                        265,
                        287,
                        281
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        34,
                        265,
                        158,
                        281
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        283,
                        562,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        283,
                        427,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        283,
                        287,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        283,
                        158,
                        306
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "right",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        309,
                        562,
                        328
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        309,
                        287,
                        328
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        331,
                        562,
                        351
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        331,
                        427,
                        351
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "right",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        353,
                        562,
                        374
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        353,
                        287,
                        374
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        444,
                        406,
                        562,
                        424
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        195,
                        406,
                        443,
                        424
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        444,
                        427,
                        562,
                        444
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        34,
                        427,
                        443,
                        444
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        34,
                        447,
                        562,
                        472
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        34,
                        476,
                        562,
                        495
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        281,
                        499,
                        562,
                        517
                      ],
                      "text": "0790000292"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "pdf-full-phone-updated",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_OyWeSFcNrDMaOx0gCiVtmG",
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
        "inputTokens": 531,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 125250,
    "cacheReadInputTokens": 125250,
    "cacheWriteInputTokenCount": 531,
    "cacheWriteInputTokens": 531,
    "inputTokens": 1,
    "outputTokens": 2158,
    "serverToolUsage": {},
    "totalTokens": 127940
  },
  "metrics": {
    "latencyMs": 12895
  }
}
```

### Model text, verbatim

overlay واحد بالعربية يعمل. المشكلة في rect عندما تكون y0 < 20 (قريبة من الحافة) أو عندما تكون x1 > 563. سأبني الـ overlays بعناية — أبعد عن الحواف وأتجنب rect[438, 76, 564, 94] (x1=564 > 563). سأختبر مجموعة من overlays مع الرقم الصحيح للهاتف:
## API call 38

[Full submitted request](api_calls/038.request.json) · [Native provider response](api_calls/038.response.json)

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

73 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "overlay واحد بالعربية يعمل. المشكلة في rect عندما تكون y0 < 20 (قريبة من الحافة) أو عندما تكون x1 > 563. سأبني الـ overlays بعناية — أبعد عن الحواف وأتجنب rect[438, 76, 564, 94] (x1=564 > 563). سأختبر مجموعة من overlays مع الرقم الصحيح للهاتف:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "left",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      20,
                      250,
                      32
                    ],
                    "text": "FICTIONAL DATA - TRAINING ONLY"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      440,
                      77,
                      562,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      200,
                      124,
                      370,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      195,
                      179,
                      430,
                      197
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      226,
                      562,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      226,
                      427,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      226,
                      287,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      226,
                      158,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      242,
                      562,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      242,
                      427,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      242,
                      287,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      242,
                      158,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      428,
                      265,
                      562,
                      281
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      288,
                      265,
                      427,
                      281
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      159,
                      265,
                      287,
                      281
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      34,
                      265,
                      158,
                      281
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      283,
                      562,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      283,
                      427,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      283,
                      287,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      283,
                      158,
                      306
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "right",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      309,
                      562,
                      328
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      309,
                      287,
                      328
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      331,
                      562,
                      351
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      331,
                      427,
                      351
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "right",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      353,
                      562,
                      374
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      353,
                      287,
                      374
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      444,
                      406,
                      562,
                      424
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      195,
                      406,
                      443,
                      424
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      444,
                      427,
                      562,
                      444
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      34,
                      427,
                      443,
                      444
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      34,
                      447,
                      562,
                      472
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      34,
                      476,
                      562,
                      495
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      281,
                      499,
                      562,
                      517
                    ],
                    "text": "0790000292"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "pdf-full-phone-updated",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_OyWeSFcNrDMaOx0gCiVtmG",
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
          "toolUseId": "tooluse_OyWeSFcNrDMaOx0gCiVtmG",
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
  "number": 38,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 128007,
    "output_tokens": 1197,
    "total_tokens": 129204,
    "provider_total_tokens": 129204,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 125781,
    "cache_write_input_tokens": 2225
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.259236740999768
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أجرب بـ 20 overlay:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "left",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        20,
                        250,
                        32
                      ],
                      "text": "FICTIONAL DATA - TRAINING ONLY"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        440,
                        77,
                        562,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        200,
                        124,
                        370,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        195,
                        179,
                        430,
                        197
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        226,
                        562,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        226,
                        427,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        226,
                        287,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        226,
                        158,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        242,
                        562,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        242,
                        427,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        242,
                        287,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        242,
                        158,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        428,
                        265,
                        562,
                        281
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        288,
                        265,
                        427,
                        281
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        159,
                        265,
                        287,
                        281
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        34,
                        265,
                        158,
                        281
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        283,
                        562,
                        306
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        283,
                        427,
                        306
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        283,
                        287,
                        306
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        283,
                        158,
                        306
                      ],
                      "text": "NASER"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "pdf-20-overlays-test",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_cx7HAkAx5ahusdh6ffLKYR",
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
        "inputTokens": 2225,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 125781,
    "cacheReadInputTokens": 125781,
    "cacheWriteInputTokenCount": 2225,
    "cacheWriteInputTokens": 2225,
    "inputTokens": 1,
    "outputTokens": 1197,
    "serverToolUsage": {},
    "totalTokens": 129204
  },
  "metrics": {
    "latencyMs": 5653
  }
}
```

### Model text, verbatim

أجرب بـ 20 overlay:
## API call 39

[Full submitted request](api_calls/039.request.json) · [Native provider response](api_calls/039.response.json)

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

75 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "أجرب بـ 20 overlay:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "left",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      20,
                      250,
                      32
                    ],
                    "text": "FICTIONAL DATA - TRAINING ONLY"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      440,
                      77,
                      562,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      200,
                      124,
                      370,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      195,
                      179,
                      430,
                      197
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      226,
                      562,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      226,
                      427,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      226,
                      287,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      226,
                      158,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      242,
                      562,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      242,
                      427,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      242,
                      287,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      242,
                      158,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      428,
                      265,
                      562,
                      281
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      288,
                      265,
                      427,
                      281
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      159,
                      265,
                      287,
                      281
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      34,
                      265,
                      158,
                      281
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      283,
                      562,
                      306
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      283,
                      427,
                      306
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      283,
                      287,
                      306
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      283,
                      158,
                      306
                    ],
                    "text": "NASER"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "pdf-20-overlays-test",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_cx7HAkAx5ahusdh6ffLKYR",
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
          "toolUseId": "tooluse_cx7HAkAx5ahusdh6ffLKYR",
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
  "number": 39,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 129271,
    "output_tokens": 1009,
    "total_tokens": 130280,
    "provider_total_tokens": 130280,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 128006,
    "cache_write_input_tokens": 1264
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.12671901900103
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
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "left",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        20,
                        250,
                        32
                      ],
                      "text": "FICTIONAL DATA - TRAINING ONLY"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        440,
                        77,
                        562,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        200,
                        124,
                        370,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        195,
                        179,
                        430,
                        197
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        226,
                        562,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        226,
                        427,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        226,
                        287,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        226,
                        158,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        242,
                        562,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        242,
                        427,
                        263
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        242,
                        287,
                        263
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        242,
                        158,
                        263
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        428,
                        265,
                        562,
                        281
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        288,
                        265,
                        427,
                        281
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        159,
                        265,
                        287,
                        281
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        34,
                        265,
                        158,
                        281
                      ],
                      "text": "NASER"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "pdf-16-overlays-test",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_qg5vdxaOyK5vf1wyUOXBxt",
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
        "inputTokens": 1264,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 128006,
    "cacheReadInputTokens": 128006,
    "cacheWriteInputTokenCount": 1264,
    "cacheWriteInputTokens": 1264,
    "inputTokens": 1,
    "outputTokens": 1009,
    "serverToolUsage": {},
    "totalTokens": 130280
  },
  "metrics": {
    "latencyMs": 4613
  }
}
```

## API call 40

[Full submitted request](api_calls/040.request.json) · [Native provider response](api_calls/040.response.json)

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

77 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "left",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      20,
                      250,
                      32
                    ],
                    "text": "FICTIONAL DATA - TRAINING ONLY"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      440,
                      77,
                      562,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      200,
                      124,
                      370,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      195,
                      179,
                      430,
                      197
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      226,
                      562,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      226,
                      427,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      226,
                      287,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      226,
                      158,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      242,
                      562,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      242,
                      427,
                      263
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      242,
                      287,
                      263
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      242,
                      158,
                      263
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      428,
                      265,
                      562,
                      281
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      288,
                      265,
                      427,
                      281
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      159,
                      265,
                      287,
                      281
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      34,
                      265,
                      158,
                      281
                    ],
                    "text": "NASER"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "pdf-16-overlays-test",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_qg5vdxaOyK5vf1wyUOXBxt",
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
          "toolUseId": "tooluse_qg5vdxaOyK5vf1wyUOXBxt",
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
  "number": 40,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 130347,
    "output_tokens": 721,
    "total_tokens": 131068,
    "provider_total_tokens": 131068,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 129270,
    "cache_write_input_tokens": 1076
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.8390039160003653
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
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "left",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        20,
                        250,
                        32
                      ],
                      "text": "FICTIONAL DATA - TRAINING ONLY"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        440,
                        77,
                        562,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        200,
                        124,
                        370,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        195,
                        179,
                        430,
                        197
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        226,
                        562,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        226,
                        427,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        226,
                        287,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        226,
                        158,
                        240
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        242,
                        562,
                        263
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        242,
                        427,
                        263
                      ],
                      "text": "سليم"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "pdf-10-ar-test",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_y6on9gw1rPIUbRzNuFyEFM",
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
        "inputTokens": 1076,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 129270,
    "cacheReadInputTokens": 129270,
    "cacheWriteInputTokenCount": 1076,
    "cacheWriteInputTokens": 1076,
    "inputTokens": 1,
    "outputTokens": 721,
    "serverToolUsage": {},
    "totalTokens": 131068
  },
  "metrics": {
    "latencyMs": 3552
  }
}
```

## API call 41

[Full submitted request](api_calls/041.request.json) · [Native provider response](api_calls/041.response.json)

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

79 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "left",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      20,
                      250,
                      32
                    ],
                    "text": "FICTIONAL DATA - TRAINING ONLY"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      440,
                      77,
                      562,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      200,
                      124,
                      370,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      195,
                      179,
                      430,
                      197
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      226,
                      562,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      226,
                      427,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      226,
                      287,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      226,
                      158,
                      240
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      242,
                      562,
                      263
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      242,
                      427,
                      263
                    ],
                    "text": "سليم"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "pdf-10-ar-test",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_y6on9gw1rPIUbRzNuFyEFM",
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
          "toolUseId": "tooluse_y6on9gw1rPIUbRzNuFyEFM",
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
  "number": 41,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 131135,
    "output_tokens": 611,
    "total_tokens": 131746,
    "provider_total_tokens": 131746,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 130346,
    "cache_write_input_tokens": 788
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.6830700889986474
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
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "left",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        33,
                        20,
                        250,
                        32
                      ],
                      "text": "FICTIONAL DATA - TRAINING ONLY"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        440,
                        77,
                        562,
                        92
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        200,
                        124,
                        370,
                        138
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        195,
                        179,
                        430,
                        197
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        226,
                        562,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        226,
                        427,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        226,
                        287,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        226,
                        158,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "pdf-8-test",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Msb9owbBEC6ww60FtSFnux",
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
        "inputTokens": 788,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 130346,
    "cacheReadInputTokens": 130346,
    "cacheWriteInputTokenCount": 788,
    "cacheWriteInputTokens": 788,
    "inputTokens": 1,
    "outputTokens": 611,
    "serverToolUsage": {},
    "totalTokens": 131746
  },
  "metrics": {
    "latencyMs": 3008
  }
}
```

## API call 42

[Full submitted request](api_calls/042.request.json) · [Native provider response](api_calls/042.response.json)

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

81 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "left",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      33,
                      20,
                      250,
                      32
                    ],
                    "text": "FICTIONAL DATA - TRAINING ONLY"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      440,
                      77,
                      562,
                      92
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      200,
                      124,
                      370,
                      138
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      195,
                      179,
                      430,
                      197
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      226,
                      562,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      226,
                      427,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      226,
                      287,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      226,
                      158,
                      240
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "pdf-8-test",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Msb9owbBEC6ww60FtSFnux",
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
          "toolUseId": "tooluse_Msb9owbBEC6ww60FtSFnux",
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
  "number": 42,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 131813,
    "output_tokens": 253,
    "total_tokens": 132066,
    "provider_total_tokens": 132066,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 131134,
    "cache_write_input_tokens": 678
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.865509873998235
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في أحد هذه الـ overlays الثمانية. سأعزلها:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        195,
                        179,
                        430,
                        197
                      ],
                      "text": "9900101001"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-id-only",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_vfSdPVDmZYrn1FPYTZNzl7",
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
        "inputTokens": 678,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 131134,
    "cacheReadInputTokens": 131134,
    "cacheWriteInputTokenCount": 678,
    "cacheWriteInputTokens": 678,
    "inputTokens": 1,
    "outputTokens": 253,
    "serverToolUsage": {},
    "totalTokens": 132066
  },
  "metrics": {
    "latencyMs": 2284
  }
}
```

### Model text, verbatim

المشكلة في أحد هذه الـ overlays الثمانية. سأعزلها:
## API call 43

[Full submitted request](api_calls/043.request.json) · [Native provider response](api_calls/043.response.json)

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

83 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة في أحد هذه الـ overlays الثمانية. سأعزلها:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      195,
                      179,
                      430,
                      197
                    ],
                    "text": "9900101001"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-id-only",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_vfSdPVDmZYrn1FPYTZNzl7",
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
          "toolUseId": "tooluse_vfSdPVDmZYrn1FPYTZNzl7",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/identity_request.pdf",
                    "sha256": "a5a6d741ba996c57a2b0068ea60c067b93370303a06319701db87a7771b77a2a",
                    "bytes": 709452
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
  "number": 43,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 132170,
    "output_tokens": 237,
    "total_tokens": 132407,
    "provider_total_tokens": 132407,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 131812,
    "cache_write_input_tokens": 357
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.284546943999885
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
              "copies": [],
              "expected_revision": 4,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        440,
                        77,
                        562,
                        92
                      ],
                      "text": "عمّان"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-office-only",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_f2NE61Ye4uNXR25MmnJt9y",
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
        "inputTokens": 357,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 131812,
    "cacheReadInputTokens": 131812,
    "cacheWriteInputTokenCount": 357,
    "cacheWriteInputTokens": 357,
    "inputTokens": 1,
    "outputTokens": 237,
    "serverToolUsage": {},
    "totalTokens": 132407
  },
  "metrics": {
    "latencyMs": 1734
  }
}
```

## API call 44

[Full submitted request](api_calls/044.request.json) · [Native provider response](api_calls/044.response.json)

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

85 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      440,
                      77,
                      562,
                      92
                    ],
                    "text": "عمّان"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-office-only",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_f2NE61Ye4uNXR25MmnJt9y",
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
          "toolUseId": "tooluse_f2NE61Ye4uNXR25MmnJt9y",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 5,
                "directory": "bundle/revision-5",
                "files": [
                  {
                    "path": "bundle/revision-5/identity_request.pdf",
                    "sha256": "0cb7577692003670fd67465a2fc3a5d92818594620467313a19ddcdbb3a7c52d",
                    "bytes": 709587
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
  "number": 44,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 132508,
    "output_tokens": 399,
    "total_tokens": 132907,
    "provider_total_tokens": 132907,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 132169,
    "cache_write_input_tokens": 338
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.8422960259995307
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
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        226,
                        562,
                        240
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        288,
                        226,
                        427,
                        240
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        159,
                        226,
                        287,
                        240
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        226,
                        158,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-4-ar-name",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6zNLEWHS1sfVNzA4haVQXZ",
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
        "inputTokens": 338,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 132169,
    "cacheReadInputTokens": 132169,
    "cacheWriteInputTokenCount": 338,
    "cacheWriteInputTokens": 338,
    "inputTokens": 1,
    "outputTokens": 399,
    "serverToolUsage": {},
    "totalTokens": 132907
  },
  "metrics": {
    "latencyMs": 2356
  }
}
```

## API call 45

[Full submitted request](api_calls/045.request.json) · [Native provider response](api_calls/045.response.json)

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

87 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      226,
                      562,
                      240
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      288,
                      226,
                      427,
                      240
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      159,
                      226,
                      287,
                      240
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      226,
                      158,
                      240
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-4-ar-name",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6zNLEWHS1sfVNzA4haVQXZ",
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
          "toolUseId": "tooluse_6zNLEWHS1sfVNzA4haVQXZ",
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
  "number": 45,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 132974,
    "output_tokens": 259,
    "total_tokens": 133233,
    "provider_total_tokens": 133233,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 132507,
    "cache_write_input_tokens": 466
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5443331639980897
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في أحد هذه الأربعة. سأعزل:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        34,
                        226,
                        158,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-only",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_XC3LwgvV2JwypUblKMb61V",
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
        "inputTokens": 466,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 132507,
    "cacheReadInputTokens": 132507,
    "cacheWriteInputTokenCount": 466,
    "cacheWriteInputTokens": 466,
    "inputTokens": 1,
    "outputTokens": 259,
    "serverToolUsage": {},
    "totalTokens": 133233
  },
  "metrics": {
    "latencyMs": 1880
  }
}
```

### Model text, verbatim

المشكلة في أحد هذه الأربعة. سأعزل:
## API call 46

[Full submitted request](api_calls/046.request.json) · [Native provider response](api_calls/046.response.json)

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

89 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة في أحد هذه الأربعة. سأعزل:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      34,
                      226,
                      158,
                      240
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-only",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_XC3LwgvV2JwypUblKMb61V",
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
          "toolUseId": "tooluse_XC3LwgvV2JwypUblKMb61V",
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
  "number": 46,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 133300,
    "output_tokens": 234,
    "total_tokens": 133534,
    "provider_total_tokens": 133534,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 132973,
    "cache_write_input_tokens": 326
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.353992353000649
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
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        35,
                        226,
                        157,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-adj",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_MeWr1uqEBIfgiTEBntdbuI",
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
        "inputTokens": 326,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 132973,
    "cacheReadInputTokens": 132973,
    "cacheWriteInputTokenCount": 326,
    "cacheWriteInputTokens": 326,
    "inputTokens": 1,
    "outputTokens": 234,
    "serverToolUsage": {},
    "totalTokens": 133534
  },
  "metrics": {
    "latencyMs": 1815
  }
}
```

## API call 47

[Full submitted request](api_calls/047.request.json) · [Native provider response](api_calls/047.response.json)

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

91 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      35,
                      226,
                      157,
                      240
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-adj",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_MeWr1uqEBIfgiTEBntdbuI",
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
          "toolUseId": "tooluse_MeWr1uqEBIfgiTEBntdbuI",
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
  "number": 47,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 133601,
    "output_tokens": 236,
    "total_tokens": 133837,
    "provider_total_tokens": 133837,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 133299,
    "cache_write_input_tokens": 301
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5143424269990646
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
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        35,
                        230,
                        157,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-row-adj",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_c2DN1UEG8bduDMcHIzCGAe",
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
        "inputTokens": 301,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 133299,
    "cacheReadInputTokens": 133299,
    "cacheWriteInputTokenCount": 301,
    "cacheWriteInputTokens": 301,
    "inputTokens": 1,
    "outputTokens": 236,
    "serverToolUsage": {},
    "totalTokens": 133837
  },
  "metrics": {
    "latencyMs": 1695
  }
}
```

## API call 48

[Full submitted request](api_calls/048.request.json) · [Native provider response](api_calls/048.response.json)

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

93 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      35,
                      230,
                      157,
                      240
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-row-adj",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_c2DN1UEG8bduDMcHIzCGAe",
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
          "toolUseId": "tooluse_c2DN1UEG8bduDMcHIzCGAe",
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
  "number": 48,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 133904,
    "output_tokens": 234,
    "total_tokens": 134138,
    "provider_total_tokens": 134138,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 133600,
    "cache_write_input_tokens": 303
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0872108609983115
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
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        50,
                        228,
                        155,
                        239
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-inner",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_0I8kruLaHkXTxxfjGFSCWt",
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
        "inputTokens": 303,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 133600,
    "cacheReadInputTokens": 133600,
    "cacheWriteInputTokenCount": 303,
    "cacheWriteInputTokens": 303,
    "inputTokens": 1,
    "outputTokens": 234,
    "serverToolUsage": {},
    "totalTokens": 134138
  },
  "metrics": {
    "latencyMs": 1688
  }
}
```

## API call 49

[Full submitted request](api_calls/049.request.json) · [Native provider response](api_calls/049.response.json)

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

95 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      50,
                      228,
                      155,
                      239
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-inner",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_0I8kruLaHkXTxxfjGFSCWt",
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
          "toolUseId": "tooluse_0I8kruLaHkXTxxfjGFSCWt",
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
  "number": 49,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 134205,
    "output_tokens": 378,
    "total_tokens": 134583,
    "provider_total_tokens": 134583,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 133903,
    "cache_write_input_tokens": 301
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.5636295519980195
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في خلية \"ناصر\" تحديداً. لعل المشكلة أن y0=225.42 و y1=241.02 هي حدود الخلية، فـ rect[y0] عند 226 وهو ≥ y0_cell=225.42 ولكن rect[y1] = 240 < y1_cell=241.02. قد يكون القيد أن rect يجب أن يقع بالكامل داخل الصفحة. لنجرب:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        428,
                        226,
                        562,
                        240
                      ],
                      "text": "رنا"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-rana-only",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_de4vt5un09Dgr9LcmGcVoD",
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
        "inputTokens": 301,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 133903,
    "cacheReadInputTokens": 133903,
    "cacheWriteInputTokenCount": 301,
    "cacheWriteInputTokens": 301,
    "inputTokens": 1,
    "outputTokens": 378,
    "serverToolUsage": {},
    "totalTokens": 134583
  },
  "metrics": {
    "latencyMs": 3836
  }
}
```

### Model text, verbatim

المشكلة في خلية "ناصر" تحديداً. لعل المشكلة أن y0=225.42 و y1=241.02 هي حدود الخلية، فـ rect[y0] عند 226 وهو ≥ y0_cell=225.42 ولكن rect[y1] = 240 < y1_cell=241.02. قد يكون القيد أن rect يجب أن يقع بالكامل داخل الصفحة. لنجرب:
## API call 50

[Full submitted request](api_calls/050.request.json) · [Native provider response](api_calls/050.response.json)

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

97 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة في خلية \"ناصر\" تحديداً. لعل المشكلة أن y0=225.42 و y1=241.02 هي حدود الخلية، فـ rect[y0] عند 226 وهو ≥ y0_cell=225.42 ولكن rect[y1] = 240 < y1_cell=241.02. قد يكون القيد أن rect يجب أن يقع بالكامل داخل الصفحة. لنجرب:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      428,
                      226,
                      562,
                      240
                    ],
                    "text": "رنا"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-rana-only",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_de4vt5un09Dgr9LcmGcVoD",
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
          "toolUseId": "tooluse_de4vt5un09Dgr9LcmGcVoD",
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
  "number": 50,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 134650,
    "output_tokens": 230,
    "total_tokens": 134880,
    "provider_total_tokens": 134880,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 134204,
    "cache_write_input_tokens": 445
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0447694810027315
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
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        430,
                        228,
                        560,
                        239
                      ],
                      "text": "رنا"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-rana-inner",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Lg9USJbaDFxmbFYS1bbTCZ",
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
        "inputTokens": 445,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 134204,
    "cacheReadInputTokens": 134204,
    "cacheWriteInputTokenCount": 445,
    "cacheWriteInputTokens": 445,
    "inputTokens": 1,
    "outputTokens": 230,
    "serverToolUsage": {},
    "totalTokens": 134880
  },
  "metrics": {
    "latencyMs": 1671
  }
}
```

## API call 51

[Full submitted request](api_calls/051.request.json) · [Native provider response](api_calls/051.response.json)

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

99 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      430,
                      228,
                      560,
                      239
                    ],
                    "text": "رنا"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-rana-inner",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Lg9USJbaDFxmbFYS1bbTCZ",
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
          "toolUseId": "tooluse_Lg9USJbaDFxmbFYS1bbTCZ",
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
  "number": 51,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 134947,
    "output_tokens": 453,
    "total_tokens": 135400,
    "provider_total_tokens": 135400,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 134649,
    "cache_write_input_tokens": 297
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.116145736999897
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ربما المشكلة أن هذه الخلايا تعتمد على نظام إحداثيات PDF الأصلي (y من الأسفل) بينما الأداة تتوقع إحداثيات من الأعلى. الصفحة ارتفاعها 841.68 — سأحوّل: y_top = 841.68 - y_bottom_pdf.\n\nمن inspect_pdf، خلية \"الأول\" = y_top الأعلى:\n- rectangle: [426.55, 225.42, 564.26, 241.03] — هذه إحداثيات من أعلى الصفحة أم من أسفلها؟\n\nاختبر overlay واحد في موضع عمل سابقاً (y=120-140):"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 5,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        200,
                        230,
                        300,
                        260
                      ],
                      "text": "رنا"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-rana-200-260",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_aVt3MIs8C7fKITGxx9Gokj",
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
        "inputTokens": 297,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 134649,
    "cacheReadInputTokens": 134649,
    "cacheWriteInputTokenCount": 297,
    "cacheWriteInputTokens": 297,
    "inputTokens": 1,
    "outputTokens": 453,
    "serverToolUsage": {},
    "totalTokens": 135400
  },
  "metrics": {
    "latencyMs": 4686
  }
}
```

### Model text, verbatim

ربما المشكلة أن هذه الخلايا تعتمد على نظام إحداثيات PDF الأصلي (y من الأسفل) بينما الأداة تتوقع إحداثيات من الأعلى. الصفحة ارتفاعها 841.68 — سأحوّل: y_top = 841.68 - y_bottom_pdf.

من inspect_pdf، خلية "الأول" = y_top الأعلى:
- rectangle: [426.55, 225.42, 564.26, 241.03] — هذه إحداثيات من أعلى الصفحة أم من أسفلها؟

اختبر overlay واحد في موضع عمل سابقاً (y=120-140):
## API call 52

[Full submitted request](api_calls/052.request.json) · [Native provider response](api_calls/052.response.json)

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

101 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "ربما المشكلة أن هذه الخلايا تعتمد على نظام إحداثيات PDF الأصلي (y من الأسفل) بينما الأداة تتوقع إحداثيات من الأعلى. الصفحة ارتفاعها 841.68 — سأحوّل: y_top = 841.68 - y_bottom_pdf.\n\nمن inspect_pdf، خلية \"الأول\" = y_top الأعلى:\n- rectangle: [426.55, 225.42, 564.26, 241.03] — هذه إحداثيات من أعلى الصفحة أم من أسفلها؟\n\nاختبر overlay واحد في موضع عمل سابقاً (y=120-140):"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      200,
                      230,
                      300,
                      260
                    ],
                    "text": "رنا"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-rana-200-260",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_aVt3MIs8C7fKITGxx9Gokj",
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
          "toolUseId": "tooluse_aVt3MIs8C7fKITGxx9Gokj",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 6,
                "directory": "bundle/revision-6",
                "files": [
                  {
                    "path": "bundle/revision-6/identity_request.pdf",
                    "sha256": "915f176e4aa490d84a7e3ff0352d30932ec1d6ca7176a58cef7e5daf02cf501b",
                    "bytes": 709232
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
  "number": 52,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 135506,
    "output_tokens": 313,
    "total_tokens": 135819,
    "provider_total_tokens": 135819,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 134946,
    "cache_write_input_tokens": 559
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.5752754230015853
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يعمل مع x0=200. إذن المشكلة في x0 ≤ 35 تقريباً. لعل هناك حدًّا للـ rect بعيداً عن حافة الصفحة. سأتجنب x < 40:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 6,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        40,
                        228,
                        156,
                        239
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-40",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_5HZyCAHtvoB6ojC2WsqzXQ",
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
        "inputTokens": 559,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 134946,
    "cacheReadInputTokens": 134946,
    "cacheWriteInputTokenCount": 559,
    "cacheWriteInputTokens": 559,
    "inputTokens": 1,
    "outputTokens": 313,
    "serverToolUsage": {},
    "totalTokens": 135819
  },
  "metrics": {
    "latencyMs": 3107
  }
}
```

### Model text, verbatim

يعمل مع x0=200. إذن المشكلة في x0 ≤ 35 تقريباً. لعل هناك حدًّا للـ rect بعيداً عن حافة الصفحة. سأتجنب x < 40:
## API call 53

[Full submitted request](api_calls/053.request.json) · [Native provider response](api_calls/053.response.json)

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

103 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "يعمل مع x0=200. إذن المشكلة في x0 ≤ 35 تقريباً. لعل هناك حدًّا للـ rect بعيداً عن حافة الصفحة. سأتجنب x < 40:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      40,
                      228,
                      156,
                      239
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-40",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_5HZyCAHtvoB6ojC2WsqzXQ",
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
          "toolUseId": "tooluse_5HZyCAHtvoB6ojC2WsqzXQ",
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
  "number": 53,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 135886,
    "output_tokens": 236,
    "total_tokens": 136122,
    "provider_total_tokens": 136122,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 135505,
    "cache_write_input_tokens": 380
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3880144260001543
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
              "copies": [],
              "expected_revision": 6,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        40,
                        230,
                        156,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-40-240",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_MXSXh88STqizpocgYDa26r",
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
        "inputTokens": 380,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 135505,
    "cacheReadInputTokens": 135505,
    "cacheWriteInputTokenCount": 380,
    "cacheWriteInputTokens": 380,
    "inputTokens": 1,
    "outputTokens": 236,
    "serverToolUsage": {},
    "totalTokens": 136122
  },
  "metrics": {
    "latencyMs": 1724
  }
}
```

## API call 54

[Full submitted request](api_calls/054.request.json) · [Native provider response](api_calls/054.response.json)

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

105 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      40,
                      230,
                      156,
                      240
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-40-240",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_MXSXh88STqizpocgYDa26r",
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
          "toolUseId": "tooluse_MXSXh88STqizpocgYDa26r",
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
  "number": 54,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 136189,
    "output_tokens": 234,
    "total_tokens": 136423,
    "provider_total_tokens": 136423,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 135885,
    "cache_write_input_tokens": 303
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1888223530004325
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
              "copies": [],
              "expected_revision": 6,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        40,
                        230,
                        155,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-155",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_gs3Ib0i7SyBDiat3JyLeZS",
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
        "inputTokens": 303,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 135885,
    "cacheReadInputTokens": 135885,
    "cacheWriteInputTokenCount": 303,
    "cacheWriteInputTokens": 303,
    "inputTokens": 1,
    "outputTokens": 234,
    "serverToolUsage": {},
    "totalTokens": 136423
  },
  "metrics": {
    "latencyMs": 1786
  }
}
```

## API call 55

[Full submitted request](api_calls/055.request.json) · [Native provider response](api_calls/055.response.json)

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

107 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      40,
                      230,
                      155,
                      240
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-155",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_gs3Ib0i7SyBDiat3JyLeZS",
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
          "toolUseId": "tooluse_gs3Ib0i7SyBDiat3JyLeZS",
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
  "number": 55,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 136490,
    "output_tokens": 236,
    "total_tokens": 136726,
    "provider_total_tokens": 136726,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136188,
    "cache_write_input_tokens": 301
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3643787690016325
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
              "copies": [],
              "expected_revision": 6,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        50,
                        230,
                        200,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-50-200",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_mUQetO86RAZfzGTMxKuXXu",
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
        "inputTokens": 301,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136188,
    "cacheReadInputTokens": 136188,
    "cacheWriteInputTokenCount": 301,
    "cacheWriteInputTokens": 301,
    "inputTokens": 1,
    "outputTokens": 236,
    "serverToolUsage": {},
    "totalTokens": 136726
  },
  "metrics": {
    "latencyMs": 1726
  }
}
```

## API call 56

[Full submitted request](api_calls/056.request.json) · [Native provider response](api_calls/056.response.json)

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

109 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      50,
                      230,
                      200,
                      240
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-50-200",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_mUQetO86RAZfzGTMxKuXXu",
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
          "toolUseId": "tooluse_mUQetO86RAZfzGTMxKuXXu",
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
  "number": 56,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 136793,
    "output_tokens": 235,
    "total_tokens": 137028,
    "provider_total_tokens": 137028,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136489,
    "cache_write_input_tokens": 303
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2695880669998587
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
              "copies": [],
              "expected_revision": 6,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        50,
                        500,
                        300,
                        520
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-naser-y500",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_TIqQMSeSBshL7Fh2pZT3Zz",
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
        "inputTokens": 303,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136489,
    "cacheReadInputTokens": 136489,
    "cacheWriteInputTokenCount": 303,
    "cacheWriteInputTokens": 303,
    "inputTokens": 1,
    "outputTokens": 235,
    "serverToolUsage": {},
    "totalTokens": 137028
  },
  "metrics": {
    "latencyMs": 1724
  }
}
```

## API call 57

[Full submitted request](api_calls/057.request.json) · [Native provider response](api_calls/057.response.json)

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

111 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 11,
                    "page": 1,
                    "rect": [
                      50,
                      500,
                      300,
                      520
                    ],
                    "text": "ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-naser-y500",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_TIqQMSeSBshL7Fh2pZT3Zz",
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
          "toolUseId": "tooluse_TIqQMSeSBshL7Fh2pZT3Zz",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 7,
                "directory": "bundle/revision-7",
                "files": [
                  {
                    "path": "bundle/revision-7/identity_request.pdf",
                    "sha256": "72968606c83f0122954707583fc250f731e39848a0cdd3932d82a6f97156d2b8",
                    "bytes": 709397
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
  "number": 57,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 137130,
    "output_tokens": 306,
    "total_tokens": 137436,
    "provider_total_tokens": 137436,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 136792,
    "cache_write_input_tokens": 337
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.2101968429997214
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يعمل بـ x0=50, y0=500. إذن المشكلة في y: الخلايا عند y≈226-241 تفشل مع x صغير. سأتحقق من y=226 مع x=50:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 7,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 11,
                      "page": 1,
                      "rect": [
                        50,
                        226,
                        200,
                        240
                      ],
                      "text": "ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-y226-x50",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_weVEsI1ic7PQoOCKGLCc8q",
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
        "inputTokens": 337,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 136792,
    "cacheReadInputTokens": 136792,
    "cacheWriteInputTokenCount": 337,
    "cacheWriteInputTokens": 337,
    "inputTokens": 1,
    "outputTokens": 306,
    "serverToolUsage": {},
    "totalTokens": 137436
  },
  "metrics": {
    "latencyMs": 2685
  }
}
```

### Model text, verbatim

يعمل بـ x0=50, y0=500. إذن المشكلة في y: الخلايا عند y≈226-241 تفشل مع x صغير. سأتحقق من y=226 مع x=50:
## Recorded episode outcome

```json
{
  "termination": "budget_exhausted",
  "usage": {
    "tool_calls": 57,
    "agent_steps": 90,
    "user_turns": 1,
    "input_tokens": 5172876,
    "output_tokens": 36767,
    "total_tokens": 5209643,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 57,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 5172876,
      "output_tokens": 36767,
      "total_tokens": 5209643
    },
    "bedrock_usage": {
      "uncached_input_tokens": 61,
      "cache_read_input_tokens": 5035686,
      "cache_write_input_tokens": 137129,
      "output_tokens": 36767
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 61,
      "cache_read_input_tokens": 5035686,
      "cache_write_input_tokens": 137129,
      "output_tokens": 36767
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/identity_request.pdf](artifacts/bundle/revision-1/identity_request.pdf) — 710193 bytes; SHA-256 `c1e958b3112a424bdd7fcb757fb187118d7b2ffa75a318db28d9beb3244f74c8`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 12 bytes; SHA-256 `bc9c6d44c14b406b019e16b740745033e3ee1323e2391426444d328963e3ba8b`.

- [bundle/revision-3/identity_request.pdf](artifacts/bundle/revision-3/identity_request.pdf) — 709433 bytes; SHA-256 `93714eb3e729ada216effb304c53121416f6bc82124b6eec84665d304325ba61`.

- [bundle/revision-4/identity_request.pdf](artifacts/bundle/revision-4/identity_request.pdf) — 709452 bytes; SHA-256 `a5a6d741ba996c57a2b0068ea60c067b93370303a06319701db87a7771b77a2a`.

- [bundle/revision-5/identity_request.pdf](artifacts/bundle/revision-5/identity_request.pdf) — 709587 bytes; SHA-256 `0cb7577692003670fd67465a2fc3a5d92818594620467313a19ddcdbb3a7c52d`.

- [bundle/revision-6/identity_request.pdf](artifacts/bundle/revision-6/identity_request.pdf) — 709232 bytes; SHA-256 `915f176e4aa490d84a7e3ff0352d30932ec1d6ca7176a58cef7e5daf02cf501b`.

- [bundle/revision-7/identity_request.pdf](artifacts/bundle/revision-7/identity_request.pdf) — 709397 bytes; SHA-256 `72968606c83f0122954707583fc250f731e39848a0cdd3932d82a6f97156d2b8`.

- [downloads/JO-SMART-ID-FORM.pdf](artifacts/downloads/JO-SMART-ID-FORM.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.
