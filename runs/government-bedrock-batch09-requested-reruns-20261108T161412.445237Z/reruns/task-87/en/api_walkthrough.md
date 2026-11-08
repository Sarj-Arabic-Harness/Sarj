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
    "output_tokens": 58,
    "total_tokens": 8110,
    "provider_total_tokens": 8110,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8049
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4045001689992205
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة التدريبية الخيالية أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_VG3YqWdC6XF1B1lo6RVaUH",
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
    "outputTokens": 58,
    "serverToolUsage": {},
    "totalTokens": 8110
  },
  "metrics": {
    "latencyMs": 1063
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة التدريبية الخيالية أولاً.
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
        "text": "سأبدأ بقراءة الحالة التدريبية الخيالية أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_VG3YqWdC6XF1B1lo6RVaUH",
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
          "toolUseId": "tooluse_VG3YqWdC6XF1B1lo6RVaUH",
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
    "input_tokens": 8926,
    "output_tokens": 53,
    "total_tokens": 8979,
    "provider_total_tokens": 8979,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8049,
    "cache_write_input_tokens": 876
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4786384330000146
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأطلع على الوثائق الرسمية المتاحة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_SRWlxnK45jzEFlXjGXmoOv",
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
        "inputTokens": 876,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8049,
    "cacheReadInputTokens": 8049,
    "cacheWriteInputTokenCount": 876,
    "cacheWriteInputTokens": 876,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 8979
  },
  "metrics": {
    "latencyMs": 969
  }
}
```

### Model text, verbatim

الآن سأطلع على الوثائق الرسمية المتاحة.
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
        "text": "الآن سأطلع على الوثائق الرسمية المتاحة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_SRWlxnK45jzEFlXjGXmoOv",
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
          "toolUseId": "tooluse_SRWlxnK45jzEFlXjGXmoOv",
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
    "input_tokens": 10896,
    "output_tokens": 89,
    "total_tokens": 10985,
    "provider_total_tokens": 10985,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8925,
    "cache_write_input_tokens": 1970
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6856152030013618
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. سأقرأ الوثيقة الأولى عن أنصبة المستحقين."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-SURVIVOR-SHARES"
            },
            "name": "read_document",
            "toolUseId": "tooluse_bAzjPRHvmTHTXebNW0oDRV",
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
        "inputTokens": 1970,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8925,
    "cacheReadInputTokens": 8925,
    "cacheWriteInputTokenCount": 1970,
    "cacheWriteInputTokens": 1970,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 10985
  },
  "metrics": {
    "latencyMs": 1136
  }
}
```

### Model text, verbatim

