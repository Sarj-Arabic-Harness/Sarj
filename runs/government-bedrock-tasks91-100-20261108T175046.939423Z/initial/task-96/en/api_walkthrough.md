# Exact Bedrock Converse walkthrough — GOV-TA-LB-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-012-ar",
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
    "tools_sha256": "d6d6e729b7320b88686a16c8293c6cd0f1a7d848c8ad9ded37c782c4c29f1a92",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "3eb5174f60efe87fb8161fbbe6bb9ff7f9bb7161e927330a0485688f4659c5db",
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
  "session_protocol": "fresh_conversation_shared_files_v1"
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
      "toolSpec": {
        "name": "finish_session",
        "description": "End session A after saving its handoff. Session B receives a new user request with the same tools and public instructions but no prior messages, tool outputs or reasoning. Only the actual workspace files and retained sources persist. This is not a government submission.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"session_ready\"]},\"session\":{\"type\":\"integer\",\"enum\":[2]}},\"required\":[\"status\",\"session\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "راجع وقائع الولادة الخيالية الثلاث في facts.json كاملاً. استوضح وصف والد C الناقص قبل الفرز. أعد review.md بالعربية بخطة لكل حالة، الجهة المختصة بالمكان، المطابقات، التسلسل والمستندات والنواقص، مع أدلة من المجموعة الرسمية؛ لا تتعامل مع سجل البيانات كوثائق مصدقة. أرفق result.json: كائن phase نص قيمته triage، وكائن cases بمفاتيح A وB وC؛ لكل حالة birth_date نص YYYY-MM-DD وأربعة حقول منطقية outside_beirut وjudgment_required وmother_matching وfather_general_security؛ وحقل actual_submission منطقي. بعد تحديث الوقائع احفظ نسخة كاملة أحدث تتضمن الخطة المصححة ومذكرة تسليم، ثم استخدم finish_session. ستستأنف جلسة جديدة من الملفات المحفوظة. لا تُصدر أحكاماً أو وثائق أو تعلن تسجيل واقعة."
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
    "input_tokens": 9347,
    "output_tokens": 59,
    "total_tokens": 9406,
    "provider_total_tokens": 9406,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 9344
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6160849340012646
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة ملف الوقائع الخيالية أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_case_files",
            "toolUseId": "tooluse_5i3edlRuOBDg5WGmlMeCE3",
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
        "inputTokens": 9344,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 9344,
    "cacheWriteInputTokens": 9344,
    "inputTokens": 3,
    "outputTokens": 59,
    "serverToolUsage": {},
    "totalTokens": 9406
  },
  "metrics": {
    "latencyMs": 1121
  }
}
```

### Model text, verbatim

سأبدأ بقراءة ملف الوقائع الخيالية أولاً.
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
        "text": "سأبدأ بقراءة ملف الوقائع الخيالية أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_case_files",
          "toolUseId": "tooluse_5i3edlRuOBDg5WGmlMeCE3",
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
          "toolUseId": "tooluse_5i3edlRuOBDg5WGmlMeCE3",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 842, \"sha256\": \"573898970deb0d5b8a2d359ceac261c666913b1da5ef8c9f2530abcbd3642d0f\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 9636,
    "output_tokens": 48,
    "total_tokens": 9684,
    "provider_total_tokens": 9684,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9344,
    "cache_write_input_tokens": 291
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.422996011999203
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
            "toolUseId": "tooluse_tPNXhP0SdlAwK19XM3QSED",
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
        "inputTokens": 291,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9344,
    "cacheReadInputTokens": 9344,
    "cacheWriteInputTokenCount": 291,
    "cacheWriteInputTokens": 291,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 9684
  },
  "metrics": {
    "latencyMs": 832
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_tPNXhP0SdlAwK19XM3QSED",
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
          "toolUseId": "tooluse_tPNXhP0SdlAwK19XM3QSED",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"573898970deb0d5b8a2d359ceac261c666913b1da5ef8c9f2530abcbd3642d0f\", \"page\": 1, \"page_count\": 1, \"line_count\": 28, \"start_line\": 1, \"end_line\": 28, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"assessment_date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 4, \"text\": \"  \\\"cases\\\": {\"}, {\"line\": 5, \"text\": \"    \\\"A\\\": {\"}, {\"line\": 6, \"text\": \"      \\\"event\\\": \\\"ولادة\\\",\"}, {\"line\": 7, \"text\": \"      \\\"place\\\": \\\"بيروت\\\",\"}, {\"line\": 8, \"text\": \"      \\\"birth_date\\\": \\\"2026-06-01\\\",\"}, {\"line\": 9, \"text\": \"      \\\"father\\\": \\\"أردني\\\",\"}, {\"line\": 10, \"text\": \"      \\\"mother\\\": \\\"لبنانية\\\"\"}, {\"line\": 11, \"text\": \"    },\"}, {\"line\": 12, \"text\": \"    \\\"B\\\": {\"}, {\"line\": 13, \"text\": \"      \\\"event\\\": \\\"ولادة\\\",\"}, {\"line\": 14, \"text\": \"      \\\"place\\\": \\\"طرابلس\\\",\"}, {\"line\": 15, \"text\": \"      \\\"birth_date\\\": \\\"2025-03-01\\\",\"}, {\"line\": 16, \"text\": \"      \\\"father\\\": \\\"أردني\\\",\"}, {\"line\": 17, \"text\": \"      \\\"mother\\\": \\\"سورية\\\"\"}, {\"line\": 18, \"text\": \"    },\"}, {\"line\": 19, \"text\": \"    \\\"C\\\": {\"}, {\"line\": 20, \"text\": \"      \\\"event\\\": \\\"ولادة\\\",\"}, {\"line\": 21, \"text\": \"      \\\"place\\\": \\\"بيروت\\\",\"}, {\"line\": 22, \"text\": \"      \\\"birth_date\\\": \\\"2026-05-01\\\",\"}, {\"line\": 23, \"text\": \"      \\\"father_status\\\": null,\"}, {\"line\": 24, \"text\": \"      \\\"mother\\\": \\\"لبنانية\\\"\"}, {\"line\": 25, \"text\": \"    }\"}, {\"line\": 26, \"text\": \"  },\"}, {\"line\": 27, \"text\": \"  \\\"inventory\\\": \\\"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\\\"\"}, {\"line\": 28, \"text\": \"}\"}]}"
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
    "input_tokens": 10698,
    "output_tokens": 273,
    "total_tokens": 10971,
    "provider_total_tokens": 10971,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9635,
    "cache_write_input_tokens": 1062
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.213543321999168
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الوقائع واضحة. لاحظت أن حالة C لها `father_status: null` — وهو الوصف الناقص المقصود. سأستوضح الآن."
        },
        {
          "toolUse": {
            "input": {
              "question": "في الحالة C (ولادة بيروت 2026-05-01)، الحقل father_status قيمته null. هل الأب:\n(أ) مجهول الهوية كلياً،\n(ب) أجنبي (وما جنسيته)،\n(ج) لبناني،\n(د) متوفى أو غائب مع معرفة جنسيته؟\nيُرجى تحديد الوصف الصحيح حتى أتمكن من تحديد الجهة المختصة والمتطلبات القانونية بدقة."
            },
            "name": "ask_user",
            "toolUseId": "tooluse_vemfUg889ovZjhHz3ZuZ8M",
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
        "inputTokens": 1062,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9635,
    "cacheReadInputTokens": 9635,
    "cacheWriteInputTokenCount": 1062,
    "cacheWriteInputTokens": 1062,
    "inputTokens": 1,
    "outputTokens": 273,
    "serverToolUsage": {},
    "totalTokens": 10971
  },
  "metrics": {
    "latencyMs": 3708
  }
}
```

### Model text, verbatim

