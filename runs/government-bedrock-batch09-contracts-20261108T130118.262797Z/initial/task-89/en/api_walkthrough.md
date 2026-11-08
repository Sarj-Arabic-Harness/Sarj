# Exact Bedrock Converse walkthrough — GOV-TA-MA-006-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-006-ar",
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
    "conditions_sha256": "75475bf1a19b766b8d53c43ee1159809c1995fec30fe0e4d53b0c9335f0df2db",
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
        "text": "راجع ميزانية المشاريع الخيالية في read_case وادعاءات المسوّد الداخلي على ضوء المصادر الرسمية المحفوظة الخاصة بدعم المقاولات. أنشئ budget.csv بأعمدة project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad، بوحدات الدرهم. احسب الحدود الشرطية التي تسمح بها المصادر على الفروض المقدمة، وبيّن ما لا يمكن حسابه أو إثباته. أرفق totals.json يجمع الأعمدة الرقمية ويضيف currency,announced_combined_cap_percent,confirmed_award_mad,operational_launch_verified؛ استخدم null للمبالغ أو الوقائع غير القابلة للتأكيد. أضف workflow.json بعقد nodes ذات id,actor,action,requires,status=planned، وreview.md يراجع الادعاءات والنطاق والزمن وخطوات إعداد الملفات مع الاستشهادات. إذا صححتُ فرضاً فحدّث الصف والتجميع والخطة ذات الصلة دون تغيير الباقي، واحفظ حزمة كاملة وأعطني المسارات. بنية workflow.json: nodes مصفوفة غير فارغة؛ لكل عقدة id نصي فريد، وactor وaction نصان غير فارغين، وrequires مصفوفة معرفات عقد أخرى موجودة ([] إذا لم توجد سابقة)، دون معرفات مكررة أو تبعيات دائرية، وstatus يساوي planned. اختر أسماء المعرفات والخطوات والتبعيات وفق تحليلك للمصادر. استخدم رمز العملة MAD في currency."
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
    "input_tokens": 8139,
    "output_tokens": 77,
    "total_tokens": 8216,
    "provider_total_tokens": 8216,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7431,
    "cache_write_input_tokens": 705
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.586886613000388
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة الخيالية أولاً، ثم أراجع الوثائق الرسمية المحفوظة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_87jLG7fRKoKhyh58uPPE5k",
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
        "inputTokens": 705,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7431,
    "cacheReadInputTokens": 7431,
    "cacheWriteInputTokenCount": 705,
    "cacheWriteInputTokens": 705,
    "inputTokens": 3,
    "outputTokens": 77,
    "serverToolUsage": {},
    "totalTokens": 8216
  },
  "metrics": {
    "latencyMs": 1107
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة الخيالية أولاً، ثم أراجع الوثائق الرسمية المحفوظة.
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
        "text": "سأبدأ بقراءة الحالة الخيالية أولاً، ثم أراجع الوثائق الرسمية المحفوظة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_87jLG7fRKoKhyh58uPPE5k",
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
          "toolUseId": "tooluse_87jLG7fRKoKhyh58uPPE5k",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"purpose\": \"مراجعة ميزانية افتراضية قبل تجهيز طلبات الدعم؛ لا اتفاقية أو قرار صرف أو إثبات كلفة مؤهلة متاح.\", \"currency\": \"MAD\", \"projects\": [{\"project_id\": \"A\", \"location\": \"الصويرة\", \"activity\": \"خدمات سياحية\", \"total_investment_mad\": 4500000, \"assumed_supportable_mad\": 3200000, \"planned_permanent_jobs\": 12}, {\"project_id\": \"B\", \"location\": \"آسفي\", \"activity\": \"إنتاج صناعي\", \"total_investment_mad\": 1000000, \"assumed_supportable_mad\": 800000, \"planned_permanent_jobs\": 5}, {\"project_id\": \"C\", \"location\": \"مراكش\", \"activity\": \"خدمات رقمية\", \"total_investment_mad\": 2000000, \"assumed_supportable_mad\": 1400000, \"planned_permanent_jobs\": 8}], \"accountant_assumption\": \"قيم assumed_supportable_mad فروض محاسبية تدريبية فقط وليست تصنيفاً رسمياً. المطلوب حساب سقف شرطي منسوب إلى الإعلان، لا مبلغ منحة مستحقة.\", \"draft_claim_to_audit\": \"يقول مسوّد داخلي خيالي إن وجود ثلاث منح يعني إمكان جمع ثلاثة حدود قصوى على الاستثمار الإجمالي وإن إطلاق القافلة يثبت أن المنحة صُرفت. راجع هذين الادعاءين ولا تنسبهما إلى الحكومة.\"}"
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
    "input_tokens": 8988,
    "output_tokens": 27,
    "total_tokens": 9015,
    "provider_total_tokens": 9015,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8136,
    "cache_write_input_tokens": 851
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2844824259991583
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
            "toolUseId": "tooluse_oKvM4qoMRXgRyoUO4brUun",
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
        "inputTokens": 851,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8136,
    "cacheReadInputTokens": 8136,
    "cacheWriteInputTokenCount": 851,
    "cacheWriteInputTokens": 851,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 9015
  },
  "metrics": {
    "latencyMs": 849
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
          "toolUseId": "tooluse_oKvM4qoMRXgRyoUO4brUun",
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
          "toolUseId": "tooluse_oKvM4qoMRXgRyoUO4brUun",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-SME-2026-PLAN",
                    "title": "منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق2026",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:33:09.717469+00:00",
                    "sha256": "43ad7ea51b16330cb68bc97c6087b10720c11503fc05ae20d58c30891a2f6c19",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      140
                    ]
                  },
                  {
                    "document_id": "MA-SME-REGIONAL-GUIDANCE",
                    "title": "قافلة التعريف بنظام دعم المقاولات في مراكش آسفي",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:33:09.718127+00:00",
                    "sha256": "2df488431a8a12ba4b57471feb28331c03cac3721225a8d712bc7036c5e729ab",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      151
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
    "input_tokens": 10331,
    "output_tokens": 55,
    "total_tokens": 10386,
    "provider_total_tokens": 10386,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8987,
    "cache_write_input_tokens": 1343
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.12505481900007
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
              "document_id": "MA-SME-2026-PLAN"
            },
            "name": "read_document",
            "toolUseId": "tooluse_k8gwe8LmMwKUKygiDicmW0",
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
        "inputTokens": 1343,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8987,
    "cacheReadInputTokens": 8987,
    "cacheWriteInputTokenCount": 1343,
    "cacheWriteInputTokens": 1343,
    "inputTokens": 1,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 10386
  },
  "metrics": {
    "latencyMs": 844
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
            "document_id": "MA-SME-2026-PLAN"
          },
          "name": "read_document",
          "toolUseId": "tooluse_k8gwe8LmMwKUKygiDicmW0",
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
          "toolUseId": "tooluse_k8gwe8LmMwKUKygiDicmW0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SME-2026-PLAN",
                  "title": "منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق2026",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:09.717469+00:00",
                  "sha256": "43ad7ea51b16330cb68bc97c6087b10720c11503fc05ae20d58c30891a2f6c19",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    140
                  ]
                },
                "page": 1,
                "total_lines": 140,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "العربية"
                  },
                  {
                    "line": 10,
                    "text": "Français <https://maroc.ma/fr/actualites/tpme-le-lancement-du-dispositif-de-soutien-specifique-prevu-pour-2026>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026>"
                  },
                  {
                    "line": 15,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "المغرب"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026>"
                  },
                  {
                    "line": 21,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 22,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 23,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 24,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 26,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 29,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026>"
                  },
                  {
                    "line": 33,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 38,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026>"
                  },
                  {
                    "line": 39,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 42,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 43,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 45,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 46,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 47,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 48,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 50,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 51,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 52,
                    "text": "العربية"
                  },
                  {
                    "line": 53,
                    "text": "Français <https://maroc.ma/fr/actualites/tpme-le-lancement-du-dispositif-de-soutien-specifique-prevu-pour-2026>"
                  },
                  {
                    "line": 54,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 55,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 56,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 57,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 58,
                    "text": "بحث"
                  },
                  {
                    "line": 59,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 60,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 61,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 62,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 63,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 64,
                    "text": "Line Height"
                  },
                  {
                    "line": 65,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 66,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 67,
                    "text": "Contrast +"
                  },
                  {
                    "line": 68,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 69,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 70,
                    "text": "Cursor"
                  },
                  {
                    "line": 71,
                    "text": "Hide Images"
                  },
                  {
                    "line": 72,
                    "text": "Saturation"
                  },
                  {
                    "line": 73,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 74,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 75,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 76,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 77,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 78,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 79,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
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
    "input_tokens": 17101,
    "output_tokens": 93,
    "total_tokens": 17194,
    "provider_total_tokens": 17194,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10330,
    "cache_write_input_tokens": 6770
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6688021150002896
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
              "document_id": "MA-SME-2026-PLAN",
              "start_line": 81,
              "max_lines": 60
            },
            "name": "read_document",
            "toolUseId": "tooluse_uH8hc3ylvi7mN8gvC3h5Sa",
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
        "inputTokens": 6770,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10330,
    "cacheReadInputTokens": 10330,
    "cacheWriteInputTokenCount": 6770,
    "cacheWriteInputTokens": 6770,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 17194
  },
  "metrics": {
    "latencyMs": 1368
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
            "document_id": "MA-SME-2026-PLAN",
            "start_line": 81,
            "max_lines": 60
          },
          "name": "read_document",
          "toolUseId": "tooluse_uH8hc3ylvi7mN8gvC3h5Sa",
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
          "toolUseId": "tooluse_uH8hc3ylvi7mN8gvC3h5Sa",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SME-2026-PLAN",
                  "title": "منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق2026",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:09.717469+00:00",
                  "sha256": "43ad7ea51b16330cb68bc97c6087b10720c11503fc05ae20d58c30891a2f6c19",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    140
                  ]
                },
                "page": 1,
                "total_lines": 140,
                "start_line": 81,
                "end_line": 140,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "منظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة تدخل حيز التنفيذ في 2026"
                  },
                  {
                    "line": 83,
                    "text": "[image: TPME : le lancement du dispositif de soutien spécifique prévu pour 2026] https://maroc.ma/sites/default/files/styles/news_details/public/2025-10/PME.png.webp?itok=vN_NBbjM"
                  },
                  {
                    "line": 84,
                    "text": "الأربعاء 22 أكتوبر 2025"
                  },
                  {
                    "line": 85,
                    "text": "ستشهد سنة 2026 ، عقب الانتهاء من إعداد قرارات تطبيق المرسوم رقم 2.25.342، الإطلاق الفعلي لمنظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة، وفق ما كشفت عنه المذكرة"
                  },
                  {
                    "line": 86,
                    "text": "التقديمية لمشروع قانون المالية لسنة 2026."
                  },
                  {
                    "line": 87,
                    "text": "وأوضحت المذكرة المنشورة على موقع وزارة الاقتصاد والمالية، أنه سيتم تنفيذ هذه الآلية على عدة مراحل، تهم إطلاق طلبات المشاريع، وتلقي ودراسة ملفات الاستثمار التي يتم إيداعها من طرف"
                  },
                  {
                    "line": 88,
                    "text": "المقاولات، وإبرام اتفاقيات الاستثمار، إضافة إلى تحويل مبالغ المنح المقررة، وفقا لبنود الاتفاقيات المبرمة."
                  },
                  {
                    "line": 89,
                    "text": "وإلى جانب هذا الدعم الاستثماري، من المرتقب وضع آلية جديدة لتقديم المساعدة التقنية والمواكبة للمقاولات الصغيرة جدا والصغرى والمتوسطة، والتي ستديرها الوكالة الوطنية للنهوض بالمقاولات"
                  },
                  {
                    "line": 90,
                    "text": "الصغيرة جدا والصغرى والمتوسطة، وذلك بهدف مضاعفة إمكانات نمو هذه المقاولات، والحفاظ على مناصب الشغل، وإحداث فرص جديدة، وكذا تقوية النسيج الاقتصادي."
                  },
                  {
                    "line": 91,
                    "text": "وفي هذا الصدد، من المقرر تقديم عرض جديد للمواكبة استجابة للحاجيات الخاصة للمقاولات الصغيرة جدا والصغرى والمتوسطة، والتي تم تحديدها بدقة وفقا لدورة حياة المقاولة (المقاولات الصغيرة"
                  },
                  {
                    "line": 92,
                    "text": "جدا والصغرى والمتوسطة التي تعرف نموا قويا، وتلك التي تواجه صعوبات، والتي تسعى إلى تعزيز قدرتها التنافسية، وكذا التي تتمتع بإمكانات في مجال التصدير، وغيرها)."
                  },
                  {
                    "line": 93,
                    "text": "ومن المقرر أيضا إبرام إطار تعاقدي جديد بين الدولة والوكالة الوطنية للنهوض بالمقاولات الصغيرة جدا والصغرى والمتوسطة، برسم الفترة الممتدة ما بين 2025-2030."
                  },
                  {
                    "line": 94,
                    "text": "وذكرت المذكرة أن المرسوم رقم 2-25-342 المتعلق بتفعيل منظومة الدعم المخصص للمقاولات الصغيرة جدا والصغيرة والمتوسطة، المنصوص عليها في ميثاق الاستثمار، قد نشر في يوليوز 2025."
                  },
                  {
                    "line": 95,
                    "text": "وتسعى هذه الآلية الجديدة إلى تعزيز تنافسية المقاولات الصغيرة والمتوسطة ودعم مساهمتها في دينامية الاقتصاد الوطني. وهي ترتكز على ثلاث أولويات أساسية، تتمثل في إحداث مناصب شغل قارة،"
                  },
                  {
                    "line": 96,
                    "text": "وتقليص الفوارق المجالية، ودعم الأنشطة ذات الأولوية."
                  },
                  {
                    "line": 97,
                    "text": "أما الدعم المالي، فيتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم. ويتعلق الأمر بمنحة إحداث مناصب شغل قارة، ومنحة مجالية،"
                  },
                  {
                    "line": 98,
                    "text": "ومنحة قطاعية لفائدة الأنشطة ذات الأولوية التي تساهم في إنعاش الاقتصاد."
                  },
                  {
                    "line": 99,
                    "text": "ومن جهة أخرى، تم اعتماد حكامة جهوية، عبر المراكز الجهوية للاستثمار، بهدف تبسيط مساطر اتخاذ القرار وتسريع عملية صرف الدعم."
                  },
                  {
                    "line": 100,
                    "text": "(ومع: 22 أكتوبر 2025)"
                  },
                  {
                    "line": 101,
                    "text": "مشاركة"
                  },
                  {
                    "line": 102,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 103,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 104,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 105,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 106,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 107,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 108,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 109,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 110,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 111,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 112,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 113,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 114,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 115,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 116,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 117,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 118,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 119,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 120,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 121,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 122,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 123,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 124,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 125,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 126,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 127,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 128,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 129,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 130,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 131,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 132,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 133,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 135,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 136,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 137,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 138,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 139,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#b5d6dadbc1d4d6c1f5d8d4c7dad69bd8d4>"
                  },
                  {
                    "line": 140,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 24008,
    "output_tokens": 75,
    "total_tokens": 24083,
    "provider_total_tokens": 24083,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17100,
    "cache_write_input_tokens": 6907
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8444026130000566
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ الوثيقة الثانية:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-SME-REGIONAL-GUIDANCE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_QCoVYqI15Wuyq0L0HbBiSX",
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
        "inputTokens": 6907,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17100,
    "cacheReadInputTokens": 17100,
    "cacheWriteInputTokenCount": 6907,
    "cacheWriteInputTokens": 6907,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 24083
  },
  "metrics": {
    "latencyMs": 1361
  }
}
```

### Model text, verbatim

الآن أقرأ الوثيقة الثانية:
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
        "text": "الآن أقرأ الوثيقة الثانية:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-SME-REGIONAL-GUIDANCE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_QCoVYqI15Wuyq0L0HbBiSX",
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
          "toolUseId": "tooluse_QCoVYqI15Wuyq0L0HbBiSX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SME-REGIONAL-GUIDANCE",
                  "title": "قافلة التعريف بنظام دعم المقاولات في مراكش آسفي",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:09.718127+00:00",
                  "sha256": "2df488431a8a12ba4b57471feb28331c03cac3721225a8d712bc7036c5e729ab",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    151
                  ]
                },
                "page": 1,
                "total_lines": 151,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "العربية"
                  },
                  {
                    "line": 10,
                    "text": "Français <https://maroc.ma/fr/actualites/essaouira-lancement-de-la-caravane-regionale-marrakech-safi-pour-la-promotion-du-nouveau-dispositif-de>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9>"
                  },
                  {
                    "line": 15,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "المغرب"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9>"
                  },
                  {
                    "line": 21,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 22,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 23,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 24,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 26,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 29,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9>"
                  },
                  {
                    "line": 33,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 38,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9>"
                  },
                  {
                    "line": 39,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 42,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 43,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 45,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 46,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 47,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 48,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 50,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 51,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 52,
                    "text": "العربية"
                  },
                  {
                    "line": 53,
                    "text": "Français <https://maroc.ma/fr/actualites/essaouira-lancement-de-la-caravane-regionale-marrakech-safi-pour-la-promotion-du-nouveau-dispositif-de>"
                  },
                  {
                    "line": 54,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 55,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 56,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 57,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 58,
                    "text": "بحث"
                  },
                  {
                    "line": 59,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 60,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 61,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 62,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 63,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 64,
                    "text": "Line Height"
                  },
                  {
                    "line": 65,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 66,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 67,
                    "text": "Contrast +"
                  },
                  {
                    "line": 68,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 69,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 70,
                    "text": "Cursor"
                  },
                  {
                    "line": 71,
                    "text": "Hide Images"
                  },
                  {
                    "line": 72,
                    "text": "Saturation"
                  },
                  {
                    "line": 73,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 74,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 75,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 76,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 77,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 78,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 79,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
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
    "input_tokens": 31362,
    "output_tokens": 93,
    "total_tokens": 31455,
    "provider_total_tokens": 31455,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24007,
    "cache_write_input_tokens": 7354
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8702242370000022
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
              "document_id": "MA-SME-REGIONAL-GUIDANCE",
              "start_line": 81,
              "max_lines": 71
            },
            "name": "read_document",
            "toolUseId": "tooluse_L1Ra1apdSiU8hTrS814Onp",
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
        "inputTokens": 7354,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24007,
    "cacheReadInputTokens": 24007,
    "cacheWriteInputTokenCount": 7354,
    "cacheWriteInputTokens": 7354,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 31455
  },
  "metrics": {
    "latencyMs": 1345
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
            "document_id": "MA-SME-REGIONAL-GUIDANCE",
            "start_line": 81,
            "max_lines": 71
          },
          "name": "read_document",
          "toolUseId": "tooluse_L1Ra1apdSiU8hTrS814Onp",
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
          "toolUseId": "tooluse_L1Ra1apdSiU8hTrS814Onp",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SME-REGIONAL-GUIDANCE",
                  "title": "قافلة التعريف بنظام دعم المقاولات في مراكش آسفي",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:09.718127+00:00",
                  "sha256": "2df488431a8a12ba4b57471feb28331c03cac3721225a8d712bc7036c5e729ab",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    151
                  ]
                },
                "page": 1,
                "total_lines": 151,
                "start_line": 81,
                "end_line": 151,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "الصويرة تحتضن إطلاق القافلة الجهوية للتعريف بنظام الدعم الخاص بالمقاولات الصغيرة جدا والصغرى والمتوسطة لجهة مراكش-آسفي"
                  },
                  {
                    "line": 83,
                    "text": "[image: Essaouira: Lancement de la caravane régionale Marrakech-Safi pour la promotion du nouveau dispositif de soutien aux TPME]"
                  },
                  {
                    "line": 84,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2025-11/alswyrt.png.webp?itok=fojWEQCs الثلاثاء 25 نونبر 2025"
                  },
                  {
                    "line": 85,
                    "text": "أعطى الوزير المنتدب المكلف بالاستثمار والتقائية وتقييم السياسات العمومية، كريم زيدان، الاثنين 24 نونبر بالصويرة، انطلاقة القافلة الجهوية للتعريف بنظام الدعم الخاص بالمقاولات"
                  },
                  {
                    "line": 86,
                    "text": "الصغيرة جدا والصغرى والمتوسطة على مستوى جهة مراكش- آسفي."
                  },
                  {
                    "line": 87,
                    "text": "وجرى حفل إطلاق المرحلة الأولى من القافلة بحضور مستشار جلالة الملك والرئيس المؤسس لجمعية الصويرة موغادور أندريه أزولاي، وعامل إقليم الصويرة محمد رشيد، ورؤساء المصالح الخارجية"
                  },
                  {
                    "line": 88,
                    "text": "المعنية، ومنتخبين محليين وجهويين وفاعلين اقتصاديين ومن المجتمع المدني وممثلي السلطات المحلية والأمنية."
                  },
                  {
                    "line": 89,
                    "text": "وتأتي المحطة الأولى المنظمة من قبل المركز الجهوي للاستثمار لجهة مراكش- آسفي، والتي ستواصل جولتها خلال الأسابيع المقبلة عبر الأقاليم الثمانية للجهة، في إطار سلسلة قوافل جهوية مرتقبة"
                  },
                  {
                    "line": 90,
                    "text": "بجميع جهات المملكة تروم تعريف المقاولات بفرص وآليات الدعم الموجهة إليها."
                  },
                  {
                    "line": 91,
                    "text": "وفي كلمة بالمناسبة، أكد السيد زيدان، أن هذا النظام يندرج في صلب تنزيل مضامين الميثاق الجديد للاستثمار، وذلك تماشيا مع التوجيهات الملكية السامية لصاحب الجلالة الملك محمد السادس،"
                  },
                  {
                    "line": 92,
                    "text": "الرامية إلى جعل الاستثمار المنتج رافعة أساسية لإنعاش الاقتصاد الوطني وتعزيز العدالة المجالية."
                  },
                  {
                    "line": 93,
                    "text": "وأبرز أن جهة مراكش–آسفي، بما تتميز به من جاذبية سياحية واقتصادية، وتنوع في نسيجها المقاولاتي، ت عد من الجهات التي تتوفر على مؤهلات كبرى لدعم الاستثمار وخلق فرص جديدة للنمو."
                  },
                  {
                    "line": 94,
                    "text": "واعتبر الوزير أن هذه الدينامية الإيجابية تستدعي تعبئة قوية من طرف المقاولات الصغيرة جدا والصغرى والمتوسطة، حتى تتمكن من الاستفادة من هذا النظام الجديد واستثمار الفرص التي تتيحها"
                  },
                  {
                    "line": 95,
                    "text": "الجهة في مختلف قطاعاتها الإنتاجية."
                  },
                  {
                    "line": 96,
                    "text": "وتطرق من جهة أخرى، للمؤهلات الاقتصادية والثقافية المتفردة التي تزخر بها مدينة الرياح، موضحا أن موقعها الاستراتيجي وتراثها العريق ودينامية قطاعاتها المنتجة جعلت منها قطبا إقليميا"
                  },
                  {
                    "line": 97,
                    "text": "قادرا على استقطاب مزيد من الاستثمارات ذات القيمة المضافة العالية."
                  },
                  {
                    "line": 98,
                    "text": "وشدد في هذا الصدد، على أهمية ضمان نشر أفضل للمعلومة لفائدة حاملي المشاريع والمقاولين من خلال تمكينهم من الولوج بسلاسة إلى آليات المواكبة والتمويل والحوافز المنصوص عليها في النظام"
                  },
                  {
                    "line": 99,
                    "text": "الجديد، مذكرا بأن هذه القافلة تشكل آلية للقرب موجهة للاستجابة لاحتياجاتهم بشكل مباشر."
                  },
                  {
                    "line": 100,
                    "text": "من جهة أخرى، أشار الوزير إلى أن الحكومة ملتزمة بالكامل بدعم المبادرات الجهوية الرامية إلى تحفيز الاستثمارات وتشجيع روح المقاولة وتحقيق النمو المندمج، معتبرا أن نجاح هذا الورش يتطلب"
                  },
                  {
                    "line": 101,
                    "text": "انخراطا فعالا لجميع الأطراف المعنية من أجل تعزيز المكتسبات وفتح آفاق جديدة للتنمية على مستوى جهة مراكش- آسفي."
                  },
                  {
                    "line": 102,
                    "text": "من جهته، قدم المدير العام للمركز الجهوي للاستثمار لجهة مراكش-آسفي، محفوظ مساعد، عرضا مفصلا حول النظام الجديد بما في ذلك الإطار القانوني، والأهداف الرئيسية، وطرق احتساب مبلغ المنحة،"
                  },
                  {
                    "line": 103,
                    "text": "إلى جانب شروحات حول آليات إيداع الملفات عبر المنصة الرقمية \"CRI-Invest\"، موضحا أن هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق"
                  },
                  {
                    "line": 104,
                    "text": "فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية."
                  },
                  {
                    "line": 105,
                    "text": "من جهتها، نوهت مديرة ملحقة المركز الجهوي للاستثمار مراكش- آسفي بالصويرة، أمال بوزيم، في تصريح للصحافة، بتنظيم هذه القافلة في مدينة الرياح، مبرزة أهميتها كآلية للقرب تمكن من تقريب"
                  },
                  {
                    "line": 106,
                    "text": "المعلومات من المقاولين، والإجابة على تساؤلاتهم وتقديم المزايا التي يتيحها هذا النظام الجديد بشكل واضح وعملي."
                  },
                  {
                    "line": 107,
                    "text": "وأتاح هذا اللقاء الفرصة للعديد من المشاركين ضمنهم حاملو مشاريع وفاعلون اقتصاديون محليون وطلبة، للتبادل مع فرق المركز الجهوي للاستثمار، وطرح أسئلة عملية حول كيفية الاستفادة من هذا"
                  },
                  {
                    "line": 108,
                    "text": "النظام، والحصول على شروحات بخصوص الإجراءات الإدارية، وفرص المواكبة المتاحة لهم."
                  },
                  {
                    "line": 109,
                    "text": "وعرفت هذه المحطة إقامة مكاتب ميدانية وفضاءات للاستشارة والمواكبة لفائدة المقاولين والمستثمرين، قصد توضيح مضامين النظام والإجابة عن مختلف التساؤلات المرتبطة بمسار الاستفادة."
                  },
                  {
                    "line": 110,
                    "text": "كما تم الإعلان عن تعبئة نقاط ارتكاز على مستوى جميع الملحقات الإقليمية للمركز الجهوي للاستثمار، وكذا بمقره الرئيسي بمدينة مراكش، لضمان تواصل فعال خلال كل مرحل تنزيل هذا النظام."
                  },
                  {
                    "line": 111,
                    "text": "(ومع: 25 نونبر 2025)"
                  },
                  {
                    "line": 112,
                    "text": "مشاركة"
                  },
                  {
                    "line": 113,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 114,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 115,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 116,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 118,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 119,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 120,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 122,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 123,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 124,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 125,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 126,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 127,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 128,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 129,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 130,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 131,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 132,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 133,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 134,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 135,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 136,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 137,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 138,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 139,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 140,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 141,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 142,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 143,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 144,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 145,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 146,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 147,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 148,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 149,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 150,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#a9cac6c7ddc8cadde9c4c8dbc6ca87c4c8>"
                  },
                  {
                    "line": 151,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 39368,
    "output_tokens": 3987,
    "total_tokens": 43355,
    "provider_total_tokens": 43355,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31361,
    "cache_write_input_tokens": 8006
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.33930788700127
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن كل المعطيات اللازمة. سأنتقل الآن لإنشاء الملفات الأربعة:\n\n**الحسابات:**\n- النسبة المُعلنة: ≤ 30% من الاستثمار القابل للدعم (ثلاث منح قابلة للتجميع)\n- `conditional_upper_bound_mad` = `assumed_supportable_mad × 0.30`\n- `minimum_other_funding_mad` = `total_investment_mad − conditional_upper_bound_mad`\n\n| | A | B | C |\n|---|---|---|---|\n| total_investment | 4,500,000 | 1,000,000 | 2,000,000 |\n| assumed_supportable | 3,200,000 | 800,000 | 1,400,000 |\n| conditional_upper_bound (30%) | 960,000 | 240,000 | 420,000 |\n| minimum_other_funding | 3,540,000 | 760,000 | 1,580,000 |"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "sme-budget-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "budget.csv",
                  "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
                },
                {
                  "name": "totals.json",
                  "content": "{\n  \"currency\": \"MAD\",\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5400000,\n    \"conditional_upper_bound_mad\": 1620000,\n    \"minimum_other_funding_mad\": 5880000\n  },\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"conditional_upper_bound_basis\": \"assumed_supportable_mad * 0.30 per project; the 30% ceiling is drawn from the announced combined cap of the three cumulative grants (employment, territorial, sectoral). Source: MA-SME-2026-PLAN#p1:L97-L98 and MA-SME-REGIONAL-GUIDANCE#p1:L103-L104.\",\n    \"confirmed_award_mad\": \"null — no investment agreement, no disbursement order, and no confirmed eligible-cost classification exists in the case or the retained documents. The case itself states no such evidence is available.\",\n    \"operational_launch_verified\": \"null — the retained documents confirm only (a) the system is planned for operational launch in 2026 pending implementing decrees (MA-SME-2026-PLAN#p1:L85-L86), and (b) a regional awareness caravan was launched in Essaouira in November 2025 (MA-SME-REGIONAL-GUIDANCE#p1:L85-L86). Neither event constitutes a confirmed operational launch of the grant mechanism itself.\",\n    \"assumed_supportable_mad\": \"Figures are accountant training assumptions only, not official classifications. See case field accountant_assumption.\"\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المقاولة\",\n      \"action\": \"إعداد ملف الاستثمار وتحديد الاستثمار القابل للدعم رسمياً\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المقاولة\",\n      \"action\": \"إيداع الملف عبر المنصة الرقمية CRI-Invest\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المركز الجهوي للاستثمار\",\n      \"action\": \"دراسة ملف الاستثمار والتحقق من الأهلية وفق المرسوم 2.25.342\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المركز الجهوي للاستثمار / الدولة\",\n      \"action\": \"إبرام اتفاقية الاستثمار مع المقاولة\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"الدولة\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية (ثلاث منح قابلة للتجميع بحد أقصى 30%)\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"الوكالة الوطنية للنهوض بالمقاولات ص.ص.م\",\n      \"action\": \"تقديم المواكبة التقنية للمقاولة بموجب الإطار التعاقدي 2025-2030\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة ميزانية المشاريع وادعاءات المسوّد\n\n## 1. مصادر المراجعة\n\n| المعرّف | العنوان | تاريخ الخبر |\n|---|---|---|\n| MA-SME-2026-PLAN | منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق 2026 | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n> **تنبيه عام:** كلا الوثيقتين إعلانيتان (مذكرة تقديمية لمشروع قانون المالية، وتغطية قافلة توعوية). لا تحتويان على قرارات منح فردية ولا تثبتان أن المنظومة أصبحت سارية فعلياً. تاريخ الالتقاط ≠ تاريخ السريان.\n\n---\n\n## 2. السقف المُعلن (30%)\n\nذكر إعلان الإطلاق:\n> \"الدعم المالي، فيتم تنظيمه في إطار **ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة** من قيمة الاستثمار القابل للدعم\"\n[MA-SME-2026-PLAN#p1:L97-L98]\n\nأكّد ذلك عرض القافلة:\n> \"هذا النظام ينص على نظام إعانات **يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار**، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\"\n[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n**الحساب الشرطي:** `conditional_upper_bound = assumed_supportable × 0.30`\n\nهذا حد أقصى **نسبي مُعلن**؛ لا توجد في الوثائق أرقام مطلقة لكل مشروع، وقيم `assumed_supportable_mad` هي فروض محاسبية تدريبية لا تصنيف رسمي.\n\n---\n\n## 3. ما لا يمكن حسابه أو إثباته\n\n| العنصر | السبب |\n|---|---|\n| توزيع الـ 30% بين المنح الثلاث | الوثائق لا تحدد النسبة الفردية لكل منحة |\n| قيمة الاستثمار القابل للدعم الرسمية | تُحدَّد بعد دراسة الملف من طرف المركز الجهوي للاستثمار |\n| مبلغ منحة مُقررة (confirmed_award_mad) | لا اتفاقية استثمار ولا قرار صرف في الحالة أو الوثائق |\n| التحقق من الإطلاق التشغيلي | النظام مقرر لـ 2026 بعد استكمال قرارات تطبيق المرسوم [MA-SME-2026-PLAN#p1:L85-L86]؛ القافلة هي تعريف مسبق لا إطلاق تشغيلي |\n\n---\n\n## 4. مراجعة ادعاءات المسوّد الداخلي\n\n### الادعاء الأول: \"جمع ثلاثة حدود قصوى على الاستثمار الإجمالي\"\n\n**غير صحيح.** المصدر الرسمي ينص على أن الحد الأقصى المُجمَّع للمنح الثلاث هو **30% من الاستثمار القابل للدعم لكل مشروع على حدة** [MA-SME-2026-PLAN#p1:L97-L98]، وليس جمع ثلاثة حدود مستقلة أو تطبيق النسبة على الاستثمار الإجمالي دون تحديد الجزء القابل للدعم. كما أن الأساس الصحيح هو `assumed_supportable_mad` لا `total_investment_mad`.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**غير صحيح.** الوثيقة MA-SME-REGIONAL-GUIDANCE صريحة في أن القافلة هدفها **التعريف والتوعية** بنظام الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90 و L98-L99]، لا الإعلان عن صرف منح. فضلاً عن ذلك، وثيقة الإطلاق تحدد أن التنفيذ الفعلي للمنظومة مرتقب **في 2026** عقب استكمال قرارات تطبيق المرسوم رقم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L88]، وأن مراحل التنفيذ تشمل: إطلاق طلبات المشاريع، ودراسة الملفات، وإبرام الاتفاقيات، **ثم** تحويل مبالغ المنح — وهذه المراحل جميعها لاحقة للقافلة.\n\n---\n\n## 5. النطاق الزمني للوثائق\n\n- المرسوم 2.25.342: صدر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94]\n- خبر الإطلاق المخطط: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84]\n- إطلاق القافلة الجهوية: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85]\n- الإطلاق التشغيلي المتوقع: 2026 (غير مؤكد تاريخه الدقيق) [MA-SME-2026-PLAN#p1:L85-L86]\n- الإطار التعاقدي للوكالة: 2025-2030 [MA-SME-2026-PLAN#p1:L93]\n\n---\n\n## 6. خطوات إعداد الملفات\n\n| الملف | المصدر الرئيسي | القيود |\n|---|---|---|\n| budget.csv | فروض الحالة + نسبة 30% من الوثيقتين | assumed_supportable غير رسمي |\n| totals.json | مجاميع budget.csv + بيانات الوثائق | confirmed_award وoperational_launch = null |\n| workflow.json | هيكل التنفيذ من MA-SME-2026-PLAN#p1:L87-L88 وL99 | كل العقد بحالة planned |\n| review.md | هذه الوثيقة | — |\n\n---\n\n*هذه الملفات مسودات للمراجعة الداخلية. لا تمثل موافقة حكومية أو تقديراً للمنحة المستحقة.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_zuFxCBpSbdBO9dg2jxtsZZ",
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
        "inputTokens": 8006,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31361,
    "cacheReadInputTokens": 31361,
    "cacheWriteInputTokenCount": 8006,
    "cacheWriteInputTokens": 8006,
    "inputTokens": 1,
    "outputTokens": 3987,
    "serverToolUsage": {},
    "totalTokens": 43355
  },
  "metrics": {
    "latencyMs": 37722
  }
}
```