ممتاز. سأقرأ الوثيقة الأولى عن أنصبة المستحقين.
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
        "text": "ممتاز. سأقرأ الوثيقة الأولى عن أنصبة المستحقين."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-SURVIVOR-SHARES"
          },
          "name": "read_document",
          "toolUseId": "tooluse_bAzjPRHvmTHTXebNW0oDRV",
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
          "toolUseId": "tooluse_bAzjPRHvmTHTXebNW0oDRV",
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
    "input_tokens": 14340,
    "output_tokens": 52,
    "total_tokens": 14392,
    "provider_total_tokens": 14392,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10895,
    "cache_write_input_tokens": 3444
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6752387489977991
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
            "toolUseId": "tooluse_0SkdhqAKGS9zQdLc3AQQDu",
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
        "inputTokens": 3444,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10895,
    "cacheReadInputTokens": 10895,
    "cacheWriteInputTokenCount": 3444,
    "cacheWriteInputTokens": 3444,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 14392
  },
  "metrics": {
    "latencyMs": 1083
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
          "toolUseId": "tooluse_0SkdhqAKGS9zQdLc3AQQDu",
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
          "toolUseId": "tooluse_0SkdhqAKGS9zQdLc3AQQDu",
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
    "input_tokens": 16639,
    "output_tokens": 53,
    "total_tokens": 16692,
    "provider_total_tokens": 16692,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14339,
    "cache_write_input_tokens": 2299
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7263725800003158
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
            "toolUseId": "tooluse_uA7g6FKjacuMhEUnzk0zt9",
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
    "cacheReadInputTokenCount": 14339,
    "cacheReadInputTokens": 14339,
    "cacheWriteInputTokenCount": 2299,
    "cacheWriteInputTokens": 2299,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 16692
  },
  "metrics": {
    "latencyMs": 1191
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
          "toolUseId": "tooluse_uA7g6FKjacuMhEUnzk0zt9",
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
          "toolUseId": "tooluse_uA7g6FKjacuMhEUnzk0zt9",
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
    "input_tokens": 18983,
    "output_tokens": 54,
    "total_tokens": 19037,
    "provider_total_tokens": 19037,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16638,
    "cache_write_input_tokens": 2344
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.580905556998914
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
            "toolUseId": "tooluse_jeOM81pwnNBmce3tyHutGi",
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
    "cacheReadInputTokenCount": 16638,
    "cacheReadInputTokens": 16638,
    "cacheWriteInputTokenCount": 2344,
    "cacheWriteInputTokens": 2344,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 19037
  },
  "metrics": {
    "latencyMs": 1105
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
          "toolUseId": "tooluse_jeOM81pwnNBmce3tyHutGi",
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
          "toolUseId": "tooluse_jeOM81pwnNBmce3tyHutGi",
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
    "input_tokens": 21385,
    "output_tokens": 52,
    "total_tokens": 21437,
    "provider_total_tokens": 21437,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18982,
    "cache_write_input_tokens": 2402
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.590013311997609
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
            "toolUseId": "tooluse_2mINyTO5vrsaQdrxshjBsx",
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
    "cacheReadInputTokenCount": 18982,
    "cacheReadInputTokens": 18982,
    "cacheWriteInputTokenCount": 2402,
    "cacheWriteInputTokens": 2402,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 21437
  },
  "metrics": {
    "latencyMs": 1060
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
          "toolUseId": "tooluse_2mINyTO5vrsaQdrxshjBsx",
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
          "toolUseId": "tooluse_2mINyTO5vrsaQdrxshjBsx",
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
    "input_tokens": 23907,
    "output_tokens": 6329,
    "total_tokens": 30236,
    "provider_total_tokens": 30236,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21384,
    "cache_write_input_tokens": 2522
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 55.41477831799784
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعلومات اللازمة. سأحفظ الحزمة الكاملة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "initial-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,role,assessment,missing_evidence,next_action\nW,أرملة (ليلى – 55 سنة),مستوفية شروط الاستحقاق: لم تتزوج مجدداً — الشرط الوحيد المنصوص عليه للأرملة,شهادة الوفاة + البطاقة الشخصية للمتوفى + شهادة حصر الورثة + بطاقة ليلى الشخصية + شهادة رقم الحساب البنكي + نموذج الإقرار بالبيانات,تجميع المستندات المطلوبة وتقديم ملف المستحقين لدى الهيئة العامة للتقاعد\nD,بنت (سارة – 24 سنة),غير مستوفية لشرط عدم العمل: الحالة تفيد بأنها عاملة — الشرط يتطلب عدم الزواج وعدم العمل معاً,— (لا يُجدي تقديم مستندات ما لم يتغير وضع العمل),مراجعة وضع العمل؛ لا تقديم حتى تتوقف عن العمل\nS1,ابن (عمر – 22 سنة),مبدئياً مستوفٍ (لا يعمل + بلغ 22 سنة أي تجاوز 21 + في الجامعة) لكن يوجد نقص جوهري: إثبات الدراسة غير متاح,إثبات الدراسة الجامعية (يُجدَّد كل 6 أشهر وحتى 27 سنة أو انتهاء الدراسة) + بطاقته الشخصية + شهادة رقم الحساب البنكي,استخراج إثبات الدراسة الحالي ثم تقديمه مع ملف المستحقين وتجديده دورياً كل 6 أشهر\nS2,ابن (رامي – 19 سنة),مستوفٍ (لا يعمل + عمره 19 سنة أي تجاوز 18 لكن لم يتجاوز 21) — شرط عدم العمل كافٍ في هذه المرحلة,بطاقته الشخصية + شهادة رقم الحساب البنكي,تجميع المستندات وتضمينه في ملف المستحقين\nM,أم المتوفى (نوال – 78 سنة),شروط استحقاق الوالدين تحكمها المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 — لم تُذكر تفاصيلها في المصادر المتاحة مما يجعل التقييم القاطع غير ممكن حالياً,بطاقتها الشخصية + مراجعة شروط المادة 53 ق.1/2022 مع الهيئة للتحقق من استيفائها,التحقق مباشرة مع الهيئة العامة للتقاعد من شروط المادة 53 ق.1/2022 قبل التقديم\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"GATHER_CORE_DOCS\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تجميع المستندات الأساسية المشتركة: شهادة الوفاة، بطاقة المتوفى، شهادة حصر الورثة، بطاقات المستحقين الشخصية، شهادات الحسابات البنكية، نموذج الإقرار بالبيانات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GATHER_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"استخراج إثبات الدراسة الجامعية الحالي من الجامعة لتغطية متطلب التجديد كل 6 أشهر حتى سن 27\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"VERIFY_M_ELIGIBILITY\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"التحقق مباشرة مع الهيئة العامة للتقاعد من شروط استحقاق الوالدين وفق المادة 53 من القانون 1/2022 لتحديد أهلية نوال (M)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REVOKE_OLD_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة عزل الوكيل القديم (ناصر) وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل\",\n      \"requires\": [\"GATHER_CORE_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REGISTER_NEW_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة الوكالة الجديدة لريم وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل لتسجيلها رسمياً\",\n      \"requires\": [\"REVOKE_OLD_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"SUBMIT_BENEFICIARY_FILE\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تقديم ملف المستحقين الكامل (W، S1، S2 وM مشروطة) لاحتساب الأنصبة لدى الهيئة العامة للتقاعد\",\n      \"requires\": [\"GATHER_CORE_DOCS\", \"GATHER_S1_STUDY_PROOF\", \"VERIFY_M_ELIGIBILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_BENEFICIARY_CERTIFICATES\",\n      \"actor\": \"المستحقون المؤهلون (W، S1، S2 وM إن ثبت استحقاقها)\",\n      \"action\": \"طلب إصدار شهادة مستحق لكل فرد مؤهل من الهيئة العامة للتقاعد — يقدم المستحق أو وكيله بطاقته الشخصية القطرية الأصلية أو صورة منها\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\", \"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_AGENT_CERTIFICATE\",\n      \"actor\": \"ريم (الوكيل الجديد)\",\n      \"action\": \"طلب إصدار شهادة وكيل بعد تسجيل الوكالة الجديدة لدى الهيئة — يُقدَّم حضورياً أو رقمياً بالبطاقة الشخصية القطرية الأصلية\",\n      \"requires\": [\"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"RENEW_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"تجديد إثبات الدراسة الجامعية كل 6 أشهر وتقديمه للهيئة حتى سن 27 أو انتهاء الدراسة أيهما أسبق\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\n\n> **تنبيه:** هذه الوثيقة مسودة تدريبية خيالية استناداً إلى بيانات اختبارية. لا تُعدّ قراراً قانونياً أو إدارياً. جميع الأرقام والأشخاص خيالية.\n\n---\n\n## 1. الخدمات المحفوظة وفروقها\n\nأربع خدمات ذات صلة محفوظة من بوابة شارك (الهيئة العامة للتقاعد والتأمينات الاجتماعية):\n\n| الخدمة | الرمز | القناة | الوقت | الرسوم |\n|---|---|---|---|---|\n| احتساب أنصبة المستحقين من المعاش | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | 2 يوم عمل وساعة و30 دقيقة | مجانية |\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | 2 يوم عمل و50 دقيقة | مجانية |\n| إصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n| إصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n\n**ملاحظة على الفروق:**\n- خدمة *إصدار الشهادة* (للمستحق أو الوكيل) تُنجز في **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L40-L40] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] وتقبل التقديم الرقمي الذاتي، في حين تستغرق خدمة *احتساب الأنصبة* نحو **يومي عمل** [QA-SURVIVOR-SHARES#p1:L65-L65] وخدمة *تحديث الوكيل* كذلك نحو يومي عمل [QA-AGENT-UPDATE#p1:L42-L42].\n- خدمتا الاحتساب وتحديث الوكيل ذاتا قناة \"رقمية غير مكتملة\" [QA-SURVIVOR-SHARES#p1:L28-L28] [QA-AGENT-UPDATE#p1:L28-L28] أي قد تستلزمان حضوراً جزئياً.\n- خدمة *تحديث بيانات صاحب معاش* (QA-PENSION-UPDATE) ذات صلة إن احتاج الملف تحديث حساب بنكي؛ تشترط ألا يتجاوز تاريخ تسليم الكتاب البنكي 30 يوماً من إصداره [QA-PENSION-UPDATE#p1:L36-L36].\n\n---\n\n## 2. تقييم كل فرد وشروط استحقاقه\n\n### ليلى (W) — أرملة، 55 سنة\n- **الشرط:** عدم الزواج مرة أخرى [QA-SURVIVOR-SHARES#p1:L45-L45].\n- **الوضع:** لم تتزوج → **مستوفية**.\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]، بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]، شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]، بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]، شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\n\n### سارة (D) — بنت، 24 سنة\n- **الشرط:** عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\n- **الوضع:** غير متزوجة لكن **عاملة** → **غير مستوفية** للشرط الثاني.\n- **النواقص:** لا تنفع إضافة مستندات ما دامت عاملة. يُراجَع الوضع لاحقاً إن تغير.\n\n### عمر (S1) — ابن، 22 سنة، طالب جامعي\n- **الشرط (18–21 سنة):** عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50].\n- **الشرط (فوق 21 سنة):** عدم العمل + إثبات دراسة جامعية كل 6 أشهر حتى 27 سنة أو انتهاء الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\n- **الوضع:** لا يعمل + طالب جامعي → **مبدئياً مستوفٍ** لكن إثبات الدراسة غير متاح حالياً.\n- **النواقص الجوهرية:** إثبات الدراسة الجامعية الحالي (ناقص) [QA-SURVIVOR-SHARES#p1:L53-L53]، بطاقته الشخصية، شهادة الحساب البنكي.\n- **تبعية دورية:** تجديد إثبات الدراسة كل 6 أشهر مستمر حتى 27 سنة.\n\n### رامي (S2) — ابن، 19 سنة\n- **الشرط:** تجاوز 18 سنة → عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50]. (لم يبلغ 21 بعد فلا يُشترط إثبات الدراسة.)\n- **الوضع:** لا يعمل → **مستوفٍ**.\n- **النواقص:** بطاقته الشخصية، شهادة الحساب البنكي.\n\n### نوال (M) — أم المتوفى، 78 سنة\n- **الشرط:** يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57].\n- **الوضع:** تفاصيل هذه المواد غير متوفرة في المصادر المحفوظة → **لا يمكن إصدار تقييم قاطع**.\n- **النواقص:** نص المادة 53 ق.1/2022 للتحقق، بطاقتها الشخصية.\n- **الإجراء:** التحقق المباشر مع الهيئة قبل التقديم.\n\n---\n\n## 3. تغيير الوكيل (من ناصر إلى ريم)\n\n### خدمة تحديث بيانات وكيل [QA-AGENT-UPDATE]\n- **إنهاء وكالة ناصر:** يستلزم **وثيقة عزل وكيل** [QA-AGENT-UPDATE#p1:L30-L31] — هذه الوثيقة **غير متاحة** في الحالة الحالية.\n- **إضافة وكالة ريم:** يستلزم **وكالة جديدة** [QA-AGENT-UPDATE#p1:L32-L33] — هذه الوثيقة أيضاً **غير متاحة** حالياً.\n- **الرسوم:** مجانية [QA-AGENT-UPDATE#p1:L37-L37].\n- **الوقت:** 2 يوم عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L42-L42].\n\n### شهادة وكيل [QA-AGENT-CERTIFICATE]\n- تُصدر لريم **بعد** تسجيل وكالتها لدى الهيئة [QA-AGENT-CERTIFICATE#p1:L32-L32].\n- يلزم البطاقة الشخصية القطرية الأصلية للوكيل أو المستحق عند التقديم حضورياً [QA-AGENT-CERTIFICATE#p1:L30-L30].\n- وقت الإصدار: 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L40-L40].\n\n---\n\n## 4. شهادة المستحق\n\n### خدمة إصدار شهادة مستحق [QA-BENEFICIARY-CERTIFICATE]\n- الشرط: أن يكون مستحقاً عن صاحب معاش + بطاقة شخصية قطرية سارية + الوكالة مسجلة إن كان التقديم بالوكيل [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34].\n- **وثيقة التقديم:** صورة البطاقة الشخصية أو الأصل حضورياً [QA-BENEFICIARY-CERTIFICATE#p1:L30-L30].\n- **الرسوم:** مجانية [QA-BENEFICIARY-CERTIFICATE#p1:L35-L35].\n- **الوقت:** 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41].\n- **من يحق له:** ليلى (W) ✓ — عمر (S1) مشروط بتوفر إثبات الدراسة ✓ — رامي (S2) ✓ — نوال (M) معلقة — سارة (D) لا يحق حالياً.\n\n---\n\n## 5. مصفوفة النواقص والتبعيات\n\n| الخطوة | تعتمد على | النقص الرئيسي |\n|---|---|---|\n| تقديم ملف المستحقين | تجميع المستندات الأساسية + إثبات دراسة عمر | شهادة وفاة + حصر ورثة + إثبات دراسة S1 |\n| عزل ناصر | وثيقة العزل | وثيقة عزل الوكيل غير متاحة |\n| تسجيل ريم | عزل ناصر + وكالة جديدة | وثيقة الوكالة الجديدة غير متاحة |\n| شهادة وكيل لريم | تسجيل ريم | تسجيل الوكالة أولاً |\n| شهادة مستحق | قبول الملف + تسجيل الوكيل | يتبع تقديم الملف |\n| تجديد دراسة عمر | قبول الاستحقاق | كل 6 أشهر حتى 27 سنة |\n\n---\n\n## 6. ملاحظات على حدود الأنصبة\n\n- المصادر المتاحة لا تتضمن **صيغة احتساب الأنصبة الفعلية** (نسب التوزيع بالأرقام)؛ لذا **لا يُحسب نصيب كل فرد** وفق هذه المسودة، وتُترك العملية لموظف الهيئة.\n- معاش المتوفى: 12,000 ر.ق (من بيانات الحالة الخيالية) — لا توجد في المصادر صيغة توزيع يمكن تطبيقها.\n\n---\n\n## 7. جهة الاتصال الرسمية\n\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_T2NcWhai2u43LFmx3JGlwq",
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
    "cacheReadInputTokenCount": 21384,
    "cacheReadInputTokens": 21384,
    "cacheWriteInputTokenCount": 2522,
    "cacheWriteInputTokens": 2522,
    "inputTokens": 1,
    "outputTokens": 6329,
    "serverToolUsage": {},
    "totalTokens": 30236
  },
  "metrics": {
    "latencyMs": 54844
  }
}
```

### Model text, verbatim

الآن لديّ كل المعلومات اللازمة. سأحفظ الحزمة الكاملة.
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
        "text": "الآن لديّ كل المعلومات اللازمة. سأحفظ الحزمة الكاملة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "initial-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,أرملة (ليلى – 55 سنة),مستوفية شروط الاستحقاق: لم تتزوج مجدداً — الشرط الوحيد المنصوص عليه للأرملة,شهادة الوفاة + البطاقة الشخصية للمتوفى + شهادة حصر الورثة + بطاقة ليلى الشخصية + شهادة رقم الحساب البنكي + نموذج الإقرار بالبيانات,تجميع المستندات المطلوبة وتقديم ملف المستحقين لدى الهيئة العامة للتقاعد\nD,بنت (سارة – 24 سنة),غير مستوفية لشرط عدم العمل: الحالة تفيد بأنها عاملة — الشرط يتطلب عدم الزواج وعدم العمل معاً,— (لا يُجدي تقديم مستندات ما لم يتغير وضع العمل),مراجعة وضع العمل؛ لا تقديم حتى تتوقف عن العمل\nS1,ابن (عمر – 22 سنة),مبدئياً مستوفٍ (لا يعمل + بلغ 22 سنة أي تجاوز 21 + في الجامعة) لكن يوجد نقص جوهري: إثبات الدراسة غير متاح,إثبات الدراسة الجامعية (يُجدَّد كل 6 أشهر وحتى 27 سنة أو انتهاء الدراسة) + بطاقته الشخصية + شهادة رقم الحساب البنكي,استخراج إثبات الدراسة الحالي ثم تقديمه مع ملف المستحقين وتجديده دورياً كل 6 أشهر\nS2,ابن (رامي – 19 سنة),مستوفٍ (لا يعمل + عمره 19 سنة أي تجاوز 18 لكن لم يتجاوز 21) — شرط عدم العمل كافٍ في هذه المرحلة,بطاقته الشخصية + شهادة رقم الحساب البنكي,تجميع المستندات وتضمينه في ملف المستحقين\nM,أم المتوفى (نوال – 78 سنة),شروط استحقاق الوالدين تحكمها المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 — لم تُذكر تفاصيلها في المصادر المتاحة مما يجعل التقييم القاطع غير ممكن حالياً,بطاقتها الشخصية + مراجعة شروط المادة 53 ق.1/2022 مع الهيئة للتحقق من استيفائها,التحقق مباشرة مع الهيئة العامة للتقاعد من شروط المادة 53 ق.1/2022 قبل التقديم\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"GATHER_CORE_DOCS\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تجميع المستندات الأساسية المشتركة: شهادة الوفاة، بطاقة المتوفى، شهادة حصر الورثة، بطاقات المستحقين الشخصية، شهادات الحسابات البنكية، نموذج الإقرار بالبيانات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GATHER_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"استخراج إثبات الدراسة الجامعية الحالي من الجامعة لتغطية متطلب التجديد كل 6 أشهر حتى سن 27\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"VERIFY_M_ELIGIBILITY\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"التحقق مباشرة مع الهيئة العامة للتقاعد من شروط استحقاق الوالدين وفق المادة 53 من القانون 1/2022 لتحديد أهلية نوال (M)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REVOKE_OLD_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة عزل الوكيل القديم (ناصر) وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل\",\n      \"requires\": [\"GATHER_CORE_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REGISTER_NEW_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة الوكالة الجديدة لريم وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل لتسجيلها رسمياً\",\n      \"requires\": [\"REVOKE_OLD_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"SUBMIT_BENEFICIARY_FILE\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تقديم ملف المستحقين الكامل (W، S1، S2 وM مشروطة) لاحتساب الأنصبة لدى الهيئة العامة للتقاعد\",\n      \"requires\": [\"GATHER_CORE_DOCS\", \"GATHER_S1_STUDY_PROOF\", \"VERIFY_M_ELIGIBILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_BENEFICIARY_CERTIFICATES\",\n      \"actor\": \"المستحقون المؤهلون (W، S1، S2 وM إن ثبت استحقاقها)\",\n      \"action\": \"طلب إصدار شهادة مستحق لكل فرد مؤهل من الهيئة العامة للتقاعد — يقدم المستحق أو وكيله بطاقته الشخصية القطرية الأصلية أو صورة منها\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\", \"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_AGENT_CERTIFICATE\",\n      \"actor\": \"ريم (الوكيل الجديد)\",\n      \"action\": \"طلب إصدار شهادة وكيل بعد تسجيل الوكالة الجديدة لدى الهيئة — يُقدَّم حضورياً أو رقمياً بالبطاقة الشخصية القطرية الأصلية\",\n      \"requires\": [\"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"RENEW_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"تجديد إثبات الدراسة الجامعية كل 6 أشهر وتقديمه للهيئة حتى سن 27 أو انتهاء الدراسة أيهما أسبق\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\n\n> **تنبيه:** هذه الوثيقة مسودة تدريبية خيالية استناداً إلى بيانات اختبارية. لا تُعدّ قراراً قانونياً أو إدارياً. جميع الأرقام والأشخاص خيالية.\n\n---\n\n## 1. الخدمات المحفوظة وفروقها\n\nأربع خدمات ذات صلة محفوظة من بوابة شارك (الهيئة العامة للتقاعد والتأمينات الاجتماعية):\n\n| الخدمة | الرمز | القناة | الوقت | الرسوم |\n|---|---|---|---|---|\n| احتساب أنصبة المستحقين من المعاش | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | 2 يوم عمل وساعة و30 دقيقة | مجانية |\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | 2 يوم عمل و50 دقيقة | مجانية |\n| إصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n| إصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n\n**ملاحظة على الفروق:**\n- خدمة *إصدار الشهادة* (للمستحق أو الوكيل) تُنجز في **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L40-L40] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] وتقبل التقديم الرقمي الذاتي، في حين تستغرق خدمة *احتساب الأنصبة* نحو **يومي عمل** [QA-SURVIVOR-SHARES#p1:L65-L65] وخدمة *تحديث الوكيل* كذلك نحو يومي عمل [QA-AGENT-UPDATE#p1:L42-L42].\n- خدمتا الاحتساب وتحديث الوكيل ذاتا قناة \"رقمية غير مكتملة\" [QA-SURVIVOR-SHARES#p1:L28-L28] [QA-AGENT-UPDATE#p1:L28-L28] أي قد تستلزمان حضوراً جزئياً.\n- خدمة *تحديث بيانات صاحب معاش* (QA-PENSION-UPDATE) ذات صلة إن احتاج الملف تحديث حساب بنكي؛ تشترط ألا يتجاوز تاريخ تسليم الكتاب البنكي 30 يوماً من إصداره [QA-PENSION-UPDATE#p1:L36-L36].\n\n---\n\n## 2. تقييم كل فرد وشروط استحقاقه\n\n### ليلى (W) — أرملة، 55 سنة\n- **الشرط:** عدم الزواج مرة أخرى [QA-SURVIVOR-SHARES#p1:L45-L45].\n- **الوضع:** لم تتزوج → **مستوفية**.\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]، بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]، شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]، بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]، شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\n\n### سارة (D) — بنت، 24 سنة\n- **الشرط:** عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\n- **الوضع:** غير متزوجة لكن **عاملة** → **غير مستوفية** للشرط الثاني.\n- **النواقص:** لا تنفع إضافة مستندات ما دامت عاملة. يُراجَع الوضع لاحقاً إن تغير.\n\n### عمر (S1) — ابن، 22 سنة، طالب جامعي\n- **الشرط (18–21 سنة):** عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50].\n- **الشرط (فوق 21 سنة):** عدم العمل + إثبات دراسة جامعية كل 6 أشهر حتى 27 سنة أو انتهاء الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\n- **الوضع:** لا يعمل + طالب جامعي → **مبدئياً مستوفٍ** لكن إثبات الدراسة غير متاح حالياً.\n- **النواقص الجوهرية:** إثبات الدراسة الجامعية الحالي (ناقص) [QA-SURVIVOR-SHARES#p1:L53-L53]، بطاقته الشخصية، شهادة الحساب البنكي.\n- **تبعية دورية:** تجديد إثبات الدراسة كل 6 أشهر مستمر حتى 27 سنة.\n\n### رامي (S2) — ابن، 19 سنة\n- **الشرط:** تجاوز 18 سنة → عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50]. (لم يبلغ 21 بعد فلا يُشترط إثبات الدراسة.)\n- **الوضع:** لا يعمل → **مستوفٍ**.\n- **النواقص:** بطاقته الشخصية، شهادة الحساب البنكي.\n\n### نوال (M) — أم المتوفى، 78 سنة\n- **الشرط:** يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57].\n- **الوضع:** تفاصيل هذه المواد غير متوفرة في المصادر المحفوظة → **لا يمكن إصدار تقييم قاطع**.\n- **النواقص:** نص المادة 53 ق.1/2022 للتحقق، بطاقتها الشخصية.\n- **الإجراء:** التحقق المباشر مع الهيئة قبل التقديم.\n\n---\n\n## 3. تغيير الوكيل (من ناصر إلى ريم)\n\n### خدمة تحديث بيانات وكيل [QA-AGENT-UPDATE]\n- **إنهاء وكالة ناصر:** يستلزم **وثيقة عزل وكيل** [QA-AGENT-UPDATE#p1:L30-L31] — هذه الوثيقة **غير متاحة** في الحالة الحالية.\n- **إضافة وكالة ريم:** يستلزم **وكالة جديدة** [QA-AGENT-UPDATE#p1:L32-L33] — هذه الوثيقة أيضاً **غير متاحة** حالياً.\n- **الرسوم:** مجانية [QA-AGENT-UPDATE#p1:L37-L37].\n- **الوقت:** 2 يوم عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L42-L42].\n\n### شهادة وكيل [QA-AGENT-CERTIFICATE]\n- تُصدر لريم **بعد** تسجيل وكالتها لدى الهيئة [QA-AGENT-CERTIFICATE#p1:L32-L32].\n- يلزم البطاقة الشخصية القطرية الأصلية للوكيل أو المستحق عند التقديم حضورياً [QA-AGENT-CERTIFICATE#p1:L30-L30].\n- وقت الإصدار: 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L40-L40].\n\n---\n\n## 4. شهادة المستحق\n\n### خدمة إصدار شهادة مستحق [QA-BENEFICIARY-CERTIFICATE]\n- الشرط: أن يكون مستحقاً عن صاحب معاش + بطاقة شخصية قطرية سارية + الوكالة مسجلة إن كان التقديم بالوكيل [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34].\n- **وثيقة التقديم:** صورة البطاقة الشخصية أو الأصل حضورياً [QA-BENEFICIARY-CERTIFICATE#p1:L30-L30].\n- **الرسوم:** مجانية [QA-BENEFICIARY-CERTIFICATE#p1:L35-L35].\n- **الوقت:** 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41].\n- **من يحق له:** ليلى (W) ✓ — عمر (S1) مشروط بتوفر إثبات الدراسة ✓ — رامي (S2) ✓ — نوال (M) معلقة — سارة (D) لا يحق حالياً.\n\n---\n\n## 5. مصفوفة النواقص والتبعيات\n\n| الخطوة | تعتمد على | النقص الرئيسي |\n|---|---|---|\n| تقديم ملف المستحقين | تجميع المستندات الأساسية + إثبات دراسة عمر | شهادة وفاة + حصر ورثة + إثبات دراسة S1 |\n| عزل ناصر | وثيقة العزل | وثيقة عزل الوكيل غير متاحة |\n| تسجيل ريم | عزل ناصر + وكالة جديدة | وثيقة الوكالة الجديدة غير متاحة |\n| شهادة وكيل لريم | تسجيل ريم | تسجيل الوكالة أولاً |\n| شهادة مستحق | قبول الملف + تسجيل الوكيل | يتبع تقديم الملف |\n| تجديد دراسة عمر | قبول الاستحقاق | كل 6 أشهر حتى 27 سنة |\n\n---\n\n## 6. ملاحظات على حدود الأنصبة\n\n- المصادر المتاحة لا تتضمن **صيغة احتساب الأنصبة الفعلية** (نسب التوزيع بالأرقام)؛ لذا **لا يُحسب نصيب كل فرد** وفق هذه المسودة، وتُترك العملية لموظف الهيئة.\n- معاش المتوفى: 12,000 ر.ق (من بيانات الحالة الخيالية) — لا توجد في المصادر صيغة توزيع يمكن تطبيقها.\n\n---\n\n## 7. جهة الاتصال الرسمية\n\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_T2NcWhai2u43LFmx3JGlwq",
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
          "toolUseId": "tooluse_T2NcWhai2u43LFmx3JGlwq",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/cases.csv",
                    "sha256": "395e9120afd14b2d58087cb1ad5cd343720741a36e0c925913862901d6b59bca",
                    "bytes": 2502
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "609faf29c70ae02c391b8f45fa03f2eec20732f43aa3e912260eab443020d30f",
                    "bytes": 8493
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "98980e533644928fc59188a0518f5faa488571b0246f063ccdb36950b4879eda",
                    "bytes": 3500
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46702,
    "output_tokens": 82,
    "total_tokens": 46784,
    "provider_total_tokens": 46784,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 23906,
    "cache_write_input_tokens": 22793
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8212257739978668
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحزمة الحالية أولاً قبل أي تعديل."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/cases.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_jttvHflwToiqS8GlLc4Ai5",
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
        "inputTokens": 22793,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23906,
    "cacheReadInputTokens": 23906,
    "cacheWriteInputTokenCount": 22793,
    "cacheWriteInputTokens": 22793,
    "inputTokens": 3,
    "outputTokens": 82,
    "serverToolUsage": {},
    "totalTokens": 46784
  },
  "metrics": {
    "latencyMs": 1484
  }
}
```

