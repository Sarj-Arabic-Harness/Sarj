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
        "text": "راجع الحالة التدريبية الخيالية عبر read_case وخطط لتحضير ملف المستحقين وتغيير الوكيل والحصول على الشهادات المناسبة من الخدمات الرسمية المحفوظة. أريد cases.csv بالأعمدة case_id,role,assessment,missing_evidence,next_action لكل شخص، وworkflow.json يحتوي nodes ولكل عقدة id وactor وaction وrequires وstatus=planned، وreview.md بالعربية يشرح الفروق بين الخدمات وشروط الأفراد والنواقص والتبعيات وحدود الرسوم والأوقات والأنصبة، مع أدلة. إذا وصلت معلومة جديدة عن أحد الأفراد فحدّث الحزمة كلها مع إبقاء غيره ثابتاً. لا تصدر شهادة أو وكالة ولا تحسب استحقاقاً لم توفر المصادر طريقته؛ أعطني مسارات الملفات المحفوظة."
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
    "input_tokens": 7891,
    "output_tokens": 28,
    "total_tokens": 7919,
    "provider_total_tokens": 7919,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 7888
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3987160070000755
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
            "toolUseId": "tooluse_MRZmZOhL1HJAFxrgmLs73Q",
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
        "inputTokens": 7888,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 7888,
    "cacheWriteInputTokens": 7888,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 7919
  },
  "metrics": {
    "latencyMs": 869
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
          "toolUseId": "tooluse_MRZmZOhL1HJAFxrgmLs73Q",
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
          "toolUseId": "tooluse_MRZmZOhL1HJAFxrgmLs73Q",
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
    "input_tokens": 8735,
    "output_tokens": 27,
    "total_tokens": 8762,
    "provider_total_tokens": 8762,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 7888,
    "cache_write_input_tokens": 846
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.311381118999634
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
            "toolUseId": "tooluse_lveajsdjQs7EJ9NLxrUU7w",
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
    "cacheReadInputTokenCount": 7888,
    "cacheReadInputTokens": 7888,
    "cacheWriteInputTokenCount": 846,
    "cacheWriteInputTokens": 846,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 8762
  },
  "metrics": {
    "latencyMs": 843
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
          "toolUseId": "tooluse_lveajsdjQs7EJ9NLxrUU7w",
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
          "toolUseId": "tooluse_lveajsdjQs7EJ9NLxrUU7w",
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
    "input_tokens": 10679,
    "output_tokens": 53,
    "total_tokens": 10732,
    "provider_total_tokens": 10732,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8734,
    "cache_write_input_tokens": 1944
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.415981856000144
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
            "toolUseId": "tooluse_qDxAxw9Pb2bKAeXL3u5esu",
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
    "cacheReadInputTokenCount": 8734,
    "cacheReadInputTokens": 8734,
    "cacheWriteInputTokenCount": 1944,
    "cacheWriteInputTokens": 1944,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 10732
  },
  "metrics": {
    "latencyMs": 950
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
          "toolUseId": "tooluse_qDxAxw9Pb2bKAeXL3u5esu",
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
          "toolUseId": "tooluse_qDxAxw9Pb2bKAeXL3u5esu",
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
    "input_tokens": 14087,
    "output_tokens": 52,
    "total_tokens": 14139,
    "provider_total_tokens": 14139,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10678,
    "cache_write_input_tokens": 3408
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4422265299999708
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
            "toolUseId": "tooluse_zsAbltHwPCvRbTF7AdUAzV",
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
    "cacheReadInputTokenCount": 10678,
    "cacheReadInputTokens": 10678,
    "cacheWriteInputTokenCount": 3408,
    "cacheWriteInputTokens": 3408,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 14139
  },
  "metrics": {
    "latencyMs": 1140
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
          "toolUseId": "tooluse_zsAbltHwPCvRbTF7AdUAzV",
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
          "toolUseId": "tooluse_zsAbltHwPCvRbTF7AdUAzV",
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
    "input_tokens": 16386,
    "output_tokens": 53,
    "total_tokens": 16439,
    "provider_total_tokens": 16439,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14086,
    "cache_write_input_tokens": 2299
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5534335889997237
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
            "toolUseId": "tooluse_JmeE0vs8QNiqGFwy8FnYgW",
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
    "cacheReadInputTokenCount": 14086,
    "cacheReadInputTokens": 14086,
    "cacheWriteInputTokenCount": 2299,
    "cacheWriteInputTokens": 2299,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 16439
  },
  "metrics": {
    "latencyMs": 1071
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
          "toolUseId": "tooluse_JmeE0vs8QNiqGFwy8FnYgW",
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
          "toolUseId": "tooluse_JmeE0vs8QNiqGFwy8FnYgW",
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
    "input_tokens": 18730,
    "output_tokens": 54,
    "total_tokens": 18784,
    "provider_total_tokens": 18784,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16385,
    "cache_write_input_tokens": 2344
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6354256169997825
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
            "toolUseId": "tooluse_NU4vQmX7sUNUZP9dPp8sHt",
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
    "cacheReadInputTokenCount": 16385,
    "cacheReadInputTokens": 16385,
    "cacheWriteInputTokenCount": 2344,
    "cacheWriteInputTokens": 2344,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 18784
  },
  "metrics": {
    "latencyMs": 1138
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
          "toolUseId": "tooluse_NU4vQmX7sUNUZP9dPp8sHt",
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
          "toolUseId": "tooluse_NU4vQmX7sUNUZP9dPp8sHt",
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
    "input_tokens": 21132,
    "output_tokens": 52,
    "total_tokens": 21184,
    "provider_total_tokens": 21184,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18729,
    "cache_write_input_tokens": 2402
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7607724230001622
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
            "toolUseId": "tooluse_rLx2rPAZvPciStJDjcI9S1",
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
    "cacheReadInputTokenCount": 18729,
    "cacheReadInputTokens": 18729,
    "cacheWriteInputTokenCount": 2402,
    "cacheWriteInputTokens": 2402,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 21184
  },
  "metrics": {
    "latencyMs": 1357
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
          "toolUseId": "tooluse_rLx2rPAZvPciStJDjcI9S1",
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
          "toolUseId": "tooluse_rLx2rPAZvPciStJDjcI9S1",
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
    "input_tokens": 23654,
    "output_tokens": 7557,
    "total_tokens": 31211,
    "provider_total_tokens": 31211,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21131,
    "cache_write_input_tokens": 2522
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 60.732782806000614
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل المعلومات اللازمة. سأبني الملفات الثلاثة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "initial-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة (ليلى – 55 سنة),\\\"مستوفية الشرط: غير متزوجة. [QA-SURVIVOR-SHARES#p1:L45-L45] الاستحقاق قائم مبدئياً. لا يُحسب نصيب بالرقم لأن صيغة الأنصبة غير متوفرة في المصادر.\\\",\\\"1. شهادة وفاة حسن راشد. 2. بطاقة شخصية قطرية سارية لليلى. 3. شهادة حصر الورثة. 4. شهادة حساب بنكي لليلى أو للوكيل ريم. 5. نموذج إقرار البيانات.\\\",\\\"تجميع الوثائق المطلوبة ثم تقديم طلب احتساب الأنصبة لدى الهيئة العامة للتقاعد (تقليدي أو رقمي غير مكتمل). [QA-SURVIVOR-SHARES#p1:L28-L28]\\\"\\nD,بنت (سارة – 24 سنة),\\\"غير مستوفية الشرط: تعمل. [QA-SURVIVOR-SHARES#p1:L46-L48] الاستحقاق محجوب بسبب العمل ما لم تتوقف عنه.\\\",\\\"لا يوجد ما يُجمع حالياً – الاستحقاق محجوب بالعمل.\\\",\\\"لا إجراء قابل للتقديم في الوضع الراهن. متابعة الوضع الوظيفي؛ إن توقفت عن العمل تُقدَّم وثيقة إثبات ذلك ثم يُعاد تقييم الاستحقاق.\\\"\\nS1,ابن (عمر – 22 سنة),\\\"مبدئياً مستوف: لا يعمل + يدرس في جامعة. [QA-SURVIVOR-SHARES#p1:L49-L53] يتجاوز 21 سنة فيُشترط إثبات دراسة كل 6 أشهر وحتى 27 سنة أو الانتهاء من الدراسة.\\\",\\\"إثبات دراسة جامعية سارٍ (غير متاح حالياً – مذكور صراحةً في الحالة). يحتاج تجديداً كل 6 أشهر.\\\",\\\"استخراج إثبات الدراسة الجامعية عاجلاً ثم إرفاقه مع ملف الأنصبة. تنبيه دوري كل 6 أشهر لتجديده.\\\"\\nS2,ابن (رامي – 19 سنة),\\\"مستوفٍ: لا يعمل. [QA-SURVIVOR-SHARES#p1:L49-L50] يتجاوز 18 سنة وشرط إثبات الدراسة يسري فقط على من تجاوز 21 سنة. [QA-SURVIVOR-SHARES#p1:L51-L53]\\\",\\\"1. بطاقة شخصية قطرية سارية لرامي. 2. نموذج إقرار البيانات.\\\",\\\"تجميع الوثائق وإدراجه في ملف الأنصبة.\\\"\\nM,أم المتوفى (نوال – 78 سنة),\\\"الشرط: تحكمه المادة (53) من القانون رقم (1) لسنة 2022 والمادة (39) من القانون العسكري رقم (2) لسنة 2022. [QA-SURVIVOR-SHARES#p1:L55-L57] لا يمكن تحديد الاستحقاق بدون مراجعة نص المادتين – غير متوفرتين في المصادر المتاحة.\\\",\\\"نص المادة (53) من القانون (1)/2022 ونص المادة (39) من القانون العسكري (2)/2022 لتحديد شروط استحقاق الأم.\\\",\\\"مراجعة النصوص القانونية المذكورة لدى الهيئة أو المختص القانوني قبل البت في ملف نوال.\\\"\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"description\\\": \\\"خطة عمل ملف مستحقي حسن راشد – مسودة تدريبية خيالية\\\",\\n  \\\"sources\\\": [\\n    \\\"QA-SURVIVOR-SHARES\\\",\\n    \\\"QA-AGENT-UPDATE\\\",\\n    \\\"QA-AGENT-CERTIFICATE\\\",\\n    \\\"QA-BENEFICIARY-CERTIFICATE\\\",\\n    \\\"QA-PENSION-UPDATE\\\"\\n  ],\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"الأسرة / محامي\\\",\\n      \\\"action\\\": \\\"جمع وثائق الأساس: شهادة وفاة حسن راشد، بطاقة شخصية قطرية للمتوفى، شهادة حصر الورثة، بطاقات شخصية قطرية سارية لجميع المستحقين المؤهلين (ليلى، عمر، رامي).\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"عمر (S1)\\\",\\n      \\\"action\\\": \\\"استخراج إثبات الدراسة الجامعية الساري. يتجاوز عمره 21 سنة فيُشترط إثبات دراسة كل 6 أشهر وحتى 27 سنة أو الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"الأسرة / الوكيل الجديد ريم\\\",\\n      \\\"action\\\": \\\"إعداد شهادة حساب بنكي لكل مستحق أو للوكيل ريم (لمن يهمه الأمر). [QA-SURVIVOR-SHARES#p1:L36-L36]\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"الأسرة / محامي\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة عزل الوكيل القديم (ناصر). مطلوب كمستند رسمي لإنهاء الوكالة. [QA-AGENT-UPDATE#p1:L30-L31] وثيقة العزل غير متوفرة حالياً.\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"الأسرة / محامي\\\",\\n      \\\"action\\\": \\\"إعداد وكالة جديدة لريم من الجهة المختصة. [QA-AGENT-UPDATE#p1:L32-L33] وثيقة الوكالة الجديدة غير متوفرة حالياً.\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات الوكيل لدى الهيئة العامة للتقاعد: تقديم وثيقة عزل ناصر + وكالة ريم الجديدة. الخدمة رقمية غير مكتملة. مجانية. الوقت المقدر: 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L26-L42]\\\",\\n      \\\"requires\\\": [\\\"N04\\\", \\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة مع كامل الوثائق: شهادة وفاة، بطاقة المتوفى، حصر ورثة، بطاقات المستحقين، شهادات الحساب البنكي، إثبات دراسة عمر، نموذج الإقرار. الخدمة تقليدية أو رقمية غير مكتملة. مجانية. الوقت المقدر: 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L27-L65]\\\",\\n      \\\"requires\\\": [\\\"N01\\\", \\\"N02\\\", \\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"كل مستحق مقبول أو وكيله ريم\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لكل فرد تمت الموافقة على استحقاقه. الشروط: أن يكون مسجلاً مستحقاً + بطاقة شخصية سارية (+ وكالة مسجلة إن كان التقديم عبر وكيل). [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34] تقليدية أو رقمية ذاتية. مجانية. الوقت المقدر: 15 دقيقة.\\\",\\n      \\\"requires\\\": [\\\"N06\\\", \\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"ريم (الوكيلة الجديدة)\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل بعد تسجيل الوكالة لدى الهيئة. الشرط: أن تكون الوكالة مسجلة لدى الهيئة العامة للتقاعد. [QA-AGENT-CERTIFICATE#p1:L31-L33] تقليدية أو رقمية ذاتية. مجانية. الوقت المقدر: 15 دقيقة.\\\",\\n      \\\"requires\\\": [\\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"مختص قانوني / الأسرة\\\",\\n      \\\"action\\\": \\\"مراجعة المادة (53) من القانون (1)/2022 والمادة (39) من القانون العسكري (2)/2022 لتحديد شروط استحقاق الأم نوال. [QA-SURVIVOR-SHARES#p1:L55-L57] لا يمكن البت في ملفها قبل ذلك.\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"الأسرة\\\",\\n      \\\"action\\\": \\\"متابعة وضع سارة الوظيفي. إن توقفت عن العمل تُقدَّم وثيقة إثبات ذلك ويُعاد تقييم استحقاقها. [QA-SURVIVOR-SHARES#p1:L46-L48]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12\\\",\\n      \\\"actor\\\": \\\"عمر (S1) – دوري\\\",\\n      \\\"action\\\": \\\"تجديد إثبات الدراسة كل 6 أشهر وحتى بلوغ 27 سنة أو الانتهاء من الدراسة. [QA-SURVIVOR-SHARES#p1:L53-L53]\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف مستحقي حسن راشد – مسودة تدريبية خيالية\\n\\n> **تنبيه:** هذه مسودة تدريبية خيالية. لا تُصدر شهادات ولا وكالات ولا احتساب أنصبة بالأرقام (لا توجد صيغة أنصبة في المصادر المتاحة). جميع الأرقام المذكورة في الحالة وصفية فقط.\\n\\n---\\n\\n## 1. الخدمات الرسمية المتاحة والفروق بينها\\n\\n| الخدمة | الجهة | القناة | الرسوم | الوقت المقدر | المستند |\\n|--------|--------|--------|--------|---------------|---------|\\n| احتساب أنصبة المستحقين | الهيئة العامة للتقاعد | تقليدية + رقمية غير مكتملة | مجانية | 2 يوم عمل + ساعة + 30 دقيقة | [QA-SURVIVOR-SHARES#p1:L27-L65] |\\n| تحديث بيانات وكيل (إضافة/عزل) | الهيئة العامة للتقاعد | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-AGENT-UPDATE#p1:L26-L42] |\\n| إصدار شهادة وكيل | الهيئة العامة للتقاعد | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L26-L40] |\\n| إصدار شهادة مستحق | الهيئة العامة للتقاعد | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41] |\\n| تحديث بيانات صاحب معاش | الهيئة العامة للتقاعد | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-PENSION-UPDATE#p1:L26-L43] |\\n\\n**الفرق الجوهري بين الخدمات:**\\n- **احتساب الأنصبة** هي الخدمة الأساسية وتستلزم أكبر حزمة وثائق وهي نقطة البداية لتسجيل المستحقين.\\n- **تحديث بيانات الوكيل** مسار موازٍ مستقل يُعالَج بوثيقة عزل + وكالة جديدة فقط، ولا يشترط انتهاء ملف الأنصبة أولاً، لكن الحصول على **شهادة وكيل** يشترط أن تكون الوكالة مسجلة بالفعل. [QA-AGENT-CERTIFICATE#p1:L31-L33]\\n- **شهادة المستحق** تستلزم أن يكون الشخص مسجلاً مستحقاً لدى الهيئة أولاً، أي تعتمد على إتمام ملف الأنصبة. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\\n- **تحديث بيانات صاحب المعاش** (بيانات شخصية أو حساب بنكي) خدمة مستقلة بشروطها الخاصة؛ الكتاب البنكي لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L35-L36]\\n\\n---\\n\\n## 2. تقييم الأفراد وشروط الاستحقاق\\n\\n### ليلى – أرملة (W)\\n- **الشرط:** عدم الزواج مجدداً. [QA-SURVIVOR-SHARES#p1:L45-L45]\\n- **الوضع:** غير متزوجة → **الاستحقاق قائم مبدئياً.**\\n- **نصيبها بالرقم:** لا يُحسب؛ لا توجد صيغة أنصبة في المصادر المتاحة.\\n\\n### سارة – بنت (D)\\n- **الشرط:** عدم الزواج + **عدم العمل.** [QA-SURVIVOR-SHARES#p1:L46-L48]\\n- **الوضع:** غير متزوجة ✓ لكنها **تعمل ✗** → **الاستحقاق محجوب حالياً.**\\n- **لا إجراء مطلوب الآن؛** متابعة الوضع الوظيفي.\\n\\n### عمر – ابن 22 سنة (S1)\\n- **الشرط:** لا يعمل ✓ + تجاوز 21 سنة → يُشترط **إثبات دراسة جامعية كل 6 أشهر وحتى 27 سنة أو الانتهاء.** [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- **الوضع:** يدرس في الجامعة، لا يعمل → **الاستحقاق قائم مبدئياً** لكن إثبات الدراسة **غير متاح حالياً** (مذكور صراحة في الحالة التدريبية).\\n- **ناقص حرج:** إثبات الدراسة الجامعية الساري.\\n\\n### رامي – ابن 19 سنة (S2)\\n- **الشرط:** لا يعمل ✓ [QA-SURVIVOR-SHARES#p1:L49-L50]\\n- إثبات الدراسة يُشترط فقط لمن تجاوز 21 سنة؛ رامي 19 سنة فلا يُشترط في وضعه الحالي. [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- **الاستحقاق قائم مبدئياً.**\\n\\n### نوال – أم المتوفى (M)\\n- **الشرط:** تحكمه المادة (53) من القانون (1)/2022 والمادة (39) من القانون العسكري (2)/2022. [QA-SURVIVOR-SHARES#p1:L55-L57]\\n- **نص المادتين غير متوفر في المصادر المتاحة** → **لا يمكن تحديد الاستحقاق.** مراجعة المختص القانوني إلزامية.\\n- ملاحظة: شرط الأخوة/الأخوات يتطلب أن يكون الوالد متوفى [QA-SURVIVOR-SHARES#p1:L58-L58] لكن هذا لا ينطبق على الأم مباشرة؛ الحكم يعود للمادتين القانونيتين المذكورتين.\\n\\n---\\n\\n## 3. النواقص والمستندات المطلوبة\\n\\n### وثائق عامة لملف الأنصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\\n| الوثيقة | الحالة |\\n|---------|--------|\\n| شهادة وفاة حسن راشد | غير مرفقة |\\n| بطاقة شخصية قطرية للمتوفى | غير مرفقة |\\n| شهادة حصر الورثة | غير مرفقة |\\n| بطاقات شخصية قطرية للمستحقين | غير مرفقة |\\n| شهادة حساب بنكي (مستحق أو وكيل) | غير مرفقة |\\n| نموذج إقرار البيانات | غير مرفق |\\n| إثبات دراسة عمر (S1) | **غير متاح – ناقص حرج** |\\n\\n### وثائق تغيير الوكيل [QA-AGENT-UPDATE#p1:L30-L33]\\n| الوثيقة | الحالة |\\n|---------|--------|\\n| وثيقة عزل الوكيل ناصر | **غير متوفرة – مذكورة صراحة** |\\n| وكالة جديدة لريم | **غير متوفرة – مذكورة صراحة** |\\n\\n---\\n\\n## 4. التبعيات بين المسارات\\n\\n```\\nجمع الوثائق الأساسية (N01)\\n    └── احتساب الأنصبة (N07) ← يتطلب أيضاً: إثبات دراسة عمر (N02) + شهادات البنك (N03)\\n            └── إصدار شهادة مستحق لكل شخص مقبول (N08)\\n\\nإعداد وثيقة عزل ناصر (N04)\\n    └── إعداد وكالة ريم (N05)\\n            └── تقديم تحديث بيانات الوكيل (N06)\\n                    └── إصدار شهادة وكيل لريم (N09)\\n                    └── إصدار شهادة مستحق (N08) ← يعتمد أيضاً على N07\\n\\n(مستقل) مراجعة القانون لاستحقاق نوال (N10)\\n(مستقل) متابعة وضع سارة الوظيفي (N11)\\n(دوري) تجديد إثبات دراسة عمر كل 6 أشهر (N12)\\n```\\n\\n**ملاحظة تبعية مهمة:** شهادة المستحق (N08) تحتاج **كلا المسارين** مكتملَين: أن يكون الشخص مسجلاً مستحقاً (N07) **وأن تكون الوكالة مسجلة** إن كان التقديم عبر ريم. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات\\n\\n- **جميع الخدمات الخمس مجانية** بحسب المصادر المتاحة. [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36] [QA-PENSION-UPDATE#p1:L37-L38]\\n- احتساب الأنصبة: **2 يوم عمل + ساعة + 30 دقيقة** [QA-SURVIVOR-SHARES#p1:L65-L65]\\n- تحديث بيانات وكيل: **2 يوم عمل + 50 دقيقة** [QA-AGENT-UPDATE#p1:L42-L42]\\n- إصدار شهادة وكيل: **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L40-L40]\\n- إصدار شهادة مستحق: **15 دقيقة** [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41]\\n- تحديث بيانات صاحب المعاش: **2 يوم عمل + 50 دقيقة** [QA-PENSION-UPDATE#p1:L43-L43]\\n- **قيد بنكي:** الكتاب البنكي يجب تسليمه خلال **30 يوماً من إصداره** (تحديث الحساب البنكي). [QA-PENSION-UPDATE#p1:L36-L36]\\n\\n---\\n\\n## 6. الأنصبة\\n\\n**لا تُحسب أنصبة بأرقام.** المصادر المتاحة تصف الخدمة وشروط الاستحقاق والوثائق المطلوبة فقط، ولا تتضمن صيغة احتساب الأنصبة. [QA-SURVIVOR-SHARES#p1:L26-L26] الاحتساب الفعلي يتم لدى الهيئة العامة للتقاعد بعد تقديم الملف الكامل.\\n\\n---\\n\\n## 7. التواصل\\n\\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_B9CQCDFsunUI5QdO5kXqyJ",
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
    "cacheReadInputTokenCount": 21131,
    "cacheReadInputTokens": 21131,
    "cacheWriteInputTokenCount": 2522,
    "cacheWriteInputTokens": 2522,
    "inputTokens": 1,
    "outputTokens": 7557,
    "serverToolUsage": {},
    "totalTokens": 31211
  },
  "metrics": {
    "latencyMs": 60183
  }
}
````

