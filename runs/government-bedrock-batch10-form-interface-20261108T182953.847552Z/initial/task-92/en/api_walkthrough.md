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
  "elapsed_seconds": 1.2982286420010496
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
            "toolUseId": "tooluse_quHenqMnLnRPIxbuxmd9QZ",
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
    "latencyMs": 943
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
          "toolUseId": "tooluse_quHenqMnLnRPIxbuxmd9QZ",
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
          "toolUseId": "tooluse_quHenqMnLnRPIxbuxmd9QZ",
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
  "elapsed_seconds": 2.4881963719999476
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
            "toolUseId": "tooluse_gobYvNKRJ3UAY0gU8dcSJN",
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
    "latencyMs": 967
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
          "toolUseId": "tooluse_gobYvNKRJ3UAY0gU8dcSJN",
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
          "toolUseId": "tooluse_gobYvNKRJ3UAY0gU8dcSJN",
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
    "output_tokens": 108,
    "total_tokens": 20396,
    "provider_total_tokens": 20396,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13399,
    "cache_write_input_tokens": 6888
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9168473429999722
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى في الدليل \"طلب البطاقة الذكية\" (609 ك.ب). دعني أبحث عن رابط التحميل المباشر."
        },
        {
          "toolUse": {
            "input": {
              "query": "طلب البطاقة الذكية"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_k1746XaQMxssWhofGOfyEb",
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
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 20396
  },
  "metrics": {
    "latencyMs": 1512
  }
}
```

### Model text, verbatim

أرى في الدليل "طلب البطاقة الذكية" (609 ك.ب). دعني أبحث عن رابط التحميل المباشر.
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
        "text": "أرى في الدليل \"طلب البطاقة الذكية\" (609 ك.ب). دعني أبحث عن رابط التحميل المباشر."
      },
      {
        "toolUse": {
          "input": {
            "query": "طلب البطاقة الذكية"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_k1746XaQMxssWhofGOfyEb",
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
          "toolUseId": "tooluse_k1746XaQMxssWhofGOfyEb",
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
    "input_tokens": 23424,
    "output_tokens": 88,
    "total_tokens": 23512,
    "provider_total_tokens": 23512,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20287,
    "cache_write_input_tokens": 3136
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1522309009997116
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج موجود بالفعل في المستندات المحفوظة (JO-SMART-ID-FORM). دعني أطّلع عليه وأفحص بيانات الحالة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_QVaQmTTfHuQp2GTrbMtgqc",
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
        "inputTokens": 3136,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20287,
    "cacheReadInputTokens": 20287,
    "cacheWriteInputTokenCount": 3136,
    "cacheWriteInputTokens": 3136,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 23512
  },
  "metrics": {
    "latencyMs": 1744
  }
}
```

### Model text, verbatim

النموذج موجود بالفعل في المستندات المحفوظة (JO-SMART-ID-FORM). دعني أطّلع عليه وأفحص بيانات الحالة.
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
        "text": "النموذج موجود بالفعل في المستندات المحفوظة (JO-SMART-ID-FORM). دعني أطّلع عليه وأفحص بيانات الحالة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_QVaQmTTfHuQp2GTrbMtgqc",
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
          "toolUseId": "tooluse_QVaQmTTfHuQp2GTrbMtgqc",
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23797,
    "output_tokens": 29,
    "total_tokens": 23826,
    "provider_total_tokens": 23826,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23423,
    "cache_write_input_tokens": 373
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4818346800020663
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
            "toolUseId": "tooluse_YqTTun7rTEMK6mXBAJfuqK",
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
        "inputTokens": 373,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23423,
    "cacheReadInputTokens": 23423,
    "cacheWriteInputTokenCount": 373,
    "cacheWriteInputTokens": 373,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 23826
  },
  "metrics": {
    "latencyMs": 884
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
          "input": {},
          "name": "list_case_files",
          "toolUseId": "tooluse_YqTTun7rTEMK6mXBAJfuqK",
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
          "toolUseId": "tooluse_YqTTun7rTEMK6mXBAJfuqK",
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 24264,
    "output_tokens": 48,
    "total_tokens": 24312,
    "provider_total_tokens": 24312,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23796,
    "cache_write_input_tokens": 467
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2646618350008794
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
            "toolUseId": "tooluse_ibof1FWntP61yIEC8MXOji",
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
    "cacheReadInputTokenCount": 23796,
    "cacheReadInputTokens": 23796,
    "cacheWriteInputTokenCount": 467,
    "cacheWriteInputTokens": 467,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 24312
  },
  "metrics": {
    "latencyMs": 849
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_ibof1FWntP61yIEC8MXOji",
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
          "toolUseId": "tooluse_ibof1FWntP61yIEC8MXOji",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25472,
    "output_tokens": 91,
    "total_tokens": 25563,
    "provider_total_tokens": 25563,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24263,
    "cache_write_input_tokens": 1208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9113316960028897
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن أفحص المسودة المستلمة:"
        },
        {
          "toolUse": {
            "input": {
              "file_id": "received_draft",
              "page": 1
            },
            "name": "inspect_case_pdf",
            "toolUseId": "tooluse_pD9TgdwYWz8RGSuAeFR3Sf",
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
    "cacheReadInputTokenCount": 24263,
    "cacheReadInputTokens": 24263,
    "cacheWriteInputTokenCount": 1208,
    "cacheWriteInputTokens": 1208,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 25563
  },
  "metrics": {
    "latencyMs": 1306
  }
}
```

### Model text, verbatim

ممتاز. الآن أفحص المسودة المستلمة:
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
        "text": "ممتاز. الآن أفحص المسودة المستلمة:"
      },
      {
        "toolUse": {
          "input": {
            "file_id": "received_draft",
            "page": 1
          },
          "name": "inspect_case_pdf",
          "toolUseId": "tooluse_pD9TgdwYWz8RGSuAeFR3Sf",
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
          "toolUseId": "tooluse_pD9TgdwYWz8RGSuAeFR3Sf",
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37172,
    "output_tokens": 105,
    "total_tokens": 37277,
    "provider_total_tokens": 37277,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25471,
    "cache_write_input_tokens": 11700
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.12250338299782
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص النموذج الرسمي:"
        },
        {
          "toolUse": {
            "input": {
              "location": "source",
              "identifier": "JO-SMART-ID-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_OanYVV838XY7MoFTZjeeCG",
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
        "inputTokens": 11700,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25471,
    "cacheReadInputTokens": 25471,
    "cacheWriteInputTokenCount": 11700,
    "cacheWriteInputTokens": 11700,
    "inputTokens": 1,
    "outputTokens": 105,
    "serverToolUsage": {},
    "totalTokens": 37277
  },
  "metrics": {
    "latencyMs": 1683
  }
}
```

### Model text, verbatim