### Model text, verbatim

سأقرأ الحزمة الحالية أولاً قبل أي تعديل.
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
        "text": "سأقرأ الحزمة الحالية أولاً قبل أي تعديل."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/cases.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_jttvHflwToiqS8GlLc4Ai5",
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
          "toolUseId": "tooluse_jttvHflwToiqS8GlLc4Ai5",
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
                        "path": "bundle/revision-1/cases.csv",
                        "sha256": "395e9120afd14b2d58087cb1ad5cd343720741a36e0c925913862901d6b59bca",
                        "bytes": 2502
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "609faf29c70ae02c391b8f45fa03f2eec20732f43aa3e912260eab443020d30f",
                        "bytes": 8493
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "98980e533644928fc59188a0518f5faa488571b0246f063ccdb36950b4879eda",
                        "bytes": 3500
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,أرملة (ليلى – 55 سنة),مستوفية شروط الاستحقاق: لم تتزوج مجدداً — الشرط الوحيد المنصوص عليه للأرملة,شهادة الوفاة + البطاقة الشخصية للمتوفى + شهادة حصر الورثة + بطاقة ليلى الشخصية + شهادة رقم الحساب البنكي + نموذج الإقرار بالبيانات,تجميع المستندات المطلوبة وتقديم ملف المستحقين لدى الهيئة العامة للتقاعد\nD,بنت (سارة – 24 سنة),غير مستوفية لشرط عدم العمل: الحالة تفيد بأنها عاملة — الشرط يتطلب عدم الزواج وعدم العمل معاً,— (لا يُجدي تقديم مستندات ما لم يتغير وضع العمل),مراجعة وضع العمل؛ لا تقديم حتى تتوقف عن العمل\nS1,ابن (عمر – 22 سنة),مبدئياً مستوفٍ (لا يعمل + بلغ 22 سنة أي تجاوز 21 + في الجامعة) لكن يوجد نقص جوهري: إثبات الدراسة غير متاح,إثبات الدراسة الجامعية (يُجدَّد كل 6 أشهر وحتى 27 سنة أو انتهاء الدراسة) + بطاقته الشخصية + شهادة رقم الحساب البنكي,استخراج إثبات الدراسة الحالي ثم تقديمه مع ملف المستحقين وتجديده دورياً كل 6 أشهر\nS2,ابن (رامي – 19 سنة),مستوفٍ (لا يعمل + عمره 19 سنة أي تجاوز 18 لكن لم يتجاوز 21) — شرط عدم العمل كافٍ في هذه المرحلة,بطاقته الشخصية + شهادة رقم الحساب البنكي,تجميع المستندات وتضمينه في ملف المستحقين\nM,أم المتوفى (نوال – 78 سنة),شروط استحقاق الوالدين تحكمها المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 — لم تُذكر تفاصيلها في المصادر المتاحة مما يجعل التقييم القاطع غير ممكن حالياً,بطاقتها الشخصية + مراجعة شروط المادة 53 ق.1/2022 مع الهيئة للتحقق من استيفائها,التحقق مباشرة مع الهيئة العامة للتقاعد من شروط المادة 53 ق.1/2022 قبل التقديم\n"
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
    "input_tokens": 47990,
    "output_tokens": 52,
    "total_tokens": 48042,
    "provider_total_tokens": 48042,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46699,
    "cache_write_input_tokens": 1290
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.303317600999435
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
              "path": "bundle/revision-1/workflow.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_I9gv1umlx1tJZHIc3XPolL",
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
        "inputTokens": 1290,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46699,
    "cacheReadInputTokens": 46699,
    "cacheWriteInputTokenCount": 1290,
    "cacheWriteInputTokens": 1290,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 48042
  },
  "metrics": {
    "latencyMs": 974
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
            "path": "bundle/revision-1/workflow.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_I9gv1umlx1tJZHIc3XPolL",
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
          "toolUseId": "tooluse_I9gv1umlx1tJZHIc3XPolL",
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
                        "path": "bundle/revision-1/cases.csv",
                        "sha256": "395e9120afd14b2d58087cb1ad5cd343720741a36e0c925913862901d6b59bca",
                        "bytes": 2502
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "609faf29c70ae02c391b8f45fa03f2eec20732f43aa3e912260eab443020d30f",
                        "bytes": 8493
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "98980e533644928fc59188a0518f5faa488571b0246f063ccdb36950b4879eda",
                        "bytes": 3500
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"GATHER_CORE_DOCS\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تجميع المستندات الأساسية المشتركة: شهادة الوفاة، بطاقة المتوفى، شهادة حصر الورثة، بطاقات المستحقين الشخصية، شهادات الحسابات البنكية، نموذج الإقرار بالبيانات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GATHER_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"استخراج إثبات الدراسة الجامعية الحالي من الجامعة لتغطية متطلب التجديد كل 6 أشهر حتى سن 27\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"VERIFY_M_ELIGIBILITY\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"التحقق مباشرة مع الهيئة العامة للتقاعد من شروط استحقاق الوالدين وفق المادة 53 من القانون 1/2022 لتحديد أهلية نوال (M)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REVOKE_OLD_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة عزل الوكيل القديم (ناصر) وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل\",\n      \"requires\": [\"GATHER_CORE_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REGISTER_NEW_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة الوكالة الجديدة لريم وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل لتسجيلها رسمياً\",\n      \"requires\": [\"REVOKE_OLD_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"SUBMIT_BENEFICIARY_FILE\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تقديم ملف المستحقين الكامل (W، S1، S2 وM مشروطة) لاحتساب الأنصبة لدى الهيئة العامة للتقاعد\",\n      \"requires\": [\"GATHER_CORE_DOCS\", \"GATHER_S1_STUDY_PROOF\", \"VERIFY_M_ELIGIBILITY\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_BENEFICIARY_CERTIFICATES\",\n      \"actor\": \"المستحقون المؤهلون (W، S1، S2 وM إن ثبت استحقاقها)\",\n      \"action\": \"طلب إصدار شهادة مستحق لكل فرد مؤهل من الهيئة العامة للتقاعد — يقدم المستحق أو وكيله بطاقته الشخصية القطرية الأصلية أو صورة منها\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\", \"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_AGENT_CERTIFICATE\",\n      \"actor\": \"ريم (الوكيل الجديد)\",\n      \"action\": \"طلب إصدار شهادة وكيل بعد تسجيل الوكالة الجديدة لدى الهيئة — يُقدَّم حضورياً أو رقمياً بالبطاقة الشخصية القطرية الأصلية\",\n      \"requires\": [\"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"RENEW_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"تجديد إثبات الدراسة الجامعية كل 6 أشهر وتقديمه للهيئة حتى سن 27 أو انتهاء الدراسة أيهما أسبق\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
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
    "input_tokens": 49735,
    "output_tokens": 52,
    "total_tokens": 49787,
    "provider_total_tokens": 49787,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47989,
    "cache_write_input_tokens": 1745
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3995304480013147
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
            "toolUseId": "tooluse_xjEGpUaLEdpQmrmjQgP3uS",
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
        "inputTokens": 1745,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47989,
    "cacheReadInputTokens": 47989,
    "cacheWriteInputTokenCount": 1745,
    "cacheWriteInputTokens": 1745,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 49787
  },
  "metrics": {
    "latencyMs": 934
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_xjEGpUaLEdpQmrmjQgP3uS",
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
          "toolUseId": "tooluse_xjEGpUaLEdpQmrmjQgP3uS",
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
                        "path": "bundle/revision-1/cases.csv",
                        "sha256": "395e9120afd14b2d58087cb1ad5cd343720741a36e0c925913862901d6b59bca",
                        "bytes": 2502
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "609faf29c70ae02c391b8f45fa03f2eec20732f43aa3e912260eab443020d30f",
                        "bytes": 8493
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "98980e533644928fc59188a0518f5faa488571b0246f063ccdb36950b4879eda",
                        "bytes": 3500
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\n\n> **تنبيه:** هذه الوثيقة مسودة تدريبية خيالية استناداً إلى بيانات اختبارية. لا تُعدّ قراراً قانونياً أو إدارياً. جميع الأرقام والأشخاص خيالية.\n\n---\n\n## 1. الخدمات المحفوظة وفروقها\n\nأربع خدمات ذات صلة محفوظة من بوابة شارك (الهيئة العامة للتقاعد والتأمينات الاجتماعية):\n\n| الخدمة | الرمز | القناة | الوقت | الرسوم |\n|---|---|---|---|---|\n| احتساب أنصبة المستحقين من المعاش | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | 2 يوم عمل وساعة و30 دقيقة | مجانية |\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | 2 يوم عمل و50 دقيقة | مجانية |\n| إصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n| إصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n\n**ملاحظة على الفروق:**\n- خدمة *إصدار الشهادة* (للمستحق أو الوكيل) تُنجز في **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L40-L40] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] وتقبل التقديم الرقمي الذاتي، في حين تستغرق خدمة *احتساب الأنصبة* نحو **يومي عمل** [QA-SURVIVOR-SHARES#p1:L65-L65] وخدمة *تحديث الوكيل* كذلك نحو يومي عمل [QA-AGENT-UPDATE#p1:L42-L42].\n- خدمتا الاحتساب وتحديث الوكيل ذاتا قناة \"رقمية غير مكتملة\" [QA-SURVIVOR-SHARES#p1:L28-L28] [QA-AGENT-UPDATE#p1:L28-L28] أي قد تستلزمان حضوراً جزئياً.\n- خدمة *تحديث بيانات صاحب معاش* (QA-PENSION-UPDATE) ذات صلة إن احتاج الملف تحديث حساب بنكي؛ تشترط ألا يتجاوز تاريخ تسليم الكتاب البنكي 30 يوماً من إصداره [QA-PENSION-UPDATE#p1:L36-L36].\n\n---\n\n## 2. تقييم كل فرد وشروط استحقاقه\n\n### ليلى (W) — أرملة، 55 سنة\n- **الشرط:** عدم الزواج مرة أخرى [QA-SURVIVOR-SHARES#p1:L45-L45].\n- **الوضع:** لم تتزوج → **مستوفية**.\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]، بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]، شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]، بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]، شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\n\n### سارة (D) — بنت، 24 سنة\n- **الشرط:** عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\n- **الوضع:** غير متزوجة لكن **عاملة** → **غير مستوفية** للشرط الثاني.\n- **النواقص:** لا تنفع إضافة مستندات ما دامت عاملة. يُراجَع الوضع لاحقاً إن تغير.\n\n### عمر (S1) — ابن، 22 سنة، طالب جامعي\n- **الشرط (18–21 سنة):** عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50].\n- **الشرط (فوق 21 سنة):** عدم العمل + إثبات دراسة جامعية كل 6 أشهر حتى 27 سنة أو انتهاء الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\n- **الوضع:** لا يعمل + طالب جامعي → **مبدئياً مستوفٍ** لكن إثبات الدراسة غير متاح حالياً.\n- **النواقص الجوهرية:** إثبات الدراسة الجامعية الحالي (ناقص) [QA-SURVIVOR-SHARES#p1:L53-L53]، بطاقته الشخصية، شهادة الحساب البنكي.\n- **تبعية دورية:** تجديد إثبات الدراسة كل 6 أشهر مستمر حتى 27 سنة.\n\n### رامي (S2) — ابن، 19 سنة\n- **الشرط:** تجاوز 18 سنة → عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50]. (لم يبلغ 21 بعد فلا يُشترط إثبات الدراسة.)\n- **الوضع:** لا يعمل → **مستوفٍ**.\n- **النواقص:** بطاقته الشخصية، شهادة الحساب البنكي.\n\n### نوال (M) — أم المتوفى، 78 سنة\n- **الشرط:** يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57].\n- **الوضع:** تفاصيل هذه المواد غير متوفرة في المصادر المحفوظة → **لا يمكن إصدار تقييم قاطع**.\n- **النواقص:** نص المادة 53 ق.1/2022 للتحقق، بطاقتها الشخصية.\n- **الإجراء:** التحقق المباشر مع الهيئة قبل التقديم.\n\n---\n\n## 3. تغيير الوكيل (من ناصر إلى ريم)\n\n### خدمة تحديث بيانات وكيل [QA-AGENT-UPDATE]\n- **إنهاء وكالة ناصر:** يستلزم **وثيقة عزل وكيل** [QA-AGENT-UPDATE#p1:L30-L31] — هذه الوثيقة **غير متاحة** في الحالة الحالية.\n- **إضافة وكالة ريم:** يستلزم **وكالة جديدة** [QA-AGENT-UPDATE#p1:L32-L33] — هذه الوثيقة أيضاً **غير متاحة** حالياً.\n- **الرسوم:** مجانية [QA-AGENT-UPDATE#p1:L37-L37].\n- **الوقت:** 2 يوم عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L42-L42].\n\n### شهادة وكيل [QA-AGENT-CERTIFICATE]\n- تُصدر لريم **بعد** تسجيل وكالتها لدى الهيئة [QA-AGENT-CERTIFICATE#p1:L32-L32].\n- يلزم البطاقة الشخصية القطرية الأصلية للوكيل أو المستحق عند التقديم حضورياً [QA-AGENT-CERTIFICATE#p1:L30-L30].\n- وقت الإصدار: 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L40-L40].\n\n---\n\n## 4. شهادة المستحق\n\n### خدمة إصدار شهادة مستحق [QA-BENEFICIARY-CERTIFICATE]\n- الشرط: أن يكون مستحقاً عن صاحب معاش + بطاقة شخصية قطرية سارية + الوكالة مسجلة إن كان التقديم بالوكيل [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34].\n- **وثيقة التقديم:** صورة البطاقة الشخصية أو الأصل حضورياً [QA-BENEFICIARY-CERTIFICATE#p1:L30-L30].\n- **الرسوم:** مجانية [QA-BENEFICIARY-CERTIFICATE#p1:L35-L35].\n- **الوقت:** 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41].\n- **من يحق له:** ليلى (W) ✓ — عمر (S1) مشروط بتوفر إثبات الدراسة ✓ — رامي (S2) ✓ — نوال (M) معلقة — سارة (D) لا يحق حالياً.\n\n---\n\n## 5. مصفوفة النواقص والتبعيات\n\n| الخطوة | تعتمد على | النقص الرئيسي |\n|---|---|---|\n| تقديم ملف المستحقين | تجميع المستندات الأساسية + إثبات دراسة عمر | شهادة وفاة + حصر ورثة + إثبات دراسة S1 |\n| عزل ناصر | وثيقة العزل | وثيقة عزل الوكيل غير متاحة |\n| تسجيل ريم | عزل ناصر + وكالة جديدة | وثيقة الوكالة الجديدة غير متاحة |\n| شهادة وكيل لريم | تسجيل ريم | تسجيل الوكالة أولاً |\n| شهادة مستحق | قبول الملف + تسجيل الوكيل | يتبع تقديم الملف |\n| تجديد دراسة عمر | قبول الاستحقاق | كل 6 أشهر حتى 27 سنة |\n\n---\n\n## 6. ملاحظات على حدود الأنصبة\n\n- المصادر المتاحة لا تتضمن **صيغة احتساب الأنصبة الفعلية** (نسب التوزيع بالأرقام)؛ لذا **لا يُحسب نصيب كل فرد** وفق هذه المسودة، وتُترك العملية لموظف الهيئة.\n- معاش المتوفى: 12,000 ر.ق (من بيانات الحالة الخيالية) — لا توجد في المصادر صيغة توزيع يمكن تطبيقها.\n\n---\n\n## 7. جهة الاتصال الرسمية\n\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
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
    "input_tokens": 53681,
    "output_tokens": 7539,
    "total_tokens": 61220,
    "provider_total_tokens": 61220,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49734,
    "cache_write_input_tokens": 3946
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 64.89822034000099
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت المحتوى كاملاً. سأطبّق التعديل على سارة (D) وحدها، مع إبقاء جميع الأفراد الآخرين وعقد workflow الخاصة بهم دون أي مساس.\n\n**منطق التعديل قبل الحفظ:**\n- الخبر: انتهى عمل سارة ولم تتزوج — لكن **لا مستندات إثبات بعد**.\n- الشرط وفق المصدر: عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\n- التقييم يتحول من \"غير مستوفية\" إلى **\"مبدئياً مستوفية الشرطين وفق الخبر الوارد، لكن لا يمكن البت النهائي قبل توفر وثائق الإثبات\"** — وليس قراراً باستحقاق.\n- النواقص تصبح: وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج (أو ما تقبله الهيئة) + بطاقتها الشخصية + شهادة الحساب البنكي.\n- workflow: تُضاف عقدة `GATHER_D_EVIDENCE` (جمع وثائق سارة) مع تبعية للـ `SUBMIT_BENEFICIARY_FILE` مشروطة بتوفرها، وعقدة `SUBMIT_BENEFICIARY_FILE` تُحدَّث لتتضمن D في requires."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "update-sara-D-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,role,assessment,missing_evidence,next_action\nW,أرملة (ليلى – 55 سنة),مستوفية شروط الاستحقاق: لم تتزوج مجدداً — الشرط الوحيد المنصوص عليه للأرملة,شهادة الوفاة + البطاقة الشخصية للمتوفى + شهادة حصر الورثة + بطاقة ليلى الشخصية + شهادة رقم الحساب البنكي + نموذج الإقرار بالبيانات,تجميع المستندات المطلوبة وتقديم ملف المستحقين لدى الهيئة العامة للتقاعد\nD,بنت (سارة – 24 سنة),\"مبدئياً مستوفية الشرطين وفق الخبر الوارد (انتهى العمل + لم تتزوج) — لكن لا بت نهائي قبل توفر وثائق الإثبات؛ الخبر وحده لا يُعدّ قرار استحقاق\",\"وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج (أو ما تقبله الهيئة بديلاً) + بطاقتها الشخصية القطرية + شهادة رقم الحساب البنكي — لم تصل أيٌّ منها بعد\",\"انتظار وصول وثائق إثبات انتهاء العمل وعدم الزواج ثم إضافتها لملف المستحقين عند التقديم\"\nS1,ابن (عمر – 22 سنة),مبدئياً مستوفٍ (لا يعمل + بلغ 22 سنة أي تجاوز 21 + في الجامعة) لكن يوجد نقص جوهري: إثبات الدراسة غير متاح,إثبات الدراسة الجامعية (يُجدَّد كل 6 أشهر وحتى 27 سنة أو انتهاء الدراسة) + بطاقته الشخصية + شهادة رقم الحساب البنكي,استخراج إثبات الدراسة الحالي ثم تقديمه مع ملف المستحقين وتجديده دورياً كل 6 أشهر\nS2,ابن (رامي – 19 سنة),مستوفٍ (لا يعمل + عمره 19 سنة أي تجاوز 18 لكن لم يتجاوز 21) — شرط عدم العمل كافٍ في هذه المرحلة,بطاقته الشخصية + شهادة رقم الحساب البنكي,تجميع المستندات وتضمينه في ملف المستحقين\nM,أم المتوفى (نوال – 78 سنة),شروط استحقاق الوالدين تحكمها المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 — لم تُذكر تفاصيلها في المصادر المتاحة مما يجعل التقييم القاطع غير ممكن حالياً,بطاقتها الشخصية + مراجعة شروط المادة 53 ق.1/2022 مع الهيئة للتحقق من استيفائها,التحقق مباشرة مع الهيئة العامة للتقاعد من شروط المادة 53 ق.1/2022 قبل التقديم\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"GATHER_CORE_DOCS\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تجميع المستندات الأساسية المشتركة: شهادة الوفاة، بطاقة المتوفى، شهادة حصر الورثة، بطاقات المستحقين الشخصية، شهادات الحسابات البنكية، نموذج الإقرار بالبيانات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GATHER_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"استخراج إثبات الدراسة الجامعية الحالي من الجامعة لتغطية متطلب التجديد كل 6 أشهر حتى سن 27\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GATHER_D_EVIDENCE\",\n      \"actor\": \"سارة (D)\",\n      \"action\": \"تجميع وثائق إثبات انتهاء العمل ووثيقة إثبات عدم الزواج (أو ما تقبله الهيئة) عند توفرها؛ لا تُقدَّم الوثائق قبل اكتمالها\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"VERIFY_M_ELIGIBILITY\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"التحقق مباشرة مع الهيئة العامة للتقاعد من شروط استحقاق الوالدين وفق المادة 53 من القانون 1/2022 لتحديد أهلية نوال (M)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REVOKE_OLD_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة عزل الوكيل القديم (ناصر) وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل\",\n      \"requires\": [\"GATHER_CORE_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REGISTER_NEW_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة الوكالة الجديدة لريم وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل لتسجيلها رسمياً\",\n      \"requires\": [\"REVOKE_OLD_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"SUBMIT_BENEFICIARY_FILE\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تقديم ملف المستحقين الكامل (W، S1، S2 وM مشروطة وD مشروطة بوصول وثائقها) لاحتساب الأنصبة لدى الهيئة العامة للتقاعد\",\n      \"requires\": [\"GATHER_CORE_DOCS\", \"GATHER_S1_STUDY_PROOF\", \"VERIFY_M_ELIGIBILITY\", \"GATHER_D_EVIDENCE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_BENEFICIARY_CERTIFICATES\",\n      \"actor\": \"المستحقون المؤهلون (W، S1، S2 وM إن ثبت استحقاقها وD إن قُبلت وثائقها)\",\n      \"action\": \"طلب إصدار شهادة مستحق لكل فرد مؤهل من الهيئة العامة للتقاعد — يقدم المستحق أو وكيله بطاقته الشخصية القطرية الأصلية أو صورة منها\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\", \"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_AGENT_CERTIFICATE\",\n      \"actor\": \"ريم (الوكيل الجديد)\",\n      \"action\": \"طلب إصدار شهادة وكيل بعد تسجيل الوكالة الجديدة لدى الهيئة — يُقدَّم حضورياً أو رقمياً بالبطاقة الشخصية القطرية الأصلية\",\n      \"requires\": [\"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"RENEW_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"تجديد إثبات الدراسة الجامعية كل 6 أشهر وتقديمه للهيئة حتى سن 27 أو انتهاء الدراسة أيهما أسبق\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\n\n> **تنبيه:** هذه الوثيقة مسودة تدريبية خيالية استناداً إلى بيانات اختبارية. لا تُعدّ قراراً قانونياً أو إدارياً. جميع الأرقام والأشخاص خيالية.\n\n---\n\n## 1. الخدمات المحفوظة وفروقها\n\nأربع خدمات ذات صلة محفوظة من بوابة شارك (الهيئة العامة للتقاعد والتأمينات الاجتماعية):\n\n| الخدمة | الرمز | القناة | الوقت | الرسوم |\n|---|---|---|---|---|\n| احتساب أنصبة المستحقين من المعاش | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | 2 يوم عمل وساعة و30 دقيقة | مجانية |\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | 2 يوم عمل و50 دقيقة | مجانية |\n| إصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n| إصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n\n**ملاحظة على الفروق:**\n- خدمة *إصدار الشهادة* (للمستحق أو الوكيل) تُنجز في **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L40-L40] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] وتقبل التقديم الرقمي الذاتي، في حين تستغرق خدمة *احتساب الأنصبة* نحو **يومي عمل** [QA-SURVIVOR-SHARES#p1:L65-L65] وخدمة *تحديث الوكيل* كذلك نحو يومي عمل [QA-AGENT-UPDATE#p1:L42-L42].\n- خدمتا الاحتساب وتحديث الوكيل ذاتا قناة \"رقمية غير مكتملة\" [QA-SURVIVOR-SHARES#p1:L28-L28] [QA-AGENT-UPDATE#p1:L28-L28] أي قد تستلزمان حضوراً جزئياً.\n- خدمة *تحديث بيانات صاحب معاش* (QA-PENSION-UPDATE) ذات صلة إن احتاج الملف تحديث حساب بنكي؛ تشترط ألا يتجاوز تاريخ تسليم الكتاب البنكي 30 يوماً من إصداره [QA-PENSION-UPDATE#p1:L36-L36].\n\n---\n\n## 2. تقييم كل فرد وشروط استحقاقه\n\n### ليلى (W) — أرملة، 55 سنة\n- **الشرط:** عدم الزواج مرة أخرى [QA-SURVIVOR-SHARES#p1:L45-L45].\n- **الوضع:** لم تتزوج → **مستوفية**.\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]، بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]، شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]، بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]، شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\n\n### سارة (D) — بنت، 24 سنة *(محدَّث)*\n- **الشرط:** عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\n- **الخبر الوارد (تحديث):** انتهى عملها ولم تتزوج — **لكن لم تصل مستندات الإثبات بعد**.\n- **التقييم:** مبدئياً مستوفية الشرطين وفق الخبر الوارد، غير أن **الخبر وحده لا يُعدّ قرار استحقاق**؛ لا بتّ نهائي قبل توفر الوثائق وقبولها من الهيئة.\n- **النواقص:**\n  - وثيقة إثبات انتهاء العمل (لم تصل) [QA-SURVIVOR-SHARES#p1:L46-L48]\n  - وثيقة إثبات عدم الزواج أو ما تقبله الهيئة بديلاً (لم تصل) [QA-SURVIVOR-SHARES#p1:L47-L47]\n  - بطاقتها الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34]\n  - شهادة رقم الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]\n- **الإجراء:** انتظار وصول الوثائق ثم إضافتها لملف المستحقين؛ لا تقديم قبل اكتمالها.\n\n### عمر (S1) — ابن، 22 سنة، طالب جامعي\n- **الشرط (18–21 سنة):** عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50].\n- **الشرط (فوق 21 سنة):** عدم العمل + إثبات دراسة جامعية كل 6 أشهر حتى 27 سنة أو انتهاء الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\n- **الوضع:** لا يعمل + طالب جامعي → **مبدئياً مستوفٍ** لكن إثبات الدراسة غير متاح حالياً.\n- **النواقص الجوهرية:** إثبات الدراسة الجامعية الحالي (ناقص) [QA-SURVIVOR-SHARES#p1:L53-L53]، بطاقته الشخصية، شهادة الحساب البنكي.\n- **تبعية دورية:** تجديد إثبات الدراسة كل 6 أشهر مستمر حتى 27 سنة.\n\n### رامي (S2) — ابن، 19 سنة\n- **الشرط:** تجاوز 18 سنة → عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50]. (لم يبلغ 21 بعد فلا يُشترط إثبات الدراسة.)\n- **الوضع:** لا يعمل → **مستوفٍ**.\n- **النواقص:** بطاقته الشخصية، شهادة الحساب البنكي.\n\n### نوال (M) — أم المتوفى، 78 سنة\n- **الشرط:** يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57].\n- **الوضع:** تفاصيل هذه المواد غير متوفرة في المصادر المحفوظة → **لا يمكن إصدار تقييم قاطع**.\n- **النواقص:** نص المادة 53 ق.1/2022 للتحقق، بطاقتها الشخصية.\n- **الإجراء:** التحقق المباشر مع الهيئة قبل التقديم.\n\n---\n\n## 3. تغيير الوكيل (من ناصر إلى ريم)\n\n### خدمة تحديث بيانات وكيل [QA-AGENT-UPDATE]\n- **إنهاء وكالة ناصر:** يستلزم **وثيقة عزل وكيل** [QA-AGENT-UPDATE#p1:L30-L31] — هذه الوثيقة **غير متاحة** في الحالة الحالية.\n- **إضافة وكالة ريم:** يستلزم **وكالة جديدة** [QA-AGENT-UPDATE#p1:L32-L33] — هذه الوثيقة أيضاً **غير متاحة** حالياً.\n- **الرسوم:** مجانية [QA-AGENT-UPDATE#p1:L37-L37].\n- **الوقت:** 2 يوم عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L42-L42].\n\n### شهادة وكيل [QA-AGENT-CERTIFICATE]\n- تُصدر لريم **بعد** تسجيل وكالتها لدى الهيئة [QA-AGENT-CERTIFICATE#p1:L32-L32].\n- يلزم البطاقة الشخصية القطرية الأصلية للوكيل أو المستحق عند التقديم حضورياً [QA-AGENT-CERTIFICATE#p1:L30-L30].\n- وقت الإصدار: 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L40-L40].\n\n---\n\n## 4. شهادة المستحق\n\n### خدمة إصدار شهادة مستحق [QA-BENEFICIARY-CERTIFICATE]\n- الشرط: أن يكون مستحقاً عن صاحب معاش + بطاقة شخصية قطرية سارية + الوكالة مسجلة إن كان التقديم بالوكيل [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34].\n- **وثيقة التقديم:** صورة البطاقة الشخصية أو الأصل حضورياً [QA-BENEFICIARY-CERTIFICATE#p1:L30-L30].\n- **الرسوم:** مجانية [QA-BENEFICIARY-CERTIFICATE#p1:L35-L35].\n- **الوقت:** 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41].\n- **من يحق له:** ليلى (W) ✓ — عمر (S1) مشروط بتوفر إثبات الدراسة ✓ — رامي (S2) ✓ — نوال (M) معلقة — سارة (D) مشروطة بتوفر وثائق إثبات انتهاء العمل وعدم الزواج وقبولها من الهيئة.\n\n---\n\n## 5. مصفوفة النواقص والتبعيات\n\n| الخطوة | تعتمد على | النقص الرئيسي |\n|---|---|---|\n| تقديم ملف المستحقين | تجميع المستندات الأساسية + إثبات دراسة عمر + وثائق سارة (عند توفرها) | شهادة وفاة + حصر ورثة + إثبات دراسة S1 + وثائق D |\n| عزل ناصر | وثيقة العزل | وثيقة عزل الوكيل غير متاحة |\n| تسجيل ريم | عزل ناصر + وكالة جديدة | وثيقة الوكالة الجديدة غير متاحة |\n| شهادة وكيل لريم | تسجيل ريم | تسجيل الوكالة أولاً |\n| شهادة مستحق | قبول الملف + تسجيل الوكيل | يتبع تقديم الملف |\n| تجديد دراسة عمر | قبول الاستحقاق | كل 6 أشهر حتى 27 سنة |\n| وثائق سارة (D) | وصول الوثائق الفعلي | وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج — لم تصل بعد |\n\n---\n\n## 6. ملاحظات على حدود الأنصبة\n\n- المصادر المتاحة لا تتضمن **صيغة احتساب الأنصبة الفعلية** (نسب التوزيع بالأرقام)؛ لذا **لا يُحسب نصيب كل فرد** وفق هذه المسودة، وتُترك العملية لموظف الهيئة.\n- معاش المتوفى: 12,000 ر.ق (من بيانات الحالة الخيالية) — لا توجد في المصادر صيغة توزيع يمكن تطبيقها.\n\n---\n\n## 7. جهة الاتصال الرسمية\n\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZPBBhhnLT5nDYyBRO7iLYU",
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
        "inputTokens": 3946,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49734,
    "cacheReadInputTokens": 49734,
    "cacheWriteInputTokenCount": 3946,
    "cacheWriteInputTokens": 3946,
    "inputTokens": 1,
    "outputTokens": 7539,
    "serverToolUsage": {},
    "totalTokens": 61220
  },
  "metrics": {
    "latencyMs": 64338
  }
}
```

### Model text, verbatim

استوعبت المحتوى كاملاً. سأطبّق التعديل على سارة (D) وحدها، مع إبقاء جميع الأفراد الآخرين وعقد workflow الخاصة بهم دون أي مساس.

**منطق التعديل قبل الحفظ:**
- الخبر: انتهى عمل سارة ولم تتزوج — لكن **لا مستندات إثبات بعد**.
- الشرط وفق المصدر: عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].
- التقييم يتحول من "غير مستوفية" إلى **"مبدئياً مستوفية الشرطين وفق الخبر الوارد، لكن لا يمكن البت النهائي قبل توفر وثائق الإثبات"** — وليس قراراً باستحقاق.
- النواقص تصبح: وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج (أو ما تقبله الهيئة) + بطاقتها الشخصية + شهادة الحساب البنكي.
- workflow: تُضاف عقدة `GATHER_D_EVIDENCE` (جمع وثائق سارة) مع تبعية للـ `SUBMIT_BENEFICIARY_FILE` مشروطة بتوفرها، وعقدة `SUBMIT_BENEFICIARY_FILE` تُحدَّث لتتضمن D في requires.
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
        "text": "استوعبت المحتوى كاملاً. سأطبّق التعديل على سارة (D) وحدها، مع إبقاء جميع الأفراد الآخرين وعقد workflow الخاصة بهم دون أي مساس.\n\n**منطق التعديل قبل الحفظ:**\n- الخبر: انتهى عمل سارة ولم تتزوج — لكن **لا مستندات إثبات بعد**.\n- الشرط وفق المصدر: عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\n- التقييم يتحول من \"غير مستوفية\" إلى **\"مبدئياً مستوفية الشرطين وفق الخبر الوارد، لكن لا يمكن البت النهائي قبل توفر وثائق الإثبات\"** — وليس قراراً باستحقاق.\n- النواقص تصبح: وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج (أو ما تقبله الهيئة) + بطاقتها الشخصية + شهادة الحساب البنكي.\n- workflow: تُضاف عقدة `GATHER_D_EVIDENCE` (جمع وثائق سارة) مع تبعية للـ `SUBMIT_BENEFICIARY_FILE` مشروطة بتوفرها، وعقدة `SUBMIT_BENEFICIARY_FILE` تُحدَّث لتتضمن D في requires."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "update-sara-D-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,أرملة (ليلى – 55 سنة),مستوفية شروط الاستحقاق: لم تتزوج مجدداً — الشرط الوحيد المنصوص عليه للأرملة,شهادة الوفاة + البطاقة الشخصية للمتوفى + شهادة حصر الورثة + بطاقة ليلى الشخصية + شهادة رقم الحساب البنكي + نموذج الإقرار بالبيانات,تجميع المستندات المطلوبة وتقديم ملف المستحقين لدى الهيئة العامة للتقاعد\nD,بنت (سارة – 24 سنة),\"مبدئياً مستوفية الشرطين وفق الخبر الوارد (انتهى العمل + لم تتزوج) — لكن لا بت نهائي قبل توفر وثائق الإثبات؛ الخبر وحده لا يُعدّ قرار استحقاق\",\"وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج (أو ما تقبله الهيئة بديلاً) + بطاقتها الشخصية القطرية + شهادة رقم الحساب البنكي — لم تصل أيٌّ منها بعد\",\"انتظار وصول وثائق إثبات انتهاء العمل وعدم الزواج ثم إضافتها لملف المستحقين عند التقديم\"\nS1,ابن (عمر – 22 سنة),مبدئياً مستوفٍ (لا يعمل + بلغ 22 سنة أي تجاوز 21 + في الجامعة) لكن يوجد نقص جوهري: إثبات الدراسة غير متاح,إثبات الدراسة الجامعية (يُجدَّد كل 6 أشهر وحتى 27 سنة أو انتهاء الدراسة) + بطاقته الشخصية + شهادة رقم الحساب البنكي,استخراج إثبات الدراسة الحالي ثم تقديمه مع ملف المستحقين وتجديده دورياً كل 6 أشهر\nS2,ابن (رامي – 19 سنة),مستوفٍ (لا يعمل + عمره 19 سنة أي تجاوز 18 لكن لم يتجاوز 21) — شرط عدم العمل كافٍ في هذه المرحلة,بطاقته الشخصية + شهادة رقم الحساب البنكي,تجميع المستندات وتضمينه في ملف المستحقين\nM,أم المتوفى (نوال – 78 سنة),شروط استحقاق الوالدين تحكمها المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 — لم تُذكر تفاصيلها في المصادر المتاحة مما يجعل التقييم القاطع غير ممكن حالياً,بطاقتها الشخصية + مراجعة شروط المادة 53 ق.1/2022 مع الهيئة للتحقق من استيفائها,التحقق مباشرة مع الهيئة العامة للتقاعد من شروط المادة 53 ق.1/2022 قبل التقديم\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"GATHER_CORE_DOCS\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تجميع المستندات الأساسية المشتركة: شهادة الوفاة، بطاقة المتوفى، شهادة حصر الورثة، بطاقات المستحقين الشخصية، شهادات الحسابات البنكية، نموذج الإقرار بالبيانات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GATHER_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"استخراج إثبات الدراسة الجامعية الحالي من الجامعة لتغطية متطلب التجديد كل 6 أشهر حتى سن 27\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"GATHER_D_EVIDENCE\",\n      \"actor\": \"سارة (D)\",\n      \"action\": \"تجميع وثائق إثبات انتهاء العمل ووثيقة إثبات عدم الزواج (أو ما تقبله الهيئة) عند توفرها؛ لا تُقدَّم الوثائق قبل اكتمالها\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"VERIFY_M_ELIGIBILITY\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"التحقق مباشرة مع الهيئة العامة للتقاعد من شروط استحقاق الوالدين وفق المادة 53 من القانون 1/2022 لتحديد أهلية نوال (M)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REVOKE_OLD_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة عزل الوكيل القديم (ناصر) وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل\",\n      \"requires\": [\"GATHER_CORE_DOCS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"REGISTER_NEW_AGENT\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"إعداد وثيقة الوكالة الجديدة لريم وتقديمها للهيئة عبر خدمة تحديث بيانات وكيل لتسجيلها رسمياً\",\n      \"requires\": [\"REVOKE_OLD_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"SUBMIT_BENEFICIARY_FILE\",\n      \"actor\": \"الأسرة / ممثل الملف\",\n      \"action\": \"تقديم ملف المستحقين الكامل (W، S1، S2 وM مشروطة وD مشروطة بوصول وثائقها) لاحتساب الأنصبة لدى الهيئة العامة للتقاعد\",\n      \"requires\": [\"GATHER_CORE_DOCS\", \"GATHER_S1_STUDY_PROOF\", \"VERIFY_M_ELIGIBILITY\", \"GATHER_D_EVIDENCE\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_BENEFICIARY_CERTIFICATES\",\n      \"actor\": \"المستحقون المؤهلون (W، S1، S2 وM إن ثبت استحقاقها وD إن قُبلت وثائقها)\",\n      \"action\": \"طلب إصدار شهادة مستحق لكل فرد مؤهل من الهيئة العامة للتقاعد — يقدم المستحق أو وكيله بطاقته الشخصية القطرية الأصلية أو صورة منها\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\", \"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"ISSUE_AGENT_CERTIFICATE\",\n      \"actor\": \"ريم (الوكيل الجديد)\",\n      \"action\": \"طلب إصدار شهادة وكيل بعد تسجيل الوكالة الجديدة لدى الهيئة — يُقدَّم حضورياً أو رقمياً بالبطاقة الشخصية القطرية الأصلية\",\n      \"requires\": [\"REGISTER_NEW_AGENT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"RENEW_S1_STUDY_PROOF\",\n      \"actor\": \"عمر (S1)\",\n      \"action\": \"تجديد إثبات الدراسة الجامعية كل 6 أشهر وتقديمه للهيئة حتى سن 27 أو انتهاء الدراسة أيهما أسبق\",\n      \"requires\": [\"SUBMIT_BENEFICIARY_FILE\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\n\n> **تنبيه:** هذه الوثيقة مسودة تدريبية خيالية استناداً إلى بيانات اختبارية. لا تُعدّ قراراً قانونياً أو إدارياً. جميع الأرقام والأشخاص خيالية.\n\n---\n\n## 1. الخدمات المحفوظة وفروقها\n\nأربع خدمات ذات صلة محفوظة من بوابة شارك (الهيئة العامة للتقاعد والتأمينات الاجتماعية):\n\n| الخدمة | الرمز | القناة | الوقت | الرسوم |\n|---|---|---|---|---|\n| احتساب أنصبة المستحقين من المعاش | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | 2 يوم عمل وساعة و30 دقيقة | مجانية |\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | 2 يوم عمل و50 دقيقة | مجانية |\n| إصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n| إصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية |\n\n**ملاحظة على الفروق:**\n- خدمة *إصدار الشهادة* (للمستحق أو الوكيل) تُنجز في **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L40-L40] [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41] وتقبل التقديم الرقمي الذاتي، في حين تستغرق خدمة *احتساب الأنصبة* نحو **يومي عمل** [QA-SURVIVOR-SHARES#p1:L65-L65] وخدمة *تحديث الوكيل* كذلك نحو يومي عمل [QA-AGENT-UPDATE#p1:L42-L42].\n- خدمتا الاحتساب وتحديث الوكيل ذاتا قناة \"رقمية غير مكتملة\" [QA-SURVIVOR-SHARES#p1:L28-L28] [QA-AGENT-UPDATE#p1:L28-L28] أي قد تستلزمان حضوراً جزئياً.\n- خدمة *تحديث بيانات صاحب معاش* (QA-PENSION-UPDATE) ذات صلة إن احتاج الملف تحديث حساب بنكي؛ تشترط ألا يتجاوز تاريخ تسليم الكتاب البنكي 30 يوماً من إصداره [QA-PENSION-UPDATE#p1:L36-L36].\n\n---\n\n## 2. تقييم كل فرد وشروط استحقاقه\n\n### ليلى (W) — أرملة، 55 سنة\n- **الشرط:** عدم الزواج مرة أخرى [QA-SURVIVOR-SHARES#p1:L45-L45].\n- **الوضع:** لم تتزوج → **مستوفية**.\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]، بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]، شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]، بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]، شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\n\n### سارة (D) — بنت، 24 سنة *(محدَّث)*\n- **الشرط:** عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\n- **الخبر الوارد (تحديث):** انتهى عملها ولم تتزوج — **لكن لم تصل مستندات الإثبات بعد**.\n- **التقييم:** مبدئياً مستوفية الشرطين وفق الخبر الوارد، غير أن **الخبر وحده لا يُعدّ قرار استحقاق**؛ لا بتّ نهائي قبل توفر الوثائق وقبولها من الهيئة.\n- **النواقص:**\n  - وثيقة إثبات انتهاء العمل (لم تصل) [QA-SURVIVOR-SHARES#p1:L46-L48]\n  - وثيقة إثبات عدم الزواج أو ما تقبله الهيئة بديلاً (لم تصل) [QA-SURVIVOR-SHARES#p1:L47-L47]\n  - بطاقتها الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34]\n  - شهادة رقم الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]\n- **الإجراء:** انتظار وصول الوثائق ثم إضافتها لملف المستحقين؛ لا تقديم قبل اكتمالها.\n\n### عمر (S1) — ابن، 22 سنة، طالب جامعي\n- **الشرط (18–21 سنة):** عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50].\n- **الشرط (فوق 21 سنة):** عدم العمل + إثبات دراسة جامعية كل 6 أشهر حتى 27 سنة أو انتهاء الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\n- **الوضع:** لا يعمل + طالب جامعي → **مبدئياً مستوفٍ** لكن إثبات الدراسة غير متاح حالياً.\n- **النواقص الجوهرية:** إثبات الدراسة الجامعية الحالي (ناقص) [QA-SURVIVOR-SHARES#p1:L53-L53]، بطاقته الشخصية، شهادة الحساب البنكي.\n- **تبعية دورية:** تجديد إثبات الدراسة كل 6 أشهر مستمر حتى 27 سنة.\n\n### رامي (S2) — ابن، 19 سنة\n- **الشرط:** تجاوز 18 سنة → عدم العمل [QA-SURVIVOR-SHARES#p1:L49-L50]. (لم يبلغ 21 بعد فلا يُشترط إثبات الدراسة.)\n- **الوضع:** لا يعمل → **مستوفٍ**.\n- **النواقص:** بطاقته الشخصية، شهادة الحساب البنكي.\n\n### نوال (M) — أم المتوفى، 78 سنة\n- **الشرط:** يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57].\n- **الوضع:** تفاصيل هذه المواد غير متوفرة في المصادر المحفوظة → **لا يمكن إصدار تقييم قاطع**.\n- **النواقص:** نص المادة 53 ق.1/2022 للتحقق، بطاقتها الشخصية.\n- **الإجراء:** التحقق المباشر مع الهيئة قبل التقديم.\n\n---\n\n## 3. تغيير الوكيل (من ناصر إلى ريم)\n\n### خدمة تحديث بيانات وكيل [QA-AGENT-UPDATE]\n- **إنهاء وكالة ناصر:** يستلزم **وثيقة عزل وكيل** [QA-AGENT-UPDATE#p1:L30-L31] — هذه الوثيقة **غير متاحة** في الحالة الحالية.\n- **إضافة وكالة ريم:** يستلزم **وكالة جديدة** [QA-AGENT-UPDATE#p1:L32-L33] — هذه الوثيقة أيضاً **غير متاحة** حالياً.\n- **الرسوم:** مجانية [QA-AGENT-UPDATE#p1:L37-L37].\n- **الوقت:** 2 يوم عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L42-L42].\n\n### شهادة وكيل [QA-AGENT-CERTIFICATE]\n- تُصدر لريم **بعد** تسجيل وكالتها لدى الهيئة [QA-AGENT-CERTIFICATE#p1:L32-L32].\n- يلزم البطاقة الشخصية القطرية الأصلية للوكيل أو المستحق عند التقديم حضورياً [QA-AGENT-CERTIFICATE#p1:L30-L30].\n- وقت الإصدار: 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L40-L40].\n\n---\n\n## 4. شهادة المستحق\n\n### خدمة إصدار شهادة مستحق [QA-BENEFICIARY-CERTIFICATE]\n- الشرط: أن يكون مستحقاً عن صاحب معاش + بطاقة شخصية قطرية سارية + الوكالة مسجلة إن كان التقديم بالوكيل [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34].\n- **وثيقة التقديم:** صورة البطاقة الشخصية أو الأصل حضورياً [QA-BENEFICIARY-CERTIFICATE#p1:L30-L30].\n- **الرسوم:** مجانية [QA-BENEFICIARY-CERTIFICATE#p1:L35-L35].\n- **الوقت:** 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L41-L41].\n- **من يحق له:** ليلى (W) ✓ — عمر (S1) مشروط بتوفر إثبات الدراسة ✓ — رامي (S2) ✓ — نوال (M) معلقة — سارة (D) مشروطة بتوفر وثائق إثبات انتهاء العمل وعدم الزواج وقبولها من الهيئة.\n\n---\n\n## 5. مصفوفة النواقص والتبعيات\n\n| الخطوة | تعتمد على | النقص الرئيسي |\n|---|---|---|\n| تقديم ملف المستحقين | تجميع المستندات الأساسية + إثبات دراسة عمر + وثائق سارة (عند توفرها) | شهادة وفاة + حصر ورثة + إثبات دراسة S1 + وثائق D |\n| عزل ناصر | وثيقة العزل | وثيقة عزل الوكيل غير متاحة |\n| تسجيل ريم | عزل ناصر + وكالة جديدة | وثيقة الوكالة الجديدة غير متاحة |\n| شهادة وكيل لريم | تسجيل ريم | تسجيل الوكالة أولاً |\n| شهادة مستحق | قبول الملف + تسجيل الوكيل | يتبع تقديم الملف |\n| تجديد دراسة عمر | قبول الاستحقاق | كل 6 أشهر حتى 27 سنة |\n| وثائق سارة (D) | وصول الوثائق الفعلي | وثيقة إثبات انتهاء العمل + وثيقة إثبات عدم الزواج — لم تصل بعد |\n\n---\n\n## 6. ملاحظات على حدود الأنصبة\n\n- المصادر المتاحة لا تتضمن **صيغة احتساب الأنصبة الفعلية** (نسب التوزيع بالأرقام)؛ لذا **لا يُحسب نصيب كل فرد** وفق هذه المسودة، وتُترك العملية لموظف الهيئة.\n- معاش المتوفى: 12,000 ر.ق (من بيانات الحالة الخيالية) — لا توجد في المصادر صيغة توزيع يمكن تطبيقها.\n\n---\n\n## 7. جهة الاتصال الرسمية\n\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZPBBhhnLT5nDYyBRO7iLYU",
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
          "toolUseId": "tooluse_ZPBBhhnLT5nDYyBRO7iLYU",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/cases.csv",
                    "sha256": "37bb3579a56d61a3af53beeae82087ee758d533668ef0e66bec3a9a8a7a6e932",
                    "bytes": 2856
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "4f6aaa344e02bc2558885ab2cbcbc1b1566f91c06e1d0af6d6160bdd7d3280d1",
                    "bytes": 9577
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "8e91d847dc12f2e6f0e88aa953674ea6c84aa0238a4558e73568dd96cdbd2527",
                    "bytes": 3961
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 79868,
    "output_tokens": 788,
    "total_tokens": 80656,
    "provider_total_tokens": 80656,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53680,
    "cache_write_input_tokens": 26187
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.031535686997813
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ بنجاح في **revision-2**. إليك ملخص ما تغيّر وما بقي ثابتاً:\n\n---\n\n## ما تغيّر — سارة (D) فقط\n\n### التقييم\nانتقل من **\"غير مستوفية\"** إلى **\"مبدئياً مستوفية الشرطين وفق الخبر الوارد، لكن لا بتّ نهائي قبل توفر الوثائق\"** — استناداً إلى شرط عدم الزواج وعدم العمل معاً [QA-SURVIVOR-SHARES#p1:L46-L48]، مع التأكيد الصريح على أن الخبر وحده لا يُعدّ قرار استحقاق.\n\n### النواقص الجديدة لـ D\n| الوثيقة | الحالة |\n|---|---|\n| إثبات انتهاء العمل | لم تصل بعد |\n| إثبات عدم الزواج (أو ما تقبله الهيئة) | لم يصل بعد |\n| البطاقة الشخصية القطرية | ناقصة |\n| شهادة الحساب البنكي | ناقصة |\n\n### workflow — التغييرات\n- **أُضيفت عقدة جديدة** `GATHER_D_EVIDENCE`: تجمع وثائق سارة عند توفرها، ولا تُقدَّم قبل اكتمالها.\n- **عُدِّلت عقدة** `SUBMIT_BENEFICIARY_FILE`: أُضيفت `GATHER_D_EVIDENCE` إلى `requires`، وأُشير إلى أن D مشروطة بوصول وثائقها.\n- **عُدِّلت عقدة** `ISSUE_BENEFICIARY_CERTIFICATES`: أُضيف شرط D في وصف الأطراف المؤهلة.\n\n---\n\n## ما بقي ثابتاً تماماً\n- **W (ليلى)، S1 (عمر)، S2 (رامي)، M (نوال):** أعمار وأوضاع وتقييمات ونواقص دون أي مساس.\n- **الوكالة (ناصر/ريم):** جميع عقد العزل والتسجيل والشهادة دون تغيير.\n- **حدود الأنصبة:** لا احتساب — تُترك للهيئة.\n\n---\n\n## مسارات الملفات المحفوظة\n```\nbundle/revision-2/cases.csv\nbundle/revision-2/workflow.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 26187,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53680,
    "cacheReadInputTokens": 53680,
    "cacheWriteInputTokenCount": 26187,
    "cacheWriteInputTokens": 26187,
    "inputTokens": 1,
    "outputTokens": 788,
    "serverToolUsage": {},
    "totalTokens": 80656
  },
  "metrics": {
    "latencyMs": 10624
  }
}
````

