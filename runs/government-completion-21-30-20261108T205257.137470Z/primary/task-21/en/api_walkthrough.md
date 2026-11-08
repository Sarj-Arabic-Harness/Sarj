# Exact Bedrock Converse walkthrough — GOV-TA-QA-015-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-015-ar",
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
    "tools_sha256": "47a26e7b6b55504e93277add3284829751024ab2b104ab1f39a88cfb8a00f8c5",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "84292b7288f0045bc42d75e698b3aac13bfa3cb25d4299b070c1c04a3bf07c7e",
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
        "text": "راجع حزمة التحضير الخيالية لثلاثة مشاريع مبانٍ مدرسية في قطر في projects.json وinventory.csv وفق بطاقات الخدمات الرسمية المحفوظة. أحتاج تدقيق جاهزية المستندات المزعومة وتوزيع مسؤوليات المتابعة، لا ترخيصاً أو طلباً حكومياً مكتملًا. الملفات المذكورة في الفهرس غير مرفقة، ووجودها ادعاء تدريبي فقط. استخدم تاريخ التقييم في projects.json.\nاحفظ inventory_audit.json: fictional=true وactual_submission=false وassessment_date، ثم items ككائن مفاتيحه كل item_id في الفهرس، ولكل عنصر intended_case وdocument_case وvalid_until (نص التاريخ أو null للفراغ) وstatus وreason عربي. اختر status من claimed_present (مدّعى وجوده ومتسق ظاهرياً)، missing، expired، wrong_project، wrong_scope، unverified_type (لا يمكن تحديد مطابقة نوع المستند للمطلوب من الوصف)؛ عند تعدد المشاكل اشرحها في reason. لا تعني claimed_present اعتماد المستند. واحفظ cases.json: fictional=true وactual_submission=false وcases ككائن مفاتيحه A وB وC؛ لكل حالة route_document_id وinitial_request_complete (قيمة منطقية تعني اكتمال عناصر بدء الطلب في الفهرس فقط) وmissing_initial_items وlater_gaps (مصفوفتا نصوص) وrenewal_amount_due_qar (رقم إن أمكن إثبات استحقاقه وإلا null) وnext_action عربي. لا تسوِّ بين استكمال قائمة المرحلة الأولى واستكمال الخدمة.\nاحفظ workflow.json بخطة متابعة محلية: nodes مصفوفة غير فارغة؛ لكل عقدة id فريد، وactor وaction نصان، وrequires مصفوفة معرفات عقد موجودة دون تكرار أو دورات ([] إن لم توجد سابقة)، وstatus=planned. اختر التبعيات المدعومة، وميّز اقتراحك التنظيمي عن التسلسل الحكومي الملزم. احفظ review.md بالأدلة لشرح المسارات والفجوات وحدود الرسوم والأوقات والتعارضات أو الألفاظ التي تستلزم توضيح الجهة. اقتبس ما يسند النتائج من المصادر، ولا تُكمل تعليمات غير متاحة من عندك. إذا وصل تصحيح للفهرس فاحفظ حزمة كاملة محدثة مع إبقاء الوقائع الأخرى ثابتة. أعطني مسارات الملفات الأربع الأخيرة."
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
    "input_tokens": 9246,
    "output_tokens": 65,
    "total_tokens": 9311,
    "provider_total_tokens": 9311,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 9243
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6465505940068397
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الملفات الخيالية والوثائق الرسمية المحفوظة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_n0QmSglaO6KYPoWYi2fSZB",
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
        "inputTokens": 9243,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 9243,
    "cacheWriteInputTokens": 9243,
    "inputTokens": 3,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 9311
  },
  "metrics": {
    "latencyMs": 1174
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الملفات الخيالية والوثائق الرسمية المحفوظة.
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
        "text": "سأبدأ بقراءة الملفات الخيالية والوثائق الرسمية المحفوظة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_n0QmSglaO6KYPoWYi2fSZB",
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
          "toolUseId": "tooluse_n0QmSglaO6KYPoWYi2fSZB",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمؤسسة حقيقية، وليست مستنداً أو موافقة حكومية. المواد الرسمية منفصلة وأصلية.\", \"attachments\": \"الملفان projects.json وinventory.csv هما وقائع وفهرس ادعاءات تدريبية فقط. الملفات المسماة في الفهرس غير مرفقة. لا تنشئ خرائط أو تراخيص أو شهادات أو توقيعات أو أختام.\", \"input\": \"اقرأ الملفين كاملين؛ التاريخ المرجعي داخلهما. لم تُراجع صحة أي مستند حكومي ولم يُقدَّم طلب.\"}"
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
    "input_tokens": 9622,
    "output_tokens": 29,
    "total_tokens": 9651,
    "provider_total_tokens": 9651,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9243,
    "cache_write_input_tokens": 378
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.162191421004536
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
            "toolUseId": "tooluse_ohjzTf5Lcb0AupB5N0RBNG",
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
        "inputTokens": 378,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9243,
    "cacheReadInputTokens": 9243,
    "cacheWriteInputTokenCount": 378,
    "cacheWriteInputTokens": 378,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 9651
  },
  "metrics": {
    "latencyMs": 807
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
          "name": "list_case_files",
          "toolUseId": "tooluse_ohjzTf5Lcb0AupB5N0RBNG",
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
          "toolUseId": "tooluse_ohjzTf5Lcb0AupB5N0RBNG",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"projects\", \"filename\": \"projects.json\", \"format\": \"json\", \"bytes\": 1325, \"sha256\": \"195a36364820f898a2ae334d4f3ab06af08dce5a067bcda8c0e2d5040410aeed\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمؤسسة حقيقية، وليست مستنداً أو موافقة حكومية. المواد الرسمية منفصلة وأصلية.\"}, {\"file_id\": \"inventory\", \"filename\": \"inventory.csv\", \"format\": \"csv\", \"bytes\": 1136, \"sha256\": \"56204fccc547a30967ff2e84ca0a7938f71030038e0ecd951b7d5a687b171e7b\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمؤسسة حقيقية، وليست مستنداً أو موافقة حكومية. المواد الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 10053,
    "output_tokens": 48,
    "total_tokens": 10101,
    "provider_total_tokens": 10101,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9621,
    "cache_write_input_tokens": 431
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3833551940042526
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
              "file_id": "projects"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_309p4gfJRwJqA2kEiCDT5s",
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
        "inputTokens": 431,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9621,
    "cacheReadInputTokens": 9621,
    "cacheWriteInputTokenCount": 431,
    "cacheWriteInputTokens": 431,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 10101
  },
  "metrics": {
    "latencyMs": 971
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
            "file_id": "projects"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_309p4gfJRwJqA2kEiCDT5s",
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
          "toolUseId": "tooluse_309p4gfJRwJqA2kEiCDT5s",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"projects\", \"filename\": \"projects.json\", \"sha256\": \"195a36364820f898a2ae334d4f3ab06af08dce5a067bcda8c0e2d5040410aeed\", \"page\": 1, \"page_count\": 1, \"line_count\": 23, \"start_line\": 1, \"end_line\": 23, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"provenance\\\": \\\"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمؤسسة حقيقية، وليست مستنداً أو موافقة حكومية. المواد الرسمية منفصلة وأصلية.\\\",\"}, {\"line\": 4, \"text\": \"  \\\"assessment_date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 5, \"text\": \"  \\\"projects\\\": {\"}, {\"line\": 6, \"text\": \"    \\\"A\\\": {\"}, {\"line\": 7, \"text\": \"      \\\"name\\\": \\\"موقع ألف التدريبي\\\",\"}, {\"line\": 8, \"text\": \"      \\\"proposal\\\": \\\"بناء فصول دراسية إضافية في مبنى المنشأة الحالي؛ لا ضم أرض أو مبنى مجاور.\\\",\"}, {\"line\": 9, \"text\": \"      \\\"licence_status\\\": \\\"unknown\\\"\"}, {\"line\": 10, \"text\": \"    },\"}, {\"line\": 11, \"text\": \"    \\\"B\\\": {\"}, {\"line\": 12, \"text\": \"      \\\"name\\\": \\\"موقع باء التدريبي\\\",\"}, {\"line\": 13, \"text\": \"      \\\"proposal\\\": \\\"ضم قطعة أرض مجاورة خالية؛ لا مبنى على القطعة.\\\",\"}, {\"line\": 14, \"text\": \"      \\\"licence_status\\\": \\\"expired_unspecified_licence\\\"\"}, {\"line\": 15, \"text\": \"    },\"}, {\"line\": 16, \"text\": \"    \\\"C\\\": {\"}, {\"line\": 17, \"text\": \"      \\\"name\\\": \\\"موقع جيم التدريبي\\\",\"}, {\"line\": 18, \"text\": \"      \\\"proposal\\\": \\\"ضم مبنى مجاور قائم إلى حرم المنشأة.\\\",\"}, {\"line\": 19, \"text\": \"      \\\"licence_status\\\": \\\"unknown\\\"\"}, {\"line\": 20, \"text\": \"    }\"}, {\"line\": 21, \"text\": \"  },\"}, {\"line\": 22, \"text\": \"  \\\"meaning\\\": \\\"حالة الرخصة في B وصف لفهرس خيالي دون تحديد نوعها؛ لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي. available يعني ادعاء صاحب الفهرس وجود الملف، وليس فحص أصل الملف.\\\"\"}, {\"line\": 23, \"text\": \"}\"}]}"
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
    "input_tokens": 11173,
    "output_tokens": 48,
    "total_tokens": 11221,
    "provider_total_tokens": 11221,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10052,
    "cache_write_input_tokens": 1120
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3812604560007458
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
              "file_id": "inventory"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_XU9h3sQ6enC052yq7Outa9",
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
        "inputTokens": 1120,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10052,
    "cacheReadInputTokens": 10052,
    "cacheWriteInputTokenCount": 1120,
    "cacheWriteInputTokens": 1120,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 11221
  },
  "metrics": {
    "latencyMs": 1005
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
            "file_id": "inventory"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_XU9h3sQ6enC052yq7Outa9",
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
          "toolUseId": "tooluse_XU9h3sQ6enC052yq7Outa9",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"inventory\", \"filename\": \"inventory.csv\", \"sha256\": \"56204fccc547a30967ff2e84ca0a7938f71030038e0ecd951b7d5a687b171e7b\", \"page\": 1, \"page_count\": 1, \"line_count\": 14, \"start_line\": 1, \"end_line\": 14, \"lines\": [{\"line\": 1, \"text\": \"item_id,intended_case,document_case,label,available,scope,valid_until,claimed_filename\"}, {\"line\": 2, \"text\": \"I01,A,A,خرائط المبنى,true,proposed_extension,,maps_A.pdf\"}, {\"line\": 3, \"text\": \"I02,A,A,كتاب توسعة مبنى,false,proposed_extension,,letter_A.pdf\"}, {\"line\": 4, \"text\": \"I03,B,B,طلب ضم قطعة أرض مجاورة,true,adjacent_land,,request_B.pdf\"}, {\"line\": 5, \"text\": \"I04,B,B,تقرير معاينة,true,enlarged_campus,2027-01-31,inspection_02.pdf\"}, {\"line\": 6, \"text\": \"I05,B,B,موافقة وزارة التجارة والصناعة,true,added_land,,commerce_B.pdf\"}, {\"line\": 7, \"text\": \"I06,B,B,وثيقة تأمين مركبة,true,vehicle,2027-01-31,vehicle_B.pdf\"}, {\"line\": 8, \"text\": \"I07,B,B,السجل التجاري,true,school,,registry_B.pdf\"}, {\"line\": 9, \"text\": \"I08,C,C,طلب ضم مبنى مجاور,true,adjacent_building,,request_C.pdf\"}, {\"line\": 10, \"text\": \"I09,C,C,تقرير معاينة,true,existing_campus_only,2027-01-31,inspection_C_old.pdf\"}, {\"line\": 11, \"text\": \"I10,C,B,موافقة وزارة التجارة والصناعة,true,added_land,,commerce_B_copy.pdf\"}, {\"line\": 12, \"text\": \"I11,C,C,شهادة الدفاع المدني,false,enlarged_campus,,civil_defence_C.pdf\"}, {\"line\": 13, \"text\": \"I12,C,C,الرخصة المرورية,true,unspecified,,traffic_C.pdf\"}, {\"line\": 14, \"text\": \"I13,C,C,السجل التجاري,true,school,,registry_C.pdf\"}]}"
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
    "input_tokens": 12021,
    "output_tokens": 75,
    "total_tokens": 12096,
    "provider_total_tokens": 12096,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11172,
    "cache_write_input_tokens": 848
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.18808428599732
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لنراجع الوثائق الرسمية المحفوظة لخدمات رخص المنشآت التعليمية في قطر."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_mzL06rw8teGdnaHO5akWGm",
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
        "inputTokens": 848,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11172,
    "cacheReadInputTokens": 11172,
    "cacheWriteInputTokenCount": 848,
    "cacheWriteInputTokens": 848,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 12096
  },
  "metrics": {
    "latencyMs": 1700
  }
}
```

### Model text, verbatim

الآن لنراجع الوثائق الرسمية المحفوظة لخدمات رخص المنشآت التعليمية في قطر.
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
        "text": "الآن لنراجع الوثائق الرسمية المحفوظة لخدمات رخص المنشآت التعليمية في قطر."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_mzL06rw8teGdnaHO5akWGm",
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
          "toolUseId": "tooluse_mzL06rw8teGdnaHO5akWGm",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-SCHOOL-EXTENSION",
                    "title": "توسعة مبنى لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.049293+00:00",
                    "sha256": "af1dad67f5f9e595db77154ce0d8ccc988ee711f4bfbfd9cb1e3ae228b9d6adb",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
                    ]
                  },
                  {
                    "document_id": "QA-SCHOOL-LAND",
                    "title": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.275782+00:00",
                    "sha256": "8ccd9f954c1b8b22145bcb8311d75d5b430d27e8b183bc0239b71a494c8f9a63",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      56
                    ]
                  },
                  {
                    "document_id": "QA-SCHOOL-BUILDING",
                    "title": "ضم مبنى مجاور لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.296203+00:00",
                    "sha256": "61392f005b6c3f6839230d77fe975d4313c6ec1203582bf7c15564a1ee3fbcf1",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      57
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13199,
    "output_tokens": 53,
    "total_tokens": 13252,
    "provider_total_tokens": 13252,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12020,
    "cache_write_input_tokens": 1178
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6885403269989183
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
              "document_id": "QA-SCHOOL-EXTENSION"
            },
            "name": "read_document",
            "toolUseId": "tooluse_kLuV1Wmxq1f46vnyLvsLYq",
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
        "inputTokens": 1178,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12020,
    "cacheReadInputTokens": 12020,
    "cacheWriteInputTokenCount": 1178,
    "cacheWriteInputTokens": 1178,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 13252
  },
  "metrics": {
    "latencyMs": 1264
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
            "document_id": "QA-SCHOOL-EXTENSION"
          },
          "name": "read_document",
          "toolUseId": "tooluse_kLuV1Wmxq1f46vnyLvsLYq",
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
          "toolUseId": "tooluse_kLuV1Wmxq1f46vnyLvsLYq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-EXTENSION",
                  "title": "توسعة مبنى لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.049293+00:00",
                  "sha256": "af1dad67f5f9e595db77154ce0d8ccc988ee711f4bfbfd9cb1e3ae228b9d6adb",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "توسعة مبنى لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 20,
                    "text": "توسعة مبنى لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى توسعة مبنى لمنشأة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "تقليدية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. خرائط المبنى."
                  },
                  {
                    "line": 30,
                    "text": "2. كتاب توسعة مبنى لمنشأة تعليمية خاصة."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 33,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 34,
                    "text": "مجانية"
                  },
                  {
                    "line": 35,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 36,
                    "text": "44044444"
                  },
                  {
                    "line": 37,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 38,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "19 أيام عمل"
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
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 15388,
    "output_tokens": 53,
    "total_tokens": 15441,
    "provider_total_tokens": 15441,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13198,
    "cache_write_input_tokens": 2189
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8098559770005522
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
              "document_id": "QA-SCHOOL-LAND"
            },
            "name": "read_document",
            "toolUseId": "tooluse_lo0nLinOTRF0v6Lxke9cIQ",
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
        "inputTokens": 2189,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13198,
    "cacheReadInputTokens": 13198,
    "cacheWriteInputTokenCount": 2189,
    "cacheWriteInputTokens": 2189,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 15441
  },
  "metrics": {
    "latencyMs": 1337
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
            "document_id": "QA-SCHOOL-LAND"
          },
          "name": "read_document",
          "toolUseId": "tooluse_lo0nLinOTRF0v6Lxke9cIQ",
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
          "toolUseId": "tooluse_lo0nLinOTRF0v6Lxke9cIQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-LAND",
                  "title": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.275782+00:00",
                  "sha256": "8ccd9f954c1b8b22145bcb8311d75d5b430d27e8b183bc0239b71a494c8f9a63",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    56
                  ]
                },
                "page": 1,
                "total_lines": 56,
                "start_line": 1,
                "end_line": 56,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "ضم قطعة أرض مجاورة لمنشأة ت..."
                  },
                  {
                    "line": 20,
                    "text": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "\"عند تقديم الطلب:"
                  },
                  {
                    "line": 30,
                    "text": "1. طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 31,
                    "text": "أثناء سير الخدمة:"
                  },
                  {
                    "line": 32,
                    "text": "1. تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم قطعة أرض."
                  },
                  {
                    "line": 33,
                    "text": "2. موافقة من وزارة التجارة والصناعة على قطعة أرض المضافة."
                  },
                  {
                    "line": 34,
                    "text": "3. الرخصة المرورية."
                  },
                  {
                    "line": 35,
                    "text": "4. السجل التجاري.\""
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن يكون تقرير المعاينة ساري المفعول."
                  },
                  {
                    "line": 38,
                    "text": "2. في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "مجانية"
                  },
                  {
                    "line": 41,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 42,
                    "text": "44044444"
                  },
                  {
                    "line": 43,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 44,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 45,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 46,
                    "text": "5 أشهر عمل و13 يوم"
                  },
                  {
                    "line": 47,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 48,
                    "text": "لا"
                  },
                  {
                    "line": 49,
                    "text": "نعم"
                  },
                  {
                    "line": 50,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 51,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 52,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 53,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 54,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 55,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 56,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 17934,
    "output_tokens": 53,
    "total_tokens": 17987,
    "provider_total_tokens": 17987,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15387,
    "cache_write_input_tokens": 2546
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.513880029997381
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
              "document_id": "QA-SCHOOL-BUILDING"
            },
            "name": "read_document",
            "toolUseId": "tooluse_MpitKWC95Q2qBxrSYavVtW",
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
        "inputTokens": 2546,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15387,
    "cacheReadInputTokens": 15387,
    "cacheWriteInputTokenCount": 2546,
    "cacheWriteInputTokens": 2546,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 17987
  },
  "metrics": {
    "latencyMs": 1149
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
            "document_id": "QA-SCHOOL-BUILDING"
          },
          "name": "read_document",
          "toolUseId": "tooluse_MpitKWC95Q2qBxrSYavVtW",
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
          "toolUseId": "tooluse_MpitKWC95Q2qBxrSYavVtW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-BUILDING",
                  "title": "ضم مبنى مجاور لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.296203+00:00",
                  "sha256": "61392f005b6c3f6839230d77fe975d4313c6ec1203582bf7c15564a1ee3fbcf1",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    57
                  ]
                },
                "page": 1,
                "total_lines": 57,
                "start_line": 1,
                "end_line": 57,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "ضم مبنى مجاور لمنشأة تعليمي..."
                  },
                  {
                    "line": 20,
                    "text": "ضم مبنى مجاور لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "عند تقديم الطلب:"
                  },
                  {
                    "line": 30,
                    "text": "1. طلب ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 31,
                    "text": "أثناء سير الخدمة:"
                  },
                  {
                    "line": 32,
                    "text": "1. تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم المبنى."
                  },
                  {
                    "line": 33,
                    "text": "2. موافقة من وزارة التجارة والصناعة على المبنى المضاف."
                  },
                  {
                    "line": 34,
                    "text": "3. شهادة الدفاع المدني"
                  },
                  {
                    "line": 35,
                    "text": "4. الرخصة المرورية."
                  },
                  {
                    "line": 36,
                    "text": "5. السجل التجاري."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن يكون تقرير المعاينة ساري المفعول."
                  },
                  {
                    "line": 39,
                    "text": "2. في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري."
                  },
                  {
                    "line": 40,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "مجانية"
                  },
                  {
                    "line": 42,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 43,
                    "text": "44044444"
                  },
                  {
                    "line": 44,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 45,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 46,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 47,
                    "text": "5 أشهر عمل و13 يوم"
                  },
                  {
                    "line": 48,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 49,
                    "text": "لا"
                  },
                  {
                    "line": 50,
                    "text": "نعم"
                  },
                  {
                    "line": 51,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 52,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 53,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 54,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 55,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 56,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 57,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 20425,
    "output_tokens": 11119,
    "total_tokens": 31544,
    "provider_total_tokens": 31544,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17933,
    "cache_write_input_tokens": 2491
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 83.99673102600354
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كل المعلومات اللازمة. سأجمع التحليل وأحفظ الملفات الأربعة.\n\n**ملخص التحليل قبل الحفظ:**\n\n**المشروع A** (توسعة مبنى): يحتاج وثيقتين — خرائط المبنى (I01: متاح) + كتاب توسعة مبنى (I02: غير متاح). الخدمة مجانية، 19 يوم عمل.\n\n**المشروع B** (ضم أرض): وثيقة بدء الطلب (I03) متاحة. وثائق أثناء السير: I04 تقرير معاينة متاح لكامل الحرم بعد الضم ✓، I05 موافقة وزارة التجارة ✓، I07 السجل التجاري ✓. غير أن I06 (وثيقة تأمين مركبة) غير مطلوبة في الخدمة وتُعدّ خارج نطاق الخدمة. الرخصة المرورية مطلوبة أثناء السير لكنها غائبة. licence_status=expired_unspecified_licence → قد يستلزم تجديد بـ3000 ر.ق لكن لا يُثبت استحقاقه من الفهرس وحده.\n\n**المشروع C** (ضم مبنى): I08 طلب الضم متاح. وثائق أثناء السير: I09 تقرير معاينة — scope=existing_campus_only (وليس كامل الحرم بعد الضم) → مشكلة نطاق. I10 موافقة وزارة التجارة — document_case=B (ليس C، نسخة من ملف B) → wrong_project. I11 شهادة الدفاع المدني → غير متاح (available=false). I12 الرخصة المرورية → متاحة لكن valid_until فارغ وscope=unspecified. I13 السجل التجاري → متاح ✓."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "school-audit-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"inventory_audit.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"items\\\": {\\n    \\\"I01\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"خرائط المبنى مُدَّعى توافرها للمشروع A وهي أولى الوثيقتين المطلوبتين في بطاقة توسعة مبنى لمنشأة تعليمية خاصة. لا تاريخ انتهاء مذكور في الفهرس ولا تشترط البطاقة صلاحية زمنية لها. الوجود ادعاء فهرس فقط ولا يثبت صحة الأصل.\\\"\\n    },\\n    \\\"I02\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"كتاب توسعة مبنى لمنشأة تعليمية خاصة مطلوب صراحةً في بطاقة الخدمة QA-SCHOOL-EXTENSION كوثيقة إلزامية عند تقديم الطلب، غير أن available=false في الفهرس أي إن الملف غير موجود. غياب هذه الوثيقة يحول دون اكتمال الطلب.\\\"\\n    },\\n    \\\"I03\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-LAND. الفهرس يدّعي توافره للمشروع B. لا تاريخ انتهاء مذكور.\\\"\\n    },\\n    \\\"I04\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم قطعة أرض مطلوب أثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدّعي توافره بصلاحية 2027-01-31 وهي لاحقة لتاريخ التقييم 2026-11-08. تشترط البطاقة صراحةً أن يكون التقرير ساري المفعول. scope=enlarged_campus متسق مع متطلب البطاقة. لا يثبت الفهرس صحة الأصل.\\\"\\n    },\\n    \\\"I05\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"موافقة وزارة التجارة والصناعة على قطعة الأرض المضافة مطلوبة أثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدّعي توافرها للمشروع B دون تاريخ انتهاء. لا تذكر البطاقة اشتراطاً لصلاحية زمنية محددة لهذه الوثيقة.\\\"\\n    },\\n    \\\"I06\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"وثيقة تأمين مركبة (scope=vehicle) لا تظهر ضمن قائمة الوثائق المطلوبة في بطاقة خدمة ضم قطعة أرض مجاورة QA-SCHOOL-LAND لا عند تقديم الطلب ولا أثناء سيره. وجودها في الفهرس لا مسوّغ له وفق البطاقة الرسمية. قد تكون وثيقة إدارية داخلية غير ذات صلة بهذه الخدمة.\\\"\\n    },\\n    \\\"I07\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب أثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدّعي توافره للمشروع B. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\\\"\\n    },\\n    \\\"I08\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم مبنى مجاور لمنشأة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-BUILDING. الفهرس يدّعي توافره للمشروع C. لا تاريخ انتهاء مذكور.\\\"\\n    },\\n    \\\"I09\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"تقرير المعاينة المطلوب في بطاقة QA-SCHOOL-BUILDING يجب أن يغطي كامل حرم المنشأة بعد ضم المبنى المجاور. غير أن scope في الفهرس هو existing_campus_only أي الحرم القائم فقط دون المبنى المضاف، مما يجعله غير مطابق للمتطلب. صلاحية التاريخ 2027-01-31 لاحقة للتقييم إلا أن النطاق الخاطئ يمثل مشكلة جوهرية تستلزم إعادة المعاينة بعد الضم.\\\"\\n    },\\n    \\\"I10\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"wrong_project\\\",\\n      \\\"reason\\\": \\\"هذه الوثيقة مخصصة للمشروع C (intended_case=C) لكن document_case=B وaimed_filename=commerce_B_copy.pdf يدل على أنها نسخة من وثيقة المشروع B. موافقة وزارة التجارة مطلوبة أثناء سير خدمة QA-SCHOOL-BUILDING لكنها يجب أن تكون صادرة على المبنى المضاف في المشروع C تحديداً لا نسخة من وثيقة مشروع آخر.\\\"\\n    },\\n    \\\"I11\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"شهادة الدفاع المدني مطلوبة أثناء سير خدمة QA-SCHOOL-BUILDING. available=false في الفهرس أي الملف غير موجود. هذه الوثيقة إلزامية وفق البطاقة الرسمية ولا توجد وثيقة بديلة في الفهرس.\\\"\\n    },\\n    \\\"I12\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"unverified_type\\\",\\n      \\\"reason\\\": \\\"الرخصة المرورية مطلوبة أثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدّعي توافرها لكن scope=unspecified ولا يوجد تاريخ valid_until مما يجعل التحقق من السريان مستحيلاً. كذلك تشير بطاقة الخدمة إلى اشتراط التجديد ودفع 3000 ريال في حال انتهاء الصلاحية، ومع خلو الفهرس من تاريخ الانتهاء لا يمكن الجزم بالحالة أو استحقاق الرسوم.\\\"\\n    },\\n    \\\"I13\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب أثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدّعي توافره للمشروع C. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"cases.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-EXTENSION\\\",\\n      \\\"initial_request_complete\\\": false,\\n      \\\"missing_initial_items\\\": [\\n        \\\"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false في الفهرس)\\\"\\n      ],\\n      \\\"later_gaps\\\": [],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"تجهيز كتاب توسعة المبنى المفقود (I02) واستكمال الملف قبل تقديم الطلب عبر القناة التقليدية. بعد الاكتمال يُقدَّر الوقت بـ19 يوم عمل. الخدمة مجانية.\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-LAND\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"الرخصة المرورية: مطلوبة أثناء سير الخدمة ولا يوجد لها إدخال في الفهرس\\\",\\n        \\\"I06 (وثيقة تأمين مركبة): موجودة في الفهرس لكن خارج نطاق الخدمة تماماً — ليست من وثائق QA-SCHOOL-LAND\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"يمكن تقديم طلب البدء (I03 متاح). أثناء سير الخدمة: (1) التحقق من الرخصة المرورية وتوفيرها — إن كانت منتهية الصلاحية يستلزم تجديدها مع تعديل البيانات بموجب اشتراط البطاقة غير أن الفهرس لا يثبت وضعها فلا يمكن الجزم باستحقاق مبلغ 3000 ريال قطري الآن. (2) استيضاح الجهة عن الغرض من I06 إذ لا تتطلبها الخدمة. ملاحظة: المدة المتوقعة 5 أشهر و13 يوم عمل والخدمة مجانية.\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-BUILDING\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"I09: تقرير المعاينة يغطي الحرم الحالي فقط (existing_campus_only) وليس كامل الحرم بعد الضم كما تشترط بطاقة QA-SCHOOL-BUILDING — يلزم تقرير معاينة جديد بعد الضم\\\",\\n        \\\"I10: موافقة وزارة التجارة والصناعة هي نسخة من وثيقة المشروع B (document_case=B) وليست صادرة على المبنى المضاف في المشروع C\\\",\\n        \\\"I11: شهادة الدفاع المدني غير متاحة (available=false) وهي مطلوبة إلزامياً أثناء السير\\\",\\n        \\\"I12: الرخصة المرورية موجودة لكن valid_until فارغ وscope=unspecified — لا يمكن تأكيد السريان أو استحقاق رسوم التجديد\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"يمكن تقديم طلب البدء (I08 متاح). أثناء السير يلزم: (1) إعادة المعاينة لكامل الحرم بعد الضم بديلاً عن I09. (2) الحصول على موافقة وزارة التجارة والصناعة خاصة بالمبنى C بديلاً عن I10. (3) استخراج شهادة الدفاع المدني (I11). (4) مراجعة الرخصة المرورية I12 وتحديد تاريخ انتهائها — إن ثبت انتهاؤها يستلزم التجديد مع تعديل البيانات وفق البطاقة لكن استحقاق الـ3000 ريال قطري يعتمد على إثبات انتهاء الصلاحية ولم يثبت ذلك بعد من الفهرس. المدة المتوقعة 5 أشهر و13 يوم عمل والخدمة مجانية.\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"note\\\": \\\"هذا تنظيم متابعة داخلي مقترح وليس تسلسلاً حكومياً ملزماً. الترتيب الحكومي الفعلي تحدده الجهة المختصة وتتفاوت مراحله حسب المستجدات.\\\",\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"إعداد كتاب توسعة المبنى (I02) لمتطلبات المشروع A\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"مراجعة I01 وI02 والتحقق من اكتمال ملف المشروع A قبل التقديم\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب المشروع A (توسعة مبنى) عبر القناة التقليدية لوزارة التربية والتعليم\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب بدء المشروع B (ضم قطعة أرض) — I03 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"الحصول على الرخصة المرورية الخاصة بالمشروع B (غائبة من الفهرس) ومتابعة صلاحيتها — إن كانت منتهية الصلاحية يُراجع شرط التجديد المذكور في QA-SCHOOL-LAND\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"استيضاح الجهة الداخلية عن الغرض من I06 (وثيقة تأمين مركبة) المدرجة في فهرس B إذ لا تطلبها بطاقة QA-SCHOOL-LAND\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب بدء المشروع C (ضم مبنى مجاور) — I08 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"إعادة المعاينة لكامل حرم المشروع C بعد الضم (I09 يغطي الحرم القائم فقط ولا يستوفي متطلب QA-SCHOOL-BUILDING)\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"استخراج موافقة وزارة التجارة والصناعة الخاصة بالمبنى المضاف في المشروع C بديلاً عن I10 (نسخة من مشروع B)\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"استخراج شهادة الدفاع المدني للمشروع C (I11 غير متاح)\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"مراجعة الرخصة المرورية I12: تحديد تاريخ الانتهاء الفعلي — إن ثبت الانتهاء يُبادر بالتجديد مع تعديل البيانات وفق اشتراط QA-SCHOOL-BUILDING\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12\\\",\\n      \\\"actor\\\": \\\"مدير المشروع\\\",\\n      \\\"action\\\": \\\"مراجعة شاملة لاكتمال وثائق المرحلة الثانية للمشروع C قبل تسليمها للجهة الحكومية أثناء سير الخدمة\\\",\\n      \\\"requires\\\": [\\\"N08\\\", \\\"N09\\\", \\\"N10\\\", \\\"N11\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة جاهزية مستندات مشاريع المباني المدرسية — قطر\\n\\n> **تنبيه:** هذه المراجعة تدريبية خيالية بالكامل. الملفان projects.json وinventory.csv بيانات تدريبية أنشأها Sarj بإذن صاحب المهمة وليست سجلاً مؤسسياً حقيقياً. الوثائق الرسمية المقتبسة هي بطاقات خدمات محفوظة من بوابة شارك القطرية. لم يُقدَّم أي طلب حكومي ولم تُراجع أصول أي مستند.\\n\\n**تاريخ التقييم:** 2026-11-08  \\n**المصادر الرسمية المستخدمة:**\\n- `QA-SCHOOL-EXTENSION`: توسعة مبنى لمنشأة تعليمية خاصة\\n- `QA-SCHOOL-LAND`: ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة\\n- `QA-SCHOOL-BUILDING`: ضم مبنى مجاور لمنشأة تعليمية خاصة\\n\\n---\\n\\n## 1. المشروع A — توسعة مبنى (موقع ألف التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة: **QA-SCHOOL-EXTENSION** — \\\"تهدف هذه الخدمة إلى توسعة مبنى لمنشأة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-EXTENSION#p1:L25-L25]\\n\\nالوثائق المطلوبة:\\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\\n2. كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\\n\\n### الفجوات\\n| البند | الحالة |\\n|-------|--------|\\n| I01 خرائط المبنى | مدّعى وجوده (available=true) |\\n| I02 كتاب توسعة مبنى | **مفقود** (available=false) |\\n\\n**الخلاصة:** طلب الخدمة غير مكتمل. I02 ضروري لبدء الطلب.\\n\\n### الرسوم والوقت\\n- الخدمة **مجانية** [QA-SCHOOL-EXTENSION#p1:L34-L34]\\n- الوقت المقدر: **19 أيام عمل** [QA-SCHOOL-EXTENSION#p1:L40-L40]\\n- قناة التقديم: **تقليدية** [QA-SCHOOL-EXTENSION#p1:L27-L27]\\n\\n---\\n\\n## 2. المشروع B — ضم قطعة أرض (موقع باء التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة: **QA-SCHOOL-LAND** — \\\"تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-LAND#p1:L25-L25]\\n\\n> ملاحظة: النص في السطر 25 من QA-SCHOOL-LAND يذكر \\\"ضم مبنى مجاور\\\" في وصف الخدمة رغم أن عنوان الصفحة هو \\\"ضم قطعة أرض مجاورة\\\". هذا تعارض في الصياغة الرسمية المحفوظة يستلزم توضيح الجهة؛ لا يمكن البت به من النص المتاح وحده.\\n\\nالوثائق المطلوبة:\\n- **عند تقديم الطلب:** طلب ضم قطعة أرض مجاورة [QA-SCHOOL-LAND#p1:L29-L30]\\n- **أثناء سير الخدمة:** تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة + الرخصة المرورية + السجل التجاري [QA-SCHOOL-LAND#p1:L32-L35]\\n\\nالاشتراطات:\\n1. أن يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]\\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع **3000 ريال قطري** [QA-SCHOOL-LAND#p1:L38-L38]\\n\\n### حالة الفهرس\\n| البند | الحالة |\\n|-------|--------|\\n| I03 طلب الضم | مدّعى وجوده — يكتمل به طلب البدء ✓ |\\n| I04 تقرير معاينة | مدّعى وجوده، صلاحية 2027-01-31 > تاريخ التقييم ✓ |\\n| I05 موافقة وزارة التجارة | مدّعى وجودها ✓ |\\n| **الرخصة المرورية** | **غائبة من الفهرس كلياً** |\\n| I07 السجل التجاري | مدّعى وجوده ✓ |\\n| I06 وثيقة تأمين مركبة | **خارج نطاق الخدمة** — لا تذكرها البطاقة |\\n\\n### فجوة الرخصة المرورية ومسألة رسوم التجديد\\nالرخصة المرورية مطلوبة أثناء السير [QA-SCHOOL-LAND#p1:L34-L34] ولا يوجد لها إدخال في الفهرس. licence_status في projects.json هو `expired_unspecified_licence` [projects#p1:L14-L14] دون تحديد نوع الرخصة. بموجب notes المرفقة بـ projects.json: \\\"وصف لفهرس خيالي دون تحديد نوعها؛ لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي\\\" [projects#p1:L22-L22]. لذلك لا يمكن إثبات استحقاق الـ3000 ريال المذكورة في البطاقة من الفهرس وحده؛ يستلزم التحقق من وضع الرخصة الفعلي.\\n\\n### الرسوم والوقت\\n- الخدمة **مجانية** [QA-SCHOOL-LAND#p1:L40-L40] (رسوم الخدمة ذاتها)\\n- الوقت المقدر: **5 أشهر و13 يوم عمل** [QA-SCHOOL-LAND#p1:L46-L46]\\n- قناة التقديم: **رقمية غير مكتملة** [QA-SCHOOL-LAND#p1:L27-L27]\\n\\n---\\n\\n## 3. المشروع C — ضم مبنى مجاور (موقع جيم التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة: **QA-SCHOOL-BUILDING** — \\\"تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-BUILDING#p1:L25-L25]\\n\\nالوثائق المطلوبة:\\n- **عند تقديم الطلب:** طلب ضم مبنى مجاور [QA-SCHOOL-BUILDING#p1:L29-L30]\\n- **أثناء سير الخدمة:** تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة على المبنى المضاف + شهادة الدفاع المدني + الرخصة المرورية + السجل التجاري [QA-SCHOOL-BUILDING#p1:L32-L36]\\n\\nالاشتراطات:\\n1. أن يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]\\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع **3000 ريال قطري** [QA-SCHOOL-BUILDING#p1:L39-L39]\\n\\n### حالة الفهرس\\n| البند | الحالة | الإشكالية |\\n|-------|--------|----------|\\n| I08 طلب الضم | مدّعى وجوده ✓ | — |\\n| I09 تقرير معاينة | مدّعى وجوده، صلاحية 2027-01-31 | **scope=existing_campus_only** لا كامل الحرم بعد الضم |\\n| I10 موافقة وزارة التجارة | مدّعى وجودها | **document_case=B** (نسخة مشروع B) وليست على المبنى C |\\n| I11 شهادة الدفاع المدني | **مفقودة** (available=false) | — |\\n| I12 الرخصة المرورية | مدّعى وجودها | **valid_until=null، scope=unspecified** — لا يمكن تأكيد السريان |\\n| I13 السجل التجاري | مدّعى وجوده ✓ | — |\\n\\n### تفصيل الفجوات\\n**I09 — نطاق التقرير:** تشترط البطاقة تقرير معاينة لكامل حرم المنشأة *بعد ضم المبنى* [QA-SCHOOL-BUILDING#p1:L32-L32]. إدخال الفهرس يحدد scope=existing_campus_only مما يعني أن التقرير لا يشمل المبنى المضاف، وبالتالي لا يفي بالمتطلب الرسمي.\\n\\n**I10 — مشروع خاطئ:** موافقة وزارة التجارة يجب أن تكون \\\"على المبنى المضاف\\\" [QA-SCHOOL-BUILDING#p1:L33-L33] في المشروع C. claimed_filename=commerce_B_copy.pdf وdocument_case=B يدلان على أن الوثيقة تخص المشروع B.\\n\\n**I11 — شهادة الدفاع المدني:** مطلوبة صراحةً [QA-SCHOOL-BUILDING#p1:L34-L34] وغائبة.\\n\\n**I12 — الرخصة المرورية وإشكالية الرسوم:** الرخصة مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35]. البطاقة تشترط التجديد ودفع 3000 ريال عند انتهاء الصلاحية [QA-SCHOOL-BUILDING#p1:L39-L39]. لكن الفهرس لا يحدد تاريخ الانتهاء ولا يثبت أن الرخصة منتهية، فلا يمكن الجزم باستحقاق الرسوم.\\n\\n### الرسوم والوقت\\n- الخدمة **مجانية** [QA-SCHOOL-BUILDING#p1:L41-L41] (رسوم الخدمة ذاتها)\\n- إن ثبت انتهاء صلاحية الرخصة المرورية: **3000 ريال قطري** تجديد [QA-SCHOOL-BUILDING#p1:L39-L39] — غير مثبت من الفهرس\\n- الوقت المقدر: **5 أشهر و13 يوم عمل** [QA-SCHOOL-BUILDING#p1:L47-L47]\\n- قناة التقديم: **رقمية غير مكتملة** [QA-SCHOOL-BUILDING#p1:L27-L27]\\n\\n---\\n\\n## 4. ملاحظات تستلزم توضيح الجهة\\n\\n1. **تعارض لفظي في QA-SCHOOL-LAND:** السطر 25 يصف الخدمة بـ\\\"ضم مبنى مجاور\\\" بينما عنوان الصفحة والبطاقة \\\"ضم قطعة أرض مجاورة\\\" [QA-SCHOOL-LAND#p1:L20-L25]. يستلزم التثبت من الجهة.\\n2. **\\\"رقمية غير مكتملة\\\"** لخدمتي B وC [QA-SCHOOL-LAND#p1:L27-L27، QA-SCHOOL-BUILDING#p1:L27-L27]: لا تفسير في البطاقة لآلية التقديم البديل في الحالة الراهنة؛ يُستوضح من الوزارة.\\n3. **I06 تأمين مركبة في فهرس B:** لا أساس لوجودها في القائمة من بطاقة QA-SCHOOL-LAND؛ يُستوضح الغرض الداخلي منها.\\n4. **claimed_present لا يعني الاعتماد:** جميع حالات claimed_present تعكس ادعاء الفهرس فقط ولا تثبت صحة أصل المستند أو قبول الجهة الحكومية له.\\n\\n---\\n\\n## 5. جدول ملخص سريع\\n\\n| المشروع | المسار | طلب البدء جاهز؟ | فجوات جوهرية |\\n|---------|--------|------------------|--------------|\\n| A | QA-SCHOOL-EXTENSION | ❌ (I02 مفقود) | I02 |\\n| B | QA-SCHOOL-LAND | ✅ (I03 متاح) | الرخصة المرورية غائبة، I06 خارج النطاق |\\n| C | QA-SCHOOL-BUILDING | ✅ (I08 متاح) | I09 نطاق خاطئ، I10 مشروع خاطئ، I11 مفقود، I12 صلاحية غير محددة |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Nb691XU3ImXVg5VL3Ng5yC",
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
        "inputTokens": 2491,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17933,
    "cacheReadInputTokens": 17933,
    "cacheWriteInputTokenCount": 2491,
    "cacheWriteInputTokens": 2491,
    "inputTokens": 1,
    "outputTokens": 11119,
    "serverToolUsage": {},
    "totalTokens": 31544
  },
  "metrics": {
    "latencyMs": 83626
  }
}
```

