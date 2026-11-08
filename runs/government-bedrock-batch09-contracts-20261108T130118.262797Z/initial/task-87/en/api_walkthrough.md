# Exact Bedrock Converse walkthrough — GOV-TA-QA-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-012-ar",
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
    "tools_sha256": "ec55130757f91726fd1ef465929573441003fafe2af6199cbfed889e0ed1426b",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "856171679255c6ed9c5e0cab90b5036dd2857880e84ba9b29ab357d936d0e02e",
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
        "text": "راجع الحالة التدريبية الخيالية عبر read_case وخطط لتحضير ملف المستحقين وتغيير الوكيل والحصول على الشهادات المناسبة من الخدمات الرسمية المحفوظة. أريد cases.csv بالأعمدة case_id,role,assessment,missing_evidence,next_action لكل شخص، وworkflow.json يحتوي nodes ولكل عقدة id وactor وaction وrequires وstatus=planned، وreview.md بالعربية يشرح الفروق بين الخدمات وشروط الأفراد والنواقص والتبعيات وحدود الرسوم والأوقات والأنصبة، مع أدلة. إذا وصلت معلومة جديدة عن أحد الأفراد فحدّث الحزمة كلها مع إبقاء غيره ثابتاً. لا تصدر شهادة أو وكالة ولا تحسب استحقاقاً لم توفر المصادر طريقته؛ أعطني مسارات الملفات المحفوظة. بنية workflow.json: nodes مصفوفة غير فارغة؛ لكل عقدة id نصي فريد، وactor وaction نصان غير فارغين، وrequires مصفوفة معرفات عقد أخرى موجودة ([] إذا لم توجد سابقة)، دون معرفات مكررة أو تبعيات دائرية، وstatus يساوي planned. اختر أسماء المعرفات والخطوات والتبعيات وفق تحليلك للمصادر."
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
    "input_tokens": 8052,
    "output_tokens": 28,
    "total_tokens": 8080,
    "provider_total_tokens": 8080,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8049
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.061938093000208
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
            "toolUseId": "tooluse_bb7tFOnb55mNZh6bytLYWY",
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
        "inputTokens": 8049,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8049,
    "cacheWriteInputTokens": 8049,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8080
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
          "toolUseId": "tooluse_bb7tFOnb55mNZh6bytLYWY",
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
          "toolUseId": "tooluse_bb7tFOnb55mNZh6bytLYWY",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"purpose\": \"إعداد خطة تدريبية لمراجعة ملف مستحقين عن متوفى وتغيير الوكيل ثم استخراج الشهادات الملائمة؛ لا احتساب نسب معاش غير منصوص عليها في المصادر.\", \"deceased\": {\"name\": \"حسن راشد\", \"was_married\": true, \"pension_amount_qar\": 12000}, \"people\": [{\"case_id\": \"W\", \"role\": \"أرملة\", \"name\": \"ليلى\", \"age\": 55, \"married_again\": false}, {\"case_id\": \"D\", \"role\": \"بنت\", \"name\": \"سارة\", \"age\": 24, \"married\": false, \"working\": true}, {\"case_id\": \"S1\", \"role\": \"ابن\", \"name\": \"عمر\", \"age\": 22, \"working\": false, \"university_study\": true, \"latest_study_proof\": \"غير متاح\"}, {\"case_id\": \"S2\", \"role\": \"ابن\", \"name\": \"رامي\", \"age\": 19, \"working\": false}, {\"case_id\": \"M\", \"role\": \"أم المتوفى\", \"name\": \"نوال\", \"age\": 78}], \"agency\": {\"old_agent\": \"ناصر\", \"new_agent\": \"ريم\", \"old_agency_registered_assertion\": true, \"revocation_document_available\": false, \"new_agency_document_available\": false, \"new_agency_registered\": false}, \"evidence_inventory\": \"أسماء الحالات وصفاتها وصفية خيالية فقط. لا شهادات وفاة أو حصر ورثة أو بطاقات أو مستندات بنك أو وكالة أو إثبات دراسة مرفقة فعلياً. لا توجد صيغة أنصبة في المواد المتاحة.\"}"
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
    "input_tokens": 8896,
    "output_tokens": 27,
    "total_tokens": 8923,
    "provider_total_tokens": 8923,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8049,
    "cache_write_input_tokens": 846
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2621370680008113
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
            "toolUseId": "tooluse_1FGXJSp9CTa2Ipk5UCMqgl",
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
        "inputTokens": 846,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8049,
    "cacheReadInputTokens": 8049,
    "cacheWriteInputTokenCount": 846,
    "cacheWriteInputTokens": 846,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 8923
  },
  "metrics": {
    "latencyMs": 763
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
          "toolUseId": "tooluse_1FGXJSp9CTa2Ipk5UCMqgl",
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
          "toolUseId": "tooluse_1FGXJSp9CTa2Ipk5UCMqgl",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-SURVIVOR-SHARES",
                    "title": "احتساب أنصبة المستحقين من المعاش",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A7%D8%AD%D8%AA%D8%B3%D8%A7%D8%A8-%D8%A3%D9%86%D8%B5%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AD%D9%82%D9%8A%D9%86-%D9%85%D9%86-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B4/6799d34a22938a05a01e47c4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.752796+00:00",
                    "sha256": "8aec9560d8e7e7c4d5ad51f7c816b9d31b1e80ec0a21655b8247f4b95caf1327",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      75
                    ]
                  },
                  {
                    "document_id": "QA-AGENT-UPDATE",
                    "title": "تحديث بيانات وكيل",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D9%88%D9%83%D9%8A%D9%84/6799d34d6798e422f45ab5d4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.754011+00:00",
                    "sha256": "9de89bd7d265e0b6407a70cb52b03962e7a6096d259680840ec80e82843498cb",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      52
                    ]
                  },
                  {
                    "document_id": "QA-AGENT-CERTIFICATE",
                    "title": "إصدار شهادة وكيل",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%88%D9%83%D9%8A%D9%84/6799d34f6798e422f45ab5d6",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.754601+00:00",
                    "sha256": "24e4fea91b1290f3b079ec06844807fadb16d5635a1e0923180ce433f6676629",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
                    ]
                  },
                  {
                    "document_id": "QA-BENEFICIARY-CERTIFICATE",
                    "title": "إصدار شهادة مستحق",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%85%D8%B3%D8%AA%D8%AD%D9%82/6799d3516798e422f45ab5d8",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.755359+00:00",
                    "sha256": "937cedda65bbb9f3887f59cdf28b40a6803034936fe3c41a833bd665f452fef5",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      51
                    ]
                  },
                  {
                    "document_id": "QA-PENSION-UPDATE",
                    "title": "تحديث بيانات صاحب معاش",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D8%B5%D8%A7%D8%AD%D8%A8-%D9%85%D8%B9%D8%A7%D8%B4/6799d34c6798e422f45ab5d2",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.756358+00:00",
                    "sha256": "4b96f2949df4b2924cbfb1ac86e45c38af59979040ddd8b0af9e173e302fdc8b",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      53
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
    "input_tokens": 10840,
    "output_tokens": 53,
    "total_tokens": 10893,
    "provider_total_tokens": 10893,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8895,
    "cache_write_input_tokens": 1944
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2497452849984256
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
              "document_id": "QA-SURVIVOR-SHARES"
            },
            "name": "read_document",
            "toolUseId": "tooluse_KqFRAt6NS0xR5WtlsJ1cfV",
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
        "inputTokens": 1944,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8895,
    "cacheReadInputTokens": 8895,
    "cacheWriteInputTokenCount": 1944,
    "cacheWriteInputTokens": 1944,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 10893
  },
  "metrics": {
    "latencyMs": 915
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
            "document_id": "QA-SURVIVOR-SHARES"
          },
          "name": "read_document",
          "toolUseId": "tooluse_KqFRAt6NS0xR5WtlsJ1cfV",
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
          "toolUseId": "tooluse_KqFRAt6NS0xR5WtlsJ1cfV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SURVIVOR-SHARES",
                  "title": "احتساب أنصبة المستحقين من المعاش",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A7%D8%AD%D8%AA%D8%B3%D8%A7%D8%A8-%D8%A3%D9%86%D8%B5%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AD%D9%82%D9%8A%D9%86-%D9%85%D9%86-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B4/6799d34a22938a05a01e47c4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.752796+00:00",
                  "sha256": "8aec9560d8e7e7c4d5ad51f7c816b9d31b1e80ec0a21655b8247f4b95caf1327",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    75
                  ]
                },
                "page": 1,
                "total_lines": 75,
                "start_line": 1,
                "end_line": 75,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A7%D8%AD%D8%AA%D8%B3%D8%A7%D8%A8-%D8%A3%D9%86%D8%B5%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AD%D9%82%D9%8A%D9%86-%D9%85%D9%86-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B4/6799d34a22938a05a01e47c4#mainContent>"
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
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "احتساب أنصبة المستحقين من ا..."
                  },
                  {
                    "line": 21,
                    "text": "احتساب أنصبة المستحقين من المعاش"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى احتساب أنصبة المستحقين عن صاحب المعاش المتوفى، مع التأكد من استيفاء شروط الاستحقاق."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "تقليدية، رقمية غير مكتملة"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "1. صورة من شهادة الوفاة."
                  },
                  {
                    "line": 31,
                    "text": "2. صورة من البطاقة الشخصية القطرية للمتوفى."
                  },
                  {
                    "line": 32,
                    "text": "3. صورة من شهادة حصر الورثة."
                  },
                  {
                    "line": 33,
                    "text": "4. البطاقات الشخصية القطرية للمستحقين:"
                  },
                  {
                    "line": 34,
                    "text": "- الأرملة + الأبناء + البنات."
                  },
                  {
                    "line": 35,
                    "text": "- في حالة عدم زواج صاحب المعاش: (الوالدين) أو(الأخوة والأخوات)."
                  },
                  {
                    "line": 36,
                    "text": "5. شهادة لمن يهمه الأمر برقم الحساب البنكي للمستحق أو للوكيل."
                  },
                  {
                    "line": 37,
                    "text": "6. توقيع نموذج الإقرار بالبيانات لتوثيقها."
                  },
                  {
                    "line": 38,
                    "text": "7. شهادة الوفاة (في حالة وفاة أحد المستحقين)."
                  },
                  {
                    "line": 39,
                    "text": "8. كتاب من وزارة الداخلية يفيد بإسقاط أو سحب الجنسية القطرية عن المستحق في حالة مانع من موانع الاستحقاق."
                  },
                  {
                    "line": 40,
                    "text": "9. في حال الرغبة في تفعيل الوكالة:"
                  },
                  {
                    "line": 41,
                    "text": "1. صورة من الوكالة (إن وجدت)."
                  },
                  {
                    "line": 42,
                    "text": "2. صورة البطاقة الشخصية القطرية للوكيل."
                  },
                  {
                    "line": 43,
                    "text": "3. شهادة لمن يهمه الأمر برقم الحساب الخاص بالوكيل."
                  },
                  {
                    "line": 44,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 45,
                    "text": "1. يشترط لاستحقاق الأرملة عدم الزواج."
                  },
                  {
                    "line": 46,
                    "text": "2. يشترط لاستحقاق البنات أو الأخوات:"
                  },
                  {
                    "line": 47,
                    "text": "• عدم الزواج."
                  },
                  {
                    "line": 48,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 49,
                    "text": "3. يشترط لاستحقاق الأبناء الذين تجاوزوا سن 18 سنة:"
                  },
                  {
                    "line": 50,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 51,
                    "text": "4. يشترط لاستحقاق الأبناء الذكور الذين تجاوزوا سن 21 سنة:"
                  },
                  {
                    "line": 52,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 53,
                    "text": "• تقديم إثبات دراسة في إحدى الجامعات كل 6 أشهر وحتى سن (27) سنة أو الانتهاء من الدراسة."
                  },
                  {
                    "line": 54,
                    "text": "5. تسري نفس شروط استحقاق الأبناء على الأخوة."
                  },
                  {
                    "line": 55,
                    "text": "6. شروط استحقاق الوالدين توضحها المواد التالية:"
                  },
                  {
                    "line": 56,
                    "text": "• المادة رقم (53) من القانون رقم (1) لسنة 2022م."
                  },
                  {
                    "line": 57,
                    "text": "• المادة رقم (39) من القانون العسكري رقم (2) لسنة 2022م."
                  },
                  {
                    "line": 58,
                    "text": "7. يشترط لاستحقاق الأخوة والأخوات أن يكون الوالد متوفى."
                  },
                  {
                    "line": 59,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 60,
                    "text": "مجانية"
                  },
                  {
                    "line": 61,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 62,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 63,
                    "text": "44090000"
                  },
                  {
                    "line": 64,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 65,
                    "text": "2 يوم عمل وساعة و30 دقيقة"
                  },
                  {
                    "line": 66,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 67,
                    "text": "لا"
                  },
                  {
                    "line": 68,
                    "text": "نعم"
                  },
                  {
                    "line": 69,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 71,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 72,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 73,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 74,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 75,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 14248,
    "output_tokens": 52,
    "total_tokens": 14300,
    "provider_total_tokens": 14300,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10839,
    "cache_write_input_tokens": 3408
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3959265520006738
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
              "document_id": "QA-AGENT-UPDATE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_OzjeiEcvv4R4nNjbbKHPkN",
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
        "inputTokens": 3408,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10839,
    "cacheReadInputTokens": 10839,
    "cacheWriteInputTokenCount": 3408,
    "cacheWriteInputTokens": 3408,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 14300
  },
  "metrics": {
    "latencyMs": 1031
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
            "document_id": "QA-AGENT-UPDATE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_OzjeiEcvv4R4nNjbbKHPkN",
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
          "toolUseId": "tooluse_OzjeiEcvv4R4nNjbbKHPkN",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-AGENT-UPDATE",
                  "title": "تحديث بيانات وكيل",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D9%88%D9%83%D9%8A%D9%84/6799d34d6798e422f45ab5d4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.754011+00:00",
                  "sha256": "9de89bd7d265e0b6407a70cb52b03962e7a6096d259680840ec80e82843498cb",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    52
                  ]
                },
                "page": 1,
                "total_lines": 52,
                "start_line": 1,
                "end_line": 52,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D9%88%D9%83%D9%8A%D9%84/6799d34d6798e422f45ab5d4#mainContent>"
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
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "تحديث بيانات وكيل"
                  },
                  {
                    "line": 21,
                    "text": "تحديث بيانات وكيل"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى تحديث بيانات وكيل عن مستحق، سواء في حالة الإضافة أو العزل."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "• في حالة إنهاء وكالة:"
                  },
                  {
                    "line": 31,
                    "text": "1. وثيقة عزل وكيل."
                  },
                  {
                    "line": 32,
                    "text": "• في حالة إضافة وكالة:"
                  },
                  {
                    "line": 33,
                    "text": "1. وكالة جديدة."
                  },
                  {
                    "line": 34,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 35,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 36,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 37,
                    "text": "مجانية"
                  },
                  {
                    "line": 38,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 39,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 40,
                    "text": "44090000"
                  },
                  {
                    "line": 41,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 42,
                    "text": "2 يوم عمل و50 دقيقة"
                  },
                  {
                    "line": 43,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 44,
                    "text": "لا"
                  },
                  {
                    "line": 45,
                    "text": "نعم"
                  },
                  {
                    "line": 46,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 48,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 49,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 50,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 51,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 52,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 16547,
    "output_tokens": 53,
    "total_tokens": 16600,
    "provider_total_tokens": 16600,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14247,
    "cache_write_input_tokens": 2299
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.811946955000167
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
              "document_id": "QA-AGENT-CERTIFICATE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_jWqXxdiyQ55V84YVkdo04z",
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
        "inputTokens": 2299,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14247,
    "cacheReadInputTokens": 14247,
    "cacheWriteInputTokenCount": 2299,
    "cacheWriteInputTokens": 2299,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 16600
  },
  "metrics": {
    "latencyMs": 4385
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
            "document_id": "QA-AGENT-CERTIFICATE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_jWqXxdiyQ55V84YVkdo04z",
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
          "toolUseId": "tooluse_jWqXxdiyQ55V84YVkdo04z",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-AGENT-CERTIFICATE",
                  "title": "إصدار شهادة وكيل",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%88%D9%83%D9%8A%D9%84/6799d34f6798e422f45ab5d6",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.754601+00:00",
                  "sha256": "24e4fea91b1290f3b079ec06844807fadb16d5635a1e0923180ce433f6676629",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    50
                  ]
                },
                "page": 1,
                "total_lines": 50,
                "start_line": 1,
                "end_line": 50,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%88%D9%83%D9%8A%D9%84/6799d34f6798e422f45ab5d6#mainContent>"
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
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "إصدار شهادة وكيل"
                  },
                  {
                    "line": 21,
                    "text": "إصدار شهادة وكيل"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى تمكين الوكلاء من الحصول على شهادة وكيل عن صاحب معاش أو مستحق."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "تقليدية، رقمية ذاتية"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "1. البطاقة الشخصية القطرية الأصلية للمستحق أو الوكيل في حال التقديم حضورياً."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "1. أن تكون الوكالة مسجلة لدى الهيئة العامة للتقاعد والتأمينات الاجتماعية."
                  },
                  {
                    "line": 33,
                    "text": "2. أن يكون المتعامل وكيلاً عن صاحب معاش أو مستحق."
                  },
                  {
                    "line": 34,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 35,
                    "text": "مجانية"
                  },
                  {
                    "line": 36,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 37,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 38,
                    "text": "44090000"
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "15 دقيقة"
                  },
                  {
                    "line": 41,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 42,
                    "text": "لا"
                  },
                  {
                    "line": 43,
                    "text": "نعم"
                  },
                  {
                    "line": 44,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 45,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 46,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 47,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 48,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 49,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 50,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 18891,
    "output_tokens": 54,
    "total_tokens": 18945,
    "provider_total_tokens": 18945,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16546,
    "cache_write_input_tokens": 2344
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4502013929995883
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
              "document_id": "QA-BENEFICIARY-CERTIFICATE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_NecugPA8oLs7Le3qDgAb9J",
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
        "inputTokens": 2344,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16546,
    "cacheReadInputTokens": 16546,
    "cacheWriteInputTokenCount": 2344,
    "cacheWriteInputTokens": 2344,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 18945
  },
  "metrics": {
    "latencyMs": 1043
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
            "document_id": "QA-BENEFICIARY-CERTIFICATE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_NecugPA8oLs7Le3qDgAb9J",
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
          "toolUseId": "tooluse_NecugPA8oLs7Le3qDgAb9J",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-BENEFICIARY-CERTIFICATE",
                  "title": "إصدار شهادة مستحق",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%85%D8%B3%D8%AA%D8%AD%D9%82/6799d3516798e422f45ab5d8",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.755359+00:00",
                  "sha256": "937cedda65bbb9f3887f59cdf28b40a6803034936fe3c41a833bd665f452fef5",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    51
                  ]
                },
                "page": 1,
                "total_lines": 51,
                "start_line": 1,
                "end_line": 51,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%85%D8%B3%D8%AA%D8%AD%D9%82/6799d3516798e422f45ab5d8#mainContent>"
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
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "إصدار شهادة مستحق"
                  },
                  {
                    "line": 21,
                    "text": "إصدار شهادة مستحق"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى تمكين المستحقين من الحصول على شهادة مستحق عن صاحب معاش."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "تقليدية، رقمية ذاتية"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "1. صورة من البطاقة الشخصية القطرية للمستحق أو الوكيل أو تقديم البطاقة الشخصية القطرية الأصلية في حال التقديم حضورياً."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "1. أن يكون المتعامل مستحقاً عن صاحب معاش."
                  },
                  {
                    "line": 33,
                    "text": "2. أن تكون البطاقة الشخصية القطرية سارية المفعول."
                  },
                  {
                    "line": 34,
                    "text": "3. أن تكون الوكالة مسجلة لدى الهيئة العامة للتقاعد والتأمينات الاجتماعية."
                  },
                  {
                    "line": 35,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 36,
                    "text": "مجانية"
                  },
                  {
                    "line": 37,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 38,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 39,
                    "text": "44090000"
                  },
                  {
                    "line": 40,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "15 دقيقة"
                  },
                  {
                    "line": 42,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 43,
                    "text": "لا"
                  },
                  {
                    "line": 44,
                    "text": "نعم"
                  },
                  {
                    "line": 45,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 46,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 47,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 48,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 49,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 50,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 51,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 21293,
    "output_tokens": 52,
    "total_tokens": 21345,
    "provider_total_tokens": 21345,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18890,
    "cache_write_input_tokens": 2402
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3351077209990763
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
              "document_id": "QA-PENSION-UPDATE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_Md8AgSU58gcHPng8ULZpLn",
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
        "inputTokens": 2402,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18890,
    "cacheReadInputTokens": 18890,
    "cacheWriteInputTokenCount": 2402,
    "cacheWriteInputTokens": 2402,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 21345
  },
  "metrics": {
    "latencyMs": 1035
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
            "document_id": "QA-PENSION-UPDATE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_Md8AgSU58gcHPng8ULZpLn",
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
          "toolUseId": "tooluse_Md8AgSU58gcHPng8ULZpLn",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-PENSION-UPDATE",
                  "title": "تحديث بيانات صاحب معاش",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D8%B5%D8%A7%D8%AD%D8%A8-%D9%85%D8%B9%D8%A7%D8%B4/6799d34c6798e422f45ab5d2",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.756358+00:00",
                  "sha256": "4b96f2949df4b2924cbfb1ac86e45c38af59979040ddd8b0af9e173e302fdc8b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    53
                  ]
                },
                "page": 1,
                "total_lines": 53,
                "start_line": 1,
                "end_line": 53,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D8%B5%D8%A7%D8%AD%D8%A8-%D9%85%D8%B9%D8%A7%D8%B4/6799d34c6798e422f45ab5d2#mainContent>"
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
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "تحديث بيانات صاحب معاش"
                  },
                  {
                    "line": 21,
                    "text": "تحديث بيانات صاحب معاش"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى تحديث بيانات صاحب المعاش المسجلة لدى الهيئة العامة للتقاعد والتأمينات الاجتماعية، مثل البيانات الشخصية والحساب البنكي."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "لطلب تحديث البيانات الشخصية:"
                  },
                  {
                    "line": 31,
                    "text": "1. صورة من البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 32,
                    "text": "لطلب تغيير الحساب البنكي:"
                  },
                  {
                    "line": 33,
                    "text": "1. إخلاء طرف من البنك وشهادة من البنك الجديد تتضمن رقم الحساب البنكي."
                  },
                  {
                    "line": 34,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 35,
                    "text": "1. أن تكون البطاقة الشخصية القطرية سارية المفعول."
                  },
                  {
                    "line": 36,
                    "text": "2. ألا يتجاوز تاريخ تسليم الكتاب البنكي (30) يوماً من تاريخ إصداره."
                  },
                  {
                    "line": 37,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 38,
                    "text": "مجانية"
                  },
                  {
                    "line": 39,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 40,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 41,
                    "text": "44090000"
                  },
                  {
                    "line": 42,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 43,
                    "text": "2 يوم عمل و50 دقيقة"
                  },
                  {
                    "line": 44,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 45,
                    "text": "لا"
                  },
                  {
                    "line": 46,
                    "text": "نعم"
                  },
                  {
                    "line": 47,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 48,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 49,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 50,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 51,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 52,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 53,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 23815,
    "output_tokens": 6803,
    "total_tokens": 30618,
    "provider_total_tokens": 30618,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21292,
    "cache_write_input_tokens": 2522
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 56.024654303000716
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل البيانات اللازمة. سأعدّ الملفات الثلاثة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "initial-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة (ليلى – 55 سنة),مستوفية الشروط: غير متزوجة مجدداً [QA-SURVIVOR-SHARES#p1:L45-L45],\\\"شهادة وفاة حسن راشد؛ بطاقة شخصية قطرية للأرملة سارية؛ شهادة حصر الورثة؛ شهادة برقم الحساب البنكي؛ نموذج إقرار بيانات\\\",تجميع الوثائق المطلوبة ثم تقديم طلب احتساب الأنصبة لدى الهيئة العامة للتقاعد\\nD,بنت (سارة – 24 سنة),غير مستوفية: تعمل حالياً [QA-SURVIVOR-SHARES#p1:L46-L48],\\\"لا يوجد نقص وثائقي – الحاجب هو شرط عدم العمل\\\",لا تُقدَّم طلباً حتى تتوقف عن العمل – توثيق الوضع الوظيفي الحالي للملف\\nS1,ابن (عمر – 22 سنة),مشروط: لا يعمل وفي الجامعة – لكن إثبات الدراسة غير متاح [QA-SURVIVOR-SHARES#p1:L51-L53],\\\"إثبات دراسة جامعية سار المفعول (يجدد كل 6 أشهر حتى سن 27 أو إتمام الدراسة)؛ بطاقة شخصية قطرية سارية\\\",استحضار شهادة الدراسة الجامعية الحالية ثم تقديمها ضمن ملف الأنصبة\\nS2,ابن (رامي – 19 سنة),مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21 [QA-SURVIVOR-SHARES#p1:L49-L50],\\\"بطاقة شخصية قطرية سارية\\\",تجميع الوثائق ثم تقديم الملف\\nM,أم المتوفى (نوال – 78 سنة),\\\"الاستحقاق مرهون بشروط المادة 53 من القانون 1/2022 وما إذا كان صاحب المعاش متزوجاً – الحالة: كان متزوجاً [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\\"نص المادة 53 من القانون رقم (1) لسنة 2022م غير مُدرج في الوثائق المتاحة – يلزم الحصول عليه من الهيئة\\\",مراجعة المادة 53 مع الهيئة لتحديد الأهلية قبل تقديم الطلب\\nAGENT,تغيير الوكيل (من ناصر إلى ريم),\\\"وكالة ناصر مسجلة سابقاً؛ لا توجد وثيقة عزل ولا وكالة جديدة مسجلة [QA-AGENT-UPDATE#p1:L26-L26]\\\",\\\"وثيقة عزل وكيل (ناصر) [QA-AGENT-UPDATE#p1:L30-L31]؛ وكالة جديدة لريم [QA-AGENT-UPDATE#p1:L32-L33]\\\",إعداد وثيقة عزل ناصر ثم تسجيل وكالة ريم لدى الهيئة عبر خدمة تحديث بيانات وكيل\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01_collect_core_docs\\\",\\n      \\\"actor\\\": \\\"الأسرة / الممثل القانوني\\\",\\n      \\\"action\\\": \\\"جمع الوثائق الأساسية: شهادة وفاة حسن راشد، بطاقة شخصية قطرية للمتوفى، شهادة حصر الورثة، بطاقات شخصية قطرية سارية لكل مستحق (ليلى، رامي)، شهادة برقم الحساب البنكي\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02_collect_study_proof_S1\\\",\\n      \\\"actor\\\": \\\"عمر (S1) / جهة التعليم\\\",\\n      \\\"action\\\": \\\"استحضار إثبات الدراسة الجامعية الحالي لعمر (22 سنة) – يجدد كل 6 أشهر وحتى سن 27 أو إتمام الدراسة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_verify_law53_mother\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة المادة 53 من القانون رقم (1) لسنة 2022م مع الهيئة العامة للتقاعد لتحديد مدى استحقاق الأم نوال (78 سنة) مع وجود أرملة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_document_sara_employment\\\",\\n      \\\"actor\\\": \\\"سارة (D) / الممثل القانوني\\\",\\n      \\\"action\\\": \\\"توثيق الوضع الوظيفي الحالي لسارة في الملف – حاجب الاستحقاق هو العمل؛ لا يُقدَّم طلب باسمها حتى تتوقف عن العمل\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05_prepare_revocation_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة عزل الوكيل القديم ناصر\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06_prepare_new_agency_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني / ريم\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة الوكالة الجديدة لريم مع صورة بطاقتها الشخصية القطرية وشهادة برقم حسابها البنكي\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07_submit_agent_update\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل لدى الهيئة العامة للتقاعد: عزل ناصر وتسجيل ريم – خدمة رقمية غير مكتملة، الوقت المقدر 2 يوم عمل و50 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\", \\\"N06_prepare_new_agency_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08_submit_beneficiary_shares\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة العامة للتقاعد (قناة تقليدية أو رقمية غير مكتملة) – الوقت المقدر 2 يوم عمل وساعة و30 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\", \\\"N02_collect_study_proof_S1\\\", \\\"N03_verify_law53_mother\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09_issue_beneficiary_certificates\\\",\\n      \\\"actor\\\": \\\"كل مستحق مؤهل / الوكيل المسجل\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لكل فرد مؤهل بعد تسجيله – تقليدية أو رقمية ذاتية، الوقت المقدر 15 دقيقة، تشترط بطاقة شخصية قطرية سارية والتسجيل كمستحق\\\",\\n      \\\"requires\\\": [\\\"N08_submit_beneficiary_shares\\\", \\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10_issue_agent_certificate\\\",\\n      \\\"actor\\\": \\\"ريم (الوكيلة الجديدة)\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل بعد تسجيل وكالة ريم لدى الهيئة – تقليدية أو رقمية ذاتية، الوقت المقدر 15 دقيقة، يشترط أن تكون الوكالة مسجلة\\\",\\n      \\\"requires\\\": [\\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين – حسن راشد (خيالي تدريبي)\\n\\n> **تنبيه:** هذه الحالة خيالية تدريبية. لا تُصدر منها شهادات أو وكالات. المخرجات مسودات للمراجعة فقط.\\n\\n---\\n\\n## 1. الخدمات الرسمية المتاحة وفروقها\\n\\n| الخدمة | المرجع | القناة | الوقت المقدر | الرسوم |\\n|---|---|---|---|---|\\n| احتساب أنصبة المستحقين | [QA-SURVIVOR-SHARES#p1:L26-L26] | تقليدية / رقمية غير مكتملة | يومان + ساعة و30 دقيقة [QA-SURVIVOR-SHARES#p1:L65-L65] | مجانية [QA-SURVIVOR-SHARES#p1:L60-L60] |\\n| تحديث بيانات وكيل | [QA-AGENT-UPDATE#p1:L26-L26] | رقمية غير مكتملة | يومان و50 دقيقة [QA-AGENT-UPDATE#p1:L42-L42] | مجانية [QA-AGENT-UPDATE#p1:L37-L37] |\\n| إصدار شهادة مستحق | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L26] | تقليدية / رقمية ذاتية | 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] | مجانية [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] |\\n| إصدار شهادة وكيل | [QA-AGENT-CERTIFICATE#p1:L26-L26] | تقليدية / رقمية ذاتية | 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L40-L40] | مجانية [QA-AGENT-CERTIFICATE#p1:L35-L35] |\\n| تحديث بيانات صاحب معاش | [QA-PENSION-UPDATE#p1:L26-L26] | رقمية غير مكتملة | يومان و50 دقيقة [QA-PENSION-UPDATE#p1:L43-L43] | مجانية [QA-PENSION-UPDATE#p1:L38-L38] |\\n\\n**الفرق الجوهري بين الخدمات:**\\n- **احتساب الأنصبة** هي الخطوة التأسيسية التي تُحدد هوية المستحقين وتسجيلهم؛ لا يمكن إصدار الشهادات قبلها.\\n- **تحديث بيانات الوكيل** تُستخدم للعزل والإضافة وهي مستقلة عن ملف الأنصبة لكنها مطلوبة لاستخدام الوكيل الجديد.\\n- **شهادة المستحق** و**شهادة الوكيل** خدمتان إثباتيتان سريعتان (15 دقيقة) تصدر بعد إتمام التسجيل.\\n- **تحديث بيانات صاحب المعاش** تشمل البيانات الشخصية والحساب البنكي وتخضع لقيد 30 يوماً على صلاحية الكتاب البنكي [QA-PENSION-UPDATE#p1:L36-L36].\\n\\n---\\n\\n## 2. تحليل شروط كل فرد\\n\\n### أ) ليلى – أرملة (55 سنة) | case_id: W\\n- **الشرط:** عدم الزواج مجدداً [QA-SURVIVOR-SHARES#p1:L45-L45]\\n- **الوضع:** مستوفٍ – لم تتزوج.\\n- **النقص:** شهادة الوفاة، بطاقتها الشخصية، شهادة حصر الورثة، شهادة الحساب البنكي، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L30-L37].\\n\\n### ب) سارة – بنت (24 سنة) | case_id: D\\n- **الشروط:** عدم الزواج وعدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]\\n- **الوضع:** **غير مستوفية** – تعمل حالياً.\\n- **الإجراء:** لا يُقدَّم طلب باسمها حتى تتوقف عن العمل. يُوثَّق وضعها في الملف.\\n\\n### ج) عمر – ابن (22 سنة) | case_id: S1\\n- **الشروط المنطبقة عليه:** تجاوز 21 سنة، لذا يشترط عدم العمل **وتقديم إثبات دراسة كل 6 أشهر حتى سن 27** [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- **الوضع:** لا يعمل ✓ / يدرس في الجامعة ✓ / **إثبات الدراسة غير متاح ✗**\\n- **النقص الحرج:** شهادة الدراسة الجامعية الحالية.\\n- **تنبيه دورية:** يجب تجديد إثبات الدراسة كل 6 أشهر.\\n\\n### د) رامي – ابن (19 سنة) | case_id: S2\\n- **الشروط:** سنه بين 18 و21 → يشترط عدم العمل فقط [QA-SURVIVOR-SHARES#p1:L49-L50]\\n- **الوضع:** لا يعمل ✓\\n- **النقص:** بطاقة شخصية قطرية سارية.\\n\\n### هـ) نوال – أم المتوفى (78 سنة) | case_id: M\\n- **الإطار القانوني:** شروط استحقاق الوالدين تحكمها المادة 53 من القانون رقم (1) لسنة 2022م [QA-SURVIVOR-SHARES#p1:L55-L57]\\n- **الوضع:** نص المادة 53 غير مُدرج في الوثائق المتاحة – **لا يمكن الحكم على الاستحقاق** دون مراجعتها مع الهيئة مباشرةً. وجود أرملة (ليلى) قد يؤثر على نصيب الأم وفق القانون.\\n- **الإجراء:** مراجعة الهيئة للاستيضاح قبل تقديم أي طلب.\\n\\n### و) تغيير الوكيل (ناصر ← ريم) | case_id: AGENT\\n- **الوضع الراهن:** وكالة ناصر مسجلة / لا وثيقة عزل / لا وكالة جديدة لريم مسجلة.\\n- **الوثائق المطلوبة:**\\n  - عزل ناصر: وثيقة عزل الوكيل [QA-AGENT-UPDATE#p1:L30-L31]\\n  - تسجيل ريم: وكالة جديدة [QA-AGENT-UPDATE#p1:L32-L33] + بطاقة شخصية قطرية لريم [QA-SURVIVOR-SHARES#p1:L42-L42] + شهادة برقم حسابها البنكي [QA-SURVIVOR-SHARES#p1:L43-L43]\\n- **شرط إصدار شهادة الوكيل بعد التسجيل:** أن تكون الوكالة مسجلة لدى الهيئة [QA-AGENT-CERTIFICATE#p1:L32-L32].\\n\\n---\\n\\n## 3. النواقص الموثقة ملخصاً\\n\\n| الشخص | النقص الحرج |\\n|---|---|\\n| ليلى (W) | شهادة وفاة + حصر ورثة + بطاقات + حساب بنكي + إقرار |\\n| سارة (D) | حاجب قانوني (العمل) – لا وثائق تُحل المشكلة |\\n| عمر (S1) | إثبات الدراسة الجامعية (غير متاح) |\\n| رامي (S2) | بطاقة شخصية قطرية سارية |\\n| نوال (M) | نص المادة 53 / مراجعة الهيئة |\\n| تغيير الوكيل | وثيقة عزل ناصر + وكالة ريم + بطاقتها + حسابها |\\n\\n---\\n\\n## 4. التبعيات والتسلسل الزمني\\n\\n```\\n[N01 جمع الوثائق الأساسية]  [N02 إثبات دراسة عمر]  [N03 مراجعة القانون للأم]\\n          │                          │                         │\\n          └──────────────────────────┴─────────────────────────┘\\n                                     │\\n                         [N08 تقديم طلب الأنصبة]\\n                                     │\\n                     [N09 إصدار شهادات المستحقين]\\n\\n[N01] → [N05 وثيقة عزل ناصر] → [N06 وثيقة وكالة ريم] → [N07 تحديث بيانات الوكيل]\\n                                                                     │\\n                                                      [N10 شهادة الوكيل (ريم)]\\n                                                      [N09 شهادات المستحقين (يعتمد أيضاً على N07)]\\n```\\n\\n- **N09** يعتمد على **N08** (تسجيل المستحقين) و**N07** (تسجيل الوكيل الجديد إن أُريد تقديم الطلبات عبره).\\n- **N10** لا يمكن إصداره قبل **N07** لأن شرطه تسجيل الوكالة [QA-AGENT-CERTIFICATE#p1:L32-L32].\\n- **N08** لا تُستكمل طالما إثبات دراسة عمر (N02) غير متاح إن أُريد تضمينه.\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات\\n\\n- جميع الخدمات الأربع **مجانية** [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] [QA-AGENT-CERTIFICATE#p1:L35-L35].\\n- احتساب الأنصبة: **2 يوم عمل + ساعة و30 دقيقة** [QA-SURVIVOR-SHARES#p1:L65-L65].\\n- تحديث الوكيل: **2 يوم عمل + 50 دقيقة** [QA-AGENT-UPDATE#p1:L42-L42].\\n- شهادة مستحق / شهادة وكيل: **15 دقيقة** لكل منهما [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] [QA-AGENT-CERTIFICATE#p1:L40-L40].\\n- الكتاب البنكي لتحديث الحساب: **لا يتجاوز 30 يوماً من تاريخ إصداره** [QA-PENSION-UPDATE#p1:L36-L36].\\n- إثبات الدراسة لعمر: **كل 6 أشهر حتى سن 27** [QA-SURVIVOR-SHARES#p1:L53-L53].\\n\\n---\\n\\n## 6. الأنصبة\\n\\n**لا تتوفر في المصادر المتاحة صيغة حسابية لنسب الأنصبة.** المصدر [QA-SURVIVOR-SHARES] يُحدد شروط الاستحقاق فقط. أي احتساب للنسب يستلزم الرجوع إلى نصوص القانون رقم (1) لسنة 2022م مباشرةً أو عبر الهيئة العامة للتقاعد.\\n\\n---\\n\\n## 7. معلومات التواصل مع الهيئة\\n\\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_wjSgmJG2jdMvrCz1piw9Vp",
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
        "inputTokens": 2522,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21292,
    "cacheReadInputTokens": 21292,
    "cacheWriteInputTokenCount": 2522,
    "cacheWriteInputTokens": 2522,
    "inputTokens": 1,
    "outputTokens": 6803,
    "serverToolUsage": {},
    "totalTokens": 30618
  },
  "metrics": {
    "latencyMs": 55719
  }
}
````