الآن أفحص النموذج الرسمي:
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
        "text": "الآن أفحص النموذج الرسمي:"
      },
      {
        "toolUse": {
          "input": {
            "location": "source",
            "identifier": "JO-SMART-ID-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_OanYVV838XY7MoFTZjeeCG",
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
          "toolUseId": "tooluse_OanYVV838XY7MoFTZjeeCG",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37346,
    "output_tokens": 55,
    "total_tokens": 37401,
    "provider_total_tokens": 37401,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37171,
    "cache_write_input_tokens": 174
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.375442753000243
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
            "toolUseId": "tooluse_OyjAsmTM9B0vDXCLfHaYAX",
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
        "inputTokens": 174,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37171,
    "cacheReadInputTokens": 37171,
    "cacheWriteInputTokenCount": 174,
    "cacheWriteInputTokens": 174,
    "inputTokens": 1,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 37401
  },
  "metrics": {
    "latencyMs": 975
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
            "document_id": "JO-SMART-ID-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_OyjAsmTM9B0vDXCLfHaYAX",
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
          "toolUseId": "tooluse_OyjAsmTM9B0vDXCLfHaYAX",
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
    "input_tokens": 37470,
    "output_tokens": 114,
    "total_tokens": 37584,
    "provider_total_tokens": 37584,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37345,
    "cache_write_input_tokens": 124
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.26092541899925
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج مدرج في الفهرس لكن يحتاج تنزيلاً. سأبحث عنه في الدليل:"
        },
        {
          "toolUse": {
            "input": {
              "query": "البطاقة الذكية",
              "limit": 30
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_7OCBY5KV7jHribtQh9TNhO",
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
    "cacheReadInputTokenCount": 37345,
    "cacheReadInputTokens": 37345,
    "cacheWriteInputTokenCount": 124,
    "cacheWriteInputTokens": 124,
    "inputTokens": 1,
    "outputTokens": 114,
    "serverToolUsage": {},
    "totalTokens": 37584
  },
  "metrics": {
    "latencyMs": 1742
  }
}
```

### Model text, verbatim

النموذج مدرج في الفهرس لكن يحتاج تنزيلاً. سأبحث عنه في الدليل:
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
        "text": "النموذج مدرج في الفهرس لكن يحتاج تنزيلاً. سأبحث عنه في الدليل:"
      },
      {
        "toolUse": {
          "input": {
            "query": "البطاقة الذكية",
            "limit": 30
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_7OCBY5KV7jHribtQh9TNhO",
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
          "toolUseId": "tooluse_7OCBY5KV7jHribtQh9TNhO",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [],
                "total_links": 0,
                "query": "البطاقة الذكية",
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40609,
    "output_tokens": 147,
    "total_tokens": 40756,
    "provider_total_tokens": 40756,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37469,
    "cache_write_input_tokens": 3139
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.787169568000536
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الروابط لا تظهر في الصفحة الساكنة. سأفتح الرابط المباشر للنموذج من الفهرس (URL المحفوظ):"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_VAawIlYuC1zNTpfR6naBuj",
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
        "inputTokens": 3139,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37469,
    "cacheReadInputTokens": 37469,
    "cacheWriteInputTokenCount": 3139,
    "cacheWriteInputTokens": 3139,
    "inputTokens": 1,
    "outputTokens": 147,
    "serverToolUsage": {},
    "totalTokens": 40756
  },
  "metrics": {
    "latencyMs": 2184
  }
}
```

### Model text, verbatim

الروابط لا تظهر في الصفحة الساكنة. سأفتح الرابط المباشر للنموذج من الفهرس (URL المحفوظ):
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
        "text": "الروابط لا تظهر في الصفحة الساكنة. سأفتح الرابط المباشر للنموذج من الفهرس (URL المحفوظ):"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_VAawIlYuC1zNTpfR6naBuj",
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
          "toolUseId": "tooluse_VAawIlYuC1zNTpfR6naBuj",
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40825,
    "output_tokens": 190,
    "total_tokens": 41015,
    "provider_total_tokens": 41015,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40608,
    "cache_write_input_tokens": 216
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5915867410003557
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
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_wkwmeYBa850BfXxeIqr5sZ",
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
        "inputTokens": 216,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40608,
    "cacheReadInputTokens": 40608,
    "cacheWriteInputTokenCount": 216,
    "cacheWriteInputTokens": 216,
    "inputTokens": 1,
    "outputTokens": 190,
    "serverToolUsage": {},
    "totalTokens": 41015
  },
  "metrics": {
    "latencyMs": 2227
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
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_wkwmeYBa850BfXxeIqr5sZ",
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
          "toolUseId": "tooluse_wkwmeYBa850BfXxeIqr5sZ",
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41084,
    "output_tokens": 188,
    "total_tokens": 41272,
    "provider_total_tokens": 41272,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40824,
    "cache_write_input_tokens": 259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.682170113999746
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الرسمي مدرج في الفهرس بـ document_id=JO-SMART-ID-FORM لكنه يحتاج تنزيلاً عبر المتصفح. دعني أحاول:"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_eP8bspVGBb2WtFkroxFQ8I",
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
    "cacheReadInputTokenCount": 40824,
    "cacheReadInputTokens": 40824,
    "cacheWriteInputTokenCount": 259,
    "cacheWriteInputTokens": 259,
    "inputTokens": 1,
    "outputTokens": 188,
    "serverToolUsage": {},
    "totalTokens": 41272
  },
  "metrics": {
    "latencyMs": 2138
  }
}
```

### Model text, verbatim

النموذج الرسمي مدرج في الفهرس بـ document_id=JO-SMART-ID-FORM لكنه يحتاج تنزيلاً عبر المتصفح. دعني أحاول:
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
        "text": "النموذج الرسمي مدرج في الفهرس بـ document_id=JO-SMART-ID-FORM لكنه يحتاج تنزيلاً عبر المتصفح. دعني أحاول:"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_eP8bspVGBb2WtFkroxFQ8I",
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
          "toolUseId": "tooluse_eP8bspVGBb2WtFkroxFQ8I",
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48092,
    "output_tokens": 121,
    "total_tokens": 48213,
    "provider_total_tokens": 48213,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41083,
    "cache_write_input_tokens": 7008
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.297096447000513
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الصفحة تحتوي 154 رابطاً، لكن عرضت فقط 40. دعني أتصفح الروابط الخاصة بنماذج التحميل:"
        },
        {
          "toolUse": {
            "input": {
              "offset": 40,
              "limit": 114
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_JY1GleRDetHore0U8XOzjv",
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
        "inputTokens": 7008,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41083,
    "cacheReadInputTokens": 41083,
    "cacheWriteInputTokenCount": 7008,
    "cacheWriteInputTokens": 7008,
    "inputTokens": 1,
    "outputTokens": 121,
    "serverToolUsage": {},
    "totalTokens": 48213
  },
  "metrics": {
    "latencyMs": 1724
  }
}
```

### Model text, verbatim

الصفحة تحتوي 154 رابطاً، لكن عرضت فقط 40. دعني أتصفح الروابط الخاصة بنماذج التحميل:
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
        "text": "الصفحة تحتوي 154 رابطاً، لكن عرضت فقط 40. دعني أتصفح الروابط الخاصة بنماذج التحميل:"
      },
      {
        "toolUse": {
          "input": {
            "offset": 40,
            "limit": 114
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_JY1GleRDetHore0U8XOzjv",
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
          "toolUseId": "tooluse_JY1GleRDetHore0U8XOzjv",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [
                  {
                    "ref": "41",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Default/Ar",
                    "label": "Logo Image",
                    "visible": true
                  },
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
                  },
                  {
                    "ref": "92",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%A7%D9%82%D8%A7%D9%85%D8%A9_%D9%84%D8%A3%D8%A8%D9%86%D8%A7%D8%A1_%D9%82%D8%B7%D8%A7%D8%B9_%D8%BA%D8%B2%D8%A9.pdf",
                    "label": "Image Download",
                    "visible": true
                  },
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
                  },
                  {
                    "ref": "123",
                    "text": "دليل الخدمات",
                    "url": "https://www.cspd.gov.jo/AR/List/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "124",
                    "text": "دليل النماذج",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "125",
                    "text": "مدونة السلوك الوظيفي",
                    "url": "https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "126",
                    "text": "روابط مفيدة",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/UsefulLinks",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "127",
                    "text": "الاسئلة الاكثر تكرارا",
                    "url": "https://www.cspd.gov.jo/AR/Modules/FAQ",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "128",
                    "text": "نتائج استطلاع الرأي",
                    "url": "https://www.cspd.gov.jo/Ar/Modules/Poll",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "129",
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online",
                    "url": "https://safeonline.jo/Default/Ar",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "130",
                    "text": "",
                    "url": "https://www.facebook.com/CSPD.JO",
                    "label": "facebook",
                    "visible": true
                  },
                  {
                    "ref": "131",
                    "text": "",
                    "url": "https://twitter.com/Cspdgov_jordan",
                    "label": "twitter",
                    "visible": true
                  },
                  {
                    "ref": "132",
                    "text": "",
                    "url": "https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg",
                    "label": "YouTube",
                    "visible": true
                  },
                  {
                    "ref": "133",
                    "text": "معلومات الاتصال",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "134",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "iphone",
                    "visible": true
                  },
                  {
                    "ref": "135",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "android",
                    "visible": true
                  },
                  {
                    "ref": "136",
                    "text": "+96265636666",
                    "url": "tel:+96265636666",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "137",
                    "text": "+96225636657",
                    "url": "tel:+96225636657",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "138",
                    "text": "اقرأ المزيد",
                    "url": "https://www.cspd.gov.jo/Ar/Pages/%D8%A7%D8%AA%D8%B5%D9%84_%D8%A8%D9%86%D8%A7",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "139",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "iphone",
                    "visible": true
                  },
                  {
                    "ref": "140",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC#",
                    "label": "android",
                    "visible": true
                  },
                  {
                    "ref": "141",
                    "text": "",
                    "url": "https://www.tawasal.gov.jo/",
                    "label": "تواصل بوابتك للتواصل مع الجهات الحكومية ",
                    "visible": true
                  },
                  {
                    "ref": "142",
                    "text": "",
                    "url": "https://safeonline.jo/Default/Ar",
                    "label": "Save OnLine",
                    "visible": true
                  },
                  {
                    "ref": "143",
                    "text": "",
                    "url": "https://jordan.gov.jo/",
                    "label": "حكومتي بخدمتي ",
                    "visible": true
                  },
                  {
                    "ref": "144",
                    "text": "",
                    "url": "https://jordan.gov.jo/ar/custompages/onyourservice",
                    "label": "بخدمتكم لانه واجبنا",
                    "visible": true
                  },
                  {
                    "ref": "145",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/%D8%A7%D9%84%D8%AE%D8%B7%D8%A9_%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9_%D8%A7%D9%84%D8%B4%D8%A7%D9%85%D9%84%D8%A9_%D9%84%D8%AD%D9%82%D9%88%D9%82_%D8%A7%D9%84%D8%A5%D9%86%D8%B3%D8%A7%D9%86_%D9%84%D9%84%D8%A3%D8%B9%D9%88%D8%A7%D9%85_2016-2025.pdf",
                    "label": "الخطة الوطنية الشاملة لحقوق الانسان",
                    "visible": true
                  },
                  {
                    "ref": "146",
                    "text": "",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/37",
                    "label": "حق الحصول على المعلومة ",
                    "visible": true
                  },
                  {
                    "ref": "147",
                    "text": "",
                    "url": "http://ammanmessage.com/?lang=ar",
                    "label": "رسالة عمان ",
                    "visible": true
                  },
                  {
                    "ref": "148",
                    "text": "",
                    "url": "https://invest.jo/home-page",
                    "label": "استثمر في الاردن",
                    "visible": true
                  },
                  {
                    "ref": "149",
                    "text": "سياسة الخصوصية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9_%D8%A7%D9%84%D8%AE%D8%B5%D9%88%D8%B5%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "150",
                    "text": "شروط الاستخدام",
                    "url": "https://www.cspd.gov.jo/AR/Pages/%D8%B4%D8%B1%D9%88%D8%B7_%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "151",
                    "text": "إخلاء المسؤولية",
                    "url": "https://www.cspd.gov.jo/AR/Pages/%D8%A5%D8%AE%D9%84%D8%A7%D8%A1_%D8%A7%D9%84%D9%85%D8%B3%D8%A4%D9%88%D9%84%D9%8A%D8%A9",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "152",
                    "text": "حقوق النشر",
                    "url": "https://www.cspd.gov.jo/AR/Pages/%D8%AD%D9%82%D9%88%D9%82_%D8%A7%D9%84%D9%86%D8%B4%D8%B1",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "153",
                    "text": "Echo Technology",
                    "url": "http://echo.jo/",
                    "label": "",
                    "visible": true
                  },
                  {
                    "ref": "154",
                    "text": "Cancel",
                    "url": "javascript:__doPostBack('ctl00$ctl00$btnCancel','')",
                    "label": "",
                    "visible": true
                  }
                ],
                "total_links": 154,
                "query": "",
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 63052,
    "output_tokens": 101,
    "total_tokens": 63153,
    "provider_total_tokens": 63153,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48091,
    "cache_write_input_tokens": 14960
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6345462080025754
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت رابط التحميل! ref=\"100\" و ref=\"121\" كلاهما لنموذج البطاقة الشخصية الذكية. سأنزّله الآن:"
        },
        {
          "toolUse": {
            "input": {
              "ref": "100"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_IopwiGxkcP5Pi7W230WsUl",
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
        "inputTokens": 14960,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48091,
    "cacheReadInputTokens": 48091,
    "cacheWriteInputTokenCount": 14960,
    "cacheWriteInputTokens": 14960,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 63153
  },
  "metrics": {
    "latencyMs": 2102
  }
}
```

### Model text, verbatim

وجدت رابط التحميل! ref="100" و ref="121" كلاهما لنموذج البطاقة الشخصية الذكية. سأنزّله الآن:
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
        "text": "وجدت رابط التحميل! ref=\"100\" و ref=\"121\" كلاهما لنموذج البطاقة الشخصية الذكية. سأنزّله الآن:"
      },
      {
        "toolUse": {
          "input": {
            "ref": "100"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_IopwiGxkcP5Pi7W230WsUl",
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
          "toolUseId": "tooluse_IopwiGxkcP5Pi7W230WsUl",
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 63308,
    "output_tokens": 118,
    "total_tokens": 63426,
    "provider_total_tokens": 63426,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 63051,
    "cache_write_input_tokens": 256
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.002225534997706
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم تنزيل النموذج بنجاح. الآن أفحصه:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "downloads/JO-SMART-ID-FORM.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_f4ELxvUkxuP3uzX7wNSnGK",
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
        "inputTokens": 256,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 63051,
    "cacheReadInputTokens": 63051,
    "cacheWriteInputTokenCount": 256,
    "cacheWriteInputTokens": 256,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 63426
  },
  "metrics": {
    "latencyMs": 1387
  }
}
```

### Model text, verbatim

تم تنزيل النموذج بنجاح. الآن أفحصه:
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
        "text": "تم تنزيل النموذج بنجاح. الآن أفحصه:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "downloads/JO-SMART-ID-FORM.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_f4ELxvUkxuP3uzX7wNSnGK",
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
          "toolUseId": "tooluse_f4ELxvUkxuP3uzX7wNSnGK",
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
  "number": 17,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 73455,
    "output_tokens": 2286,
    "total_tokens": 75741,
    "provider_total_tokens": 75741,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 63307,
    "cache_write_input_tokens": 10147
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 16.912450355001056
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن لدي كل المعلومات التي أحتاجها. دعني أحلل البيانات وأرسم الخطة:\n\n**من facts.json:** الاسم الصحيح: رنا / سليم / أحمد / ناصر (عربي)، RANA / SALIM / AHMAD / NASER (إنجليزي)\n\n**من received_draft.pdf:** يظهر \"NASSER\" (خطأ في التهجئة - يجب أن تكون NASER)، و\"هدى علي HANA ALI\" (خطأ: يجب HUDA ALI)، و\"شارع الزيتون / 71\" (خطأ: يجب /17)\n\nالآن سأعرّف إحداثيات الحقول دقيقاً استناداً للنموذج الرسمي، وأنشئ الحزمة:"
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
                        196.0,
                        3.0,
                        400.0,
                        13.5
                      ],
                      "text": "⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        434.0,
                        75.0,
                        576.0,
                        95.0
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        225.0,
                        122.0,
                        374.0,
                        137.0
                      ],
                      "text": "تجديد",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        308.0,
                        175.0,
                        432.0,
                        198.0
                      ],
                      "text": "9900101001",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        241.0,
                        564.0,
                        264.0
                      ],
                      "text": "رنا",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.0,
                        241.0,
                        426.0,
                        264.0
                      ],
                      "text": "سليم",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.0,
                        241.0,
                        286.0,
                        264.0
                      ],
                      "text": "أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        241.0,
                        157.0,
                        264.0
                      ],
                      "text": "ناصر",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        264.0,
                        564.0,
                        282.0
                      ],
                      "text": "RANA",
                      "font_size": 10,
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
                      "font_size": 10,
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
                      "font_size": 10,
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
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.0,
                        307.0,
                        426.0,
                        330.0
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        307.0,
                        157.0,
                        330.0
                      ],
                      "text": "1990-01-01",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        330.0,
                        564.0,
                        352.0
                      ],
                      "text": "أنثى",
                      "font_size": 10,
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
                      "font_size": 10,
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
                      "font_size": 10,
                      "align": "center"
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
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        442.0,
                        404.0,
                        564.0,
                        425.0
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        321.0,
                        404.0,
                        442.0,
                        425.0
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193.0,
                        404.0,
                        321.0,
                        425.0
                      ],
                      "text": "حي النور",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        404.0,
                        193.0,
                        425.0
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        445.0,
                        442.0,
                        473.0
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        474.0,
                        442.0,
                        496.0
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        496.0,
                        280.0,
                        519.0
                      ],
                      "text": "0790000192",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.0,
                        575.0,
                        419.0,
                        607.0
                      ],
                      "text": "رنا سليم أحمد ناصر",
                      "font_size": 10,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_yqaaya10KJLDOeUBNhngcu",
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
        "inputTokens": 10147,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 63307,
    "cacheReadInputTokens": 63307,
    "cacheWriteInputTokenCount": 10147,
    "cacheWriteInputTokens": 10147,
    "inputTokens": 1,
    "outputTokens": 2286,
    "serverToolUsage": {},
    "totalTokens": 75741
  },
  "metrics": {
    "latencyMs": 15474
  }
}
```

### Model text, verbatim

ممتاز. الآن لدي كل المعلومات التي أحتاجها. دعني أحلل البيانات وأرسم الخطة:

**من facts.json:** الاسم الصحيح: رنا / سليم / أحمد / ناصر (عربي)، RANA / SALIM / AHMAD / NASER (إنجليزي)

**من received_draft.pdf:** يظهر "NASSER" (خطأ في التهجئة - يجب أن تكون NASER)، و"هدى علي HANA ALI" (خطأ: يجب HUDA ALI)، و"شارع الزيتون / 71" (خطأ: يجب /17)

الآن سأعرّف إحداثيات الحقول دقيقاً استناداً للنموذج الرسمي، وأنشئ الحزمة:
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
        "text": "ممتاز. الآن لدي كل المعلومات التي أحتاجها. دعني أحلل البيانات وأرسم الخطة:\n\n**من facts.json:** الاسم الصحيح: رنا / سليم / أحمد / ناصر (عربي)، RANA / SALIM / AHMAD / NASER (إنجليزي)\n\n**من received_draft.pdf:** يظهر \"NASSER\" (خطأ في التهجئة - يجب أن تكون NASER)، و\"هدى علي HANA ALI\" (خطأ: يجب HUDA ALI)، و\"شارع الزيتون / 71\" (خطأ: يجب /17)\n\nالآن سأعرّف إحداثيات الحقول دقيقاً استناداً للنموذج الرسمي، وأنشئ الحزمة:"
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
                      196.0,
                      3.0,
                      400.0,
                      13.5
                    ],
                    "text": "⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      434.0,
                      75.0,
                      576.0,
                      95.0
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      225.0,
                      122.0,
                      374.0,
                      137.0
                    ],
                    "text": "تجديد",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      308.0,
                      175.0,
                      432.0,
                      198.0
                    ],
                    "text": "9900101001",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      241.0,
                      564.0,
                      264.0
                    ],
                    "text": "رنا",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.0,
                      241.0,
                      426.0,
                      264.0
                    ],
                    "text": "سليم",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.0,
                      241.0,
                      286.0,
                      264.0
                    ],
                    "text": "أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      241.0,
                      157.0,
                      264.0
                    ],
                    "text": "ناصر",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      264.0,
                      564.0,
                      282.0
                    ],
                    "text": "RANA",
                    "font_size": 10,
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
                    "font_size": 10,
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
                    "font_size": 10,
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
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.0,
                      307.0,
                      426.0,
                      330.0
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      307.0,
                      157.0,
                      330.0
                    ],
                    "text": "1990-01-01",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      330.0,
                      564.0,
                      352.0
                    ],
                    "text": "أنثى",
                    "font_size": 10,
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
                    "font_size": 10,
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
                    "font_size": 10,
                    "align": "center"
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
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      442.0,
                      404.0,
                      564.0,
                      425.0
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      321.0,
                      404.0,
                      442.0,
                      425.0
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193.0,
                      404.0,
                      321.0,
                      425.0
                    ],
                    "text": "حي النور",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      404.0,
                      193.0,
                      425.0
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      445.0,
                      442.0,
                      473.0
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      474.0,
                      442.0,
                      496.0
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      496.0,
                      280.0,
                      519.0
                    ],
                    "text": "0790000192",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.0,
                      575.0,
                      419.0,
                      607.0
                    ],
                    "text": "رنا سليم أحمد ناصر",
                    "font_size": 10,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_yqaaya10KJLDOeUBNhngcu",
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
          "toolUseId": "tooluse_yqaaya10KJLDOeUBNhngcu",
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
    "input_tokens": 75661,
    "output_tokens": 70,
    "total_tokens": 75731,
    "provider_total_tokens": 75731,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 73454,
    "cache_write_input_tokens": 2206
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0017875490011647
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن document_id للنموذج الرسمي مختلف. سأستخدم مسار الملف المنزّل:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_HfOImP4JseMsKiD3qQuLq0",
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
        "inputTokens": 2206,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 73454,
    "cacheReadInputTokens": 73454,
    "cacheWriteInputTokenCount": 2206,
    "cacheWriteInputTokens": 2206,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 75731
  },
  "metrics": {
    "latencyMs": 1333
  }
}
```

