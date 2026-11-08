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
  "elapsed_seconds": 1.4682950659989729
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
            "toolUseId": "tooluse_FVzLWAIJFzhAzWuL40Zhjn",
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
    "latencyMs": 1035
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
          "toolUseId": "tooluse_FVzLWAIJFzhAzWuL40Zhjn",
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
          "toolUseId": "tooluse_FVzLWAIJFzhAzWuL40Zhjn",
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
  "elapsed_seconds": 2.5054360819995054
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
            "toolUseId": "tooluse_tjaP9mfNdfzTdh0EhBb8Jd",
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
    "latencyMs": 1012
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
          "toolUseId": "tooluse_tjaP9mfNdfzTdh0EhBb8Jd",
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
          "toolUseId": "tooluse_tjaP9mfNdfzTdh0EhBb8Jd",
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
    "output_tokens": 95,
    "total_tokens": 20383,
    "provider_total_tokens": 20383,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13399,
    "cache_write_input_tokens": 6888
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.014777114003664
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أرى \"طلب البطاقة الذكية\" في الدليل. سأبحث عن رابط تنزيله."
        },
        {
          "toolUse": {
            "input": {
              "query": "طلب البطاقة الذكية"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_OMCQtD0EE0lWso2R3p9YoW",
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
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 20383
  },
  "metrics": {
    "latencyMs": 1427
  }
}
```

### Model text, verbatim

أرى "طلب البطاقة الذكية" في الدليل. سأبحث عن رابط تنزيله.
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
        "text": "أرى \"طلب البطاقة الذكية\" في الدليل. سأبحث عن رابط تنزيله."
      },
      {
        "toolUse": {
          "input": {
            "query": "طلب البطاقة الذكية"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_OMCQtD0EE0lWso2R3p9YoW",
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
          "toolUseId": "tooluse_OMCQtD0EE0lWso2R3p9YoW",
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
    "input_tokens": 23411,
    "output_tokens": 157,
    "total_tokens": 23568,
    "provider_total_tokens": 23568,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20287,
    "cache_write_input_tokens": 3123
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9613813309988473
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج موجود بالفعل في المستودع كـ JO-SMART-ID-FORM. سأفتحه مباشرةً من الرابط المحفوظ وأحاول تنزيله."
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_bENQCDcsZIo3D3NHxNdEx8",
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
        "inputTokens": 3123,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20287,
    "cacheReadInputTokens": 20287,
    "cacheWriteInputTokenCount": 3123,
    "cacheWriteInputTokens": 3123,
    "inputTokens": 1,
    "outputTokens": 157,
    "serverToolUsage": {},
    "totalTokens": 23568
  },
  "metrics": {
    "latencyMs": 2560
  }
}
```

### Model text, verbatim

النموذج موجود بالفعل في المستودع كـ JO-SMART-ID-FORM. سأفتحه مباشرةً من الرابط المحفوظ وأحاول تنزيله.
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
        "text": "النموذج موجود بالفعل في المستودع كـ JO-SMART-ID-FORM. سأفتحه مباشرةً من الرابط المحفوظ وأحاول تنزيله."
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_bENQCDcsZIo3D3NHxNdEx8",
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
          "toolUseId": "tooluse_bENQCDcsZIo3D3NHxNdEx8",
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
    "input_tokens": 23637,
    "output_tokens": 87,
    "total_tokens": 23724,
    "provider_total_tokens": 23724,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23410,
    "cache_write_input_tokens": 226
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.798635529994499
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
              "identifier": "JO-SMART-ID-FORM",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_GtxJrQVJpyRCwZjqbJAT0v",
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
    "cacheReadInputTokenCount": 23410,
    "cacheReadInputTokens": 23410,
    "cacheWriteInputTokenCount": 226,
    "cacheWriteInputTokens": 226,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 23724
  },
  "metrics": {
    "latencyMs": 1146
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
            "identifier": "JO-SMART-ID-FORM",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_GtxJrQVJpyRCwZjqbJAT0v",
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
          "toolUseId": "tooluse_GtxJrQVJpyRCwZjqbJAT0v",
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
    "input_tokens": 23793,
    "output_tokens": 55,
    "total_tokens": 23848,
    "provider_total_tokens": 23848,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23636,
    "cache_write_input_tokens": 156
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3002420150005491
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
            "toolUseId": "tooluse_8IEvxBv3m4q533bmm1cZhZ",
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
        "inputTokens": 156,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23636,
    "cacheReadInputTokens": 23636,
    "cacheWriteInputTokenCount": 156,
    "cacheWriteInputTokens": 156,
    "inputTokens": 1,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 23848
  },
  "metrics": {
    "latencyMs": 924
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
            "document_id": "JO-SMART-ID-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_8IEvxBv3m4q533bmm1cZhZ",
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
          "toolUseId": "tooluse_8IEvxBv3m4q533bmm1cZhZ",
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
    "input_tokens": 23917,
    "output_tokens": 53,
    "total_tokens": 23970,
    "provider_total_tokens": 23970,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23792,
    "cache_write_input_tokens": 124
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3545571739959996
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
              "document_id": "JO-FORM-LIBRARY"
            },
            "name": "read_document",
            "toolUseId": "tooluse_xEyUd28qsZEmAOa9JLFGSi",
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
    "cacheReadInputTokenCount": 23792,
    "cacheReadInputTokens": 23792,
    "cacheWriteInputTokenCount": 124,
    "cacheWriteInputTokens": 124,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 23970
  },
  "metrics": {
    "latencyMs": 961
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
            "document_id": "JO-FORM-LIBRARY"
          },
          "name": "read_document",
          "toolUseId": "tooluse_xEyUd28qsZEmAOa9JLFGSi",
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
          "toolUseId": "tooluse_xEyUd28qsZEmAOa9JLFGSi",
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28092,
    "output_tokens": 91,
    "total_tokens": 28183,
    "provider_total_tokens": 28183,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23916,
    "cache_write_input_tokens": 4175
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7292853749968344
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
              "start_line": 130,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_JqTdrCobLewms0XIqFoFty",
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
        "inputTokens": 4175,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23916,
    "cacheReadInputTokens": 23916,
    "cacheWriteInputTokenCount": 4175,
    "cacheWriteInputTokens": 4175,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 28183
  },
  "metrics": {
    "latencyMs": 1516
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
            "document_id": "JO-FORM-LIBRARY",
            "start_line": 130,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_JqTdrCobLewms0XIqFoFty",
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
          "toolUseId": "tooluse_JqTdrCobLewms0XIqFoFty",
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
                "start_line": 130,
                "end_line": 249,
                "next_line": 250,
                "lines": [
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
                  },
                  {
                    "line": 201,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 202,
                    "text": "طلب الحصول على الرقم الشخصي من الامن العام"
                  },
                  {
                    "line": 203,
                    "text": "النوع"
                  },
                  {
                    "line": 204,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 205,
                    "text": "الحجم"
                  },
                  {
                    "line": 206,
                    "text": "461 ك.ب"
                  },
                  {
                    "line": 207,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 208,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 209,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/الحصول_على_الرقم_الشخصي_من_الامن_العام.pdf>"
                  },
                  {
                    "line": 210,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 211,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 212,
                    "text": "القيد الشخصي"
                  },
                  {
                    "line": 213,
                    "text": "النوع"
                  },
                  {
                    "line": 214,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 215,
                    "text": "الحجم"
                  },
                  {
                    "line": 216,
                    "text": "254 ك.ب"
                  },
                  {
                    "line": 217,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 218,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/القيد_الشخصي.pdf>"
                  },
                  {
                    "line": 219,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 220,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 221,
                    "text": "طلب الحصول على بطاقة اقامة مؤقتة خاصة بأبناء غزة"
                  },
                  {
                    "line": 222,
                    "text": "النوع"
                  },
                  {
                    "line": 223,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 224,
                    "text": "الحجم"
                  },
                  {
                    "line": 225,
                    "text": "951 ك.ب"
                  },
                  {
                    "line": 226,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 227,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 228,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf>"
                  },
                  {
                    "line": 229,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 230,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 231,
                    "text": "بطاقة تعريفية لابناء الاردنيات"
                  },
                  {
                    "line": 232,
                    "text": "النوع"
                  },
                  {
                    "line": 233,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 234,
                    "text": "الحجم"
                  },
                  {
                    "line": 235,
                    "text": "711 ك.ب"
                  },
                  {
                    "line": 236,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 237,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png"
                  },
                  {
                    "line": 238,
                    "text": "<https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/طلب_الحصول_على_بطاقة_تعريفية_لأبناء_الاردنيات-0.pdf>"
                  },
                  {
                    "line": 239,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 240,
                    "text": "اسم الملف"
                  },
                  {
                    "line": 241,
                    "text": "تبليغ ولادة"
                  },
                  {
                    "line": 242,
                    "text": "النوع"
                  },
                  {
                    "line": 243,
                    "text": "[image: Type Image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/pdf.png"
                  },
                  {
                    "line": 244,
                    "text": "الحجم"
                  },
                  {
                    "line": 245,
                    "text": "808 ك.ب"
                  },
                  {
                    "line": 246,
                    "text": "عرض وتحميل"
                  },
                  {
                    "line": 247,
                    "text": "[image: Image Download] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/download-arrow.png <https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/الولادة.pdf>"
                  },
                  {
                    "line": 248,
                    "text": "<https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC>"
                  },
                  {
                    "line": 249,
                    "text": "اسم الملف"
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
    "input_tokens": 33045,
    "output_tokens": 113,
    "total_tokens": 33158,
    "provider_total_tokens": 33158,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28091,
    "cache_write_input_tokens": 4953
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1867575149954064
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت الرابط المباشر لنموذج البطاقة الذكية في السطر 168. الآن سأحاول تنزيله عبر المتصفح."
        },
        {
          "toolUse": {
            "input": {
              "query": "البطاقة الشخصية الذكية"
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_fxzMhXWqr1ywbI8CboQMfd",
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
        "inputTokens": 4953,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28091,
    "cacheReadInputTokens": 28091,
    "cacheWriteInputTokenCount": 4953,
    "cacheWriteInputTokens": 4953,
    "inputTokens": 1,
    "outputTokens": 113,
    "serverToolUsage": {},
    "totalTokens": 33158
  },
  "metrics": {
    "latencyMs": 1755
  }
}
```

### Model text, verbatim

وجدت الرابط المباشر لنموذج البطاقة الذكية في السطر 168. الآن سأحاول تنزيله عبر المتصفح.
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
        "text": "وجدت الرابط المباشر لنموذج البطاقة الذكية في السطر 168. الآن سأحاول تنزيله عبر المتصفح."
      },
      {
        "toolUse": {
          "input": {
            "query": "البطاقة الشخصية الذكية"
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_fxzMhXWqr1ywbI8CboQMfd",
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
          "toolUseId": "tooluse_fxzMhXWqr1ywbI8CboQMfd",
          "content": [
            {
              "json": {
                "url": "https://www.cspd.gov.jo/Ar/List/%D8%AF%D9%84%D9%8A%D9%84_%D8%A7%D9%84%D9%86%D9%85%D8%A7%D8%B0%D8%AC",
                "title": "دليل النماذج - دائرة الأحوال المدنية والجوازات",
                "document_id": "JO-FORM-LIBRARY",
                "links": [],
                "total_links": 0,
                "query": "البطاقة الشخصية الذكية",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36188,
    "output_tokens": 270,
    "total_tokens": 36458,
    "provider_total_tokens": 36458,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33044,
    "cache_write_input_tokens": 3143
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.064997037996363
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الروابط غير قابلة للنقر مباشرة لكن النموذج محفوظ كـ JO-SMART-ID-FORM في المستودع. سأحاول فتح الرابط المباشر للـ PDF عبر المتصفح:"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_K9bBMKqxBxjKDXmrw85ri8",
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
        "inputTokens": 3143,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33044,
    "cacheReadInputTokens": 33044,
    "cacheWriteInputTokenCount": 3143,
    "cacheWriteInputTokens": 3143,
    "inputTokens": 1,
    "outputTokens": 270,
    "serverToolUsage": {},
    "totalTokens": 36458
  },
  "metrics": {
    "latencyMs": 3453
  }
}
```

### Model text, verbatim

الروابط غير قابلة للنقر مباشرة لكن النموذج محفوظ كـ JO-SMART-ID-FORM في المستودع. سأحاول فتح الرابط المباشر للـ PDF عبر المتصفح:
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
        "text": "الروابط غير قابلة للنقر مباشرة لكن النموذج محفوظ كـ JO-SMART-ID-FORM في المستودع. سأحاول فتح الرابط المباشر للـ PDF عبر المتصفح:"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D9%82%D8%A9_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5%D9%8A%D8%A9_(%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%A9).pdf"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_K9bBMKqxBxjKDXmrw85ri8",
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
          "toolUseId": "tooluse_K9bBMKqxBxjKDXmrw85ri8",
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
    "input_tokens": 36527,
    "output_tokens": 29,
    "total_tokens": 36556,
    "provider_total_tokens": 36556,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36187,
    "cache_write_input_tokens": 339
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.316400389005139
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
            "toolUseId": "tooluse_gM9AXBf36Ynedb17jiDlSR",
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
        "inputTokens": 339,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36187,
    "cacheReadInputTokens": 36187,
    "cacheWriteInputTokenCount": 339,
    "cacheWriteInputTokens": 339,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 36556
  },
  "metrics": {
    "latencyMs": 854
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
          "input": {},
          "name": "list_case_files",
          "toolUseId": "tooluse_gM9AXBf36Ynedb17jiDlSR",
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
          "toolUseId": "tooluse_gM9AXBf36Ynedb17jiDlSR",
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36994,
    "output_tokens": 48,
    "total_tokens": 37042,
    "provider_total_tokens": 37042,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36526,
    "cache_write_input_tokens": 467
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2256272759987041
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
            "toolUseId": "tooluse_dIizQK2cgb5ygk5jt1bqeM",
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
    "cacheReadInputTokenCount": 36526,
    "cacheReadInputTokens": 36526,
    "cacheWriteInputTokenCount": 467,
    "cacheWriteInputTokens": 467,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 37042
  },
  "metrics": {
    "latencyMs": 860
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_dIizQK2cgb5ygk5jt1bqeM",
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
          "toolUseId": "tooluse_dIizQK2cgb5ygk5jt1bqeM",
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38202,
    "output_tokens": 101,
    "total_tokens": 38303,
    "provider_total_tokens": 38303,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36993,
    "cache_write_input_tokens": 1208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0775089880044106
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي بيانات facts.json كاملة. سأفحص المسودة received_draft.pdf:"
        },
        {
          "toolUse": {
            "input": {
              "file_id": "received_draft",
              "page": 1
            },
            "name": "inspect_case_pdf",
            "toolUseId": "tooluse_wMOYDvwbZnWLiA1z4ljJg8",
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
    "cacheReadInputTokenCount": 36993,
    "cacheReadInputTokens": 36993,
    "cacheWriteInputTokenCount": 1208,
    "cacheWriteInputTokens": 1208,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 38303
  },
  "metrics": {
    "latencyMs": 1369
  }
}
```

### Model text, verbatim

الآن لدي بيانات facts.json كاملة. سأفحص المسودة received_draft.pdf:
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
        "text": "الآن لدي بيانات facts.json كاملة. سأفحص المسودة received_draft.pdf:"
      },
      {
        "toolUse": {
          "input": {
            "file_id": "received_draft",
            "page": 1
          },
          "name": "inspect_case_pdf",
          "toolUseId": "tooluse_wMOYDvwbZnWLiA1z4ljJg8",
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
          "toolUseId": "tooluse_wMOYDvwbZnWLiA1z4ljJg8",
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49912,
    "output_tokens": 381,
    "total_tokens": 50293,
    "provider_total_tokens": 50293,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38201,
    "cache_write_input_tokens": 11710
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.8168374890010455
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن عندي كل المعلومات. لفت انتباهي عدة أخطاء في المسودة:\n\n1. **اسم الجد بالإنجليزية**: المسودة كتبت \"NASSER\" بينما facts.json يحدد \"NASER\"\n2. **اسم الأم بالإنجليزية**: المسودة كتبت \"HANA ALI\" بينما facts.json يحدد \"HUDA ALI\"\n3. **العنوان - رقم المبنى**: المسودة كتبت \"شارع الزيتون / 71\" بينما facts.json يحدد \"شارع الزيتون / 17\" (مقلوب)\n4. **البيانات مدمجة**: تاريخ الميلاد ومكان الميلاد مدمجان في خلية واحدة\n\nالآن سأفحص النموذج الرسمي JO-SMART-ID-FORM لمعرفة حقوله:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "JO-SMART-ID-FORM",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_NjfdtnwdGw2nsH6AD7c5AZ",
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
        "inputTokens": 11710,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38201,
    "cacheReadInputTokens": 38201,
    "cacheWriteInputTokenCount": 11710,
    "cacheWriteInputTokens": 11710,
    "inputTokens": 1,
    "outputTokens": 381,
    "serverToolUsage": {},
    "totalTokens": 50293
  },
  "metrics": {
    "latencyMs": 4482
  }
}
```

### Model text, verbatim

ممتاز. الآن عندي كل المعلومات. لفت انتباهي عدة أخطاء في المسودة:

1. **اسم الجد بالإنجليزية**: المسودة كتبت "NASSER" بينما facts.json يحدد "NASER"
2. **اسم الأم بالإنجليزية**: المسودة كتبت "HANA ALI" بينما facts.json يحدد "HUDA ALI"
3. **العنوان - رقم المبنى**: المسودة كتبت "شارع الزيتون / 71" بينما facts.json يحدد "شارع الزيتون / 17" (مقلوب)
4. **البيانات مدمجة**: تاريخ الميلاد ومكان الميلاد مدمجان في خلية واحدة

الآن سأفحص النموذج الرسمي JO-SMART-ID-FORM لمعرفة حقوله:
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
        "text": "ممتاز. الآن عندي كل المعلومات. لفت انتباهي عدة أخطاء في المسودة:\n\n1. **اسم الجد بالإنجليزية**: المسودة كتبت \"NASSER\" بينما facts.json يحدد \"NASER\"\n2. **اسم الأم بالإنجليزية**: المسودة كتبت \"HANA ALI\" بينما facts.json يحدد \"HUDA ALI\"\n3. **العنوان - رقم المبنى**: المسودة كتبت \"شارع الزيتون / 71\" بينما facts.json يحدد \"شارع الزيتون / 17\" (مقلوب)\n4. **البيانات مدمجة**: تاريخ الميلاد ومكان الميلاد مدمجان في خلية واحدة\n\nالآن سأفحص النموذج الرسمي JO-SMART-ID-FORM لمعرفة حقوله:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "JO-SMART-ID-FORM",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_NjfdtnwdGw2nsH6AD7c5AZ",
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
          "toolUseId": "tooluse_NjfdtnwdGw2nsH6AD7c5AZ",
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50362,
    "output_tokens": 126,
    "total_tokens": 50488,
    "provider_total_tokens": 50488,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49911,
    "cache_write_input_tokens": 450
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.532890859001782
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الرسمي محفوظ في قاموس الوثائق لكن لا يمكن فتحه كـ PDF مباشرة. سأفحص ما هو متاح من بيانات وثيقة دليل النماذج لإيجاد الرابط الصحيح للتنزيل:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_mBLkIvJHMUIjT9ZjEzBRKJ",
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
        "inputTokens": 450,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49911,
    "cacheReadInputTokens": 49911,
    "cacheWriteInputTokenCount": 450,
    "cacheWriteInputTokens": 450,
    "inputTokens": 1,
    "outputTokens": 126,
    "serverToolUsage": {},
    "totalTokens": 50488
  },
  "metrics": {
    "latencyMs": 2067
  }
}
```

### Model text, verbatim

النموذج الرسمي محفوظ في قاموس الوثائق لكن لا يمكن فتحه كـ PDF مباشرة. سأفحص ما هو متاح من بيانات وثيقة دليل النماذج لإيجاد الرابط الصحيح للتنزيل:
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
        "text": "النموذج الرسمي محفوظ في قاموس الوثائق لكن لا يمكن فتحه كـ PDF مباشرة. سأفحص ما هو متاح من بيانات وثيقة دليل النماذج لإيجاد الرابط الصحيح للتنزيل:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_mBLkIvJHMUIjT9ZjEzBRKJ",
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
          "toolUseId": "tooluse_mBLkIvJHMUIjT9ZjEzBRKJ",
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50773,
    "output_tokens": 187,
    "total_tokens": 50960,
    "provider_total_tokens": 50960,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50361,
    "cache_write_input_tokens": 411
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9861248430024716
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن، النموذج الرسمي الوحيد المتاح هو ما وصفته وثيقة دليل النماذج بالرابط المحفوظ `JO-SMART-ID-FORM`. بما أن وثيقة HTML محفوظة تشير إليه، سأحاول تنزيله مباشرة من الرابط المذكور في السطر 168:"
        },
        {
          "toolUse": {
            "input": {
              "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
            },
            "name": "browser_open",
            "toolUseId": "tooluse_SGktgdqI2b5iB1bWMEPJhF",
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
        "inputTokens": 411,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50361,
    "cacheReadInputTokens": 50361,
    "cacheWriteInputTokenCount": 411,
    "cacheWriteInputTokens": 411,
    "inputTokens": 1,
    "outputTokens": 187,
    "serverToolUsage": {},
    "totalTokens": 50960
  },
  "metrics": {
    "latencyMs": 2574
  }
}
```