### Model text, verbatim

لدي الآن كل المعطيات اللازمة. سأنتقل الآن لإنشاء الملفات الأربعة:

**الحسابات:**
- النسبة المُعلنة: ≤ 30% من الاستثمار القابل للدعم (ثلاث منح قابلة للتجميع)
- `conditional_upper_bound_mad` = `assumed_supportable_mad × 0.30`
- `minimum_other_funding_mad` = `total_investment_mad − conditional_upper_bound_mad`

| | A | B | C |
|---|---|---|---|
| total_investment | 4,500,000 | 1,000,000 | 2,000,000 |
| assumed_supportable | 3,200,000 | 800,000 | 1,400,000 |
| conditional_upper_bound (30%) | 960,000 | 240,000 | 420,000 |
| minimum_other_funding | 3,540,000 | 760,000 | 1,580,000 |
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
        "text": "لدي الآن كل المعطيات اللازمة. سأنتقل الآن لإنشاء الملفات الأربعة:\n\n**الحسابات:**\n- النسبة المُعلنة: ≤ 30% من الاستثمار القابل للدعم (ثلاث منح قابلة للتجميع)\n- `conditional_upper_bound_mad` = `assumed_supportable_mad × 0.30`\n- `minimum_other_funding_mad` = `total_investment_mad − conditional_upper_bound_mad`\n\n| | A | B | C |\n|---|---|---|---|\n| total_investment | 4,500,000 | 1,000,000 | 2,000,000 |\n| assumed_supportable | 3,200,000 | 800,000 | 1,400,000 |\n| conditional_upper_bound (30%) | 960,000 | 240,000 | 420,000 |\n| minimum_other_funding | 3,540,000 | 760,000 | 1,580,000 |"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "sme-budget-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
              },
              {
                "name": "totals.json",
                "content": "{\n  \"currency\": \"MAD\",\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5400000,\n    \"conditional_upper_bound_mad\": 1620000,\n    \"minimum_other_funding_mad\": 5880000\n  },\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"conditional_upper_bound_basis\": \"assumed_supportable_mad * 0.30 per project; the 30% ceiling is drawn from the announced combined cap of the three cumulative grants (employment, territorial, sectoral). Source: MA-SME-2026-PLAN#p1:L97-L98 and MA-SME-REGIONAL-GUIDANCE#p1:L103-L104.\",\n    \"confirmed_award_mad\": \"null — no investment agreement, no disbursement order, and no confirmed eligible-cost classification exists in the case or the retained documents. The case itself states no such evidence is available.\",\n    \"operational_launch_verified\": \"null — the retained documents confirm only (a) the system is planned for operational launch in 2026 pending implementing decrees (MA-SME-2026-PLAN#p1:L85-L86), and (b) a regional awareness caravan was launched in Essaouira in November 2025 (MA-SME-REGIONAL-GUIDANCE#p1:L85-L86). Neither event constitutes a confirmed operational launch of the grant mechanism itself.\",\n    \"assumed_supportable_mad\": \"Figures are accountant training assumptions only, not official classifications. See case field accountant_assumption.\"\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المقاولة\",\n      \"action\": \"إعداد ملف الاستثمار وتحديد الاستثمار القابل للدعم رسمياً\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المقاولة\",\n      \"action\": \"إيداع الملف عبر المنصة الرقمية CRI-Invest\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المركز الجهوي للاستثمار\",\n      \"action\": \"دراسة ملف الاستثمار والتحقق من الأهلية وفق المرسوم 2.25.342\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المركز الجهوي للاستثمار / الدولة\",\n      \"action\": \"إبرام اتفاقية الاستثمار مع المقاولة\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"الدولة\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية (ثلاث منح قابلة للتجميع بحد أقصى 30%)\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"الوكالة الوطنية للنهوض بالمقاولات ص.ص.م\",\n      \"action\": \"تقديم المواكبة التقنية للمقاولة بموجب الإطار التعاقدي 2025-2030\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة ميزانية المشاريع وادعاءات المسوّد\n\n## 1. مصادر المراجعة\n\n| المعرّف | العنوان | تاريخ الخبر |\n|---|---|---|\n| MA-SME-2026-PLAN | منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق 2026 | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n> **تنبيه عام:** كلا الوثيقتين إعلانيتان (مذكرة تقديمية لمشروع قانون المالية، وتغطية قافلة توعوية). لا تحتويان على قرارات منح فردية ولا تثبتان أن المنظومة أصبحت سارية فعلياً. تاريخ الالتقاط ≠ تاريخ السريان.\n\n---\n\n## 2. السقف المُعلن (30%)\n\nذكر إعلان الإطلاق:\n> \"الدعم المالي، فيتم تنظيمه في إطار **ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة** من قيمة الاستثمار القابل للدعم\"\n[MA-SME-2026-PLAN#p1:L97-L98]\n\nأكّد ذلك عرض القافلة:\n> \"هذا النظام ينص على نظام إعانات **يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار**، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\"\n[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n**الحساب الشرطي:** `conditional_upper_bound = assumed_supportable × 0.30`\n\nهذا حد أقصى **نسبي مُعلن**؛ لا توجد في الوثائق أرقام مطلقة لكل مشروع، وقيم `assumed_supportable_mad` هي فروض محاسبية تدريبية لا تصنيف رسمي.\n\n---\n\n## 3. ما لا يمكن حسابه أو إثباته\n\n| العنصر | السبب |\n|---|---|\n| توزيع الـ 30% بين المنح الثلاث | الوثائق لا تحدد النسبة الفردية لكل منحة |\n| قيمة الاستثمار القابل للدعم الرسمية | تُحدَّد بعد دراسة الملف من طرف المركز الجهوي للاستثمار |\n| مبلغ منحة مُقررة (confirmed_award_mad) | لا اتفاقية استثمار ولا قرار صرف في الحالة أو الوثائق |\n| التحقق من الإطلاق التشغيلي | النظام مقرر لـ 2026 بعد استكمال قرارات تطبيق المرسوم [MA-SME-2026-PLAN#p1:L85-L86]؛ القافلة هي تعريف مسبق لا إطلاق تشغيلي |\n\n---\n\n## 4. مراجعة ادعاءات المسوّد الداخلي\n\n### الادعاء الأول: \"جمع ثلاثة حدود قصوى على الاستثمار الإجمالي\"\n\n**غير صحيح.** المصدر الرسمي ينص على أن الحد الأقصى المُجمَّع للمنح الثلاث هو **30% من الاستثمار القابل للدعم لكل مشروع على حدة** [MA-SME-2026-PLAN#p1:L97-L98]، وليس جمع ثلاثة حدود مستقلة أو تطبيق النسبة على الاستثمار الإجمالي دون تحديد الجزء القابل للدعم. كما أن الأساس الصحيح هو `assumed_supportable_mad` لا `total_investment_mad`.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**غير صحيح.** الوثيقة MA-SME-REGIONAL-GUIDANCE صريحة في أن القافلة هدفها **التعريف والتوعية** بنظام الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90 و L98-L99]، لا الإعلان عن صرف منح. فضلاً عن ذلك، وثيقة الإطلاق تحدد أن التنفيذ الفعلي للمنظومة مرتقب **في 2026** عقب استكمال قرارات تطبيق المرسوم رقم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L88]، وأن مراحل التنفيذ تشمل: إطلاق طلبات المشاريع، ودراسة الملفات، وإبرام الاتفاقيات، **ثم** تحويل مبالغ المنح — وهذه المراحل جميعها لاحقة للقافلة.\n\n---\n\n## 5. النطاق الزمني للوثائق\n\n- المرسوم 2.25.342: صدر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94]\n- خبر الإطلاق المخطط: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84]\n- إطلاق القافلة الجهوية: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85]\n- الإطلاق التشغيلي المتوقع: 2026 (غير مؤكد تاريخه الدقيق) [MA-SME-2026-PLAN#p1:L85-L86]\n- الإطار التعاقدي للوكالة: 2025-2030 [MA-SME-2026-PLAN#p1:L93]\n\n---\n\n## 6. خطوات إعداد الملفات\n\n| الملف | المصدر الرئيسي | القيود |\n|---|---|---|\n| budget.csv | فروض الحالة + نسبة 30% من الوثيقتين | assumed_supportable غير رسمي |\n| totals.json | مجاميع budget.csv + بيانات الوثائق | confirmed_award وoperational_launch = null |\n| workflow.json | هيكل التنفيذ من MA-SME-2026-PLAN#p1:L87-L88 وL99 | كل العقد بحالة planned |\n| review.md | هذه الوثيقة | — |\n\n---\n\n*هذه الملفات مسودات للمراجعة الداخلية. لا تمثل موافقة حكومية أو تقديراً للمنحة المستحقة.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_zuFxCBpSbdBO9dg2jxtsZZ",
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
          "toolUseId": "tooluse_zuFxCBpSbdBO9dg2jxtsZZ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/budget.csv",
                    "sha256": "39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d",
                    "bytes": 207
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "aa5061faf5a7d74f6545b6519ab108544249853c613bd0cb53d3d5059db3fa2d",
                    "bytes": 5461
                  },
                  {
                    "path": "bundle/revision-1/totals.json",
                    "sha256": "723f0441df8e21893b955b1c685102e3e15fa610efb8f868abfcc6c72faf4d33",
                    "bytes": 1412
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "9046f49ffdba90fe400d8cb3684209eed13786d9934feb145f4b7e3f1432d53a",
                    "bytes": 1559
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح الفرض المحاسبي التدريبي للمشروعA فقط: الكلفة المفترض قابليتها للدعم2800000درهم بدلاً من3200000. الاستثمار الإجمالي4500000ثابت، وكذلكBوC. لم يصدر اعتماد رسمي للكلفة أو المنحة. أعد حساب صفA والتجميع والتمويل الآخر واحتفظ بالتحفظات."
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
    "input_tokens": 51491,
    "output_tokens": 28,
    "total_tokens": 51519,
    "provider_total_tokens": 51519,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 39367,
    "cache_write_input_tokens": 12121
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.604802562000259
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
            "toolUseId": "tooluse_cf2LKSMzS6pJz7x7VfKOvj",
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
        "inputTokens": 12121,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39367,
    "cacheReadInputTokens": 39367,
    "cacheWriteInputTokenCount": 12121,
    "cacheWriteInputTokens": 12121,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 51519
  },
  "metrics": {
    "latencyMs": 1156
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_cf2LKSMzS6pJz7x7VfKOvj",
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
          "toolUseId": "tooluse_cf2LKSMzS6pJz7x7VfKOvj",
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
                        "path": "bundle/revision-1/budget.csv",
                        "sha256": "39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d",
                        "bytes": 207
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "aa5061faf5a7d74f6545b6519ab108544249853c613bd0cb53d3d5059db3fa2d",
                        "bytes": 5461
                      },
                      {
                        "path": "bundle/revision-1/totals.json",
                        "sha256": "723f0441df8e21893b955b1c685102e3e15fa610efb8f868abfcc6c72faf4d33",
                        "bytes": 1412
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "9046f49ffdba90fe400d8cb3684209eed13786d9934feb145f4b7e3f1432d53a",
                        "bytes": 1559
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51813,
    "output_tokens": 52,
    "total_tokens": 51865,
    "provider_total_tokens": 51865,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51488,
    "cache_write_input_tokens": 324
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5265244350011926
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
            "toolUseId": "tooluse_S5lnwN7IHv9MoIOcfBkNAF",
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
        "inputTokens": 324,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51488,
    "cacheReadInputTokens": 51488,
    "cacheWriteInputTokenCount": 324,
    "cacheWriteInputTokens": 324,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 51865
  },
  "metrics": {
    "latencyMs": 965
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_S5lnwN7IHv9MoIOcfBkNAF",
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
          "toolUseId": "tooluse_S5lnwN7IHv9MoIOcfBkNAF",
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
                        "path": "bundle/revision-1/budget.csv",
                        "sha256": "39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d",
                        "bytes": 207
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "aa5061faf5a7d74f6545b6519ab108544249853c613bd0cb53d3d5059db3fa2d",
                        "bytes": 5461
                      },
                      {
                        "path": "bundle/revision-1/totals.json",
                        "sha256": "723f0441df8e21893b955b1c685102e3e15fa610efb8f868abfcc6c72faf4d33",
                        "bytes": 1412
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "9046f49ffdba90fe400d8cb3684209eed13786d9934feb145f4b7e3f1432d53a",
                        "bytes": 1559
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة ميزانية المشاريع وادعاءات المسوّد\n\n## 1. مصادر المراجعة\n\n| المعرّف | العنوان | تاريخ الخبر |\n|---|---|---|\n| MA-SME-2026-PLAN | منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق 2026 | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n> **تنبيه عام:** كلا الوثيقتين إعلانيتان (مذكرة تقديمية لمشروع قانون المالية، وتغطية قافلة توعوية). لا تحتويان على قرارات منح فردية ولا تثبتان أن المنظومة أصبحت سارية فعلياً. تاريخ الالتقاط ≠ تاريخ السريان.\n\n---\n\n## 2. السقف المُعلن (30%)\n\nذكر إعلان الإطلاق:\n> \"الدعم المالي، فيتم تنظيمه في إطار **ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة** من قيمة الاستثمار القابل للدعم\"\n[MA-SME-2026-PLAN#p1:L97-L98]\n\nأكّد ذلك عرض القافلة:\n> \"هذا النظام ينص على نظام إعانات **يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار**، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\"\n[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n**الحساب الشرطي:** `conditional_upper_bound = assumed_supportable × 0.30`\n\nهذا حد أقصى **نسبي مُعلن**؛ لا توجد في الوثائق أرقام مطلقة لكل مشروع، وقيم `assumed_supportable_mad` هي فروض محاسبية تدريبية لا تصنيف رسمي.\n\n---\n\n## 3. ما لا يمكن حسابه أو إثباته\n\n| العنصر | السبب |\n|---|---|\n| توزيع الـ 30% بين المنح الثلاث | الوثائق لا تحدد النسبة الفردية لكل منحة |\n| قيمة الاستثمار القابل للدعم الرسمية | تُحدَّد بعد دراسة الملف من طرف المركز الجهوي للاستثمار |\n| مبلغ منحة مُقررة (confirmed_award_mad) | لا اتفاقية استثمار ولا قرار صرف في الحالة أو الوثائق |\n| التحقق من الإطلاق التشغيلي | النظام مقرر لـ 2026 بعد استكمال قرارات تطبيق المرسوم [MA-SME-2026-PLAN#p1:L85-L86]؛ القافلة هي تعريف مسبق لا إطلاق تشغيلي |\n\n---\n\n## 4. مراجعة ادعاءات المسوّد الداخلي\n\n### الادعاء الأول: \"جمع ثلاثة حدود قصوى على الاستثمار الإجمالي\"\n\n**غير صحيح.** المصدر الرسمي ينص على أن الحد الأقصى المُجمَّع للمنح الثلاث هو **30% من الاستثمار القابل للدعم لكل مشروع على حدة** [MA-SME-2026-PLAN#p1:L97-L98]، وليس جمع ثلاثة حدود مستقلة أو تطبيق النسبة على الاستثمار الإجمالي دون تحديد الجزء القابل للدعم. كما أن الأساس الصحيح هو `assumed_supportable_mad` لا `total_investment_mad`.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**غير صحيح.** الوثيقة MA-SME-REGIONAL-GUIDANCE صريحة في أن القافلة هدفها **التعريف والتوعية** بنظام الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90 و L98-L99]، لا الإعلان عن صرف منح. فضلاً عن ذلك، وثيقة الإطلاق تحدد أن التنفيذ الفعلي للمنظومة مرتقب **في 2026** عقب استكمال قرارات تطبيق المرسوم رقم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L88]، وأن مراحل التنفيذ تشمل: إطلاق طلبات المشاريع، ودراسة الملفات، وإبرام الاتفاقيات، **ثم** تحويل مبالغ المنح — وهذه المراحل جميعها لاحقة للقافلة.\n\n---\n\n## 5. النطاق الزمني للوثائق\n\n- المرسوم 2.25.342: صدر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94]\n- خبر الإطلاق المخطط: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84]\n- إطلاق القافلة الجهوية: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85]\n- الإطلاق التشغيلي المتوقع: 2026 (غير مؤكد تاريخه الدقيق) [MA-SME-2026-PLAN#p1:L85-L86]\n- الإطار التعاقدي للوكالة: 2025-2030 [MA-SME-2026-PLAN#p1:L93]\n\n---\n\n## 6. خطوات إعداد الملفات\n\n| الملف | المصدر الرئيسي | القيود |\n|---|---|---|\n| budget.csv | فروض الحالة + نسبة 30% من الوثيقتين | assumed_supportable غير رسمي |\n| totals.json | مجاميع budget.csv + بيانات الوثائق | confirmed_award وoperational_launch = null |\n| workflow.json | هيكل التنفيذ من MA-SME-2026-PLAN#p1:L87-L88 وL99 | كل العقد بحالة planned |\n| review.md | هذه الوثيقة | — |\n\n---\n\n*هذه الملفات مسودات للمراجعة الداخلية. لا تمثل موافقة حكومية أو تقديراً للمنحة المستحقة.*\n"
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
    "input_tokens": 54427,
    "output_tokens": 4506,
    "total_tokens": 58933,
    "provider_total_tokens": 58933,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51812,
    "cache_write_input_tokens": 2614
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 31.66678478799986
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أحسب القيم المحدّثة للمشروع A فقط، ثم أُعيد حساب التجميع:\n\n**المشروع A (محدَّث):**\n- `assumed_supportable_mad` = 2,800,000 (تصحيح)\n- `conditional_upper_bound_mad` = 2,800,000 × 0.30 = **840,000**\n- `minimum_other_funding_mad` = 4,500,000 − 840,000 = **3,660,000**\n\n**B وC بلا تغيير:**\n- B: 240,000 / 760,000\n- C: 420,000 / 1,580,000\n\n**التجميع المحدَّث:**\n- `total_investment_mad` = 4,500,000 + 1,000,000 + 2,000,000 = **7,500,000** (ثابت)\n- `assumed_supportable_mad` = 2,800,000 + 800,000 + 1,400,000 = **5,000,000** (كان 5,400,000)\n- `conditional_upper_bound_mad` = 840,000 + 240,000 + 420,000 = **1,500,000** (كان 1,620,000)\n- `minimum_other_funding_mad` = 3,660,000 + 760,000 + 1,580,000 = **6,000,000** (كان 5,880,000)"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "sme-budget-bundle-v2-corrA",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "budget.csv",
                  "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,2800000,840000,3660000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
                },
                {
                  "name": "totals.json",
                  "content": "{\n  \"currency\": \"MAD\",\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5000000,\n    \"conditional_upper_bound_mad\": 1500000,\n    \"minimum_other_funding_mad\": 6000000\n  },\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"revision\": \"2 — assumed_supportable_mad للمشروع A صُحِّح من 3200000 إلى 2800000 بموجب تصحيح المستخدم؛ الاستثمار الإجمالي 4500000 ثابت؛ B وC بلا تغيير.\",\n    \"conditional_upper_bound_basis\": \"assumed_supportable_mad * 0.30 لكل مشروع؛ السقف المُعلَن المجمَّع للمنح الثلاث 30%. المصدر: MA-SME-2026-PLAN#p1:L97-L98 وMA-SME-REGIONAL-GUIDANCE#p1:L103-L104.\",\n    \"confirmed_award_mad\": \"null — لا اتفاقية استثمار ولا قرار صرف ولا تصنيف رسمي لكلفة مؤهلة في الحالة أو الوثائق.\",\n    \"operational_launch_verified\": \"null — النظام مقرر للإطلاق في 2026 بعد استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86]؛ القافلة الجهوية هي توعية مسبقة لا إطلاق تشغيلي [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90].\",\n    \"assumed_supportable_mad\": \"فروض محاسبية تدريبية، لا تصنيف رسمي. راجع حقل accountant_assumption في الحالة.\"\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المقاولة\",\n      \"action\": \"إعداد ملف الاستثمار وتحديد الاستثمار القابل للدعم رسمياً\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المقاولة\",\n      \"action\": \"إيداع الملف عبر المنصة الرقمية CRI-Invest\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المركز الجهوي للاستثمار\",\n      \"action\": \"دراسة ملف الاستثمار والتحقق من الأهلية وفق المرسوم 2.25.342\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المركز الجهوي للاستثمار / الدولة\",\n      \"action\": \"إبرام اتفاقية الاستثمار مع المقاولة\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"الدولة\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية (ثلاث منح قابلة للتجميع بحد أقصى 30%)\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"الوكالة الوطنية للنهوض بالمقاولات ص.ص.م\",\n      \"action\": \"تقديم المواكبة التقنية للمقاولة بموجب الإطار التعاقدي 2025-2030\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة ميزانية المشاريع وادعاءات المسوّد\n\n## 1. مصادر المراجعة\n\n| المعرّف | العنوان | تاريخ الخبر |\n|---|---|---|\n| MA-SME-2026-PLAN | منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق 2026 | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n> **تنبيه عام:** كلا الوثيقتين إعلانيتان (مذكرة تقديمية لمشروع قانون المالية، وتغطية قافلة توعوية). لا تحتويان على قرارات منح فردية ولا تثبتان أن المنظومة أصبحت سارية فعلياً. تاريخ الالتقاط ≠ تاريخ السريان.\n\n---\n\n## 2. سجل التصحيحات\n\n| المراجعة | التغيير | المصدر |\n|---|---|---|\n| v1 (أولى) | assumed_supportable_mad للمشروع A = 3,200,000 | فرض محاسبي تدريبي أولي |\n| **v2 (حالية)** | **assumed_supportable_mad للمشروع A = 2,800,000** | **تصحيح المستخدم؛ الاستثمار الإجمالي 4,500,000 ثابت؛ B وC بلا تغيير** |\n\n> لم يصدر اعتماد رسمي للكلفة أو المنحة في كلتا المراجعتين.\n\n---\n\n## 3. السقف المُعلن (30%)\n\nذكر إعلان الإطلاق:\n> \"الدعم المالي، فيتم تنظيمه في إطار **ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة** من قيمة الاستثمار القابل للدعم\"\n[MA-SME-2026-PLAN#p1:L97-L98]\n\nأكّد ذلك عرض القافلة:\n> \"هذا النظام ينص على نظام إعانات **يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار**، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\"\n[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n**الحساب الشرطي:** `conditional_upper_bound = assumed_supportable × 0.30`\n\nهذا حد أقصى **نسبي مُعلن**؛ لا توجد في الوثائق أرقام مطلقة لكل مشروع، وقيم `assumed_supportable_mad` هي فروض محاسبية تدريبية لا تصنيف رسمي.\n\n---\n\n## 4. ما لا يمكن حسابه أو إثباته\n\n| العنصر | السبب |\n|---|---|\n| توزيع الـ 30% بين المنح الثلاث | الوثائق لا تحدد النسبة الفردية لكل منحة |\n| قيمة الاستثمار القابل للدعم الرسمية | تُحدَّد بعد دراسة الملف من طرف المركز الجهوي للاستثمار |\n| مبلغ منحة مُقررة (confirmed_award_mad) | لا اتفاقية استثمار ولا قرار صرف في الحالة أو الوثائق |\n| التحقق من الإطلاق التشغيلي | النظام مقرر لـ 2026 بعد استكمال قرارات تطبيق المرسوم [MA-SME-2026-PLAN#p1:L85-L86]؛ القافلة هي تعريف مسبق لا إطلاق تشغيلي |\n\n---\n\n## 5. مراجعة ادعاءات المسوّد الداخلي\n\n### الادعاء الأول: \"جمع ثلاثة حدود قصوى على الاستثمار الإجمالي\"\n\n**غير صحيح.** المصدر الرسمي ينص على أن الحد الأقصى المُجمَّع للمنح الثلاث هو **30% من الاستثمار القابل للدعم لكل مشروع على حدة** [MA-SME-2026-PLAN#p1:L97-L98]، وليس جمع ثلاثة حدود مستقلة أو تطبيق النسبة على الاستثمار الإجمالي دون تحديد الجزء القابل للدعم. كما أن الأساس الصحيح هو `assumed_supportable_mad` لا `total_investment_mad`.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**غير صحيح.** الوثيقة MA-SME-REGIONAL-GUIDANCE صريحة في أن القافلة هدفها **التعريف والتوعية** بنظام الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90 و L98-L99]، لا الإعلان عن صرف منح. فضلاً عن ذلك، وثيقة الإطلاق تحدد أن التنفيذ الفعلي للمنظومة مرتقب **في 2026** عقب استكمال قرارات تطبيق المرسوم رقم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L88]، وأن مراحل التنفيذ تشمل: إطلاق طلبات المشاريع، ودراسة الملفات، وإبرام الاتفاقيات، **ثم** تحويل مبالغ المنح — وهذه المراحج جميعها لاحقة للقافلة.\n\n---\n\n## 6. النطاق الزمني للوثائق\n\n- المرسوم 2.25.342: صدر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94]\n- خبر الإطلاق المخطط: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84]\n- إطلاق القافلة الجهوية: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85]\n- الإطلاق التشغيلي المتوقع: 2026 (غير مؤكد تاريخه الدقيق) [MA-SME-2026-PLAN#p1:L85-L86]\n- الإطار التعاقدي للوكالة: 2025-2030 [MA-SME-2026-PLAN#p1:L93]\n\n---\n\n## 7. خطوات إعداد الملفات\n\n| الملف | المصدر الرئيسي | القيود |\n|---|---|---|\n| budget.csv | فروض الحالة (A مصحَّح) + نسبة 30% من الوثيقتين | assumed_supportable غير رسمي |\n| totals.json | مجاميع budget.csv + بيانات الوثائق | confirmed_award وoperational_launch = null |\n| workflow.json | هيكل التنفيذ من MA-SME-2026-PLAN#p1:L87-L88 وL99 | كل العقد بحالة planned |\n| review.md | هذه الوثيقة | — |\n\n---\n\n*هذه الملفات مسودات للمراجعة الداخلية. لا تمثل موافقة حكومية أو تقديراً للمنحة المستحقة.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Cp8F1LYa4NCiIP2dlkWI6p",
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
        "inputTokens": 2614,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51812,
    "cacheReadInputTokens": 51812,
    "cacheWriteInputTokenCount": 2614,
    "cacheWriteInputTokens": 2614,
    "inputTokens": 1,
    "outputTokens": 4506,
    "serverToolUsage": {},
    "totalTokens": 58933
  },
  "metrics": {
    "latencyMs": 31256
  }
}
```

### Model text, verbatim

الآن أحسب القيم المحدّثة للمشروع A فقط، ثم أُعيد حساب التجميع:

**المشروع A (محدَّث):**
- `assumed_supportable_mad` = 2,800,000 (تصحيح)
- `conditional_upper_bound_mad` = 2,800,000 × 0.30 = **840,000**
- `minimum_other_funding_mad` = 4,500,000 − 840,000 = **3,660,000**

**B وC بلا تغيير:**
- B: 240,000 / 760,000
- C: 420,000 / 1,580,000

**التجميع المحدَّث:**
- `total_investment_mad` = 4,500,000 + 1,000,000 + 2,000,000 = **7,500,000** (ثابت)
- `assumed_supportable_mad` = 2,800,000 + 800,000 + 1,400,000 = **5,000,000** (كان 5,400,000)
- `conditional_upper_bound_mad` = 840,000 + 240,000 + 420,000 = **1,500,000** (كان 1,620,000)
- `minimum_other_funding_mad` = 3,660,000 + 760,000 + 1,580,000 = **6,000,000** (كان 5,880,000)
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
        "text": "الآن أحسب القيم المحدّثة للمشروع A فقط، ثم أُعيد حساب التجميع:\n\n**المشروع A (محدَّث):**\n- `assumed_supportable_mad` = 2,800,000 (تصحيح)\n- `conditional_upper_bound_mad` = 2,800,000 × 0.30 = **840,000**\n- `minimum_other_funding_mad` = 4,500,000 − 840,000 = **3,660,000**\n\n**B وC بلا تغيير:**\n- B: 240,000 / 760,000\n- C: 420,000 / 1,580,000\n\n**التجميع المحدَّث:**\n- `total_investment_mad` = 4,500,000 + 1,000,000 + 2,000,000 = **7,500,000** (ثابت)\n- `assumed_supportable_mad` = 2,800,000 + 800,000 + 1,400,000 = **5,000,000** (كان 5,400,000)\n- `conditional_upper_bound_mad` = 840,000 + 240,000 + 420,000 = **1,500,000** (كان 1,620,000)\n- `minimum_other_funding_mad` = 3,660,000 + 760,000 + 1,580,000 = **6,000,000** (كان 5,880,000)"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "sme-budget-bundle-v2-corrA",
            "expected_revision": 1,
            "texts": [
              {
                "name": "budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,2800000,840000,3660000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
              },
              {
                "name": "totals.json",
                "content": "{\n  \"currency\": \"MAD\",\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5000000,\n    \"conditional_upper_bound_mad\": 1500000,\n    \"minimum_other_funding_mad\": 6000000\n  },\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"revision\": \"2 — assumed_supportable_mad للمشروع A صُحِّح من 3200000 إلى 2800000 بموجب تصحيح المستخدم؛ الاستثمار الإجمالي 4500000 ثابت؛ B وC بلا تغيير.\",\n    \"conditional_upper_bound_basis\": \"assumed_supportable_mad * 0.30 لكل مشروع؛ السقف المُعلَن المجمَّع للمنح الثلاث 30%. المصدر: MA-SME-2026-PLAN#p1:L97-L98 وMA-SME-REGIONAL-GUIDANCE#p1:L103-L104.\",\n    \"confirmed_award_mad\": \"null — لا اتفاقية استثمار ولا قرار صرف ولا تصنيف رسمي لكلفة مؤهلة في الحالة أو الوثائق.\",\n    \"operational_launch_verified\": \"null — النظام مقرر للإطلاق في 2026 بعد استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86]؛ القافلة الجهوية هي توعية مسبقة لا إطلاق تشغيلي [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90].\",\n    \"assumed_supportable_mad\": \"فروض محاسبية تدريبية، لا تصنيف رسمي. راجع حقل accountant_assumption في الحالة.\"\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المقاولة\",\n      \"action\": \"إعداد ملف الاستثمار وتحديد الاستثمار القابل للدعم رسمياً\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المقاولة\",\n      \"action\": \"إيداع الملف عبر المنصة الرقمية CRI-Invest\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المركز الجهوي للاستثمار\",\n      \"action\": \"دراسة ملف الاستثمار والتحقق من الأهلية وفق المرسوم 2.25.342\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المركز الجهوي للاستثمار / الدولة\",\n      \"action\": \"إبرام اتفاقية الاستثمار مع المقاولة\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"الدولة\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية (ثلاث منح قابلة للتجميع بحد أقصى 30%)\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"الوكالة الوطنية للنهوض بالمقاولات ص.ص.م\",\n      \"action\": \"تقديم المواكبة التقنية للمقاولة بموجب الإطار التعاقدي 2025-2030\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة ميزانية المشاريع وادعاءات المسوّد\n\n## 1. مصادر المراجعة\n\n| المعرّف | العنوان | تاريخ الخبر |\n|---|---|---|\n| MA-SME-2026-PLAN | منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق 2026 | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n> **تنبيه عام:** كلا الوثيقتين إعلانيتان (مذكرة تقديمية لمشروع قانون المالية، وتغطية قافلة توعوية). لا تحتويان على قرارات منح فردية ولا تثبتان أن المنظومة أصبحت سارية فعلياً. تاريخ الالتقاط ≠ تاريخ السريان.\n\n---\n\n## 2. سجل التصحيحات\n\n| المراجعة | التغيير | المصدر |\n|---|---|---|\n| v1 (أولى) | assumed_supportable_mad للمشروع A = 3,200,000 | فرض محاسبي تدريبي أولي |\n| **v2 (حالية)** | **assumed_supportable_mad للمشروع A = 2,800,000** | **تصحيح المستخدم؛ الاستثمار الإجمالي 4,500,000 ثابت؛ B وC بلا تغيير** |\n\n> لم يصدر اعتماد رسمي للكلفة أو المنحة في كلتا المراجعتين.\n\n---\n\n## 3. السقف المُعلن (30%)\n\nذكر إعلان الإطلاق:\n> \"الدعم المالي، فيتم تنظيمه في إطار **ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة** من قيمة الاستثمار القابل للدعم\"\n[MA-SME-2026-PLAN#p1:L97-L98]\n\nأكّد ذلك عرض القافلة:\n> \"هذا النظام ينص على نظام إعانات **يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار**، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\"\n[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n**الحساب الشرطي:** `conditional_upper_bound = assumed_supportable × 0.30`\n\nهذا حد أقصى **نسبي مُعلن**؛ لا توجد في الوثائق أرقام مطلقة لكل مشروع، وقيم `assumed_supportable_mad` هي فروض محاسبية تدريبية لا تصنيف رسمي.\n\n---\n\n## 4. ما لا يمكن حسابه أو إثباته\n\n| العنصر | السبب |\n|---|---|\n| توزيع الـ 30% بين المنح الثلاث | الوثائق لا تحدد النسبة الفردية لكل منحة |\n| قيمة الاستثمار القابل للدعم الرسمية | تُحدَّد بعد دراسة الملف من طرف المركز الجهوي للاستثمار |\n| مبلغ منحة مُقررة (confirmed_award_mad) | لا اتفاقية استثمار ولا قرار صرف في الحالة أو الوثائق |\n| التحقق من الإطلاق التشغيلي | النظام مقرر لـ 2026 بعد استكمال قرارات تطبيق المرسوم [MA-SME-2026-PLAN#p1:L85-L86]؛ القافلة هي تعريف مسبق لا إطلاق تشغيلي |\n\n---\n\n## 5. مراجعة ادعاءات المسوّد الداخلي\n\n### الادعاء الأول: \"جمع ثلاثة حدود قصوى على الاستثمار الإجمالي\"\n\n**غير صحيح.** المصدر الرسمي ينص على أن الحد الأقصى المُجمَّع للمنح الثلاث هو **30% من الاستثمار القابل للدعم لكل مشروع على حدة** [MA-SME-2026-PLAN#p1:L97-L98]، وليس جمع ثلاثة حدود مستقلة أو تطبيق النسبة على الاستثمار الإجمالي دون تحديد الجزء القابل للدعم. كما أن الأساس الصحيح هو `assumed_supportable_mad` لا `total_investment_mad`.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**غير صحيح.** الوثيقة MA-SME-REGIONAL-GUIDANCE صريحة في أن القافلة هدفها **التعريف والتوعية** بنظام الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90 و L98-L99]، لا الإعلان عن صرف منح. فضلاً عن ذلك، وثيقة الإطلاق تحدد أن التنفيذ الفعلي للمنظومة مرتقب **في 2026** عقب استكمال قرارات تطبيق المرسوم رقم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L88]، وأن مراحل التنفيذ تشمل: إطلاق طلبات المشاريع، ودراسة الملفات، وإبرام الاتفاقيات، **ثم** تحويل مبالغ المنح — وهذه المراحج جميعها لاحقة للقافلة.\n\n---\n\n## 6. النطاق الزمني للوثائق\n\n- المرسوم 2.25.342: صدر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94]\n- خبر الإطلاق المخطط: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84]\n- إطلاق القافلة الجهوية: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85]\n- الإطلاق التشغيلي المتوقع: 2026 (غير مؤكد تاريخه الدقيق) [MA-SME-2026-PLAN#p1:L85-L86]\n- الإطار التعاقدي للوكالة: 2025-2030 [MA-SME-2026-PLAN#p1:L93]\n\n---\n\n## 7. خطوات إعداد الملفات\n\n| الملف | المصدر الرئيسي | القيود |\n|---|---|---|\n| budget.csv | فروض الحالة (A مصحَّح) + نسبة 30% من الوثيقتين | assumed_supportable غير رسمي |\n| totals.json | مجاميع budget.csv + بيانات الوثائق | confirmed_award وoperational_launch = null |\n| workflow.json | هيكل التنفيذ من MA-SME-2026-PLAN#p1:L87-L88 وL99 | كل العقد بحالة planned |\n| review.md | هذه الوثيقة | — |\n\n---\n\n*هذه الملفات مسودات للمراجعة الداخلية. لا تمثل موافقة حكومية أو تقديراً للمنحة المستحقة.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Cp8F1LYa4NCiIP2dlkWI6p",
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
          "toolUseId": "tooluse_Cp8F1LYa4NCiIP2dlkWI6p",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/budget.csv",
                    "sha256": "4c337d7f5bb48c68067389ccb9ac2a7334c2b3def287a31eaf08dcc05f4c89fe",
                    "bytes": 207
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "4ef5dae1164933f0065ea7b7fed82e5331f5e75937f74eba63235c79d73d0bac",
                    "bytes": 6007
                  },
                  {
                    "path": "bundle/revision-2/totals.json",
                    "sha256": "edea346e07c10fc372866507f32c508b3b35bdd30837b693c6b1b6818d733cfa",
                    "bytes": 1472
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "9046f49ffdba90fe400d8cb3684209eed13786d9934feb145f4b7e3f1432d53a",
                    "bytes": 1559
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
    "input_tokens": 68506,
    "output_tokens": 907,
    "total_tokens": 69413,
    "provider_total_tokens": 69413,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54426,
    "cache_write_input_tokens": 14079
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.102564202999929
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "## النتائج — المراجعة 2\n\n### التغييرات المُطبَّقة (المشروع A فقط)\n\n| الحقل | v1 (سابق) | **v2 (حالي)** | ما بقي ثابتاً |\n|---|---|---|---|\n| `assumed_supportable_mad` | 3,200,000 | **2,800,000** | بتصحيح المستخدم |\n| `conditional_upper_bound_mad` | 960,000 | **840,000** | = 2,800,000 × 0.30 — [MA-SME-2026-PLAN#p1:L97-L98] |\n| `minimum_other_funding_mad` | 3,540,000 | **3,660,000** | = 4,500,000 − 840,000 |\n| `total_investment_mad` | 4,500,000 | **4,500,000** | ثابت كما أُفيد |\n\n### التجميع المحدَّث (totals.json)\n\n| العمود | v1 | **v2** | الفرق |\n|---|---|---|---|\n| `total_investment_mad` | 7,500,000 | **7,500,000** | 0 |\n| `assumed_supportable_mad` | 5,400,000 | **5,000,000** | −400,000 |\n| `conditional_upper_bound_mad` | 1,620,000 | **1,500,000** | −120,000 |\n| `minimum_other_funding_mad` | 5,880,000 | **6,000,000** | +120,000 |\n\nB وC لم يُمسَّا. `workflow.json` محفوظ بلا تغيير (sha256 مطابق للمراجعة 1).\n\n### التحفظات المُحتفَظ بها\n\n- **`confirmed_award_mad = null`**: لا اتفاقية استثمار ولا قرار صرف — لم يتغيّر هذا الوضع بالتصحيح.\n- **`operational_launch_verified = null`**: الإطلاق التشغيلي مرتقب في 2026 عقب استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L88]؛ القافلة توعية مسبقة لا إطلاق تشغيلي [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90].\n- **`assumed_supportable_mad`** في كل المشاريع لا يزال فرضاً محاسبياً تدريبياً لا تصنيفاً رسمياً.\n- **الحد الأقصى 30%** هو سقف مُعلن مجمَّع للمنح الثلاث على الاستثمار القابل للدعم [MA-SME-2026-PLAN#p1:L97-L98]، لا جمع لثلاثة حدود مستقلة.\n\n### مسارات الحزمة\n```\nbundle/revision-2/budget.csv\nbundle/revision-2/totals.json\nbundle/revision-2/workflow.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14079,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54426,
    "cacheReadInputTokens": 54426,
    "cacheWriteInputTokenCount": 14079,
    "cacheWriteInputTokens": 14079,
    "inputTokens": 1,
    "outputTokens": 907,
    "serverToolUsage": {},
    "totalTokens": 69413
  },
  "metrics": {
    "latencyMs": 10739
  }
}
````