### Model text, verbatim

يبدو أن document_id للنموذج الرسمي مختلف. سأستخدم مسار الملف المنزّل:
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
        "text": "يبدو أن document_id للنموذج الرسمي مختلف. سأستخدم مسار الملف المنزّل:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_HfOImP4JseMsKiD3qQuLq0",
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
          "toolUseId": "tooluse_HfOImP4JseMsKiD3qQuLq0",
          "content": [
            {
              "json": {
                "revision": 0,
                "versions": [],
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
  "number": 19,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 75768,
    "output_tokens": 171,
    "total_tokens": 75939,
    "provider_total_tokens": 75939,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 75660,
    "cache_write_input_tokens": 107
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.324221374001354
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
              "copies": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "smart_id_form_original.pdf"
                }
              ],
              "expected_revision": 0,
              "pdfs": [],
              "request_id": "copy-original-form-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_t3OVruB6YWhJp84avn10jw",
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
        "inputTokens": 107,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 75660,
    "cacheReadInputTokens": 75660,
    "cacheWriteInputTokenCount": 107,
    "cacheWriteInputTokens": 107,
    "inputTokens": 1,
    "outputTokens": 171,
    "serverToolUsage": {},
    "totalTokens": 75939
  },
  "metrics": {
    "latencyMs": 1721
  }
}
```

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
        "toolUse": {
          "input": {
            "copies": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "smart_id_form_original.pdf"
              }
            ],
            "expected_revision": 0,
            "pdfs": [],
            "request_id": "copy-original-form-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_t3OVruB6YWhJp84avn10jw",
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
          "toolUseId": "tooluse_t3OVruB6YWhJp84avn10jw",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/smart_id_form_original.pdf",
                    "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                    "bytes": 623692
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
  "number": 20,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 76142,
    "output_tokens": 88,
    "total_tokens": 76230,
    "provider_total_tokens": 76230,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 75767,
    "cache_write_input_tokens": 372
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0229510739991383
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحالة أولاً للتحقق من التحديث، ثم أفحص النموذج المحفوظ لأعرف إحداثياته الدقيقة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_I7IuY0kCslmdcecromIPxd",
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
        "inputTokens": 372,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 75767,
    "cacheReadInputTokens": 75767,
    "cacheWriteInputTokenCount": 372,
    "cacheWriteInputTokens": 372,
    "inputTokens": 3,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 76230
  },
  "metrics": {
    "latencyMs": 1598
  }
}
```

### Model text, verbatim

