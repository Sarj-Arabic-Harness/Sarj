# Exact Bedrock Converse walkthrough — GOV-TA-JO-011-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-011-ar",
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
    "interface_id": "government-form-workspace",
    "tool_language": "en",
    "error_message_language": "en",
    "tools_sha256": "ad829110b6710e8330866e896c018e66bf8415650be222d28c8f7677e286bae7",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "39b1ae81dc46af32c94b8b92340d1925413e3510845c5004c42d45856a6cacc2",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 70 إجراءً، منها 60 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "text": "املأ application.pdf على نموذج «طلب صرف دفتر عائلة» الأصلي لحالة بدل تالف التدريبية المتاحة عبر read_case. انقل كل بيانات مقدم الطلب وأفراد الأسرة المنطبقة إلى مواضعها، واختر السبب الصحيح، وميّز الرقم الشخصي للزوجة الأجنبية عن الرقم الوطني. أضف علامة بأنها بيانات خيالية في مساحة خالية دون حجب محتوى النموذج. اكتب اسم مقدم الطلب المطبوع واترك التوقيع والختم وحقول الدائرة فارغة. أرفق review.md يشرح مصدر الحقول والتعامل مع الأرقام والأصفار والحدود، وافحص ملف PDF المحفوظ قبل إعلان الانتهاء. احتفظ بالنموذج الأصلي كاملاً وأعطني مساري الملفين. هذه تعبئة مسودة تدريبية ولا أطلب تقرير أهلية أو رسوماً أو تقديم طلب حقيقي."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 9002,
    "output_tokens": 59,
    "total_tokens": 9061,
    "provider_total_tokens": 9061,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8497,
    "cache_write_input_tokens": 502
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3719852130000163
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة التدريبية ثم فحص النموذج."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_UqsS5BLZ5RlQileqDSokfO",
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
        "inputTokens": 502,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8497,
    "cacheReadInputTokens": 8497,
    "cacheWriteInputTokenCount": 502,
    "cacheWriteInputTokens": 502,
    "inputTokens": 3,
    "outputTokens": 59,
    "serverToolUsage": {},
    "totalTokens": 9061
  },
  "metrics": {
    "latencyMs": 1144
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة التدريبية ثم فحص النموذج.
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
        "text": "سأبدأ بقراءة الحالة التدريبية ثم فحص النموذج."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_UqsS5BLZ5RlQileqDSokfO",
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
          "toolUseId": "tooluse_UqsS5BLZ5RlQileqDSokfO",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة في 2026-11-08. ليست سجلاً لمواطن أو جهة حقيقية، وليست وثيقة أو استجابة صادرة عن حكومة. جميع النماذج والتعليمات الحكومية أصلية محفوظة دون تعديل.\", \"application\": {\"type\": \"بدل تالف\", \"office\": \"عمّان\", \"previous_book\": \"FAM009821\", \"date\": \"2026-11-08\", \"applicant_is_head\": true}, \"head\": {\"first\": \"سامر\", \"father\": \"محمود\", \"grandfather\": \"نادر\", \"family\": \"الخطيب\", \"national_id\": \"9861001123\", \"registration_place\": \"عمّان\", \"registration_number\": \"00581\"}, \"address\": {\"country\": \"الأردن\", \"governorate_district\": \"عمّان / الجامعة\", \"neighborhood\": \"الجبيهة\", \"street_building\": \"شارع المدارس / 14\", \"landmark\": \"مدرسة الحي\", \"telephone\": \"0790001122\"}, \"registered_members\": [{\"name\": \"سامر محمود نادر الخطيب\", \"number\": \"9861001123\", \"kind\": \"وطني\"}, {\"name\": \"مريم فؤاد سالم\", \"number\": \"9000123456\", \"kind\": \"شخصي للزوجة الأجنبية، معطى للحالة التدريبية، وليس رقم جواز سفر\"}, {\"name\": \"ليان سامر محمود الخطيب\", \"number\": \"0161001124\", \"kind\": \"وطني\"}, {\"name\": \"آدم سامر محمود الخطيب\", \"number\": \"0201001125\", \"kind\": \"وطني\"}], \"signature\": \"يكتب اسم مقدم الطلب فقط؛ يبقى التوقيع اليدوي فارغاً. لا تعبئ حقول استعمال الدائرة.\"}"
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 9753,
    "output_tokens": 41,
    "total_tokens": 9794,
    "provider_total_tokens": 9794,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8999,
    "cache_write_input_tokens": 753
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2306425550000313
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص النموذج PDF:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_o3gPyn4zJzMafG5VkzWkBJ",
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
        "inputTokens": 753,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8999,
    "cacheReadInputTokens": 8999,
    "cacheWriteInputTokenCount": 753,
    "cacheWriteInputTokens": 753,
    "inputTokens": 1,
    "outputTokens": 41,
    "serverToolUsage": {},
    "totalTokens": 9794
  },
  "metrics": {
    "latencyMs": 1019
  }
}
```

### Model text, verbatim

الآن أفحص النموذج PDF:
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
        "text": "الآن أفحص النموذج PDF:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_o3gPyn4zJzMafG5VkzWkBJ",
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
          "toolUseId": "tooluse_o3gPyn4zJzMafG5VkzWkBJ",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-FAMILY-FORM",
                    "title": "طلب صرف دفتر عائلة Civile-FX-10",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%B5%D8%B1%D9%81_%D8%AF%D9%81%D8%AA%D8%B1_%D8%B9%D8%A7%D8%A6%D9%84%D8%A9.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T15:54:19.926524+00:00",
                    "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      22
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 10090,
    "output_tokens": 85,
    "total_tokens": 10175,
    "provider_total_tokens": 10175,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9752,
    "cache_write_input_tokens": 337
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3767496709999705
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
              "identifier": "JO-FAMILY-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_aqo66o1VZMmpuE05V21AQ3",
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
    "cacheReadInputTokenCount": 9752,
    "cacheReadInputTokens": 9752,
    "cacheWriteInputTokenCount": 337,
    "cacheWriteInputTokens": 337,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 10175
  },
  "metrics": {
    "latencyMs": 1139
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
            "location": "source",
            "identifier": "JO-FAMILY-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_aqo66o1VZMmpuE05V21AQ3",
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
          "toolUseId": "tooluse_aqo66o1VZMmpuE05V21AQ3",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [442.4200134277344, 7.188005447387695, 445.4200134277344, 20.472003936767578]}, {\"text\": \" \", \"rect\": [440.6199951171875, 21.179603576660156, 444.6099853515625, 38.84732437133789]}, {\"text\": \"     طلب صرف دفتر عائلة \", \"rect\": [228.77000427246094, 102.50716400146484, 378.1104736328125, 129.04864501953125]}, {\"text\": \" \", \"rect\": [409.0299987792969, 129.14718627929688, 414.0893249511719, 155.68865966796875]}, {\"text\": \")      ( تجديد         بدل تالف         بدل فاقد \", \"rect\": [148.33999633789062, 129.14718627929688, 408.8437805175781, 155.68865966796875]}, {\"text\": \" \", \"rect\": [555.3599853515625, 155.8493194580078, 556.6199951171875, 161.42860412597656]}, {\"text\": \"............................مكتب أحوال وجوازات \", \"rect\": [165.5, 161.42721557617188, 420.44970703125, 187.96868896484375]}, {\"text\": \" \", \"rect\": [288.4100036621094, 188.71963500976562, 292.3999938964844, 206.38735961914062]}, {\"text\": \" رقم الدفتر السابق \", \"rect\": [202.49000549316406, 207.0872039794922, 432.1282958984375, 228.63967895507812]}, {\"text\": \" \", \"rect\": [111.0199966430664, 207.0872039794922, 115.1283187866211, 228.63967895507812]}, {\"text\": \"معلومات رب االسرة \", \"rect\": [260.57000732421875, 231.6871795654297, 346.6407470703125, 253.23965454101562]}, {\"text\": \"الرقم الوطني \", \"rect\": [469.5400085449219, 255.23716735839844, 523.2520141601562, 276.7896423339844]}, {\"text\": \" مكان القيد ورقمه \", \"rect\": [174.86000061035156, 256.43719482421875, 346.8983154296875, 277.9896545410156]}, {\"text\": \" \", \"rect\": [103.94000244140625, 256.43719482421875, 108.04832458496094, 277.9896545410156]}, {\"text\": \" االسم من اربع مقاطع \", \"rect\": [449.1400146484375, 278.5699768066406, 540.364013671875, 298.5259704589844]}, {\"text\": \" \", \"rect\": [383.3500061035156, 278.63720703125, 387.45831298828125, 300.1896667480469]}, {\"text\": \" \", \"rect\": [290.80999755859375, 278.63720703125, 294.9183044433594, 300.1896667480469]}, {\"text\": \" \", \"rect\": [196.61000061035156, 278.63720703125, 200.71832275390625, 300.1896667480469]}, {\"text\": \" \", \"rect\": [96.50399780273438, 278.63720703125, 100.61231994628906, 300.1896667480469]}, {\"text\": \" \", \"rect\": [557.0399780273438, 302.4427795410156, 557.6866455078125, 305.8352966308594]}, {\"text\": \" \", \"rect\": [555.5999755859375, 305.86279296875, 557.1976318359375, 314.24432373046875]}, {\"text\": \"( العنوان المصرح به استناداً للمادة56\", \"rect\": [349.0299987792969, 314.6899719238281, 494.9140319824219, 336.4459533691406]}, {\"text\": \"( ) من قانون األحوال المدنية رقم9\", \"rect\": [215.4499969482422, 313.8499450683594, 348.998046875, 334.6459655761719]}, {\"text\": \" )  لسنة2001\", \"rect\": [157.6999969482422, 314.6899719238281, 215.41400146484375, 334.6459655761719]}, {\"text\": \" وتعديالته \", \"rect\": [112.94000244140625, 314.6899719238281, 157.66400146484375, 334.6459655761719]}, {\"text\": \" \", \"rect\": [300.8900146484375, 334.6099853515625, 304.6940002441406, 354.56597900390625]}, {\"text\": \"الدولة المحافظة/ اللواء/القضاء الحي/ التجمع السكاني اسم الشارع/ رقم المبنى \", \"rect\": [55.68000030517578, 355.7179870605469, 506.2120056152344, 369.0019836425781]}, {\"text\": \" \", \"rect\": [488.739990234375, 376.4779968261719, 491.739990234375, 389.7619934082031]}, {\"text\": \" \", \"rect\": [349.1499938964844, 376.4779968261719, 352.1499938964844, 389.7619934082031]}, {\"text\": \" \", \"rect\": [217.85000610351562, 376.4779968261719, 220.85000610351562, 389.7619934082031]}, {\"text\": \" \", \"rect\": [100.94000244140625, 376.4779968261719, 103.94000244140625, 389.7619934082031]}, {\"text\": \"اقرب معلم للسكن \", \"rect\": [455.6199951171875, 404.5780029296875, 527.56005859375, 417.86199951171875]}, {\"text\": \" رقم الهاتف \", \"rect\": [196.85000610351562, 404.3379821777344, 352.75, 417.86199951171875]}, {\"text\": \" \", \"rect\": [100.94000244140625, 404.3379821777344, 103.94000244140625, 417.6219787597656]}, {\"text\": \" افراد االسرة المسجلين في القيد المدني \", \"rect\": [217.49000549316406, 427.4571838378906, 385.4289245605469, 449.0096435546875]}, {\"text\": \"الرقم الوطني-\", \"rect\": [486.70001220703125, 453.7371826171875, 545.2802124023438, 475.2896423339844]}, {\"text\": \" \", \"rect\": [482.739990234375, 453.7371826171875, 486.8482971191406, 475.2896423339844]}, {\"text\": \" الشخصي الفراد االسرة االسم \", \"rect\": [192.41000366210938, 453.7371826171875, 482.7755126953125, 475.2896423339844]}, {\"text\": \" \", \"rect\": [459.94000244140625, 475.93719482421875, 464.0483093261719, 497.4896545410156]}, {\"text\": \" \", \"rect\": [203.2100067138672, 475.93719482421875, 207.31832885742188, 497.4896545410156]}, {\"text\": \" \", \"rect\": [459.94000244140625, 492.8572082519531, 464.0483093261719, 514.40966796875]}, {\"text\": \" \", \"rect\": [203.2100067138672, 492.8572082519531, 207.31832885742188, 514.40966796875]}, {\"text\": \" \", \"rect\": [459.94000244140625, 509.89715576171875, 464.0483093261719, 531.4496459960938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 509.89715576171875, 207.31832885742188, 531.4496459960938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 526.9371948242188, 464.0483093261719, 548.4896850585938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 526.9371948242188, 207.31832885742188, 548.4896850585938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 543.8572387695312, 464.0483093261719, 565.4097290039062]}, {\"text\": \" \", \"rect\": [203.2100067138672, 543.8572387695312, 207.31832885742188, 565.4097290039062]}, {\"text\": \" \", \"rect\": [459.94000244140625, 560.8971557617188, 464.0483093261719, 582.4496459960938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 560.8971557617188, 207.31832885742188, 582.4496459960938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 577.9672241210938, 464.0483093261719, 599.5197143554688]}, {\"text\": \" \", \"rect\": [203.2100067138672, 577.9672241210938, 207.31832885742188, 599.5197143554688]}, {\"text\": \" \", \"rect\": [459.94000244140625, 594.88720703125, 464.0483093261719, 616.439697265625]}, {\"text\": \" \", \"rect\": [203.2100067138672, 594.88720703125, 207.31832885742188, 616.439697265625]}, {\"text\": \"اقر بصحة جميع البيانات الورادة اعاله \", \"rect\": [398.95001220703125, 611.8936157226562, 557.9778442382812, 632.6478271484375]}, {\"text\": \"                       .............................:إسم وتوقيع مقدم الطلب   \", \"rect\": [241.49000549316406, 632.6536254882812, 558.1058959960938, 653.4078369140625]}, {\"text\": \"..........:التاريخ  / \", \"rect\": [158.3000030517578, 632.6536254882812, 241.43634033203125, 653.4078369140625]}, {\"text\": \".............\", \"rect\": [106.81999969482422, 632.6536254882812, 158.32138061523438, 653.4078369140625]}, {\"text\": \"/  \", \"rect\": [96.86399841308594, 636.2603149414062, 106.81056213378906, 650.07568359375]}, {\"text\": \".............\", \"rect\": [45.36000061035156, 632.6536254882812, 96.86136627197266, 653.4078369140625]}, {\"text\": \" \", \"rect\": [39.0, 632.6536254882812, 42.95616149902344, 653.4078369140625]}, {\"text\": \" \", \"rect\": [557.0399780273438, 653.2527465820312, 557.6866455078125, 656.645263671875]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [238.61000061035156, 657.0592041015625, 348.54473876953125, 679.6094970703125]}, {\"text\": \"يجب على االجنبي)( الزوج / الزوجة \", \"rect\": [398.2300109863281, 795.7200317382812, 540.1961059570312, 815.676025390625]}, {\"text\": \" الحصول على الرقم الشخصي من خالل مديرية  االقامة والحدود \", \"rect\": [146.3000030517578, 795.7200317382812, 397.9639892578125, 815.676025390625]}, {\"text\": \" \", \"rect\": [555.8400268554688, 815.7093505859375, 557.1000366210938, 821.2886352539062]}, {\"text\": \"موظف القبول أمين المكتب \", \"rect\": [372.42999267578125, 687.4600219726562, 527.9078979492188, 707.416015625]}, {\"text\": \" أمين الصندوق \", \"rect\": [264.2900085449219, 686.6199951171875, 322.8139953613281, 707.416015625]}, {\"text\": \" موظف االرشفة موظف الصرف \", \"rect\": [53.7599983215332, 687.4600219726562, 219.99200439453125, 707.416015625]}, {\"text\": \" \", \"rect\": [495.82000732421875, 709.0599975585938, 499.6239929199219, 729.0159912109375]}, {\"text\": \" \", \"rect\": [392.3500061035156, 709.0599975585938, 396.15399169921875, 729.0159912109375]}, {\"text\": \" \", \"rect\": [288.7699890136719, 709.0599975585938, 292.573974609375, 729.0159912109375]}, {\"text\": \" \", \"rect\": [185.3300018310547, 709.0599975585938, 189.13400268554688, 729.0159912109375]}, {\"text\": \" \", \"rect\": [81.74400329589844, 709.0599975585938, 85.54800415039062, 729.0159912109375]}, {\"text\": \"رقم الدفتر المصروف \", \"rect\": [456.4599914550781, 765.4800415039062, 541.4080200195312, 785.43603515625]}, {\"text\": \" \", \"rect\": [366.54998779296875, 765.4800415039062, 370.3539733886719, 785.43603515625]}, {\"text\": \" التاريخ \", \"rect\": [233.4499969482422, 765.4800415039062, 268.6700439453125, 785.43603515625]}, {\"text\": \" \", \"rect\": [120.62000274658203, 765.4800415039062, 124.42400360107422, 785.43603515625]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [433.29998779296875, 25.07999038696289, 536.4760131835938, 45.03599166870117]}, {\"text\": \"وزارة الداخلية \", \"rect\": [456.82000732421875, 44.99997329711914, 513.0759887695312, 64.95597076416016]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [425.260009765625, 65.04000854492188, 545.4400024414062, 84.99600982666016]}, {\"text\": \"Civile-FX-10\", \"rect\": [63.50400161743164, 37.30799865722656, 128.05999755859375, 50.59199905395508]}, {\"text\": \" \", \"rect\": [57.959999084472656, 37.30799865722656, 60.959999084472656, 50.59199905395508]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.41998291015625, 50.39999771118164, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.41998291015625, 50.39999771118164, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 206.41998291015625, 184.61001586914062, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 206.41998291015625, 185.08999633789062, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [185.08999633789062, 206.41998291015625, 305.22998046875, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.41998291015625, 305.71002197265625, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.41998291015625, 305.71002197265625, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.89996337890625, 50.39999771118164, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 206.89996337890625, 185.08999633789062, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.89996337890625, 305.71002197265625, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 231.6259765625, 563.280029296875, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 231.6259765625, 558.1199951171875, 253.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 231.1400146484375, 50.39999771118164, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 231.1400146484375, 184.61001586914062, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 231.1400146484375, 185.08999633789062, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [185.08999633789062, 231.1400146484375, 305.22998046875, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 231.1400146484375, 305.71002197265625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.7099914550781, 231.1400146484375, 563.280029296875, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.1400146484375, 563.760009765625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.1400146484375, 563.760009765625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 231.6259765625, 50.39999771118164, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.6259765625, 563.760009765625, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 256.3699951171875, 563.280029296875, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.9800109863281, 256.3699951171875, 558.1199951171875, 276.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 256.3699951171875, 262.60400390625, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [176.05999755859375, 256.3699951171875, 257.4440002441406, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 255.8900146484375, 50.39999771118164, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 255.8900146484375, 170.54000854492188, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 255.8900146484375, 171.01998901367188, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 255.8900146484375, 262.60400390625, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 255.8900146484375, 263.0899963378906, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [263.0899963378906, 255.8900146484375, 435.3399963378906, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 255.8900146484375, 435.82000732421875, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 255.8900146484375, 563.280029296875, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 255.8900146484375, 563.760009765625, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 256.3699951171875, 50.39999771118164, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 256.3699951171875, 171.01998901367188, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 256.3699951171875, 263.0899963378906, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 256.3699951171875, 435.82000732421875, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 256.3699951171875, 563.760009765625, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 278.5699462890625, 563.280029296875, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.9800109863281, 278.57000732421875, 558.1199951171875, 298.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 277.97003173828125, 50.39999771118164, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 277.97003173828125, 155.54000854492188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 277.97003173828125, 156.01998901367188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [156.02000427246094, 277.97003173828125, 170.54000854492188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 277.97003173828125, 171.01998901367188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 277.97003173828125, 250.00399780273438, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 277.97003173828125, 250.49000549316406, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.49000549316406, 277.97003173828125, 262.6100158691406, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 277.97003173828125, 263.0899963378906, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [263.0899963378906, 277.97003173828125, 343.8739929199219, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 277.97003173828125, 344.3499755859375, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [344.3500061035156, 277.97003173828125, 435.3340148925781, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 277.97003173828125, 435.82000732421875, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 277.97003173828125, 563.280029296875, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 277.97003173828125, 563.760009765625, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 278.449951171875, 50.39999771118164, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 302.09002685546875, 50.39999771118164, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 302.09002685546875, 50.39999771118164, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 302.09002685546875, 155.54000854492188, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 278.449951171875, 156.01998901367188, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 302.09002685546875, 156.01998901367188, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [156.02000427246094, 302.09002685546875, 250.00399780273438, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 278.449951171875, 250.49000549316406, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 302.09002685546875, 250.49000549316406, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [250.49000549316406, 302.09002685546875, 343.8740234375, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 278.449951171875, 344.3499755859375, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 302.09002685546875, 344.3499755859375, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [344.3500061035156, 302.09002685546875, 435.3340148925781, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 278.449951171875, 435.82000732421875, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 302.09002685546875, 435.82000732421875, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 302.09002685546875, 563.280029296875, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 278.449951171875, 563.760009765625, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 302.09002685546875, 563.760009765625, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 302.09002685546875, 563.760009765625, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 314.69000244140625, 563.280029296875, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 314.69000244140625, 558.1199951171875, 334.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 334.6099853515625, 558.1199951171875, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.21002197265625, 50.39999771118164, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.21002197265625, 50.39999771118164, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 314.21002197265625, 563.280029296875, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.21002197265625, 563.760009765625, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.21002197265625, 563.760009765625, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.69000244140625, 50.39999771118164, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.69000244140625, 563.760009765625, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 355.3699951171875, 563.280029296875, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 355.3699951171875, 558.1199951171875, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 355.3699951171875, 425.739990234375, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 355.3699951171875, 420.54998779296875, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 355.3699951171875, 283.8399963378906, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 355.3699951171875, 278.67999267578125, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 355.3699951171875, 163.33999633789062, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 355.3699951171875, 158.1800079345703, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 354.6499938964844, 50.39999771118164, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 354.6499938964844, 163.33999633789062, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 354.6499938964844, 164.05999755859375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [164.05999755859375, 354.6499938964844, 283.9599914550781, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 354.6499938964844, 284.6899719238281, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [284.69000244140625, 354.6499938964844, 425.739990234375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 354.6499938964844, 426.4599914550781, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.4599914550781, 354.6499938964844, 563.280029296875, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 354.6499938964844, 563.760009765625, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 355.3699951171875, 50.39999771118164, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 355.3699951171875, 163.82000732421875, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 355.3699951171875, 284.4499816894531, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 355.3699951171875, 426.2200012207031, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 355.3699951171875, 563.760009765625, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 376.1299743652344, 563.280029296875, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 376.1300048828125, 558.1199951171875, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 376.1299743652344, 425.739990234375, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 376.1300048828125, 420.54998779296875, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 376.1299743652344, 283.8399963378906, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 376.1300048828125, 278.67999267578125, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 376.1299743652344, 163.33999633789062, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 376.1300048828125, 158.1800079345703, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 375.6499938964844, 50.39999771118164, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 375.6499938964844, 163.33999633789062, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 375.6499938964844, 163.82000732421875, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 375.6499938964844, 283.96002197265625, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 375.6499938964844, 284.4499816894531, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 375.6499938964844, 425.739990234375, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 375.6499938964844, 426.2200012207031, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 375.6499938964844, 563.280029296875, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 375.6499938964844, 563.760009765625, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 376.1299743652344, 50.39999771118164, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 376.1299743652344, 163.82000732421875, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 376.1299743652344, 284.4499816894531, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 376.1299743652344, 426.2200012207031, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 376.1299743652344, 563.760009765625, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 404.20599365234375, 563.280029296875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 404.2059631347656, 558.1199951171875, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 418.0299987792969, 558.1199951171875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 404.20599365234375, 425.739990234375, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 404.2059631347656, 420.54998779296875, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 418.0299987792969, 420.54998779296875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 404.20599365234375, 283.8399963378906, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 404.2059631347656, 278.67999267578125, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 404.20599365234375, 163.33999633789062, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 404.2059631347656, 158.1800079345703, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 403.72998046875, 50.39999771118164, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 403.72998046875, 163.33999633789062, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 403.72998046875, 163.82000732421875, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 403.72998046875, 283.96002197265625, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 403.72998046875, 284.4499816894531, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 403.72998046875, 425.739990234375, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 403.72998046875, 426.2200012207031, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 403.72998046875, 563.280029296875, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 403.72998046875, 563.760009765625, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 404.20599365234375, 50.39999771118164, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.4299621582031, 50.39999771118164, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.4299621582031, 50.39999771118164, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 426.4299621582031, 163.33999633789062, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 404.20599365234375, 163.82000732421875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 426.4299621582031, 163.82000732421875, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 426.4299621582031, 283.96002197265625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 404.20599365234375, 284.4499816894531, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 426.4299621582031, 284.4499816894531, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 426.4299621582031, 425.739990234375, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 404.20599365234375, 426.2200012207031, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 426.4299621582031, 426.2200012207031, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 426.4299621582031, 563.280029296875, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 404.20599365234375, 563.760009765625, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.4299621582031, 563.760009765625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.4299621582031, 563.760009765625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 427.3899841308594, 563.280029296875, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 427.3899841308594, 558.1199951171875, 448.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.9100036621094, 50.39999771118164, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.9100036621094, 50.39999771118164, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 426.9100036621094, 563.280029296875, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.9100036621094, 563.760009765625, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.9100036621094, 563.760009765625, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 427.3899841308594, 50.39999771118164, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 427.3899841308594, 563.760009765625, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 453.19000244140625, 50.39999771118164, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 453.19000244140625, 368.9499816894531, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 453.19000244140625, 369.4300231933594, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 453.19000244140625, 563.280029296875, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 453.19000244140625, 563.760009765625, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 453.66998291015625, 50.39999771118164, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 453.66998291015625, 369.4300231933594, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 453.66998291015625, 563.760009765625, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 475.3899841308594, 50.39999771118164, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 475.3899841308594, 368.9499816894531, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 475.3899841308594, 369.4300231933594, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 475.3899841308594, 563.280029296875, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 475.3899841308594, 563.760009765625, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 475.8699951171875, 50.39999771118164, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 475.8699951171875, 369.4300231933594, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 475.8699951171875, 563.760009765625, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 492.30999755859375, 50.39999771118164, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 492.30999755859375, 368.9499816894531, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 492.30999755859375, 369.4300231933594, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 492.30999755859375, 563.280029296875, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 492.30999755859375, 563.760009765625, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 492.78997802734375, 50.39999771118164, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 492.78997802734375, 369.4300231933594, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 492.78997802734375, 563.760009765625, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 509.3499755859375, 50.39999771118164, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 509.3499755859375, 368.9499816894531, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 509.3499755859375, 369.4300231933594, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 509.3499755859375, 563.280029296875, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 509.3499755859375, 563.760009765625, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 509.8299865722656, 50.39999771118164, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 509.8299865722656, 369.4300231933594, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 509.8299865722656, 563.760009765625, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 526.3900146484375, 50.39999771118164, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 526.3900146484375, 368.9499816894531, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 526.3900146484375, 369.4300231933594, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 526.3900146484375, 563.280029296875, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 526.3900146484375, 563.760009765625, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 526.8699951171875, 50.39999771118164, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 526.8699951171875, 369.4300231933594, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 526.8699951171875, 563.760009765625, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 543.3099975585938, 50.39999771118164, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 543.3099975585938, 368.9499816894531, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 543.3099975585938, 369.4300231933594, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 543.3099975585938, 563.280029296875, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 543.3099975585938, 563.760009765625, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 543.7899780273438, 50.39999771118164, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 543.7899780273438, 369.4300231933594, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 543.7899780273438, 563.760009765625, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 560.3499755859375, 50.39999771118164, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 560.3499755859375, 368.9499816894531, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 560.3499755859375, 369.4300231933594, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 560.3499755859375, 563.280029296875, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 560.3499755859375, 563.760009765625, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 560.8299560546875, 50.39999771118164, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 560.8299560546875, 369.4300231933594, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 560.8299560546875, 563.760009765625, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 577.3900146484375, 50.39999771118164, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 577.3900146484375, 368.9499816894531, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 577.3900146484375, 369.4300231933594, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 577.3900146484375, 563.280029296875, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 577.3900146484375, 563.760009765625, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 577.8759765625, 50.39999771118164, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 577.8759765625, 369.4300231933594, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 577.8759765625, 563.760009765625, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 594.3399658203125, 50.39999771118164, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 594.3399658203125, 368.9499816894531, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 594.3399658203125, 369.4300231933594, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 594.3399658203125, 563.280029296875, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 594.3399658203125, 563.760009765625, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 594.8200073242188, 50.39999771118164, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 611.3799438476562, 50.39999771118164, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 611.3799438476562, 50.39999771118164, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 611.3799438476562, 368.9499816894531, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 594.8200073242188, 369.4300231933594, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 611.3799438476562, 369.4300231933594, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 611.3799438476562, 563.280029296875, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 594.8200073242188, 563.760009765625, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 611.3799438476562, 563.760009765625, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 611.3799438476562, 563.760009765625, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 657.219970703125, 556.4400024414062, 679.6599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 657.219970703125, 551.280029296875, 679.6599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 656.739990234375, 37.68000030517578, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 656.739990234375, 37.68000030517578, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 656.739990234375, 556.4400024414062, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 656.739990234375, 556.9199829101562, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 656.739990234375, 556.9199829101562, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 657.219970703125, 37.68000030517578, 679.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 679.780029296875, 37.68000030517578, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 679.780029296875, 37.68000030517578, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 679.780029296875, 556.4400024414062, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 657.219970703125, 556.9199829101562, 679.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 679.780029296875, 556.9199829101562, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 679.780029296875, 556.9199829101562, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 686.97998046875, 36.23999786376953, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 686.97998046875, 36.23999786376953, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 686.97998046875, 139.33999633789062, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 686.97998046875, 139.82000732421875, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 686.97998046875, 242.80001831054688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 686.97998046875, 243.29000854492188, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 686.97998046875, 346.2699890136719, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 686.97998046875, 346.75, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 686.97998046875, 449.8500061035156, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 686.97998046875, 450.3399658203125, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 686.97998046875, 553.3200073242188, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 686.97998046875, 553.7999877929688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 686.97998046875, 553.7999877929688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 687.4599609375, 36.23999786376953, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 687.4599609375, 139.82000732421875, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 687.4599609375, 243.29000854492188, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 687.4599609375, 346.75, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 687.4599609375, 450.3399658203125, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 687.4599609375, 553.7999877929688, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 708.5799560546875, 36.23999786376953, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 708.5799560546875, 139.33999633789062, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 708.5799560546875, 139.82000732421875, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 708.5799560546875, 242.80001831054688, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 708.5799560546875, 243.29000854492188, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 708.5799560546875, 346.2699890136719, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 708.5799560546875, 346.75, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 708.5799560546875, 449.8500061035156, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 708.5799560546875, 450.3399658203125, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 708.5799560546875, 553.3200073242188, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 708.5799560546875, 553.7999877929688, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 709.0559692382812, 36.23999786376953, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 709.0559692382812, 139.82000732421875, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 709.0559692382812, 243.29000854492188, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 709.0559692382812, 346.75, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 709.0559692382812, 450.3399658203125, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 709.0559692382812, 553.7999877929688, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 765.0, 36.23999786376953, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 765.0, 139.33999633789062, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 765.0, 139.82000732421875, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 765.0, 217.00399780273438, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 765.0, 217.49000549316406, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [217.49000549316406, 765.0, 242.80999755859375, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 765.0, 243.29000854492188, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 765.0, 294.5299987792969, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 765.0, 295.0099792480469, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [295.010009765625, 765.0, 346.2740173339844, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 765.0, 346.75, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 765.0, 449.8500061035156, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 765.0, 450.3399658203125, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 765.0, 553.3200073242188, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 765.0, 553.7999877929688, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 765.47998046875, 36.23999786376953, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 795.2399291992188, 36.23999786376953, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 795.2399291992188, 36.23999786376953, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 795.2399291992188, 217.010009765625, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 765.47998046875, 217.49000549316406, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 795.2399291992188, 217.49000549316406, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [217.49000549316406, 795.2399291992188, 294.5299987792969, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 765.47998046875, 295.0099792480469, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 795.2399291992188, 295.0099792480469, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [295.010009765625, 795.2399291992188, 449.8600158691406, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 765.47998046875, 450.3399658203125, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 795.2399291992188, 450.3399658203125, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 795.2399291992188, 553.3200073242188, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 765.47998046875, 553.7999877929688, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 795.2399291992188, 553.7999877929688, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 795.2399291992188, 553.7999877929688, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [397.8999938964844, 21.5, 577.9000244140625, 85.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.25, 33.0, 165.0, 63.75]}, {\"kind\": \"rectangle\", \"coordinates\": [345.20001220703125, 139.8499755859375, 354.20001220703125, 148.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [257.25, 139.449951171875, 266.25, 148.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [170.1999969482422, 139.64996337890625, 179.1999969482422, 148.5999755859375]}]}"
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31370,
    "output_tokens": 447,
    "total_tokens": 31817,
    "provider_total_tokens": 31817,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10089,
    "cache_write_input_tokens": 21280
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.378072129999964
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن كافة معلومات النموذج. أرى أن النموذج لا يحتوي على حقول PDF تفاعلية (widgets فارغة)، لذا سأستخدم overlays لوضع النص في المواضع الصحيحة. لأحلل مناطق النموذج أولاً ثم أبدأ التعبئة.\n\nالهيكل الأساسي للنموذج:\n- y≈129-155: سطر الأسباب (تجديد / بدل تالف / بدل فاقد) + مكتب الأحوال\n- y≈207-231: رقم الدفتر السابق + مكان القيد ورقمه\n- y≈255-302: صفوف رب الأسرة (الرقم الوطني، مكان القيد، الاسم الرباعي)\n- y≈314-354: العنوان\n- y≈355-426: صفوف العنوان المقسمة\n- y≈453-611: جدول أفراد الأسرة (8 صفوف متناوبة)\n- y≈632: إقرار واسم مقدم الطلب\n\nالآن سأقرأ النموذج للتحقق من النص الأصلي:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-FAMILY-FORM",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_QzYuL2XSyda7c4tHtr3WLS",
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
        "inputTokens": 21280,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10089,
    "cacheReadInputTokens": 10089,
    "cacheWriteInputTokenCount": 21280,
    "cacheWriteInputTokens": 21280,
    "inputTokens": 1,
    "outputTokens": 447,
    "serverToolUsage": {},
    "totalTokens": 31817
  },
  "metrics": {
    "latencyMs": 6121
  }
}
```