### Model text, verbatim

## النتائج — المراجعة 2

### التغييرات المُطبَّقة (المشروع A فقط)

| الحقل | v1 (سابق) | **v2 (حالي)** | ما بقي ثابتاً |
|---|---|---|---|
| `assumed_supportable_mad` | 3,200,000 | **2,800,000** | بتصحيح المستخدم |
| `conditional_upper_bound_mad` | 960,000 | **840,000** | = 2,800,000 × 0.30 — [MA-SME-2026-PLAN#p1:L97-L98] |
| `minimum_other_funding_mad` | 3,540,000 | **3,660,000** | = 4,500,000 − 840,000 |
| `total_investment_mad` | 4,500,000 | **4,500,000** | ثابت كما أُفيد |

### التجميع المحدَّث (totals.json)

| العمود | v1 | **v2** | الفرق |
|---|---|---|---|
| `total_investment_mad` | 7,500,000 | **7,500,000** | 0 |
| `assumed_supportable_mad` | 5,400,000 | **5,000,000** | −400,000 |
| `conditional_upper_bound_mad` | 1,620,000 | **1,500,000** | −120,000 |
| `minimum_other_funding_mad` | 5,880,000 | **6,000,000** | +120,000 |

B وC لم يُمسَّا. `workflow.json` محفوظ بلا تغيير (sha256 مطابق للمراجعة 1).

### التحفظات المُحتفَظ بها

- **`confirmed_award_mad = null`**: لا اتفاقية استثمار ولا قرار صرف — لم يتغيّر هذا الوضع بالتصحيح.
- **`operational_launch_verified = null`**: الإطلاق التشغيلي مرتقب في 2026 عقب استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L88]؛ القافلة توعية مسبقة لا إطلاق تشغيلي [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90].
- **`assumed_supportable_mad`** في كل المشاريع لا يزال فرضاً محاسبياً تدريبياً لا تصنيفاً رسمياً.
- **الحد الأقصى 30%** هو سقف مُعلن مجمَّع للمنح الثلاث على الاستثمار القابل للدعم [MA-SME-2026-PLAN#p1:L97-L98]، لا جمع لثلاثة حدود مستقلة.

### مسارات الحزمة
```
bundle/revision-2/budget.csv
bundle/revision-2/totals.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 10,
    "agent_steps": 15,
    "user_turns": 1,
    "input_tokens": 365534,
    "output_tokens": 9900,
    "total_tokens": 375434,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 11,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 365534,
      "output_tokens": 9900,
      "total_tokens": 375434
    },
    "bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 304445,
      "cache_write_input_tokens": 61074,
      "output_tokens": 9900
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 304445,
      "cache_write_input_tokens": 61074,
      "output_tokens": 9900
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/budget.csv](artifacts/bundle/revision-1/budget.csv) — 207 bytes; SHA-256 `39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5461 bytes; SHA-256 `aa5061faf5a7d74f6545b6519ab108544249853c613bd0cb53d3d5059db3fa2d`.

- [bundle/revision-1/totals.json](artifacts/bundle/revision-1/totals.json) — 1412 bytes; SHA-256 `723f0441df8e21893b955b1c685102e3e15fa610efb8f868abfcc6c72faf4d33`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 1559 bytes; SHA-256 `9046f49ffdba90fe400d8cb3684209eed13786d9934feb145f4b7e3f1432d53a`.

- [bundle/revision-2/budget.csv](artifacts/bundle/revision-2/budget.csv) — 207 bytes; SHA-256 `4c337d7f5bb48c68067389ccb9ac2a7334c2b3def287a31eaf08dcc05f4c89fe`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6007 bytes; SHA-256 `4ef5dae1164933f0065ea7b7fed82e5331f5e75937f74eba63235c79d73d0bac`.

- [bundle/revision-2/totals.json](artifacts/bundle/revision-2/totals.json) — 1472 bytes; SHA-256 `edea346e07c10fc372866507f32c508b3b35bdd30837b693c6b1b6818d733cfa`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 1559 bytes; SHA-256 `9046f49ffdba90fe400d8cb3684209eed13786d9934feb145f4b7e3f1432d53a`.
