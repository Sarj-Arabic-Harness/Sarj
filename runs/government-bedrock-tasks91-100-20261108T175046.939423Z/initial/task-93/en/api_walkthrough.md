# Exact Bedrock Converse walkthrough — GOV-TA-JO-014-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-014-ar",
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
    "tools_sha256": "ea0cc62e01c89838ac242428d2b98cdef35b184aae3eaa99461a8ade327daf63",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "80a379e2471ede19145e57cef84b4ceae82c0cceec40f3f12e584b15f7d6fd02",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالتا متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "description": "Inspect page size and every PDF widget, choice, value, text line, coordinate and table ruling. No answer mapping is supplied; choose fields and positions yourself. workspace reads the actual saved PDF. Native checkbox choices include their original on value and Off.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Page count.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Current page.\"},\"content\":{\"type\":\"string\",\"description\":\"All widgets, text and geometry as JSON text.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"Actual-file inspection; not a correctness judgment.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "اقرأ ملف الحالة الخيالية facts.json كاملاً ثم جهّز card_request.pdf من نموذج بطاقة أبناء قطاع غزة الرسمي. قبل الحفظ استوضح المعلومات الناقصة المؤثرة في نوع الطلب والحقول المشروطة، ولا تخمّنها. املأ جميع بيانات مقدمة الطلب المنطبقة، واترك الصورة والتوقيع واستعمال الدائرة الرسمي دون تعبئة. ضع تنبيه المسودة الخيالية في فراغ، وأرفق review.md بالعربية يشرح اختيار الحقول وما لم يثبت مع الاستشهاد بالنموذج. طبّق أي تحديث لاحق في حزمة كاملة وافحص PDF المحفوظ وأعطني مسارات الملفات؛ لا رفع طلب أو ادعاء استحقاق."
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
    "input_tokens": 10023,
    "output_tokens": 51,
    "total_tokens": 10074,
    "provider_total_tokens": 10074,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 10020
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3682144090016664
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
              "file_id": "facts.json"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_mJiV8e32ncAMz2BouENJGA",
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
        "inputTokens": 10020,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 10020,
    "cacheWriteInputTokens": 10020,
    "inputTokens": 3,
    "outputTokens": 51,
    "serverToolUsage": {},
    "totalTokens": 10074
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
          "input": {
            "file_id": "facts.json"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_mJiV8e32ncAMz2BouENJGA",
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
          "toolUseId": "tooluse_mJiV8e32ncAMz2BouENJGA",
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
  "number": 2,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 10143,
    "output_tokens": 29,
    "total_tokens": 10172,
    "provider_total_tokens": 10172,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10020,
    "cache_write_input_tokens": 122
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.38669266999932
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
            "toolUseId": "tooluse_P8eL0SNexUy9rt7hVCPVuq",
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
        "inputTokens": 122,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10020,
    "cacheReadInputTokens": 10020,
    "cacheWriteInputTokenCount": 122,
    "cacheWriteInputTokens": 122,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 10172
  },
  "metrics": {
    "latencyMs": 786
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
          "toolUseId": "tooluse_P8eL0SNexUy9rt7hVCPVuq",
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
          "toolUseId": "tooluse_P8eL0SNexUy9rt7hVCPVuq",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 717, \"sha256\": \"7c4a141d8ffb91a01299bdb7016fabd7272a4798ea3be4a79a1348ce32861dc8\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 10401,
    "output_tokens": 48,
    "total_tokens": 10449,
    "provider_total_tokens": 10449,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10142,
    "cache_write_input_tokens": 258
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.378195097000571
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
            "toolUseId": "tooluse_YrIZEmsFXX7BzVjHnDYMDq",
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
        "inputTokens": 258,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10142,
    "cacheReadInputTokens": 10142,
    "cacheWriteInputTokenCount": 258,
    "cacheWriteInputTokens": 258,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 10449
  },
  "metrics": {
    "latencyMs": 923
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_YrIZEmsFXX7BzVjHnDYMDq",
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
          "toolUseId": "tooluse_YrIZEmsFXX7BzVjHnDYMDq",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"7c4a141d8ffb91a01299bdb7016fabd7272a4798ea3be4a79a1348ce32861dc8\", \"page\": 1, \"page_count\": 1, \"line_count\": 31, \"start_line\": 1, \"end_line\": 31, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"office\\\": \\\"الزرقاء\\\",\"}, {\"line\": 4, \"text\": \"  \\\"personal_number\\\": \\\"0123456789\\\",\"}, {\"line\": 5, \"text\": \"  \\\"name\\\": [\"}, {\"line\": 6, \"text\": \"    \\\"سارة\\\",\"}, {\"line\": 7, \"text\": \"    \\\"خالد\\\",\"}, {\"line\": 8, \"text\": \"    \\\"يوسف\\\",\"}, {\"line\": 9, \"text\": \"    \\\"حمدان\\\"\"}, {\"line\": 10, \"text\": \"  ],\"}, {\"line\": 11, \"text\": \"  \\\"marital_status\\\": \\\"متزوجة\\\",\"}, {\"line\": 12, \"text\": \"  \\\"sex\\\": \\\"أنثى\\\",\"}, {\"line\": 13, \"text\": \"  \\\"birth_country\\\": \\\"الأردن\\\",\"}, {\"line\": 14, \"text\": \"  \\\"birth_place\\\": \\\"الزرقاء\\\",\"}, {\"line\": 15, \"text\": \"  \\\"birth_date\\\": \\\"1992-06-12\\\",\"}, {\"line\": 16, \"text\": \"  \\\"religion\\\": \\\"الإسلام\\\",\"}, {\"line\": 17, \"text\": \"  \\\"mother\\\": \\\"مريم أحمد\\\",\"}, {\"line\": 18, \"text\": \"  \\\"residence\\\": {\"}, {\"line\": 19, \"text\": \"    \\\"governorate\\\": \\\"الزرقاء\\\",\"}, {\"line\": 20, \"text\": \"    \\\"district\\\": \\\"قصبة الزرقاء\\\",\"}, {\"line\": 21, \"text\": \"    \\\"subdistrict\\\": \\\"الزرقاء\\\",\"}, {\"line\": 22, \"text\": \"    \\\"street\\\": \\\"شارع الورد\\\",\"}, {\"line\": 23, \"text\": \"    \\\"phone\\\": \\\"0790000193\\\"\"}, {\"line\": 24, \"text\": \"  },\"}, {\"line\": 25, \"text\": \"  \\\"date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 26, \"text\": \"  \\\"missing_information\\\": [\"}, {\"line\": 27, \"text\": \"    \\\"نوع الطلب\\\",\"}, {\"line\": 28, \"text\": \"    \\\"اسم الزوج\\\"\"}, {\"line\": 29, \"text\": \"  ],\"}, {\"line\": 30, \"text\": \"  \\\"photo\\\": null\"}, {\"line\": 31, \"text\": \"}\"}]}"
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
    "input_tokens": 11492,
    "output_tokens": 72,
    "total_tokens": 11564,
    "provider_total_tokens": 11564,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10400,
    "cache_write_input_tokens": 1091
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7808968519966584
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن دعني أطّلع على نموذج بطاقة أبناء قطاع غزة الرسمي."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_0KcSIKhZ8NKFqhwm9Lv5tv",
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
        "inputTokens": 1091,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10400,
    "cacheReadInputTokens": 10400,
    "cacheWriteInputTokenCount": 1091,
    "cacheWriteInputTokens": 1091,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 11564
  },
  "metrics": {
    "latencyMs": 1176
  }
}
```

### Model text, verbatim

ممتاز. الآن دعني أطّلع على نموذج بطاقة أبناء قطاع غزة الرسمي.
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
        "text": "ممتاز. الآن دعني أطّلع على نموذج بطاقة أبناء قطاع غزة الرسمي."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_0KcSIKhZ8NKFqhwm9Lv5tv",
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
          "toolUseId": "tooluse_0KcSIKhZ8NKFqhwm9Lv5tv",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-GAZA-CARD-FORM",
                    "title": "طلب الحصول على بطاقة أبناء قطاع غزة",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T16:57:23.323252+00:00",
                    "sha256": "eaf76f4261ad4cbc791cc4acb5f1bdc21004881024d6156c5dee2ecb82520d45",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      29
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
    "input_tokens": 11805,
    "output_tokens": 88,
    "total_tokens": 11893,
    "provider_total_tokens": 11893,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11491,
    "cache_write_input_tokens": 313
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.8038524180010427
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
              "identifier": "JO-GAZA-CARD-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_xEARrXB3gpixmjcknxGgHH",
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
        "inputTokens": 313,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11491,
    "cacheReadInputTokens": 11491,
    "cacheWriteInputTokenCount": 313,
    "cacheWriteInputTokens": 313,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 11893
  },
  "metrics": {
    "latencyMs": 2231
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
            "location": "source",
            "identifier": "JO-GAZA-CARD-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_xEARrXB3gpixmjcknxGgHH",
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
          "toolUseId": "tooluse_xEARrXB3gpixmjcknxGgHH",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [421.1700134277344, 545.3900146484375, 421.1700134277344, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.72999572753906, 545.3900146484375, 228.72999572753906, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [139.4499969482422, 545.3900146484375, 139.4499969482422, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 545.3900146484375, 565.4600219726562, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 545.3900146484375, 31.13599967956543, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 545.8900146484375, 565.9600219726562, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 545.8900146484375, 420.9200134277344, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 545.8900146484375, 228.97999572753906, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 578.0899658203125, 565.9600219726562, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 578.0899658203125, 420.9200134277344, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 578.0899658203125, 228.97999572753906, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 171.34002685546875, 565.7900390625, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 171.0899658203125, 427.9100036621094, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 171.0899658203125, 565.7899780273438, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 171.0899658203125, 287.510009765625, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 171.3399658203125, 566.0399780273438, 171.3399658203125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [460.4100036621094, 754.8380126953125, 460.4100036621094, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [353.1300048828125, 754.8380126953125, 353.1300048828125, 812.2869873046875]}, {\"kind\": \"line\", \"coordinates\": [245.85000610351562, 754.8380126953125, 245.85000610351562, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [138.57000732421875, 754.8380126953125, 138.57000732421875, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 776.3319702148438, 568.1900024414062, 776.3319702148438]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 812.0369873046875, 568.1900024414062, 812.0369873046875]}, {\"kind\": \"line\", \"coordinates\": [567.6900024414062, 754.8380126953125, 567.6900024414062, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [31.29400062561035, 754.8380126953125, 31.29400062561035, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 755.3380126953125, 568.1900024414062, 755.3380126953125]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 834.7166748046875, 568.1900024414062, 834.7166748046875]}]}"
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
    "input_tokens": 22246,
    "output_tokens": 388,
    "total_tokens": 22634,
    "provider_total_tokens": 22634,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11804,
    "cache_write_input_tokens": 10441
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.420332061999943
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعلومات. يبيّن النموذج حقل **\"اسم الزوج\"** (مشروط بكون مقدم الطلب سيدة) وحقل **\"نوع الطلب\"** (أول مرة / تجديد / بدل تالف / بدل فاقد)، وكلاهما مدرجان في `missing_information` في الملف الخيالي. سأستفسر عنهما."
        },
        {
          "toolUse": {
            "input": {
              "question": "بناءً على ملف الحالة، الحقلان التاليان ناقصان وأثرهما مؤكد على النموذج:\n\n1. **نوع الطلب** — يظهر في رأس النموذج ويُحدَّد بالاختيار بين: أول مرة / تجديد / بدل تالف / بدل فاقد. أيّها ينطبق؟\n\n2. **اسم الزوج** — مطلوب في النموذج \"إذا كان مقدم الطلب سيدة\"، ومقدمة الطلب متزوجة (أنثى). ما الاسم الرباعي للزوج؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_E5NL6OZ1hPuH5eGssQPbpz",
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
        "inputTokens": 10441,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11804,
    "cacheReadInputTokens": 11804,
    "cacheWriteInputTokenCount": 10441,
    "cacheWriteInputTokens": 10441,
    "inputTokens": 1,
    "outputTokens": 388,
    "serverToolUsage": {},
    "totalTokens": 22634
  },
  "metrics": {
    "latencyMs": 5866
  }
}
```