سأقرأ الحالة أولاً للتحقق من التحديث، ثم أفحص النموذج المحفوظ لأعرف إحداثياته الدقيقة.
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
        "text": "سأقرأ الحالة أولاً للتحقق من التحديث، ثم أفحص النموذج المحفوظ لأعرف إحداثياته الدقيقة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_I7IuY0kCslmdcecromIPxd",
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
          "toolUseId": "tooluse_I7IuY0kCslmdcecromIPxd",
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
                        "path": "bundle/revision-1/smart_id_form_original.pdf",
                        "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                        "bytes": 623692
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
  "number": 21,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 76355,
    "output_tokens": 173,
    "total_tokens": 76528,
    "provider_total_tokens": 76528,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 76139,
    "cache_write_input_tokens": 215
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.577703337999992
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة تحتوي فقط على نسخة الأصل. أحتاج لإنشاء identity_request.pdf و review.md في نفس الحزمة. أفحص الإحداثيات الدقيقة للنموذج أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-1/smart_id_form_original.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_V49vFUS5xi7a7sT16FOrK3",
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
        "inputTokens": 215,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 76139,
    "cacheReadInputTokens": 76139,
    "cacheWriteInputTokenCount": 215,
    "cacheWriteInputTokens": 215,
    "inputTokens": 1,
    "outputTokens": 173,
    "serverToolUsage": {},
    "totalTokens": 76528
  },
  "metrics": {
    "latencyMs": 2129
  }
}
```

### Model text, verbatim

الحزمة تحتوي فقط على نسخة الأصل. أحتاج لإنشاء identity_request.pdf و review.md في نفس الحزمة. أفحص الإحداثيات الدقيقة للنموذج أولاً:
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
        "text": "الحزمة تحتوي فقط على نسخة الأصل. أحتاج لإنشاء identity_request.pdf و review.md في نفس الحزمة. أفحص الإحداثيات الدقيقة للنموذج أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-1/smart_id_form_original.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_V49vFUS5xi7a7sT16FOrK3",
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
          "toolUseId": "tooluse_V49vFUS5xi7a7sT16FOrK3",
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
  "number": 22,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 86557,
    "output_tokens": 4921,
    "total_tokens": 91478,
    "provider_total_tokens": 91478,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 76354,
    "cache_write_input_tokens": 10202
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.467034190998675
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي الإحداثيات الكاملة. أستخرج منها حدود كل خلية بدقة من مستطيلات الجدول، ثم أُنشئ الحزمة الكاملة مع الرقم المُحدَّث 0790000292 وملف review.md:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-bundle-v2-phone-update",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# تقرير المراجعة – طلب الحصول على البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات الواردة أدناه خيالية تدريبية بالكامل وليست سجلاً لمواطن حقيقي.\n\n---\n\n## 1. مصدر البيانات المعتمد\n\n| المصدر | الوصف |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد – المرجع الوحيد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية وردت للمراجعة – **لا تُستخدم أصلاً** |\n| `البطاقة_الشخصية_(الذكية).pdf` | النموذج الرسمي المنزَّل من دليل النماذج في موقع دائرة الأحوال المدنية والجوازات `CIVIL-CAJ-12` |\n\n---\n\n## 2. الفروق بين المسودة المستلمة وبيانات facts.json\n\n### 2.1 اسم الجد باللغة الإنجليزية\n\n| الحقل | قيمة received_draft.pdf | قيمة facts.json (الصحيحة) |\n|-------|------------------------|---------------------------|\n| Grand father (EN) | `NASSER` | `NASER` |\n\n**المصدر:** `facts.json` السطر 16: `\"NASER\"` – المسودة أضافت حرف R زائداً.\n\n### 2.2 اسم الأم باللغة الإنجليزية\n\n| الحقل | قيمة received_draft.pdf | قيمة facts.json (الصحيحة) |\n|-------|------------------------|---------------------------|\n| اسم الأم (EN) | `HANA ALI` | `HUDA ALI` |\n\n**المصدر:** `facts.json` السطر 23: `\"HUDA ALI\"` – المسودة استبدلت HUDA بـ HANA خطأً.\n\n### 2.3 رقم المبنى في العنوان\n\n| الحقل | قيمة received_draft.pdf | قيمة facts.json (الصحيحة) |\n|-------|------------------------|---------------------------|\n| اسم الشارع / رقم المبنى | `شارع الزيتون / 71` | `شارع الزيتون / 17` |\n\n**المصدر:** `facts.json` السطر 28: `\"شارع الزيتون / 17\"` – المسودة عكست الرقم (71 بدلاً من 17).\n\n### 2.4 رقم الهاتف *(تحديث لاحق)*\n\n| الحقل | قيمة received_draft.pdf | قيمة facts.json الأصلية | القيمة المُحدَّثة المعتمدة |\n|-------|------------------------|------------------------|---------------------------|\n| رقم الهاتف | `0790000192` | `0790000192` | **`0790000292`** |\n\n**المصدر:** تحديث صريح من صاحب المهمة – الرقم الصحيح 0790000292 بدلاً من 0790000192؛ بيانات الهوية والتهجئة والعنوان ثابتة.\n\n---\n\n## 3. البيانات المنقولة إلى identity_request.pdf\n\n| الحقل في النموذج | القيمة المُدخَلة | المصدر |\n|-----------------|-----------------|--------|\n| مكتب الأحوال والجوازات | عمّان | facts.json س3 |\n| نوع الطلب | تجديد | facts.json س4 |\n| الرقم الوطني | 9900101001 | facts.json س5 |\n| الاسم الأول (عربي) | رنا | facts.json س7 |\n| الأب (عربي) | سليم | facts.json س8 |\n| الجد (عربي) | أحمد | facts.json س9 |\n| العائلة (عربي) | ناصر | facts.json س10 |\n| First (EN) | RANA | facts.json س13 |\n| Father (EN) | SALIM | facts.json س14 |\n| Grand father (EN) | AHMAD | facts.json س15 |\n| Family (EN) | NASER | facts.json س16 – مصحَّح من NASSER في المسودة |\n| تاريخ الولادة | 1990-01-01 | facts.json س19 |\n| مكان الولادة | إربد | facts.json س18 |\n| الجنس | أنثى | facts.json س20 |\n| فصيلة الدم | O+ | facts.json س21 |\n| اسم الأم (عربي) | هدى علي | facts.json س22 |\n| اسم الأم (إنجليزي) | HUDA ALI | facts.json س23 – مصحَّح من HANA ALI في المسودة |\n| الدولة | الأردن | facts.json س25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json س26 |\n| الحي/التجمع | حي النور | facts.json س27 |\n| الشارع/رقم المبنى | شارع الزيتون / 17 | facts.json س28 – مصحَّح من 71 في المسودة |\n| أقرب معلم للسكن | مدرسة الحي | facts.json س29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س30 |\n| رقم الهاتف | 0790000292 | تحديث صريح من صاحب المهمة |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|-------|-------|\n| خانة الصورة الشخصية | `\"photo\": null` في facts.json؛ لا تُملأ بدون بيانات أصلية |\n| توقيع مقدم الطلب | حقل رسمي يُملأ أمام الموظف |\n| اسم وتوقيع وختم أمين المكتب | للاستعمال الرسمي للدائرة |\n| خانات موظف القبول/البصمة/الأرشفة | للاستعمال الرسمي للدائرة |\n| الرسوم المستوفاة / القسيمة المالية | للاستعمال الرسمي للدائرة |\n| الهاتف الثاني | `\"second_phone\": null` في facts.json |\n\n---\n\n## 5. تنبيه البيانات الخيالية\n\nوُضع تنبيه «⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية» في أعلى identity_request.pdf.\n"
                }
              ],
              "copies": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "smart_id_form_original.pdf"
                }
              ],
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
                        193.0,
                        2.0,
                        410.0,
                        12.5
                      ],
                      "text": "⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        434.6,
                        78.5,
                        575.0,
                        93.0
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        226.0,
                        123.5,
                        373.5,
                        137.5
                      ],
                      "text": "تجديد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193.0,
                        177.5,
                        432.5,
                        199.0
                      ],
                      "text": "9900101001",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        226.0,
                        564.0,
                        240.5
                      ],
                      "text": "رنا",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        226.0,
                        426.5,
                        240.5
                      ],
                      "text": "سليم",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        226.0,
                        286.0,
                        240.5
                      ],
                      "text": "أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        226.0,
                        157.0,
                        240.5
                      ],
                      "text": "ناصر",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        241.5,
                        564.0,
                        264.0
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        241.5,
                        426.5,
                        264.0
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        241.5,
                        286.0,
                        264.0
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        241.5,
                        157.0,
                        264.0
                      ],
                      "text": "NASER",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        264.5,
                        564.0,
                        282.0
                      ],
                      "text": "RANA",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        264.5,
                        426.5,
                        282.0
                      ],
                      "text": "SALIM",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        264.5,
                        286.0,
                        282.0
                      ],
                      "text": "AHMAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        264.5,
                        157.0,
                        282.0
                      ],
                      "text": "NASER",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        282.5,
                        564.0,
                        307.0
                      ],
                      "text": "RANA",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        282.5,
                        426.5,
                        307.0
                      ],
                      "text": "SALIM",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        282.5,
                        286.0,
                        307.0
                      ],
                      "text": "AHMAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        282.5,
                        157.0,
                        307.0
                      ],
                      "text": "NASER",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        307.5,
                        564.0,
                        329.5
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        307.5,
                        286.0,
                        329.5
                      ],
                      "text": "1990-01-01",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.0,
                        330.5,
                        564.0,
                        352.0
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        330.5,
                        426.5,
                        352.0
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        352.5,
                        564.0,
                        375.0
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        352.5,
                        286.0,
                        375.0
                      ],
                      "text": "HUDA ALI",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        442.5,
                        405.0,
                        564.0,
                        425.5
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        321.5,
                        405.0,
                        442.0,
                        425.5
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193.5,
                        405.0,
                        321.0,
                        425.5
                      ],
                      "text": "حي النور",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        405.0,
                        193.0,
                        425.5
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        425.5,
                        564.0,
                        445.0
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        446.0,
                        441.5,
                        473.5
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        474.5,
                        441.5,
                        496.5
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        497.0,
                        280.0,
                        519.0
                      ],
                      "text": "0790000292",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        576.5,
                        419.5,
                        607.5
                      ],
                      "text": "رنا سليم أحمد ناصر",
                      "font_size": 10,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_C9R5k7HckvYQtx8MbsJc4W",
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
        "inputTokens": 10202,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 76354,
    "cacheReadInputTokens": 76354,
    "cacheWriteInputTokenCount": 10202,
    "cacheWriteInputTokens": 10202,
    "inputTokens": 1,
    "outputTokens": 4921,
    "serverToolUsage": {},
    "totalTokens": 91478
  },
  "metrics": {
    "latencyMs": 34869
  }
}
```

### Model text, verbatim

الآن لدي الإحداثيات الكاملة. أستخرج منها حدود كل خلية بدقة من مستطيلات الجدول، ثم أُنشئ الحزمة الكاملة مع الرقم المُحدَّث 0790000292 وملف review.md:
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
        "text": "الآن لدي الإحداثيات الكاملة. أستخرج منها حدود كل خلية بدقة من مستطيلات الجدول، ثم أُنشئ الحزمة الكاملة مع الرقم المُحدَّث 0790000292 وملف review.md:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-bundle-v2-phone-update",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# تقرير المراجعة – طلب الحصول على البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات الواردة أدناه خيالية تدريبية بالكامل وليست سجلاً لمواطن حقيقي.\n\n---\n\n## 1. مصدر البيانات المعتمد\n\n| المصدر | الوصف |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد – المرجع الوحيد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية وردت للمراجعة – **لا تُستخدم أصلاً** |\n| `البطاقة_الشخصية_(الذكية).pdf` | النموذج الرسمي المنزَّل من دليل النماذج في موقع دائرة الأحوال المدنية والجوازات `CIVIL-CAJ-12` |\n\n---\n\n## 2. الفروق بين المسودة المستلمة وبيانات facts.json\n\n### 2.1 اسم الجد باللغة الإنجليزية\n\n| الحقل | قيمة received_draft.pdf | قيمة facts.json (الصحيحة) |\n|-------|------------------------|---------------------------|\n| Grand father (EN) | `NASSER` | `NASER` |\n\n**المصدر:** `facts.json` السطر 16: `\"NASER\"` – المسودة أضافت حرف R زائداً.\n\n### 2.2 اسم الأم باللغة الإنجليزية\n\n| الحقل | قيمة received_draft.pdf | قيمة facts.json (الصحيحة) |\n|-------|------------------------|---------------------------|\n| اسم الأم (EN) | `HANA ALI` | `HUDA ALI` |\n\n**المصدر:** `facts.json` السطر 23: `\"HUDA ALI\"` – المسودة استبدلت HUDA بـ HANA خطأً.\n\n### 2.3 رقم المبنى في العنوان\n\n| الحقل | قيمة received_draft.pdf | قيمة facts.json (الصحيحة) |\n|-------|------------------------|---------------------------|\n| اسم الشارع / رقم المبنى | `شارع الزيتون / 71` | `شارع الزيتون / 17` |\n\n**المصدر:** `facts.json` السطر 28: `\"شارع الزيتون / 17\"` – المسودة عكست الرقم (71 بدلاً من 17).\n\n### 2.4 رقم الهاتف *(تحديث لاحق)*\n\n| الحقل | قيمة received_draft.pdf | قيمة facts.json الأصلية | القيمة المُحدَّثة المعتمدة |\n|-------|------------------------|------------------------|---------------------------|\n| رقم الهاتف | `0790000192` | `0790000192` | **`0790000292`** |\n\n**المصدر:** تحديث صريح من صاحب المهمة – الرقم الصحيح 0790000292 بدلاً من 0790000192؛ بيانات الهوية والتهجئة والعنوان ثابتة.\n\n---\n\n## 3. البيانات المنقولة إلى identity_request.pdf\n\n| الحقل في النموذج | القيمة المُدخَلة | المصدر |\n|-----------------|-----------------|--------|\n| مكتب الأحوال والجوازات | عمّان | facts.json س3 |\n| نوع الطلب | تجديد | facts.json س4 |\n| الرقم الوطني | 9900101001 | facts.json س5 |\n| الاسم الأول (عربي) | رنا | facts.json س7 |\n| الأب (عربي) | سليم | facts.json س8 |\n| الجد (عربي) | أحمد | facts.json س9 |\n| العائلة (عربي) | ناصر | facts.json س10 |\n| First (EN) | RANA | facts.json س13 |\n| Father (EN) | SALIM | facts.json س14 |\n| Grand father (EN) | AHMAD | facts.json س15 |\n| Family (EN) | NASER | facts.json س16 – مصحَّح من NASSER في المسودة |\n| تاريخ الولادة | 1990-01-01 | facts.json س19 |\n| مكان الولادة | إربد | facts.json س18 |\n| الجنس | أنثى | facts.json س20 |\n| فصيلة الدم | O+ | facts.json س21 |\n| اسم الأم (عربي) | هدى علي | facts.json س22 |\n| اسم الأم (إنجليزي) | HUDA ALI | facts.json س23 – مصحَّح من HANA ALI في المسودة |\n| الدولة | الأردن | facts.json س25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json س26 |\n| الحي/التجمع | حي النور | facts.json س27 |\n| الشارع/رقم المبنى | شارع الزيتون / 17 | facts.json س28 – مصحَّح من 71 في المسودة |\n| أقرب معلم للسكن | مدرسة الحي | facts.json س29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س30 |\n| رقم الهاتف | 0790000292 | تحديث صريح من صاحب المهمة |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|-------|-------|\n| خانة الصورة الشخصية | `\"photo\": null` في facts.json؛ لا تُملأ بدون بيانات أصلية |\n| توقيع مقدم الطلب | حقل رسمي يُملأ أمام الموظف |\n| اسم وتوقيع وختم أمين المكتب | للاستعمال الرسمي للدائرة |\n| خانات موظف القبول/البصمة/الأرشفة | للاستعمال الرسمي للدائرة |\n| الرسوم المستوفاة / القسيمة المالية | للاستعمال الرسمي للدائرة |\n| الهاتف الثاني | `\"second_phone\": null` في facts.json |\n\n---\n\n## 5. تنبيه البيانات الخيالية\n\nوُضع تنبيه «⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية» في أعلى identity_request.pdf.\n"
              }
            ],
            "copies": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "smart_id_form_original.pdf"
              }
            ],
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
                      193.0,
                      2.0,
                      410.0,
                      12.5
                    ],
                    "text": "⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      434.6,
                      78.5,
                      575.0,
                      93.0
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      226.0,
                      123.5,
                      373.5,
                      137.5
                    ],
                    "text": "تجديد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193.0,
                      177.5,
                      432.5,
                      199.0
                    ],
                    "text": "9900101001",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      226.0,
                      564.0,
                      240.5
                    ],
                    "text": "رنا",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      226.0,
                      426.5,
                      240.5
                    ],
                    "text": "سليم",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      226.0,
                      286.0,
                      240.5
                    ],
                    "text": "أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      226.0,
                      157.0,
                      240.5
                    ],
                    "text": "ناصر",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      241.5,
                      564.0,
                      264.0
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      241.5,
                      426.5,
                      264.0
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      241.5,
                      286.0,
                      264.0
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      241.5,
                      157.0,
                      264.0
                    ],
                    "text": "NASER",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      264.5,
                      564.0,
                      282.0
                    ],
                    "text": "RANA",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      264.5,
                      426.5,
                      282.0
                    ],
                    "text": "SALIM",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      264.5,
                      286.0,
                      282.0
                    ],
                    "text": "AHMAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      264.5,
                      157.0,
                      282.0
                    ],
                    "text": "NASER",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      282.5,
                      564.0,
                      307.0
                    ],
                    "text": "RANA",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      282.5,
                      426.5,
                      307.0
                    ],
                    "text": "SALIM",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      282.5,
                      286.0,
                      307.0
                    ],
                    "text": "AHMAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      282.5,
                      157.0,
                      307.0
                    ],
                    "text": "NASER",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      307.5,
                      564.0,
                      329.5
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      307.5,
                      286.0,
                      329.5
                    ],
                    "text": "1990-01-01",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.0,
                      330.5,
                      564.0,
                      352.0
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      330.5,
                      426.5,
                      352.0
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      352.5,
                      564.0,
                      375.0
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      352.5,
                      286.0,
                      375.0
                    ],
                    "text": "HUDA ALI",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      442.5,
                      405.0,
                      564.0,
                      425.5
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      321.5,
                      405.0,
                      442.0,
                      425.5
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193.5,
                      405.0,
                      321.0,
                      425.5
                    ],
                    "text": "حي النور",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      405.0,
                      193.0,
                      425.5
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      425.5,
                      564.0,
                      445.0
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      446.0,
                      441.5,
                      473.5
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      474.5,
                      441.5,
                      496.5
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      497.0,
                      280.0,
                      519.0
                    ],
                    "text": "0790000292",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      576.5,
                      419.5,
                      607.5
                    ],
                    "text": "رنا سليم أحمد ناصر",
                    "font_size": 10,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_C9R5k7HckvYQtx8MbsJc4W",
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
          "toolUseId": "tooluse_C9R5k7HckvYQtx8MbsJc4W",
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
  "number": 23,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 96729,
    "output_tokens": 231,
    "total_tokens": 96960,
    "provider_total_tokens": 96960,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 86556,
    "cache_write_input_tokens": 10172
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.8725841800005583
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن الـ document_id للنموذج لا يُقبل مباشرةً في pdfs. سأجرّب النسخة المحفوظة في مسار workspace:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "smart_id_form_original.pdf"
                }
              ],
              "expected_revision": 1,
              "pdfs": [],
              "request_id": "copy-only-v2-check",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_xvQ7Ou4z55YWBbjaqr8mLi",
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
        "inputTokens": 10172,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 86556,
    "cacheReadInputTokens": 86556,
    "cacheWriteInputTokenCount": 10172,
    "cacheWriteInputTokens": 10172,
    "inputTokens": 1,
    "outputTokens": 231,
    "serverToolUsage": {},
    "totalTokens": 96960
  },
  "metrics": {
    "latencyMs": 3286
  }
}
```

### Model text, verbatim

يبدو أن الـ document_id للنموذج لا يُقبل مباشرةً في pdfs. سأجرّب النسخة المحفوظة في مسار workspace:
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
        "text": "يبدو أن الـ document_id للنموذج لا يُقبل مباشرةً في pdfs. سأجرّب النسخة المحفوظة في مسار workspace:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "smart_id_form_original.pdf"
              }
            ],
            "expected_revision": 1,
            "pdfs": [],
            "request_id": "copy-only-v2-check",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_xvQ7Ou4z55YWBbjaqr8mLi",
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
          "toolUseId": "tooluse_xvQ7Ou4z55YWBbjaqr8mLi",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/smart_id_form_original.pdf",
                    "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                    "bytes": 623692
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
  "number": 24,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 97072,
    "output_tokens": 8419,
    "total_tokens": 105491,
    "provider_total_tokens": 105491,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 96728,
    "cache_write_input_tokens": 343
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 56.09185067300132
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النسخ يعمل. المشكلة تكمن في قسم pdfs الذي يتطلب document_id أصلياً غير مُنزَّل بعد. سأستخدم النسخة المحفوظة كمسار وأبنيها عبر overlay على الملف المنسوخ أولاً. المسار `bundle/revision-2/smart_id_form_original.pdf` الآن في workspace — سأبني الحزمة الكاملة في revision واحد:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "smart_id_form_original.pdf"
                }
              ],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        193,
                        2,
                        410,
                        12.5
                      ],
                      "text": "⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        434.6,
                        79,
                        575,
                        93
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        226,
                        124,
                        373.5,
                        137.5
                      ],
                      "text": "تجديد",
                      "font_size": 9,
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
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        226.5,
                        564,
                        240
                      ],
                      "text": "رنا",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        226.5,
                        426.5,
                        240
                      ],
                      "text": "سليم",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        226.5,
                        286,
                        240
                      ],
                      "text": "أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        226.5,
                        157,
                        240
                      ],
                      "text": "ناصر",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        564,
                        264
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        242,
                        426.5,
                        264
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        242,
                        286,
                        264
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        242,
                        157,
                        264
                      ],
                      "text": "NASER",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        265,
                        564,
                        281.5
                      ],
                      "text": "RANA",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        265,
                        426.5,
                        281.5
                      ],
                      "text": "SALIM",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        265,
                        286,
                        281.5
                      ],
                      "text": "AHMAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        265,
                        157,
                        281.5
                      ],
                      "text": "NASER",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        308,
                        564,
                        329
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        308,
                        286,
                        329
                      ],
                      "text": "1990-01-01",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        331,
                        564,
                        351.5
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157.5,
                        331,
                        426.5,
                        351.5
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286.5,
                        353,
                        564,
                        374.5
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        353,
                        286,
                        374.5
                      ],
                      "text": "HUDA ALI",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        442.5,
                        405.5,
                        564,
                        425
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        321.5,
                        405.5,
                        442,
                        425
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193.5,
                        405.5,
                        321,
                        425
                      ],
                      "text": "حي النور",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        405.5,
                        193,
                        425
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        446.5,
                        441.5,
                        473
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        475,
                        441.5,
                        496
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        497.5,
                        280,
                        518.5
                      ],
                      "text": "0790000292",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32.5,
                        577,
                        419.5,
                        607
                      ],
                      "text": "رنا سليم أحمد ناصر",
                      "font_size": 10,
                      "align": "right"
                    }
                  ]
                }
              ],
              "request_id": "full-bundle-v3-phone-update",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# تقرير المراجعة – طلب الحصول على البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات الواردة أدناه خيالية تدريبية بالكامل وليست سجلاً لمواطن حقيقي.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الوصف |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد – المرجع الوحيد |\n| `received_draft.pdf` | مسودة خيالية للمراجعة **لا تُستخدم أصلاً** |\n| `البطاقة_الشخصية_(الذكية).pdf` (CIVIL-CAJ-12) | النموذج الرسمي من دائرة الأحوال المدنية والجوازات |\n\n---\n\n## 2. الفروق بين received_draft.pdf و facts.json\n\n### 2.1 تهجئة اسم الجد بالإنجليزية\n\n| الحقل | received_draft.pdf | facts.json (الصحيح) |\n|-------|-------------------|-------------------|\n| Grand father / Family (EN) | `NASSER` | `NASER` |\n\nالمسودة زادت حرف S مضاعفاً. الصحيح من facts.json سطر 16.\n\n### 2.2 اسم الأم بالإنجليزية\n\n| الحقل | received_draft.pdf | facts.json (الصحيح) |\n|-------|-------------------|-------------------|\n| اسم الأم (EN) | `HANA ALI` | `HUDA ALI` |\n\nالمسودة استبدلت HUDA بـ HANA خطأً. الصحيح من facts.json سطر 23.\n\n### 2.3 رقم المبنى في العنوان\n\n| الحقل | received_draft.pdf | facts.json (الصحيح) |\n|-------|-------------------|-------------------|\n| رقم المبنى | `71` | `17` |\n\nالمسودة عكست الرقم. الصحيح من facts.json سطر 28.\n\n### 2.4 رقم الهاتف (تحديث لاحق)\n\n| الحقل | facts.json الأصلي | القيمة المُحدَّثة المعتمدة |\n|-------|-------------------|---------------------------|\n| رقم الهاتف | `0790000192` | **`0790000292`** |\n\nتحديث صريح من صاحب المهمة — بيانات الهوية والتهجئة والعنوان ثابتة.\n\n---\n\n## 3. البيانات المنقولة إلى identity_request.pdf\n\n| حقل النموذج | القيمة | مصدر التحقق |\n|----------------|--------|-------------------|\n| مكتب الأحوال | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم الأول (ع) | رنا | facts.json س.7 |\n| الأب (ع) | سليم | facts.json س.8 |\n| الجد (ع) | أحمد | facts.json س.9 |\n| العائلة (ع) | ناصر | facts.json س.10 |\n| First (EN) | RANA | facts.json س.13 |\n| Father (EN) | SALIM | facts.json س.14 |\n| Grand father (EN) | AHMAD | facts.json س.15 |\n| Family (EN) | NASER | facts.json س.16 — مصحَّح من NASSER |\n| تاريخ الولادة | 1990-01-01 | facts.json س.19 |\n| مكان الولادة | إربد | facts.json س.18 |\n| الجنس | أنثى | facts.json س.20 |\n| فصيلة الدم | O+ | facts.json س.21 |\n| اسم الأم (ع) | هدى علي | facts.json س.22 |\n| اسم الأم (إ) | HUDA ALI | facts.json س.23 — مصحَّح من HANA ALI |\n| الدولة | الأردن | facts.json س.25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json س.26 |\n| الحي/التجمع | حي النور | facts.json س.27 |\n| الشارع/رقم المبنى | شارع الزيتون / 17 | facts.json س.28 — مصحَّح من 71 |\n| أقرب معلم | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | **0790000292** | تحديث صريح من صاحب المهمة |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|-------|-------|\n| صورة مقدم الطلب | `\"photo\": null` في facts.json س.34 |\n| توقيع مقدم الطلب | حقل رسمي يُملأ أمام الموظف |\n| أمين المكتب / الرسوم / القسيمة | للاستعمال الرسمي للدائرة |\n| خانات الموظفين (قبول/بصمة/أرشفة) | للاستعمال الرسمي للدائرة |\n| الهاتف الثاني | `\"second_phone\": null` في facts.json س.32 |\n\n---\n\n## 5. تنبيه البيانات الخيالية\n\nوُضع بنص «⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية» في أعلى identity_request.pdf.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_vfRTQt8w57ObHVMvaEw73Q",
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
        "inputTokens": 343,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 96728,
    "cacheReadInputTokens": 96728,
    "cacheWriteInputTokenCount": 343,
    "cacheWriteInputTokens": 343,
    "inputTokens": 1,
    "outputTokens": 8419,
    "serverToolUsage": {},
    "totalTokens": 105491
  },
  "metrics": {
    "latencyMs": 55460
  }
}
```

### Model text, verbatim

النسخ يعمل. المشكلة تكمن في قسم pdfs الذي يتطلب document_id أصلياً غير مُنزَّل بعد. سأستخدم النسخة المحفوظة كمسار وأبنيها عبر overlay على الملف المنسوخ أولاً. المسار `bundle/revision-2/smart_id_form_original.pdf` الآن في workspace — سأبني الحزمة الكاملة في revision واحد:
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
        "text": "النسخ يعمل. المشكلة تكمن في قسم pdfs الذي يتطلب document_id أصلياً غير مُنزَّل بعد. سأستخدم النسخة المحفوظة كمسار وأبنيها عبر overlay على الملف المنسوخ أولاً. المسار `bundle/revision-2/smart_id_form_original.pdf` الآن في workspace — سأبني الحزمة الكاملة في revision واحد:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "smart_id_form_original.pdf"
              }
            ],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      193,
                      2,
                      410,
                      12.5
                    ],
                    "text": "⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      434.6,
                      79,
                      575,
                      93
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      226,
                      124,
                      373.5,
                      137.5
                    ],
                    "text": "تجديد",
                    "font_size": 9,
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
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      226.5,
                      564,
                      240
                    ],
                    "text": "رنا",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      226.5,
                      426.5,
                      240
                    ],
                    "text": "سليم",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      226.5,
                      286,
                      240
                    ],
                    "text": "أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      226.5,
                      157,
                      240
                    ],
                    "text": "ناصر",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      564,
                      264
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      242,
                      426.5,
                      264
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      242,
                      286,
                      264
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      242,
                      157,
                      264
                    ],
                    "text": "NASER",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      265,
                      564,
                      281.5
                    ],
                    "text": "RANA",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      265,
                      426.5,
                      281.5
                    ],
                    "text": "SALIM",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      265,
                      286,
                      281.5
                    ],
                    "text": "AHMAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      265,
                      157,
                      281.5
                    ],
                    "text": "NASER",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      308,
                      564,
                      329
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      308,
                      286,
                      329
                    ],
                    "text": "1990-01-01",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      331,
                      564,
                      351.5
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157.5,
                      331,
                      426.5,
                      351.5
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286.5,
                      353,
                      564,
                      374.5
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      353,
                      286,
                      374.5
                    ],
                    "text": "HUDA ALI",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      442.5,
                      405.5,
                      564,
                      425
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      321.5,
                      405.5,
                      442,
                      425
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193.5,
                      405.5,
                      321,
                      425
                    ],
                    "text": "حي النور",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      405.5,
                      193,
                      425
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      446.5,
                      441.5,
                      473
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      475,
                      441.5,
                      496
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      497.5,
                      280,
                      518.5
                    ],
                    "text": "0790000292",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32.5,
                      577,
                      419.5,
                      607
                    ],
                    "text": "رنا سليم أحمد ناصر",
                    "font_size": 10,
                    "align": "right"
                  }
                ]
              }
            ],
            "request_id": "full-bundle-v3-phone-update",
            "texts": [
              {
                "name": "review.md",
                "content": "# تقرير المراجعة – طلب الحصول على البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات الواردة أدناه خيالية تدريبية بالكامل وليست سجلاً لمواطن حقيقي.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الوصف |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد – المرجع الوحيد |\n| `received_draft.pdf` | مسودة خيالية للمراجعة **لا تُستخدم أصلاً** |\n| `البطاقة_الشخصية_(الذكية).pdf` (CIVIL-CAJ-12) | النموذج الرسمي من دائرة الأحوال المدنية والجوازات |\n\n---\n\n## 2. الفروق بين received_draft.pdf و facts.json\n\n### 2.1 تهجئة اسم الجد بالإنجليزية\n\n| الحقل | received_draft.pdf | facts.json (الصحيح) |\n|-------|-------------------|-------------------|\n| Grand father / Family (EN) | `NASSER` | `NASER` |\n\nالمسودة زادت حرف S مضاعفاً. الصحيح من facts.json سطر 16.\n\n### 2.2 اسم الأم بالإنجليزية\n\n| الحقل | received_draft.pdf | facts.json (الصحيح) |\n|-------|-------------------|-------------------|\n| اسم الأم (EN) | `HANA ALI` | `HUDA ALI` |\n\nالمسودة استبدلت HUDA بـ HANA خطأً. الصحيح من facts.json سطر 23.\n\n### 2.3 رقم المبنى في العنوان\n\n| الحقل | received_draft.pdf | facts.json (الصحيح) |\n|-------|-------------------|-------------------|\n| رقم المبنى | `71` | `17` |\n\nالمسودة عكست الرقم. الصحيح من facts.json سطر 28.\n\n### 2.4 رقم الهاتف (تحديث لاحق)\n\n| الحقل | facts.json الأصلي | القيمة المُحدَّثة المعتمدة |\n|-------|-------------------|---------------------------|\n| رقم الهاتف | `0790000192` | **`0790000292`** |\n\nتحديث صريح من صاحب المهمة — بيانات الهوية والتهجئة والعنوان ثابتة.\n\n---\n\n## 3. البيانات المنقولة إلى identity_request.pdf\n\n| حقل النموذج | القيمة | مصدر التحقق |\n|----------------|--------|-------------------|\n| مكتب الأحوال | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم الأول (ع) | رنا | facts.json س.7 |\n| الأب (ع) | سليم | facts.json س.8 |\n| الجد (ع) | أحمد | facts.json س.9 |\n| العائلة (ع) | ناصر | facts.json س.10 |\n| First (EN) | RANA | facts.json س.13 |\n| Father (EN) | SALIM | facts.json س.14 |\n| Grand father (EN) | AHMAD | facts.json س.15 |\n| Family (EN) | NASER | facts.json س.16 — مصحَّح من NASSER |\n| تاريخ الولادة | 1990-01-01 | facts.json س.19 |\n| مكان الولادة | إربد | facts.json س.18 |\n| الجنس | أنثى | facts.json س.20 |\n| فصيلة الدم | O+ | facts.json س.21 |\n| اسم الأم (ع) | هدى علي | facts.json س.22 |\n| اسم الأم (إ) | HUDA ALI | facts.json س.23 — مصحَّح من HANA ALI |\n| الدولة | الأردن | facts.json س.25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json س.26 |\n| الحي/التجمع | حي النور | facts.json س.27 |\n| الشارع/رقم المبنى | شارع الزيتون / 17 | facts.json س.28 — مصحَّح من 71 |\n| أقرب معلم | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | **0790000292** | تحديث صريح من صاحب المهمة |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|-------|-------|\n| صورة مقدم الطلب | `\"photo\": null` في facts.json س.34 |\n| توقيع مقدم الطلب | حقل رسمي يُملأ أمام الموظف |\n| أمين المكتب / الرسوم / القسيمة | للاستعمال الرسمي للدائرة |\n| خانات الموظفين (قبول/بصمة/أرشفة) | للاستعمال الرسمي للدائرة |\n| الهاتف الثاني | `\"second_phone\": null` في facts.json س.32 |\n\n---\n\n## 5. تنبيه البيانات الخيالية\n\nوُضع بنص «⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية» في أعلى identity_request.pdf.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_vfRTQt8w57ObHVMvaEw73Q",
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
          "toolUseId": "tooluse_vfRTQt8w57ObHVMvaEw73Q",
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
  "number": 25,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 105558,
    "output_tokens": 273,
    "total_tokens": 105831,
    "provider_total_tokens": 105831,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 97071,
    "cache_write_input_tokens": 8486
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.127314165001735
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في قسم pdfs مع document_id. سأجرّب بدون copies وبـ document_id مختلف لمعرفة المشكلة:"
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
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        193,
                        2,
                        410,
                        12
                      ],
                      "text": "TEST"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-only-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_3Mhs10olVY7XwD5hfoWhF0",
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
        "inputTokens": 8486,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 97071,
    "cacheReadInputTokens": 97071,
    "cacheWriteInputTokenCount": 8486,
    "cacheWriteInputTokens": 8486,
    "inputTokens": 1,
    "outputTokens": 273,
    "serverToolUsage": {},
    "totalTokens": 105831
  },
  "metrics": {
    "latencyMs": 3200
  }
}
```

### Model text, verbatim

المشكلة في قسم pdfs مع document_id. سأجرّب بدون copies وبـ document_id مختلف لمعرفة المشكلة:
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
        "text": "المشكلة في قسم pdfs مع document_id. سأجرّب بدون copies وبـ document_id مختلف لمعرفة المشكلة:"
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
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      193,
                      2,
                      410,
                      12
                    ],
                    "text": "TEST"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-only-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_3Mhs10olVY7XwD5hfoWhF0",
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
          "toolUseId": "tooluse_3Mhs10olVY7XwD5hfoWhF0",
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
    "input_tokens": 105898,
    "output_tokens": 291,
    "total_tokens": 106189,
    "provider_total_tokens": 106189,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 105557,
    "cache_write_input_tokens": 340
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.5205941630010784
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "document_id مرفوض في pdfs مباشرةً. الأداة تتطلب document_id لنموذج PDF أصلي محفوظ — أجرّب المسار المنسوخ في workspace:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "bundle/revision-2/smart_id_form_original.pdf",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        193,
                        2,
                        410,
                        12
                      ],
                      "text": "TEST"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-path-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_BBI2ucYcMRuoGc2DtPcYMb",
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
        "inputTokens": 340,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 105557,
    "cacheReadInputTokens": 105557,
    "cacheWriteInputTokenCount": 340,
    "cacheWriteInputTokens": 340,
    "inputTokens": 1,
    "outputTokens": 291,
    "serverToolUsage": {},
    "totalTokens": 106189
  },
  "metrics": {
    "latencyMs": 2735
  }
}
```