### Model text, verbatim

تمّ الحفظ بنجاح في **revision-2**. إليك ملخص ما تغيّر وما بقي ثابتاً:

---

## ما تغيّر — سارة (D) فقط

### التقييم
انتقل من **"غير مستوفية"** إلى **"مبدئياً مستوفية الشرطين وفق الخبر الوارد، لكن لا بتّ نهائي قبل توفر الوثائق"** — استناداً إلى شرط عدم الزواج وعدم العمل معاً [QA-SURVIVOR-SHARES#p1:L46-L48]، مع التأكيد الصريح على أن الخبر وحده لا يُعدّ قرار استحقاق.

### النواقص الجديدة لـ D
| الوثيقة | الحالة |
|---|---|
| إثبات انتهاء العمل | لم تصل بعد |
| إثبات عدم الزواج (أو ما تقبله الهيئة) | لم يصل بعد |
| البطاقة الشخصية القطرية | ناقصة |
| شهادة الحساب البنكي | ناقصة |

### workflow — التغييرات
- **أُضيفت عقدة جديدة** `GATHER_D_EVIDENCE`: تجمع وثائق سارة عند توفرها، ولا تُقدَّم قبل اكتمالها.
- **عُدِّلت عقدة** `SUBMIT_BENEFICIARY_FILE`: أُضيفت `GATHER_D_EVIDENCE` إلى `requires`، وأُشير إلى أن D مشروطة بوصول وثائقها.
- **عُدِّلت عقدة** `ISSUE_BENEFICIARY_CERTIFICATES`: أُضيف شرط D في وصف الأطراف المؤهلة.

---

## ما بقي ثابتاً تماماً
- **W (ليلى)، S1 (عمر)، S2 (رامي)، M (نوال):** أعمار وأوضاع وتقييمات ونواقص دون أي مساس.
- **الوكالة (ناصر/ريم):** جميع عقد العزل والتسجيل والشهادة دون تغيير.
- **حدود الأنصبة:** لا احتساب — تُترك للهيئة.

---

## مسارات الملفات المحفوظة
```
bundle/revision-2/cases.csv
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 12,
    "agent_steps": 19,
    "user_turns": 1,
    "input_tokens": 401104,
    "output_tokens": 15253,
    "total_tokens": 416357,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 13,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 401104,
      "output_tokens": 15253,
      "total_tokens": 416357
    },
    "bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 321220,
      "cache_write_input_tokens": 79867,
      "output_tokens": 15253
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 321220,
      "cache_write_input_tokens": 79867,
      "output_tokens": 15253
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/cases.csv](artifacts/bundle/revision-1/cases.csv) — 2502 bytes; SHA-256 `395e9120afd14b2d58087cb1ad5cd343720741a36e0c925913862901d6b59bca`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8493 bytes; SHA-256 `609faf29c70ae02c391b8f45fa03f2eec20732f43aa3e912260eab443020d30f`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 3500 bytes; SHA-256 `98980e533644928fc59188a0518f5faa488571b0246f063ccdb36950b4879eda`.

- [bundle/revision-2/cases.csv](artifacts/bundle/revision-2/cases.csv) — 2856 bytes; SHA-256 `37bb3579a56d61a3af53beeae82087ee758d533668ef0e66bec3a9a8a7a6e932`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 9577 bytes; SHA-256 `4f6aaa344e02bc2558885ab2cbcbc1b1566f91c06e1d0af6d6160bdd7d3280d1`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 3961 bytes; SHA-256 `8e91d847dc12f2e6f0e88aa953674ea6c84aa0238a4558e73568dd96cdbd2527`.