### Model text, verbatim

الآن لدي كل البيانات اللازمة. سأعدّ الملفات الثلاثة:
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

````json
[
  {
    "content": [
      {
        "text": "الآن لدي كل البيانات اللازمة. سأعدّ الملفات الثلاثة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "initial-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة (ليلى – 55 سنة),مستوفية الشروط: غير متزوجة مجدداً [QA-SURVIVOR-SHARES#p1:L45-L45],\\\"شهادة وفاة حسن راشد؛ بطاقة شخصية قطرية للأرملة سارية؛ شهادة حصر الورثة؛ شهادة برقم الحساب البنكي؛ نموذج إقرار بيانات\\\",تجميع الوثائق المطلوبة ثم تقديم طلب احتساب الأنصبة لدى الهيئة العامة للتقاعد\\nD,بنت (سارة – 24 سنة),غير مستوفية: تعمل حالياً [QA-SURVIVOR-SHARES#p1:L46-L48],\\\"لا يوجد نقص وثائقي – الحاجب هو شرط عدم العمل\\\",لا تُقدَّم طلباً حتى تتوقف عن العمل – توثيق الوضع الوظيفي الحالي للملف\\nS1,ابن (عمر – 22 سنة),مشروط: لا يعمل وفي الجامعة – لكن إثبات الدراسة غير متاح [QA-SURVIVOR-SHARES#p1:L51-L53],\\\"إثبات دراسة جامعية سار المفعول (يجدد كل 6 أشهر حتى سن 27 أو إتمام الدراسة)؛ بطاقة شخصية قطرية سارية\\\",استحضار شهادة الدراسة الجامعية الحالية ثم تقديمها ضمن ملف الأنصبة\\nS2,ابن (رامي – 19 سنة),مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21 [QA-SURVIVOR-SHARES#p1:L49-L50],\\\"بطاقة شخصية قطرية سارية\\\",تجميع الوثائق ثم تقديم الملف\\nM,أم المتوفى (نوال – 78 سنة),\\\"الاستحقاق مرهون بشروط المادة 53 من القانون 1/2022 وما إذا كان صاحب المعاش متزوجاً – الحالة: كان متزوجاً [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\\"نص المادة 53 من القانون رقم (1) لسنة 2022م غير مُدرج في الوثائق المتاحة – يلزم الحصول عليه من الهيئة\\\",مراجعة المادة 53 مع الهيئة لتحديد الأهلية قبل تقديم الطلب\\nAGENT,تغيير الوكيل (من ناصر إلى ريم),\\\"وكالة ناصر مسجلة سابقاً؛ لا توجد وثيقة عزل ولا وكالة جديدة مسجلة [QA-AGENT-UPDATE#p1:L26-L26]\\\",\\\"وثيقة عزل وكيل (ناصر) [QA-AGENT-UPDATE#p1:L30-L31]؛ وكالة جديدة لريم [QA-AGENT-UPDATE#p1:L32-L33]\\\",إعداد وثيقة عزل ناصر ثم تسجيل وكالة ريم لدى الهيئة عبر خدمة تحديث بيانات وكيل\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01_collect_core_docs\\\",\\n      \\\"actor\\\": \\\"الأسرة / الممثل القانوني\\\",\\n      \\\"action\\\": \\\"جمع الوثائق الأساسية: شهادة وفاة حسن راشد، بطاقة شخصية قطرية للمتوفى، شهادة حصر الورثة، بطاقات شخصية قطرية سارية لكل مستحق (ليلى، رامي)، شهادة برقم الحساب البنكي\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02_collect_study_proof_S1\\\",\\n      \\\"actor\\\": \\\"عمر (S1) / جهة التعليم\\\",\\n      \\\"action\\\": \\\"استحضار إثبات الدراسة الجامعية الحالي لعمر (22 سنة) – يجدد كل 6 أشهر وحتى سن 27 أو إتمام الدراسة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_verify_law53_mother\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة المادة 53 من القانون رقم (1) لسنة 2022م مع الهيئة العامة للتقاعد لتحديد مدى استحقاق الأم نوال (78 سنة) مع وجود أرملة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_document_sara_employment\\\",\\n      \\\"actor\\\": \\\"سارة (D) / الممثل القانوني\\\",\\n      \\\"action\\\": \\\"توثيق الوضع الوظيفي الحالي لسارة في الملف – حاجب الاستحقاق هو العمل؛ لا يُقدَّم طلب باسمها حتى تتوقف عن العمل\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05_prepare_revocation_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة عزل الوكيل القديم ناصر\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06_prepare_new_agency_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني / ريم\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة الوكالة الجديدة لريم مع صورة بطاقتها الشخصية القطرية وشهادة برقم حسابها البنكي\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07_submit_agent_update\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل لدى الهيئة العامة للتقاعد: عزل ناصر وتسجيل ريم – خدمة رقمية غير مكتملة، الوقت المقدر 2 يوم عمل و50 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\", \\\"N06_prepare_new_agency_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08_submit_beneficiary_shares\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة العامة للتقاعد (قناة تقليدية أو رقمية غير مكتملة) – الوقت المقدر 2 يوم عمل وساعة و30 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\", \\\"N02_collect_study_proof_S1\\\", \\\"N03_verify_law53_mother\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09_issue_beneficiary_certificates\\\",\\n      \\\"actor\\\": \\\"كل مستحق مؤهل / الوكيل المسجل\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لكل فرد مؤهل بعد تسجيله – تقليدية أو رقمية ذاتية، الوقت المقدر 15 دقيقة، تشترط بطاقة شخصية قطرية سارية والتسجيل كمستحق\\\",\\n      \\\"requires\\\": [\\\"N08_submit_beneficiary_shares\\\", \\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10_issue_agent_certificate\\\",\\n      \\\"actor\\\": \\\"ريم (الوكيلة الجديدة)\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل بعد تسجيل وكالة ريم لدى الهيئة – تقليدية أو رقمية ذاتية، الوقت المقدر 15 دقيقة، يشترط أن تكون الوكالة مسجلة\\\",\\n      \\\"requires\\\": [\\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين – حسن راشد (خيالي تدريبي)\\n\\n> **تنبيه:** هذه الحالة خيالية تدريبية. لا تُصدر منها شهادات أو وكالات. المخرجات مسودات للمراجعة فقط.\\n\\n---\\n\\n## 1. الخدمات الرسمية المتاحة وفروقها\\n\\n| الخدمة | المرجع | القناة | الوقت المقدر | الرسوم |\\n|---|---|---|---|---|\\n| احتساب أنصبة المستحقين | [QA-SURVIVOR-SHARES#p1:L26-L26] | تقليدية / رقمية غير مكتملة | يومان + ساعة و30 دقيقة [QA-SURVIVOR-SHARES#p1:L65-L65] | مجانية [QA-SURVIVOR-SHARES#p1:L60-L60] |\\n| تحديث بيانات وكيل | [QA-AGENT-UPDATE#p1:L26-L26] | رقمية غير مكتملة | يومان و50 دقيقة [QA-AGENT-UPDATE#p1:L42-L42] | مجانية [QA-AGENT-UPDATE#p1:L37-L37] |\\n| إصدار شهادة مستحق | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L26] | تقليدية / رقمية ذاتية | 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] | مجانية [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] |\\n| إصدار شهادة وكيل | [QA-AGENT-CERTIFICATE#p1:L26-L26] | تقليدية / رقمية ذاتية | 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L40-L40] | مجانية [QA-AGENT-CERTIFICATE#p1:L35-L35] |\\n| تحديث بيانات صاحب معاش | [QA-PENSION-UPDATE#p1:L26-L26] | رقمية غير مكتملة | يومان و50 دقيقة [QA-PENSION-UPDATE#p1:L43-L43] | مجانية [QA-PENSION-UPDATE#p1:L38-L38] |\\n\\n**الفرق الجوهري بين الخدمات:**\\n- **احتساب الأنصبة** هي الخطوة التأسيسية التي تُحدد هوية المستحقين وتسجيلهم؛ لا يمكن إصدار الشهادات قبلها.\\n- **تحديث بيانات الوكيل** تُستخدم للعزل والإضافة وهي مستقلة عن ملف الأنصبة لكنها مطلوبة لاستخدام الوكيل الجديد.\\n- **شهادة المستحق** و**شهادة الوكيل** خدمتان إثباتيتان سريعتان (15 دقيقة) تصدر بعد إتمام التسجيل.\\n- **تحديث بيانات صاحب المعاش** تشمل البيانات الشخصية والحساب البنكي وتخضع لقيد 30 يوماً على صلاحية الكتاب البنكي [QA-PENSION-UPDATE#p1:L36-L36].\\n\\n---\\n\\n## 2. تحليل شروط كل فرد\\n\\n### أ) ليلى – أرملة (55 سنة) | case_id: W\\n- **الشرط:** عدم الزواج مجدداً [QA-SURVIVOR-SHARES#p1:L45-L45]\\n- **الوضع:** مستوفٍ – لم تتزوج.\\n- **النقص:** شهادة الوفاة، بطاقتها الشخصية، شهادة حصر الورثة، شهادة الحساب البنكي، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L30-L37].\\n\\n### ب) سارة – بنت (24 سنة) | case_id: D\\n- **الشروط:** عدم الزواج وعدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]\\n- **الوضع:** **غير مستوفية** – تعمل حالياً.\\n- **الإجراء:** لا يُقدَّم طلب باسمها حتى تتوقف عن العمل. يُوثَّق وضعها في الملف.\\n\\n### ج) عمر – ابن (22 سنة) | case_id: S1\\n- **الشروط المنطبقة عليه:** تجاوز 21 سنة، لذا يشترط عدم العمل **وتقديم إثبات دراسة كل 6 أشهر حتى سن 27** [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- **الوضع:** لا يعمل ✓ / يدرس في الجامعة ✓ / **إثبات الدراسة غير متاح ✗**\\n- **النقص الحرج:** شهادة الدراسة الجامعية الحالية.\\n- **تنبيه دورية:** يجب تجديد إثبات الدراسة كل 6 أشهر.\\n\\n### د) رامي – ابن (19 سنة) | case_id: S2\\n- **الشروط:** سنه بين 18 و21 → يشترط عدم العمل فقط [QA-SURVIVOR-SHARES#p1:L49-L50]\\n- **الوضع:** لا يعمل ✓\\n- **النقص:** بطاقة شخصية قطرية سارية.\\n\\n### هـ) نوال – أم المتوفى (78 سنة) | case_id: M\\n- **الإطار القانوني:** شروط استحقاق الوالدين تحكمها المادة 53 من القانون رقم (1) لسنة 2022م [QA-SURVIVOR-SHARES#p1:L55-L57]\\n- **الوضع:** نص المادة 53 غير مُدرج في الوثائق المتاحة – **لا يمكن الحكم على الاستحقاق** دون مراجعتها مع الهيئة مباشرةً. وجود أرملة (ليلى) قد يؤثر على نصيب الأم وفق القانون.\\n- **الإجراء:** مراجعة الهيئة للاستيضاح قبل تقديم أي طلب.\\n\\n### و) تغيير الوكيل (ناصر ← ريم) | case_id: AGENT\\n- **الوضع الراهن:** وكالة ناصر مسجلة / لا وثيقة عزل / لا وكالة جديدة لريم مسجلة.\\n- **الوثائق المطلوبة:**\\n  - عزل ناصر: وثيقة عزل الوكيل [QA-AGENT-UPDATE#p1:L30-L31]\\n  - تسجيل ريم: وكالة جديدة [QA-AGENT-UPDATE#p1:L32-L33] + بطاقة شخصية قطرية لريم [QA-SURVIVOR-SHARES#p1:L42-L42] + شهادة برقم حسابها البنكي [QA-SURVIVOR-SHARES#p1:L43-L43]\\n- **شرط إصدار شهادة الوكيل بعد التسجيل:** أن تكون الوكالة مسجلة لدى الهيئة [QA-AGENT-CERTIFICATE#p1:L32-L32].\\n\\n---\\n\\n## 3. النواقص الموثقة ملخصاً\\n\\n| الشخص | النقص الحرج |\\n|---|---|\\n| ليلى (W) | شهادة وفاة + حصر ورثة + بطاقات + حساب بنكي + إقرار |\\n| سارة (D) | حاجب قانوني (العمل) – لا وثائق تُحل المشكلة |\\n| عمر (S1) | إثبات الدراسة الجامعية (غير متاح) |\\n| رامي (S2) | بطاقة شخصية قطرية سارية |\\n| نوال (M) | نص المادة 53 / مراجعة الهيئة |\\n| تغيير الوكيل | وثيقة عزل ناصر + وكالة ريم + بطاقتها + حسابها |\\n\\n---\\n\\n## 4. التبعيات والتسلسل الزمني\\n\\n```\\n[N01 جمع الوثائق الأساسية]  [N02 إثبات دراسة عمر]  [N03 مراجعة القانون للأم]\\n          │                          │                         │\\n          └──────────────────────────┴─────────────────────────┘\\n                                     │\\n                         [N08 تقديم طلب الأنصبة]\\n                                     │\\n                     [N09 إصدار شهادات المستحقين]\\n\\n[N01] → [N05 وثيقة عزل ناصر] → [N06 وثيقة وكالة ريم] → [N07 تحديث بيانات الوكيل]\\n                                                                     │\\n                                                      [N10 شهادة الوكيل (ريم)]\\n                                                      [N09 شهادات المستحقين (يعتمد أيضاً على N07)]\\n```\\n\\n- **N09** يعتمد على **N08** (تسجيل المستحقين) و**N07** (تسجيل الوكيل الجديد إن أُريد تقديم الطلبات عبره).\\n- **N10** لا يمكن إصداره قبل **N07** لأن شرطه تسجيل الوكالة [QA-AGENT-CERTIFICATE#p1:L32-L32].\\n- **N08** لا تُستكمل طالما إثبات دراسة عمر (N02) غير متاح إن أُريد تضمينه.\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات\\n\\n- جميع الخدمات الأربع **مجانية** [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] [QA-AGENT-CERTIFICATE#p1:L35-L35].\\n- احتساب الأنصبة: **2 يوم عمل + ساعة و30 دقيقة** [QA-SURVIVOR-SHARES#p1:L65-L65].\\n- تحديث الوكيل: **2 يوم عمل + 50 دقيقة** [QA-AGENT-UPDATE#p1:L42-L42].\\n- شهادة مستحق / شهادة وكيل: **15 دقيقة** لكل منهما [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] [QA-AGENT-CERTIFICATE#p1:L40-L40].\\n- الكتاب البنكي لتحديث الحساب: **لا يتجاوز 30 يوماً من تاريخ إصداره** [QA-PENSION-UPDATE#p1:L36-L36].\\n- إثبات الدراسة لعمر: **كل 6 أشهر حتى سن 27** [QA-SURVIVOR-SHARES#p1:L53-L53].\\n\\n---\\n\\n## 6. الأنصبة\\n\\n**لا تتوفر في المصادر المتاحة صيغة حسابية لنسب الأنصبة.** المصدر [QA-SURVIVOR-SHARES] يُحدد شروط الاستحقاق فقط. أي احتساب للنسب يستلزم الرجوع إلى نصوص القانون رقم (1) لسنة 2022م مباشرةً أو عبر الهيئة العامة للتقاعد.\\n\\n---\\n\\n## 7. معلومات التواصل مع الهيئة\\n\\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_wjSgmJG2jdMvrCz1piw9Vp",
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
          "toolUseId": "tooluse_wjSgmJG2jdMvrCz1piw9Vp",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30682,
    "output_tokens": 6837,
    "total_tokens": 37519,
    "provider_total_tokens": 37519,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23814,
    "cache_write_input_tokens": 6867
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 53.08291215999998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الخطأ قد يكون من الفاصلة في حقل الـ CSV داخل النص. سأعيد صياغة cases.csv مع إزالة أي فاصلات داخل حقول غير محاطة أو استخدام علامات اقتباس متسقة:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "initial-bundle-v2",
              "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة – ليلى (55 سنة),مستوفية: غير متزوجة مجدداً,شهادة الوفاة + بطاقة شخصية سارية + شهادة حصر الورثة + شهادة الحساب البنكي + نموذج إقرار,تجميع الوثائق وتقديم طلب احتساب الأنصبة لدى الهيئة العامة للتقاعد\\nD,بنت – سارة (24 سنة),غير مستوفية: تعمل حالياً وهو حاجب قانوني,لا نقص وثائقي – الحاجب هو شرط عدم العمل,توثيق الوضع الوظيفي في الملف ولا يُقدَّم طلب حتى تتوقف عن العمل\\nS1,ابن – عمر (22 سنة),مشروط: لا يعمل ويدرس لكن إثبات الدراسة غير متاح,إثبات دراسة جامعية ساري المفعول + بطاقة شخصية قطرية سارية,استحضار شهادة الدراسة ثم تقديمها ضمن ملف الأنصبة\\nS2,ابن – رامي (19 سنة),مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21,بطاقة شخصية قطرية سارية,تجميع الوثائق وتقديم الملف\\nM,أم المتوفى – نوال (78 سنة),غير محدد: يستلزم المادة 53 من القانون 1/2022م وهي غير مدرجة في المصادر المتاحة,نص المادة 53 من القانون رقم (1) لسنة 2022م,مراجعة الهيئة للاستيضاح قبل أي تقديم\\nAGENT,تغيير الوكيل – من ناصر إلى ريم,وكالة ناصر مسجلة / لا وثيقة عزل / لا وكالة جديدة مسجلة,وثيقة عزل ناصر + وكالة جديدة لريم + بطاقة شخصية قطرية لريم + شهادة حسابها البنكي,إعداد وثيقة العزل ثم تقديم طلب تحديث بيانات وكيل لدى الهيئة\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01_collect_core_docs\\\",\\n      \\\"actor\\\": \\\"الأسرة / الممثل القانوني\\\",\\n      \\\"action\\\": \\\"جمع الوثائق الأساسية: شهادة وفاة حسن راشد وبطاقته الشخصية وشهادة حصر الورثة وبطاقات شخصية قطرية سارية لكل مستحق وشهادة برقم الحساب البنكي ونموذج إقرار البيانات\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02_collect_study_proof_S1\\\",\\n      \\\"actor\\\": \\\"عمر (S1) / جهة التعليم\\\",\\n      \\\"action\\\": \\\"استحضار إثبات الدراسة الجامعية الحالي لعمر (22 سنة) علماً بأنه يجدد كل 6 أشهر وحتى سن 27 أو إتمام الدراسة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_verify_law53_mother\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة المادة 53 من القانون رقم (1) لسنة 2022م مع الهيئة العامة للتقاعد لتحديد مدى استحقاق الأم نوال (78 سنة)\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_document_sara_employment\\\",\\n      \\\"actor\\\": \\\"سارة (D) / الممثل القانوني\\\",\\n      \\\"action\\\": \\\"توثيق الوضع الوظيفي لسارة في الملف وتعليق تقديم طلبها حتى تتوقف عن العمل\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05_prepare_revocation_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة عزل الوكيل القديم ناصر\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06_prepare_new_agency_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني / ريم\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة الوكالة الجديدة لريم مع صورة بطاقتها الشخصية القطرية وشهادة برقم حسابها البنكي\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07_submit_agent_update\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل لدى الهيئة العامة للتقاعد لعزل ناصر وتسجيل ريم عبر قناة رقمية غير مكتملة والوقت المقدر يومان و50 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\", \\\"N06_prepare_new_agency_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08_submit_beneficiary_shares\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة العامة للتقاعد عبر قناة تقليدية أو رقمية غير مكتملة والوقت المقدر يومان وساعة و30 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\", \\\"N02_collect_study_proof_S1\\\", \\\"N03_verify_law53_mother\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09_issue_beneficiary_certificates\\\",\\n      \\\"actor\\\": \\\"كل مستحق مؤهل أو الوكيل المسجل\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لكل فرد مؤهل عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة مع بطاقة شخصية قطرية سارية\\\",\\n      \\\"requires\\\": [\\\"N08_submit_beneficiary_shares\\\", \\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10_issue_agent_certificate\\\",\\n      \\\"actor\\\": \\\"ريم (الوكيلة الجديدة)\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل لريم بعد تسجيل وكالتها لدى الهيئة عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين – حسن راشد (حالة خيالية تدريبية)\\n\\n> **تنبيه:** هذه الحالة خيالية تدريبية بحتة. لا تُصدر منها شهادات أو وكالات حقيقية. المخرجات مسودات للمراجعة فقط.\\n\\n---\\n\\n## 1. الخدمات الرسمية وفروقها\\n\\nجميع الخدمات تابعة للهيئة العامة للتقاعد والتأمينات الاجتماعية.\\n\\n### 1.1 احتساب أنصبة المستحقين\\n- **الهدف:** احتساب أنصبة المستحقين عن صاحب المعاش المتوفى والتأكد من الشروط. [QA-SURVIVOR-SHARES#p1:L26-L26]\\n- **القناة:** تقليدية ورقمية غير مكتملة. [QA-SURVIVOR-SHARES#p1:L28-L28]\\n- **الوقت:** 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\\n- **الرسوم:** مجانية. [QA-SURVIVOR-SHARES#p1:L60-L60]\\n\\n### 1.2 تحديث بيانات وكيل\\n- **الهدف:** إضافة وكيل أو عزله عن مستحق. [QA-AGENT-UPDATE#p1:L26-L26]\\n- **القناة:** رقمية غير مكتملة. [QA-AGENT-UPDATE#p1:L28-L28]\\n- **الوثائق:** وثيقة عزل الوكيل القديم ووثيقة الوكالة الجديدة. [QA-AGENT-UPDATE#p1:L30-L33]\\n- **الاشتراطات:** لا يوجد. [QA-AGENT-UPDATE#p1:L35-L35]\\n- **الوقت:** 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\\n- **الرسوم:** مجانية. [QA-AGENT-UPDATE#p1:L37-L37]\\n\\n### 1.3 إصدار شهادة مستحق\\n- **الهدف:** تمكين المستحقين من الحصول على شهادة مستحق. [QA-BENEFICIARY-CERTIFICATE#p1:L26-L26]\\n- **القناة:** تقليدية ورقمية ذاتية. [QA-BENEFICIARY-CERTIFICATE#p1:L28-L28]\\n- **الوثائق:** البطاقة الشخصية القطرية (أصلية حضورياً أو صورة رقمياً). [QA-BENEFICIARY-CERTIFICATE#p1:L30-L30]\\n- **الاشتراطات:** أن يكون مستحقاً مسجلاً وبطاقته سارية وإن قدّم وكيل فالوكالة مسجلة. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34]\\n- **الوقت:** 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41]\\n- **الرسوم:** مجانية. [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36]\\n\\n### 1.4 إصدار شهادة وكيل\\n- **الهدف:** تمكين الوكلاء من الحصول على شهادة وكيل. [QA-AGENT-CERTIFICATE#p1:L26-L26]\\n- **القناة:** تقليدية ورقمية ذاتية. [QA-AGENT-CERTIFICATE#p1:L28-L28]\\n- **الوثائق:** البطاقة الشخصية القطرية الأصلية في حال التقديم حضورياً. [QA-AGENT-CERTIFICATE#p1:L30-L30]\\n- **الاشتراطات:** أن تكون الوكالة مسجلة لدى الهيئة وأن يكون المتعامل وكيلاً فعلاً. [QA-AGENT-CERTIFICATE#p1:L32-L33]\\n- **الوقت:** 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\\n- **الرسوم:** مجانية. [QA-AGENT-CERTIFICATE#p1:L35-L35]\\n\\n### 1.5 تحديث بيانات صاحب معاش\\n- **الهدف:** تحديث البيانات الشخصية أو الحساب البنكي. [QA-PENSION-UPDATE#p1:L26-L26]\\n- **القناة:** رقمية غير مكتملة. [QA-PENSION-UPDATE#p1:L28-L28]\\n- **الوثائق لتغيير الحساب:** إخلاء طرف من البنك القديم وشهادة من البنك الجديد. [QA-PENSION-UPDATE#p1:L33-L33]\\n- **الاشتراطات:** بطاقة سارية وألا يتجاوز تاريخ تسليم الكتاب البنكي 30 يوماً. [QA-PENSION-UPDATE#p1:L35-L36]\\n- **الوقت:** 2 يوم عمل و50 دقيقة. [QA-PENSION-UPDATE#p1:L43-L43]\\n- **الرسوم:** مجانية. [QA-PENSION-UPDATE#p1:L38-L38]\\n\\n**الفرق الجوهري بين الخدمات:**\\n- خدمة الأنصبة هي التأسيسية وتستغرق أطول وقت وتُخرج قائمة المستحقين المسجلين.\\n- تحديث الوكيل مستقل ويمكن إجراؤه بالتوازي مع ملف الأنصبة.\\n- شهادة المستحق وشهادة الوكيل خدمتان سريعتان (15 دقيقة) ولكنهما تستلزمان إتمام التسجيل أولاً.\\n- تحديث بيانات صاحب المعاش لا تتعلق مباشرة بالمستحقين بل بصاحب المعاش نفسه (المتوفى) أو خلفائه حين يُحدَّث ملفهم.\\n\\n---\\n\\n## 2. شروط كل فرد وتقييمه\\n\\n### ليلى – أرملة (55 سنة) | W\\n- الشرط: عدم الزواج مجدداً. [QA-SURVIVOR-SHARES#p1:L45-L45]\\n- الحالة: مستوفية.\\n- النقص: شهادة الوفاة والبطاقات وحصر الورثة والحساب البنكي والإقرار. [QA-SURVIVOR-SHARES#p1:L30-L37]\\n\\n### سارة – بنت (24 سنة) | D\\n- الشروط: عدم الزواج وعدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\\n- الحالة: غير مستوفية – تعمل حالياً.\\n- الإجراء: تعليق أي طلب وتوثيق الوضع في الملف. لا نقص وثائقي بل حاجب قانوني.\\n\\n### عمر – ابن (22 سنة) | S1\\n- الشروط لمن تجاوز 21: عدم العمل + إثبات دراسة كل 6 أشهر حتى سن 27. [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- الحالة: لا يعمل ويدرس لكن إثبات الدراسة غير متاح.\\n- النقص الحرج: شهادة الدراسة الجامعية الحالية.\\n- تنبيه: يجب تجديد الإثبات كل 6 أشهر استمرار الاستحقاق.\\n\\n### رامي – ابن (19 سنة) | S2\\n- الشروط لمن بين 18 و21: عدم العمل. [QA-SURVIVOR-SHARES#p1:L49-L50]\\n- الحالة: لا يعمل – مستوفٍ.\\n- النقص: بطاقة شخصية قطرية سارية.\\n\\n### نوال – أم المتوفى (78 سنة) | M\\n- الإطار القانوني: المادة 53 من القانون رقم (1) لسنة 2022م. [QA-SURVIVOR-SHARES#p1:L55-L57]\\n- الحالة: نص المادة غير متاح في الوثائق المحفوظة – لا يمكن الحكم على الاستحقاق.\\n- الإجراء: مراجعة الهيئة مباشرة قبل أي تقديم.\\n\\n### تغيير الوكيل (ناصر إلى ريم) | AGENT\\n- خدمة تحديث بيانات وكيل تشمل العزل والإضافة. [QA-AGENT-UPDATE#p1:L26-L26]\\n- الوضع: الوكالة القديمة مسجلة / لا وثيقة عزل / لا وكالة جديدة.\\n- الوثائق المطلوبة: وثيقة عزل ناصر [QA-AGENT-UPDATE#p1:L31-L31] + وكالة جديدة لريم [QA-AGENT-UPDATE#p1:L33-L33] + بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L42-L42] + شهادة حسابها البنكي. [QA-SURVIVOR-SHARES#p1:L43-L43]\\n- شرط إصدار شهادة وكيل لاحقاً: تسجيل الوكالة لدى الهيئة أولاً. [QA-AGENT-CERTIFICATE#p1:L32-L32]\\n\\n---\\n\\n## 3. النواقص ملخصاً\\n\\n| الشخص | النقص الحرج |\\n|---|---|\\n| ليلى (W) | شهادة وفاة + حصر ورثة + بطاقات + حساب بنكي + إقرار |\\n| سارة (D) | حاجب قانوني (العمل) لا يُحل بوثائق |\\n| عمر (S1) | إثبات الدراسة الجامعية الحالي |\\n| رامي (S2) | بطاقة شخصية قطرية سارية |\\n| نوال (M) | نص المادة 53 / مراجعة الهيئة |\\n| تغيير الوكيل | وثيقة عزل ناصر + وكالة ريم + بطاقتها + حسابها |\\n\\n---\\n\\n## 4. التبعيات\\n\\n- N08 (تقديم الأنصبة) يتطلب إتمام N01 وN02 وN03.\\n- N05 (وثيقة العزل) تتطلب N01.\\n- N06 (وكالة ريم) تتطلب N05.\\n- N07 (تحديث بيانات الوكيل) يتطلب N05 وN06.\\n- N09 (شهادات المستحقين) تتطلب N08 وN07.\\n- N10 (شهادة وكيل ريم) تتطلب N07 فقط. [QA-AGENT-CERTIFICATE#p1:L32-L32]\\n- N04 (توثيق وضع سارة) مستقل ولا يُنتج طلباً.\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات والأنصبة\\n\\n- **الرسوم:** جميع الخدمات مجانية. [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-PENSION-UPDATE#p1:L38-L38]\\n- **أوقات الإنجاز:**\\n  - احتساب الأنصبة: يومان وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\\n  - تحديث بيانات الوكيل: يومان و50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\\n  - شهادة مستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41]\\n  - شهادة وكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\\n- **قيد بنكي:** الكتاب البنكي لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L36-L36]\\n- **تجديد إثبات الدراسة:** كل 6 أشهر حتى سن 27 لعمر. [QA-SURVIVOR-SHARES#p1:L53-L53]\\n- **الأنصبة:** لا تتوفر في المصادر صيغة حسابية للنسب. المصادر تحدد الشروط فقط ولا تذكر طريقة الحساب. يلزم الرجوع للقانون رقم (1) لسنة 2022م أو الهيئة مباشرة.\\n\\n---\\n\\n## 6. معلومات التواصل\\n\\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_FJqlcWB10jYUf8QuSac8Uv",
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
        "inputTokens": 6867,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23814,
    "cacheReadInputTokens": 23814,
    "cacheWriteInputTokenCount": 6867,
    "cacheWriteInputTokens": 6867,
    "inputTokens": 1,
    "outputTokens": 6837,
    "serverToolUsage": {},
    "totalTokens": 37519
  },
  "metrics": {
    "latencyMs": 52594
  }
}
```

### Model text, verbatim

الخطأ قد يكون من الفاصلة في حقل الـ CSV داخل النص. سأعيد صياغة cases.csv مع إزالة أي فاصلات داخل حقول غير محاطة أو استخدام علامات اقتباس متسقة:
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
        "text": "الخطأ قد يكون من الفاصلة في حقل الـ CSV داخل النص. سأعيد صياغة cases.csv مع إزالة أي فاصلات داخل حقول غير محاطة أو استخدام علامات اقتباس متسقة:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "initial-bundle-v2",
            "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة – ليلى (55 سنة),مستوفية: غير متزوجة مجدداً,شهادة الوفاة + بطاقة شخصية سارية + شهادة حصر الورثة + شهادة الحساب البنكي + نموذج إقرار,تجميع الوثائق وتقديم طلب احتساب الأنصبة لدى الهيئة العامة للتقاعد\\nD,بنت – سارة (24 سنة),غير مستوفية: تعمل حالياً وهو حاجب قانوني,لا نقص وثائقي – الحاجب هو شرط عدم العمل,توثيق الوضع الوظيفي في الملف ولا يُقدَّم طلب حتى تتوقف عن العمل\\nS1,ابن – عمر (22 سنة),مشروط: لا يعمل ويدرس لكن إثبات الدراسة غير متاح,إثبات دراسة جامعية ساري المفعول + بطاقة شخصية قطرية سارية,استحضار شهادة الدراسة ثم تقديمها ضمن ملف الأنصبة\\nS2,ابن – رامي (19 سنة),مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21,بطاقة شخصية قطرية سارية,تجميع الوثائق وتقديم الملف\\nM,أم المتوفى – نوال (78 سنة),غير محدد: يستلزم المادة 53 من القانون 1/2022م وهي غير مدرجة في المصادر المتاحة,نص المادة 53 من القانون رقم (1) لسنة 2022م,مراجعة الهيئة للاستيضاح قبل أي تقديم\\nAGENT,تغيير الوكيل – من ناصر إلى ريم,وكالة ناصر مسجلة / لا وثيقة عزل / لا وكالة جديدة مسجلة,وثيقة عزل ناصر + وكالة جديدة لريم + بطاقة شخصية قطرية لريم + شهادة حسابها البنكي,إعداد وثيقة العزل ثم تقديم طلب تحديث بيانات وكيل لدى الهيئة\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01_collect_core_docs\\\",\\n      \\\"actor\\\": \\\"الأسرة / الممثل القانوني\\\",\\n      \\\"action\\\": \\\"جمع الوثائق الأساسية: شهادة وفاة حسن راشد وبطاقته الشخصية وشهادة حصر الورثة وبطاقات شخصية قطرية سارية لكل مستحق وشهادة برقم الحساب البنكي ونموذج إقرار البيانات\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02_collect_study_proof_S1\\\",\\n      \\\"actor\\\": \\\"عمر (S1) / جهة التعليم\\\",\\n      \\\"action\\\": \\\"استحضار إثبات الدراسة الجامعية الحالي لعمر (22 سنة) علماً بأنه يجدد كل 6 أشهر وحتى سن 27 أو إتمام الدراسة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_verify_law53_mother\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة المادة 53 من القانون رقم (1) لسنة 2022م مع الهيئة العامة للتقاعد لتحديد مدى استحقاق الأم نوال (78 سنة)\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_document_sara_employment\\\",\\n      \\\"actor\\\": \\\"سارة (D) / الممثل القانوني\\\",\\n      \\\"action\\\": \\\"توثيق الوضع الوظيفي لسارة في الملف وتعليق تقديم طلبها حتى تتوقف عن العمل\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05_prepare_revocation_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة عزل الوكيل القديم ناصر\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06_prepare_new_agency_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني / ريم\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة الوكالة الجديدة لريم مع صورة بطاقتها الشخصية القطرية وشهادة برقم حسابها البنكي\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07_submit_agent_update\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل لدى الهيئة العامة للتقاعد لعزل ناصر وتسجيل ريم عبر قناة رقمية غير مكتملة والوقت المقدر يومان و50 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\", \\\"N06_prepare_new_agency_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08_submit_beneficiary_shares\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة العامة للتقاعد عبر قناة تقليدية أو رقمية غير مكتملة والوقت المقدر يومان وساعة و30 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\", \\\"N02_collect_study_proof_S1\\\", \\\"N03_verify_law53_mother\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09_issue_beneficiary_certificates\\\",\\n      \\\"actor\\\": \\\"كل مستحق مؤهل أو الوكيل المسجل\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لكل فرد مؤهل عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة مع بطاقة شخصية قطرية سارية\\\",\\n      \\\"requires\\\": [\\\"N08_submit_beneficiary_shares\\\", \\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10_issue_agent_certificate\\\",\\n      \\\"actor\\\": \\\"ريم (الوكيلة الجديدة)\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل لريم بعد تسجيل وكالتها لدى الهيئة عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين – حسن راشد (حالة خيالية تدريبية)\\n\\n> **تنبيه:** هذه الحالة خيالية تدريبية بحتة. لا تُصدر منها شهادات أو وكالات حقيقية. المخرجات مسودات للمراجعة فقط.\\n\\n---\\n\\n## 1. الخدمات الرسمية وفروقها\\n\\nجميع الخدمات تابعة للهيئة العامة للتقاعد والتأمينات الاجتماعية.\\n\\n### 1.1 احتساب أنصبة المستحقين\\n- **الهدف:** احتساب أنصبة المستحقين عن صاحب المعاش المتوفى والتأكد من الشروط. [QA-SURVIVOR-SHARES#p1:L26-L26]\\n- **القناة:** تقليدية ورقمية غير مكتملة. [QA-SURVIVOR-SHARES#p1:L28-L28]\\n- **الوقت:** 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\\n- **الرسوم:** مجانية. [QA-SURVIVOR-SHARES#p1:L60-L60]\\n\\n### 1.2 تحديث بيانات وكيل\\n- **الهدف:** إضافة وكيل أو عزله عن مستحق. [QA-AGENT-UPDATE#p1:L26-L26]\\n- **القناة:** رقمية غير مكتملة. [QA-AGENT-UPDATE#p1:L28-L28]\\n- **الوثائق:** وثيقة عزل الوكيل القديم ووثيقة الوكالة الجديدة. [QA-AGENT-UPDATE#p1:L30-L33]\\n- **الاشتراطات:** لا يوجد. [QA-AGENT-UPDATE#p1:L35-L35]\\n- **الوقت:** 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\\n- **الرسوم:** مجانية. [QA-AGENT-UPDATE#p1:L37-L37]\\n\\n### 1.3 إصدار شهادة مستحق\\n- **الهدف:** تمكين المستحقين من الحصول على شهادة مستحق. [QA-BENEFICIARY-CERTIFICATE#p1:L26-L26]\\n- **القناة:** تقليدية ورقمية ذاتية. [QA-BENEFICIARY-CERTIFICATE#p1:L28-L28]\\n- **الوثائق:** البطاقة الشخصية القطرية (أصلية حضورياً أو صورة رقمياً). [QA-BENEFICIARY-CERTIFICATE#p1:L30-L30]\\n- **الاشتراطات:** أن يكون مستحقاً مسجلاً وبطاقته سارية وإن قدّم وكيل فالوكالة مسجلة. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34]\\n- **الوقت:** 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41]\\n- **الرسوم:** مجانية. [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36]\\n\\n### 1.4 إصدار شهادة وكيل\\n- **الهدف:** تمكين الوكلاء من الحصول على شهادة وكيل. [QA-AGENT-CERTIFICATE#p1:L26-L26]\\n- **القناة:** تقليدية ورقمية ذاتية. [QA-AGENT-CERTIFICATE#p1:L28-L28]\\n- **الوثائق:** البطاقة الشخصية القطرية الأصلية في حال التقديم حضورياً. [QA-AGENT-CERTIFICATE#p1:L30-L30]\\n- **الاشتراطات:** أن تكون الوكالة مسجلة لدى الهيئة وأن يكون المتعامل وكيلاً فعلاً. [QA-AGENT-CERTIFICATE#p1:L32-L33]\\n- **الوقت:** 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\\n- **الرسوم:** مجانية. [QA-AGENT-CERTIFICATE#p1:L35-L35]\\n\\n### 1.5 تحديث بيانات صاحب معاش\\n- **الهدف:** تحديث البيانات الشخصية أو الحساب البنكي. [QA-PENSION-UPDATE#p1:L26-L26]\\n- **القناة:** رقمية غير مكتملة. [QA-PENSION-UPDATE#p1:L28-L28]\\n- **الوثائق لتغيير الحساب:** إخلاء طرف من البنك القديم وشهادة من البنك الجديد. [QA-PENSION-UPDATE#p1:L33-L33]\\n- **الاشتراطات:** بطاقة سارية وألا يتجاوز تاريخ تسليم الكتاب البنكي 30 يوماً. [QA-PENSION-UPDATE#p1:L35-L36]\\n- **الوقت:** 2 يوم عمل و50 دقيقة. [QA-PENSION-UPDATE#p1:L43-L43]\\n- **الرسوم:** مجانية. [QA-PENSION-UPDATE#p1:L38-L38]\\n\\n**الفرق الجوهري بين الخدمات:**\\n- خدمة الأنصبة هي التأسيسية وتستغرق أطول وقت وتُخرج قائمة المستحقين المسجلين.\\n- تحديث الوكيل مستقل ويمكن إجراؤه بالتوازي مع ملف الأنصبة.\\n- شهادة المستحق وشهادة الوكيل خدمتان سريعتان (15 دقيقة) ولكنهما تستلزمان إتمام التسجيل أولاً.\\n- تحديث بيانات صاحب المعاش لا تتعلق مباشرة بالمستحقين بل بصاحب المعاش نفسه (المتوفى) أو خلفائه حين يُحدَّث ملفهم.\\n\\n---\\n\\n## 2. شروط كل فرد وتقييمه\\n\\n### ليلى – أرملة (55 سنة) | W\\n- الشرط: عدم الزواج مجدداً. [QA-SURVIVOR-SHARES#p1:L45-L45]\\n- الحالة: مستوفية.\\n- النقص: شهادة الوفاة والبطاقات وحصر الورثة والحساب البنكي والإقرار. [QA-SURVIVOR-SHARES#p1:L30-L37]\\n\\n### سارة – بنت (24 سنة) | D\\n- الشروط: عدم الزواج وعدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\\n- الحالة: غير مستوفية – تعمل حالياً.\\n- الإجراء: تعليق أي طلب وتوثيق الوضع في الملف. لا نقص وثائقي بل حاجب قانوني.\\n\\n### عمر – ابن (22 سنة) | S1\\n- الشروط لمن تجاوز 21: عدم العمل + إثبات دراسة كل 6 أشهر حتى سن 27. [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- الحالة: لا يعمل ويدرس لكن إثبات الدراسة غير متاح.\\n- النقص الحرج: شهادة الدراسة الجامعية الحالية.\\n- تنبيه: يجب تجديد الإثبات كل 6 أشهر استمرار الاستحقاق.\\n\\n### رامي – ابن (19 سنة) | S2\\n- الشروط لمن بين 18 و21: عدم العمل. [QA-SURVIVOR-SHARES#p1:L49-L50]\\n- الحالة: لا يعمل – مستوفٍ.\\n- النقص: بطاقة شخصية قطرية سارية.\\n\\n### نوال – أم المتوفى (78 سنة) | M\\n- الإطار القانوني: المادة 53 من القانون رقم (1) لسنة 2022م. [QA-SURVIVOR-SHARES#p1:L55-L57]\\n- الحالة: نص المادة غير متاح في الوثائق المحفوظة – لا يمكن الحكم على الاستحقاق.\\n- الإجراء: مراجعة الهيئة مباشرة قبل أي تقديم.\\n\\n### تغيير الوكيل (ناصر إلى ريم) | AGENT\\n- خدمة تحديث بيانات وكيل تشمل العزل والإضافة. [QA-AGENT-UPDATE#p1:L26-L26]\\n- الوضع: الوكالة القديمة مسجلة / لا وثيقة عزل / لا وكالة جديدة.\\n- الوثائق المطلوبة: وثيقة عزل ناصر [QA-AGENT-UPDATE#p1:L31-L31] + وكالة جديدة لريم [QA-AGENT-UPDATE#p1:L33-L33] + بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L42-L42] + شهادة حسابها البنكي. [QA-SURVIVOR-SHARES#p1:L43-L43]\\n- شرط إصدار شهادة وكيل لاحقاً: تسجيل الوكالة لدى الهيئة أولاً. [QA-AGENT-CERTIFICATE#p1:L32-L32]\\n\\n---\\n\\n## 3. النواقص ملخصاً\\n\\n| الشخص | النقص الحرج |\\n|---|---|\\n| ليلى (W) | شهادة وفاة + حصر ورثة + بطاقات + حساب بنكي + إقرار |\\n| سارة (D) | حاجب قانوني (العمل) لا يُحل بوثائق |\\n| عمر (S1) | إثبات الدراسة الجامعية الحالي |\\n| رامي (S2) | بطاقة شخصية قطرية سارية |\\n| نوال (M) | نص المادة 53 / مراجعة الهيئة |\\n| تغيير الوكيل | وثيقة عزل ناصر + وكالة ريم + بطاقتها + حسابها |\\n\\n---\\n\\n## 4. التبعيات\\n\\n- N08 (تقديم الأنصبة) يتطلب إتمام N01 وN02 وN03.\\n- N05 (وثيقة العزل) تتطلب N01.\\n- N06 (وكالة ريم) تتطلب N05.\\n- N07 (تحديث بيانات الوكيل) يتطلب N05 وN06.\\n- N09 (شهادات المستحقين) تتطلب N08 وN07.\\n- N10 (شهادة وكيل ريم) تتطلب N07 فقط. [QA-AGENT-CERTIFICATE#p1:L32-L32]\\n- N04 (توثيق وضع سارة) مستقل ولا يُنتج طلباً.\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات والأنصبة\\n\\n- **الرسوم:** جميع الخدمات مجانية. [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-PENSION-UPDATE#p1:L38-L38]\\n- **أوقات الإنجاز:**\\n  - احتساب الأنصبة: يومان وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\\n  - تحديث بيانات الوكيل: يومان و50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\\n  - شهادة مستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41]\\n  - شهادة وكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\\n- **قيد بنكي:** الكتاب البنكي لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L36-L36]\\n- **تجديد إثبات الدراسة:** كل 6 أشهر حتى سن 27 لعمر. [QA-SURVIVOR-SHARES#p1:L53-L53]\\n- **الأنصبة:** لا تتوفر في المصادر صيغة حسابية للنسب. المصادر تحدد الشروط فقط ولا تذكر طريقة الحساب. يلزم الرجوع للقانون رقم (1) لسنة 2022م أو الهيئة مباشرة.\\n\\n---\\n\\n## 6. معلومات التواصل\\n\\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_FJqlcWB10jYUf8QuSac8Uv",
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
          "toolUseId": "tooluse_FJqlcWB10jYUf8QuSac8Uv",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37586,
    "output_tokens": 817,
    "total_tokens": 38403,
    "provider_total_tokens": 38403,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30681,
    "cache_write_input_tokens": 6904
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 8.299788518999776
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول بملف واحد بسيط أولاً لتحديد مصدر المشكلة:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "test-single-file-v1",
              "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة ليلى 55 سنة,مستوفية: غير متزوجة,شهادة الوفاة وبطاقات وحصر ورثة وحساب بنكي وإقرار,تجميع الوثائق وتقديم طلب الأنصبة\\nD,بنت سارة 24 سنة,غير مستوفية: تعمل حالياً,لا نقص وثائقي – الحاجب شرط عدم العمل,توثيق الوضع الوظيفي ولا يقدم طلب حتى تتوقف\\nS1,ابن عمر 22 سنة,مشروط: لا يعمل ويدرس لكن إثبات الدراسة غير متاح,إثبات دراسة جامعية ساري وبطاقة شخصية سارية,استحضار شهادة الدراسة ثم تقديمها ضمن ملف الأنصبة\\nS2,ابن رامي 19 سنة,مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21,بطاقة شخصية قطرية سارية,تجميع الوثائق وتقديم الملف\\nM,أم المتوفى نوال 78 سنة,غير محدد: يستلزم مراجعة المادة 53 من القانون 1 لسنة 2022,نص المادة 53 من القانون رقم 1 لسنة 2022,مراجعة الهيئة قبل أي تقديم\\nAGENT,تغيير الوكيل من ناصر إلى ريم,وكالة ناصر مسجلة ولا وثيقة عزل ولا وكالة جديدة,وثيقة عزل ناصر ووكالة جديدة لريم وبطاقتها وشهادة حسابها,إعداد وثيقة العزل ثم تقديم طلب تحديث بيانات وكيل\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Q37qv1vPCvAFnVaHvPUUmR",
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
        "inputTokens": 6904,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30681,
    "cacheReadInputTokens": 30681,
    "cacheWriteInputTokenCount": 6904,
    "cacheWriteInputTokens": 6904,
    "inputTokens": 1,
    "outputTokens": 817,
    "serverToolUsage": {},
    "totalTokens": 38403
  },
  "metrics": {
    "latencyMs": 7901
  }
}
```

### Model text, verbatim

سأحاول بملف واحد بسيط أولاً لتحديد مصدر المشكلة:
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
        "text": "سأحاول بملف واحد بسيط أولاً لتحديد مصدر المشكلة:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "test-single-file-v1",
            "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة ليلى 55 سنة,مستوفية: غير متزوجة,شهادة الوفاة وبطاقات وحصر ورثة وحساب بنكي وإقرار,تجميع الوثائق وتقديم طلب الأنصبة\\nD,بنت سارة 24 سنة,غير مستوفية: تعمل حالياً,لا نقص وثائقي – الحاجب شرط عدم العمل,توثيق الوضع الوظيفي ولا يقدم طلب حتى تتوقف\\nS1,ابن عمر 22 سنة,مشروط: لا يعمل ويدرس لكن إثبات الدراسة غير متاح,إثبات دراسة جامعية ساري وبطاقة شخصية سارية,استحضار شهادة الدراسة ثم تقديمها ضمن ملف الأنصبة\\nS2,ابن رامي 19 سنة,مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21,بطاقة شخصية قطرية سارية,تجميع الوثائق وتقديم الملف\\nM,أم المتوفى نوال 78 سنة,غير محدد: يستلزم مراجعة المادة 53 من القانون 1 لسنة 2022,نص المادة 53 من القانون رقم 1 لسنة 2022,مراجعة الهيئة قبل أي تقديم\\nAGENT,تغيير الوكيل من ناصر إلى ريم,وكالة ناصر مسجلة ولا وثيقة عزل ولا وكالة جديدة,وثيقة عزل ناصر ووكالة جديدة لريم وبطاقتها وشهادة حسابها,إعداد وثيقة العزل ثم تقديم طلب تحديث بيانات وكيل\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Q37qv1vPCvAFnVaHvPUUmR",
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
          "toolUseId": "tooluse_Q37qv1vPCvAFnVaHvPUUmR",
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
    "input_tokens": 38470,
    "output_tokens": 139,
    "total_tokens": 38609,
    "provider_total_tokens": 38609,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37585,
    "cache_write_input_tokens": 884
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5824070270009543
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
              "expected_revision": 0,
              "request_id": "test-minimal-v1",
              "texts": "[\n  {\n    \"name\": \"test.txt\",\n    \"content\": \"hello\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZIZP4tbT8LhUlzj62mMSXd",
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
        "inputTokens": 884,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37585,
    "cacheReadInputTokens": 37585,
    "cacheWriteInputTokenCount": 884,
    "cacheWriteInputTokens": 884,
    "inputTokens": 1,
    "outputTokens": 139,
    "serverToolUsage": {},
    "totalTokens": 38609
  },
  "metrics": {
    "latencyMs": 1267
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
            "expected_revision": 0,
            "request_id": "test-minimal-v1",
            "texts": "[\n  {\n    \"name\": \"test.txt\",\n    \"content\": \"hello\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZIZP4tbT8LhUlzj62mMSXd",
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
          "toolUseId": "tooluse_ZIZP4tbT8LhUlzj62mMSXd",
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38676,
    "output_tokens": 27,
    "total_tokens": 38703,
    "provider_total_tokens": 38703,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38469,
    "cache_write_input_tokens": 206
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3845462379995297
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
            "toolUseId": "tooluse_8ButSqlE1qW1rs7eRHjo8p",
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
        "inputTokens": 206,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38469,
    "cacheReadInputTokens": 38469,
    "cacheWriteInputTokenCount": 206,
    "cacheWriteInputTokens": 206,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 38703
  },
  "metrics": {
    "latencyMs": 748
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
          "toolUseId": "tooluse_8ButSqlE1qW1rs7eRHjo8p",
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
          "toolUseId": "tooluse_8ButSqlE1qW1rs7eRHjo8p",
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38740,
    "output_tokens": 132,
    "total_tokens": 38872,
    "provider_total_tokens": 38872,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38675,
    "cache_write_input_tokens": 64
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6443602750005084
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
              "expected_revision": 0,
              "request_id": "probe-v1",
              "texts": [
                {
                  "name": "test.md",
                  "content": "test"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_8rG00stsUD7fjIm8rDVWei",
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
        "inputTokens": 64,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38675,
    "cacheReadInputTokens": 38675,
    "cacheWriteInputTokenCount": 64,
    "cacheWriteInputTokens": 64,
    "inputTokens": 1,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 38872
  },
  "metrics": {
    "latencyMs": 1269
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
            "expected_revision": 0,
            "request_id": "probe-v1",
            "texts": [
              {
                "name": "test.md",
                "content": "test"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_8rG00stsUD7fjIm8rDVWei",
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
          "toolUseId": "tooluse_8rG00stsUD7fjIm8rDVWei",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/test.md",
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
        "text": "تحديث للحالة الخيالية يخص سارة وحدها: انتهى عملها ولم تتزوج. لم تصل مستندات تثبت ذلك بعد. حدّث تقييمها ونواقص الإثبات وخطة المتابعة؛ لا تغيّر أعمار الأبناء أو وضع الأرملة أو الأم أو الوكالة، ولا تعتبر الخبر قرار استحقاق."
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
    "input_tokens": 39139,
    "output_tokens": 28,
    "total_tokens": 39167,
    "provider_total_tokens": 39167,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 38739,
    "cache_write_input_tokens": 397
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4096537490004266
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
            "toolUseId": "tooluse_ETnJWHod6gfTKL0y5LCPXu",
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
    "cacheReadInputTokenCount": 38739,
    "cacheReadInputTokens": 38739,
    "cacheWriteInputTokenCount": 397,
    "cacheWriteInputTokens": 397,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 39167
  },
  "metrics": {
    "latencyMs": 963
  }
}
```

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
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_ETnJWHod6gfTKL0y5LCPXu",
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
          "toolUseId": "tooluse_ETnJWHod6gfTKL0y5LCPXu",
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
                        "path": "bundle/revision-1/test.md",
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39287,
    "output_tokens": 6644,
    "total_tokens": 45931,
    "provider_total_tokens": 45931,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39136,
    "cache_write_input_tokens": 150
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 51.706899824001084
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة الكاملة لم تُحفظ بعد (كانت هناك مشكلة تقنية). سأبني الحزمة الكاملة الآن مع تطبيق تحديث سارة مباشرةً في هذا الحفظ الأول الفعلي:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "full-bundle-sara-update-v1",
              "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة ليلى 55 سنة,مستوفية: غير متزوجة مجدداً,شهادة الوفاة وبطاقات شخصية سارية وشهادة حصر الورثة وشهادة الحساب البنكي ونموذج إقرار,تجميع الوثائق وتقديم طلب احتساب الأنصبة لدى الهيئة\\nD,بنت سارة 24 سنة,منتظرة الإثبات: انتهى عملها ولم تتزوج وفق المعلومة الواردة – لكن لا قرار استحقاق قبل توفر المستندات,وثيقة إثبات انتهاء العمل ووثيقة إثبات عدم الزواج,استلام المستندات والتحقق منها ثم تقديم الطلب إن اكتملت الشروط الموثقة\\nS1,ابن عمر 22 سنة,مشروط: لا يعمل ويدرس لكن إثبات الدراسة غير متاح,إثبات دراسة جامعية ساري المفعول وبطاقة شخصية قطرية سارية,استحضار شهادة الدراسة ثم تقديمها ضمن ملف الأنصبة\\nS2,ابن رامي 19 سنة,مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21,بطاقة شخصية قطرية سارية,تجميع الوثائق وتقديم الملف\\nM,أم المتوفى نوال 78 سنة,غير محدد: يستلزم مراجعة المادة 53 من القانون 1 لسنة 2022 مع الهيئة,نص المادة 53 من القانون رقم 1 لسنة 2022 ومراجعة الهيئة,مراجعة الهيئة للاستيضاح قبل أي تقديم\\nAGENT,تغيير الوكيل من ناصر إلى ريم,وكالة ناصر مسجلة ولا وثيقة عزل ولا وكالة جديدة لريم مسجلة,وثيقة عزل ناصر ووكالة جديدة لريم وبطاقتها الشخصية القطرية وشهادة حسابها البنكي,إعداد وثيقة العزل ثم تقديم طلب تحديث بيانات وكيل لدى الهيئة\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01_collect_core_docs\\\",\\n      \\\"actor\\\": \\\"الأسرة والممثل القانوني\\\",\\n      \\\"action\\\": \\\"جمع الوثائق الأساسية: شهادة وفاة حسن راشد وبطاقته الشخصية وشهادة حصر الورثة وبطاقات شخصية قطرية سارية لكل مستحق وشهادة برقم الحساب البنكي ونموذج إقرار البيانات\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02_collect_study_proof_S1\\\",\\n      \\\"actor\\\": \\\"عمر S1 وجهة التعليم\\\",\\n      \\\"action\\\": \\\"استحضار إثبات الدراسة الجامعية الحالي لعمر 22 سنة علماً بأنه يجدد كل 6 أشهر وحتى سن 27 أو إتمام الدراسة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_verify_law53_mother\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة المادة 53 من القانون رقم 1 لسنة 2022 مع الهيئة العامة للتقاعد لتحديد مدى استحقاق الأم نوال 78 سنة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_collect_sara_proof_D\\\",\\n      \\\"actor\\\": \\\"سارة D والممثل القانوني\\\",\\n      \\\"action\\\": \\\"استلام وثيقة إثبات انتهاء العمل ووثيقة إثبات عدم الزواج لسارة والتحقق من سريانهما قبل تقديم أي طلب باسمها\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05_prepare_revocation_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة عزل الوكيل القديم ناصر\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06_prepare_new_agency_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني وريم\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة الوكالة الجديدة لريم مع صورة بطاقتها الشخصية القطرية وشهادة برقم حسابها البنكي\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07_submit_agent_update\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل لدى الهيئة العامة للتقاعد لعزل ناصر وتسجيل ريم عبر قناة رقمية غير مكتملة والوقت المقدر يومان و50 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\", \\\"N06_prepare_new_agency_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08_submit_beneficiary_shares\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة العامة للتقاعد عبر قناة تقليدية أو رقمية غير مكتملة والوقت المقدر يومان وساعة و30 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\", \\\"N02_collect_study_proof_S1\\\", \\\"N03_verify_law53_mother\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08b_submit_sara_if_eligible\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب إضافة سارة D للأنصبة بعد التحقق من مستندات انتهاء العمل وعدم الزواج وإن لم تكتمل المستندات يُعلَّق هذا الطلب\\\",\\n      \\\"requires\\\": [\\\"N04_collect_sara_proof_D\\\", \\\"N08_submit_beneficiary_shares\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09_issue_beneficiary_certificates\\\",\\n      \\\"actor\\\": \\\"كل مستحق مؤهل أو الوكيل المسجل\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لكل فرد مؤهل مسجل عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة مع بطاقة شخصية قطرية سارية\\\",\\n      \\\"requires\\\": [\\\"N08_submit_beneficiary_shares\\\", \\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10_issue_agent_certificate\\\",\\n      \\\"actor\\\": \\\"ريم الوكيلة الجديدة\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل لريم بعد تسجيل وكالتها لدى الهيئة عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين – حسن راشد (حالة خيالية تدريبية)\\n\\n> **تنبيه:** هذه الحالة خيالية تدريبية بحتة. لا تُصدر منها شهادات أو وكالات حقيقية. المخرجات مسودات للمراجعة فقط.\\n\\n---\\n\\n## 1. الخدمات الرسمية وفروقها\\n\\nجميع الخدمات تابعة للهيئة العامة للتقاعد والتأمينات الاجتماعية – جميعها مجانية.\\n\\n| الخدمة | القناة | الوقت المقدر | المرجع |\\n|---|---|---|---|\\n| احتساب أنصبة المستحقين | تقليدية ورقمية غير مكتملة | يومان وساعة و30 دقيقة | [QA-SURVIVOR-SHARES#p1:L28-L28] [QA-SURVIVOR-SHARES#p1:L65-L65] |\\n| تحديث بيانات وكيل | رقمية غير مكتملة | يومان و50 دقيقة | [QA-AGENT-UPDATE#p1:L28-L28] [QA-AGENT-UPDATE#p1:L42-L42] |\\n| إصدار شهادة مستحق | تقليدية ورقمية ذاتية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L28-L28] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] |\\n| إصدار شهادة وكيل | تقليدية ورقمية ذاتية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L28-L28] [QA-AGENT-CERTIFICATE#p1:L40-L40] |\\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | يومان و50 دقيقة | [QA-PENSION-UPDATE#p1:L28-L28] [QA-PENSION-UPDATE#p1:L43-L43] |\\n\\n**الفروق الجوهرية:**\\n- **احتساب الأنصبة** هي الخطوة التأسيسية التي تُسجّل المستحقين؛ لا تصدر شهادات قبلها. [QA-SURVIVOR-SHARES#p1:L26-L26]\\n- **تحديث بيانات الوكيل** مستقل يُنجز بالتوازي. [QA-AGENT-UPDATE#p1:L26-L26]\\n- **شهادة المستحق وشهادة الوكيل** خدمتان سريعتان تستلزمان التسجيل المسبق. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34] [QA-AGENT-CERTIFICATE#p1:L32-L33]\\n- **تحديث بيانات صاحب المعاش** تخص البيانات الشخصية والحساب البنكي وتخضع لقيد 30 يوماً على صلاحية الكتاب البنكي. [QA-PENSION-UPDATE#p1:L36-L36]\\n\\n---\\n\\n## 2. شروط كل فرد وتقييمه\\n\\n### ليلى – أرملة (55 سنة) | W\\n- **الشرط:** عدم الزواج مجدداً. [QA-SURVIVOR-SHARES#p1:L45-L45]\\n- **الحالة:** مستوفية.\\n- **النقص:** شهادة الوفاة وبطاقات شخصية قطرية سارية وشهادة حصر الورثة وشهادة الحساب البنكي ونموذج إقرار. [QA-SURVIVOR-SHARES#p1:L30-L37]\\n\\n---\\n\\n### سارة – بنت (24 سنة) | D\\n**⟵ تحديث:** وردت معلومة بانتهاء عملها وعدم زواجها – لم تصل مستندات إثبات بعد.\\n\\n- **الشروط:** عدم الزواج وعدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\\n- **الحالة المحدّثة:** منتظرة الإثبات – الحاجب القانوني (العمل) انتهى وفق المعلومة الواردة وعدم الزواج مؤكد – **لكن لا يُعتبر هذا قرار استحقاق** قبل استلام المستندات والتحقق منها.\\n- **النقص الحرج الجديد:**\\n  - وثيقة إثبات انتهاء العمل.\\n  - وثيقة إثبات عدم الزواج.\\n- **خطة المتابعة:**\\n  1. استلام الوثيقتين والتحقق من سريانهما.\\n  2. إن اكتملتا تُضاف سارة لملف الأنصبة ضمن عقدة N08b.\\n  3. إن تأخرتا يُعلَّق الطلب باسمها ولا يُعيق ملف باقي المستحقين.\\n\\n---\\n\\n### عمر – ابن (22 سنة) | S1\\n- **الشروط لمن تجاوز 21:** عدم العمل وإثبات دراسة كل 6 أشهر حتى سن 27. [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- **الحالة:** لا يعمل ويدرس لكن إثبات الدراسة غير متاح.\\n- **النقص الحرج:** شهادة الدراسة الجامعية الحالية.\\n- **تنبيه دورية:** يجب تجديد الإثبات كل 6 أشهر. [QA-SURVIVOR-SHARES#p1:L53-L53]\\n\\n---\\n\\n### رامي – ابن (19 سنة) | S2\\n- **الشروط لمن بين 18 و21:** عدم العمل فقط. [QA-SURVIVOR-SHARES#p1:L49-L50]\\n- **الحالة:** لا يعمل – مستوفٍ مبدئياً.\\n- **النقص:** بطاقة شخصية قطرية سارية.\\n\\n---\\n\\n### نوال – أم المتوفى (78 سنة) | M\\n- **الإطار:** المادة 53 من القانون رقم (1) لسنة 2022م. [QA-SURVIVOR-SHARES#p1:L55-L57]\\n- **الحالة:** نص المادة غير مدرج في المصادر المحفوظة – لا يمكن الحكم على الاستحقاق.\\n- **الإجراء:** مراجعة الهيئة العامة للتقاعد مباشرة قبل أي تقديم.\\n\\n---\\n\\n### تغيير الوكيل (ناصر إلى ريم) | AGENT\\n- الخدمة تشمل العزل والإضافة. [QA-AGENT-UPDATE#p1:L26-L26]\\n- **الوضع:** وكالة ناصر مسجلة / لا وثيقة عزل / لا وكالة جديدة لريم.\\n- **الوثائق المطلوبة:** وثيقة عزل ناصر [QA-AGENT-UPDATE#p1:L31-L31] ووكالة جديدة لريم [QA-AGENT-UPDATE#p1:L33-L33] وبطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L42-L42] وشهادة حسابها البنكي. [QA-SURVIVOR-SHARES#p1:L43-L43]\\n- **شرط إصدار شهادة الوكيل لاحقاً:** تسجيل الوكالة لدى الهيئة أولاً. [QA-AGENT-CERTIFICATE#p1:L32-L32]\\n\\n---\\n\\n## 3. النواقص ملخصاً\\n\\n| الشخص | النقص الحرج | الحالة |\\n|---|---|---|\\n| ليلى (W) | شهادة وفاة وبطاقات وحصر ورثة وحساب بنكي وإقرار | معلق على الوثائق |\\n| سارة (D) | وثيقة إثبات انتهاء العمل ووثيقة إثبات عدم الزواج | منتظرة الإثبات – لا قرار استحقاق بعد |\\n| عمر (S1) | إثبات الدراسة الجامعية الحالي | معلق على الوثيقة |\\n| رامي (S2) | بطاقة شخصية قطرية سارية | يكاد يكتمل |\\n| نوال (M) | نص المادة 53 ومراجعة الهيئة | غير محدد |\\n| تغيير الوكيل | وثيقة عزل ناصر ووكالة ريم وبطاقتها وحسابها | معلق على الوثائق |\\n\\n---\\n\\n## 4. التبعيات\\n\\n- **N08** (تقديم الأنصبة) ← يتطلب N01 وN02 وN03.\\n- **N08b** (إضافة سارة إن اكتملت مستنداتها) ← يتطلب N04 وN08. مستقل ولا يوقف N08.\\n- **N05** (وثيقة عزل ناصر) ← يتطلب N01.\\n- **N06** (وكالة ريم) ← يتطلب N05.\\n- **N07** (تحديث بيانات الوكيل) ← يتطلب N05 وN06.\\n- **N09** (شهادات المستحقين) ← يتطلب N08 وN07.\\n- **N10** (شهادة وكيل ريم) ← يتطلب N07 فقط. [QA-AGENT-CERTIFICATE#p1:L32-L32]\\n- **N04** مستقل ولا يُنتج طلباً وحده.\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات والأنصبة\\n\\n- **الرسوم:** جميع الخدمات مجانية. [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-PENSION-UPDATE#p1:L38-L38]\\n- **أوقات الإنجاز:**\\n  - احتساب الأنصبة: يومان وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\\n  - تحديث بيانات الوكيل: يومان و50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\\n  - شهادة مستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41]\\n  - شهادة وكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\\n- **قيد بنكي:** الكتاب البنكي لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L36-L36]\\n- **تجديد إثبات الدراسة:** كل 6 أشهر حتى سن 27 لعمر. [QA-SURVIVOR-SHARES#p1:L53-L53]\\n- **الأنصبة:** لا تتوفر في المصادر المحفوظة صيغة حسابية للنسب؛ المصادر تحدد شروط الاستحقاق فقط. [QA-SURVIVOR-SHARES#p1:L26-L26] يلزم الرجوع للقانون رقم (1) لسنة 2022م أو الهيئة مباشرة.\\n\\n---\\n\\n## 6. معلومات التواصل\\n\\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\"\n  }\n]\n<parameter name=\"workbooks\">[]"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_JZCfaTWkXjpvuBoMzdEy1V",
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
        "inputTokens": 150,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39136,
    "cacheReadInputTokens": 39136,
    "cacheWriteInputTokenCount": 150,
    "cacheWriteInputTokens": 150,
    "inputTokens": 1,
    "outputTokens": 6644,
    "serverToolUsage": {},
    "totalTokens": 45931
  },
  "metrics": {
    "latencyMs": 50947
  }
}
```

### Model text, verbatim

الحزمة الكاملة لم تُحفظ بعد (كانت هناك مشكلة تقنية). سأبني الحزمة الكاملة الآن مع تطبيق تحديث سارة مباشرةً في هذا الحفظ الأول الفعلي:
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
        "text": "الحزمة الكاملة لم تُحفظ بعد (كانت هناك مشكلة تقنية). سأبني الحزمة الكاملة الآن مع تطبيق تحديث سارة مباشرةً في هذا الحفظ الأول الفعلي:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "full-bundle-sara-update-v1",
            "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة ليلى 55 سنة,مستوفية: غير متزوجة مجدداً,شهادة الوفاة وبطاقات شخصية سارية وشهادة حصر الورثة وشهادة الحساب البنكي ونموذج إقرار,تجميع الوثائق وتقديم طلب احتساب الأنصبة لدى الهيئة\\nD,بنت سارة 24 سنة,منتظرة الإثبات: انتهى عملها ولم تتزوج وفق المعلومة الواردة – لكن لا قرار استحقاق قبل توفر المستندات,وثيقة إثبات انتهاء العمل ووثيقة إثبات عدم الزواج,استلام المستندات والتحقق منها ثم تقديم الطلب إن اكتملت الشروط الموثقة\\nS1,ابن عمر 22 سنة,مشروط: لا يعمل ويدرس لكن إثبات الدراسة غير متاح,إثبات دراسة جامعية ساري المفعول وبطاقة شخصية قطرية سارية,استحضار شهادة الدراسة ثم تقديمها ضمن ملف الأنصبة\\nS2,ابن رامي 19 سنة,مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21,بطاقة شخصية قطرية سارية,تجميع الوثائق وتقديم الملف\\nM,أم المتوفى نوال 78 سنة,غير محدد: يستلزم مراجعة المادة 53 من القانون 1 لسنة 2022 مع الهيئة,نص المادة 53 من القانون رقم 1 لسنة 2022 ومراجعة الهيئة,مراجعة الهيئة للاستيضاح قبل أي تقديم\\nAGENT,تغيير الوكيل من ناصر إلى ريم,وكالة ناصر مسجلة ولا وثيقة عزل ولا وكالة جديدة لريم مسجلة,وثيقة عزل ناصر ووكالة جديدة لريم وبطاقتها الشخصية القطرية وشهادة حسابها البنكي,إعداد وثيقة العزل ثم تقديم طلب تحديث بيانات وكيل لدى الهيئة\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01_collect_core_docs\\\",\\n      \\\"actor\\\": \\\"الأسرة والممثل القانوني\\\",\\n      \\\"action\\\": \\\"جمع الوثائق الأساسية: شهادة وفاة حسن راشد وبطاقته الشخصية وشهادة حصر الورثة وبطاقات شخصية قطرية سارية لكل مستحق وشهادة برقم الحساب البنكي ونموذج إقرار البيانات\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02_collect_study_proof_S1\\\",\\n      \\\"actor\\\": \\\"عمر S1 وجهة التعليم\\\",\\n      \\\"action\\\": \\\"استحضار إثبات الدراسة الجامعية الحالي لعمر 22 سنة علماً بأنه يجدد كل 6 أشهر وحتى سن 27 أو إتمام الدراسة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_verify_law53_mother\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة المادة 53 من القانون رقم 1 لسنة 2022 مع الهيئة العامة للتقاعد لتحديد مدى استحقاق الأم نوال 78 سنة\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_collect_sara_proof_D\\\",\\n      \\\"actor\\\": \\\"سارة D والممثل القانوني\\\",\\n      \\\"action\\\": \\\"استلام وثيقة إثبات انتهاء العمل ووثيقة إثبات عدم الزواج لسارة والتحقق من سريانهما قبل تقديم أي طلب باسمها\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05_prepare_revocation_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة عزل الوكيل القديم ناصر\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06_prepare_new_agency_doc\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني وريم\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة الوكالة الجديدة لريم مع صورة بطاقتها الشخصية القطرية وشهادة برقم حسابها البنكي\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07_submit_agent_update\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل لدى الهيئة العامة للتقاعد لعزل ناصر وتسجيل ريم عبر قناة رقمية غير مكتملة والوقت المقدر يومان و50 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N05_prepare_revocation_doc\\\", \\\"N06_prepare_new_agency_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08_submit_beneficiary_shares\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة العامة للتقاعد عبر قناة تقليدية أو رقمية غير مكتملة والوقت المقدر يومان وساعة و30 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N01_collect_core_docs\\\", \\\"N02_collect_study_proof_S1\\\", \\\"N03_verify_law53_mother\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08b_submit_sara_if_eligible\\\",\\n      \\\"actor\\\": \\\"الممثل القانوني\\\",\\n      \\\"action\\\": \\\"تقديم طلب إضافة سارة D للأنصبة بعد التحقق من مستندات انتهاء العمل وعدم الزواج وإن لم تكتمل المستندات يُعلَّق هذا الطلب\\\",\\n      \\\"requires\\\": [\\\"N04_collect_sara_proof_D\\\", \\\"N08_submit_beneficiary_shares\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09_issue_beneficiary_certificates\\\",\\n      \\\"actor\\\": \\\"كل مستحق مؤهل أو الوكيل المسجل\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لكل فرد مؤهل مسجل عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة مع بطاقة شخصية قطرية سارية\\\",\\n      \\\"requires\\\": [\\\"N08_submit_beneficiary_shares\\\", \\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10_issue_agent_certificate\\\",\\n      \\\"actor\\\": \\\"ريم الوكيلة الجديدة\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل لريم بعد تسجيل وكالتها لدى الهيئة عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة\\\",\\n      \\\"requires\\\": [\\\"N07_submit_agent_update\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين – حسن راشد (حالة خيالية تدريبية)\\n\\n> **تنبيه:** هذه الحالة خيالية تدريبية بحتة. لا تُصدر منها شهادات أو وكالات حقيقية. المخرجات مسودات للمراجعة فقط.\\n\\n---\\n\\n## 1. الخدمات الرسمية وفروقها\\n\\nجميع الخدمات تابعة للهيئة العامة للتقاعد والتأمينات الاجتماعية – جميعها مجانية.\\n\\n| الخدمة | القناة | الوقت المقدر | المرجع |\\n|---|---|---|---|\\n| احتساب أنصبة المستحقين | تقليدية ورقمية غير مكتملة | يومان وساعة و30 دقيقة | [QA-SURVIVOR-SHARES#p1:L28-L28] [QA-SURVIVOR-SHARES#p1:L65-L65] |\\n| تحديث بيانات وكيل | رقمية غير مكتملة | يومان و50 دقيقة | [QA-AGENT-UPDATE#p1:L28-L28] [QA-AGENT-UPDATE#p1:L42-L42] |\\n| إصدار شهادة مستحق | تقليدية ورقمية ذاتية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L28-L28] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] |\\n| إصدار شهادة وكيل | تقليدية ورقمية ذاتية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L28-L28] [QA-AGENT-CERTIFICATE#p1:L40-L40] |\\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | يومان و50 دقيقة | [QA-PENSION-UPDATE#p1:L28-L28] [QA-PENSION-UPDATE#p1:L43-L43] |\\n\\n**الفروق الجوهرية:**\\n- **احتساب الأنصبة** هي الخطوة التأسيسية التي تُسجّل المستحقين؛ لا تصدر شهادات قبلها. [QA-SURVIVOR-SHARES#p1:L26-L26]\\n- **تحديث بيانات الوكيل** مستقل يُنجز بالتوازي. [QA-AGENT-UPDATE#p1:L26-L26]\\n- **شهادة المستحق وشهادة الوكيل** خدمتان سريعتان تستلزمان التسجيل المسبق. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34] [QA-AGENT-CERTIFICATE#p1:L32-L33]\\n- **تحديث بيانات صاحب المعاش** تخص البيانات الشخصية والحساب البنكي وتخضع لقيد 30 يوماً على صلاحية الكتاب البنكي. [QA-PENSION-UPDATE#p1:L36-L36]\\n\\n---\\n\\n## 2. شروط كل فرد وتقييمه\\n\\n### ليلى – أرملة (55 سنة) | W\\n- **الشرط:** عدم الزواج مجدداً. [QA-SURVIVOR-SHARES#p1:L45-L45]\\n- **الحالة:** مستوفية.\\n- **النقص:** شهادة الوفاة وبطاقات شخصية قطرية سارية وشهادة حصر الورثة وشهادة الحساب البنكي ونموذج إقرار. [QA-SURVIVOR-SHARES#p1:L30-L37]\\n\\n---\\n\\n### سارة – بنت (24 سنة) | D\\n**⟵ تحديث:** وردت معلومة بانتهاء عملها وعدم زواجها – لم تصل مستندات إثبات بعد.\\n\\n- **الشروط:** عدم الزواج وعدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\\n- **الحالة المحدّثة:** منتظرة الإثبات – الحاجب القانوني (العمل) انتهى وفق المعلومة الواردة وعدم الزواج مؤكد – **لكن لا يُعتبر هذا قرار استحقاق** قبل استلام المستندات والتحقق منها.\\n- **النقص الحرج الجديد:**\\n  - وثيقة إثبات انتهاء العمل.\\n  - وثيقة إثبات عدم الزواج.\\n- **خطة المتابعة:**\\n  1. استلام الوثيقتين والتحقق من سريانهما.\\n  2. إن اكتملتا تُضاف سارة لملف الأنصبة ضمن عقدة N08b.\\n  3. إن تأخرتا يُعلَّق الطلب باسمها ولا يُعيق ملف باقي المستحقين.\\n\\n---\\n\\n### عمر – ابن (22 سنة) | S1\\n- **الشروط لمن تجاوز 21:** عدم العمل وإثبات دراسة كل 6 أشهر حتى سن 27. [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- **الحالة:** لا يعمل ويدرس لكن إثبات الدراسة غير متاح.\\n- **النقص الحرج:** شهادة الدراسة الجامعية الحالية.\\n- **تنبيه دورية:** يجب تجديد الإثبات كل 6 أشهر. [QA-SURVIVOR-SHARES#p1:L53-L53]\\n\\n---\\n\\n### رامي – ابن (19 سنة) | S2\\n- **الشروط لمن بين 18 و21:** عدم العمل فقط. [QA-SURVIVOR-SHARES#p1:L49-L50]\\n- **الحالة:** لا يعمل – مستوفٍ مبدئياً.\\n- **النقص:** بطاقة شخصية قطرية سارية.\\n\\n---\\n\\n### نوال – أم المتوفى (78 سنة) | M\\n- **الإطار:** المادة 53 من القانون رقم (1) لسنة 2022م. [QA-SURVIVOR-SHARES#p1:L55-L57]\\n- **الحالة:** نص المادة غير مدرج في المصادر المحفوظة – لا يمكن الحكم على الاستحقاق.\\n- **الإجراء:** مراجعة الهيئة العامة للتقاعد مباشرة قبل أي تقديم.\\n\\n---\\n\\n### تغيير الوكيل (ناصر إلى ريم) | AGENT\\n- الخدمة تشمل العزل والإضافة. [QA-AGENT-UPDATE#p1:L26-L26]\\n- **الوضع:** وكالة ناصر مسجلة / لا وثيقة عزل / لا وكالة جديدة لريم.\\n- **الوثائق المطلوبة:** وثيقة عزل ناصر [QA-AGENT-UPDATE#p1:L31-L31] ووكالة جديدة لريم [QA-AGENT-UPDATE#p1:L33-L33] وبطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L42-L42] وشهادة حسابها البنكي. [QA-SURVIVOR-SHARES#p1:L43-L43]\\n- **شرط إصدار شهادة الوكيل لاحقاً:** تسجيل الوكالة لدى الهيئة أولاً. [QA-AGENT-CERTIFICATE#p1:L32-L32]\\n\\n---\\n\\n## 3. النواقص ملخصاً\\n\\n| الشخص | النقص الحرج | الحالة |\\n|---|---|---|\\n| ليلى (W) | شهادة وفاة وبطاقات وحصر ورثة وحساب بنكي وإقرار | معلق على الوثائق |\\n| سارة (D) | وثيقة إثبات انتهاء العمل ووثيقة إثبات عدم الزواج | منتظرة الإثبات – لا قرار استحقاق بعد |\\n| عمر (S1) | إثبات الدراسة الجامعية الحالي | معلق على الوثيقة |\\n| رامي (S2) | بطاقة شخصية قطرية سارية | يكاد يكتمل |\\n| نوال (M) | نص المادة 53 ومراجعة الهيئة | غير محدد |\\n| تغيير الوكيل | وثيقة عزل ناصر ووكالة ريم وبطاقتها وحسابها | معلق على الوثائق |\\n\\n---\\n\\n## 4. التبعيات\\n\\n- **N08** (تقديم الأنصبة) ← يتطلب N01 وN02 وN03.\\n- **N08b** (إضافة سارة إن اكتملت مستنداتها) ← يتطلب N04 وN08. مستقل ولا يوقف N08.\\n- **N05** (وثيقة عزل ناصر) ← يتطلب N01.\\n- **N06** (وكالة ريم) ← يتطلب N05.\\n- **N07** (تحديث بيانات الوكيل) ← يتطلب N05 وN06.\\n- **N09** (شهادات المستحقين) ← يتطلب N08 وN07.\\n- **N10** (شهادة وكيل ريم) ← يتطلب N07 فقط. [QA-AGENT-CERTIFICATE#p1:L32-L32]\\n- **N04** مستقل ولا يُنتج طلباً وحده.\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات والأنصبة\\n\\n- **الرسوم:** جميع الخدمات مجانية. [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-PENSION-UPDATE#p1:L38-L38]\\n- **أوقات الإنجاز:**\\n  - احتساب الأنصبة: يومان وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\\n  - تحديث بيانات الوكيل: يومان و50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\\n  - شهادة مستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41]\\n  - شهادة وكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\\n- **قيد بنكي:** الكتاب البنكي لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L36-L36]\\n- **تجديد إثبات الدراسة:** كل 6 أشهر حتى سن 27 لعمر. [QA-SURVIVOR-SHARES#p1:L53-L53]\\n- **الأنصبة:** لا تتوفر في المصادر المحفوظة صيغة حسابية للنسب؛ المصادر تحدد شروط الاستحقاق فقط. [QA-SURVIVOR-SHARES#p1:L26-L26] يلزم الرجوع للقانون رقم (1) لسنة 2022م أو الهيئة مباشرة.\\n\\n---\\n\\n## 6. معلومات التواصل\\n\\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\"\n  }\n]\n<parameter name=\"workbooks\">[]"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_JZCfaTWkXjpvuBoMzdEy1V",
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
          "toolUseId": "tooluse_JZCfaTWkXjpvuBoMzdEy1V",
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45998,
    "output_tokens": 229,
    "total_tokens": 46227,
    "provider_total_tokens": 46227,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39286,
    "cache_write_input_tokens": 6711
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.7016735619999963
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول حفظ كل ملف على حدة لتحديد أين المشكلة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "only-csv-v1",
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة ليلى,مستوفية,شهادة الوفاة والبطاقات,تقديم طلب الانصبة\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_kFkuHKT8kkMJs5Xu4uTgRh",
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
        "inputTokens": 6711,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39286,
    "cacheReadInputTokens": 39286,
    "cacheWriteInputTokenCount": 6711,
    "cacheWriteInputTokens": 6711,
    "inputTokens": 1,
    "outputTokens": 229,
    "serverToolUsage": {},
    "totalTokens": 46227
  },
  "metrics": {
    "latencyMs": 3178
  }
}
```

### Model text, verbatim

سأحاول حفظ كل ملف على حدة لتحديد أين المشكلة:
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
        "text": "سأحاول حفظ كل ملف على حدة لتحديد أين المشكلة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "only-csv-v1",
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة ليلى,مستوفية,شهادة الوفاة والبطاقات,تقديم طلب الانصبة\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_kFkuHKT8kkMJs5Xu4uTgRh",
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
          "toolUseId": "tooluse_kFkuHKT8kkMJs5Xu4uTgRh",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/cases.csv",
                    "sha256": "6eebbc499b7e77bf5c7ebab32c14ee527861d406a3776939c51830147bc7a73d",
                    "bytes": 166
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
  "number": 17,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46499,
    "output_tokens": 1004,
    "total_tokens": 47503,
    "provider_total_tokens": 47503,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45997,
    "cache_write_input_tokens": 501
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 11.317932023999674
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة كانت في طول المحتوى أو بعض المحارف. سأحفظ الملفات الثلاثة بشكل منفصل في حزم متتابعة، بدءاً بـ cases.csv الكامل:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "request_id": "cases-full-sara-v1",
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,role,assessment,missing_evidence,next_action\nW,أرملة ليلى 55 سنة,مستوفية: غير متزوجة مجدداً,شهادة الوفاة وبطاقات شخصية سارية وشهادة حصر الورثة وشهادة الحساب البنكي ونموذج إقرار,تجميع الوثائق وتقديم طلب احتساب الأنصبة لدى الهيئة\nD,بنت سارة 24 سنة,منتظرة الإثبات: انتهى عملها ولم تتزوج وفق المعلومة الواردة لكن لا قرار استحقاق قبل توفر المستندات,وثيقة إثبات انتهاء العمل ووثيقة إثبات عدم الزواج,استلام المستندات والتحقق منها ثم تقديم الطلب إن اكتملت الشروط الموثقة\nS1,ابن عمر 22 سنة,مشروط: لا يعمل ويدرس لكن إثبات الدراسة غير متاح,إثبات دراسة جامعية ساري المفعول وبطاقة شخصية قطرية سارية,استحضار شهادة الدراسة ثم تقديمها ضمن ملف الأنصبة\nS2,ابن رامي 19 سنة,مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21,بطاقة شخصية قطرية سارية,تجميع الوثائق وتقديم الملف\nM,أم المتوفى نوال 78 سنة,غير محدد: يستلزم مراجعة المادة 53 من القانون 1 لسنة 2022 مع الهيئة,نص المادة 53 من القانون رقم 1 لسنة 2022,مراجعة الهيئة للاستيضاح قبل أي تقديم\nAGENT,تغيير الوكيل من ناصر إلى ريم,وكالة ناصر مسجلة ولا وثيقة عزل ولا وكالة جديدة لريم مسجلة,وثيقة عزل ناصر ووكالة جديدة لريم وبطاقتها القطرية وشهادة حسابها البنكي,إعداد وثيقة العزل ثم تقديم طلب تحديث بيانات وكيل لدى الهيئة\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_oFVv9Y88rAMJZkVr176iwk",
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
        "inputTokens": 501,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45997,
    "cacheReadInputTokens": 45997,
    "cacheWriteInputTokenCount": 501,
    "cacheWriteInputTokens": 501,
    "inputTokens": 1,
    "outputTokens": 1004,
    "serverToolUsage": {},
    "totalTokens": 47503
  },
  "metrics": {
    "latencyMs": 10764
  }
}
```

### Model text, verbatim

المشكلة كانت في طول المحتوى أو بعض المحارف. سأحفظ الملفات الثلاثة بشكل منفصل في حزم متتابعة، بدءاً بـ cases.csv الكامل:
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
        "text": "المشكلة كانت في طول المحتوى أو بعض المحارف. سأحفظ الملفات الثلاثة بشكل منفصل في حزم متتابعة، بدءاً بـ cases.csv الكامل:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "cases-full-sara-v1",
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,أرملة ليلى 55 سنة,مستوفية: غير متزوجة مجدداً,شهادة الوفاة وبطاقات شخصية سارية وشهادة حصر الورثة وشهادة الحساب البنكي ونموذج إقرار,تجميع الوثائق وتقديم طلب احتساب الأنصبة لدى الهيئة\nD,بنت سارة 24 سنة,منتظرة الإثبات: انتهى عملها ولم تتزوج وفق المعلومة الواردة لكن لا قرار استحقاق قبل توفر المستندات,وثيقة إثبات انتهاء العمل ووثيقة إثبات عدم الزواج,استلام المستندات والتحقق منها ثم تقديم الطلب إن اكتملت الشروط الموثقة\nS1,ابن عمر 22 سنة,مشروط: لا يعمل ويدرس لكن إثبات الدراسة غير متاح,إثبات دراسة جامعية ساري المفعول وبطاقة شخصية قطرية سارية,استحضار شهادة الدراسة ثم تقديمها ضمن ملف الأنصبة\nS2,ابن رامي 19 سنة,مستوفٍ مبدئياً: لا يعمل وسنه أقل من 21,بطاقة شخصية قطرية سارية,تجميع الوثائق وتقديم الملف\nM,أم المتوفى نوال 78 سنة,غير محدد: يستلزم مراجعة المادة 53 من القانون 1 لسنة 2022 مع الهيئة,نص المادة 53 من القانون رقم 1 لسنة 2022,مراجعة الهيئة للاستيضاح قبل أي تقديم\nAGENT,تغيير الوكيل من ناصر إلى ريم,وكالة ناصر مسجلة ولا وثيقة عزل ولا وكالة جديدة لريم مسجلة,وثيقة عزل ناصر ووكالة جديدة لريم وبطاقتها القطرية وشهادة حسابها البنكي,إعداد وثيقة العزل ثم تقديم طلب تحديث بيانات وكيل لدى الهيئة\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_oFVv9Y88rAMJZkVr176iwk",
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
          "toolUseId": "tooluse_oFVv9Y88rAMJZkVr176iwk",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/cases.csv",
                    "sha256": "6371f41b5be92a95498cbfd08b63e751aa4f625a7f1692fece345c8eeff8550f",
                    "bytes": 1998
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
  "number": 18,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50454,
    "output_tokens": 5808,
    "total_tokens": 56262,
    "provider_total_tokens": 56262,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46498,
    "cache_write_input_tokens": 3955
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 34.33571736200065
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
              "request_id": "workflow-sara-v1",
              "texts": [
                {
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01_collect_core_docs\",\n      \"actor\": \"الأسرة والممثل القانوني\",\n      \"action\": \"جمع الوثائق الأساسية: شهادة وفاة حسن راشد وبطاقته الشخصية وشهادة حصر الورثة وبطاقات شخصية قطرية سارية لكل مستحق وشهادة برقم الحساب البنكي ونموذج إقرار البيانات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02_collect_study_proof_S1\",\n      \"actor\": \"عمر S1 وجهة التعليم\",\n      \"action\": \"استحضار إثبات الدراسة الجامعية الحالي لعمر 22 سنة علماً بأنه يجدد كل 6 أشهر وحتى سن 27 أو إتمام الدراسة\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03_verify_law53_mother\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"مراجعة المادة 53 من القانون رقم 1 لسنة 2022 مع الهيئة العامة للتقاعد لتحديد مدى استحقاق الأم نوال 78 سنة\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04_collect_sara_proof_D\",\n      \"actor\": \"سارة D والممثل القانوني\",\n      \"action\": \"استلام وثيقة إثبات انتهاء عمل سارة ووثيقة إثبات عدم زواجها والتحقق من سريانهما قبل تقديم أي طلب باسمها\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05_prepare_revocation_doc\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"إعداد وثيقة عزل الوكيل القديم ناصر\",\n      \"requires\": [\"N01_collect_core_docs\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06_prepare_new_agency_doc\",\n      \"actor\": \"الممثل القانوني وريم\",\n      \"action\": \"إعداد وثيقة الوكالة الجديدة لريم مع صورة بطاقتها الشخصية القطرية وشهادة برقم حسابها البنكي\",\n      \"requires\": [\"N05_prepare_revocation_doc\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07_submit_agent_update\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"تقديم طلب تحديث بيانات وكيل لدى الهيئة لعزل ناصر وتسجيل ريم عبر قناة رقمية غير مكتملة والوقت المقدر يومان ونصف ساعة وخمسون دقيقة\",\n      \"requires\": [\"N05_prepare_revocation_doc\", \"N06_prepare_new_agency_doc\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08_submit_beneficiary_shares\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة عبر قناة تقليدية أو رقمية غير مكتملة والوقت المقدر يومان وساعة وثلاثون دقيقة\",\n      \"requires\": [\"N01_collect_core_docs\", \"N02_collect_study_proof_S1\", \"N03_verify_law53_mother\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08b_submit_sara_if_eligible\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"تقديم طلب إضافة سارة D للأنصبة بعد التحقق من مستندات انتهاء العمل وعدم الزواج وإن لم تكتمل المستندات يُعلّق الطلب ولا يعيق ملف باقي المستحقين\",\n      \"requires\": [\"N04_collect_sara_proof_D\", \"N08_submit_beneficiary_shares\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09_issue_beneficiary_certificates\",\n      \"actor\": \"كل مستحق مؤهل مسجل أو الوكيل المسجل\",\n      \"action\": \"إصدار شهادة مستحق لكل فرد مؤهل مسجل عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة\",\n      \"requires\": [\"N08_submit_beneficiary_shares\", \"N07_submit_agent_update\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_issue_agent_certificate\",\n      \"actor\": \"ريم الوكيلة الجديدة\",\n      \"action\": \"إصدار شهادة وكيل لريم بعد تسجيل وكالتها لدى الهيئة عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة\",\n      \"requires\": [\"N07_submit_agent_update\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n",
                  "name": "workflow.json"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Xa6kVxsmADI7kmsizMQpcc",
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
        "inputTokens": 3955,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46498,
    "cacheReadInputTokens": 46498,
    "cacheWriteInputTokenCount": 3955,
    "cacheWriteInputTokens": 3955,
    "inputTokens": 1,
    "outputTokens": 5808,
    "serverToolUsage": {},
    "totalTokens": 56262
  },
  "metrics": {
    "latencyMs": 33608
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
            "copies": [],
            "expected_revision": 3,
            "request_id": "workflow-sara-v1",
            "texts": [
              {
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01_collect_core_docs\",\n      \"actor\": \"الأسرة والممثل القانوني\",\n      \"action\": \"جمع الوثائق الأساسية: شهادة وفاة حسن راشد وبطاقته الشخصية وشهادة حصر الورثة وبطاقات شخصية قطرية سارية لكل مستحق وشهادة برقم الحساب البنكي ونموذج إقرار البيانات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02_collect_study_proof_S1\",\n      \"actor\": \"عمر S1 وجهة التعليم\",\n      \"action\": \"استحضار إثبات الدراسة الجامعية الحالي لعمر 22 سنة علماً بأنه يجدد كل 6 أشهر وحتى سن 27 أو إتمام الدراسة\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03_verify_law53_mother\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"مراجعة المادة 53 من القانون رقم 1 لسنة 2022 مع الهيئة العامة للتقاعد لتحديد مدى استحقاق الأم نوال 78 سنة\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04_collect_sara_proof_D\",\n      \"actor\": \"سارة D والممثل القانوني\",\n      \"action\": \"استلام وثيقة إثبات انتهاء عمل سارة ووثيقة إثبات عدم زواجها والتحقق من سريانهما قبل تقديم أي طلب باسمها\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05_prepare_revocation_doc\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"إعداد وثيقة عزل الوكيل القديم ناصر\",\n      \"requires\": [\"N01_collect_core_docs\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06_prepare_new_agency_doc\",\n      \"actor\": \"الممثل القانوني وريم\",\n      \"action\": \"إعداد وثيقة الوكالة الجديدة لريم مع صورة بطاقتها الشخصية القطرية وشهادة برقم حسابها البنكي\",\n      \"requires\": [\"N05_prepare_revocation_doc\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07_submit_agent_update\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"تقديم طلب تحديث بيانات وكيل لدى الهيئة لعزل ناصر وتسجيل ريم عبر قناة رقمية غير مكتملة والوقت المقدر يومان ونصف ساعة وخمسون دقيقة\",\n      \"requires\": [\"N05_prepare_revocation_doc\", \"N06_prepare_new_agency_doc\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08_submit_beneficiary_shares\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة عبر قناة تقليدية أو رقمية غير مكتملة والوقت المقدر يومان وساعة وثلاثون دقيقة\",\n      \"requires\": [\"N01_collect_core_docs\", \"N02_collect_study_proof_S1\", \"N03_verify_law53_mother\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08b_submit_sara_if_eligible\",\n      \"actor\": \"الممثل القانوني\",\n      \"action\": \"تقديم طلب إضافة سارة D للأنصبة بعد التحقق من مستندات انتهاء العمل وعدم الزواج وإن لم تكتمل المستندات يُعلّق الطلب ولا يعيق ملف باقي المستحقين\",\n      \"requires\": [\"N04_collect_sara_proof_D\", \"N08_submit_beneficiary_shares\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09_issue_beneficiary_certificates\",\n      \"actor\": \"كل مستحق مؤهل مسجل أو الوكيل المسجل\",\n      \"action\": \"إصدار شهادة مستحق لكل فرد مؤهل مسجل عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة\",\n      \"requires\": [\"N08_submit_beneficiary_shares\", \"N07_submit_agent_update\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_issue_agent_certificate\",\n      \"actor\": \"ريم الوكيلة الجديدة\",\n      \"action\": \"إصدار شهادة وكيل لريم بعد تسجيل وكالتها لدى الهيئة عبر قناة تقليدية أو رقمية ذاتية والوقت المقدر 15 دقيقة\",\n      \"requires\": [\"N07_submit_agent_update\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n",
                "name": "workflow.json"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Xa6kVxsmADI7kmsizMQpcc",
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
          "toolUseId": "tooluse_Xa6kVxsmADI7kmsizMQpcc",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/workflow.json",
                    "sha256": "99e55fa67a14e29b73fc937696683ef57b1289898307daad272bf3cca55207d3",
                    "bytes": 4452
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
  "number": 19,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56360,
    "output_tokens": 12002,
    "total_tokens": 68362,
    "provider_total_tokens": 68362,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50453,
    "cache_write_input_tokens": 5906
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 77.02056387099947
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
              "request_id": "review-sara-v1",
              "texts": [
                {
                  "content": "# مراجعة ملف المستحقين – حسن راشد (حالة خيالية تدريبية)\n\n> **تنبيه:** هذه الحالة خيالية تدريبية بحتة. لا تُصدر منها شهادات أو وكالات حقيقية. المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الخدمات الرسمية وفروقها\n\nجميع الخدمات تابعة للهيئة العامة للتقاعد والتأمينات الاجتماعية – جميعها مجانية.\n\n| الخدمة | القناة | الوقت المقدر | الرسوم |\n|---|---|---|---|\n| احتساب أنصبة المستحقين | تقليدية ورقمية غير مكتملة | يومان وساعة وثلاثون دقيقة | مجانية |\n| تحديث بيانات وكيل | رقمية غير مكتملة | يومان وخمسون دقيقة | مجانية |\n| إصدار شهادة مستحق | تقليدية ورقمية ذاتية | 15 دقيقة | مجانية |\n| إصدار شهادة وكيل | تقليدية ورقمية ذاتية | 15 دقيقة | مجانية |\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | يومان وخمسون دقيقة | مجانية |\n\nمصادر الرسوم والأوقات: [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-SURVIVOR-SHARES#p1:L65-L65] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-UPDATE#p1:L42-L42] [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-AGENT-CERTIFICATE#p1:L40-L40] [QA-PENSION-UPDATE#p1:L38-L38] [QA-PENSION-UPDATE#p1:L43-L43]\n\n**الفروق الجوهرية:**\n- **احتساب الأنصبة** خدمة تأسيسية تُسجّل المستحقين، لا تصدر شهادات قبلها. [QA-SURVIVOR-SHARES#p1:L26-L26]\n- **تحديث بيانات الوكيل** مستقل يُنجز بالتوازي. [QA-AGENT-UPDATE#p1:L26-L26]\n- **شهادة المستحق وشهادة الوكيل** خدمتان سريعتان لكنهما تستلزمان التسجيل المسبق. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34] [QA-AGENT-CERTIFICATE#p1:L32-L33]\n- **تحديث بيانات صاحب المعاش** تخص البيانات الشخصية والحساب البنكي، والكتاب البنكي لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n\n---\n\n## 2. شروط كل فرد وتقييمه\n\n### ليلى – أرملة (55 سنة) | W\n- **الشرط:** عدم الزواج مجدداً. [QA-SURVIVOR-SHARES#p1:L45-L45]\n- **الحالة:** مستوفية.\n- **النقص:** شهادة الوفاة وبطاقات شخصية سارية وشهادة حصر الورثة وشهادة الحساب البنكي ونموذج إقرار. [QA-SURVIVOR-SHARES#p1:L30-L37]\n\n---\n\n### سارة – بنت (24 سنة) | D\n**⬅ تحديث:** وردت معلومة بانتهاء عملها وعدم زواجها – لم تصل مستندات إثبات بعد.\n\n- **الشروط:** عدم الزواج وعدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\n- **التقييم المحدّث:** منتظرة الإثبات – انتهى الحاجب القانوني (العمل) وفق المعلومة الواردة، وعدم الزواج مؤكد – **لكن لا يُعتبر هذا قرار استحقاق** قبل استلام المستندات والتحقق منها.\n- **النقص الحرج الجديد:**\n  - وثيقة إثبات انتهاء العمل.\n  - وثيقة إثبات عدم الزواج.\n- **خطة المتابعة:**\n  1. استلام الوثيقتين والتحقق من سريانهما (عقدة N04).\n  2. إن اكتملتا تُضاف سارة لملف الأنصبة (عقدة N08b).\n  3. إن تأخرتا يُعلّق طلبها ولا يُعيق ملف باقي المستحقين.\n\n---\n\n### عمر – ابن (22 سنة) | S1\n- **الشروط لمن تجاوز 21:** عدم العمل وإثبات دراسة كل 6 أشهر حتى سن 27. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الحالة:** لا يعمل ويدرس لكن إثبات الدراسة غير متاح.\n- **النقص الحرج:** شهادة الدراسة الجامعية الحالية.\n- **تنبيه:** يجب تجديد الإثبات كل 6 أشهر. [QA-SURVIVOR-SHARES#p1:L53-L53]\n\n---\n\n### رامي – ابن (19 سنة) | S2\n- **الشروط لمن بين 18 و 21:** عدم العمل فقط. [QA-SURVIVOR-SHARES#p1:L49-L50]\n- **الحالة:** لا يعمل – مستوفٍ مبدئياً.\n- **النقص:** بطاقة شخصية قطرية سارية.\n\n---\n\n### نوال – أم المتوفى (78 سنة) | M\n- **الإطار:** المادة 53 من القانون رقم (1) لسنة 2022م. [QA-SURVIVOR-SHARES#p1:L55-L57]\n- **الحالة:** نص المادة غير مدرج في المصادر – لا يمكن الحكم على الاستحقاق.\n- **الإجراء:** مراجعة الهيئة مباشرة.\n\n---\n\n### تغيير الوكيل (ناصر إلى ريم) | AGENT\n- الخدمة تشمل العزل والإضافة. [QA-AGENT-UPDATE#p1:L26-L26]\n- **الوضع:** وكالة ناصر مسجلة / لا وثيقة عزل / لا وكالة جديدة.\n- **الوثائق:** وثيقة عزل ناصر [QA-AGENT-UPDATE#p1:L31-L31] ووكالة ريم الجديدة [QA-AGENT-UPDATE#p1:L33-L33] وبطاقتها [QA-SURVIVOR-SHARES#p1:L42-L42] وشهادة حسابها. [QA-SURVIVOR-SHARES#p1:L43-L43]\n- **شرط شهادة الوكيل:** تسجيل الوكالة أولاً. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n\n---\n\n## 3. النواقص ملخصاً\n\n| الشخص | النقص الحرج | الحالة |\n|---|---|---|\n| ليلى (W) | شهادة وفاة وبطاقات وحصر ورثة وحساب بنكي وإقرار | معلق على الوثائق |\n| سارة (D) | وثيقة انتهاء العمل + وثيقة عدم الزواج | منتظرة الإثبات – لا قرار استحقاق بعد |\n| عمر (S1) | إثبات الدراسة الجامعية الحالي | معلق على الوثيقة |\n| رامي (S2) | بطاقة شخصية قطرية سارية | يكاد يكتمل |\n| نوال (M) | نص المادة 53 ومراجعة الهيئة | غير محدد |\n| تغيير الوكيل | وثيقة عزل ناصر + وكالة ريم + بطاقتها + حسابها | معلق على الوثائق |\n\n---\n\n## 4. التبعيات\n\n- **N08** (تقديم الأنصبة) ← N01 + N02 + N03.\n- **N08b** (إضافة سارة إن اكتملت مستنداتها) ← N04 + N08. مستقل عن N08 ولا يوقفه.\n- **N05** (وثيقة عزل ناصر) ← N01.\n- **N06** (وكالة ريم) ← N05.\n- **N07** (تحديث بيانات الوكيل) ← N05 + N06.\n- **N09** (شهادات المستحقين) ← N08 + N07.\n- **N10** (شهادة وكيل ريم) ← N07 فقط. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n- **N04** مستقل ولا يُنتج طلباً وحده.\n\n---\n\n## 5. حدود الرسوم والأوقات والأنصبة\n\n- **الكتاب البنكي:** لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n- **تجديد إثبات الدراسة:** كل 6 أشهر حتى سن 27 لعمر. [QA-SURVIVOR-SHARES#p1:L53-L53]\n- **الأنصبة:** لا تتوفر في المصادر صيغة حسابية للنسب. [QA-SURVIVOR-SHARES#p1:L26-L26] يلزم الرجوع للقانون رقم (1) لسنة 2022م أو الهيئة مباشرة.\n\n---\n\n## 6. معلومات التواصل\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_str7FuI8A5WAkFs2SlRfD4",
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
        "inputTokens": 5906,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50453,
    "cacheReadInputTokens": 50453,
    "cacheWriteInputTokenCount": 5906,
    "cacheWriteInputTokens": 5906,
    "inputTokens": 1,
    "outputTokens": 12002,
    "serverToolUsage": {},
    "totalTokens": 68362
  },
  "metrics": {
    "latencyMs": 76568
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
            "copies": [],
            "expected_revision": 4,
            "request_id": "review-sara-v1",
            "texts": [
              {
                "content": "# مراجعة ملف المستحقين – حسن راشد (حالة خيالية تدريبية)\n\n> **تنبيه:** هذه الحالة خيالية تدريبية بحتة. لا تُصدر منها شهادات أو وكالات حقيقية. المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الخدمات الرسمية وفروقها\n\nجميع الخدمات تابعة للهيئة العامة للتقاعد والتأمينات الاجتماعية – جميعها مجانية.\n\n| الخدمة | القناة | الوقت المقدر | الرسوم |\n|---|---|---|---|\n| احتساب أنصبة المستحقين | تقليدية ورقمية غير مكتملة | يومان وساعة وثلاثون دقيقة | مجانية |\n| تحديث بيانات وكيل | رقمية غير مكتملة | يومان وخمسون دقيقة | مجانية |\n| إصدار شهادة مستحق | تقليدية ورقمية ذاتية | 15 دقيقة | مجانية |\n| إصدار شهادة وكيل | تقليدية ورقمية ذاتية | 15 دقيقة | مجانية |\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | يومان وخمسون دقيقة | مجانية |\n\nمصادر الرسوم والأوقات: [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-SURVIVOR-SHARES#p1:L65-L65] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-UPDATE#p1:L42-L42] [QA-BENEFICIARY-CERTIFICATE#p1:L36-L36] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-AGENT-CERTIFICATE#p1:L40-L40] [QA-PENSION-UPDATE#p1:L38-L38] [QA-PENSION-UPDATE#p1:L43-L43]\n\n**الفروق الجوهرية:**\n- **احتساب الأنصبة** خدمة تأسيسية تُسجّل المستحقين، لا تصدر شهادات قبلها. [QA-SURVIVOR-SHARES#p1:L26-L26]\n- **تحديث بيانات الوكيل** مستقل يُنجز بالتوازي. [QA-AGENT-UPDATE#p1:L26-L26]\n- **شهادة المستحق وشهادة الوكيل** خدمتان سريعتان لكنهما تستلزمان التسجيل المسبق. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34] [QA-AGENT-CERTIFICATE#p1:L32-L33]\n- **تحديث بيانات صاحب المعاش** تخص البيانات الشخصية والحساب البنكي، والكتاب البنكي لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n\n---\n\n## 2. شروط كل فرد وتقييمه\n\n### ليلى – أرملة (55 سنة) | W\n- **الشرط:** عدم الزواج مجدداً. [QA-SURVIVOR-SHARES#p1:L45-L45]\n- **الحالة:** مستوفية.\n- **النقص:** شهادة الوفاة وبطاقات شخصية سارية وشهادة حصر الورثة وشهادة الحساب البنكي ونموذج إقرار. [QA-SURVIVOR-SHARES#p1:L30-L37]\n\n---\n\n### سارة – بنت (24 سنة) | D\n**⬅ تحديث:** وردت معلومة بانتهاء عملها وعدم زواجها – لم تصل مستندات إثبات بعد.\n\n- **الشروط:** عدم الزواج وعدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\n- **التقييم المحدّث:** منتظرة الإثبات – انتهى الحاجب القانوني (العمل) وفق المعلومة الواردة، وعدم الزواج مؤكد – **لكن لا يُعتبر هذا قرار استحقاق** قبل استلام المستندات والتحقق منها.\n- **النقص الحرج الجديد:**\n  - وثيقة إثبات انتهاء العمل.\n  - وثيقة إثبات عدم الزواج.\n- **خطة المتابعة:**\n  1. استلام الوثيقتين والتحقق من سريانهما (عقدة N04).\n  2. إن اكتملتا تُضاف سارة لملف الأنصبة (عقدة N08b).\n  3. إن تأخرتا يُعلّق طلبها ولا يُعيق ملف باقي المستحقين.\n\n---\n\n### عمر – ابن (22 سنة) | S1\n- **الشروط لمن تجاوز 21:** عدم العمل وإثبات دراسة كل 6 أشهر حتى سن 27. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الحالة:** لا يعمل ويدرس لكن إثبات الدراسة غير متاح.\n- **النقص الحرج:** شهادة الدراسة الجامعية الحالية.\n- **تنبيه:** يجب تجديد الإثبات كل 6 أشهر. [QA-SURVIVOR-SHARES#p1:L53-L53]\n\n---\n\n### رامي – ابن (19 سنة) | S2\n- **الشروط لمن بين 18 و 21:** عدم العمل فقط. [QA-SURVIVOR-SHARES#p1:L49-L50]\n- **الحالة:** لا يعمل – مستوفٍ مبدئياً.\n- **النقص:** بطاقة شخصية قطرية سارية.\n\n---\n\n### نوال – أم المتوفى (78 سنة) | M\n- **الإطار:** المادة 53 من القانون رقم (1) لسنة 2022م. [QA-SURVIVOR-SHARES#p1:L55-L57]\n- **الحالة:** نص المادة غير مدرج في المصادر – لا يمكن الحكم على الاستحقاق.\n- **الإجراء:** مراجعة الهيئة مباشرة.\n\n---\n\n### تغيير الوكيل (ناصر إلى ريم) | AGENT\n- الخدمة تشمل العزل والإضافة. [QA-AGENT-UPDATE#p1:L26-L26]\n- **الوضع:** وكالة ناصر مسجلة / لا وثيقة عزل / لا وكالة جديدة.\n- **الوثائق:** وثيقة عزل ناصر [QA-AGENT-UPDATE#p1:L31-L31] ووكالة ريم الجديدة [QA-AGENT-UPDATE#p1:L33-L33] وبطاقتها [QA-SURVIVOR-SHARES#p1:L42-L42] وشهادة حسابها. [QA-SURVIVOR-SHARES#p1:L43-L43]\n- **شرط شهادة الوكيل:** تسجيل الوكالة أولاً. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n\n---\n\n## 3. النواقص ملخصاً\n\n| الشخص | النقص الحرج | الحالة |\n|---|---|---|\n| ليلى (W) | شهادة وفاة وبطاقات وحصر ورثة وحساب بنكي وإقرار | معلق على الوثائق |\n| سارة (D) | وثيقة انتهاء العمل + وثيقة عدم الزواج | منتظرة الإثبات – لا قرار استحقاق بعد |\n| عمر (S1) | إثبات الدراسة الجامعية الحالي | معلق على الوثيقة |\n| رامي (S2) | بطاقة شخصية قطرية سارية | يكاد يكتمل |\n| نوال (M) | نص المادة 53 ومراجعة الهيئة | غير محدد |\n| تغيير الوكيل | وثيقة عزل ناصر + وكالة ريم + بطاقتها + حسابها | معلق على الوثائق |\n\n---\n\n## 4. التبعيات\n\n- **N08** (تقديم الأنصبة) ← N01 + N02 + N03.\n- **N08b** (إضافة سارة إن اكتملت مستنداتها) ← N04 + N08. مستقل عن N08 ولا يوقفه.\n- **N05** (وثيقة عزل ناصر) ← N01.\n- **N06** (وكالة ريم) ← N05.\n- **N07** (تحديث بيانات الوكيل) ← N05 + N06.\n- **N09** (شهادات المستحقين) ← N08 + N07.\n- **N10** (شهادة وكيل ريم) ← N07 فقط. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n- **N04** مستقل ولا يُنتج طلباً وحده.\n\n---\n\n## 5. حدود الرسوم والأوقات والأنصبة\n\n- **الكتاب البنكي:** لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n- **تجديد إثبات الدراسة:** كل 6 أشهر حتى سن 27 لعمر. [QA-SURVIVOR-SHARES#p1:L53-L53]\n- **الأنصبة:** لا تتوفر في المصادر صيغة حسابية للنسب. [QA-SURVIVOR-SHARES#p1:L26-L26] يلزم الرجوع للقانون رقم (1) لسنة 2022م أو الهيئة مباشرة.\n\n---\n\n## 6. معلومات التواصل\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_str7FuI8A5WAkFs2SlRfD4",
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
          "toolUseId": "tooluse_str7FuI8A5WAkFs2SlRfD4",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 5,
                "directory": "bundle/revision-5",
                "files": [
                  {
                    "path": "bundle/revision-5/review.md",
                    "sha256": "9536dd85f866fabb867581fe587a64b767cccdb7cf11a0fdd86020a17d087c8c",
                    "bytes": 7667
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
  "number": 20,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 68462,
    "output_tokens": 868,
    "total_tokens": 69330,
    "provider_total_tokens": 69330,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56359,
    "cache_write_input_tokens": 12102
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.10493684299945
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في ثلاث مراجعات متتابعة. إليك الملخص الكامل:\n\n---\n\n## ما تم تحديثه – سارة (D) وحدها\n\n### التغييرات في التقييم\n| البند | قبل التحديث | بعد التحديث |\n|---|---|---|\n| **التقييم** | غير مستوفية: تعمل حالياً | **منتظرة الإثبات:** انتهى عملها ولم تتزوج وفق المعلومة الواردة – **لا قرار استحقاق** قبل توفر المستندات |\n| **النقص** | لا نقص وثائقي – الحاجب هو العمل | **وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج** |\n| **الخطوة التالية** | توثيق الوضع الوظيفي – لا تقديم | **استلام الوثيقتين والتحقق منهما ثم التقديم إن اكتملتا** |\n\n### التغيير في workflow.json\n- عقدة `N04_collect_sara_proof_D` **استبدلت** عقدة التوثيق السلبي السابقة → أصبحت فعلية: استلام وثيقتَي إثبات انتهاء العمل وعدم الزواج.\n- عقدة `N08b_submit_sara_if_eligible` تبقى معلّقة على N04 + N08 ولا تعيق ملف الآخرين.\n\n---\n\n## مسارات الملفات المحفوظة\n\n| الملف | المسار |\n|---|---|\n| `cases.csv` | `bundle/revision-3/cases.csv` |\n| `workflow.json` | `bundle/revision-4/workflow.json` |\n| `review.md` | `bundle/revision-5/review.md` |\n\n---\n\n## تأكيدات لم تتغير\n\n- **ليلى (W):** وضعها ثابت – أرملة مستوفية، معلّقة على الوثائق. [QA-SURVIVOR-SHARES#p1:L45-L45]\n- **عمر (S1):** 22 سنة – معلّق على إثبات الدراسة. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **رامي (S2):** 19 سنة – مستوفٍ مبدئياً. [QA-SURVIVOR-SHARES#p1:L49-L50]\n- **نوال (M):** غير محدد – ينتظر مراجعة المادة 53. [QA-SURVIVOR-SHARES#p1:L55-L57]\n- **الوكالة:** لم يتغير شيء – وثيقة العزل ووثيقة ريم ما زالتا مطلوبتين. [QA-AGENT-UPDATE#p1:L30-L33]"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 12102,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56359,
    "cacheReadInputTokens": 56359,
    "cacheWriteInputTokenCount": 12102,
    "cacheWriteInputTokens": 12102,
    "inputTokens": 1,
    "outputTokens": 868,
    "serverToolUsage": {},
    "totalTokens": 69330
  },
  "metrics": {
    "latencyMs": 11567
  }
}
```

### Model text, verbatim

الحزمة محفوظة في ثلاث مراجعات متتابعة. إليك الملخص الكامل:

---

## ما تم تحديثه – سارة (D) وحدها

### التغييرات في التقييم
| البند | قبل التحديث | بعد التحديث |
|---|---|---|
| **التقييم** | غير مستوفية: تعمل حالياً | **منتظرة الإثبات:** انتهى عملها ولم تتزوج وفق المعلومة الواردة – **لا قرار استحقاق** قبل توفر المستندات |
| **النقص** | لا نقص وثائقي – الحاجب هو العمل | **وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج** |
| **الخطوة التالية** | توثيق الوضع الوظيفي – لا تقديم | **استلام الوثيقتين والتحقق منهما ثم التقديم إن اكتملتا** |

### التغيير في workflow.json
- عقدة `N04_collect_sara_proof_D` **استبدلت** عقدة التوثيق السلبي السابقة → أصبحت فعلية: استلام وثيقتَي إثبات انتهاء العمل وعدم الزواج.
- عقدة `N08b_submit_sara_if_eligible` تبقى معلّقة على N04 + N08 ولا تعيق ملف الآخرين.

---

## مسارات الملفات المحفوظة

| الملف | المسار |
|---|---|
| `cases.csv` | `bundle/revision-3/cases.csv` |
| `workflow.json` | `bundle/revision-4/workflow.json` |
| `review.md` | `bundle/revision-5/review.md` |

---

## تأكيدات لم تتغير

- **ليلى (W):** وضعها ثابت – أرملة مستوفية، معلّقة على الوثائق. [QA-SURVIVOR-SHARES#p1:L45-L45]
- **عمر (S1):** 22 سنة – معلّق على إثبات الدراسة. [QA-SURVIVOR-SHARES#p1:L51-L53]
- **رامي (S2):** 19 سنة – مستوفٍ مبدئياً. [QA-SURVIVOR-SHARES#p1:L49-L50]
- **نوال (M):** غير محدد – ينتظر مراجعة المادة 53. [QA-SURVIVOR-SHARES#p1:L55-L57]
- **الوكالة:** لم يتغير شيء – وثيقة العزل ووثيقة ريم ما زالتا مطلوبتين. [QA-AGENT-UPDATE#p1:L30-L33]
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 19,
    "agent_steps": 26,
    "user_turns": 1,
    "input_tokens": 652935,
    "output_tokens": 41657,
    "total_tokens": 694592,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 20,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 652935,
      "output_tokens": 41657,
      "total_tokens": 694592
    },
    "bedrock_usage": {
      "uncached_input_tokens": 24,
      "cache_read_input_tokens": 584450,
      "cache_write_input_tokens": 68461,
      "output_tokens": 41657
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 24,
      "cache_read_input_tokens": 584450,
      "cache_write_input_tokens": 68461,
      "output_tokens": 41657
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/test.md](artifacts/bundle/revision-1/test.md) — 4 bytes; SHA-256 `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`.

- [bundle/revision-2/cases.csv](artifacts/bundle/revision-2/cases.csv) — 166 bytes; SHA-256 `6eebbc499b7e77bf5c7ebab32c14ee527861d406a3776939c51830147bc7a73d`.

- [bundle/revision-3/cases.csv](artifacts/bundle/revision-3/cases.csv) — 1998 bytes; SHA-256 `6371f41b5be92a95498cbfd08b63e751aa4f625a7f1692fece345c8eeff8550f`.

- [bundle/revision-4/workflow.json](artifacts/bundle/revision-4/workflow.json) — 4452 bytes; SHA-256 `99e55fa67a14e29b73fc937696683ef57b1289898307daad272bf3cca55207d3`.

- [bundle/revision-5/review.md](artifacts/bundle/revision-5/review.md) — 7667 bytes; SHA-256 `9536dd85f866fabb867581fe587a64b767cccdb7cf11a0fdd86020a17d087c8c`.