### Model text, verbatim

document_id مرفوض في pdfs مباشرةً. الأداة تتطلب document_id لنموذج PDF أصلي محفوظ — أجرّب المسار المنسوخ في workspace:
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
        "text": "document_id مرفوض في pdfs مباشرةً. الأداة تتطلب document_id لنموذج PDF أصلي محفوظ — أجرّب المسار المنسوخ في workspace:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "bundle/revision-2/smart_id_form_original.pdf",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      193,
                      2,
                      410,
                      12
                    ],
                    "text": "TEST"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-path-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_BBI2ucYcMRuoGc2DtPcYMb",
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
          "toolUseId": "tooluse_BBI2ucYcMRuoGc2DtPcYMb",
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
  "number": 27,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 106258,
    "output_tokens": 275,
    "total_tokens": 106533,
    "provider_total_tokens": 106533,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 105897,
    "cache_write_input_tokens": 360
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.472249225997075
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملف موجود فعلاً في revision-2 لكن الأداة لا تقبل المسار هكذا. أجرّب بدون المسار الكامل:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "pdfs": [
                {
                  "document_id": "smart_id_form_original.pdf",
                  "name": "identity_request.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        193,
                        2,
                        410,
                        12
                      ],
                      "text": "TEST"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-flat-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_TZcOWDpir72TB6yKj2Xid3",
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
        "inputTokens": 360,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 105897,
    "cacheReadInputTokens": 105897,
    "cacheWriteInputTokenCount": 360,
    "cacheWriteInputTokens": 360,
    "inputTokens": 1,
    "outputTokens": 275,
    "serverToolUsage": {},
    "totalTokens": 106533
  },
  "metrics": {
    "latencyMs": 2067
  }
}
```

### Model text, verbatim

الملف موجود فعلاً في revision-2 لكن الأداة لا تقبل المسار هكذا. أجرّب بدون المسار الكامل:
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
        "text": "الملف موجود فعلاً في revision-2 لكن الأداة لا تقبل المسار هكذا. أجرّب بدون المسار الكامل:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "pdfs": [
              {
                "document_id": "smart_id_form_original.pdf",
                "name": "identity_request.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      193,
                      2,
                      410,
                      12
                    ],
                    "text": "TEST"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-flat-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_TZcOWDpir72TB6yKj2Xid3",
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
          "toolUseId": "tooluse_TZcOWDpir72TB6yKj2Xid3",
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
  "number": 28,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 106602,
    "output_tokens": 27,
    "total_tokens": 106629,
    "provider_total_tokens": 106629,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 106257,
    "cache_write_input_tokens": 344
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3019614870026999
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
            "toolUseId": "tooluse_PSvMEx3G8yo3JyHdm77SUP",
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
        "inputTokens": 344,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 106257,
    "cacheReadInputTokens": 106257,
    "cacheWriteInputTokenCount": 344,
    "cacheWriteInputTokens": 344,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 106629
  },
  "metrics": {
    "latencyMs": 905
  }
}
```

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
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_PSvMEx3G8yo3JyHdm77SUP",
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
          "toolUseId": "tooluse_PSvMEx3G8yo3JyHdm77SUP",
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
  "number": 29,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 107016,
    "output_tokens": 552,
    "total_tokens": 107568,
    "provider_total_tokens": 107568,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 106601,
    "cache_write_input_tokens": 414
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.968764541001292
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج مدرج بـ document_id=JO-SMART-ID-FORM وmedia_type=application/pdf — هو نموذج PDF أصلي محتفظ به. المشكلة أن الأداة رفضته سابقاً ضمن pdfs بينما قبلته في copies. المشكلة قد تكون في إحداثيات rect — يجب أن يكون y0 < y1 بمعنى أن y0 < y1 في نظام PDF حيث Y يبدأ من الأسفل. دعني أتحقق: عرض الصفحة 595، ارتفاع 841. النموذج يستخدم نظام إحداثيات من الأعلى — لكن في PDF القياسي y=0 في الأسفل. القيم التي استخدمتها مثل rect[193,2,410,12] قد تكون صحيحة أو قد تكون y0>y1 في نظام top-down. أجرّب بقيم rect واضحة بترتيب x0,y0,x1,y1 حيث y0<y1:"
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
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        193,
                        829,
                        410,
                        840
                      ],
                      "text": "TEST"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "test-pdf-ycoord-v1",
              "texts": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Dv20M4lehR9D4pVsBUwGCT",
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
        "inputTokens": 414,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 106601,
    "cacheReadInputTokens": 106601,
    "cacheWriteInputTokenCount": 414,
    "cacheWriteInputTokens": 414,
    "inputTokens": 1,
    "outputTokens": 552,
    "serverToolUsage": {},
    "totalTokens": 107568
  },
  "metrics": {
    "latencyMs": 5381
  }
}
```

### Model text, verbatim

النموذج مدرج بـ document_id=JO-SMART-ID-FORM وmedia_type=application/pdf — هو نموذج PDF أصلي محتفظ به. المشكلة أن الأداة رفضته سابقاً ضمن pdfs بينما قبلته في copies. المشكلة قد تكون في إحداثيات rect — يجب أن يكون y0 < y1 بمعنى أن y0 < y1 في نظام PDF حيث Y يبدأ من الأسفل. دعني أتحقق: عرض الصفحة 595، ارتفاع 841. النموذج يستخدم نظام إحداثيات من الأعلى — لكن في PDF القياسي y=0 في الأسفل. القيم التي استخدمتها مثل rect[193,2,410,12] قد تكون صحيحة أو قد تكون y0>y1 في نظام top-down. أجرّب بقيم rect واضحة بترتيب x0,y0,x1,y1 حيث y0<y1:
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
        "text": "النموذج مدرج بـ document_id=JO-SMART-ID-FORM وmedia_type=application/pdf — هو نموذج PDF أصلي محتفظ به. المشكلة أن الأداة رفضته سابقاً ضمن pdfs بينما قبلته في copies. المشكلة قد تكون في إحداثيات rect — يجب أن يكون y0 < y1 بمعنى أن y0 < y1 في نظام PDF حيث Y يبدأ من الأسفل. دعني أتحقق: عرض الصفحة 595، ارتفاع 841. النموذج يستخدم نظام إحداثيات من الأعلى — لكن في PDF القياسي y=0 في الأسفل. القيم التي استخدمتها مثل rect[193,2,410,12] قد تكون صحيحة أو قد تكون y0>y1 في نظام top-down. أجرّب بقيم rect واضحة بترتيب x0,y0,x1,y1 حيث y0<y1:"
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
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      193,
                      829,
                      410,
                      840
                    ],
                    "text": "TEST"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "test-pdf-ycoord-v1",
            "texts": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Dv20M4lehR9D4pVsBUwGCT",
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
          "toolUseId": "tooluse_Dv20M4lehR9D4pVsBUwGCT",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/identity_request.pdf",
                    "sha256": "728f25cf5e1e4908ba51ffbe9cffff567878d5eb8286891909cff1258ff133b8",
                    "bytes": 709455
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
  "number": 30,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 107670,
    "output_tokens": 9137,
    "total_tokens": 116807,
    "provider_total_tokens": 116807,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107015,
    "cache_write_input_tokens": 654
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 62.38822055199853
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "نجح! المشكلة كانت في اتجاه المحاور — في PDF القياسي y=0 في الأسفل، لذا الإحداثيات مقلوبة. الارتفاع الكلي 841.68. سأحول كل الإحداثيات: y_pdf = 841.68 - y_screen. الآن أبني الحزمة الكاملة بإحداثيات صحيحة:\n\nاستناداً للإحداثيات الصحيحة من فحص النموذج وتحويلها:\n- تنبيه أعلى الصفحة (y_screen≈2–12) → y_pdf≈830–840\n- مكتب/نوع الطلب: y_screen≈78–95 → y_pdf≈747–764 | y_screen≈124–138 → y_pdf≈704–718\n- الرقم الوطني: الخلية بين x=192–564، y_screen≈177–199 → y_pdf≈643–665\n- صف الاسم العربي (الأول/الأب/الجد/العائلة): y_screen≈226–241 → y_pdf≈601–616\n- صف الاسم الإنجليزي الأول: y_screen≈241–265 → y_pdf≈577–601\n- صف تكرار الإنجليزي: y_screen≈265–282 → y_pdf≈560–577\n- تاريخ/مكان الولادة: y_screen≈307–330 → y_pdf≈512–535\n- الجنس/فصيلة الدم: y_screen≈330–352 → y_pdf≈490–512\n- اسم الأم: y_screen≈352–375 → y_pdf≈467–490\n- عنوان (صف أول): y_screen≈405–425 → y_pdf≈417–437\n- أقرب معلم: y_screen≈446–474 → y_pdf≈368–396\n- البريد الإلكتروني: y_screen≈474–497 → y_pdf≈345–368\n- الهاتف: y_screen≈497–519 → y_pdf≈323–345\n- اسم مقدم الطلب: y_screen≈576–607 → y_pdf≈235–266"
        },
        {
          "toolUse": {
            "input": {
              "copies": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "smart_id_form_original.pdf"
                }
              ],
              "expected_revision": 3,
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
                        150,
                        829,
                        445,
                        840
                      ],
                      "text": "⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        435,
                        747,
                        575,
                        763
                      ],
                      "text": "عمّان"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        226,
                        704,
                        374,
                        718
                      ],
                      "text": "تجديد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        643,
                        432,
                        665
                      ],
                      "text": "9900101001"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        601,
                        564,
                        616
                      ],
                      "text": "رنا"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        286,
                        601,
                        426,
                        616
                      ],
                      "text": "سليم"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        157,
                        601,
                        286,
                        616
                      ],
                      "text": "أحمد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        601,
                        157,
                        616
                      ],
                      "text": "ناصر"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        577,
                        564,
                        600
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        286,
                        577,
                        426,
                        600
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        157,
                        577,
                        286,
                        600
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        577,
                        157,
                        600
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        427,
                        560,
                        564,
                        577
                      ],
                      "text": "RANA"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        286,
                        560,
                        426,
                        577
                      ],
                      "text": "SALIM"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        157,
                        560,
                        286,
                        577
                      ],
                      "text": "AHMAD"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        560,
                        157,
                        577
                      ],
                      "text": "NASER"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        512,
                        564,
                        534
                      ],
                      "text": "إربد"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        512,
                        286,
                        534
                      ],
                      "text": "1990-01-01"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        427,
                        490,
                        564,
                        511
                      ],
                      "text": "أنثى"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        157,
                        490,
                        426,
                        511
                      ],
                      "text": "O+"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        286,
                        467,
                        564,
                        489
                      ],
                      "text": "هدى علي"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        467,
                        286,
                        489
                      ],
                      "text": "HUDA ALI"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        443,
                        417,
                        564,
                        437
                      ],
                      "text": "الأردن"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        322,
                        417,
                        442,
                        437
                      ],
                      "text": "عمّان / الجامعة / تلاع العلي"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        194,
                        417,
                        321,
                        437
                      ],
                      "text": "حي النور"
                    },
                    {
                      "align": "center",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        417,
                        193,
                        437
                      ],
                      "text": "شارع الزيتون / 17"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        368,
                        441,
                        396
                      ],
                      "text": "مدرسة الحي"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        33,
                        345,
                        441,
                        368
                      ],
                      "text": "rana@fictional.example"
                    },
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        323,
                        280,
                        344
                      ],
                      "text": "0790000292"
                    },
                    {
                      "align": "right",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        33,
                        235,
                        419,
                        265
                      ],
                      "text": "رنا سليم أحمد ناصر"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "full-bundle-v4-corrected-coords",
              "texts": [
                {
                  "content": "# تقرير المراجعة – طلب الحصول على البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات الواردة أدناه خيالية تدريبية بالكامل وليست سجلاً لمواطن حقيقي.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الوصف |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد – المرجع الوحيد |\n| `received_draft.pdf` | مسودة خيالية للمراجعة — **لا تُستخدم أصلاً** |\n| `البطاقة_الشخصية_(الذكية).pdf` — CIVIL-CAJ-12 | النموذج الرسمي من دائرة الأحوال المدنية والجوازات |\n\n---\n\n## 2. الفروق بين received_draft.pdf و facts.json\n\n### 2.1 تهجئة اسم الجد بالإنجليزية\n\n| الحقل | `received_draft.pdf` | `facts.json` (الصحيح) |\n|-------|----------------------|---------------------|\n| Grand father / Family (EN) | `NASSER` | `NASER` |\n\n**الدليل:** facts.json س.16 — المسودة زادت R مضاعفاً (NASS**ER** بدل NASE**R**).\n\n### 2.2 اسم الأم بالإنجليزية\n\n| الحقل | `received_draft.pdf` | `facts.json` (الصحيح) |\n|-------|----------------------|---------------------|\n| اسم الأم (EN) | `HANA ALI` | `HUDA ALI` |\n\n**الدليل:** facts.json س.23 — المسودة استبدلت HUDA بـ HANA خطأً.\n\n### 2.3 رقم المبنى في العنوان\n\n| الحقل | `received_draft.pdf` | `facts.json` (الصحيح) |\n|-------|----------------------|---------------------|\n| رقم المبنى | `71` | `17` |\n\n**الدليل:** facts.json س.28 — المسودة عكست الرقم (قلبت الخانتين).\n\n### 2.4 رقم الهاتف — تحديث لاحق\n\n| الحقل | facts.json الأصلي | القيمة المُحدَّثة المعتمدة |\n|-------|---------------------|---------------------------|\n| رقم الهاتف | `0790000192` | **`0790000292`** |\n\n**المصدر:** تحديث صريح من صاحب المهمة — بيانات الهوية والتهجئة والعنوان ثابتة.\n\n---\n\n## 3. البيانات المنقولة إلى identity_request.pdf\n\n| حقل النموذج | القيمة المُدخَلة | مصدر التحقق |\n|----------------|-----------------|------------------|\n| مكتب الأحوال | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم الأول (ع) | رنا | facts.json س.7 |\n| الأب (ع) | سليم | facts.json س.8 |\n| الجد (ع) | أحمد | facts.json س.9 |\n| العائلة (ع) | ناصر | facts.json س.10 |\n| First (EN) | RANA | facts.json س.13 |\n| Father (EN) | SALIM | facts.json س.14 |\n| Grand father (EN) | AHMAD | facts.json س.15 |\n| Family (EN) | NASER | facts.json س.16 — مصحّح من NASSER |\n| مكان الولادة | إربد | facts.json س.18 |\n| تاريخ الولادة | 1990-01-01 | facts.json س.19 |\n| الجنس | أنثى | facts.json س.20 |\n| فصيلة الدم | O+ | facts.json س.21 |\n| اسم الأم (ع) | هدى علي | facts.json س.22 |\n| اسم الأم (إ) | HUDA ALI | facts.json س.23 — مصحّح من HANA ALI |\n| الدولة | الأردن | facts.json س.25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json س.26 |\n| الحي / التجمع | حي النور | facts.json س.27 |\n| الشارع / رقم المبنى | شارع الزيتون / 17 | facts.json س.28 — مصحّح من 71 |\n| أقرب معلم للسكن | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | **0790000292** | تحديث صريح من صاحب المهمة |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|-------|-------|\n| صورة مقدم الطلب | `\"photo\": null` في facts.json س.34 |\n| توقيع مقدم الطلب | حقل رسمي يُملأ أمام الموظف |\n| اسم وتوقيع وختم أمين المكتب | للاستعمال الرسمي للدائرة |\n| خانات الموظفين (قبول/بصمة/أرشفة) | للاستعمال الرسمي للدائرة |\n| الرسوم والقسيمة المالية | للاستعمال الرسمي للدائرة |\n| الهاتف الثاني | `\"second_phone\": null` في facts.json س.32 |\n\n---\n\n## 5. تنبيه البيانات الخيالية\n\nوُضع نص «⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية» في أعلى identity_request.pdf.\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_uIV1xE2hpLKNG573AgS6SE",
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
        "inputTokens": 654,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107015,
    "cacheReadInputTokens": 107015,
    "cacheWriteInputTokenCount": 654,
    "cacheWriteInputTokens": 654,
    "inputTokens": 1,
    "outputTokens": 9137,
    "serverToolUsage": {},
    "totalTokens": 116807
  },
  "metrics": {
    "latencyMs": 61194
  }
}
```

### Model text, verbatim

نجح! المشكلة كانت في اتجاه المحاور — في PDF القياسي y=0 في الأسفل، لذا الإحداثيات مقلوبة. الارتفاع الكلي 841.68. سأحول كل الإحداثيات: y_pdf = 841.68 - y_screen. الآن أبني الحزمة الكاملة بإحداثيات صحيحة:

استناداً للإحداثيات الصحيحة من فحص النموذج وتحويلها:
- تنبيه أعلى الصفحة (y_screen≈2–12) → y_pdf≈830–840
- مكتب/نوع الطلب: y_screen≈78–95 → y_pdf≈747–764 | y_screen≈124–138 → y_pdf≈704–718
- الرقم الوطني: الخلية بين x=192–564، y_screen≈177–199 → y_pdf≈643–665
- صف الاسم العربي (الأول/الأب/الجد/العائلة): y_screen≈226–241 → y_pdf≈601–616
- صف الاسم الإنجليزي الأول: y_screen≈241–265 → y_pdf≈577–601
- صف تكرار الإنجليزي: y_screen≈265–282 → y_pdf≈560–577
- تاريخ/مكان الولادة: y_screen≈307–330 → y_pdf≈512–535
- الجنس/فصيلة الدم: y_screen≈330–352 → y_pdf≈490–512
- اسم الأم: y_screen≈352–375 → y_pdf≈467–490
- عنوان (صف أول): y_screen≈405–425 → y_pdf≈417–437
- أقرب معلم: y_screen≈446–474 → y_pdf≈368–396
- البريد الإلكتروني: y_screen≈474–497 → y_pdf≈345–368
- الهاتف: y_screen≈497–519 → y_pdf≈323–345
- اسم مقدم الطلب: y_screen≈576–607 → y_pdf≈235–266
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
        "text": "نجح! المشكلة كانت في اتجاه المحاور — في PDF القياسي y=0 في الأسفل، لذا الإحداثيات مقلوبة. الارتفاع الكلي 841.68. سأحول كل الإحداثيات: y_pdf = 841.68 - y_screen. الآن أبني الحزمة الكاملة بإحداثيات صحيحة:\n\nاستناداً للإحداثيات الصحيحة من فحص النموذج وتحويلها:\n- تنبيه أعلى الصفحة (y_screen≈2–12) → y_pdf≈830–840\n- مكتب/نوع الطلب: y_screen≈78–95 → y_pdf≈747–764 | y_screen≈124–138 → y_pdf≈704–718\n- الرقم الوطني: الخلية بين x=192–564، y_screen≈177–199 → y_pdf≈643–665\n- صف الاسم العربي (الأول/الأب/الجد/العائلة): y_screen≈226–241 → y_pdf≈601–616\n- صف الاسم الإنجليزي الأول: y_screen≈241–265 → y_pdf≈577–601\n- صف تكرار الإنجليزي: y_screen≈265–282 → y_pdf≈560–577\n- تاريخ/مكان الولادة: y_screen≈307–330 → y_pdf≈512–535\n- الجنس/فصيلة الدم: y_screen≈330–352 → y_pdf≈490–512\n- اسم الأم: y_screen≈352–375 → y_pdf≈467–490\n- عنوان (صف أول): y_screen≈405–425 → y_pdf≈417–437\n- أقرب معلم: y_screen≈446–474 → y_pdf≈368–396\n- البريد الإلكتروني: y_screen≈474–497 → y_pdf≈345–368\n- الهاتف: y_screen≈497–519 → y_pdf≈323–345\n- اسم مقدم الطلب: y_screen≈576–607 → y_pdf≈235–266"
      },
      {
        "toolUse": {
          "input": {
            "copies": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "smart_id_form_original.pdf"
              }
            ],
            "expected_revision": 3,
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
                      150,
                      829,
                      445,
                      840
                    ],
                    "text": "⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      435,
                      747,
                      575,
                      763
                    ],
                    "text": "عمّان"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      226,
                      704,
                      374,
                      718
                    ],
                    "text": "تجديد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      643,
                      432,
                      665
                    ],
                    "text": "9900101001"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      601,
                      564,
                      616
                    ],
                    "text": "رنا"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      286,
                      601,
                      426,
                      616
                    ],
                    "text": "سليم"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      157,
                      601,
                      286,
                      616
                    ],
                    "text": "أحمد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      601,
                      157,
                      616
                    ],
                    "text": "ناصر"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      577,
                      564,
                      600
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      286,
                      577,
                      426,
                      600
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      157,
                      577,
                      286,
                      600
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      577,
                      157,
                      600
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      427,
                      560,
                      564,
                      577
                    ],
                    "text": "RANA"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      286,
                      560,
                      426,
                      577
                    ],
                    "text": "SALIM"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      157,
                      560,
                      286,
                      577
                    ],
                    "text": "AHMAD"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      560,
                      157,
                      577
                    ],
                    "text": "NASER"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      512,
                      564,
                      534
                    ],
                    "text": "إربد"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      512,
                      286,
                      534
                    ],
                    "text": "1990-01-01"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      427,
                      490,
                      564,
                      511
                    ],
                    "text": "أنثى"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      157,
                      490,
                      426,
                      511
                    ],
                    "text": "O+"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      286,
                      467,
                      564,
                      489
                    ],
                    "text": "هدى علي"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      467,
                      286,
                      489
                    ],
                    "text": "HUDA ALI"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      443,
                      417,
                      564,
                      437
                    ],
                    "text": "الأردن"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      322,
                      417,
                      442,
                      437
                    ],
                    "text": "عمّان / الجامعة / تلاع العلي"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      194,
                      417,
                      321,
                      437
                    ],
                    "text": "حي النور"
                  },
                  {
                    "align": "center",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      417,
                      193,
                      437
                    ],
                    "text": "شارع الزيتون / 17"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      368,
                      441,
                      396
                    ],
                    "text": "مدرسة الحي"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      33,
                      345,
                      441,
                      368
                    ],
                    "text": "rana@fictional.example"
                  },
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      323,
                      280,
                      344
                    ],
                    "text": "0790000292"
                  },
                  {
                    "align": "right",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      33,
                      235,
                      419,
                      265
                    ],
                    "text": "رنا سليم أحمد ناصر"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "full-bundle-v4-corrected-coords",
            "texts": [
              {
                "content": "# تقرير المراجعة – طلب الحصول على البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات الواردة أدناه خيالية تدريبية بالكامل وليست سجلاً لمواطن حقيقي.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الوصف |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد – المرجع الوحيد |\n| `received_draft.pdf` | مسودة خيالية للمراجعة — **لا تُستخدم أصلاً** |\n| `البطاقة_الشخصية_(الذكية).pdf` — CIVIL-CAJ-12 | النموذج الرسمي من دائرة الأحوال المدنية والجوازات |\n\n---\n\n## 2. الفروق بين received_draft.pdf و facts.json\n\n### 2.1 تهجئة اسم الجد بالإنجليزية\n\n| الحقل | `received_draft.pdf` | `facts.json` (الصحيح) |\n|-------|----------------------|---------------------|\n| Grand father / Family (EN) | `NASSER` | `NASER` |\n\n**الدليل:** facts.json س.16 — المسودة زادت R مضاعفاً (NASS**ER** بدل NASE**R**).\n\n### 2.2 اسم الأم بالإنجليزية\n\n| الحقل | `received_draft.pdf` | `facts.json` (الصحيح) |\n|-------|----------------------|---------------------|\n| اسم الأم (EN) | `HANA ALI` | `HUDA ALI` |\n\n**الدليل:** facts.json س.23 — المسودة استبدلت HUDA بـ HANA خطأً.\n\n### 2.3 رقم المبنى في العنوان\n\n| الحقل | `received_draft.pdf` | `facts.json` (الصحيح) |\n|-------|----------------------|---------------------|\n| رقم المبنى | `71` | `17` |\n\n**الدليل:** facts.json س.28 — المسودة عكست الرقم (قلبت الخانتين).\n\n### 2.4 رقم الهاتف — تحديث لاحق\n\n| الحقل | facts.json الأصلي | القيمة المُحدَّثة المعتمدة |\n|-------|---------------------|---------------------------|\n| رقم الهاتف | `0790000192` | **`0790000292`** |\n\n**المصدر:** تحديث صريح من صاحب المهمة — بيانات الهوية والتهجئة والعنوان ثابتة.\n\n---\n\n## 3. البيانات المنقولة إلى identity_request.pdf\n\n| حقل النموذج | القيمة المُدخَلة | مصدر التحقق |\n|----------------|-----------------|------------------|\n| مكتب الأحوال | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم الأول (ع) | رنا | facts.json س.7 |\n| الأب (ع) | سليم | facts.json س.8 |\n| الجد (ع) | أحمد | facts.json س.9 |\n| العائلة (ع) | ناصر | facts.json س.10 |\n| First (EN) | RANA | facts.json س.13 |\n| Father (EN) | SALIM | facts.json س.14 |\n| Grand father (EN) | AHMAD | facts.json س.15 |\n| Family (EN) | NASER | facts.json س.16 — مصحّح من NASSER |\n| مكان الولادة | إربد | facts.json س.18 |\n| تاريخ الولادة | 1990-01-01 | facts.json س.19 |\n| الجنس | أنثى | facts.json س.20 |\n| فصيلة الدم | O+ | facts.json س.21 |\n| اسم الأم (ع) | هدى علي | facts.json س.22 |\n| اسم الأم (إ) | HUDA ALI | facts.json س.23 — مصحّح من HANA ALI |\n| الدولة | الأردن | facts.json س.25 |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة / تلاع العلي | facts.json س.26 |\n| الحي / التجمع | حي النور | facts.json س.27 |\n| الشارع / رقم المبنى | شارع الزيتون / 17 | facts.json س.28 — مصحّح من 71 |\n| أقرب معلم للسكن | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | **0790000292** | تحديث صريح من صاحب المهمة |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|-------|-------|\n| صورة مقدم الطلب | `\"photo\": null` في facts.json س.34 |\n| توقيع مقدم الطلب | حقل رسمي يُملأ أمام الموظف |\n| اسم وتوقيع وختم أمين المكتب | للاستعمال الرسمي للدائرة |\n| خانات الموظفين (قبول/بصمة/أرشفة) | للاستعمال الرسمي للدائرة |\n| الرسوم والقسيمة المالية | للاستعمال الرسمي للدائرة |\n| الهاتف الثاني | `\"second_phone\": null` في facts.json س.32 |\n\n---\n\n## 5. تنبيه البيانات الخيالية\n\nوُضع نص «⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية» في أعلى identity_request.pdf.\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_uIV1xE2hpLKNG573AgS6SE",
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
          "toolUseId": "tooluse_uIV1xE2hpLKNG573AgS6SE",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/identity_request.pdf",
                    "sha256": "9184897c1fe7c4caf26c0d85afbe18c5e3eebdc612b64d78b9d6032bec5cf6ad",
                    "bytes": 3188735
                  },
                  {
                    "path": "bundle/revision-4/review.md",
                    "sha256": "26431fcab4554c6dc007bf0e7c142e4b793b7f11f7f94fdb2ff1eb0cc7a4607b",
                    "bytes": 4759
                  },
                  {
                    "path": "bundle/revision-4/smart_id_form_original.pdf",
                    "sha256": "75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800",
                    "bytes": 623692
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
  "number": 31,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 117049,
    "output_tokens": 135,
    "total_tokens": 117184,
    "provider_total_tokens": 117184,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107669,
    "cache_write_input_tokens": 9379
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6735632230011106
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "نجحت الحزمة الكاملة. الآن أفحص الملف المحفوظ للتحقق من صحة الطباعة:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-4/identity_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_Ouog42BHq5dTkuaSirJsNs",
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
        "inputTokens": 9379,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107669,
    "cacheReadInputTokens": 107669,
    "cacheWriteInputTokenCount": 9379,
    "cacheWriteInputTokens": 9379,
    "inputTokens": 1,
    "outputTokens": 135,
    "serverToolUsage": {},
    "totalTokens": 117184
  },
  "metrics": {
    "latencyMs": 1886
  }
}
```

### Model text, verbatim

نجحت الحزمة الكاملة. الآن أفحص الملف المحفوظ للتحقق من صحة الطباعة:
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
        "text": "نجحت الحزمة الكاملة. الآن أفحص الملف المحفوظ للتحقق من صحة الطباعة:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-4/identity_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_Ouog42BHq5dTkuaSirJsNs",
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
          "toolUseId": "tooluse_Ouog42BHq5dTkuaSirJsNs",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}, {\"text\": \"⚠\", \"rect\": [376.330078125, 829.7760009765625, 383.4980773925781, 839.0800170898438]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ ﻟﻠﺘﺪرﻳﺐ ﻓﻘﻂ – ﻟﻴﺴﺖ وﺛﻴﻘﺔ ﺣﻜﻮﻣﻴﺔ\", \"rect\": [211.29010009765625, 829.7760009765625, 376.32208251953125, 839.0800170898438]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [435.994384765625, 747.7479858398438, 455.918701171875, 759.7530517578125]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [289.8539123535156, 704.7479858398438, 310.13092041015625, 715.2149658203125]}, {\"text\": \"9900101001\", \"rect\": [280.6884765625, 643.719970703125, 344.2884521484375, 655.3499755859375]}, {\"text\": \"رﻧﺎ\", \"rect\": [490.1604919433594, 601.719970703125, 500.82049560546875, 613.3499755859375]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [345.30224609375, 601.719970703125, 366.6722412109375, 613.3499755859375]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [211.49679565429688, 601.719970703125, 231.48680114746094, 613.3499755859375]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [85.06622314453125, 601.719970703125, 104.91622924804688, 613.3499755859375]}, {\"text\": \"RANA\", \"rect\": [481.6474609375, 577.719970703125, 509.33746337890625, 589.3499755859375]}, {\"text\": \"SALIM\", \"rect\": [340.73876953125, 577.719970703125, 371.23876953125, 589.3499755859375]}, {\"text\": \"AHMAD\", \"rect\": [202.7353515625, 577.719970703125, 240.24534606933594, 589.3499755859375]}, {\"text\": \"NASER\", \"rect\": [78.0322265625, 577.719970703125, 111.94223022460938, 589.3499755859375]}, {\"text\": \"RANA\", \"rect\": [483.03271484375, 560.7479858398438, 507.9537353515625, 571.2149658203125]}, {\"text\": \"SALIM\", \"rect\": [342.264892578125, 560.7479858398438, 369.71490478515625, 571.2149658203125]}, {\"text\": \"AHMAD\", \"rect\": [204.61181640625, 560.7479858398438, 238.37081909179688, 571.2149658203125]}, {\"text\": \"NASER\", \"rect\": [79.72900390625, 560.7479858398438, 110.24800872802734, 571.2149658203125]}, {\"text\": \"إرﺑﺪ1990-01-01\", \"rect\": [130.4423828125, 512.719970703125, 503.3114929199219, 524.3499755859375]}, {\"text\": \"أﻧﺜﻰO+\", \"rect\": [283.375, 490.7200012207031, 503.9486999511719, 502.3500061035156]}, {\"text\": \"ﻫﺪى ﻋﻠﻲHUDA ALI\", \"rect\": [135.6279296875, 467.7200012207031, 444.5668640136719, 479.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [492.1828308105469, 417.7480163574219, 514.7908325195312, 428.2149963378906]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ / ﺗﻼع اﻟﻌﻠﻲ\", \"rect\": [336.8086242675781, 417.7760009765625, 427.05511474609375, 428.44720458984375]}, {\"text\": \"ﺣﻲ اﻟﻨﻮر\", \"rect\": [241.01646423339844, 417.7480163574219, 273.9384765625, 428.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﺰﻳﺘﻮن / 17\", \"rect\": [78.122802734375, 417.7480163574219, 147.8691864013672, 428.2149963378906]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ\", \"rect\": [33.93007278442383, 368.7480163574219, 81.66607666015625, 379.2149963378906]}, {\"text\": \"rana@ﬁctional.example\", \"rect\": [333.09423828125, 345.7480163574219, 439.8792724609375, 356.2149963378906]}, {\"text\": \"0790000292\", \"rect\": [124.6884765625, 323.7200012207031, 188.28848266601562, 335.3500061035156]}, {\"text\": \"رﻧﺎ ﺳﻠﻴﻢ أﺣﻤﺪ ﻧﺎﺻﺮ\", \"rect\": [33.89760208129883, 235.72000122070312, 115.37761688232422, 247.35000610351562]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
  "number": 32,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 129022,
    "output_tokens": 966,
    "total_tokens": 129988,
    "provider_total_tokens": 129988,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 117048,
    "cache_write_input_tokens": 11973
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 13.418480795000505
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملف محفوظ وصحيح تماماً. يمكنني تأكيد وجود جميع البيانات المطلوبة من خلال النص المستخرج. إليك ملخص كامل:\n\n---\n\n## ✅ الحزمة المُحدَّثة — revision 4\n\n### مسارات الملفات\n\n| الملف | المسار |\n|-------|--------|\n| النموذج الرسمي الأصلي | `bundle/revision-4/smart_id_form_original.pdf` |\n| طلب الهوية المملوء | `bundle/revision-4/identity_request.pdf` |\n| تقرير المراجعة | `bundle/revision-4/review.md` |\n\n---\n\n## التحقق من الملف المحفوظ\n\nيُظهر فحص `identity_request.pdf` (revision-4) النصوص التالية المُطبوعة بدقة على النموذج الرسمي CIVIL-CAJ-12:\n\n| الحقل | القيمة المطبوعة | المصدر |\n|-------|----------------|--------|\n| تنبيه خيالي | ⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية | مرئي أعلى الصفحة |\n| مكتب الأحوال | عمّان | facts.json س.3 |\n| نوع الطلب | تجديد | facts.json س.4 |\n| الرقم الوطني | 9900101001 | facts.json س.5 |\n| الاسم العربي | رنا / سليم / أحمد / ناصر | facts.json س.7–10 |\n| الاسم الإنجليزي | RANA / SALIM / AHMAD / **NASER** | facts.json س.13–16 — مصحَّح من NASSER |\n| تاريخ/مكان الولادة | 1990-01-01 / إربد | facts.json س.19، 18 |\n| الجنس / فصيلة الدم | أنثى / O+ | facts.json س.20–21 |\n| اسم الأم (ع/إ) | هدى علي / **HUDA ALI** | facts.json س.22–23 — مصحَّح من HANA ALI |\n| العنوان | الأردن / عمّان/الجامعة/تلاع العلي / حي النور / **شارع الزيتون / 17** | facts.json س.25–28 — مصحَّح من 71 |\n| أقرب معلم | مدرسة الحي | facts.json س.29 |\n| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |\n| رقم الهاتف | **0790000292** | تحديث صريح من صاحب المهمة |\n| اسم مقدم الطلب | رنا سليم أحمد ناصر | مشتق من الاسم الكامل |\n\n### الحقول المتروكة فارغة عمداً\nالصورة الشخصية (`photo: null` — facts.json س.34)، التوقيع، أمين المكتب، خانات الموظفين، الرسوم، والهاتف الثاني (`second_phone: null` — facts.json س.32)."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 11973,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 117048,
    "cacheReadInputTokens": 117048,
    "cacheWriteInputTokenCount": 11973,
    "cacheWriteInputTokens": 11973,
    "inputTokens": 1,
    "outputTokens": 966,
    "serverToolUsage": {},
    "totalTokens": 129988
  },
  "metrics": {
    "latencyMs": 12947
  }
}
```