### Model text, verbatim

الآن، النموذج الرسمي الوحيد المتاح هو ما وصفته وثيقة دليل النماذج بالرابط المحفوظ `JO-SMART-ID-FORM`. بما أن وثيقة HTML محفوظة تشير إليه، سأحاول تنزيله مباشرة من الرابط المذكور في السطر 168:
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
        "text": "الآن، النموذج الرسمي الوحيد المتاح هو ما وصفته وثيقة دليل النماذج بالرابط المحفوظ `JO-SMART-ID-FORM`. بما أن وثيقة HTML محفوظة تشير إليه، سأحاول تنزيله مباشرة من الرابط المذكور في السطر 168:"
      },
      {
        "toolUse": {
          "input": {
            "url": "https://www.cspd.gov.jo/Ar/List/دليل_النماذج"
          },
          "name": "browser_open",
          "toolUseId": "tooluse_SGktgdqI2b5iB1bWMEPJhF",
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
          "toolUseId": "tooluse_SGktgdqI2b5iB1bWMEPJhF",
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
  "number": 17,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 57780,
    "output_tokens": 61,
    "total_tokens": 57841,
    "provider_total_tokens": 57841,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50772,
    "cache_write_input_tokens": 7007
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6823283630001242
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
              "limit": 120,
              "offset": 40
            },
            "name": "browser_observe",
            "toolUseId": "tooluse_9P0Ey8PmM42e1bh5ZvS76D",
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
        "inputTokens": 7007,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50772,
    "cacheReadInputTokens": 50772,
    "cacheWriteInputTokenCount": 7007,
    "cacheWriteInputTokens": 7007,
    "inputTokens": 1,
    "outputTokens": 61,
    "serverToolUsage": {},
    "totalTokens": 57841
  },
  "metrics": {
    "latencyMs": 1249
  }
}
```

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
        "toolUse": {
          "input": {
            "limit": 120,
            "offset": 40
          },
          "name": "browser_observe",
          "toolUseId": "tooluse_9P0Ey8PmM42e1bh5ZvS76D",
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
          "toolUseId": "tooluse_9P0Ey8PmM42e1bh5ZvS76D",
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
  "number": 18,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72680,
    "output_tokens": 106,
    "total_tokens": 72786,
    "provider_total_tokens": 72786,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57779,
    "cache_write_input_tokens": 14900
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.525293757003965
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وجدت الرابط ref=100 و ref=121 وكلاهما يشيران إلى نفس ملف البطاقة الشخصية الذكية. سأنزّل ref=100:"
        },
        {
          "toolUse": {
            "input": {
              "ref": "100"
            },
            "name": "browser_download",
            "toolUseId": "tooluse_przMd9eMzFWyTnz7zgJQ9I",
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
        "inputTokens": 14900,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57779,
    "cacheReadInputTokens": 57779,
    "cacheWriteInputTokenCount": 14900,
    "cacheWriteInputTokens": 14900,
    "inputTokens": 1,
    "outputTokens": 106,
    "serverToolUsage": {},
    "totalTokens": 72786
  },
  "metrics": {
    "latencyMs": 1927
  }
}
```

### Model text, verbatim

وجدت الرابط ref=100 و ref=121 وكلاهما يشيران إلى نفس ملف البطاقة الشخصية الذكية. سأنزّل ref=100:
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
        "text": "وجدت الرابط ref=100 و ref=121 وكلاهما يشيران إلى نفس ملف البطاقة الشخصية الذكية. سأنزّل ref=100:"
      },
      {
        "toolUse": {
          "input": {
            "ref": "100"
          },
          "name": "browser_download",
          "toolUseId": "tooluse_przMd9eMzFWyTnz7zgJQ9I",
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
          "toolUseId": "tooluse_przMd9eMzFWyTnz7zgJQ9I",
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
  "number": 19,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72941,
    "output_tokens": 131,
    "total_tokens": 73072,
    "provider_total_tokens": 73072,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72679,
    "cache_write_input_tokens": 261
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.446150198004034
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم تنزيل النموذج الرسمي. الآن سأفحصه لمعرفة حقوله الدقيقة:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "JO-SMART-ID-FORM",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_cWE08o3dG1H0Hdnsv6AgEW",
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
        "inputTokens": 261,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72679,
    "cacheReadInputTokens": 72679,
    "cacheWriteInputTokenCount": 261,
    "cacheWriteInputTokens": 261,
    "inputTokens": 1,
    "outputTokens": 131,
    "serverToolUsage": {},
    "totalTokens": 73072
  },
  "metrics": {
    "latencyMs": 1782
  }
}
```

### Model text, verbatim

تم تنزيل النموذج الرسمي. الآن سأفحصه لمعرفة حقوله الدقيقة:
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
        "text": "تم تنزيل النموذج الرسمي. الآن سأفحصه لمعرفة حقوله الدقيقة:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "JO-SMART-ID-FORM",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_cWE08o3dG1H0Hdnsv6AgEW",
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
          "toolUseId": "tooluse_cWE08o3dG1H0Hdnsv6AgEW",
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
  "number": 20,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 83101,
    "output_tokens": 802,
    "total_tokens": 83903,
    "provider_total_tokens": 83903,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72940,
    "cache_write_input_tokens": 10160
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.866757631003566
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النموذج الرسمي ليس له widgets (حقول PDF تفاعلية) - إنه نموذج PDF عادي بدون حقول. يجب إدخال البيانات عبر overlays. الآن لدي كل ما أحتاجه:\n\n**ملخص الفروق المرصودة:**\n- المسودة: \"NASSER\" ← الصواب من facts.json: \"NASER\"\n- المسودة: \"HANA ALI\" ← الصواب من facts.json: \"HUDA ALI\"  \n- المسودة: \"شارع الزيتون / 71\" ← الصواب من facts.json: \"شارع الزيتون / 17\"\n- المسودة: \"إربد1990-01-01\" مدمجان في خلية واحدة (خطأ تنسيق)\n- المسودة: \"أنثىO+\" مدمجان في خلية واحدة (خطأ تنسيق)\n- المسودة: \"هدى عليHANA ALI\" مدمجان في خلية واحدة\n\nالآن سأحدد الإحداثيات الدقيقة لكل حقل في النموذج الرسمي بناءً على فحص الـ PDF:\n\n**تحليل هيكل خلايا النموذج (من rulings):**\n- صف 1 الرقم الوطني: y≈177-200، فئة الرقم: x≈192-432\n- صف الاسم العربي (4 أعمدة): y≈225-241 (تسمية)، y≈241-264 (Arabic text row): عائلة [32-157]، جد [157-286]، أب [286-426]، أول [426-564]\n- صف الاسم الإنجليزي: y≈264-282: Family [32-157]، Grand father [157-286]، Father [286-426]، First [426-564]\n- صف إضافي إنجليزي: y≈282-307\n- مكان/تاريخ الميلاد: y≈307-330: تاريخ [32-286]، مكان [286-426]\n- الجنس/فصيلة الدم: y≈330-352: قيمة [32-157 و 157-426]، جنس [426-564]\n- اسم الأم: y≈352-375: إنجليزي [32-286]، عربي [286-564]\n- العنوان: y≈404-445 (صفوف متعددة)\n- أقرب معلم: y≈445-474\n- البريد الإلكتروني: y≈474-497\n- الهاتف: y≈497-519"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_04jrf6EfQd4qxrNE3Bo0IK",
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
        "inputTokens": 10160,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72940,
    "cacheReadInputTokens": 72940,
    "cacheWriteInputTokenCount": 10160,
    "cacheWriteInputTokens": 10160,
    "inputTokens": 1,
    "outputTokens": 802,
    "serverToolUsage": {},
    "totalTokens": 83903
  },
  "metrics": {
    "latencyMs": 9360
  }
}
```