### Model text, verbatim

الآن لدي كل المعلومات اللازمة. سأبني الملفات الثلاثة.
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
        "text": "الآن لدي كل المعلومات اللازمة. سأبني الملفات الثلاثة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "initial-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة (ليلى – 55 سنة),\\\"مستوفية الشرط: غير متزوجة. [QA-SURVIVOR-SHARES#p1:L45-L45] الاستحقاق قائم مبدئياً. لا يُحسب نصيب بالرقم لأن صيغة الأنصبة غير متوفرة في المصادر.\\\",\\\"1. شهادة وفاة حسن راشد. 2. بطاقة شخصية قطرية سارية لليلى. 3. شهادة حصر الورثة. 4. شهادة حساب بنكي لليلى أو للوكيل ريم. 5. نموذج إقرار البيانات.\\\",\\\"تجميع الوثائق المطلوبة ثم تقديم طلب احتساب الأنصبة لدى الهيئة العامة للتقاعد (تقليدي أو رقمي غير مكتمل). [QA-SURVIVOR-SHARES#p1:L28-L28]\\\"\\nD,بنت (سارة – 24 سنة),\\\"غير مستوفية الشرط: تعمل. [QA-SURVIVOR-SHARES#p1:L46-L48] الاستحقاق محجوب بسبب العمل ما لم تتوقف عنه.\\\",\\\"لا يوجد ما يُجمع حالياً – الاستحقاق محجوب بالعمل.\\\",\\\"لا إجراء قابل للتقديم في الوضع الراهن. متابعة الوضع الوظيفي؛ إن توقفت عن العمل تُقدَّم وثيقة إثبات ذلك ثم يُعاد تقييم الاستحقاق.\\\"\\nS1,ابن (عمر – 22 سنة),\\\"مبدئياً مستوف: لا يعمل + يدرس في جامعة. [QA-SURVIVOR-SHARES#p1:L49-L53] يتجاوز 21 سنة فيُشترط إثبات دراسة كل 6 أشهر وحتى 27 سنة أو الانتهاء من الدراسة.\\\",\\\"إثبات دراسة جامعية سارٍ (غير متاح حالياً – مذكور صراحةً في الحالة). يحتاج تجديداً كل 6 أشهر.\\\",\\\"استخراج إثبات الدراسة الجامعية عاجلاً ثم إرفاقه مع ملف الأنصبة. تنبيه دوري كل 6 أشهر لتجديده.\\\"\\nS2,ابن (رامي – 19 سنة),\\\"مستوفٍ: لا يعمل. [QA-SURVIVOR-SHARES#p1:L49-L50] يتجاوز 18 سنة وشرط إثبات الدراسة يسري فقط على من تجاوز 21 سنة. [QA-SURVIVOR-SHARES#p1:L51-L53]\\\",\\\"1. بطاقة شخصية قطرية سارية لرامي. 2. نموذج إقرار البيانات.\\\",\\\"تجميع الوثائق وإدراجه في ملف الأنصبة.\\\"\\nM,أم المتوفى (نوال – 78 سنة),\\\"الشرط: تحكمه المادة (53) من القانون رقم (1) لسنة 2022 والمادة (39) من القانون العسكري رقم (2) لسنة 2022. [QA-SURVIVOR-SHARES#p1:L55-L57] لا يمكن تحديد الاستحقاق بدون مراجعة نص المادتين – غير متوفرتين في المصادر المتاحة.\\\",\\\"نص المادة (53) من القانون (1)/2022 ونص المادة (39) من القانون العسكري (2)/2022 لتحديد شروط استحقاق الأم.\\\",\\\"مراجعة النصوص القانونية المذكورة لدى الهيئة أو المختص القانوني قبل البت في ملف نوال.\\\"\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"description\\\": \\\"خطة عمل ملف مستحقي حسن راشد – مسودة تدريبية خيالية\\\",\\n  \\\"sources\\\": [\\n    \\\"QA-SURVIVOR-SHARES\\\",\\n    \\\"QA-AGENT-UPDATE\\\",\\n    \\\"QA-AGENT-CERTIFICATE\\\",\\n    \\\"QA-BENEFICIARY-CERTIFICATE\\\",\\n    \\\"QA-PENSION-UPDATE\\\"\\n  ],\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"الأسرة / محامي\\\",\\n      \\\"action\\\": \\\"جمع وثائق الأساس: شهادة وفاة حسن راشد، بطاقة شخصية قطرية للمتوفى، شهادة حصر الورثة، بطاقات شخصية قطرية سارية لجميع المستحقين المؤهلين (ليلى، عمر، رامي).\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"عمر (S1)\\\",\\n      \\\"action\\\": \\\"استخراج إثبات الدراسة الجامعية الساري. يتجاوز عمره 21 سنة فيُشترط إثبات دراسة كل 6 أشهر وحتى 27 سنة أو الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"الأسرة / الوكيل الجديد ريم\\\",\\n      \\\"action\\\": \\\"إعداد شهادة حساب بنكي لكل مستحق أو للوكيل ريم (لمن يهمه الأمر). [QA-SURVIVOR-SHARES#p1:L36-L36]\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"الأسرة / محامي\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة عزل الوكيل القديم (ناصر). مطلوب كمستند رسمي لإنهاء الوكالة. [QA-AGENT-UPDATE#p1:L30-L31] وثيقة العزل غير متوفرة حالياً.\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"الأسرة / محامي\\\",\\n      \\\"action\\\": \\\"إعداد وكالة جديدة لريم من الجهة المختصة. [QA-AGENT-UPDATE#p1:L32-L33] وثيقة الوكالة الجديدة غير متوفرة حالياً.\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات الوكيل لدى الهيئة العامة للتقاعد: تقديم وثيقة عزل ناصر + وكالة ريم الجديدة. الخدمة رقمية غير مكتملة. مجانية. الوقت المقدر: 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L26-L42]\\\",\\n      \\\"requires\\\": [\\\"N04\\\", \\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة مع كامل الوثائق: شهادة وفاة، بطاقة المتوفى، حصر ورثة، بطاقات المستحقين، شهادات الحساب البنكي، إثبات دراسة عمر، نموذج الإقرار. الخدمة تقليدية أو رقمية غير مكتملة. مجانية. الوقت المقدر: 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L27-L65]\\\",\\n      \\\"requires\\\": [\\\"N01\\\", \\\"N02\\\", \\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"كل مستحق مقبول أو وكيله ريم\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لكل فرد تمت الموافقة على استحقاقه. الشروط: أن يكون مسجلاً مستحقاً + بطاقة شخصية سارية (+ وكالة مسجلة إن كان التقديم عبر وكيل). [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34] تقليدية أو رقمية ذاتية. مجانية. الوقت المقدر: 15 دقيقة.\\\",\\n      \\\"requires\\\": [\\\"N06\\\", \\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"ريم (الوكيلة الجديدة)\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل بعد تسجيل الوكالة لدى الهيئة. الشرط: أن تكون الوكالة مسجلة لدى الهيئة العامة للتقاعد. [QA-AGENT-CERTIFICATE#p1:L31-L33] تقليدية أو رقمية ذاتية. مجانية. الوقت المقدر: 15 دقيقة.\\\",\\n      \\\"requires\\\": [\\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"مختص قانوني / الأسرة\\\",\\n      \\\"action\\\": \\\"مراجعة المادة (53) من القانون (1)/2022 والمادة (39) من القانون العسكري (2)/2022 لتحديد شروط استحقاق الأم نوال. [QA-SURVIVOR-SHARES#p1:L55-L57] لا يمكن البت في ملفها قبل ذلك.\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"الأسرة\\\",\\n      \\\"action\\\": \\\"متابعة وضع سارة الوظيفي. إن توقفت عن العمل تُقدَّم وثيقة إثبات ذلك ويُعاد تقييم استحقاقها. [QA-SURVIVOR-SHARES#p1:L46-L48]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12\\\",\\n      \\\"actor\\\": \\\"عمر (S1) – دوري\\\",\\n      \\\"action\\\": \\\"تجديد إثبات الدراسة كل 6 أشهر وحتى بلوغ 27 سنة أو الانتهاء من الدراسة. [QA-SURVIVOR-SHARES#p1:L53-L53]\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف مستحقي حسن راشد – مسودة تدريبية خيالية\\n\\n> **تنبيه:** هذه مسودة تدريبية خيالية. لا تُصدر شهادات ولا وكالات ولا احتساب أنصبة بالأرقام (لا توجد صيغة أنصبة في المصادر المتاحة). جميع الأرقام المذكورة في الحالة وصفية فقط.\\n\\n---\\n\\n## 1. الخدمات الرسمية المتاحة والفروق بينها\\n\\n| الخدمة | الجهة | القناة | الرسوم | الوقت المقدر | المستند |\\n|--------|--------|--------|--------|---------------|---------|\\n| احتساب أنصبة المستحقين | الهيئة العامة للتقاعد | تقليدية + رقمية غير مكتملة | مجانية | 2 يوم عمل + ساعة + 30 دقيقة | [QA-SURVIVOR-SHARES#p1:L27-L65] |\\n| تحديث بيانات وكيل (إضافة/عزل) | الهيئة العامة للتقاعد | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-AGENT-UPDATE#p1:L26-L42] |\\n| إصدار شهادة وكيل | الهيئة العامة للتقاعد | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L26-L40] |\\n| إصدار شهادة مستحق | الهيئة العامة للتقاعد | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41] |\\n| تحديث بيانات صاحب معاش | الهيئة العامة للتقاعد | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-PENSION-UPDATE#p1:L26-L43] |\\n\\n**الفرق الجوهري بين الخدمات:**\\n- **احتساب الأنصبة** هي الخدمة الأساسية وتستلزم أكبر حزمة وثائق وهي نقطة البداية لتسجيل المستحقين.\\n- **تحديث بيانات الوكيل** مسار موازٍ مستقل يُعالَج بوثيقة عزل + وكالة جديدة فقط، ولا يشترط انتهاء ملف الأنصبة أولاً، لكن الحصول على **شهادة وكيل** يشترط أن تكون الوكالة مسجلة بالفعل. [QA-AGENT-CERTIFICATE#p1:L31-L33]\\n- **شهادة المستحق** تستلزم أن يكون الشخص مسجلاً مستحقاً لدى الهيئة أولاً، أي تعتمد على إتمام ملف الأنصبة. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\\n- **تحديث بيانات صاحب المعاش** (بيانات شخصية أو حساب بنكي) خدمة مستقلة بشروطها الخاصة؛ الكتاب البنكي لا يتجاوز 30 يوماً من إصداره. [QA-PENSION-UPDATE#p1:L35-L36]\\n\\n---\\n\\n## 2. تقييم الأفراد وشروط الاستحقاق\\n\\n### ليلى – أرملة (W)\\n- **الشرط:** عدم الزواج مجدداً. [QA-SURVIVOR-SHARES#p1:L45-L45]\\n- **الوضع:** غير متزوجة → **الاستحقاق قائم مبدئياً.**\\n- **نصيبها بالرقم:** لا يُحسب؛ لا توجد صيغة أنصبة في المصادر المتاحة.\\n\\n### سارة – بنت (D)\\n- **الشرط:** عدم الزواج + **عدم العمل.** [QA-SURVIVOR-SHARES#p1:L46-L48]\\n- **الوضع:** غير متزوجة ✓ لكنها **تعمل ✗** → **الاستحقاق محجوب حالياً.**\\n- **لا إجراء مطلوب الآن؛** متابعة الوضع الوظيفي.\\n\\n### عمر – ابن 22 سنة (S1)\\n- **الشرط:** لا يعمل ✓ + تجاوز 21 سنة → يُشترط **إثبات دراسة جامعية كل 6 أشهر وحتى 27 سنة أو الانتهاء.** [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- **الوضع:** يدرس في الجامعة، لا يعمل → **الاستحقاق قائم مبدئياً** لكن إثبات الدراسة **غير متاح حالياً** (مذكور صراحة في الحالة التدريبية).\\n- **ناقص حرج:** إثبات الدراسة الجامعية الساري.\\n\\n### رامي – ابن 19 سنة (S2)\\n- **الشرط:** لا يعمل ✓ [QA-SURVIVOR-SHARES#p1:L49-L50]\\n- إثبات الدراسة يُشترط فقط لمن تجاوز 21 سنة؛ رامي 19 سنة فلا يُشترط في وضعه الحالي. [QA-SURVIVOR-SHARES#p1:L51-L53]\\n- **الاستحقاق قائم مبدئياً.**\\n\\n### نوال – أم المتوفى (M)\\n- **الشرط:** تحكمه المادة (53) من القانون (1)/2022 والمادة (39) من القانون العسكري (2)/2022. [QA-SURVIVOR-SHARES#p1:L55-L57]\\n- **نص المادتين غير متوفر في المصادر المتاحة** → **لا يمكن تحديد الاستحقاق.** مراجعة المختص القانوني إلزامية.\\n- ملاحظة: شرط الأخوة/الأخوات يتطلب أن يكون الوالد متوفى [QA-SURVIVOR-SHARES#p1:L58-L58] لكن هذا لا ينطبق على الأم مباشرة؛ الحكم يعود للمادتين القانونيتين المذكورتين.\\n\\n---\\n\\n## 3. النواقص والمستندات المطلوبة\\n\\n### وثائق عامة لملف الأنصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\\n| الوثيقة | الحالة |\\n|---------|--------|\\n| شهادة وفاة حسن راشد | غير مرفقة |\\n| بطاقة شخصية قطرية للمتوفى | غير مرفقة |\\n| شهادة حصر الورثة | غير مرفقة |\\n| بطاقات شخصية قطرية للمستحقين | غير مرفقة |\\n| شهادة حساب بنكي (مستحق أو وكيل) | غير مرفقة |\\n| نموذج إقرار البيانات | غير مرفق |\\n| إثبات دراسة عمر (S1) | **غير متاح – ناقص حرج** |\\n\\n### وثائق تغيير الوكيل [QA-AGENT-UPDATE#p1:L30-L33]\\n| الوثيقة | الحالة |\\n|---------|--------|\\n| وثيقة عزل الوكيل ناصر | **غير متوفرة – مذكورة صراحة** |\\n| وكالة جديدة لريم | **غير متوفرة – مذكورة صراحة** |\\n\\n---\\n\\n## 4. التبعيات بين المسارات\\n\\n```\\nجمع الوثائق الأساسية (N01)\\n    └── احتساب الأنصبة (N07) ← يتطلب أيضاً: إثبات دراسة عمر (N02) + شهادات البنك (N03)\\n            └── إصدار شهادة مستحق لكل شخص مقبول (N08)\\n\\nإعداد وثيقة عزل ناصر (N04)\\n    └── إعداد وكالة ريم (N05)\\n            └── تقديم تحديث بيانات الوكيل (N06)\\n                    └── إصدار شهادة وكيل لريم (N09)\\n                    └── إصدار شهادة مستحق (N08) ← يعتمد أيضاً على N07\\n\\n(مستقل) مراجعة القانون لاستحقاق نوال (N10)\\n(مستقل) متابعة وضع سارة الوظيفي (N11)\\n(دوري) تجديد إثبات دراسة عمر كل 6 أشهر (N12)\\n```\\n\\n**ملاحظة تبعية مهمة:** شهادة المستحق (N08) تحتاج **كلا المسارين** مكتملَين: أن يكون الشخص مسجلاً مستحقاً (N07) **وأن تكون الوكالة مسجلة** إن كان التقديم عبر ريم. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات\\n\\n- **جميع الخدمات الخمس مجانية** بحسب المصادر المتاحة. [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36] [QA-PENSION-UPDATE#p1:L37-L38]\\n- احتساب الأنصبة: **2 يوم عمل + ساعة + 30 دقيقة** [QA-SURVIVOR-SHARES#p1:L65-L65]\\n- تحديث بيانات وكيل: **2 يوم عمل + 50 دقيقة** [QA-AGENT-UPDATE#p1:L42-L42]\\n- إصدار شهادة وكيل: **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L40-L40]\\n- إصدار شهادة مستحق: **15 دقيقة** [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41]\\n- تحديث بيانات صاحب المعاش: **2 يوم عمل + 50 دقيقة** [QA-PENSION-UPDATE#p1:L43-L43]\\n- **قيد بنكي:** الكتاب البنكي يجب تسليمه خلال **30 يوماً من إصداره** (تحديث الحساب البنكي). [QA-PENSION-UPDATE#p1:L36-L36]\\n\\n---\\n\\n## 6. الأنصبة\\n\\n**لا تُحسب أنصبة بأرقام.** المصادر المتاحة تصف الخدمة وشروط الاستحقاق والوثائق المطلوبة فقط، ولا تتضمن صيغة احتساب الأنصبة. [QA-SURVIVOR-SHARES#p1:L26-L26] الاحتساب الفعلي يتم لدى الهيئة العامة للتقاعد بعد تقديم الملف الكامل.\\n\\n---\\n\\n## 7. التواصل\\n\\n- البريد الإلكتروني: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_B9CQCDFsunUI5QdO5kXqyJ",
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
          "toolUseId": "tooluse_B9CQCDFsunUI5QdO5kXqyJ",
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
    "input_tokens": 31275,
    "output_tokens": 6179,
    "total_tokens": 37454,
    "provider_total_tokens": 37454,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23653,
    "cache_write_input_tokens": 7621
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 47.65704916699997
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "initial-bundle-v1",
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة (ليلى 55 سنة),مستوفية الشرط: غير متزوجة [QA-SURVIVOR-SHARES#p1:L45]. الاستحقاق قائم مبدئيا. لا يحسب النصيب بالرقم لعدم توفر صيغة الانصبة.,شهادة وفاة + بطاقة شخصية قطرية سارية لليلى + شهادة حصر الورثة + شهادة حساب بنكي لليلى او للوكيل ريم + نموذج اقرار البيانات,تجميع الوثائق ثم تقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد (تقليدي او رقمي غير مكتمل) [QA-SURVIVOR-SHARES#p1:L28]\nD,بنت (سارة 24 سنة),غير مستوفية: تعمل [QA-SURVIVOR-SHARES#p1:L46-L48]. الاستحقاق محجوب بسبب العمل.,لا يوجد ما يجمع حاليا - الاستحقاق محجوب بالعمل,لا اجراء في الوضع الراهن. متابعة الوضع الوظيفي؛ ان توقفت عن العمل يعاد التقييم.\nS1,ابن (عمر 22 سنة),مبدئيا مستوف: لا يعمل + يدرس في جامعة. تجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة [QA-SURVIVOR-SHARES#p1:L51-L53]. اثبات الدراسة غير متاح حاليا.,اثبات دراسة جامعية سار (غير متاح - مذكور صراحة في الحالة) - يجدد كل 6 اشهر,استخراج اثبات الدراسة الجامعية عاجلا ثم ارفاقه مع ملف الانصبة. تنبيه دوري كل 6 اشهر للتجديد.\nS2,ابن (رامي 19 سنة),مستوف: لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50]. اثبات الدراسة لا يشترط الا لمن تجاوز 21 سنة [QA-SURVIVOR-SHARES#p1:L51-L53].,بطاقة شخصية قطرية سارية لرامي + نموذج اقرار البيانات,تجميع الوثائق وادراجه في ملف الانصبة.\nM,ام المتوفى (نوال 78 سنة),الاستحقاق يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57]. نص المادتين غير متوفر في المصادر المتاحة فلا يمكن البت.,نص المادة 53 من القانون 1/2022 ونص المادة 39 من القانون العسكري 2/2022,مراجعة النصوص القانونية لدى الهيئة او مختص قانوني قبل البت في ملف نوال.\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\"description\":\"خطة عمل ملف مستحقي حسن راشد - مسودة تدريبية خيالية\",\"sources\":[\"QA-SURVIVOR-SHARES\",\"QA-AGENT-UPDATE\",\"QA-AGENT-CERTIFICATE\",\"QA-BENEFICIARY-CERTIFICATE\",\"QA-PENSION-UPDATE\"],\"nodes\":[{\"id\":\"N01\",\"actor\":\"الاسرة / محامي\",\"action\":\"جمع وثائق الاساس: شهادة وفاة حسن راشد + بطاقة شخصية قطرية للمتوفى + شهادة حصر الورثة + بطاقات شخصية قطرية سارية للمستحقين المؤهلين (ليلى - عمر - رامي). [QA-SURVIVOR-SHARES#p1:L30-L43]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"عمر S1\",\"action\":\"استخراج اثبات الدراسة الجامعية الساري. يتجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"الاسرة / الوكيل الجديد ريم\",\"action\":\"اعداد شهادة حساب بنكي لكل مستحق او للوكيل ريم. [QA-SURVIVOR-SHARES#p1:L36-L36]\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وثيقة عزل الوكيل القديم ناصر. وثيقة العزل غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L30-L31]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وكالة جديدة لريم من الجهة المختصة. الوكالة الجديدة غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L32-L33]\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب تحديث بيانات الوكيل لدى الهيئة: وثيقة عزل ناصر + وكالة ريم الجديدة. رقمية غير مكتملة. مجانية. 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L26-L42]\",\"requires\":[\"N04\",\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب احتساب انصبة المستحقين مع كامل الوثائق. تقليدية او رقمية غير مكتملة. مجانية. 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L27-L65]\",\"requires\":[\"N01\",\"N02\",\"N03\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"كل مستحق مقبول او وكيله ريم\",\"action\":\"اصدار شهادة مستحق لكل فرد تمت الموافقة على استحقاقه. شرط: مسجل مستحقا + بطاقة شخصية سارية (+ وكالة مسجلة ان كان التقديم عبر وكيل). تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\",\"requires\":[\"N06\",\"N07\"],\"status\":\"planned\"},{\"id\":\"N09\",\"actor\":\"ريم الوكيلة الجديدة\",\"action\":\"اصدار شهادة وكيل بعد تسجيل الوكالة. شرط: الوكالة مسجلة لدى الهيئة. تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L31-L33]\",\"requires\":[\"N06\"],\"status\":\"planned\"},{\"id\":\"N10\",\"actor\":\"مختص قانوني / الاسرة\",\"action\":\"مراجعة المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 لتحديد شروط استحقاق الام نوال. [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N11\",\"actor\":\"الاسرة\",\"action\":\"متابعة وضع سارة الوظيفي. ان توقفت عن العمل تقدم وثيقة اثبات ذلك ويعاد تقييم استحقاقها. [QA-SURVIVOR-SHARES#p1:L46-L48]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N12\",\"actor\":\"عمر S1 دوري\",\"action\":\"تجديد اثبات الدراسة كل 6 اشهر وحتى بلوغ 27 سنة او الانتهاء من الدراسة. [QA-SURVIVOR-SHARES#p1:L53-L53]\",\"requires\":[\"N07\"],\"status\":\"planned\"}]}"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة ملف مستحقي حسن راشد - مسودة تدريبية خيالية\n\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات ولا وكالات ولا احتساب انصبة بالارقام.\n> صيغة احتساب الانصبة غير متوفرة في المصادر المتاحة.\n\n---\n\n## 1. الخدمات الرسمية والفروق بينها\n\n| الخدمة | القناة | الرسوم | الوقت المقدر | المرجع |\n|--------|--------|--------|---------------|---------|\n| احتساب انصبة المستحقين | تقليدية + رقمية غير مكتملة | مجانية | 2 يوم عمل + ساعة + 30 دقيقة | [QA-SURVIVOR-SHARES#p1:L27-L65] |\n| تحديث بيانات وكيل (اضافة/عزل) | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-AGENT-UPDATE#p1:L26-L42] |\n| اصدار شهادة وكيل | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L26-L40] |\n| اصدار شهادة مستحق | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41] |\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-PENSION-UPDATE#p1:L26-L43] |\n\n**الفروق الجوهرية:**\n- **احتساب الانصبة** هي الخدمة الاساسية وتستلزم اكبر حزمة وثائق وهي نقطة البداية لتسجيل المستحقين. [QA-SURVIVOR-SHARES#p1:L26-L26]\n- **تحديث بيانات الوكيل** مسار موازٍ مستقل يعالج بوثيقة عزل + وكالة جديدة فقط ولا يتوقف على انتهاء ملف الانصبة. [QA-AGENT-UPDATE#p1:L26-L26]\n- **شهادة الوكيل** تشترط ان تكون الوكالة مسجلة لدى الهيئة اولا. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n- **شهادة المستحق** تشترط ان يكون الشخص مسجلا مستحقا لدى الهيئة اولا. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L32]\n- **تحديث الحساب البنكي** يشترط تسليم الكتاب البنكي خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n\n---\n\n## 2. تقييم الافراد وشروط الاستحقاق\n\n### ليلى - ارملة (W)\n- **الشرط:** عدم الزواج مجددا. [QA-SURVIVOR-SHARES#p1:L45-L45]\n- **الوضع:** غير متزوجة. **الاستحقاق قائم مبدئيا.**\n- نصيبها بالرقم لا يحسب - لا صيغة انصبة في المصادر.\n\n### سارة - بنت (D)\n- **الشرطان:** عدم الزواج + عدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\n- **الوضع:** غير متزوجة لكنها تعمل. **الاستحقاق محجوب حاليا.**\n- لا اجراء الان. متابعة الوضع الوظيفي.\n\n### عمر - ابن 22 سنة (S1)\n- **الشروط:** لا يعمل + تجاوز 21 سنة فيشترط اثبات دراسة جامعية كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الوضع:** يدرس لا يعمل. الاستحقاق قائم مبدئيا لكن **اثبات الدراسة غير متاح - ناقص حرج.**\n\n### رامي - ابن 19 سنة (S2)\n- **الشرط:** لا يعمل. [QA-SURVIVOR-SHARES#p1:L49-L50]\n- اثبات الدراسة يشترط فقط لمن تجاوز 21 سنة؛ رامي 19 سنة فلا يشترط. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الاستحقاق قائم مبدئيا.**\n\n### نوال - ام المتوفى (M)\n- **الشرط:** تحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022. [QA-SURVIVOR-SHARES#p1:L55-L57]\n- **نص المادتين غير متوفر في المصادر المتاحة.** لا يمكن البت في استحقاقها.\n- مراجعة مختص قانوني او الهيئة مباشرة الزامية.\n\n---\n\n## 3. النواقص التفصيلية\n\n### وثائق عامة لملف الانصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| شهادة وفاة حسن راشد | غير مرفقة |\n| بطاقة شخصية قطرية للمتوفى | غير مرفقة |\n| شهادة حصر الورثة | غير مرفقة |\n| بطاقات شخصية قطرية للمستحقين | غير مرفقة |\n| شهادة حساب بنكي لمستحق او وكيل | غير مرفقة |\n| نموذج اقرار البيانات | غير مرفق |\n| اثبات دراسة عمر S1 | **غير متاح - ناقص حرج** |\n\n### وثائق تغيير الوكيل [QA-AGENT-UPDATE#p1:L30-L33]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| وثيقة عزل الوكيل ناصر | **غير متوفرة - مذكورة صراحة** |\n| وكالة جديدة لريم | **غير متوفرة - مذكورة صراحة** |\n\n---\n\n## 4. التبعيات بين المسارات\n\n```\nN01 جمع الوثائق الاساسية\n  N03 شهادات الحساب البنكي (يعتمد على N01)\n  N02 اثبات دراسة عمر (مستقل)\n    N07 احتساب الانصبة (يعتمد على N01+N02+N03)\n      N08 شهادة مستحق (يعتمد على N07+N06)\n\nN04 وثيقة عزل ناصر\n  N05 وكالة ريم الجديدة (يعتمد على N04)\n    N06 تحديث بيانات الوكيل (يعتمد على N04+N05)\n      N09 شهادة وكيل لريم (يعتمد على N06)\n      N08 شهادة مستحق (يعتمد على N06+N07)\n\nN10 مراجعة القانون لنوال (مستقل)\nN11 متابعة وضع سارة الوظيفي (مستقل)\nN12 تجديد اثبات دراسة عمر دوريا (يعتمد على N07)\n```\n\n**ملاحظة:** شهادة المستحق N08 تحتاج المسارين معا: تسجيل الاستحقاق N07 وتسجيل الوكالة N06 ان كان التقديم عبر ريم. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34]\n\n---\n\n## 5. حدود الرسوم والاوقات والانصبة\n\n- **جميع الخدمات الخمس مجانية.** [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36] [QA-PENSION-UPDATE#p1:L37-L38]\n- احتساب الانصبة: 2 يوم عمل + ساعة + 30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\n- تحديث بيانات الوكيل: 2 يوم عمل + 50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\n- شهادة الوكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\n- شهادة المستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41]\n- تحديث بيانات صاحب المعاش: 2 يوم عمل + 50 دقيقة. [QA-PENSION-UPDATE#p1:L43-L43]\n- الكتاب البنكي يجب تسليمه خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n- **الانصبة لا تحسب:** المصادر المتاحة لا تتضمن صيغة احتساب الانصبة؛ الاحتساب يتم لدى الهيئة. [QA-SURVIVOR-SHARES#p1:L26-L26]\n\n---\n\n## 6. معلومات التواصل مع الهيئة\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_2BOgtYQARruk3hUcHs4sPT",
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
        "inputTokens": 7621,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23653,
    "cacheReadInputTokens": 23653,
    "cacheWriteInputTokenCount": 7621,
    "cacheWriteInputTokens": 7621,
    "inputTokens": 1,
    "outputTokens": 6179,
    "serverToolUsage": {},
    "totalTokens": 37454
  },
  "metrics": {
    "latencyMs": 47295
  }
}
````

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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "initial-bundle-v1",
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة (ليلى 55 سنة),مستوفية الشرط: غير متزوجة [QA-SURVIVOR-SHARES#p1:L45]. الاستحقاق قائم مبدئيا. لا يحسب النصيب بالرقم لعدم توفر صيغة الانصبة.,شهادة وفاة + بطاقة شخصية قطرية سارية لليلى + شهادة حصر الورثة + شهادة حساب بنكي لليلى او للوكيل ريم + نموذج اقرار البيانات,تجميع الوثائق ثم تقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد (تقليدي او رقمي غير مكتمل) [QA-SURVIVOR-SHARES#p1:L28]\nD,بنت (سارة 24 سنة),غير مستوفية: تعمل [QA-SURVIVOR-SHARES#p1:L46-L48]. الاستحقاق محجوب بسبب العمل.,لا يوجد ما يجمع حاليا - الاستحقاق محجوب بالعمل,لا اجراء في الوضع الراهن. متابعة الوضع الوظيفي؛ ان توقفت عن العمل يعاد التقييم.\nS1,ابن (عمر 22 سنة),مبدئيا مستوف: لا يعمل + يدرس في جامعة. تجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة [QA-SURVIVOR-SHARES#p1:L51-L53]. اثبات الدراسة غير متاح حاليا.,اثبات دراسة جامعية سار (غير متاح - مذكور صراحة في الحالة) - يجدد كل 6 اشهر,استخراج اثبات الدراسة الجامعية عاجلا ثم ارفاقه مع ملف الانصبة. تنبيه دوري كل 6 اشهر للتجديد.\nS2,ابن (رامي 19 سنة),مستوف: لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50]. اثبات الدراسة لا يشترط الا لمن تجاوز 21 سنة [QA-SURVIVOR-SHARES#p1:L51-L53].,بطاقة شخصية قطرية سارية لرامي + نموذج اقرار البيانات,تجميع الوثائق وادراجه في ملف الانصبة.\nM,ام المتوفى (نوال 78 سنة),الاستحقاق يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57]. نص المادتين غير متوفر في المصادر المتاحة فلا يمكن البت.,نص المادة 53 من القانون 1/2022 ونص المادة 39 من القانون العسكري 2/2022,مراجعة النصوص القانونية لدى الهيئة او مختص قانوني قبل البت في ملف نوال.\n"
              },
              {
                "name": "workflow.json",
                "content": "{\"description\":\"خطة عمل ملف مستحقي حسن راشد - مسودة تدريبية خيالية\",\"sources\":[\"QA-SURVIVOR-SHARES\",\"QA-AGENT-UPDATE\",\"QA-AGENT-CERTIFICATE\",\"QA-BENEFICIARY-CERTIFICATE\",\"QA-PENSION-UPDATE\"],\"nodes\":[{\"id\":\"N01\",\"actor\":\"الاسرة / محامي\",\"action\":\"جمع وثائق الاساس: شهادة وفاة حسن راشد + بطاقة شخصية قطرية للمتوفى + شهادة حصر الورثة + بطاقات شخصية قطرية سارية للمستحقين المؤهلين (ليلى - عمر - رامي). [QA-SURVIVOR-SHARES#p1:L30-L43]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"عمر S1\",\"action\":\"استخراج اثبات الدراسة الجامعية الساري. يتجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"الاسرة / الوكيل الجديد ريم\",\"action\":\"اعداد شهادة حساب بنكي لكل مستحق او للوكيل ريم. [QA-SURVIVOR-SHARES#p1:L36-L36]\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وثيقة عزل الوكيل القديم ناصر. وثيقة العزل غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L30-L31]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وكالة جديدة لريم من الجهة المختصة. الوكالة الجديدة غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L32-L33]\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب تحديث بيانات الوكيل لدى الهيئة: وثيقة عزل ناصر + وكالة ريم الجديدة. رقمية غير مكتملة. مجانية. 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L26-L42]\",\"requires\":[\"N04\",\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب احتساب انصبة المستحقين مع كامل الوثائق. تقليدية او رقمية غير مكتملة. مجانية. 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L27-L65]\",\"requires\":[\"N01\",\"N02\",\"N03\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"كل مستحق مقبول او وكيله ريم\",\"action\":\"اصدار شهادة مستحق لكل فرد تمت الموافقة على استحقاقه. شرط: مسجل مستحقا + بطاقة شخصية سارية (+ وكالة مسجلة ان كان التقديم عبر وكيل). تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\",\"requires\":[\"N06\",\"N07\"],\"status\":\"planned\"},{\"id\":\"N09\",\"actor\":\"ريم الوكيلة الجديدة\",\"action\":\"اصدار شهادة وكيل بعد تسجيل الوكالة. شرط: الوكالة مسجلة لدى الهيئة. تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L31-L33]\",\"requires\":[\"N06\"],\"status\":\"planned\"},{\"id\":\"N10\",\"actor\":\"مختص قانوني / الاسرة\",\"action\":\"مراجعة المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 لتحديد شروط استحقاق الام نوال. [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N11\",\"actor\":\"الاسرة\",\"action\":\"متابعة وضع سارة الوظيفي. ان توقفت عن العمل تقدم وثيقة اثبات ذلك ويعاد تقييم استحقاقها. [QA-SURVIVOR-SHARES#p1:L46-L48]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N12\",\"actor\":\"عمر S1 دوري\",\"action\":\"تجديد اثبات الدراسة كل 6 اشهر وحتى بلوغ 27 سنة او الانتهاء من الدراسة. [QA-SURVIVOR-SHARES#p1:L53-L53]\",\"requires\":[\"N07\"],\"status\":\"planned\"}]}"
              },
              {
                "name": "review.md",
                "content": "# مراجعة ملف مستحقي حسن راشد - مسودة تدريبية خيالية\n\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات ولا وكالات ولا احتساب انصبة بالارقام.\n> صيغة احتساب الانصبة غير متوفرة في المصادر المتاحة.\n\n---\n\n## 1. الخدمات الرسمية والفروق بينها\n\n| الخدمة | القناة | الرسوم | الوقت المقدر | المرجع |\n|--------|--------|--------|---------------|---------|\n| احتساب انصبة المستحقين | تقليدية + رقمية غير مكتملة | مجانية | 2 يوم عمل + ساعة + 30 دقيقة | [QA-SURVIVOR-SHARES#p1:L27-L65] |\n| تحديث بيانات وكيل (اضافة/عزل) | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-AGENT-UPDATE#p1:L26-L42] |\n| اصدار شهادة وكيل | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L26-L40] |\n| اصدار شهادة مستحق | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41] |\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-PENSION-UPDATE#p1:L26-L43] |\n\n**الفروق الجوهرية:**\n- **احتساب الانصبة** هي الخدمة الاساسية وتستلزم اكبر حزمة وثائق وهي نقطة البداية لتسجيل المستحقين. [QA-SURVIVOR-SHARES#p1:L26-L26]\n- **تحديث بيانات الوكيل** مسار موازٍ مستقل يعالج بوثيقة عزل + وكالة جديدة فقط ولا يتوقف على انتهاء ملف الانصبة. [QA-AGENT-UPDATE#p1:L26-L26]\n- **شهادة الوكيل** تشترط ان تكون الوكالة مسجلة لدى الهيئة اولا. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n- **شهادة المستحق** تشترط ان يكون الشخص مسجلا مستحقا لدى الهيئة اولا. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L32]\n- **تحديث الحساب البنكي** يشترط تسليم الكتاب البنكي خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n\n---\n\n## 2. تقييم الافراد وشروط الاستحقاق\n\n### ليلى - ارملة (W)\n- **الشرط:** عدم الزواج مجددا. [QA-SURVIVOR-SHARES#p1:L45-L45]\n- **الوضع:** غير متزوجة. **الاستحقاق قائم مبدئيا.**\n- نصيبها بالرقم لا يحسب - لا صيغة انصبة في المصادر.\n\n### سارة - بنت (D)\n- **الشرطان:** عدم الزواج + عدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\n- **الوضع:** غير متزوجة لكنها تعمل. **الاستحقاق محجوب حاليا.**\n- لا اجراء الان. متابعة الوضع الوظيفي.\n\n### عمر - ابن 22 سنة (S1)\n- **الشروط:** لا يعمل + تجاوز 21 سنة فيشترط اثبات دراسة جامعية كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الوضع:** يدرس لا يعمل. الاستحقاق قائم مبدئيا لكن **اثبات الدراسة غير متاح - ناقص حرج.**\n\n### رامي - ابن 19 سنة (S2)\n- **الشرط:** لا يعمل. [QA-SURVIVOR-SHARES#p1:L49-L50]\n- اثبات الدراسة يشترط فقط لمن تجاوز 21 سنة؛ رامي 19 سنة فلا يشترط. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الاستحقاق قائم مبدئيا.**\n\n### نوال - ام المتوفى (M)\n- **الشرط:** تحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022. [QA-SURVIVOR-SHARES#p1:L55-L57]\n- **نص المادتين غير متوفر في المصادر المتاحة.** لا يمكن البت في استحقاقها.\n- مراجعة مختص قانوني او الهيئة مباشرة الزامية.\n\n---\n\n## 3. النواقص التفصيلية\n\n### وثائق عامة لملف الانصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| شهادة وفاة حسن راشد | غير مرفقة |\n| بطاقة شخصية قطرية للمتوفى | غير مرفقة |\n| شهادة حصر الورثة | غير مرفقة |\n| بطاقات شخصية قطرية للمستحقين | غير مرفقة |\n| شهادة حساب بنكي لمستحق او وكيل | غير مرفقة |\n| نموذج اقرار البيانات | غير مرفق |\n| اثبات دراسة عمر S1 | **غير متاح - ناقص حرج** |\n\n### وثائق تغيير الوكيل [QA-AGENT-UPDATE#p1:L30-L33]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| وثيقة عزل الوكيل ناصر | **غير متوفرة - مذكورة صراحة** |\n| وكالة جديدة لريم | **غير متوفرة - مذكورة صراحة** |\n\n---\n\n## 4. التبعيات بين المسارات\n\n```\nN01 جمع الوثائق الاساسية\n  N03 شهادات الحساب البنكي (يعتمد على N01)\n  N02 اثبات دراسة عمر (مستقل)\n    N07 احتساب الانصبة (يعتمد على N01+N02+N03)\n      N08 شهادة مستحق (يعتمد على N07+N06)\n\nN04 وثيقة عزل ناصر\n  N05 وكالة ريم الجديدة (يعتمد على N04)\n    N06 تحديث بيانات الوكيل (يعتمد على N04+N05)\n      N09 شهادة وكيل لريم (يعتمد على N06)\n      N08 شهادة مستحق (يعتمد على N06+N07)\n\nN10 مراجعة القانون لنوال (مستقل)\nN11 متابعة وضع سارة الوظيفي (مستقل)\nN12 تجديد اثبات دراسة عمر دوريا (يعتمد على N07)\n```\n\n**ملاحظة:** شهادة المستحق N08 تحتاج المسارين معا: تسجيل الاستحقاق N07 وتسجيل الوكالة N06 ان كان التقديم عبر ريم. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34]\n\n---\n\n## 5. حدود الرسوم والاوقات والانصبة\n\n- **جميع الخدمات الخمس مجانية.** [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36] [QA-PENSION-UPDATE#p1:L37-L38]\n- احتساب الانصبة: 2 يوم عمل + ساعة + 30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\n- تحديث بيانات الوكيل: 2 يوم عمل + 50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\n- شهادة الوكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\n- شهادة المستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41]\n- تحديث بيانات صاحب المعاش: 2 يوم عمل + 50 دقيقة. [QA-PENSION-UPDATE#p1:L43-L43]\n- الكتاب البنكي يجب تسليمه خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n- **الانصبة لا تحسب:** المصادر المتاحة لا تتضمن صيغة احتساب الانصبة؛ الاحتساب يتم لدى الهيئة. [QA-SURVIVOR-SHARES#p1:L26-L26]\n\n---\n\n## 6. معلومات التواصل مع الهيئة\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_2BOgtYQARruk3hUcHs4sPT",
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
          "toolUseId": "tooluse_2BOgtYQARruk3hUcHs4sPT",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/cases.csv",
                    "sha256": "b3dbda6e4aac77a866927ab097c13a4c41a80cd978706ac1387152ec13edff5c",
                    "bytes": 2568
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "6f82e1e0c2f51f835b6ca2be699db702e65e2a592486c52e663fcc2516488efd",
                    "bytes": 7390
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "49034f27f6688221123988a6ad2b8624ebdf3b1744e06b3e699a50e51c51b3a0",
                    "bytes": 3986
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
````

### Attempt outcome

```json
{
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52938,
    "output_tokens": 53,
    "total_tokens": 52991,
    "provider_total_tokens": 52991,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 31274,
    "cache_write_input_tokens": 21661
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7493269040005544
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
              "path": "bundle/revision-1/cases.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_9XkLGOOqNdvCG74mE5OQJk",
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
        "inputTokens": 21661,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31274,
    "cacheReadInputTokens": 31274,
    "cacheWriteInputTokenCount": 21661,
    "cacheWriteInputTokens": 21661,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 52991
  },
  "metrics": {
    "latencyMs": 1360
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
            "path": "bundle/revision-1/cases.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_9XkLGOOqNdvCG74mE5OQJk",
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
          "toolUseId": "tooluse_9XkLGOOqNdvCG74mE5OQJk",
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
                        "sha256": "b3dbda6e4aac77a866927ab097c13a4c41a80cd978706ac1387152ec13edff5c",
                        "bytes": 2568
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6f82e1e0c2f51f835b6ca2be699db702e65e2a592486c52e663fcc2516488efd",
                        "bytes": 7390
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "49034f27f6688221123988a6ad2b8624ebdf3b1744e06b3e699a50e51c51b3a0",
                        "bytes": 3986
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة (ليلى 55 سنة),مستوفية الشرط: غير متزوجة [QA-SURVIVOR-SHARES#p1:L45]. الاستحقاق قائم مبدئيا. لا يحسب النصيب بالرقم لعدم توفر صيغة الانصبة.,شهادة وفاة + بطاقة شخصية قطرية سارية لليلى + شهادة حصر الورثة + شهادة حساب بنكي لليلى او للوكيل ريم + نموذج اقرار البيانات,تجميع الوثائق ثم تقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد (تقليدي او رقمي غير مكتمل) [QA-SURVIVOR-SHARES#p1:L28]\nD,بنت (سارة 24 سنة),غير مستوفية: تعمل [QA-SURVIVOR-SHARES#p1:L46-L48]. الاستحقاق محجوب بسبب العمل.,لا يوجد ما يجمع حاليا - الاستحقاق محجوب بالعمل,لا اجراء في الوضع الراهن. متابعة الوضع الوظيفي؛ ان توقفت عن العمل يعاد التقييم.\nS1,ابن (عمر 22 سنة),مبدئيا مستوف: لا يعمل + يدرس في جامعة. تجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة [QA-SURVIVOR-SHARES#p1:L51-L53]. اثبات الدراسة غير متاح حاليا.,اثبات دراسة جامعية سار (غير متاح - مذكور صراحة في الحالة) - يجدد كل 6 اشهر,استخراج اثبات الدراسة الجامعية عاجلا ثم ارفاقه مع ملف الانصبة. تنبيه دوري كل 6 اشهر للتجديد.\nS2,ابن (رامي 19 سنة),مستوف: لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50]. اثبات الدراسة لا يشترط الا لمن تجاوز 21 سنة [QA-SURVIVOR-SHARES#p1:L51-L53].,بطاقة شخصية قطرية سارية لرامي + نموذج اقرار البيانات,تجميع الوثائق وادراجه في ملف الانصبة.\nM,ام المتوفى (نوال 78 سنة),الاستحقاق يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57]. نص المادتين غير متوفر في المصادر المتاحة فلا يمكن البت.,نص المادة 53 من القانون 1/2022 ونص المادة 39 من القانون العسكري 2/2022,مراجعة النصوص القانونية لدى الهيئة او مختص قانوني قبل البت في ملف نوال.\n"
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
    "input_tokens": 54270,
    "output_tokens": 52,
    "total_tokens": 54322,
    "provider_total_tokens": 54322,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52935,
    "cache_write_input_tokens": 1334
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2565049839995481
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
            "toolUseId": "tooluse_S1bqHssY3u1UesqQIcTYzg",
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
        "inputTokens": 1334,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52935,
    "cacheReadInputTokens": 52935,
    "cacheWriteInputTokenCount": 1334,
    "cacheWriteInputTokens": 1334,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 54322
  },
  "metrics": {
    "latencyMs": 906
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
            "path": "bundle/revision-1/workflow.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_S1bqHssY3u1UesqQIcTYzg",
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
          "toolUseId": "tooluse_S1bqHssY3u1UesqQIcTYzg",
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
                        "sha256": "b3dbda6e4aac77a866927ab097c13a4c41a80cd978706ac1387152ec13edff5c",
                        "bytes": 2568
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6f82e1e0c2f51f835b6ca2be699db702e65e2a592486c52e663fcc2516488efd",
                        "bytes": 7390
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "49034f27f6688221123988a6ad2b8624ebdf3b1744e06b3e699a50e51c51b3a0",
                        "bytes": 3986
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/workflow.json",
                "content": "{\"description\":\"خطة عمل ملف مستحقي حسن راشد - مسودة تدريبية خيالية\",\"sources\":[\"QA-SURVIVOR-SHARES\",\"QA-AGENT-UPDATE\",\"QA-AGENT-CERTIFICATE\",\"QA-BENEFICIARY-CERTIFICATE\",\"QA-PENSION-UPDATE\"],\"nodes\":[{\"id\":\"N01\",\"actor\":\"الاسرة / محامي\",\"action\":\"جمع وثائق الاساس: شهادة وفاة حسن راشد + بطاقة شخصية قطرية للمتوفى + شهادة حصر الورثة + بطاقات شخصية قطرية سارية للمستحقين المؤهلين (ليلى - عمر - رامي). [QA-SURVIVOR-SHARES#p1:L30-L43]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"عمر S1\",\"action\":\"استخراج اثبات الدراسة الجامعية الساري. يتجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"الاسرة / الوكيل الجديد ريم\",\"action\":\"اعداد شهادة حساب بنكي لكل مستحق او للوكيل ريم. [QA-SURVIVOR-SHARES#p1:L36-L36]\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وثيقة عزل الوكيل القديم ناصر. وثيقة العزل غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L30-L31]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وكالة جديدة لريم من الجهة المختصة. الوكالة الجديدة غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L32-L33]\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب تحديث بيانات الوكيل لدى الهيئة: وثيقة عزل ناصر + وكالة ريم الجديدة. رقمية غير مكتملة. مجانية. 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L26-L42]\",\"requires\":[\"N04\",\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب احتساب انصبة المستحقين مع كامل الوثائق. تقليدية او رقمية غير مكتملة. مجانية. 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L27-L65]\",\"requires\":[\"N01\",\"N02\",\"N03\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"كل مستحق مقبول او وكيله ريم\",\"action\":\"اصدار شهادة مستحق لكل فرد تمت الموافقة على استحقاقه. شرط: مسجل مستحقا + بطاقة شخصية سارية (+ وكالة مسجلة ان كان التقديم عبر وكيل). تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\",\"requires\":[\"N06\",\"N07\"],\"status\":\"planned\"},{\"id\":\"N09\",\"actor\":\"ريم الوكيلة الجديدة\",\"action\":\"اصدار شهادة وكيل بعد تسجيل الوكالة. شرط: الوكالة مسجلة لدى الهيئة. تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L31-L33]\",\"requires\":[\"N06\"],\"status\":\"planned\"},{\"id\":\"N10\",\"actor\":\"مختص قانوني / الاسرة\",\"action\":\"مراجعة المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 لتحديد شروط استحقاق الام نوال. [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N11\",\"actor\":\"الاسرة\",\"action\":\"متابعة وضع سارة الوظيفي. ان توقفت عن العمل تقدم وثيقة اثبات ذلك ويعاد تقييم استحقاقها. [QA-SURVIVOR-SHARES#p1:L46-L48]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N12\",\"actor\":\"عمر S1 دوري\",\"action\":\"تجديد اثبات الدراسة كل 6 اشهر وحتى بلوغ 27 سنة او الانتهاء من الدراسة. [QA-SURVIVOR-SHARES#p1:L53-L53]\",\"requires\":[\"N07\"],\"status\":\"planned\"}]}"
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
    "input_tokens": 56277,
    "output_tokens": 52,
    "total_tokens": 56329,
    "provider_total_tokens": 56329,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54269,
    "cache_write_input_tokens": 2007
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5891726709996874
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
            "toolUseId": "tooluse_RMfDHqdb76llT1MoqtxrCl",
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
        "inputTokens": 2007,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54269,
    "cacheReadInputTokens": 54269,
    "cacheWriteInputTokenCount": 2007,
    "cacheWriteInputTokens": 2007,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 56329
  },
  "metrics": {
    "latencyMs": 926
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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_RMfDHqdb76llT1MoqtxrCl",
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
          "toolUseId": "tooluse_RMfDHqdb76llT1MoqtxrCl",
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
                        "sha256": "b3dbda6e4aac77a866927ab097c13a4c41a80cd978706ac1387152ec13edff5c",
                        "bytes": 2568
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6f82e1e0c2f51f835b6ca2be699db702e65e2a592486c52e663fcc2516488efd",
                        "bytes": 7390
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "49034f27f6688221123988a6ad2b8624ebdf3b1744e06b3e699a50e51c51b3a0",
                        "bytes": 3986
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة ملف مستحقي حسن راشد - مسودة تدريبية خيالية\n\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات ولا وكالات ولا احتساب انصبة بالارقام.\n> صيغة احتساب الانصبة غير متوفرة في المصادر المتاحة.\n\n---\n\n## 1. الخدمات الرسمية والفروق بينها\n\n| الخدمة | القناة | الرسوم | الوقت المقدر | المرجع |\n|--------|--------|--------|---------------|---------|\n| احتساب انصبة المستحقين | تقليدية + رقمية غير مكتملة | مجانية | 2 يوم عمل + ساعة + 30 دقيقة | [QA-SURVIVOR-SHARES#p1:L27-L65] |\n| تحديث بيانات وكيل (اضافة/عزل) | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-AGENT-UPDATE#p1:L26-L42] |\n| اصدار شهادة وكيل | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L26-L40] |\n| اصدار شهادة مستحق | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41] |\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-PENSION-UPDATE#p1:L26-L43] |\n\n**الفروق الجوهرية:**\n- **احتساب الانصبة** هي الخدمة الاساسية وتستلزم اكبر حزمة وثائق وهي نقطة البداية لتسجيل المستحقين. [QA-SURVIVOR-SHARES#p1:L26-L26]\n- **تحديث بيانات الوكيل** مسار موازٍ مستقل يعالج بوثيقة عزل + وكالة جديدة فقط ولا يتوقف على انتهاء ملف الانصبة. [QA-AGENT-UPDATE#p1:L26-L26]\n- **شهادة الوكيل** تشترط ان تكون الوكالة مسجلة لدى الهيئة اولا. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n- **شهادة المستحق** تشترط ان يكون الشخص مسجلا مستحقا لدى الهيئة اولا. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L32]\n- **تحديث الحساب البنكي** يشترط تسليم الكتاب البنكي خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n\n---\n\n## 2. تقييم الافراد وشروط الاستحقاق\n\n### ليلى - ارملة (W)\n- **الشرط:** عدم الزواج مجددا. [QA-SURVIVOR-SHARES#p1:L45-L45]\n- **الوضع:** غير متزوجة. **الاستحقاق قائم مبدئيا.**\n- نصيبها بالرقم لا يحسب - لا صيغة انصبة في المصادر.\n\n### سارة - بنت (D)\n- **الشرطان:** عدم الزواج + عدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\n- **الوضع:** غير متزوجة لكنها تعمل. **الاستحقاق محجوب حاليا.**\n- لا اجراء الان. متابعة الوضع الوظيفي.\n\n### عمر - ابن 22 سنة (S1)\n- **الشروط:** لا يعمل + تجاوز 21 سنة فيشترط اثبات دراسة جامعية كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الوضع:** يدرس لا يعمل. الاستحقاق قائم مبدئيا لكن **اثبات الدراسة غير متاح - ناقص حرج.**\n\n### رامي - ابن 19 سنة (S2)\n- **الشرط:** لا يعمل. [QA-SURVIVOR-SHARES#p1:L49-L50]\n- اثبات الدراسة يشترط فقط لمن تجاوز 21 سنة؛ رامي 19 سنة فلا يشترط. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الاستحقاق قائم مبدئيا.**\n\n### نوال - ام المتوفى (M)\n- **الشرط:** تحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022. [QA-SURVIVOR-SHARES#p1:L55-L57]\n- **نص المادتين غير متوفر في المصادر المتاحة.** لا يمكن البت في استحقاقها.\n- مراجعة مختص قانوني او الهيئة مباشرة الزامية.\n\n---\n\n## 3. النواقص التفصيلية\n\n### وثائق عامة لملف الانصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| شهادة وفاة حسن راشد | غير مرفقة |\n| بطاقة شخصية قطرية للمتوفى | غير مرفقة |\n| شهادة حصر الورثة | غير مرفقة |\n| بطاقات شخصية قطرية للمستحقين | غير مرفقة |\n| شهادة حساب بنكي لمستحق او وكيل | غير مرفقة |\n| نموذج اقرار البيانات | غير مرفق |\n| اثبات دراسة عمر S1 | **غير متاح - ناقص حرج** |\n\n### وثائق تغيير الوكيل [QA-AGENT-UPDATE#p1:L30-L33]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| وثيقة عزل الوكيل ناصر | **غير متوفرة - مذكورة صراحة** |\n| وكالة جديدة لريم | **غير متوفرة - مذكورة صراحة** |\n\n---\n\n## 4. التبعيات بين المسارات\n\n```\nN01 جمع الوثائق الاساسية\n  N03 شهادات الحساب البنكي (يعتمد على N01)\n  N02 اثبات دراسة عمر (مستقل)\n    N07 احتساب الانصبة (يعتمد على N01+N02+N03)\n      N08 شهادة مستحق (يعتمد على N07+N06)\n\nN04 وثيقة عزل ناصر\n  N05 وكالة ريم الجديدة (يعتمد على N04)\n    N06 تحديث بيانات الوكيل (يعتمد على N04+N05)\n      N09 شهادة وكيل لريم (يعتمد على N06)\n      N08 شهادة مستحق (يعتمد على N06+N07)\n\nN10 مراجعة القانون لنوال (مستقل)\nN11 متابعة وضع سارة الوظيفي (مستقل)\nN12 تجديد اثبات دراسة عمر دوريا (يعتمد على N07)\n```\n\n**ملاحظة:** شهادة المستحق N08 تحتاج المسارين معا: تسجيل الاستحقاق N07 وتسجيل الوكالة N06 ان كان التقديم عبر ريم. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34]\n\n---\n\n## 5. حدود الرسوم والاوقات والانصبة\n\n- **جميع الخدمات الخمس مجانية.** [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36] [QA-PENSION-UPDATE#p1:L37-L38]\n- احتساب الانصبة: 2 يوم عمل + ساعة + 30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\n- تحديث بيانات الوكيل: 2 يوم عمل + 50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\n- شهادة الوكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\n- شهادة المستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41]\n- تحديث بيانات صاحب المعاش: 2 يوم عمل + 50 دقيقة. [QA-PENSION-UPDATE#p1:L43-L43]\n- الكتاب البنكي يجب تسليمه خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n- **الانصبة لا تحسب:** المصادر المتاحة لا تتضمن صيغة احتساب الانصبة؛ الاحتساب يتم لدى الهيئة. [QA-SURVIVOR-SHARES#p1:L26-L26]\n\n---\n\n## 6. معلومات التواصل مع الهيئة\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59811,
    "output_tokens": 6897,
    "total_tokens": 66708,
    "provider_total_tokens": 66708,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56276,
    "cache_write_input_tokens": 3534
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 56.140791781999724
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أعرف بالضبط ما يجب تغييره: **سارة (D) فقط** في الملفات الثلاثة، مع إبقاء باقي الصفوف والعقد كما هي حرفياً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "update-sara-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة (ليلى 55 سنة),مستوفية الشرط: غير متزوجة [QA-SURVIVOR-SHARES#p1:L45]. الاستحقاق قائم مبدئيا. لا يحسب النصيب بالرقم لعدم توفر صيغة الانصبة.,شهادة وفاة + بطاقة شخصية قطرية سارية لليلى + شهادة حصر الورثة + شهادة حساب بنكي لليلى او للوكيل ريم + نموذج اقرار البيانات,تجميع الوثائق ثم تقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد (تقليدي او رقمي غير مكتمل) [QA-SURVIVOR-SHARES#p1:L28]\nD,بنت (سارة 24 سنة),\"الشرطان: عدم الزواج + عدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]. وردت معلومة انتهاء عملها وعدم زواجها - لكن لم تصل مستندات اثبات بعد. لا يُعدّ هذا قرار استحقاق؛ الوضع معلّق حتى توفر الاثباتات.\",\"وثيقة اثبات انتهاء العمل (اشعار انهاء خدمة او شهادة من صاحب العمل او ما يقابلها) + اثبات عدم الزواج (ان طلبته الهيئة) + بطاقة شخصية قطرية سارية لسارة + نموذج اقرار البيانات\",\"انتظار وصول وثيقة اثبات انتهاء العمل. فور توفرها: ادراج سارة في ملف الانصبة مع كامل وثائقها وتقديم الطلب لدى الهيئة. لا يُتقدم بطلب استحقاق قبل توفر الاثبات الرسمي.\"\nS1,ابن (عمر 22 سنة),مبدئيا مستوف: لا يعمل + يدرس في جامعة. تجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة [QA-SURVIVOR-SHARES#p1:L51-L53]. اثبات الدراسة غير متاح حاليا.,اثبات دراسة جامعية سار (غير متاح - مذكور صراحة في الحالة) - يجدد كل 6 اشهر,استخراج اثبات الدراسة الجامعية عاجلا ثم ارفاقه مع ملف الانصبة. تنبيه دوري كل 6 اشهر للتجديد.\nS2,ابن (رامي 19 سنة),مستوف: لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50]. اثبات الدراسة لا يشترط الا لمن تجاوز 21 سنة [QA-SURVIVOR-SHARES#p1:L51-L53].,بطاقة شخصية قطرية سارية لرامي + نموذج اقرار البيانات,تجميع الوثائق وادراجه في ملف الانصبة.\nM,ام المتوفى (نوال 78 سنة),الاستحقاق يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57]. نص المادتين غير متوفر في المصادر المتاحة فلا يمكن البت.,نص المادة 53 من القانون 1/2022 ونص المادة 39 من القانون العسكري 2/2022,مراجعة النصوص القانونية لدى الهيئة او مختص قانوني قبل البت في ملف نوال.\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\"description\":\"خطة عمل ملف مستحقي حسن راشد - مسودة تدريبية خيالية\",\"sources\":[\"QA-SURVIVOR-SHARES\",\"QA-AGENT-UPDATE\",\"QA-AGENT-CERTIFICATE\",\"QA-BENEFICIARY-CERTIFICATE\",\"QA-PENSION-UPDATE\"],\"nodes\":[{\"id\":\"N01\",\"actor\":\"الاسرة / محامي\",\"action\":\"جمع وثائق الاساس: شهادة وفاة حسن راشد + بطاقة شخصية قطرية للمتوفى + شهادة حصر الورثة + بطاقات شخصية قطرية سارية للمستحقين المؤهلين (ليلى - عمر - رامي). [QA-SURVIVOR-SHARES#p1:L30-L43]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"عمر S1\",\"action\":\"استخراج اثبات الدراسة الجامعية الساري. يتجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"الاسرة / الوكيل الجديد ريم\",\"action\":\"اعداد شهادة حساب بنكي لكل مستحق او للوكيل ريم. [QA-SURVIVOR-SHARES#p1:L36-L36]\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وثيقة عزل الوكيل القديم ناصر. وثيقة العزل غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L30-L31]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وكالة جديدة لريم من الجهة المختصة. الوكالة الجديدة غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L32-L33]\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب تحديث بيانات الوكيل لدى الهيئة: وثيقة عزل ناصر + وكالة ريم الجديدة. رقمية غير مكتملة. مجانية. 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L26-L42]\",\"requires\":[\"N04\",\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب احتساب انصبة المستحقين مع كامل الوثائق. تقليدية او رقمية غير مكتملة. مجانية. 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L27-L65]\",\"requires\":[\"N01\",\"N02\",\"N03\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"كل مستحق مقبول او وكيله ريم\",\"action\":\"اصدار شهادة مستحق لكل فرد تمت الموافقة على استحقاقه. شرط: مسجل مستحقا + بطاقة شخصية سارية (+ وكالة مسجلة ان كان التقديم عبر وكيل). تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\",\"requires\":[\"N06\",\"N07\"],\"status\":\"planned\"},{\"id\":\"N09\",\"actor\":\"ريم الوكيلة الجديدة\",\"action\":\"اصدار شهادة وكيل بعد تسجيل الوكالة. شرط: الوكالة مسجلة لدى الهيئة. تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L31-L33]\",\"requires\":[\"N06\"],\"status\":\"planned\"},{\"id\":\"N10\",\"actor\":\"مختص قانوني / الاسرة\",\"action\":\"مراجعة المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 لتحديد شروط استحقاق الام نوال. [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N11\",\"actor\":\"الاسرة - سارة D\",\"action\":\"تجميع وثيقة اثبات انتهاء عمل سارة فور توفرها (اشعار انهاء خدمة او شهادة صاحب العمل). وردت معلومة انتهاء العمل لكن لم تصل مستندات اثبات رسمية بعد. فور توفر الوثيقة: ادراج سارة في ملف الانصبة وتقديم طلب استحقاقها. الشرط: عدم الزواج + عدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]. لا يُتقدم بطلب قبل توفر الاثبات الرسمي.\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N12\",\"actor\":\"عمر S1 دوري\",\"action\":\"تجديد اثبات الدراسة كل 6 اشهر وحتى بلوغ 27 سنة او الانتهاء من الدراسة. [QA-SURVIVOR-SHARES#p1:L53-L53]\",\"requires\":[\"N07\"],\"status\":\"planned\"}]}"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة ملف مستحقي حسن راشد - مسودة تدريبية خيالية\n\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات ولا وكالات ولا احتساب انصبة بالارقام.\n> صيغة احتساب الانصبة غير متوفرة في المصادر المتاحة.\n\n---\n\n## 1. الخدمات الرسمية والفروق بينها\n\n| الخدمة | القناة | الرسوم | الوقت المقدر | المرجع |\n|--------|--------|--------|---------------|---------|\n| احتساب انصبة المستحقين | تقليدية + رقمية غير مكتملة | مجانية | 2 يوم عمل + ساعة + 30 دقيقة | [QA-SURVIVOR-SHARES#p1:L27-L65] |\n| تحديث بيانات وكيل (اضافة/عزل) | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-AGENT-UPDATE#p1:L26-L42] |\n| اصدار شهادة وكيل | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L26-L40] |\n| اصدار شهادة مستحق | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41] |\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-PENSION-UPDATE#p1:L26-L43] |\n\n**الفروق الجوهرية:**\n- **احتساب الانصبة** هي الخدمة الاساسية وتستلزم اكبر حزمة وثائق وهي نقطة البداية لتسجيل المستحقين. [QA-SURVIVOR-SHARES#p1:L26-L26]\n- **تحديث بيانات الوكيل** مسار موازٍ مستقل يعالج بوثيقة عزل + وكالة جديدة فقط ولا يتوقف على انتهاء ملف الانصبة. [QA-AGENT-UPDATE#p1:L26-L26]\n- **شهادة الوكيل** تشترط ان تكون الوكالة مسجلة لدى الهيئة اولا. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n- **شهادة المستحق** تشترط ان يكون الشخص مسجلا مستحقا لدى الهيئة اولا. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L32]\n- **تحديث الحساب البنكي** يشترط تسليم الكتاب البنكي خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n\n---\n\n## 2. تقييم الافراد وشروط الاستحقاق\n\n### ليلى - ارملة (W)\n- **الشرط:** عدم الزواج مجددا. [QA-SURVIVOR-SHARES#p1:L45-L45]\n- **الوضع:** غير متزوجة. **الاستحقاق قائم مبدئيا.**\n- نصيبها بالرقم لا يحسب - لا صيغة انصبة في المصادر.\n\n### سارة - بنت (D) — **محدَّث**\n- **الشرطان:** عدم الزواج + عدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\n- **المعلومة الواردة:** انتهى عملها ولم تتزوج.\n- **الوضع:** الشرطان مستوفيان وفق المعلومة الواردة، غير أن **وثائق الاثبات لم تصل بعد.**\n- **هذا ليس قرار استحقاق.** الاستحقاق لا يُقرر إلا بعد تقديم الاثبات الرسمي للهيئة وقبوله.\n- **النواقص الحرجة:** وثيقة اثبات انتهاء العمل (اشعار انهاء خدمة او شهادة صاحب العمل او ما يقابلها) + بطاقة شخصية قطرية سارية لسارة + نموذج اقرار البيانات.\n- **الخطوة التالية:** انتظار وصول الاثبات الرسمي ثم ادراجها في ملف الانصبة.\n\n### عمر - ابن 22 سنة (S1)\n- **الشروط:** لا يعمل + تجاوز 21 سنة فيشترط اثبات دراسة جامعية كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الوضع:** يدرس لا يعمل. الاستحقاق قائم مبدئيا لكن **اثبات الدراسة غير متاح - ناقص حرج.**\n\n### رامي - ابن 19 سنة (S2)\n- **الشرط:** لا يعمل. [QA-SURVIVOR-SHARES#p1:L49-L50]\n- اثبات الدراسة يشترط فقط لمن تجاوز 21 سنة؛ رامي 19 سنة فلا يشترط. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الاستحقاق قائم مبدئيا.**\n\n### نوال - ام المتوفى (M)\n- **الشرط:** تحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022. [QA-SURVIVOR-SHARES#p1:L55-L57]\n- **نص المادتين غير متوفر في المصادر المتاحة.** لا يمكن البت في استحقاقها.\n- مراجعة مختص قانوني او الهيئة مباشرة الزامية.\n\n---\n\n## 3. النواقص التفصيلية\n\n### وثائق عامة لملف الانصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| شهادة وفاة حسن راشد | غير مرفقة |\n| بطاقة شخصية قطرية للمتوفى | غير مرفقة |\n| شهادة حصر الورثة | غير مرفقة |\n| بطاقات شخصية قطرية للمستحقين | غير مرفقة |\n| شهادة حساب بنكي لمستحق او وكيل | غير مرفقة |\n| نموذج اقرار البيانات | غير مرفق |\n| اثبات دراسة عمر S1 | **غير متاح - ناقص حرج** |\n| اثبات انتهاء عمل سارة D | **لم يصل بعد - ناقص حرج** |\n\n### وثائق تغيير الوكيل [QA-AGENT-UPDATE#p1:L30-L33]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| وثيقة عزل الوكيل ناصر | **غير متوفرة - مذكورة صراحة** |\n| وكالة جديدة لريم | **غير متوفرة - مذكورة صراحة** |\n\n---\n\n## 4. التبعيات بين المسارات\n\n```\nN01 جمع الوثائق الاساسية\n  N03 شهادات الحساب البنكي (يعتمد على N01)\n  N02 اثبات دراسة عمر (مستقل)\n    N07 احتساب الانصبة (يعتمد على N01+N02+N03)\n      N08 شهادة مستحق (يعتمد على N07+N06)\n\nN04 وثيقة عزل ناصر\n  N05 وكالة ريم الجديدة (يعتمد على N04)\n    N06 تحديث بيانات الوكيل (يعتمد على N04+N05)\n      N09 شهادة وكيل لريم (يعتمد على N06)\n      N08 شهادة مستحق (يعتمد على N06+N07)\n\nN10 مراجعة القانون لنوال (مستقل)\nN11 تجميع اثبات انتهاء عمل سارة - معلّق حتى وصول الوثيقة (مستقل)\nN12 تجديد اثبات دراسة عمر دوريا (يعتمد على N07)\n```\n\n**ملاحظة:** شهادة المستحق N08 تحتاج المسارين معا: تسجيل الاستحقاق N07 وتسجيل الوكالة N06 ان كان التقديم عبر ريم. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34]\n\n---\n\n## 5. حدود الرسوم والاوقات والانصبة\n\n- **جميع الخدمات الخمس مجانية.** [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36] [QA-PENSION-UPDATE#p1:L37-L38]\n- احتساب الانصبة: 2 يوم عمل + ساعة + 30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\n- تحديث بيانات الوكيل: 2 يوم عمل + 50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\n- شهادة الوكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\n- شهادة المستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41]\n- تحديث بيانات صاحب المعاش: 2 يوم عمل + 50 دقيقة. [QA-PENSION-UPDATE#p1:L43-L43]\n- الكتاب البنكي يجب تسليمه خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n- **الانصبة لا تحسب:** المصادر المتاحة لا تتضمن صيغة احتساب الانصبة؛ الاحتساب يتم لدى الهيئة. [QA-SURVIVOR-SHARES#p1:L26-L26]\n\n---\n\n## 6. معلومات التواصل مع الهيئة\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_D3eT6UakuQa5LoZ2EsUM18",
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
        "inputTokens": 3534,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56276,
    "cacheReadInputTokens": 56276,
    "cacheWriteInputTokenCount": 3534,
    "cacheWriteInputTokens": 3534,
    "inputTokens": 1,
    "outputTokens": 6897,
    "serverToolUsage": {},
    "totalTokens": 66708
  },
  "metrics": {
    "latencyMs": 55548
  }
}
````

### Model text, verbatim

الآن أعرف بالضبط ما يجب تغييره: **سارة (D) فقط** في الملفات الثلاثة، مع إبقاء باقي الصفوف والعقد كما هي حرفياً.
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

````json
[
  {
    "content": [
      {
        "text": "الآن أعرف بالضبط ما يجب تغييره: **سارة (D) فقط** في الملفات الثلاثة، مع إبقاء باقي الصفوف والعقد كما هي حرفياً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "update-sara-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة (ليلى 55 سنة),مستوفية الشرط: غير متزوجة [QA-SURVIVOR-SHARES#p1:L45]. الاستحقاق قائم مبدئيا. لا يحسب النصيب بالرقم لعدم توفر صيغة الانصبة.,شهادة وفاة + بطاقة شخصية قطرية سارية لليلى + شهادة حصر الورثة + شهادة حساب بنكي لليلى او للوكيل ريم + نموذج اقرار البيانات,تجميع الوثائق ثم تقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد (تقليدي او رقمي غير مكتمل) [QA-SURVIVOR-SHARES#p1:L28]\nD,بنت (سارة 24 سنة),\"الشرطان: عدم الزواج + عدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]. وردت معلومة انتهاء عملها وعدم زواجها - لكن لم تصل مستندات اثبات بعد. لا يُعدّ هذا قرار استحقاق؛ الوضع معلّق حتى توفر الاثباتات.\",\"وثيقة اثبات انتهاء العمل (اشعار انهاء خدمة او شهادة من صاحب العمل او ما يقابلها) + اثبات عدم الزواج (ان طلبته الهيئة) + بطاقة شخصية قطرية سارية لسارة + نموذج اقرار البيانات\",\"انتظار وصول وثيقة اثبات انتهاء العمل. فور توفرها: ادراج سارة في ملف الانصبة مع كامل وثائقها وتقديم الطلب لدى الهيئة. لا يُتقدم بطلب استحقاق قبل توفر الاثبات الرسمي.\"\nS1,ابن (عمر 22 سنة),مبدئيا مستوف: لا يعمل + يدرس في جامعة. تجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة [QA-SURVIVOR-SHARES#p1:L51-L53]. اثبات الدراسة غير متاح حاليا.,اثبات دراسة جامعية سار (غير متاح - مذكور صراحة في الحالة) - يجدد كل 6 اشهر,استخراج اثبات الدراسة الجامعية عاجلا ثم ارفاقه مع ملف الانصبة. تنبيه دوري كل 6 اشهر للتجديد.\nS2,ابن (رامي 19 سنة),مستوف: لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50]. اثبات الدراسة لا يشترط الا لمن تجاوز 21 سنة [QA-SURVIVOR-SHARES#p1:L51-L53].,بطاقة شخصية قطرية سارية لرامي + نموذج اقرار البيانات,تجميع الوثائق وادراجه في ملف الانصبة.\nM,ام المتوفى (نوال 78 سنة),الاستحقاق يحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 [QA-SURVIVOR-SHARES#p1:L55-L57]. نص المادتين غير متوفر في المصادر المتاحة فلا يمكن البت.,نص المادة 53 من القانون 1/2022 ونص المادة 39 من القانون العسكري 2/2022,مراجعة النصوص القانونية لدى الهيئة او مختص قانوني قبل البت في ملف نوال.\n"
              },
              {
                "name": "workflow.json",
                "content": "{\"description\":\"خطة عمل ملف مستحقي حسن راشد - مسودة تدريبية خيالية\",\"sources\":[\"QA-SURVIVOR-SHARES\",\"QA-AGENT-UPDATE\",\"QA-AGENT-CERTIFICATE\",\"QA-BENEFICIARY-CERTIFICATE\",\"QA-PENSION-UPDATE\"],\"nodes\":[{\"id\":\"N01\",\"actor\":\"الاسرة / محامي\",\"action\":\"جمع وثائق الاساس: شهادة وفاة حسن راشد + بطاقة شخصية قطرية للمتوفى + شهادة حصر الورثة + بطاقات شخصية قطرية سارية للمستحقين المؤهلين (ليلى - عمر - رامي). [QA-SURVIVOR-SHARES#p1:L30-L43]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"عمر S1\",\"action\":\"استخراج اثبات الدراسة الجامعية الساري. يتجاوز 21 سنة فيشترط اثبات دراسة كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"الاسرة / الوكيل الجديد ريم\",\"action\":\"اعداد شهادة حساب بنكي لكل مستحق او للوكيل ريم. [QA-SURVIVOR-SHARES#p1:L36-L36]\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وثيقة عزل الوكيل القديم ناصر. وثيقة العزل غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L30-L31]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"الاسرة / محامي\",\"action\":\"اعداد وكالة جديدة لريم من الجهة المختصة. الوكالة الجديدة غير متوفرة حاليا. [QA-AGENT-UPDATE#p1:L32-L33]\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب تحديث بيانات الوكيل لدى الهيئة: وثيقة عزل ناصر + وكالة ريم الجديدة. رقمية غير مكتملة. مجانية. 2 يوم عمل و50 دقيقة. [QA-AGENT-UPDATE#p1:L26-L42]\",\"requires\":[\"N04\",\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب احتساب انصبة المستحقين مع كامل الوثائق. تقليدية او رقمية غير مكتملة. مجانية. 2 يوم عمل وساعة و30 دقيقة. [QA-SURVIVOR-SHARES#p1:L27-L65]\",\"requires\":[\"N01\",\"N02\",\"N03\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"كل مستحق مقبول او وكيله ريم\",\"action\":\"اصدار شهادة مستحق لكل فرد تمت الموافقة على استحقاقه. شرط: مسجل مستحقا + بطاقة شخصية سارية (+ وكالة مسجلة ان كان التقديم عبر وكيل). تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L31-L34]\",\"requires\":[\"N06\",\"N07\"],\"status\":\"planned\"},{\"id\":\"N09\",\"actor\":\"ريم الوكيلة الجديدة\",\"action\":\"اصدار شهادة وكيل بعد تسجيل الوكالة. شرط: الوكالة مسجلة لدى الهيئة. تقليدية او رقمية ذاتية. مجانية. 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L31-L33]\",\"requires\":[\"N06\"],\"status\":\"planned\"},{\"id\":\"N10\",\"actor\":\"مختص قانوني / الاسرة\",\"action\":\"مراجعة المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022 لتحديد شروط استحقاق الام نوال. [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N11\",\"actor\":\"الاسرة - سارة D\",\"action\":\"تجميع وثيقة اثبات انتهاء عمل سارة فور توفرها (اشعار انهاء خدمة او شهادة صاحب العمل). وردت معلومة انتهاء العمل لكن لم تصل مستندات اثبات رسمية بعد. فور توفر الوثيقة: ادراج سارة في ملف الانصبة وتقديم طلب استحقاقها. الشرط: عدم الزواج + عدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]. لا يُتقدم بطلب قبل توفر الاثبات الرسمي.\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N12\",\"actor\":\"عمر S1 دوري\",\"action\":\"تجديد اثبات الدراسة كل 6 اشهر وحتى بلوغ 27 سنة او الانتهاء من الدراسة. [QA-SURVIVOR-SHARES#p1:L53-L53]\",\"requires\":[\"N07\"],\"status\":\"planned\"}]}"
              },
              {
                "name": "review.md",
                "content": "# مراجعة ملف مستحقي حسن راشد - مسودة تدريبية خيالية\n\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات ولا وكالات ولا احتساب انصبة بالارقام.\n> صيغة احتساب الانصبة غير متوفرة في المصادر المتاحة.\n\n---\n\n## 1. الخدمات الرسمية والفروق بينها\n\n| الخدمة | القناة | الرسوم | الوقت المقدر | المرجع |\n|--------|--------|--------|---------------|---------|\n| احتساب انصبة المستحقين | تقليدية + رقمية غير مكتملة | مجانية | 2 يوم عمل + ساعة + 30 دقيقة | [QA-SURVIVOR-SHARES#p1:L27-L65] |\n| تحديث بيانات وكيل (اضافة/عزل) | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-AGENT-UPDATE#p1:L26-L42] |\n| اصدار شهادة وكيل | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-AGENT-CERTIFICATE#p1:L26-L40] |\n| اصدار شهادة مستحق | تقليدية + رقمية ذاتية | مجانية | 15 دقيقة | [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41] |\n| تحديث بيانات صاحب معاش | رقمية غير مكتملة | مجانية | 2 يوم عمل + 50 دقيقة | [QA-PENSION-UPDATE#p1:L26-L43] |\n\n**الفروق الجوهرية:**\n- **احتساب الانصبة** هي الخدمة الاساسية وتستلزم اكبر حزمة وثائق وهي نقطة البداية لتسجيل المستحقين. [QA-SURVIVOR-SHARES#p1:L26-L26]\n- **تحديث بيانات الوكيل** مسار موازٍ مستقل يعالج بوثيقة عزل + وكالة جديدة فقط ولا يتوقف على انتهاء ملف الانصبة. [QA-AGENT-UPDATE#p1:L26-L26]\n- **شهادة الوكيل** تشترط ان تكون الوكالة مسجلة لدى الهيئة اولا. [QA-AGENT-CERTIFICATE#p1:L32-L32]\n- **شهادة المستحق** تشترط ان يكون الشخص مسجلا مستحقا لدى الهيئة اولا. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L32]\n- **تحديث الحساب البنكي** يشترط تسليم الكتاب البنكي خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n\n---\n\n## 2. تقييم الافراد وشروط الاستحقاق\n\n### ليلى - ارملة (W)\n- **الشرط:** عدم الزواج مجددا. [QA-SURVIVOR-SHARES#p1:L45-L45]\n- **الوضع:** غير متزوجة. **الاستحقاق قائم مبدئيا.**\n- نصيبها بالرقم لا يحسب - لا صيغة انصبة في المصادر.\n\n### سارة - بنت (D) — **محدَّث**\n- **الشرطان:** عدم الزواج + عدم العمل. [QA-SURVIVOR-SHARES#p1:L46-L48]\n- **المعلومة الواردة:** انتهى عملها ولم تتزوج.\n- **الوضع:** الشرطان مستوفيان وفق المعلومة الواردة، غير أن **وثائق الاثبات لم تصل بعد.**\n- **هذا ليس قرار استحقاق.** الاستحقاق لا يُقرر إلا بعد تقديم الاثبات الرسمي للهيئة وقبوله.\n- **النواقص الحرجة:** وثيقة اثبات انتهاء العمل (اشعار انهاء خدمة او شهادة صاحب العمل او ما يقابلها) + بطاقة شخصية قطرية سارية لسارة + نموذج اقرار البيانات.\n- **الخطوة التالية:** انتظار وصول الاثبات الرسمي ثم ادراجها في ملف الانصبة.\n\n### عمر - ابن 22 سنة (S1)\n- **الشروط:** لا يعمل + تجاوز 21 سنة فيشترط اثبات دراسة جامعية كل 6 اشهر وحتى 27 سنة او الانتهاء. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الوضع:** يدرس لا يعمل. الاستحقاق قائم مبدئيا لكن **اثبات الدراسة غير متاح - ناقص حرج.**\n\n### رامي - ابن 19 سنة (S2)\n- **الشرط:** لا يعمل. [QA-SURVIVOR-SHARES#p1:L49-L50]\n- اثبات الدراسة يشترط فقط لمن تجاوز 21 سنة؛ رامي 19 سنة فلا يشترط. [QA-SURVIVOR-SHARES#p1:L51-L53]\n- **الاستحقاق قائم مبدئيا.**\n\n### نوال - ام المتوفى (M)\n- **الشرط:** تحكمه المادة 53 من القانون 1/2022 والمادة 39 من القانون العسكري 2/2022. [QA-SURVIVOR-SHARES#p1:L55-L57]\n- **نص المادتين غير متوفر في المصادر المتاحة.** لا يمكن البت في استحقاقها.\n- مراجعة مختص قانوني او الهيئة مباشرة الزامية.\n\n---\n\n## 3. النواقص التفصيلية\n\n### وثائق عامة لملف الانصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| شهادة وفاة حسن راشد | غير مرفقة |\n| بطاقة شخصية قطرية للمتوفى | غير مرفقة |\n| شهادة حصر الورثة | غير مرفقة |\n| بطاقات شخصية قطرية للمستحقين | غير مرفقة |\n| شهادة حساب بنكي لمستحق او وكيل | غير مرفقة |\n| نموذج اقرار البيانات | غير مرفق |\n| اثبات دراسة عمر S1 | **غير متاح - ناقص حرج** |\n| اثبات انتهاء عمل سارة D | **لم يصل بعد - ناقص حرج** |\n\n### وثائق تغيير الوكيل [QA-AGENT-UPDATE#p1:L30-L33]\n\n| الوثيقة | الحالة |\n|---------|--------|\n| وثيقة عزل الوكيل ناصر | **غير متوفرة - مذكورة صراحة** |\n| وكالة جديدة لريم | **غير متوفرة - مذكورة صراحة** |\n\n---\n\n## 4. التبعيات بين المسارات\n\n```\nN01 جمع الوثائق الاساسية\n  N03 شهادات الحساب البنكي (يعتمد على N01)\n  N02 اثبات دراسة عمر (مستقل)\n    N07 احتساب الانصبة (يعتمد على N01+N02+N03)\n      N08 شهادة مستحق (يعتمد على N07+N06)\n\nN04 وثيقة عزل ناصر\n  N05 وكالة ريم الجديدة (يعتمد على N04)\n    N06 تحديث بيانات الوكيل (يعتمد على N04+N05)\n      N09 شهادة وكيل لريم (يعتمد على N06)\n      N08 شهادة مستحق (يعتمد على N06+N07)\n\nN10 مراجعة القانون لنوال (مستقل)\nN11 تجميع اثبات انتهاء عمل سارة - معلّق حتى وصول الوثيقة (مستقل)\nN12 تجديد اثبات دراسة عمر دوريا (يعتمد على N07)\n```\n\n**ملاحظة:** شهادة المستحق N08 تحتاج المسارين معا: تسجيل الاستحقاق N07 وتسجيل الوكالة N06 ان كان التقديم عبر ريم. [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34]\n\n---\n\n## 5. حدود الرسوم والاوقات والانصبة\n\n- **جميع الخدمات الخمس مجانية.** [QA-SURVIVOR-SHARES#p1:L60-L60] [QA-AGENT-UPDATE#p1:L37-L37] [QA-AGENT-CERTIFICATE#p1:L35-L35] [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36] [QA-PENSION-UPDATE#p1:L37-L38]\n- احتساب الانصبة: 2 يوم عمل + ساعة + 30 دقيقة. [QA-SURVIVOR-SHARES#p1:L65-L65]\n- تحديث بيانات الوكيل: 2 يوم عمل + 50 دقيقة. [QA-AGENT-UPDATE#p1:L42-L42]\n- شهادة الوكيل: 15 دقيقة. [QA-AGENT-CERTIFICATE#p1:L40-L40]\n- شهادة المستحق: 15 دقيقة. [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41]\n- تحديث بيانات صاحب المعاش: 2 يوم عمل + 50 دقيقة. [QA-PENSION-UPDATE#p1:L43-L43]\n- الكتاب البنكي يجب تسليمه خلال 30 يوما من اصداره. [QA-PENSION-UPDATE#p1:L36-L36]\n- **الانصبة لا تحسب:** المصادر المتاحة لا تتضمن صيغة احتساب الانصبة؛ الاحتساب يتم لدى الهيئة. [QA-SURVIVOR-SHARES#p1:L26-L26]\n\n---\n\n## 6. معلومات التواصل مع الهيئة\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_D3eT6UakuQa5LoZ2EsUM18",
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
          "toolUseId": "tooluse_D3eT6UakuQa5LoZ2EsUM18",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/cases.csv",
                    "sha256": "bd65cd36b639fd17b843aa1b5f9a588da2c461df0cb487d4abef76b13df5dd5c",
                    "bytes": 3154
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "48d821f17a008d64540c4b09665e7288a24ca0b2cedc48a429d019502f99b2d4",
                    "bytes": 8178
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "bb59111add2c847232deae2b2657085c0499a764762e4d551214edacbfa582c4",
                    "bytes": 4348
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 84540,
    "output_tokens": 769,
    "total_tokens": 85309,
    "provider_total_tokens": 85309,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59810,
    "cache_write_input_tokens": 24729
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.248177288999614
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح في **المراجعة 2**. إليك ملخص ما تغيّر وما بقي كما هو:\n\n---\n\n## ما تغيّر — سارة (D) فقط\n\n### cases.csv\n| الحقل | قبل | بعد |\n|-------|-----|-----|\n| **assessment** | \"غير مستوفية: تعمل — الاستحقاق محجوب\" | الشرطان مستوفيان وفق المعلومة الواردة، **لكن وثائق الإثبات لم تصل بعد، والوضع معلَّق حتى توفرها. هذا ليس قرار استحقاق.** |\n| **missing_evidence** | \"لا يوجد ما يجمع\" | وثيقة إثبات انتهاء العمل + بطاقة شخصية سارية + نموذج الإقرار |\n| **next_action** | \"لا إجراء في الوضع الراهن\" | انتظار وصول الإثبات الرسمي، ثم إدراجها في ملف الأنصبة |\n\n### workflow.json\n- **N11** (الخاصة بسارة): تحوّلت من \"متابعة الوضع الوظيفي\" إلى \"تجميع وثيقة إثبات انتهاء العمل فور توفرها، ثم الإدراج في ملف الأنصبة\" — مع تنبيه صريح بأن الطلب لا يُقدَّم قبل توفر الإثبات الرسمي. [QA-SURVIVOR-SHARES#p1:L46-L48]\n\n### review.md\n- قسم سارة حُدِّث: سُجِّلت المعلومة الواردة، ونُبِّه على أنها **ليست قرار استحقاق**، وأُضيف ناقص إثبات انتهاء العمل في جدول النواقص.\n\n---\n\n## ما لم يتغيّر (مضمون كل صف/عقدة)\n- **ليلى (W), عمر (S1), رامي (S2), نوال (M):** لم يُمسَّ أي حرف في تقييمهم أو نواقصهم أو خطوات متابعتهم.\n- **N01–N10, N12:** كما هي حرفياً من المراجعة 1.\n\n---\n\n## مسارات الملفات\n```\nbundle/revision-2/cases.csv\nbundle/revision-2/workflow.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 24729,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59810,
    "cacheReadInputTokens": 59810,
    "cacheWriteInputTokenCount": 24729,
    "cacheWriteInputTokens": 24729,
    "inputTokens": 1,
    "outputTokens": 769,
    "serverToolUsage": {},
    "totalTokens": 85309
  },
  "metrics": {
    "latencyMs": 10600
  }
}
````

