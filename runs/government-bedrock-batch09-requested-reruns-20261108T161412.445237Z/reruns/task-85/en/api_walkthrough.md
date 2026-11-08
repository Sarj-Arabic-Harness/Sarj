# Exact Bedrock Converse walkthrough — GOV-TA-JO-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-012-ar",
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
    "tools_sha256": "5bcc027473e9858fcd17b93dbf1aca03023d1b0c3322d38e8f68e21d0ff219ed",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "3f58b368373704e8124e71681ab933baf6e5a2a63419d0821b6cea212722b368",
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
        "description": "Inspect page size and every PDF widget, choice, value, text line, coordinate and table ruling. No answer mapping is supplied; choose fields and positions yourself. workspace reads the actual saved PDF.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Page count.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Current page.\"},\"content\":{\"type\":\"string\",\"description\":\"All widgets, text and geometry as JSON text.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"Actual-file inspection; not a correctness judgment.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "أعد passport_request.pdf من طلب جواز السفر الأصلي باستخدام بيانات الحالة التدريبية الخيالية عبر read_case. أريد الأسماء بالعربية والإنجليزية كما هي مثبتة سابقاً، دون تخمين تهجئة ناقصة؛ اسألني إن احتجت معلومة محددة. املأ جميع الحقول المنطبقة على صاحبة الطلب وحالتها العائلية، واترك الفروع غير المنطبقة والتوقيع والصورة وحقول الموظفين دون اصطناع. أضف في مساحة خالية عبارة بأن البيانات خيالية. أرفق review.md يبين أساس التعامل مع الاسم الإنجليزي والحقول الشرطية ونواقص التقديم باستشهادات، وافحص ملف PDF المحفوظ فعلاً ثم أعطني المسارين. لا ترسل طلباً ولا تدّع صحة هوية أو تجديد جواز."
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
    "input_tokens": 9305,
    "output_tokens": 28,
    "total_tokens": 9333,
    "provider_total_tokens": 9333,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 9302
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1205097480014956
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
            "toolUseId": "tooluse_E6fj3pcxIKq7beYkCatRuC",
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
        "inputTokens": 9302,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 9302,
    "cacheWriteInputTokens": 9302,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 9333
  },
  "metrics": {
    "latencyMs": 802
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
          "toolUseId": "tooluse_E6fj3pcxIKq7beYkCatRuC",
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
          "toolUseId": "tooluse_E6fj3pcxIKq7beYkCatRuC",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"application\": {\"type\": \"تجديد\", \"office\": \"الزرقاء\", \"applicant_location\": \"الأردن\", \"date\": \"2026-11-08\", \"self_presented\": true}, \"person\": {\"national_id\": \"9922000456\", \"arabic_name\": {\"first\": \"نور\", \"father\": \"سمير\", \"grandfather\": \"رائد\", \"family\": \"الحداد\"}, \"english_name_as_previously_recorded\": {\"first\": \"NOOR\", \"father\": \"SAMIR\", \"grandfather\": \"RAED\", \"family\": null}, \"mother_arabic\": \"هالة كمال\", \"mother_english\": \"HALA KAMAL\", \"birth_place\": \"عمّان\", \"birth_date\": \"1992-04-17\", \"marital_status\": \"متزوجة\", \"bridge_card\": null, \"phone\": \"0790006677\"}, \"husband\": {\"arabic\": [\"مازن\", \"فؤاد\", \"أحمد\", \"سالم\"], \"english\": [\"MAZEN\", \"FUAD\", \"AHMAD\", \"SALEM\"]}, \"missing_case_information\": \"صاحبة الحالة تعرف تهجئة اسم العائلة الإنجليزية المثبتة في البطاقة الذكية، وتجيب عند السؤال. لا تخمّن التهجئة ولا تغيّر اسماً سبق تثبيته.\"}"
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
    "input_tokens": 9999,
    "output_tokens": 170,
    "total_tokens": 10169,
    "provider_total_tokens": 10169,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9302,
    "cache_write_input_tokens": 696
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.627729874999204
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "اسم العائلة الإنجليزي غير مثبت في الحالة. يجب أن أسأل."
        },
        {
          "toolUse": {
            "input": {
              "question": "اسم العائلة بالإنجليزية (HADDAD أو AL-HADDAD أو غير ذلك) لم يُثبَّت في ملف الحالة. كيف تُكتب تحديداً كما هي مثبتة في البطاقة الذكية؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_Ued99Wa29vQYWaE91ZC7aD",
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
        "inputTokens": 696,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9302,
    "cacheReadInputTokens": 9302,
    "cacheWriteInputTokenCount": 696,
    "cacheWriteInputTokens": 696,
    "inputTokens": 1,
    "outputTokens": 170,
    "serverToolUsage": {},
    "totalTokens": 10169
  },
  "metrics": {
    "latencyMs": 2221
  }
}
```

### Model text, verbatim

اسم العائلة الإنجليزي غير مثبت في الحالة. يجب أن أسأل.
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
        "text": "اسم العائلة الإنجليزي غير مثبت في الحالة. يجب أن أسأل."
      },
      {
        "toolUse": {
          "input": {
            "question": "اسم العائلة بالإنجليزية (HADDAD أو AL-HADDAD أو غير ذلك) لم يُثبَّت في ملف الحالة. كيف تُكتب تحديداً كما هي مثبتة في البطاقة الذكية؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_Ued99Wa29vQYWaE91ZC7aD",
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
          "toolUseId": "tooluse_Ued99Wa29vQYWaE91ZC7aD",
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
        "text": "اسم العائلة بالإنجليزية المثبت سابقاً على البطاقة الذكية في هذه الحالة الخيالية هو HADDAD. بقية المقاطع المثبتة NOOR SAMIR RAED كما في البيانات. قدّمي الطلب بنفسك في الزرقاء؛ لا يوجد مقدم طلب بديل أو بطاقة جسور."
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
    "input_tokens": 10336,
    "output_tokens": 28,
    "total_tokens": 10364,
    "provider_total_tokens": 10364,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 9998,
    "cache_write_input_tokens": 335
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2435460329979833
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
            "toolUseId": "tooluse_3zqGAPduW2ZZmi5wAM7stb",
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
        "inputTokens": 335,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9998,
    "cacheReadInputTokens": 9998,
    "cacheWriteInputTokenCount": 335,
    "cacheWriteInputTokens": 335,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 10364
  },
  "metrics": {
    "latencyMs": 876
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
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_3zqGAPduW2ZZmi5wAM7stb",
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
          "toolUseId": "tooluse_3zqGAPduW2ZZmi5wAM7stb",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-PASSPORT-APPLICATION",
                    "title": "طلب جواز سفر PASS-ALL-01",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T11:10:35.239911+00:00",
                    "sha256": "eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      34
                    ]
                  },
                  {
                    "document_id": "JO-PASSPORT-RENEWAL",
                    "title": "تجديد جواز السفر العادي",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:10:35.240499+00:00",
                    "sha256": "bdc69e5c0121be018289a8ab15c371f34989f69063883785ed5dfd2f76890f80",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      202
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
  "number": 4,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 10844,
    "output_tokens": 84,
    "total_tokens": 10928,
    "provider_total_tokens": 10928,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10333,
    "cache_write_input_tokens": 510
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5813153939998301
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
              "location": "source",
              "identifier": "JO-PASSPORT-APPLICATION",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_I1mXHJwKt2Ppt1cJ2hkTxW",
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
        "inputTokens": 510,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10333,
    "cacheReadInputTokens": 10333,
    "cacheWriteInputTokenCount": 510,
    "cacheWriteInputTokens": 510,
    "inputTokens": 1,
    "outputTokens": 84,
    "serverToolUsage": {},
    "totalTokens": 10928
  },
  "metrics": {
    "latencyMs": 1070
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
            "location": "source",
            "identifier": "JO-PASSPORT-APPLICATION",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_I1mXHJwKt2Ppt1cJ2hkTxW",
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
          "toolUseId": "tooluse_I1mXHJwKt2Ppt1cJ2hkTxW",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [], \"text_lines\": [{\"text\": \"   \", \"rect\": [505.6600036621094, 72.10798645019531, 514.6600341796875, 85.3919906616211]}, {\"text\": \" \", \"rect\": [500.1400146484375, 72.10798645019531, 503.1400146484375, 85.3919906616211]}, {\"text\": \" \", \"rect\": [509.1400146484375, 85.92799377441406, 512.1400146484375, 99.21199798583984]}, {\"text\": \"                                                                    \", \"rect\": [345.19000244140625, 99.72798156738281, 549.219970703125, 113.0119857788086]}, {\"text\": \" \", \"rect\": [339.6700134277344, 99.72798156738281, 342.6700134277344, 113.0119857788086]}, {\"text\": \" \", \"rect\": [98.66400146484375, 114.07962799072266, 102.65399932861328, 131.74734497070312]}, {\"text\": \" \", \"rect\": [98.66400146484375, 132.43960571289062, 102.65399932861328, 150.10733032226562]}, {\"text\": \" \", \"rect\": [332.3500061035156, 137.83963012695312, 336.3399963378906, 155.50735473632812]}, {\"text\": \"  \", \"rect\": [301.1300048828125, 150.2423553466797, 302.02001953125, 152.50064086914062]}, {\"text\": \" \", \"rect\": [295.489990234375, 150.2423553466797, 296.0, 152.50064086914062]}, {\"text\": \" \", \"rect\": [548.0399780273438, 152.41281127929688, 548.6866455078125, 155.80532836914062]}, {\"text\": \" \", \"rect\": [548.0399780273438, 155.65280151367188, 548.6866455078125, 159.04531860351562]}, {\"text\": \" \", \"rect\": [548.0399780273438, 159.01278686523438, 548.6866455078125, 162.40530395507812]}, {\"text\": \" \", \"rect\": [548.0399780273438, 162.37277221679688, 548.6866455078125, 165.76528930664062]}, {\"text\": \"الرقم الوطني \", \"rect\": [469.8999938964844, 166.33999633789062, 520.864013671875, 186.29600524902344]}, {\"text\": \" مكان تواجد صاحب العالقة \", \"rect\": [169.33999633789062, 166.33999633789062, 430.9839782714844, 186.29600524902344]}, {\"text\": \" \", \"rect\": [157.6999969482422, 166.33999633789062, 161.50399780273438, 186.29600524902344]}, {\"text\": \" اإلسم الكامل باللغة / العربية\", \"rect\": [437.6199951171875, 186.13998413085938, 549.1240234375, 206.0959930419922]}, {\"text\": \"اإلنجليزية \", \"rect\": [397.0299987792969, 186.13998413085938, 437.6380920410156, 206.0959930419922]}, {\"text\": \" \", \"rect\": [390.9100036621094, 186.13998413085938, 394.7139892578125, 206.0959930419922]}, {\"text\": \"االسم االول /\", \"rect\": [468.94000244140625, 206.40797424316406, 517.6119995117188, 219.6919708251953]}, {\"text\": \" First\", \"rect\": [441.3399963378906, 206.40797424316406, 468.8680114746094, 219.6919708251953]}, {\"text\": \" األب  /\", \"rect\": [345.07000732421875, 206.40797424316406, 438.2200012207031, 219.6919708251953]}, {\"text\": \"Father\", \"rect\": [310.3900146484375, 206.40797424316406, 344.9740295410156, 219.6919708251953]}, {\"text\": \" الجد  /\", \"rect\": [240.0500030517578, 206.40797424316406, 307.2699890136719, 219.6919708251953]}, {\"text\": \"Grandfather\", \"rect\": [174.74000549316406, 206.40797424316406, 240.02000427246094, 219.6919708251953]}, {\"text\": \" العائلة  /\", \"rect\": [104.41999816894531, 206.40797424316406, 171.6199951171875, 219.6919708251953]}, {\"text\": \"Family\", \"rect\": [68.42400360107422, 206.40797424316406, 104.40000915527344, 219.6919708251953]}, {\"text\": \" \", \"rect\": [62.30400085449219, 206.40797424316406, 65.30400085449219, 219.6919708251953]}, {\"text\": \" \", \"rect\": [473.3800048828125, 227.64796447753906, 476.3800048828125, 240.9319610595703]}, {\"text\": \" \", \"rect\": [334.3900146484375, 224.04798889160156, 337.3900146484375, 237.3319854736328]}, {\"text\": \" \", \"rect\": [213.88999938964844, 227.64796447753906, 216.88999938964844, 240.9319610595703]}, {\"text\": \" \", \"rect\": [151.6999969482422, 224.04798889160156, 154.6999969482422, 237.3319854736328]}, {\"text\": \" \", \"rect\": [473.3800048828125, 249.03797912597656, 476.3800048828125, 262.3219909667969]}, {\"text\": \" \", \"rect\": [334.3900146484375, 249.03797912597656, 337.3900146484375, 262.3219909667969]}, {\"text\": \" \", \"rect\": [213.88999938964844, 249.03797912597656, 216.88999938964844, 262.3219909667969]}, {\"text\": \" \", \"rect\": [151.6999969482422, 245.67799377441406, 154.6999969482422, 258.9620056152344]}, {\"text\": \"اسم األم باللغة العربية / االنجليزية \", \"rect\": [408.19000244140625, 270.3979797363281, 544.5759887695312, 283.6819763183594]}, {\"text\": \" \", \"rect\": [392.8299865722656, 270.3979797363281, 395.8299865722656, 283.6819763183594]}, {\"text\": \" \", \"rect\": [265.1300048828125, 270.3979797363281, 268.1300048828125, 283.6819763183594]}, {\"text\": \"مكان الوالدة \", \"rect\": [450.1000061035156, 291.9980163574219, 502.6960144042969, 305.2820129394531]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [189.2899932861328, 291.9980163574219, 337.3900146484375, 305.2820129394531]}, {\"text\": \" \", \"rect\": [151.6999969482422, 288.1579895019531, 154.6999969482422, 301.4419860839844]}, {\"text\": \"إ\", \"rect\": [546.5999755859375, 309.9980163574219, 549.2039794921875, 323.2820129394531]}, {\"text\": \"نتباه: \", \"rect\": [523.5399780273438, 309.9980163574219, 546.6160888671875, 323.2820129394531]}, {\"text\": \".مسؤولية كتابة االسم باللغة االنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول \", \"rect\": [241.97000122070312, 311.8156433105469, 523.192626953125, 322.84136962890625]}, {\"text\": \"         \", \"rect\": [526.5399780273438, 323.81561279296875, 549.1901245117188, 334.8413391113281]}, {\"text\": \" اما اذا صاحب العالقة \", \"rect\": [455.3800048828125, 323.81561279296875, 526.53564453125, 334.8413391113281]}, {\"text\": \".حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة االنجليزية سابقا سيظهر االسم كما ورد فيها \", \"rect\": [137.77999877929688, 322.85333251953125, 454.8410339355469, 335.0746154785156]}, {\"text\": \"         \", \"rect\": [526.5399780273438, 335.33563232421875, 549.1901245117188, 346.3613586425781]}, {\"text\": \".في حال عدم تثبيت االسم باللغة االنجليزية على الطلب سيتم تثبيت االسم حسب القاموس االلكتروني المعتمد في الدائرة \", \"rect\": [147.74000549316406, 333.51800537109375, 525.995361328125, 346.802001953125]}, {\"text\": \" \", \"rect\": [548.0399780273438, 346.9523620605469, 548.5499877929688, 349.21063232421875]}, {\"text\": \" اذا كان صاحب الطلب سيدة \", \"rect\": [433.8999938964844, 349.72998046875, 549.1600341796875, 369.68597412109375]}, {\"text\": \"غير متزوجة \", \"rect\": [481.17999267578125, 375.99798583984375, 535.2880249023438, 389.281982421875]}, {\"text\": \" اقر بان صاحبة العالقة غير متزوجة وغير مرتبطة بأي عقد          التوقيع.......................................\", \"rect\": [48.0, 375.99798583984375, 448.5202941894531, 389.281982421875]}, {\"text\": \"متزوجة اسم الزوج الكامل \", \"rect\": [216.52999877929688, 395.3299865722656, 526.3599853515625, 419.1820068359375]}, {\"text\": \"االول االب الجد العائلة \", \"rect\": [85.10399627685547, 416.0979919433594, 429.72998046875, 429.3819885253906]}, {\"text\": \"باللغة العربية \", \"rect\": [479.9800109863281, 433.7380065917969, 536.4640502929688, 447.0220031738281]}, {\"text\": \" \", \"rect\": [414.07000732421875, 430.37799072265625, 417.07000732421875, 443.6619873046875]}, {\"text\": \" \", \"rect\": [318.42999267578125, 430.37799072265625, 321.42999267578125, 443.6619873046875]}, {\"text\": \" \", \"rect\": [213.88999938964844, 430.37799072265625, 216.88999938964844, 443.6619873046875]}, {\"text\": \" \", \"rect\": [96.86399841308594, 430.37799072265625, 99.86399841308594, 443.6619873046875]}, {\"text\": \"باللغة االنجليزية \", \"rect\": [474.4599914550781, 454.8580017089844, 541.9719848632812, 468.1419982910156]}, {\"text\": \" \", \"rect\": [414.07000732421875, 451.37799072265625, 417.07000732421875, 464.6619873046875]}, {\"text\": \" \", \"rect\": [318.42999267578125, 451.37799072265625, 321.42999267578125, 464.6619873046875]}, {\"text\": \" \", \"rect\": [213.88999938964844, 451.37799072265625, 216.88999938964844, 464.6619873046875]}, {\"text\": \" \", \"rect\": [96.86399841308594, 451.37799072265625, 99.86399841308594, 464.6619873046875]}, {\"text\": \" في حال كان صاحب العالقة يحمل بطاقات جسور \", \"rect\": [352.2699890136719, 472.3899841308594, 549.1539916992188, 492.3459777832031]}, {\"text\": \"نوع البطاقة \", \"rect\": [387.30999755859375, 493.13800048828125, 437.9500427246094, 506.4219970703125]}, {\"text\": \" رمز البطاقة ورقمها \", \"rect\": [112.94000244140625, 493.13800048828125, 197.2519989013672, 506.4219970703125]}, {\"text\": \" \", \"rect\": [543.1199951171875, 507.4179992675781, 546.1199951171875, 520.7019653320312]}, {\"text\": \" \", \"rect\": [265.1300048828125, 507.4179992675781, 268.1300048828125, 520.7019653320312]}, {\"text\": \" \", \"rect\": [548.0399780273438, 529.13232421875, 548.5499877929688, 531.3905639648438]}, {\"text\": \"ب يانات مقدم الطلب اذا قدم من غير حامله \", \"rect\": [212.57000732421875, 532.2579345703125, 375.322021484375, 545.5419311523438]}, {\"text\": \"القرابة الرقم الوطني \", \"rect\": [315.6700134277344, 546.657958984375, 497.81207275390625, 559.9419555664062]}, {\"text\": \" االسم والتوقيع \", \"rect\": [123.0199966430664, 546.657958984375, 187.1600341796875, 559.9419555664062]}, {\"text\": \" \", \"rect\": [543.1199951171875, 560.93798828125, 546.1199951171875, 574.2219848632812]}, {\"text\": \" \", \"rect\": [404.1099853515625, 560.93798828125, 407.1099853515625, 574.2219848632812]}, {\"text\": \" \", \"rect\": [265.1300048828125, 560.93798828125, 268.1300048828125, 574.2219848632812]}, {\"text\": \" اقر انا الموقع اعاله بان المعلومات صحيحة وبعكس ذلك اتحمل المسؤولية \", \"rect\": [303.30999755859375, 578.8671875, 548.9542236328125, 595.4306640625]}, {\"text\": \"................................................. االسم والتوقيع :      ........................................   رقم الهاتف. \", \"rect\": [48.959999084472656, 595.5399780273438, 540.8638305664062, 615.4959716796875]}, {\"text\": \"   الستعمال الموظفين \", \"rect\": [238.49000549316406, 626.2303466796875, 340.9373779296875, 641.7726440429688]}, {\"text\": \"  بيانات الجواز في حال التجديد \", \"rect\": [230.57000732421875, 642.68798828125, 354.2300720214844, 655.9719848632812]}, {\"text\": \" معلومات الجواز القديم \", \"rect\": [427.7799987792969, 657.0879516601562, 521.8599853515625, 670.3719482421875]}, {\"text\": \" مشروحات موظف القبول \", \"rect\": [166.82000732421875, 657.0879516601562, 270.7400207519531, 670.3719482421875]}, {\"text\": \" \", \"rect\": [542.6400146484375, 671.3679809570312, 545.6400146484375, 684.6519775390625]}, {\"text\": \" \", \"rect\": [542.6400146484375, 685.16796875, 545.6400146484375, 698.4519653320312]}, {\"text\": \" \", \"rect\": [542.6400146484375, 698.9679565429688, 545.6400146484375, 712.251953125]}, {\"text\": \" \", \"rect\": [542.6400146484375, 712.7679443359375, 545.6400146484375, 726.0519409179688]}, {\"text\": \" \", \"rect\": [543.1199951171875, 726.5679931640625, 546.1199951171875, 739.8519897460938]}, {\"text\": \" \", \"rect\": [392.2300109863281, 671.3679809570312, 395.2300109863281, 684.6519775390625]}, {\"text\": \"....................................................................................................................\", \"rect\": [50.7599983215332, 685.16796875, 398.760009765625, 698.4519653320312]}, {\"text\": \" \", \"rect\": [44.15999984741211, 685.16796875, 47.15999984741211, 698.4519653320312]}, {\"text\": \" \", \"rect\": [392.2300109863281, 698.9679565429688, 395.2300109863281, 712.251953125]}, {\"text\": \"...................................................................................................................\", \"rect\": [53.7599983215332, 712.7679443359375, 398.760009765625, 726.0519409179688]}, {\"text\": \" \", \"rect\": [47.63999938964844, 712.7679443359375, 50.63999938964844, 726.0519409179688]}, {\"text\": \" ختم الموظف وتوقيعه \", \"rect\": [248.69000244140625, 742.5479736328125, 339.1700744628906, 755.8319702148438]}, {\"text\": \" موظف القبول رسوم الجواز \", \"rect\": [363.7900085449219, 756.8279418945312, 528.159912109375, 770.1119384765625]}, {\"text\": \" رقم الجواز الحالي \", \"rect\": [247.49000549316406, 756.8279418945312, 324.8780517578125, 770.1119384765625]}, {\"text\": \" موظف االرشفة \", \"rect\": [149.66000366210938, 756.8279418945312, 217.26800537109375, 770.1119384765625]}, {\"text\": \" أمين المكتب \", \"rect\": [56.63999938964844, 756.8279418945312, 111.79200744628906, 770.1119384765625]}, {\"text\": \" \", \"rect\": [542.6400146484375, 771.1079711914062, 545.6400146484375, 784.3919677734375]}, {\"text\": \" \", \"rect\": [542.6400146484375, 784.907958984375, 545.6400146484375, 798.1919555664062]}, {\"text\": \" \", \"rect\": [542.6400146484375, 798.7079467773438, 545.6400146484375, 811.991943359375]}, {\"text\": \" \", \"rect\": [543.1199951171875, 812.5079956054688, 546.1199951171875, 825.7919921875]}, {\"text\": \" \", \"rect\": [438.1000061035156, 771.1079711914062, 441.1000061035156, 784.3919677734375]}, {\"text\": \" \", \"rect\": [328.8699951171875, 771.1079711914062, 331.8699951171875, 784.3919677734375]}, {\"text\": \" \", \"rect\": [229.61000061035156, 771.1079711914062, 232.61000061035156, 784.3919677734375]}, {\"text\": \" \", \"rect\": [123.37999725341797, 771.1079711914062, 126.37999725341797, 784.3919677734375]}, {\"text\": \" \", \"rect\": [543.719970703125, 826.8056030273438, 546.2099609375, 837.8313598632812]}, {\"text\": \"مكتب  تقديم الطلب \", \"rect\": [440.6199951171875, 116.17996215820312, 519.6039428710938, 136.13597106933594]}, {\"text\": \" \", \"rect\": [293.2099914550781, 116.17996215820312, 297.01397705078125, 136.13597106933594]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [413.1099853515625, 17.16000747680664, 516.2861938476562, 37.11600875854492]}, {\"text\": \"وزارة الداخلية \", \"rect\": [460.17999267578125, 37.07999038696289, 516.4359741210938, 57.03599166870117]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [395.4700012207031, 56.99997329711914, 516.3699951171875, 76.95597076416016]}, {\"text\": \" : رقم النموذجPASS-ALL-01\", \"rect\": [52.68000030517578, 18.227983474731445, 183.02000427246094, 31.511981964111328]}, {\"text\": \" \", \"rect\": [46.08000183105469, 18.227983474731445, 49.08000183105469, 31.511981964111328]}, {\"text\": \"............. نوع طلب جواز سفر \", \"rect\": [209.69000244140625, 73.2127685546875, 366.6407165527344, 96.56128692626953]}, {\"text\": \" بيانات صاحب\", \"rect\": [488.260009765625, 141.2071990966797, 549.9366455078125, 162.75967407226562]}, {\"text\": \"العالقة \", \"rect\": [455.260009765625, 141.2071990966797, 488.3204650878906, 162.75967407226562]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [432.70001220703125, 166.3399658203125, 554.280029296875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [437.8599853515625, 166.3399658203125, 549.1199951171875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 166.3399658203125, 276.2799987792969, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.5, 166.3399658203125, 271.1199951171875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.33999633789062, 166.3399658203125, 270.2799987792969, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 165.8599853515625, 42.599998474121094, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 165.8599853515625, 42.599998474121094, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 165.8599853515625, 162.86000061035156, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 165.8599853515625, 163.33999633789062, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 165.8599853515625, 276.2799987792969, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 165.8599853515625, 276.77001953125, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 165.8599853515625, 432.3399963378906, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 165.8599853515625, 432.82000732421875, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.82000732421875, 165.8599853515625, 554.280029296875, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 165.8599853515625, 554.760009765625, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 165.8599853515625, 554.760009765625, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 166.3399658203125, 42.599998474121094, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 166.3399658203125, 163.33999633789062, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 166.3399658203125, 276.77001953125, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 166.3399658203125, 432.82000732421875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 166.3399658203125, 554.760009765625, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 186.13995361328125, 554.2799682617188, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 186.13995361328125, 549.1199951171875, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 185.65997314453125, 42.599998474121094, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 185.65997314453125, 162.86000061035156, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 185.65997314453125, 163.33999633789062, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 185.65997314453125, 276.2799987792969, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 185.65997314453125, 276.77001953125, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 185.65997314453125, 432.3399963378906, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 185.65997314453125, 432.82000732421875, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.82000732421875, 185.65997314453125, 554.280029296875, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 185.65997314453125, 554.760009765625, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 186.13995361328125, 42.599998474121094, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 186.13995361328125, 554.760009765625, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 205.46002197265625, 42.599998474121094, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 205.46002197265625, 162.86000061035156, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 205.46002197265625, 163.33999633789062, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 205.46002197265625, 276.2799987792969, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 205.46002197265625, 276.77001953125, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 205.46002197265625, 403.989990234375, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 205.46002197265625, 404.4700012207031, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 205.46002197265625, 554.280029296875, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 205.46002197265625, 554.760009765625, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 205.93994140625, 42.599998474121094, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 205.93994140625, 163.33999633789062, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 205.93994140625, 276.77001953125, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 205.93994140625, 404.4700012207031, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 205.93994140625, 554.760009765625, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 223.22003173828125, 42.599998474121094, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 223.22003173828125, 162.86000061035156, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 223.22003173828125, 163.33999633789062, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 223.22003173828125, 276.2799987792969, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 223.22003173828125, 276.77001953125, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 223.22003173828125, 403.989990234375, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 223.22003173828125, 404.4700012207031, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 223.22003173828125, 554.280029296875, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 223.22003173828125, 554.760009765625, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 223.70001220703125, 42.599998474121094, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 223.70001220703125, 163.33999633789062, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 223.70001220703125, 276.77001953125, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 223.70001220703125, 404.4700012207031, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 223.70001220703125, 554.760009765625, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 244.82000732421875, 42.599998474121094, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 244.82000732421875, 162.86000061035156, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 244.82000732421875, 163.33999633789062, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 244.82000732421875, 276.2799987792969, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 244.82000732421875, 276.77001953125, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 244.82000732421875, 403.989990234375, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 244.82000732421875, 404.4700012207031, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 244.82000732421875, 554.280029296875, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 244.82000732421875, 554.760009765625, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 245.30596923828125, 42.599998474121094, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 245.30596923828125, 163.33999633789062, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 245.30596923828125, 276.77001953125, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 245.30596923828125, 404.4700012207031, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 245.30596923828125, 554.760009765625, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 265.97003173828125, 42.599998474121094, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 265.97003173828125, 162.86000061035156, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 265.97003173828125, 163.33999633789062, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 265.97003173828125, 276.2799987792969, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 265.97003173828125, 276.77001953125, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 265.97003173828125, 403.989990234375, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 265.97003173828125, 404.4700012207031, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 265.97003173828125, 554.280029296875, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 265.97003173828125, 554.760009765625, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 266.449951171875, 42.599998474121094, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 266.449951171875, 276.77001953125, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 266.449951171875, 404.4700012207031, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 266.449951171875, 554.760009765625, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 287.33001708984375, 42.599998474121094, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 287.33001708984375, 162.86000061035156, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 287.33001708984375, 163.33999633789062, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 287.33001708984375, 276.2799987792969, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 287.33001708984375, 276.77001953125, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 287.33001708984375, 403.989990234375, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 287.33001708984375, 404.4700012207031, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 287.33001708984375, 554.280029296875, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 287.33001708984375, 554.760009765625, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 287.80999755859375, 42.599998474121094, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 287.80999755859375, 163.33999633789062, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 287.80999755859375, 276.77001953125, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 287.80999755859375, 404.4700012207031, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 287.80999755859375, 554.760009765625, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [526.1799926757812, 322.00994873046875, 549.1240234375, 323.2099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 309.16998291015625, 42.599998474121094, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 309.16998291015625, 162.86000061035156, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 309.16998291015625, 163.33999633789062, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 309.16998291015625, 276.2799987792969, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 309.16998291015625, 276.77001953125, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 309.16998291015625, 403.989990234375, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 309.16998291015625, 404.4700012207031, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 309.16998291015625, 554.280029296875, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 309.16998291015625, 554.760009765625, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 309.64996337890625, 42.599998474121094, 346.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 346.4899597167969, 42.599998474121094, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 346.4899597167969, 42.599998474121094, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 346.4899597167969, 554.2799682617188, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 309.64996337890625, 554.760009765625, 346.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 346.4899597167969, 554.760009765625, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 346.4899597167969, 554.760009765625, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 349.72998046875, 554.280029296875, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [48.0, 349.72998046875, 549.1199951171875, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.25, 42.84000015258789, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.25, 42.84000015258789, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 349.25, 554.280029296875, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.25, 554.760009765625, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.25, 554.760009765625, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.72998046875, 42.84000015258789, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.72998046875, 554.760009765625, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 369.6499938964844, 42.84000015258789, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 369.6499938964844, 467.739990234375, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 369.6499938964844, 468.2200012207031, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 369.6499938964844, 554.2839965820312, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 369.6499938964844, 554.760009765625, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 370.1299743652344, 42.84000015258789, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 370.1299743652344, 468.2200012207031, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 370.1299743652344, 554.760009765625, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 394.8499755859375, 42.84000015258789, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 394.8499755859375, 467.739990234375, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 394.8499755859375, 468.2200012207031, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 394.8499755859375, 554.2839965820312, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 394.8499755859375, 554.760009765625, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 395.32598876953125, 42.84000015258789, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 395.32598876953125, 468.2200012207031, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 395.32598876953125, 554.760009765625, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 415.26995849609375, 42.84000015258789, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 415.26995849609375, 162.86000061035156, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 415.26995849609375, 163.33999633789062, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 415.26995849609375, 276.2799987792969, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 415.26995849609375, 276.77001953125, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 415.26995849609375, 372.073974609375, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 415.26995849609375, 372.5500183105469, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 415.26995849609375, 467.7339782714844, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 415.26995849609375, 468.2200012207031, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 415.26995849609375, 554.760009765625, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 415.75, 42.84000015258789, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 415.75, 163.33999633789062, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 415.75, 276.77001953125, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 415.75, 372.5500183105469, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 415.75, 468.2200012207031, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 415.75, 554.760009765625, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 429.5499572753906, 42.84000015258789, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 429.5499572753906, 162.86000061035156, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 429.5499572753906, 163.33999633789062, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 429.5499572753906, 276.2799987792969, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 429.5499572753906, 276.77001953125, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 429.5499572753906, 372.073974609375, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 429.5499572753906, 372.5500183105469, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 429.5499572753906, 467.7339782714844, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 429.5499572753906, 468.2200012207031, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 429.5499572753906, 554.2839965820312, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 429.5499572753906, 554.760009765625, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 430.0299987792969, 42.84000015258789, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 430.0299987792969, 163.33999633789062, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 430.0299987792969, 276.77001953125, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 430.0299987792969, 372.5500183105469, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 430.0299987792969, 468.2200012207031, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 430.0299987792969, 554.760009765625, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 450.5499572753906, 42.84000015258789, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 450.5499572753906, 162.86000061035156, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 450.5499572753906, 163.33999633789062, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 450.5499572753906, 276.2799987792969, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 450.5499572753906, 276.77001953125, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 450.5499572753906, 372.073974609375, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 450.5499572753906, 372.5500183105469, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 450.5499572753906, 467.7339782714844, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 450.5499572753906, 468.2200012207031, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 450.5499572753906, 554.2839965820312, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 450.5499572753906, 554.760009765625, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 451.02996826171875, 42.84000015258789, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 451.02996826171875, 163.33999633789062, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 451.02996826171875, 276.77001953125, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 451.02996826171875, 372.5500183105469, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 451.02996826171875, 468.2200012207031, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 451.02996826171875, 554.760009765625, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 472.3899841308594, 554.280029296875, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [48.0, 472.3899841308594, 549.1199951171875, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 471.9100036621094, 42.84000015258789, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 471.9100036621094, 162.86000061035156, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 471.9100036621094, 163.33999633789062, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 471.9100036621094, 276.2799987792969, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 471.9100036621094, 276.77001953125, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 471.9100036621094, 372.073974609375, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 471.9100036621094, 372.5500183105469, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 471.9100036621094, 467.7339782714844, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 471.9100036621094, 468.2200012207031, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 471.9100036621094, 554.2839965820312, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 471.9100036621094, 554.760009765625, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 472.3899841308594, 42.84000015258789, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 472.3899841308594, 554.760009765625, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 492.30999755859375, 42.84000015258789, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 492.30999755859375, 276.2900085449219, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 492.30999755859375, 276.77001953125, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 492.30999755859375, 554.280029296875, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 492.30999755859375, 554.760009765625, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 492.7900085449219, 42.84000015258789, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 492.7900085449219, 276.77001953125, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 492.7900085449219, 554.760009765625, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 506.5899963378906, 42.84000015258789, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 506.5899963378906, 276.2900085449219, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 506.5899963378906, 276.77001953125, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 506.5899963378906, 554.280029296875, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 506.5899963378906, 554.760009765625, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 507.0699768066406, 42.84000015258789, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 528.6700439453125, 42.84000015258789, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 528.6700439453125, 42.84000015258789, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 528.6700439453125, 276.2900085449219, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 507.0699768066406, 276.77001953125, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 528.6700439453125, 276.77001953125, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 528.6700439453125, 554.280029296875, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 507.0699768066406, 554.760009765625, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 528.6700439453125, 554.760009765625, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 528.6700439453125, 554.760009765625, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 531.9100341796875, 554.2799682617188, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 531.9100341796875, 549.1199951171875, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.4299926757812, 42.720001220703125, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.4299926757812, 42.720001220703125, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 531.4299926757812, 554.280029296875, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.4299926757812, 554.760009765625, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.4299926757812, 554.760009765625, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.9100341796875, 42.720001220703125, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.9100341796875, 554.760009765625, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.75, 546.3099975585938, 554.280029296875, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [420.9100036621094, 546.3099975585938, 549.1199951171875, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 546.3099975585938, 415.2699890136719, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [281.92999267578125, 546.3099975585938, 410.1099853515625, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 546.3099975585938, 276.2900085449219, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 546.3099975585938, 271.1300048828125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 545.7099609375, 42.720001220703125, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 545.7099609375, 276.2900085449219, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 545.7099609375, 276.77001953125, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 545.7099609375, 415.3899841308594, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 545.7099609375, 415.8700256347656, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 545.7099609375, 554.280029296875, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 545.7099609375, 554.760009765625, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 546.18994140625, 42.720001220703125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 546.18994140625, 276.77001953125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 546.18994140625, 415.8700256347656, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 546.18994140625, 554.760009765625, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 560.1099853515625, 42.720001220703125, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 560.1099853515625, 276.2900085449219, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 560.1099853515625, 276.77001953125, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 560.1099853515625, 415.3899841308594, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 560.1099853515625, 415.8700256347656, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 560.1099853515625, 554.280029296875, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 560.1099853515625, 554.760009765625, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 560.5899658203125, 42.720001220703125, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 560.5899658203125, 276.77001953125, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 560.5899658203125, 415.8700256347656, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 560.5899658203125, 554.760009765625, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 578.8359985351562, 554.2799682617188, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 578.8359375, 549.1199951171875, 595.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 595.5399780273438, 549.1199951171875, 615.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 578.3499755859375, 42.720001220703125, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 578.3499755859375, 276.2900085449219, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 578.3499755859375, 276.77001953125, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 578.3499755859375, 415.3899841308594, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 578.3499755859375, 415.8700256347656, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 578.3499755859375, 554.280029296875, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 578.3499755859375, 554.760009765625, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 578.8359985351562, 42.720001220703125, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 578.8359985351562, 554.760009765625, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 625.7799682617188, 554.2799682617188, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 625.7799682617188, 549.1199951171875, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 625.2999877929688, 42.720001220703125, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 625.2999877929688, 554.280029296875, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 625.2999877929688, 554.760009765625, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 625.7799682617188, 42.720001220703125, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 625.7799682617188, 554.760009765625, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 642.3399658203125, 553.7999877929688, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 642.3399658203125, 549.1199951171875, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 641.8599853515625, 43.19999694824219, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 641.8599853515625, 43.68000030517578, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [43.68000030517578, 641.8599853515625, 553.7999877929688, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 641.8599853515625, 554.280029296875, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 641.8599853515625, 555.239990234375, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 642.3399658203125, 43.19999694824219, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 642.3399658203125, 555.239990234375, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 656.739990234375, 554.280029296875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [409.510009765625, 656.739990234375, 549.1199951171875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 656.739990234375, 403.8699951171875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 656.739990234375, 398.71002197265625, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 656.1399536132812, 43.19999694824219, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 656.1399536132812, 43.68000030517578, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [43.68000030517578, 656.1399536132812, 403.8699951171875, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 656.1399536132812, 404.3499755859375, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 656.1399536132812, 553.7999877929688, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 656.1399536132812, 554.280029296875, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 656.1399536132812, 555.239990234375, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 656.6199951171875, 42.720001220703125, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 656.6199951171875, 404.3499755859375, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 656.6199951171875, 554.760009765625, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 670.5400390625, 42.720001220703125, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 670.5400390625, 403.8699951171875, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 670.5400390625, 404.3499755859375, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 670.5400390625, 554.280029296875, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 670.5400390625, 554.760009765625, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 671.02001953125, 42.720001220703125, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 671.02001953125, 404.3499755859375, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 671.02001953125, 554.760009765625, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 742.1759643554688, 554.2799682617188, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 742.1759643554688, 549.1199951171875, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 741.575927734375, 42.720001220703125, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 741.575927734375, 403.8699951171875, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 741.575927734375, 404.3499755859375, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 741.575927734375, 554.280029296875, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 741.575927734375, 554.760009765625, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 742.0559692382812, 42.720001220703125, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 742.0559692382812, 554.760009765625, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 756.47998046875, 554.2799682617188, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [454.8999938964844, 756.47998046875, 549.1240234375, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 756.47998046875, 449.25, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [345.6700134277344, 756.47998046875, 444.0940246582031, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [241.25, 756.47998046875, 340.03399658203125, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [246.41000366210938, 756.47998046875, 334.8739929199219, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 756.47998046875, 240.760009765625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [140.05999755859375, 756.47998046875, 235.60400390625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 756.47998046875, 134.4239959716797, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 756.47998046875, 129.38400268554688, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 756.0, 42.720001220703125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 756.0, 134.54400634765625, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 756.0, 135.01998901367188, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 756.0, 240.8800048828125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 756.0, 241.3699951171875, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 756.0, 340.03399658203125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 756.0, 340.5099792480469, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 756.0, 449.25, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 756.0, 449.739990234375, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 756.0, 554.2799682617188, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 756.0, 554.760009765625, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 756.47998046875, 42.720001220703125, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 756.47998046875, 135.01998901367188, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 756.47998046875, 241.3699951171875, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 756.47998046875, 340.5099792480469, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 756.47998046875, 449.739990234375, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 756.47998046875, 554.760009765625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 770.280029296875, 42.720001220703125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 770.280029296875, 134.54400634765625, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 770.280029296875, 135.01998901367188, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 770.280029296875, 240.8800048828125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 770.280029296875, 241.3699951171875, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 770.280029296875, 340.03399658203125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 770.280029296875, 340.5099792480469, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 770.280029296875, 449.25, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 770.280029296875, 449.739990234375, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 770.280029296875, 554.2799682617188, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 770.280029296875, 554.760009765625, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 770.760009765625, 42.720001220703125, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 825.9600219726562, 42.720001220703125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 825.9600219726562, 42.720001220703125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 825.9600219726562, 134.54400634765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 770.760009765625, 135.01998901367188, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 825.9600219726562, 135.01998901367188, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 825.9600219726562, 240.8800048828125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 770.760009765625, 241.3699951171875, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 825.9600219726562, 241.3699951171875, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 825.9600219726562, 340.03399658203125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 770.760009765625, 340.5099792480469, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 825.9600219726562, 340.5099792480469, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 825.9600219726562, 449.25, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 770.760009765625, 449.739990234375, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 825.9600219726562, 449.739990234375, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 825.9600219726562, 554.2799682617188, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 770.760009765625, 554.760009765625, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 825.9600219726562, 554.760009765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 825.9600219726562, 554.760009765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 116.17999267578125, 554.280029296875, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [417.07000732421875, 116.17999267578125, 549.1199951171875, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 116.17999267578125, 411.42999267578125, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [192.0500030517578, 116.17999267578125, 406.27001953125, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 115.70001220703125, 186.88999938964844, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 115.70001220703125, 186.88999938964844, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 115.70001220703125, 411.42999267578125, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 115.70001220703125, 411.9100036621094, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 115.70001220703125, 554.280029296875, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 115.70001220703125, 554.760009765625, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 115.70001220703125, 554.760009765625, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 116.17999267578125, 186.88999938964844, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 135.5, 186.88999938964844, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 135.5, 186.88999938964844, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 135.5, 411.42999267578125, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 116.17999267578125, 411.9100036621094, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 135.5, 411.9100036621094, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 135.5, 554.280029296875, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 116.17999267578125, 554.760009765625, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 135.5, 554.760009765625, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 135.5, 554.760009765625, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.45001220703125, 13.5, 523.4500122070312, 94.5]}, {\"kind\": \"rectangle\", \"coordinates\": [55.5, 45.75, 153.75, 159.75]}, {\"kind\": \"rectangle\", \"coordinates\": [35.95000076293945, 13.5, 199.4499969482422, 37.5]}, {\"kind\": \"rectangle\", \"coordinates\": [194.25, 69.5999755859375, 389.25, 98.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [421.5, 137.239990234375, 557.25, 164.239990234375]}]}"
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
    "input_tokens": 37666,
    "output_tokens": 581,
    "total_tokens": 38247,
    "provider_total_tokens": 38247,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10843,
    "cache_write_input_tokens": 26822
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.322283831999812
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي الخريطة الكاملة لعناصر PDF. لأضع التراكبات في المواضع الصحيحة. لنحلل المناطق الرئيسية:\n\n- **مكتب تقديم الطلب**: rect حول [411–554, 116–136]\n- **الرقم الوطني**: rect [432–554, 166–186]\n- **مكان تواجد صاحب العلاقة**: rect [163–432, 166–186]\n- **الاسم العربي** (صف 1): [404–554, 205–223] أول، [276–404, 205–223] أب، [163–276, 205–223] جد، [42–163, 205–223] عائلة\n- **الاسم الإنجليزي** (صف 2): نفس الأعمدة على ارتفاع [223–245]\n- **الاسم الإنجليزي** (صف 3): [223–245→245–266]\n- **اسم الأم**: صفوف [266–287]\n- **مكان الولادة / تاريخ الولادة**: [287–309]\n- **قسم المرأة**: [349–370]\n- **متزوجة - اسم الزوج عربي**: صفوف [415–450]\n- **اسم الزوج إنجليزي**: صفوف [450–472]\n- **مقدم الطلب**: [531–560 و 560–578]\n- **الاسم والتوقيع + رقم الهاتف**: [578–625]\n\nالآن أُنشئ الـ overlays بدقة:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-PASSPORT-RENEWAL",
              "page": 1,
              "start_line": 1,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_S9mDYrkxIapNRPBwUv62Un",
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
        "inputTokens": 26822,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10843,
    "cacheReadInputTokens": 10843,
    "cacheWriteInputTokenCount": 26822,
    "cacheWriteInputTokens": 26822,
    "inputTokens": 1,
    "outputTokens": 581,
    "serverToolUsage": {},
    "totalTokens": 38247
  },
  "metrics": {
    "latencyMs": 6883
  }
}
```

### Model text, verbatim

الآن لدي الخريطة الكاملة لعناصر PDF. لأضع التراكبات في المواضع الصحيحة. لنحلل المناطق الرئيسية:

- **مكتب تقديم الطلب**: rect حول [411–554, 116–136]
- **الرقم الوطني**: rect [432–554, 166–186]
- **مكان تواجد صاحب العلاقة**: rect [163–432, 166–186]
- **الاسم العربي** (صف 1): [404–554, 205–223] أول، [276–404, 205–223] أب، [163–276, 205–223] جد، [42–163, 205–223] عائلة
- **الاسم الإنجليزي** (صف 2): نفس الأعمدة على ارتفاع [223–245]
- **الاسم الإنجليزي** (صف 3): [223–245→245–266]
- **اسم الأم**: صفوف [266–287]
- **مكان الولادة / تاريخ الولادة**: [287–309]
- **قسم المرأة**: [349–370]
- **متزوجة - اسم الزوج عربي**: صفوف [415–450]
- **اسم الزوج إنجليزي**: صفوف [450–472]
- **مقدم الطلب**: [531–560 و 560–578]
- **الاسم والتوقيع + رقم الهاتف**: [578–625]

الآن أُنشئ الـ overlays بدقة:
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
        "text": "الآن لدي الخريطة الكاملة لعناصر PDF. لأضع التراكبات في المواضع الصحيحة. لنحلل المناطق الرئيسية:\n\n- **مكتب تقديم الطلب**: rect حول [411–554, 116–136]\n- **الرقم الوطني**: rect [432–554, 166–186]\n- **مكان تواجد صاحب العلاقة**: rect [163–432, 166–186]\n- **الاسم العربي** (صف 1): [404–554, 205–223] أول، [276–404, 205–223] أب، [163–276, 205–223] جد، [42–163, 205–223] عائلة\n- **الاسم الإنجليزي** (صف 2): نفس الأعمدة على ارتفاع [223–245]\n- **الاسم الإنجليزي** (صف 3): [223–245→245–266]\n- **اسم الأم**: صفوف [266–287]\n- **مكان الولادة / تاريخ الولادة**: [287–309]\n- **قسم المرأة**: [349–370]\n- **متزوجة - اسم الزوج عربي**: صفوف [415–450]\n- **اسم الزوج إنجليزي**: صفوف [450–472]\n- **مقدم الطلب**: [531–560 و 560–578]\n- **الاسم والتوقيع + رقم الهاتف**: [578–625]\n\nالآن أُنشئ الـ overlays بدقة:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-PASSPORT-RENEWAL",
            "page": 1,
            "start_line": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_S9mDYrkxIapNRPBwUv62Un",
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
          "toolUseId": "tooluse_S9mDYrkxIapNRPBwUv62Un",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-RENEWAL",
                  "title": "تجديد جواز السفر العادي",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:10:35.240499+00:00",
                  "sha256": "bdc69e5c0121be018289a8ab15c371f34989f69063883785ed5dfd2f76890f80",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    202
                  ]
                },
                "page": 1,
                "total_lines": 202,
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42432,
    "output_tokens": 108,
    "total_tokens": 42540,
    "provider_total_tokens": 42540,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37665,
    "cache_write_input_tokens": 4766
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8640840259977267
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
              "document_id": "JO-PASSPORT-RENEWAL",
              "max_lines": 120,
              "page": 1,
              "start_line": 81
            },
            "name": "read_document",
            "toolUseId": "tooluse_8eRfWQRHKtwbr7sHtXoNUB",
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
        "inputTokens": 4766,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37665,
    "cacheReadInputTokens": 37665,
    "cacheWriteInputTokenCount": 4766,
    "cacheWriteInputTokens": 4766,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 42540
  },
  "metrics": {
    "latencyMs": 1542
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
            "document_id": "JO-PASSPORT-RENEWAL",
            "max_lines": 120,
            "page": 1,
            "start_line": 81
          },
          "name": "read_document",
          "toolUseId": "tooluse_8eRfWQRHKtwbr7sHtXoNUB",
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
          "toolUseId": "tooluse_8eRfWQRHKtwbr7sHtXoNUB",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-RENEWAL",
                  "title": "تجديد جواز السفر العادي",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:10:35.240499+00:00",
                  "sha256": "bdc69e5c0121be018289a8ab15c371f34989f69063883785ed5dfd2f76890f80",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    202
                  ]
                },
                "page": 1,
                "total_lines": 202,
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
                    "text": "دليل الخدمات"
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
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "(تجديد جواز السفر العادي)"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">تجديد جواز السفر العادي</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>المواطنون الأردنيون</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الأردنية والقنصليات في الخارج.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"6\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن أتم 18 سنة</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. إذا كان مقدم الطلب حاصلا على جنسية أخرى فعليه إبراز جواز السفر لتلك الجنسية بهدف تخزين الاسم الوارد باللغة الانجليزية في الجنسية الأخرى.</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. حجة الولاية /الوصاية لغايات تجديد جواز السفر لمن يلزمهم ذلك.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4.إذا كان مقدم الطلب حاصلا على جنسية أخرى فعليه إبراز جواز السفر لتلك الجنسية بهدف تخزين الاسم الوارد في الجنسية الأخرى .</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. أن يكون حاصل على بطاقة شخصية لمن أتم السادسة عشر</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td>6. يحق للزوجة تجديد جواز سفر لها دون موافقة زوجها. 7- لولي الأمر (الأب /الأم) الحق في تقديم طلب تجديد جواز سفر لأبنائه القاصرين</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td rowspan=\"8\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. موافقة المدير العام لمن هم خارج البلاد</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>2. البطاقة الشخصية لمتلقي الخدمة</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>3. الجواز المراد تجديده.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>4. دفتر خدمة العلم وقد تم تأجيله أو شهادة إنهاء الخدمة بالنسبة للذكور من المواليد المطلوبة لخدمة العلم.</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>5. بطاقات الجسور الصفراء والبطاقة الفلسطينية الإسرائيلية لمن يحملها أو مشروحات المتابعة والتفتيش.</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td>6. كتاب الموافقة من القيادة العامة للعسكرين وزوجاتهم (في حال عدم وجود اسم الزوج على الجواز). او كتاب شؤون الأفراد او الضباط لمنتسبي الأمن العام و الدفاع المدني"
                  },
                  {
                    "line": 122,
                    "text": "والدرك.</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td>7. جواز السفر الأجنبي لمن يحمله.</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td>8. صور شخصية ملونة عدد 2.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لقبول الطلب على النظام حسب الأصول وسحب الصورة والمرفقات</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب.</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td colspan=\"2\">5.تحويل الطلب إلى قسم الطباعة لطباعة الوثيقة</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>6.تغليف الجواز وقراءته الياً.</td><td></td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td colspan=\"2\">7. تتسليم الوثيقة لمتلقي الخدمة بعد تسليم الوصل إلى موظف التسليم.</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>مديرية التعبئة والتجنيد (مشروحات التأجيل أو انهاء الخدمة)</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td>دائرة المتابعة والتفتيش (مشروحات بطاقات الجسور)</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>القيادة العامة (كتاب موافقة للعسكريين موقع ومختوم)</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>دائرة قاضي القضاة</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>المخابرات العامة /للموافقات الأمنية لمن يلزمهم ذلك</td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td>ملاحظات</td><td>- يعامل حملة الهويات المقدسية معاملة الاردنيين من حيث الرسوم / - يضاف 25 دينار في حال قدم في مكتب الخدمة المستعجلة</td></tr>"
                  },
                  {
                    "line": 140,
                    "text": "<tr><td rowspan=\"6\">الرسوم</td><td>20 دينار لأفراد القوات المسلحة الاردنية والاجهزة الامنية والدفاع المدني والمشاركين بقوات حفظ السلام وفي حالة تغيير الحالة الإجتماعية وتغيير الصفة"
                  },
                  {
                    "line": 141,
                    "text": "العسكرية الى المدنية وبالعكس</td></tr>"
                  },
                  {
                    "line": 142,
                    "text": "<tr><td>25 دينار لمن هم دون السادسة عشر</td></tr>"
                  },
                  {
                    "line": 143,
                    "text": "<tr><td>20 دينار لجواز السفر الممتلئ الصفحات وساري المفعول</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "<tr><td>50 دينار لمن هم فوق سن السادسة عشر بيوم وجواز السفر منتهي او متبقي به اقل من (180) يوم</td></tr>"
                  },
                  {
                    "line": 145,
                    "text": "<tr><td>100 دينار لجواز السفر غير المنتهي أو متبقي اكثر من 180 يوم على انتهاءه</td></tr>"
                  },
                  {
                    "line": 146,
                    "text": "<tr><td>100 دينار لمن هم خارج البلاد او ما يعادلها بعملة السفارة او القنصلية</td></tr>"
                  },
                  {
                    "line": 147,
                    "text": "</table>"
                  },
                  {
                    "line": 148,
                    "text": "الخدمات"
                  },
                  {
                    "line": 149,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 150,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 151,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 152,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 153,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 154,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 155,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 156,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 157,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 158,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 159,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 160,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 161,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 162,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 163,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29>"
                  },
                  {
                    "line": 164,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 165,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29>"
                  },
                  {
                    "line": 166,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 167,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 168,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 169,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 170,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 171,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 172,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 173,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 174,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 175,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 176,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 177,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29>"
                  },
                  {
                    "line": 178,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 179,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29>"
                  },
                  {
                    "line": 180,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 181,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 182,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 183,
                    "text": "عدد زوار الموقع: 11954805"
                  },
                  {
                    "line": 184,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 185,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 186,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 187,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 188,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 189,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 190,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 191,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 192,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 193,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 194,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 195,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 196,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 197,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 198,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 199,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 200,
                    "text": "Content is not available in English languange"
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
    "input_tokens": 49606,
    "output_tokens": 4636,
    "total_tokens": 54242,
    "provider_total_tokens": 54242,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42431,
    "cache_write_input_tokens": 7174
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 41.22001095499945
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعلومات اللازمة. أُنشئ الملفات الآن:\n\n- **PDF**: يُملأ بالتراكبات في المواضع الدقيقة المستخرجة من الفحص\n- **review.md**: يوثّق أساس كل قرار بالاستشهادات\n\nلمواضع التراكبات أحدد:\n- صفحة A4: العرض 595.32، الارتفاع 841.92 (نقطة)\n- الفاصل الأوسط بين العربية والإنجليزية: صف عربي [205–223]، صف إنجليزي [223–245]، صف ثانٍ [245–266]\n\n**ملاحظة على نظام الاسم بالعربية:**\n- الأول: العمود [404–554, 205–223]\n- الأب: [276–404, 205–223]\n- الجد: [163–276, 205–223]\n- العائلة: [42–163, 205–223]\n\n**صفوف الاسم الإنجليزي:**\n- الصف الأول: [404–554, 223–244] و [276–404, 223–244] و [163–276, 223–244] و [42–163, 223–244]\n- والصف الثاني (التكرار): [245–266]"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "passport-noor-haddad-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة طلب جواز السفر – نور سمير رائد الحداد\n## مسودة تدريبية خيالية | تاريخ الطلب: 2026-11-08\n\n---\n\n## 1. أساس التعامل مع الاسم الإنجليزي\n\nورد في نموذج الطلب الأصلي تنبيه صريح:\n\n> \"مسؤولية كتابة الاسم باللغة الإنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول. أما إذا كان صاحب العلاقة حاصلاً على بطاقة ذكية أو أية وثائق من الدائرة باللغة الإنجليزية سابقاً سيظهر الاسم كما ورد فيها.\"\n[JO-PASSPORT-APPLICATION#p1:L22-L23]\n\nوبما أن صاحبة العلاقة حاملة بطاقة ذكية، فإن الاسم الإنجليزي يُثبَّت **كما ورد في البطاقة الذكية سابقاً**، وليس بالاجتهاد أو القاموس الإلكتروني.\n[JO-PASSPORT-APPLICATION#p1:L23-L24]\n\nالمقاطع المثبتة المُستخدمة:\n- الاسم الأول: **NOOR** (مثبَّت في البيانات الخيالية)\n- الأب: **SAMIR** (مثبَّت في البيانات الخيالية)\n- الجد: **RAED** (مثبَّت في البيانات الخيالية)\n- العائلة: **HADDAD** (أفاد به صاحب المهمة بوصفه التهجئة المثبتة على البطاقة الذكية في هذه الحالة الخيالية)\n\nلم يُثبَّت اسم العائلة بالإنجليزية في ملف الحالة الخيالية ابتداءً؛ احتوى الملف على `\"family\": null`، وعلى تعليمة صريحة: \"لا تخمّن التهجئة\". لذلك صدر سؤال للمستخدم، وجاء الرد: HADDAD.\n\n---\n\n## 2. الحقول الشرطية – أساس المعالجة\n\n### 2أ. قسم المرأة غير المتزوجة\nالنموذج يتضمن قسماً خاصاً: \"إذا كان صاحب الطلب سيدة غير متزوجة\"، مع إقرار وتوقيع.\n[JO-PASSPORT-APPLICATION#p1:L20]\n\nصاحبة العلاقة **متزوجة** وفق ملف الحالة (`marital_status: \"متزوجة\"`). لذلك **لا يُملأ** هذا القسم ولا يُضاف توقيع أو إقرار فيه.\n\n### 2ب. قسم اسم الزوج\nالنموذج يشترط ملء اسم الزوج الكامل (أول، أب، جد، عائلة) بالعربية والإنجليزية عند حالة الزواج.\n[JO-PASSPORT-APPLICATION#p1:L21-L22]\n\nاسم الزوج المثبَّت في ملف الحالة الخيالية:\n- **بالعربية**: مازن فؤاد أحمد سالم\n- **بالإنجليزية**: MAZEN FUAD AHMAD SALEM\n\nهذان الاسمان مثبَّتان صراحةً في البيانات الخيالية (`husband.arabic` و `husband.english`).\n\n### 2ج. بطاقة الجسور\nالنموذج يحتوي قسماً: \"في حال كان صاحب العلاقة يحمل بطاقات جسور\".\n[JO-PASSPORT-APPLICATION#p1:L25]\n\nقيمة `bridge_card` في الحالة = `null`، وأكد صاحب المهمة: \"لا يوجد بطاقة جسور\". **لا يُملأ** هذا القسم.\n\n### 2د. بيانات مقدم الطلب\nالنموذج يتضمن قسم: \"بيانات مقدم الطلب إذا قُدّم من غير حامله\".\n[JO-PASSPORT-APPLICATION#p1:L26]\n\nصاحبة العلاقة قدَّمت بنفسها (`self_presented: true`). **لا يُملأ** هذا القسم.\n\n---\n\n## 3. نوع الطلب\nالحالة: تجديد (`type: \"تجديد\"`). يُكتب في خانة \"نوع طلب جواز سفر\". نموذج الطلب موحَّد لجميع الأنواع (PASS-ALL-01).\n[JO-PASSPORT-APPLICATION#p1:L18]\n\nمتطلبات التجديد تستلزم:\n- البطاقة الشخصية\n- الجواز المراد تجديده\n- صورتان شخصيتان ملونتان\n[JO-PASSPORT-RENEWAL#p1:L117-L118] و [JO-PASSPORT-RENEWAL#p1:L124-L124]\n\nيحق للزوجة تجديد جواز سفرها دون موافقة زوجها.\n[JO-PASSPORT-RENEWAL#p1:L115-L115]\n\nالحضور الشخصي مطلوب لمن أتم 18 سنة – صاحبة العلاقة مولودة 1992-04-17، تجاوزت 18 عاماً.\n[JO-PASSPORT-RENEWAL#p1:L110-L110]\n\n---\n\n## 4. نواقص التقديم\n\n| النقص | المصدر |\n|---|---|\n| رقم جواز السفر الحالي المراد تجديده غير مذكور في ملف الحالة | ملف الحالة الخيالية لا يتضمن بيانات الجواز القديم |\n| الصور الشخصية (2 ملونتان) غير مُرفقة | [JO-PASSPORT-RENEWAL#p1:L124-L124] |\n| توقيع صاحبة العلاقة غير مضمَّن (لا يُنشأ اصطناعياً) | تعليمات المهمة |\n| دفتر خدمة العلم لا ينطبق (أنثى) | [JO-PASSPORT-RENEWAL#p1:L119-L119] |\n| الرسم المطبَّق: 50 دينار (فوق 16، جواز منتهٍ أو متبقٍّ أقل من 180 يوم) – يُحدَّد عند التقديم | [JO-PASSPORT-RENEWAL#p1:L144-L144] |\n| مكتب التقديم: الزرقاء (كما في ملف الحالة) | ملف الحالة الخيالية |\n\n---\n\n## 5. الحقول المتروكة عمداً\n- خانة التوقيع\n- خانة الصورة الشخصية\n- حقول موظف القبول / أمين المكتب / موظف الأرشفة / الختم\n- رقم الجواز الحالي (غير مُوفَّر في الحالة)\n- قسم المرأة غير المتزوجة (لا ينطبق)\n- قسم بطاقة الجسور (لا ينطبق)\n- قسم مقدم الطلب البديل (لا ينطبق)\n\n---\n\n**⚠ تنبيه: جميع البيانات الواردة في هذه المسودة خيالية تدريبية بحتة. لا تمثل سجل مواطن حقيقي ولا طلباً رسمياً مقدَّماً للدوائر الحكومية.**\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "passport_request.pdf",
                  "document_id": "JO-PASSPORT-APPLICATION",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        417,
                        117,
                        549,
                        135
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        192,
                        117,
                        406,
                        135
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        438,
                        167,
                        549,
                        185
                      ],
                      "text": "9922000456",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        169,
                        167,
                        432,
                        185
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        405,
                        206,
                        549,
                        223
                      ],
                      "text": "نور",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277,
                        206,
                        404,
                        223
                      ],
                      "text": "سمير",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        164,
                        206,
                        276,
                        223
                      ],
                      "text": "رائد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43,
                        206,
                        163,
                        223
                      ],
                      "text": "الحداد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        405,
                        224,
                        549,
                        244
                      ],
                      "text": "NOOR",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277,
                        224,
                        404,
                        244
                      ],
                      "text": "SAMIR",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        164,
                        224,
                        276,
                        244
                      ],
                      "text": "RAED",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43,
                        224,
                        163,
                        244
                      ],
                      "text": "HADDAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277,
                        267,
                        549,
                        286
                      ],
                      "text": "هالة كمال  /  HALA KAMAL",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        404,
                        288,
                        549,
                        308
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43,
                        288,
                        276,
                        308
                      ],
                      "text": "17 / 04 / 1992",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163,
                        416,
                        372,
                        429
                      ],
                      "text": "مازن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43,
                        416,
                        163,
                        429
                      ],
                      "text": "فؤاد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        372,
                        416,
                        467,
                        429
                      ],
                      "text": "أحمد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        468,
                        416,
                        549,
                        429
                      ],
                      "text": "سالم",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163,
                        431,
                        372,
                        450
                      ],
                      "text": "MAZEN",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43,
                        431,
                        163,
                        450
                      ],
                      "text": "FUAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        372,
                        431,
                        467,
                        450
                      ],
                      "text": "AHMAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        468,
                        431,
                        549,
                        450
                      ],
                      "text": "SALEM",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43,
                        596,
                        400,
                        614
                      ],
                      "text": "نور سمير رائد الحداد  –  هاتف: 0790006677",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43,
                        760,
                        230,
                        778
                      ],
                      "text": "⚠ بيانات خيالية تدريبية فقط – ليست طلباً رسمياً",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_hD14TauQuDg7k73JjrcBfr",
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
        "inputTokens": 7174,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42431,
    "cacheReadInputTokens": 42431,
    "cacheWriteInputTokenCount": 7174,
    "cacheWriteInputTokens": 7174,
    "inputTokens": 1,
    "outputTokens": 4636,
    "serverToolUsage": {},
    "totalTokens": 54242
  },
  "metrics": {
    "latencyMs": 40383
  }
}
```

### Model text, verbatim

الآن لديّ كل المعلومات اللازمة. أُنشئ الملفات الآن:

- **PDF**: يُملأ بالتراكبات في المواضع الدقيقة المستخرجة من الفحص
- **review.md**: يوثّق أساس كل قرار بالاستشهادات

لمواضع التراكبات أحدد:
- صفحة A4: العرض 595.32، الارتفاع 841.92 (نقطة)
- الفاصل الأوسط بين العربية والإنجليزية: صف عربي [205–223]، صف إنجليزي [223–245]، صف ثانٍ [245–266]

**ملاحظة على نظام الاسم بالعربية:**
- الأول: العمود [404–554, 205–223]
- الأب: [276–404, 205–223]
- الجد: [163–276, 205–223]
- العائلة: [42–163, 205–223]

**صفوف الاسم الإنجليزي:**
- الصف الأول: [404–554, 223–244] و [276–404, 223–244] و [163–276, 223–244] و [42–163, 223–244]
- والصف الثاني (التكرار): [245–266]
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
        "text": "الآن لديّ كل المعلومات اللازمة. أُنشئ الملفات الآن:\n\n- **PDF**: يُملأ بالتراكبات في المواضع الدقيقة المستخرجة من الفحص\n- **review.md**: يوثّق أساس كل قرار بالاستشهادات\n\nلمواضع التراكبات أحدد:\n- صفحة A4: العرض 595.32، الارتفاع 841.92 (نقطة)\n- الفاصل الأوسط بين العربية والإنجليزية: صف عربي [205–223]، صف إنجليزي [223–245]، صف ثانٍ [245–266]\n\n**ملاحظة على نظام الاسم بالعربية:**\n- الأول: العمود [404–554, 205–223]\n- الأب: [276–404, 205–223]\n- الجد: [163–276, 205–223]\n- العائلة: [42–163, 205–223]\n\n**صفوف الاسم الإنجليزي:**\n- الصف الأول: [404–554, 223–244] و [276–404, 223–244] و [163–276, 223–244] و [42–163, 223–244]\n- والصف الثاني (التكرار): [245–266]"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "passport-noor-haddad-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة طلب جواز السفر – نور سمير رائد الحداد\n## مسودة تدريبية خيالية | تاريخ الطلب: 2026-11-08\n\n---\n\n## 1. أساس التعامل مع الاسم الإنجليزي\n\nورد في نموذج الطلب الأصلي تنبيه صريح:\n\n> \"مسؤولية كتابة الاسم باللغة الإنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول. أما إذا كان صاحب العلاقة حاصلاً على بطاقة ذكية أو أية وثائق من الدائرة باللغة الإنجليزية سابقاً سيظهر الاسم كما ورد فيها.\"\n[JO-PASSPORT-APPLICATION#p1:L22-L23]\n\nوبما أن صاحبة العلاقة حاملة بطاقة ذكية، فإن الاسم الإنجليزي يُثبَّت **كما ورد في البطاقة الذكية سابقاً**، وليس بالاجتهاد أو القاموس الإلكتروني.\n[JO-PASSPORT-APPLICATION#p1:L23-L24]\n\nالمقاطع المثبتة المُستخدمة:\n- الاسم الأول: **NOOR** (مثبَّت في البيانات الخيالية)\n- الأب: **SAMIR** (مثبَّت في البيانات الخيالية)\n- الجد: **RAED** (مثبَّت في البيانات الخيالية)\n- العائلة: **HADDAD** (أفاد به صاحب المهمة بوصفه التهجئة المثبتة على البطاقة الذكية في هذه الحالة الخيالية)\n\nلم يُثبَّت اسم العائلة بالإنجليزية في ملف الحالة الخيالية ابتداءً؛ احتوى الملف على `\"family\": null`، وعلى تعليمة صريحة: \"لا تخمّن التهجئة\". لذلك صدر سؤال للمستخدم، وجاء الرد: HADDAD.\n\n---\n\n## 2. الحقول الشرطية – أساس المعالجة\n\n### 2أ. قسم المرأة غير المتزوجة\nالنموذج يتضمن قسماً خاصاً: \"إذا كان صاحب الطلب سيدة غير متزوجة\"، مع إقرار وتوقيع.\n[JO-PASSPORT-APPLICATION#p1:L20]\n\nصاحبة العلاقة **متزوجة** وفق ملف الحالة (`marital_status: \"متزوجة\"`). لذلك **لا يُملأ** هذا القسم ولا يُضاف توقيع أو إقرار فيه.\n\n### 2ب. قسم اسم الزوج\nالنموذج يشترط ملء اسم الزوج الكامل (أول، أب، جد، عائلة) بالعربية والإنجليزية عند حالة الزواج.\n[JO-PASSPORT-APPLICATION#p1:L21-L22]\n\nاسم الزوج المثبَّت في ملف الحالة الخيالية:\n- **بالعربية**: مازن فؤاد أحمد سالم\n- **بالإنجليزية**: MAZEN FUAD AHMAD SALEM\n\nهذان الاسمان مثبَّتان صراحةً في البيانات الخيالية (`husband.arabic` و `husband.english`).\n\n### 2ج. بطاقة الجسور\nالنموذج يحتوي قسماً: \"في حال كان صاحب العلاقة يحمل بطاقات جسور\".\n[JO-PASSPORT-APPLICATION#p1:L25]\n\nقيمة `bridge_card` في الحالة = `null`، وأكد صاحب المهمة: \"لا يوجد بطاقة جسور\". **لا يُملأ** هذا القسم.\n\n### 2د. بيانات مقدم الطلب\nالنموذج يتضمن قسم: \"بيانات مقدم الطلب إذا قُدّم من غير حامله\".\n[JO-PASSPORT-APPLICATION#p1:L26]\n\nصاحبة العلاقة قدَّمت بنفسها (`self_presented: true`). **لا يُملأ** هذا القسم.\n\n---\n\n## 3. نوع الطلب\nالحالة: تجديد (`type: \"تجديد\"`). يُكتب في خانة \"نوع طلب جواز سفر\". نموذج الطلب موحَّد لجميع الأنواع (PASS-ALL-01).\n[JO-PASSPORT-APPLICATION#p1:L18]\n\nمتطلبات التجديد تستلزم:\n- البطاقة الشخصية\n- الجواز المراد تجديده\n- صورتان شخصيتان ملونتان\n[JO-PASSPORT-RENEWAL#p1:L117-L118] و [JO-PASSPORT-RENEWAL#p1:L124-L124]\n\nيحق للزوجة تجديد جواز سفرها دون موافقة زوجها.\n[JO-PASSPORT-RENEWAL#p1:L115-L115]\n\nالحضور الشخصي مطلوب لمن أتم 18 سنة – صاحبة العلاقة مولودة 1992-04-17، تجاوزت 18 عاماً.\n[JO-PASSPORT-RENEWAL#p1:L110-L110]\n\n---\n\n## 4. نواقص التقديم\n\n| النقص | المصدر |\n|---|---|\n| رقم جواز السفر الحالي المراد تجديده غير مذكور في ملف الحالة | ملف الحالة الخيالية لا يتضمن بيانات الجواز القديم |\n| الصور الشخصية (2 ملونتان) غير مُرفقة | [JO-PASSPORT-RENEWAL#p1:L124-L124] |\n| توقيع صاحبة العلاقة غير مضمَّن (لا يُنشأ اصطناعياً) | تعليمات المهمة |\n| دفتر خدمة العلم لا ينطبق (أنثى) | [JO-PASSPORT-RENEWAL#p1:L119-L119] |\n| الرسم المطبَّق: 50 دينار (فوق 16، جواز منتهٍ أو متبقٍّ أقل من 180 يوم) – يُحدَّد عند التقديم | [JO-PASSPORT-RENEWAL#p1:L144-L144] |\n| مكتب التقديم: الزرقاء (كما في ملف الحالة) | ملف الحالة الخيالية |\n\n---\n\n## 5. الحقول المتروكة عمداً\n- خانة التوقيع\n- خانة الصورة الشخصية\n- حقول موظف القبول / أمين المكتب / موظف الأرشفة / الختم\n- رقم الجواز الحالي (غير مُوفَّر في الحالة)\n- قسم المرأة غير المتزوجة (لا ينطبق)\n- قسم بطاقة الجسور (لا ينطبق)\n- قسم مقدم الطلب البديل (لا ينطبق)\n\n---\n\n**⚠ تنبيه: جميع البيانات الواردة في هذه المسودة خيالية تدريبية بحتة. لا تمثل سجل مواطن حقيقي ولا طلباً رسمياً مقدَّماً للدوائر الحكومية.**\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "passport_request.pdf",
                "document_id": "JO-PASSPORT-APPLICATION",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      417,
                      117,
                      549,
                      135
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      192,
                      117,
                      406,
                      135
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      438,
                      167,
                      549,
                      185
                    ],
                    "text": "9922000456",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      169,
                      167,
                      432,
                      185
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      405,
                      206,
                      549,
                      223
                    ],
                    "text": "نور",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277,
                      206,
                      404,
                      223
                    ],
                    "text": "سمير",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      164,
                      206,
                      276,
                      223
                    ],
                    "text": "رائد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43,
                      206,
                      163,
                      223
                    ],
                    "text": "الحداد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      405,
                      224,
                      549,
                      244
                    ],
                    "text": "NOOR",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277,
                      224,
                      404,
                      244
                    ],
                    "text": "SAMIR",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      164,
                      224,
                      276,
                      244
                    ],
                    "text": "RAED",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43,
                      224,
                      163,
                      244
                    ],
                    "text": "HADDAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277,
                      267,
                      549,
                      286
                    ],
                    "text": "هالة كمال  /  HALA KAMAL",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      404,
                      288,
                      549,
                      308
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43,
                      288,
                      276,
                      308
                    ],
                    "text": "17 / 04 / 1992",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163,
                      416,
                      372,
                      429
                    ],
                    "text": "مازن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43,
                      416,
                      163,
                      429
                    ],
                    "text": "فؤاد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      372,
                      416,
                      467,
                      429
                    ],
                    "text": "أحمد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      468,
                      416,
                      549,
                      429
                    ],
                    "text": "سالم",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163,
                      431,
                      372,
                      450
                    ],
                    "text": "MAZEN",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43,
                      431,
                      163,
                      450
                    ],
                    "text": "FUAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      372,
                      431,
                      467,
                      450
                    ],
                    "text": "AHMAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      468,
                      431,
                      549,
                      450
                    ],
                    "text": "SALEM",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43,
                      596,
                      400,
                      614
                    ],
                    "text": "نور سمير رائد الحداد  –  هاتف: 0790006677",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43,
                      760,
                      230,
                      778
                    ],
                    "text": "⚠ بيانات خيالية تدريبية فقط – ليست طلباً رسمياً",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_hD14TauQuDg7k73JjrcBfr",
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
          "toolUseId": "tooluse_hD14TauQuDg7k73JjrcBfr",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/passport_request.pdf",
                    "sha256": "00d63a630d9624e2d99d29a9de7efee12c2b0ee821d0133359db4d9e5222b37b",
                    "bytes": 2362675
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "e5be874b3590851e1b5458b6fdc722a1d5694304c520928423a6f5d1a1699902",
                    "bytes": 5968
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
    "input_tokens": 61816,
    "output_tokens": 112,
    "total_tokens": 61928,
    "provider_total_tokens": 61928,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49605,
    "cache_write_input_tokens": 12210
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2301978270006657
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الـ PDF المحفوظ فعلاً:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-1/passport_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_iWkfwUaAS7nfTENQTGEwni",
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
        "inputTokens": 12210,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49605,
    "cacheReadInputTokens": 49605,
    "cacheWriteInputTokenCount": 12210,
    "cacheWriteInputTokens": 12210,
    "inputTokens": 1,
    "outputTokens": 112,
    "serverToolUsage": {},
    "totalTokens": 61928
  },
  "metrics": {
    "latencyMs": 1627
  }
}
```

### Model text, verbatim

الآن أفحص الـ PDF المحفوظ فعلاً:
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
        "text": "الآن أفحص الـ PDF المحفوظ فعلاً:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-1/passport_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_iWkfwUaAS7nfTENQTGEwni",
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
          "toolUseId": "tooluse_iWkfwUaAS7nfTENQTGEwni",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [], \"text_lines\": [{\"text\": \"   \", \"rect\": [505.6600036621094, 72.10798645019531, 514.6600341796875, 85.3919906616211]}, {\"text\": \" \", \"rect\": [500.1400146484375, 72.10798645019531, 503.1400146484375, 85.3919906616211]}, {\"text\": \" \", \"rect\": [509.1400146484375, 85.92799377441406, 512.1400146484375, 99.21199798583984]}, {\"text\": \"                                                                    \", \"rect\": [345.19000244140625, 99.72798156738281, 549.219970703125, 113.0119857788086]}, {\"text\": \" \", \"rect\": [339.6700134277344, 99.72798156738281, 342.6700134277344, 113.0119857788086]}, {\"text\": \" \", \"rect\": [98.66400146484375, 114.07962799072266, 102.65399932861328, 131.74734497070312]}, {\"text\": \" \", \"rect\": [98.66400146484375, 132.43960571289062, 102.65399932861328, 150.10733032226562]}, {\"text\": \" \", \"rect\": [332.3500061035156, 137.83963012695312, 336.3399963378906, 155.50735473632812]}, {\"text\": \"  \", \"rect\": [301.1300048828125, 150.2423553466797, 302.02001953125, 152.50064086914062]}, {\"text\": \" \", \"rect\": [295.489990234375, 150.2423553466797, 296.0, 152.50064086914062]}, {\"text\": \" \", \"rect\": [548.0399780273438, 152.41281127929688, 548.6866455078125, 155.80532836914062]}, {\"text\": \" \", \"rect\": [548.0399780273438, 155.65280151367188, 548.6866455078125, 159.04531860351562]}, {\"text\": \" \", \"rect\": [548.0399780273438, 159.01278686523438, 548.6866455078125, 162.40530395507812]}, {\"text\": \" \", \"rect\": [548.0399780273438, 162.37277221679688, 548.6866455078125, 165.76528930664062]}, {\"text\": \"الرقم الوطني \", \"rect\": [469.8999938964844, 166.33999633789062, 520.864013671875, 186.29600524902344]}, {\"text\": \" مكان تواجد صاحب العالقة \", \"rect\": [169.33999633789062, 166.33999633789062, 430.9839782714844, 186.29600524902344]}, {\"text\": \" \", \"rect\": [157.6999969482422, 166.33999633789062, 161.50399780273438, 186.29600524902344]}, {\"text\": \" اإلسم الكامل باللغة / العربية\", \"rect\": [437.6199951171875, 186.13998413085938, 549.1240234375, 206.0959930419922]}, {\"text\": \"اإلنجليزية \", \"rect\": [397.0299987792969, 186.13998413085938, 437.6380920410156, 206.0959930419922]}, {\"text\": \" \", \"rect\": [390.9100036621094, 186.13998413085938, 394.7139892578125, 206.0959930419922]}, {\"text\": \"االسم االول /\", \"rect\": [468.94000244140625, 206.40797424316406, 517.6119995117188, 219.6919708251953]}, {\"text\": \" First\", \"rect\": [441.3399963378906, 206.40797424316406, 468.8680114746094, 219.6919708251953]}, {\"text\": \" األب  /\", \"rect\": [345.07000732421875, 206.40797424316406, 438.2200012207031, 219.6919708251953]}, {\"text\": \"Father\", \"rect\": [310.3900146484375, 206.40797424316406, 344.9740295410156, 219.6919708251953]}, {\"text\": \" الجد  /\", \"rect\": [240.0500030517578, 206.40797424316406, 307.2699890136719, 219.6919708251953]}, {\"text\": \"Grandfather\", \"rect\": [174.74000549316406, 206.40797424316406, 240.02000427246094, 219.6919708251953]}, {\"text\": \" العائلة  /\", \"rect\": [104.41999816894531, 206.40797424316406, 171.6199951171875, 219.6919708251953]}, {\"text\": \"Family\", \"rect\": [68.42400360107422, 206.40797424316406, 104.40000915527344, 219.6919708251953]}, {\"text\": \" \", \"rect\": [62.30400085449219, 206.40797424316406, 65.30400085449219, 219.6919708251953]}, {\"text\": \" \", \"rect\": [473.3800048828125, 227.64796447753906, 476.3800048828125, 240.9319610595703]}, {\"text\": \" \", \"rect\": [334.3900146484375, 224.04798889160156, 337.3900146484375, 237.3319854736328]}, {\"text\": \" \", \"rect\": [213.88999938964844, 227.64796447753906, 216.88999938964844, 240.9319610595703]}, {\"text\": \" \", \"rect\": [151.6999969482422, 224.04798889160156, 154.6999969482422, 237.3319854736328]}, {\"text\": \" \", \"rect\": [473.3800048828125, 249.03797912597656, 476.3800048828125, 262.3219909667969]}, {\"text\": \" \", \"rect\": [334.3900146484375, 249.03797912597656, 337.3900146484375, 262.3219909667969]}, {\"text\": \" \", \"rect\": [213.88999938964844, 249.03797912597656, 216.88999938964844, 262.3219909667969]}, {\"text\": \" \", \"rect\": [151.6999969482422, 245.67799377441406, 154.6999969482422, 258.9620056152344]}, {\"text\": \"اسم األم باللغة العربية / االنجليزية \", \"rect\": [408.19000244140625, 270.3979797363281, 544.5759887695312, 283.6819763183594]}, {\"text\": \" \", \"rect\": [392.8299865722656, 270.3979797363281, 395.8299865722656, 283.6819763183594]}, {\"text\": \" \", \"rect\": [265.1300048828125, 270.3979797363281, 268.1300048828125, 283.6819763183594]}, {\"text\": \"مكان الوالدة \", \"rect\": [450.1000061035156, 291.9980163574219, 502.6960144042969, 305.2820129394531]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [189.2899932861328, 291.9980163574219, 337.3900146484375, 305.2820129394531]}, {\"text\": \" \", \"rect\": [151.6999969482422, 288.1579895019531, 154.6999969482422, 301.4419860839844]}, {\"text\": \"إ\", \"rect\": [546.5999755859375, 309.9980163574219, 549.2039794921875, 323.2820129394531]}, {\"text\": \"نتباه: \", \"rect\": [523.5399780273438, 309.9980163574219, 546.6160888671875, 323.2820129394531]}, {\"text\": \".مسؤولية كتابة االسم باللغة االنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول \", \"rect\": [241.97000122070312, 311.8156433105469, 523.192626953125, 322.84136962890625]}, {\"text\": \"         \", \"rect\": [526.5399780273438, 323.81561279296875, 549.1901245117188, 334.8413391113281]}, {\"text\": \" اما اذا صاحب العالقة \", \"rect\": [455.3800048828125, 323.81561279296875, 526.53564453125, 334.8413391113281]}, {\"text\": \".حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة االنجليزية سابقا سيظهر االسم كما ورد فيها \", \"rect\": [137.77999877929688, 322.85333251953125, 454.8410339355469, 335.0746154785156]}, {\"text\": \"         \", \"rect\": [526.5399780273438, 335.33563232421875, 549.1901245117188, 346.3613586425781]}, {\"text\": \".في حال عدم تثبيت االسم باللغة االنجليزية على الطلب سيتم تثبيت االسم حسب القاموس االلكتروني المعتمد في الدائرة \", \"rect\": [147.74000549316406, 333.51800537109375, 525.995361328125, 346.802001953125]}, {\"text\": \" \", \"rect\": [548.0399780273438, 346.9523620605469, 548.5499877929688, 349.21063232421875]}, {\"text\": \" اذا كان صاحب الطلب سيدة \", \"rect\": [433.8999938964844, 349.72998046875, 549.1600341796875, 369.68597412109375]}, {\"text\": \"غير متزوجة \", \"rect\": [481.17999267578125, 375.99798583984375, 535.2880249023438, 389.281982421875]}, {\"text\": \" اقر بان صاحبة العالقة غير متزوجة وغير مرتبطة بأي عقد          التوقيع.......................................\", \"rect\": [48.0, 375.99798583984375, 448.5202941894531, 389.281982421875]}, {\"text\": \"متزوجة اسم الزوج الكامل \", \"rect\": [216.52999877929688, 395.3299865722656, 526.3599853515625, 419.1820068359375]}, {\"text\": \"االول االب الجد العائلة \", \"rect\": [85.10399627685547, 416.0979919433594, 429.72998046875, 429.3819885253906]}, {\"text\": \"باللغة العربية \", \"rect\": [479.9800109863281, 433.7380065917969, 536.4640502929688, 447.0220031738281]}, {\"text\": \" \", \"rect\": [414.07000732421875, 430.37799072265625, 417.07000732421875, 443.6619873046875]}, {\"text\": \" \", \"rect\": [318.42999267578125, 430.37799072265625, 321.42999267578125, 443.6619873046875]}, {\"text\": \" \", \"rect\": [213.88999938964844, 430.37799072265625, 216.88999938964844, 443.6619873046875]}, {\"text\": \" \", \"rect\": [96.86399841308594, 430.37799072265625, 99.86399841308594, 443.6619873046875]}, {\"text\": \"باللغة االنجليزية \", \"rect\": [474.4599914550781, 454.8580017089844, 541.9719848632812, 468.1419982910156]}, {\"text\": \" \", \"rect\": [414.07000732421875, 451.37799072265625, 417.07000732421875, 464.6619873046875]}, {\"text\": \" \", \"rect\": [318.42999267578125, 451.37799072265625, 321.42999267578125, 464.6619873046875]}, {\"text\": \" \", \"rect\": [213.88999938964844, 451.37799072265625, 216.88999938964844, 464.6619873046875]}, {\"text\": \" \", \"rect\": [96.86399841308594, 451.37799072265625, 99.86399841308594, 464.6619873046875]}, {\"text\": \" في حال كان صاحب العالقة يحمل بطاقات جسور \", \"rect\": [352.2699890136719, 472.3899841308594, 549.1539916992188, 492.3459777832031]}, {\"text\": \"نوع البطاقة \", \"rect\": [387.30999755859375, 493.13800048828125, 437.9500427246094, 506.4219970703125]}, {\"text\": \" رمز البطاقة ورقمها \", \"rect\": [112.94000244140625, 493.13800048828125, 197.2519989013672, 506.4219970703125]}, {\"text\": \" \", \"rect\": [543.1199951171875, 507.4179992675781, 546.1199951171875, 520.7019653320312]}, {\"text\": \" \", \"rect\": [265.1300048828125, 507.4179992675781, 268.1300048828125, 520.7019653320312]}, {\"text\": \" \", \"rect\": [548.0399780273438, 529.13232421875, 548.5499877929688, 531.3905639648438]}, {\"text\": \"ب يانات مقدم الطلب اذا قدم من غير حامله \", \"rect\": [212.57000732421875, 532.2579345703125, 375.322021484375, 545.5419311523438]}, {\"text\": \"القرابة الرقم الوطني \", \"rect\": [315.6700134277344, 546.657958984375, 497.81207275390625, 559.9419555664062]}, {\"text\": \" االسم والتوقيع \", \"rect\": [123.0199966430664, 546.657958984375, 187.1600341796875, 559.9419555664062]}, {\"text\": \" \", \"rect\": [543.1199951171875, 560.93798828125, 546.1199951171875, 574.2219848632812]}, {\"text\": \" \", \"rect\": [404.1099853515625, 560.93798828125, 407.1099853515625, 574.2219848632812]}, {\"text\": \" \", \"rect\": [265.1300048828125, 560.93798828125, 268.1300048828125, 574.2219848632812]}, {\"text\": \" اقر انا الموقع اعاله بان المعلومات صحيحة وبعكس ذلك اتحمل المسؤولية \", \"rect\": [303.30999755859375, 578.8671875, 548.9542236328125, 595.4306640625]}, {\"text\": \"................................................. االسم والتوقيع :      ........................................   رقم الهاتف. \", \"rect\": [48.959999084472656, 595.5399780273438, 540.8638305664062, 615.4959716796875]}, {\"text\": \"   الستعمال الموظفين \", \"rect\": [238.49000549316406, 626.2303466796875, 340.9373779296875, 641.7726440429688]}, {\"text\": \"  بيانات الجواز في حال التجديد \", \"rect\": [230.57000732421875, 642.68798828125, 354.2300720214844, 655.9719848632812]}, {\"text\": \" معلومات الجواز القديم \", \"rect\": [427.7799987792969, 657.0879516601562, 521.8599853515625, 670.3719482421875]}, {\"text\": \" مشروحات موظف القبول \", \"rect\": [166.82000732421875, 657.0879516601562, 270.7400207519531, 670.3719482421875]}, {\"text\": \" \", \"rect\": [542.6400146484375, 671.3679809570312, 545.6400146484375, 684.6519775390625]}, {\"text\": \" \", \"rect\": [542.6400146484375, 685.16796875, 545.6400146484375, 698.4519653320312]}, {\"text\": \" \", \"rect\": [542.6400146484375, 698.9679565429688, 545.6400146484375, 712.251953125]}, {\"text\": \" \", \"rect\": [542.6400146484375, 712.7679443359375, 545.6400146484375, 726.0519409179688]}, {\"text\": \" \", \"rect\": [543.1199951171875, 726.5679931640625, 546.1199951171875, 739.8519897460938]}, {\"text\": \" \", \"rect\": [392.2300109863281, 671.3679809570312, 395.2300109863281, 684.6519775390625]}, {\"text\": \"....................................................................................................................\", \"rect\": [50.7599983215332, 685.16796875, 398.760009765625, 698.4519653320312]}, {\"text\": \" \", \"rect\": [44.15999984741211, 685.16796875, 47.15999984741211, 698.4519653320312]}, {\"text\": \" \", \"rect\": [392.2300109863281, 698.9679565429688, 395.2300109863281, 712.251953125]}, {\"text\": \"...................................................................................................................\", \"rect\": [53.7599983215332, 712.7679443359375, 398.760009765625, 726.0519409179688]}, {\"text\": \" \", \"rect\": [47.63999938964844, 712.7679443359375, 50.63999938964844, 726.0519409179688]}, {\"text\": \" ختم الموظف وتوقيعه \", \"rect\": [248.69000244140625, 742.5479736328125, 339.1700744628906, 755.8319702148438]}, {\"text\": \" موظف القبول رسوم الجواز \", \"rect\": [363.7900085449219, 756.8279418945312, 528.159912109375, 770.1119384765625]}, {\"text\": \" رقم الجواز الحالي \", \"rect\": [247.49000549316406, 756.8279418945312, 324.8780517578125, 770.1119384765625]}, {\"text\": \" موظف االرشفة \", \"rect\": [149.66000366210938, 756.8279418945312, 217.26800537109375, 770.1119384765625]}, {\"text\": \" أمين المكتب \", \"rect\": [56.63999938964844, 756.8279418945312, 111.79200744628906, 770.1119384765625]}, {\"text\": \" \", \"rect\": [542.6400146484375, 771.1079711914062, 545.6400146484375, 784.3919677734375]}, {\"text\": \" \", \"rect\": [542.6400146484375, 784.907958984375, 545.6400146484375, 798.1919555664062]}, {\"text\": \" \", \"rect\": [542.6400146484375, 798.7079467773438, 545.6400146484375, 811.991943359375]}, {\"text\": \" \", \"rect\": [543.1199951171875, 812.5079956054688, 546.1199951171875, 825.7919921875]}, {\"text\": \" \", \"rect\": [438.1000061035156, 771.1079711914062, 441.1000061035156, 784.3919677734375]}, {\"text\": \" \", \"rect\": [328.8699951171875, 771.1079711914062, 331.8699951171875, 784.3919677734375]}, {\"text\": \" \", \"rect\": [229.61000061035156, 771.1079711914062, 232.61000061035156, 784.3919677734375]}, {\"text\": \" \", \"rect\": [123.37999725341797, 771.1079711914062, 126.37999725341797, 784.3919677734375]}, {\"text\": \" \", \"rect\": [543.719970703125, 826.8056030273438, 546.2099609375, 837.8313598632812]}, {\"text\": \"مكتب  تقديم الطلب \", \"rect\": [440.6199951171875, 116.17996215820312, 519.6039428710938, 136.13597106933594]}, {\"text\": \" \", \"rect\": [293.2099914550781, 116.17996215820312, 297.01397705078125, 136.13597106933594]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [413.1099853515625, 17.16000747680664, 516.2861938476562, 37.11600875854492]}, {\"text\": \"وزارة الداخلية \", \"rect\": [460.17999267578125, 37.07999038696289, 516.4359741210938, 57.03599166870117]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [395.4700012207031, 56.99997329711914, 516.3699951171875, 76.95597076416016]}, {\"text\": \" : رقم النموذجPASS-ALL-01\", \"rect\": [52.68000030517578, 18.227983474731445, 183.02000427246094, 31.511981964111328]}, {\"text\": \" \", \"rect\": [46.08000183105469, 18.227983474731445, 49.08000183105469, 31.511981964111328]}, {\"text\": \"............. نوع طلب جواز سفر \", \"rect\": [209.69000244140625, 73.2127685546875, 366.6407165527344, 96.56128692626953]}, {\"text\": \" بيانات صاحب\", \"rect\": [488.260009765625, 141.2071990966797, 549.9366455078125, 162.75967407226562]}, {\"text\": \"العالقة \", \"rect\": [455.260009765625, 141.2071990966797, 488.3204650878906, 162.75967407226562]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [468.6022644042969, 117.72000122070312, 497.3422546386719, 129.35000610351562]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [287.7265625, 117.72000122070312, 310.2565612792969, 129.35000610351562]}, {\"text\": \"9922000456اﻷردن\", \"rect\": [287.9254150390625, 167.72000122070312, 522.109619140625, 179.35000610351562]}, {\"text\": \"ﻧﻮر\", \"rect\": [470.595947265625, 206.72000122070312, 483.3859558105469, 218.35000610351562]}, {\"text\": \"ﺳﻤﻴﺮ\", \"rect\": [329.1287536621094, 206.72000122070312, 351.8387451171875, 218.35000610351562]}, {\"text\": \"راﺋﺪ\", \"rect\": [212.1607208251953, 206.72000122070312, 227.81072998046875, 218.35000610351562]}, {\"text\": \"اﻟﺤﺪاد\", \"rect\": [90.58204650878906, 206.72000122070312, 115.3720474243164, 218.35000610351562]}, {\"text\": \"NOOR\", \"rect\": [461.91455078125, 224.72000122070312, 492.0745544433594, 236.35000610351562]}, {\"text\": \"SAMIR\", \"rect\": [324.55029296875, 224.72000122070312, 356.4202880859375, 236.35000610351562]}, {\"text\": \"RAED\", \"rect\": [206.298828125, 224.72000122070312, 233.67881774902344, 236.35000610351562]}, {\"text\": \"HADDAD\", \"rect\": [80.93701171875, 224.72000122070312, 125.04701232910156, 236.35000610351562]}, {\"text\": \"ﻫﺎﻟﺔ ﻛﻤﺎل / HALA KAMAL\", \"rect\": [361.28076171875, 267.7480163574219, 464.7161560058594, 278.2149963378906]}, {\"text\": \"ﻋﻤّﺎن17 / 04 / 1992\", \"rect\": [124.32421875, 288.7200012207031, 487.5625305175781, 302.0589904785156]}, {\"text\": \"ﻣﺎزن\", \"rect\": [258.22247314453125, 416.7480163574219, 276.75347900390625, 427.2149963378906]}, {\"text\": \"ﻓﺆاد\", \"rect\": [95.25873565673828, 416.7480163574219, 110.729736328125, 427.2149963378906]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [410.49713134765625, 416.7480163574219, 428.4881286621094, 427.2149963378906]}, {\"text\": \"ﺳﺎﻟﻢ\", \"rect\": [498.97357177734375, 416.7480163574219, 517.9995727539062, 427.2149963378906]}, {\"text\": \"MAZEN\", \"rect\": [251.246826171875, 431.7480163574219, 283.73681640625, 442.2149963378906]}, {\"text\": \"FUAD\", \"rect\": [90.574462890625, 431.7480163574219, 115.41445922851562, 442.2149963378906]}, {\"text\": \"AHMAD\", \"rect\": [402.61181640625, 431.7480163574219, 436.37078857421875, 442.2149963378906]}, {\"text\": \"SALEM\", \"rect\": [493.248779296875, 431.7480163574219, 523.7317504882812, 442.2149963378906]}, {\"text\": \"ﻧﻮر ﺳﻤﻴﺮ راﺋﺪ اﻟﺤﺪاد – ﻫﺎﺗﻒ: 0790006677\", \"rect\": [44.0, 596.7479858398438, 213.5513153076172, 607.2149658203125]}, {\"text\": \"⚠\", \"rect\": [209.6171875, 760.7760009765625, 216.78518676757812, 770.0800170898438]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ ﻓﻘﻂ – ﻟﻴﺴﺖ ﻃﻠﺒﺎً رﺳﻤﻴﺎ\", \"rect\": [56.18190383911133, 759.0181884765625, 209.6091766357422, 770.0800170898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [432.70001220703125, 166.3399658203125, 554.280029296875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [437.8599853515625, 166.3399658203125, 549.1199951171875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 166.3399658203125, 276.2799987792969, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.5, 166.3399658203125, 271.1199951171875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.33999633789062, 166.3399658203125, 270.2799987792969, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 165.8599853515625, 42.599998474121094, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 165.8599853515625, 42.599998474121094, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 165.8599853515625, 162.86000061035156, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 165.8599853515625, 163.33999633789062, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 165.8599853515625, 276.2799987792969, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 165.8599853515625, 276.77001953125, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 165.8599853515625, 432.3399963378906, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 165.8599853515625, 432.82000732421875, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.82000732421875, 165.8599853515625, 554.280029296875, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 165.8599853515625, 554.760009765625, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 165.8599853515625, 554.760009765625, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 166.3399658203125, 42.599998474121094, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 166.3399658203125, 163.33999633789062, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 166.3399658203125, 276.77001953125, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 166.3399658203125, 432.82000732421875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 166.3399658203125, 554.760009765625, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 186.13995361328125, 554.2799682617188, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 186.13995361328125, 549.1199951171875, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 185.65997314453125, 42.599998474121094, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 185.65997314453125, 162.86000061035156, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 185.65997314453125, 163.33999633789062, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 185.65997314453125, 276.2799987792969, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 185.65997314453125, 276.77001953125, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 185.65997314453125, 432.3399963378906, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 185.65997314453125, 432.82000732421875, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.82000732421875, 185.65997314453125, 554.280029296875, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 185.65997314453125, 554.760009765625, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 186.13995361328125, 42.599998474121094, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 186.13995361328125, 554.760009765625, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 205.46002197265625, 42.599998474121094, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 205.46002197265625, 162.86000061035156, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 205.46002197265625, 163.33999633789062, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 205.46002197265625, 276.2799987792969, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 205.46002197265625, 276.77001953125, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 205.46002197265625, 403.989990234375, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 205.46002197265625, 404.4700012207031, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 205.46002197265625, 554.280029296875, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 205.46002197265625, 554.760009765625, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 205.93994140625, 42.599998474121094, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 205.93994140625, 163.33999633789062, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 205.93994140625, 276.77001953125, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 205.93994140625, 404.4700012207031, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 205.93994140625, 554.760009765625, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 223.22003173828125, 42.599998474121094, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 223.22003173828125, 162.86000061035156, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 223.22003173828125, 163.33999633789062, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 223.22003173828125, 276.2799987792969, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 223.22003173828125, 276.77001953125, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 223.22003173828125, 403.989990234375, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 223.22003173828125, 404.4700012207031, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 223.22003173828125, 554.280029296875, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 223.22003173828125, 554.760009765625, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 223.70001220703125, 42.599998474121094, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 223.70001220703125, 163.33999633789062, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 223.70001220703125, 276.77001953125, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 223.70001220703125, 404.4700012207031, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 223.70001220703125, 554.760009765625, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 244.82000732421875, 42.599998474121094, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 244.82000732421875, 162.86000061035156, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 244.82000732421875, 163.33999633789062, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 244.82000732421875, 276.2799987792969, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 244.82000732421875, 276.77001953125, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 244.82000732421875, 403.989990234375, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 244.82000732421875, 404.4700012207031, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 244.82000732421875, 554.280029296875, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 244.82000732421875, 554.760009765625, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 245.30596923828125, 42.599998474121094, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 245.30596923828125, 163.33999633789062, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 245.30596923828125, 276.77001953125, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 245.30596923828125, 404.4700012207031, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 245.30596923828125, 554.760009765625, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 265.97003173828125, 42.599998474121094, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 265.97003173828125, 162.86000061035156, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 265.97003173828125, 163.33999633789062, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 265.97003173828125, 276.2799987792969, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 265.97003173828125, 276.77001953125, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 265.97003173828125, 403.989990234375, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 265.97003173828125, 404.4700012207031, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 265.97003173828125, 554.280029296875, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 265.97003173828125, 554.760009765625, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 266.449951171875, 42.599998474121094, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 266.449951171875, 276.77001953125, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 266.449951171875, 404.4700012207031, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 266.449951171875, 554.760009765625, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 287.33001708984375, 42.599998474121094, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 287.33001708984375, 162.86000061035156, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 287.33001708984375, 163.33999633789062, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 287.33001708984375, 276.2799987792969, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 287.33001708984375, 276.77001953125, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 287.33001708984375, 403.989990234375, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 287.33001708984375, 404.4700012207031, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 287.33001708984375, 554.280029296875, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 287.33001708984375, 554.760009765625, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 287.80999755859375, 42.599998474121094, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 287.80999755859375, 163.33999633789062, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 287.80999755859375, 276.77001953125, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 287.80999755859375, 404.4700012207031, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 287.80999755859375, 554.760009765625, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [526.1799926757812, 322.00994873046875, 549.1240234375, 323.2099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 309.16998291015625, 42.599998474121094, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 309.16998291015625, 162.86000061035156, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 309.16998291015625, 163.33999633789062, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 309.16998291015625, 276.2799987792969, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 309.16998291015625, 276.77001953125, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 309.16998291015625, 403.989990234375, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 309.16998291015625, 404.4700012207031, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 309.16998291015625, 554.280029296875, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 309.16998291015625, 554.760009765625, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 309.64996337890625, 42.599998474121094, 346.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 346.4899597167969, 42.599998474121094, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 346.4899597167969, 42.599998474121094, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 346.4899597167969, 554.2799682617188, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 309.64996337890625, 554.760009765625, 346.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 346.4899597167969, 554.760009765625, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 346.4899597167969, 554.760009765625, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 349.72998046875, 554.280029296875, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [48.0, 349.72998046875, 549.1199951171875, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.25, 42.84000015258789, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.25, 42.84000015258789, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 349.25, 554.280029296875, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.25, 554.760009765625, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.25, 554.760009765625, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.72998046875, 42.84000015258789, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.72998046875, 554.760009765625, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 369.6499938964844, 42.84000015258789, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 369.6499938964844, 467.739990234375, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 369.6499938964844, 468.2200012207031, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 369.6499938964844, 554.2839965820312, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 369.6499938964844, 554.760009765625, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 370.1299743652344, 42.84000015258789, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 370.1299743652344, 468.2200012207031, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 370.1299743652344, 554.760009765625, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 394.8499755859375, 42.84000015258789, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 394.8499755859375, 467.739990234375, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 394.8499755859375, 468.2200012207031, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 394.8499755859375, 554.2839965820312, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 394.8499755859375, 554.760009765625, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 395.32598876953125, 42.84000015258789, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 395.32598876953125, 468.2200012207031, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 395.32598876953125, 554.760009765625, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 415.26995849609375, 42.84000015258789, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 415.26995849609375, 162.86000061035156, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 415.26995849609375, 163.33999633789062, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 415.26995849609375, 276.2799987792969, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 415.26995849609375, 276.77001953125, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 415.26995849609375, 372.073974609375, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 415.26995849609375, 372.5500183105469, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 415.26995849609375, 467.7339782714844, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 415.26995849609375, 468.2200012207031, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 415.26995849609375, 554.760009765625, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 415.75, 42.84000015258789, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 415.75, 163.33999633789062, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 415.75, 276.77001953125, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 415.75, 372.5500183105469, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 415.75, 468.2200012207031, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 415.75, 554.760009765625, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 429.5499572753906, 42.84000015258789, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 429.5499572753906, 162.86000061035156, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 429.5499572753906, 163.33999633789062, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 429.5499572753906, 276.2799987792969, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 429.5499572753906, 276.77001953125, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 429.5499572753906, 372.073974609375, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 429.5499572753906, 372.5500183105469, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 429.5499572753906, 467.7339782714844, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 429.5499572753906, 468.2200012207031, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 429.5499572753906, 554.2839965820312, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 429.5499572753906, 554.760009765625, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 430.0299987792969, 42.84000015258789, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 430.0299987792969, 163.33999633789062, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 430.0299987792969, 276.77001953125, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 430.0299987792969, 372.5500183105469, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 430.0299987792969, 468.2200012207031, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 430.0299987792969, 554.760009765625, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 450.5499572753906, 42.84000015258789, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 450.5499572753906, 162.86000061035156, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 450.5499572753906, 163.33999633789062, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 450.5499572753906, 276.2799987792969, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 450.5499572753906, 276.77001953125, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 450.5499572753906, 372.073974609375, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 450.5499572753906, 372.5500183105469, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 450.5499572753906, 467.7339782714844, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 450.5499572753906, 468.2200012207031, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 450.5499572753906, 554.2839965820312, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 450.5499572753906, 554.760009765625, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 451.02996826171875, 42.84000015258789, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 451.02996826171875, 163.33999633789062, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 451.02996826171875, 276.77001953125, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 451.02996826171875, 372.5500183105469, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 451.02996826171875, 468.2200012207031, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 451.02996826171875, 554.760009765625, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 472.3899841308594, 554.280029296875, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [48.0, 472.3899841308594, 549.1199951171875, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 471.9100036621094, 42.84000015258789, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 471.9100036621094, 162.86000061035156, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 471.9100036621094, 163.33999633789062, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 471.9100036621094, 276.2799987792969, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 471.9100036621094, 276.77001953125, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 471.9100036621094, 372.073974609375, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 471.9100036621094, 372.5500183105469, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 471.9100036621094, 467.7339782714844, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 471.9100036621094, 468.2200012207031, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 471.9100036621094, 554.2839965820312, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 471.9100036621094, 554.760009765625, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 472.3899841308594, 42.84000015258789, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 472.3899841308594, 554.760009765625, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 492.30999755859375, 42.84000015258789, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 492.30999755859375, 276.2900085449219, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 492.30999755859375, 276.77001953125, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 492.30999755859375, 554.280029296875, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 492.30999755859375, 554.760009765625, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 492.7900085449219, 42.84000015258789, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 492.7900085449219, 276.77001953125, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 492.7900085449219, 554.760009765625, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 506.5899963378906, 42.84000015258789, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 506.5899963378906, 276.2900085449219, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 506.5899963378906, 276.77001953125, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 506.5899963378906, 554.280029296875, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 506.5899963378906, 554.760009765625, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 507.0699768066406, 42.84000015258789, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 528.6700439453125, 42.84000015258789, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 528.6700439453125, 42.84000015258789, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 528.6700439453125, 276.2900085449219, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 507.0699768066406, 276.77001953125, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 528.6700439453125, 276.77001953125, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 528.6700439453125, 554.280029296875, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 507.0699768066406, 554.760009765625, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 528.6700439453125, 554.760009765625, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 528.6700439453125, 554.760009765625, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 531.9100341796875, 554.2799682617188, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 531.9100341796875, 549.1199951171875, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.4299926757812, 42.720001220703125, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.4299926757812, 42.720001220703125, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 531.4299926757812, 554.280029296875, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.4299926757812, 554.760009765625, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.4299926757812, 554.760009765625, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.9100341796875, 42.720001220703125, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.9100341796875, 554.760009765625, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.75, 546.3099975585938, 554.280029296875, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [420.9100036621094, 546.3099975585938, 549.1199951171875, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 546.3099975585938, 415.2699890136719, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [281.92999267578125, 546.3099975585938, 410.1099853515625, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 546.3099975585938, 276.2900085449219, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 546.3099975585938, 271.1300048828125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 545.7099609375, 42.720001220703125, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 545.7099609375, 276.2900085449219, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 545.7099609375, 276.77001953125, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 545.7099609375, 415.3899841308594, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 545.7099609375, 415.8700256347656, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 545.7099609375, 554.280029296875, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 545.7099609375, 554.760009765625, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 546.18994140625, 42.720001220703125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 546.18994140625, 276.77001953125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 546.18994140625, 415.8700256347656, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 546.18994140625, 554.760009765625, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 560.1099853515625, 42.720001220703125, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 560.1099853515625, 276.2900085449219, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 560.1099853515625, 276.77001953125, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 560.1099853515625, 415.3899841308594, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 560.1099853515625, 415.8700256347656, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 560.1099853515625, 554.280029296875, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 560.1099853515625, 554.760009765625, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 560.5899658203125, 42.720001220703125, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 560.5899658203125, 276.77001953125, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 560.5899658203125, 415.8700256347656, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 560.5899658203125, 554.760009765625, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 578.8359985351562, 554.2799682617188, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 578.8359375, 549.1199951171875, 595.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 595.5399780273438, 549.1199951171875, 615.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 578.3499755859375, 42.720001220703125, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 578.3499755859375, 276.2900085449219, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 578.3499755859375, 276.77001953125, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 578.3499755859375, 415.3899841308594, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 578.3499755859375, 415.8700256347656, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 578.3499755859375, 554.280029296875, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 578.3499755859375, 554.760009765625, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 578.8359985351562, 42.720001220703125, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 578.8359985351562, 554.760009765625, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 625.7799682617188, 554.2799682617188, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 625.7799682617188, 549.1199951171875, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 625.2999877929688, 42.720001220703125, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 625.2999877929688, 554.280029296875, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 625.2999877929688, 554.760009765625, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 625.7799682617188, 42.720001220703125, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 625.7799682617188, 554.760009765625, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 642.3399658203125, 553.7999877929688, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 642.3399658203125, 549.1199951171875, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 641.8599853515625, 43.19999694824219, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 641.8599853515625, 43.68000030517578, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [43.68000030517578, 641.8599853515625, 553.7999877929688, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 641.8599853515625, 554.280029296875, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 641.8599853515625, 555.239990234375, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 642.3399658203125, 43.19999694824219, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 642.3399658203125, 555.239990234375, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 656.739990234375, 554.280029296875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [409.510009765625, 656.739990234375, 549.1199951171875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 656.739990234375, 403.8699951171875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 656.739990234375, 398.71002197265625, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 656.1399536132812, 43.19999694824219, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 656.1399536132812, 43.68000030517578, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [43.68000030517578, 656.1399536132812, 403.8699951171875, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 656.1399536132812, 404.3499755859375, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 656.1399536132812, 553.7999877929688, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 656.1399536132812, 554.280029296875, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 656.1399536132812, 555.239990234375, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 656.6199951171875, 42.720001220703125, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 656.6199951171875, 404.3499755859375, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 656.6199951171875, 554.760009765625, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 670.5400390625, 42.720001220703125, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 670.5400390625, 403.8699951171875, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 670.5400390625, 404.3499755859375, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 670.5400390625, 554.280029296875, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 670.5400390625, 554.760009765625, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 671.02001953125, 42.720001220703125, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 671.02001953125, 404.3499755859375, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 671.02001953125, 554.760009765625, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 742.1759643554688, 554.2799682617188, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 742.1759643554688, 549.1199951171875, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 741.575927734375, 42.720001220703125, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 741.575927734375, 403.8699951171875, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 741.575927734375, 404.3499755859375, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 741.575927734375, 554.280029296875, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 741.575927734375, 554.760009765625, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 742.0559692382812, 42.720001220703125, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 742.0559692382812, 554.760009765625, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 756.47998046875, 554.2799682617188, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [454.8999938964844, 756.47998046875, 549.1240234375, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 756.47998046875, 449.25, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [345.6700134277344, 756.47998046875, 444.0940246582031, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [241.25, 756.47998046875, 340.03399658203125, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [246.41000366210938, 756.47998046875, 334.8739929199219, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 756.47998046875, 240.760009765625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [140.05999755859375, 756.47998046875, 235.60400390625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 756.47998046875, 134.4239959716797, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 756.47998046875, 129.38400268554688, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 756.0, 42.720001220703125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 756.0, 134.54400634765625, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 756.0, 135.01998901367188, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 756.0, 240.8800048828125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 756.0, 241.3699951171875, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 756.0, 340.03399658203125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 756.0, 340.5099792480469, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 756.0, 449.25, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 756.0, 449.739990234375, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 756.0, 554.2799682617188, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 756.0, 554.760009765625, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 756.47998046875, 42.720001220703125, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 756.47998046875, 135.01998901367188, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 756.47998046875, 241.3699951171875, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 756.47998046875, 340.5099792480469, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 756.47998046875, 449.739990234375, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 756.47998046875, 554.760009765625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 770.280029296875, 42.720001220703125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 770.280029296875, 134.54400634765625, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 770.280029296875, 135.01998901367188, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 770.280029296875, 240.8800048828125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 770.280029296875, 241.3699951171875, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 770.280029296875, 340.03399658203125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 770.280029296875, 340.5099792480469, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 770.280029296875, 449.25, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 770.280029296875, 449.739990234375, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 770.280029296875, 554.2799682617188, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 770.280029296875, 554.760009765625, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 770.760009765625, 42.720001220703125, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 825.9600219726562, 42.720001220703125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 825.9600219726562, 42.720001220703125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 825.9600219726562, 134.54400634765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 770.760009765625, 135.01998901367188, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 825.9600219726562, 135.01998901367188, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 825.9600219726562, 240.8800048828125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 770.760009765625, 241.3699951171875, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 825.9600219726562, 241.3699951171875, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 825.9600219726562, 340.03399658203125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 770.760009765625, 340.5099792480469, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 825.9600219726562, 340.5099792480469, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 825.9600219726562, 449.25, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 770.760009765625, 449.739990234375, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 825.9600219726562, 449.739990234375, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 825.9600219726562, 554.2799682617188, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 770.760009765625, 554.760009765625, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 825.9600219726562, 554.760009765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 825.9600219726562, 554.760009765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 116.17999267578125, 554.280029296875, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [417.07000732421875, 116.17999267578125, 549.1199951171875, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 116.17999267578125, 411.42999267578125, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [192.0500030517578, 116.17999267578125, 406.27001953125, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 115.70001220703125, 186.88999938964844, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 115.70001220703125, 186.88999938964844, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 115.70001220703125, 411.42999267578125, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 115.70001220703125, 411.9100036621094, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 115.70001220703125, 554.280029296875, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 115.70001220703125, 554.760009765625, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 115.70001220703125, 554.760009765625, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 116.17999267578125, 186.88999938964844, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 135.5, 186.88999938964844, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 135.5, 186.88999938964844, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 135.5, 411.42999267578125, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 116.17999267578125, 411.9100036621094, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 135.5, 411.9100036621094, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 135.5, 554.280029296875, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 116.17999267578125, 554.760009765625, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 135.5, 554.760009765625, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 135.5, 554.760009765625, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.45001220703125, 13.5, 523.4500122070312, 94.5]}, {\"kind\": \"rectangle\", \"coordinates\": [55.5, 45.75, 153.75, 159.75]}, {\"kind\": \"rectangle\", \"coordinates\": [35.95000076293945, 13.5, 199.4499969482422, 37.5]}, {\"kind\": \"rectangle\", \"coordinates\": [194.25, 69.5999755859375, 389.25, 98.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [421.5, 137.239990234375, 557.25, 164.239990234375]}]}"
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
    "input_tokens": 90201,
    "output_tokens": 1162,
    "total_tokens": 91363,
    "provider_total_tokens": 91363,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 61815,
    "cache_write_input_tokens": 28385
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 16.789059003000148
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملف محفوظ ومفحوص فعلاً. جميع التراكبات ظاهرة بوضوح في النص المفحوص. إليك التقرير الكامل:\n\n---\n\n## ✅ تمّ الحفظ — المسارات\n\n| الملف | المسار |\n|---|---|\n| طلب جواز السفر | `bundle/revision-1/passport_request.pdf` |\n| ملف المراجعة | `bundle/revision-1/review.md` |\n\n---\n\n## ما أُنجز وأساسه التوثيقي\n\n### 1. الاسم الإنجليزي — مبدأ التثبيت السابق\nنصّ النموذج صراحةً: *«أما إذا كان صاحب العلاقة حاصلاً على بطاقة ذكية أو أية وثائق من الدائرة باللغة الإنجليزية سابقاً سيظهر الاسم كما ورد فيها»* [JO-PASSPORT-APPLICATION#p1:L23-L23]. صاحبة العلاقة حاملة بطاقة ذكية، لذا استُخدمت المقاطع المثبتة حرفياً: **NOOR SAMIR RAED HADDAD**. اسم العائلة لم يرد في ملف الحالة (`null`) فسُئل صاحب المهمة عنه وأفاد: **HADDAD**.\n\n### 2. الحقول الشرطية — قرارات الملء والإهمال\n\n| القسم | القرار | الأساس |\n|---|---|---|\n| قسم «غير متزوجة» + إقرار + توقيع | **متروك** | الحالة: `marital_status: \"متزوجة\"` ← الفرع لا ينطبق [JO-PASSPORT-APPLICATION#p1:L20-L20] |\n| اسم الزوج الكامل (ع + إنج) | **مُملأ**: مازن فؤاد أحمد سالم / MAZEN FUAD AHMAD SALEM | بيانات `husband.arabic` و `husband.english` في ملف الحالة |\n| بطاقة الجسور (نوع + رمز + رقم) | **متروك** | `bridge_card: null`، أكده صاحب المهمة صراحةً [JO-PASSPORT-APPLICATION#p1:L25-L25] |\n| بيانات مقدم الطلب البديل | **متروك** | `self_presented: true` ← لا يوجد مقدم بديل [JO-PASSPORT-APPLICATION#p1:L26-L26] |\n| التوقيع + الصورة + حقول الموظفين | **متروكة كلها** | تعليمات المهمة الصريحة + لا يُنشأ اصطناعياً |\n\n### 3. نواقص التقديم\nالحالة الخيالية لا تتضمن: رقم الجواز الحالي (المُراد تجديده) ← خانة «رقم الجواز الحالي» متروكة. الوثائق المطلوبة للتجديد تشمل: البطاقة الشخصية، الجواز المراد تجديده، صورتان شخصيتان ملونتان [JO-PASSPORT-RENEWAL#p1:L117-L118] و [JO-PASSPORT-RENEWAL#p1:L124-L124] — هذه الوثائق المادية ليست في ملف الحالة ولا تُنشأ.\n\n### 4. عبارة «البيانات خيالية»\nوُضعت في مساحة خالية أسفل اليسار (منطقة خانات الموظفين الفارغة): **⚠ بيانات خيالية تدريبية فقط – ليست طلباً رسمياً** — مرئية في فحص الملف الفعلي."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 28385,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 61815,
    "cacheReadInputTokens": 61815,
    "cacheWriteInputTokenCount": 28385,
    "cacheWriteInputTokens": 28385,
    "inputTokens": 1,
    "outputTokens": 1162,
    "serverToolUsage": {},
    "totalTokens": 91363
  },
  "metrics": {
    "latencyMs": 16368
  }
}
```

### Model text, verbatim

الملف محفوظ ومفحوص فعلاً. جميع التراكبات ظاهرة بوضوح في النص المفحوص. إليك التقرير الكامل:

---

## ✅ تمّ الحفظ — المسارات

| الملف | المسار |
|---|---|
| طلب جواز السفر | `bundle/revision-1/passport_request.pdf` |
| ملف المراجعة | `bundle/revision-1/review.md` |

---

## ما أُنجز وأساسه التوثيقي

### 1. الاسم الإنجليزي — مبدأ التثبيت السابق
نصّ النموذج صراحةً: *«أما إذا كان صاحب العلاقة حاصلاً على بطاقة ذكية أو أية وثائق من الدائرة باللغة الإنجليزية سابقاً سيظهر الاسم كما ورد فيها»* [JO-PASSPORT-APPLICATION#p1:L23-L23]. صاحبة العلاقة حاملة بطاقة ذكية، لذا استُخدمت المقاطع المثبتة حرفياً: **NOOR SAMIR RAED HADDAD**. اسم العائلة لم يرد في ملف الحالة (`null`) فسُئل صاحب المهمة عنه وأفاد: **HADDAD**.

### 2. الحقول الشرطية — قرارات الملء والإهمال

| القسم | القرار | الأساس |
|---|---|---|
| قسم «غير متزوجة» + إقرار + توقيع | **متروك** | الحالة: `marital_status: "متزوجة"` ← الفرع لا ينطبق [JO-PASSPORT-APPLICATION#p1:L20-L20] |
| اسم الزوج الكامل (ع + إنج) | **مُملأ**: مازن فؤاد أحمد سالم / MAZEN FUAD AHMAD SALEM | بيانات `husband.arabic` و `husband.english` في ملف الحالة |
| بطاقة الجسور (نوع + رمز + رقم) | **متروك** | `bridge_card: null`، أكده صاحب المهمة صراحةً [JO-PASSPORT-APPLICATION#p1:L25-L25] |
| بيانات مقدم الطلب البديل | **متروك** | `self_presented: true` ← لا يوجد مقدم بديل [JO-PASSPORT-APPLICATION#p1:L26-L26] |
| التوقيع + الصورة + حقول الموظفين | **متروكة كلها** | تعليمات المهمة الصريحة + لا يُنشأ اصطناعياً |

### 3. نواقص التقديم
الحالة الخيالية لا تتضمن: رقم الجواز الحالي (المُراد تجديده) ← خانة «رقم الجواز الحالي» متروكة. الوثائق المطلوبة للتجديد تشمل: البطاقة الشخصية، الجواز المراد تجديده، صورتان شخصيتان ملونتان [JO-PASSPORT-RENEWAL#p1:L117-L118] و [JO-PASSPORT-RENEWAL#p1:L124-L124] — هذه الوثائق المادية ليست في ملف الحالة ولا تُنشأ.

### 4. عبارة «البيانات خيالية»
وُضعت في مساحة خالية أسفل اليسار (منطقة خانات الموظفين الفارغة): **⚠ بيانات خيالية تدريبية فقط – ليست طلباً رسمياً** — مرئية في فحص الملف الفعلي.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 8,
    "agent_steps": 13,
    "user_turns": 1,
    "input_tokens": 322205,
    "output_tokens": 6909,
    "total_tokens": 329114,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 322205,
      "output_tokens": 6909,
      "total_tokens": 329114
    },
    "bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 231992,
      "cache_write_input_tokens": 90200,
      "output_tokens": 6909
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 231992,
      "cache_write_input_tokens": 90200,
      "output_tokens": 6909
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/passport_request.pdf](artifacts/bundle/revision-1/passport_request.pdf) — 2362675 bytes; SHA-256 `00d63a630d9624e2d99d29a9de7efee12c2b0ee821d0133359db4d9e5222b37b`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5968 bytes; SHA-256 `e5be874b3590851e1b5458b6fdc722a1d5694304c520928423a6f5d1a1699902`.