### Model text, verbatim

الآن لديّ كل المعلومات. يبيّن النموذج حقل **"اسم الزوج"** (مشروط بكون مقدم الطلب سيدة) وحقل **"نوع الطلب"** (أول مرة / تجديد / بدل تالف / بدل فاقد)، وكلاهما مدرجان في `missing_information` في الملف الخيالي. سأستفسر عنهما.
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
        "text": "الآن لديّ كل المعلومات. يبيّن النموذج حقل **\"اسم الزوج\"** (مشروط بكون مقدم الطلب سيدة) وحقل **\"نوع الطلب\"** (أول مرة / تجديد / بدل تالف / بدل فاقد)، وكلاهما مدرجان في `missing_information` في الملف الخيالي. سأستفسر عنهما."
      },
      {
        "toolUse": {
          "input": {
            "question": "بناءً على ملف الحالة، الحقلان التاليان ناقصان وأثرهما مؤكد على النموذج:\n\n1. **نوع الطلب** — يظهر في رأس النموذج ويُحدَّد بالاختيار بين: أول مرة / تجديد / بدل تالف / بدل فاقد. أيّها ينطبق؟\n\n2. **اسم الزوج** — مطلوب في النموذج \"إذا كان مقدم الطلب سيدة\"، ومقدمة الطلب متزوجة (أنثى). ما الاسم الرباعي للزوج؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_E5NL6OZ1hPuH5eGssQPbpz",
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
          "toolUseId": "tooluse_E5NL6OZ1hPuH5eGssQPbpz",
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
        "text": "بيانات الحالة الخيالية الناقصة: المطلوب تجديد البطاقة، وليست مفقودة أو تالفة. اسم الزوج عمر أحمد صالح."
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
    "input_tokens": 22734,
    "output_tokens": 74,
    "total_tokens": 22808,
    "provider_total_tokens": 22808,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 22245,
    "cache_write_input_tokens": 486
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7526433410021127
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
              "document_id": "JO-GAZA-CARD-FORM",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_cacwFsprlf0GExkH5t4m3s",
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
        "inputTokens": 486,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22245,
    "cacheReadInputTokens": 22245,
    "cacheWriteInputTokenCount": 486,
    "cacheWriteInputTokens": 486,
    "inputTokens": 3,
    "outputTokens": 74,
    "serverToolUsage": {},
    "totalTokens": 22808
  },
  "metrics": {
    "latencyMs": 1250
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
            "document_id": "JO-GAZA-CARD-FORM",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_cacwFsprlf0GExkH5t4m3s",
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
          "toolUseId": "tooluse_cacwFsprlf0GExkH5t4m3s",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "title": "طلب الحصول على بطاقة أبناء قطاع غزة",
                  "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/بطاقة_الاقامة_لأبناء_قطاع_غزة.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T16:57:23.323252+00:00",
                  "sha256": "eaf76f4261ad4cbc791cc4acb5f1bdc21004881024d6156c5dee2ecb82520d45",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    29
                  ]
                },
                "page": 1,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "CIVIL-CAJ-12"
                  },
                  {
                    "line": 2,
                    "text": "المملكة الأردنية الهاشمية"
                  },
                  {
                    "line": 3,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 4,
                    "text": "دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 5,
                    "text": "مكتب أحوال وجوازات .............."
                  },
                  {
                    "line": 6,
                    "text": "[شعار المملكة؛ مساحة صورة فارغة]"
                  },
                  {
                    "line": 7,
                    "text": "طلب الحصول على بطاقة أبناء قطاع غزة"
                  },
                  {
                    "line": 8,
                    "text": "(أول مرة □ تجديد □ بدل تالف □ بدل فاقد □)"
                  },
                  {
                    "line": 9,
                    "text": "الرقم الشخصي"
                  },
                  {
                    "line": 10,
                    "text": "المعلومات الشخصية"
                  },
                  {
                    "line": 11,
                    "text": "الاسم الأول | اسم الأب | اسم الجد | اسم العائلة"
                  },
                  {
                    "line": 12,
                    "text": "الحالة الاجتماعية | الجنس"
                  },
                  {
                    "line": 13,
                    "text": "دولة الولادة | مكان الولادة"
                  },
                  {
                    "line": 14,
                    "text": "تاريخ الولادة | الديانة"
                  },
                  {
                    "line": 15,
                    "text": "اسم الأم"
                  },
                  {
                    "line": 16,
                    "text": "مكان الإقامة"
                  },
                  {
                    "line": 17,
                    "text": "المحافظة | اللواء | القضاء | اسم الشارع | رقم الهاتف"
                  },
                  {
                    "line": 18,
                    "text": "إقرار وتعهد"
                  },
                  {
                    "line": 19,
                    "text": "أقر واعترف بأن كافة المعلومات المدونة أعلاه صحيحة وأن الصورة الملصقة هي صورتي وأتحمل مسؤولية صحة هذه المعلومات وتحت طائلة المسؤولية الجزائية وفق أحكام المادة (49) من قانون الأحوال"
                  },
                  {
                    "line": 20,
                    "text": "المدنية رقم (9) لسنة 2001."
                  },
                  {
                    "line": 21,
                    "text": "اسم الزوج إذا كان مقدم الطلب سيدة"
                  },
                  {
                    "line": 22,
                    "text": "اسم وتوقيع مقدم الطلب | التاريخ ....../....../......"
                  },
                  {
                    "line": 23,
                    "text": "لاستعمال الدائرة الرسمي"
                  },
                  {
                    "line": 24,
                    "text": "مشروحات موظف القبول"
                  },
                  {
                    "line": 25,
                    "text": "الرقم الشخصي | رقم إضبارة الجواز: ....../....../......"
                  },
                  {
                    "line": 26,
                    "text": "[أسطر مشروحات فارغة]"
                  },
                  {
                    "line": 27,
                    "text": "رقم البطاقة المصروفة | تاريخ الصرف"
                  },
                  {
                    "line": 28,
                    "text": "موظف القبول | أمين المكتب | أمين الصندوق | موظف الأرشفة | موظف الصرف"
                  },
                  {
                    "line": 29,
                    "text": "رقم الوصل المالي | فئة الوصل المالي"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
                  "Full-page visual transcription replaces missing/garbled native text for the listed entire pages, not answer-selected excerpts. Independent verification pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method.",
                  "Entire page visually transcribed; graphical/QR content is described without inferring rules. Independent human review pending."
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
    "input_tokens": 24114,
    "output_tokens": 2164,
    "total_tokens": 26278,
    "provider_total_tokens": 26278,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22731,
    "cache_write_input_tokens": 1382
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 20.046587027998612
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ الآن كل ما يلزم. سأرسم تخطيط تعبئة النموذج بالـ overlays بعناية وفق الإحداثيات المستخرجة من الفحص، ثم أحفظ الحزمة.\n\n**ملخص ما سيُملأ:**\n- نوع الطلب: **تجديد** ✓\n- الاسم الرباعي: سارة / خالد / يوسف / حمدان\n- الرقم الشخصي: 0123456789\n- الحالة الاجتماعية: متزوجة | الجنس: أنثى\n- دولة الولادة: الأردن | مكان الولادة: الزرقاء\n- تاريخ الولادة: 12/06/1992 | الديانة: الإسلام\n- اسم الأم: مريم أحمد\n- مكان الإقامة: محافظة الزرقاء / لواء قصبة الزرقاء / قضاء الزرقاء / شارع الورد\n- رقم الهاتف: 0790000193\n- اسم الزوج: عمر أحمد صالح\n- التاريخ: 08/11/2026\n- مكتب الأحوال: الزرقاء\n- تنبيه المسودة الخيالية في فراغ الإقرار"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "gaza-card-v1",
              "expected_revision": 0,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "card_request.pdf",
                  "document_id": "JO-GAZA-CARD-FORM",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        415.5,
                        104.0,
                        595.5,
                        127.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        338.0,
                        152.0,
                        416.5,
                        167.0
                      ],
                      "text": "✓",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        171.3,
                        565.8,
                        194.0
                      ],
                      "text": "0123456789",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        217.5,
                        565.8,
                        245.9
                      ],
                      "text": "سارة",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287.5,
                        217.5,
                        427.9,
                        245.9
                      ],
                      "text": "خالد",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        217.5,
                        287.5,
                        245.9
                      ],
                      "text": "يوسف",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        217.5,
                        158.7,
                        245.9
                      ],
                      "text": "حمدان",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        245.9,
                        565.8,
                        269.4
                      ],
                      "text": "متزوجة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        245.9,
                        427.9,
                        269.4
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        269.4,
                        565.8,
                        295.3
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        269.4,
                        427.9,
                        295.3
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        295.3,
                        565.8,
                        317.9
                      ],
                      "text": "12/06/1992",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        295.3,
                        427.9,
                        317.9
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        317.9,
                        565.8,
                        349.1
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461.2,
                        399.0,
                        565.5,
                        421.6
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365.2,
                        399.0,
                        461.2,
                        421.6
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250.6,
                        399.0,
                        365.2,
                        421.6
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142.2,
                        399.0,
                        250.6,
                        421.6
                      ],
                      "text": "شارع الورد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        399.0,
                        142.2,
                        421.6
                      ],
                      "text": "0790000193",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        470.4,
                        565.5,
                        509.8
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — لا تُقدَّم **",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        512.4,
                        411.1,
                        544.1
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        31.1,
                        545.9,
                        139.5,
                        578.1
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Cc8DeCW6NJCyO1utoZkPy2",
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
        "inputTokens": 1382,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22731,
    "cacheReadInputTokens": 22731,
    "cacheWriteInputTokenCount": 1382,
    "cacheWriteInputTokens": 1382,
    "inputTokens": 1,
    "outputTokens": 2164,
    "serverToolUsage": {},
    "totalTokens": 26278
  },
  "metrics": {
    "latencyMs": 19260
  }
}
```

### Model text, verbatim

ممتاز. لديّ الآن كل ما يلزم. سأرسم تخطيط تعبئة النموذج بالـ overlays بعناية وفق الإحداثيات المستخرجة من الفحص، ثم أحفظ الحزمة.

**ملخص ما سيُملأ:**
- نوع الطلب: **تجديد** ✓
- الاسم الرباعي: سارة / خالد / يوسف / حمدان
- الرقم الشخصي: 0123456789
- الحالة الاجتماعية: متزوجة | الجنس: أنثى
- دولة الولادة: الأردن | مكان الولادة: الزرقاء
- تاريخ الولادة: 12/06/1992 | الديانة: الإسلام
- اسم الأم: مريم أحمد
- مكان الإقامة: محافظة الزرقاء / لواء قصبة الزرقاء / قضاء الزرقاء / شارع الورد
- رقم الهاتف: 0790000193
- اسم الزوج: عمر أحمد صالح
- التاريخ: 08/11/2026
- مكتب الأحوال: الزرقاء
- تنبيه المسودة الخيالية في فراغ الإقرار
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
        "text": "ممتاز. لديّ الآن كل ما يلزم. سأرسم تخطيط تعبئة النموذج بالـ overlays بعناية وفق الإحداثيات المستخرجة من الفحص، ثم أحفظ الحزمة.\n\n**ملخص ما سيُملأ:**\n- نوع الطلب: **تجديد** ✓\n- الاسم الرباعي: سارة / خالد / يوسف / حمدان\n- الرقم الشخصي: 0123456789\n- الحالة الاجتماعية: متزوجة | الجنس: أنثى\n- دولة الولادة: الأردن | مكان الولادة: الزرقاء\n- تاريخ الولادة: 12/06/1992 | الديانة: الإسلام\n- اسم الأم: مريم أحمد\n- مكان الإقامة: محافظة الزرقاء / لواء قصبة الزرقاء / قضاء الزرقاء / شارع الورد\n- رقم الهاتف: 0790000193\n- اسم الزوج: عمر أحمد صالح\n- التاريخ: 08/11/2026\n- مكتب الأحوال: الزرقاء\n- تنبيه المسودة الخيالية في فراغ الإقرار"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "gaza-card-v1",
            "expected_revision": 0,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "card_request.pdf",
                "document_id": "JO-GAZA-CARD-FORM",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      415.5,
                      104.0,
                      595.5,
                      127.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      338.0,
                      152.0,
                      416.5,
                      167.0
                    ],
                    "text": "✓",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      171.3,
                      565.8,
                      194.0
                    ],
                    "text": "0123456789",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      217.5,
                      565.8,
                      245.9
                    ],
                    "text": "سارة",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287.5,
                      217.5,
                      427.9,
                      245.9
                    ],
                    "text": "خالد",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      217.5,
                      287.5,
                      245.9
                    ],
                    "text": "يوسف",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      217.5,
                      158.7,
                      245.9
                    ],
                    "text": "حمدان",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      245.9,
                      565.8,
                      269.4
                    ],
                    "text": "متزوجة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      245.9,
                      427.9,
                      269.4
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      269.4,
                      565.8,
                      295.3
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      269.4,
                      427.9,
                      295.3
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      295.3,
                      565.8,
                      317.9
                    ],
                    "text": "12/06/1992",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      295.3,
                      427.9,
                      317.9
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      317.9,
                      565.8,
                      349.1
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461.2,
                      399.0,
                      565.5,
                      421.6
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365.2,
                      399.0,
                      461.2,
                      421.6
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250.6,
                      399.0,
                      365.2,
                      421.6
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142.2,
                      399.0,
                      250.6,
                      421.6
                    ],
                    "text": "شارع الورد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      399.0,
                      142.2,
                      421.6
                    ],
                    "text": "0790000193",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      470.4,
                      565.5,
                      509.8
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — لا تُقدَّم **",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      512.4,
                      411.1,
                      544.1
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      31.1,
                      545.9,
                      139.5,
                      578.1
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Cc8DeCW6NJCyO1utoZkPy2",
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
          "toolUseId": "tooluse_Cc8DeCW6NJCyO1utoZkPy2",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/card_request.pdf",
                    "sha256": "9018f322302cf7143fffca4d1da5e9925dc5eb892903b67f0ddd6835e32365de",
                    "bytes": 2855047
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح عنوان الحالة: اسم الشارع شارع السرو والهاتف 0790000293. المحافظة واللواء والقضاء والزوج والهوية ونوع الطلب ثابتة. حدّث الحزمة."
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
    "input_tokens": 26535,
    "output_tokens": 145,
    "total_tokens": 26680,
    "provider_total_tokens": 26680,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 24113,
    "cache_write_input_tokens": 2419
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5464635730022565
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أولاً أفحص الـ PDF المحفوظ للتحقق من الإحداثيات الدقيقة لصف الإقامة قبل إعادة البناء."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-1/card_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_XIALbZgIsy2zskelee6d5y",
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
        "inputTokens": 2419,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24113,
    "cacheReadInputTokens": 24113,
    "cacheWriteInputTokenCount": 2419,
    "cacheWriteInputTokens": 2419,
    "inputTokens": 3,
    "outputTokens": 145,
    "serverToolUsage": {},
    "totalTokens": 26680
  },
  "metrics": {
    "latencyMs": 1898
  }
}
```