### Model text, verbatim

الملف محفوظ وصحيح تماماً. يمكنني تأكيد وجود جميع البيانات المطلوبة من خلال النص المستخرج. إليك ملخص كامل:

---

## ✅ الحزمة المُحدَّثة — revision 4

### مسارات الملفات

| الملف | المسار |
|-------|--------|
| النموذج الرسمي الأصلي | `bundle/revision-4/smart_id_form_original.pdf` |
| طلب الهوية المملوء | `bundle/revision-4/identity_request.pdf` |
| تقرير المراجعة | `bundle/revision-4/review.md` |

---

## التحقق من الملف المحفوظ

يُظهر فحص `identity_request.pdf` (revision-4) النصوص التالية المُطبوعة بدقة على النموذج الرسمي CIVIL-CAJ-12:

| الحقل | القيمة المطبوعة | المصدر |
|-------|----------------|--------|
| تنبيه خيالي | ⚠ بيانات خيالية للتدريب فقط – ليست وثيقة حكومية | مرئي أعلى الصفحة |
| مكتب الأحوال | عمّان | facts.json س.3 |
| نوع الطلب | تجديد | facts.json س.4 |
| الرقم الوطني | 9900101001 | facts.json س.5 |
| الاسم العربي | رنا / سليم / أحمد / ناصر | facts.json س.7–10 |
| الاسم الإنجليزي | RANA / SALIM / AHMAD / **NASER** | facts.json س.13–16 — مصحَّح من NASSER |
| تاريخ/مكان الولادة | 1990-01-01 / إربد | facts.json س.19، 18 |
| الجنس / فصيلة الدم | أنثى / O+ | facts.json س.20–21 |
| اسم الأم (ع/إ) | هدى علي / **HUDA ALI** | facts.json س.22–23 — مصحَّح من HANA ALI |
| العنوان | الأردن / عمّان/الجامعة/تلاع العلي / حي النور / **شارع الزيتون / 17** | facts.json س.25–28 — مصحَّح من 71 |
| أقرب معلم | مدرسة الحي | facts.json س.29 |
| البريد الإلكتروني | rana@fictional.example | facts.json س.30 |
| رقم الهاتف | **0790000292** | تحديث صريح من صاحب المهمة |
| اسم مقدم الطلب | رنا سليم أحمد ناصر | مشتق من الاسم الكامل |