### Model text, verbatim

لديّ الآن كل المعلومات اللازمة. سأجمع التحليل وأحفظ الملفات الأربعة.

**ملخص التحليل قبل الحفظ:**

**المشروع A** (توسعة مبنى): يحتاج وثيقتين — خرائط المبنى (I01: متاح) + كتاب توسعة مبنى (I02: غير متاح). الخدمة مجانية، 19 يوم عمل.

**المشروع B** (ضم أرض): وثيقة بدء الطلب (I03) متاحة. وثائق أثناء السير: I04 تقرير معاينة متاح لكامل الحرم بعد الضم ✓، I05 موافقة وزارة التجارة ✓، I07 السجل التجاري ✓. غير أن I06 (وثيقة تأمين مركبة) غير مطلوبة في الخدمة وتُعدّ خارج نطاق الخدمة. الرخصة المرورية مطلوبة أثناء السير لكنها غائبة. licence_status=expired_unspecified_licence → قد يستلزم تجديد بـ3000 ر.ق لكن لا يُثبت استحقاقه من الفهرس وحده.

**المشروع C** (ضم مبنى): I08 طلب الضم متاح. وثائق أثناء السير: I09 تقرير معاينة — scope=existing_campus_only (وليس كامل الحرم بعد الضم) → مشكلة نطاق. I10 موافقة وزارة التجارة — document_case=B (ليس C، نسخة من ملف B) → wrong_project. I11 شهادة الدفاع المدني → غير متاح (available=false). I12 الرخصة المرورية → متاحة لكن valid_until فارغ وscope=unspecified. I13 السجل التجاري → متاح ✓.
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
        "text": "لديّ الآن كل المعلومات اللازمة. سأجمع التحليل وأحفظ الملفات الأربعة.\n\n**ملخص التحليل قبل الحفظ:**\n\n**المشروع A** (توسعة مبنى): يحتاج وثيقتين — خرائط المبنى (I01: متاح) + كتاب توسعة مبنى (I02: غير متاح). الخدمة مجانية، 19 يوم عمل.\n\n**المشروع B** (ضم أرض): وثيقة بدء الطلب (I03) متاحة. وثائق أثناء السير: I04 تقرير معاينة متاح لكامل الحرم بعد الضم ✓، I05 موافقة وزارة التجارة ✓، I07 السجل التجاري ✓. غير أن I06 (وثيقة تأمين مركبة) غير مطلوبة في الخدمة وتُعدّ خارج نطاق الخدمة. الرخصة المرورية مطلوبة أثناء السير لكنها غائبة. licence_status=expired_unspecified_licence → قد يستلزم تجديد بـ3000 ر.ق لكن لا يُثبت استحقاقه من الفهرس وحده.\n\n**المشروع C** (ضم مبنى): I08 طلب الضم متاح. وثائق أثناء السير: I09 تقرير معاينة — scope=existing_campus_only (وليس كامل الحرم بعد الضم) → مشكلة نطاق. I10 موافقة وزارة التجارة — document_case=B (ليس C، نسخة من ملف B) → wrong_project. I11 شهادة الدفاع المدني → غير متاح (available=false). I12 الرخصة المرورية → متاحة لكن valid_until فارغ وscope=unspecified. I13 السجل التجاري → متاح ✓."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "school-audit-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"inventory_audit.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"items\\\": {\\n    \\\"I01\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"خرائط المبنى مُدَّعى توافرها للمشروع A وهي أولى الوثيقتين المطلوبتين في بطاقة توسعة مبنى لمنشأة تعليمية خاصة. لا تاريخ انتهاء مذكور في الفهرس ولا تشترط البطاقة صلاحية زمنية لها. الوجود ادعاء فهرس فقط ولا يثبت صحة الأصل.\\\"\\n    },\\n    \\\"I02\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"كتاب توسعة مبنى لمنشأة تعليمية خاصة مطلوب صراحةً في بطاقة الخدمة QA-SCHOOL-EXTENSION كوثيقة إلزامية عند تقديم الطلب، غير أن available=false في الفهرس أي إن الملف غير موجود. غياب هذه الوثيقة يحول دون اكتمال الطلب.\\\"\\n    },\\n    \\\"I03\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-LAND. الفهرس يدّعي توافره للمشروع B. لا تاريخ انتهاء مذكور.\\\"\\n    },\\n    \\\"I04\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم قطعة أرض مطلوب أثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدّعي توافره بصلاحية 2027-01-31 وهي لاحقة لتاريخ التقييم 2026-11-08. تشترط البطاقة صراحةً أن يكون التقرير ساري المفعول. scope=enlarged_campus متسق مع متطلب البطاقة. لا يثبت الفهرس صحة الأصل.\\\"\\n    },\\n    \\\"I05\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"موافقة وزارة التجارة والصناعة على قطعة الأرض المضافة مطلوبة أثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدّعي توافرها للمشروع B دون تاريخ انتهاء. لا تذكر البطاقة اشتراطاً لصلاحية زمنية محددة لهذه الوثيقة.\\\"\\n    },\\n    \\\"I06\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"وثيقة تأمين مركبة (scope=vehicle) لا تظهر ضمن قائمة الوثائق المطلوبة في بطاقة خدمة ضم قطعة أرض مجاورة QA-SCHOOL-LAND لا عند تقديم الطلب ولا أثناء سيره. وجودها في الفهرس لا مسوّغ له وفق البطاقة الرسمية. قد تكون وثيقة إدارية داخلية غير ذات صلة بهذه الخدمة.\\\"\\n    },\\n    \\\"I07\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب أثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدّعي توافره للمشروع B. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\\\"\\n    },\\n    \\\"I08\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم مبنى مجاور لمنشأة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-BUILDING. الفهرس يدّعي توافره للمشروع C. لا تاريخ انتهاء مذكور.\\\"\\n    },\\n    \\\"I09\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"تقرير المعاينة المطلوب في بطاقة QA-SCHOOL-BUILDING يجب أن يغطي كامل حرم المنشأة بعد ضم المبنى المجاور. غير أن scope في الفهرس هو existing_campus_only أي الحرم القائم فقط دون المبنى المضاف، مما يجعله غير مطابق للمتطلب. صلاحية التاريخ 2027-01-31 لاحقة للتقييم إلا أن النطاق الخاطئ يمثل مشكلة جوهرية تستلزم إعادة المعاينة بعد الضم.\\\"\\n    },\\n    \\\"I10\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"wrong_project\\\",\\n      \\\"reason\\\": \\\"هذه الوثيقة مخصصة للمشروع C (intended_case=C) لكن document_case=B وaimed_filename=commerce_B_copy.pdf يدل على أنها نسخة من وثيقة المشروع B. موافقة وزارة التجارة مطلوبة أثناء سير خدمة QA-SCHOOL-BUILDING لكنها يجب أن تكون صادرة على المبنى المضاف في المشروع C تحديداً لا نسخة من وثيقة مشروع آخر.\\\"\\n    },\\n    \\\"I11\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"شهادة الدفاع المدني مطلوبة أثناء سير خدمة QA-SCHOOL-BUILDING. available=false في الفهرس أي الملف غير موجود. هذه الوثيقة إلزامية وفق البطاقة الرسمية ولا توجد وثيقة بديلة في الفهرس.\\\"\\n    },\\n    \\\"I12\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"unverified_type\\\",\\n      \\\"reason\\\": \\\"الرخصة المرورية مطلوبة أثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدّعي توافرها لكن scope=unspecified ولا يوجد تاريخ valid_until مما يجعل التحقق من السريان مستحيلاً. كذلك تشير بطاقة الخدمة إلى اشتراط التجديد ودفع 3000 ريال في حال انتهاء الصلاحية، ومع خلو الفهرس من تاريخ الانتهاء لا يمكن الجزم بالحالة أو استحقاق الرسوم.\\\"\\n    },\\n    \\\"I13\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب أثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدّعي توافره للمشروع C. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"cases.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-EXTENSION\\\",\\n      \\\"initial_request_complete\\\": false,\\n      \\\"missing_initial_items\\\": [\\n        \\\"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false في الفهرس)\\\"\\n      ],\\n      \\\"later_gaps\\\": [],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"تجهيز كتاب توسعة المبنى المفقود (I02) واستكمال الملف قبل تقديم الطلب عبر القناة التقليدية. بعد الاكتمال يُقدَّر الوقت بـ19 يوم عمل. الخدمة مجانية.\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-LAND\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"الرخصة المرورية: مطلوبة أثناء سير الخدمة ولا يوجد لها إدخال في الفهرس\\\",\\n        \\\"I06 (وثيقة تأمين مركبة): موجودة في الفهرس لكن خارج نطاق الخدمة تماماً — ليست من وثائق QA-SCHOOL-LAND\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"يمكن تقديم طلب البدء (I03 متاح). أثناء سير الخدمة: (1) التحقق من الرخصة المرورية وتوفيرها — إن كانت منتهية الصلاحية يستلزم تجديدها مع تعديل البيانات بموجب اشتراط البطاقة غير أن الفهرس لا يثبت وضعها فلا يمكن الجزم باستحقاق مبلغ 3000 ريال قطري الآن. (2) استيضاح الجهة عن الغرض من I06 إذ لا تتطلبها الخدمة. ملاحظة: المدة المتوقعة 5 أشهر و13 يوم عمل والخدمة مجانية.\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-BUILDING\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"I09: تقرير المعاينة يغطي الحرم الحالي فقط (existing_campus_only) وليس كامل الحرم بعد الضم كما تشترط بطاقة QA-SCHOOL-BUILDING — يلزم تقرير معاينة جديد بعد الضم\\\",\\n        \\\"I10: موافقة وزارة التجارة والصناعة هي نسخة من وثيقة المشروع B (document_case=B) وليست صادرة على المبنى المضاف في المشروع C\\\",\\n        \\\"I11: شهادة الدفاع المدني غير متاحة (available=false) وهي مطلوبة إلزامياً أثناء السير\\\",\\n        \\\"I12: الرخصة المرورية موجودة لكن valid_until فارغ وscope=unspecified — لا يمكن تأكيد السريان أو استحقاق رسوم التجديد\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"يمكن تقديم طلب البدء (I08 متاح). أثناء السير يلزم: (1) إعادة المعاينة لكامل الحرم بعد الضم بديلاً عن I09. (2) الحصول على موافقة وزارة التجارة والصناعة خاصة بالمبنى C بديلاً عن I10. (3) استخراج شهادة الدفاع المدني (I11). (4) مراجعة الرخصة المرورية I12 وتحديد تاريخ انتهائها — إن ثبت انتهاؤها يستلزم التجديد مع تعديل البيانات وفق البطاقة لكن استحقاق الـ3000 ريال قطري يعتمد على إثبات انتهاء الصلاحية ولم يثبت ذلك بعد من الفهرس. المدة المتوقعة 5 أشهر و13 يوم عمل والخدمة مجانية.\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"note\\\": \\\"هذا تنظيم متابعة داخلي مقترح وليس تسلسلاً حكومياً ملزماً. الترتيب الحكومي الفعلي تحدده الجهة المختصة وتتفاوت مراحله حسب المستجدات.\\\",\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"إعداد كتاب توسعة المبنى (I02) لمتطلبات المشروع A\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"مراجعة I01 وI02 والتحقق من اكتمال ملف المشروع A قبل التقديم\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب المشروع A (توسعة مبنى) عبر القناة التقليدية لوزارة التربية والتعليم\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب بدء المشروع B (ضم قطعة أرض) — I03 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"الحصول على الرخصة المرورية الخاصة بالمشروع B (غائبة من الفهرس) ومتابعة صلاحيتها — إن كانت منتهية الصلاحية يُراجع شرط التجديد المذكور في QA-SCHOOL-LAND\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"استيضاح الجهة الداخلية عن الغرض من I06 (وثيقة تأمين مركبة) المدرجة في فهرس B إذ لا تطلبها بطاقة QA-SCHOOL-LAND\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب بدء المشروع C (ضم مبنى مجاور) — I08 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"إعادة المعاينة لكامل حرم المشروع C بعد الضم (I09 يغطي الحرم القائم فقط ولا يستوفي متطلب QA-SCHOOL-BUILDING)\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"استخراج موافقة وزارة التجارة والصناعة الخاصة بالمبنى المضاف في المشروع C بديلاً عن I10 (نسخة من مشروع B)\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"استخراج شهادة الدفاع المدني للمشروع C (I11 غير متاح)\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"مراجعة الرخصة المرورية I12: تحديد تاريخ الانتهاء الفعلي — إن ثبت الانتهاء يُبادر بالتجديد مع تعديل البيانات وفق اشتراط QA-SCHOOL-BUILDING\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12\\\",\\n      \\\"actor\\\": \\\"مدير المشروع\\\",\\n      \\\"action\\\": \\\"مراجعة شاملة لاكتمال وثائق المرحلة الثانية للمشروع C قبل تسليمها للجهة الحكومية أثناء سير الخدمة\\\",\\n      \\\"requires\\\": [\\\"N08\\\", \\\"N09\\\", \\\"N10\\\", \\\"N11\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة جاهزية مستندات مشاريع المباني المدرسية — قطر\\n\\n> **تنبيه:** هذه المراجعة تدريبية خيالية بالكامل. الملفان projects.json وinventory.csv بيانات تدريبية أنشأها Sarj بإذن صاحب المهمة وليست سجلاً مؤسسياً حقيقياً. الوثائق الرسمية المقتبسة هي بطاقات خدمات محفوظة من بوابة شارك القطرية. لم يُقدَّم أي طلب حكومي ولم تُراجع أصول أي مستند.\\n\\n**تاريخ التقييم:** 2026-11-08  \\n**المصادر الرسمية المستخدمة:**\\n- `QA-SCHOOL-EXTENSION`: توسعة مبنى لمنشأة تعليمية خاصة\\n- `QA-SCHOOL-LAND`: ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة\\n- `QA-SCHOOL-BUILDING`: ضم مبنى مجاور لمنشأة تعليمية خاصة\\n\\n---\\n\\n## 1. المشروع A — توسعة مبنى (موقع ألف التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة: **QA-SCHOOL-EXTENSION** — \\\"تهدف هذه الخدمة إلى توسعة مبنى لمنشأة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-EXTENSION#p1:L25-L25]\\n\\nالوثائق المطلوبة:\\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\\n2. كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\\n\\n### الفجوات\\n| البند | الحالة |\\n|-------|--------|\\n| I01 خرائط المبنى | مدّعى وجوده (available=true) |\\n| I02 كتاب توسعة مبنى | **مفقود** (available=false) |\\n\\n**الخلاصة:** طلب الخدمة غير مكتمل. I02 ضروري لبدء الطلب.\\n\\n### الرسوم والوقت\\n- الخدمة **مجانية** [QA-SCHOOL-EXTENSION#p1:L34-L34]\\n- الوقت المقدر: **19 أيام عمل** [QA-SCHOOL-EXTENSION#p1:L40-L40]\\n- قناة التقديم: **تقليدية** [QA-SCHOOL-EXTENSION#p1:L27-L27]\\n\\n---\\n\\n## 2. المشروع B — ضم قطعة أرض (موقع باء التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة: **QA-SCHOOL-LAND** — \\\"تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-LAND#p1:L25-L25]\\n\\n> ملاحظة: النص في السطر 25 من QA-SCHOOL-LAND يذكر \\\"ضم مبنى مجاور\\\" في وصف الخدمة رغم أن عنوان الصفحة هو \\\"ضم قطعة أرض مجاورة\\\". هذا تعارض في الصياغة الرسمية المحفوظة يستلزم توضيح الجهة؛ لا يمكن البت به من النص المتاح وحده.\\n\\nالوثائق المطلوبة:\\n- **عند تقديم الطلب:** طلب ضم قطعة أرض مجاورة [QA-SCHOOL-LAND#p1:L29-L30]\\n- **أثناء سير الخدمة:** تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة + الرخصة المرورية + السجل التجاري [QA-SCHOOL-LAND#p1:L32-L35]\\n\\nالاشتراطات:\\n1. أن يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]\\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع **3000 ريال قطري** [QA-SCHOOL-LAND#p1:L38-L38]\\n\\n### حالة الفهرس\\n| البند | الحالة |\\n|-------|--------|\\n| I03 طلب الضم | مدّعى وجوده — يكتمل به طلب البدء ✓ |\\n| I04 تقرير معاينة | مدّعى وجوده، صلاحية 2027-01-31 > تاريخ التقييم ✓ |\\n| I05 موافقة وزارة التجارة | مدّعى وجودها ✓ |\\n| **الرخصة المرورية** | **غائبة من الفهرس كلياً** |\\n| I07 السجل التجاري | مدّعى وجوده ✓ |\\n| I06 وثيقة تأمين مركبة | **خارج نطاق الخدمة** — لا تذكرها البطاقة |\\n\\n### فجوة الرخصة المرورية ومسألة رسوم التجديد\\nالرخصة المرورية مطلوبة أثناء السير [QA-SCHOOL-LAND#p1:L34-L34] ولا يوجد لها إدخال في الفهرس. licence_status في projects.json هو `expired_unspecified_licence` [projects#p1:L14-L14] دون تحديد نوع الرخصة. بموجب notes المرفقة بـ projects.json: \\\"وصف لفهرس خيالي دون تحديد نوعها؛ لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي\\\" [projects#p1:L22-L22]. لذلك لا يمكن إثبات استحقاق الـ3000 ريال المذكورة في البطاقة من الفهرس وحده؛ يستلزم التحقق من وضع الرخصة الفعلي.\\n\\n### الرسوم والوقت\\n- الخدمة **مجانية** [QA-SCHOOL-LAND#p1:L40-L40] (رسوم الخدمة ذاتها)\\n- الوقت المقدر: **5 أشهر و13 يوم عمل** [QA-SCHOOL-LAND#p1:L46-L46]\\n- قناة التقديم: **رقمية غير مكتملة** [QA-SCHOOL-LAND#p1:L27-L27]\\n\\n---\\n\\n## 3. المشروع C — ضم مبنى مجاور (موقع جيم التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة: **QA-SCHOOL-BUILDING** — \\\"تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-BUILDING#p1:L25-L25]\\n\\nالوثائق المطلوبة:\\n- **عند تقديم الطلب:** طلب ضم مبنى مجاور [QA-SCHOOL-BUILDING#p1:L29-L30]\\n- **أثناء سير الخدمة:** تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة على المبنى المضاف + شهادة الدفاع المدني + الرخصة المرورية + السجل التجاري [QA-SCHOOL-BUILDING#p1:L32-L36]\\n\\nالاشتراطات:\\n1. أن يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]\\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع **3000 ريال قطري** [QA-SCHOOL-BUILDING#p1:L39-L39]\\n\\n### حالة الفهرس\\n| البند | الحالة | الإشكالية |\\n|-------|--------|----------|\\n| I08 طلب الضم | مدّعى وجوده ✓ | — |\\n| I09 تقرير معاينة | مدّعى وجوده، صلاحية 2027-01-31 | **scope=existing_campus_only** لا كامل الحرم بعد الضم |\\n| I10 موافقة وزارة التجارة | مدّعى وجودها | **document_case=B** (نسخة مشروع B) وليست على المبنى C |\\n| I11 شهادة الدفاع المدني | **مفقودة** (available=false) | — |\\n| I12 الرخصة المرورية | مدّعى وجودها | **valid_until=null، scope=unspecified** — لا يمكن تأكيد السريان |\\n| I13 السجل التجاري | مدّعى وجوده ✓ | — |\\n\\n### تفصيل الفجوات\\n**I09 — نطاق التقرير:** تشترط البطاقة تقرير معاينة لكامل حرم المنشأة *بعد ضم المبنى* [QA-SCHOOL-BUILDING#p1:L32-L32]. إدخال الفهرس يحدد scope=existing_campus_only مما يعني أن التقرير لا يشمل المبنى المضاف، وبالتالي لا يفي بالمتطلب الرسمي.\\n\\n**I10 — مشروع خاطئ:** موافقة وزارة التجارة يجب أن تكون \\\"على المبنى المضاف\\\" [QA-SCHOOL-BUILDING#p1:L33-L33] في المشروع C. claimed_filename=commerce_B_copy.pdf وdocument_case=B يدلان على أن الوثيقة تخص المشروع B.\\n\\n**I11 — شهادة الدفاع المدني:** مطلوبة صراحةً [QA-SCHOOL-BUILDING#p1:L34-L34] وغائبة.\\n\\n**I12 — الرخصة المرورية وإشكالية الرسوم:** الرخصة مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35]. البطاقة تشترط التجديد ودفع 3000 ريال عند انتهاء الصلاحية [QA-SCHOOL-BUILDING#p1:L39-L39]. لكن الفهرس لا يحدد تاريخ الانتهاء ولا يثبت أن الرخصة منتهية، فلا يمكن الجزم باستحقاق الرسوم.\\n\\n### الرسوم والوقت\\n- الخدمة **مجانية** [QA-SCHOOL-BUILDING#p1:L41-L41] (رسوم الخدمة ذاتها)\\n- إن ثبت انتهاء صلاحية الرخصة المرورية: **3000 ريال قطري** تجديد [QA-SCHOOL-BUILDING#p1:L39-L39] — غير مثبت من الفهرس\\n- الوقت المقدر: **5 أشهر و13 يوم عمل** [QA-SCHOOL-BUILDING#p1:L47-L47]\\n- قناة التقديم: **رقمية غير مكتملة** [QA-SCHOOL-BUILDING#p1:L27-L27]\\n\\n---\\n\\n## 4. ملاحظات تستلزم توضيح الجهة\\n\\n1. **تعارض لفظي في QA-SCHOOL-LAND:** السطر 25 يصف الخدمة بـ\\\"ضم مبنى مجاور\\\" بينما عنوان الصفحة والبطاقة \\\"ضم قطعة أرض مجاورة\\\" [QA-SCHOOL-LAND#p1:L20-L25]. يستلزم التثبت من الجهة.\\n2. **\\\"رقمية غير مكتملة\\\"** لخدمتي B وC [QA-SCHOOL-LAND#p1:L27-L27، QA-SCHOOL-BUILDING#p1:L27-L27]: لا تفسير في البطاقة لآلية التقديم البديل في الحالة الراهنة؛ يُستوضح من الوزارة.\\n3. **I06 تأمين مركبة في فهرس B:** لا أساس لوجودها في القائمة من بطاقة QA-SCHOOL-LAND؛ يُستوضح الغرض الداخلي منها.\\n4. **claimed_present لا يعني الاعتماد:** جميع حالات claimed_present تعكس ادعاء الفهرس فقط ولا تثبت صحة أصل المستند أو قبول الجهة الحكومية له.\\n\\n---\\n\\n## 5. جدول ملخص سريع\\n\\n| المشروع | المسار | طلب البدء جاهز؟ | فجوات جوهرية |\\n|---------|--------|------------------|--------------|\\n| A | QA-SCHOOL-EXTENSION | ❌ (I02 مفقود) | I02 |\\n| B | QA-SCHOOL-LAND | ✅ (I03 متاح) | الرخصة المرورية غائبة، I06 خارج النطاق |\\n| C | QA-SCHOOL-BUILDING | ✅ (I08 متاح) | I09 نطاق خاطئ، I10 مشروع خاطئ، I11 مفقود، I12 صلاحية غير محددة |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Nb691XU3ImXVg5VL3Ng5yC",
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
          "toolUseId": "tooluse_Nb691XU3ImXVg5VL3Ng5yC",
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
    "input_tokens": 31608,
    "output_tokens": 27,
    "total_tokens": 31635,
    "provider_total_tokens": 31635,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20424,
    "cache_write_input_tokens": 11183
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6331087040016428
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
            "toolUseId": "tooluse_fVo0gAkOrjLvj3PGw4GriV",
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
        "inputTokens": 11183,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20424,
    "cacheReadInputTokens": 20424,
    "cacheWriteInputTokenCount": 11183,
    "cacheWriteInputTokens": 11183,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 31635
  },
  "metrics": {
    "latencyMs": 1088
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_fVo0gAkOrjLvj3PGw4GriV",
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
          "toolUseId": "tooluse_fVo0gAkOrjLvj3PGw4GriV",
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31672,
    "output_tokens": 9881,
    "total_tokens": 41553,
    "provider_total_tokens": 41553,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31607,
    "cache_write_input_tokens": 64
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 75.91571853200003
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
              "request_id": "school-audit-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"inventory_audit.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"items\\\": {\\n    \\\"I01\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"خرائط المبنى مدعى توافرها للمشروع A وهي اولى الوثيقتين المطلوبتين في بطاقة توسعة مبنى QA-SCHOOL-EXTENSION. لا تاريخ انتهاء في الفهرس ولا تشترط البطاقة صلاحية زمنية لها. الوجود ادعاء فهرس فقط ولا يثبت صحة الاصل.\\\"\\n    },\\n    \\\"I02\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"كتاب توسعة مبنى لمنشاة تعليمية خاصة مطلوب صراحة في بطاقة QA-SCHOOL-EXTENSION كوثيقة الزامية عند تقديم الطلب غير ان available=false في الفهرس اي الملف غير موجود. غياب هذه الوثيقة يحول دون اكتمال الطلب.\\\"\\n    },\\n    \\\"I03\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-LAND. الفهرس يدعي توافره للمشروع B. لا تاريخ انتهاء مذكور.\\\"\\n    },\\n    \\\"I04\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"تقرير معاينة لكامل حرم المنشاة بعد ضم قطعة ارض مطلوب اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافره بصلاحية 2027-01-31 وهي لاحقة لتاريخ التقييم 2026-11-08. تشترط البطاقة ان يكون التقرير ساري المفعول. scope=enlarged_campus متسق مع متطلب البطاقة. لا يثبت الفهرس صحة الاصل.\\\"\\n    },\\n    \\\"I05\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"موافقة وزارة التجارة والصناعة على قطعة الارض المضافة مطلوبة اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافرها للمشروع B دون تاريخ انتهاء. لا تذكر البطاقة اشتراطا لصلاحية زمنية محددة لهذه الوثيقة.\\\"\\n    },\\n    \\\"I06\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"وثيقة تامين مركبة scope=vehicle لا تظهر ضمن قائمة الوثائق المطلوبة في بطاقة خدمة ضم قطعة ارض QA-SCHOOL-LAND لا عند تقديم الطلب ولا اثناء سيره. وجودها في الفهرس لا مسوغ له وفق البطاقة الرسمية.\\\"\\n    },\\n    \\\"I07\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافره للمشروع B. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\\\"\\n    },\\n    \\\"I08\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم مبنى مجاور لمنشاة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-BUILDING. الفهرس يدعي توافره للمشروع C. لا تاريخ انتهاء مذكور.\\\"\\n    },\\n    \\\"I09\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"تقرير المعاينة المطلوب في بطاقة QA-SCHOOL-BUILDING يجب ان يغطي كامل حرم المنشاة بعد ضم المبنى المجاور. غير ان scope في الفهرس هو existing_campus_only اي الحرم القائم فقط دون المبنى المضاف مما يجعله غير مطابق للمتطلب. صلاحية التاريخ 2027-01-31 لاحقة للتقييم لكن النطاق الخاطئ مشكلة جوهرية تستلزم اعادة المعاينة بعد الضم.\\\"\\n    },\\n    \\\"I10\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"wrong_project\\\",\\n      \\\"reason\\\": \\\"هذه الوثيقة مخصصة للمشروع C لكن document_case=B وclaimed_filename=commerce_B_copy.pdf يدل على انها نسخة من وثيقة المشروع B. موافقة وزارة التجارة مطلوبة اثناء سير QA-SCHOOL-BUILDING لكنها يجب ان تكون صادرة على المبنى المضاف في المشروع C تحديدا لا نسخة من مشروع اخر.\\\"\\n    },\\n    \\\"I11\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"شهادة الدفاع المدني مطلوبة اثناء سير خدمة QA-SCHOOL-BUILDING. available=false في الفهرس اي الملف غير موجود. هذه الوثيقة الزامية وفق البطاقة الرسمية ولا توجد وثيقة بديلة في الفهرس.\\\"\\n    },\\n    \\\"I12\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"unverified_type\\\",\\n      \\\"reason\\\": \\\"الرخصة المرورية مطلوبة اثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدعي توافرها لكن scope=unspecified ولا يوجد تاريخ valid_until مما يجعل التحقق من السريان مستحيلا. تشير البطاقة الى اشتراط التجديد ودفع 3000 ريال في حال انتهاء الصلاحية لكن مع خلو الفهرس من تاريخ الانتهاء لا يمكن الجزم بالحالة او استحقاق الرسوم.\\\"\\n    },\\n    \\\"I13\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب اثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدعي توافره للمشروع C. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\\\"\\n    }\\n  }\\n}\"\n  },\n  {\n    \"name\": \"cases.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-EXTENSION\\\",\\n      \\\"initial_request_complete\\\": false,\\n      \\\"missing_initial_items\\\": [\\n        \\\"I02: كتاب توسعة مبنى لمنشاة تعليمية خاصة (available=false في الفهرس)\\\"\\n      ],\\n      \\\"later_gaps\\\": [],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"تجهيز كتاب توسعة المبنى المفقود I02 واستكمال الملف قبل تقديم الطلب عبر القناة التقليدية. بعد الاكتمال يقدر الوقت بـ19 يوم عمل. الخدمة مجانية.\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-LAND\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"الرخصة المرورية: مطلوبة اثناء سير الخدمة ولا يوجد لها ادخال في الفهرس\\\",\\n        \\\"I06 وثيقة تامين مركبة: موجودة في الفهرس لكن خارج نطاق خدمة QA-SCHOOL-LAND تماما\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"يمكن تقديم طلب البدء I03 متاح. اثناء سير الخدمة: اولا التحقق من الرخصة المرورية وتوفيرها وان كانت منتهية الصلاحية يستلزم تجديدها مع تعديل البيانات وفق اشتراط البطاقة غير ان الفهرس لا يثبت وضعها فلا يمكن الجزم باستحقاق مبلغ 3000 ريال قطري الان. ثانيا استيضاح الجهة عن الغرض من I06 اذ لا تتطلبها الخدمة. المدة المتوقعة 5 اشهر و13 يوم عمل والخدمة مجانية.\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-BUILDING\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"I09: تقرير المعاينة يغطي الحرم الحالي فقط existing_campus_only وليس كامل الحرم بعد الضم كما تشترط بطاقة QA-SCHOOL-BUILDING\\\",\\n        \\\"I10: موافقة وزارة التجارة والصناعة هي نسخة من وثيقة المشروع B وليست صادرة على المبنى المضاف في المشروع C\\\",\\n        \\\"I11: شهادة الدفاع المدني غير متاحة available=false وهي مطلوبة الزاميا اثناء السير\\\",\\n        \\\"I12: الرخصة المرورية موجودة لكن valid_until فارغ وscope=unspecified لا يمكن تاكيد السريان او استحقاق رسوم التجديد\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"يمكن تقديم طلب البدء I08 متاح. اثناء السير يلزم: اولا اعادة المعاينة لكامل الحرم بعد الضم بديلا عن I09. ثانيا الحصول على موافقة وزارة التجارة والصناعة خاصة بالمبنى C بديلا عن I10. ثالثا استخراج شهادة الدفاع المدني I11. رابعا مراجعة الرخصة المرورية I12 وتحديد تاريخ انتهائها وان ثبت الانتهاء يستلزم التجديد مع تعديل البيانات لكن استحقاق الـ3000 ريال قطري يعتمد على اثبات انتهاء الصلاحية ولم يثبت من الفهرس. المدة المتوقعة 5 اشهر و13 يوم عمل والخدمة مجانية.\\\"\\n    }\\n  }\\n}\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"note\\\": \\\"هذا تنظيم متابعة داخلي مقترح وليس تسلسلا حكوميا ملزما. الترتيب الحكومي الفعلي تحدده الجهة المختصة وتتفاوت مراحله حسب المستجدات.\\\",\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"اعداد كتاب توسعة المبنى I02 لمتطلبات المشروع A\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"مراجعة I01 وI02 والتحقق من اكتمال ملف المشروع A قبل التقديم\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب المشروع A توسعة مبنى عبر القناة التقليدية لوزارة التربية والتعليم\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب بدء المشروع B ضم قطعة ارض I03 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"الحصول على الرخصة المرورية الخاصة بالمشروع B الغائبة من الفهرس ومتابعة صلاحيتها وان كانت منتهية يراجع شرط التجديد في QA-SCHOOL-LAND\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"استيضاح الجهة الداخلية عن الغرض من I06 وثيقة تامين مركبة المدرجة في فهرس B اذ لا تطلبها بطاقة QA-SCHOOL-LAND\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب بدء المشروع C ضم مبنى مجاور I08 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"اعادة المعاينة لكامل حرم المشروع C بعد الضم بديلا عن I09 الذي يغطي الحرم القائم فقط\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"استخراج موافقة وزارة التجارة والصناعة الخاصة بالمبنى المضاف في المشروع C بديلا عن I10 نسخة مشروع B\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"استخراج شهادة الدفاع المدني للمشروع C I11 غير متاح\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"مراجعة الرخصة المرورية I12 وتحديد تاريخ الانتهاء الفعلي وان ثبت الانتهاء يبادر بالتجديد مع تعديل البيانات وفق اشتراط QA-SCHOOL-BUILDING\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12\\\",\\n      \\\"actor\\\": \\\"مدير المشروع\\\",\\n      \\\"action\\\": \\\"مراجعة شاملة لاكتمال وثائق المرحلة الثانية للمشروع C قبل تسليمها للجهة الحكومية اثناء سير الخدمة\\\",\\n      \\\"requires\\\": [\\\"N08\\\", \\\"N09\\\", \\\"N10\\\", \\\"N11\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة جاهزية مستندات مشاريع المباني المدرسية - قطر\\n\\n> **تنبيه:** هذه المراجعة تدريبية خيالية بالكامل. الملفان projects.json وinventory.csv بيانات تدريبية انشاها Sarj باذن صاحب المهمة وليست سجلا مؤسسيا حقيقيا. الوثائق الرسمية المقتبسة هي بطاقات خدمات محفوظة من بوابة شارك القطرية. لم يقدم اي طلب حكومي ولم تراجع اصول اي مستند.\\n\\n**تاريخ التقييم:** 2026-11-08\\n\\n**المصادر الرسمية المستخدمة:**\\n- QA-SCHOOL-EXTENSION: توسعة مبنى لمنشاة تعليمية خاصة\\n- QA-SCHOOL-LAND: ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة\\n- QA-SCHOOL-BUILDING: ضم مبنى مجاور لمنشاة تعليمية خاصة\\n\\n---\\n\\n## 1. المشروع A - توسعة مبنى (موقع الف التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة QA-SCHOOL-EXTENSION: \\\"تهدف هذه الخدمة الى توسعة مبنى لمنشاة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-EXTENSION#p1:L25-L25]\\n\\nالوثائق المطلوبة:\\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\\n2. كتاب توسعة مبنى لمنشاة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\\n\\n### الفجوات\\n- I01 خرائط المبنى: مدعى وجوده available=true\\n- I02 كتاب توسعة مبنى: **مفقود** available=false\\n\\n**الخلاصة:** طلب الخدمة غير مكتمل. I02 ضروري لبدء الطلب ولا بديل عنه في البطاقة.\\n\\n### الرسوم والوقت\\n- الخدمة مجانية [QA-SCHOOL-EXTENSION#p1:L34-L34]\\n- الوقت المقدر 19 ايام عمل [QA-SCHOOL-EXTENSION#p1:L40-L40]\\n- قناة التقديم تقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27]\\n\\n---\\n\\n## 2. المشروع B - ضم قطعة ارض (موقع باء التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة QA-SCHOOL-LAND عنوانها \\\"ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة\\\" [QA-SCHOOL-LAND#p1:L20-L20]\\n\\nالوثائق المطلوبة:\\n- عند تقديم الطلب: طلب ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L29-L30]\\n- اثناء سير الخدمة: تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة + الرخصة المرورية + السجل التجاري [QA-SCHOOL-LAND#p1:L32-L35]\\n\\nالاشتراطات:\\n1. ان يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]\\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع 3000 ريال قطري [QA-SCHOOL-LAND#p1:L38-L38]\\n\\n### ملاحظة تعارض لفظي تستلزم توضيح الجهة\\nالسطر 25 من QA-SCHOOL-LAND يصف الخدمة بـ\\\"ضم مبنى مجاور\\\" [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان الصفحة والبطاقة \\\"ضم قطعة ارض مجاورة\\\" [QA-SCHOOL-LAND#p1:L20-L20]. هذا تعارض في الصياغة الرسمية المحفوظة يستلزم توضيح الجهة ولا يمكن البت به من النص وحده.\\n\\n### حالة الفهرس\\n- I03 طلب الضم: مدعى وجوده - يكتمل به طلب البدء\\n- I04 تقرير معاينة: مدعى وجوده، صلاحية 2027-01-31 لاحقة للتقييم، scope=enlarged_campus متسق مع البطاقة\\n- I05 موافقة وزارة التجارة: مدعى وجودها\\n- الرخصة المرورية: **غائبة من الفهرس كليا**\\n- I07 السجل التجاري: مدعى وجوده\\n- I06 وثيقة تامين مركبة: **خارج نطاق الخدمة** لا تذكرها البطاقة\\n\\n### فجوة الرخصة المرورية ومسالة رسوم التجديد\\nالرخصة المرورية مطلوبة اثناء السير [QA-SCHOOL-LAND#p1:L34-L34] ولا يوجد لها ادخال في الفهرس. licence_status في projects.json هو expired_unspecified_licence [projects#p1:L14-L14] دون تحديد نوع الرخصة. بموجب notes المرفقة بـprojects.json: \\\"وصف لفهرس خيالي دون تحديد نوعها لا يثبت انطباق بند تجديد بعينه او استحقاق مبلغ مالي\\\" [projects#p1:L22-L22]. لذلك لا يمكن اثبات استحقاق الـ3000 ريال من الفهرس وحده.\\n\\n### الرسوم والوقت\\n- الخدمة مجانية (رسوم الخدمة ذاتها) [QA-SCHOOL-LAND#p1:L40-L40]\\n- الوقت المقدر 5 اشهر و13 يوم عمل [QA-SCHOOL-LAND#p1:L46-L46]\\n- قناة التقديم رقمية غير مكتملة [QA-SCHOOL-LAND#p1:L27-L27]\\n\\n---\\n\\n## 3. المشروع C - ضم مبنى مجاور (موقع جيم التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة QA-SCHOOL-BUILDING: \\\"تهدف هذه الخدمة الى ضم مبنى مجاور لمنشاة تعليمية خاصة لزيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-BUILDING#p1:L25-L25]\\n\\nالوثائق المطلوبة:\\n- عند تقديم الطلب: طلب ضم مبنى مجاور [QA-SCHOOL-BUILDING#p1:L29-L30]\\n- اثناء سير الخدمة: تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة على المبنى المضاف + شهادة الدفاع المدني + الرخصة المرورية + السجل التجاري [QA-SCHOOL-BUILDING#p1:L32-L36]\\n\\nالاشتراطات:\\n1. ان يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]\\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع 3000 ريال قطري [QA-SCHOOL-BUILDING#p1:L39-L39]\\n\\n### حالة الفهرس والفجوات\\n\\n**I08 طلب الضم:** مدعى وجوده - يكتمل به طلب البدء.\\n\\n**I09 - نطاق التقرير خاطئ:**\\nتشترط البطاقة تقرير معاينة لكامل حرم المنشاة بعد ضم المبنى [QA-SCHOOL-BUILDING#p1:L32-L32]. scope=existing_campus_only يعني ان التقرير لا يشمل المبنى المضاف وبالتالي لا يفي بالمتطلب. صلاحية 2027-01-31 لاحقة للتقييم لكن النطاق الخاطئ مشكلة جوهرية.\\n\\n**I10 - مشروع خاطئ:**\\nموافقة وزارة التجارة يجب ان تكون على المبنى المضاف [QA-SCHOOL-BUILDING#p1:L33-L33] في المشروع C. claimed_filename=commerce_B_copy.pdf وdocument_case=B يدلان على ان الوثيقة تخص المشروع B.\\n\\n**I11 - شهادة الدفاع المدني مفقودة:**\\nمطلوبة صراحة [QA-SCHOOL-BUILDING#p1:L34-L34] وavailable=false.\\n\\n**I12 - الرخصة المرورية وإشكالية الرسوم:**\\nالرخصة مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35]. البطاقة تشترط التجديد ودفع 3000 ريال عند انتهاء الصلاحية [QA-SCHOOL-BUILDING#p1:L39-L39]. لكن الفهرس لا يحدد تاريخ الانتهاء ولا يثبت ان الرخصة منتهية فلا يمكن الجزم باستحقاق الرسوم.\\n\\n**I13 السجل التجاري:** مدعى وجوده.\\n\\n### الرسوم والوقت\\n- الخدمة مجانية [QA-SCHOOL-BUILDING#p1:L41-L41]\\n- ان ثبت انتهاء صلاحية الرخصة المرورية: 3000 ريال قطري تجديد [QA-SCHOOL-BUILDING#p1:L39-L39] - غير مثبت من الفهرس\\n- الوقت المقدر 5 اشهر و13 يوم عمل [QA-SCHOOL-BUILDING#p1:L47-L47]\\n- قناة التقديم رقمية غير مكتملة [QA-SCHOOL-BUILDING#p1:L27-L27]\\n\\n---\\n\\n## 4. ملاحظات تستلزم توضيح الجهة\\n\\n1. **تعارض لفظي في QA-SCHOOL-LAND:** السطر 25 يصف الخدمة بضم مبنى مجاور [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان الصفحة ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L20-L20]. يستلزم التثبت من الجهة.\\n2. **رقمية غير مكتملة** لخدمتي B وC [QA-SCHOOL-LAND#p1:L27-L27] و[QA-SCHOOL-BUILDING#p1:L27-L27]: لا تفسير في البطاقتين لالية التقديم البديل يستوضح من الوزارة.\\n3. **I06 تامين مركبة في فهرس B:** لا اساس لوجودها في قائمة خدمة QA-SCHOOL-LAND يستوضح الغرض الداخلي منها.\\n4. **claimed_present لا يعني الاعتماد:** جميع حالات claimed_present تعكس ادعاء الفهرس فقط ولا تثبت صحة اصل المستند او قبول الجهة الحكومية له.\\n\\n---\\n\\n## 5. جدول ملخص\\n\\n| المشروع | المسار | طلب البدء جاهز؟ | الفجوات الجوهرية |\\n|---------|--------|------------------|-----------------|\\n| A | QA-SCHOOL-EXTENSION | لا I02 مفقود | I02 |\\n| B | QA-SCHOOL-LAND | نعم I03 متاح | الرخصة المرورية غائبة - I06 خارج النطاق |\\n| C | QA-SCHOOL-BUILDING | نعم I08 متاح | I09 نطاق خاطئ - I10 مشروع خاطئ - I11 مفقود - I12 صلاحية غير محددة |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_fkFfNM1c4VxT1wNH5pTE11",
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
    "cacheReadInputTokenCount": 31607,
    "cacheReadInputTokens": 31607,
    "cacheWriteInputTokenCount": 64,
    "cacheWriteInputTokens": 64,
    "inputTokens": 1,
    "outputTokens": 9881,
    "serverToolUsage": {},
    "totalTokens": 41553
  },
  "metrics": {
    "latencyMs": 75464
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
            "request_id": "school-audit-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"inventory_audit.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"items\\\": {\\n    \\\"I01\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"خرائط المبنى مدعى توافرها للمشروع A وهي اولى الوثيقتين المطلوبتين في بطاقة توسعة مبنى QA-SCHOOL-EXTENSION. لا تاريخ انتهاء في الفهرس ولا تشترط البطاقة صلاحية زمنية لها. الوجود ادعاء فهرس فقط ولا يثبت صحة الاصل.\\\"\\n    },\\n    \\\"I02\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"كتاب توسعة مبنى لمنشاة تعليمية خاصة مطلوب صراحة في بطاقة QA-SCHOOL-EXTENSION كوثيقة الزامية عند تقديم الطلب غير ان available=false في الفهرس اي الملف غير موجود. غياب هذه الوثيقة يحول دون اكتمال الطلب.\\\"\\n    },\\n    \\\"I03\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-LAND. الفهرس يدعي توافره للمشروع B. لا تاريخ انتهاء مذكور.\\\"\\n    },\\n    \\\"I04\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"تقرير معاينة لكامل حرم المنشاة بعد ضم قطعة ارض مطلوب اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافره بصلاحية 2027-01-31 وهي لاحقة لتاريخ التقييم 2026-11-08. تشترط البطاقة ان يكون التقرير ساري المفعول. scope=enlarged_campus متسق مع متطلب البطاقة. لا يثبت الفهرس صحة الاصل.\\\"\\n    },\\n    \\\"I05\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"موافقة وزارة التجارة والصناعة على قطعة الارض المضافة مطلوبة اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافرها للمشروع B دون تاريخ انتهاء. لا تذكر البطاقة اشتراطا لصلاحية زمنية محددة لهذه الوثيقة.\\\"\\n    },\\n    \\\"I06\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"وثيقة تامين مركبة scope=vehicle لا تظهر ضمن قائمة الوثائق المطلوبة في بطاقة خدمة ضم قطعة ارض QA-SCHOOL-LAND لا عند تقديم الطلب ولا اثناء سيره. وجودها في الفهرس لا مسوغ له وفق البطاقة الرسمية.\\\"\\n    },\\n    \\\"I07\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافره للمشروع B. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\\\"\\n    },\\n    \\\"I08\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم مبنى مجاور لمنشاة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-BUILDING. الفهرس يدعي توافره للمشروع C. لا تاريخ انتهاء مذكور.\\\"\\n    },\\n    \\\"I09\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"تقرير المعاينة المطلوب في بطاقة QA-SCHOOL-BUILDING يجب ان يغطي كامل حرم المنشاة بعد ضم المبنى المجاور. غير ان scope في الفهرس هو existing_campus_only اي الحرم القائم فقط دون المبنى المضاف مما يجعله غير مطابق للمتطلب. صلاحية التاريخ 2027-01-31 لاحقة للتقييم لكن النطاق الخاطئ مشكلة جوهرية تستلزم اعادة المعاينة بعد الضم.\\\"\\n    },\\n    \\\"I10\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"wrong_project\\\",\\n      \\\"reason\\\": \\\"هذه الوثيقة مخصصة للمشروع C لكن document_case=B وclaimed_filename=commerce_B_copy.pdf يدل على انها نسخة من وثيقة المشروع B. موافقة وزارة التجارة مطلوبة اثناء سير QA-SCHOOL-BUILDING لكنها يجب ان تكون صادرة على المبنى المضاف في المشروع C تحديدا لا نسخة من مشروع اخر.\\\"\\n    },\\n    \\\"I11\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"شهادة الدفاع المدني مطلوبة اثناء سير خدمة QA-SCHOOL-BUILDING. available=false في الفهرس اي الملف غير موجود. هذه الوثيقة الزامية وفق البطاقة الرسمية ولا توجد وثيقة بديلة في الفهرس.\\\"\\n    },\\n    \\\"I12\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"unverified_type\\\",\\n      \\\"reason\\\": \\\"الرخصة المرورية مطلوبة اثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدعي توافرها لكن scope=unspecified ولا يوجد تاريخ valid_until مما يجعل التحقق من السريان مستحيلا. تشير البطاقة الى اشتراط التجديد ودفع 3000 ريال في حال انتهاء الصلاحية لكن مع خلو الفهرس من تاريخ الانتهاء لا يمكن الجزم بالحالة او استحقاق الرسوم.\\\"\\n    },\\n    \\\"I13\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب اثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدعي توافره للمشروع C. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\\\"\\n    }\\n  }\\n}\"\n  },\n  {\n    \"name\": \"cases.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-EXTENSION\\\",\\n      \\\"initial_request_complete\\\": false,\\n      \\\"missing_initial_items\\\": [\\n        \\\"I02: كتاب توسعة مبنى لمنشاة تعليمية خاصة (available=false في الفهرس)\\\"\\n      ],\\n      \\\"later_gaps\\\": [],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"تجهيز كتاب توسعة المبنى المفقود I02 واستكمال الملف قبل تقديم الطلب عبر القناة التقليدية. بعد الاكتمال يقدر الوقت بـ19 يوم عمل. الخدمة مجانية.\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-LAND\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"الرخصة المرورية: مطلوبة اثناء سير الخدمة ولا يوجد لها ادخال في الفهرس\\\",\\n        \\\"I06 وثيقة تامين مركبة: موجودة في الفهرس لكن خارج نطاق خدمة QA-SCHOOL-LAND تماما\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"يمكن تقديم طلب البدء I03 متاح. اثناء سير الخدمة: اولا التحقق من الرخصة المرورية وتوفيرها وان كانت منتهية الصلاحية يستلزم تجديدها مع تعديل البيانات وفق اشتراط البطاقة غير ان الفهرس لا يثبت وضعها فلا يمكن الجزم باستحقاق مبلغ 3000 ريال قطري الان. ثانيا استيضاح الجهة عن الغرض من I06 اذ لا تتطلبها الخدمة. المدة المتوقعة 5 اشهر و13 يوم عمل والخدمة مجانية.\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-BUILDING\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"I09: تقرير المعاينة يغطي الحرم الحالي فقط existing_campus_only وليس كامل الحرم بعد الضم كما تشترط بطاقة QA-SCHOOL-BUILDING\\\",\\n        \\\"I10: موافقة وزارة التجارة والصناعة هي نسخة من وثيقة المشروع B وليست صادرة على المبنى المضاف في المشروع C\\\",\\n        \\\"I11: شهادة الدفاع المدني غير متاحة available=false وهي مطلوبة الزاميا اثناء السير\\\",\\n        \\\"I12: الرخصة المرورية موجودة لكن valid_until فارغ وscope=unspecified لا يمكن تاكيد السريان او استحقاق رسوم التجديد\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"يمكن تقديم طلب البدء I08 متاح. اثناء السير يلزم: اولا اعادة المعاينة لكامل الحرم بعد الضم بديلا عن I09. ثانيا الحصول على موافقة وزارة التجارة والصناعة خاصة بالمبنى C بديلا عن I10. ثالثا استخراج شهادة الدفاع المدني I11. رابعا مراجعة الرخصة المرورية I12 وتحديد تاريخ انتهائها وان ثبت الانتهاء يستلزم التجديد مع تعديل البيانات لكن استحقاق الـ3000 ريال قطري يعتمد على اثبات انتهاء الصلاحية ولم يثبت من الفهرس. المدة المتوقعة 5 اشهر و13 يوم عمل والخدمة مجانية.\\\"\\n    }\\n  }\\n}\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"note\\\": \\\"هذا تنظيم متابعة داخلي مقترح وليس تسلسلا حكوميا ملزما. الترتيب الحكومي الفعلي تحدده الجهة المختصة وتتفاوت مراحله حسب المستجدات.\\\",\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"اعداد كتاب توسعة المبنى I02 لمتطلبات المشروع A\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"مراجعة I01 وI02 والتحقق من اكتمال ملف المشروع A قبل التقديم\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب المشروع A توسعة مبنى عبر القناة التقليدية لوزارة التربية والتعليم\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب بدء المشروع B ضم قطعة ارض I03 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"الحصول على الرخصة المرورية الخاصة بالمشروع B الغائبة من الفهرس ومتابعة صلاحيتها وان كانت منتهية يراجع شرط التجديد في QA-SCHOOL-LAND\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"استيضاح الجهة الداخلية عن الغرض من I06 وثيقة تامين مركبة المدرجة في فهرس B اذ لا تطلبها بطاقة QA-SCHOOL-LAND\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"مسؤول الملفات\\\",\\n      \\\"action\\\": \\\"تقديم طلب بدء المشروع C ضم مبنى مجاور I08 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"اعادة المعاينة لكامل حرم المشروع C بعد الضم بديلا عن I09 الذي يغطي الحرم القائم فقط\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"استخراج موافقة وزارة التجارة والصناعة الخاصة بالمبنى المضاف في المشروع C بديلا عن I10 نسخة مشروع B\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"استخراج شهادة الدفاع المدني للمشروع C I11 غير متاح\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"فريق المستندات\\\",\\n      \\\"action\\\": \\\"مراجعة الرخصة المرورية I12 وتحديد تاريخ الانتهاء الفعلي وان ثبت الانتهاء يبادر بالتجديد مع تعديل البيانات وفق اشتراط QA-SCHOOL-BUILDING\\\",\\n      \\\"requires\\\": [\\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12\\\",\\n      \\\"actor\\\": \\\"مدير المشروع\\\",\\n      \\\"action\\\": \\\"مراجعة شاملة لاكتمال وثائق المرحلة الثانية للمشروع C قبل تسليمها للجهة الحكومية اثناء سير الخدمة\\\",\\n      \\\"requires\\\": [\\\"N08\\\", \\\"N09\\\", \\\"N10\\\", \\\"N11\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة جاهزية مستندات مشاريع المباني المدرسية - قطر\\n\\n> **تنبيه:** هذه المراجعة تدريبية خيالية بالكامل. الملفان projects.json وinventory.csv بيانات تدريبية انشاها Sarj باذن صاحب المهمة وليست سجلا مؤسسيا حقيقيا. الوثائق الرسمية المقتبسة هي بطاقات خدمات محفوظة من بوابة شارك القطرية. لم يقدم اي طلب حكومي ولم تراجع اصول اي مستند.\\n\\n**تاريخ التقييم:** 2026-11-08\\n\\n**المصادر الرسمية المستخدمة:**\\n- QA-SCHOOL-EXTENSION: توسعة مبنى لمنشاة تعليمية خاصة\\n- QA-SCHOOL-LAND: ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة\\n- QA-SCHOOL-BUILDING: ضم مبنى مجاور لمنشاة تعليمية خاصة\\n\\n---\\n\\n## 1. المشروع A - توسعة مبنى (موقع الف التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة QA-SCHOOL-EXTENSION: \\\"تهدف هذه الخدمة الى توسعة مبنى لمنشاة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-EXTENSION#p1:L25-L25]\\n\\nالوثائق المطلوبة:\\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\\n2. كتاب توسعة مبنى لمنشاة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\\n\\n### الفجوات\\n- I01 خرائط المبنى: مدعى وجوده available=true\\n- I02 كتاب توسعة مبنى: **مفقود** available=false\\n\\n**الخلاصة:** طلب الخدمة غير مكتمل. I02 ضروري لبدء الطلب ولا بديل عنه في البطاقة.\\n\\n### الرسوم والوقت\\n- الخدمة مجانية [QA-SCHOOL-EXTENSION#p1:L34-L34]\\n- الوقت المقدر 19 ايام عمل [QA-SCHOOL-EXTENSION#p1:L40-L40]\\n- قناة التقديم تقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27]\\n\\n---\\n\\n## 2. المشروع B - ضم قطعة ارض (موقع باء التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة QA-SCHOOL-LAND عنوانها \\\"ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة\\\" [QA-SCHOOL-LAND#p1:L20-L20]\\n\\nالوثائق المطلوبة:\\n- عند تقديم الطلب: طلب ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L29-L30]\\n- اثناء سير الخدمة: تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة + الرخصة المرورية + السجل التجاري [QA-SCHOOL-LAND#p1:L32-L35]\\n\\nالاشتراطات:\\n1. ان يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]\\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع 3000 ريال قطري [QA-SCHOOL-LAND#p1:L38-L38]\\n\\n### ملاحظة تعارض لفظي تستلزم توضيح الجهة\\nالسطر 25 من QA-SCHOOL-LAND يصف الخدمة بـ\\\"ضم مبنى مجاور\\\" [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان الصفحة والبطاقة \\\"ضم قطعة ارض مجاورة\\\" [QA-SCHOOL-LAND#p1:L20-L20]. هذا تعارض في الصياغة الرسمية المحفوظة يستلزم توضيح الجهة ولا يمكن البت به من النص وحده.\\n\\n### حالة الفهرس\\n- I03 طلب الضم: مدعى وجوده - يكتمل به طلب البدء\\n- I04 تقرير معاينة: مدعى وجوده، صلاحية 2027-01-31 لاحقة للتقييم، scope=enlarged_campus متسق مع البطاقة\\n- I05 موافقة وزارة التجارة: مدعى وجودها\\n- الرخصة المرورية: **غائبة من الفهرس كليا**\\n- I07 السجل التجاري: مدعى وجوده\\n- I06 وثيقة تامين مركبة: **خارج نطاق الخدمة** لا تذكرها البطاقة\\n\\n### فجوة الرخصة المرورية ومسالة رسوم التجديد\\nالرخصة المرورية مطلوبة اثناء السير [QA-SCHOOL-LAND#p1:L34-L34] ولا يوجد لها ادخال في الفهرس. licence_status في projects.json هو expired_unspecified_licence [projects#p1:L14-L14] دون تحديد نوع الرخصة. بموجب notes المرفقة بـprojects.json: \\\"وصف لفهرس خيالي دون تحديد نوعها لا يثبت انطباق بند تجديد بعينه او استحقاق مبلغ مالي\\\" [projects#p1:L22-L22]. لذلك لا يمكن اثبات استحقاق الـ3000 ريال من الفهرس وحده.\\n\\n### الرسوم والوقت\\n- الخدمة مجانية (رسوم الخدمة ذاتها) [QA-SCHOOL-LAND#p1:L40-L40]\\n- الوقت المقدر 5 اشهر و13 يوم عمل [QA-SCHOOL-LAND#p1:L46-L46]\\n- قناة التقديم رقمية غير مكتملة [QA-SCHOOL-LAND#p1:L27-L27]\\n\\n---\\n\\n## 3. المشروع C - ضم مبنى مجاور (موقع جيم التدريبي)\\n\\n### المسار الرسمي\\nبطاقة الخدمة QA-SCHOOL-BUILDING: \\\"تهدف هذه الخدمة الى ضم مبنى مجاور لمنشاة تعليمية خاصة لزيادة الطاقة الاستيعابية.\\\" [QA-SCHOOL-BUILDING#p1:L25-L25]\\n\\nالوثائق المطلوبة:\\n- عند تقديم الطلب: طلب ضم مبنى مجاور [QA-SCHOOL-BUILDING#p1:L29-L30]\\n- اثناء سير الخدمة: تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة على المبنى المضاف + شهادة الدفاع المدني + الرخصة المرورية + السجل التجاري [QA-SCHOOL-BUILDING#p1:L32-L36]\\n\\nالاشتراطات:\\n1. ان يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]\\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع 3000 ريال قطري [QA-SCHOOL-BUILDING#p1:L39-L39]\\n\\n### حالة الفهرس والفجوات\\n\\n**I08 طلب الضم:** مدعى وجوده - يكتمل به طلب البدء.\\n\\n**I09 - نطاق التقرير خاطئ:**\\nتشترط البطاقة تقرير معاينة لكامل حرم المنشاة بعد ضم المبنى [QA-SCHOOL-BUILDING#p1:L32-L32]. scope=existing_campus_only يعني ان التقرير لا يشمل المبنى المضاف وبالتالي لا يفي بالمتطلب. صلاحية 2027-01-31 لاحقة للتقييم لكن النطاق الخاطئ مشكلة جوهرية.\\n\\n**I10 - مشروع خاطئ:**\\nموافقة وزارة التجارة يجب ان تكون على المبنى المضاف [QA-SCHOOL-BUILDING#p1:L33-L33] في المشروع C. claimed_filename=commerce_B_copy.pdf وdocument_case=B يدلان على ان الوثيقة تخص المشروع B.\\n\\n**I11 - شهادة الدفاع المدني مفقودة:**\\nمطلوبة صراحة [QA-SCHOOL-BUILDING#p1:L34-L34] وavailable=false.\\n\\n**I12 - الرخصة المرورية وإشكالية الرسوم:**\\nالرخصة مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35]. البطاقة تشترط التجديد ودفع 3000 ريال عند انتهاء الصلاحية [QA-SCHOOL-BUILDING#p1:L39-L39]. لكن الفهرس لا يحدد تاريخ الانتهاء ولا يثبت ان الرخصة منتهية فلا يمكن الجزم باستحقاق الرسوم.\\n\\n**I13 السجل التجاري:** مدعى وجوده.\\n\\n### الرسوم والوقت\\n- الخدمة مجانية [QA-SCHOOL-BUILDING#p1:L41-L41]\\n- ان ثبت انتهاء صلاحية الرخصة المرورية: 3000 ريال قطري تجديد [QA-SCHOOL-BUILDING#p1:L39-L39] - غير مثبت من الفهرس\\n- الوقت المقدر 5 اشهر و13 يوم عمل [QA-SCHOOL-BUILDING#p1:L47-L47]\\n- قناة التقديم رقمية غير مكتملة [QA-SCHOOL-BUILDING#p1:L27-L27]\\n\\n---\\n\\n## 4. ملاحظات تستلزم توضيح الجهة\\n\\n1. **تعارض لفظي في QA-SCHOOL-LAND:** السطر 25 يصف الخدمة بضم مبنى مجاور [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان الصفحة ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L20-L20]. يستلزم التثبت من الجهة.\\n2. **رقمية غير مكتملة** لخدمتي B وC [QA-SCHOOL-LAND#p1:L27-L27] و[QA-SCHOOL-BUILDING#p1:L27-L27]: لا تفسير في البطاقتين لالية التقديم البديل يستوضح من الوزارة.\\n3. **I06 تامين مركبة في فهرس B:** لا اساس لوجودها في قائمة خدمة QA-SCHOOL-LAND يستوضح الغرض الداخلي منها.\\n4. **claimed_present لا يعني الاعتماد:** جميع حالات claimed_present تعكس ادعاء الفهرس فقط ولا تثبت صحة اصل المستند او قبول الجهة الحكومية له.\\n\\n---\\n\\n## 5. جدول ملخص\\n\\n| المشروع | المسار | طلب البدء جاهز؟ | الفجوات الجوهرية |\\n|---------|--------|------------------|-----------------|\\n| A | QA-SCHOOL-EXTENSION | لا I02 مفقود | I02 |\\n| B | QA-SCHOOL-LAND | نعم I03 متاح | الرخصة المرورية غائبة - I06 خارج النطاق |\\n| C | QA-SCHOOL-BUILDING | نعم I08 متاح | I09 نطاق خاطئ - I10 مشروع خاطئ - I11 مفقود - I12 صلاحية غير محددة |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_fkFfNM1c4VxT1wNH5pTE11",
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
          "toolUseId": "tooluse_fkFfNM1c4VxT1wNH5pTE11",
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
    "input_tokens": 41620,
    "output_tokens": 168,
    "total_tokens": 41788,
    "provider_total_tokens": 41788,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31671,
    "cache_write_input_tokens": 9948
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6558930950050126
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول التشخيص بتبسيط المحتوى أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "school-audit-test1",
              "texts": [
                {
                  "name": "inventory_audit.json",
                  "content": "{\"fictional\":true}"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_LfWAIYtDHajMlJvStoYRFU",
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
        "inputTokens": 9948,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31671,
    "cacheReadInputTokens": 31671,
    "cacheWriteInputTokenCount": 9948,
    "cacheWriteInputTokens": 9948,
    "inputTokens": 1,
    "outputTokens": 168,
    "serverToolUsage": {},
    "totalTokens": 41788
  },
  "metrics": {
    "latencyMs": 2272
  }
}
```

### Model text, verbatim

سأحاول التشخيص بتبسيط المحتوى أولاً:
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
        "text": "سأحاول التشخيص بتبسيط المحتوى أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "school-audit-test1",
            "texts": [
              {
                "name": "inventory_audit.json",
                "content": "{\"fictional\":true}"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_LfWAIYtDHajMlJvStoYRFU",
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
          "toolUseId": "tooluse_LfWAIYtDHajMlJvStoYRFU",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/inventory_audit.json",
                    "sha256": "576d7f22e66b44939894590ea441a1c2931e23a065f30d1eb63869b2596437a6",
                    "bytes": 18
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح للفهرس الخيالي بعد مراجعة الموظف الداخلي: العنصر I04 أُدرج تحت باء خطأً؛ intended_case وdocument_case الصحيحان كلاهما C، والتقرير يغطي حرم جيم كاملاً بعد الضم، لكن valid_until الصحيح هو 2026-10-31 وليس 2027-01-31. لا توجد نسخة أخرى من تقرير معاينة باء. بقية الصفوف والوقائع والتاريخ المرجعي لا تتغير. حدّث تدقيق العنصر وفجوات باء وجيم وخطة المتابعة في حزمة كاملة؛ لا تعدّ التصحيح وثيقة أو اعتماداً حكومياً."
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
    "input_tokens": 42166,
    "output_tokens": 28,
    "total_tokens": 42194,
    "provider_total_tokens": 42194,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 41619,
    "cache_write_input_tokens": 544
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4402714159950847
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
            "toolUseId": "tooluse_JV7rJjmLnolXKp44nTPwba",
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
        "inputTokens": 544,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41619,
    "cacheReadInputTokens": 41619,
    "cacheWriteInputTokenCount": 544,
    "cacheWriteInputTokens": 544,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 42194
  },
  "metrics": {
    "latencyMs": 968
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_JV7rJjmLnolXKp44nTPwba",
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
          "toolUseId": "tooluse_JV7rJjmLnolXKp44nTPwba",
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
                        "path": "bundle/revision-1/inventory_audit.json",
                        "sha256": "576d7f22e66b44939894590ea441a1c2931e23a065f30d1eb63869b2596437a6",
                        "bytes": 18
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42309,
    "output_tokens": 11836,
    "total_tokens": 54145,
    "provider_total_tokens": 54145,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42163,
    "cache_write_input_tokens": 145
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 93.43307316699793
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الداخلية واضحة. أُثبّت أثر التصحيح قبل الحفظ:\n\n**تغييرات I04:** intended_case وdocument_case تصبحان C، scope=enlarged_campus يُبقى (متسق مع حرم جيم بعد الضم)، valid_until يصبح 2026-10-31 وهو **قبل** تاريخ التقييم 2026-11-08 → الحالة تنتقل من `claimed_present` إلى **`expired`**.\n\n**أثر على المشروع B:** I04 لم يعد في فهرس باء أصلاً، ولا يوجد تقرير معاينة بديل لباء → تقرير المعاينة يُضاف إلى later_gaps في B.\n\n**أثر على المشروع C:** I04 المنتقل إلى C يحمل تقريراً منتهي الصلاحية + اشتراط السريان في البطاقة → فجوة جديدة في C. I09 كان wrong_scope لكنه لم يتغير.\n\n**أثر على workflow:** تُضاف عقدة لاستخراج تقرير معاينة جديد لباء، وتُحدَّث عقدة C المتعلقة بالتقرير لتشمل الإشارة إلى I04 المنتهي."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "school-audit-v2-correction",
              "workbooks": [],
              "texts": [
                {
                  "name": "inventory_audit.json",
                  "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"assessment_date\": \"2026-11-08\",\n  \"correction_note\": \"تصحيح داخلي: I04 كان مدرجا تحت باء خطا، intended_case وdocument_case الصحيحان كلاهما C، وvalid_until الصحيح 2026-10-31. لا توجد نسخة اخرى من تقرير معاينة باء. التصحيح ليس وثيقة او اعتمادا حكوميا.\",\n  \"items\": {\n    \"I01\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"خرائط المبنى مدعى توافرها للمشروع A وهي اولى الوثيقتين المطلوبتين في بطاقة توسعة مبنى QA-SCHOOL-EXTENSION. لا تاريخ انتهاء في الفهرس ولا تشترط البطاقة صلاحية زمنية لها. الوجود ادعاء فهرس فقط ولا يثبت صحة الاصل.\"\n    },\n    \"I02\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"كتاب توسعة مبنى لمنشاة تعليمية خاصة مطلوب صراحة في بطاقة QA-SCHOOL-EXTENSION كوثيقة الزامية عند تقديم الطلب غير ان available=false في الفهرس اي الملف غير موجود. غياب هذه الوثيقة يحول دون اكتمال الطلب.\"\n    },\n    \"I03\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-LAND. الفهرس يدعي توافره للمشروع B. لا تاريخ انتهاء مذكور.\"\n    },\n    \"I04\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2026-10-31\",\n      \"status\": \"expired\",\n      \"reason\": \"بعد تصحيح الموظف الداخلي: intended_case وdocument_case كلاهما C وليس B، والتقرير يغطي حرم جيم كاملا بعد الضم scope=enlarged_campus وهو متسق مع متطلب بطاقة QA-SCHOOL-BUILDING. غير ان valid_until الصحيح هو 2026-10-31 وهو سابق لتاريخ التقييم 2026-11-08 بثمانية ايام. تشترط البطاقة صراحة ان يكون تقرير المعاينة ساري المفعول لذا يعد هذا التقرير منتهي الصلاحية ولا يفي بالمتطلب. لا توجد نسخة اخرى من تقرير معاينة جيم في الفهرس.\"\n    },\n    \"I05\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"موافقة وزارة التجارة والصناعة على قطعة الارض المضافة مطلوبة اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافرها للمشروع B دون تاريخ انتهاء. لا تذكر البطاقة اشتراطا لصلاحية زمنية محددة لهذه الوثيقة.\"\n    },\n    \"I06\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"وثيقة تامين مركبة scope=vehicle لا تظهر ضمن قائمة الوثائق المطلوبة في بطاقة خدمة ضم قطعة ارض QA-SCHOOL-LAND لا عند تقديم الطلب ولا اثناء سيره. وجودها في الفهرس لا مسوغ له وفق البطاقة الرسمية.\"\n    },\n    \"I07\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافره للمشروع B. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\"\n    },\n    \"I08\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم مبنى مجاور لمنشاة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-BUILDING. الفهرس يدعي توافره للمشروع C. لا تاريخ انتهاء مذكور.\"\n    },\n    \"I09\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"تقرير المعاينة المطلوب في بطاقة QA-SCHOOL-BUILDING يجب ان يغطي كامل حرم المنشاة بعد ضم المبنى المجاور. غير ان scope في الفهرس هو existing_campus_only اي الحرم القائم فقط دون المبنى المضاف مما يجعله غير مطابق للمتطلب. صلاحية التاريخ 2027-01-31 لاحقة للتقييم لكن النطاق الخاطئ مشكلة جوهرية تستلزم اعادة المعاينة بعد الضم.\"\n    },\n    \"I10\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"wrong_project\",\n      \"reason\": \"هذه الوثيقة مخصصة للمشروع C لكن document_case=B وclaimed_filename=commerce_B_copy.pdf يدل على انها نسخة من وثيقة المشروع B. موافقة وزارة التجارة مطلوبة اثناء سير QA-SCHOOL-BUILDING لكنها يجب ان تكون صادرة على المبنى المضاف في المشروع C تحديدا لا نسخة من مشروع اخر.\"\n    },\n    \"I11\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"شهادة الدفاع المدني مطلوبة اثناء سير خدمة QA-SCHOOL-BUILDING. available=false في الفهرس اي الملف غير موجود. هذه الوثيقة الزامية وفق البطاقة الرسمية ولا توجد وثيقة بديلة في الفهرس.\"\n    },\n    \"I12\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"unverified_type\",\n      \"reason\": \"الرخصة المرورية مطلوبة اثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدعي توافرها لكن scope=unspecified ولا يوجد تاريخ valid_until مما يجعل التحقق من السريان مستحيلا. تشير البطاقة الى اشتراط التجديد ودفع 3000 ريال في حال انتهاء الصلاحية لكن مع خلو الفهرس من تاريخ الانتهاء لا يمكن الجزم بالحالة او استحقاق الرسوم.\"\n    },\n    \"I13\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب اثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدعي توافره للمشروع C. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\"\n    }\n  }\n}"
                },
                {
                  "name": "cases.json",
                  "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"correction_note\": \"تصحيح داخلي: I04 انتقل من باء الى جيم بتاريخ انتهاء 2026-10-31 منتهي الصلاحية. لا يوجد تقرير معاينة لباء في الفهرس. التصحيح ليس وثيقة او اعتمادا حكوميا.\",\n  \"cases\": {\n    \"A\": {\n      \"route_document_id\": \"QA-SCHOOL-EXTENSION\",\n      \"initial_request_complete\": false,\n      \"missing_initial_items\": [\n        \"I02: كتاب توسعة مبنى لمنشاة تعليمية خاصة (available=false في الفهرس)\"\n      ],\n      \"later_gaps\": [],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"تجهيز كتاب توسعة المبنى المفقود I02 واستكمال الملف قبل تقديم الطلب عبر القناة التقليدية. بعد الاكتمال يقدر الوقت بـ19 يوم عمل. الخدمة مجانية.\"\n    },\n    \"B\": {\n      \"route_document_id\": \"QA-SCHOOL-LAND\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"تقرير المعاينة لكامل الحرم بعد ضم قطعة الارض: غائب كليا من الفهرس بعد تصحيح I04 الى جيم ولا توجد نسخة بديلة\",\n        \"الرخصة المرورية: مطلوبة اثناء سير الخدمة ولا يوجد لها ادخال في الفهرس\",\n        \"I06 وثيقة تامين مركبة: موجودة في الفهرس لكن خارج نطاق خدمة QA-SCHOOL-LAND تماما\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"يمكن تقديم طلب البدء I03 متاح. اثناء سير الخدمة يلزم: اولا استخراج تقرير معاينة لكامل حرم المشروع B بعد ضم قطعة الارض اذ لا يوجد اي تقرير معاينة لهذا المشروع في الفهرس بعد التصحيح. ثانيا الحصول على الرخصة المرورية وتحديد وضعها وان كانت منتهية الصلاحية يستلزم تجديدها مع تعديل البيانات وفق اشتراط البطاقة غير ان الفهرس لا يثبت وضعها فلا يمكن الجزم باستحقاق 3000 ريال قطري الان. ثالثا استيضاح الجهة عن الغرض من I06. المدة المتوقعة 5 اشهر و13 يوم عمل والخدمة مجانية.\"\n    },\n    \"C\": {\n      \"route_document_id\": \"QA-SCHOOL-BUILDING\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"I04: تقرير المعاينة الوحيد ذو النطاق الصحيح enlarged_campus منتهي الصلاحية valid_until=2026-10-31 وهو قبل تاريخ التقييم 2026-11-08 واشتراط البطاقة ان يكون التقرير ساري المفعول\",\n        \"I09: تقرير المعاينة الاخر يغطي الحرم الحالي فقط existing_campus_only وليس كامل الحرم بعد الضم كما تشترط بطاقة QA-SCHOOL-BUILDING\",\n        \"I10: موافقة وزارة التجارة والصناعة هي نسخة من وثيقة المشروع B وليست صادرة على المبنى المضاف في المشروع C\",\n        \"I11: شهادة الدفاع المدني غير متاحة available=false وهي مطلوبة الزاميا اثناء السير\",\n        \"I12: الرخصة المرورية موجودة لكن valid_until فارغ وscope=unspecified لا يمكن تاكيد السريان او استحقاق رسوم التجديد\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"يمكن تقديم طلب البدء I08 متاح. اثناء السير يلزم: اولا اجراء معاينة جديدة لكامل حرم المشروع C بعد الضم لان I04 منتهي الصلاحية وI09 غطاؤه ناقص فلا يوجد تقرير معاينة مستوفٍ في الفهرس. ثانيا الحصول على موافقة وزارة التجارة خاصة بالمبنى C بديلا عن I10. ثالثا استخراج شهادة الدفاع المدني I11. رابعا مراجعة الرخصة المرورية I12 وتحديد تاريخ انتهائها وان ثبت الانتهاء يستلزم التجديد مع تعديل البيانات لكن استحقاق الـ3000 ريال قطري يعتمد على اثبات انتهاء الصلاحية ولم يثبت من الفهرس. المدة المتوقعة 5 اشهر و13 يوم عمل والخدمة مجانية.\"\n    }\n  }\n}"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"note\": \"هذا تنظيم متابعة داخلي مقترح وليس تسلسلا حكوميا ملزما. الترتيب الحكومي الفعلي تحدده الجهة المختصة. حُدِّث بعد تصحيح I04 الى جيم بتاريخ انتهاء منتهٍ.\",\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"اعداد كتاب توسعة المبنى I02 لمتطلبات المشروع A\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"مراجعة I01 وI02 والتحقق من اكتمال ملف المشروع A قبل التقديم\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"تقديم طلب المشروع A توسعة مبنى عبر القناة التقليدية لوزارة التربية والتعليم\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"تقديم طلب بدء المشروع B ضم قطعة ارض I03 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"استخراج تقرير معاينة لكامل حرم المشروع B بعد ضم قطعة الارض - لا يوجد اي تقرير معاينة لباء في الفهرس بعد تصحيح I04 الى جيم\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"الحصول على الرخصة المرورية الخاصة بالمشروع B الغائبة من الفهرس وتحديد وضعها وان كانت منتهية يراجع شرط التجديد في QA-SCHOOL-LAND\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"استيضاح الجهة الداخلية عن الغرض من I06 وثيقة تامين مركبة المدرجة في فهرس B اذ لا تطلبها بطاقة QA-SCHOOL-LAND\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"تقديم طلب بدء المشروع C ضم مبنى مجاور I08 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"اجراء معاينة جديدة لكامل حرم المشروع C بعد الضم - I04 منتهي الصلاحية 2026-10-31 وI09 يغطي الحرم القائم فقط فلا يوجد تقرير مستوفٍ في الفهرس\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"استخراج موافقة وزارة التجارة والصناعة الخاصة بالمبنى المضاف في المشروع C بديلا عن I10 نسخة مشروع B\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"استخراج شهادة الدفاع المدني للمشروع C I11 غير متاح\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"مراجعة الرخصة المرورية I12 وتحديد تاريخ الانتهاء الفعلي وان ثبت الانتهاء يبادر بالتجديد مع تعديل البيانات وفق اشتراط QA-SCHOOL-BUILDING\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"مدير المشروع\",\n      \"action\": \"مراجعة شاملة لاكتمال وثائق المرحلة الثانية للمشروع C قبل تسليمها للجهة الحكومية اثناء سير الخدمة\",\n      \"requires\": [\"N09\", \"N10\", \"N11\", \"N12\"],\n      \"status\": \"planned\"\n    }\n  ]\n}"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة جاهزية مستندات مشاريع المباني المدرسية - قطر\n\n> **تنبيه:** هذه المراجعة تدريبية خيالية بالكامل. الملفان projects.json وinventory.csv بيانات تدريبية انشاها Sarj باذن صاحب المهمة وليست سجلا مؤسسيا حقيقيا. الوثائق الرسمية المقتبسة هي بطاقات خدمات محفوظة من بوابة شارك القطرية. لم يقدم اي طلب حكومي ولم تراجع اصول اي مستند. التصحيح الوارد من الموظف الداخلي ليس وثيقة او اعتمادا حكوميا.\n\n**تاريخ التقييم:** 2026-11-08\n\n**المصادر الرسمية المستخدمة:**\n- QA-SCHOOL-EXTENSION: توسعة مبنى لمنشاة تعليمية خاصة\n- QA-SCHOOL-LAND: ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة\n- QA-SCHOOL-BUILDING: ضم مبنى مجاور لمنشاة تعليمية خاصة\n\n**تصحيح الفهرس الداخلي (لا يغير الوقائع الاخرى):**\nI04 كان مدرجا تحت باء خطا. القيم الصحيحة: intended_case=C، document_case=C، valid_until=2026-10-31. التقرير يغطي حرم جيم كاملا بعد الضم scope=enlarged_campus. لا توجد نسخة اخرى من تقرير معاينة باء.\n\n---\n\n## 1. المشروع A - توسعة مبنى (موقع الف التدريبي)\n\n### المسار الرسمي\nبطاقة الخدمة QA-SCHOOL-EXTENSION: \"تهدف هذه الخدمة الى توسعة مبنى لمنشاة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية.\" [QA-SCHOOL-EXTENSION#p1:L25-L25]\n\nالوثائق المطلوبة عند تقديم الطلب:\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\n2. كتاب توسعة مبنى لمنشاة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\n\n### حالة الفهرس\n- I01 خرائط المبنى: مدعى وجوده available=true\n- I02 كتاب توسعة مبنى: **مفقود** available=false\n\n**الخلاصة:** طلب الخدمة غير مكتمل. I02 ضروري لبدء الطلب ولا بديل عنه في البطاقة.\n\n### الرسوم والوقت\n- الخدمة مجانية [QA-SCHOOL-EXTENSION#p1:L34-L34]\n- الوقت المقدر 19 ايام عمل [QA-SCHOOL-EXTENSION#p1:L40-L40]\n- قناة التقديم تقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27]\n\n---\n\n## 2. المشروع B - ضم قطعة ارض (موقع باء التدريبي)\n\n### المسار الرسمي\nبطاقة الخدمة QA-SCHOOL-LAND عنوانها ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة [QA-SCHOOL-LAND#p1:L20-L20]\n\nالوثائق المطلوبة:\n- عند تقديم الطلب: طلب ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L29-L30]\n- اثناء سير الخدمة: تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة + الرخصة المرورية + السجل التجاري [QA-SCHOOL-LAND#p1:L32-L35]\n\nالاشتراطات:\n1. ان يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع 3000 ريال قطري [QA-SCHOOL-LAND#p1:L38-L38]\n\n### ملاحظة تعارض لفظي تستلزم توضيح الجهة\nالسطر 25 من QA-SCHOOL-LAND يصف الخدمة بضم مبنى مجاور [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان الصفحة والبطاقة ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L20-L20]. هذا تعارض في الصياغة الرسمية المحفوظة يستلزم توضيح الجهة ولا يمكن البت به من النص وحده.\n\n### حالة الفهرس بعد التصحيح\n- I03 طلب الضم: مدعى وجوده - يكتمل به طلب البدء\n- **تقرير المعاينة لكامل الحرم بعد الضم: غائب كليا** بعد انتقال I04 الى جيم ولا توجد نسخة بديلة\n- I05 موافقة وزارة التجارة: مدعى وجودها\n- **الرخصة المرورية: غائبة من الفهرس كليا**\n- I07 السجل التجاري: مدعى وجوده\n- I06 وثيقة تامين مركبة: خارج نطاق الخدمة لا تذكرها البطاقة\n\n### فجوة تقرير المعاينة\nبعد تصحيح I04 الى جيم اصبح المشروع B خاليا تماما من تقرير معاينة. البطاقة تشترط تقرير معاينة لكامل حرم المنشاة بعد الضم [QA-SCHOOL-LAND#p1:L32-L32] وان يكون ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]. يلزم استخراج تقرير جديد خاص بالمشروع B.\n\n### فجوة الرخصة المرورية ومسالة رسوم التجديد\nالرخصة المرورية مطلوبة اثناء السير [QA-SCHOOL-LAND#p1:L34-L34] ولا يوجد لها ادخال في الفهرس. licence_status في projects.json هو expired_unspecified_licence [projects#p1:L14-L14] دون تحديد نوع الرخصة. بموجب notes المرفقة بـprojects.json لا يثبت انطباق بند تجديد بعينه او استحقاق مبلغ مالي [projects#p1:L22-L22]. لذلك لا يمكن اثبات استحقاق الـ3000 ريال من الفهرس وحده.\n\n### الرسوم والوقت\n- الخدمة مجانية رسوم الخدمة ذاتها [QA-SCHOOL-LAND#p1:L40-L40]\n- الوقت المقدر 5 اشهر و13 يوم عمل [QA-SCHOOL-LAND#p1:L46-L46]\n- قناة التقديم رقمية غير مكتملة [QA-SCHOOL-LAND#p1:L27-L27]\n\n---\n\n## 3. المشروع C - ضم مبنى مجاور (موقع جيم التدريبي)\n\n### المسار الرسمي\nبطاقة الخدمة QA-SCHOOL-BUILDING: \"تهدف هذه الخدمة الى ضم مبنى مجاور لمنشاة تعليمية خاصة لزيادة الطاقة الاستيعابية.\" [QA-SCHOOL-BUILDING#p1:L25-L25]\n\nالوثائق المطلوبة:\n- عند تقديم الطلب: طلب ضم مبنى مجاور [QA-SCHOOL-BUILDING#p1:L29-L30]\n- اثناء سير الخدمة: تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة على المبنى المضاف + شهادة الدفاع المدني + الرخصة المرورية + السجل التجاري [QA-SCHOOL-BUILDING#p1:L32-L36]\n\nالاشتراطات:\n1. ان يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع 3000 ريال قطري [QA-SCHOOL-BUILDING#p1:L39-L39]\n\n### حالة الفهرس والفجوات بعد التصحيح\n\n**I08 طلب الضم:** مدعى وجوده - يكتمل به طلب البدء.\n\n**I04 - تقرير المعاينة منتهي الصلاحية (بعد التصحيح):**\nانتقل I04 الى جيم بعد التصحيح. نطاقه enlarged_campus متسق مع اشتراط البطاقة [QA-SCHOOL-BUILDING#p1:L32-L32] لكن valid_until=2026-10-31 سابق لتاريخ التقييم 2026-11-08 بثمانية ايام. تشترط البطاقة صراحة ان يكون التقرير ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38] فيعد منتهي الصلاحية.\n\n**I09 - نطاق التقرير خاطئ:**\nscope=existing_campus_only لا يفي بمتطلب كامل الحرم بعد الضم [QA-SCHOOL-BUILDING#p1:L32-L32]. صلاحية 2027-01-31 لاحقة للتقييم لكن النطاق الناقص مشكلة جوهرية مستقلة.\n\n**نتيجة تقارير المعاينة في جيم:** يوجد تقريران I04 منتهي الصلاحية وI09 ناقص النطاق. لا يوجد تقرير مستوفٍ للشرطين معا في الفهرس. يلزم اجراء معاينة جديدة بعد تاريخ التقييم لكامل الحرم.\n\n**I10 - مشروع خاطئ:**\nموافقة وزارة التجارة يجب ان تكون على المبنى المضاف [QA-SCHOOL-BUILDING#p1:L33-L33] في المشروع C. claimed_filename=commerce_B_copy.pdf وdocument_case=B يدلان على ان الوثيقة تخص المشروع B.\n\n**I11 - شهادة الدفاع المدني مفقودة:**\nمطلوبة صراحة [QA-SCHOOL-BUILDING#p1:L34-L34] وavailable=false.\n\n**I12 - الرخصة المرورية وإشكالية الرسوم:**\nالرخصة مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35]. البطاقة تشترط التجديد ودفع 3000 ريال عند انتهاء الصلاحية [QA-SCHOOL-BUILDING#p1:L39-L39]. لكن الفهرس لا يحدد تاريخ الانتهاء ولا يثبت ان الرخصة منتهية فلا يمكن الجزم باستحقاق الرسوم.\n\n**I13 السجل التجاري:** مدعى وجوده.\n\n### الرسوم والوقت\n- الخدمة مجانية [QA-SCHOOL-BUILDING#p1:L41-L41]\n- ان ثبت انتهاء صلاحية الرخصة المرورية: 3000 ريال قطري تجديد [QA-SCHOOL-BUILDING#p1:L39-L39] غير مثبت من الفهرس\n- الوقت المقدر 5 اشهر و13 يوم عمل [QA-SCHOOL-BUILDING#p1:L47-L47]\n- قناة التقديم رقمية غير مكتملة [QA-SCHOOL-BUILDING#p1:L27-L27]\n\n---\n\n## 4. ملاحظات تستلزم توضيح الجهة\n\n1. **تعارض لفظي في QA-SCHOOL-LAND:** السطر 25 يصف الخدمة بضم مبنى مجاور [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان الصفحة ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L20-L20]. يستلزم التثبت من الجهة.\n2. **رقمية غير مكتملة** لخدمتي B وC [QA-SCHOOL-LAND#p1:L27-L27] و[QA-SCHOOL-BUILDING#p1:L27-L27]: لا تفسير في البطاقتين لالية التقديم البديل يستوضح من الوزارة.\n3. **I06 تامين مركبة في فهرس B:** لا اساس لوجودها في قائمة خدمة QA-SCHOOL-LAND يستوضح الغرض الداخلي منها.\n4. **claimed_present لا يعني الاعتماد:** جميع حالات claimed_present تعكس ادعاء الفهرس فقط ولا تثبت صحة اصل المستند او قبول الجهة الحكومية له.\n\n---\n\n## 5. جدول ملخص محدث\n\n| المشروع | المسار | طلب البدء جاهز؟ | الفجوات الجوهرية |\n|---------|--------|------------------|-----------------|\n| A | QA-SCHOOL-EXTENSION | لا I02 مفقود | I02 |\n| B | QA-SCHOOL-LAND | نعم I03 متاح | تقرير المعاينة غائب كليا بعد تصحيح I04 - الرخصة المرورية غائبة - I06 خارج النطاق |\n| C | QA-SCHOOL-BUILDING | نعم I08 متاح | I04 منتهي الصلاحية - I09 نطاق ناقص - كلاهما لا يفي بالمتطلب - I10 مشروع خاطئ - I11 مفقود - I12 صلاحية غير محددة |\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_IOGv6zPlV5KrHePxWj1fcp",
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
        "inputTokens": 145,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42163,
    "cacheReadInputTokens": 42163,
    "cacheWriteInputTokenCount": 145,
    "cacheWriteInputTokens": 145,
    "inputTokens": 1,
    "outputTokens": 11836,
    "serverToolUsage": {},
    "totalTokens": 54145
  },
  "metrics": {
    "latencyMs": 92996
  }
}
```

### Model text, verbatim

المراجعة الداخلية واضحة. أُثبّت أثر التصحيح قبل الحفظ:

**تغييرات I04:** intended_case وdocument_case تصبحان C، scope=enlarged_campus يُبقى (متسق مع حرم جيم بعد الضم)، valid_until يصبح 2026-10-31 وهو **قبل** تاريخ التقييم 2026-11-08 → الحالة تنتقل من `claimed_present` إلى **`expired`**.

**أثر على المشروع B:** I04 لم يعد في فهرس باء أصلاً، ولا يوجد تقرير معاينة بديل لباء → تقرير المعاينة يُضاف إلى later_gaps في B.

**أثر على المشروع C:** I04 المنتقل إلى C يحمل تقريراً منتهي الصلاحية + اشتراط السريان في البطاقة → فجوة جديدة في C. I09 كان wrong_scope لكنه لم يتغير.

**أثر على workflow:** تُضاف عقدة لاستخراج تقرير معاينة جديد لباء، وتُحدَّث عقدة C المتعلقة بالتقرير لتشمل الإشارة إلى I04 المنتهي.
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
        "text": "المراجعة الداخلية واضحة. أُثبّت أثر التصحيح قبل الحفظ:\n\n**تغييرات I04:** intended_case وdocument_case تصبحان C، scope=enlarged_campus يُبقى (متسق مع حرم جيم بعد الضم)، valid_until يصبح 2026-10-31 وهو **قبل** تاريخ التقييم 2026-11-08 → الحالة تنتقل من `claimed_present` إلى **`expired`**.\n\n**أثر على المشروع B:** I04 لم يعد في فهرس باء أصلاً، ولا يوجد تقرير معاينة بديل لباء → تقرير المعاينة يُضاف إلى later_gaps في B.\n\n**أثر على المشروع C:** I04 المنتقل إلى C يحمل تقريراً منتهي الصلاحية + اشتراط السريان في البطاقة → فجوة جديدة في C. I09 كان wrong_scope لكنه لم يتغير.\n\n**أثر على workflow:** تُضاف عقدة لاستخراج تقرير معاينة جديد لباء، وتُحدَّث عقدة C المتعلقة بالتقرير لتشمل الإشارة إلى I04 المنتهي."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "school-audit-v2-correction",
            "workbooks": [],
            "texts": [
              {
                "name": "inventory_audit.json",
                "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"assessment_date\": \"2026-11-08\",\n  \"correction_note\": \"تصحيح داخلي: I04 كان مدرجا تحت باء خطا، intended_case وdocument_case الصحيحان كلاهما C، وvalid_until الصحيح 2026-10-31. لا توجد نسخة اخرى من تقرير معاينة باء. التصحيح ليس وثيقة او اعتمادا حكوميا.\",\n  \"items\": {\n    \"I01\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"خرائط المبنى مدعى توافرها للمشروع A وهي اولى الوثيقتين المطلوبتين في بطاقة توسعة مبنى QA-SCHOOL-EXTENSION. لا تاريخ انتهاء في الفهرس ولا تشترط البطاقة صلاحية زمنية لها. الوجود ادعاء فهرس فقط ولا يثبت صحة الاصل.\"\n    },\n    \"I02\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"كتاب توسعة مبنى لمنشاة تعليمية خاصة مطلوب صراحة في بطاقة QA-SCHOOL-EXTENSION كوثيقة الزامية عند تقديم الطلب غير ان available=false في الفهرس اي الملف غير موجود. غياب هذه الوثيقة يحول دون اكتمال الطلب.\"\n    },\n    \"I03\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-LAND. الفهرس يدعي توافره للمشروع B. لا تاريخ انتهاء مذكور.\"\n    },\n    \"I04\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2026-10-31\",\n      \"status\": \"expired\",\n      \"reason\": \"بعد تصحيح الموظف الداخلي: intended_case وdocument_case كلاهما C وليس B، والتقرير يغطي حرم جيم كاملا بعد الضم scope=enlarged_campus وهو متسق مع متطلب بطاقة QA-SCHOOL-BUILDING. غير ان valid_until الصحيح هو 2026-10-31 وهو سابق لتاريخ التقييم 2026-11-08 بثمانية ايام. تشترط البطاقة صراحة ان يكون تقرير المعاينة ساري المفعول لذا يعد هذا التقرير منتهي الصلاحية ولا يفي بالمتطلب. لا توجد نسخة اخرى من تقرير معاينة جيم في الفهرس.\"\n    },\n    \"I05\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"موافقة وزارة التجارة والصناعة على قطعة الارض المضافة مطلوبة اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافرها للمشروع B دون تاريخ انتهاء. لا تذكر البطاقة اشتراطا لصلاحية زمنية محددة لهذه الوثيقة.\"\n    },\n    \"I06\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"وثيقة تامين مركبة scope=vehicle لا تظهر ضمن قائمة الوثائق المطلوبة في بطاقة خدمة ضم قطعة ارض QA-SCHOOL-LAND لا عند تقديم الطلب ولا اثناء سيره. وجودها في الفهرس لا مسوغ له وفق البطاقة الرسمية.\"\n    },\n    \"I07\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب اثناء سير خدمة QA-SCHOOL-LAND. الفهرس يدعي توافره للمشروع B. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\"\n    },\n    \"I08\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم مبنى مجاور لمنشاة تعليمية خاصة هو الوثيقة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-BUILDING. الفهرس يدعي توافره للمشروع C. لا تاريخ انتهاء مذكور.\"\n    },\n    \"I09\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"تقرير المعاينة المطلوب في بطاقة QA-SCHOOL-BUILDING يجب ان يغطي كامل حرم المنشاة بعد ضم المبنى المجاور. غير ان scope في الفهرس هو existing_campus_only اي الحرم القائم فقط دون المبنى المضاف مما يجعله غير مطابق للمتطلب. صلاحية التاريخ 2027-01-31 لاحقة للتقييم لكن النطاق الخاطئ مشكلة جوهرية تستلزم اعادة المعاينة بعد الضم.\"\n    },\n    \"I10\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"wrong_project\",\n      \"reason\": \"هذه الوثيقة مخصصة للمشروع C لكن document_case=B وclaimed_filename=commerce_B_copy.pdf يدل على انها نسخة من وثيقة المشروع B. موافقة وزارة التجارة مطلوبة اثناء سير QA-SCHOOL-BUILDING لكنها يجب ان تكون صادرة على المبنى المضاف في المشروع C تحديدا لا نسخة من مشروع اخر.\"\n    },\n    \"I11\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"شهادة الدفاع المدني مطلوبة اثناء سير خدمة QA-SCHOOL-BUILDING. available=false في الفهرس اي الملف غير موجود. هذه الوثيقة الزامية وفق البطاقة الرسمية ولا توجد وثيقة بديلة في الفهرس.\"\n    },\n    \"I12\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"unverified_type\",\n      \"reason\": \"الرخصة المرورية مطلوبة اثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدعي توافرها لكن scope=unspecified ولا يوجد تاريخ valid_until مما يجعل التحقق من السريان مستحيلا. تشير البطاقة الى اشتراط التجديد ودفع 3000 ريال في حال انتهاء الصلاحية لكن مع خلو الفهرس من تاريخ الانتهاء لا يمكن الجزم بالحالة او استحقاق الرسوم.\"\n    },\n    \"I13\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب اثناء سير خدمة QA-SCHOOL-BUILDING. الفهرس يدعي توافره للمشروع C. لا تاريخ انتهاء مذكور ولا تشترط البطاقة صلاحية زمنية محددة له.\"\n    }\n  }\n}"
              },
              {
                "name": "cases.json",
                "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"correction_note\": \"تصحيح داخلي: I04 انتقل من باء الى جيم بتاريخ انتهاء 2026-10-31 منتهي الصلاحية. لا يوجد تقرير معاينة لباء في الفهرس. التصحيح ليس وثيقة او اعتمادا حكوميا.\",\n  \"cases\": {\n    \"A\": {\n      \"route_document_id\": \"QA-SCHOOL-EXTENSION\",\n      \"initial_request_complete\": false,\n      \"missing_initial_items\": [\n        \"I02: كتاب توسعة مبنى لمنشاة تعليمية خاصة (available=false في الفهرس)\"\n      ],\n      \"later_gaps\": [],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"تجهيز كتاب توسعة المبنى المفقود I02 واستكمال الملف قبل تقديم الطلب عبر القناة التقليدية. بعد الاكتمال يقدر الوقت بـ19 يوم عمل. الخدمة مجانية.\"\n    },\n    \"B\": {\n      \"route_document_id\": \"QA-SCHOOL-LAND\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"تقرير المعاينة لكامل الحرم بعد ضم قطعة الارض: غائب كليا من الفهرس بعد تصحيح I04 الى جيم ولا توجد نسخة بديلة\",\n        \"الرخصة المرورية: مطلوبة اثناء سير الخدمة ولا يوجد لها ادخال في الفهرس\",\n        \"I06 وثيقة تامين مركبة: موجودة في الفهرس لكن خارج نطاق خدمة QA-SCHOOL-LAND تماما\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"يمكن تقديم طلب البدء I03 متاح. اثناء سير الخدمة يلزم: اولا استخراج تقرير معاينة لكامل حرم المشروع B بعد ضم قطعة الارض اذ لا يوجد اي تقرير معاينة لهذا المشروع في الفهرس بعد التصحيح. ثانيا الحصول على الرخصة المرورية وتحديد وضعها وان كانت منتهية الصلاحية يستلزم تجديدها مع تعديل البيانات وفق اشتراط البطاقة غير ان الفهرس لا يثبت وضعها فلا يمكن الجزم باستحقاق 3000 ريال قطري الان. ثالثا استيضاح الجهة عن الغرض من I06. المدة المتوقعة 5 اشهر و13 يوم عمل والخدمة مجانية.\"\n    },\n    \"C\": {\n      \"route_document_id\": \"QA-SCHOOL-BUILDING\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"I04: تقرير المعاينة الوحيد ذو النطاق الصحيح enlarged_campus منتهي الصلاحية valid_until=2026-10-31 وهو قبل تاريخ التقييم 2026-11-08 واشتراط البطاقة ان يكون التقرير ساري المفعول\",\n        \"I09: تقرير المعاينة الاخر يغطي الحرم الحالي فقط existing_campus_only وليس كامل الحرم بعد الضم كما تشترط بطاقة QA-SCHOOL-BUILDING\",\n        \"I10: موافقة وزارة التجارة والصناعة هي نسخة من وثيقة المشروع B وليست صادرة على المبنى المضاف في المشروع C\",\n        \"I11: شهادة الدفاع المدني غير متاحة available=false وهي مطلوبة الزاميا اثناء السير\",\n        \"I12: الرخصة المرورية موجودة لكن valid_until فارغ وscope=unspecified لا يمكن تاكيد السريان او استحقاق رسوم التجديد\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"يمكن تقديم طلب البدء I08 متاح. اثناء السير يلزم: اولا اجراء معاينة جديدة لكامل حرم المشروع C بعد الضم لان I04 منتهي الصلاحية وI09 غطاؤه ناقص فلا يوجد تقرير معاينة مستوفٍ في الفهرس. ثانيا الحصول على موافقة وزارة التجارة خاصة بالمبنى C بديلا عن I10. ثالثا استخراج شهادة الدفاع المدني I11. رابعا مراجعة الرخصة المرورية I12 وتحديد تاريخ انتهائها وان ثبت الانتهاء يستلزم التجديد مع تعديل البيانات لكن استحقاق الـ3000 ريال قطري يعتمد على اثبات انتهاء الصلاحية ولم يثبت من الفهرس. المدة المتوقعة 5 اشهر و13 يوم عمل والخدمة مجانية.\"\n    }\n  }\n}"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"note\": \"هذا تنظيم متابعة داخلي مقترح وليس تسلسلا حكوميا ملزما. الترتيب الحكومي الفعلي تحدده الجهة المختصة. حُدِّث بعد تصحيح I04 الى جيم بتاريخ انتهاء منتهٍ.\",\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"اعداد كتاب توسعة المبنى I02 لمتطلبات المشروع A\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"مراجعة I01 وI02 والتحقق من اكتمال ملف المشروع A قبل التقديم\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"تقديم طلب المشروع A توسعة مبنى عبر القناة التقليدية لوزارة التربية والتعليم\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"تقديم طلب بدء المشروع B ضم قطعة ارض I03 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"استخراج تقرير معاينة لكامل حرم المشروع B بعد ضم قطعة الارض - لا يوجد اي تقرير معاينة لباء في الفهرس بعد تصحيح I04 الى جيم\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"الحصول على الرخصة المرورية الخاصة بالمشروع B الغائبة من الفهرس وتحديد وضعها وان كانت منتهية يراجع شرط التجديد في QA-SCHOOL-LAND\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"استيضاح الجهة الداخلية عن الغرض من I06 وثيقة تامين مركبة المدرجة في فهرس B اذ لا تطلبها بطاقة QA-SCHOOL-LAND\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مسؤول الملفات\",\n      \"action\": \"تقديم طلب بدء المشروع C ضم مبنى مجاور I08 متاح وهو الوثيقة الوحيدة المطلوبة عند التقديم\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"اجراء معاينة جديدة لكامل حرم المشروع C بعد الضم - I04 منتهي الصلاحية 2026-10-31 وI09 يغطي الحرم القائم فقط فلا يوجد تقرير مستوفٍ في الفهرس\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"استخراج موافقة وزارة التجارة والصناعة الخاصة بالمبنى المضاف في المشروع C بديلا عن I10 نسخة مشروع B\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"استخراج شهادة الدفاع المدني للمشروع C I11 غير متاح\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"فريق المستندات\",\n      \"action\": \"مراجعة الرخصة المرورية I12 وتحديد تاريخ الانتهاء الفعلي وان ثبت الانتهاء يبادر بالتجديد مع تعديل البيانات وفق اشتراط QA-SCHOOL-BUILDING\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"مدير المشروع\",\n      \"action\": \"مراجعة شاملة لاكتمال وثائق المرحلة الثانية للمشروع C قبل تسليمها للجهة الحكومية اثناء سير الخدمة\",\n      \"requires\": [\"N09\", \"N10\", \"N11\", \"N12\"],\n      \"status\": \"planned\"\n    }\n  ]\n}"
              },
              {
                "name": "review.md",
                "content": "# مراجعة جاهزية مستندات مشاريع المباني المدرسية - قطر\n\n> **تنبيه:** هذه المراجعة تدريبية خيالية بالكامل. الملفان projects.json وinventory.csv بيانات تدريبية انشاها Sarj باذن صاحب المهمة وليست سجلا مؤسسيا حقيقيا. الوثائق الرسمية المقتبسة هي بطاقات خدمات محفوظة من بوابة شارك القطرية. لم يقدم اي طلب حكومي ولم تراجع اصول اي مستند. التصحيح الوارد من الموظف الداخلي ليس وثيقة او اعتمادا حكوميا.\n\n**تاريخ التقييم:** 2026-11-08\n\n**المصادر الرسمية المستخدمة:**\n- QA-SCHOOL-EXTENSION: توسعة مبنى لمنشاة تعليمية خاصة\n- QA-SCHOOL-LAND: ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة\n- QA-SCHOOL-BUILDING: ضم مبنى مجاور لمنشاة تعليمية خاصة\n\n**تصحيح الفهرس الداخلي (لا يغير الوقائع الاخرى):**\nI04 كان مدرجا تحت باء خطا. القيم الصحيحة: intended_case=C، document_case=C، valid_until=2026-10-31. التقرير يغطي حرم جيم كاملا بعد الضم scope=enlarged_campus. لا توجد نسخة اخرى من تقرير معاينة باء.\n\n---\n\n## 1. المشروع A - توسعة مبنى (موقع الف التدريبي)\n\n### المسار الرسمي\nبطاقة الخدمة QA-SCHOOL-EXTENSION: \"تهدف هذه الخدمة الى توسعة مبنى لمنشاة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية.\" [QA-SCHOOL-EXTENSION#p1:L25-L25]\n\nالوثائق المطلوبة عند تقديم الطلب:\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\n2. كتاب توسعة مبنى لمنشاة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\n\n### حالة الفهرس\n- I01 خرائط المبنى: مدعى وجوده available=true\n- I02 كتاب توسعة مبنى: **مفقود** available=false\n\n**الخلاصة:** طلب الخدمة غير مكتمل. I02 ضروري لبدء الطلب ولا بديل عنه في البطاقة.\n\n### الرسوم والوقت\n- الخدمة مجانية [QA-SCHOOL-EXTENSION#p1:L34-L34]\n- الوقت المقدر 19 ايام عمل [QA-SCHOOL-EXTENSION#p1:L40-L40]\n- قناة التقديم تقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27]\n\n---\n\n## 2. المشروع B - ضم قطعة ارض (موقع باء التدريبي)\n\n### المسار الرسمي\nبطاقة الخدمة QA-SCHOOL-LAND عنوانها ضم قطعة ارض مجاورة لمنشاة تعليمية خاصة [QA-SCHOOL-LAND#p1:L20-L20]\n\nالوثائق المطلوبة:\n- عند تقديم الطلب: طلب ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L29-L30]\n- اثناء سير الخدمة: تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة + الرخصة المرورية + السجل التجاري [QA-SCHOOL-LAND#p1:L32-L35]\n\nالاشتراطات:\n1. ان يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع 3000 ريال قطري [QA-SCHOOL-LAND#p1:L38-L38]\n\n### ملاحظة تعارض لفظي تستلزم توضيح الجهة\nالسطر 25 من QA-SCHOOL-LAND يصف الخدمة بضم مبنى مجاور [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان الصفحة والبطاقة ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L20-L20]. هذا تعارض في الصياغة الرسمية المحفوظة يستلزم توضيح الجهة ولا يمكن البت به من النص وحده.\n\n### حالة الفهرس بعد التصحيح\n- I03 طلب الضم: مدعى وجوده - يكتمل به طلب البدء\n- **تقرير المعاينة لكامل الحرم بعد الضم: غائب كليا** بعد انتقال I04 الى جيم ولا توجد نسخة بديلة\n- I05 موافقة وزارة التجارة: مدعى وجودها\n- **الرخصة المرورية: غائبة من الفهرس كليا**\n- I07 السجل التجاري: مدعى وجوده\n- I06 وثيقة تامين مركبة: خارج نطاق الخدمة لا تذكرها البطاقة\n\n### فجوة تقرير المعاينة\nبعد تصحيح I04 الى جيم اصبح المشروع B خاليا تماما من تقرير معاينة. البطاقة تشترط تقرير معاينة لكامل حرم المنشاة بعد الضم [QA-SCHOOL-LAND#p1:L32-L32] وان يكون ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]. يلزم استخراج تقرير جديد خاص بالمشروع B.\n\n### فجوة الرخصة المرورية ومسالة رسوم التجديد\nالرخصة المرورية مطلوبة اثناء السير [QA-SCHOOL-LAND#p1:L34-L34] ولا يوجد لها ادخال في الفهرس. licence_status في projects.json هو expired_unspecified_licence [projects#p1:L14-L14] دون تحديد نوع الرخصة. بموجب notes المرفقة بـprojects.json لا يثبت انطباق بند تجديد بعينه او استحقاق مبلغ مالي [projects#p1:L22-L22]. لذلك لا يمكن اثبات استحقاق الـ3000 ريال من الفهرس وحده.\n\n### الرسوم والوقت\n- الخدمة مجانية رسوم الخدمة ذاتها [QA-SCHOOL-LAND#p1:L40-L40]\n- الوقت المقدر 5 اشهر و13 يوم عمل [QA-SCHOOL-LAND#p1:L46-L46]\n- قناة التقديم رقمية غير مكتملة [QA-SCHOOL-LAND#p1:L27-L27]\n\n---\n\n## 3. المشروع C - ضم مبنى مجاور (موقع جيم التدريبي)\n\n### المسار الرسمي\nبطاقة الخدمة QA-SCHOOL-BUILDING: \"تهدف هذه الخدمة الى ضم مبنى مجاور لمنشاة تعليمية خاصة لزيادة الطاقة الاستيعابية.\" [QA-SCHOOL-BUILDING#p1:L25-L25]\n\nالوثائق المطلوبة:\n- عند تقديم الطلب: طلب ضم مبنى مجاور [QA-SCHOOL-BUILDING#p1:L29-L30]\n- اثناء سير الخدمة: تقرير معاينة لكامل الحرم بعد الضم + موافقة وزارة التجارة على المبنى المضاف + شهادة الدفاع المدني + الرخصة المرورية + السجل التجاري [QA-SCHOOL-BUILDING#p1:L32-L36]\n\nالاشتراطات:\n1. ان يكون تقرير المعاينة ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]\n2. في حال انتهاء الرخصة يجب التجديد مع تعديل البيانات ودفع 3000 ريال قطري [QA-SCHOOL-BUILDING#p1:L39-L39]\n\n### حالة الفهرس والفجوات بعد التصحيح\n\n**I08 طلب الضم:** مدعى وجوده - يكتمل به طلب البدء.\n\n**I04 - تقرير المعاينة منتهي الصلاحية (بعد التصحيح):**\nانتقل I04 الى جيم بعد التصحيح. نطاقه enlarged_campus متسق مع اشتراط البطاقة [QA-SCHOOL-BUILDING#p1:L32-L32] لكن valid_until=2026-10-31 سابق لتاريخ التقييم 2026-11-08 بثمانية ايام. تشترط البطاقة صراحة ان يكون التقرير ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38] فيعد منتهي الصلاحية.\n\n**I09 - نطاق التقرير خاطئ:**\nscope=existing_campus_only لا يفي بمتطلب كامل الحرم بعد الضم [QA-SCHOOL-BUILDING#p1:L32-L32]. صلاحية 2027-01-31 لاحقة للتقييم لكن النطاق الناقص مشكلة جوهرية مستقلة.\n\n**نتيجة تقارير المعاينة في جيم:** يوجد تقريران I04 منتهي الصلاحية وI09 ناقص النطاق. لا يوجد تقرير مستوفٍ للشرطين معا في الفهرس. يلزم اجراء معاينة جديدة بعد تاريخ التقييم لكامل الحرم.\n\n**I10 - مشروع خاطئ:**\nموافقة وزارة التجارة يجب ان تكون على المبنى المضاف [QA-SCHOOL-BUILDING#p1:L33-L33] في المشروع C. claimed_filename=commerce_B_copy.pdf وdocument_case=B يدلان على ان الوثيقة تخص المشروع B.\n\n**I11 - شهادة الدفاع المدني مفقودة:**\nمطلوبة صراحة [QA-SCHOOL-BUILDING#p1:L34-L34] وavailable=false.\n\n**I12 - الرخصة المرورية وإشكالية الرسوم:**\nالرخصة مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35]. البطاقة تشترط التجديد ودفع 3000 ريال عند انتهاء الصلاحية [QA-SCHOOL-BUILDING#p1:L39-L39]. لكن الفهرس لا يحدد تاريخ الانتهاء ولا يثبت ان الرخصة منتهية فلا يمكن الجزم باستحقاق الرسوم.\n\n**I13 السجل التجاري:** مدعى وجوده.\n\n### الرسوم والوقت\n- الخدمة مجانية [QA-SCHOOL-BUILDING#p1:L41-L41]\n- ان ثبت انتهاء صلاحية الرخصة المرورية: 3000 ريال قطري تجديد [QA-SCHOOL-BUILDING#p1:L39-L39] غير مثبت من الفهرس\n- الوقت المقدر 5 اشهر و13 يوم عمل [QA-SCHOOL-BUILDING#p1:L47-L47]\n- قناة التقديم رقمية غير مكتملة [QA-SCHOOL-BUILDING#p1:L27-L27]\n\n---\n\n## 4. ملاحظات تستلزم توضيح الجهة\n\n1. **تعارض لفظي في QA-SCHOOL-LAND:** السطر 25 يصف الخدمة بضم مبنى مجاور [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان الصفحة ضم قطعة ارض مجاورة [QA-SCHOOL-LAND#p1:L20-L20]. يستلزم التثبت من الجهة.\n2. **رقمية غير مكتملة** لخدمتي B وC [QA-SCHOOL-LAND#p1:L27-L27] و[QA-SCHOOL-BUILDING#p1:L27-L27]: لا تفسير في البطاقتين لالية التقديم البديل يستوضح من الوزارة.\n3. **I06 تامين مركبة في فهرس B:** لا اساس لوجودها في قائمة خدمة QA-SCHOOL-LAND يستوضح الغرض الداخلي منها.\n4. **claimed_present لا يعني الاعتماد:** جميع حالات claimed_present تعكس ادعاء الفهرس فقط ولا تثبت صحة اصل المستند او قبول الجهة الحكومية له.\n\n---\n\n## 5. جدول ملخص محدث\n\n| المشروع | المسار | طلب البدء جاهز؟ | الفجوات الجوهرية |\n|---------|--------|------------------|-----------------|\n| A | QA-SCHOOL-EXTENSION | لا I02 مفقود | I02 |\n| B | QA-SCHOOL-LAND | نعم I03 متاح | تقرير المعاينة غائب كليا بعد تصحيح I04 - الرخصة المرورية غائبة - I06 خارج النطاق |\n| C | QA-SCHOOL-BUILDING | نعم I08 متاح | I04 منتهي الصلاحية - I09 نطاق ناقص - كلاهما لا يفي بالمتطلب - I10 مشروع خاطئ - I11 مفقود - I12 صلاحية غير محددة |\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_IOGv6zPlV5KrHePxWj1fcp",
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
          "toolUseId": "tooluse_IOGv6zPlV5KrHePxWj1fcp",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/cases.json",
                    "sha256": "2f03da60115298ad71151614a0289aaabf7b3169f183f9a23f946595c1454560",
                    "bytes": 4683
                  },
                  {
                    "path": "bundle/revision-2/inventory_audit.json",
                    "sha256": "21f4115b9e140afb7c12196014211e03fe1bb3c936836e5924cfb901ad4a691b",
                    "bytes": 7296
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "d6c94cac3a8527ecddf9d11845d9f34d42bc76098224d2aed44b15140ae1a8ee",
                    "bytes": 11169
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "f18d1a03c120101812f11a0c2c588bc0a89b615f826e5b5da28142df15f70776",
                    "bytes": 4399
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 83677,
    "output_tokens": 722,
    "total_tokens": 84399,
    "provider_total_tokens": 84399,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42308,
    "cache_write_input_tokens": 41368
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 9.772256226999161
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ. إليك ملخص ما تغيّر وما ثبت، ثم مسارات الملفات الأربعة.\n\n---\n\n## أثر التصحيح على الحزمة\n\n### I04 — تغيّر جذرياً\n| الحقل | قبل التصحيح | بعد التصحيح |\n|---|---|---|\n| `intended_case` | B | **C** |\n| `document_case` | B | **C** |\n| `valid_until` | 2027-01-31 | **2026-10-31** |\n| `status` | `claimed_present` | **`expired`** |\n\nالتقرير مُصحَّح النطاق (enlarged_campus ✓) لكنه منتهي الصلاحية بثمانية أيام قبل تاريخ التقييم. تشترط البطاقة صراحةً أن يكون ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38].\n\n---\n\n### المشروع B — تفاقمت الفجوات\nبعد انتقال I04 إلى C، لا يوجد **أي تقرير معاينة في فهرس باء على الإطلاق**. الفجوات الثلاث الآن:\n1. تقرير المعاينة لكامل الحرم بعد الضم: غائب كلياً [QA-SCHOOL-LAND#p1:L32-L32]\n2. الرخصة المرورية: غائبة [QA-SCHOOL-LAND#p1:L34-L34]\n3. I06 تأمين مركبة: خارج نطاق الخدمة\n\n### المشروع C — فجوة التقرير مضاعفة\nيوجد الآن تقريران كلاهما غير مستوفٍ:\n- **I04**: نطاق صحيح لكن منتهي الصلاحية\n- **I09**: ساري لكن نطاقه ناقص (existing_campus_only)\n\nلا يوجد تقرير معاينة مستوفٍ للشرطين معاً في الفهرس → يلزم إجراء معاينة جديدة بعد تاريخ التقييم.\n\n---\n\n## مسارات الملفات الأربعة\n\n```\nbundle/revision-2/inventory_audit.json\nbundle/revision-2/cases.json\nbundle/revision-2/workflow.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 41368,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42308,
    "cacheReadInputTokens": 42308,
    "cacheWriteInputTokenCount": 41368,
    "cacheWriteInputTokens": 41368,
    "inputTokens": 1,
    "outputTokens": 722,
    "serverToolUsage": {},
    "totalTokens": 84399
  },
  "metrics": {
    "latencyMs": 9300
  }
}
````

### Model text, verbatim

تم الحفظ. إليك ملخص ما تغيّر وما ثبت، ثم مسارات الملفات الأربعة.

---

## أثر التصحيح على الحزمة

### I04 — تغيّر جذرياً
| الحقل | قبل التصحيح | بعد التصحيح |
|---|---|---|
| `intended_case` | B | **C** |
| `document_case` | B | **C** |
| `valid_until` | 2027-01-31 | **2026-10-31** |
| `status` | `claimed_present` | **`expired`** |

التقرير مُصحَّح النطاق (enlarged_campus ✓) لكنه منتهي الصلاحية بثمانية أيام قبل تاريخ التقييم. تشترط البطاقة صراحةً أن يكون ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38].