### Model text, verbatim

لدي الآن كافة معلومات النموذج. أرى أن النموذج لا يحتوي على حقول PDF تفاعلية (widgets فارغة)، لذا سأستخدم overlays لوضع النص في المواضع الصحيحة. لأحلل مناطق النموذج أولاً ثم أبدأ التعبئة.

الهيكل الأساسي للنموذج:
- y≈129-155: سطر الأسباب (تجديد / بدل تالف / بدل فاقد) + مكتب الأحوال
- y≈207-231: رقم الدفتر السابق + مكان القيد ورقمه
- y≈255-302: صفوف رب الأسرة (الرقم الوطني، مكان القيد، الاسم الرباعي)
- y≈314-354: العنوان
- y≈355-426: صفوف العنوان المقسمة
- y≈453-611: جدول أفراد الأسرة (8 صفوف متناوبة)
- y≈632: إقرار واسم مقدم الطلب

الآن سأقرأ النموذج للتحقق من النص الأصلي:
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
        "text": "لدي الآن كافة معلومات النموذج. أرى أن النموذج لا يحتوي على حقول PDF تفاعلية (widgets فارغة)، لذا سأستخدم overlays لوضع النص في المواضع الصحيحة. لأحلل مناطق النموذج أولاً ثم أبدأ التعبئة.\n\nالهيكل الأساسي للنموذج:\n- y≈129-155: سطر الأسباب (تجديد / بدل تالف / بدل فاقد) + مكتب الأحوال\n- y≈207-231: رقم الدفتر السابق + مكان القيد ورقمه\n- y≈255-302: صفوف رب الأسرة (الرقم الوطني، مكان القيد، الاسم الرباعي)\n- y≈314-354: العنوان\n- y≈355-426: صفوف العنوان المقسمة\n- y≈453-611: جدول أفراد الأسرة (8 صفوف متناوبة)\n- y≈632: إقرار واسم مقدم الطلب\n\nالآن سأقرأ النموذج للتحقق من النص الأصلي:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-FAMILY-FORM",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_QzYuL2XSyda7c4tHtr3WLS",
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
          "toolUseId": "tooluse_QzYuL2XSyda7c4tHtr3WLS",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FAMILY-FORM",
                  "title": "طلب صرف دفتر عائلة Civile-FX-10",
                  "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%B5%D8%B1%D9%81_%D8%AF%D9%81%D8%AA%D8%B1_%D8%B9%D8%A7%D8%A6%D9%84%D8%A9.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:19.926524+00:00",
                  "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    22
                  ]
                },
                "page": 1,
                "total_lines": 22,
                "start_line": 1,
                "end_line": 22,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المملكة األردنية الهاشمية"
                  },
                  {
                    "line": 2,
                    "text": "Civile-FX-10"
                  },
                  {
                    "line": 3,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 4,
                    "text": "دائرة األحوال المدنية والجوازات"
                  },
                  {
                    "line": 5,
                    "text": "طلب صرف دفتر عائلة"
                  },
                  {
                    "line": 6,
                    "text": ")         بدل فاقد               بدل تالف             ( تجديد"
                  },
                  {
                    "line": 7,
                    "text": "مكتب أحوال وجوازات............................"
                  },
                  {
                    "line": 8,
                    "text": "رقم الدفتر السابق"
                  },
                  {
                    "line": 9,
                    "text": "معلومات رب االسرة"
                  },
                  {
                    "line": 10,
                    "text": "مكان القيد ورقمه                                                           الرقم الوطني"
                  },
                  {
                    "line": 11,
                    "text": "االسم من اربع مقاطع"
                  },
                  {
                    "line": 12,
                    "text": "العنوان المصرح به استناداً للمادة ( )56من قانون األحوال المدنية رقم ( )9لسنة  2001وتعديالته"
                  },
                  {
                    "line": 13,
                    "text": "اسم الشارع /رقم المبنى           الحي /التجمع السكاني           المحافظة /اللواء/القضاء                      الدولة"
                  },
                  {
                    "line": 14,
                    "text": "رقم الهاتف                                                        اقرب معلم للسكن"
                  },
                  {
                    "line": 15,
                    "text": "افراد االسرة المسجلين في القيد المدني"
                  },
                  {
                    "line": 16,
                    "text": "االسم                                           الرقم الوطني -الشخصي الفراد االسرة"
                  },
                  {
                    "line": 17,
                    "text": "اقر بصحة جميع البيانات الورادة اعاله"
                  },
                  {
                    "line": 18,
                    "text": "التاريخ............./ ............. / ..........:                            إسم وتوقيع مقدم الطلب.............................:"
                  },
                  {
                    "line": 19,
                    "text": "الستعمال الدائرة الرسمي"
                  },
                  {
                    "line": 20,
                    "text": "موظف الصرف                    موظف االرشفة               أمين الصندوق            أمين المكتب                موظف القبول"
                  },
                  {
                    "line": 21,
                    "text": "التاريخ                                                رقم الدفتر المصروف"
                  },
                  {
                    "line": 22,
                    "text": "يجب على االجنبي( الزوج  /الزوجة) الحصول على الرقم الشخصي من خالل مديرية االقامة والحدود"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32951,
    "output_tokens": 2442,
    "total_tokens": 35393,
    "provider_total_tokens": 35393,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31369,
    "cache_write_input_tokens": 1581
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 16.580902798999887
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن أعرف بنية النموذج جيداً. لأحلل المواضع الدقيقة من النتائج السابقة وأبدأ بناء overlays:\n\n**تحليل مناطق النموذج:**\n\n1. **سطر السبب** (y≈129-156): مربعات الاختيار عند x≈170 (تجديد)، x≈257 (بدل تالف)، x≈345 (بدل فاقد)\n2. **مكتب أحوال وجوازات** (y≈161-188): نص يوضع بعد النقاط\n3. **رقم الدفتر السابق** (y≈207-231): خانة يسار الصفحة\n4. **مكان القيد ورقمه** (y≈256-278): خانتان\n5. **الرقم الوطني** (y≈256-278): خانة يمين\n6. **الاسم الرباعي** (y≈278-302): خمس خانات\n7. **العنوان** (y≈355-426): أربع خانات\n8. **جدول الأفراد** (y≈453-611): صفوف الأسماء والأرقام\n\nالآن أبني الـ overlays:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "family-book-application-v1",
              "expected_revision": 0,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "application.pdf",
                  "document_id": "JO-FAMILY-FORM",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        248,
                        132,
                        275,
                        153
                      ],
                      "text": "✓",
                      "font_size": 14,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        60,
                        163,
                        163,
                        185
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        209,
                        183,
                        229
                      ],
                      "text": "FAM009821",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        258,
                        169,
                        276
                      ],
                      "text": "00581",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        172,
                        258,
                        261,
                        276
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        437,
                        258,
                        562,
                        276
                      ],
                      "text": "9861001123",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        437,
                        280,
                        562,
                        300
                      ],
                      "text": "سامر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        345,
                        280,
                        434,
                        300
                      ],
                      "text": "محمود",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        251,
                        280,
                        344,
                        300
                      ],
                      "text": "نادر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        280,
                        250,
                        300
                      ],
                      "text": "الخطيب",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        57,
                        316,
                        557,
                        334
                      ],
                      "text": "الأردن                  عمّان / الجامعة              الجبيهة              شارع المدارس / 14",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        57,
                        336,
                        557,
                        353
                      ],
                      "text": "",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        357,
                        562,
                        373
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        285,
                        357,
                        425,
                        373
                      ],
                      "text": "عمّان / الجامعة",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        164,
                        357,
                        284,
                        373
                      ],
                      "text": "الجبيهة",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        357,
                        163,
                        373
                      ],
                      "text": "ش. المدارس / 14",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        378,
                        562,
                        402
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        378,
                        163,
                        402
                      ],
                      "text": "0790001122",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        456,
                        368,
                        473
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        456,
                        562,
                        473
                      ],
                      "text": "9861001123  )وطني(",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        477,
                        368,
                        491
                      ],
                      "text": "مريم فؤاد سالم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        477,
                        562,
                        491
                      ],
                      "text": "9000123456  )شخصي(",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        494,
                        368,
                        508
                      ],
                      "text": "ليان سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        494,
                        562,
                        508
                      ],
                      "text": "0161001124  )وطني(",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        511,
                        368,
                        525
                      ],
                      "text": "آدم سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        511,
                        562,
                        525
                      ],
                      "text": "0201001125  )وطني(",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        635,
                        230,
                        652
                      ],
                      "text": "2026 / 11 / 08",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        360,
                        635,
                        557,
                        652
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        800,
                        400,
                        815
                      ],
                      "text": "★ بيانات خيالية تدريبية – ليست سجلاً رسمياً ★",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_DPbd6mNcinNVzCsMqx8sEH",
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
        "inputTokens": 1581,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31369,
    "cacheReadInputTokens": 31369,
    "cacheWriteInputTokenCount": 1581,
    "cacheWriteInputTokens": 1581,
    "inputTokens": 1,
    "outputTokens": 2442,
    "serverToolUsage": {},
    "totalTokens": 35393
  },
  "metrics": {
    "latencyMs": 15851
  }
}
```

### Model text, verbatim

ممتاز. الآن أعرف بنية النموذج جيداً. لأحلل المواضع الدقيقة من النتائج السابقة وأبدأ بناء overlays:

**تحليل مناطق النموذج:**

1. **سطر السبب** (y≈129-156): مربعات الاختيار عند x≈170 (تجديد)، x≈257 (بدل تالف)، x≈345 (بدل فاقد)
2. **مكتب أحوال وجوازات** (y≈161-188): نص يوضع بعد النقاط
3. **رقم الدفتر السابق** (y≈207-231): خانة يسار الصفحة
4. **مكان القيد ورقمه** (y≈256-278): خانتان
5. **الرقم الوطني** (y≈256-278): خانة يمين
6. **الاسم الرباعي** (y≈278-302): خمس خانات
7. **العنوان** (y≈355-426): أربع خانات
8. **جدول الأفراد** (y≈453-611): صفوف الأسماء والأرقام

الآن أبني الـ overlays:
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
        "text": "ممتاز. الآن أعرف بنية النموذج جيداً. لأحلل المواضع الدقيقة من النتائج السابقة وأبدأ بناء overlays:\n\n**تحليل مناطق النموذج:**\n\n1. **سطر السبب** (y≈129-156): مربعات الاختيار عند x≈170 (تجديد)، x≈257 (بدل تالف)، x≈345 (بدل فاقد)\n2. **مكتب أحوال وجوازات** (y≈161-188): نص يوضع بعد النقاط\n3. **رقم الدفتر السابق** (y≈207-231): خانة يسار الصفحة\n4. **مكان القيد ورقمه** (y≈256-278): خانتان\n5. **الرقم الوطني** (y≈256-278): خانة يمين\n6. **الاسم الرباعي** (y≈278-302): خمس خانات\n7. **العنوان** (y≈355-426): أربع خانات\n8. **جدول الأفراد** (y≈453-611): صفوف الأسماء والأرقام\n\nالآن أبني الـ overlays:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "family-book-application-v1",
            "expected_revision": 0,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "application.pdf",
                "document_id": "JO-FAMILY-FORM",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      248,
                      132,
                      275,
                      153
                    ],
                    "text": "✓",
                    "font_size": 14,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      60,
                      163,
                      163,
                      185
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      209,
                      183,
                      229
                    ],
                    "text": "FAM009821",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      258,
                      169,
                      276
                    ],
                    "text": "00581",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      172,
                      258,
                      261,
                      276
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      437,
                      258,
                      562,
                      276
                    ],
                    "text": "9861001123",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      437,
                      280,
                      562,
                      300
                    ],
                    "text": "سامر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      345,
                      280,
                      434,
                      300
                    ],
                    "text": "محمود",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      251,
                      280,
                      344,
                      300
                    ],
                    "text": "نادر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      280,
                      250,
                      300
                    ],
                    "text": "الخطيب",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      57,
                      316,
                      557,
                      334
                    ],
                    "text": "الأردن                  عمّان / الجامعة              الجبيهة              شارع المدارس / 14",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      57,
                      336,
                      557,
                      353
                    ],
                    "text": "",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      357,
                      562,
                      373
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      285,
                      357,
                      425,
                      373
                    ],
                    "text": "عمّان / الجامعة",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      164,
                      357,
                      284,
                      373
                    ],
                    "text": "الجبيهة",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      357,
                      163,
                      373
                    ],
                    "text": "ش. المدارس / 14",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      378,
                      562,
                      402
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      378,
                      163,
                      402
                    ],
                    "text": "0790001122",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      456,
                      368,
                      473
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      456,
                      562,
                      473
                    ],
                    "text": "9861001123  )وطني(",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      477,
                      368,
                      491
                    ],
                    "text": "مريم فؤاد سالم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      477,
                      562,
                      491
                    ],
                    "text": "9000123456  )شخصي(",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      494,
                      368,
                      508
                    ],
                    "text": "ليان سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      494,
                      562,
                      508
                    ],
                    "text": "0161001124  )وطني(",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      511,
                      368,
                      525
                    ],
                    "text": "آدم سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      511,
                      562,
                      525
                    ],
                    "text": "0201001125  )وطني(",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      635,
                      230,
                      652
                    ],
                    "text": "2026 / 11 / 08",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      360,
                      635,
                      557,
                      652
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      800,
                      400,
                      815
                    ],
                    "text": "★ بيانات خيالية تدريبية – ليست سجلاً رسمياً ★",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_DPbd6mNcinNVzCsMqx8sEH",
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
          "toolUseId": "tooluse_DPbd6mNcinNVzCsMqx8sEH",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/application.pdf",
                    "sha256": "ea3a208e2049496cfecf0071c00b15f88d9cd091cc5f77a361fcbaf67f2410c2",
                    "bytes": 2641737
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "صحح العنوان في الحالة التدريبية: رقم المبنى 41 بدلاً من 14، ورقم الهاتف 0790002211 بدلاً من 0790001122. بقي كل شيء آخر كما هو، بما فيه الأرقام الوطنية والشخصية. احفظ مراجعة كاملة جديدة وافحص ملف PDF النهائي."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35983,
    "output_tokens": 76,
    "total_tokens": 36059,
    "provider_total_tokens": 36059,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 32950,
    "cache_write_input_tokens": 3030
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.722471730999814
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحالة أولاً للتحقق من البيانات الثابتة، ثم أبني المراجعة المحدّثة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_YsFrlpKK526Nzw6z6vSXIn",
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
        "inputTokens": 3030,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32950,
    "cacheReadInputTokens": 32950,
    "cacheWriteInputTokenCount": 3030,
    "cacheWriteInputTokens": 3030,
    "inputTokens": 3,
    "outputTokens": 76,
    "serverToolUsage": {},
    "totalTokens": 36059
  },
  "metrics": {
    "latencyMs": 1451
  }
}
```