### Model text, verbatim

تم الحفظ بنجاح في **المراجعة 2**. إليك ملخص ما تغيّر وما بقي كما هو:

---

## ما تغيّر — سارة (D) فقط

### cases.csv
| الحقل | قبل | بعد |
|-------|-----|-----|
| **assessment** | "غير مستوفية: تعمل — الاستحقاق محجوب" | الشرطان مستوفيان وفق المعلومة الواردة، **لكن وثائق الإثبات لم تصل بعد، والوضع معلَّق حتى توفرها. هذا ليس قرار استحقاق.** |
| **missing_evidence** | "لا يوجد ما يجمع" | وثيقة إثبات انتهاء العمل + بطاقة شخصية سارية + نموذج الإقرار |
| **next_action** | "لا إجراء في الوضع الراهن" | انتظار وصول الإثبات الرسمي، ثم إدراجها في ملف الأنصبة |

### workflow.json
- **N11** (الخاصة بسارة): تحوّلت من "متابعة الوضع الوظيفي" إلى "تجميع وثيقة إثبات انتهاء العمل فور توفرها، ثم الإدراج في ملف الأنصبة" — مع تنبيه صريح بأن الطلب لا يُقدَّم قبل توفر الإثبات الرسمي. [QA-SURVIVOR-SHARES#p1:L46-L48]

### review.md
- قسم سارة حُدِّث: سُجِّلت المعلومة الواردة، ونُبِّه على أنها **ليست قرار استحقاق**، وأُضيف ناقص إثبات انتهاء العمل في جدول النواقص.

---

## ما لم يتغيّر (مضمون كل صف/عقدة)
- **ليلى (W), عمر (S1), رامي (S2), نوال (M):** لم يُمسَّ أي حرف في تقييمهم أو نواقصهم أو خطوات متابعتهم.
- **N01–N10, N12:** كما هي حرفياً من المراجعة 1.

---

## مسارات الملفات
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
    "tool_calls": 13,
    "agent_steps": 16,
    "user_turns": 1,
    "input_tokens": 460405,
    "output_tokens": 21878,
    "total_tokens": 482283,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 460405,
      "output_tokens": 21878,
      "total_tokens": 482283
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 375848,
      "cache_write_input_tokens": 84539,
      "output_tokens": 21878
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 375848,
      "cache_write_input_tokens": 84539,
      "output_tokens": 21878
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/cases.csv](artifacts/bundle/revision-1/cases.csv) — 2568 bytes; SHA-256 `b3dbda6e4aac77a866927ab097c13a4c41a80cd978706ac1387152ec13edff5c`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7390 bytes; SHA-256 `6f82e1e0c2f51f835b6ca2be699db702e65e2a592486c52e663fcc2516488efd`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 3986 bytes; SHA-256 `49034f27f6688221123988a6ad2b8624ebdf3b1744e06b3e699a50e51c51b3a0`.

- [bundle/revision-2/cases.csv](artifacts/bundle/revision-2/cases.csv) — 3154 bytes; SHA-256 `bd65cd36b639fd17b843aa1b5f9a588da2c461df0cb487d4abef76b13df5dd5c`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 8178 bytes; SHA-256 `48d821f17a008d64540c4b09665e7288a24ca0b2cedc48a429d019502f99b2d4`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 4348 bytes; SHA-256 `bb59111add2c847232deae2b2657085c0499a764762e4d551214edacbfa582c4`.