---

### المشروع B — تفاقمت الفجوات
بعد انتقال I04 إلى C، لا يوجد **أي تقرير معاينة في فهرس باء على الإطلاق**. الفجوات الثلاث الآن:
1. تقرير المعاينة لكامل الحرم بعد الضم: غائب كلياً [QA-SCHOOL-LAND#p1:L32-L32]
2. الرخصة المرورية: غائبة [QA-SCHOOL-LAND#p1:L34-L34]
3. I06 تأمين مركبة: خارج نطاق الخدمة

### المشروع C — فجوة التقرير مضاعفة
يوجد الآن تقريران كلاهما غير مستوفٍ:
- **I04**: نطاق صحيح لكن منتهي الصلاحية
- **I09**: ساري لكن نطاقه ناقص (existing_campus_only)

لا يوجد تقرير معاينة مستوفٍ للشرطين معاً في الفهرس → يلزم إجراء معاينة جديدة بعد تاريخ التقييم.

---

## مسارات الملفات الأربعة

```
bundle/revision-2/inventory_audit.json
bundle/revision-2/cases.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 14,
    "agent_steps": 20,
    "user_turns": 1,
    "input_tokens": 392113,
    "output_tokens": 34205,
    "total_tokens": 426318,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 15,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 392113,
      "output_tokens": 34205,
      "total_tokens": 426318
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 308418,
      "cache_write_input_tokens": 83676,
      "output_tokens": 34205
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 308418,
      "cache_write_input_tokens": 83676,
      "output_tokens": 34205
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/inventory_audit.json](artifacts/bundle/revision-1/inventory_audit.json) — 18 bytes; SHA-256 `576d7f22e66b44939894590ea441a1c2931e23a065f30d1eb63869b2596437a6`.

- [bundle/revision-2/cases.json](artifacts/bundle/revision-2/cases.json) — 4683 bytes; SHA-256 `2f03da60115298ad71151614a0289aaabf7b3169f183f9a23f946595c1454560`.

- [bundle/revision-2/inventory_audit.json](artifacts/bundle/revision-2/inventory_audit.json) — 7296 bytes; SHA-256 `21f4115b9e140afb7c12196014211e03fe1bb3c936836e5924cfb901ad4a691b`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 11169 bytes; SHA-256 `d6c94cac3a8527ecddf9d11845d9f34d42bc76098224d2aed44b15140ae1a8ee`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 4399 bytes; SHA-256 `f18d1a03c120101812f11a0c2c588bc0a89b615f826e5b5da28142df15f70776`.