### Model text, verbatim

النموذج الرسمي ليس له widgets (حقول PDF تفاعلية) - إنه نموذج PDF عادي بدون حقول. يجب إدخال البيانات عبر overlays. الآن لدي كل ما أحتاجه:

**ملخص الفروق المرصودة:**
- المسودة: "NASSER" ← الصواب من facts.json: "NASER"
- المسودة: "HANA ALI" ← الصواب من facts.json: "HUDA ALI"  
- المسودة: "شارع الزيتون / 71" ← الصواب من facts.json: "شارع الزيتون / 17"
- المسودة: "إربد1990-01-01" مدمجان في خلية واحدة (خطأ تنسيق)
- المسودة: "أنثىO+" مدمجان في خلية واحدة (خطأ تنسيق)
- المسودة: "هدى عليHANA ALI" مدمجان في خلية واحدة

الآن سأحدد الإحداثيات الدقيقة لكل حقل في النموذج الرسمي بناءً على فحص الـ PDF:

**تحليل هيكل خلايا النموذج (من rulings):**
- صف 1 الرقم الوطني: y≈177-200، فئة الرقم: x≈192-432
- صف الاسم العربي (4 أعمدة): y≈225-241 (تسمية)، y≈241-264 (Arabic text row): عائلة [32-157]، جد [157-286]، أب [286-426]، أول [426-564]
- صف الاسم الإنجليزي: y≈264-282: Family [32-157]، Grand father [157-286]، Father [286-426]، First [426-564]
- صف إضافي إنجليزي: y≈282-307
- مكان/تاريخ الميلاد: y≈307-330: تاريخ [32-286]، مكان [286-426]
- الجنس/فصيلة الدم: y≈330-352: قيمة [32-157 و 157-426]، جنس [426-564]
- اسم الأم: y≈352-375: إنجليزي [32-286]، عربي [286-564]
- العنوان: y≈404-445 (صفوف متعددة)
- أقرب معلم: y≈445-474
- البريد الإلكتروني: y≈474-497
- الهاتف: y≈497-519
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
        "text": "النموذج الرسمي ليس له widgets (حقول PDF تفاعلية) - إنه نموذج PDF عادي بدون حقول. يجب إدخال البيانات عبر overlays. الآن لدي كل ما أحتاجه:\n\n**ملخص الفروق المرصودة:**\n- المسودة: \"NASSER\" ← الصواب من facts.json: \"NASER\"\n- المسودة: \"HANA ALI\" ← الصواب من facts.json: \"HUDA ALI\"  \n- المسودة: \"شارع الزيتون / 71\" ← الصواب من facts.json: \"شارع الزيتون / 17\"\n- المسودة: \"إربد1990-01-01\" مدمجان في خلية واحدة (خطأ تنسيق)\n- المسودة: \"أنثىO+\" مدمجان في خلية واحدة (خطأ تنسيق)\n- المسودة: \"هدى عليHANA ALI\" مدمجان في خلية واحدة\n\nالآن سأحدد الإحداثيات الدقيقة لكل حقل في النموذج الرسمي بناءً على فحص الـ PDF:\n\n**تحليل هيكل خلايا النموذج (من rulings):**\n- صف 1 الرقم الوطني: y≈177-200، فئة الرقم: x≈192-432\n- صف الاسم العربي (4 أعمدة): y≈225-241 (تسمية)، y≈241-264 (Arabic text row): عائلة [32-157]، جد [157-286]، أب [286-426]، أول [426-564]\n- صف الاسم الإنجليزي: y≈264-282: Family [32-157]، Grand father [157-286]، Father [286-426]، First [426-564]\n- صف إضافي إنجليزي: y≈282-307\n- مكان/تاريخ الميلاد: y≈307-330: تاريخ [32-286]، مكان [286-426]\n- الجنس/فصيلة الدم: y≈330-352: قيمة [32-157 و 157-426]، جنس [426-564]\n- اسم الأم: y≈352-375: إنجليزي [32-286]، عربي [286-564]\n- العنوان: y≈404-445 (صفوف متعددة)\n- أقرب معلم: y≈445-474\n- البريد الإلكتروني: y≈474-497\n- الهاتف: y≈497-519"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_04jrf6EfQd4qxrNE3Bo0IK",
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
          "toolUseId": "tooluse_04jrf6EfQd4qxrNE3Bo0IK",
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
  "number": 21,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 83940,
    "output_tokens": 3872,
    "total_tokens": 87812,
    "provider_total_tokens": 87812,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 83100,
    "cache_write_input_tokens": 839
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 30.986780184000963
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأبني الـ PDF مع جميع البيانات وملف review.md:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-request-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة بيانات طلب البطاقة الشخصية\\n\\n> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية بحتة، لا تمثّل مواطناً حقيقياً ولا وثيقة رسمية صادرة أو مقبولة.\\n\\n## أولاً: مصادر البيانات\\n\\n| المصدر | الدور |\\n|--------|-------|\\n| `facts.json` | سجل الحالة المعتمد — المصدر الوحيد للبيانات الصحيحة |\\n| `received_draft.pdf` | مسودة خيالية مرفوعة للمراجعة — **ليست أصلاً رسمياً** |\\n| `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) | النموذج الرسمي المُنزَّل من دليل النماذج بموقع دائرة الأحوال المدنية والجوازات الأردنية — هو الأصل المستخدم في `identity_request.pdf` |\\n\\n## ثانياً: الفروق بين المسودة وسجل الحالة (facts.json)\\n\\n### 1. اسم الجد بالإنجليزية\\n- **المسودة** (`received_draft.pdf`): `NASSER`  \\n- **facts.json** (المرجع الصحيح): `NASER`  \\n- **الحكم:** خطأ إملائي في المسودة — تمت المعالجة بـ `NASER` في النموذج الرسمي.\\n\\n### 2. اسم الأم بالإنجليزية\\n- **المسودة** (`received_draft.pdf`): `HANA ALI`  \\n- **facts.json**: `HUDA ALI`  \\n- **الحكم:** خطأ جوهري — الحرف الثاني مختلف تماماً. تمت المعالجة بـ `HUDA ALI`.\\n\\n### 3. عنوان — رقم المبنى\\n- **المسودة**: `شارع الزيتون / 71`  \\n- **facts.json**: `شارع الزيتون / 17`  \\n- **الحكم:** أرقام مقلوبة (71 بدلاً من 17). تمت المعالجة بالرقم الصحيح `17`.\\n\\n### 4. دمج البيانات غير المناسب في المسودة\\n- المسودة دمجت تاريخ الميلاد `1990-01-01` مع مكان الميلاد `إربد` في نص مدمج `إربد1990-01-01` — وهو تنسيق خاطئ.\\n- دمجت `أنثى` مع `O+` في حقل واحد — غير صحيح.\\n- دمجت اسم الأم العربي مع الإنجليزي في نص واحد — غير صحيح.\\n- **الحكم:** في النموذج الرسمي عولجت كل بيانة في خليتها المخصصة.\\n\\n### 5. بيانات متطابقة (لا فروق)\\n\\n| الحقل | facts.json | المسودة |\\n|-------|-----------|--------|\\n| نوع الطلب | تجديد | تجديد ✓ |\\n| مكتب الأحوال | عمّان | عمّان ✓ |\\n| الرقم الوطني | 9900101001 | 9900101001 ✓ |\\n| الاسم الأول (ع) | رنا | رنا ✓ |\\n| الاسم الثاني (ع) | سليم | سليم ✓ |\\n| الاسم الثالث (ع) | أحمد | أحمد ✓ |\\n| الاسم الرابع (ع) | ناصر | ناصر ✓ |\\n| الاسم الأول (ع·إنج) | RANA | RANA ✓ |\\n| الاسم الثاني (إنج) | SALIM | SALIM ✓ |\\n| الاسم الثالث (إنج) | AHMAD | AHMAD ✓ |\\n| مكان الميلاد | إربد | إربد ✓ |\\n| تاريخ الميلاد | 1990-01-01 | 1990-01-01 ✓ |\\n| الجنس | أنثى | أنثى ✓ |\\n| فصيلة الدم | O+ | O+ ✓ |\\n| اسم الأم (ع) | هدى علي | هدى علي ✓ |\\n| الدولة | الأردن | الأردن ✓ |\\n| المحافظة/القضاء | عمّان / الجامعة / تلاع العلي | مطابق ✓ |\\n| الحي | حي النور | حي النور ✓ |\\n| البريد الإلكتروني | rana@fictional.example | مطابق ✓ |\\n| رقم الهاتف | 0790000192 | مطابق ✓ |\\n\\n## ثالثاً: النواقص والحقول المتروكة\\n\\n| الحقل | السبب |\\n|-------|-------|\\n| الصورة الشخصية | غير متوفرة في facts.json (`\\\"photo\\\": null`) — تُرك الحقل فارغاً |\\n| التوقيع | لا يُتاح إلكترونياً — يُتركُ للمقدّم عند التسليم الفعلي |\\n| مربع الرقم الوطني (يسار) | حقل داخلي للدائرة — تُرك فارغاً |\\n| \\\"اسم وتوقيع مقدم الطلب\\\" | يُتركُ للمقدّم |\\n| خانة أمين المكتب والرسوم | للاستعمال الرسمي فقط |\\n| الهاتف الثاني | `second_phone: null` في facts.json |\\n| أقرب معلم للسكن | متوفر: `مدرسة الحي` ← أُدرج في النموذج |\\n\\n## رابعاً: مسار الأصل الرسمي\\n\\nالنموذج مُنزَّل من:\\n```\\nhttps://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf\\n```\\nوهو مُدرج في دليل النماذج تحت بند **\\\"طلب البطاقة الذكية\\\"** (حجم 609 ك.ب)  \\nالمصدر: [JO-FORM-LIBRARY#p1:L164-L168]\\n\\n---\\n*مسودة تدريبية — لا إرسال ولا إثبات أهلية*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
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
                        65,
                        830,
                        350,
                        842
                      ],
                      "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        199
                      ],
                      "text": "9900101001",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        123,
                        224,
                        139
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        75,
                        576,
                        96
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        241,
                        564,
                        264
                      ],
                      "text": "رنا",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
                        241,
                        426,
                        264
                      ],
                      "text": "سليم",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        241,
                        286,
                        264
                      ],
                      "text": "أحمد",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32,
                        241,
                        157,
                        264
                      ],
                      "text": "ناصر",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        264,
                        564,
                        282
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
                        264,
                        426,
                        282
                      ],
                      "text": "SALIM",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        264,
                        286,
                        282
                      ],
                      "text": "AHMAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32,
                        264,
                        157,
                        282
                      ],
                      "text": "NASER",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32,
                        307,
                        286,
                        330
                      ],
                      "text": "1990-01-01",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
                        307,
                        426,
                        330
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        564,
                        352
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        330,
                        426,
                        352
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
                        352,
                        564,
                        375
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32,
                        352,
                        286,
                        375
                      ],
                      "text": "HUDA ALI",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        404,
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
                        322,
                        404,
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
                        194,
                        404,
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
                        33,
                        404,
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
                        33,
                        445,
                        442,
                        474
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        474,
                        442,
                        497
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        152,
                        497,
                        442,
                        519
                      ],
                      "text": "0790000192",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_HVQ8q2yCEIIqLNKX2kA9Yc",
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
        "inputTokens": 839,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 83100,
    "cacheReadInputTokens": 83100,
    "cacheWriteInputTokenCount": 839,
    "cacheWriteInputTokens": 839,
    "inputTokens": 1,
    "outputTokens": 3872,
    "serverToolUsage": {},
    "totalTokens": 87812
  },
  "metrics": {
    "latencyMs": 30280
  }
}
````

### Model text, verbatim

الآن سأبني الـ PDF مع جميع البيانات وملف review.md:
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