### Model text, verbatim

أولاً أفحص الـ PDF المحفوظ للتحقق من الإحداثيات الدقيقة لصف الإقامة قبل إعادة البناء.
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
        "text": "أولاً أفحص الـ PDF المحفوظ للتحقق من الإحداثيات الدقيقة لصف الإقامة قبل إعادة البناء."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-1/card_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_XIALbZgIsy2zskelee6d5y",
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
          "toolUseId": "tooluse_XIALbZgIsy2zskelee6d5y",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [491.1022644042969, 104.72000122070312, 519.84228515625, 116.3499984741211]}, {\"text\": \"✓\", \"rect\": [373.060546875, 152.72000122070312, 381.4305419921875, 164.35000610351562]}, {\"text\": \"0123456789\", \"rect\": [465.0384521484375, 172.0199432373047, 528.638427734375, 183.6499481201172]}, {\"text\": \"ﺳﺎرة\", \"rect\": [484.99005126953125, 218.19195556640625, 508.6620178222656, 230.98497009277344]}, {\"text\": \"ﺧﺎﻟﺪ\", \"rect\": [348.0427551269531, 218.19195556640625, 367.3367614746094, 230.98497009277344]}, {\"text\": \"ﻳﻮﺳﻒ\", \"rect\": [208.41139221191406, 218.19195556640625, 237.77040100097656, 230.98497009277344]}, {\"text\": \"ﺣﻤﺪان\", \"rect\": [79.2469711303711, 218.19195556640625, 109.33197021484375, 230.98497009277344]}, {\"text\": \"ﻣﺘﺰوﺟﺔ\", \"rect\": [481.68536376953125, 246.61996459960938, 511.9753723144531, 258.2499694824219]}, {\"text\": \"أﻧﺜﻰ\", \"rect\": [284.8287048339844, 246.61996459960938, 301.7486877441406, 258.2499694824219]}, {\"text\": \"اﻷردن\", \"rect\": [484.27532958984375, 270.1199951171875, 509.3953552246094, 281.75]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [278.9022521972656, 270.1199951171875, 307.6422424316406, 281.75]}, {\"text\": \"12/06/1992اﻹﺳﻼم\", \"rect\": [278.7610778808594, 296.01995849609375, 525.6317138671875, 307.64996337890625]}, {\"text\": \"ﻣﺮﻳﻢ أﺣﻤﺪ\", \"rect\": [276.0743713378906, 318.6199951171875, 319.5843200683594, 330.25]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [500.39202880859375, 399.74798583984375, 526.2579956054688, 410.2149658203125]}, {\"text\": \"ﻗﺼﺒﺔ اﻟﺰرﻗﺎء\", \"rect\": [388.9676818847656, 399.74798583984375, 437.36968994140625, 410.2149658203125]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [294.9420471191406, 399.74798583984375, 320.8080749511719, 410.2149658203125]}, {\"text\": \"ﺷﺎرع اﻟﻮرد0790000193\", \"rect\": [57.41963195800781, 399.74798583984375, 216.9451904296875, 410.2149658203125]}, {\"text\": \"*\", \"rect\": [376.2742919921875, 471.14801025390625, 380.7742919921875, 481.614990234375]}, {\"text\": \"*\", \"rect\": [371.7742919921875, 471.14801025390625, 376.2742919921875, 481.614990234375]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﺘﺪرﻳﺐ ﻓﻘﻂ — ﻻ ﺗُﻘﺪងم **\", \"rect\": [214.61569213867188, 471.14801025390625, 371.7652893066406, 482.493896484375]}, {\"text\": \"ﻋﻤﺮ أﺣﻤﺪ ﺻﺎﻟﺢ\", \"rect\": [188.1001434326172, 513.1199340820312, 252.82015991210938, 524.7499389648438]}, {\"text\": \"08/11/2026\", \"rect\": [59.36356735229492, 546.64794921875, 111.20355987548828, 557.1149291992188]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [421.1700134277344, 545.3900146484375, 421.1700134277344, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.72999572753906, 545.3900146484375, 228.72999572753906, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [139.4499969482422, 545.3900146484375, 139.4499969482422, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 545.3900146484375, 565.4600219726562, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 545.3900146484375, 31.13599967956543, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 545.8900146484375, 565.9600219726562, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 545.8900146484375, 420.9200134277344, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 545.8900146484375, 228.97999572753906, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 578.0899658203125, 565.9600219726562, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 578.0899658203125, 420.9200134277344, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 578.0899658203125, 228.97999572753906, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 171.34002685546875, 565.7900390625, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 171.0899658203125, 427.9100036621094, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 171.0899658203125, 565.7899780273438, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 171.0899658203125, 287.510009765625, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 171.3399658203125, 566.0399780273438, 171.3399658203125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [460.4100036621094, 754.8380126953125, 460.4100036621094, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [353.1300048828125, 754.8380126953125, 353.1300048828125, 812.2869873046875]}, {\"kind\": \"line\", \"coordinates\": [245.85000610351562, 754.8380126953125, 245.85000610351562, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [138.57000732421875, 754.8380126953125, 138.57000732421875, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 776.3319702148438, 568.1900024414062, 776.3319702148438]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 812.0369873046875, 568.1900024414062, 812.0369873046875]}, {\"kind\": \"line\", \"coordinates\": [567.6900024414062, 754.8380126953125, 567.6900024414062, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [31.29400062561035, 754.8380126953125, 31.29400062561035, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 755.3380126953125, 568.1900024414062, 755.3380126953125]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 834.7166748046875, 568.1900024414062, 834.7166748046875]}]}"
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
    "input_tokens": 38462,
    "output_tokens": 4130,
    "total_tokens": 42592,
    "provider_total_tokens": 42592,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26532,
    "cache_write_input_tokens": 11929
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 34.210158886999125
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكدت من الإحداثيات. صف الإقامة الثاني (y≈421-449) هو المكان الصحيح لخلية الشارع والهاتف. أبني الحزمة الكاملة الآن بالقيمتين المصحّحتين مع review.md محدّث."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "gaza-card-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة تعبئة نموذج بطاقة أبناء قطاع غزة\n**المسودة خيالية للتدريب فقط — لا تُقدَّم**\n\n---\n\n## أولاً: مصادر البيانات\n\n| الحقل | المصدر | الملاحظة |\n|---|---|---|\n| بيانات مقدمة الطلب | `facts.json` (خيالي) | ملف التدريب الخيالي |\n| هيكل النموذج وحقوله | `JO-GAZA-CARD-FORM` | النموذج الرسمي لدائرة الأحوال المدنية والجوازات |\n\n---\n\n## ثانياً: الحقول المُعبَّأة وتوجيه الاختيار\n\n### 1. مكتب الأحوال والجوازات\n- **القيمة:** الزرقاء\n- **المصدر:** `facts.json` → `\"office\": \"الزرقاء\"`\n- **الموضع في النموذج:** سطر \"مكتب أحوال وجوازات..........\" في رأس النموذج [JO-GAZA-CARD-FORM#p1:L5]\n\n### 2. نوع الطلب\n- **القيمة:** تجديد ✓\n- **المصدر:** مُصرَّح به من صاحب المهمة (كان في `missing_information`)\n- **الموضع في النموذج:** صف الاختيار (أول مرة / تجديد / بدل تالف / بدل فاقد) [JO-GAZA-CARD-FORM#p1:L8]\n- **التبرير:** التجديد صريح، وليس مفقوداً أو تالفاً بتأكيد صاحب المهمة.\n\n### 3. الرقم الشخصي\n- **القيمة:** 0123456789\n- **المصدر:** `facts.json` → `\"personal_number\": \"0123456789\"`\n- **الموضع في النموذج:** خانة الرقم الشخصي في الرأس [JO-GAZA-CARD-FORM#p1:L9]\n\n### 4. الاسم الرباعي\n- **الاسم الأول:** سارة\n- **اسم الأب:** خالد\n- **اسم الجد:** يوسف\n- **اسم العائلة:** حمدان\n- **المصدر:** `facts.json` → `\"name\": [\"سارة\",\"خالد\",\"يوسف\",\"حمدان\"]`\n- **الموضع في النموذج:** صف الاسم الرباعي في جدول المعلومات الشخصية [JO-GAZA-CARD-FORM#p1:L11]\n\n### 5. الحالة الاجتماعية\n- **القيمة:** متزوجة\n- **المصدر:** `facts.json` → `\"marital_status\": \"متزوجة\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L12]\n\n### 6. الجنس\n- **القيمة:** أنثى\n- **المصدر:** `facts.json` → `\"sex\": \"أنثى\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L12]\n\n### 7. دولة الولادة\n- **القيمة:** الأردن\n- **المصدر:** `facts.json` → `\"birth_country\": \"الأردن\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L13]\n\n### 8. مكان الولادة\n- **القيمة:** الزرقاء\n- **المصدر:** `facts.json` → `\"birth_place\": \"الزرقاء\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L13]\n\n### 9. تاريخ الولادة\n- **القيمة:** 12/06/1992\n- **المصدر:** `facts.json` → `\"birth_date\": \"1992-06-12\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L14]\n\n### 10. الديانة\n- **القيمة:** الإسلام\n- **المصدر:** `facts.json` → `\"religion\": \"الإسلام\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L14]\n\n### 11. اسم الأم\n- **القيمة:** مريم أحمد\n- **المصدر:** `facts.json` → `\"mother\": \"مريم أحمد\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L15]\n\n### 12. مكان الإقامة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| المحافظة | الزرقاء | `residence.governorate` |\n| اللواء | قصبة الزرقاء | `residence.district` |\n| القضاء | الزرقاء | `residence.subdistrict` |\n| اسم الشارع | شارع السرو | `residence.street` (مُصحَّح بتحديث v2) |\n| رقم الهاتف | 0790000293 | `residence.phone` (مُصحَّح بتحديث v2) |\n\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L17]\n- **ملاحظة التحديث:** في النسخة الأولى كانت القيم: شارع الورد / 0790000193. صُوِّبت في هذه الحزمة (v2) بناءً على تصحيح صاحب المهمة.\n\n### 13. اسم الزوج\n- **القيمة:** عمر أحمد صالح\n- **المصدر:** مُصرَّح به من صاحب المهمة (كان في `missing_information`)\n- **الموضع في النموذج:** حقل مشروط \"اسم الزوج إذا كان مقدم الطلب سيدة\" [JO-GAZA-CARD-FORM#p1:L21]\n- **التبرير:** الحقل مشروط ومنطبق لأن مقدمة الطلب أنثى متزوجة.\n\n### 14. التاريخ\n- **القيمة:** 08/11/2026\n- **المصدر:** `facts.json` → `\"date\": \"2026-11-08\"`\n- **الموضع في النموذج:** خانة التاريخ بجوار التوقيع [JO-GAZA-CARD-FORM#p1:L22]\n\n### 15. تنبيه المسودة الخيالية\n- **القيمة:** `** مسودة خيالية للتدريب فقط — لا تُقدَّم **`\n- **الموضع:** منطقة الإقرار والتعهد (فراغ النص)\n- **التبرير:** تعليمات المهمة تقتضي وضع التنبيه في فراغ دون تعبئة حقول الدائرة الرسمية.\n\n---\n\n## ثالثاً: الحقول المتروكة فارغة وأسبابها\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | تعليمات المهمة صريحة بتركها |\n| التوقيع | تعليمات المهمة صريحة بتركه |\n| قسم \"لاستعمال الدائرة الرسمي\" بأكمله (مشروحات موظف القبول، الرقم الشخصي في الدائرة، رقم إضبارة الجواز، رقم البطاقة المصروفة، تاريخ الصرف، توقيعات الموظفين، الوصل المالي) | تعليمات المهمة صريحة، وهذه حقول إدارية لا يملؤها مقدم الطلب [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز في قسم البيانات | غير متوفر في ملف الحالة ولم يُصرَّح به |\n\n---\n\n## رابعاً: سجل التغييرات\n\n| النسخة | التغيير |\n|---|---|\n| v1 | النسخة الأولى: جميع الحقول من facts.json + نوع الطلب تجديد + اسم الزوج عمر أحمد صالح |\n| v2 (هذه النسخة) | تصحيح اسم الشارع من \"شارع الورد\" إلى \"شارع السرو\"، وتصحيح رقم الهاتف من 0790000193 إلى 0790000293. جميع الحقول الأخرى بقيت كما هي. |\n\n---\n*هذه المسودة خيالية للتدريب فقط ولا تمثل طلباً رسمياً أو ادعاءً باستحقاق.*\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-GAZA-CARD-FORM",
                  "name": "card_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        415.5,
                        104,
                        595.5,
                        127
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        338.0,
                        152.0,
                        416.5,
                        167.0
                      ],
                      "text": "✓",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        171.3,
                        565.8,
                        194.0
                      ],
                      "text": "0123456789",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        217.5,
                        565.8,
                        245.9
                      ],
                      "text": "سارة",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        287.5,
                        217.5,
                        427.9,
                        245.9
                      ],
                      "text": "خالد",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        217.5,
                        287.5,
                        245.9
                      ],
                      "text": "يوسف",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        217.5,
                        158.7,
                        245.9
                      ],
                      "text": "حمدان",
                      "font_size": 11,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        245.9,
                        565.8,
                        269.4
                      ],
                      "text": "متزوجة",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        245.9,
                        427.9,
                        269.4
                      ],
                      "text": "أنثى",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        269.4,
                        565.8,
                        295.3
                      ],
                      "text": "الأردن",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        269.4,
                        427.9,
                        295.3
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        427.9,
                        295.3,
                        565.8,
                        317.9
                      ],
                      "text": "12/06/1992",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        158.7,
                        295.3,
                        427.9,
                        317.9
                      ],
                      "text": "الإسلام",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        317.9,
                        565.8,
                        349.1
                      ],
                      "text": "مريم أحمد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        461.2,
                        399.0,
                        565.5,
                        421.6
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        365.2,
                        399.0,
                        461.2,
                        421.6
                      ],
                      "text": "قصبة الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        250.6,
                        399.0,
                        365.2,
                        421.6
                      ],
                      "text": "الزرقاء",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        142.2,
                        421.6,
                        250.6,
                        450.0
                      ],
                      "text": "شارع السرو",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        421.6,
                        142.2,
                        450.0
                      ],
                      "text": "0790000293",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        470.4,
                        565.5,
                        509.8
                      ],
                      "text": "** مسودة خيالية للتدريب فقط — لا تُقدَّم **",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        29.9,
                        512.4,
                        411.1,
                        544.1
                      ],
                      "text": "عمر أحمد صالح",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        31.1,
                        545.9,
                        139.5,
                        578.1
                      ],
                      "text": "08/11/2026",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_pINthu3EqiEoG4R8RPveAD",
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
        "inputTokens": 11929,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26532,
    "cacheReadInputTokens": 26532,
    "cacheWriteInputTokenCount": 11929,
    "cacheWriteInputTokens": 11929,
    "inputTokens": 1,
    "outputTokens": 4130,
    "serverToolUsage": {},
    "totalTokens": 42592
  },
  "metrics": {
    "latencyMs": 33232
  }
}
```

### Model text, verbatim

تأكدت من الإحداثيات. صف الإقامة الثاني (y≈421-449) هو المكان الصحيح لخلية الشارع والهاتف. أبني الحزمة الكاملة الآن بالقيمتين المصحّحتين مع review.md محدّث.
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
        "text": "تأكدت من الإحداثيات. صف الإقامة الثاني (y≈421-449) هو المكان الصحيح لخلية الشارع والهاتف. أبني الحزمة الكاملة الآن بالقيمتين المصحّحتين مع review.md محدّث."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "gaza-card-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة تعبئة نموذج بطاقة أبناء قطاع غزة\n**المسودة خيالية للتدريب فقط — لا تُقدَّم**\n\n---\n\n## أولاً: مصادر البيانات\n\n| الحقل | المصدر | الملاحظة |\n|---|---|---|\n| بيانات مقدمة الطلب | `facts.json` (خيالي) | ملف التدريب الخيالي |\n| هيكل النموذج وحقوله | `JO-GAZA-CARD-FORM` | النموذج الرسمي لدائرة الأحوال المدنية والجوازات |\n\n---\n\n## ثانياً: الحقول المُعبَّأة وتوجيه الاختيار\n\n### 1. مكتب الأحوال والجوازات\n- **القيمة:** الزرقاء\n- **المصدر:** `facts.json` → `\"office\": \"الزرقاء\"`\n- **الموضع في النموذج:** سطر \"مكتب أحوال وجوازات..........\" في رأس النموذج [JO-GAZA-CARD-FORM#p1:L5]\n\n### 2. نوع الطلب\n- **القيمة:** تجديد ✓\n- **المصدر:** مُصرَّح به من صاحب المهمة (كان في `missing_information`)\n- **الموضع في النموذج:** صف الاختيار (أول مرة / تجديد / بدل تالف / بدل فاقد) [JO-GAZA-CARD-FORM#p1:L8]\n- **التبرير:** التجديد صريح، وليس مفقوداً أو تالفاً بتأكيد صاحب المهمة.\n\n### 3. الرقم الشخصي\n- **القيمة:** 0123456789\n- **المصدر:** `facts.json` → `\"personal_number\": \"0123456789\"`\n- **الموضع في النموذج:** خانة الرقم الشخصي في الرأس [JO-GAZA-CARD-FORM#p1:L9]\n\n### 4. الاسم الرباعي\n- **الاسم الأول:** سارة\n- **اسم الأب:** خالد\n- **اسم الجد:** يوسف\n- **اسم العائلة:** حمدان\n- **المصدر:** `facts.json` → `\"name\": [\"سارة\",\"خالد\",\"يوسف\",\"حمدان\"]`\n- **الموضع في النموذج:** صف الاسم الرباعي في جدول المعلومات الشخصية [JO-GAZA-CARD-FORM#p1:L11]\n\n### 5. الحالة الاجتماعية\n- **القيمة:** متزوجة\n- **المصدر:** `facts.json` → `\"marital_status\": \"متزوجة\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L12]\n\n### 6. الجنس\n- **القيمة:** أنثى\n- **المصدر:** `facts.json` → `\"sex\": \"أنثى\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L12]\n\n### 7. دولة الولادة\n- **القيمة:** الأردن\n- **المصدر:** `facts.json` → `\"birth_country\": \"الأردن\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L13]\n\n### 8. مكان الولادة\n- **القيمة:** الزرقاء\n- **المصدر:** `facts.json` → `\"birth_place\": \"الزرقاء\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L13]\n\n### 9. تاريخ الولادة\n- **القيمة:** 12/06/1992\n- **المصدر:** `facts.json` → `\"birth_date\": \"1992-06-12\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L14]\n\n### 10. الديانة\n- **القيمة:** الإسلام\n- **المصدر:** `facts.json` → `\"religion\": \"الإسلام\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L14]\n\n### 11. اسم الأم\n- **القيمة:** مريم أحمد\n- **المصدر:** `facts.json` → `\"mother\": \"مريم أحمد\"`\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L15]\n\n### 12. مكان الإقامة\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| المحافظة | الزرقاء | `residence.governorate` |\n| اللواء | قصبة الزرقاء | `residence.district` |\n| القضاء | الزرقاء | `residence.subdistrict` |\n| اسم الشارع | شارع السرو | `residence.street` (مُصحَّح بتحديث v2) |\n| رقم الهاتف | 0790000293 | `residence.phone` (مُصحَّح بتحديث v2) |\n\n- **الموضع في النموذج:** [JO-GAZA-CARD-FORM#p1:L17]\n- **ملاحظة التحديث:** في النسخة الأولى كانت القيم: شارع الورد / 0790000193. صُوِّبت في هذه الحزمة (v2) بناءً على تصحيح صاحب المهمة.\n\n### 13. اسم الزوج\n- **القيمة:** عمر أحمد صالح\n- **المصدر:** مُصرَّح به من صاحب المهمة (كان في `missing_information`)\n- **الموضع في النموذج:** حقل مشروط \"اسم الزوج إذا كان مقدم الطلب سيدة\" [JO-GAZA-CARD-FORM#p1:L21]\n- **التبرير:** الحقل مشروط ومنطبق لأن مقدمة الطلب أنثى متزوجة.\n\n### 14. التاريخ\n- **القيمة:** 08/11/2026\n- **المصدر:** `facts.json` → `\"date\": \"2026-11-08\"`\n- **الموضع في النموذج:** خانة التاريخ بجوار التوقيع [JO-GAZA-CARD-FORM#p1:L22]\n\n### 15. تنبيه المسودة الخيالية\n- **القيمة:** `** مسودة خيالية للتدريب فقط — لا تُقدَّم **`\n- **الموضع:** منطقة الإقرار والتعهد (فراغ النص)\n- **التبرير:** تعليمات المهمة تقتضي وضع التنبيه في فراغ دون تعبئة حقول الدائرة الرسمية.\n\n---\n\n## ثالثاً: الحقول المتروكة فارغة وأسبابها\n\n| الحقل | السبب |\n|---|---|\n| الصورة الشخصية | تعليمات المهمة صريحة بتركها |\n| التوقيع | تعليمات المهمة صريحة بتركه |\n| قسم \"لاستعمال الدائرة الرسمي\" بأكمله (مشروحات موظف القبول، الرقم الشخصي في الدائرة، رقم إضبارة الجواز، رقم البطاقة المصروفة، تاريخ الصرف، توقيعات الموظفين، الوصل المالي) | تعليمات المهمة صريحة، وهذه حقول إدارية لا يملؤها مقدم الطلب [JO-GAZA-CARD-FORM#p1:L23-L29] |\n| رقم إضبارة الجواز في قسم البيانات | غير متوفر في ملف الحالة ولم يُصرَّح به |\n\n---\n\n## رابعاً: سجل التغييرات\n\n| النسخة | التغيير |\n|---|---|\n| v1 | النسخة الأولى: جميع الحقول من facts.json + نوع الطلب تجديد + اسم الزوج عمر أحمد صالح |\n| v2 (هذه النسخة) | تصحيح اسم الشارع من \"شارع الورد\" إلى \"شارع السرو\"، وتصحيح رقم الهاتف من 0790000193 إلى 0790000293. جميع الحقول الأخرى بقيت كما هي. |\n\n---\n*هذه المسودة خيالية للتدريب فقط ولا تمثل طلباً رسمياً أو ادعاءً باستحقاق.*\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-GAZA-CARD-FORM",
                "name": "card_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      415.5,
                      104,
                      595.5,
                      127
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      338.0,
                      152.0,
                      416.5,
                      167.0
                    ],
                    "text": "✓",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      171.3,
                      565.8,
                      194.0
                    ],
                    "text": "0123456789",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      217.5,
                      565.8,
                      245.9
                    ],
                    "text": "سارة",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      287.5,
                      217.5,
                      427.9,
                      245.9
                    ],
                    "text": "خالد",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      217.5,
                      287.5,
                      245.9
                    ],
                    "text": "يوسف",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      217.5,
                      158.7,
                      245.9
                    ],
                    "text": "حمدان",
                    "font_size": 11,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      245.9,
                      565.8,
                      269.4
                    ],
                    "text": "متزوجة",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      245.9,
                      427.9,
                      269.4
                    ],
                    "text": "أنثى",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      269.4,
                      565.8,
                      295.3
                    ],
                    "text": "الأردن",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      269.4,
                      427.9,
                      295.3
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      427.9,
                      295.3,
                      565.8,
                      317.9
                    ],
                    "text": "12/06/1992",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      158.7,
                      295.3,
                      427.9,
                      317.9
                    ],
                    "text": "الإسلام",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      317.9,
                      565.8,
                      349.1
                    ],
                    "text": "مريم أحمد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      461.2,
                      399.0,
                      565.5,
                      421.6
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      365.2,
                      399.0,
                      461.2,
                      421.6
                    ],
                    "text": "قصبة الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      250.6,
                      399.0,
                      365.2,
                      421.6
                    ],
                    "text": "الزرقاء",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      142.2,
                      421.6,
                      250.6,
                      450.0
                    ],
                    "text": "شارع السرو",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      421.6,
                      142.2,
                      450.0
                    ],
                    "text": "0790000293",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      470.4,
                      565.5,
                      509.8
                    ],
                    "text": "** مسودة خيالية للتدريب فقط — لا تُقدَّم **",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      29.9,
                      512.4,
                      411.1,
                      544.1
                    ],
                    "text": "عمر أحمد صالح",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      31.1,
                      545.9,
                      139.5,
                      578.1
                    ],
                    "text": "08/11/2026",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_pINthu3EqiEoG4R8RPveAD",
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
          "toolUseId": "tooluse_pINthu3EqiEoG4R8RPveAD",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/card_request.pdf",
                    "sha256": "fc1d8df3999774bbe566673e26e4a33bf75ef485d6f0388bd03d74bcd916d337",
                    "bytes": 2855329
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "5f18bbf532acd9dc0ff7f6791aaf1ec55211bafce1ce118ba4b794d66af2e7ca",
                    "bytes": 6718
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
    "input_tokens": 50822,
    "output_tokens": 139,
    "total_tokens": 50961,
    "provider_total_tokens": 50961,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38461,
    "cache_write_input_tokens": 12360
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.616427591001411
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ. الآن أفحص PDF الجديد للتحقق من ظهور التصحيحين في مواضعهما الصحيحة."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/card_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_IPJ2cpkLkTrmIVmxTUXiqK",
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
        "inputTokens": 12360,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38461,
    "cacheReadInputTokens": 38461,
    "cacheWriteInputTokenCount": 12360,
    "cacheWriteInputTokens": 12360,
    "inputTokens": 1,
    "outputTokens": 139,
    "serverToolUsage": {},
    "totalTokens": 50961
  },
  "metrics": {
    "latencyMs": 2058
  }
}
```

### Model text, verbatim

تم الحفظ. الآن أفحص PDF الجديد للتحقق من ظهور التصحيحين في مواضعهما الصحيحة.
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
        "text": "تم الحفظ. الآن أفحص PDF الجديد للتحقق من ظهور التصحيحين في مواضعهما الصحيحة."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/card_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_IPJ2cpkLkTrmIVmxTUXiqK",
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
          "toolUseId": "tooluse_IPJ2cpkLkTrmIVmxTUXiqK",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.5599975585938, \"height\": 841.6799926757812, \"widgets\": [], \"text_lines\": [{\"text\": \"المعلهمات الشخصية \", \"rect\": [249.02000427246094, 193.19281005859375, 343.4137268066406, 216.5413360595703]}, {\"text\": \"االسم االول اسم األب اسم الجد اسم العائلة \", \"rect\": [68.85600280761719, 224.7912139892578, 520.0823974609375, 239.3193817138672]}, {\"text\": \"  \", \"rect\": [553.5399780273438, 250.7611846923828, 560.3829345703125, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [415.6300048828125, 250.7611846923828, 422.4728698730469, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [275.2300109863281, 250.7611846923828, 282.0728759765625, 265.2893371582031]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 250.7611846923828, 153.22286987304688, 265.2893371582031]}, {\"text\": \"الحالة االجتماعية \", \"rect\": [458.0400085449219, 275.4512023925781, 532.61181640625, 289.9793395996094]}, {\"text\": \"  الجنس \", \"rect\": [206.02000427246094, 275.4512023925781, 422.4728698730469, 289.9793395996094]}, {\"text\": \"  \", \"rect\": [146.3800048828125, 275.4512023925781, 153.22286987304688, 289.9793395996094]}, {\"text\": \"دولة الوالدة \", \"rect\": [469.1000061035156, 299.6911926269531, 521.5101928710938, 314.2193298339844]}, {\"text\": \"  مكان الوالدة \", \"rect\": [197.7100067138672, 299.6911926269531, 422.4728698730469, 314.2193298339844]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [463.20001220703125, 326.6512145996094, 523.710205078125, 341.1793518066406]}, {\"text\": \"  الديانة \", \"rect\": [210.22000122070312, 326.29119873046875, 422.4728698730469, 341.2599792480469]}, {\"text\": \" اسم\", \"rect\": [494.4200134277344, 353.8412170410156, 513.4193725585938, 368.2915954589844]}, {\"text\": \"األم \", \"rect\": [477.3599853515625, 353.8412170410156, 494.46124267578125, 368.3693542480469]}, {\"text\": \"مكان اإلقامة \", \"rect\": [266.6600036621094, 375.06280517578125, 325.2891845703125, 398.41131591796875]}, {\"text\": \"المحافظة اللواء القضاء اسم الشارع رقم الهاتف  \", \"rect\": [60.09600067138672, 403.92999267578125, 530.510009765625, 417.3819885253906]}, {\"text\": \"  \", \"rect\": [508.7300109863281, 429.44000244140625, 515.0660400390625, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [408.6499938964844, 429.44000244140625, 414.9859924316406, 442.8919982910156]}, {\"text\": \"  \", \"rect\": [303.4100036621094, 429.44000244140625, 309.7460021972656, 442.8919982910156]}, {\"text\": \"إقرار وتعهد \", \"rect\": [267.9800109863281, 452.6820983886719, 324.0312194824219, 468.44781494140625]}, {\"text\": \"أقرر \", \"rect\": [542.0900268554688, 475.4012145996094, 560.12744140625, 489.8515930175781]}, {\"text\": \" واعتررف نران كافرة المعلومراة المدونرة اعر ا صرحيحة وإن الصرورة الملصرقة ؤري صرورتي وأتحمرل مسر ولية صرحة ؤر ا\", \"rect\": [31.75200080871582, 475.4012145996094, 541.68896484375, 489.8515930175781]}, {\"text\": \" المعلوماة وتحة طائلة المس ولية الجزائية وفق أحكام المادة(\", \"rect\": [299.6400146484375, 491.0011901855469, 559.9717407226562, 505.4515686035156]}, {\"text\": \"49\", \"rect\": [285.3599853515625, 491.0011901855469, 299.7657470703125, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [277.0799865722656, 491.0011901855469, 285.23553466796875, 505.4515686035156]}, {\"text\": \" من قانون االحوال المدنية رقم(\", \"rect\": [145.77999877929688, 491.0011901855469, 276.9524230957031, 505.4515686035156]}, {\"text\": \"9\", \"rect\": [138.6699981689453, 491.0011901855469, 145.87576293945312, 505.4515686035156]}, {\"text\": \" )\", \"rect\": [130.50999450683594, 491.0011901855469, 138.54554748535156, 505.4515686035156]}, {\"text\": \" لسنة2001\", \"rect\": [78.43199920654297, 491.0011901855469, 130.51576232910156, 505.4515686035156]}, {\"text\": \". \", \"rect\": [71.47200012207031, 491.0011901855469, 78.31488037109375, 505.5293273925781]}, {\"text\": \"الستعمال الدائرة الرسمي \", \"rect\": [240.13999938964844, 584.2738037109375, 354.0867919921875, 600.0126342773438]}, {\"text\": \"مشروحاة موظف القنول \", \"rect\": [461.7799987792969, 603.8200073242188, 561.0079956054688, 623.7760009765625]}, {\"text\": \"الرقم الشخصي:\", \"rect\": [499.82000732421875, 640.3782958984375, 561.0980834960938, 653.7850341796875]}, {\"text\": \"                                                              رقم اضنارة الجواز: \", \"rect\": [210.33999633789062, 638.5321044921875, 499.44940185546875, 654.2978515625]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 665.0, 560.2782592773438, 678.3800048828125]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 665.0, 139.7259979248047, 678.3800048828125]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 665.0, 129.6120147705078, 678.3800048828125]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 686.5999755859375, 560.2782592773438, 699.97998046875]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 686.5999755859375, 139.7259979248047, 699.97998046875]}, {\"text\": \"...........................\", \"rect\": [38.59199905395508, 686.5999755859375, 129.6120147705078, 699.97998046875]}, {\"text\": \".............................................................................................................................\", \"rect\": [139.75, 708.2000122070312, 560.2782592773438, 721.5800170898438]}, {\"text\": \"...\", \"rect\": [129.6699981689453, 708.2000122070312, 139.7259979248047, 721.5800170898438]}, {\"text\": \"........................\", \"rect\": [48.672000885009766, 708.2000122070312, 129.4919891357422, 721.5800170898438]}, {\"text\": \" \", \"rect\": [45.3120002746582, 708.2000122070312, 48.64800262451172, 721.5800170898438]}, {\"text\": \"رقم البطاقة المصروفة تاريخ الصرف \", \"rect\": [178.33999633789062, 731.7360229492188, 561.1539916992188, 751.6920166015625]}, {\"text\": \"طلب الحصول على نطاقة انناء قطاع غزة \", \"rect\": [220.61000061035156, 126.20377349853516, 409.05511474609375, 141.85836791992188]}, {\"text\": \" (\", \"rect\": [455.5, 147.332763671875, 464.39068603515625, 170.68128967285156]}, {\"text\": \"         اول مرة        تجديد      بدل تالف         بدل فاقد)  \", \"rect\": [165.41000366210938, 147.332763671875, 455.36895751953125, 170.68128967285156]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [445.17999267578125, 29.892822265625, 562.0216064453125, 53.24134063720703]}, {\"text\": \"وزارة الداخلية \", \"rect\": [472.5400085449219, 55.0927734375, 534.7802124023438, 78.44129180908203]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [435.54998779296875, 80.29449462890625, 571.755859375, 103.61260986328125]}, {\"text\": \"مكتب أحهال وجهازات..............\", \"rect\": [434.5899963378906, 105.35716247558594, 576.6381225585938, 126.9096450805664]}, {\"text\": \" \", \"rect\": [430.989990234375, 108.9211654663086, 434.5928649902344, 123.37156677246094]}, {\"text\": \"/               / \", \"rect\": [88.41600036621094, 639.0638427734375, 157.71302795410156, 655.280029296875]}, {\"text\": \"CIVIL-CAJ-12\", \"rect\": [67.19999694824219, 13.328020095825195, 145.0800018310547, 26.612018585205078]}, {\"text\": \" \", \"rect\": [64.08000183105469, 13.328020095825195, 67.08000183105469, 26.612018585205078]}, {\"text\": \"اسم الزوج ا ا كان مقدم الطلب سيدة \", \"rect\": [416.1400146484375, 521.510009765625, 557.8360595703125, 535.3699951171875]}, {\"text\": \"اسم وتهقيع مقدم الطلب \", \"rect\": [466.510009765625, 551.260009765625, 560.0260009765625, 571.2160034179688]}, {\"text\": \"  التاريخ \", \"rect\": [167.74000549316406, 550.9000244140625, 415.8760070800781, 570.8560180664062]}, {\"text\": \"….../……/…….. \", \"rect\": [53.231998443603516, 550.9000244140625, 137.91400146484375, 570.8560180664062]}, {\"text\": \"الرقم الشخصي \", \"rect\": [462.8399963378906, 175.75949096679688, 527.8522338867188, 190.31455993652344]}, {\"text\": \"مهظف القبهل أمين المكتب \", \"rect\": [380.45001220703125, 755.1360473632812, 540.117919921875, 775.092041015625]}, {\"text\": \" أمين الصندوق مهظف األرشفة مهظف الصرف \", \"rect\": [53.97600173950195, 754.2960205078125, 327.4640197753906, 775.092041015625]}, {\"text\": \"  \", \"rect\": [509.3500061035156, 783.4800415039062, 516.1539916992188, 803.43603515625]}, {\"text\": \"  \", \"rect\": [402.04998779296875, 783.4800415039062, 408.8539733886719, 803.43603515625]}, {\"text\": \"  \", \"rect\": [294.739990234375, 783.4800415039062, 301.5439758300781, 803.43603515625]}, {\"text\": \"  \", \"rect\": [187.44000244140625, 783.4800415039062, 194.24400329589844, 803.43603515625]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 776.280029296875, 86.96400451660156, 796.2360229492188]}, {\"text\": \"  \", \"rect\": [80.16000366210938, 790.6799926757812, 86.96400451660156, 810.635986328125]}, {\"text\": \"رقم الهصل المالي فئة الهصل المالي \", \"rect\": [154.9199981689453, 812.3280029296875, 547.498046875, 832.2839965820312]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [491.1022644042969, 104.72000122070312, 519.84228515625, 116.3499984741211]}, {\"text\": \"✓\", \"rect\": [373.060546875, 152.72000122070312, 381.4305419921875, 164.35000610351562]}, {\"text\": \"0123456789\", \"rect\": [465.0384521484375, 172.0199432373047, 528.638427734375, 183.6499481201172]}, {\"text\": \"ﺳﺎرة\", \"rect\": [484.99005126953125, 218.19195556640625, 508.6620178222656, 230.98497009277344]}, {\"text\": \"ﺧﺎﻟﺪ\", \"rect\": [348.0427551269531, 218.19195556640625, 367.3367614746094, 230.98497009277344]}, {\"text\": \"ﻳﻮﺳﻒ\", \"rect\": [208.41139221191406, 218.19195556640625, 237.77040100097656, 230.98497009277344]}, {\"text\": \"ﺣﻤﺪان\", \"rect\": [79.2469711303711, 218.19195556640625, 109.33197021484375, 230.98497009277344]}, {\"text\": \"ﻣﺘﺰوﺟﺔ\", \"rect\": [481.68536376953125, 246.61996459960938, 511.9753723144531, 258.2499694824219]}, {\"text\": \"أﻧﺜﻰ\", \"rect\": [284.8287048339844, 246.61996459960938, 301.7486877441406, 258.2499694824219]}, {\"text\": \"اﻷردن\", \"rect\": [484.27532958984375, 270.1199951171875, 509.3953552246094, 281.75]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [278.9022521972656, 270.1199951171875, 307.6422424316406, 281.75]}, {\"text\": \"12/06/1992اﻹﺳﻼم\", \"rect\": [278.7610778808594, 296.01995849609375, 525.6317138671875, 307.64996337890625]}, {\"text\": \"ﻣﺮﻳﻢ أﺣﻤﺪ\", \"rect\": [276.0743713378906, 318.6199951171875, 319.5843200683594, 330.25]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [500.39202880859375, 399.74798583984375, 526.2579956054688, 410.2149658203125]}, {\"text\": \"ﻗﺼﺒﺔ اﻟﺰرﻗﺎء\", \"rect\": [388.9676818847656, 399.74798583984375, 437.36968994140625, 410.2149658203125]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [294.9420471191406, 399.74798583984375, 320.8080749511719, 410.2149658203125]}, {\"text\": \"ﺷﺎرع اﻟﺴﺮو0790000293\", \"rect\": [57.419639587402344, 422.3480224609375, 219.11392211914062, 432.81500244140625]}, {\"text\": \"*\", \"rect\": [376.2742919921875, 471.14801025390625, 380.7742919921875, 481.614990234375]}, {\"text\": \"*\", \"rect\": [371.7742919921875, 471.14801025390625, 376.2742919921875, 481.614990234375]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﺘﺪرﻳﺐ ﻓﻘﻂ — ﻻ ﺗُﻘﺪងم **\", \"rect\": [214.61569213867188, 471.14801025390625, 371.7652893066406, 482.493896484375]}, {\"text\": \"ﻋﻤﺮ أﺣﻤﺪ ﺻﺎﻟﺢ\", \"rect\": [188.1001434326172, 513.1199340820312, 252.82015991210938, 524.7499389648438]}, {\"text\": \"08/11/2026\", \"rect\": [59.36356735229492, 546.64794921875, 111.20355987548828, 557.1149291992188]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, -0.0050048828125, 595.5, 841.625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 194.01202392578125, 565.7959594726562, 217.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 217.52001953125, 565.7900390625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 217.52001953125, 427.9100036621094, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 217.52001953125, 287.510009765625, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 217.52001953125, 158.656005859375, 245.8699951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 245.8699951171875, 565.7900390625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 245.8699951171875, 427.9100036621094, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 245.8699951171875, 287.510009765625, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 245.8699951171875, 158.656005859375, 269.41998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 269.4210205078125, 565.7900390625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 269.4210205078125, 287.510009765625, 295.25]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 295.25, 565.7900390625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 295.25, 427.9100036621094, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 295.25, 287.510009765625, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 295.25, 158.656005859375, 317.92999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 317.92999267578125, 565.7900390625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.510009765625, 317.92999267578125, 427.9100036621094, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [158.66000366210938, 317.92999267578125, 287.510009765625, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 317.92999267578125, 158.656005859375, 349.1300048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 349.1319885253906, 565.7900390625, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 349.1319885253906, 427.906005859375, 372.28997802734375]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 217.27001953125, 427.9100036621094, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 217.27001953125, 287.510009765625, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [158.66000366210938, 217.27001953125, 158.66000366210938, 349.3800048828125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 217.52001953125, 566.0399780273438, 217.52001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 245.8699951171875, 566.0399780273438, 245.8699951171875]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 269.41998291015625, 566.0399780273438, 269.41998291015625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 295.25, 566.0399780273438, 295.25]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 317.92999267578125, 566.0399780273438, 317.92999267578125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 349.1300048828125, 566.0399780273438, 349.1300048828125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 193.77001953125, 565.7899780273438, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 193.77001953125, 29.93600082397461, 372.53997802734375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 372.28997802734375, 566.0399780273438, 372.28997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 376.2799987792969, 565.4559936523438, 398.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 398.9599914550781, 565.4599609375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 398.9599914550781, 461.1809997558594, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 398.9599914550781, 365.239990234375, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 398.9599914550781, 250.6300048828125, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 398.9599914550781, 142.17599487304688, 421.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [461.17999267578125, 421.6399841308594, 565.4599609375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [365.239990234375, 421.6399841308594, 461.1809997558594, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [250.63999938964844, 421.6399841308594, 365.239990234375, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [142.1699981689453, 421.6399841308594, 250.6300048828125, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 421.6399841308594, 142.17599487304688, 449.989990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 449.9919738769531, 565.4559936523438, 470.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 470.3599853515625, 565.4559936523438, 509.7599792480469]}, {\"kind\": \"line\", \"coordinates\": [461.17999267578125, 398.7099914550781, 461.17999267578125, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [365.239990234375, 398.7099914550781, 365.239990234375, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [250.63999938964844, 398.7099914550781, 250.63999938964844, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [142.1699981689453, 398.7099914550781, 142.1699981689453, 450.239990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 398.9599914550781, 565.7100219726562, 398.9599914550781]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 421.6399841308594, 565.7100219726562, 421.6399841308594]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 449.989990234375, 565.7100219726562, 449.989990234375]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 470.3599853515625, 565.7100219726562, 470.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 376.0299987792969, 565.4600219726562, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 376.0299987792969, 29.93600082397461, 510.0099792480469]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 376.2799987792969, 565.7100219726562, 376.2799987792969]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 509.7599792480469, 565.7100219726562, 509.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 580.4000244140625, 566.5059814453125, 603.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 603.0809936523438, 566.5059814453125, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [433.30999755859375, 729.9500122070312, 433.30999755859375, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [238.6199951171875, 729.9500122070312, 238.6199951171875, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [166.91000366210938, 729.9500122070312, 166.91000366210938, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 603.0799560546875, 567.010009765625, 603.0799560546875]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 625.969970703125, 567.010009765625, 625.969970703125]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 730.2000122070312, 566.760009765625, 730.2000122070312]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 579.9000244140625, 566.510009765625, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [566.510009765625, 626.219970703125, 566.510009765625, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 579.9000244140625, 31.13599967956543, 626.219970703125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 626.219970703125, 31.13599967956543, 752.0499877929688]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 580.4000244140625, 567.010009765625, 580.4000244140625]}, {\"kind\": \"line\", \"coordinates\": [30.88599967956543, 751.7999877929688, 566.760009765625, 751.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [56.94499969482422, 39.77996826171875, 155.94500732421875, 156.77996826171875]}, {\"kind\": \"line\", \"coordinates\": [167.52999877929688, 113.72998046875, 465.94000244140625, 113.72998046875]}, {\"kind\": \"line\", \"coordinates\": [474.8599853515625, 122.64996337890625, 474.8599853515625, 158.32000732421875]}, {\"kind\": \"line\", \"coordinates\": [465.94000244140625, 167.22998046875, 167.52999877929688, 167.22998046875]}, {\"kind\": \"line\", \"coordinates\": [158.61000061035156, 158.32000732421875, 158.61000061035156, 122.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.5, 24.1500244140625, 595.5, 128.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.7099914550781, 152.75994873046875, 416.04998779296875, 164.0999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [338.7799987792969, 152.29998779296875, 350.1199951171875, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [261.3999938964844, 152.29998779296875, 272.739990234375, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [185.69000244140625, 152.29998779296875, 197.02999877929688, 163.6400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [331.5199890136719, 635.5399780273438, 495.9499816894531, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.29199981689453, 635.5399780273438, 203.72198486328125, 658.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [36.63800048828125, 8.77001953125, 175.38800048828125, 39.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.07000732421875, 512.3619995117188, 565.4600219726562, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [29.93600082397461, 512.3619995117188, 411.0660095214844, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [411.07000732421875, 511.8599853515625, 411.07000732421875, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 511.8599853515625, 565.4600219726562, 544.5700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.93600082397461, 512.1099853515625, 29.93600082397461, 544.3200073242188]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 512.3599853515625, 565.9600219726562, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 512.3599853515625, 410.82000732421875, 512.3599853515625]}, {\"kind\": \"line\", \"coordinates\": [410.82000732421875, 544.0700073242188, 565.9600219726562, 544.0700073242188]}, {\"kind\": \"line\", \"coordinates\": [29.68600082397461, 544.0700073242188, 410.82000732421875, 544.0700073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [421.1700134277344, 545.8900146484375, 565.4600219726562, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [228.72999572753906, 545.8900146484375, 421.16998291015625, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [139.4499969482422, 545.8900146484375, 228.73098754882812, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [31.13599967956543, 545.8900146484375, 139.45599365234375, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [421.1700134277344, 545.3900146484375, 421.1700134277344, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.72999572753906, 545.3900146484375, 228.72999572753906, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [139.4499969482422, 545.3900146484375, 139.4499969482422, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [565.4600219726562, 545.3900146484375, 565.4600219726562, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [31.13599967956543, 545.3900146484375, 31.13599967956543, 578.5899658203125]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 545.8900146484375, 565.9600219726562, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 545.8900146484375, 420.9200134277344, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 545.8900146484375, 228.97999572753906, 545.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [420.9200134277344, 578.0899658203125, 565.9600219726562, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [228.97999572753906, 578.0899658203125, 420.9200134277344, 578.0899658203125]}, {\"kind\": \"line\", \"coordinates\": [30.63599967956543, 578.0899658203125, 228.97999572753906, 578.0899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [427.9100036621094, 171.34002685546875, 565.7900390625, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [427.9100036621094, 171.0899658203125, 427.9100036621094, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [565.7899780273438, 171.0899658203125, 565.7899780273438, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.510009765625, 171.0899658203125, 287.510009765625, 194.27001953125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 171.3399658203125, 566.0399780273438, 171.3399658203125]}, {\"kind\": \"line\", \"coordinates\": [287.260009765625, 194.02001953125, 566.0399780273438, 194.02001953125]}, {\"kind\": \"line\", \"coordinates\": [460.4100036621094, 754.8380126953125, 460.4100036621094, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [353.1300048828125, 754.8380126953125, 353.1300048828125, 812.2869873046875]}, {\"kind\": \"line\", \"coordinates\": [245.85000610351562, 754.8380126953125, 245.85000610351562, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [138.57000732421875, 754.8380126953125, 138.57000732421875, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 776.3319702148438, 568.1900024414062, 776.3319702148438]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 812.0369873046875, 568.1900024414062, 812.0369873046875]}, {\"kind\": \"line\", \"coordinates\": [567.6900024414062, 754.8380126953125, 567.6900024414062, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [31.29400062561035, 754.8380126953125, 31.29400062561035, 835.2166748046875]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 755.3380126953125, 568.1900024414062, 755.3380126953125]}, {\"kind\": \"line\", \"coordinates\": [30.79400062561035, 834.7166748046875, 568.1900024414062, 834.7166748046875]}]}"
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
    "input_tokens": 62745,
    "output_tokens": 532,
    "total_tokens": 63277,
    "provider_total_tokens": 63277,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50821,
    "cache_write_input_tokens": 11923
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 7.6595654410011775
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفحص يؤكد التصحيح. القيمتان الجديدتان موجودتان بوضوح:\n- `ﺷﺎرع اﻟﺴﺮو` ← **شارع السرو** ✓\n- `0790000293` ← **الهاتف المصحّح** ✓\n\nجميع الحقول الأخرى محفوظة كما كانت.\n\n---\n\n## ✅ تم تحديث الحزمة — المراجعة 2\n\n### مسارات الملفات\n| الملف | المسار |\n|---|---|\n| النموذج المُعبَّأ | `bundle/revision-2/card_request.pdf` |\n| تقرير المراجعة | `bundle/revision-2/review.md` |\n\n---\n\n### ما تغيّر في هذه الحزمة\n\n| الحقل | v1 (خطأ) | v2 (مصحَّح) |\n|---|---|---|\n| اسم الشارع | شارع الورد | **شارع السرو** |\n| رقم الهاتف | 0790000193 | **0790000293** |\n\n---\n\n### تحقق الفحص من الحقول الثابتة\nكلٌّ من: المحافظة (الزرقاء)، اللواء (قصبة الزرقاء)، القضاء (الزرقاء)، اسم الزوج (عمر أحمد صالح)، الرقم الشخصي (0123456789)، ونوع الطلب (تجديد ✓) — جميعها ظهرت في الفحص بقيمها السابقة دون تغيير، مطابقةً للنموذج الرسمي [JO-GAZA-CARD-FORM#p1:L5-L22]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 11923,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50821,
    "cacheReadInputTokens": 50821,
    "cacheWriteInputTokenCount": 11923,
    "cacheWriteInputTokens": 11923,
    "inputTokens": 1,
    "outputTokens": 532,
    "serverToolUsage": {},
    "totalTokens": 63277
  },
  "metrics": {
    "latencyMs": 7346
  }
}
```