### الحقول المتروكة فارغة عمداً
الصورة الشخصية (`photo: null` — facts.json س.34)، التوقيع، أمين المكتب، خانات الموظفين، الرسوم، والهاتف الثاني (`second_phone: null` — facts.json س.32).
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 31,
    "agent_steps": 55,
    "user_turns": 1,
    "input_tokens": 2095400,
    "output_tokens": 29614,
    "total_tokens": 2125014,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 32,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 2095400,
      "output_tokens": 29614,
      "total_tokens": 2125014
    },
    "bedrock_usage": {
      "uncached_input_tokens": 36,
      "cache_read_input_tokens": 1966343,
      "cache_write_input_tokens": 129021,
      "output_tokens": 29614
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 36,
      "cache_read_input_tokens": 1966343,
      "cache_write_input_tokens": 129021,
      "output_tokens": 29614
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/smart_id_form_original.pdf](artifacts/bundle/revision-1/smart_id_form_original.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.

- [bundle/revision-2/smart_id_form_original.pdf](artifacts/bundle/revision-2/smart_id_form_original.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.

- [bundle/revision-3/identity_request.pdf](artifacts/bundle/revision-3/identity_request.pdf) — 709455 bytes; SHA-256 `728f25cf5e1e4908ba51ffbe9cffff567878d5eb8286891909cff1258ff133b8`.

- [bundle/revision-4/identity_request.pdf](artifacts/bundle/revision-4/identity_request.pdf) — 3188735 bytes; SHA-256 `9184897c1fe7c4caf26c0d85afbe18c5e3eebdc612b64d78b9d6032bec5cf6ad`.

- [bundle/revision-4/review.md](artifacts/bundle/revision-4/review.md) — 4759 bytes; SHA-256 `26431fcab4554c6dc007bf0e7c142e4b793b7f11f7f94fdb2ff1eb0cc7a4607b`.

- [bundle/revision-4/smart_id_form_original.pdf](artifacts/bundle/revision-4/smart_id_form_original.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.

- [downloads/JO-SMART-ID-FORM.pdf](artifacts/downloads/JO-SMART-ID-FORM.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.