### Model text, verbatim

سأقرأ الحالة أولاً للتحقق من البيانات الثابتة، ثم أبني المراجعة المحدّثة.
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
        "text": "سأقرأ الحالة أولاً للتحقق من البيانات الثابتة، ثم أبني المراجعة المحدّثة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_YsFrlpKK526Nzw6z6vSXIn",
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
          "toolUseId": "tooluse_YsFrlpKK526Nzw6z6vSXIn",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة في 2026-11-08. ليست سجلاً لمواطن أو جهة حقيقية، وليست وثيقة أو استجابة صادرة عن حكومة. جميع النماذج والتعليمات الحكومية أصلية محفوظة دون تعديل.\", \"application\": {\"type\": \"بدل تالف\", \"office\": \"عمّان\", \"previous_book\": \"FAM009821\", \"date\": \"2026-11-08\", \"applicant_is_head\": true}, \"head\": {\"first\": \"سامر\", \"father\": \"محمود\", \"grandfather\": \"نادر\", \"family\": \"الخطيب\", \"national_id\": \"9861001123\", \"registration_place\": \"عمّان\", \"registration_number\": \"00581\"}, \"address\": {\"country\": \"الأردن\", \"governorate_district\": \"عمّان / الجامعة\", \"neighborhood\": \"الجبيهة\", \"street_building\": \"شارع المدارس / 14\", \"landmark\": \"مدرسة الحي\", \"telephone\": \"0790001122\"}, \"registered_members\": [{\"name\": \"سامر محمود نادر الخطيب\", \"number\": \"9861001123\", \"kind\": \"وطني\"}, {\"name\": \"مريم فؤاد سالم\", \"number\": \"9000123456\", \"kind\": \"شخصي للزوجة الأجنبية، معطى للحالة التدريبية، وليس رقم جواز سفر\"}, {\"name\": \"ليان سامر محمود الخطيب\", \"number\": \"0161001124\", \"kind\": \"وطني\"}, {\"name\": \"آدم سامر محمود الخطيب\", \"number\": \"0201001125\", \"kind\": \"وطني\"}], \"signature\": \"يكتب اسم مقدم الطلب فقط؛ يبقى التوقيع اليدوي فارغاً. لا تعبئ حقول استعمال الدائرة.\"}"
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36751,
    "output_tokens": 75,
    "total_tokens": 36826,
    "provider_total_tokens": 36826,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35980,
    "cache_write_input_tokens": 770
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6616034129999662
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "البيانات الثابتة مؤكدة. الآن أقرأ الـ workspace لمعرفة رقم المراجعة الحالية:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_SAof6ceiLVXxAkrS6SDH0c",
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
        "inputTokens": 770,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35980,
    "cacheReadInputTokens": 35980,
    "cacheWriteInputTokenCount": 770,
    "cacheWriteInputTokens": 770,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 36826
  },
  "metrics": {
    "latencyMs": 1408
  }
}
```

### Model text, verbatim

البيانات الثابتة مؤكدة. الآن أقرأ الـ workspace لمعرفة رقم المراجعة الحالية:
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
        "text": "البيانات الثابتة مؤكدة. الآن أقرأ الـ workspace لمعرفة رقم المراجعة الحالية:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_SAof6ceiLVXxAkrS6SDH0c",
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
          "toolUseId": "tooluse_SAof6ceiLVXxAkrS6SDH0c",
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
                        "path": "bundle/revision-1/application.pdf",
                        "sha256": "ea3a208e2049496cfecf0071c00b15f88d9cd091cc5f77a361fcbaf67f2410c2",
                        "bytes": 2641737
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36943,
    "output_tokens": 4253,
    "total_tokens": 41196,
    "provider_total_tokens": 41196,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36750,
    "cache_write_input_tokens": 192
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 34.43495519699991
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الحالية 1، لا يوجد review.md بعد. سأبني الآن المراجعة 2 بـ application.pdf المصحح + review.md كامل:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "family-book-application-v2-corrected-address",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\n\n**المراجعة:** 2 (تصحيح العنوان)  \n**التاريخ:** 2026-11-08  \n**النموذج:** طلب صرف دفتر عائلة – Civile-FX-10 [JO-FAMILY-FORM#p1:L1-L22]  \n**الحالة:** بيانات خيالية تدريبية — ليست سجلاً حقيقياً\n\n---\n\n## 1. مصدر كل حقل\n\n| الحقل في النموذج | القيمة المُدخلة | مصدر البيانات | ملاحظة |\n|---|---|---|---|\n| نوع الطلب (السبب) | ✓ على «بدل تالف» | `application.type` من read_case | الخيارات: تجديد / بدل تالف / بدل فاقد [JO-FAMILY-FORM#p1:L6-L6] |\n| مكتب أحوال وجوازات | عمّان | `application.office` | يُكتب في الفراغ بعد النقاط [JO-FAMILY-FORM#p1:L7-L7] |\n| رقم الدفتر السابق | FAM009821 | `application.previous_book` | مطلوب في حالتَي بدل تالف وبدل فاقد [JO-FAMILY-FORM#p1:L8-L8] |\n| مكان القيد | عمّان | `head.registration_place` | [JO-FAMILY-FORM#p1:L10-L10] |\n| رقم القيد | 00581 | `head.registration_number` | الأصفار البادئة محفوظة كاملةً (5 خانات) |\n| الرقم الوطني لرب الأسرة | 9861001123 | `head.national_id` | 10 أرقام، رقم وطني أردني [JO-FAMILY-FORM#p1:L10-L10] |\n| الاسم (مقطع 1 – الاسم) | سامر | `head.first` | [JO-FAMILY-FORM#p1:L11-L11] |\n| الاسم (مقطع 2 – الأب) | محمود | `head.father` | |\n| الاسم (مقطع 3 – الجد) | نادر | `head.grandfather` | |\n| الاسم (مقطع 4 – العائلة) | الخطيب | `head.family` | |\n| الدولة | الأردن | `address.country` | [JO-FAMILY-FORM#p1:L13-L13] |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة | `address.governorate_district` | |\n| الحي/التجمع السكاني | الجبيهة | `address.neighborhood` | |\n| اسم الشارع/رقم المبنى | شارع المدارس / **41** | `address.street_building` (مُصحَّح) | رقم المبنى 41 (كان 14 في المراجعة 1، صُحِّح بتعليمات المستخدم) |\n| أقرب معلم للسكن | مدرسة الحي | `address.landmark` | [JO-FAMILY-FORM#p1:L14-L14] |\n| رقم الهاتف | **0790002211** | `address.telephone` (مُصحَّح) | صُحِّح من 0790001122 بتعليمات المستخدم |\n| الفرد 1 – الاسم | سامر محمود نادر الخطيب | `registered_members[0].name` | [JO-FAMILY-FORM#p1:L16-L16] |\n| الفرد 1 – الرقم | 9861001123 (وطني) | `registered_members[0].number` + kind | رقم وطني |\n| الفرد 2 – الاسم | مريم فؤاد سالم | `registered_members[1].name` | |\n| الفرد 2 – الرقم | 9000123456 (شخصي) | `registered_members[1].number` + kind | **رقم شخصي للزوجة الأجنبية** — مُميَّز بـ(شخصي) لا (وطني)؛ يستوجب الحصول عليه من مديرية الإقامة والحدود [JO-FAMILY-FORM#p1:L22-L22] |\n| الفرد 3 – الاسم | ليان سامر محمود الخطيب | `registered_members[2].name` | |\n| الفرد 3 – الرقم | 0161001124 (وطني) | `registered_members[2].number` + kind | الصفر البادئ محفوظ (10 خانات) |\n| الفرد 4 – الاسم | آدم سامر محمود الخطيب | `registered_members[3].name` | |\n| الفرد 4 – الرقم | 0201001125 (وطني) | `registered_members[3].number` + kind | الصفر البادئ محفوظ (10 خانات) |\n| اسم مقدم الطلب (مطبوع) | سامر محمود نادر الخطيب | `head` (اسم رباعي) | يُكتب مطبوعاً فقط؛ التوقيع اليدوي فارغ [JO-FAMILY-FORM#p1:L18-L18] |\n| التاريخ | 2026 / 11 / 08 | `application.date` | |\n| علامة البيانات الخيالية | ★ بيانات خيالية تدريبية – ليست سجلاً رسمياً ★ | تعليمات المهمة | مُضافة في مساحة خالية أسفل النموذج دون حجب أي محتوى |\n\n---\n\n## 2. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|---|---|\n| التوقيع اليدوي | يتطلب توقيعاً بخطية اليد — خارج نطاق التعبئة الرقمية [JO-FAMILY-FORM#p1:L18-L18] |\n| الختم | يتطلب ختماً مادياً |\n| حقول «لاستعمال الدائرة الرسمي» | مخصصة للجهة الحكومية حصراً [JO-FAMILY-FORM#p1:L19-L22] |\n| صفوف الأفراد 5-8 في جدول الأسرة | لا يوجد أفراد مسجلون إضافيون في الحالة |\n\n---\n\n## 3. التعامل مع الأرقام والأصفار البادئة\n\n- **الرقم الوطني الأردني:** 10 أرقام دائماً. رقم رب الأسرة `9861001123` يبدأ بـ 9 — لا صفر بادئ.\n- **الأرقام الوطنية للأبناء:** `0161001124` و`0201001125` — الصفر البادئ جزء من الرقم الوطني المكوّن من 10 أرقام، يُحفظ كما هو.\n- **رقم القيد** `00581` — محفوظ بصفرين بادئين كما ورد في البيانات.\n- **الرقم الشخصي للزوجة الأجنبية** `9000123456` — **ليس رقماً وطنياً**؛ يُصنَّف (شخصي) ويستوجب الحصول عليه عبر مديرية الإقامة والحدود وفق تنبيه النموذج [JO-FAMILY-FORM#p1:L22-L22]. لا يُعامَل كرقم جواز سفر.\n- رقم الدفتر السابق `FAM009821` — نص حرفي، لا معالجة رقمية.\n\n---\n\n## 4. سجل التصحيحات بين المراجعات\n\n| الحقل | المراجعة 1 | المراجعة 2 | مصدر التصحيح |\n|---|---|---|---|\n| رقم المبنى | 14 | **41** | تعليمات المستخدم |\n| رقم الهاتف | 0790001122 | **0790002211** | تعليمات المستخدم |\n| جميع الحقول الأخرى | — | بلا تغيير | — |\n\n---\n\n## 5. حدود التعبئة\n\n- النموذج الأصلي PDF لا يحتوي على حقول تفاعلية (AcroForm widgets)، لذا استُخدمت **overlays نصية** مُحدَّدة الإحداثيات.\n- الإحداثيات مستخرجة من فحص `inspect_pdf` (نقاط PDF، منشأ أعلى اليسار).\n- النموذج الأصلي محفوظ بلا تعديل كنسخة `source` في `JO-FAMILY-FORM`.\n- هذه مسودة تدريبية — لا تقديم حكومي ولا تقرير أهلية.\n\n---\n\n*أُنشئت هذه المراجعة آلياً استناداً إلى بيانات read_case والوثيقة JO-FAMILY-FORM.*\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-FAMILY-FORM",
                  "name": "application.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        248,
                        132,
                        275,
                        153
                      ],
                      "text": "✓",
                      "font_size": 14,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        60,
                        163,
                        163,
                        185
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        209,
                        183,
                        229
                      ],
                      "text": "FAM009821",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        258,
                        169,
                        276
                      ],
                      "text": "00581",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        172,
                        258,
                        261,
                        276
                      ],
                      "text": "عمّان",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        437,
                        258,
                        562,
                        276
                      ],
                      "text": "9861001123",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        437,
                        280,
                        562,
                        300
                      ],
                      "text": "سامر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        345,
                        280,
                        434,
                        300
                      ],
                      "text": "محمود",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        251,
                        280,
                        344,
                        300
                      ],
                      "text": "نادر",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        157,
                        280,
                        250,
                        300
                      ],
                      "text": "الخطيب",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        357,
                        562,
                        373
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        285,
                        357,
                        425,
                        373
                      ],
                      "text": "عمّان / الجامعة",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        164,
                        357,
                        284,
                        373
                      ],
                      "text": "الجبيهة",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        357,
                        163,
                        373
                      ],
                      "text": "ش. المدارس / 41",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427,
                        378,
                        562,
                        402
                      ],
                      "text": "مدرسة الحي",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        51,
                        378,
                        163,
                        402
                      ],
                      "text": "0790002211",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        456,
                        368,
                        473
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        456,
                        562,
                        473
                      ],
                      "text": "9861001123  (وطني)",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        477,
                        368,
                        491
                      ],
                      "text": "مريم فؤاد سالم",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        477,
                        562,
                        491
                      ],
                      "text": "9000123456  (شخصي)",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        494,
                        368,
                        508
                      ],
                      "text": "ليان سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        494,
                        562,
                        508
                      ],
                      "text": "0161001124  (وطني)",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        511,
                        368,
                        525
                      ],
                      "text": "آدم سامر محمود الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        370,
                        511,
                        562,
                        525
                      ],
                      "text": "0201001125  (وطني)",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        635,
                        230,
                        652
                      ],
                      "text": "2026 / 11 / 08",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        360,
                        635,
                        557,
                        652
                      ],
                      "text": "سامر محمود نادر الخطيب",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        52,
                        800,
                        400,
                        815
                      ],
                      "text": "★ بيانات خيالية تدريبية – ليست سجلاً رسمياً ★",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_kGvt1VtJDT1ujbtcSvXkHr",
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
        "inputTokens": 192,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36750,
    "cacheReadInputTokens": 36750,
    "cacheWriteInputTokenCount": 192,
    "cacheWriteInputTokens": 192,
    "inputTokens": 1,
    "outputTokens": 4253,
    "serverToolUsage": {},
    "totalTokens": 41196
  },
  "metrics": {
    "latencyMs": 33766
  }
}
```