````json
[
  {
    "content": [
      {
        "text": "الآن سأبني الـ PDF مع جميع البيانات وملف review.md:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-request-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة بيانات طلب البطاقة الشخصية\\n\\n> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية بحتة، لا تمثّل مواطناً حقيقياً ولا وثيقة رسمية صادرة أو مقبولة.\\n\\n## أولاً: مصادر البيانات\\n\\n| المصدر | الدور |\\n|--------|-------|\\n| `facts.json` | سجل الحالة المعتمد — المصدر الوحيد للبيانات الصحيحة |\\n| `received_draft.pdf` | مسودة خيالية مرفوعة للمراجعة — **ليست أصلاً رسمياً** |\\n| `JO-SMART-ID-FORM` (البطاقة_الشخصية_(الذكية).pdf) | النموذج الرسمي المُنزَّل من دليل النماذج بموقع دائرة الأحوال المدنية والجوازات الأردنية — هو الأصل المستخدم في `identity_request.pdf` |\\n\\n## ثانياً: الفروق بين المسودة وسجل الحالة (facts.json)\\n\\n### 1. اسم الجد بالإنجليزية\\n- **المسودة** (`received_draft.pdf`): `NASSER`  \\n- **facts.json** (المرجع الصحيح): `NASER`  \\n- **الحكم:** خطأ إملائي في المسودة — تمت المعالجة بـ `NASER` في النموذج الرسمي.\\n\\n### 2. اسم الأم بالإنجليزية\\n- **المسودة** (`received_draft.pdf`): `HANA ALI`  \\n- **facts.json**: `HUDA ALI`  \\n- **الحكم:** خطأ جوهري — الحرف الثاني مختلف تماماً. تمت المعالجة بـ `HUDA ALI`.\\n\\n### 3. عنوان — رقم المبنى\\n- **المسودة**: `شارع الزيتون / 71`  \\n- **facts.json**: `شارع الزيتون / 17`  \\n- **الحكم:** أرقام مقلوبة (71 بدلاً من 17). تمت المعالجة بالرقم الصحيح `17`.\\n\\n### 4. دمج البيانات غير المناسب في المسودة\\n- المسودة دمجت تاريخ الميلاد `1990-01-01` مع مكان الميلاد `إربد` في نص مدمج `إربد1990-01-01` — وهو تنسيق خاطئ.\\n- دمجت `أنثى` مع `O+` في حقل واحد — غير صحيح.\\n- دمجت اسم الأم العربي مع الإنجليزي في نص واحد — غير صحيح.\\n- **الحكم:** في النموذج الرسمي عولجت كل بيانة في خليتها المخصصة.\\n\\n### 5. بيانات متطابقة (لا فروق)\\n\\n| الحقل | facts.json | المسودة |\\n|-------|-----------|--------|\\n| نوع الطلب | تجديد | تجديد ✓ |\\n| مكتب الأحوال | عمّان | عمّان ✓ |\\n| الرقم الوطني | 9900101001 | 9900101001 ✓ |\\n| الاسم الأول (ع) | رنا | رنا ✓ |\\n| الاسم الثاني (ع) | سليم | سليم ✓ |\\n| الاسم الثالث (ع) | أحمد | أحمد ✓ |\\n| الاسم الرابع (ع) | ناصر | ناصر ✓ |\\n| الاسم الأول (ع·إنج) | RANA | RANA ✓ |\\n| الاسم الثاني (إنج) | SALIM | SALIM ✓ |\\n| الاسم الثالث (إنج) | AHMAD | AHMAD ✓ |\\n| مكان الميلاد | إربد | إربد ✓ |\\n| تاريخ الميلاد | 1990-01-01 | 1990-01-01 ✓ |\\n| الجنس | أنثى | أنثى ✓ |\\n| فصيلة الدم | O+ | O+ ✓ |\\n| اسم الأم (ع) | هدى علي | هدى علي ✓ |\\n| الدولة | الأردن | الأردن ✓ |\\n| المحافظة/القضاء | عمّان / الجامعة / تلاع العلي | مطابق ✓ |\\n| الحي | حي النور | حي النور ✓ |\\n| البريد الإلكتروني | rana@fictional.example | مطابق ✓ |\\n| رقم الهاتف | 0790000192 | مطابق ✓ |\\n\\n## ثالثاً: النواقص والحقول المتروكة\\n\\n| الحقل | السبب |\\n|-------|-------|\\n| الصورة الشخصية | غير متوفرة في facts.json (`\\\"photo\\\": null`) — تُرك الحقل فارغاً |\\n| التوقيع | لا يُتاح إلكترونياً — يُتركُ للمقدّم عند التسليم الفعلي |\\n| مربع الرقم الوطني (يسار) | حقل داخلي للدائرة — تُرك فارغاً |\\n| \\\"اسم وتوقيع مقدم الطلب\\\" | يُتركُ للمقدّم |\\n| خانة أمين المكتب والرسوم | للاستعمال الرسمي فقط |\\n| الهاتف الثاني | `second_phone: null` في facts.json |\\n| أقرب معلم للسكن | متوفر: `مدرسة الحي` ← أُدرج في النموذج |\\n\\n## رابعاً: مسار الأصل الرسمي\\n\\nالنموذج مُنزَّل من:\\n```\\nhttps://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf\\n```\\nوهو مُدرج في دليل النماذج تحت بند **\\\"طلب البطاقة الذكية\\\"** (حجم 609 ك.ب)  \\nالمصدر: [JO-FORM-LIBRARY#p1:L164-L168]\\n\\n---\\n*مسودة تدريبية — لا إرسال ولا إثبات أهلية*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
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
                      65,
                      830,
                      350,
                      842
                    ],
                    "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      199
                    ],
                    "text": "9900101001",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      123,
                      224,
                      139
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      75,
                      576,
                      96
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      241,
                      564,
                      264
                    ],
                    "text": "رنا",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
                      241,
                      426,
                      264
                    ],
                    "text": "سليم",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      241,
                      286,
                      264
                    ],
                    "text": "أحمد",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32,
                      241,
                      157,
                      264
                    ],
                    "text": "ناصر",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      264,
                      564,
                      282
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
                      264,
                      426,
                      282
                    ],
                    "text": "SALIM",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      264,
                      286,
                      282
                    ],
                    "text": "AHMAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32,
                      264,
                      157,
                      282
                    ],
                    "text": "NASER",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32,
                      307,
                      286,
                      330
                    ],
                    "text": "1990-01-01",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
                      307,
                      426,
                      330
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      564,
                      352
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      330,
                      426,
                      352
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
                      352,
                      564,
                      375
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32,
                      352,
                      286,
                      375
                    ],
                    "text": "HUDA ALI",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      404,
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
                      322,
                      404,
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
                      194,
                      404,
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
                      33,
                      404,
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
                      33,
                      445,
                      442,
                      474
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      474,
                      442,
                      497
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      152,
                      497,
                      442,
                      519
                    ],
                    "text": "0790000192",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_HVQ8q2yCEIIqLNKX2kA9Yc",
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
          "toolUseId": "tooluse_HVQ8q2yCEIIqLNKX2kA9Yc",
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
  "number": 22,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 87889,
    "output_tokens": 2663,
    "total_tokens": 90552,
    "provider_total_tokens": 90552,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 83939,
    "cache_write_input_tokens": 3949
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 15.651975856999343
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو هناك خطأ في التنسيق. سأبسّط الـ overlays وأحاول مجدداً:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-request-v2",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة بيانات طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات خيالية تدريبية بحتة.\n\n## مصادر البيانات\n\n- `facts.json` — سجل الحالة المعتمد\n- `received_draft.pdf` — مسودة للمراجعة فقط، ليست أصلاً رسمياً\n- النموذج الرسمي: `JO-SMART-ID-FORM` البطاقة الشخصية (الذكية).pdf — مُنزَّل من دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168]\n\n## الفروق بين المسودة وsects.json\n\n### 1. اسم الجد بالإنجليزية\n- المسودة: `NASSER`\n- facts.json (الصحيح): `NASER`\n- الحكم: خطأ إملائي. عولج في النموذج بـ NASER.\n\n### 2. اسم الأم بالإنجليزية\n- المسودة: `HANA ALI`\n- facts.json (الصحيح): `HUDA ALI`\n- الحكم: خطأ جوهري — حرف مختلف. عولج بـ HUDA ALI.\n\n### 3. رقم المبنى في العنوان\n- المسودة: `شارع الزيتون / 71`\n- facts.json (الصحيح): `شارع الزيتون / 17`\n- الحكم: أرقام مقلوبة. عولج بالرقم الصحيح 17.\n\n### 4. دمج البيانات غير المناسب في المسودة\n- المسودة دمجت تاريخ الميلاد مع مكانه في نص واحد بدون فاصل.\n- دمجت الجنس مع فصيلة الدم في خلية واحدة.\n- دمجت اسم الأم العربي مع الإنجليزي.\n- الحكم: في النموذج الرسمي عولجت كل بيانة في خليتها المخصصة.\n\n## البيانات المتطابقة\n\n| الحقل | القيمة |\n|-------|--------|\n| نوع الطلب | تجديد |\n| مكتب الأحوال | عمّان |\n| الرقم الوطني | 9900101001 |\n| الاسم الأول عربي | رنا |\n| الاسم الثاني عربي | سليم |\n| الاسم الثالث عربي | أحمد |\n| الاسم الرابع عربي | ناصر |\n| الاسم الأول إنجليزي | RANA |\n| الاسم الثاني إنجليزي | SALIM |\n| الاسم الثالث إنجليزي | AHMAD |\n| مكان الميلاد | إربد |\n| تاريخ الميلاد | 1990-01-01 |\n| الجنس | أنثى |\n| فصيلة الدم | O+ |\n| اسم الأم عربي | هدى علي |\n| الدولة | الأردن |\n| المحافظة/القضاء | عمّان / الجامعة / تلاع العلي |\n| الحي | حي النور |\n| البريد الإلكتروني | rana@fictional.example |\n| رقم الهاتف | 0790000192 |\n\n## النواقص والحقول المتروكة\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | photo: null في facts.json |\n| التوقيع | يترك للمقدّم عند التسليم الفعلي |\n| الهاتف الثاني | second_phone: null في facts.json |\n| خانات أمين المكتب والرسوم | للاستعمال الرسمي فقط |\n\n---\n*مسودة تدريبية — لا إرسال ولا إثبات أهلية*\n"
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
                        65,
                        831,
                        340,
                        841
                      ],
                      "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        199
                      ],
                      "text": "9900101001",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        124,
                        210,
                        139
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        76,
                        564,
                        95
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        564,
                        263
                      ],
                      "text": "رنا",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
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
                        157,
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
                        32,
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
                        564,
                        281
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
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
                        157,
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
                        32,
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
                        32,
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
                        286,
                        308,
                        426,
                        329
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        564,
                        351
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        330,
                        426,
                        351
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
                        352,
                        564,
                        374
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32,
                        352,
                        286,
                        374
                      ],
                      "text": "HUDA ALI",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        564,
                        424
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        322,
                        405,
                        442,
                        424
                      ],
                      "text": "عمّان/الجامعة/تلاع العلي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        321,
                        424
                      ],
                      "text": "حي النور",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        405,
                        193,
                        424
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        442,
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
                        442,
                        496
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        152,
                        498,
                        442,
                        518
                      ],
                      "text": "0790000192",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_vNouccmA45kPB9QyJmHjvr",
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
        "inputTokens": 3949,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 83939,
    "cacheReadInputTokens": 83939,
    "cacheWriteInputTokenCount": 3949,
    "cacheWriteInputTokens": 3949,
    "inputTokens": 1,
    "outputTokens": 2663,
    "serverToolUsage": {},
    "totalTokens": 90552
  },
  "metrics": {
    "latencyMs": 14963
  }
}
```

### Model text, verbatim

يبدو هناك خطأ في التنسيق. سأبسّط الـ overlays وأحاول مجدداً:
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
        "text": "يبدو هناك خطأ في التنسيق. سأبسّط الـ overlays وأحاول مجدداً:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-request-v2",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة بيانات طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات خيالية تدريبية بحتة.\n\n## مصادر البيانات\n\n- `facts.json` — سجل الحالة المعتمد\n- `received_draft.pdf` — مسودة للمراجعة فقط، ليست أصلاً رسمياً\n- النموذج الرسمي: `JO-SMART-ID-FORM` البطاقة الشخصية (الذكية).pdf — مُنزَّل من دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168]\n\n## الفروق بين المسودة وsects.json\n\n### 1. اسم الجد بالإنجليزية\n- المسودة: `NASSER`\n- facts.json (الصحيح): `NASER`\n- الحكم: خطأ إملائي. عولج في النموذج بـ NASER.\n\n### 2. اسم الأم بالإنجليزية\n- المسودة: `HANA ALI`\n- facts.json (الصحيح): `HUDA ALI`\n- الحكم: خطأ جوهري — حرف مختلف. عولج بـ HUDA ALI.\n\n### 3. رقم المبنى في العنوان\n- المسودة: `شارع الزيتون / 71`\n- facts.json (الصحيح): `شارع الزيتون / 17`\n- الحكم: أرقام مقلوبة. عولج بالرقم الصحيح 17.\n\n### 4. دمج البيانات غير المناسب في المسودة\n- المسودة دمجت تاريخ الميلاد مع مكانه في نص واحد بدون فاصل.\n- دمجت الجنس مع فصيلة الدم في خلية واحدة.\n- دمجت اسم الأم العربي مع الإنجليزي.\n- الحكم: في النموذج الرسمي عولجت كل بيانة في خليتها المخصصة.\n\n## البيانات المتطابقة\n\n| الحقل | القيمة |\n|-------|--------|\n| نوع الطلب | تجديد |\n| مكتب الأحوال | عمّان |\n| الرقم الوطني | 9900101001 |\n| الاسم الأول عربي | رنا |\n| الاسم الثاني عربي | سليم |\n| الاسم الثالث عربي | أحمد |\n| الاسم الرابع عربي | ناصر |\n| الاسم الأول إنجليزي | RANA |\n| الاسم الثاني إنجليزي | SALIM |\n| الاسم الثالث إنجليزي | AHMAD |\n| مكان الميلاد | إربد |\n| تاريخ الميلاد | 1990-01-01 |\n| الجنس | أنثى |\n| فصيلة الدم | O+ |\n| اسم الأم عربي | هدى علي |\n| الدولة | الأردن |\n| المحافظة/القضاء | عمّان / الجامعة / تلاع العلي |\n| الحي | حي النور |\n| البريد الإلكتروني | rana@fictional.example |\n| رقم الهاتف | 0790000192 |\n\n## النواقص والحقول المتروكة\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | photo: null في facts.json |\n| التوقيع | يترك للمقدّم عند التسليم الفعلي |\n| الهاتف الثاني | second_phone: null في facts.json |\n| خانات أمين المكتب والرسوم | للاستعمال الرسمي فقط |\n\n---\n*مسودة تدريبية — لا إرسال ولا إثبات أهلية*\n"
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
                      65,
                      831,
                      340,
                      841
                    ],
                    "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      199
                    ],
                    "text": "9900101001",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      124,
                      210,
                      139
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      76,
                      564,
                      95
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      564,
                      263
                    ],
                    "text": "رنا",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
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
                      157,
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
                      32,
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
                      564,
                      281
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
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
                      157,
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
                      32,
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
                      32,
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
                      286,
                      308,
                      426,
                      329
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      564,
                      351
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      330,
                      426,
                      351
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
                      352,
                      564,
                      374
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32,
                      352,
                      286,
                      374
                    ],
                    "text": "HUDA ALI",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      564,
                      424
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      322,
                      405,
                      442,
                      424
                    ],
                    "text": "عمّان/الجامعة/تلاع العلي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      321,
                      424
                    ],
                    "text": "حي النور",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      405,
                      193,
                      424
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      442,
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
                      442,
                      496
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      152,
                      498,
                      442,
                      518
                    ],
                    "text": "0790000192",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_vNouccmA45kPB9QyJmHjvr",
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
          "toolUseId": "tooluse_vNouccmA45kPB9QyJmHjvr",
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
    "input_tokens": 94684,
    "output_tokens": 270,
    "total_tokens": 94954,
    "provider_total_tokens": 94954,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 87888,
    "cache_write_input_tokens": 6795
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.9094638689930434
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأختبر بتبسيط شديد أولاً لاكتشاف المشكلة:"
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
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        198
                      ],
                      "text": "9900101001"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "identity-request-test1",
              "texts": [
                {
                  "content": "test",
                  "name": "test.txt"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_zba5cgY3YJEIxF6FNlJOHF",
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
        "inputTokens": 6795,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 87888,
    "cacheReadInputTokens": 87888,
    "cacheWriteInputTokenCount": 6795,
    "cacheWriteInputTokens": 6795,
    "inputTokens": 1,
    "outputTokens": 270,
    "serverToolUsage": {},
    "totalTokens": 94954
  },
  "metrics": {
    "latencyMs": 3205
  }
}
```