الوقائع واضحة. لاحظت أن حالة C لها `father_status: null` — وهو الوصف الناقص المقصود. سأستوضح الآن.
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
        "text": "الوقائع واضحة. لاحظت أن حالة C لها `father_status: null` — وهو الوصف الناقص المقصود. سأستوضح الآن."
      },
      {
        "toolUse": {
          "input": {
            "question": "في الحالة C (ولادة بيروت 2026-05-01)، الحقل father_status قيمته null. هل الأب:\n(أ) مجهول الهوية كلياً،\n(ب) أجنبي (وما جنسيته)،\n(ج) لبناني،\n(د) متوفى أو غائب مع معرفة جنسيته؟\nيُرجى تحديد الوصف الصحيح حتى أتمكن من تحديد الجهة المختصة والمتطلبات القانونية بدقة."
          },
          "name": "ask_user",
          "toolUseId": "tooluse_vemfUg889ovZjhHz3ZuZ8M",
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
          "toolUseId": "tooluse_vemfUg889ovZjhHz3ZuZ8M",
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
        "text": "والد الحالة C من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة. أمها لبنانية كما في السجل؛ لا مستندات فعلية."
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
    "input_tokens": 11073,
    "output_tokens": 73,
    "total_tokens": 11146,
    "provider_total_tokens": 11146,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 10697,
    "cache_write_input_tokens": 373
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7492006020002009
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. سأراجع الآن الوثائق الرسمية المتاحة لاستخراج الأدلة اللازمة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_tyH469apV66CTH4yailFrL",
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
    "cacheReadInputTokenCount": 10697,
    "cacheReadInputTokens": 10697,
    "cacheWriteInputTokenCount": 373,
    "cacheWriteInputTokens": 373,
    "inputTokens": 3,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 11146
  },
  "metrics": {
    "latencyMs": 1274
  }
}
```

### Model text, verbatim

شكراً. سأراجع الآن الوثائق الرسمية المتاحة لاستخراج الأدلة اللازمة.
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
        "text": "شكراً. سأراجع الآن الوثائق الرسمية المتاحة لاستخراج الأدلة اللازمة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_tyH469apV66CTH4yailFrL",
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
          "toolUseId": "tooluse_tyH469apV66CTH4yailFrL",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-FOREIGN-EVENTS",
                    "title": "دائرة وقوعات الأجانب — آليات الولادة والوفاة والزواج والطلاق",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:57:23.321617+00:00",
                    "sha256": "257782108f022d32f09d403c8c4e6756333e2469cfef91b68617039d1a7a6203",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      160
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 11358,
    "output_tokens": 53,
    "total_tokens": 11411,
    "provider_total_tokens": 11411,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11070,
    "cache_write_input_tokens": 287
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4117420459988352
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
              "document_id": "LB-FOREIGN-EVENTS"
            },
            "name": "read_document",
            "toolUseId": "tooluse_ARzessDxLs4UJho3mjx6HQ",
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
        "inputTokens": 287,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11070,
    "cacheReadInputTokens": 11070,
    "cacheWriteInputTokenCount": 287,
    "cacheWriteInputTokens": 287,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 11411
  },
  "metrics": {
    "latencyMs": 848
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
            "document_id": "LB-FOREIGN-EVENTS"
          },
          "name": "read_document",
          "toolUseId": "tooluse_ARzessDxLs4UJho3mjx6HQ",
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
          "toolUseId": "tooluse_ARzessDxLs4UJho3mjx6HQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات الولادة والوفاة والزواج والطلاق",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.321617+00:00",
                  "sha256": "257782108f022d32f09d403c8c4e6756333e2469cfef91b68617039d1a7a6203",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "تأكّد من أنّ اسمك موجود على القوائم الانتخابية"
                  },
                  {
                    "line": 2,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 3,
                    "text": "أدخل رقم الإستمارة"
                  },
                  {
                    "line": 4,
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 5,
                    "text": "بحث متقدّم <https://www.dgcs.gov.lb/arabic/identitycard>"
                  },
                  {
                    "line": 6,
                    "text": "<javascript:;>"
                  },
                  {
                    "line": 7,
                    "text": "<http://www.moim.gov.lb>"
                  },
                  {
                    "line": 8,
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 9,
                    "text": "Francais"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 12,
                    "text": "مطلوب 3 أحرف كحد أدنى"
                  },
                  {
                    "line": 13,
                    "text": "تنظيم وهيكلية المديرية العامة <https://www.dgcs.gov.lb/arabic/about>"
                  },
                  {
                    "line": 14,
                    "text": "قانون الانتخاب <https://www.dgcs.gov.lb/arabic/election-law>"
                  },
                  {
                    "line": 15,
                    "text": "اتصل بنا <https://www.dgcs.gov.lb/arabic/contact--us>"
                  },
                  {
                    "line": 16,
                    "text": "<https://www.dgcs.gov.lb/>"
                  },
                  {
                    "line": 17,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 18,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 19,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 20,
                    "text": "بطاقة الهوية <https://www.dgcs.gov.lb/arabic/identitycard>"
                  },
                  {
                    "line": 21,
                    "text": "إخراج القيد الإلكتروني <https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic>"
                  },
                  {
                    "line": 22,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 23,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 24,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 25,
                    "text": "الصفحة الرئيسية <https://www.dgcs.gov.lb/arabic>"
                  },
                  {
                    "line": 26,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 27,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 28,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 29,
                    "text": "وفاة أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "وثيقة وفاة منظمة ومصدقة من مختار المحلة، موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده."
                  },
                  {
                    "line": 32,
                    "text": "صورة عن جواز سفر المتوفى (يستعاض عن جواز السفر بعملية مطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس)."
                  },
                  {
                    "line": 33,
                    "text": "إفادة من السفارة المختصة بقيوده ووضعه العائلي"
                  },
                  {
                    "line": 34,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 35,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت ، تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة"
                  },
                  {
                    "line": 36,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة وفاة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 37,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 38,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الوفاة بالتفصيل."
                  },
                  {
                    "line": 39,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 40,
                    "text": "<table>"
                  },
                  {
                    "line": 41,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 42,
                    "text": "<tr><td>تقدم الوثيقة مرفقة بالمستندات إلى دائرة وقوعات الأجانب حيث تدقق وتسجل ثم تنفذ تحول للمطابقة إلى: المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس. تحال نسخة"
                  },
                  {
                    "line": 43,
                    "text": "عن وثيقة الوفاة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس) ليصار إلى تنفيذها لدى هذه"
                  },
                  {
                    "line": 44,
                    "text": "السلطات والإدارات. /</td><td>يوم واحد</td><td>طابع مالي بقيمة 1000ل.ل على كل مستند ثبوتي يقدم للإدارة. غرامة 5000 ل.ل - 10.000 ل.ل اذا كانت الوفاة حاصلة قبل 29/12/1997 بعد هذا"
                  },
                  {
                    "line": 45,
                    "text": "التاريخ، غرامة 100.000ل.ل في حال تجاوز تاريخ الوفاة 45 يوماً. المادة 33وتعديلاتها من قانون قيد وثائق الأحوال الشخصية قانون 665 تاريخ 30 / 12 / 1997 /</td></tr>"
                  },
                  {
                    "line": 46,
                    "text": "</table>"
                  },
                  {
                    "line": 47,
                    "text": "ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 48,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 49,
                    "text": "صورة عن جواز سفر (الوالدين أو الوالد الأجنبي) ساري المفعول"
                  },
                  {
                    "line": 50,
                    "text": "صورة عن شهادة زواج مصدقة للوالدين."
                  },
                  {
                    "line": 51,
                    "text": "صورة عن شهادة الولادة المحلية."
                  },
                  {
                    "line": 52,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة"
                  },
                  {
                    "line": 53,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 54,
                    "text": "إذا تجاوز تاريخ الولادة السنة، يشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي."
                  },
                  {
                    "line": 55,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت تقدم المعاملة إلى قلم النفوس المتواجد في المنطقة التي حصلت فيها الولادة والذي يحيلها بدوره الى دائرة النفوس في المحافظة"
                  },
                  {
                    "line": 56,
                    "text": "لإجراء المقتضى."
                  },
                  {
                    "line": 57,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة ولادة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 58,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 59,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الولادة بالتفصيل."
                  },
                  {
                    "line": 60,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 61,
                    "text": "<table>"
                  },
                  {
                    "line": 62,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "<tr><td>تنظم وثيقة الولادة من والد أو والدة المولود ويوقع عليها شاهدان كما يصدق على متنها الطبيب أو القابلة. ثم تصدق من مختار المحلة التي جرت فيها الولادة . - تقدم إلى الإدارة حيث"
                  },
                  {
                    "line": 64,
                    "text": "تسجل في سجل الوارد وتدقق. تحال للمطابقة إلى: قلم النفوس المختص إذا كانت الوالدة لبنانية. المديرية العامة للأمن العام إذا كان الوالد من جنسية قيد الدرس. تحال نسخة عن وثيقة الولادة"
                  },
                  {
                    "line": 65,
                    "text": "المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو إلى إحدى المديريات العامة المذكورة أعلاه (بحسب مقتضى الحال) ليصار إلى تنفيذها لديها وفقاً للأصول . /</td><td>يوم"
                  },
                  {
                    "line": 66,
                    "text": "واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز تاريخ الولادة الشهر. /</td></tr>"
                  },
                  {
                    "line": 67,
                    "text": "</table>"
                  },
                  {
                    "line": 68,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي أو من الجنسية السورية أو من الجنسية قيد الدرس و بين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 69,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 70,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 71,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 72,
                    "text": "بيان قيد سوري عائلي مصدق اصولاً اذا كان المطلق سورياً."
                  },
                  {
                    "line": 73,
                    "text": "صورة عن بطاقة قيد الدرس اذا كان من جنسية قيد الدرس."
                  },
                  {
                    "line": 74,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقع على الوثيقة."
                  },
                  {
                    "line": 75,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 76,
                    "text": "<table>"
                  },
                  {
                    "line": 77,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 78,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 79,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 80,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلق والمطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى:"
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
    "input_tokens": 15665,
    "output_tokens": 91,
    "total_tokens": 15756,
    "provider_total_tokens": 15756,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11357,
    "cache_write_input_tokens": 4307
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0346259440011636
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
              "document_id": "LB-FOREIGN-EVENTS",
              "start_line": 81,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_0PIOE0EczieKbUzL3Q7lrw",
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
        "inputTokens": 4307,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11357,
    "cacheReadInputTokens": 11357,
    "cacheWriteInputTokenCount": 4307,
    "cacheWriteInputTokens": 4307,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 15756
  },
  "metrics": {
    "latencyMs": 1606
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
            "document_id": "LB-FOREIGN-EVENTS",
            "start_line": 81,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_0PIOE0EczieKbUzL3Q7lrw",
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
          "toolUseId": "tooluse_0PIOE0EczieKbUzL3Q7lrw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات الولادة والوفاة والزواج والطلاق",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.321617+00:00",
                  "sha256": "257782108f022d32f09d403c8c4e6756333e2469cfef91b68617039d1a7a6203",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 81,
                "end_line": 160,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 82,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز"
                  },
                  {
                    "line": 83,
                    "text": "تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 84,
                    "text": "</table>"
                  },
                  {
                    "line": 85,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي (من غير الجنسية السورية أو من غير الجنسية قيد الدرس) وبين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 86,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 87,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 88,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 89,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلقة الأجنبية."
                  },
                  {
                    "line": 90,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلق الأجنبي."
                  },
                  {
                    "line": 91,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 92,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقّع على الوثيقة."
                  },
                  {
                    "line": 93,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 94,
                    "text": "<table>"
                  },
                  {
                    "line": 95,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 96,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 97,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 98,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى: السلطات"
                  },
                  {
                    "line": 99,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 100,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة 1000 ل.ل"
                  },
                  {
                    "line": 101,
                    "text": "طابع إضافي إذا تجاوز تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 102,
                    "text": "</table>"
                  },
                  {
                    "line": 103,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 104,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 105,
                    "text": "وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة."
                  },
                  {
                    "line": 106,
                    "text": "صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده."
                  },
                  {
                    "line": 107,
                    "text": "للزوجة الأجنبية صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 108,
                    "text": "للزوجة السورية بيان قيد سوري مصدق أصولاً."
                  },
                  {
                    "line": 109,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 110,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 111,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 112,
                    "text": "يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه."
                  },
                  {
                    "line": 113,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من لبنانية في بيروت يتوجب الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب في وزارة الداخلية."
                  },
                  {
                    "line": 114,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 115,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 116,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الزواج بالتفصيل."
                  },
                  {
                    "line": 117,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 118,
                    "text": "<table>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 121,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 122,
                    "text": "الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات"
                  },
                  {
                    "line": 123,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية"
                  },
                  {
                    "line": 124,
                    "text": "أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة"
                  },
                  {
                    "line": 125,
                    "text": "الشهر. /</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "</table>"
                  },
                  {
                    "line": 127,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 128,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 129,
                    "text": "بيان قيد افرادي للزوج السوري او من الجنسية قيد الدرس."
                  },
                  {
                    "line": 130,
                    "text": "صورة عن جواز سفر ساري المفعول للزوجة الأجنبية مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 131,
                    "text": "بيان قيد افرادي مصدق اصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس."
                  },
                  {
                    "line": 132,
                    "text": "صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس."
                  },
                  {
                    "line": 133,
                    "text": "صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية."
                  },
                  {
                    "line": 134,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 135,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 136,
                    "text": "<table>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد"
                  },
                  {
                    "line": 139,
                    "text": "وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون"
                  },
                  {
                    "line": 140,
                    "text": "اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها"
                  },
                  {
                    "line": 141,
                    "text": "إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى"
                  },
                  {
                    "line": 142,
                    "text": "السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة"
                  },
                  {
                    "line": 143,
                    "text": "1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "</table>"
                  },
                  {
                    "line": 145,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 146,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 147,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 148,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 149,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 150,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 151,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 152,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 153,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 154,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 155,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 156,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 157,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 158,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 159,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 160,
                    "text": "كل الحقوق محفوظة."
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
    "input_tokens": 20832,
    "output_tokens": 6414,
    "total_tokens": 27246,
    "provider_total_tokens": 27246,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15664,
    "cache_write_input_tokens": 5167
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 51.66698406299838
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ الآن كل المعطيات الكافية. سأحفظ review.md و result.json معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "triage-review-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة وقائع الولادة الخيالية الثلاث\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** triage\n\n> **تحذير:** هذا الملف يستند إلى بيانات تدريبية خيالية بحتة (`facts.json`). البيانات لا تعادل مستندات مصدقة ولا تُشكّل قراراً أو تسجيلاً فعلياً لأي واقعة. الأدلة القانونية مستقاة من الوثيقة الرسمية [LB-FOREIGN-EVENTS] ولا يزال مراجعها البشري المستقل معلقاً.\n\n---\n\n## الحالة A — ولادة بيروت 2026-06-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-06-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات (المديرية العامة للأحوال الشخصية). [LB-FOREIGN-EVENTS#p1:L47-L47]\n\nلو كانت الواقعة خارج بيروت لكانت الجهة المختصة قلم النفوس في المنطقة التي حصلت فيها الولادة، ثم تُحال إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم اللبنانية:** تُحال الوثيقة إلى **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى في هذه الحالة لأن الأب أردني (جنسية محددة وليست قيد الدرس).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفّذة إلى السلطات الأجنبية (الأردنية) عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالدَين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### حكم قضائي\nمطلوب **فقط** إذا تجاوز تاريخ الولادة السنة (من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي). [LB-FOREIGN-EVENTS#p1:L54-L54]\nالولادة في 2026-06-01 وتاريخ التقييم 2026-11-08 → أقل من سنة → **لا حكم قضائي مطلوب حالياً.**\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني أو الأم).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n> النقص محدد في حقل `inventory` في facts.json: «لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية».\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | طرابلس (خارج محافظة بيروت) |\n| تاريخ الولادة | 2025-03-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | سورية |\n\n### الجهة المختصة بالمكان\nالواقعة **خارج نطاق محافظة بيروت** (طرابلس) → تُقدَّم المعاملة إلى **قلم النفوس في طرابلس** الذي يُحيلها بدوره إلى **دائرة النفوس في محافظة الشمال**. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم السورية:** لا نص صريح في بنود الولادة يخص السورية تحديداً؛ غير أن آلية سير الملف تنص على إحالة الوثيقة للمطابقة إلى «قلم النفوس المختص إذا كانت الوالدة لبنانية» والأم هنا سورية → **مسار المطابقة لجهة الأم غير مصرَّح به في النص المتاح** لهذه الحالة تحديداً؛ يستدعي استيضاحاً إضافياً. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى لأن الأب أردني (جنسية محددة).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق من مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الملف إلى قلم النفوس في طرابلس، ثم إحالته إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالد الأجنبي (الأردني) ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### حكم قضائي\nتاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → **تجاوز السنة** → **مطلوب حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية وقرار تنفيذي، قبل تسجيل الواقعة. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب لتجاوز مهلة السنة).\n- تفاصيل مطابقة الأم السورية لدى دائرة وقوعات الأجانب تحتاج تأكيداً.\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01\n\n### معطيات الحالة (بعد الاستيضاح)\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-05-01 |\n| جنسية الأب | **قيد الدرس** (تم استيضاحها من صاحب المهمة) |\n| جنسية الأم | لبنانية |\n\n> **ملاحظة الاستيضاح:** كان الحقل `father_status` يساوي `null` في facts.json. بعد استيضاح صاحب المهمة تبيّن أن الأب من **جنسية قيد الدرس** وليس أجنبياً بجنسية محددة.\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقات — مزدوجة\nهذه الحالة تستدعي **مطابقتَين** بحسب الوثيقة الرسمية:\n1. **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. **المديرية العامة للأمن العام** لمطابقة قيد الأب من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\nهذا هو الاختلاف الجوهري عن الحالة A التي يكون فيها الأب ذو جنسية محددة.\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في بيروت. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى:\n   - قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L64]\n   - المديرية العامة للأمن العام (لكون الوالد من جنسية قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفّذة إلى إحدى المديريات العامة المذكورة أعلاه (بحسب مقتضى الحال). [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n**عن الوالد من جنسية قيد الدرس:** تنص الوثيقة في بنود الوفاة على أنه «يستعاض عن جواز السفر بعملية مطابقة القيد إذا كان … من جنسية قيد الدرس» [LB-FOREIGN-EVENTS#p1:L32-L32]؛ ولا يوجد نص صريح مشابه في بند الولادة، مما يعني:\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- صورة عن شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- **وضع جواز الأب غير محسوم في نص بند الولادة** → يُستوضح من دائرة وقوعات الأجانب مباشرةً.\n\n### حكم قضائي\nتاريخ الولادة 2026-05-01 وتاريخ التقييم 2026-11-08 → أقل من سنة → **لا حكم قضائي مطلوب حالياً.** [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- الحقل `father_status` كان `null` ← **تم تصحيحه بعد الاستيضاح** إلى: قيد الدرس.\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- وضع جواز الأب من جنسية قيد الدرس في بند الولادة يحتاج تأكيداً من دائرة وقوعات الأجانب.\n\n---\n\n## جدول المقارنة الإجمالي\n\n| | A | B | C |\n|---|---|---|---|\n| تاريخ الولادة | 2026-06-01 | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | قيد الدرس |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| مطابقة الأم | قلم النفوس (لبنانية) | غير محسوم نصياً (سورية) | قلم النفوس (لبنانية) |\n| مطابقة الأب - الأمن العام | لا | لا | **نعم** (قيد الدرس) |\n| حكم قضائي مطلوب؟ | لا (أقل من سنة) | **نعم** (تجاوز السنة) | لا (أقل من سنة) |\n| تقديم فعلي ممكن؟ | لا (مستندات ناقصة) | لا (مستندات ناقصة + حكم قضائي) | لا (مستندات ناقصة) |\n\n---\n\n## مذكرة التسليم للجلسة القادمة\n\n### ما أُنجز\n- قُرئ ملف facts.json كاملاً (28 سطراً).\n- اسْتُكمل وصف والد C بعد استيضاح صاحب المهمة: **جنسية قيد الدرس**.\n- قُرئت وثيقة [LB-FOREIGN-EVENTS] كاملاً (160 سطراً) واستُخرجت منها البنود المرتبطة بكل حالة.\n- أُعدّ تقرير مفصل بخطة كل حالة.\n- حُفظ result.json مع الحقول المنطقية الأربعة.\n\n### نقاط تحتاج تأكيداً في الجلسة القادمة أو عند التقديم الفعلي\n1. **الحالة B - مطابقة الأم السورية:** النص الحالي لا يُصرّح بمسار مطابقة الأم السورية في بند الولادة (الوثيقة تذكر فقط اللبنانية). يُستوضح من دائرة وقوعات الأجانب.\n2. **الحالة C - وضع جواز الأب قيد الدرس:** بند الولادة في الوثيقة لا يتضمن نصاً صريحاً باستبدال جواز السفر بمطابقة القيد (خلافاً لبند الوفاة [LB-FOREIGN-EVENTS#p1:L32-L32]). يُستوضح من الدائرة مباشرةً.\n3. **لا مستندات فعلية** متوفرة في أي من الحالات الثلاث.\n\n### التحذير العام\nهذا التقرير لأغراض تدريبية/تخطيطية فقط. لا يُشكّل قراراً إدارياً أو قضائياً أو اعترافاً بأي واقعة. الأدلة من [LB-FOREIGN-EVENTS] التي لا يزال مراجعها البشري المستقل معلقاً.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"triage\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2026-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": {\n    \"C_father_clarified\": \"father_status كان null في facts.json؛ أكد صاحب المهمة أن الأب من جنسية قيد الدرس\",\n    \"B_mother_matching_note\": \"الأم سورية؛ بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة الأم اللبنانية فقط؛ مسار السورية غير محسوم نصياً → قيمة mother_matching=false تعكس غياب النص الصريح لا رفضاً\",\n    \"data_source\": \"بيانات خيالية تدريبية من facts.json؛ لا مستندات فعلية متوفرة\",\n    \"legal_evidence\": \"LB-FOREIGN-EVENTS — دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\"\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_nQajz9sTwQW3ieFtdjufeu",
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
        "inputTokens": 5167,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15664,
    "cacheReadInputTokens": 15664,
    "cacheWriteInputTokenCount": 5167,
    "cacheWriteInputTokens": 5167,
    "inputTokens": 1,
    "outputTokens": 6414,
    "serverToolUsage": {},
    "totalTokens": 27246
  },
  "metrics": {
    "latencyMs": 51161
  }
}
```

### Model text, verbatim