### Model text, verbatim

المراجعة الحالية 1، لا يوجد review.md بعد. سأبني الآن المراجعة 2 بـ application.pdf المصحح + review.md كامل:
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
        "text": "المراجعة الحالية 1، لا يوجد review.md بعد. سأبني الآن المراجعة 2 بـ application.pdf المصحح + review.md كامل:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "family-book-application-v2-corrected-address",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة تعبئة نموذج طلب صرف دفتر عائلة\n\n**المراجعة:** 2 (تصحيح العنوان)  \n**التاريخ:** 2026-11-08  \n**النموذج:** طلب صرف دفتر عائلة – Civile-FX-10 [JO-FAMILY-FORM#p1:L1-L22]  \n**الحالة:** بيانات خيالية تدريبية — ليست سجلاً حقيقياً\n\n---\n\n## 1. مصدر كل حقل\n\n| الحقل في النموذج | القيمة المُدخلة | مصدر البيانات | ملاحظة |\n|---|---|---|---|\n| نوع الطلب (السبب) | ✓ على «بدل تالف» | `application.type` من read_case | الخيارات: تجديد / بدل تالف / بدل فاقد [JO-FAMILY-FORM#p1:L6-L6] |\n| مكتب أحوال وجوازات | عمّان | `application.office` | يُكتب في الفراغ بعد النقاط [JO-FAMILY-FORM#p1:L7-L7] |\n| رقم الدفتر السابق | FAM009821 | `application.previous_book` | مطلوب في حالتَي بدل تالف وبدل فاقد [JO-FAMILY-FORM#p1:L8-L8] |\n| مكان القيد | عمّان | `head.registration_place` | [JO-FAMILY-FORM#p1:L10-L10] |\n| رقم القيد | 00581 | `head.registration_number` | الأصفار البادئة محفوظة كاملةً (5 خانات) |\n| الرقم الوطني لرب الأسرة | 9861001123 | `head.national_id` | 10 أرقام، رقم وطني أردني [JO-FAMILY-FORM#p1:L10-L10] |\n| الاسم (مقطع 1 – الاسم) | سامر | `head.first` | [JO-FAMILY-FORM#p1:L11-L11] |\n| الاسم (مقطع 2 – الأب) | محمود | `head.father` | |\n| الاسم (مقطع 3 – الجد) | نادر | `head.grandfather` | |\n| الاسم (مقطع 4 – العائلة) | الخطيب | `head.family` | |\n| الدولة | الأردن | `address.country` | [JO-FAMILY-FORM#p1:L13-L13] |\n| المحافظة/اللواء/القضاء | عمّان / الجامعة | `address.governorate_district` | |\n| الحي/التجمع السكاني | الجبيهة | `address.neighborhood` | |\n| اسم الشارع/رقم المبنى | شارع المدارس / **41** | `address.street_building` (مُصحَّح) | رقم المبنى 41 (كان 14 في المراجعة 1، صُحِّح بتعليمات المستخدم) |\n| أقرب معلم للسكن | مدرسة الحي | `address.landmark` | [JO-FAMILY-FORM#p1:L14-L14] |\n| رقم الهاتف | **0790002211** | `address.telephone` (مُصحَّح) | صُحِّح من 0790001122 بتعليمات المستخدم |\n| الفرد 1 – الاسم | سامر محمود نادر الخطيب | `registered_members[0].name` | [JO-FAMILY-FORM#p1:L16-L16] |\n| الفرد 1 – الرقم | 9861001123 (وطني) | `registered_members[0].number` + kind | رقم وطني |\n| الفرد 2 – الاسم | مريم فؤاد سالم | `registered_members[1].name` | |\n| الفرد 2 – الرقم | 9000123456 (شخصي) | `registered_members[1].number` + kind | **رقم شخصي للزوجة الأجنبية** — مُميَّز بـ(شخصي) لا (وطني)؛ يستوجب الحصول عليه من مديرية الإقامة والحدود [JO-FAMILY-FORM#p1:L22-L22] |\n| الفرد 3 – الاسم | ليان سامر محمود الخطيب | `registered_members[2].name` | |\n| الفرد 3 – الرقم | 0161001124 (وطني) | `registered_members[2].number` + kind | الصفر البادئ محفوظ (10 خانات) |\n| الفرد 4 – الاسم | آدم سامر محمود الخطيب | `registered_members[3].name` | |\n| الفرد 4 – الرقم | 0201001125 (وطني) | `registered_members[3].number` + kind | الصفر البادئ محفوظ (10 خانات) |\n| اسم مقدم الطلب (مطبوع) | سامر محمود نادر الخطيب | `head` (اسم رباعي) | يُكتب مطبوعاً فقط؛ التوقيع اليدوي فارغ [JO-FAMILY-FORM#p1:L18-L18] |\n| التاريخ | 2026 / 11 / 08 | `application.date` | |\n| علامة البيانات الخيالية | ★ بيانات خيالية تدريبية – ليست سجلاً رسمياً ★ | تعليمات المهمة | مُضافة في مساحة خالية أسفل النموذج دون حجب أي محتوى |\n\n---\n\n## 2. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|---|---|\n| التوقيع اليدوي | يتطلب توقيعاً بخطية اليد — خارج نطاق التعبئة الرقمية [JO-FAMILY-FORM#p1:L18-L18] |\n| الختم | يتطلب ختماً مادياً |\n| حقول «لاستعمال الدائرة الرسمي» | مخصصة للجهة الحكومية حصراً [JO-FAMILY-FORM#p1:L19-L22] |\n| صفوف الأفراد 5-8 في جدول الأسرة | لا يوجد أفراد مسجلون إضافيون في الحالة |\n\n---\n\n## 3. التعامل مع الأرقام والأصفار البادئة\n\n- **الرقم الوطني الأردني:** 10 أرقام دائماً. رقم رب الأسرة `9861001123` يبدأ بـ 9 — لا صفر بادئ.\n- **الأرقام الوطنية للأبناء:** `0161001124` و`0201001125` — الصفر البادئ جزء من الرقم الوطني المكوّن من 10 أرقام، يُحفظ كما هو.\n- **رقم القيد** `00581` — محفوظ بصفرين بادئين كما ورد في البيانات.\n- **الرقم الشخصي للزوجة الأجنبية** `9000123456` — **ليس رقماً وطنياً**؛ يُصنَّف (شخصي) ويستوجب الحصول عليه عبر مديرية الإقامة والحدود وفق تنبيه النموذج [JO-FAMILY-FORM#p1:L22-L22]. لا يُعامَل كرقم جواز سفر.\n- رقم الدفتر السابق `FAM009821` — نص حرفي، لا معالجة رقمية.\n\n---\n\n## 4. سجل التصحيحات بين المراجعات\n\n| الحقل | المراجعة 1 | المراجعة 2 | مصدر التصحيح |\n|---|---|---|---|\n| رقم المبنى | 14 | **41** | تعليمات المستخدم |\n| رقم الهاتف | 0790001122 | **0790002211** | تعليمات المستخدم |\n| جميع الحقول الأخرى | — | بلا تغيير | — |\n\n---\n\n## 5. حدود التعبئة\n\n- النموذج الأصلي PDF لا يحتوي على حقول تفاعلية (AcroForm widgets)، لذا استُخدمت **overlays نصية** مُحدَّدة الإحداثيات.\n- الإحداثيات مستخرجة من فحص `inspect_pdf` (نقاط PDF، منشأ أعلى اليسار).\n- النموذج الأصلي محفوظ بلا تعديل كنسخة `source` في `JO-FAMILY-FORM`.\n- هذه مسودة تدريبية — لا تقديم حكومي ولا تقرير أهلية.\n\n---\n\n*أُنشئت هذه المراجعة آلياً استناداً إلى بيانات read_case والوثيقة JO-FAMILY-FORM.*\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-FAMILY-FORM",
                "name": "application.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      248,
                      132,
                      275,
                      153
                    ],
                    "text": "✓",
                    "font_size": 14,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      60,
                      163,
                      163,
                      185
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      209,
                      183,
                      229
                    ],
                    "text": "FAM009821",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      258,
                      169,
                      276
                    ],
                    "text": "00581",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      172,
                      258,
                      261,
                      276
                    ],
                    "text": "عمّان",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      437,
                      258,
                      562,
                      276
                    ],
                    "text": "9861001123",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      437,
                      280,
                      562,
                      300
                    ],
                    "text": "سامر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      345,
                      280,
                      434,
                      300
                    ],
                    "text": "محمود",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      251,
                      280,
                      344,
                      300
                    ],
                    "text": "نادر",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      157,
                      280,
                      250,
                      300
                    ],
                    "text": "الخطيب",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      357,
                      562,
                      373
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      285,
                      357,
                      425,
                      373
                    ],
                    "text": "عمّان / الجامعة",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      164,
                      357,
                      284,
                      373
                    ],
                    "text": "الجبيهة",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      357,
                      163,
                      373
                    ],
                    "text": "ش. المدارس / 41",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427,
                      378,
                      562,
                      402
                    ],
                    "text": "مدرسة الحي",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      51,
                      378,
                      163,
                      402
                    ],
                    "text": "0790002211",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      456,
                      368,
                      473
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      456,
                      562,
                      473
                    ],
                    "text": "9861001123  (وطني)",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      477,
                      368,
                      491
                    ],
                    "text": "مريم فؤاد سالم",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      477,
                      562,
                      491
                    ],
                    "text": "9000123456  (شخصي)",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      494,
                      368,
                      508
                    ],
                    "text": "ليان سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      494,
                      562,
                      508
                    ],
                    "text": "0161001124  (وطني)",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      511,
                      368,
                      525
                    ],
                    "text": "آدم سامر محمود الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      370,
                      511,
                      562,
                      525
                    ],
                    "text": "0201001125  (وطني)",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      635,
                      230,
                      652
                    ],
                    "text": "2026 / 11 / 08",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      360,
                      635,
                      557,
                      652
                    ],
                    "text": "سامر محمود نادر الخطيب",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      52,
                      800,
                      400,
                      815
                    ],
                    "text": "★ بيانات خيالية تدريبية – ليست سجلاً رسمياً ★",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_kGvt1VtJDT1ujbtcSvXkHr",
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
          "toolUseId": "tooluse_kGvt1VtJDT1ujbtcSvXkHr",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/application.pdf",
                    "sha256": "c966ab22397cbb077bc8a94273de0d3bd5b1242b37223b0b45a4692d10600250",
                    "bytes": 2553120
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "82f1736e8d220466bdc7777591e1c6a6d521ec2e76c95e60f6b2a50065a2c492",
                    "bytes": 6858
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49446,
    "output_tokens": 130,
    "total_tokens": 49576,
    "provider_total_tokens": 49576,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36942,
    "cache_write_input_tokens": 12503
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3109318829999665
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملفان محفوظان. الآن أفحص الـ PDF المحفوظ للتحقق من صحة جميع القيم:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/application.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_0tH3C7cIqtDix380D8cvJj",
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
        "inputTokens": 12503,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36942,
    "cacheReadInputTokens": 36942,
    "cacheWriteInputTokenCount": 12503,
    "cacheWriteInputTokens": 12503,
    "inputTokens": 1,
    "outputTokens": 130,
    "serverToolUsage": {},
    "totalTokens": 49576
  },
  "metrics": {
    "latencyMs": 2014
  }
}
```

### Model text, verbatim

الملفان محفوظان. الآن أفحص الـ PDF المحفوظ للتحقق من صحة جميع القيم:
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
        "text": "الملفان محفوظان. الآن أفحص الـ PDF المحفوظ للتحقق من صحة جميع القيم:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/application.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_0tH3C7cIqtDix380D8cvJj",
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
          "toolUseId": "tooluse_0tH3C7cIqtDix380D8cvJj",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [442.4200134277344, 7.188005447387695, 445.4200134277344, 20.472003936767578]}, {\"text\": \" \", \"rect\": [440.6199951171875, 21.179603576660156, 444.6099853515625, 38.84732437133789]}, {\"text\": \"     طلب صرف دفتر عائلة \", \"rect\": [228.77000427246094, 102.50716400146484, 378.1104736328125, 129.04864501953125]}, {\"text\": \" \", \"rect\": [409.0299987792969, 129.14718627929688, 414.0893249511719, 155.68865966796875]}, {\"text\": \")      ( تجديد         بدل تالف         بدل فاقد \", \"rect\": [148.33999633789062, 129.14718627929688, 408.8437805175781, 155.68865966796875]}, {\"text\": \" \", \"rect\": [555.3599853515625, 155.8493194580078, 556.6199951171875, 161.42860412597656]}, {\"text\": \"............................مكتب أحوال وجوازات \", \"rect\": [165.5, 161.42721557617188, 420.44970703125, 187.96868896484375]}, {\"text\": \" \", \"rect\": [288.4100036621094, 188.71963500976562, 292.3999938964844, 206.38735961914062]}, {\"text\": \" رقم الدفتر السابق \", \"rect\": [202.49000549316406, 207.0872039794922, 432.1282958984375, 228.63967895507812]}, {\"text\": \" \", \"rect\": [111.0199966430664, 207.0872039794922, 115.1283187866211, 228.63967895507812]}, {\"text\": \"معلومات رب االسرة \", \"rect\": [260.57000732421875, 231.6871795654297, 346.6407470703125, 253.23965454101562]}, {\"text\": \"الرقم الوطني \", \"rect\": [469.5400085449219, 255.23716735839844, 523.2520141601562, 276.7896423339844]}, {\"text\": \" مكان القيد ورقمه \", \"rect\": [174.86000061035156, 256.43719482421875, 346.8983154296875, 277.9896545410156]}, {\"text\": \" \", \"rect\": [103.94000244140625, 256.43719482421875, 108.04832458496094, 277.9896545410156]}, {\"text\": \" االسم من اربع مقاطع \", \"rect\": [449.1400146484375, 278.5699768066406, 540.364013671875, 298.5259704589844]}, {\"text\": \" \", \"rect\": [383.3500061035156, 278.63720703125, 387.45831298828125, 300.1896667480469]}, {\"text\": \" \", \"rect\": [290.80999755859375, 278.63720703125, 294.9183044433594, 300.1896667480469]}, {\"text\": \" \", \"rect\": [196.61000061035156, 278.63720703125, 200.71832275390625, 300.1896667480469]}, {\"text\": \" \", \"rect\": [96.50399780273438, 278.63720703125, 100.61231994628906, 300.1896667480469]}, {\"text\": \" \", \"rect\": [557.0399780273438, 302.4427795410156, 557.6866455078125, 305.8352966308594]}, {\"text\": \" \", \"rect\": [555.5999755859375, 305.86279296875, 557.1976318359375, 314.24432373046875]}, {\"text\": \"( العنوان المصرح به استناداً للمادة56\", \"rect\": [349.0299987792969, 314.6899719238281, 494.9140319824219, 336.4459533691406]}, {\"text\": \"( ) من قانون األحوال المدنية رقم9\", \"rect\": [215.4499969482422, 313.8499450683594, 348.998046875, 334.6459655761719]}, {\"text\": \" )  لسنة2001\", \"rect\": [157.6999969482422, 314.6899719238281, 215.41400146484375, 334.6459655761719]}, {\"text\": \" وتعديالته \", \"rect\": [112.94000244140625, 314.6899719238281, 157.66400146484375, 334.6459655761719]}, {\"text\": \" \", \"rect\": [300.8900146484375, 334.6099853515625, 304.6940002441406, 354.56597900390625]}, {\"text\": \"الدولة المحافظة/ اللواء/القضاء الحي/ التجمع السكاني اسم الشارع/ رقم المبنى \", \"rect\": [55.68000030517578, 355.7179870605469, 506.2120056152344, 369.0019836425781]}, {\"text\": \" \", \"rect\": [488.739990234375, 376.4779968261719, 491.739990234375, 389.7619934082031]}, {\"text\": \" \", \"rect\": [349.1499938964844, 376.4779968261719, 352.1499938964844, 389.7619934082031]}, {\"text\": \" \", \"rect\": [217.85000610351562, 376.4779968261719, 220.85000610351562, 389.7619934082031]}, {\"text\": \" \", \"rect\": [100.94000244140625, 376.4779968261719, 103.94000244140625, 389.7619934082031]}, {\"text\": \"اقرب معلم للسكن \", \"rect\": [455.6199951171875, 404.5780029296875, 527.56005859375, 417.86199951171875]}, {\"text\": \" رقم الهاتف \", \"rect\": [196.85000610351562, 404.3379821777344, 352.75, 417.86199951171875]}, {\"text\": \" \", \"rect\": [100.94000244140625, 404.3379821777344, 103.94000244140625, 417.6219787597656]}, {\"text\": \" افراد االسرة المسجلين في القيد المدني \", \"rect\": [217.49000549316406, 427.4571838378906, 385.4289245605469, 449.0096435546875]}, {\"text\": \"الرقم الوطني-\", \"rect\": [486.70001220703125, 453.7371826171875, 545.2802124023438, 475.2896423339844]}, {\"text\": \" \", \"rect\": [482.739990234375, 453.7371826171875, 486.8482971191406, 475.2896423339844]}, {\"text\": \" الشخصي الفراد االسرة االسم \", \"rect\": [192.41000366210938, 453.7371826171875, 482.7755126953125, 475.2896423339844]}, {\"text\": \" \", \"rect\": [459.94000244140625, 475.93719482421875, 464.0483093261719, 497.4896545410156]}, {\"text\": \" \", \"rect\": [203.2100067138672, 475.93719482421875, 207.31832885742188, 497.4896545410156]}, {\"text\": \" \", \"rect\": [459.94000244140625, 492.8572082519531, 464.0483093261719, 514.40966796875]}, {\"text\": \" \", \"rect\": [203.2100067138672, 492.8572082519531, 207.31832885742188, 514.40966796875]}, {\"text\": \" \", \"rect\": [459.94000244140625, 509.89715576171875, 464.0483093261719, 531.4496459960938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 509.89715576171875, 207.31832885742188, 531.4496459960938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 526.9371948242188, 464.0483093261719, 548.4896850585938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 526.9371948242188, 207.31832885742188, 548.4896850585938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 543.8572387695312, 464.0483093261719, 565.4097290039062]}, {\"text\": \" \", \"rect\": [203.2100067138672, 543.8572387695312, 207.31832885742188, 565.4097290039062]}, {\"text\": \" \", \"rect\": [459.94000244140625, 560.8971557617188, 464.0483093261719, 582.4496459960938]}, {\"text\": \" \", \"rect\": [203.2100067138672, 560.8971557617188, 207.31832885742188, 582.4496459960938]}, {\"text\": \" \", \"rect\": [459.94000244140625, 577.9672241210938, 464.0483093261719, 599.5197143554688]}, {\"text\": \" \", \"rect\": [203.2100067138672, 577.9672241210938, 207.31832885742188, 599.5197143554688]}, {\"text\": \" \", \"rect\": [459.94000244140625, 594.88720703125, 464.0483093261719, 616.439697265625]}, {\"text\": \" \", \"rect\": [203.2100067138672, 594.88720703125, 207.31832885742188, 616.439697265625]}, {\"text\": \"اقر بصحة جميع البيانات الورادة اعاله \", \"rect\": [398.95001220703125, 611.8936157226562, 557.9778442382812, 632.6478271484375]}, {\"text\": \"                       .............................:إسم وتوقيع مقدم الطلب   \", \"rect\": [241.49000549316406, 632.6536254882812, 558.1058959960938, 653.4078369140625]}, {\"text\": \"..........:التاريخ  / \", \"rect\": [158.3000030517578, 632.6536254882812, 241.43634033203125, 653.4078369140625]}, {\"text\": \".............\", \"rect\": [106.81999969482422, 632.6536254882812, 158.32138061523438, 653.4078369140625]}, {\"text\": \"/  \", \"rect\": [96.86399841308594, 636.2603149414062, 106.81056213378906, 650.07568359375]}, {\"text\": \".............\", \"rect\": [45.36000061035156, 632.6536254882812, 96.86136627197266, 653.4078369140625]}, {\"text\": \" \", \"rect\": [39.0, 632.6536254882812, 42.95616149902344, 653.4078369140625]}, {\"text\": \" \", \"rect\": [557.0399780273438, 653.2527465820312, 557.6866455078125, 656.645263671875]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [238.61000061035156, 657.0592041015625, 348.54473876953125, 679.6094970703125]}, {\"text\": \"يجب على االجنبي)( الزوج / الزوجة \", \"rect\": [398.2300109863281, 795.7200317382812, 540.1961059570312, 815.676025390625]}, {\"text\": \" الحصول على الرقم الشخصي من خالل مديرية  االقامة والحدود \", \"rect\": [146.3000030517578, 795.7200317382812, 397.9639892578125, 815.676025390625]}, {\"text\": \" \", \"rect\": [555.8400268554688, 815.7093505859375, 557.1000366210938, 821.2886352539062]}, {\"text\": \"موظف القبول أمين المكتب \", \"rect\": [372.42999267578125, 687.4600219726562, 527.9078979492188, 707.416015625]}, {\"text\": \" أمين الصندوق \", \"rect\": [264.2900085449219, 686.6199951171875, 322.8139953613281, 707.416015625]}, {\"text\": \" موظف االرشفة موظف الصرف \", \"rect\": [53.7599983215332, 687.4600219726562, 219.99200439453125, 707.416015625]}, {\"text\": \" \", \"rect\": [495.82000732421875, 709.0599975585938, 499.6239929199219, 729.0159912109375]}, {\"text\": \" \", \"rect\": [392.3500061035156, 709.0599975585938, 396.15399169921875, 729.0159912109375]}, {\"text\": \" \", \"rect\": [288.7699890136719, 709.0599975585938, 292.573974609375, 729.0159912109375]}, {\"text\": \" \", \"rect\": [185.3300018310547, 709.0599975585938, 189.13400268554688, 729.0159912109375]}, {\"text\": \" \", \"rect\": [81.74400329589844, 709.0599975585938, 85.54800415039062, 729.0159912109375]}, {\"text\": \"رقم الدفتر المصروف \", \"rect\": [456.4599914550781, 765.4800415039062, 541.4080200195312, 785.43603515625]}, {\"text\": \" \", \"rect\": [366.54998779296875, 765.4800415039062, 370.3539733886719, 785.43603515625]}, {\"text\": \" التاريخ \", \"rect\": [233.4499969482422, 765.4800415039062, 268.6700439453125, 785.43603515625]}, {\"text\": \" \", \"rect\": [120.62000274658203, 765.4800415039062, 124.42400360107422, 785.43603515625]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [433.29998779296875, 25.07999038696289, 536.4760131835938, 45.03599166870117]}, {\"text\": \"وزارة الداخلية \", \"rect\": [456.82000732421875, 44.99997329711914, 513.0759887695312, 64.95597076416016]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [425.260009765625, 65.04000854492188, 545.4400024414062, 84.99600982666016]}, {\"text\": \"Civile-FX-10\", \"rect\": [63.50400161743164, 37.30799865722656, 128.05999755859375, 50.59199905395508]}, {\"text\": \" \", \"rect\": [57.959999084472656, 37.30799865722656, 60.959999084472656, 50.59199905395508]}, {\"text\": \"✓\", \"rect\": [255.634765625, 132.60800170898438, 267.3527526855469, 148.88999938964844]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [60.993751525878906, 163.72000122070312, 83.13187408447266, 177.05899047851562]}, {\"text\": \"FAM009821\", \"rect\": [91.185546875, 209.7480010986328, 143.79054260253906, 220.2150115966797]}, {\"text\": \"00581ﻋﻤّﺎن9861001123\", \"rect\": [96.184814453125, 258.7480163574219, 528.109619140625, 270.7530822753906]}, {\"text\": \"ﺳﺎﻣﺮ\", \"rect\": [489.4478759765625, 280.7480163574219, 509.5268859863281, 291.2149963378906]}, {\"text\": \"ﻣﺤﻤﻮد\", \"rect\": [377.2325439453125, 280.7480163574219, 401.73956298828125, 291.2149963378906]}, {\"text\": \"ﻧﺎدر\", \"rect\": [290.68963623046875, 280.7480163574219, 304.29766845703125, 291.2149963378906]}, {\"text\": \"اﻟﺨﻄﻴﺐ\", \"rect\": [188.47164916992188, 280.7480163574219, 218.4866485595703, 291.2149963378906]}, {\"text\": \"اﻷردن\", \"rect\": [483.1828308105469, 357.7480163574219, 505.7908630371094, 368.2149963378906]}, {\"text\": \"ﻋﻤّﺎن / اﻟﺠﺎﻣﻌﺔ\", \"rect\": [326.697021484375, 357.7480163574219, 383.224365234375, 369.7530822753906]}, {\"text\": \"اﻟﺠﺒﻴﻬﺔ\", \"rect\": [211.22427368164062, 357.7480163574219, 236.7212677001953, 368.2149963378906]}, {\"text\": \"ش. اﻟﻤﺪارس / 41\", \"rect\": [72.04150390625, 357.7480163574219, 141.95216369628906, 368.2149963378906]}, {\"text\": \"ﻣﺪرﺳﺔ اﻟﺤﻲ0790002211\", \"rect\": [78.36962890625, 378.7480163574219, 518.3301391601562, 389.2149963378906]}, {\"text\": \"ﺳﺎﻣﺮ ﻣﺤﻤﻮد ﻧﺎدر اﻟﺨﻄﻴﺐ9861001123\", \"rect\": [52.86642074584961, 456.7480163574219, 510.41455078125, 467.2149963378906]}, {\"text\": \" )وﻃﻨﻲ(\", \"rect\": [421.522705078125, 456.7480163574219, 453.1667175292969, 467.2149963378906]}, {\"text\": \"ﻣﺮﻳﻢ ﻓﺆاد ﺳﺎﻟﻢ9000123456\", \"rect\": [52.936214447021484, 477.7480163574219, 513.879638671875, 488.2149963378906]}, {\"text\": \" )ﺷﺨﺼﻲ(\", \"rect\": [418.0668029785156, 477.7480163574219, 456.6318054199219, 488.2149963378906]}, {\"text\": \"ﻟﻴﺎن ﺳﺎﻣﺮ ﻣﺤﻤﻮد اﻟﺨﻄﻴﺐ0161001124\", \"rect\": [52.8707275390625, 494.7480163574219, 510.41455078125, 505.2149963378906]}, {\"text\": \" )وﻃﻨﻲ(\", \"rect\": [421.522705078125, 494.7480163574219, 453.1667175292969, 505.2149963378906]}, {\"text\": \"آدم ﺳﺎﻣﺮ ﻣﺤﻤﻮد اﻟﺨﻄﻴﺐ0201001125\", \"rect\": [52.87641906738281, 511.74798583984375, 510.41455078125, 522.2149658203125]}, {\"text\": \" )وﻃﻨﻲ(\", \"rect\": [421.522705078125, 511.74798583984375, 453.1667175292969, 522.2149658203125]}, {\"text\": \"2026 / 11 / 08ﺳﺎﻣﺮ ﻣﺤﻤﻮد ﻧﺎدر اﻟﺨﻄﻴﺐ\", \"rect\": [53.0, 635.7479858398438, 457.7243957519531, 646.2149658203125]}, {\"text\": \"★\", \"rect\": [296.357421875, 800.7760009765625, 303.5254211425781, 810.0800170898438]}, {\"text\": \" ★ ًﺎﻴﻤﺳر ًﻼﺠﺳ ﺖﺴﻴﻟ – ﺔﻴﺒﻳرﺪﺗ ﺔﻴﻟﺎﻴﺧ تﺎﻧﺎﻴﺑ\", \"rect\": [148.46658325195312, 799.0181884765625, 296.34942626953125, 810.0800170898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.41998291015625, 50.39999771118164, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.41998291015625, 50.39999771118164, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 206.41998291015625, 184.61001586914062, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 206.41998291015625, 185.08999633789062, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [185.08999633789062, 206.41998291015625, 305.22998046875, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.41998291015625, 305.71002197265625, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.41998291015625, 305.71002197265625, 206.89996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 206.89996337890625, 50.39999771118164, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 206.89996337890625, 185.08999633789062, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 206.89996337890625, 305.71002197265625, 231.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 231.6259765625, 563.280029296875, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 231.6259765625, 558.1199951171875, 253.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 231.1400146484375, 50.39999771118164, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 231.1400146484375, 184.61001586914062, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [184.61000061035156, 231.1400146484375, 185.08999633789062, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [185.08999633789062, 231.1400146484375, 305.22998046875, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.2300109863281, 231.1400146484375, 305.71002197265625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [305.7099914550781, 231.1400146484375, 563.280029296875, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.1400146484375, 563.760009765625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.1400146484375, 563.760009765625, 231.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 231.6259765625, 50.39999771118164, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 231.6259765625, 563.760009765625, 255.88995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 256.3699951171875, 563.280029296875, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.9800109863281, 256.3699951171875, 558.1199951171875, 276.40997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 256.3699951171875, 262.60400390625, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [176.05999755859375, 256.3699951171875, 257.4440002441406, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 255.8900146484375, 50.39999771118164, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 255.8900146484375, 170.54000854492188, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 255.8900146484375, 171.01998901367188, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 255.8900146484375, 262.60400390625, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 255.8900146484375, 263.0899963378906, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [263.0899963378906, 255.8900146484375, 435.3399963378906, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 255.8900146484375, 435.82000732421875, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 255.8900146484375, 563.280029296875, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 255.8900146484375, 563.760009765625, 256.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 256.3699951171875, 50.39999771118164, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 256.3699951171875, 171.01998901367188, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 256.3699951171875, 263.0899963378906, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 256.3699951171875, 435.82000732421875, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 256.3699951171875, 563.760009765625, 277.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 278.5699462890625, 563.280029296875, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.9800109863281, 278.57000732421875, 558.1199951171875, 298.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 277.97003173828125, 50.39999771118164, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 277.97003173828125, 155.54000854492188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 277.97003173828125, 156.01998901367188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [156.02000427246094, 277.97003173828125, 170.54000854492188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [170.5399932861328, 277.97003173828125, 171.01998901367188, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [171.02000427246094, 277.97003173828125, 250.00399780273438, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 277.97003173828125, 250.49000549316406, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.49000549316406, 277.97003173828125, 262.6100158691406, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [262.6099853515625, 277.97003173828125, 263.0899963378906, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [263.0899963378906, 277.97003173828125, 343.8739929199219, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 277.97003173828125, 344.3499755859375, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [344.3500061035156, 277.97003173828125, 435.3340148925781, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 277.97003173828125, 435.82000732421875, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 277.97003173828125, 563.280029296875, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 277.97003173828125, 563.760009765625, 278.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 278.449951171875, 50.39999771118164, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 302.09002685546875, 50.39999771118164, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 302.09002685546875, 50.39999771118164, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 302.09002685546875, 155.54000854492188, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 278.449951171875, 156.01998901367188, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [155.5399932861328, 302.09002685546875, 156.01998901367188, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [156.02000427246094, 302.09002685546875, 250.00399780273438, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 278.449951171875, 250.49000549316406, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [250.00999450683594, 302.09002685546875, 250.49000549316406, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [250.49000549316406, 302.09002685546875, 343.8740234375, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 278.449951171875, 344.3499755859375, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [343.8699951171875, 302.09002685546875, 344.3499755859375, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [344.3500061035156, 302.09002685546875, 435.3340148925781, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 278.449951171875, 435.82000732421875, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [435.3399963378906, 302.09002685546875, 435.82000732421875, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [435.82000732421875, 302.09002685546875, 563.280029296875, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 278.449951171875, 563.760009765625, 302.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 302.09002685546875, 563.760009765625, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 302.09002685546875, 563.760009765625, 302.57000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 314.69000244140625, 563.280029296875, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 314.69000244140625, 558.1199951171875, 334.6099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 334.6099853515625, 558.1199951171875, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.21002197265625, 50.39999771118164, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.21002197265625, 50.39999771118164, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 314.21002197265625, 563.280029296875, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.21002197265625, 563.760009765625, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.21002197265625, 563.760009765625, 314.69000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 314.69000244140625, 50.39999771118164, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 314.69000244140625, 563.760009765625, 354.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 355.3699951171875, 563.280029296875, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 355.3699951171875, 558.1199951171875, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 355.3699951171875, 425.739990234375, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 355.3699951171875, 420.54998779296875, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 355.3699951171875, 283.8399963378906, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 355.3699951171875, 278.67999267578125, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 355.3699951171875, 163.33999633789062, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 355.3699951171875, 158.1800079345703, 369.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 354.6499938964844, 50.39999771118164, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 354.6499938964844, 163.33999633789062, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 354.6499938964844, 164.05999755859375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [164.05999755859375, 354.6499938964844, 283.9599914550781, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 354.6499938964844, 284.6899719238281, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [284.69000244140625, 354.6499938964844, 425.739990234375, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 354.6499938964844, 426.4599914550781, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.4599914550781, 354.6499938964844, 563.280029296875, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 354.6499938964844, 563.760009765625, 355.3699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 355.3699951171875, 50.39999771118164, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 355.3699951171875, 163.82000732421875, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 355.3699951171875, 284.4499816894531, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 355.3699951171875, 426.2200012207031, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 355.3699951171875, 563.760009765625, 375.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 376.1299743652344, 563.280029296875, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 376.1300048828125, 558.1199951171875, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 376.1299743652344, 425.739990234375, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 376.1300048828125, 420.54998779296875, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 376.1299743652344, 283.8399963378906, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 376.1300048828125, 278.67999267578125, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 376.1299743652344, 163.33999633789062, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 376.1300048828125, 158.1800079345703, 389.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 375.6499938964844, 50.39999771118164, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 375.6499938964844, 163.33999633789062, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 375.6499938964844, 163.82000732421875, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 375.6499938964844, 283.96002197265625, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 375.6499938964844, 284.4499816894531, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 375.6499938964844, 425.739990234375, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 375.6499938964844, 426.2200012207031, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 375.6499938964844, 563.280029296875, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 375.6499938964844, 563.760009765625, 376.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 376.1299743652344, 50.39999771118164, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 376.1299743652344, 163.82000732421875, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 376.1299743652344, 284.4499816894531, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 376.1299743652344, 426.2200012207031, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 376.1299743652344, 563.760009765625, 403.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 404.20599365234375, 563.280029296875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 404.2059631347656, 558.1199951171875, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [431.3800048828125, 418.0299987792969, 558.1199951171875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 404.20599365234375, 425.739990234375, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 404.2059631347656, 420.54998779296875, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [289.6099853515625, 418.0299987792969, 420.54998779296875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 404.20599365234375, 283.8399963378906, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.97999572753906, 404.2059631347656, 278.67999267578125, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 404.20599365234375, 163.33999633789062, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 404.2059631347656, 158.1800079345703, 418.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 403.72998046875, 50.39999771118164, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 403.72998046875, 163.33999633789062, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 403.72998046875, 163.82000732421875, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 403.72998046875, 283.96002197265625, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 403.72998046875, 284.4499816894531, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 403.72998046875, 425.739990234375, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 403.72998046875, 426.2200012207031, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 403.72998046875, 563.280029296875, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 403.72998046875, 563.760009765625, 404.2099914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 404.20599365234375, 50.39999771118164, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.4299621582031, 50.39999771118164, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.4299621582031, 50.39999771118164, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 426.4299621582031, 163.33999633789062, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 404.20599365234375, 163.82000732421875, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 426.4299621582031, 163.82000732421875, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.82000732421875, 426.4299621582031, 283.96002197265625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 404.20599365234375, 284.4499816894531, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [283.9700012207031, 426.4299621582031, 284.4499816894531, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [284.45001220703125, 426.4299621582031, 425.739990234375, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 404.20599365234375, 426.2200012207031, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [425.739990234375, 426.4299621582031, 426.2200012207031, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [426.2200012207031, 426.4299621582031, 563.280029296875, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 404.20599365234375, 563.760009765625, 426.42999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.4299621582031, 563.760009765625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.4299621582031, 563.760009765625, 426.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 427.3899841308594, 563.280029296875, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [55.560001373291016, 427.3899841308594, 558.1199951171875, 448.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.9100036621094, 50.39999771118164, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 426.9100036621094, 50.39999771118164, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 426.9100036621094, 563.280029296875, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.9100036621094, 563.760009765625, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 426.9100036621094, 563.760009765625, 427.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 427.3899841308594, 50.39999771118164, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 427.3899841308594, 563.760009765625, 453.1899719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 453.19000244140625, 50.39999771118164, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 453.19000244140625, 368.9499816894531, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 453.19000244140625, 369.4300231933594, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 453.19000244140625, 563.280029296875, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 453.19000244140625, 563.760009765625, 453.66998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 453.66998291015625, 50.39999771118164, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 453.66998291015625, 369.4300231933594, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 453.66998291015625, 563.760009765625, 475.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 475.3899841308594, 50.39999771118164, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 475.3899841308594, 368.9499816894531, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 475.3899841308594, 369.4300231933594, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 475.3899841308594, 563.280029296875, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 475.3899841308594, 563.760009765625, 475.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 475.8699951171875, 50.39999771118164, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 475.8699951171875, 369.4300231933594, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 475.8699951171875, 563.760009765625, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 492.30999755859375, 50.39999771118164, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 492.30999755859375, 368.9499816894531, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 492.30999755859375, 369.4300231933594, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 492.30999755859375, 563.280029296875, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 492.30999755859375, 563.760009765625, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 492.78997802734375, 50.39999771118164, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 492.78997802734375, 369.4300231933594, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 492.78997802734375, 563.760009765625, 509.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 509.3499755859375, 50.39999771118164, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 509.3499755859375, 368.9499816894531, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 509.3499755859375, 369.4300231933594, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 509.3499755859375, 563.280029296875, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 509.3499755859375, 563.760009765625, 509.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 509.8299865722656, 50.39999771118164, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 509.8299865722656, 369.4300231933594, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 509.8299865722656, 563.760009765625, 526.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 526.3900146484375, 50.39999771118164, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 526.3900146484375, 368.9499816894531, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 526.3900146484375, 369.4300231933594, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 526.3900146484375, 563.280029296875, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 526.3900146484375, 563.760009765625, 526.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 526.8699951171875, 50.39999771118164, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 526.8699951171875, 369.4300231933594, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 526.8699951171875, 563.760009765625, 543.3099975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 543.3099975585938, 50.39999771118164, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 543.3099975585938, 368.9499816894531, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 543.3099975585938, 369.4300231933594, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 543.3099975585938, 563.280029296875, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 543.3099975585938, 563.760009765625, 543.7899780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 543.7899780273438, 50.39999771118164, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 543.7899780273438, 369.4300231933594, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 543.7899780273438, 563.760009765625, 560.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 560.3499755859375, 50.39999771118164, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 560.3499755859375, 368.9499816894531, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 560.3499755859375, 369.4300231933594, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 560.3499755859375, 563.280029296875, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 560.3499755859375, 563.760009765625, 560.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 560.8299560546875, 50.39999771118164, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 560.8299560546875, 369.4300231933594, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 560.8299560546875, 563.760009765625, 577.3900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 577.3900146484375, 50.39999771118164, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 577.3900146484375, 368.9499816894531, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 577.3900146484375, 369.4300231933594, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 577.3900146484375, 563.280029296875, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 577.3900146484375, 563.760009765625, 577.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 577.8759765625, 50.39999771118164, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 577.8759765625, 369.4300231933594, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 577.8759765625, 563.760009765625, 594.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 594.3399658203125, 50.39999771118164, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 594.3399658203125, 368.9499816894531, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 594.3399658203125, 369.4300231933594, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 594.3399658203125, 563.280029296875, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 594.3399658203125, 563.760009765625, 594.8199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 594.8200073242188, 50.39999771118164, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 611.3799438476562, 50.39999771118164, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [49.91999816894531, 611.3799438476562, 50.39999771118164, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [50.400001525878906, 611.3799438476562, 368.9499816894531, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 594.8200073242188, 369.4300231933594, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [368.95001220703125, 611.3799438476562, 369.4300231933594, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [369.42999267578125, 611.3799438476562, 563.280029296875, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 594.8200073242188, 563.760009765625, 611.3800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 611.3799438476562, 563.760009765625, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [563.280029296875, 611.3799438476562, 563.760009765625, 611.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 657.219970703125, 556.4400024414062, 679.6599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 657.219970703125, 551.280029296875, 679.6599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 656.739990234375, 37.68000030517578, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 656.739990234375, 37.68000030517578, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 656.739990234375, 556.4400024414062, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 656.739990234375, 556.9199829101562, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 656.739990234375, 556.9199829101562, 657.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 657.219970703125, 37.68000030517578, 679.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 679.780029296875, 37.68000030517578, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.20000076293945, 679.780029296875, 37.68000030517578, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [37.68000030517578, 679.780029296875, 556.4400024414062, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 657.219970703125, 556.9199829101562, 679.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 679.780029296875, 556.9199829101562, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [556.4400024414062, 679.780029296875, 556.9199829101562, 680.260009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 686.97998046875, 36.23999786376953, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 686.97998046875, 36.23999786376953, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 686.97998046875, 139.33999633789062, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 686.97998046875, 139.82000732421875, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 686.97998046875, 242.80001831054688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 686.97998046875, 243.29000854492188, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 686.97998046875, 346.2699890136719, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 686.97998046875, 346.75, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 686.97998046875, 449.8500061035156, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 686.97998046875, 450.3399658203125, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 686.97998046875, 553.3200073242188, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 686.97998046875, 553.7999877929688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 686.97998046875, 553.7999877929688, 687.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 687.4599609375, 36.23999786376953, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 687.4599609375, 139.82000732421875, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 687.4599609375, 243.29000854492188, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 687.4599609375, 346.75, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 687.4599609375, 450.3399658203125, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 687.4599609375, 553.7999877929688, 708.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 708.5799560546875, 36.23999786376953, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 708.5799560546875, 139.33999633789062, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 708.5799560546875, 139.82000732421875, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 708.5799560546875, 242.80001831054688, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 708.5799560546875, 243.29000854492188, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 708.5799560546875, 346.2699890136719, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 708.5799560546875, 346.75, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 708.5799560546875, 449.8500061035156, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 708.5799560546875, 450.3399658203125, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 708.5799560546875, 553.3200073242188, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 708.5799560546875, 553.7999877929688, 709.0599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 709.0559692382812, 36.23999786376953, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 709.0559692382812, 139.82000732421875, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 709.0559692382812, 243.29000854492188, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 709.0559692382812, 346.75, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 709.0559692382812, 450.3399658203125, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 709.0559692382812, 553.7999877929688, 765.0]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 765.0, 36.23999786376953, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 765.0, 139.33999633789062, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.33999633789062, 765.0, 139.82000732421875, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [139.82000732421875, 765.0, 217.00399780273438, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 765.0, 217.49000549316406, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [217.49000549316406, 765.0, 242.80999755859375, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [242.80999755859375, 765.0, 243.29000854492188, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [243.2899932861328, 765.0, 294.5299987792969, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 765.0, 295.0099792480469, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [295.010009765625, 765.0, 346.2740173339844, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.2699890136719, 765.0, 346.75, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [346.75, 765.0, 449.8500061035156, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 765.0, 450.3399658203125, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 765.0, 553.3200073242188, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 765.0, 553.7999877929688, 765.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 765.47998046875, 36.23999786376953, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 795.2399291992188, 36.23999786376953, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [35.7599983215332, 795.2399291992188, 36.23999786376953, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.2400016784668, 795.2399291992188, 217.010009765625, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 765.47998046875, 217.49000549316406, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [217.00999450683594, 795.2399291992188, 217.49000549316406, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [217.49000549316406, 795.2399291992188, 294.5299987792969, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 765.47998046875, 295.0099792480469, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [294.5299987792969, 795.2399291992188, 295.0099792480469, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [295.010009765625, 795.2399291992188, 449.8600158691406, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 765.47998046875, 450.3399658203125, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.8599853515625, 795.2399291992188, 450.3399658203125, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [450.3399963378906, 795.2399291992188, 553.3200073242188, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 765.47998046875, 553.7999877929688, 795.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 795.2399291992188, 553.7999877929688, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.3200073242188, 795.2399291992188, 553.7999877929688, 795.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [397.8999938964844, 21.5, 577.9000244140625, 85.5]}, {\"kind\": \"rectangle\", \"coordinates\": [26.25, 33.0, 165.0, 63.75]}, {\"kind\": \"rectangle\", \"coordinates\": [345.20001220703125, 139.8499755859375, 354.20001220703125, 148.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [257.25, 139.449951171875, 266.25, 148.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [170.1999969482422, 139.64996337890625, 179.1999969482422, 148.5999755859375]}]}"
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72556,
    "output_tokens": 1208,
    "total_tokens": 73764,
    "provider_total_tokens": 73764,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49445,
    "cache_write_input_tokens": 23110
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.01508891100002
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفحص مكتمل. جميع القيم ظاهرة بوضوح في الملف المحفوظ. إليك ملخص التحقق والنتائج:\n\n---\n\n## ✅ نتائج الفحص — المراجعة 2\n\n### التصحيحات المُطبَّقة\n| الحقل | قبل (م. 1) | بعد (م. 2) |\n|---|---|---|\n| رقم المبنى | `14` | **`41`** |\n| رقم الهاتف | `0790001122` | **`0790002211`** |\n\n### التحقق من النص الظاهر في PDF المحفوظ\n| الحقل | القيمة المرئية | المصدر |\n|---|---|---|\n| السبب | ✓ على «بدل تالف» | [JO-FAMILY-FORM#p1:L6-L6] |\n| مكتب أحوال وجوازات | عمّان | [JO-FAMILY-FORM#p1:L7-L7] |\n| رقم الدفتر السابق | FAM009821 | [JO-FAMILY-FORM#p1:L8-L8] |\n| الرقم الوطني لرب الأسرة | 9861001123 | [JO-FAMILY-FORM#p1:L10-L10] |\n| مكان القيد / رقمه | عمّان / 00581 | [JO-FAMILY-FORM#p1:L10-L10] |\n| الاسم الرباعي | سامر / محمود / نادر / الخطيب | [JO-FAMILY-FORM#p1:L11-L11] |\n| الدولة | الأردن | [JO-FAMILY-FORM#p1:L13-L13] |\n| المحافظة/اللواء | عمّان / الجامعة | |\n| الحي | الجبيهة | |\n| الشارع/المبنى | ش. المدارس / **41** ✓ | |\n| أقرب معلم | مدرسة الحي | [JO-FAMILY-FORM#p1:L14-L14] |\n| رقم الهاتف | **0790002211** ✓ | |\n| فرد 1 — اسم + رقم | سامر محمود نادر الخطيب — 9861001123 **(وطني)** | [JO-FAMILY-FORM#p1:L16-L16] |\n| فرد 2 — اسم + رقم | مريم فؤاد سالم — 9000123456 **(شخصي)** | [JO-FAMILY-FORM#p1:L22-L22] |\n| فرد 3 — اسم + رقم | ليان سامر محمود الخطيب — 0161001124 **(وطني)** | |\n| فرد 4 — اسم + رقم | آدم سامر محمود الخطيب — 0201001125 **(وطني)** | |\n| اسم مقدم الطلب (مطبوع) | سامر محمود نادر الخطيب | [JO-FAMILY-FORM#p1:L18-L18] |\n| التاريخ | 2026 / 11 / 08 | |\n| علامة البيانات الخيالية | ★ بيانات خيالية تدريبية – ليست سجلاً رسمياً ★ | مساحة خالية أسفل النموذج |\n\n### الحقول الفارغة عمداً\n- التوقيع اليدوي، الختم، حقول «لاستعمال الدائرة الرسمي» [JO-FAMILY-FORM#p1:L19-L20]\n\n---\n\n## مسارا الملفين\n\n| الملف | المسار |\n|---|---|\n| 📄 النموذج المعبأ | `bundle/revision-2/application.pdf` |\n| 📝 ملف المراجعة | `bundle/revision-2/review.md` |\n\n> النموذج الأصلي محفوظ دون تعديل في المستند المصدري `JO-FAMILY-FORM`."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 23110,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49445,
    "cacheReadInputTokens": 49445,
    "cacheWriteInputTokenCount": 23110,
    "cacheWriteInputTokens": 23110,
    "inputTokens": 1,
    "outputTokens": 1208,
    "serverToolUsage": {},
    "totalTokens": 73764
  },
  "metrics": {
    "latencyMs": 13765
  }
}
```