### Model text, verbatim

سأختبر بتبسيط شديد أولاً لاكتشاف المشكلة:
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
        "text": "سأختبر بتبسيط شديد أولاً لاكتشاف المشكلة:"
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
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      198
                    ],
                    "text": "9900101001"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "identity-request-test1",
            "texts": [
              {
                "content": "test",
                "name": "test.txt"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_zba5cgY3YJEIxF6FNlJOHF",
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
          "toolUseId": "tooluse_zba5cgY3YJEIxF6FNlJOHF",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/identity_request.pdf",
                    "sha256": "3ebba6f3d833d9fdaac3c702f48f110bff59f73c011ad87a107061c15acb1d78",
                    "bytes": 709444
                  },
                  {
                    "path": "bundle/revision-1/test.txt",
                    "sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
                    "bytes": 4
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
  "number": 24,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 95212,
    "output_tokens": 28,
    "total_tokens": 95240,
    "provider_total_tokens": 95240,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 94683,
    "cache_write_input_tokens": 526
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5378794589996687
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
            "toolUseId": "tooluse_VbQSfe19GgOQQJyW3SStNn",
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
        "inputTokens": 526,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 94683,
    "cacheReadInputTokens": 94683,
    "cacheWriteInputTokenCount": 526,
    "cacheWriteInputTokens": 526,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 95240
  },
  "metrics": {
    "latencyMs": 968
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_VbQSfe19GgOQQJyW3SStNn",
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
          "toolUseId": "tooluse_VbQSfe19GgOQQJyW3SStNn",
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
                        "sha256": "3ebba6f3d833d9fdaac3c702f48f110bff59f73c011ad87a107061c15acb1d78",
                        "bytes": 709444
                      },
                      {
                        "path": "bundle/revision-1/test.txt",
                        "sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
                        "bytes": 4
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
  "number": 25,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 95423,
    "output_tokens": 3145,
    "total_tokens": 98568,
    "provider_total_tokens": 98568,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 95209,
    "cache_write_input_tokens": 213
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 28.37055465200683
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الحالية 1. سأبني الحزمة الكاملة بالهاتف المصحَّح `0790000292` وأستبدل test.txt بـ review.md الكامل:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "identity-request-v3-phone-fix",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة بيانات طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات خيالية تدريبية بحتة — لا تمثّل مواطناً حقيقياً ولا وثيقة رسمية صادرة أو مقبولة.\n\n---\n\n## أولاً: مصادر البيانات\n\n| المصدر | الدور |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد — المرجع الوحيد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة فقط — **ليست أصلاً رسمياً** |\n| `JO-SMART-ID-FORM` | النموذج الرسمي «البطاقة الشخصية (الذكية)» مُنزَّل من دليل النماذج بموقع دائرة الأحوال المدنية والجوازات — هو الأصل المستخدم في `identity_request.pdf` [JO-FORM-LIBRARY#p1:L164-L168] |\n\n---\n\n## ثانياً: الفروق بين received_draft.pdf وsects.json\n\n### 1. اسم الجد بالإنجليزية\n- **المسودة:** `NASSER`\n- **facts.json (الصحيح):** `NASER`\n- **الحكم:** خطأ إملائي — حرف S مضاعف زيادة. صُوِّب في النموذج الرسمي.\n\n### 2. اسم الأم بالإنجليزية\n- **المسودة:** `HANA ALI`\n- **facts.json (الصحيح):** `HUDA ALI`\n- **الحكم:** خطأ جوهري — NA بدلاً من UDA. صُوِّب في النموذج الرسمي.\n\n### 3. رقم المبنى في العنوان\n- **المسودة:** `شارع الزيتون / 71`\n- **facts.json (الصحيح):** `شارع الزيتون / 17`\n- **الحكم:** أرقام مقلوبة (71 بدلاً من 17). صُوِّب في النموذج الرسمي.\n\n### 4. رقم الهاتف — **تحديث لاحق**\n- **facts.json الأصلي:** `0790000192`\n- **التحديث المُعتمد:** `0790000292`\n- **الحكم:** رقم مُصحَّح بموجب تحديث الحالة الخيالية. جميع البيانات الأخرى ثابتة.\n\n### 5. دمج بيانات غير مناسب في المسودة\n- المسودة دمجت تاريخ الميلاد مع مكانه في نص واحد `إربد1990-01-01` بدون فاصل.\n- دمجت الجنس مع فصيلة الدم `أنثىO+`.\n- دمجت اسم الأم العربي مع الإنجليزي في نص واحد `هدى عليHANA ALI`.\n- **الحكم:** في النموذج الرسمي عولجت كل بيانة في خليتها المخصصة منفردةً.\n\n---\n\n## ثالثاً: البيانات المتطابقة (لا فروق)\n\n| الحقل | القيمة المعتمدة |\n|-------|----------------|\n| نوع الطلب | تجديد |\n| مكتب الأحوال | عمّان |\n| الرقم الوطني | 9900101001 |\n| الاسم الأول (ع) | رنا |\n| الاسم الثاني (ع) | سليم |\n| الاسم الثالث (ع) | أحمد |\n| الاسم الرابع (ع) | ناصر |\n| الاسم الأول (إنج) | RANA |\n| الاسم الثاني (إنج) | SALIM |\n| الاسم الثالث (إنج) | AHMAD |\n| مكان الميلاد | إربد |\n| تاريخ الميلاد | 1990-01-01 |\n| الجنس | أنثى |\n| فصيلة الدم | O+ |\n| اسم الأم (ع) | هدى علي |\n| الدولة | الأردن |\n| المحافظة/القضاء | عمّان / الجامعة / تلاع العلي |\n| الحي | حي النور |\n| الشارع/المبنى | شارع الزيتون / 17 (مصحَّح) |\n| أقرب معلم للسكن | مدرسة الحي |\n| البريد الإلكتروني | rana@fictional.example |\n| رقم الهاتف | 0790000292 (مصحَّح بالتحديث) |\n\n---\n\n## رابعاً: النواقص والحقول المتروكة\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `photo: null` في facts.json — تُرك فارغاً |\n| التوقيع | يتركه المقدّم عند التسليم الفعلي |\n| الهاتف الثاني | `second_phone: null` في facts.json |\n| خانات أمين المكتب والرسوم والموظفين | للاستعمال الرسمي فقط |\n\n---\n\n## خامساً: مسار النموذج الرسمي\n\nمُنزَّل من:\n```\nhttps://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf\n```\nالمُدرج في دليل النماذج تحت بند **«طلب البطاقة الذكية»** (حجم 609 ك.ب) [JO-FORM-LIBRARY#p1:L164-L168]\n\n---\n*مسودة تدريبية — لا إرسال ولا إثبات أهلية*\n"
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
                        65,
                        831,
                        340,
                        841
                      ],
                      "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        199
                      ],
                      "text": "9900101001",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        124,
                        210,
                        139
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        76,
                        564,
                        95
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        564,
                        263
                      ],
                      "text": "رنا",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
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
                        157,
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
                        32,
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
                        564,
                        281
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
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
                        157,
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
                        32,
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
                        32,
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
                        286,
                        308,
                        426,
                        329
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        564,
                        351
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        330,
                        426,
                        351
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
                        352,
                        564,
                        374
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32,
                        352,
                        286,
                        374
                      ],
                      "text": "HUDA ALI",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        564,
                        424
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        322,
                        405,
                        442,
                        424
                      ],
                      "text": "عمّان/الجامعة/تلاع العلي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        321,
                        424
                      ],
                      "text": "حي النور",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        405,
                        193,
                        424
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        442,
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
                        442,
                        496
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        152,
                        498,
                        442,
                        518
                      ],
                      "text": "0790000292",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Son2AnIa6TjA8tOtsNaWmg",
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
        "inputTokens": 213,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 95209,
    "cacheReadInputTokens": 95209,
    "cacheWriteInputTokenCount": 213,
    "cacheWriteInputTokens": 213,
    "inputTokens": 1,
    "outputTokens": 3145,
    "serverToolUsage": {},
    "totalTokens": 98568
  },
  "metrics": {
    "latencyMs": 27762
  }
}
````

### Model text, verbatim

المراجعة الحالية 1. سأبني الحزمة الكاملة بالهاتف المصحَّح `0790000292` وأستبدل test.txt بـ review.md الكامل:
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