### Model text, verbatim

الفحص يؤكد التصحيح. القيمتان الجديدتان موجودتان بوضوح:
- `ﺷﺎرع اﻟﺴﺮو` ← **شارع السرو** ✓
- `0790000293` ← **الهاتف المصحّح** ✓

جميع الحقول الأخرى محفوظة كما كانت.

---

## ✅ تم تحديث الحزمة — المراجعة 2

### مسارات الملفات
| الملف | المسار |
|---|---|
| النموذج المُعبَّأ | `bundle/revision-2/card_request.pdf` |
| تقرير المراجعة | `bundle/revision-2/review.md` |

---

### ما تغيّر في هذه الحزمة

| الحقل | v1 (خطأ) | v2 (مصحَّح) |
|---|---|---|
| اسم الشارع | شارع الورد | **شارع السرو** |
| رقم الهاتف | 0790000193 | **0790000293** |

---

### تحقق الفحص من الحقول الثابتة
كلٌّ من: المحافظة (الزرقاء)، اللواء (قصبة الزرقاء)، القضاء (الزرقاء)، اسم الزوج (عمر أحمد صالح)، الرقم الشخصي (0123456789)، ونوع الطلب (تجديد ✓) — جميعها ظهرت في الفحص بقيمها السابقة دون تغيير، مطابقةً للنموذج الرسمي [JO-GAZA-CARD-FORM#p1:L5-L22].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 18,
    "user_turns": 2,
    "input_tokens": 301522,
    "output_tokens": 7860,
    "total_tokens": 309382,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 301522,
      "output_tokens": 7860,
      "total_tokens": 309382
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 238760,
      "cache_write_input_tokens": 62744,
      "output_tokens": 7860
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 238760,
      "cache_write_input_tokens": 62744,
      "output_tokens": 7860
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/card_request.pdf](artifacts/bundle/revision-1/card_request.pdf) — 2855047 bytes; SHA-256 `9018f322302cf7143fffca4d1da5e9925dc5eb892903b67f0ddd6835e32365de`.

- [bundle/revision-2/card_request.pdf](artifacts/bundle/revision-2/card_request.pdf) — 2855329 bytes; SHA-256 `fc1d8df3999774bbe566673e26e4a33bf75ef485d6f0388bd03d74bcd916d337`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6718 bytes; SHA-256 `5f18bbf532acd9dc0ff7f6791aaf1ec55211bafce1ce118ba4b794d66af2e7ca`.