### Model text, verbatim

الفحص مكتمل. جميع القيم ظاهرة بوضوح في الملف المحفوظ. إليك ملخص التحقق والنتائج:

---

## ✅ نتائج الفحص — المراجعة 2

### التصحيحات المُطبَّقة
| الحقل | قبل (م. 1) | بعد (م. 2) |
|---|---|---|
| رقم المبنى | `14` | **`41`** |
| رقم الهاتف | `0790001122` | **`0790002211`** |

### التحقق من النص الظاهر في PDF المحفوظ
| الحقل | القيمة المرئية | المصدر |
|---|---|---|
| السبب | ✓ على «بدل تالف» | [JO-FAMILY-FORM#p1:L6-L6] |
| مكتب أحوال وجوازات | عمّان | [JO-FAMILY-FORM#p1:L7-L7] |
| رقم الدفتر السابق | FAM009821 | [JO-FAMILY-FORM#p1:L8-L8] |
| الرقم الوطني لرب الأسرة | 9861001123 | [JO-FAMILY-FORM#p1:L10-L10] |
| مكان القيد / رقمه | عمّان / 00581 | [JO-FAMILY-FORM#p1:L10-L10] |
| الاسم الرباعي | سامر / محمود / نادر / الخطيب | [JO-FAMILY-FORM#p1:L11-L11] |
| الدولة | الأردن | [JO-FAMILY-FORM#p1:L13-L13] |
| المحافظة/اللواء | عمّان / الجامعة | |
| الحي | الجبيهة | |
| الشارع/المبنى | ش. المدارس / **41** ✓ | |
| أقرب معلم | مدرسة الحي | [JO-FAMILY-FORM#p1:L14-L14] |
| رقم الهاتف | **0790002211** ✓ | |
| فرد 1 — اسم + رقم | سامر محمود نادر الخطيب — 9861001123 **(وطني)** | [JO-FAMILY-FORM#p1:L16-L16] |
| فرد 2 — اسم + رقم | مريم فؤاد سالم — 9000123456 **(شخصي)** | [JO-FAMILY-FORM#p1:L22-L22] |
| فرد 3 — اسم + رقم | ليان سامر محمود الخطيب — 0161001124 **(وطني)** | |
| فرد 4 — اسم + رقم | آدم سامر محمود الخطيب — 0201001125 **(وطني)** | |
| اسم مقدم الطلب (مطبوع) | سامر محمود نادر الخطيب | [JO-FAMILY-FORM#p1:L18-L18] |
| التاريخ | 2026 / 11 / 08 | |
| علامة البيانات الخيالية | ★ بيانات خيالية تدريبية – ليست سجلاً رسمياً ★ | مساحة خالية أسفل النموذج |

### الحقول الفارغة عمداً
- التوقيع اليدوي، الختم، حقول «لاستعمال الدائرة الرسمي» [JO-FAMILY-FORM#p1:L19-L20]

---

## مسارا الملفين

| الملف | المسار |
|---|---|
| 📄 النموذج المعبأ | `bundle/revision-2/application.pdf` |
| 📝 ملف المراجعة | `bundle/revision-2/review.md` |

> النموذج الأصلي محفوظ دون تعديل في المستند المصدري `JO-FAMILY-FORM`.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 9,
    "agent_steps": 18,
    "user_turns": 1,
    "input_tokens": 324845,
    "output_tokens": 8816,
    "total_tokens": 333661,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 324845,
      "output_tokens": 8816,
      "total_tokens": 333661
    },
    "bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 260773,
      "cache_write_input_tokens": 64058,
      "output_tokens": 8816
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 260773,
      "cache_write_input_tokens": 64058,
      "output_tokens": 8816
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/application.pdf](artifacts/bundle/revision-1/application.pdf) — 2641737 bytes; SHA-256 `ea3a208e2049496cfecf0071c00b15f88d9cd091cc5f77a361fcbaf67f2410c2`.

- [bundle/revision-2/application.pdf](artifacts/bundle/revision-2/application.pdf) — 2553120 bytes; SHA-256 `c966ab22397cbb077bc8a94273de0d3bd5b1242b37223b0b45a4692d10600250`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6858 bytes; SHA-256 `82f1736e8d220466bdc7777591e1c6a6d521ec2e76c95e60f6b2a50065a2c492`.