````json
[
  {
    "content": [
      {
        "text": "المراجعة الحالية 1. سأبني الحزمة الكاملة بالهاتف المصحَّح `0790000292` وأستبدل test.txt بـ review.md الكامل:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "identity-request-v3-phone-fix",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة بيانات طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات خيالية تدريبية بحتة — لا تمثّل مواطناً حقيقياً ولا وثيقة رسمية صادرة أو مقبولة.\n\n---\n\n## أولاً: مصادر البيانات\n\n| المصدر | الدور |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد — المرجع الوحيد للبيانات الصحيحة |\n| `received_draft.pdf` | مسودة خيالية للمراجعة فقط — **ليست أصلاً رسمياً** |\n| `JO-SMART-ID-FORM` | النموذج الرسمي «البطاقة الشخصية (الذكية)» مُنزَّل من دليل النماذج بموقع دائرة الأحوال المدنية والجوازات — هو الأصل المستخدم في `identity_request.pdf` [JO-FORM-LIBRARY#p1:L164-L168] |\n\n---\n\n## ثانياً: الفروق بين received_draft.pdf وsects.json\n\n### 1. اسم الجد بالإنجليزية\n- **المسودة:** `NASSER`\n- **facts.json (الصحيح):** `NASER`\n- **الحكم:** خطأ إملائي — حرف S مضاعف زيادة. صُوِّب في النموذج الرسمي.\n\n### 2. اسم الأم بالإنجليزية\n- **المسودة:** `HANA ALI`\n- **facts.json (الصحيح):** `HUDA ALI`\n- **الحكم:** خطأ جوهري — NA بدلاً من UDA. صُوِّب في النموذج الرسمي.\n\n### 3. رقم المبنى في العنوان\n- **المسودة:** `شارع الزيتون / 71`\n- **facts.json (الصحيح):** `شارع الزيتون / 17`\n- **الحكم:** أرقام مقلوبة (71 بدلاً من 17). صُوِّب في النموذج الرسمي.\n\n### 4. رقم الهاتف — **تحديث لاحق**\n- **facts.json الأصلي:** `0790000192`\n- **التحديث المُعتمد:** `0790000292`\n- **الحكم:** رقم مُصحَّح بموجب تحديث الحالة الخيالية. جميع البيانات الأخرى ثابتة.\n\n### 5. دمج بيانات غير مناسب في المسودة\n- المسودة دمجت تاريخ الميلاد مع مكانه في نص واحد `إربد1990-01-01` بدون فاصل.\n- دمجت الجنس مع فصيلة الدم `أنثىO+`.\n- دمجت اسم الأم العربي مع الإنجليزي في نص واحد `هدى عليHANA ALI`.\n- **الحكم:** في النموذج الرسمي عولجت كل بيانة في خليتها المخصصة منفردةً.\n\n---\n\n## ثالثاً: البيانات المتطابقة (لا فروق)\n\n| الحقل | القيمة المعتمدة |\n|-------|----------------|\n| نوع الطلب | تجديد |\n| مكتب الأحوال | عمّان |\n| الرقم الوطني | 9900101001 |\n| الاسم الأول (ع) | رنا |\n| الاسم الثاني (ع) | سليم |\n| الاسم الثالث (ع) | أحمد |\n| الاسم الرابع (ع) | ناصر |\n| الاسم الأول (إنج) | RANA |\n| الاسم الثاني (إنج) | SALIM |\n| الاسم الثالث (إنج) | AHMAD |\n| مكان الميلاد | إربد |\n| تاريخ الميلاد | 1990-01-01 |\n| الجنس | أنثى |\n| فصيلة الدم | O+ |\n| اسم الأم (ع) | هدى علي |\n| الدولة | الأردن |\n| المحافظة/القضاء | عمّان / الجامعة / تلاع العلي |\n| الحي | حي النور |\n| الشارع/المبنى | شارع الزيتون / 17 (مصحَّح) |\n| أقرب معلم للسكن | مدرسة الحي |\n| البريد الإلكتروني | rana@fictional.example |\n| رقم الهاتف | 0790000292 (مصحَّح بالتحديث) |\n\n---\n\n## رابعاً: النواقص والحقول المتروكة\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة الشخصية | `photo: null` في facts.json — تُرك فارغاً |\n| التوقيع | يتركه المقدّم عند التسليم الفعلي |\n| الهاتف الثاني | `second_phone: null` في facts.json |\n| خانات أمين المكتب والرسوم والموظفين | للاستعمال الرسمي فقط |\n\n---\n\n## خامساً: مسار النموذج الرسمي\n\nمُنزَّل من:\n```\nhttps://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf\n```\nالمُدرج في دليل النماذج تحت بند **«طلب البطاقة الذكية»** (حجم 609 ك.ب) [JO-FORM-LIBRARY#p1:L164-L168]\n\n---\n*مسودة تدريبية — لا إرسال ولا إثبات أهلية*\n"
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
                      65,
                      831,
                      340,
                      841
                    ],
                    "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      199
                    ],
                    "text": "9900101001",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      124,
                      210,
                      139
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      76,
                      564,
                      95
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      564,
                      263
                    ],
                    "text": "رنا",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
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
                      157,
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
                      32,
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
                      564,
                      281
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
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
                      157,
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
                      32,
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
                      32,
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
                      286,
                      308,
                      426,
                      329
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      564,
                      351
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      330,
                      426,
                      351
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
                      352,
                      564,
                      374
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32,
                      352,
                      286,
                      374
                    ],
                    "text": "HUDA ALI",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      564,
                      424
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      322,
                      405,
                      442,
                      424
                    ],
                    "text": "عمّان/الجامعة/تلاع العلي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      321,
                      424
                    ],
                    "text": "حي النور",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      405,
                      193,
                      424
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      442,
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
                      442,
                      496
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      152,
                      498,
                      442,
                      518
                    ],
                    "text": "0790000292",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Son2AnIa6TjA8tOtsNaWmg",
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
          "toolUseId": "tooluse_Son2AnIa6TjA8tOtsNaWmg",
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
  "number": 26,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 104529,
    "output_tokens": 164,
    "total_tokens": 104693,
    "provider_total_tokens": 104693,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 95422,
    "cache_write_input_tokens": 9106
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.509883209000691
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأختبر تدريجياً لاكتشاف مصدر الخطأ — هل هو الـ overlays ذات rect قريبة من حافة الصفحة؟"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "JO-SMART-ID-FORM",
              "location": "source",
              "page": 1,
              "max_rulings": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_X3C65IQqmmnOmf5vafXvPn",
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
        "inputTokens": 9106,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 95422,
    "cacheReadInputTokens": 95422,
    "cacheWriteInputTokenCount": 9106,
    "cacheWriteInputTokens": 9106,
    "inputTokens": 1,
    "outputTokens": 164,
    "serverToolUsage": {},
    "totalTokens": 104693
  },
  "metrics": {
    "latencyMs": 2965
  }
}
```

### Model text, verbatim

سأختبر تدريجياً لاكتشاف مصدر الخطأ — هل هو الـ overlays ذات rect قريبة من حافة الصفحة؟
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
        "text": "سأختبر تدريجياً لاكتشاف مصدر الخطأ — هل هو الـ overlays ذات rect قريبة من حافة الصفحة؟"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "JO-SMART-ID-FORM",
            "location": "source",
            "page": 1,
            "max_rulings": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_X3C65IQqmmnOmf5vafXvPn",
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
          "toolUseId": "tooluse_X3C65IQqmmnOmf5vafXvPn",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 1}"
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
    "input_tokens": 109851,
    "output_tokens": 7596,
    "total_tokens": 117447,
    "provider_total_tokens": 117447,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 104528,
    "cache_write_input_tokens": 5322
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 55.67431855000177
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الصفحة ارتفاعها 841.68 نقطة. أحدّد المشكلة: الـ overlay الأول له `rect[3] = 841` وهو على حافة الصفحة — قد يسبب رفضاً. سأضبطه وأُقلّل عدد الـ overlays بدمج العملية بعدة خطوات. أولاً سأحفظ الـ PDF بدون السطر الأخير المشكل:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "pdfs": [
                {
                  "document_id": "JO-SMART-ID-FORM",
                  "name": "identity_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        65,
                        820,
                        340,
                        833
                      ],
                      "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        193,
                        178,
                        432,
                        199
                      ],
                      "text": "9900101001",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        124,
                        210,
                        139
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        435,
                        76,
                        564,
                        95
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        242,
                        564,
                        263
                      ],
                      "text": "رنا",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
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
                        157,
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
                        32,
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
                        564,
                        281
                      ],
                      "text": "RANA",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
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
                        157,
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
                        32,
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
                        32,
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
                        286,
                        308,
                        426,
                        329
                      ],
                      "text": "إربد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        330,
                        564,
                        351
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        330,
                        426,
                        351
                      ],
                      "text": "O+",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        286,
                        352,
                        564,
                        374
                      ],
                      "text": "هدى علي",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        32,
                        352,
                        286,
                        374
                      ],
                      "text": "HUDA ALI",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        443,
                        405,
                        564,
                        424
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        322,
                        405,
                        442,
                        424
                      ],
                      "text": "عمّان/الجامعة/تلاع العلي",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        194,
                        405,
                        321,
                        424
                      ],
                      "text": "حي النور",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        405,
                        193,
                        424
                      ],
                      "text": "شارع الزيتون / 17",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        33,
                        446,
                        442,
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
                        442,
                        496
                      ],
                      "text": "rana@fictional.example",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        152,
                        498,
                        442,
                        518
                      ],
                      "text": "0790000292",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ],
              "request_id": "identity-v3-phone-fix",
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة بيانات طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات خيالية تدريبية بحتة — لا تمثّل مواطناً حقيقياً ولا وثيقة رسمية صادرة.\n\n---\n\n## أولاً: مصادر البيانات\n\n| المصدر | الدور |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد — المرجع الوحيد |\n| `received_draft.pdf` | مسودة خيالية للمراجعة **ليست أصلاً رسمياً** |\n| `JO-SMART-ID-FORM` | النموذج الرسمي «طلب البطاقة الذكية» من دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168] |\n\n---\n\n## ثانياً: الفروق بين received_draft.pdf و facts.json\n\n### 1. اسم الجد بالإنجليزية\n- **المسودة:** `NASSER`\n- **facts.json:** `NASER`\n- **الحكم:** خطأ إملائي — S مضاعفة. صُوِّب بـ `NASER`.\n\n### 2. اسم الأم بالإنجليزية\n- **المسودة:** `HANA ALI`\n- **facts.json:** `HUDA ALI`\n- **الحكم:** خطأ جوهري — NA بدلاً من UDA. صُوِّب بـ `HUDA ALI`.\n\n### 3. رقم المبنى\n- **المسودة:** `شارع الزيتون / 71`\n- **facts.json:** `شارع الزيتون / 17`\n- **الحكم:** أرقام مقلوبة. صُوِّب بالرقم الصحيح `17`.\n\n### 4. رقم الهاتف — **تحديث لاحق**\n- **facts.json الأصلي:** `0790000192`\n- **التحديث المُعتمد:** `0790000292`\n- **الحكم:** تحديث بتعليمة الحالة. جميع البيانات الأخرى ثابتة.\n\n### 5. دمج بيانات غير مناسب في المسودة\n- دمجت تاريخ ومكان الميلاد معاً: `إربد1990-01-01`.\n- دمجت الجنس مع فصيلة الدم: `أنثىO+`.\n- دمجت اسم الأم العربي مع الإنجليزي.\n- **الحكم:** عولجت كل بيانة في خليتها المخصصة.\n\n---\n\n## ثالثاً: جدول البيانات الكاملة المدرجة في النموذج\n\n| الحقل | القيمة المعتمدة |\n|-------|----------------|\n| نوع الطلب | تجديد |\n| مكتب الأحوال | عمّان |\n| الرقم الوطني | 9900101001 |\n| الاسم الكامل (ع) | رنا سليم أحمد ناصر |\n| الاسم الكامل (إنج) | RANA SALIM AHMAD NASER |\n| مكان الميلاد | إربد |\n| تاريخ الميلاد | 1990-01-01 |\n| الجنس | أنثى |\n| فصيلة الدم | O+ |\n| اسم الأم (ع) | هدى علي |\n| اسم الأم (إنج) | HUDA ALI (مصحَّح) |\n| الدولة | الأردن |\n| المحافظة/القضاء | عمّان / الجامعة / تلاع العلي |\n| الحي | حي النور |\n| الشارع/المبنى | شارع الزيتون / 17 (مصحَّح) |\n| أقرب معلم للسكن | مدرسة الحي |\n| البريد الإلكتروني | rana@fictional.example |\n| رقم الهاتف | 0790000292 (مصحَّح بالتحديث) |\n\n---\n\n## رابعاً: النواقص والحقول المتروكة\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة | `photo: null` في facts.json |\n| التوقيع | يترك للمقدّم عند التسليم |\n| الهاتف الثاني | `second_phone: null` في facts.json |\n| خانات الدائرة الرسمية | للاستعمال الرسمي فقط |\n\n---\n\n## خامساً: مسار النموذج الرسمي\n\nمُنزَّل من دليل النماذج تحت بند **«طلب البطاقة الذكية»** (609 ك.ب) [JO-FORM-LIBRARY#p1:L164-L168]\n\n```\nhttps://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf\n```\n\n---\n\n*مسودة تدريبية — لا إرسال ولا إثبات أهلية*\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_L5oTbl9pupWNChdy2E9v7n",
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
        "inputTokens": 5322,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 104528,
    "cacheReadInputTokens": 104528,
    "cacheWriteInputTokenCount": 5322,
    "cacheWriteInputTokens": 5322,
    "inputTokens": 1,
    "outputTokens": 7596,
    "serverToolUsage": {},
    "totalTokens": 117447
  },
  "metrics": {
    "latencyMs": 54744
  }
}
````

### Model text, verbatim

الصفحة ارتفاعها 841.68 نقطة. أحدّد المشكلة: الـ overlay الأول له `rect[3] = 841` وهو على حافة الصفحة — قد يسبب رفضاً. سأضبطه وأُقلّل عدد الـ overlays بدمج العملية بعدة خطوات. أولاً سأحفظ الـ PDF بدون السطر الأخير المشكل:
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