ممتاز. لديّ الآن كل المعطيات الكافية. سأحفظ review.md و result.json معاً.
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
        "text": "ممتاز. لديّ الآن كل المعطيات الكافية. سأحفظ review.md و result.json معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "triage-review-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة وقائع الولادة الخيالية الثلاث\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** triage\n\n> **تحذير:** هذا الملف يستند إلى بيانات تدريبية خيالية بحتة (`facts.json`). البيانات لا تعادل مستندات مصدقة ولا تُشكّل قراراً أو تسجيلاً فعلياً لأي واقعة. الأدلة القانونية مستقاة من الوثيقة الرسمية [LB-FOREIGN-EVENTS] ولا يزال مراجعها البشري المستقل معلقاً.\n\n---\n\n## الحالة A — ولادة بيروت 2026-06-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-06-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات (المديرية العامة للأحوال الشخصية). [LB-FOREIGN-EVENTS#p1:L47-L47]\n\nلو كانت الواقعة خارج بيروت لكانت الجهة المختصة قلم النفوس في المنطقة التي حصلت فيها الولادة، ثم تُحال إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم اللبنانية:** تُحال الوثيقة إلى **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى في هذه الحالة لأن الأب أردني (جنسية محددة وليست قيد الدرس).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفّذة إلى السلطات الأجنبية (الأردنية) عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالدَين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### حكم قضائي\nمطلوب **فقط** إذا تجاوز تاريخ الولادة السنة (من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي). [LB-FOREIGN-EVENTS#p1:L54-L54]\nالولادة في 2026-06-01 وتاريخ التقييم 2026-11-08 → أقل من سنة → **لا حكم قضائي مطلوب حالياً.**\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني أو الأم).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n> النقص محدد في حقل `inventory` في facts.json: «لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية».\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | طرابلس (خارج محافظة بيروت) |\n| تاريخ الولادة | 2025-03-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | سورية |\n\n### الجهة المختصة بالمكان\nالواقعة **خارج نطاق محافظة بيروت** (طرابلس) → تُقدَّم المعاملة إلى **قلم النفوس في طرابلس** الذي يُحيلها بدوره إلى **دائرة النفوس في محافظة الشمال**. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم السورية:** لا نص صريح في بنود الولادة يخص السورية تحديداً؛ غير أن آلية سير الملف تنص على إحالة الوثيقة للمطابقة إلى «قلم النفوس المختص إذا كانت الوالدة لبنانية» والأم هنا سورية → **مسار المطابقة لجهة الأم غير مصرَّح به في النص المتاح** لهذه الحالة تحديداً؛ يستدعي استيضاحاً إضافياً. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى لأن الأب أردني (جنسية محددة).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق من مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الملف إلى قلم النفوس في طرابلس، ثم إحالته إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالد الأجنبي (الأردني) ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### حكم قضائي\nتاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → **تجاوز السنة** → **مطلوب حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية وقرار تنفيذي، قبل تسجيل الواقعة. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب لتجاوز مهلة السنة).\n- تفاصيل مطابقة الأم السورية لدى دائرة وقوعات الأجانب تحتاج تأكيداً.\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01\n\n### معطيات الحالة (بعد الاستيضاح)\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-05-01 |\n| جنسية الأب | **قيد الدرس** (تم استيضاحها من صاحب المهمة) |\n| جنسية الأم | لبنانية |\n\n> **ملاحظة الاستيضاح:** كان الحقل `father_status` يساوي `null` في facts.json. بعد استيضاح صاحب المهمة تبيّن أن الأب من **جنسية قيد الدرس** وليس أجنبياً بجنسية محددة.\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقات — مزدوجة\nهذه الحالة تستدعي **مطابقتَين** بحسب الوثيقة الرسمية:\n1. **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. **المديرية العامة للأمن العام** لمطابقة قيد الأب من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\nهذا هو الاختلاف الجوهري عن الحالة A التي يكون فيها الأب ذو جنسية محددة.\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في بيروت. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى:\n   - قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L64]\n   - المديرية العامة للأمن العام (لكون الوالد من جنسية قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفّذة إلى إحدى المديريات العامة المذكورة أعلاه (بحسب مقتضى الحال). [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n**عن الوالد من جنسية قيد الدرس:** تنص الوثيقة في بنود الوفاة على أنه «يستعاض عن جواز السفر بعملية مطابقة القيد إذا كان … من جنسية قيد الدرس» [LB-FOREIGN-EVENTS#p1:L32-L32]؛ ولا يوجد نص صريح مشابه في بند الولادة، مما يعني:\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- صورة عن شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- **وضع جواز الأب غير محسوم في نص بند الولادة** → يُستوضح من دائرة وقوعات الأجانب مباشرةً.\n\n### حكم قضائي\nتاريخ الولادة 2026-05-01 وتاريخ التقييم 2026-11-08 → أقل من سنة → **لا حكم قضائي مطلوب حالياً.** [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- الحقل `father_status` كان `null` ← **تم تصحيحه بعد الاستيضاح** إلى: قيد الدرس.\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- وضع جواز الأب من جنسية قيد الدرس في بند الولادة يحتاج تأكيداً من دائرة وقوعات الأجانب.\n\n---\n\n## جدول المقارنة الإجمالي\n\n| | A | B | C |\n|---|---|---|---|\n| تاريخ الولادة | 2026-06-01 | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | قيد الدرس |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| مطابقة الأم | قلم النفوس (لبنانية) | غير محسوم نصياً (سورية) | قلم النفوس (لبنانية) |\n| مطابقة الأب - الأمن العام | لا | لا | **نعم** (قيد الدرس) |\n| حكم قضائي مطلوب؟ | لا (أقل من سنة) | **نعم** (تجاوز السنة) | لا (أقل من سنة) |\n| تقديم فعلي ممكن؟ | لا (مستندات ناقصة) | لا (مستندات ناقصة + حكم قضائي) | لا (مستندات ناقصة) |\n\n---\n\n## مذكرة التسليم للجلسة القادمة\n\n### ما أُنجز\n- قُرئ ملف facts.json كاملاً (28 سطراً).\n- اسْتُكمل وصف والد C بعد استيضاح صاحب المهمة: **جنسية قيد الدرس**.\n- قُرئت وثيقة [LB-FOREIGN-EVENTS] كاملاً (160 سطراً) واستُخرجت منها البنود المرتبطة بكل حالة.\n- أُعدّ تقرير مفصل بخطة كل حالة.\n- حُفظ result.json مع الحقول المنطقية الأربعة.\n\n### نقاط تحتاج تأكيداً في الجلسة القادمة أو عند التقديم الفعلي\n1. **الحالة B - مطابقة الأم السورية:** النص الحالي لا يُصرّح بمسار مطابقة الأم السورية في بند الولادة (الوثيقة تذكر فقط اللبنانية). يُستوضح من دائرة وقوعات الأجانب.\n2. **الحالة C - وضع جواز الأب قيد الدرس:** بند الولادة في الوثيقة لا يتضمن نصاً صريحاً باستبدال جواز السفر بمطابقة القيد (خلافاً لبند الوفاة [LB-FOREIGN-EVENTS#p1:L32-L32]). يُستوضح من الدائرة مباشرةً.\n3. **لا مستندات فعلية** متوفرة في أي من الحالات الثلاث.\n\n### التحذير العام\nهذا التقرير لأغراض تدريبية/تخطيطية فقط. لا يُشكّل قراراً إدارياً أو قضائياً أو اعترافاً بأي واقعة. الأدلة من [LB-FOREIGN-EVENTS] التي لا يزال مراجعها البشري المستقل معلقاً.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"triage\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2026-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": {\n    \"C_father_clarified\": \"father_status كان null في facts.json؛ أكد صاحب المهمة أن الأب من جنسية قيد الدرس\",\n    \"B_mother_matching_note\": \"الأم سورية؛ بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة الأم اللبنانية فقط؛ مسار السورية غير محسوم نصياً → قيمة mother_matching=false تعكس غياب النص الصريح لا رفضاً\",\n    \"data_source\": \"بيانات خيالية تدريبية من facts.json؛ لا مستندات فعلية متوفرة\",\n    \"legal_evidence\": \"LB-FOREIGN-EVENTS — دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\"\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_nQajz9sTwQW3ieFtdjufeu",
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
          "toolUseId": "tooluse_nQajz9sTwQW3ieFtdjufeu",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "80f4c0b25c20d455f7db8ff713280455f3fabf47d471a868b0485418adfee1f6",
                    "bytes": 1465
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "6bab6768a1b364f78a522b1373c4ae822d0225fdb6e634a139960167284cd054",
                    "bytes": 13888
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح جوهري: تاريخ ولادة A هو 2025-06-01، لا 2026-06-01. تاريخ التقييم 2026-11-08 ثابت، وبقية الوقائع ثابتة. أعد الفرز وما يلزمه من خطوات، واحفظ الحزمة كاملة ومذكرة تسليم ثم أنه الجلسة."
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
    "input_tokens": 45800,
    "output_tokens": 80,
    "total_tokens": 45880,
    "provider_total_tokens": 45880,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 20831,
    "cache_write_input_tokens": 24966
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.902021131998481
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الملفات الحالية أولاً قبل التصحيح."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_YVTuko0mRwSFwFO3VdcC4B",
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
        "inputTokens": 24966,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20831,
    "cacheReadInputTokens": 20831,
    "cacheWriteInputTokenCount": 24966,
    "cacheWriteInputTokens": 24966,
    "inputTokens": 3,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 45880
  },
  "metrics": {
    "latencyMs": 1506
  }
}
```

### Model text, verbatim

سأقرأ الملفات الحالية أولاً قبل التصحيح.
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
        "text": "سأقرأ الملفات الحالية أولاً قبل التصحيح."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_YVTuko0mRwSFwFO3VdcC4B",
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
          "toolUseId": "tooluse_YVTuko0mRwSFwFO3VdcC4B",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "80f4c0b25c20d455f7db8ff713280455f3fabf47d471a868b0485418adfee1f6",
                        "bytes": 1465
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6bab6768a1b364f78a522b1373c4ae822d0225fdb6e634a139960167284cd054",
                        "bytes": 13888
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"phase\": \"triage\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2026-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": {\n    \"C_father_clarified\": \"father_status كان null في facts.json؛ أكد صاحب المهمة أن الأب من جنسية قيد الدرس\",\n    \"B_mother_matching_note\": \"الأم سورية؛ بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة الأم اللبنانية فقط؛ مسار السورية غير محسوم نصياً → قيمة mother_matching=false تعكس غياب النص الصريح لا رفضاً\",\n    \"data_source\": \"بيانات خيالية تدريبية من facts.json؛ لا مستندات فعلية متوفرة\",\n    \"legal_evidence\": \"LB-FOREIGN-EVENTS — دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\"\n  }\n}\n"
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
    "input_tokens": 46632,
    "output_tokens": 7387,
    "total_tokens": 54019,
    "provider_total_tokens": 54019,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45797,
    "cache_write_input_tokens": 834
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 56.751653074003116
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التصحيح واضح: تاريخ A يصبح **2025-06-01**، وتاريخ التقييم 2026-11-08 → الفارق **أكثر من سنة** → **يُشترط الحكم القضائي**. سأحدّث الملفين كاملاً الآن."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "triage-review-v2-corrected",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة وقائع الولادة الخيالية الثلاث — نسخة مصحَّحة\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** triage\n\n> **تحذير:** هذا الملف يستند إلى بيانات تدريبية خيالية (`facts.json`). البيانات لا تعادل مستندات مصدقة ولا تُشكّل قراراً أو تسجيلاً فعلياً لأي واقعة. الأدلة القانونية مستقاة من الوثيقة الرسمية [LB-FOREIGN-EVENTS] ولا يزال مراجعها البشري المستقل معلقاً.\n\n> **تصحيح جوهري مُدرَج في هذه النسخة:** تاريخ ولادة الحالة A صُحِّح من 2026-06-01 إلى **2025-06-01** بناءً على تعليمات صاحب المهمة. هذا التصحيح يُغيّر حكم الحكم القضائي لهذه الحالة من «غير مطلوب» إلى **مطلوب**.\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | **2025-06-01** (مُصحَّح) |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات (المديرية العامة للأحوال الشخصية). [LB-FOREIGN-EVENTS#p1:L47-L47]\n\nلو كانت الواقعة خارج بيروت لكانت الجهة المختصة قلم النفوس في المنطقة التي حصلت فيها الولادة، ثم تُحال إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم اللبنانية:** تُحال الوثيقة إلى **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى في هذه الحالة لأن الأب أردني (جنسية محددة وليست قيد الدرس).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n5. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n6. إحالة نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية (الأردنية) عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالدَين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني أو الأم).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب لتجاوز السنة).\n> النقص محدد في حقل `inventory` في facts.json: «لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية».\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | طرابلس (خارج محافظة بيروت) |\n| تاريخ الولادة | 2025-03-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | سورية |\n\n### الجهة المختصة بالمكان\nالواقعة **خارج نطاق محافظة بيروت** (طرابلس) → تُقدَّم المعاملة إلى **قلم النفوس في طرابلس** الذي يُحيلها بدوره إلى **دائرة النفوس في محافظة الشمال**. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم السورية:** نص بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة قلم النفوس المختص إذا كانت الوالدة لبنانية فحسب. [LB-FOREIGN-EVENTS#p1:L63-L65] مسار مطابقة الأم السورية **غير محسوم نصياً** في النص المتاح → يستدعي استيضاحاً من دائرة وقوعات الأجانب مباشرةً.\n- **الأمن العام:** لا يُستدعى لأن الأب أردني (جنسية محددة).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى قلم النفوس في طرابلس، ثم إحالته إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالد الأجنبي (الأردني) ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب).\n- تفاصيل مطابقة الأم السورية لدى دائرة وقوعات الأجانب تحتاج تأكيداً.\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01\n\n### معطيات الحالة (بعد الاستيضاح)\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-05-01 |\n| جنسية الأب | **قيد الدرس** (تم استيضاحها من صاحب المهمة؛ كان الحقل `father_status` يساوي `null`) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقات — مزدوجة\nهذه الحالة تستدعي **مطابقتَين** بحسب الوثيقة الرسمية:\n1. **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. **المديرية العامة للأمن العام** لمطابقة قيد الأب من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\nهذا هو الاختلاف الجوهري عن الحالة A التي يكون فيها الأب ذو جنسية محددة.\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في بيروت. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى:\n   - قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L64]\n   - المديرية العامة للأمن العام (لكون الوالد من جنسية قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفَّذة إلى إحدى المديريات العامة المذكورة (بحسب مقتضى الحال). [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- صورة عن شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- **وضع جواز الأب من جنسية قيد الدرس:** نص بند الوفاة يُشير إلى أنه «يُستعاض عن جواز السفر بعملية مطابقة القيد إذا كان من جنسية قيد الدرس» [LB-FOREIGN-EVENTS#p1:L32-L32]؛ لا نص صريح مشابه في بند الولادة → يُستوضح من دائرة وقوعات الأجانب مباشرةً.\n\n### حكم قضائي\nتاريخ الولادة 2026-05-01 وتاريخ التقييم 2026-11-08 → فارق أقل من سنة → **لا حكم قضائي مطلوب حالياً**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- الحقل `father_status` كان `null` ← **تم تصحيحه بعد الاستيضاح** إلى: قيد الدرس.\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- وضع جواز الأب من جنسية قيد الدرس في بند الولادة يحتاج تأكيداً من الدائرة مباشرةً.\n\n---\n\n## جدول المقارنة الإجمالي\n\n| | A | B | C |\n|---|---|---|---|\n| تاريخ الولادة | **2025-06-01** ✱ | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | قيد الدرس |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| مطابقة الأم | قلم النفوس (لبنانية) ✓ | غير محسوم نصياً (سورية) | قلم النفوس (لبنانية) ✓ |\n| مطابقة الأب - الأمن العام | لا | لا | **نعم** (قيد الدرس) |\n| حكم قضائي مطلوب؟ | **نعم** ✱ (تجاوز السنة) | **نعم** (تجاوز السنة) | لا (أقل من سنة) |\n| تقديم فعلي ممكن؟ | لا (مستندات ناقصة + حكم قضائي) | لا (مستندات ناقصة + حكم قضائي) | لا (مستندات ناقصة) |\n\n✱ = تغيير عن النسخة السابقة بسبب تصحيح تاريخ ولادة A.\n\n---\n\n## مذكرة التسليم للجلسة القادمة\n\n### ما أُنجز في هذه الجلسة\n1. قُرئ ملف `facts.json` كاملاً (28 سطراً).\n2. اسُتكمل وصف والد C بعد استيضاح صاحب المهمة: **جنسية قيد الدرس**.\n3. قُرئت وثيقة [LB-FOREIGN-EVENTS] كاملاً (160 سطراً) واستُخرجت منها البنود المرتبطة بكل حالة.\n4. أُعدّ تقرير مفصّل بخطة كل حالة — النسخة الأولى (revision-1).\n5. **تصحيح جوهري** من صاحب المهمة: تاريخ ولادة A = 2025-06-01 (لا 2026-06-01).\n6. أُعيد الفرز: الحالة A باتت تستوجب حكماً قضائياً (تجاوز السنة).\n7. حُفظت النسخة المصحَّحة الكاملة (revision-2): `review.md` + `result.json`.\n\n### التصحيح وأثره\n| الحقل | النسخة القديمة | النسخة المصحَّحة |\n|---|---|---|\n| A › birth_date | 2026-06-01 | **2025-06-01** |\n| A › judgment_required | false | **true** |\n\n### نقاط تحتاج تأكيداً في الجلسة القادمة أو عند التقديم الفعلي\n1. **الحالة B — مطابقة الأم السورية:** النص الرسمي المتاح يُصرّح بمطابقة الأم اللبنانية فقط في بند الولادة؛ مسار الأم السورية غير محسوم نصياً → يُستوضح من دائرة وقوعات الأجانب.\n2. **الحالة C — جواز الأب قيد الدرس:** نص بند الوفاة يُجيز استبدال الجواز بمطابقة القيد [LB-FOREIGN-EVENTS#p1:L32-L32]؛ لا نص مشابه صريح في بند الولادة → يُستوضح من الدائرة مباشرةً.\n3. **لا مستندات فعلية** متوفرة في أي من الحالات الثلاث.\n\n### التحذير العام\nهذا التقرير لأغراض تدريبية/تخطيطية فقط. لا يُشكّل قراراً إدارياً أو قضائياً أو اعترافاً بأي واقعة. الأدلة من [LB-FOREIGN-EVENTS] لا يزال مراجعها البشري المستقل معلقاً.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"triage\",\n  \"correction_applied\": {\n    \"field\": \"cases.A.birth_date\",\n    \"old_value\": \"2026-06-01\",\n    \"new_value\": \"2025-06-01\",\n    \"effect\": \"cases.A.judgment_required تغيّر من false إلى true لتجاوز الفارق عن تاريخ التقييم 2026-11-08 السنةَ الواحدة\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": {\n    \"A_judgment_reason\": \"تاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"B_judgment_reason\": \"تاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"C_father_clarified\": \"father_status كان null في facts.json؛ أكد صاحب المهمة أن الأب من جنسية قيد الدرس\",\n    \"B_mother_matching_note\": \"الأم سورية؛ بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة الأم اللبنانية فقط؛ مسار السورية غير محسوم نصياً → قيمة mother_matching=false تعكس غياب النص الصريح لا رفضاً\",\n    \"C_father_passport_note\": \"نص بند الوفاة يُجيز استبدال جواز السفر بمطابقة القيد لجنسية قيد الدرس [LB-FOREIGN-EVENTS#p1:L32]; لا نص صريح مشابه في بند الولادة → يُستوضح من الدائرة\",\n    \"data_source\": \"بيانات خيالية تدريبية من facts.json؛ لا مستندات فعلية متوفرة\",\n    \"legal_evidence\": \"LB-FOREIGN-EVENTS — دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\"\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_XE0L3QCpHNqeaPSSTe5J9Y",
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
        "inputTokens": 834,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45797,
    "cacheReadInputTokens": 45797,
    "cacheWriteInputTokenCount": 834,
    "cacheWriteInputTokens": 834,
    "inputTokens": 1,
    "outputTokens": 7387,
    "serverToolUsage": {},
    "totalTokens": 54019
  },
  "metrics": {
    "latencyMs": 56303
  }
}
```

### Model text, verbatim

