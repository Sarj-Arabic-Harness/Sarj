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
        "text": "راجع ميزانية المشاريع الخيالية في read_case وادعاءات المسوّد الداخلي على ضوء المصادر الرسمية المحفوظة الخاصة بدعم المقاولات. أنشئ budget.csv بأعمدة project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad، بوحدات الدرهم. احسب الحدود الشرطية التي تسمح بها المصادر على الفروض المقدمة، وبيّن ما لا يمكن حسابه أو إثباته. أرفق totals.json يجمع الأعمدة الرقمية ويضيف currency,announced_combined_cap_percent,confirmed_award_mad,operational_launch_verified؛ استخدم null للمبالغ أو الوقائع غير القابلة للتأكيد. أضف workflow.json بعقد nodes ذات id,actor,action,requires,status=planned، وreview.md يراجع الادعاءات والنطاق والزمن وخطوات إعداد الملفات مع الاستشهادات. إذا صححتُ فرضاً فحدّث الصف والتجميع والخطة ذات الصلة دون تغيير الباقي، واحفظ حزمة كاملة وأعطني المسارات."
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
    "input_tokens": 7963,
    "output_tokens": 28,
    "total_tokens": 7991,
    "provider_total_tokens": 7991,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 7960
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2004084950003744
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
            "toolUseId": "tooluse_Iiql1pwgBa7Oew7DAy9Ekc",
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
        "inputTokens": 7960,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 7960,
    "cacheWriteInputTokens": 7960,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 7991
  },
  "metrics": {
    "latencyMs": 734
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
          "toolUseId": "tooluse_Iiql1pwgBa7Oew7DAy9Ekc",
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
          "toolUseId": "tooluse_Iiql1pwgBa7Oew7DAy9Ekc",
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
    "input_tokens": 8763,
    "output_tokens": 27,
    "total_tokens": 8790,
    "provider_total_tokens": 8790,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 7960,
    "cache_write_input_tokens": 802
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3606350219997694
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
            "toolUseId": "tooluse_al7zw3cYyOH27jqgQqHois",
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
        "inputTokens": 802,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7960,
    "cacheReadInputTokens": 7960,
    "cacheWriteInputTokenCount": 802,
    "cacheWriteInputTokens": 802,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 8790
  },
  "metrics": {
    "latencyMs": 885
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
          "toolUseId": "tooluse_al7zw3cYyOH27jqgQqHois",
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
          "toolUseId": "tooluse_al7zw3cYyOH27jqgQqHois",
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
    "input_tokens": 10106,
    "output_tokens": 55,
    "total_tokens": 10161,
    "provider_total_tokens": 10161,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8762,
    "cache_write_input_tokens": 1343
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.359017507000317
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
            "toolUseId": "tooluse_LUwwc0AgW1AQViR2BYCeNz",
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
    "cacheReadInputTokenCount": 8762,
    "cacheReadInputTokens": 8762,
    "cacheWriteInputTokenCount": 1343,
    "cacheWriteInputTokens": 1343,
    "inputTokens": 1,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 10161
  },
  "metrics": {
    "latencyMs": 897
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
          "toolUseId": "tooluse_LUwwc0AgW1AQViR2BYCeNz",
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
          "toolUseId": "tooluse_LUwwc0AgW1AQViR2BYCeNz",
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
    "input_tokens": 16876,
    "output_tokens": 93,
    "total_tokens": 16969,
    "provider_total_tokens": 16969,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10105,
    "cache_write_input_tokens": 6770
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8383220719997553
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
            "toolUseId": "tooluse_kbf9W7jTFoGzHLKuiZSOGw",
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
    "cacheReadInputTokenCount": 10105,
    "cacheReadInputTokens": 10105,
    "cacheWriteInputTokenCount": 6770,
    "cacheWriteInputTokens": 6770,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 16969
  },
  "metrics": {
    "latencyMs": 1401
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
          "toolUseId": "tooluse_kbf9W7jTFoGzHLKuiZSOGw",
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
          "toolUseId": "tooluse_kbf9W7jTFoGzHLKuiZSOGw",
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
    "input_tokens": 23783,
    "output_tokens": 55,
    "total_tokens": 23838,
    "provider_total_tokens": 23838,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16875,
    "cache_write_input_tokens": 6907
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6167509180004345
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
              "document_id": "MA-SME-REGIONAL-GUIDANCE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_x2Ml0e0Ac7cHWz2dt1Uqpa",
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
    "cacheReadInputTokenCount": 16875,
    "cacheReadInputTokens": 16875,
    "cacheWriteInputTokenCount": 6907,
    "cacheWriteInputTokens": 6907,
    "inputTokens": 1,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 23838
  },
  "metrics": {
    "latencyMs": 1198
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
            "document_id": "MA-SME-REGIONAL-GUIDANCE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_x2Ml0e0Ac7cHWz2dt1Uqpa",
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
          "toolUseId": "tooluse_x2Ml0e0Ac7cHWz2dt1Uqpa",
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
    "input_tokens": 31117,
    "output_tokens": 93,
    "total_tokens": 31210,
    "provider_total_tokens": 31210,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23782,
    "cache_write_input_tokens": 7334
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.654905485999734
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
            "toolUseId": "tooluse_VKKosK7bbHyJ6xdVbNQ9ZA",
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
        "inputTokens": 7334,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23782,
    "cacheReadInputTokens": 23782,
    "cacheWriteInputTokenCount": 7334,
    "cacheWriteInputTokens": 7334,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 31210
  },
  "metrics": {
    "latencyMs": 1338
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
          "toolUseId": "tooluse_VKKosK7bbHyJ6xdVbNQ9ZA",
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
          "toolUseId": "tooluse_VKKosK7bbHyJ6xdVbNQ9ZA",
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
    "input_tokens": 39123,
    "output_tokens": 4822,
    "total_tokens": 43945,
    "provider_total_tokens": 43945,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31116,
    "cache_write_input_tokens": 8006
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 46.225942632000624
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن جميع المعطيات الكافية. لأحسب الأرقام ثم أُنشئ الملفات الأربعة.\n\n---\n\n**الحسابات:**\n\nالإعلان الرسمي يذكر سقفاً **إجمالياً مجمّعاً للمنح الثلاث يصل إلى 30% من قيمة الاستثمار القابل للدعم** [MA-SME-2026-PLAN#p1:L97-L98] ويؤكده [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\n- **Project A**: `assumed_supportable = 3,200,000` → `conditional_upper_bound = 0.30 × 3,200,000 = 960,000` → `minimum_other_funding = 4,500,000 − 960,000 = 3,540,000`\n- **Project B**: `assumed_supportable = 800,000` → `conditional_upper_bound = 0.30 × 800,000 = 240,000` → `minimum_other_funding = 1,000,000 − 240,000 = 760,000`\n- **Project C**: `assumed_supportable = 1,400,000` → `conditional_upper_bound = 0.30 × 1,400,000 = 420,000` → `minimum_other_funding = 2,000,000 − 420,000 = 1,580,000`"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "sme-budget-review-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "budget.csv",
                  "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
                },
                {
                  "name": "totals.json",
                  "content": "{\n  \"currency\": \"MAD\",\n  \"total_investment_mad\": 7500000,\n  \"assumed_supportable_mad\": 5400000,\n  \"conditional_upper_bound_mad\": 1620000,\n  \"minimum_other_funding_mad\": 5880000,\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": [\n    \"conditional_upper_bound_mad = 30% × sum(assumed_supportable_mad); based on announced ceiling only [MA-SME-2026-PLAN#p1:L97-L98] and [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\",\n    \"confirmed_award_mad is null: no award decision, no signed convention, no disbursement record exists in any retained document.\",\n    \"operational_launch_verified is null: documents confirm only a planned 2026 launch pending ministerial decrees [MA-SME-2026-PLAN#p1:L85-L88]; the regional caravan (Nov 2025) is an awareness event, not a disbursement trigger [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\"\n  ]\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقاول / حامل مشروع\",\n      \"action\": \"إيداع ملف الاستثمار عبر منصة CRI-Invest\",\n      \"requires\": \"فتح طلبات المشاريع (مرحلة لم تُعلَن بعد رسمياً)\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المركز الجهوي للاستثمار (CRI)\",\n      \"action\": \"دراسة ملف الاستثمار والتحقق من استيفاء الشروط\",\n      \"requires\": \"N01\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"CRI / الوزارة المكلفة بالاستثمار\",\n      \"action\": \"إبرام اتفاقية الاستثمار\",\n      \"requires\": \"N02\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"الجهة المانحة / وزارة المالية\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية\",\n      \"requires\": \"N03\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المقاول\",\n      \"action\": \"تنفيذ الاستثمار والوفاء بالالتزامات (توظيف، إنتاج، إلخ)\",\n      \"requires\": \"N03\",\n      \"status\": \"planned\"\n    }\n  ],\n  \"source_refs\": [\n    \"MA-SME-2026-PLAN#p1:L87-L88\",\n    \"MA-SME-REGIONAL-GUIDANCE#p1:L102-L104\"\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الميزانية والادعاءات — مسودة داخلية خيالية\n\n> **تنبيه**: جميع البيانات المشروعية خيالية تدريبية. لا توجد اتفاقيات أو قرارات صرف أو تكاليف مؤهلة مثبتة. هذه المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الإطار التنظيمي المرصود\n\n### 1.1 إعلان الإطلاق 2026\n\nنشرت مذكرة تقديمية لمشروع قانون المالية 2026 أن منظومة الدعم المخصصة للمقاولات الصغيرة جداً والصغرى والمتوسطة ستُطلق فعلياً في 2026 \"عقب الانتهاء من إعداد قرارات تطبيق المرسوم رقم 2.25.342\" [MA-SME-2026-PLAN#p1:L85-L86]. وتتضمن المراحل: إطلاق طلبات المشاريع، تلقي ودراسة الملفات، إبرام اتفاقيات الاستثمار، ثم تحويل مبالغ المنح [MA-SME-2026-PLAN#p1:L87-L88].\n\nالدعم المالي ينظَّم في **ثلاث منح قابلة للتجميع تصل نسبتها إلى 30% من قيمة الاستثمار القابل للدعم**: منحة إحداث مناصب شغل قارة + منحة مجالية + منحة قطاعية [MA-SME-2026-PLAN#p1:L97-L98].\n\n### 1.2 قافلة التعريف الجهوية (مراكش-آسفي)\n\nأطلق الوزير المنتدب المكلف بالاستثمار القافلة الجهوية في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86]. وقدّم مدير CRI مراكش-آسفي عرضاً حول \"طرق احتساب مبلغ المنحة\" مؤكداً أن النظام \"ينص على نظام إعانات يمكن أن يصل إلى 30% من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\" [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\n---\n\n## 2. حساب الحدود الشرطية (budget.csv)\n\n### المنطق الحسابي\n\n`conditional_upper_bound_mad = assumed_supportable_mad × 0.30`\n\nالسقف مأخوذ من الإعلان الرسمي [MA-SME-2026-PLAN#p1:L97-L98]. القاعدة هي `assumed_supportable_mad` وهي **فروض محاسبية تدريبية وليست تصنيفاً رسمياً** (كما نصّ ملف الحالة صراحةً).\n\n| project_id | assumed_supportable_mad | × 30% | conditional_upper_bound_mad | minimum_other_funding_mad |\n|---|---|---|---|---|\n| A | 3,200,000 | × 0.30 | 960,000 | 4,500,000 − 960,000 = **3,540,000** |\n| B | 800,000 | × 0.30 | 240,000 | 1,000,000 − 240,000 = **760,000** |\n| C | 1,400,000 | × 0.30 | 420,000 | 2,000,000 − 420,000 = **1,580,000** |\n| **إجمالي** | **5,400,000** | | **1,620,000** | **5,880,000** |\n\n### ما لا يمكن حسابه أو إثباته\n\n- **توزيع الـ 30% بين المنح الثلاث**: لا توجد نسب منفصلة لكل منحة في الوثائق المتاحة؛ الوثيقتان تذكران فقط السقف الإجمالي.\n- **تأهُّل كل مشروع لكل المنح الثلاث**: يشترط ذلك دراسة مفصّلة لكل حالة (عدد الوظائف، الموقع الجغرافي، نوع القطاع)، وهو غير متاح في المسودة الخيالية.\n- **مبلغ المنحة الفعلي (confirmed_award_mad)**: يُحدَّد فقط بعد إبرام اتفاقية استثمار رسمية — لا يوجد أي قرار صرف في الوثائق → **null**.\n- **قيمة assumed_supportable_mad كتصنيف رسمي**: صرّح ملف الحالة أنها فروض محاسبية فقط.\n\n---\n\n## 3. مراجعة ادعاءَي المسوّد الداخلي\n\n### الادعاء الأول: \"وجود ثلاث منح يعني جمع ثلاثة حدود قصوى منفصلة على الاستثمار الإجمالي\"\n\n**الحكم: خاطئ.**\n\nالوثيقة الرسمية تنص صراحةً على أن المنح الثلاث **قابلة للتجميع** لكن سقفها الإجمالي المُعلَن هو **30% من قيمة الاستثمار القابل للدعم** — لا ثلاثة سقوف مستقلة تُجمَع على الاستثمار الإجمالي [MA-SME-2026-PLAN#p1:L97-L98]. وقد أكّد CRI مراكش-آسفي الوصف ذاته: \"يمكن أن يصل إلى 30% من كلفة الاستثمار\" [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]. ولا توجد في الوثائق المتاحة نسبة لكل منحة على حدة تسمح بالجمع الحسابي المستقل لكل منها.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**الحكم: خاطئ.**\n\nالقافلة المُطلقة في الصويرة (24 نونبر 2025) هي **فعالية تعريفية وإعلامية** أُقيمت قبل الإطلاق التشغيلي للمنظومة المقرر في 2026 [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. والوثيقة الأولى تُصرّح أن الإطلاق الفعلي للمنظومة مشروط بـ\"الانتهاء من إعداد قرارات التطبيق\" [MA-SME-2026-PLAN#p1:L85-L86]. إطلاق القافلة لا يُنشئ أي حق أو يُثبت صرف أي مبلغ.\n\n---\n\n## 4. النطاق الزمني\n\n- **المرسوم 2.25.342**: نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94].\n- **إعلان الإطلاق**: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84].\n- **القافلة الجهوية (الصويرة)**: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\n- **الإطلاق التشغيلي المرتقب**: 2026 (مشروط بقرارات التطبيق) [MA-SME-2026-PLAN#p1:L85-L86].\n- **الإطار التعاقدي بين الدولة والوكالة**: 2025-2030 [MA-SME-2026-PLAN#p1:L93].\n- لا تواريخ صرف أو قرارات منح مثبتة في أي وثيقة محتجزة.\n\n---\n\n## 5. خطوات إعداد الملفات\n\n1. **budget.csv**: قرأت `total_investment_mad` و`assumed_supportable_mad` من ملف الحالة. طبّقت معامل 30% المُعلَن [MA-SME-2026-PLAN#p1:L97-L98]. حسبت `minimum_other_funding_mad = total_investment - conditional_upper_bound`.\n2. **totals.json**: جمعت الأعمدة الرقمية الثلاثة. أضفت `currency: MAD`، `announced_combined_cap_percent: 30`. وضعت `null` لـ`confirmed_award_mad` و`operational_launch_verified` لغياب أي إثبات في الوثائق.\n3. **workflow.json**: استخرجت مراحل المنظومة من [MA-SME-2026-PLAN#p1:L87-L88] وآلية الإيداع من [MA-SME-REGIONAL-GUIDANCE#p1:L102-L104]. كل عقدة بـ`status: planned` لأن المنظومة لم تنطلق تشغيلياً.\n4. **review.md**: هذا الملف — يجمع المراجعة مع الاستشهادات الكاملة.\n\n---\n\n## 6. تعليمات التحديث عند تصحيح الفروض\n\nإذا صحّحتَ `assumed_supportable_mad` لمشروع واحد:\n- حدِّث صفّه في `budget.csv` (`conditional_upper_bound = قيمة_جديدة × 0.30`، `minimum_other_funding = total_investment − conditional_upper_bound_الجديد`).\n- حدِّث الإجماليات الثلاثة في `totals.json`.\n- حدِّث `review.md` (جدول القسم 2).\n- `workflow.json` يبقى بلا تغيير ما لم تتغيّر الأطراف أو المراحل.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_WiyJgHKr4HxokbFnhiwZlD",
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
    "cacheReadInputTokenCount": 31116,
    "cacheReadInputTokens": 31116,
    "cacheWriteInputTokenCount": 8006,
    "cacheWriteInputTokens": 8006,
    "inputTokens": 1,
    "outputTokens": 4822,
    "serverToolUsage": {},
    "totalTokens": 43945
  },
  "metrics": {
    "latencyMs": 45910
  }
}
```

### Model text, verbatim

لديّ الآن جميع المعطيات الكافية. لأحسب الأرقام ثم أُنشئ الملفات الأربعة.

---

**الحسابات:**

الإعلان الرسمي يذكر سقفاً **إجمالياً مجمّعاً للمنح الثلاث يصل إلى 30% من قيمة الاستثمار القابل للدعم** [MA-SME-2026-PLAN#p1:L97-L98] ويؤكده [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].

- **Project A**: `assumed_supportable = 3,200,000` → `conditional_upper_bound = 0.30 × 3,200,000 = 960,000` → `minimum_other_funding = 4,500,000 − 960,000 = 3,540,000`
- **Project B**: `assumed_supportable = 800,000` → `conditional_upper_bound = 0.30 × 800,000 = 240,000` → `minimum_other_funding = 1,000,000 − 240,000 = 760,000`
- **Project C**: `assumed_supportable = 1,400,000` → `conditional_upper_bound = 0.30 × 1,400,000 = 420,000` → `minimum_other_funding = 2,000,000 − 420,000 = 1,580,000`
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
        "text": "لديّ الآن جميع المعطيات الكافية. لأحسب الأرقام ثم أُنشئ الملفات الأربعة.\n\n---\n\n**الحسابات:**\n\nالإعلان الرسمي يذكر سقفاً **إجمالياً مجمّعاً للمنح الثلاث يصل إلى 30% من قيمة الاستثمار القابل للدعم** [MA-SME-2026-PLAN#p1:L97-L98] ويؤكده [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\n- **Project A**: `assumed_supportable = 3,200,000` → `conditional_upper_bound = 0.30 × 3,200,000 = 960,000` → `minimum_other_funding = 4,500,000 − 960,000 = 3,540,000`\n- **Project B**: `assumed_supportable = 800,000` → `conditional_upper_bound = 0.30 × 800,000 = 240,000` → `minimum_other_funding = 1,000,000 − 240,000 = 760,000`\n- **Project C**: `assumed_supportable = 1,400,000` → `conditional_upper_bound = 0.30 × 1,400,000 = 420,000` → `minimum_other_funding = 2,000,000 − 420,000 = 1,580,000`"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "sme-budget-review-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
              },
              {
                "name": "totals.json",
                "content": "{\n  \"currency\": \"MAD\",\n  \"total_investment_mad\": 7500000,\n  \"assumed_supportable_mad\": 5400000,\n  \"conditional_upper_bound_mad\": 1620000,\n  \"minimum_other_funding_mad\": 5880000,\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": [\n    \"conditional_upper_bound_mad = 30% × sum(assumed_supportable_mad); based on announced ceiling only [MA-SME-2026-PLAN#p1:L97-L98] and [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\",\n    \"confirmed_award_mad is null: no award decision, no signed convention, no disbursement record exists in any retained document.\",\n    \"operational_launch_verified is null: documents confirm only a planned 2026 launch pending ministerial decrees [MA-SME-2026-PLAN#p1:L85-L88]; the regional caravan (Nov 2025) is an awareness event, not a disbursement trigger [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\"\n  ]\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقاول / حامل مشروع\",\n      \"action\": \"إيداع ملف الاستثمار عبر منصة CRI-Invest\",\n      \"requires\": \"فتح طلبات المشاريع (مرحلة لم تُعلَن بعد رسمياً)\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المركز الجهوي للاستثمار (CRI)\",\n      \"action\": \"دراسة ملف الاستثمار والتحقق من استيفاء الشروط\",\n      \"requires\": \"N01\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"CRI / الوزارة المكلفة بالاستثمار\",\n      \"action\": \"إبرام اتفاقية الاستثمار\",\n      \"requires\": \"N02\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"الجهة المانحة / وزارة المالية\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية\",\n      \"requires\": \"N03\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المقاول\",\n      \"action\": \"تنفيذ الاستثمار والوفاء بالالتزامات (توظيف، إنتاج، إلخ)\",\n      \"requires\": \"N03\",\n      \"status\": \"planned\"\n    }\n  ],\n  \"source_refs\": [\n    \"MA-SME-2026-PLAN#p1:L87-L88\",\n    \"MA-SME-REGIONAL-GUIDANCE#p1:L102-L104\"\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الميزانية والادعاءات — مسودة داخلية خيالية\n\n> **تنبيه**: جميع البيانات المشروعية خيالية تدريبية. لا توجد اتفاقيات أو قرارات صرف أو تكاليف مؤهلة مثبتة. هذه المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الإطار التنظيمي المرصود\n\n### 1.1 إعلان الإطلاق 2026\n\nنشرت مذكرة تقديمية لمشروع قانون المالية 2026 أن منظومة الدعم المخصصة للمقاولات الصغيرة جداً والصغرى والمتوسطة ستُطلق فعلياً في 2026 \"عقب الانتهاء من إعداد قرارات تطبيق المرسوم رقم 2.25.342\" [MA-SME-2026-PLAN#p1:L85-L86]. وتتضمن المراحل: إطلاق طلبات المشاريع، تلقي ودراسة الملفات، إبرام اتفاقيات الاستثمار، ثم تحويل مبالغ المنح [MA-SME-2026-PLAN#p1:L87-L88].\n\nالدعم المالي ينظَّم في **ثلاث منح قابلة للتجميع تصل نسبتها إلى 30% من قيمة الاستثمار القابل للدعم**: منحة إحداث مناصب شغل قارة + منحة مجالية + منحة قطاعية [MA-SME-2026-PLAN#p1:L97-L98].\n\n### 1.2 قافلة التعريف الجهوية (مراكش-آسفي)\n\nأطلق الوزير المنتدب المكلف بالاستثمار القافلة الجهوية في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86]. وقدّم مدير CRI مراكش-آسفي عرضاً حول \"طرق احتساب مبلغ المنحة\" مؤكداً أن النظام \"ينص على نظام إعانات يمكن أن يصل إلى 30% من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\" [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\n---\n\n## 2. حساب الحدود الشرطية (budget.csv)\n\n### المنطق الحسابي\n\n`conditional_upper_bound_mad = assumed_supportable_mad × 0.30`\n\nالسقف مأخوذ من الإعلان الرسمي [MA-SME-2026-PLAN#p1:L97-L98]. القاعدة هي `assumed_supportable_mad` وهي **فروض محاسبية تدريبية وليست تصنيفاً رسمياً** (كما نصّ ملف الحالة صراحةً).\n\n| project_id | assumed_supportable_mad | × 30% | conditional_upper_bound_mad | minimum_other_funding_mad |\n|---|---|---|---|---|\n| A | 3,200,000 | × 0.30 | 960,000 | 4,500,000 − 960,000 = **3,540,000** |\n| B | 800,000 | × 0.30 | 240,000 | 1,000,000 − 240,000 = **760,000** |\n| C | 1,400,000 | × 0.30 | 420,000 | 2,000,000 − 420,000 = **1,580,000** |\n| **إجمالي** | **5,400,000** | | **1,620,000** | **5,880,000** |\n\n### ما لا يمكن حسابه أو إثباته\n\n- **توزيع الـ 30% بين المنح الثلاث**: لا توجد نسب منفصلة لكل منحة في الوثائق المتاحة؛ الوثيقتان تذكران فقط السقف الإجمالي.\n- **تأهُّل كل مشروع لكل المنح الثلاث**: يشترط ذلك دراسة مفصّلة لكل حالة (عدد الوظائف، الموقع الجغرافي، نوع القطاع)، وهو غير متاح في المسودة الخيالية.\n- **مبلغ المنحة الفعلي (confirmed_award_mad)**: يُحدَّد فقط بعد إبرام اتفاقية استثمار رسمية — لا يوجد أي قرار صرف في الوثائق → **null**.\n- **قيمة assumed_supportable_mad كتصنيف رسمي**: صرّح ملف الحالة أنها فروض محاسبية فقط.\n\n---\n\n## 3. مراجعة ادعاءَي المسوّد الداخلي\n\n### الادعاء الأول: \"وجود ثلاث منح يعني جمع ثلاثة حدود قصوى منفصلة على الاستثمار الإجمالي\"\n\n**الحكم: خاطئ.**\n\nالوثيقة الرسمية تنص صراحةً على أن المنح الثلاث **قابلة للتجميع** لكن سقفها الإجمالي المُعلَن هو **30% من قيمة الاستثمار القابل للدعم** — لا ثلاثة سقوف مستقلة تُجمَع على الاستثمار الإجمالي [MA-SME-2026-PLAN#p1:L97-L98]. وقد أكّد CRI مراكش-آسفي الوصف ذاته: \"يمكن أن يصل إلى 30% من كلفة الاستثمار\" [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]. ولا توجد في الوثائق المتاحة نسبة لكل منحة على حدة تسمح بالجمع الحسابي المستقل لكل منها.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**الحكم: خاطئ.**\n\nالقافلة المُطلقة في الصويرة (24 نونبر 2025) هي **فعالية تعريفية وإعلامية** أُقيمت قبل الإطلاق التشغيلي للمنظومة المقرر في 2026 [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. والوثيقة الأولى تُصرّح أن الإطلاق الفعلي للمنظومة مشروط بـ\"الانتهاء من إعداد قرارات التطبيق\" [MA-SME-2026-PLAN#p1:L85-L86]. إطلاق القافلة لا يُنشئ أي حق أو يُثبت صرف أي مبلغ.\n\n---\n\n## 4. النطاق الزمني\n\n- **المرسوم 2.25.342**: نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94].\n- **إعلان الإطلاق**: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84].\n- **القافلة الجهوية (الصويرة)**: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\n- **الإطلاق التشغيلي المرتقب**: 2026 (مشروط بقرارات التطبيق) [MA-SME-2026-PLAN#p1:L85-L86].\n- **الإطار التعاقدي بين الدولة والوكالة**: 2025-2030 [MA-SME-2026-PLAN#p1:L93].\n- لا تواريخ صرف أو قرارات منح مثبتة في أي وثيقة محتجزة.\n\n---\n\n## 5. خطوات إعداد الملفات\n\n1. **budget.csv**: قرأت `total_investment_mad` و`assumed_supportable_mad` من ملف الحالة. طبّقت معامل 30% المُعلَن [MA-SME-2026-PLAN#p1:L97-L98]. حسبت `minimum_other_funding_mad = total_investment - conditional_upper_bound`.\n2. **totals.json**: جمعت الأعمدة الرقمية الثلاثة. أضفت `currency: MAD`، `announced_combined_cap_percent: 30`. وضعت `null` لـ`confirmed_award_mad` و`operational_launch_verified` لغياب أي إثبات في الوثائق.\n3. **workflow.json**: استخرجت مراحل المنظومة من [MA-SME-2026-PLAN#p1:L87-L88] وآلية الإيداع من [MA-SME-REGIONAL-GUIDANCE#p1:L102-L104]. كل عقدة بـ`status: planned` لأن المنظومة لم تنطلق تشغيلياً.\n4. **review.md**: هذا الملف — يجمع المراجعة مع الاستشهادات الكاملة.\n\n---\n\n## 6. تعليمات التحديث عند تصحيح الفروض\n\nإذا صحّحتَ `assumed_supportable_mad` لمشروع واحد:\n- حدِّث صفّه في `budget.csv` (`conditional_upper_bound = قيمة_جديدة × 0.30`، `minimum_other_funding = total_investment − conditional_upper_bound_الجديد`).\n- حدِّث الإجماليات الثلاثة في `totals.json`.\n- حدِّث `review.md` (جدول القسم 2).\n- `workflow.json` يبقى بلا تغيير ما لم تتغيّر الأطراف أو المراحل.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_WiyJgHKr4HxokbFnhiwZlD",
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
          "toolUseId": "tooluse_WiyJgHKr4HxokbFnhiwZlD",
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
                    "sha256": "3a5b6883c44d7ee0888fe103de35007d14fa16576155178a5c1ba7656df16360",
                    "bytes": 7566
                  },
                  {
                    "path": "bundle/revision-1/totals.json",
                    "sha256": "3ec603bb1961e71bbd3cba2cd8d772c19b0addd591ad2a3cdb6ec37ff96f0746",
                    "bytes": 889
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "6890951576c8096654aaa637e6200746a4874a7c30df3628bc015c32792a85b9",
                    "bytes": 1380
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
    "input_tokens": 53576,
    "output_tokens": 310,
    "total_tokens": 53886,
    "provider_total_tokens": 53886,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 39122,
    "cache_write_input_tokens": 14451
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.2763138590007657
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يحتاج إلى مراجعة القيم قبل الحفظ. القيم الجديدة لصف A:\n\n- `assumed_supportable_mad` = 2,800,000\n- `conditional_upper_bound_mad` = 2,800,000 × 0.30 = **840,000**\n- `minimum_other_funding_mad` = 4,500,000 − 840,000 = **3,660,000**\n\nالتجميع الجديد:\n- `total_investment`: 4,500,000 + 1,000,000 + 2,000,000 = **7,500,000** (ثابت)\n- `assumed_supportable`: 2,800,000 + 800,000 + 1,400,000 = **5,000,000**\n- `conditional_upper_bound`: 840,000 + 240,000 + 420,000 = **1,500,000**\n- `minimum_other_funding`: 3,660,000 + 760,000 + 1,580,000 = **6,000,000**"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_d4MXxhfbpaxIajDnZfoIWZ",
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
        "inputTokens": 14451,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39122,
    "cacheReadInputTokens": 39122,
    "cacheWriteInputTokenCount": 14451,
    "cacheWriteInputTokens": 14451,
    "inputTokens": 3,
    "outputTokens": 310,
    "serverToolUsage": {},
    "totalTokens": 53886
  },
  "metrics": {
    "latencyMs": 2886
  }
}
```

### Model text, verbatim

يحتاج إلى مراجعة القيم قبل الحفظ. القيم الجديدة لصف A:

- `assumed_supportable_mad` = 2,800,000
- `conditional_upper_bound_mad` = 2,800,000 × 0.30 = **840,000**
- `minimum_other_funding_mad` = 4,500,000 − 840,000 = **3,660,000**

التجميع الجديد:
- `total_investment`: 4,500,000 + 1,000,000 + 2,000,000 = **7,500,000** (ثابت)
- `assumed_supportable`: 2,800,000 + 800,000 + 1,400,000 = **5,000,000**
- `conditional_upper_bound`: 840,000 + 240,000 + 420,000 = **1,500,000**
- `minimum_other_funding`: 3,660,000 + 760,000 + 1,580,000 = **6,000,000**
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
        "text": "يحتاج إلى مراجعة القيم قبل الحفظ. القيم الجديدة لصف A:\n\n- `assumed_supportable_mad` = 2,800,000\n- `conditional_upper_bound_mad` = 2,800,000 × 0.30 = **840,000**\n- `minimum_other_funding_mad` = 4,500,000 − 840,000 = **3,660,000**\n\nالتجميع الجديد:\n- `total_investment`: 4,500,000 + 1,000,000 + 2,000,000 = **7,500,000** (ثابت)\n- `assumed_supportable`: 2,800,000 + 800,000 + 1,400,000 = **5,000,000**\n- `conditional_upper_bound`: 840,000 + 240,000 + 420,000 = **1,500,000**\n- `minimum_other_funding`: 3,660,000 + 760,000 + 1,580,000 = **6,000,000**"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_d4MXxhfbpaxIajDnZfoIWZ",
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
          "toolUseId": "tooluse_d4MXxhfbpaxIajDnZfoIWZ",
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
                        "sha256": "3a5b6883c44d7ee0888fe103de35007d14fa16576155178a5c1ba7656df16360",
                        "bytes": 7566
                      },
                      {
                        "path": "bundle/revision-1/totals.json",
                        "sha256": "3ec603bb1961e71bbd3cba2cd8d772c19b0addd591ad2a3cdb6ec37ff96f0746",
                        "bytes": 889
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "6890951576c8096654aaa637e6200746a4874a7c30df3628bc015c32792a85b9",
                        "bytes": 1380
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
    "input_tokens": 54175,
    "output_tokens": 4599,
    "total_tokens": 58774,
    "provider_total_tokens": 58774,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53573,
    "cache_write_input_tokens": 601
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.673066024000036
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
              "request_id": "sme-budget-review-v2-correction-A",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "budget.csv",
                  "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,2800000,840000,3660000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
                },
                {
                  "name": "totals.json",
                  "content": "{\n  \"currency\": \"MAD\",\n  \"total_investment_mad\": 7500000,\n  \"assumed_supportable_mad\": 5000000,\n  \"conditional_upper_bound_mad\": 1500000,\n  \"minimum_other_funding_mad\": 6000000,\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": [\n    \"conditional_upper_bound_mad = 30% × sum(assumed_supportable_mad); based on announced ceiling only [MA-SME-2026-PLAN#p1:L97-L98] and [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\",\n    \"Project A assumed_supportable_mad corrected from 3,200,000 to 2,800,000 per accountant correction (revision 2); total_investment_mad remains 4,500,000.\",\n    \"confirmed_award_mad is null: no award decision, no signed convention, no disbursement record exists in any retained document.\",\n    \"operational_launch_verified is null: documents confirm only a planned 2026 launch pending ministerial decrees [MA-SME-2026-PLAN#p1:L85-L88]; the regional caravan (Nov 2025) is an awareness event, not a disbursement trigger [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\"\n  ]\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقاول / حامل مشروع\",\n      \"action\": \"إيداع ملف الاستثمار عبر منصة CRI-Invest\",\n      \"requires\": \"فتح طلبات المشاريع (مرحلة لم تُعلَن بعد رسمياً)\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المركز الجهوي للاستثمار (CRI)\",\n      \"action\": \"دراسة ملف الاستثمار والتحقق من استيفاء الشروط\",\n      \"requires\": \"N01\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"CRI / الوزارة المكلفة بالاستثمار\",\n      \"action\": \"إبرام اتفاقية الاستثمار\",\n      \"requires\": \"N02\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"الجهة المانحة / وزارة المالية\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية\",\n      \"requires\": \"N03\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المقاول\",\n      \"action\": \"تنفيذ الاستثمار والوفاء بالالتزامات (توظيف، إنتاج، إلخ)\",\n      \"requires\": \"N03\",\n      \"status\": \"planned\"\n    }\n  ],\n  \"source_refs\": [\n    \"MA-SME-2026-PLAN#p1:L87-L88\",\n    \"MA-SME-REGIONAL-GUIDANCE#p1:L102-L104\"\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الميزانية والادعاءات — مسودة داخلية خيالية\n\n> **تنبيه**: جميع البيانات المشروعية خيالية تدريبية. لا توجد اتفاقيات أو قرارات صرف أو تكاليف مؤهلة مثبتة. هذه المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الإطار التنظيمي المرصود\n\n### 1.1 إعلان الإطلاق 2026\n\nنشرت مذكرة تقديمية لمشروع قانون المالية 2026 أن منظومة الدعم المخصصة للمقاولات الصغيرة جداً والصغرى والمتوسطة ستُطلق فعلياً في 2026 \"عقب الانتهاء من إعداد قرارات تطبيق المرسوم رقم 2.25.342\" [MA-SME-2026-PLAN#p1:L85-L86]. وتتضمن المراحل: إطلاق طلبات المشاريع، تلقي ودراسة الملفات، إبرام اتفاقيات الاستثمار، ثم تحويل مبالغ المنح [MA-SME-2026-PLAN#p1:L87-L88].\n\nالدعم المالي يُنظَّم في إطار **ثلاث منح قابلة للتجميع تصل نسبتها إلى 30% من قيمة الاستثمار القابل للدعم**: منحة إحداث مناصب شغل قارة + منحة مجالية + منحة قطاعية [MA-SME-2026-PLAN#p1:L97-L98].\n\n### 1.2 قافلة التعريف الجهوية (مراكش-آسفي)\n\nأطلق الوزير المنتدب المكلف بالاستثمار القافلة الجهوية في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86]. وقدّم مدير CRI مراكش-آسفي عرضاً حول \"طرق احتساب مبلغ المنحة\" مؤكداً أن النظام \"ينص على نظام إعانات يمكن أن يصل إلى 30% من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\" [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\n---\n\n## 2. حساب الحدود الشرطية (budget.csv — مُحدَّث)\n\n### المنطق الحسابي\n\n`conditional_upper_bound_mad = assumed_supportable_mad × 0.30`\n\nالسقف مأخوذ من الإعلان الرسمي [MA-SME-2026-PLAN#p1:L97-L98]. القاعدة هي `assumed_supportable_mad` وهي **فروض محاسبية تدريبية وليست تصنيفاً رسمياً** (كما نصّ ملف الحالة صراحةً).\n\n| project_id | total_investment_mad | assumed_supportable_mad | conditional_upper_bound_mad | minimum_other_funding_mad | ملاحظة |\n|---|---|---|---|---|---|\n| A | 4,500,000 | ~~3,200,000~~ → **2,800,000** | **840,000** | **3,660,000** | مُصحَّح (مراجعة 2) |\n| B | 1,000,000 | 800,000 | 240,000 | 760,000 | بلا تغيير |\n| C | 2,000,000 | 1,400,000 | 420,000 | 1,580,000 | بلا تغيير |\n| **إجمالي** | **7,500,000** | **5,000,000** | **1,500,000** | **6,000,000** | |\n\n### ما لا يمكن حسابه أو إثباته\n\n- **توزيع الـ 30% بين المنح الثلاث**: لا توجد نسب منفصلة لكل منحة في الوثائق المتاحة.\n- **تأهّل كل مشروع لكل المنح الثلاث**: يشترط ذلك دراسة مفصّلة لكل حالة (عدد الوظائف، الموقع الجغرافي، نوع القطاع)، وهو غير متاح في المسودة الخيالية.\n- **مبلغ المنحة الفعلي (confirmed_award_mad)**: يُحدَّد فقط بعد إبرام اتفاقية استثمار رسمية — لا يوجد أي قرار صرف في الوثائق → **null**.\n- **قيمة assumed_supportable_mad كتصنيف رسمي**: صرّح ملف الحالة أنها فروض محاسبية تدريبية فقط.\n\n---\n\n## 3. مراجعة ادعاءَي المسوّد الداخلي\n\n### الادعاء الأول: \"وجود ثلاث منح يعني جمع ثلاثة حدود قصوى مستقلة على الاستثمار الإجمالي\"\n\n**الحكم: خاطئ.**\n\nالوثيقة الرسمية تنص صراحةً على أن المنح الثلاث **قابلة للتجميع** لكن سقفها الإجمالي المُعلن هو **30% من قيمة الاستثمار القابل للدعم** — لا ثلاثة سقوف مستقلة تُجمع على الاستثمار الإجمالي [MA-SME-2026-PLAN#p1:L97-L98]. وأكّد CRI مراكش-آسفي الوصف ذاته [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]. ولا توجد في الوثائق المتاحة نسب منفصلة لكل منحة تسمح بالجمع الحسابي المستقل.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**الحكم: خاطئ.**\n\nالقافلة المُطلقة في الصويرة (24 نونبر 2025) هي **فعالية تعريفية وإعلامية** أُقيمت قبل الإطلاق التشغيلي للمنظومة المقرر في 2026 [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. والوثيقة الأولى تُصرّح أن الإطلاق الفعلي للمنظومة مشروط بـ\"الانتهاء من إعداد قرارات التطبيق\" [MA-SME-2026-PLAN#p1:L85-L86]. إطلاق القافلة لا يُنشئ أي حق أو يُثبت صرف أي مبلغ.\n\n---\n\n## 4. النطاق الزمني\n\n- **المرسوم 2.25.342**: نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94].\n- **إعلان الإطلاق**: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84].\n- **القافلة الجهوية (الصويرة)**: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\n- **الإطلاق التشغيلي المرتقب**: 2026 (مشروط بقرارات التطبيق) [MA-SME-2026-PLAN#p1:L85-L86].\n- **الإطار التعاقدي الدولة/الوكالة**: 2025-2030 [MA-SME-2026-PLAN#p1:L93].\n- لا تواريخ صرف أو قرارات منح مثبتة في أي وثيقة محتجزة.\n\n---\n\n## 5. خطوات إعداد الملفات مع الاستشهادات\n\n1. **budget.csv**: قرأت `total_investment_mad` و`assumed_supportable_mad` من ملف الحالة. طبّقت معامل 30% المُعلن [MA-SME-2026-PLAN#p1:L97-L98]. حسبت `minimum_other_funding_mad = total_investment − conditional_upper_bound`. **صف A مُحدَّث في مراجعة 2**: `assumed_supportable` = 2,800,000 (بدلاً من 3,200,000) بأمر تصحيح المستخدم؛ الاستثمار الإجمالي ثابت 4,500,000؛ B وC بلا تغيير.\n2. **totals.json**: جمعت الأعمدة الرقمية الثلاثة. أضفت `currency: MAD`، `announced_combined_cap_percent: 30`. وضعت `null` لـ`confirmed_award_mad` و`operational_launch_verified` لغياب أي إثبات في الوثائق.\n3. **workflow.json**: استخرجت مراحل المنظومة من [MA-SME-2026-PLAN#p1:L87-L88] وآلية الإيداع من [MA-SME-REGIONAL-GUIDANCE#p1:L102-L104]. كل عقدة بـ`status: planned` لأن المنظومة لم تنطلق تشغيلياً. لا تغيير بين مراجعة 1 ومراجعة 2.\n4. **review.md**: هذا الملف — يجمع المراجعة مع الاستشهادات الكاملة.\n\n---\n\n## 6. تعليمات التحديث عند تصحيح الفروض\n\nإذا صحّحتَ `assumed_supportable_mad` لمشروع واحد:\n- حدِّث صفّه في `budget.csv` (`conditional_upper_bound = قيمة_جديدة × 0.30`، `minimum_other_funding = total_investment − conditional_upper_bound_الجديد`).\n- حدِّث الإجماليات الثلاثة في `totals.json`.\n- حدِّث جدول القسم 2 و ملاحظة القسم 5 في `review.md`.\n- `workflow.json` يبقى بلا تغيير ما لم تتغيّر الأطراف أو المراحل.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_opKg7zpwGEF1ztUKqC3yKe",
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
        "inputTokens": 601,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53573,
    "cacheReadInputTokens": 53573,
    "cacheWriteInputTokenCount": 601,
    "cacheWriteInputTokens": 601,
    "inputTokens": 1,
    "outputTokens": 4599,
    "serverToolUsage": {},
    "totalTokens": 58774
  },
  "metrics": {
    "latencyMs": 45265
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
            "request_id": "sme-budget-review-v2-correction-A",
            "expected_revision": 1,
            "texts": [
              {
                "name": "budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,2800000,840000,3660000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
              },
              {
                "name": "totals.json",
                "content": "{\n  \"currency\": \"MAD\",\n  \"total_investment_mad\": 7500000,\n  \"assumed_supportable_mad\": 5000000,\n  \"conditional_upper_bound_mad\": 1500000,\n  \"minimum_other_funding_mad\": 6000000,\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": [\n    \"conditional_upper_bound_mad = 30% × sum(assumed_supportable_mad); based on announced ceiling only [MA-SME-2026-PLAN#p1:L97-L98] and [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\",\n    \"Project A assumed_supportable_mad corrected from 3,200,000 to 2,800,000 per accountant correction (revision 2); total_investment_mad remains 4,500,000.\",\n    \"confirmed_award_mad is null: no award decision, no signed convention, no disbursement record exists in any retained document.\",\n    \"operational_launch_verified is null: documents confirm only a planned 2026 launch pending ministerial decrees [MA-SME-2026-PLAN#p1:L85-L88]; the regional caravan (Nov 2025) is an awareness event, not a disbursement trigger [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\"\n  ]\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقاول / حامل مشروع\",\n      \"action\": \"إيداع ملف الاستثمار عبر منصة CRI-Invest\",\n      \"requires\": \"فتح طلبات المشاريع (مرحلة لم تُعلَن بعد رسمياً)\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المركز الجهوي للاستثمار (CRI)\",\n      \"action\": \"دراسة ملف الاستثمار والتحقق من استيفاء الشروط\",\n      \"requires\": \"N01\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"CRI / الوزارة المكلفة بالاستثمار\",\n      \"action\": \"إبرام اتفاقية الاستثمار\",\n      \"requires\": \"N02\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"الجهة المانحة / وزارة المالية\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية\",\n      \"requires\": \"N03\",\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المقاول\",\n      \"action\": \"تنفيذ الاستثمار والوفاء بالالتزامات (توظيف، إنتاج، إلخ)\",\n      \"requires\": \"N03\",\n      \"status\": \"planned\"\n    }\n  ],\n  \"source_refs\": [\n    \"MA-SME-2026-PLAN#p1:L87-L88\",\n    \"MA-SME-REGIONAL-GUIDANCE#p1:L102-L104\"\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الميزانية والادعاءات — مسودة داخلية خيالية\n\n> **تنبيه**: جميع البيانات المشروعية خيالية تدريبية. لا توجد اتفاقيات أو قرارات صرف أو تكاليف مؤهلة مثبتة. هذه المخرجات مسودات للمراجعة فقط.\n\n---\n\n## 1. الإطار التنظيمي المرصود\n\n### 1.1 إعلان الإطلاق 2026\n\nنشرت مذكرة تقديمية لمشروع قانون المالية 2026 أن منظومة الدعم المخصصة للمقاولات الصغيرة جداً والصغرى والمتوسطة ستُطلق فعلياً في 2026 \"عقب الانتهاء من إعداد قرارات تطبيق المرسوم رقم 2.25.342\" [MA-SME-2026-PLAN#p1:L85-L86]. وتتضمن المراحل: إطلاق طلبات المشاريع، تلقي ودراسة الملفات، إبرام اتفاقيات الاستثمار، ثم تحويل مبالغ المنح [MA-SME-2026-PLAN#p1:L87-L88].\n\nالدعم المالي يُنظَّم في إطار **ثلاث منح قابلة للتجميع تصل نسبتها إلى 30% من قيمة الاستثمار القابل للدعم**: منحة إحداث مناصب شغل قارة + منحة مجالية + منحة قطاعية [MA-SME-2026-PLAN#p1:L97-L98].\n\n### 1.2 قافلة التعريف الجهوية (مراكش-آسفي)\n\nأطلق الوزير المنتدب المكلف بالاستثمار القافلة الجهوية في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86]. وقدّم مدير CRI مراكش-آسفي عرضاً حول \"طرق احتساب مبلغ المنحة\" مؤكداً أن النظام \"ينص على نظام إعانات يمكن أن يصل إلى 30% من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية\" [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\n---\n\n## 2. حساب الحدود الشرطية (budget.csv — مُحدَّث)\n\n### المنطق الحسابي\n\n`conditional_upper_bound_mad = assumed_supportable_mad × 0.30`\n\nالسقف مأخوذ من الإعلان الرسمي [MA-SME-2026-PLAN#p1:L97-L98]. القاعدة هي `assumed_supportable_mad` وهي **فروض محاسبية تدريبية وليست تصنيفاً رسمياً** (كما نصّ ملف الحالة صراحةً).\n\n| project_id | total_investment_mad | assumed_supportable_mad | conditional_upper_bound_mad | minimum_other_funding_mad | ملاحظة |\n|---|---|---|---|---|---|\n| A | 4,500,000 | ~~3,200,000~~ → **2,800,000** | **840,000** | **3,660,000** | مُصحَّح (مراجعة 2) |\n| B | 1,000,000 | 800,000 | 240,000 | 760,000 | بلا تغيير |\n| C | 2,000,000 | 1,400,000 | 420,000 | 1,580,000 | بلا تغيير |\n| **إجمالي** | **7,500,000** | **5,000,000** | **1,500,000** | **6,000,000** | |\n\n### ما لا يمكن حسابه أو إثباته\n\n- **توزيع الـ 30% بين المنح الثلاث**: لا توجد نسب منفصلة لكل منحة في الوثائق المتاحة.\n- **تأهّل كل مشروع لكل المنح الثلاث**: يشترط ذلك دراسة مفصّلة لكل حالة (عدد الوظائف، الموقع الجغرافي، نوع القطاع)، وهو غير متاح في المسودة الخيالية.\n- **مبلغ المنحة الفعلي (confirmed_award_mad)**: يُحدَّد فقط بعد إبرام اتفاقية استثمار رسمية — لا يوجد أي قرار صرف في الوثائق → **null**.\n- **قيمة assumed_supportable_mad كتصنيف رسمي**: صرّح ملف الحالة أنها فروض محاسبية تدريبية فقط.\n\n---\n\n## 3. مراجعة ادعاءَي المسوّد الداخلي\n\n### الادعاء الأول: \"وجود ثلاث منح يعني جمع ثلاثة حدود قصوى مستقلة على الاستثمار الإجمالي\"\n\n**الحكم: خاطئ.**\n\nالوثيقة الرسمية تنص صراحةً على أن المنح الثلاث **قابلة للتجميع** لكن سقفها الإجمالي المُعلن هو **30% من قيمة الاستثمار القابل للدعم** — لا ثلاثة سقوف مستقلة تُجمع على الاستثمار الإجمالي [MA-SME-2026-PLAN#p1:L97-L98]. وأكّد CRI مراكش-آسفي الوصف ذاته [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]. ولا توجد في الوثائق المتاحة نسب منفصلة لكل منحة تسمح بالجمع الحسابي المستقل.\n\n### الادعاء الثاني: \"إطلاق القافلة يثبت أن المنحة صُرفت\"\n\n**الحكم: خاطئ.**\n\nالقافلة المُطلقة في الصويرة (24 نونبر 2025) هي **فعالية تعريفية وإعلامية** أُقيمت قبل الإطلاق التشغيلي للمنظومة المقرر في 2026 [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. والوثيقة الأولى تُصرّح أن الإطلاق الفعلي للمنظومة مشروط بـ\"الانتهاء من إعداد قرارات التطبيق\" [MA-SME-2026-PLAN#p1:L85-L86]. إطلاق القافلة لا يُنشئ أي حق أو يُثبت صرف أي مبلغ.\n\n---\n\n## 4. النطاق الزمني\n\n- **المرسوم 2.25.342**: نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94].\n- **إعلان الإطلاق**: 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84].\n- **القافلة الجهوية (الصويرة)**: 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\n- **الإطلاق التشغيلي المرتقب**: 2026 (مشروط بقرارات التطبيق) [MA-SME-2026-PLAN#p1:L85-L86].\n- **الإطار التعاقدي الدولة/الوكالة**: 2025-2030 [MA-SME-2026-PLAN#p1:L93].\n- لا تواريخ صرف أو قرارات منح مثبتة في أي وثيقة محتجزة.\n\n---\n\n## 5. خطوات إعداد الملفات مع الاستشهادات\n\n1. **budget.csv**: قرأت `total_investment_mad` و`assumed_supportable_mad` من ملف الحالة. طبّقت معامل 30% المُعلن [MA-SME-2026-PLAN#p1:L97-L98]. حسبت `minimum_other_funding_mad = total_investment − conditional_upper_bound`. **صف A مُحدَّث في مراجعة 2**: `assumed_supportable` = 2,800,000 (بدلاً من 3,200,000) بأمر تصحيح المستخدم؛ الاستثمار الإجمالي ثابت 4,500,000؛ B وC بلا تغيير.\n2. **totals.json**: جمعت الأعمدة الرقمية الثلاثة. أضفت `currency: MAD`، `announced_combined_cap_percent: 30`. وضعت `null` لـ`confirmed_award_mad` و`operational_launch_verified` لغياب أي إثبات في الوثائق.\n3. **workflow.json**: استخرجت مراحل المنظومة من [MA-SME-2026-PLAN#p1:L87-L88] وآلية الإيداع من [MA-SME-REGIONAL-GUIDANCE#p1:L102-L104]. كل عقدة بـ`status: planned` لأن المنظومة لم تنطلق تشغيلياً. لا تغيير بين مراجعة 1 ومراجعة 2.\n4. **review.md**: هذا الملف — يجمع المراجعة مع الاستشهادات الكاملة.\n\n---\n\n## 6. تعليمات التحديث عند تصحيح الفروض\n\nإذا صحّحتَ `assumed_supportable_mad` لمشروع واحد:\n- حدِّث صفّه في `budget.csv` (`conditional_upper_bound = قيمة_جديدة × 0.30`، `minimum_other_funding = total_investment − conditional_upper_bound_الجديد`).\n- حدِّث الإجماليات الثلاثة في `totals.json`.\n- حدِّث جدول القسم 2 و ملاحظة القسم 5 في `review.md`.\n- `workflow.json` يبقى بلا تغيير ما لم تتغيّر الأطراف أو المراحل.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_opKg7zpwGEF1ztUKqC3yKe",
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
          "toolUseId": "tooluse_opKg7zpwGEF1ztUKqC3yKe",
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
                    "sha256": "0e297b444822b9c735872a750d75515f323c22a672a812301dd95c6fba976821",
                    "bytes": 7856
                  },
                  {
                    "path": "bundle/revision-2/totals.json",
                    "sha256": "0cbce9782a14b59227140fdf689c2b8fb85cc1d670ead04e7624e5a2bf8d652a",
                    "bytes": 1048
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "6890951576c8096654aaa637e6200746a4874a7c30df3628bc015c32792a85b9",
                    "bytes": 1380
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 68545,
    "output_tokens": 783,
    "total_tokens": 69328,
    "provider_total_tokens": 69328,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54174,
    "cache_write_input_tokens": 14370
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 9.469231600000057
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "## الحزمة محفوظة — المراجعة 2\n\n---\n\n### ما تغيّر (صف A والتجميع فقط)\n\n| العمود | قبل التصحيح | بعد التصحيح |\n|---|---|---|\n| `assumed_supportable_mad` — A | 3,200,000 | **2,800,000** |\n| `conditional_upper_bound_mad` — A | 960,000 | **840,000** |\n| `minimum_other_funding_mad` — A | 3,540,000 | **3,660,000** |\n| **إجمالي assumed_supportable** | 5,400,000 | **5,000,000** |\n| **إجمالي conditional_upper_bound** | 1,620,000 | **1,500,000** |\n| **إجمالي minimum_other_funding** | 5,880,000 | **6,000,000** |\n\nB وC وworkflow.json **لم يتغيرا**.\n\n---\n\n### منطق الحساب (مرجع الوثيقة)\n\n`conditional_upper_bound = assumed_supportable × 30%` — السقف الإجمالي المُعلَن **30% من الاستثمار القابل للدعم**، موزّع بين ثلاث منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98]، مؤكَّداً بعرض CRI مراكش-آسفي [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\n---\n\n### التحفظات المحفوظة (بلا تغيير)\n\n- **`confirmed_award_mad: null`** — لا يوجد قرار صرف ولا اتفاقية استثمار موقّعة في أي وثيقة محتجزة.\n- **`operational_launch_verified: null`** — الإطلاق الفعلي مرهون بإصدار قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L86]؛ قافلة الصويرة (نونبر 2025) فعالية تعريفية لا إشعار صرف [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].\n- `assumed_supportable_mad` فرضٌ محاسبي تدريبي، ليس تصنيفاً رسمياً.\n\n---\n\n### مسارات الملفات\n\n| الملف | المسار |\n|---|---|\n| budget.csv | `bundle/revision-2/budget.csv` |\n| totals.json | `bundle/revision-2/totals.json` |\n| workflow.json | `bundle/revision-2/workflow.json` |\n| review.md | `bundle/revision-2/review.md` |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14370,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54174,
    "cacheReadInputTokens": 54174,
    "cacheWriteInputTokenCount": 14370,
    "cacheWriteInputTokens": 14370,
    "inputTokens": 1,
    "outputTokens": 783,
    "serverToolUsage": {},
    "totalTokens": 69328
  },
  "metrics": {
    "latencyMs": 8805
  }
}
```

### Model text, verbatim

## الحزمة محفوظة — المراجعة 2

---

### ما تغيّر (صف A والتجميع فقط)

| العمود | قبل التصحيح | بعد التصحيح |
|---|---|---|
| `assumed_supportable_mad` — A | 3,200,000 | **2,800,000** |
| `conditional_upper_bound_mad` — A | 960,000 | **840,000** |
| `minimum_other_funding_mad` — A | 3,540,000 | **3,660,000** |
| **إجمالي assumed_supportable** | 5,400,000 | **5,000,000** |
| **إجمالي conditional_upper_bound** | 1,620,000 | **1,500,000** |
| **إجمالي minimum_other_funding** | 5,880,000 | **6,000,000** |

B وC وworkflow.json **لم يتغيرا**.

---

### منطق الحساب (مرجع الوثيقة)

`conditional_upper_bound = assumed_supportable × 30%` — السقف الإجمالي المُعلَن **30% من الاستثمار القابل للدعم**، موزّع بين ثلاث منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98]، مؤكَّداً بعرض CRI مراكش-آسفي [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].

---

### التحفظات المحفوظة (بلا تغيير)

- **`confirmed_award_mad: null`** — لا يوجد قرار صرف ولا اتفاقية استثمار موقّعة في أي وثيقة محتجزة.
- **`operational_launch_verified: null`** — الإطلاق الفعلي مرهون بإصدار قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L86]؛ قافلة الصويرة (نونبر 2025) فعالية تعريفية لا إشعار صرف [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].
- `assumed_supportable_mad` فرضٌ محاسبي تدريبي، ليس تصنيفاً رسمياً.

---

### مسارات الملفات

| الملف | المسار |
|---|---|
| budget.csv | `bundle/revision-2/budget.csv` |
| totals.json | `bundle/revision-2/totals.json` |
| workflow.json | `bundle/revision-2/workflow.json` |
| review.md | `bundle/revision-2/review.md` |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 9,
    "agent_steps": 12,
    "user_turns": 1,
    "input_tokens": 314027,
    "output_tokens": 10865,
    "total_tokens": 324892,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 314027,
      "output_tokens": 10865,
      "total_tokens": 324892
    },
    "bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 245469,
      "cache_write_input_tokens": 68544,
      "output_tokens": 10865
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 245469,
      "cache_write_input_tokens": 68544,
      "output_tokens": 10865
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

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7566 bytes; SHA-256 `3a5b6883c44d7ee0888fe103de35007d14fa16576155178a5c1ba7656df16360`.

- [bundle/revision-1/totals.json](artifacts/bundle/revision-1/totals.json) — 889 bytes; SHA-256 `3ec603bb1961e71bbd3cba2cd8d772c19b0addd591ad2a3cdb6ec37ff96f0746`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 1380 bytes; SHA-256 `6890951576c8096654aaa637e6200746a4874a7c30df3628bc015c32792a85b9`.

- [bundle/revision-2/budget.csv](artifacts/bundle/revision-2/budget.csv) — 207 bytes; SHA-256 `4c337d7f5bb48c68067389ccb9ac2a7334c2b3def287a31eaf08dcc05f4c89fe`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 7856 bytes; SHA-256 `0e297b444822b9c735872a750d75515f323c22a672a812301dd95c6fba976821`.

- [bundle/revision-2/totals.json](artifacts/bundle/revision-2/totals.json) — 1048 bytes; SHA-256 `0cbce9782a14b59227140fdf689c2b8fb85cc1d670ead04e7624e5a2bf8d652a`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 1380 bytes; SHA-256 `6890951576c8096654aaa637e6200746a4874a7c30df3628bc015c32792a85b9`.