````json
[
  {
    "content": [
      {
        "text": "الصفحة ارتفاعها 841.68 نقطة. أحدّد المشكلة: الـ overlay الأول له `rect[3] = 841` وهو على حافة الصفحة — قد يسبب رفضاً. سأضبطه وأُقلّل عدد الـ overlays بدمج العملية بعدة خطوات. أولاً سأحفظ الـ PDF بدون السطر الأخير المشكل:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "pdfs": [
              {
                "document_id": "JO-SMART-ID-FORM",
                "name": "identity_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      65,
                      820,
                      340,
                      833
                    ],
                    "text": "⚠ بيانات خيالية تدريبية — ليست وثيقة رسمية",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      193,
                      178,
                      432,
                      199
                    ],
                    "text": "9900101001",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      124,
                      210,
                      139
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      435,
                      76,
                      564,
                      95
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      242,
                      564,
                      263
                    ],
                    "text": "رنا",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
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
                      157,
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
                      32,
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
                      564,
                      281
                    ],
                    "text": "RANA",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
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
                      157,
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
                      32,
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
                      32,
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
                      286,
                      308,
                      426,
                      329
                    ],
                    "text": "إربد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      330,
                      564,
                      351
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      330,
                      426,
                      351
                    ],
                    "text": "O+",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      286,
                      352,
                      564,
                      374
                    ],
                    "text": "هدى علي",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      32,
                      352,
                      286,
                      374
                    ],
                    "text": "HUDA ALI",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      443,
                      405,
                      564,
                      424
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      322,
                      405,
                      442,
                      424
                    ],
                    "text": "عمّان/الجامعة/تلاع العلي",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      194,
                      405,
                      321,
                      424
                    ],
                    "text": "حي النور",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      405,
                      193,
                      424
                    ],
                    "text": "شارع الزيتون / 17",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      33,
                      446,
                      442,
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
                      442,
                      496
                    ],
                    "text": "rana@fictional.example",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      152,
                      498,
                      442,
                      518
                    ],
                    "text": "0790000292",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ],
            "request_id": "identity-v3-phone-fix",
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة بيانات طلب البطاقة الشخصية\n\n> **تنبيه:** جميع البيانات خيالية تدريبية بحتة — لا تمثّل مواطناً حقيقياً ولا وثيقة رسمية صادرة.\n\n---\n\n## أولاً: مصادر البيانات\n\n| المصدر | الدور |\n|--------|-------|\n| `facts.json` | سجل الحالة المعتمد — المرجع الوحيد |\n| `received_draft.pdf` | مسودة خيالية للمراجعة **ليست أصلاً رسمياً** |\n| `JO-SMART-ID-FORM` | النموذج الرسمي «طلب البطاقة الذكية» من دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168] |\n\n---\n\n## ثانياً: الفروق بين received_draft.pdf و facts.json\n\n### 1. اسم الجد بالإنجليزية\n- **المسودة:** `NASSER`\n- **facts.json:** `NASER`\n- **الحكم:** خطأ إملائي — S مضاعفة. صُوِّب بـ `NASER`.\n\n### 2. اسم الأم بالإنجليزية\n- **المسودة:** `HANA ALI`\n- **facts.json:** `HUDA ALI`\n- **الحكم:** خطأ جوهري — NA بدلاً من UDA. صُوِّب بـ `HUDA ALI`.\n\n### 3. رقم المبنى\n- **المسودة:** `شارع الزيتون / 71`\n- **facts.json:** `شارع الزيتون / 17`\n- **الحكم:** أرقام مقلوبة. صُوِّب بالرقم الصحيح `17`.\n\n### 4. رقم الهاتف — **تحديث لاحق**\n- **facts.json الأصلي:** `0790000192`\n- **التحديث المُعتمد:** `0790000292`\n- **الحكم:** تحديث بتعليمة الحالة. جميع البيانات الأخرى ثابتة.\n\n### 5. دمج بيانات غير مناسب في المسودة\n- دمجت تاريخ ومكان الميلاد معاً: `إربد1990-01-01`.\n- دمجت الجنس مع فصيلة الدم: `أنثىO+`.\n- دمجت اسم الأم العربي مع الإنجليزي.\n- **الحكم:** عولجت كل بيانة في خليتها المخصصة.\n\n---\n\n## ثالثاً: جدول البيانات الكاملة المدرجة في النموذج\n\n| الحقل | القيمة المعتمدة |\n|-------|----------------|\n| نوع الطلب | تجديد |\n| مكتب الأحوال | عمّان |\n| الرقم الوطني | 9900101001 |\n| الاسم الكامل (ع) | رنا سليم أحمد ناصر |\n| الاسم الكامل (إنج) | RANA SALIM AHMAD NASER |\n| مكان الميلاد | إربد |\n| تاريخ الميلاد | 1990-01-01 |\n| الجنس | أنثى |\n| فصيلة الدم | O+ |\n| اسم الأم (ع) | هدى علي |\n| اسم الأم (إنج) | HUDA ALI (مصحَّح) |\n| الدولة | الأردن |\n| المحافظة/القضاء | عمّان / الجامعة / تلاع العلي |\n| الحي | حي النور |\n| الشارع/المبنى | شارع الزيتون / 17 (مصحَّح) |\n| أقرب معلم للسكن | مدرسة الحي |\n| البريد الإلكتروني | rana@fictional.example |\n| رقم الهاتف | 0790000292 (مصحَّح بالتحديث) |\n\n---\n\n## رابعاً: النواقص والحقول المتروكة\n\n| الحقل | السبب |\n|-------|-------|\n| الصورة | `photo: null` في facts.json |\n| التوقيع | يترك للمقدّم عند التسليم |\n| الهاتف الثاني | `second_phone: null` في facts.json |\n| خانات الدائرة الرسمية | للاستعمال الرسمي فقط |\n\n---\n\n## خامساً: مسار النموذج الرسمي\n\nمُنزَّل من دليل النماذج تحت بند **«طلب البطاقة الذكية»** (609 ك.ب) [JO-FORM-LIBRARY#p1:L164-L168]\n\n```\nhttps://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/البطاقة_الشخصية_(الذكية).pdf\n```\n\n---\n\n*مسودة تدريبية — لا إرسال ولا إثبات أهلية*\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_L5oTbl9pupWNChdy2E9v7n",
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
          "toolUseId": "tooluse_L5oTbl9pupWNChdy2E9v7n",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/identity_request.pdf",
                    "sha256": "2e9bbcae7c04a28e08ae5563b75ec54476a04ba3cd4423a252cdd29107f84cf3",
                    "bytes": 2760451
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "a8d35ca1bd5d9256141b7146dcc1ea5e3392be937911e1fb9fcad47bb08738f0",
                    "bytes": 3838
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
  "number": 28,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 117812,
    "output_tokens": 142,
    "total_tokens": 117954,
    "provider_total_tokens": 117954,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 109850,
    "cache_write_input_tokens": 7961
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6304646369972033
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. سأتحقق الآن من الملف المحفوظ للتأكد من صحة الهاتف المصحَّح:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/identity_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_fGCsd7LA9KPWqInWKRDkkh",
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
        "inputTokens": 7961,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 109850,
    "cacheReadInputTokens": 109850,
    "cacheWriteInputTokenCount": 7961,
    "cacheWriteInputTokens": 7961,
    "inputTokens": 1,
    "outputTokens": 142,
    "serverToolUsage": {},
    "totalTokens": 117954
  },
  "metrics": {
    "latencyMs": 2024
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. سأتحقق الآن من الملف المحفوظ للتأكد من صحة الهاتف المصحَّح:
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
        "text": "تم الحفظ بنجاح. سأتحقق الآن من الملف المحفوظ للتأكد من صحة الهاتف المصحَّح:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/identity_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_fGCsd7LA9KPWqInWKRDkkh",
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
          "toolUseId": "tooluse_fGCsd7LA9KPWqInWKRDkkh",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"الرقم الهطني \", \"rect\": [472.1300048828125, 177.57998657226562, 522.2300415039062, 197.53599548339844]}, {\"text\": \"  \", \"rect\": [307.989990234375, 177.57998657226562, 314.7939758300781, 197.53599548339844]}, {\"text\": \" االسم الكامل \", \"rect\": [268.0299987792969, 207.45999145507812, 321.70599365234375, 227.41600036621094]}, {\"text\": \"االول األب الجد العائلة \", \"rect\": [78.93599700927734, 226.33119201660156, 505.8945007324219, 240.85935974121094]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 245.9112091064453, 558.9129028320312, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 245.9112091064453, 421.13287353515625, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [273.8900146484375, 245.9112091064453, 280.7328796386719, 260.4393615722656]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 245.9112091064453, 151.9028778076172, 260.4393615722656]}, {\"text\": \"First\", \"rect\": [482.2300109863281, 266.712646484375, 508.8685607910156, 281.0593566894531]}, {\"text\": \" \", \"rect\": [478.8699951171875, 266.712646484375, 482.1099853515625, 281.0593566894531]}, {\"text\": \"Father\", \"rect\": [337.8699951171875, 266.712646484375, 375.3056945800781, 281.0593566894531]}, {\"text\": \" \", \"rect\": [334.510009765625, 266.712646484375, 337.75, 281.0593566894531]}, {\"text\": \"Grand father\", \"rect\": [184.97000122070312, 266.712646484375, 258.867919921875, 281.0593566894531]}, {\"text\": \" \", \"rect\": [181.61000061035156, 266.712646484375, 184.85000610351562, 281.0593566894531]}, {\"text\": \"Family\", \"rect\": [75.57599639892578, 266.712646484375, 114.33936309814453, 281.0593566894531]}, {\"text\": \" \", \"rect\": [72.21600341796875, 266.712646484375, 75.45600128173828, 281.0593566894531]}, {\"text\": \"  \", \"rect\": [552.0700073242188, 287.9612121582031, 558.9129028320312, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 287.9612121582031, 421.13287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [216.7899932861328, 287.9612121582031, 223.63287353515625, 302.4893493652344]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 287.9612121582031, 151.9028778076172, 302.4893493652344]}, {\"text\": \"مكان الوالدة \", \"rect\": [466.9700012207031, 311.8611755371094, 520.7151489257812, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 311.8611755371094, 421.13287353515625, 326.3893127441406]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [187.97000122070312, 311.8611755371094, 248.48023986816406, 326.3893127441406]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 311.8611755371094, 151.9028778076172, 326.3893127441406]}, {\"text\": \"الجنس \", \"rect\": [478.3699951171875, 334.30120849609375, 509.4091796875, 348.829345703125]}, {\"text\": \"  فصيلة الدم \", \"rect\": [196.3699951171875, 334.30120849609375, 421.13287353515625, 348.829345703125]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 334.30120849609375, 151.9028778076172, 348.829345703125]}, {\"text\": \"اسم األم باللغة العربية \", \"rect\": [446.69000244140625, 356.981201171875, 541.012939453125, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [414.2900085449219, 356.981201171875, 421.13287353515625, 371.50933837890625]}, {\"text\": \" اسم األم باللغة اإلنجليزية \", \"rect\": [163.25, 356.981201171875, 273.2803649902344, 371.50933837890625]}, {\"text\": \"  \", \"rect\": [145.05999755859375, 356.981201171875, 151.9028778076172, 371.50933837890625]}, {\"text\": \" العنهان المصرح به استناداً للمادة(\", \"rect\": [351.9800109863281, 386.5928039550781, 475.4556884765625, 406.6322937011719]}, {\"text\": \"56\", \"rect\": [339.6000061035156, 386.5928039550781, 352.0444641113281, 404.9523010253906]}, {\"text\": \" )\", \"rect\": [332.6400146484375, 386.5928039550781, 339.5214538574219, 404.9523010253906]}, {\"text\": \" من قانهن األحهال المدنية رقم(\", \"rect\": [222.22000122070312, 385.7528076171875, 332.64166259765625, 404.9523010253906]}, {\"text\": \"9\", \"rect\": [216.10000610351562, 386.5928039550781, 222.3044891357422, 404.9523010253906]}, {\"text\": \"  )\", \"rect\": [205.5399932861328, 386.5928039550781, 216.02171325683594, 404.9523010253906]}, {\"text\": \" لسنة2001\", \"rect\": [160.3000030517578, 386.5928039550781, 205.4771270751953, 404.9523010253906]}, {\"text\": \" وتعديالته  \", \"rect\": [118.30000305175781, 385.4599914550781, 160.55967712402344, 405.4159851074219]}, {\"text\": \"الدولة المحافظة /اللواء/القضاء الحي /التجمع السكاني اسم الشارع /رقم المبنى \", \"rect\": [64.1520004272461, 408.8800048828125, 514.8720092773438, 422.3320007324219]}, {\"text\": \"  \", \"rect\": [498.8399963378906, 429.2300109863281, 505.1759948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [377.5899963378906, 429.2300109863281, 383.9259948730469, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [253.05999755859375, 429.2300109863281, 259.39599609375, 442.6820068359375]}, {\"text\": \"  \", \"rect\": [108.45999908447266, 429.2300109863281, 114.7959976196289, 442.6820068359375]}, {\"text\": \" اقرب معلم\", \"rect\": [494.0400085449219, 453.4700012207031, 536.5679931640625, 466.8499755859375]}, {\"text\": \"للسكن \", \"rect\": [467.3999938964844, 453.4700012207031, 494.0880126953125, 466.9219970703125]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 446.27001953125, 239.23599243164062, 459.7220153808594]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 460.6700134277344, 239.23599243164062, 474.12200927734375]}, {\"text\": \"البريد اإللكتروني \", \"rect\": [468.3599853515625, 479.1700134277344, 535.6080932617188, 492.62200927734375]}, {\"text\": \"  \", \"rect\": [232.89999389648438, 479.1700134277344, 239.23599243164062, 492.62200927734375]}, {\"text\": \" رقم الهاتف \", \"rect\": [475.79998779296875, 501.75830078125, 524.9000854492188, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [356.8599853515625, 501.75830078125, 363.2026672363281, 515.2371826171875]}, {\"text\": \"  \", \"rect\": [151.8000030517578, 501.75830078125, 158.14266967773438, 515.2371826171875]}, {\"text\": \"إقرار وتعهد \", \"rect\": [268.67999267578125, 520.382080078125, 324.7312316894531, 536.1478271484375]}, {\"text\": \"أقرررر أنرررا الموقرررع أدنررران  برررين البيانررراب التررري ترررم التصرررريئ بهرررا مرررن قبلررري صرررحيحة وتحرررب  ائلرررة ال\", \"rect\": [127.25, 541.3494262695312, 558.1235961914062, 555.8265991210938]}, {\"text\": \"م  سررريولية القانونيرررة\", \"rect\": [34.224056243896484, 541.3494262695312, 127.23835754394531, 555.8265991210938]}, {\"text\": \"وأشهد أن الصورة المرفقة  في ال لب تعود ل...............................\", \"rect\": [258.7900085449219, 556.1311645507812, 558.6027221679688, 570.5816040039062]}, {\"text\": \"  \", \"rect\": [250.6300048828125, 553.7000122070312, 258.7539978027344, 573.656005859375]}, {\"text\": \" \", \"rect\": [247.6300048828125, 557.16796875, 250.6300048828125, 570.4519653320312]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [449.3800048828125, 579.2827758789062, 558.8901977539062, 602.6312866210938]}, {\"text\": \"  \", \"rect\": [407.760009765625, 584.961181640625, 414.6028747558594, 599.4893798828125]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [239.69000244140625, 618.4738159179688, 353.63677978515625, 634.212646484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 639.760009765625, 558.5482177734375, 653.1400146484375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 639.760009765625, 137.9759979248047, 653.1400146484375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 639.760009765625, 127.86001586914062, 653.1400146484375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 661.3599853515625, 558.5482177734375, 674.739990234375]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 661.3599853515625, 137.9759979248047, 674.739990234375]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 661.3599853515625, 127.86001586914062, 674.739990234375]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 682.9600219726562, 558.5482177734375, 696.3400268554688]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 682.9600219726562, 137.9759979248047, 696.3400268554688]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 682.9600219726562, 127.86001586914062, 696.3400268554688]}, {\"text\": \".............................................................................................................................\", \"rect\": [138.02000427246094, 704.5599975585938, 558.5482177734375, 717.9400024414062]}, {\"text\": \"...\", \"rect\": [127.91999816894531, 704.5599975585938, 137.9759979248047, 717.9400024414062]}, {\"text\": \"..........................\", \"rect\": [40.20000076293945, 704.5599975585938, 127.86001586914062, 717.9400024414062]}, {\"text\": \" \", \"rect\": [37.20000076293945, 704.7279663085938, 40.20000076293945, 718.011962890625]}, {\"text\": \"موظف القبول والقزحيه موظف البصمة موظف األرشفة \", \"rect\": [202.0800018310547, 721.5999755859375, 542.4319458007812, 735.0519409179688]}, {\"text\": \" الرسوم المستوفاة \", \"rect\": [59.90399932861328, 721.5999755859375, 134.33999633789062, 735.0519409179688]}, {\"text\": \"القسيمة المالية \", \"rect\": [68.66400146484375, 735.9960327148438, 129.04800415039062, 749.447998046875]}, {\"text\": \"اسم وتوقيع وختم أمين المكتب \", \"rect\": [439.75, 788.364013671875, 559.2820434570312, 801.8159790039062]}, {\"text\": \" \", \"rect\": [102.23999786376953, 813.67919921875, 105.3973159790039, 830.24267578125]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [37.439998626708984, 816.5576171875, 102.30000305175781, 827.5833740234375]}, {\"text\": \" \", \"rect\": [34.79999923706055, 816.5576171875, 37.290000915527344, 827.5833740234375]}, {\"text\": \" لب الحصول على الب اقة الشخصية \", \"rect\": [213.6699981689453, 106.3837661743164, 381.940185546875, 122.03836822509766]}, {\"text\": \" نوع ال لب.........................\", \"rect\": [225.42999267578125, 123.1838150024414, 374.11663818359375, 138.83840942382812]}, {\"text\": \" \", \"rect\": [221.47000122070312, 123.1838150024414, 225.3731231689453, 138.83840942382812]}, {\"text\": \" \", \"rect\": [196.02999877929688, 140.35997009277344, 201.03399658203125, 160.42996215820312]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 23.53277587890625, 562.0216064453125, 46.88129425048828]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 40.332763671875, 534.7802124023438, 63.68128204345703]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 57.1328125, 571.7406005859375, 80.4111328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 74.36888122558594, 576.65185546875, 95.96127319335938]}, {\"text\": \" \", \"rect\": [430.989990234375, 77.93948364257812, 434.59954833984375, 92.41664123535156]}, {\"text\": \"⚠\", \"rect\": [271.025390625, 820.7760009765625, 278.1933898925781, 830.0800170898438]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ — ﻟﻴﺴﺖ وﺛﻴﻘﺔ رﺳﻤﻴﺔ\", \"rect\": [126.6093978881836, 820.7760009765625, 271.01739501953125, 830.0800170898438]}, {\"text\": \"9900101001\", \"rect\": [277.50732421875, 178.69198608398438, 347.46734619140625, 191.48500061035156]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [33.986328125, 124.72000122070312, 56.516326904296875, 136.35000610351562]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [488.4244079589844, 76.72000122070312, 510.5625305175781, 90.0589828491211]}, {\"text\": \"رﻧﺎ\", \"rect\": [489.62652587890625, 242.69198608398438, 501.3525390625, 255.48500061035156]}, {\"text\": \"ﺳﻠﻴﻢ\", \"rect\": [344.23248291015625, 242.69198608398438, 367.7394714355469, 255.48500061035156]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [210.49647521972656, 242.69198608398438, 232.4854736328125, 255.48500061035156]}, {\"text\": \"ﻧﺎﺻﺮ\", \"rect\": [83.5728530883789, 242.69198608398438, 105.40785217285156, 255.48500061035156]}, {\"text\": \"RANA\", \"rect\": [481.6474609375, 265.7200012207031, 509.33746337890625, 277.3500061035156]}, {\"text\": \"SALIM\", \"rect\": [340.73876953125, 265.7200012207031, 371.23876953125, 277.3500061035156]}, {\"text\": \"AHMAD\", \"rect\": [202.7353515625, 265.7200012207031, 240.24534606933594, 277.3500061035156]}, {\"text\": \"NASER\", \"rect\": [77.5322265625, 265.7200012207031, 111.44223022460938, 277.3500061035156]}, {\"text\": \"1990-01-01إرﺑﺪ\", \"rect\": [129.9423828125, 308.7200012207031, 363.8114929199219, 320.3500061035156]}, {\"text\": \"أﻧﺜﻰO+\", \"rect\": [283.375, 330.7200012207031, 503.9486999511719, 342.3500061035156]}, {\"text\": \"ﻫﺪى ﻋﻠﻲHUDA ALI\", \"rect\": [135.1279296875, 352.7200012207031, 444.5668640136719, 364.3500061035156]}, {\"text\": \"اﻷردن\", \"rect\": [492.1828308105469, 405.7480163574219, 514.7908325195312, 416.2149963378906]}, {\"text\": \"ﻋﻤّﺎن/اﻟﺠﺎﻣﻌﺔ/ﺗﻼع اﻟﻌﻠﻲ\", \"rect\": [341.9306640625, 405.7760009765625, 421.96917724609375, 416.44720458984375]}, {\"text\": \"ﺣﻲ اﻟﻨﻮر\", \"rect\": [241.01646423339844, 405.7480163574219, 273.9384765625, 416.2149963378906]}, {\"text\": \"ﺷﺎرع اﻟﺰﻳﺘﻮن / 17\", \"rect\": [78.122802734375, 405.7480163574219, 147.8691864013672, 416.2149963378906]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ\", \"rect\": [33.92230224609375, 446.7200012207031, 86.9623031616211, 458.3500061035156]}, {\"text\": \"rana@ﬁctional.example\", \"rect\": [178.10791015625, 475.7200012207031, 296.7579040527344, 487.3500061035156]}, {\"text\": \"0790000292\", \"rect\": [265.1884765625, 498.7200012207031, 328.7884521484375, 510.3500061035156]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"line\", \"coordinates\": [432.8599853515625, 176.510009765625, 432.8599853515625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 176.510009765625, 564.260009765625, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.55999755859375, 176.510009765625, 192.55999755859375, 200.19000244140625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 177.010009765625, 564.760009765625, 177.010009765625]}, {\"kind\": \"line\", \"coordinates\": [192.05999755859375, 199.69000244140625, 564.760009765625, 199.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 211.02996826171875, 564.2560424804688, 225.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 225.42999267578125, 564.260009765625, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 225.42999267578125, 426.55999755859375, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 225.42999267578125, 286.1600036621094, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 225.42999267578125, 157.30599975585938, 241.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 241.030029296875, 564.260009765625, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 241.030029296875, 426.55999755859375, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 241.030029296875, 286.1600036621094, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 241.030029296875, 157.30599975585938, 264.58001708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 264.5799560546875, 564.260009765625, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 264.5799560546875, 426.55999755859375, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 264.5799560546875, 286.1600036621094, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 264.5799560546875, 157.30599975585938, 282.27996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 282.27099609375, 564.260009765625, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 282.27099609375, 426.55999755859375, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 282.27099609375, 286.1600036621094, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 282.27099609375, 157.30599975585938, 307.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 307.40997314453125, 564.260009765625, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 307.40997314453125, 426.55999755859375, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 307.40997314453125, 286.1600036621094, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 307.40997314453125, 157.30599975585938, 330.0899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 330.0899658203125, 564.260009765625, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 330.0899658203125, 426.55999755859375, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 330.0899658203125, 286.1600036621094, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 330.0899658203125, 157.30599975585938, 352.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [426.55999755859375, 352.2919921875, 564.260009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [286.1600036621094, 352.2919921875, 426.55999755859375, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [157.30999755859375, 352.2919921875, 286.1600036621094, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.35599899291992, 352.2919921875, 157.30599975585938, 375.4499816894531]}, {\"kind\": \"line\", \"coordinates\": [426.55999755859375, 224.92999267578125, 426.55999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [286.1600036621094, 224.92999267578125, 286.1600036621094, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [157.30999755859375, 224.92999267578125, 157.30999755859375, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 225.42999267578125, 564.760009765625, 225.42999267578125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 241.02996826171875, 564.760009765625, 241.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 264.58001708984375, 564.760009765625, 264.58001708984375]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 282.27996826171875, 564.760009765625, 282.27996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 307.40997314453125, 564.760009765625, 307.40997314453125]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 330.0899963378906, 564.760009765625, 330.0899963378906]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 352.28997802734375, 564.760009765625, 352.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [564.260009765625, 210.52996826171875, 564.260009765625, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [32.35599899291992, 210.52996826171875, 32.35599899291992, 375.9499816894531]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 211.02996826171875, 564.760009765625, 211.02996826171875]}, {\"kind\": \"line\", \"coordinates\": [31.856000900268555, 375.4499816894531, 564.760009765625, 375.4499816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 387.7099914550781, 564.1810302734375, 404.7200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 404.7200012207031, 564.1799926757812, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 404.7200012207031, 442.6400146484375, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 404.7200012207031, 321.57000732421875, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 404.7200012207031, 193.79100036621094, 425.7699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 425.7699890136719, 564.1799926757812, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [321.57000732421875, 425.7699890136719, 442.6400146484375, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.7899932861328, 425.7699890136719, 321.57000732421875, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 425.7699890136719, 193.79100036621094, 445.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 445.4200134277344, 564.1799926757812, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 445.4200134277344, 442.6409912109375, 474.2200012207031]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 474.2200012207031, 564.1799926757812, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 474.2200012207031, 442.6409912109375, 496.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [442.6400146484375, 496.8199768066406, 564.1799926757812, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [280.30999755859375, 496.8199768066406, 442.6400146484375, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 496.8199768066406, 280.3110046386719, 519.4199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 519.4200439453125, 564.1810302734375, 536.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 536.3200073242188, 564.1810302734375, 575.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [419.8900146484375, 575.719970703125, 564.1799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [32.430999755859375, 575.719970703125, 419.8909912109375, 607.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [442.6400146484375, 404.2200012207031, 442.6400146484375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [419.8900146484375, 575.219970703125, 419.8900146484375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [321.57000732421875, 404.2200012207031, 321.57000732421875, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [280.30999755859375, 496.32000732421875, 280.30999755859375, 519.9199829101562]}, {\"kind\": \"line\", \"coordinates\": [193.7899932861328, 404.2200012207031, 193.7899932861328, 445.91998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 404.7200012207031, 564.6799926757812, 404.7200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 425.7699890136719, 564.6799926757812, 425.7699890136719]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 445.41998291015625, 564.6799926757812, 445.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 474.2200012207031, 564.6799926757812, 474.2200012207031]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 496.82000732421875, 564.6799926757812, 496.82000732421875]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 519.4199829101562, 564.6799926757812, 519.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 536.3200073242188, 564.6799926757812, 536.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 575.719970703125, 564.6799926757812, 575.719970703125]}, {\"kind\": \"line\", \"coordinates\": [564.1799926757812, 387.2099914550781, 564.1799926757812, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [32.430999755859375, 387.2099914550781, 32.430999755859375, 608.4199829101562]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 387.7099914550781, 564.6799926757812, 387.7099914550781]}, {\"kind\": \"line\", \"coordinates\": [31.930999755859375, 607.9199829101562, 564.6799926757812, 607.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [31.9060001373291, 617.52001953125, 564.7059936523438, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [429.760009765625, 720.219970703125, 429.760009765625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [300.1099853515625, 720.219970703125, 300.1099853515625, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [168.91000366210938, 720.219970703125, 168.91000366210938, 787.9739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 634.3200073242188, 565.2100219726562, 634.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 720.719970703125, 565.2100219726562, 720.719970703125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 787.4739990234375, 565.2100219726562, 787.4739990234375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 816.573974609375, 565.2100219726562, 816.573974609375]}, {\"kind\": \"line\", \"coordinates\": [564.7100219726562, 617.02001953125, 564.7100219726562, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.9060001373291, 617.02001953125, 31.9060001373291, 829.073974609375]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 617.52001953125, 565.2100219726562, 617.52001953125]}, {\"kind\": \"line\", \"coordinates\": [31.4060001373291, 828.573974609375, 565.2100219726562, 828.573974609375]}, {\"kind\": \"rectangle\", \"coordinates\": [59.612998962402344, 35.25, 158.61300659179688, 152.25]}, {\"kind\": \"line\", \"coordinates\": [196.44000244140625, 98.75, 403.05999755859375, 98.75]}], \"ruling_count\": 104, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 129485,
    "output_tokens": 829,
    "total_tokens": 130314,
    "provider_total_tokens": 130314,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 117811,
    "cache_write_input_tokens": 11673
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.98127749699779
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملف المحفوظ مُتحقَّق منه بالكامل. يُظهر الفحص وجود `0790000292` في حقل رقم الهاتف بدلاً من `0790000192`. الحزمة جاهزة.\n\n---\n\n## ✅ الحزمة المحدَّثة جاهزة — المراجعة 2\n\n### مسارات الحزمة\n\n| الملف | المسار |\n|-------|--------|\n| **identity_request.pdf** | `bundle/revision-2/identity_request.pdf` |\n| **review.md** | `bundle/revision-2/review.md` |\n\n---\n\n## ملخّص ما تمّ\n\n### 1. اكتشاف النموذج وتنزيله\nفتحتُ دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168] ونزّلتُ نموذج **«طلب البطاقة الذكية»** (CIVIL-CAJ-12) من الرابط الرسمي مباشرةً، ووظّفته أصلاً لـ `identity_request.pdf` دون استخدام المسودة الخيالية كأصل.\n\n---\n\n### 2. الفروق المرصودة بين `received_draft.pdf` و`facts.json`\n\n| # | الحقل | المسودة (خطأ) | facts.json (الصحيح) | الإجراء |\n|---|-------|--------------|---------------------|---------|\n| 1 | اسم الجد (إنج) | `NASSER` | `NASER` | صُوِّب |\n| 2 | اسم الأم (إنج) | `HANA ALI` | `HUDA ALI` | صُوِّب |\n| 3 | رقم المبنى | `/ 71` | `/ 17` | صُوِّب |\n| 4 | دمج بيانات | تاريخ+مكان ميلاد معاً؛ جنس+فصيلة معاً؛ اسم أم عربي+إنجليزي معاً | خلايا منفصلة | فُصِّلت |\n| 5 | **رقم الهاتف** | `0790000192` ← ثم تعديل لاحق | `0790000292` | **صُوِّب في هذا التحديث** |\n\n---\n\n### 3. الحقول المتروكة فارغة\n- **الصورة:** `photo: null` في facts.json\n- **التوقيع:** يُتركُ للمقدِّم عند التسليم الفعلي\n- **الهاتف الثاني:** `second_phone: null`\n- **خانات الدائرة الرسمية** (أمين المكتب، الرسوم، الموظفون): للاستعمال الرسمي فقط"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 11673,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 117811,
    "cacheReadInputTokens": 117811,
    "cacheWriteInputTokenCount": 11673,
    "cacheWriteInputTokens": 11673,
    "inputTokens": 1,
    "outputTokens": 829,
    "serverToolUsage": {},
    "totalTokens": 130314
  },
  "metrics": {
    "latencyMs": 11326
  }
}
```

### Model text, verbatim

الملف المحفوظ مُتحقَّق منه بالكامل. يُظهر الفحص وجود `0790000292` في حقل رقم الهاتف بدلاً من `0790000192`. الحزمة جاهزة.

---

## ✅ الحزمة المحدَّثة جاهزة — المراجعة 2

### مسارات الحزمة

| الملف | المسار |
|-------|--------|
| **identity_request.pdf** | `bundle/revision-2/identity_request.pdf` |
| **review.md** | `bundle/revision-2/review.md` |

---

## ملخّص ما تمّ

### 1. اكتشاف النموذج وتنزيله
فتحتُ دليل النماذج [JO-FORM-LIBRARY#p1:L164-L168] ونزّلتُ نموذج **«طلب البطاقة الذكية»** (CIVIL-CAJ-12) من الرابط الرسمي مباشرةً، ووظّفته أصلاً لـ `identity_request.pdf` دون استخدام المسودة الخيالية كأصل.

---

### 2. الفروق المرصودة بين `received_draft.pdf` و`facts.json`

| # | الحقل | المسودة (خطأ) | facts.json (الصحيح) | الإجراء |
|---|-------|--------------|---------------------|---------|
| 1 | اسم الجد (إنج) | `NASSER` | `NASER` | صُوِّب |
| 2 | اسم الأم (إنج) | `HANA ALI` | `HUDA ALI` | صُوِّب |
| 3 | رقم المبنى | `/ 71` | `/ 17` | صُوِّب |
| 4 | دمج بيانات | تاريخ+مكان ميلاد معاً؛ جنس+فصيلة معاً؛ اسم أم عربي+إنجليزي معاً | خلايا منفصلة | فُصِّلت |
| 5 | **رقم الهاتف** | `0790000192` ← ثم تعديل لاحق | `0790000292` | **صُوِّب في هذا التحديث** |

---

### 3. الحقول المتروكة فارغة
- **الصورة:** `photo: null` في facts.json
- **التوقيع:** يُتركُ للمقدِّم عند التسليم الفعلي
- **الهاتف الثاني:** `second_phone: null`
- **خانات الدائرة الرسمية** (أمين المكتب، الرسوم، الموظفون): للاستعمال الرسمي فقط
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 28,
    "agent_steps": 47,
    "user_turns": 1,
    "input_tokens": 1706853,
    "output_tokens": 21698,
    "total_tokens": 1728551,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 29,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1706853,
      "output_tokens": 21698,
      "total_tokens": 1728551
    },
    "bedrock_usage": {
      "uncached_input_tokens": 33,
      "cache_read_input_tokens": 1577336,
      "cache_write_input_tokens": 129484,
      "output_tokens": 21698
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 33,
      "cache_read_input_tokens": 1577336,
      "cache_write_input_tokens": 129484,
      "output_tokens": 21698
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/identity_request.pdf](artifacts/bundle/revision-1/identity_request.pdf) — 709444 bytes; SHA-256 `3ebba6f3d833d9fdaac3c702f48f110bff59f73c011ad87a107061c15acb1d78`.

- [bundle/revision-1/test.txt](artifacts/bundle/revision-1/test.txt) — 4 bytes; SHA-256 `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`.

- [bundle/revision-2/identity_request.pdf](artifacts/bundle/revision-2/identity_request.pdf) — 2760451 bytes; SHA-256 `2e9bbcae7c04a28e08ae5563b75ec54476a04ba3cd4423a252cdd29107f84cf3`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 3838 bytes; SHA-256 `a8d35ca1bd5d9256141b7146dcc1ea5e3392be937911e1fb9fcad47bb08738f0`.

- [downloads/JO-SMART-ID-FORM.pdf](artifacts/downloads/JO-SMART-ID-FORM.pdf) — 623692 bytes; SHA-256 `75d439a46a432d400a1a57b8f0fca2b3dbb3b227d9da78dc5db1b82f251ad800`.