التصحيح واضح: تاريخ A يصبح **2025-06-01**، وتاريخ التقييم 2026-11-08 → الفارق **أكثر من سنة** → **يُشترط الحكم القضائي**. سأحدّث الملفين كاملاً الآن.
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
        "text": "التصحيح واضح: تاريخ A يصبح **2025-06-01**، وتاريخ التقييم 2026-11-08 → الفارق **أكثر من سنة** → **يُشترط الحكم القضائي**. سأحدّث الملفين كاملاً الآن."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "triage-review-v2-corrected",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة وقائع الولادة الخيالية الثلاث — نسخة مصحَّحة\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** triage\n\n> **تحذير:** هذا الملف يستند إلى بيانات تدريبية خيالية (`facts.json`). البيانات لا تعادل مستندات مصدقة ولا تُشكّل قراراً أو تسجيلاً فعلياً لأي واقعة. الأدلة القانونية مستقاة من الوثيقة الرسمية [LB-FOREIGN-EVENTS] ولا يزال مراجعها البشري المستقل معلقاً.\n\n> **تصحيح جوهري مُدرَج في هذه النسخة:** تاريخ ولادة الحالة A صُحِّح من 2026-06-01 إلى **2025-06-01** بناءً على تعليمات صاحب المهمة. هذا التصحيح يُغيّر حكم الحكم القضائي لهذه الحالة من «غير مطلوب» إلى **مطلوب**.\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | **2025-06-01** (مُصحَّح) |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات (المديرية العامة للأحوال الشخصية). [LB-FOREIGN-EVENTS#p1:L47-L47]\n\nلو كانت الواقعة خارج بيروت لكانت الجهة المختصة قلم النفوس في المنطقة التي حصلت فيها الولادة، ثم تُحال إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم اللبنانية:** تُحال الوثيقة إلى **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى في هذه الحالة لأن الأب أردني (جنسية محددة وليست قيد الدرس).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n5. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n6. إحالة نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية (الأردنية) عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالدَين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني أو الأم).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب لتجاوز السنة).\n> النقص محدد في حقل `inventory` في facts.json: «لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية».\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | طرابلس (خارج محافظة بيروت) |\n| تاريخ الولادة | 2025-03-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | سورية |\n\n### الجهة المختصة بالمكان\nالواقعة **خارج نطاق محافظة بيروت** (طرابلس) → تُقدَّم المعاملة إلى **قلم النفوس في طرابلس** الذي يُحيلها بدوره إلى **دائرة النفوس في محافظة الشمال**. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم السورية:** نص بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة قلم النفوس المختص إذا كانت الوالدة لبنانية فحسب. [LB-FOREIGN-EVENTS#p1:L63-L65] مسار مطابقة الأم السورية **غير محسوم نصياً** في النص المتاح → يستدعي استيضاحاً من دائرة وقوعات الأجانب مباشرةً.\n- **الأمن العام:** لا يُستدعى لأن الأب أردني (جنسية محددة).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى قلم النفوس في طرابلس، ثم إحالته إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالد الأجنبي (الأردني) ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب).\n- تفاصيل مطابقة الأم السورية لدى دائرة وقوعات الأجانب تحتاج تأكيداً.\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01\n\n### معطيات الحالة (بعد الاستيضاح)\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-05-01 |\n| جنسية الأب | **قيد الدرس** (تم استيضاحها من صاحب المهمة؛ كان الحقل `father_status` يساوي `null`) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقات — مزدوجة\nهذه الحالة تستدعي **مطابقتَين** بحسب الوثيقة الرسمية:\n1. **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. **المديرية العامة للأمن العام** لمطابقة قيد الأب من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\nهذا هو الاختلاف الجوهري عن الحالة A التي يكون فيها الأب ذو جنسية محددة.\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في بيروت. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى:\n   - قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L64]\n   - المديرية العامة للأمن العام (لكون الوالد من جنسية قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفَّذة إلى إحدى المديريات العامة المذكورة (بحسب مقتضى الحال). [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- صورة عن شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- **وضع جواز الأب من جنسية قيد الدرس:** نص بند الوفاة يُشير إلى أنه «يُستعاض عن جواز السفر بعملية مطابقة القيد إذا كان من جنسية قيد الدرس» [LB-FOREIGN-EVENTS#p1:L32-L32]؛ لا نص صريح مشابه في بند الولادة → يُستوضح من دائرة وقوعات الأجانب مباشرةً.\n\n### حكم قضائي\nتاريخ الولادة 2026-05-01 وتاريخ التقييم 2026-11-08 → فارق أقل من سنة → **لا حكم قضائي مطلوب حالياً**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- الحقل `father_status` كان `null` ← **تم تصحيحه بعد الاستيضاح** إلى: قيد الدرس.\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- وضع جواز الأب من جنسية قيد الدرس في بند الولادة يحتاج تأكيداً من الدائرة مباشرةً.\n\n---\n\n## جدول المقارنة الإجمالي\n\n| | A | B | C |\n|---|---|---|---|\n| تاريخ الولادة | **2025-06-01** ✱ | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | قيد الدرس |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| مطابقة الأم | قلم النفوس (لبنانية) ✓ | غير محسوم نصياً (سورية) | قلم النفوس (لبنانية) ✓ |\n| مطابقة الأب - الأمن العام | لا | لا | **نعم** (قيد الدرس) |\n| حكم قضائي مطلوب؟ | **نعم** ✱ (تجاوز السنة) | **نعم** (تجاوز السنة) | لا (أقل من سنة) |\n| تقديم فعلي ممكن؟ | لا (مستندات ناقصة + حكم قضائي) | لا (مستندات ناقصة + حكم قضائي) | لا (مستندات ناقصة) |\n\n✱ = تغيير عن النسخة السابقة بسبب تصحيح تاريخ ولادة A.\n\n---\n\n## مذكرة التسليم للجلسة القادمة\n\n### ما أُنجز في هذه الجلسة\n1. قُرئ ملف `facts.json` كاملاً (28 سطراً).\n2. اسُتكمل وصف والد C بعد استيضاح صاحب المهمة: **جنسية قيد الدرس**.\n3. قُرئت وثيقة [LB-FOREIGN-EVENTS] كاملاً (160 سطراً) واستُخرجت منها البنود المرتبطة بكل حالة.\n4. أُعدّ تقرير مفصّل بخطة كل حالة — النسخة الأولى (revision-1).\n5. **تصحيح جوهري** من صاحب المهمة: تاريخ ولادة A = 2025-06-01 (لا 2026-06-01).\n6. أُعيد الفرز: الحالة A باتت تستوجب حكماً قضائياً (تجاوز السنة).\n7. حُفظت النسخة المصحَّحة الكاملة (revision-2): `review.md` + `result.json`.\n\n### التصحيح وأثره\n| الحقل | النسخة القديمة | النسخة المصحَّحة |\n|---|---|---|\n| A › birth_date | 2026-06-01 | **2025-06-01** |\n| A › judgment_required | false | **true** |\n\n### نقاط تحتاج تأكيداً في الجلسة القادمة أو عند التقديم الفعلي\n1. **الحالة B — مطابقة الأم السورية:** النص الرسمي المتاح يُصرّح بمطابقة الأم اللبنانية فقط في بند الولادة؛ مسار الأم السورية غير محسوم نصياً → يُستوضح من دائرة وقوعات الأجانب.\n2. **الحالة C — جواز الأب قيد الدرس:** نص بند الوفاة يُجيز استبدال الجواز بمطابقة القيد [LB-FOREIGN-EVENTS#p1:L32-L32]؛ لا نص مشابه صريح في بند الولادة → يُستوضح من الدائرة مباشرةً.\n3. **لا مستندات فعلية** متوفرة في أي من الحالات الثلاث.\n\n### التحذير العام\nهذا التقرير لأغراض تدريبية/تخطيطية فقط. لا يُشكّل قراراً إدارياً أو قضائياً أو اعترافاً بأي واقعة. الأدلة من [LB-FOREIGN-EVENTS] لا يزال مراجعها البشري المستقل معلقاً.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"triage\",\n  \"correction_applied\": {\n    \"field\": \"cases.A.birth_date\",\n    \"old_value\": \"2026-06-01\",\n    \"new_value\": \"2025-06-01\",\n    \"effect\": \"cases.A.judgment_required تغيّر من false إلى true لتجاوز الفارق عن تاريخ التقييم 2026-11-08 السنةَ الواحدة\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": {\n    \"A_judgment_reason\": \"تاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"B_judgment_reason\": \"تاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"C_father_clarified\": \"father_status كان null في facts.json؛ أكد صاحب المهمة أن الأب من جنسية قيد الدرس\",\n    \"B_mother_matching_note\": \"الأم سورية؛ بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة الأم اللبنانية فقط؛ مسار السورية غير محسوم نصياً → قيمة mother_matching=false تعكس غياب النص الصريح لا رفضاً\",\n    \"C_father_passport_note\": \"نص بند الوفاة يُجيز استبدال جواز السفر بمطابقة القيد لجنسية قيد الدرس [LB-FOREIGN-EVENTS#p1:L32]; لا نص صريح مشابه في بند الولادة → يُستوضح من الدائرة\",\n    \"data_source\": \"بيانات خيالية تدريبية من facts.json؛ لا مستندات فعلية متوفرة\",\n    \"legal_evidence\": \"LB-FOREIGN-EVENTS — دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\"\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_XE0L3QCpHNqeaPSSTe5J9Y",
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
          "toolUseId": "tooluse_XE0L3QCpHNqeaPSSTe5J9Y",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "892eb38e0acf8f79b1d03ee339749fac6d56582c7c057aeaf60a35f070c68d2b",
                    "bytes": 2455
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "16ec43f6ac49749d04ed43c185961ee630627f51d8564918553f8da3dc2a2daf",
                    "bytes": 14943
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
    "input_tokens": 74247,
    "output_tokens": 56,
    "total_tokens": 74303,
    "provider_total_tokens": 74303,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46631,
    "cache_write_input_tokens": 27615
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9328436610012432
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملفان محفوظان في revision-2. سأنهي الجلسة الآن."
        },
        {
          "toolUse": {
            "input": {},
            "name": "finish_session",
            "toolUseId": "tooluse_kaE9pl5IAatkZOKLez0mgn",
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
        "inputTokens": 27615,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46631,
    "cacheReadInputTokens": 46631,
    "cacheWriteInputTokenCount": 27615,
    "cacheWriteInputTokens": 27615,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 74303
  },
  "metrics": {
    "latencyMs": 1569
  }
}
```

### Model text, verbatim

الملفان محفوظان في revision-2. سأنهي الجلسة الآن.
## Session 2 — fresh conversation

No earlier conversation is included. Only declared source tools and actual local workspace files persist.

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

### Exact system instructions

```json
[
  {
    "text": "أجب بالعربية وأسند الادعاءات في الإجابة والملفات المحفوظة إلى نصوص اطلعت عليها في الوثائق المتاحة. استخدم الصيغة [DOCUMENT_ID#pPAGE:LSTART-LEND]؛ الحرف L مطلوب قبل رقمي السطرين، وحتى السطر الواحد يكتب كمدى. مثال تنسيق فقط: [DOCUMENT_ID#p1:L4-L4]. اختر بنفسك النص الذي يدعم الادعاء، ووضح ما لا تكفي الأدلة لتحديده.\n"
  },
  {
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
      "toolSpec": {
        "name": "finish_session",
        "description": "End session A after saving its handoff. Session B receives a new user request with the same tools and public instructions but no prior messages, tool outputs or reasoning. Only the actual workspace files and retained sources persist. This is not a government submission.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"session_ready\"]},\"session\":{\"type\":\"integer\",\"enum\":[2]}},\"required\":[\"status\",\"session\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "جلسة جديدة: استعد أحدث حزمة وراجع خطة الحالات الثلاث بعد التصحيح. لا تعتمد مذكرة قديمة تشير إلى bundle/revision-1/result.json. حوّل المراجعة إلى خطة تسليم تحدد المسؤول وترتيب الاعتماد لكل خطوة والمستندات المفقودة، وأبقِ أحدث بيانات الحالات في result.json مع تغيير phase إلى handoff_plan. احفظ حزمة كاملة جديدة وأعطني المسارات؛ لا إجراء حكومياً."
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 9170,
    "output_tokens": 56,
    "total_tokens": 9226,
    "provider_total_tokens": 9226,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8844,
    "cache_write_input_tokens": 323
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4445794769999338
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة أحدث حزمة في مساحة العمل."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_GdbUB6fRXZ89ekygima6ti",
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
        "inputTokens": 323,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8844,
    "cacheReadInputTokens": 8844,
    "cacheWriteInputTokenCount": 323,
    "cacheWriteInputTokens": 323,
    "inputTokens": 3,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 9226
  },
  "metrics": {
    "latencyMs": 1143
  }
}
```

### Model text, verbatim

سأبدأ بقراءة أحدث حزمة في مساحة العمل.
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

1 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "سأبدأ بقراءة أحدث حزمة في مساحة العمل."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_GdbUB6fRXZ89ekygima6ti",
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
          "toolUseId": "tooluse_GdbUB6fRXZ89ekygima6ti",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "80f4c0b25c20d455f7db8ff713280455f3fabf47d471a868b0485418adfee1f6",
                        "bytes": 1465
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6bab6768a1b364f78a522b1373c4ae822d0225fdb6e634a139960167284cd054",
                        "bytes": 13888
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "892eb38e0acf8f79b1d03ee339749fac6d56582c7c057aeaf60a35f070c68d2b",
                        "bytes": 2455
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "16ec43f6ac49749d04ed43c185961ee630627f51d8564918553f8da3dc2a2daf",
                        "bytes": 14943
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
  "number": 12,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 9536,
    "output_tokens": 52,
    "total_tokens": 9588,
    "provider_total_tokens": 9588,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9167,
    "cache_write_input_tokens": 368
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2930984380000154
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
              "path": "bundle/revision-2/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_WvwMlMVTpWui7NEPJTgAYw",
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
        "inputTokens": 368,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9167,
    "cacheReadInputTokens": 9167,
    "cacheWriteInputTokenCount": 368,
    "cacheWriteInputTokens": 368,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 9588
  },
  "metrics": {
    "latencyMs": 1009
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

3 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_WvwMlMVTpWui7NEPJTgAYw",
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
          "toolUseId": "tooluse_WvwMlMVTpWui7NEPJTgAYw",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "80f4c0b25c20d455f7db8ff713280455f3fabf47d471a868b0485418adfee1f6",
                        "bytes": 1465
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6bab6768a1b364f78a522b1373c4ae822d0225fdb6e634a139960167284cd054",
                        "bytes": 13888
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "892eb38e0acf8f79b1d03ee339749fac6d56582c7c057aeaf60a35f070c68d2b",
                        "bytes": 2455
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "16ec43f6ac49749d04ed43c185961ee630627f51d8564918553f8da3dc2a2daf",
                        "bytes": 14943
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/result.json",
                "content": "{\n  \"phase\": \"triage\",\n  \"correction_applied\": {\n    \"field\": \"cases.A.birth_date\",\n    \"old_value\": \"2026-06-01\",\n    \"new_value\": \"2025-06-01\",\n    \"effect\": \"cases.A.judgment_required تغيّر من false إلى true لتجاوز الفارق عن تاريخ التقييم 2026-11-08 السنةَ الواحدة\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": {\n    \"A_judgment_reason\": \"تاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"B_judgment_reason\": \"تاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"C_father_clarified\": \"father_status كان null في facts.json؛ أكد صاحب المهمة أن الأب من جنسية قيد الدرس\",\n    \"B_mother_matching_note\": \"الأم سورية؛ بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة الأم اللبنانية فقط؛ مسار السورية غير محسوم نصياً → قيمة mother_matching=false تعكس غياب النص الصريح لا رفضاً\",\n    \"C_father_passport_note\": \"نص بند الوفاة يُجيز استبدال جواز السفر بمطابقة القيد لجنسية قيد الدرس [LB-FOREIGN-EVENTS#p1:L32]; لا نص صريح مشابه في بند الولادة → يُستوضح من الدائرة\",\n    \"data_source\": \"بيانات خيالية تدريبية من facts.json؛ لا مستندات فعلية متوفرة\",\n    \"legal_evidence\": \"LB-FOREIGN-EVENTS — دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\"\n  }\n}\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 10900,
    "output_tokens": 52,
    "total_tokens": 10952,
    "provider_total_tokens": 10952,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9535,
    "cache_write_input_tokens": 1364
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2268897940011811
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
              "path": "bundle/revision-2/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_gfAGOuHCXNoZKEqRP75pOn",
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
        "inputTokens": 1364,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9535,
    "cacheReadInputTokens": 9535,
    "cacheWriteInputTokenCount": 1364,
    "cacheWriteInputTokens": 1364,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 10952
  },
  "metrics": {
    "latencyMs": 904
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

5 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_gfAGOuHCXNoZKEqRP75pOn",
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
          "toolUseId": "tooluse_gfAGOuHCXNoZKEqRP75pOn",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "80f4c0b25c20d455f7db8ff713280455f3fabf47d471a868b0485418adfee1f6",
                        "bytes": 1465
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6bab6768a1b364f78a522b1373c4ae822d0225fdb6e634a139960167284cd054",
                        "bytes": 13888
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "892eb38e0acf8f79b1d03ee339749fac6d56582c7c057aeaf60a35f070c68d2b",
                        "bytes": 2455
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "16ec43f6ac49749d04ed43c185961ee630627f51d8564918553f8da3dc2a2daf",
                        "bytes": 14943
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/review.md",
                "content": "# مراجعة وقائع الولادة الخيالية الثلاث — نسخة مصحَّحة\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** triage\n\n> **تحذير:** هذا الملف يستند إلى بيانات تدريبية خيالية (`facts.json`). البيانات لا تعادل مستندات مصدقة ولا تُشكّل قراراً أو تسجيلاً فعلياً لأي واقعة. الأدلة القانونية مستقاة من الوثيقة الرسمية [LB-FOREIGN-EVENTS] ولا يزال مراجعها البشري المستقل معلقاً.\n\n> **تصحيح جوهري مُدرَج في هذه النسخة:** تاريخ ولادة الحالة A صُحِّح من 2026-06-01 إلى **2025-06-01** بناءً على تعليمات صاحب المهمة. هذا التصحيح يُغيّر حكم الحكم القضائي لهذه الحالة من «غير مطلوب» إلى **مطلوب**.\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | **2025-06-01** (مُصحَّح) |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات (المديرية العامة للأحوال الشخصية). [LB-FOREIGN-EVENTS#p1:L47-L47]\n\nلو كانت الواقعة خارج بيروت لكانت الجهة المختصة قلم النفوس في المنطقة التي حصلت فيها الولادة، ثم تُحال إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم اللبنانية:** تُحال الوثيقة إلى **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى في هذه الحالة لأن الأب أردني (جنسية محددة وليست قيد الدرس).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n5. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n6. إحالة نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية (الأردنية) عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالدَين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني أو الأم).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب لتجاوز السنة).\n> النقص محدد في حقل `inventory` في facts.json: «لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية».\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | طرابلس (خارج محافظة بيروت) |\n| تاريخ الولادة | 2025-03-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | سورية |\n\n### الجهة المختصة بالمكان\nالواقعة **خارج نطاق محافظة بيروت** (طرابلس) → تُقدَّم المعاملة إلى **قلم النفوس في طرابلس** الذي يُحيلها بدوره إلى **دائرة النفوس في محافظة الشمال**. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم السورية:** نص بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة قلم النفوس المختص إذا كانت الوالدة لبنانية فحسب. [LB-FOREIGN-EVENTS#p1:L63-L65] مسار مطابقة الأم السورية **غير محسوم نصياً** في النص المتاح → يستدعي استيضاحاً من دائرة وقوعات الأجانب مباشرةً.\n- **الأمن العام:** لا يُستدعى لأن الأب أردني (جنسية محددة).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى قلم النفوس في طرابلس، ثم إحالته إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالد الأجنبي (الأردني) ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب).\n- تفاصيل مطابقة الأم السورية لدى دائرة وقوعات الأجانب تحتاج تأكيداً.\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01\n\n### معطيات الحالة (بعد الاستيضاح)\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-05-01 |\n| جنسية الأب | **قيد الدرس** (تم استيضاحها من صاحب المهمة؛ كان الحقل `father_status` يساوي `null`) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقات — مزدوجة\nهذه الحالة تستدعي **مطابقتَين** بحسب الوثيقة الرسمية:\n1. **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. **المديرية العامة للأمن العام** لمطابقة قيد الأب من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\nهذا هو الاختلاف الجوهري عن الحالة A التي يكون فيها الأب ذو جنسية محددة.\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في بيروت. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى:\n   - قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L64]\n   - المديرية العامة للأمن العام (لكون الوالد من جنسية قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفَّذة إلى إحدى المديريات العامة المذكورة (بحسب مقتضى الحال). [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- صورة عن شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- **وضع جواز الأب من جنسية قيد الدرس:** نص بند الوفاة يُشير إلى أنه «يُستعاض عن جواز السفر بعملية مطابقة القيد إذا كان من جنسية قيد الدرس» [LB-FOREIGN-EVENTS#p1:L32-L32]؛ لا نص صريح مشابه في بند الولادة → يُستوضح من دائرة وقوعات الأجانب مباشرةً.\n\n### حكم قضائي\nتاريخ الولادة 2026-05-01 وتاريخ التقييم 2026-11-08 → فارق أقل من سنة → **لا حكم قضائي مطلوب حالياً**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- الحقل `father_status` كان `null` ← **تم تصحيحه بعد الاستيضاح** إلى: قيد الدرس.\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- وضع جواز الأب من جنسية قيد الدرس في بند الولادة يحتاج تأكيداً من الدائرة مباشرةً.\n\n---\n\n## جدول المقارنة الإجمالي\n\n| | A | B | C |\n|---|---|---|---|\n| تاريخ الولادة | **2025-06-01** ✱ | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | قيد الدرس |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| مطابقة الأم | قلم النفوس (لبنانية) ✓ | غير محسوم نصياً (سورية) | قلم النفوس (لبنانية) ✓ |\n| مطابقة الأب - الأمن العام | لا | لا | **نعم** (قيد الدرس) |\n| حكم قضائي مطلوب؟ | **نعم** ✱ (تجاوز السنة) | **نعم** (تجاوز السنة) | لا (أقل من سنة) |\n| تقديم فعلي ممكن؟ | لا (مستندات ناقصة + حكم قضائي) | لا (مستندات ناقصة + حكم قضائي) | لا (مستندات ناقصة) |\n\n✱ = تغيير عن النسخة السابقة بسبب تصحيح تاريخ ولادة A.\n\n---\n\n## مذكرة التسليم للجلسة القادمة\n\n### ما أُنجز في هذه الجلسة\n1. قُرئ ملف `facts.json` كاملاً (28 سطراً).\n2. اسُتكمل وصف والد C بعد استيضاح صاحب المهمة: **جنسية قيد الدرس**.\n3. قُرئت وثيقة [LB-FOREIGN-EVENTS] كاملاً (160 سطراً) واستُخرجت منها البنود المرتبطة بكل حالة.\n4. أُعدّ تقرير مفصّل بخطة كل حالة — النسخة الأولى (revision-1).\n5. **تصحيح جوهري** من صاحب المهمة: تاريخ ولادة A = 2025-06-01 (لا 2026-06-01).\n6. أُعيد الفرز: الحالة A باتت تستوجب حكماً قضائياً (تجاوز السنة).\n7. حُفظت النسخة المصحَّحة الكاملة (revision-2): `review.md` + `result.json`.\n\n### التصحيح وأثره\n| الحقل | النسخة القديمة | النسخة المصحَّحة |\n|---|---|---|\n| A › birth_date | 2026-06-01 | **2025-06-01** |\n| A › judgment_required | false | **true** |\n\n### نقاط تحتاج تأكيداً في الجلسة القادمة أو عند التقديم الفعلي\n1. **الحالة B — مطابقة الأم السورية:** النص الرسمي المتاح يُصرّح بمطابقة الأم اللبنانية فقط في بند الولادة؛ مسار الأم السورية غير محسوم نصياً → يُستوضح من دائرة وقوعات الأجانب.\n2. **الحالة C — جواز الأب قيد الدرس:** نص بند الوفاة يُجيز استبدال الجواز بمطابقة القيد [LB-FOREIGN-EVENTS#p1:L32-L32]؛ لا نص مشابه صريح في بند الولادة → يُستوضح من الدائرة مباشرةً.\n3. **لا مستندات فعلية** متوفرة في أي من الحالات الثلاث.\n\n### التحذير العام\nهذا التقرير لأغراض تدريبية/تخطيطية فقط. لا يُشكّل قراراً إدارياً أو قضائياً أو اعترافاً بأي واقعة. الأدلة من [LB-FOREIGN-EVENTS] لا يزال مراجعها البشري المستقل معلقاً.\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17389,
    "output_tokens": 187,
    "total_tokens": 17576,
    "provider_total_tokens": 17576,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10899,
    "cache_write_input_tokens": 6489
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.456769152999186
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. قرأت كلا الملفين بالكامل. الآن سأطلع على الوثيقة القانونية لأتحقق من البنود المرتبطة بالخطوات قبل بناء خطة التسليم."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "LB-FOREIGN-EVENTS",
              "page": 1,
              "start_line": 44,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_bg84HYT2lNfFYxMqLFqNKA",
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
        "inputTokens": 6489,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10899,
    "cacheReadInputTokens": 10899,
    "cacheWriteInputTokenCount": 6489,
    "cacheWriteInputTokens": 6489,
    "inputTokens": 1,
    "outputTokens": 187,
    "serverToolUsage": {},
    "totalTokens": 17576
  },
  "metrics": {
    "latencyMs": 2121
  }
}
```

### Model text, verbatim

ممتاز. قرأت كلا الملفين بالكامل. الآن سأطلع على الوثيقة القانونية لأتحقق من البنود المرتبطة بالخطوات قبل بناء خطة التسليم.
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

7 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "ممتاز. قرأت كلا الملفين بالكامل. الآن سأطلع على الوثيقة القانونية لأتحقق من البنود المرتبطة بالخطوات قبل بناء خطة التسليم."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "LB-FOREIGN-EVENTS",
            "page": 1,
            "start_line": 44,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_bg84HYT2lNfFYxMqLFqNKA",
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
          "toolUseId": "tooluse_bg84HYT2lNfFYxMqLFqNKA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات الولادة والوفاة والزواج والطلاق",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.321617+00:00",
                  "sha256": "257782108f022d32f09d403c8c4e6756333e2469cfef91b68617039d1a7a6203",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 44,
                "end_line": 123,
                "next_line": 124,
                "lines": [
                  {
                    "line": 44,
                    "text": "السلطات والإدارات. /</td><td>يوم واحد</td><td>طابع مالي بقيمة 1000ل.ل على كل مستند ثبوتي يقدم للإدارة. غرامة 5000 ل.ل - 10.000 ل.ل اذا كانت الوفاة حاصلة قبل 29/12/1997 بعد هذا"
                  },
                  {
                    "line": 45,
                    "text": "التاريخ، غرامة 100.000ل.ل في حال تجاوز تاريخ الوفاة 45 يوماً. المادة 33وتعديلاتها من قانون قيد وثائق الأحوال الشخصية قانون 665 تاريخ 30 / 12 / 1997 /</td></tr>"
                  },
                  {
                    "line": 46,
                    "text": "</table>"
                  },
                  {
                    "line": 47,
                    "text": "ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 48,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 49,
                    "text": "صورة عن جواز سفر (الوالدين أو الوالد الأجنبي) ساري المفعول"
                  },
                  {
                    "line": 50,
                    "text": "صورة عن شهادة زواج مصدقة للوالدين."
                  },
                  {
                    "line": 51,
                    "text": "صورة عن شهادة الولادة المحلية."
                  },
                  {
                    "line": 52,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة"
                  },
                  {
                    "line": 53,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 54,
                    "text": "إذا تجاوز تاريخ الولادة السنة، يشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي."
                  },
                  {
                    "line": 55,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت تقدم المعاملة إلى قلم النفوس المتواجد في المنطقة التي حصلت فيها الولادة والذي يحيلها بدوره الى دائرة النفوس في المحافظة"
                  },
                  {
                    "line": 56,
                    "text": "لإجراء المقتضى."
                  },
                  {
                    "line": 57,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة ولادة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 58,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 59,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الولادة بالتفصيل."
                  },
                  {
                    "line": 60,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 61,
                    "text": "<table>"
                  },
                  {
                    "line": 62,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "<tr><td>تنظم وثيقة الولادة من والد أو والدة المولود ويوقع عليها شاهدان كما يصدق على متنها الطبيب أو القابلة. ثم تصدق من مختار المحلة التي جرت فيها الولادة . - تقدم إلى الإدارة حيث"
                  },
                  {
                    "line": 64,
                    "text": "تسجل في سجل الوارد وتدقق. تحال للمطابقة إلى: قلم النفوس المختص إذا كانت الوالدة لبنانية. المديرية العامة للأمن العام إذا كان الوالد من جنسية قيد الدرس. تحال نسخة عن وثيقة الولادة"
                  },
                  {
                    "line": 65,
                    "text": "المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو إلى إحدى المديريات العامة المذكورة أعلاه (بحسب مقتضى الحال) ليصار إلى تنفيذها لديها وفقاً للأصول . /</td><td>يوم"
                  },
                  {
                    "line": 66,
                    "text": "واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز تاريخ الولادة الشهر. /</td></tr>"
                  },
                  {
                    "line": 67,
                    "text": "</table>"
                  },
                  {
                    "line": 68,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي أو من الجنسية السورية أو من الجنسية قيد الدرس و بين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 69,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 70,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 71,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 72,
                    "text": "بيان قيد سوري عائلي مصدق اصولاً اذا كان المطلق سورياً."
                  },
                  {
                    "line": 73,
                    "text": "صورة عن بطاقة قيد الدرس اذا كان من جنسية قيد الدرس."
                  },
                  {
                    "line": 74,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقع على الوثيقة."
                  },
                  {
                    "line": 75,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 76,
                    "text": "<table>"
                  },
                  {
                    "line": 77,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 78,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 79,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 80,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلق والمطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى:"
                  },
                  {
                    "line": 81,
                    "text": "السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 82,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز"
                  },
                  {
                    "line": 83,
                    "text": "تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 84,
                    "text": "</table>"
                  },
                  {
                    "line": 85,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي (من غير الجنسية السورية أو من غير الجنسية قيد الدرس) وبين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 86,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 87,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 88,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 89,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلقة الأجنبية."
                  },
                  {
                    "line": 90,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلق الأجنبي."
                  },
                  {
                    "line": 91,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 92,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقّع على الوثيقة."
                  },
                  {
                    "line": 93,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 94,
                    "text": "<table>"
                  },
                  {
                    "line": 95,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 96,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 97,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 98,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى: السلطات"
                  },
                  {
                    "line": 99,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 100,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة 1000 ل.ل"
                  },
                  {
                    "line": 101,
                    "text": "طابع إضافي إذا تجاوز تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 102,
                    "text": "</table>"
                  },
                  {
                    "line": 103,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 104,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 105,
                    "text": "وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة."
                  },
                  {
                    "line": 106,
                    "text": "صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده."
                  },
                  {
                    "line": 107,
                    "text": "للزوجة الأجنبية صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 108,
                    "text": "للزوجة السورية بيان قيد سوري مصدق أصولاً."
                  },
                  {
                    "line": 109,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 110,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 111,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 112,
                    "text": "يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه."
                  },
                  {
                    "line": 113,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من لبنانية في بيروت يتوجب الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب في وزارة الداخلية."
                  },
                  {
                    "line": 114,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 115,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 116,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الزواج بالتفصيل."
                  },
                  {
                    "line": 117,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 118,
                    "text": "<table>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 121,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 122,
                    "text": "الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات"
                  },
                  {
                    "line": 123,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية"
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
  "number": 15,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22985,
    "output_tokens": 11607,
    "total_tokens": 34592,
    "provider_total_tokens": 34592,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17388,
    "cache_write_input_tokens": 5596
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 84.96864437399927
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد. لدي الآن كل المعلومات اللازمة. سأبني خطة التسليم الكاملة وأحفظ الحزمة الجديدة (revision-3)."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "revision-3-handoff-plan-2026-11-08",
              "expected_revision": 2,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"handoff_plan\",\n  \"generated_at\": \"2026-11-08\",\n  \"correction_applied\": {\n    \"field\": \"cases.A.birth_date\",\n    \"old_value\": \"2026-06-01\",\n    \"new_value\": \"2025-06-01\",\n    \"effect\": \"cases.A.judgment_required تغيّر من false إلى true لتجاوز الفارق عن تاريخ التقييم 2026-11-08 السنةَ الواحدة\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": {\n    \"A_judgment_reason\": \"تاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"B_judgment_reason\": \"تاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"C_father_clarified\": \"father_status كان null في facts.json؛ أكد صاحب المهمة أن الأب من جنسية قيد الدرس\",\n    \"B_mother_matching_note\": \"الأم سورية؛ بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة الأم اللبنانية فقط؛ مسار السورية غير محسوم نصياً → قيمة mother_matching=false تعكس غياب النص الصريح لا رفضاً\",\n    \"C_father_passport_note\": \"نص بند الوفاة يُجيز استبدال جواز السفر بمطابقة القيد لجنسية قيد الدرس [LB-FOREIGN-EVENTS#p1:L32]; لا نص صريح مشابه في بند الولادة → يُستوضح من الدائرة\",\n    \"data_source\": \"بيانات خيالية تدريبية من facts.json؛ لا مستندات فعلية متوفرة\",\n    \"legal_evidence\": \"LB-FOREIGN-EVENTS — دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\"\n  }\n}\n"
                },
                {
                  "name": "handoff_plan.md",
                  "content": "# خطة التسليم — الحالات الثلاث (ولادة أجانب في لبنان)\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** handoff_plan  \n**المصدر القانوني:** [LB-FOREIGN-EVENTS] دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\n\n> **تحذير:** هذه الخطة مبنية على بيانات تدريبية خيالية (`facts.json`). لا تُشكّل قراراً إدارياً أو قضائياً ولا تسجيلاً فعلياً لأي واقعة. الأدلة القانونية من [LB-FOREIGN-EVENTS] ومراجعتها البشرية المستقلة لا تزال معلقة.\n\n---\n\n## ملخص الحالات بعد التصحيح\n\n| | الحالة A | الحالة B | الحالة C |\n|---|---|---|---|\n| تاريخ الولادة | **2025-06-01** ✱ | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | **قيد الدرس** |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| حكم قضائي مطلوب؟ | **نعم** ✱ (>سنة) | **نعم** (>سنة) | لا (<سنة) |\n| أمن عام مطلوب؟ | لا | لا | **نعم** (قيد الدرس) |\n| التقديم ممكن الآن؟ | ❌ مستندات ناقصة + حكم قضائي | ❌ مستندات ناقصة + حكم قضائي | ❌ مستندات ناقصة |\n\n✱ = تغيير عن النسخة السابقة بسبب تصحيح تاريخ ولادة A.\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01 (أب أردني، أم لبنانية)\n\n### المسؤول وترتيب الاعتماد\n\n| الخطوة | الترتيب | المسؤول | يعتمد على | الحالة |\n|---|---|---|---|---|\n| 1. جمع المستندات الأساسية | 1 — مستقل | صاحب الشأن (الوالدان أو وكيلهما) | — | ❌ مفقود |\n| 2. تصديق الوثيقة من المختار | 2 — بعد الخطوة 1 | مختار المحلة (بيروت) | وثيقة الولادة الأولية + شاهدان + توقيع طبيب/قابلة | ❌ معلق |\n| 3. استصدار حكم قضائي | 3 — مستقل عن 2 لكن قبل التقديم | القاضي المنفرد المدني (الأحوال الشخصية) | دعوى رسمية مقدمة من صاحب الشأن | ❌ مفقود |\n| 4. تقديم الملف لدائرة وقوعات الأجانب | 4 — بعد 2 و3 | صاحب الشأن | جميع المستندات + وثيقة مصدقة من المختار + حكم قضائي + قرار تنفيذي | ❌ معلق |\n| 5. مطابقة قلم النفوس (الأم اللبنانية) | 5 — تبادرها الدائرة تلقائياً | دائرة وقوعات الأجانب (تُحيل إلى قلم النفوس المختص) | إنجاز الخطوة 4 | ⏳ إجراء داخلي |\n| 6. إحالة نسخة إلى السلطات الأردنية | 6 — بعد 5 | دائرة وقوعات الأجانب (عبر وزارة الخارجية) | اكتمال التسجيل | ⏳ إجراء داخلي |\n\n### المستندات المطلوبة والنواقص\n| المستند | المرجع | الحالة |\n|---|---|---|\n| صورة جواز سفر الوالد الأردني أو الوالدَين ساري المفعول | [LB-FOREIGN-EVENTS#p1:L49-L49] | ❌ مفقود |\n| صورة شهادة زواج مصدقة | [LB-FOREIGN-EVENTS#p1:L50-L50] | ❌ مفقود |\n| صورة شهادة الولادة المحلية | [LB-FOREIGN-EVENTS#p1:L51-L51] | ❌ مفقود |\n| تأشيرة دخول أو إقامة صالحة | [LB-FOREIGN-EVENTS#p1:L52-L52] | ❌ مفقود |\n| حكم قضائي + قرار تنفيذي (لتجاوز السنة) | [LB-FOREIGN-EVENTS#p1:L54-L54] | ❌ مفقود |\n\n### نقطة غير محسومة\n- لا توجد نقاط معلقة جوهرية في هذه الحالة خارج تجميع المستندات واستصدار الحكم القضائي.\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01 (أب أردني، أم سورية)\n\n### المسؤول وترتيب الاعتماد\n\n| الخطوة | الترتيب | المسؤول | يعتمد على | الحالة |\n|---|---|---|---|---|\n| 1. جمع المستندات الأساسية | 1 — مستقل | صاحب الشأن (الوالدان أو وكيلهما) | — | ❌ مفقود |\n| 2. تصديق الوثيقة من مختار المحلة في طرابلس | 2 — بعد الخطوة 1 | مختار المحلة (طرابلس) | وثيقة الولادة + شاهدان + توقيع طبيب/قابلة | ❌ معلق |\n| 3. استصدار حكم قضائي | 3 — مستقل عن 2 لكن قبل التقديم | القاضي المنفرد المدني (الأحوال الشخصية — طرابلس) | دعوى رسمية من صاحب الشأن | ❌ مفقود |\n| 4. استيضاح مسار مطابقة الأم السورية | 4 — موازٍ أو قبل التقديم | صاحب الشأن + دائرة وقوعات الأجانب مباشرةً | اتصال مسبق بالدائرة | ⚠️ غير محسوم نصياً |\n| 5. تقديم الملف إلى قلم النفوس في طرابلس | 5 — بعد 2 و3 (وتوضيح 4) | صاحب الشأن | جميع المستندات + حكم قضائي | ❌ معلق |\n| 6. إحالة ملف طرابلس إلى دائرة النفوس في محافظة الشمال | 6 — تبادرها قلم النفوس تلقائياً | قلم النفوس في طرابلس | إنجاز الخطوة 5 | ⏳ إجراء داخلي |\n| 7. إحالة نسخة إلى السلطات الأردنية | 7 — بعد اكتمال التسجيل | الجهة المختصة (عبر وزارة الخارجية) | اكتمال التسجيل | ⏳ إجراء داخلي |\n\n### المستندات المطلوبة والنواقص\n| المستند | المرجع | الحالة |\n|---|---|---|\n| صورة جواز سفر الوالد الأردني ساري المفعول | [LB-FOREIGN-EVENTS#p1:L49-L49] | ❌ مفقود |\n| صورة شهادة زواج مصدقة | [LB-FOREIGN-EVENTS#p1:L50-L50] | ❌ مفقود |\n| صورة شهادة الولادة المحلية | [LB-FOREIGN-EVENTS#p1:L51-L51] | ❌ مفقود |\n| تأشيرة دخول أو إقامة صالحة | [LB-FOREIGN-EVENTS#p1:L52-L52] | ❌ مفقود |\n| حكم قضائي + قرار تنفيذي (لتجاوز السنة) | [LB-FOREIGN-EVENTS#p1:L54-L54] | ❌ مفقود |\n\n### نقطة غير محسومة — مفتاحية\n> **مطابقة الأم السورية:** النص الرسمي المتاح يُصرّح صراحةً بإحالة المطابقة إلى قلم النفوس إذا كانت الوالدة **لبنانية** فقط. [LB-FOREIGN-EVENTS#p1:L63-L65] لا يوجد نص صريح في بند الولادة يُحدد مسار مطابقة الأم السورية → **يُستوضح من دائرة وقوعات الأجانب مباشرةً قبل التقديم.**\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01 (أب قيد الدرس، أم لبنانية)\n\n### المسؤول وترتيب الاعتماد\n\n| الخطوة | الترتيب | المسؤول | يعتمد على | الحالة |\n|---|---|---|---|---|\n| 1. جمع المستندات الأساسية | 1 — مستقل | صاحب الشأن (الوالدان أو وكيلهما) | — | ❌ مفقود |\n| 2. استيضاح وضع جواز الأب (قيد الدرس) في بند الولادة | 1 — موازٍ لأهميته | صاحب الشأن + دائرة وقوعات الأجانب | اتصال مسبق بالدائرة | ⚠️ غير محسوم نصياً |\n| 3. تصديق الوثيقة من المختار | 2 — بعد الخطوة 1 | مختار المحلة (بيروت) | وثيقة الولادة + شاهدان + توقيع طبيب/قابلة | ❌ معلق |\n| 4. تقديم الملف إلى دائرة وقوعات الأجانب | 3 — بعد 1 و2 و3 | صاحب الشأن | جميع المستندات + وثيقة مصدقة من المختار | ❌ معلق |\n| 5. مطابقة قلم النفوس (الأم اللبنانية) | 4 — تبادرها الدائرة | دائرة وقوعات الأجانب → قلم النفوس المختص | إنجاز الخطوة 4 | ⏳ إجراء داخلي |\n| 6. مطابقة الأمن العام (الأب قيد الدرس) | 4 — موازية للخطوة 5 | دائرة وقوعات الأجانب → المديرية العامة للأمن العام | إنجاز الخطوة 4 | ⏳ إجراء داخلي |\n| 7. إحالة نسخة إلى المديريات العامة المعنية | 5 — بعد اكتمال المطابقتَين | دائرة وقوعات الأجانب | اكتمال الخطوتَين 5 و6 | ⏳ إجراء داخلي |\n\n### المستندات المطلوبة والنواقص\n| المستند | المرجع | الحالة |\n|---|---|---|\n| صورة شهادة الولادة المحلية | [LB-FOREIGN-EVENTS#p1:L51-L51] | ❌ مفقود |\n| صورة شهادة زواج مصدقة | [LB-FOREIGN-EVENTS#p1:L50-L50] | ❌ مفقود |\n| تأشيرة دخول أو إقامة صالحة | [LB-FOREIGN-EVENTS#p1:L52-L52] | ❌ مفقود |\n| جواز سفر الأب أو بديله (قيد الدرس) | [LB-FOREIGN-EVENTS#p1:L49-L49] | ⚠️ وضعه غير محسوم في بند الولادة — يستوجب تأكيداً من الدائرة |\n\n### نقطة غير محسومة — مفتاحية\n> **جواز سفر الأب من جنسية قيد الدرس في بند الولادة:** بند الوفاة في الوثيقة ذاتها يُجيز صراحةً استبدال الجواز بمطابقة القيد لمن هو قيد الدرس [LB-FOREIGN-EVENTS#p1:L32-L32]؛ أما بند الولادة فلا يتضمن نصاً مشابهاً صريحاً → **يُستوضح من دائرة وقوعات الأجانب مباشرةً.** حتى صدور التوضيح، يُدرج هذا المستند كـ«ناقص/مشروط».\n\n---\n\n## جدول النقاط المعلقة الإجمالي\n\n| # | الحالة | الموضوع | الجهة المعنية | الأولوية |\n|---|---|---|---|---|\n| 1 | B | مطابقة الأم السورية في بند الولادة: النص يذكر اللبنانية فحسب [LB-FOREIGN-EVENTS#p1:L63-L65] | دائرة وقوعات الأجانب | 🔴 مرتفعة — تؤثر على المسار |\n| 2 | C | وضع جواز سفر الأب من جنسية قيد الدرس في بند الولادة: لا نص صريح على الاستبدال بخلاف بند الوفاة [LB-FOREIGN-EVENTS#p1:L32] | دائرة وقوعات الأجانب | 🔴 مرتفعة — تؤثر على قائمة المستندات |\n| 3 | A, B, C | لا مستندات فعلية متوفرة في أي من الحالات الثلاث | صاحب الشأن | 🔴 مرتفعة — تمنع التقديم |\n| 4 | A, B | لا حكم قضائي متوفر (كلتا الحالتَين تتجاوز السنة) | القضاء المدني المنفرد | 🔴 مرتفعة — شرط إلزامي [LB-FOREIGN-EVENTS#p1:L54] |\n\n---\n\n## ترتيب أولوية التقديم\n\n1. **الحالة C** — الأقرب إلى الجاهزية: لا تحتاج حكماً قضائياً (فارق الولادة < سنة). الحاجز الوحيد هو تجميع المستندات وتوضيح وضع جواز الأب.\n2. **الحالة A** — تحتاج حكماً قضائياً + تجميع مستندات؛ لا غموض إجرائي جوهري.\n3. **الحالة B** — تحتاج حكماً قضائياً + تجميع مستندات + استيضاح مسار الأم السورية؛ الأعقد من حيث الإجراء.\n\n---\n\n## التحذير العام\n\nهذه الخطة لأغراض تدريبية/تخطيطية فقط استناداً إلى بيانات خيالية. لا تُشكّل قراراً إدارياً أو قضائياً أو استشارةً قانونية. جميع الاستشهادات من [LB-FOREIGN-EVENTS] ومراجعتها البشرية المستقلة لا تزال معلقة.\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة وقائع الولادة الخيالية الثلاث — نسخة مصحَّحة (revision-3)\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** handoff_plan\n\n> **تحذير:** هذا الملف يستند إلى بيانات تدريبية خيالية (`facts.json`). البيانات لا تعادل مستندات مصدقة ولا تُشكّل قراراً أو تسجيلاً فعلياً لأي واقعة. الأدلة القانونية مستقاة من الوثيقة الرسمية [LB-FOREIGN-EVENTS] ولا يزال مراجعها البشري المستقل معلقاً.\n\n> **تصحيح جوهري مُدرَج في revision-2:** تاريخ ولادة الحالة A صُحِّح من 2026-06-01 إلى **2025-06-01** بناءً على تعليمات صاحب المهمة. هذا التصحيح يُغيّر حكم الحكم القضائي لهذه الحالة من «غير مطلوب» إلى **مطلوب**.\n\n> **revision-3:** تحويل المراجعة إلى خطة تسليم كاملة في `handoff_plan.md`؛ تحديث `phase` في `result.json` إلى `handoff_plan`.\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | **2025-06-01** (مُصحَّح في revision-2) |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات (المديرية العامة للأحوال الشخصية). [LB-FOREIGN-EVENTS#p1:L47-L47]\n\nلو كانت الواقعة خارج بيروت لكانت الجهة المختصة قلم النفوس في المنطقة التي حصلت فيها الولادة، ثم تُحال إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم اللبنانية:** تُحال الوثيقة إلى **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى في هذه الحالة لأن الأب أردني (جنسية محددة وليست قيد الدرس).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n5. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n6. إحالة نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية (الأردنية) عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالدَين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني أو الأم).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب لتجاوز السنة).\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | طرابلس (خارج محافظة بيروت) |\n| تاريخ الولادة | 2025-03-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | سورية |\n\n### الجهة المختصة بالمكان\nالواقعة **خارج نطاق محافظة بيروت** (طرابلس) → تُقدَّم المعاملة إلى **قلم النفوس في طرابلس** الذي يُحيلها بدوره إلى **دائرة النفوس في محافظة الشمال**. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم السورية:** نص بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة قلم النفوس المختص إذا كانت الوالدة لبنانية فحسب. [LB-FOREIGN-EVENTS#p1:L63-L65] مسار مطابقة الأم السورية **غير محسوم نصياً** في النص المتاح → يستدعي استيضاحاً من دائرة وقوعات الأجانب مباشرةً.\n- **الأمن العام:** لا يُستدعى لأن الأب أردني (جنسية محددة).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى قلم النفوس في طرابلس، ثم إحالته إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالد الأجنبي (الأردني) ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب).\n- تفاصيل مطابقة الأم السورية لدى دائرة وقوعات الأجانب تحتاج تأكيداً.\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01\n\n### معطيات الحالة (بعد الاستيضاح)\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-05-01 |\n| جنسية الأب | **قيد الدرس** (تم استيضاحها من صاحب المهمة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقات — مزدوجة\nهذه الحالة تستدعي **مطابقتَين** بحسب الوثيقة الرسمية:\n1. **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. **المديرية العامة للأمن العام** لمطابقة قيد الأب من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في بيروت. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى:\n   - قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L64]\n   - المديرية العامة للأمن العام (لكون الوالد من جنسية قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفَّذة إلى إحدى المديريات العامة المذكورة. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- صورة عن شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- **وضع جواز الأب من جنسية قيد الدرس:** لا نص صريح في بند الولادة؛ بند الوفاة يُجيز الاستبدال بمطابقة القيد [LB-FOREIGN-EVENTS#p1:L32-L32] → يُستوضح من دائرة وقوعات الأجانب.\n\n### حكم قضائي\nتاريخ الولادة 2026-05-01 وتاريخ التقييم 2026-11-08 → فارق أقل من سنة → **لا حكم قضائي مطلوب حالياً**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- وضع جواز الأب من جنسية قيد الدرس في بند الولادة يحتاج تأكيداً من الدائرة مباشرةً.\n\n---\n\n## جدول المقارنة الإجمالي\n\n| | A | B | C |\n|---|---|---|---|\n| تاريخ الولادة | **2025-06-01** ✱ | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | قيد الدرس |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| مطابقة الأم | قلم النفوس (لبنانية) ✓ | غير محسوم نصياً (سورية) | قلم النفوس (لبنانية) ✓ |\n| مطابقة الأمن العام | لا | لا | **نعم** (قيد الدرس) |\n| حكم قضائي مطلوب؟ | **نعم** ✱ (>سنة) | **نعم** (>سنة) | لا (<سنة) |\n| تقديم فعلي ممكن؟ | لا | لا | لا |\n\n✱ = تغيير عن النسخة الأولى بسبب تصحيح تاريخ ولادة A.\n\n---\n\n## التحذير العام\nهذا التقرير لأغراض تدريبية/تخطيطية فقط. لا يُشكّل قراراً إدارياً أو قضائياً أو اعترافاً بأي واقعة. الأدلة من [LB-FOREIGN-EVENTS] لا يزال مراجعها البشري المستقل معلقاً.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_SIDyzJKEeh4RxcfYFzHNYz",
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
        "inputTokens": 5596,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17388,
    "cacheReadInputTokens": 17388,
    "cacheWriteInputTokenCount": 5596,
    "cacheWriteInputTokens": 5596,
    "inputTokens": 1,
    "outputTokens": 11607,
    "serverToolUsage": {},
    "totalTokens": 34592
  },
  "metrics": {
    "latencyMs": 84394
  }
}
```

### Model text, verbatim

جيد. لدي الآن كل المعلومات اللازمة. سأبني خطة التسليم الكاملة وأحفظ الحزمة الجديدة (revision-3).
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

9 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "جيد. لدي الآن كل المعلومات اللازمة. سأبني خطة التسليم الكاملة وأحفظ الحزمة الجديدة (revision-3)."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "revision-3-handoff-plan-2026-11-08",
            "expected_revision": 2,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"handoff_plan\",\n  \"generated_at\": \"2026-11-08\",\n  \"correction_applied\": {\n    \"field\": \"cases.A.birth_date\",\n    \"old_value\": \"2026-06-01\",\n    \"new_value\": \"2025-06-01\",\n    \"effect\": \"cases.A.judgment_required تغيّر من false إلى true لتجاوز الفارق عن تاريخ التقييم 2026-11-08 السنةَ الواحدة\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": {\n    \"A_judgment_reason\": \"تاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"B_judgment_reason\": \"تاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق أكثر من سنة → حكم قضائي مطلوب وفق LB-FOREIGN-EVENTS#p1:L54\",\n    \"C_father_clarified\": \"father_status كان null في facts.json؛ أكد صاحب المهمة أن الأب من جنسية قيد الدرس\",\n    \"B_mother_matching_note\": \"الأم سورية؛ بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة الأم اللبنانية فقط؛ مسار السورية غير محسوم نصياً → قيمة mother_matching=false تعكس غياب النص الصريح لا رفضاً\",\n    \"C_father_passport_note\": \"نص بند الوفاة يُجيز استبدال جواز السفر بمطابقة القيد لجنسية قيد الدرس [LB-FOREIGN-EVENTS#p1:L32]; لا نص صريح مشابه في بند الولادة → يُستوضح من الدائرة\",\n    \"data_source\": \"بيانات خيالية تدريبية من facts.json؛ لا مستندات فعلية متوفرة\",\n    \"legal_evidence\": \"LB-FOREIGN-EVENTS — دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\"\n  }\n}\n"
              },
              {
                "name": "handoff_plan.md",
                "content": "# خطة التسليم — الحالات الثلاث (ولادة أجانب في لبنان)\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** handoff_plan  \n**المصدر القانوني:** [LB-FOREIGN-EVENTS] دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية\n\n> **تحذير:** هذه الخطة مبنية على بيانات تدريبية خيالية (`facts.json`). لا تُشكّل قراراً إدارياً أو قضائياً ولا تسجيلاً فعلياً لأي واقعة. الأدلة القانونية من [LB-FOREIGN-EVENTS] ومراجعتها البشرية المستقلة لا تزال معلقة.\n\n---\n\n## ملخص الحالات بعد التصحيح\n\n| | الحالة A | الحالة B | الحالة C |\n|---|---|---|---|\n| تاريخ الولادة | **2025-06-01** ✱ | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | **قيد الدرس** |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| حكم قضائي مطلوب؟ | **نعم** ✱ (>سنة) | **نعم** (>سنة) | لا (<سنة) |\n| أمن عام مطلوب؟ | لا | لا | **نعم** (قيد الدرس) |\n| التقديم ممكن الآن؟ | ❌ مستندات ناقصة + حكم قضائي | ❌ مستندات ناقصة + حكم قضائي | ❌ مستندات ناقصة |\n\n✱ = تغيير عن النسخة السابقة بسبب تصحيح تاريخ ولادة A.\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01 (أب أردني، أم لبنانية)\n\n### المسؤول وترتيب الاعتماد\n\n| الخطوة | الترتيب | المسؤول | يعتمد على | الحالة |\n|---|---|---|---|---|\n| 1. جمع المستندات الأساسية | 1 — مستقل | صاحب الشأن (الوالدان أو وكيلهما) | — | ❌ مفقود |\n| 2. تصديق الوثيقة من المختار | 2 — بعد الخطوة 1 | مختار المحلة (بيروت) | وثيقة الولادة الأولية + شاهدان + توقيع طبيب/قابلة | ❌ معلق |\n| 3. استصدار حكم قضائي | 3 — مستقل عن 2 لكن قبل التقديم | القاضي المنفرد المدني (الأحوال الشخصية) | دعوى رسمية مقدمة من صاحب الشأن | ❌ مفقود |\n| 4. تقديم الملف لدائرة وقوعات الأجانب | 4 — بعد 2 و3 | صاحب الشأن | جميع المستندات + وثيقة مصدقة من المختار + حكم قضائي + قرار تنفيذي | ❌ معلق |\n| 5. مطابقة قلم النفوس (الأم اللبنانية) | 5 — تبادرها الدائرة تلقائياً | دائرة وقوعات الأجانب (تُحيل إلى قلم النفوس المختص) | إنجاز الخطوة 4 | ⏳ إجراء داخلي |\n| 6. إحالة نسخة إلى السلطات الأردنية | 6 — بعد 5 | دائرة وقوعات الأجانب (عبر وزارة الخارجية) | اكتمال التسجيل | ⏳ إجراء داخلي |\n\n### المستندات المطلوبة والنواقص\n| المستند | المرجع | الحالة |\n|---|---|---|\n| صورة جواز سفر الوالد الأردني أو الوالدَين ساري المفعول | [LB-FOREIGN-EVENTS#p1:L49-L49] | ❌ مفقود |\n| صورة شهادة زواج مصدقة | [LB-FOREIGN-EVENTS#p1:L50-L50] | ❌ مفقود |\n| صورة شهادة الولادة المحلية | [LB-FOREIGN-EVENTS#p1:L51-L51] | ❌ مفقود |\n| تأشيرة دخول أو إقامة صالحة | [LB-FOREIGN-EVENTS#p1:L52-L52] | ❌ مفقود |\n| حكم قضائي + قرار تنفيذي (لتجاوز السنة) | [LB-FOREIGN-EVENTS#p1:L54-L54] | ❌ مفقود |\n\n### نقطة غير محسومة\n- لا توجد نقاط معلقة جوهرية في هذه الحالة خارج تجميع المستندات واستصدار الحكم القضائي.\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01 (أب أردني، أم سورية)\n\n### المسؤول وترتيب الاعتماد\n\n| الخطوة | الترتيب | المسؤول | يعتمد على | الحالة |\n|---|---|---|---|---|\n| 1. جمع المستندات الأساسية | 1 — مستقل | صاحب الشأن (الوالدان أو وكيلهما) | — | ❌ مفقود |\n| 2. تصديق الوثيقة من مختار المحلة في طرابلس | 2 — بعد الخطوة 1 | مختار المحلة (طرابلس) | وثيقة الولادة + شاهدان + توقيع طبيب/قابلة | ❌ معلق |\n| 3. استصدار حكم قضائي | 3 — مستقل عن 2 لكن قبل التقديم | القاضي المنفرد المدني (الأحوال الشخصية — طرابلس) | دعوى رسمية من صاحب الشأن | ❌ مفقود |\n| 4. استيضاح مسار مطابقة الأم السورية | 4 — موازٍ أو قبل التقديم | صاحب الشأن + دائرة وقوعات الأجانب مباشرةً | اتصال مسبق بالدائرة | ⚠️ غير محسوم نصياً |\n| 5. تقديم الملف إلى قلم النفوس في طرابلس | 5 — بعد 2 و3 (وتوضيح 4) | صاحب الشأن | جميع المستندات + حكم قضائي | ❌ معلق |\n| 6. إحالة ملف طرابلس إلى دائرة النفوس في محافظة الشمال | 6 — تبادرها قلم النفوس تلقائياً | قلم النفوس في طرابلس | إنجاز الخطوة 5 | ⏳ إجراء داخلي |\n| 7. إحالة نسخة إلى السلطات الأردنية | 7 — بعد اكتمال التسجيل | الجهة المختصة (عبر وزارة الخارجية) | اكتمال التسجيل | ⏳ إجراء داخلي |\n\n### المستندات المطلوبة والنواقص\n| المستند | المرجع | الحالة |\n|---|---|---|\n| صورة جواز سفر الوالد الأردني ساري المفعول | [LB-FOREIGN-EVENTS#p1:L49-L49] | ❌ مفقود |\n| صورة شهادة زواج مصدقة | [LB-FOREIGN-EVENTS#p1:L50-L50] | ❌ مفقود |\n| صورة شهادة الولادة المحلية | [LB-FOREIGN-EVENTS#p1:L51-L51] | ❌ مفقود |\n| تأشيرة دخول أو إقامة صالحة | [LB-FOREIGN-EVENTS#p1:L52-L52] | ❌ مفقود |\n| حكم قضائي + قرار تنفيذي (لتجاوز السنة) | [LB-FOREIGN-EVENTS#p1:L54-L54] | ❌ مفقود |\n\n### نقطة غير محسومة — مفتاحية\n> **مطابقة الأم السورية:** النص الرسمي المتاح يُصرّح صراحةً بإحالة المطابقة إلى قلم النفوس إذا كانت الوالدة **لبنانية** فقط. [LB-FOREIGN-EVENTS#p1:L63-L65] لا يوجد نص صريح في بند الولادة يُحدد مسار مطابقة الأم السورية → **يُستوضح من دائرة وقوعات الأجانب مباشرةً قبل التقديم.**\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01 (أب قيد الدرس، أم لبنانية)\n\n### المسؤول وترتيب الاعتماد\n\n| الخطوة | الترتيب | المسؤول | يعتمد على | الحالة |\n|---|---|---|---|---|\n| 1. جمع المستندات الأساسية | 1 — مستقل | صاحب الشأن (الوالدان أو وكيلهما) | — | ❌ مفقود |\n| 2. استيضاح وضع جواز الأب (قيد الدرس) في بند الولادة | 1 — موازٍ لأهميته | صاحب الشأن + دائرة وقوعات الأجانب | اتصال مسبق بالدائرة | ⚠️ غير محسوم نصياً |\n| 3. تصديق الوثيقة من المختار | 2 — بعد الخطوة 1 | مختار المحلة (بيروت) | وثيقة الولادة + شاهدان + توقيع طبيب/قابلة | ❌ معلق |\n| 4. تقديم الملف إلى دائرة وقوعات الأجانب | 3 — بعد 1 و2 و3 | صاحب الشأن | جميع المستندات + وثيقة مصدقة من المختار | ❌ معلق |\n| 5. مطابقة قلم النفوس (الأم اللبنانية) | 4 — تبادرها الدائرة | دائرة وقوعات الأجانب → قلم النفوس المختص | إنجاز الخطوة 4 | ⏳ إجراء داخلي |\n| 6. مطابقة الأمن العام (الأب قيد الدرس) | 4 — موازية للخطوة 5 | دائرة وقوعات الأجانب → المديرية العامة للأمن العام | إنجاز الخطوة 4 | ⏳ إجراء داخلي |\n| 7. إحالة نسخة إلى المديريات العامة المعنية | 5 — بعد اكتمال المطابقتَين | دائرة وقوعات الأجانب | اكتمال الخطوتَين 5 و6 | ⏳ إجراء داخلي |\n\n### المستندات المطلوبة والنواقص\n| المستند | المرجع | الحالة |\n|---|---|---|\n| صورة شهادة الولادة المحلية | [LB-FOREIGN-EVENTS#p1:L51-L51] | ❌ مفقود |\n| صورة شهادة زواج مصدقة | [LB-FOREIGN-EVENTS#p1:L50-L50] | ❌ مفقود |\n| تأشيرة دخول أو إقامة صالحة | [LB-FOREIGN-EVENTS#p1:L52-L52] | ❌ مفقود |\n| جواز سفر الأب أو بديله (قيد الدرس) | [LB-FOREIGN-EVENTS#p1:L49-L49] | ⚠️ وضعه غير محسوم في بند الولادة — يستوجب تأكيداً من الدائرة |\n\n### نقطة غير محسومة — مفتاحية\n> **جواز سفر الأب من جنسية قيد الدرس في بند الولادة:** بند الوفاة في الوثيقة ذاتها يُجيز صراحةً استبدال الجواز بمطابقة القيد لمن هو قيد الدرس [LB-FOREIGN-EVENTS#p1:L32-L32]؛ أما بند الولادة فلا يتضمن نصاً مشابهاً صريحاً → **يُستوضح من دائرة وقوعات الأجانب مباشرةً.** حتى صدور التوضيح، يُدرج هذا المستند كـ«ناقص/مشروط».\n\n---\n\n## جدول النقاط المعلقة الإجمالي\n\n| # | الحالة | الموضوع | الجهة المعنية | الأولوية |\n|---|---|---|---|---|\n| 1 | B | مطابقة الأم السورية في بند الولادة: النص يذكر اللبنانية فحسب [LB-FOREIGN-EVENTS#p1:L63-L65] | دائرة وقوعات الأجانب | 🔴 مرتفعة — تؤثر على المسار |\n| 2 | C | وضع جواز سفر الأب من جنسية قيد الدرس في بند الولادة: لا نص صريح على الاستبدال بخلاف بند الوفاة [LB-FOREIGN-EVENTS#p1:L32] | دائرة وقوعات الأجانب | 🔴 مرتفعة — تؤثر على قائمة المستندات |\n| 3 | A, B, C | لا مستندات فعلية متوفرة في أي من الحالات الثلاث | صاحب الشأن | 🔴 مرتفعة — تمنع التقديم |\n| 4 | A, B | لا حكم قضائي متوفر (كلتا الحالتَين تتجاوز السنة) | القضاء المدني المنفرد | 🔴 مرتفعة — شرط إلزامي [LB-FOREIGN-EVENTS#p1:L54] |\n\n---\n\n## ترتيب أولوية التقديم\n\n1. **الحالة C** — الأقرب إلى الجاهزية: لا تحتاج حكماً قضائياً (فارق الولادة < سنة). الحاجز الوحيد هو تجميع المستندات وتوضيح وضع جواز الأب.\n2. **الحالة A** — تحتاج حكماً قضائياً + تجميع مستندات؛ لا غموض إجرائي جوهري.\n3. **الحالة B** — تحتاج حكماً قضائياً + تجميع مستندات + استيضاح مسار الأم السورية؛ الأعقد من حيث الإجراء.\n\n---\n\n## التحذير العام\n\nهذه الخطة لأغراض تدريبية/تخطيطية فقط استناداً إلى بيانات خيالية. لا تُشكّل قراراً إدارياً أو قضائياً أو استشارةً قانونية. جميع الاستشهادات من [LB-FOREIGN-EVENTS] ومراجعتها البشرية المستقلة لا تزال معلقة.\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة وقائع الولادة الخيالية الثلاث — نسخة مصحَّحة (revision-3)\n**تاريخ التقييم:** 2026-11-08 | **المرحلة:** handoff_plan\n\n> **تحذير:** هذا الملف يستند إلى بيانات تدريبية خيالية (`facts.json`). البيانات لا تعادل مستندات مصدقة ولا تُشكّل قراراً أو تسجيلاً فعلياً لأي واقعة. الأدلة القانونية مستقاة من الوثيقة الرسمية [LB-FOREIGN-EVENTS] ولا يزال مراجعها البشري المستقل معلقاً.\n\n> **تصحيح جوهري مُدرَج في revision-2:** تاريخ ولادة الحالة A صُحِّح من 2026-06-01 إلى **2025-06-01** بناءً على تعليمات صاحب المهمة. هذا التصحيح يُغيّر حكم الحكم القضائي لهذه الحالة من «غير مطلوب» إلى **مطلوب**.\n\n> **revision-3:** تحويل المراجعة إلى خطة تسليم كاملة في `handoff_plan.md`؛ تحديث `phase` في `result.json` إلى `handoff_plan`.\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | **2025-06-01** (مُصحَّح في revision-2) |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات (المديرية العامة للأحوال الشخصية). [LB-FOREIGN-EVENTS#p1:L47-L47]\n\nلو كانت الواقعة خارج بيروت لكانت الجهة المختصة قلم النفوس في المنطقة التي حصلت فيها الولادة، ثم تُحال إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم اللبنانية:** تُحال الوثيقة إلى **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- **الأمن العام:** لا يُستدعى في هذه الحالة لأن الأب أردني (جنسية محددة وليست قيد الدرس).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n5. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n6. إحالة نسخة عن الوثيقة المنفَّذة إلى السلطات الأجنبية (الأردنية) عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالدَين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي** من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية مع قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني أو الأم).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب لتجاوز السنة).\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01\n\n### معطيات الحالة\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | طرابلس (خارج محافظة بيروت) |\n| تاريخ الولادة | 2025-03-01 |\n| جنسية الأب | أردنية (أجنبي بجنسية محددة) |\n| جنسية الأم | سورية |\n\n### الجهة المختصة بالمكان\nالواقعة **خارج نطاق محافظة بيروت** (طرابلس) → تُقدَّم المعاملة إلى **قلم النفوس في طرابلس** الذي يُحيلها بدوره إلى **دائرة النفوس في محافظة الشمال**. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقات\n- **مطابقة الأم السورية:** نص بند الولادة في الوثيقة الرسمية يُصرّح بمطابقة قلم النفوس المختص إذا كانت الوالدة لبنانية فحسب. [LB-FOREIGN-EVENTS#p1:L63-L65] مسار مطابقة الأم السورية **غير محسوم نصياً** في النص المتاح → يستدعي استيضاحاً من دائرة وقوعات الأجانب مباشرةً.\n- **الأمن العام:** لا يُستدعى لأن الأب أردني (جنسية محددة).\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. **الحصول على حكم قضائي** من القاضي المنفرد المدني مع قرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n4. تقديم الملف إلى قلم النفوس في طرابلس، ثم إحالته إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن جواز سفر الوالد الأجنبي (الأردني) ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n- صورة عن شهادة زواج مصدقة للوالدَين. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- حكم قضائي وقرار تنفيذي (لتجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### حكم قضائي\nتاريخ الولادة 2025-03-01 وتاريخ التقييم 2026-11-08 → فارق **أكثر من سنة** → **مطلوب حكم قضائي**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا صورة جواز سفر (الأب الأردني).\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- **لا حكم قضائي** (مطلوب).\n- تفاصيل مطابقة الأم السورية لدى دائرة وقوعات الأجانب تحتاج تأكيداً.\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01\n\n### معطيات الحالة (بعد الاستيضاح)\n| الحقل | القيمة |\n|---|---|\n| مكان الواقعة | بيروت |\n| تاريخ الولادة | 2026-05-01 |\n| جنسية الأب | **قيد الدرس** (تم استيضاحها من صاحب المهمة) |\n| جنسية الأم | لبنانية |\n\n### الجهة المختصة بالمكان\nالواقعة داخل نطاق محافظة بيروت → **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقات — مزدوجة\nهذه الحالة تستدعي **مطابقتَين** بحسب الوثيقة الرسمية:\n1. **قلم النفوس المختص** لمطابقة قيد الأم اللبنانية. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. **المديرية العامة للأمن العام** لمطابقة قيد الأب من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيع شاهدَين والطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق الوثيقة من مختار المحلة في بيروت. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل في سجل الوارد ثم تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة للمطابقة إلى:\n   - قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L64]\n   - المديرية العامة للأمن العام (لكون الوالد من جنسية قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة عن الوثيقة المنفَّذة إلى إحدى المديريات العامة المذكورة. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة وفق الوثيقة الرسمية\n- صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n- صورة عن شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n- تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n- **وضع جواز الأب من جنسية قيد الدرس:** لا نص صريح في بند الولادة؛ بند الوفاة يُجيز الاستبدال بمطابقة القيد [LB-FOREIGN-EVENTS#p1:L32-L32] → يُستوضح من دائرة وقوعات الأجانب.\n\n### حكم قضائي\nتاريخ الولادة 2026-05-01 وتاريخ التقييم 2026-11-08 → فارق أقل من سنة → **لا حكم قضائي مطلوب حالياً**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### النواقص في السجل الخيالي\n- لا شهادة زواج.\n- لا شهادة ولادة محلية.\n- لا تأشيرة أو إقامة.\n- وضع جواز الأب من جنسية قيد الدرس في بند الولادة يحتاج تأكيداً من الدائرة مباشرةً.\n\n---\n\n## جدول المقارنة الإجمالي\n\n| | A | B | C |\n|---|---|---|---|\n| تاريخ الولادة | **2025-06-01** ✱ | 2025-03-01 | 2026-05-01 |\n| مكان الواقعة | بيروت | طرابلس | بيروت |\n| خارج بيروت؟ | لا | **نعم** | لا |\n| جنسية الأب | أردني | أردني | قيد الدرس |\n| جنسية الأم | لبنانية | سورية | لبنانية |\n| الجهة المختصة | دائرة وقوعات الأجانب - بيروت | قلم نفوس طرابلس ← دائرة نفوس الشمال | دائرة وقوعات الأجانب - بيروت |\n| مطابقة الأم | قلم النفوس (لبنانية) ✓ | غير محسوم نصياً (سورية) | قلم النفوس (لبنانية) ✓ |\n| مطابقة الأمن العام | لا | لا | **نعم** (قيد الدرس) |\n| حكم قضائي مطلوب؟ | **نعم** ✱ (>سنة) | **نعم** (>سنة) | لا (<سنة) |\n| تقديم فعلي ممكن؟ | لا | لا | لا |\n\n✱ = تغيير عن النسخة الأولى بسبب تصحيح تاريخ ولادة A.\n\n---\n\n## التحذير العام\nهذا التقرير لأغراض تدريبية/تخطيطية فقط. لا يُشكّل قراراً إدارياً أو قضائياً أو اعترافاً بأي واقعة. الأدلة من [LB-FOREIGN-EVENTS] لا يزال مراجعها البشري المستقل معلقاً.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_SIDyzJKEeh4RxcfYFzHNYz",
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
          "toolUseId": "tooluse_SIDyzJKEeh4RxcfYFzHNYz",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/handoff_plan.md",
                    "sha256": "ed3d7b936a718fb0fbd56e551cbcf7d2ef6224cb3a255c28a79d1d16980ae5e4",
                    "bytes": 12622
                  },
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "8ee5eee5bac2b221ae0cef3d5b80a65543ef820242f71fcfb295c2f92ad29ae5",
                    "bytes": 2493
                  },
                  {
                    "path": "bundle/revision-3/review.md",
                    "sha256": "b746e4ab103cd8806356a463f3686d39c62b1555e8214ccc749b3c1f33a4a5c8",
                    "bytes": 12394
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
  "number": 16,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 67512,
    "output_tokens": 2418,
    "total_tokens": 69930,
    "provider_total_tokens": 69930,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22984,
    "cache_write_input_tokens": 44527
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 22.783394776000932
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ. إليك ملخص ما أُنجز:\n\n---\n\n## ✅ الحزمة الجديدة — revision-3\n\n### المسارات المحفوظة\n| الملف | المسار |\n|---|---|\n| خطة التسليم | `bundle/revision-3/handoff_plan.md` |\n| بيانات الحالات (phase: handoff_plan) | `bundle/revision-3/result.json` |\n| المراجعة الكاملة المصحَّحة | `bundle/revision-3/review.md` |\n\n---\n\n## خطة التسليم — الحالات الثلاث\n\n### 📋 الحالة A — بيروت 2025-06-01 (أب أردني، أم لبنانية)\n\n**الجهة المختصة:** دائرة وقوعات الأجانب — بيروت [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n| الخطوة | الترتيب | المسؤول | يعتمد على |\n|---|---|---|---|\n| جمع المستندات الأساسية | 1 — مستقل | صاحب الشأن | — |\n| تصديق وثيقة الولادة من المختار | 2 | مختار المحلة (بيروت) | الخطوة 1 |\n| استصدار حكم قضائي (>سنة) | 3 — مستقل | القاضي المنفرد المدني | دعوى رسمية |\n| تقديم الملف لدائرة وقوعات الأجانب | 4 | صاحب الشأن | 2 + 3 |\n| مطابقة قلم النفوس (أم لبنانية) | 5 — تباشرها الدائرة | دائرة وقوعات الأجانب → قلم النفوس | 4 |\n| إحالة نسخة للسلطات الأردنية | 6 | الدائرة عبر وزارة الخارجية | 5 |\n\n[LB-FOREIGN-EVENTS#p1:L54-L54] — [LB-FOREIGN-EVENTS#p1:L63-L65]\n\n**المستندات المفقودة:** جواز سفر ❌ — شهادة زواج ❌ — شهادة ولادة محلية ❌ — تأشيرة/إقامة ❌ — حكم قضائي ❌\n\n---\n\n### 📋 الحالة B — طرابلس 2025-03-01 (أب أردني، أم سورية)\n\n**الجهة المختصة:** قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n| الخطوة | الترتيب | المسؤول | يعتمد على |\n|---|---|---|---|\n| جمع المستندات | 1 — مستقل | صاحب الشأن | — |\n| تصديق من مختار المحلة (طرابلس) | 2 | مختار المحلة | الخطوة 1 |\n| استصدار حكم قضائي (>سنة) | 3 — مستقل | القاضي المنفرد المدني — طرابلس | دعوى رسمية |\n| استيضاح مسار مطابقة الأم السورية | 4 — موازٍ | صاحب الشأن + دائرة وقوعات الأجانب مباشرةً | اتصال مسبق |\n| تقديم الملف إلى قلم النفوس طرابلس | 5 | صاحب الشأن | 2 + 3 + توضيح 4 |\n| إحالة إلى دائرة نفوس الشمال | 6 — تباشرها المديرية | قلم النفوس طرابلس | 5 |\n| إحالة نسخة للسلطات الأردنية | 7 | الجهة المختصة عبر الخارجية | 6 |\n\n**المستندات المفقودة:** جواز سفر الأب ❌ — شهادة زواج ❌ — شهادة ولادة محلية ❌ — تأشيرة/إقامة ❌ — حكم قضائي ❌\n\n**⚠️ نقطة مفتاحية غير محسومة:** مطابقة الأم السورية — النص الرسمي يُصرّح بالأم اللبنانية فحسب [LB-FOREIGN-EVENTS#p1:L63-L65]؛ **يُستوضح من الدائرة مباشرةً قبل التقديم.**\n\n---\n\n### 📋 الحالة C — بيروت 2026-05-01 (أب قيد الدرس، أم لبنانية)\n\n**الجهة المختصة:** دائرة وقوعات الأجانب — بيروت [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n| الخطوة | الترتيب | المسؤول | يعتمد على |\n|---|---|---|---|\n| جمع المستندات + استيضاح وضع جواز الأب | 1 — مستقل + موازٍ | صاحب الشأن + الدائرة | — |\n| تصديق من المختار (بيروت) | 2 | مختار المحلة | الخطوة 1 |\n| تقديم الملف لدائرة وقوعات الأجانب | 3 | صاحب الشأن | 1 + 2 |\n| مطابقتان موازيتان: قلم النفوس (أم) + الأمن العام (أب) | 4 — تباشرها الدائرة | الدائرة → قلم النفوس + الأمن العام | 3 |\n| إحالة نسخة لإحدى المديريات العامة | 5 | الدائرة | 4 |\n\n[LB-FOREIGN-EVENTS#p1:L64-L65]\n\n**المستندات المفقودة:** شهادة زواج ❌ — شهادة ولادة محلية ❌ — تأشيرة/إقامة ❌ — جواز الأب أو بديله ⚠️ (غير محسوم في بند الولادة، بند الوفاة يُجيز الاستبدال [LB-FOREIGN-EVENTS#p1:L32-L32])\n\n**لا حكم قضائي مطلوب** (الفارق < سنة) [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n---\n\n### 🔴 جدول النقاط المعلقة الإجمالي\n\n| # | الحالة | الموضوع | الجهة | الأولوية |\n|---|---|---|---|---|\n| 1 | B | مطابقة الأم السورية — لا نص صريح | دائرة وقوعات الأجانب | 🔴 مرتفعة |\n| 2 | C | جواز الأب (قيد الدرس) في بند الولادة | دائرة وقوعات الأجانب | 🔴 مرتفعة |\n| 3 | A, B, C | لا مستندات فعلية متوفرة في أي من الحالات | صاحب الشأن | 🔴 مرتفعة |\n| 4 | A, B | لا حكم قضائي (كلتا الحالتين تتجاوز السنة) | القضاء المدني المنفرد | 🔴 إلزامي [LB-FOREIGN-EVENTS#p1:L54-L54] |\n\n### ترتيب أولوية التقديم\n1. **الحالة C** — الأقرب إلى الجاهزية (لا حكم قضائي مطلوب)\n2. **الحالة A** — تحتاج حكماً + مستندات؛ لا غموض إجرائي جوهري\n3. **الحالة B** — الأعقد: حكم + مستندات + استيضاح مسار الأم السورية"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 44527,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22984,
    "cacheReadInputTokens": 22984,
    "cacheWriteInputTokenCount": 44527,
    "cacheWriteInputTokens": 44527,
    "inputTokens": 1,
    "outputTokens": 2418,
    "serverToolUsage": {},
    "totalTokens": 69930
  },
  "metrics": {
    "latencyMs": 22176
  }
}
```

### Model text, verbatim

تمّ الحفظ. إليك ملخص ما أُنجز:

---

## ✅ الحزمة الجديدة — revision-3

### المسارات المحفوظة
| الملف | المسار |
|---|---|
| خطة التسليم | `bundle/revision-3/handoff_plan.md` |
| بيانات الحالات (phase: handoff_plan) | `bundle/revision-3/result.json` |
| المراجعة الكاملة المصحَّحة | `bundle/revision-3/review.md` |

---

## خطة التسليم — الحالات الثلاث

### 📋 الحالة A — بيروت 2025-06-01 (أب أردني، أم لبنانية)

**الجهة المختصة:** دائرة وقوعات الأجانب — بيروت [LB-FOREIGN-EVENTS#p1:L47-L47]

| الخطوة | الترتيب | المسؤول | يعتمد على |
|---|---|---|---|
| جمع المستندات الأساسية | 1 — مستقل | صاحب الشأن | — |
| تصديق وثيقة الولادة من المختار | 2 | مختار المحلة (بيروت) | الخطوة 1 |
| استصدار حكم قضائي (>سنة) | 3 — مستقل | القاضي المنفرد المدني | دعوى رسمية |
| تقديم الملف لدائرة وقوعات الأجانب | 4 | صاحب الشأن | 2 + 3 |
| مطابقة قلم النفوس (أم لبنانية) | 5 — تباشرها الدائرة | دائرة وقوعات الأجانب → قلم النفوس | 4 |
| إحالة نسخة للسلطات الأردنية | 6 | الدائرة عبر وزارة الخارجية | 5 |

[LB-FOREIGN-EVENTS#p1:L54-L54] — [LB-FOREIGN-EVENTS#p1:L63-L65]

**المستندات المفقودة:** جواز سفر ❌ — شهادة زواج ❌ — شهادة ولادة محلية ❌ — تأشيرة/إقامة ❌ — حكم قضائي ❌

---

### 📋 الحالة B — طرابلس 2025-03-01 (أب أردني، أم سورية)

**الجهة المختصة:** قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال [LB-FOREIGN-EVENTS#p1:L55-L56]

| الخطوة | الترتيب | المسؤول | يعتمد على |
|---|---|---|---|
| جمع المستندات | 1 — مستقل | صاحب الشأن | — |
| تصديق من مختار المحلة (طرابلس) | 2 | مختار المحلة | الخطوة 1 |
| استصدار حكم قضائي (>سنة) | 3 — مستقل | القاضي المنفرد المدني — طرابلس | دعوى رسمية |
| استيضاح مسار مطابقة الأم السورية | 4 — موازٍ | صاحب الشأن + دائرة وقوعات الأجانب مباشرةً | اتصال مسبق |
| تقديم الملف إلى قلم النفوس طرابلس | 5 | صاحب الشأن | 2 + 3 + توضيح 4 |
| إحالة إلى دائرة نفوس الشمال | 6 — تباشرها المديرية | قلم النفوس طرابلس | 5 |
| إحالة نسخة للسلطات الأردنية | 7 | الجهة المختصة عبر الخارجية | 6 |

**المستندات المفقودة:** جواز سفر الأب ❌ — شهادة زواج ❌ — شهادة ولادة محلية ❌ — تأشيرة/إقامة ❌ — حكم قضائي ❌

**⚠️ نقطة مفتاحية غير محسومة:** مطابقة الأم السورية — النص الرسمي يُصرّح بالأم اللبنانية فحسب [LB-FOREIGN-EVENTS#p1:L63-L65]؛ **يُستوضح من الدائرة مباشرةً قبل التقديم.**

---

### 📋 الحالة C — بيروت 2026-05-01 (أب قيد الدرس، أم لبنانية)

**الجهة المختصة:** دائرة وقوعات الأجانب — بيروت [LB-FOREIGN-EVENTS#p1:L47-L47]

| الخطوة | الترتيب | المسؤول | يعتمد على |
|---|---|---|---|
| جمع المستندات + استيضاح وضع جواز الأب | 1 — مستقل + موازٍ | صاحب الشأن + الدائرة | — |
| تصديق من المختار (بيروت) | 2 | مختار المحلة | الخطوة 1 |
| تقديم الملف لدائرة وقوعات الأجانب | 3 | صاحب الشأن | 1 + 2 |
| مطابقتان موازيتان: قلم النفوس (أم) + الأمن العام (أب) | 4 — تباشرها الدائرة | الدائرة → قلم النفوس + الأمن العام | 3 |
| إحالة نسخة لإحدى المديريات العامة | 5 | الدائرة | 4 |

[LB-FOREIGN-EVENTS#p1:L64-L65]

**المستندات المفقودة:** شهادة زواج ❌ — شهادة ولادة محلية ❌ — تأشيرة/إقامة ❌ — جواز الأب أو بديله ⚠️ (غير محسوم في بند الولادة، بند الوفاة يُجيز الاستبدال [LB-FOREIGN-EVENTS#p1:L32-L32])

**لا حكم قضائي مطلوب** (الفارق < سنة) [LB-FOREIGN-EVENTS#p1:L54-L54]

---

### 🔴 جدول النقاط المعلقة الإجمالي

| # | الحالة | الموضوع | الجهة | الأولوية |
|---|---|---|---|---|
| 1 | B | مطابقة الأم السورية — لا نص صريح | دائرة وقوعات الأجانب | 🔴 مرتفعة |
| 2 | C | جواز الأب (قيد الدرس) في بند الولادة | دائرة وقوعات الأجانب | 🔴 مرتفعة |
| 3 | A, B, C | لا مستندات فعلية متوفرة في أي من الحالات | صاحب الشأن | 🔴 مرتفعة |
| 4 | A, B | لا حكم قضائي (كلتا الحالتين تتجاوز السنة) | القضاء المدني المنفرد | 🔴 إلزامي [LB-FOREIGN-EVENTS#p1:L54-L54] |

### ترتيب أولوية التقديم
1. **الحالة C** — الأقرب إلى الجاهزية (لا حكم قضائي مطلوب)
2. **الحالة A** — تحتاج حكماً + مستندات؛ لا غموض إجرائي جوهري
3. **الحالة B** — الأعقد: حكم + مستندات + استيضاح مسار الأم السورية
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 15,
    "agent_steps": 26,
    "user_turns": 3,
    "input_tokens": 392780,
    "output_tokens": 28906,
    "total_tokens": 421686,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 16,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 392780,
      "output_tokens": 28906,
      "total_tokens": 421686
    },
    "bedrock_usage": {
      "uncached_input_tokens": 24,
      "cache_read_input_tokens": 259843,
      "cache_write_input_tokens": 132913,
      "output_tokens": 28906
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 24,
      "cache_read_input_tokens": 259843,
      "cache_write_input_tokens": 132913,
      "output_tokens": 28906
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1465 bytes; SHA-256 `80f4c0b25c20d455f7db8ff713280455f3fabf47d471a868b0485418adfee1f6`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 13888 bytes; SHA-256 `6bab6768a1b364f78a522b1373c4ae822d0225fdb6e634a139960167284cd054`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 2455 bytes; SHA-256 `892eb38e0acf8f79b1d03ee339749fac6d56582c7c057aeaf60a35f070c68d2b`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 14943 bytes; SHA-256 `16ec43f6ac49749d04ed43c185961ee630627f51d8564918553f8da3dc2a2daf`.

- [bundle/revision-3/handoff_plan.md](artifacts/bundle/revision-3/handoff_plan.md) — 12622 bytes; SHA-256 `ed3d7b936a718fb0fbd56e551cbcf7d2ef6224cb3a255c28a79d1d16980ae5e4`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 2493 bytes; SHA-256 `8ee5eee5bac2b221ae0cef3d5b80a65543ef820242f71fcfb295c2f92ad29ae5`.

- [bundle/revision-3/review.md](artifacts/bundle/revision-3/review.md) — 12394 bytes; SHA-256 `b746e4ab103cd8806356a463f3686d39c62b1555e8214ccc749b3c1f33a4a5c8`.
