# Exact Bedrock Converse walkthrough — GOV-TA-KW-011-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-KW-011-ar",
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
    "tools_sha256": "cbb773e766a6ad2257f4e1114bdd4d2c1b1bdc8afb479d55fd29a6666a659b22",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "10cf276326fb7db03993403733693f1b8f22d9481961e8cda1e010076b1e8e8f",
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
        "description": "Atomically save a complete local bundle as a new immutable revision, preserving prior revisions. New revisions contain exactly the supplied files. No government submission. Same key and identical arguments return the original receipt, even after a later revision; a changed payload with that key or a stale expected revision is rejected. An outcome_unknown response neither confirms nor denies a commit. Use read_workspace or an identical retry to resolve it. Storage does not judge answers, citations or administrative validity. PDF widgets support native text/choice fields and CheckBox states exposed by inspect_pdf; radio widgets are not editable. A RadioButton may be assigned an original state reported by inspection. This updates its native selection and appearance; a text overlay beneath the widget does not select it.\n\nOperation effect: write\n\nResult schema (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"Confirmed local save.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"Committed revision.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"Actual revision directory.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"Actual relative path.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 of exact saved bytes.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"Byte count.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"Saved file.\"},\"description\":\"All files in this immutable revision.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"Confirmed local receipt.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"Commit outcome is unconfirmed; inspect state or retry identical arguments.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"Uncertain response.\"}],\"description\":\"Actual save result.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
                            "description": "Literal text for text fields; empty string clears text. For native choice buttons use an original state from inspection, such as Off or that widget's on state.",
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
        "description": "Inspect page size and every PDF widget, choice, value, text line, coordinate and table ruling. No answer mapping is supplied; choose fields and positions yourself. workspace reads the actual saved PDF. Native checkbox choices include their original on value and Off. Returns all page text/native widgets and a window of drawing segments in original order, with ruling_count and next_ruling_start. Use ruling_start to continue; windows do not select answer fields. Native RadioButton widgets also expose their original Off and on states.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Page count.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Current page.\"},\"content\":{\"type\":\"string\",\"description\":\"All widgets, text and geometry as JSON text.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"Actual-file inspection; not a correctness judgment.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
              },
              "ruling_start": {
                "type": "integer",
                "minimum": 0,
                "description": "Zero-based first drawing-segment index; default 0."
              },
              "max_rulings": {
                "type": "integer",
                "minimum": 1,
                "maximum": 300,
                "description": "Drawing segments per window; default 100. Every segment remains available through pagination."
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
      "toolSpec": {
        "name": "inspect_case_pdf",
        "description": "Inspect a complete registered fictional draft PDF page: all native text, widget values/options and geometry. Read-only; not an original government form or vision. Returns all page text/native widgets and a window of drawing segments in original order, with ruling_count and next_ruling_start. Use ruling_start to continue; windows do not select answer fields. Native RadioButton widgets also expose their original Off and on states.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"Complete JSON-encoded observation.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
              "ruling_start": {
                "type": "integer",
                "minimum": 0,
                "description": "Zero-based first drawing-segment index; default 0."
              },
              "max_rulings": {
                "type": "integer",
                "minimum": 1,
                "maximum": 300,
                "description": "Drawing segments per window; default 100. Every segment remains available through pagination."
              }
            },
            "required": [
              "file_id",
              "page"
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
        "text": "راجع ملفات الحالة الخيالية المتاحة بأدوات ملفات الحالة: اقرأ السجل وافحص صفحتي المسودة المستلمة وقارن كل البيانات. جهّز application.pdf مصححاً من النموذج الرسمي الأصلي، لا من نسخة المسودة الخاطئة. املأ جميع بيانات المقيمة والعائل والطلب المنطبقة، مع اختيار الإقامة وتجديد التحاق بعائل وحفظ الحقول الأصلية والأصفار السابقة. سجّل الفروق التي اكتشفتها وأثرها وحدود الاكتمال في review.md بالعربية مع الاستشهاد بالنموذج. أبقِ التوقيعات والصورة والأختام والموظفين والمتنازل والمرافقين غير الموجودين فارغة. ضع عبارة مسودة خيالية في مساحة خالية. طبّق أي تصحيح لاحق في حزمة كاملة، وافحص صفحتي الملف المحفوظ قبل النهاية وأعطني المسارات. لا تقديم أو ادعاء أهلية."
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
    "input_tokens": 10441,
    "output_tokens": 28,
    "total_tokens": 10469,
    "provider_total_tokens": 10469,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 10438
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3824481679985183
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
            "toolUseId": "tooluse_g4Fnkk25Y92dbWfpXtXjOf",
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
        "inputTokens": 10438,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 10438,
    "cacheWriteInputTokens": 10438,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 10469
  },
  "metrics": {
    "latencyMs": 830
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
          "toolUseId": "tooluse_g4Fnkk25Y92dbWfpXtXjOf",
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
          "toolUseId": "tooluse_g4Fnkk25Y92dbWfpXtXjOf",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"input_files\": \"السجل الخيالي المعتمد في facts.json والمسودة الخاطئة received_draft.pdf؛ يجب فحص الملفين كاملاً قبل إعداد نسخة مصححة.\"}"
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
    "input_tokens": 10772,
    "output_tokens": 29,
    "total_tokens": 10801,
    "provider_total_tokens": 10801,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10438,
    "cache_write_input_tokens": 333
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2896967220003717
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
            "toolUseId": "tooluse_ANVUhbytLOYW3rqUoIJf2v",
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
        "inputTokens": 333,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10438,
    "cacheReadInputTokens": 10438,
    "cacheWriteInputTokenCount": 333,
    "cacheWriteInputTokens": 333,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 10801
  },
  "metrics": {
    "latencyMs": 854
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
          "toolUseId": "tooluse_ANVUhbytLOYW3rqUoIJf2v",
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
          "toolUseId": "tooluse_ANVUhbytLOYW3rqUoIJf2v",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 1383, \"sha256\": \"1267c14e7c9d4f1540f9cc62854aa806b4a5367d150dec0922733d0204ccfc3e\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}, {\"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"format\": \"pdf\", \"bytes\": 4814128, \"sha256\": \"14ea7313ec6821a9162e1d277bcd0d60d9ba96b8ff2c28f6014be0565e3a1f27\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 11233,
    "output_tokens": 48,
    "total_tokens": 11281,
    "provider_total_tokens": 11281,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10771,
    "cache_write_input_tokens": 461
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2170741820009425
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
            "toolUseId": "tooluse_9Yu74KgaWzoFyZDza0Go7m",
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
        "inputTokens": 461,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10771,
    "cacheReadInputTokens": 10771,
    "cacheWriteInputTokenCount": 461,
    "cacheWriteInputTokens": 461,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 11281
  },
  "metrics": {
    "latencyMs": 872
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
          "toolUseId": "tooluse_9Yu74KgaWzoFyZDza0Go7m",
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
          "toolUseId": "tooluse_9Yu74KgaWzoFyZDza0Go7m",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"1267c14e7c9d4f1540f9cc62854aa806b4a5367d150dec0922733d0204ccfc3e\", \"page\": 1, \"page_count\": 1, \"line_count\": 43, \"start_line\": 1, \"end_line\": 43, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"request\\\": {\"}, {\"line\": 4, \"text\": \"    \\\"governorate\\\": \\\"حولي\\\",\"}, {\"line\": 5, \"text\": \"    \\\"category\\\": \\\"إقامة التحاق بعائل (المادة 22)\\\",\"}, {\"line\": 6, \"text\": \"    \\\"action\\\": \\\"تجديد\\\",\"}, {\"line\": 7, \"text\": \"    \\\"dependents\\\": [],\"}, {\"line\": 8, \"text\": \"    \\\"transferor\\\": null\"}, {\"line\": 9, \"text\": \"  },\"}, {\"line\": 10, \"text\": \"  \\\"applicant\\\": {\"}, {\"line\": 11, \"text\": \"    \\\"civil_id\\\": \\\"290020200221\\\",\"}, {\"line\": 12, \"text\": \"    \\\"reference\\\": \\\"00120031\\\",\"}, {\"line\": 13, \"text\": \"    \\\"birth_date\\\": \\\"1990-02-02\\\",\"}, {\"line\": 14, \"text\": \"    \\\"sex\\\": \\\"أنثى\\\",\"}, {\"line\": 15, \"text\": \"    \\\"birth_place\\\": \\\"عمّان\\\",\"}, {\"line\": 16, \"text\": \"    \\\"arabic_name\\\": \\\"ليلى سامر حسن\\\",\"}, {\"line\": 17, \"text\": \"    \\\"english_name\\\": \\\"LAYLA SAMER HASAN\\\",\"}, {\"line\": 18, \"text\": \"    \\\"passport\\\": \\\"P0091122\\\",\"}, {\"line\": 19, \"text\": \"    \\\"passport_type\\\": \\\"عادي\\\",\"}, {\"line\": 20, \"text\": \"    \\\"passport_issued\\\": \\\"2024-02-01\\\",\"}, {\"line\": 21, \"text\": \"    \\\"passport_expires\\\": \\\"2034-01-31\\\",\"}, {\"line\": 22, \"text\": \"    \\\"occupation\\\": \\\"معلمة\\\",\"}, {\"line\": 23, \"text\": \"    \\\"relation_to_sponsor\\\": \\\"زوجة\\\",\"}, {\"line\": 24, \"text\": \"    \\\"nationality\\\": \\\"الأردن\\\"\"}, {\"line\": 25, \"text\": \"  },\"}, {\"line\": 26, \"text\": \"  \\\"sponsor\\\": {\"}, {\"line\": 27, \"text\": \"    \\\"civil_id\\\": \\\"288010100113\\\",\"}, {\"line\": 28, \"text\": \"    \\\"reference\\\": \\\"00118820\\\",\"}, {\"line\": 29, \"text\": \"    \\\"name\\\": \\\"سامر خالد حسن\\\",\"}, {\"line\": 30, \"text\": \"    \\\"email\\\": \\\"samer@fictional.example\\\",\"}, {\"line\": 31, \"text\": \"    \\\"building_civil_id\\\": \\\"00011902\\\",\"}, {\"line\": 32, \"text\": \"    \\\"nationality\\\": \\\"الأردن\\\",\"}, {\"line\": 33, \"text\": \"    \\\"occupation\\\": \\\"مهندس\\\",\"}, {\"line\": 34, \"text\": \"    \\\"salary_kwd\\\": 900,\"}, {\"line\": 35, \"text\": \"    \\\"governorate\\\": \\\"حولي\\\",\"}, {\"line\": 36, \"text\": \"    \\\"area\\\": \\\"السالمية\\\",\"}, {\"line\": 37, \"text\": \"    \\\"block\\\": \\\"7\\\",\"}, {\"line\": 38, \"text\": \"    \\\"street\\\": \\\"12\\\",\"}, {\"line\": 39, \"text\": \"    \\\"building\\\": \\\"9\\\",\"}, {\"line\": 40, \"text\": \"    \\\"phone\\\": \\\"50009211\\\"\"}, {\"line\": 41, \"text\": \"  },\"}, {\"line\": 42, \"text\": \"  \\\"priority\\\": \\\"هذا سجل الوقائع المعتمد للحالة الخيالية؛ received_draft.pdf مسودة ناقصة/خاطئة للمقارنة وليست مصدراً رسمياً أو سجلاً صحيحاً.\\\"\"}, {\"line\": 43, \"text\": \"}\"}]}"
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
    "input_tokens": 12833,
    "output_tokens": 67,
    "total_tokens": 12900,
    "provider_total_tokens": 12900,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11232,
    "cache_write_input_tokens": 1600
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6719437879983161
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
              "file_id": "received_draft",
              "page": 1
            },
            "name": "inspect_case_pdf",
            "toolUseId": "tooluse_25zYa9cw6u0Js3bzZeoNqx",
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
        "inputTokens": 1600,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11232,
    "cacheReadInputTokens": 11232,
    "cacheWriteInputTokenCount": 1600,
    "cacheWriteInputTokens": 1600,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 12900
  },
  "metrics": {
    "latencyMs": 1087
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
            "file_id": "received_draft",
            "page": 1
          },
          "name": "inspect_case_pdf",
          "toolUseId": "tooluse_25zYa9cw6u0Js3bzZeoNqx",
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
          "toolUseId": "tooluse_25zYa9cw6u0Js3bzZeoNqx",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"sha256\": \"14ea7313ec6821a9162e1d277bcd0d60d9ba96b8ff2c28f6014be0565e3a1f27\", \"page\": 1, \"page_count\": 2, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [19.396900177001953, 0.0, 130.6699981689453, 159.41900634765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"Clear\", \"type\": \"Button\", \"value\": \"\", \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969, 24.54595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"--- اختار اسم المحافظه ---\", \"type\": \"ComboBox\", \"value\": \"حولي\", \"rect\": [153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\", \"الأحمدي\", \"الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"Button41111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [198.48899841308594, 45.9639892578125, 228.24400329589844, 76.93096923828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Button411\", \"type\": \"Button\", \"value\": \"\", \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719, 76.31298828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [164.35499572753906, 52.18798828125, 182.35499572753906, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"2\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [245.6739959716797, 52.18798828125, 263.67401123046875, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"1\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [327.572998046875, 52.10101318359375, 345.572998046875, 70.10101318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"0\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Button4111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875, 77.5479736328125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"11234\", \"type\": \"Button\", \"value\": \"\", \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125, 86.81097412109375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"EntrType\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \" للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"restype\", \"type\": \"ComboBox\", \"value\": \" 22 إلتحاق بعائل\", \"rect\": [235.56900024414062, 75.8079833984375, 313.7829895019531, 94.5169677734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20 عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"Absance\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"Dropdown1\", \"type\": \"ComboBox\", \"value\": \"تجديد\", \"rect\": [154.09300231933594, 96.8079833984375, 394.1780090332031, 115.18896484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل معلومات\"], \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [20.291000366210938, 139.41900634765625, 131.56399536132812, 298.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"Button412\", \"type\": \"Button\", \"value\": \"\", \"rect\": [262.7149963378906, 140.45001220703125, 373.9880065917969, 159.06597900390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"CID\", \"type\": \"Text\", \"value\": \"288010100113\", \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625, 181.72796630859375], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"DOB\", \"type\": \"Text\", \"value\": \"1990-02-02\", \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188, 181.71600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:19\", \"name\": \"Ref\", \"type\": \"Text\", \"value\": \"00120031\", \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219, 201.60498046875], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"Sex1\", \"type\": \"ComboBox\", \"value\": \"أنثى\", \"rect\": [285.8179931640625, 183.68701171875, 341.093994140625, 201.447998046875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"Place\", \"type\": \"Text\", \"value\": \"عمّان\", \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406, 201.46600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"Arabic name\", \"type\": \"Text\", \"value\": \"ليلى سامر حسن\", \"rect\": [133.8939971923828, 203.54498291015625, 456.50201416015625, 221.98297119140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"Full Name\", \"type\": \"Text\", \"value\": \"LAYLA SAMER HASAN\", \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625, 242.48199462890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"Pass No\", \"type\": \"Text\", \"value\": \"P0091122\", \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344, 260.85198974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"Pass Type\", \"type\": \"Text\", \"value\": \"عادي\", \"rect\": [134.07200622558594, 244.0780029296875, 284.15899658203125, 261.29296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"Issue date\", \"type\": \"Text\", \"value\": \"2024-02-01\", \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375, 281.2130126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"Exp date\", \"type\": \"Text\", \"value\": \"2024-01-31\", \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625, 281.761962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"Occupation1\", \"type\": \"Text\", \"value\": \"معلمة\", \"rect\": [134.50999450683594, 283.74700927734375, 228.76400756835938, 300.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"Relation\", \"type\": \"ComboBox\", \"value\": \"زوجة\", \"rect\": [257.0190124511719, 283.41900634765625, 363.27398681640625, 300.80096435546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت - 165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة - 136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\", \"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن - 102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\", \"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\", \"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\", \"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\", \"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج - 212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد - 221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة - 159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\", \"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد - 147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"editable_choice\": true}, {\"key\": \"1:30\", \"name\": \"Button4123\", \"type\": \"Button\", \"value\": \"\", \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125, 322.718994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"Nationality\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [415.87701416015625, 283.29998779296875, 522.197021484375, 300.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:32\", \"name\": \"CID-2\", \"type\": \"Text\", \"value\": \"290020200221\", \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062, 339.68096923828125], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"Ref-2\", \"type\": \"Text\", \"value\": \"00118820\", \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547, 339.7979736328125], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"Comp Name\", \"type\": \"Text\", \"value\": \"سامر خالد حسن\", \"rect\": [19.114200592041016, 341.9079895019531, 411.7659912109375, 357.093994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:35\", \"name\": \"Email\", \"type\": \"Text\", \"value\": \"old@fictional.example\", \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875, 375.3609924316406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"CID-building\", \"type\": \"Text\", \"value\": \"00011902\", \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938, 374.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"Nationality 1\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [413.82598876953125, 377.1999816894531, 522.14697265625, 392.93499755859375], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان - 19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:38\", \"name\": \"Occupation2\", \"type\": \"Text\", \"value\": \"مهندس\", \"rect\": [286.4729919433594, 377.072998046875, 388.3630065917969, 392.5269775390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"salary\", \"type\": \"Text\", \"value\": \"900\", \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047, 392.7779846191406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"Dropdown2\", \"type\": \"ComboBox\", \"value\": \"محافطة حولي\", \"rect\": [19.90920066833496, 377.0539855957031, 135.51800537109375, 392.5749816894531], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\", \"محافطة الأحمدي\", \"محافطة الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"Dropdown3\", \"type\": \"ComboBox\", \"value\": \"السالمية\", \"rect\": [413.54901123046875, 394.5419921875, 522.0460205078125, 410.0479736328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\", \"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\", \"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\", \"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\", \"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\", \"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\", \"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\", \"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"editable_choice\": true}, {\"key\": \"1:42\", \"name\": \"Block\", \"type\": \"Text\", \"value\": \"7\", \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375, 409.99798583984375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:43\", \"name\": \"Street\", \"type\": \"Text\", \"value\": \"12\", \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031, 409.697998046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:44\", \"name\": \"Building\", \"type\": \"Text\", \"value\": \"9\", \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203, 410.052978515625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:45\", \"name\": \"Tel\", \"type\": \"Text\", \"value\": \"50009211\", \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094, 409.7229919433594], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:46\", \"name\": \"cid-old\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:47\", \"name\": \"Text1124456\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"دوﻟﺔ اﻟﻛوﯾت\", \"rect\": [501.8800048828125, 115.58174896240234, 544.7880249023438, 131.3910369873047]}, {\"text\": \" \", \"rect\": [498.689453125, 115.58174896240234, 501.7585754394531, 131.3910369873047]}, {\"text\": \" ﻧﻣوذج\", \"rect\": [406.4530029296875, 46.187259674072266, 439.23638916015625, 65.75901794433594]}, {\"text\": \"طﻠب\", \"rect\": [414.5140075683594, 73.74397277832031, 434.197998046875, 93.25997161865234]}, {\"text\": \"وزارة اﻟداﺧﻠﯾﺔ\", \"rect\": [48.40370178222656, 106.1427230834961, 99.099365234375, 121.9520034790039]}, {\"text\": \" \", \"rect\": [45.21314239501953, 106.1427230834961, 48.28226089477539, 121.9520034790039]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﺷؤون اﻹﻗﺎﻣﺔ \", \"rect\": [20.492700576782227, 118.7417221069336, 123.8746337890625, 134.55101013183594]}, {\"text\": \"اﻟرﻗم اﻟﻣدﻧﻲ ﺗﺎرﯾﺦ اﻟﻣﯾﻼد \", \"rect\": [228.61279296875, 166.002197265625, 529.8037719726562, 181.52517700195312]}, {\"text\": \"رﻗم اﻟﻣرﺟﻊ\", \"rect\": [492.0, 186.522216796875, 528.7155151367188, 200.78494262695312]}, {\"text\": \" \", \"rect\": [489.1116027832031, 186.522216796875, 491.8804931640625, 200.78494262695312]}, {\"text\": \"اﻟﺟﻧس ﻣﻛﺎن اﻟﻣﯾﻼد \", \"rect\": [230.872802734375, 186.522216796875, 370.08172607421875, 200.78494262695312]}, {\"text\": \" اﻹﺳم اﻟﻛﺎﻣل\", \"rect\": [488.4020080566406, 207.42071533203125, 529.6318969726562, 221.30496215820312]}, {\"text\": \"Full Name\", \"rect\": [151.2010040283203, 226.61920166015625, 198.7198486328125, 240.88192749023438]}, {\"text\": \"رﻗم ﺟواز اﻟﺳﻔر \", \"rect\": [481.9128112792969, 245.08221435546875, 535.7862548828125, 259.3449401855469]}, {\"text\": \" ﻧوع اﻟﺟواز\", \"rect\": [287.8290100097656, 245.32470703125, 326.61328125, 259.2089538574219]}, {\"text\": \" ﺗﺎرﯾﺦ إﺻدار ﺟواز اﻟﺳﻔر ﺗﺎرﯾﺦ إﻧﺗﮭﺎء اﻟﺟواز\", \"rect\": [297.4169921875, 264.292724609375, 550.14990234375, 279.1449279785156]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ\", \"rect\": [534.3599853515625, 286.002197265625, 559.7947998046875, 300.2649230957031]}, {\"text\": \"  اﻟﻣﮭﻧﺔ اﻟﻌﻼﻗﺔ ﺑﺎﻟﻛﻔﯾل\", \"rect\": [231.5240020751953, 285.1527099609375, 534.2404174804688, 300.2649230957031]}, {\"text\": \"  اﻟﻌﺎﺋل- ﺑﯾﺎﻧﺎت ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [236.28700256347656, 302.0539855957031, 403.2190246582031, 327.14599609375]}, {\"text\": \" اﻟرﻗم اﻟﻣدﻧﻲ رﻗم اﻟﻣرﺟﻊ / اﻟﺷﺧﺻﯾﺔ اﻹﻋﺗﺑﺎرﯾﺔ\", \"rect\": [160.3679962158203, 325.42071533203125, 567.1264038085938, 339.5909423828125]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [432.02398681640625, 344.14068603515625, 546.0379028320312, 358.0249328613281]}, {\"text\": \" اﻹﯾﻣﯾل\", \"rect\": [535.9290161132812, 360.460693359375, 559.73388671875, 374.3449401855469]}, {\"text\": \"اﻟرﻗم اﻵﻟﻲ ﻟﻠﻌﻧوان \", \"rect\": [198.9528045654297, 360.08221435546875, 261.7254638671875, 374.3449401855469]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ \", \"rect\": [533.4727783203125, 377.60223388671875, 561.7947998046875, 391.8649597167969]}, {\"text\": \" اﻟﻣﮭﻧﺔ\", \"rect\": [388.4389953613281, 377.7257080078125, 411.1577453613281, 391.6099548339844]}, {\"text\": \"اﻟراﺗب \", \"rect\": [239.9927978515625, 377.60223388671875, 263.0440368652344, 391.8649597167969]}, {\"text\": \" اﻟﻣﺣﺎﻓظﺔ\", \"rect\": [140.16700744628906, 379.37969970703125, 171.4812469482422, 393.2639465332031]}, {\"text\": \" اﻟﻣﻧطﻘﺔ\", \"rect\": [535.7630004882812, 396.3987121582031, 562.4347534179688, 410.282958984375]}, {\"text\": \"اﻟﻣﺑﻧﻰ اﻟﮭﺎﺗف \", \"rect\": [104.51280212402344, 395.0022277832031, 209.64590454101562, 409.26495361328125]}, {\"text\": \" إﻗرار وﺗﻌﮭد\", \"rect\": [402.0570068359375, 409.6512451171875, 458.7364807128906, 429.2230224609375]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 427.6783752441406, 565.8384399414062, 442.74798583984375]}, {\"text\": \"•\", \"rect\": [560.760009765625, 456.94476318359375, 565.8384399414062, 470.4687805175781]}, {\"text\": \"•\", \"rect\": [560.760009765625, 500.58477783203125, 565.8384399414062, 514.1087646484375]}, {\"text\": \" ..................................\", \"rect\": [452.40130615234375, 610.9949340820312, 559.3884887695312, 626.0645751953125]}, {\"text\": \".................................\", \"rect\": [314.40130615234375, 610.9949340820312, 415.3793029785156, 626.0645751953125]}, {\"text\": \" \", \"rect\": [311.21075439453125, 610.9949340820312, 314.2798767089844, 626.0645751953125]}, {\"text\": \"Certificate precedents and decent health certificate prove to \", \"rect\": [39.554901123046875, 705.3475952148438, 310.1014099121094, 718.9429931640625]}, {\"text\": \"be free of precedents and improper health otherwise return \", \"rect\": [39.554901123046875, 716.871337890625, 310.1412353515625, 730.4667358398438]}, {\"text\": \"him to his country at my expense. \", \"rect\": [39.554901123046875, 728.39501953125, 191.1261749267578, 741.9904174804688]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 427.34320068359375, 25.5216007232666, 439.544189453125]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻣﺗﻧﺎزل \", \"rect\": [246.03900146484375, 635.6320190429688, 336.41326904296875, 661.4080200195312]}, {\"text\": \" اﻟرﻗم\", \"rect\": [542.280029296875, 659.9017333984375, 562.43798828125, 675.7110595703125]}, {\"text\": \"اﻟﻣدﻧﻲ \", \"rect\": [516.53271484375, 659.9017333984375, 542.2810668945312, 675.7110595703125]}, {\"text\": \" اﻟﺗوﻗﯾﻊ\", \"rect\": [142.0800018310547, 662.3016967773438, 169.55523681640625, 678.1110229492188]}, {\"text\": \"واﻟﺧﺗم \", \"rect\": [142.73269653320312, 675.021728515625, 168.54095458984375, 690.8310546875]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [426.8580017089844, 677.8412475585938, 553.235107421875, 693.2310180664062]}, {\"text\": \"..................... : ﻣوظف اﻹﺳﺗﻘﺑﺎل.............................\", \"rect\": [346.3157043457031, 716.3016967773438, 566.9111328125, 732.1110229492188]}, {\"text\": \" \", \"rect\": [343.1251525878906, 716.3016967773438, 346.19427490234375, 732.1110229492188]}, {\"text\": \".......................................................... : اﻟﺗوﻗﯾﻊ\", \"rect\": [355.67999267578125, 754.2217407226562, 567.21142578125, 770.0310668945312]}, {\"text\": \"  ...\", \"rect\": [343.3703918457031, 754.2217407226562, 355.63580322265625, 770.0310668945312]}, {\"text\": \"اﻟﺧﺗم\", \"rect\": [549.3599853515625, 792.1417236328125, 567.1156616210938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [546.3571166992188, 792.1417236328125, 549.4262084960938, 807.9510498046875]}, {\"text\": \": ...............................................................\", \"rect\": [347.16241455078125, 792.1417236328125, 546.4183959960938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [343.97186279296875, 792.1417236328125, 347.0409851074219, 807.9510498046875]}, {\"text\": \": اﻟﻣﻼﺣظﺎت \", \"rect\": [233.45269775390625, 705.3817138671875, 280.076904296875, 721.1910400390625]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻘﺎدم / اﻟﻣﻘﯾم\", \"rect\": [261.2869873046875, 139.27096557617188, 379.6640319824219, 164.36297607421875]}, {\"text\": \" \", \"rect\": [31.325000762939453, 449.9839782714844, 34.10499954223633, 463.2939758300781]}, {\"text\": \"Declaration and Undertaking\", \"rect\": [78.7300033569336, 411.5279846191406, 243.34207153320312, 428.71197509765625]}, {\"text\": \" Data declared in this application is correct and that I abide \", \"rect\": [22.375003814697266, 428.3079833984375, 290.7250061035156, 441.61798095703125]}, {\"text\": \"by the policies and provisions of the law .a\", \"rect\": [31.88201904296875, 437.9839782714844, 221.26898193359375, 451.2939758300781]}, {\"text\": \" assume full responsibility for the employee during his stay\", \"rect\": [31.152999877929688, 449.9839782714844, 292.4151306152344, 463.2939758300781]}, {\"text\": \"  \", \"rect\": [20.829999923706055, 488.56298828125, 29.388999938964844, 505.49798583984375]}, {\"text\": \" and will return him to his home country on my own\", \"rect\": [26.975000381469727, 462.1089782714844, 254.36106872558594, 475.4189758300781]}, {\"text\": \" upon expiration or termination of his residency\", \"rect\": [26.967002868652344, 474.802978515625, 236.48309326171875, 488.11297607421875]}, {\"text\": \"on the back of the entry visa form .a\", \"rect\": [30.386999130249023, 546.6139526367188, 191.08506774902344, 559.9239501953125]}, {\"text\": \" إﺳم وﺗوﻗﯾﻊ ﻣﻘدم اﻟطﻠب                     ﺧﺗم ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [330.8609924316406, 577.4392700195312, 543.0330810546875, 594.0400390625]}, {\"text\": \"• \", \"rect\": [21.547000885009766, 450.9451904296875, 28.95600128173828, 464.9209899902344]}, {\"text\": \"• •\", \"rect\": [16.628000259399414, 493.2449951171875, 26.95800018310547, 512.0999755859375]}, {\"text\": \" .................................\", \"rect\": [179.46600341796875, 611.1448364257812, 283.6350402832031, 626.2144775390625]}, {\"text\": \" .................................\", \"rect\": [44.32537841796875, 610.9351196289062, 148.49444580078125, 626.0047607421875]}, {\"text\": \"اﻟﺷﺎرع\", \"rect\": [321.3659973144531, 394.7267150878906, 343.9453125, 408.6109619140625]}, {\"text\": \"اﻟﻘطﻌﺔ \", \"rect\": [388.22698974609375, 395.91571044921875, 411.6429443359375, 409.7999572753906]}, {\"text\": \"اﻟﻣﮭﻧﺔ\", \"rect\": [232.72500610351562, 286.3826904296875, 252.68629455566406, 300.2669372558594]}, {\"text\": \" ﺳﻣﺔ\", \"rect\": [365.1940002441406, 48.26897430419922, 382.3539733886719, 62.2089729309082]}, {\"text\": \"دﺧول\", \"rect\": [366.3219909667969, 60.26897430419922, 384.00201416015625, 74.20897674560547]}, {\"text\": \"إﻗﺎﻣﺔ إذن\", \"rect\": [204.31900024414062, 48.87297821044922, 301.5299987792969, 68.99199676513672]}, {\"text\": \"ﻏﯾﺎب\", \"rect\": [204.11900329589844, 60.87297821044922, 221.0690155029297, 74.81298065185547]}, {\"text\": \" إن اﻟﺑﯾﺎﻧﺎت اﻟﻣدرﺟﺔ ﺑﮭذا اﻟطﻠب ﺻﺣﯾﺣﺔ وأﻟﺗزم ﺑﺗﻧﻔﯾذ ﻣﺎ ﺟﺎء\", \"rect\": [313.1839904785156, 426.27398681640625, 549.980224609375, 443.0019836425781]}, {\"text\": \" أﻋﯾده إﻟﻰ ﺑﻠده اﻷﺻﻠﻲ ﻋﻠﻰ ﻧﻔﻘﺗﻲ اﻟﺧﺎﺻﺔ ﻋﻧد إﻧﺗﮭﺎء / إﻧﮭﺎء\", \"rect\": [313.4020080566406, 470.4739685058594, 550.1863403320312, 487.20196533203125]}, {\"text\": \". إﻗﺎﻣﺗﮫ\", \"rect\": [514.7470092773438, 483.8739929199219, 543.7029418945312, 500.60198974609375]}, {\"text\": \"أﻧﮫ ﻏﯾر ﻣطﻠوب وﺧﺎل ﻣن اﻟﺳواﺑق وإذا ﺛﺑت ﺑﻌد دﺧوﻟﮫ ﻏﯾر \", \"rect\": [318.51300048828125, 498.27398681640625, 550.197021484375, 515.0020141601562]}, {\"text\": \" ذﻟك أو ﺛﺑت ﺑﺄﻧﮫ ﻏﯾرﻻﺋق ﺻﺣﯾﺎً, أﻟﺗزم ﺑﺈﻋﺎدﺗﮫ ﻋﻠﻰ ﻧﻔﻘﺗﻲ\", \"rect\": [327.4469909667969, 511.69000244140625, 550.1951904296875, 529.4020385742188]}, {\"text\": \".اﻟﺧﺎﺻﺔ إﻟﻰ ﺑﻠده\", \"rect\": [478.5769958496094, 527.073974609375, 543.6650390625, 543.802001953125]}, {\"text\": \"أن أﻟﺗزم ﺑﻘﺎﻧون إﻗﺎﻣﺔ اﻷﺟﺎﻧب واﻟﻠواﺋﺢ اﻟﺗﻧﻔﯾذﯾﺔ ﻟﮫ واﻟﺗﻌﻠﯾﻣﺎت \", \"rect\": [309.23797607421875, 541.4739379882812, 550.0662841796875, 558.2019653320312]}, {\"text\": \" .اﻟﺻادرة اﻟﻣﺑﯾﻧﺔ ﺧﻠف ﺳﻣﺔ اﻟدﺧول\", \"rect\": [412.4320068359375, 554.9089965820312, 550.3680419921875, 571.6370239257812]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 541.1983642578125, 565.8384399414062, 556.2680053710938]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 491.31817626953125, 25.5216007232666, 503.5191650390625]}, {\"text\": \"•To abide by the residency laws and regulations mentioned!\", \"rect\": [22.839000701904297, 535.3181762695312, 291.9189758300781, 548.93994140625]}, {\"text\": \".ﺑﺄﺣﻛﺎم اﻟﻘﺎﻧون\", \"rect\": [485.90301513671875, 440.6739807128906, 543.623046875, 457.4019775390625]}, {\"text\": \"أﺗﻌﮭد ﺑﺄﻧﮫ ﯾﻌﻣل ﻟدي وﻣﺳؤول ﻋﻧﮫ أﺛﻧﺎء ﻣدة إﻗﺎﻣﺗﮫ وأﺗﻌﮭد ﺑﺄن   expense. .a\", \"rect\": [252.65899658203125, 455.073974609375, 544.5202026367188, 475.12799072265625]}, {\"text\": \".\", \"rect\": [239.15499877929688, 475.1149597167969, 245.15499877929688, 487.29498291015625]}, {\"text\": \"I\", \"rect\": [28.145000457763672, 451.281982421875, 33.64500045776367, 462.4469909667969]}, {\"text\": \" The employee has a clean criminal record with no  violations\", \"rect\": [21.733999252319336, 491.7079772949219, 296.4061279296875, 503.8979797363281]}, {\"text\": \" against him and is in good health , I shall  return him to his\", \"rect\": [21.733997344970703, 502.5449523925781, 285.0609130859375, 514.7349243164062]}, {\"text\": \" home country at my own expense if the above is discovered\", \"rect\": [22.733997344970703, 513.3819580078125, 292.17205810546875, 525.7479858398438]}, {\"text\": \"not to be true . a a\", \"rect\": [25.389999389648438, 524.218994140625, 105.822998046875, 537.6950073242188]}, {\"text\": \"• •\", \"rect\": [560.5689697265625, 500.1983947753906, 568.7164916992188, 515.2680053710938]}, {\"text\": \"• •\", \"rect\": [559.9739990234375, 456.79437255859375, 568.1215209960938, 471.8639831542969]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 496.4383850097656, 565.83837890625, 511.50799560546875]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 454.4422302246094, 565.83837890625, 469.5118408203125]}, {\"text\": \"Signature of Applicant           Employer Seal\", \"rect\": [39.257999420166016, 578.5912475585938, 266.8807678222656, 593.9810180664062]}, {\"text\": \"X\", \"rect\": [255.83447265625, 53.74800109863281, 261.9994812011719, 64.21499633789062]}, {\"text\": \"ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ\", \"rect\": [229.916015625, 5.185760498046875, 378.736328125, 24.741296768188477]}, {\"text\": \"ﺣﻮﻟﻲ\", \"rect\": [154.8788604736328, 28.363983154296875, 177.61886596679688, 39.993980407714844]}, {\"text\": \"  --نلا رتخإ -وع ---\", \"rect\": [327.8999938964844, 75.71712493896484, 392.0736389160156, 94.58294677734375]}, {\"text\": \"22\", \"rect\": [290.0406799316406, 76.52798461914062, 302.76068115234375, 88.1579818725586]}, {\"text\": \" ﻞﺋﺎﻌﺑ قﺎﺤﺘﻟإ  --نلا رتخإ -وع ---\", \"rect\": [166.6820068359375, 75.72428894042969, 290.031982421875, 94.54364776611328]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [155.07933044433594, 97.52798461914062, 177.6093292236328, 109.1579818725586]}, {\"text\": \"288010100113\", \"rect\": [379.1363525390625, 164.07595825195312, 455.45635986328125, 175.70596313476562]}, {\"text\": \"1990-02-02\", \"rect\": [161.46676635742188, 164.07595825195312, 219.54676818847656, 175.70596313476562]}, {\"text\": \"00120031أﻧﺜﻰ\", \"rect\": [286.8037414550781, 184.40701293945312, 455.56353759765625, 196.19400024414062]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [135.05274963378906, 184.39797973632812, 157.19088745117188, 197.73696899414062]}, {\"text\": \"ﻟﻴﻠﻰ ﺳﺎﻣﺮ ﺣﺴﻦ\", \"rect\": [134.8291473388672, 204.26498413085938, 203.96914672851562, 215.89498901367188]}, {\"text\": \"LAYLA SAMER HASAN\", \"rect\": [462.012939453125, 224.85195922851562, 569.3929443359375, 236.48196411132812]}, {\"text\": \"P0091122ﻋﺎدي\", \"rect\": [135.0591583251953, 244.79299926757812, 455.52960205078125, 256.4280090332031]}, {\"text\": \"2024-02-01\", \"rect\": [397.27777099609375, 263.5389709472656, 455.3577880859375, 275.1689758300781]}, {\"text\": \"2024-01-31\", \"rect\": [224.8697509765625, 264.1759948730469, 282.94976806640625, 275.8059997558594]}, {\"text\": \"ﻣﻌﻠﻤﺔ\", \"rect\": [135.50733947753906, 284.4670104980469, 160.13734436035156, 296.0970153808594]}, {\"text\": \"زوﺟﺔ\", \"rect\": [258.0010681152344, 284.1390075683594, 279.2110900878906, 295.7690124511719]}, {\"text\": \"اﻷردن - \", \"rect\": [423.1942443847656, 284.0199890136719, 458.3042297363281, 295.6499938964844]}, {\"text\": \"6\", \"rect\": [416.87701416015625, 284.0199890136719, 423.23699951171875, 295.6499938964844]}, {\"text\": \"290020200221\", \"rect\": [445.00836181640625, 325.1399841308594, 521.328369140625, 336.7699890136719]}, {\"text\": \"00118820\", \"rect\": [83.34855651855469, 325.1470031738281, 134.2285614013672, 336.7770080566406]}, {\"text\": \"ﺳﺎﻣﺮ ﺧﺎﻟﺪ ﺣﺴﻦ\", \"rect\": [20.04178237915039, 342.62799072265625, 89.00177764892578, 354.25799560546875]}, {\"text\": \"old@ﬁctional.example\", \"rect\": [409.78173828125, 359.8539733886719, 520.9718017578125, 371.4839782714844]}, {\"text\": \"00011902\", \"rect\": [126.0115737915039, 359.7409973144531, 176.89157104492188, 371.3710021972656]}, {\"text\": \"اﻷردن - \", \"rect\": [421.1432189941406, 377.91998291015625, 456.2532043457031, 389.54998779296875]}, {\"text\": \"6ﻣﻬﻨﺪس900ﻣﺤﺎﻓﻄﺔ ﺣﻮﻟﻲ\", \"rect\": [20.87407684326172, 377.7509765625, 421.18597412109375, 389.54998779296875]}, {\"text\": \"اﻟﺴﺎﻟﻤﻴﺔ7\", \"rect\": [381.53070068359375, 395.2619934082031, 449.5406799316406, 406.9549865722656]}, {\"text\": \"12\", \"rect\": [304.5373840332031, 395.46197509765625, 317.25738525390625, 407.09197998046875]}, {\"text\": \"9\", \"rect\": [170.6306915283203, 395.57098388671875, 176.99069213867188, 407.20098876953125]}, {\"text\": \"50009211\", \"rect\": [48.16355895996094, 395.26898193359375, 99.04356384277344, 406.89898681640625]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.31341552734375, 455.52001953125, 115.88043212890625]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 47.51995849609375, 450.3599853515625, 63.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 63.5999755859375, 450.3599853515625, 79.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.4325714111328, 26.280029296875, 395.15997314453125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 26.280029296875, 395.6409912109375, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.280029296875, 455.52001953125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 26.75994873046875, 152.95999145507812, 50.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.20989990234375, 26.302978515625, 395.57501220703125, 114.417724609375]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.533203125, 456.0, 115.292236328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.04522705078125, 395.1600036621094, 74.1842041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 49.47998046875, 390.0, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 60.99993896484375, 390.0, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [366.0, 60.51995849609375, 383.6400146484375, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [274.9200134277344, 48.3736572265625, 314.6400146484375, 74.27838134765625]}, {\"kind\": \"rectangle\", \"coordinates\": [280.0799865722656, 55.239990234375, 309.47998046875, 66.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.4045867919922, 48.0416259765625, 233.85491943359375, 74.02447509765625]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 49.47998046875, 228.9600067138672, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [208.32000732421875, 49.0, 219.24000549316406, 60.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 60.99993896484375, 228.9600067138672, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [205.32000732421875, 60.51995849609375, 222.24000549316406, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.15997314453125, 152.95999145507812, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.68614196777344, 48.15997314453125, 193.7930145263672, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.1303253173828, 48.15997314453125, 233.9938201904297, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 48.15997314453125, 274.32000732421875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [273.2865905761719, 48.15997314453125, 314.63055419921875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 49.15997314453125, 315.1200256347656, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 48.15997314453125, 354.9599914550781, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 49.15997314453125, 355.44000244140625, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.15997314453125, 395.1600036621094, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 50.15997314453125, 395.6409912109375, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 50.15997314453125, 456.0, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.6563720703125, 152.95999145507812, 76.9691162109375]}, {\"kind\": \"rectangle\", \"coordinates\": [192.8000030517578, 48.370361328125, 193.27999877929688, 73.708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 48.11712646484375, 234.47999572753906, 73.22454833984375]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 48.12420654296875, 315.1200256347656, 73.24285888671875]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 48.1341552734375, 355.44000244140625, 74.76751708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1591796875, 27.0989990234375, 395.6407165527344, 74.9969482421875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.239990234375, 152.95999145507812, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.7665252685547, 74.239990234375, 193.7925567626953, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [190.6363983154297, 74.239990234375, 233.97821044921875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.239990234375, 234.47999572753906, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 74.239990234375, 274.32000732421875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.1481628417969, 74.239990234375, 314.6234436035156, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.239990234375, 315.1200256347656, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 74.239990234375, 354.9599914550781, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 73.239990234375, 355.44000244140625, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 74.239990234375, 395.1600036621094, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.239990234375, 395.6409912109375, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.883056640625, 152.95999145507812, 116.42529296875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.65367126464844, 95.44000244140625, 233.99539184570312, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.688720703125, 234.47999572753906, 95.2862548828125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 95.34393310546875, 234.47999572753906, 95.921875]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 95.44000244140625, 314.6400146484375, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.69171142578125, 315.1200256347656, 95.90899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 95.44000244140625, 395.1600036621094, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.87451171875, 395.6409912109375, 115.781494140625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 100.44000244140625, 395.6409912109375, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.6849365234375, 116.008544921875, 455.5067138671875, 116.380615234375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.563232421875, 138.0068359375, 572.038818359375, 162.03338623046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.03997802734375, 18.200000762939453, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.786148071289062, 137.4510498046875, 572.44677734375, 137.9310302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 138.03997802734375, 572.5199584960938, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.471435546875, 18.200000762939453, 222.825927734375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 137.5478515625, 133.68099975585938, 160.57562255859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0388793945312, 137.8631591796875, 572.5188598632812, 158.15673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.3270568847656, 162.721923828125, 572.1782836914062, 182.03179931640625]}, {\"kind\": \"rectangle\", \"coordinates\": [459.0773010253906, 167.4407958984375, 567.0103149414062, 180.8424072265625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 162.659912109375, 285.1199951171875, 181.11907958984375]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 166.39996337890625, 279.9599914550781, 177.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.35000610351562, 162.16094970703125, 221.2701873779297, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.15997314453125, 221.75999450683594, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [219.5208740234375, 162.16094970703125, 572.314697265625, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.15997314453125, 285.6000061035156, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.12646484375, 162.16693115234375, 571.8145751953125, 162.6468505859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.15997314453125, 572.5199584960938, 158.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 158.6400146484375, 18.200000762939453, 175.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 158.7982177734375, 133.68099975585938, 186.625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.59234619140625, 221.75999450683594, 180.664794921875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.43243408203125, 285.6000061035156, 180.66375732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 162.404296875, 457.2799987792969, 182.60546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.806640625, 572.5199584960938, 187.206787109375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 182.17822265625, 572.1722412109375, 206.8955078125]}, {\"kind\": \"rectangle\", \"coordinates\": [461.6903076171875, 187.91998291015625, 567.0160522460938, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [342.3599853515625, 183.15374755859375, 377.27996826171875, 202.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [347.3999938964844, 187.91998291015625, 372.1199951171875, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 181.1402587890625, 285.1199951171875, 202.35174560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 187.91998291015625, 279.9599914550781, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.45849609375, 182.6802978515625, 221.26895141601562, 183.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.678955078125, 221.75999450683594, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 182.678955078125, 285.1199951171875, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 180.678955078125, 285.6000061035156, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 182.678955078125, 341.760009765625, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.678955078125, 342.2409973144531, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 182.678955078125, 377.2799987792969, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.6751708984375, 377.760009765625, 183.15625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.78460693359375, 182.678955078125, 455.8109130859375, 183.15997314453125]}], \"ruling_count\": 417, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 43135,
    "output_tokens": 90,
    "total_tokens": 43225,
    "provider_total_tokens": 43225,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12832,
    "cache_write_input_tokens": 30302
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.362013988000399
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الصفحة الثانية من المسودة:"
        },
        {
          "toolUse": {
            "input": {
              "file_id": "received_draft",
              "page": 2
            },
            "name": "inspect_case_pdf",
            "toolUseId": "tooluse_DnrkmFjK0w64XtObN4H8P3",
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
        "inputTokens": 30302,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12832,
    "cacheReadInputTokens": 12832,
    "cacheWriteInputTokenCount": 30302,
    "cacheWriteInputTokens": 30302,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 43225
  },
  "metrics": {
    "latencyMs": 1756
  }
}
```

### Model text, verbatim

الآن أفحص الصفحة الثانية من المسودة:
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
        "text": "الآن أفحص الصفحة الثانية من المسودة:"
      },
      {
        "toolUse": {
          "input": {
            "file_id": "received_draft",
            "page": 2
          },
          "name": "inspect_case_pdf",
          "toolUseId": "tooluse_DnrkmFjK0w64XtObN4H8P3",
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
          "toolUseId": "tooluse_DnrkmFjK0w64XtObN4H8P3",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"sha256\": \"14ea7313ec6821a9162e1d277bcd0d60d9ba96b8ff2c28f6014be0565e3a1f27\", \"page\": 2, \"page_count\": 2, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"2:1\", \"name\": \"fill_4_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.89801025390625, 83.59600830078125, 539.9089965820312, 109.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:2\", \"name\": \"sex2\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [286.87298583984375, 83.73797607421875, 327.74798583984375, 110.00799560546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:3\", \"name\": \"fill_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.78500366210938, 83.59600830078125, 284.7449951171875, 109.843994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:4\", \"name\": \"fill_1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 83.59600830078125, 224.83299255371094, 110.2249755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:5\", \"name\": \"fill_8_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.02899169921875, 112.26495361328125, 539.7130126953125, 138.5999755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:6\", \"name\": \"sexx3\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 112.50299072265625, 327.92999267578125, 138.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:7\", \"name\": \"fill_6_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [227.3090057373047, 111.9599609375, 283.9599914550781, 138.86199951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:8\", \"name\": \"fill_9_9\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.2209930419922, 112.2879638671875, 224.4720001220703, 138.40399169921875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:9\", \"name\": \"fill_12_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.0870056152344, 140.72698974609375, 539.77099609375, 166.93096923828125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:10\", \"name\": \"sexx4\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [286.5090026855469, 140.64801025390625, 327.385009765625, 166.9169921875], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:11\", \"name\": \"fill_10_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.78500366210938, 140.15997314453125, 284.7449951171875, 167.06201171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:12\", \"name\": \"fill_9_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 140.81500244140625, 224.70199584960938, 166.93096923828125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:13\", \"name\": \"fill_16_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.14599609375, 168.75299072265625, 539.8289794921875, 195.08697509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:14\", \"name\": \"sexx5\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.5270080566406, 168.501953125, 328.40301513671875, 194.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:15\", \"name\": \"fill_14_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.72000122070312, 169.01495361328125, 284.67999267578125, 195.261962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:16\", \"name\": \"fill_13_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 169.01495361328125, 224.83299255371094, 195.261962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:17\", \"name\": \"fill_20_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.2040100097656, 196.9530029296875, 539.8870239257812, 223.2869873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:18\", \"name\": \"sexx6\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 196.50299072265625, 327.92999267578125, 222.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:19\", \"name\": \"fill_18_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 196.55999755859375, 284.7449951171875, 223.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:20\", \"name\": \"fill_17_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 197.2149658203125, 224.70199584960938, 223.33099365234375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:21\", \"name\": \"fill_24_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.60699462890625, 225.32000732421875, 539.9450073242188, 251.48699951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:22\", \"name\": \"sexx7\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 224.50299072265625, 327.92999267578125, 250.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:23\", \"name\": \"fill_22_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.06500244140625, 224.760009765625, 284.67999267578125, 251.6619873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:24\", \"name\": \"fill_21_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 225.41497802734375, 224.83299255371094, 251.6619873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:25\", \"name\": \"fill_28_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.6650085449219, 253.26495361328125, 540.0040283203125, 279.5999755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:26\", \"name\": \"sexx8\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 253.50299072265625, 327.92999267578125, 279.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:27\", \"name\": \"fill_26_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 252.9599609375, 284.7449951171875, 279.86199951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:28\", \"name\": \"fill_25_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.32000732421875, 253.614990234375, 224.83299255371094, 279.73095703125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:29\", \"name\": \"fill_32_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.7820129394531, 281.6839599609375, 540.1199951171875, 307.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:30\", \"name\": \"sexx9\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 281.50299072265625, 327.92999267578125, 307.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:31\", \"name\": \"fill_30_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.08700561523438, 281.15997314453125, 284.7019958496094, 308.06201171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:32\", \"name\": \"fill_29_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 281.15997314453125, 224.83299255371094, 307.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:33\", \"name\": \"fill_36_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.8399963378906, 309.88397216796875, 540.177978515625, 336.08697509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:34\", \"name\": \"sexx10\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 309.50299072265625, 327.92999267578125, 335.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:35\", \"name\": \"fill_34_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 309.3599853515625, 284.7449951171875, 336.2619934082031], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:36\", \"name\": \"fill_33_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 309.3599853515625, 224.83299255371094, 335.9999694824219], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:37\", \"name\": \"fill_40\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.7239990234375, 337.8219909667969, 540.06201171875, 364.1559753417969], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:38\", \"name\": \"sexx11\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.01800537109375, 336.8659973144531, 327.89300537109375, 363.135986328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:39\", \"name\": \"fill_38\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.1959991455078, 337.55999755859375, 284.8110046386719, 364.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:40\", \"name\": \"fill_37\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 337.55999755859375, 224.83299255371094, 364.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \" ﺑﯾﺎﻧﺎت اﻟﻣراﻓﻘﯾن\", \"rect\": [270.5830078125, 33.051273345947266, 347.00274658203125, 52.6230354309082]}, {\"text\": \"اﻟﺟﻧس     ﺻﻠﺔ اﻟﻘراﺑﺔ     ﺗﺎرﯾﺦ اﻟﻣﯾﻼد  اﻹﺳم م\", \"rect\": [174.9040069580078, 62.628562927246094, 559.9573974609375, 80.2890396118164]}, {\"text\": \" 1\", \"rect\": [551.71240234375, 90.12521362304688, 561.037841796875, 105.19480895996094]}, {\"text\": \" 2\", \"rect\": [551.71240234375, 119.32516479492188, 561.037841796875, 134.39476013183594]}, {\"text\": \" 3\", \"rect\": [551.71240234375, 147.52517700195312, 561.037841796875, 162.5947723388672]}, {\"text\": \" 4\", \"rect\": [551.71240234375, 176.72518920898438, 561.037841796875, 191.79478454589844]}, {\"text\": \" 5\", \"rect\": [551.71240234375, 203.92520141601562, 561.037841796875, 218.9947967529297]}, {\"text\": \" 6\", \"rect\": [551.71240234375, 232.12521362304688, 561.037841796875, 247.19480895996094]}, {\"text\": \" 7\", \"rect\": [551.71240234375, 261.3251647949219, 561.037841796875, 276.394775390625]}, {\"text\": \" 8\", \"rect\": [551.71240234375, 289.5251770019531, 561.037841796875, 304.59478759765625]}, {\"text\": \" 9\", \"rect\": [551.71240234375, 316.7251892089844, 561.037841796875, 331.7947998046875]}, {\"text\": \" 10\", \"rect\": [548.71240234375, 345.0451965332031, 564.1573486328125, 360.11480712890625]}, {\"text\": \" ﻟﻺﺳﺗﻌﻣﺎل اﻟرﺳﻣﻲ\", \"rect\": [262.44000244140625, 371.78326416015625, 348.87115478515625, 391.35504150390625]}, {\"text\": \" ﻣوظف اﻟﺗدﻗﯾﻖ ﻣوظف / ﺧدﻣﺔ اﻟﻣواطن / ﺧدﻣﺔ اﻟﻣراﺟﻌﯾن\", \"rect\": [222.45899963378906, 401.19097900390625, 568.95947265625, 418.91876220703125]}, {\"text\": \" رﻗم اﻟﺗﺄﺷﯾرة\", \"rect\": [516.8200073242188, 593.4710083007812, 568.0, 610.1990356445312]}, {\"text\": \" اﻹﺳﺗﻌﻣﺎل اﻟرﺳﻣﻲ ﻣوظف اﻹرﺷﯾف\", \"rect\": [210.38099670410156, 613.510986328125, 569.387939453125, 630.635009765625]}, {\"text\": \" ﻣﻼﺣظﺎت\", \"rect\": [128.51600646972656, 64.63023376464844, 163.435546875, 80.0199966430664]}, {\"text\": \":\", \"rect\": [122.84011840820312, 64.63023376464844, 126.51644134521484, 80.0199966430664]}, {\"text\": \"ﻣﺴﻮدة ﺗﺪرﻳﺒﻴﺔ ﺑﺒﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ\", \"rect\": [248.28048706054688, 3.7760009765625, 341.5924987792969, 13.080000877380371]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.5619812011719, 88.16098022460938, 325.7439880371094, 105.58499145507812]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 116.92498779296875, 325.9259948730469, 134.34896850585938]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.1990051269531, 145.07000732421875, 325.3810119628906, 162.49400329589844]}, {\"text\": \" -تخإ ر -\", \"rect\": [300.2170104980469, 172.92495727539062, 326.3990173339844, 190.34896850585938]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 200.92498779296875, 325.9259948730469, 218.34898376464844]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 228.92498779296875, 325.9259948730469, 246.34898376464844]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 257.92498779296875, 325.9259948730469, 275.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 285.92498779296875, 325.9259948730469, 303.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 313.92498779296875, 325.9259948730469, 331.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7070007324219, 341.28900146484375, 325.8890075683594, 358.7130126953125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 27.2467041015625, 169.09971618652344, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [20.899721145629883, 29.646728515625, 166.69972229003906, 42.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 27.2467041015625, 351.37969970703125, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.37969970703125, 27.2467041015625, 571.939697265625, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [357.13970947265625, 29.646728515625, 569.8997192382812, 42.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 26.7667236328125, 15.379720687866211, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 26.7667236328125, 15.379720687866211, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 26.7667236328125, 169.09971618652344, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 27.2467041015625, 169.58071899414062, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [161.54052734375, 26.7667236328125, 572.1522216796875, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 34.2467041015625, 571.9397583007812, 36.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 26.7667236328125, 572.4207763671875, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 26.7667236328125, 572.4207763671875, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 29.646728515625, 15.379720687866211, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 29.646728515625, 572.4207763671875, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 58.20672607421875, 15.379720687866211, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 58.20672607421875, 168.8607177734375, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 58.68670654296875, 169.3397216796875, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 58.20672607421875, 169.3397216796875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 58.20672607421875, 169.81971740722656, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.81971740722656, 58.20672607421875, 225.2597198486328, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 58.68670654296875, 225.74072265625, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 58.20672607421875, 225.74072265625, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 58.20672607421875, 285.49969482421875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 58.68670654296875, 285.979736328125, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 58.20672607421875, 285.979736328125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 58.20672607421875, 328.459716796875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 58.68670654296875, 328.93975830078125, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 58.20672607421875, 328.93975830078125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [18.39093017578125, 58.20672607421875, 540.419189453125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [528.9993896484375, 58.20672607421875, 571.839599609375, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 58.20672607421875, 572.4207763671875, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 61.0867919921875, 15.379720687866211, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 61.0867919921875, 169.3397216796875, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 61.0867919921875, 225.74072265625, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 61.0867919921875, 285.979736328125, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 61.0867919921875, 328.93975830078125, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 58.51055908203125, 541.3397216796875, 82.7774658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 61.0867919921875, 572.4207763671875, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 82.80670166015625, 15.379720687866211, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 82.80670166015625, 169.3397216796875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 82.80572509765625, 225.2597198486328, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 82.80670166015625, 225.74072265625, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 82.80572509765625, 285.49969482421875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 82.80670166015625, 285.979736328125, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 82.80572509765625, 328.459716796875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 82.80670166015625, 328.93975830078125, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 82.80572509765625, 351.3807373046875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 82.80572509765625, 540.8597412109375, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 82.80670166015625, 541.3397216796875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 82.80572509765625, 571.939697265625, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 82.80670166015625, 572.4207763671875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 85.68572998046875, 15.379720687866211, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 85.68572998046875, 169.3397216796875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 85.68572998046875, 225.74072265625, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 85.68572998046875, 285.979736328125, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 85.68572998046875, 328.93975830078125, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 85.68572998046875, 541.3397216796875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 85.68572998046875, 572.4207763671875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 111.0067138671875, 15.379720687866211, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 111.0067138671875, 169.3397216796875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 111.00677490234375, 225.2597198486328, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 111.0067138671875, 225.74072265625, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 111.00677490234375, 285.49969482421875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 111.0067138671875, 285.979736328125, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 111.00677490234375, 328.459716796875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 111.0067138671875, 328.93975830078125, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 111.00677490234375, 351.3807373046875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.37969970703125, 111.00677490234375, 351.8597412109375, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 111.00677490234375, 540.8597412109375, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 111.0067138671875, 541.3397216796875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 111.00677490234375, 571.939697265625, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 111.0067138671875, 572.4207763671875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 113.88671875, 15.379720687866211, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 113.88671875, 169.3397216796875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 113.88671875, 225.74072265625, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 113.88671875, 285.979736328125, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 113.88671875, 328.93975830078125, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 113.88671875, 541.3397216796875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 113.88671875, 572.4207763671875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 139.20672607421875, 15.379720687866211, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 139.20672607421875, 169.3397216796875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 139.20672607421875, 225.2597198486328, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 139.20672607421875, 225.74072265625, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 139.20672607421875, 285.49969482421875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 139.20672607421875, 285.979736328125, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 139.20672607421875, 328.459716796875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 139.20672607421875, 328.93975830078125, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 139.20672607421875, 351.3807373046875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 139.20672607421875, 540.8597412109375, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 139.20672607421875, 541.3397216796875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 139.20672607421875, 571.939697265625, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 139.20672607421875, 572.4207763671875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 142.08673095703125, 15.379720687866211, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 142.08673095703125, 169.3397216796875, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 142.08673095703125, 225.74072265625, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 142.08673095703125, 285.979736328125, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 142.08673095703125, 328.93975830078125, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 142.08673095703125, 541.3397216796875, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 142.08673095703125, 572.4207763671875, 167.40673828125]}], \"ruling_count\": 365, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 54878,
    "output_tokens": 60,
    "total_tokens": 54938,
    "provider_total_tokens": 54938,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43134,
    "cache_write_input_tokens": 11743
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2787016869988292
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص النموذج الرسمي الأصلي من المستندات المتاحة:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_viSaMTreGjYlkvr7sydB3w",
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
        "inputTokens": 11743,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43134,
    "cacheReadInputTokens": 43134,
    "cacheWriteInputTokenCount": 11743,
    "cacheWriteInputTokens": 11743,
    "inputTokens": 1,
    "outputTokens": 60,
    "serverToolUsage": {},
    "totalTokens": 54938
  },
  "metrics": {
    "latencyMs": 1561
  }
}
```

### Model text, verbatim

الآن أفحص النموذج الرسمي الأصلي من المستندات المتاحة:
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
        "text": "الآن أفحص النموذج الرسمي الأصلي من المستندات المتاحة:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_viSaMTreGjYlkvr7sydB3w",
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
          "toolUseId": "tooluse_viSaMTreGjYlkvr7sydB3w",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "KW-RESIDENCE-FORM",
                    "title": "نموذج طلب شؤون الإقامة",
                    "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:03:52.807543+00:00",
                    "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 2,
                    "page_line_counts": [
                      52,
                      16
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 55133,
    "output_tokens": 85,
    "total_tokens": 55218,
    "provider_total_tokens": 55218,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54877,
    "cache_write_input_tokens": 255
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7899912239990954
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
              "identifier": "KW-RESIDENCE-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_fDP680mWBQc6RSEuEFx7oR",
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
        "inputTokens": 255,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54877,
    "cacheReadInputTokens": 54877,
    "cacheWriteInputTokenCount": 255,
    "cacheWriteInputTokens": 255,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 55218
  },
  "metrics": {
    "latencyMs": 1194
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
            "location": "source",
            "identifier": "KW-RESIDENCE-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_fDP680mWBQc6RSEuEFx7oR",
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
          "toolUseId": "tooluse_fDP680mWBQc6RSEuEFx7oR",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 1,
                "content": "{\"page_count\": 2, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [19.396900177001953, 0.0, 130.6699981689453, 159.41900634765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"Clear\", \"type\": \"Button\", \"value\": \"\", \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969, 24.54595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"--- اختار اسم المحافظه ---\", \"type\": \"ComboBox\", \"value\": \"--- إختر اسم المحافظه ---\", \"rect\": [153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\", \"الأحمدي\", \"الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"Button41111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [198.48899841308594, 45.9639892578125, 228.24400329589844, 76.93096923828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Button411\", \"type\": \"Button\", \"value\": \"\", \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719, 76.31298828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [164.35499572753906, 52.18798828125, 182.35499572753906, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"2\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [245.6739959716797, 52.18798828125, 263.67401123046875, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"1\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [327.572998046875, 52.10101318359375, 345.572998046875, 70.10101318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"0\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Button4111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875, 77.5479736328125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"11234\", \"type\": \"Button\", \"value\": \"\", \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125, 86.81097412109375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"EntrType\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \" للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"restype\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [235.56900024414062, 75.8079833984375, 313.7829895019531, 94.5169677734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20 عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"Absance\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"Dropdown1\", \"type\": \"ComboBox\", \"value\": \"  --- إختر نوع الإجراء ---\", \"rect\": [154.09300231933594, 96.8079833984375, 394.1780090332031, 115.18896484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل معلومات\"], \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [20.291000366210938, 139.41900634765625, 131.56399536132812, 298.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"Button412\", \"type\": \"Button\", \"value\": \"\", \"rect\": [262.7149963378906, 140.45001220703125, 373.9880065917969, 159.06597900390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"CID\", \"type\": \"Text\", \"value\": \"\", \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625, 181.72796630859375], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"DOB\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188, 181.71600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:19\", \"name\": \"Ref\", \"type\": \"Text\", \"value\": \"\", \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219, 201.60498046875], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"Sex1\", \"type\": \"ComboBox\", \"value\": \"--- إختر ---\", \"rect\": [285.8179931640625, 183.68701171875, 341.093994140625, 201.447998046875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"Place\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406, 201.46600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"Arabic name\", \"type\": \"Text\", \"value\": \"\", \"rect\": [133.8939971923828, 203.54498291015625, 456.50201416015625, 221.98297119140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"Full Name\", \"type\": \"Text\", \"value\": \"\", \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625, 242.48199462890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"Pass No\", \"type\": \"Text\", \"value\": \"\", \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344, 260.85198974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"Pass Type\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.07200622558594, 244.0780029296875, 284.15899658203125, 261.29296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"Issue date\", \"type\": \"Text\", \"value\": \"\", \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375, 281.2130126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"Exp date\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625, 281.761962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"Occupation1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.50999450683594, 283.74700927734375, 228.76400756835938, 300.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"Relation\", \"type\": \"ComboBox\", \"value\": \"--- إختر/ أدخل العلاقة ---\", \"rect\": [257.0190124511719, 283.41900634765625, 363.27398681640625, 300.80096435546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت - 165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة - 136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\", \"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن - 102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\", \"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\", \"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\", \"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\", \"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج - 212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد - 221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة - 159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\", \"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد - 147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"editable_choice\": true}, {\"key\": \"1:30\", \"name\": \"Button4123\", \"type\": \"Button\", \"value\": \"\", \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125, 322.718994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"Nationality\", \"type\": \"ComboBox\", \"value\": \" --- إختر/ أدخل الجنسية ---\", \"rect\": [415.87701416015625, 283.29998779296875, 522.197021484375, 300.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:32\", \"name\": \"CID-2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062, 339.68096923828125], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"Ref-2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547, 339.7979736328125], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"Comp Name\", \"type\": \"Text\", \"value\": \"\", \"rect\": [19.114200592041016, 341.9079895019531, 411.7659912109375, 357.093994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:35\", \"name\": \"Email\", \"type\": \"Text\", \"value\": \"\", \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875, 375.3609924316406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"CID-building\", \"type\": \"Text\", \"value\": \"\", \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938, 374.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"Nationality 1\", \"type\": \"ComboBox\", \"value\": \" --- إختر/ أدخل الجنسية ---\", \"rect\": [413.82598876953125, 377.1999816894531, 522.14697265625, 392.93499755859375], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان - 19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:38\", \"name\": \"Occupation2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [286.4729919433594, 377.072998046875, 388.3630065917969, 392.5269775390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"salary\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047, 392.7779846191406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"Dropdown2\", \"type\": \"ComboBox\", \"value\": \" --- إختر المحافظة ---\", \"rect\": [19.90920066833496, 377.0539855957031, 135.51800537109375, 392.5749816894531], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\", \"محافطة الأحمدي\", \"محافطة الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"Dropdown3\", \"type\": \"ComboBox\", \"value\": \"--- إختر / أدخل المنطقة ---\", \"rect\": [413.54901123046875, 394.5419921875, 522.0460205078125, 410.0479736328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\", \"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\", \"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\", \"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\", \"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\", \"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\", \"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\", \"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"editable_choice\": true}, {\"key\": \"1:42\", \"name\": \"Block\", \"type\": \"Text\", \"value\": \"\", \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375, 409.99798583984375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:43\", \"name\": \"Street\", \"type\": \"Text\", \"value\": \"\", \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031, 409.697998046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:44\", \"name\": \"Building\", \"type\": \"Text\", \"value\": \"\", \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203, 410.052978515625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:45\", \"name\": \"Tel\", \"type\": \"Text\", \"value\": \"\", \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094, 409.7229919433594], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:46\", \"name\": \"cid-old\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:47\", \"name\": \"Text1124456\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"دوﻟﺔ اﻟﻛوﯾت\", \"rect\": [501.8800048828125, 115.58174896240234, 544.7880249023438, 131.3910369873047]}, {\"text\": \" \", \"rect\": [498.689453125, 115.58174896240234, 501.7585754394531, 131.3910369873047]}, {\"text\": \" ﻧﻣوذج\", \"rect\": [406.4530029296875, 46.187259674072266, 439.23638916015625, 65.75901794433594]}, {\"text\": \"طﻠب\", \"rect\": [414.5140075683594, 73.74397277832031, 434.197998046875, 93.25997161865234]}, {\"text\": \"وزارة اﻟداﺧﻠﯾﺔ\", \"rect\": [48.40370178222656, 106.1427230834961, 99.099365234375, 121.9520034790039]}, {\"text\": \" \", \"rect\": [45.21314239501953, 106.1427230834961, 48.28226089477539, 121.9520034790039]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﺷؤون اﻹﻗﺎﻣﺔ \", \"rect\": [20.492700576782227, 118.7417221069336, 123.8746337890625, 134.55101013183594]}, {\"text\": \"اﻟرﻗم اﻟﻣدﻧﻲ ﺗﺎرﯾﺦ اﻟﻣﯾﻼد \", \"rect\": [228.61279296875, 166.002197265625, 529.8037719726562, 181.52517700195312]}, {\"text\": \"رﻗم اﻟﻣرﺟﻊ\", \"rect\": [492.0, 186.522216796875, 528.7155151367188, 200.78494262695312]}, {\"text\": \" \", \"rect\": [489.1116027832031, 186.522216796875, 491.8804931640625, 200.78494262695312]}, {\"text\": \"اﻟﺟﻧس ﻣﻛﺎن اﻟﻣﯾﻼد \", \"rect\": [230.872802734375, 186.522216796875, 370.08172607421875, 200.78494262695312]}, {\"text\": \" اﻹﺳم اﻟﻛﺎﻣل\", \"rect\": [488.4020080566406, 207.42071533203125, 529.6318969726562, 221.30496215820312]}, {\"text\": \"Full Name\", \"rect\": [151.2010040283203, 226.61920166015625, 198.7198486328125, 240.88192749023438]}, {\"text\": \"رﻗم ﺟواز اﻟﺳﻔر \", \"rect\": [481.9128112792969, 245.08221435546875, 535.7862548828125, 259.3449401855469]}, {\"text\": \" ﻧوع اﻟﺟواز\", \"rect\": [287.8290100097656, 245.32470703125, 326.61328125, 259.2089538574219]}, {\"text\": \" ﺗﺎرﯾﺦ إﺻدار ﺟواز اﻟﺳﻔر ﺗﺎرﯾﺦ إﻧﺗﮭﺎء اﻟﺟواز\", \"rect\": [297.4169921875, 264.292724609375, 550.14990234375, 279.1449279785156]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ\", \"rect\": [534.3599853515625, 286.002197265625, 559.7947998046875, 300.2649230957031]}, {\"text\": \"  اﻟﻣﮭﻧﺔ اﻟﻌﻼﻗﺔ ﺑﺎﻟﻛﻔﯾل\", \"rect\": [231.5240020751953, 285.1527099609375, 534.2404174804688, 300.2649230957031]}, {\"text\": \"  اﻟﻌﺎﺋل- ﺑﯾﺎﻧﺎت ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [236.28700256347656, 302.0539855957031, 403.2190246582031, 327.14599609375]}, {\"text\": \" اﻟرﻗم اﻟﻣدﻧﻲ رﻗم اﻟﻣرﺟﻊ / اﻟﺷﺧﺻﯾﺔ اﻹﻋﺗﺑﺎرﯾﺔ\", \"rect\": [160.3679962158203, 325.42071533203125, 567.1264038085938, 339.5909423828125]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [432.02398681640625, 344.14068603515625, 546.0379028320312, 358.0249328613281]}, {\"text\": \" اﻹﯾﻣﯾل\", \"rect\": [535.9290161132812, 360.460693359375, 559.73388671875, 374.3449401855469]}, {\"text\": \"اﻟرﻗم اﻵﻟﻲ ﻟﻠﻌﻧوان \", \"rect\": [198.9528045654297, 360.08221435546875, 261.7254638671875, 374.3449401855469]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ \", \"rect\": [533.4727783203125, 377.60223388671875, 561.7947998046875, 391.8649597167969]}, {\"text\": \" اﻟﻣﮭﻧﺔ\", \"rect\": [388.4389953613281, 377.7257080078125, 411.1577453613281, 391.6099548339844]}, {\"text\": \"اﻟراﺗب \", \"rect\": [239.9927978515625, 377.60223388671875, 263.0440368652344, 391.8649597167969]}, {\"text\": \" اﻟﻣﺣﺎﻓظﺔ\", \"rect\": [140.16700744628906, 379.37969970703125, 171.4812469482422, 393.2639465332031]}, {\"text\": \" اﻟﻣﻧطﻘﺔ\", \"rect\": [535.7630004882812, 396.3987121582031, 562.4347534179688, 410.282958984375]}, {\"text\": \"اﻟﻣﺑﻧﻰ اﻟﮭﺎﺗف \", \"rect\": [104.51280212402344, 395.0022277832031, 209.64590454101562, 409.26495361328125]}, {\"text\": \" إﻗرار وﺗﻌﮭد\", \"rect\": [402.0570068359375, 409.6512451171875, 458.7364807128906, 429.2230224609375]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 427.6783752441406, 565.8384399414062, 442.74798583984375]}, {\"text\": \"•\", \"rect\": [560.760009765625, 456.94476318359375, 565.8384399414062, 470.4687805175781]}, {\"text\": \"•\", \"rect\": [560.760009765625, 500.58477783203125, 565.8384399414062, 514.1087646484375]}, {\"text\": \" ..................................\", \"rect\": [452.40130615234375, 610.9949340820312, 559.3884887695312, 626.0645751953125]}, {\"text\": \".................................\", \"rect\": [314.40130615234375, 610.9949340820312, 415.3793029785156, 626.0645751953125]}, {\"text\": \" \", \"rect\": [311.21075439453125, 610.9949340820312, 314.2798767089844, 626.0645751953125]}, {\"text\": \"Certificate precedents and decent health certificate prove to \", \"rect\": [39.554901123046875, 705.3475952148438, 310.1014099121094, 718.9429931640625]}, {\"text\": \"be free of precedents and improper health otherwise return \", \"rect\": [39.554901123046875, 716.871337890625, 310.1412353515625, 730.4667358398438]}, {\"text\": \"him to his country at my expense. \", \"rect\": [39.554901123046875, 728.39501953125, 191.1261749267578, 741.9904174804688]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 427.34320068359375, 25.5216007232666, 439.544189453125]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻣﺗﻧﺎزل \", \"rect\": [246.03900146484375, 635.6320190429688, 336.41326904296875, 661.4080200195312]}, {\"text\": \" اﻟرﻗم\", \"rect\": [542.280029296875, 659.9017333984375, 562.43798828125, 675.7110595703125]}, {\"text\": \"اﻟﻣدﻧﻲ \", \"rect\": [516.53271484375, 659.9017333984375, 542.2810668945312, 675.7110595703125]}, {\"text\": \" اﻟﺗوﻗﯾﻊ\", \"rect\": [142.0800018310547, 662.3016967773438, 169.55523681640625, 678.1110229492188]}, {\"text\": \"واﻟﺧﺗم \", \"rect\": [142.73269653320312, 675.021728515625, 168.54095458984375, 690.8310546875]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [426.8580017089844, 677.8412475585938, 553.235107421875, 693.2310180664062]}, {\"text\": \"..................... : ﻣوظف اﻹﺳﺗﻘﺑﺎل.............................\", \"rect\": [346.3157043457031, 716.3016967773438, 566.9111328125, 732.1110229492188]}, {\"text\": \" \", \"rect\": [343.1251525878906, 716.3016967773438, 346.19427490234375, 732.1110229492188]}, {\"text\": \".......................................................... : اﻟﺗوﻗﯾﻊ\", \"rect\": [355.67999267578125, 754.2217407226562, 567.21142578125, 770.0310668945312]}, {\"text\": \"  ...\", \"rect\": [343.3703918457031, 754.2217407226562, 355.63580322265625, 770.0310668945312]}, {\"text\": \"اﻟﺧﺗم\", \"rect\": [549.3599853515625, 792.1417236328125, 567.1156616210938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [546.3571166992188, 792.1417236328125, 549.4262084960938, 807.9510498046875]}, {\"text\": \": ...............................................................\", \"rect\": [347.16241455078125, 792.1417236328125, 546.4183959960938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [343.97186279296875, 792.1417236328125, 347.0409851074219, 807.9510498046875]}, {\"text\": \": اﻟﻣﻼﺣظﺎت \", \"rect\": [233.45269775390625, 705.3817138671875, 280.076904296875, 721.1910400390625]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻘﺎدم / اﻟﻣﻘﯾم\", \"rect\": [261.2869873046875, 139.27096557617188, 379.6640319824219, 164.36297607421875]}, {\"text\": \" \", \"rect\": [31.325000762939453, 449.9839782714844, 34.10499954223633, 463.2939758300781]}, {\"text\": \"Declaration and Undertaking\", \"rect\": [78.7300033569336, 411.5279846191406, 243.34207153320312, 428.71197509765625]}, {\"text\": \" Data declared in this application is correct and that I abide \", \"rect\": [22.375003814697266, 428.3079833984375, 290.7250061035156, 441.61798095703125]}, {\"text\": \"by the policies and provisions of the law .a\", \"rect\": [31.88201904296875, 437.9839782714844, 221.26898193359375, 451.2939758300781]}, {\"text\": \" assume full responsibility for the employee during his stay\", \"rect\": [31.152999877929688, 449.9839782714844, 292.4151306152344, 463.2939758300781]}, {\"text\": \"  \", \"rect\": [20.829999923706055, 488.56298828125, 29.388999938964844, 505.49798583984375]}, {\"text\": \" and will return him to his home country on my own\", \"rect\": [26.975000381469727, 462.1089782714844, 254.36106872558594, 475.4189758300781]}, {\"text\": \" upon expiration or termination of his residency\", \"rect\": [26.967002868652344, 474.802978515625, 236.48309326171875, 488.11297607421875]}, {\"text\": \"on the back of the entry visa form .a\", \"rect\": [30.386999130249023, 546.6139526367188, 191.08506774902344, 559.9239501953125]}, {\"text\": \" إﺳم وﺗوﻗﯾﻊ ﻣﻘدم اﻟطﻠب                     ﺧﺗم ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [330.8609924316406, 577.4392700195312, 543.0330810546875, 594.0400390625]}, {\"text\": \"• \", \"rect\": [21.547000885009766, 450.9451904296875, 28.95600128173828, 464.9209899902344]}, {\"text\": \"• •\", \"rect\": [16.628000259399414, 493.2449951171875, 26.95800018310547, 512.0999755859375]}, {\"text\": \" .................................\", \"rect\": [179.46600341796875, 611.1448364257812, 283.6350402832031, 626.2144775390625]}, {\"text\": \" .................................\", \"rect\": [44.32537841796875, 610.9351196289062, 148.49444580078125, 626.0047607421875]}, {\"text\": \"اﻟﺷﺎرع\", \"rect\": [321.3659973144531, 394.7267150878906, 343.9453125, 408.6109619140625]}, {\"text\": \"اﻟﻘطﻌﺔ \", \"rect\": [388.22698974609375, 395.91571044921875, 411.6429443359375, 409.7999572753906]}, {\"text\": \"اﻟﻣﮭﻧﺔ\", \"rect\": [232.72500610351562, 286.3826904296875, 252.68629455566406, 300.2669372558594]}, {\"text\": \" ﺳﻣﺔ\", \"rect\": [365.1940002441406, 48.26897430419922, 382.3539733886719, 62.2089729309082]}, {\"text\": \"دﺧول\", \"rect\": [366.3219909667969, 60.26897430419922, 384.00201416015625, 74.20897674560547]}, {\"text\": \"إﻗﺎﻣﺔ إذن\", \"rect\": [204.31900024414062, 48.87297821044922, 301.5299987792969, 68.99199676513672]}, {\"text\": \"ﻏﯾﺎب\", \"rect\": [204.11900329589844, 60.87297821044922, 221.0690155029297, 74.81298065185547]}, {\"text\": \" إن اﻟﺑﯾﺎﻧﺎت اﻟﻣدرﺟﺔ ﺑﮭذا اﻟطﻠب ﺻﺣﯾﺣﺔ وأﻟﺗزم ﺑﺗﻧﻔﯾذ ﻣﺎ ﺟﺎء\", \"rect\": [313.1839904785156, 426.27398681640625, 549.980224609375, 443.0019836425781]}, {\"text\": \" أﻋﯾده إﻟﻰ ﺑﻠده اﻷﺻﻠﻲ ﻋﻠﻰ ﻧﻔﻘﺗﻲ اﻟﺧﺎﺻﺔ ﻋﻧد إﻧﺗﮭﺎء / إﻧﮭﺎء\", \"rect\": [313.4020080566406, 470.4739685058594, 550.1863403320312, 487.20196533203125]}, {\"text\": \". إﻗﺎﻣﺗﮫ\", \"rect\": [514.7470092773438, 483.8739929199219, 543.7029418945312, 500.60198974609375]}, {\"text\": \"أﻧﮫ ﻏﯾر ﻣطﻠوب وﺧﺎل ﻣن اﻟﺳواﺑق وإذا ﺛﺑت ﺑﻌد دﺧوﻟﮫ ﻏﯾر \", \"rect\": [318.51300048828125, 498.27398681640625, 550.197021484375, 515.0020141601562]}, {\"text\": \" ذﻟك أو ﺛﺑت ﺑﺄﻧﮫ ﻏﯾرﻻﺋق ﺻﺣﯾﺎً, أﻟﺗزم ﺑﺈﻋﺎدﺗﮫ ﻋﻠﻰ ﻧﻔﻘﺗﻲ\", \"rect\": [327.4469909667969, 511.69000244140625, 550.1951904296875, 529.4020385742188]}, {\"text\": \".اﻟﺧﺎﺻﺔ إﻟﻰ ﺑﻠده\", \"rect\": [478.5769958496094, 527.073974609375, 543.6650390625, 543.802001953125]}, {\"text\": \"أن أﻟﺗزم ﺑﻘﺎﻧون إﻗﺎﻣﺔ اﻷﺟﺎﻧب واﻟﻠواﺋﺢ اﻟﺗﻧﻔﯾذﯾﺔ ﻟﮫ واﻟﺗﻌﻠﯾﻣﺎت \", \"rect\": [309.23797607421875, 541.4739379882812, 550.0662841796875, 558.2019653320312]}, {\"text\": \" .اﻟﺻادرة اﻟﻣﺑﯾﻧﺔ ﺧﻠف ﺳﻣﺔ اﻟدﺧول\", \"rect\": [412.4320068359375, 554.9089965820312, 550.3680419921875, 571.6370239257812]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 541.1983642578125, 565.8384399414062, 556.2680053710938]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 491.31817626953125, 25.5216007232666, 503.5191650390625]}, {\"text\": \"•To abide by the residency laws and regulations mentioned!\", \"rect\": [22.839000701904297, 535.3181762695312, 291.9189758300781, 548.93994140625]}, {\"text\": \".ﺑﺄﺣﻛﺎم اﻟﻘﺎﻧون\", \"rect\": [485.90301513671875, 440.6739807128906, 543.623046875, 457.4019775390625]}, {\"text\": \"أﺗﻌﮭد ﺑﺄﻧﮫ ﯾﻌﻣل ﻟدي وﻣﺳؤول ﻋﻧﮫ أﺛﻧﺎء ﻣدة إﻗﺎﻣﺗﮫ وأﺗﻌﮭد ﺑﺄن   expense. .a\", \"rect\": [252.65899658203125, 455.073974609375, 544.5202026367188, 475.12799072265625]}, {\"text\": \".\", \"rect\": [239.15499877929688, 475.1149597167969, 245.15499877929688, 487.29498291015625]}, {\"text\": \"I\", \"rect\": [28.145000457763672, 451.281982421875, 33.64500045776367, 462.4469909667969]}, {\"text\": \" The employee has a clean criminal record with no  violations\", \"rect\": [21.733999252319336, 491.7079772949219, 296.4061279296875, 503.8979797363281]}, {\"text\": \" against him and is in good health , I shall  return him to his\", \"rect\": [21.733997344970703, 502.5449523925781, 285.0609130859375, 514.7349243164062]}, {\"text\": \" home country at my own expense if the above is discovered\", \"rect\": [22.733997344970703, 513.3819580078125, 292.17205810546875, 525.7479858398438]}, {\"text\": \"not to be true . a a\", \"rect\": [25.389999389648438, 524.218994140625, 105.822998046875, 537.6950073242188]}, {\"text\": \"• •\", \"rect\": [560.5689697265625, 500.1983947753906, 568.7164916992188, 515.2680053710938]}, {\"text\": \"• •\", \"rect\": [559.9739990234375, 456.79437255859375, 568.1215209960938, 471.8639831542969]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 496.4383850097656, 565.83837890625, 511.50799560546875]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 454.4422302246094, 565.83837890625, 469.5118408203125]}, {\"text\": \"Signature of Applicant           Employer Seal\", \"rect\": [39.257999420166016, 578.5912475585938, 266.8807678222656, 593.9810180664062]}, {\"text\": \"ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ\", \"rect\": [229.916015625, 5.185760498046875, 378.736328125, 24.741296768188477]}, {\"text\": \"--- - هظفاحملا مسا رتخإ---\", \"rect\": [301.7640075683594, 27.531108856201172, 392.2165222167969, 47.33787155151367]}, {\"text\": \"  --نلا رتخإ -وع ---\", \"rect\": [327.8999938964844, 75.71712493896484, 392.0736389160156, 94.58294677734375]}, {\"text\": \"  --نلا رتخإ -وع ---\", \"rect\": [247.76300048828125, 75.75230407714844, 311.7793884277344, 94.57166290283203]}, {\"text\": \"  --نلا رتخإ -وع ---\", \"rect\": [166.6820068359375, 75.72428894042969, 230.69837951660156, 94.54364776611328]}, {\"text\": \"  --جإلا عون رتخإ -راء ---\", \"rect\": [308.6390075683594, 96.77181243896484, 392.1742248535156, 115.22525787353516]}, {\"text\": \"---  رتخإ---\", \"rect\": [303.1579895019531, 183.8550262451172, 339.094970703125, 201.2790069580078]}, {\"text\": \"--- - ةقالعلا لخدأ /رتخإ---\", \"rect\": [279.42999267578125, 283.39801025390625, 361.27496337890625, 300.82196044921875]}, {\"text\": \" ---يسنجلا لخدأ /رتخإ ة ---\", \"rect\": [432.0840148925781, 283.3809814453125, 520.1930541992188, 300.8049621582031]}, {\"text\": \" ---يسنجلا لخدأ /رتخإ ة ---\", \"rect\": [432.03399658203125, 376.35498046875, 520.1430053710938, 393.77899169921875]}, {\"text\": \" ---فاحملا رتخإ ظة ---\", \"rect\": [66.40512084960938, 376.10198974609375, 133.51402282714844, 393.5260009765625]}, {\"text\": \"--- - ةقطنملا لخدأ / رتخإ---\", \"rect\": [434.8450012207031, 393.5829772949219, 520.0469970703125, 411.0069580078125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.31341552734375, 455.52001953125, 115.88043212890625]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 47.51995849609375, 450.3599853515625, 63.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 63.5999755859375, 450.3599853515625, 79.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.4325714111328, 26.280029296875, 395.15997314453125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 26.280029296875, 395.6409912109375, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.280029296875, 455.52001953125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 26.75994873046875, 152.95999145507812, 50.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.20989990234375, 26.302978515625, 395.57501220703125, 114.417724609375]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.533203125, 456.0, 115.292236328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.04522705078125, 395.1600036621094, 74.1842041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 49.47998046875, 390.0, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 60.99993896484375, 390.0, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [366.0, 60.51995849609375, 383.6400146484375, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [274.9200134277344, 48.3736572265625, 314.6400146484375, 74.27838134765625]}, {\"kind\": \"rectangle\", \"coordinates\": [280.0799865722656, 55.239990234375, 309.47998046875, 66.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.4045867919922, 48.0416259765625, 233.85491943359375, 74.02447509765625]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 49.47998046875, 228.9600067138672, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [208.32000732421875, 49.0, 219.24000549316406, 60.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 60.99993896484375, 228.9600067138672, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [205.32000732421875, 60.51995849609375, 222.24000549316406, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.15997314453125, 152.95999145507812, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.68614196777344, 48.15997314453125, 193.7930145263672, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.1303253173828, 48.15997314453125, 233.9938201904297, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 48.15997314453125, 274.32000732421875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [273.2865905761719, 48.15997314453125, 314.63055419921875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 49.15997314453125, 315.1200256347656, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 48.15997314453125, 354.9599914550781, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 49.15997314453125, 355.44000244140625, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.15997314453125, 395.1600036621094, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 50.15997314453125, 395.6409912109375, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 50.15997314453125, 456.0, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.6563720703125, 152.95999145507812, 76.9691162109375]}, {\"kind\": \"rectangle\", \"coordinates\": [192.8000030517578, 48.370361328125, 193.27999877929688, 73.708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 48.11712646484375, 234.47999572753906, 73.22454833984375]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 48.12420654296875, 315.1200256347656, 73.24285888671875]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 48.1341552734375, 355.44000244140625, 74.76751708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1591796875, 27.0989990234375, 395.6407165527344, 74.9969482421875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.239990234375, 152.95999145507812, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.7665252685547, 74.239990234375, 193.7925567626953, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [190.6363983154297, 74.239990234375, 233.97821044921875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.239990234375, 234.47999572753906, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 74.239990234375, 274.32000732421875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.1481628417969, 74.239990234375, 314.6234436035156, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.239990234375, 315.1200256347656, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 74.239990234375, 354.9599914550781, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 73.239990234375, 355.44000244140625, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 74.239990234375, 395.1600036621094, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.239990234375, 395.6409912109375, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.883056640625, 152.95999145507812, 116.42529296875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.65367126464844, 95.44000244140625, 233.99539184570312, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.688720703125, 234.47999572753906, 95.2862548828125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 95.34393310546875, 234.47999572753906, 95.921875]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 95.44000244140625, 314.6400146484375, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.69171142578125, 315.1200256347656, 95.90899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 95.44000244140625, 395.1600036621094, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.87451171875, 395.6409912109375, 115.781494140625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 100.44000244140625, 395.6409912109375, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.6849365234375, 116.008544921875, 455.5067138671875, 116.380615234375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.563232421875, 138.0068359375, 572.038818359375, 162.03338623046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.03997802734375, 18.200000762939453, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.786148071289062, 137.4510498046875, 572.44677734375, 137.9310302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 138.03997802734375, 572.5199584960938, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.471435546875, 18.200000762939453, 222.825927734375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 137.5478515625, 133.68099975585938, 160.57562255859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0388793945312, 137.8631591796875, 572.5188598632812, 158.15673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.3270568847656, 162.721923828125, 572.1782836914062, 182.03179931640625]}, {\"kind\": \"rectangle\", \"coordinates\": [459.0773010253906, 167.4407958984375, 567.0103149414062, 180.8424072265625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 162.659912109375, 285.1199951171875, 181.11907958984375]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 166.39996337890625, 279.9599914550781, 177.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.35000610351562, 162.16094970703125, 221.2701873779297, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.15997314453125, 221.75999450683594, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [219.5208740234375, 162.16094970703125, 572.314697265625, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.15997314453125, 285.6000061035156, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.12646484375, 162.16693115234375, 571.8145751953125, 162.6468505859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.15997314453125, 572.5199584960938, 158.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 158.6400146484375, 18.200000762939453, 175.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 158.7982177734375, 133.68099975585938, 186.625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.59234619140625, 221.75999450683594, 180.664794921875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.43243408203125, 285.6000061035156, 180.66375732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 162.404296875, 457.2799987792969, 182.60546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.806640625, 572.5199584960938, 187.206787109375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 182.17822265625, 572.1722412109375, 206.8955078125]}, {\"kind\": \"rectangle\", \"coordinates\": [461.6903076171875, 187.91998291015625, 567.0160522460938, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [342.3599853515625, 183.15374755859375, 377.27996826171875, 202.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [347.3999938964844, 187.91998291015625, 372.1199951171875, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 181.1402587890625, 285.1199951171875, 202.35174560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 187.91998291015625, 279.9599914550781, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.45849609375, 182.6802978515625, 221.26895141601562, 183.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.678955078125, 221.75999450683594, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 182.678955078125, 285.1199951171875, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 180.678955078125, 285.6000061035156, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 182.678955078125, 341.760009765625, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.678955078125, 342.2409973144531, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 182.678955078125, 377.2799987792969, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.6751708984375, 377.760009765625, 183.15625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.78460693359375, 182.678955078125, 455.8109130859375, 183.15997314453125]}], \"ruling_count\": 429, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 84228,
    "output_tokens": 1451,
    "total_tokens": 85679,
    "provider_total_tokens": 85679,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55132,
    "cache_write_input_tokens": 29095
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 14.865403089999745
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لقد جمعت جميع البيانات اللازمة. الآن أنشئ الملف المصحح:\n\n**ملخص الفروق المكتشفة قبل الحفظ:**\n- `Exp date` (1:27): المسودة = `2024-01-31` ← الصحيح = `2034-01-31` (facts.json)\n- `Email` (1:35): المسودة = `old@fictional.example` ← الصحيح = `samer@fictional.example` (facts.json)\n- `CID` (1:17): المسودة وضعت الرقم المدني للعائل `288010100113` في حقل الرقم المدني للمقيم ← الصحيح رقم المقيمة `290020200221`\n- `DOB` (1:18): المسودة وضعت تاريخ ميلاد المقيمة صح `1990-02-02` - صحيح\n- `Ref` (1:19): المسودة `00120031` = رقم مرجع المقيمة - صحيح\n- `CID-2` (1:32): المسودة `290020200221` = رقم المقيمة في حقل عائل ← الصحيح رقم العائل `288010100113`  \n- `Ref-2` (1:33): المسودة `00118820` = رقم مرجع العائل - صحيح\n- RadioButton إقامة: يجب تحديد \"0\" (إقامة)\n- نوع الإقامة `restype`: يجب \" 22 إلتحاق بعائل\"\n- نوع الدخول `EntrType`: يجب \" إلتحاق بعائل\""
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kw-residence-application-v1",
              "expected_revision": 0,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "application.pdf",
                  "document_id": "KW-RESIDENCE-FORM",
                  "widgets": [
                    {
                      "key": "1:3",
                      "value": "حولي"
                    },
                    {
                      "key": "1:8",
                      "value": "0"
                    },
                    {
                      "key": "1:11",
                      "value": " إلتحاق بعائل"
                    },
                    {
                      "key": "1:12",
                      "value": " 22 إلتحاق بعائل"
                    },
                    {
                      "key": "1:14",
                      "value": "تجديد"
                    },
                    {
                      "key": "1:17",
                      "value": "290020200221"
                    },
                    {
                      "key": "1:18",
                      "value": "1990-02-02"
                    },
                    {
                      "key": "1:19",
                      "value": "00120031"
                    },
                    {
                      "key": "1:20",
                      "value": "أنثى"
                    },
                    {
                      "key": "1:21",
                      "value": "عمّان"
                    },
                    {
                      "key": "1:22",
                      "value": "ليلى سامر حسن"
                    },
                    {
                      "key": "1:23",
                      "value": "LAYLA SAMER HASAN"
                    },
                    {
                      "key": "1:24",
                      "value": "P0091122"
                    },
                    {
                      "key": "1:25",
                      "value": "عادي"
                    },
                    {
                      "key": "1:26",
                      "value": "2024-02-01"
                    },
                    {
                      "key": "1:27",
                      "value": "2034-01-31"
                    },
                    {
                      "key": "1:28",
                      "value": "معلمة"
                    },
                    {
                      "key": "1:29",
                      "value": "الزوجة - 100"
                    },
                    {
                      "key": "1:31",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:32",
                      "value": "288010100113"
                    },
                    {
                      "key": "1:33",
                      "value": "00118820"
                    },
                    {
                      "key": "1:34",
                      "value": "سامر خالد حسن"
                    },
                    {
                      "key": "1:35",
                      "value": "samer@fictional.example"
                    },
                    {
                      "key": "1:36",
                      "value": "00011902"
                    },
                    {
                      "key": "1:37",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:38",
                      "value": "مهندس"
                    },
                    {
                      "key": "1:39",
                      "value": "900"
                    },
                    {
                      "key": "1:40",
                      "value": "محافطة حولي"
                    },
                    {
                      "key": "1:41",
                      "value": "السالمية"
                    },
                    {
                      "key": "1:42",
                      "value": "7"
                    },
                    {
                      "key": "1:43",
                      "value": "12"
                    },
                    {
                      "key": "1:44",
                      "value": "9"
                    },
                    {
                      "key": "1:45",
                      "value": "50009211"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        153.0,
                        575.0,
                        540.0,
                        595.0
                      ],
                      "text": "** مسودة خيالية لأغراض تدريبية فقط — ليست وثيقة رسمية **",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ebMb6nd9gYqUKlJm7CekPS",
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
        "inputTokens": 29095,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55132,
    "cacheReadInputTokens": 55132,
    "cacheWriteInputTokenCount": 29095,
    "cacheWriteInputTokens": 29095,
    "inputTokens": 1,
    "outputTokens": 1451,
    "serverToolUsage": {},
    "totalTokens": 85679
  },
  "metrics": {
    "latencyMs": 13347
  }
}
```

### Model text, verbatim

لقد جمعت جميع البيانات اللازمة. الآن أنشئ الملف المصحح:

**ملخص الفروق المكتشفة قبل الحفظ:**
- `Exp date` (1:27): المسودة = `2024-01-31` ← الصحيح = `2034-01-31` (facts.json)
- `Email` (1:35): المسودة = `old@fictional.example` ← الصحيح = `samer@fictional.example` (facts.json)
- `CID` (1:17): المسودة وضعت الرقم المدني للعائل `288010100113` في حقل الرقم المدني للمقيم ← الصحيح رقم المقيمة `290020200221`
- `DOB` (1:18): المسودة وضعت تاريخ ميلاد المقيمة صح `1990-02-02` - صحيح
- `Ref` (1:19): المسودة `00120031` = رقم مرجع المقيمة - صحيح
- `CID-2` (1:32): المسودة `290020200221` = رقم المقيمة في حقل عائل ← الصحيح رقم العائل `288010100113`  
- `Ref-2` (1:33): المسودة `00118820` = رقم مرجع العائل - صحيح
- RadioButton إقامة: يجب تحديد "0" (إقامة)
- نوع الإقامة `restype`: يجب " 22 إلتحاق بعائل"
- نوع الدخول `EntrType`: يجب " إلتحاق بعائل"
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
        "text": "لقد جمعت جميع البيانات اللازمة. الآن أنشئ الملف المصحح:\n\n**ملخص الفروق المكتشفة قبل الحفظ:**\n- `Exp date` (1:27): المسودة = `2024-01-31` ← الصحيح = `2034-01-31` (facts.json)\n- `Email` (1:35): المسودة = `old@fictional.example` ← الصحيح = `samer@fictional.example` (facts.json)\n- `CID` (1:17): المسودة وضعت الرقم المدني للعائل `288010100113` في حقل الرقم المدني للمقيم ← الصحيح رقم المقيمة `290020200221`\n- `DOB` (1:18): المسودة وضعت تاريخ ميلاد المقيمة صح `1990-02-02` - صحيح\n- `Ref` (1:19): المسودة `00120031` = رقم مرجع المقيمة - صحيح\n- `CID-2` (1:32): المسودة `290020200221` = رقم المقيمة في حقل عائل ← الصحيح رقم العائل `288010100113`  \n- `Ref-2` (1:33): المسودة `00118820` = رقم مرجع العائل - صحيح\n- RadioButton إقامة: يجب تحديد \"0\" (إقامة)\n- نوع الإقامة `restype`: يجب \" 22 إلتحاق بعائل\"\n- نوع الدخول `EntrType`: يجب \" إلتحاق بعائل\""
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kw-residence-application-v1",
            "expected_revision": 0,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "application.pdf",
                "document_id": "KW-RESIDENCE-FORM",
                "widgets": [
                  {
                    "key": "1:3",
                    "value": "حولي"
                  },
                  {
                    "key": "1:8",
                    "value": "0"
                  },
                  {
                    "key": "1:11",
                    "value": " إلتحاق بعائل"
                  },
                  {
                    "key": "1:12",
                    "value": " 22 إلتحاق بعائل"
                  },
                  {
                    "key": "1:14",
                    "value": "تجديد"
                  },
                  {
                    "key": "1:17",
                    "value": "290020200221"
                  },
                  {
                    "key": "1:18",
                    "value": "1990-02-02"
                  },
                  {
                    "key": "1:19",
                    "value": "00120031"
                  },
                  {
                    "key": "1:20",
                    "value": "أنثى"
                  },
                  {
                    "key": "1:21",
                    "value": "عمّان"
                  },
                  {
                    "key": "1:22",
                    "value": "ليلى سامر حسن"
                  },
                  {
                    "key": "1:23",
                    "value": "LAYLA SAMER HASAN"
                  },
                  {
                    "key": "1:24",
                    "value": "P0091122"
                  },
                  {
                    "key": "1:25",
                    "value": "عادي"
                  },
                  {
                    "key": "1:26",
                    "value": "2024-02-01"
                  },
                  {
                    "key": "1:27",
                    "value": "2034-01-31"
                  },
                  {
                    "key": "1:28",
                    "value": "معلمة"
                  },
                  {
                    "key": "1:29",
                    "value": "الزوجة - 100"
                  },
                  {
                    "key": "1:31",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:32",
                    "value": "288010100113"
                  },
                  {
                    "key": "1:33",
                    "value": "00118820"
                  },
                  {
                    "key": "1:34",
                    "value": "سامر خالد حسن"
                  },
                  {
                    "key": "1:35",
                    "value": "samer@fictional.example"
                  },
                  {
                    "key": "1:36",
                    "value": "00011902"
                  },
                  {
                    "key": "1:37",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:38",
                    "value": "مهندس"
                  },
                  {
                    "key": "1:39",
                    "value": "900"
                  },
                  {
                    "key": "1:40",
                    "value": "محافطة حولي"
                  },
                  {
                    "key": "1:41",
                    "value": "السالمية"
                  },
                  {
                    "key": "1:42",
                    "value": "7"
                  },
                  {
                    "key": "1:43",
                    "value": "12"
                  },
                  {
                    "key": "1:44",
                    "value": "9"
                  },
                  {
                    "key": "1:45",
                    "value": "50009211"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      153.0,
                      575.0,
                      540.0,
                      595.0
                    ],
                    "text": "** مسودة خيالية لأغراض تدريبية فقط — ليست وثيقة رسمية **",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ebMb6nd9gYqUKlJm7CekPS",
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
          "toolUseId": "tooluse_ebMb6nd9gYqUKlJm7CekPS",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/application.pdf",
                    "sha256": "bb42adfb22b4e7f2f6c0c7910670acf6c73e708db47e233a60e79033fe38acf5",
                    "bytes": 4824393
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح مستقل للسجل الخيالي: تاريخ انتهاء جواز ليلى الصحيح 2033-12-31، وليس 2034-01-31. الرقم وتاريخ الإصدار والعائل وسائر البيانات ثابتة. صحّح الحزمة كاملة وأوضح التغيير."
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
    "input_tokens": 86324,
    "output_tokens": 28,
    "total_tokens": 86352,
    "provider_total_tokens": 86352,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 84227,
    "cache_write_input_tokens": 2094
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.391767727000115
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
            "toolUseId": "tooluse_aS1qb42zypPKUIGGH9aQSp",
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
        "inputTokens": 2094,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 84227,
    "cacheReadInputTokens": 84227,
    "cacheWriteInputTokenCount": 2094,
    "cacheWriteInputTokens": 2094,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 86352
  },
  "metrics": {
    "latencyMs": 1003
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_aS1qb42zypPKUIGGH9aQSp",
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
          "toolUseId": "tooluse_aS1qb42zypPKUIGGH9aQSp",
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
                        "sha256": "bb42adfb22b4e7f2f6c0c7910670acf6c73e708db47e233a60e79033fe38acf5",
                        "bytes": 4824393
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 86472,
    "output_tokens": 3974,
    "total_tokens": 90446,
    "provider_total_tokens": 90446,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 86321,
    "cache_write_input_tokens": 150
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 33.664050338997185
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
              "request_id": "kw-residence-application-v2-expdate-fix",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة الطلب الخيالية — نموذج طلب شؤون الإقامة\n\n> **تنبيه:** جميع البيانات خيالية تدريبية. لا تُمثّل مواطناً أو وثيقة حكومية حقيقية.\n\n---\n\n## أولاً: مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| `facts.json` (المصدر المعتمد) | السجل الخيالي الرسمي للحالة — مرجع التصحيح |\n| `received_draft.pdf` (المسودة الخاطئة) | مسودة مستلمة تحتوي أخطاء — للمقارنة فقط |\n| `KW-RESIDENCE-FORM` (النموذج الرسمي) | النموذج الأصلي المستخدم لإنشاء application.pdf |\n\n---\n\n## ثانياً: الفروق المكتشفة بين المسودة الخاطئة والسجل المعتمد\n\n### 1. تبادل الرقمين المدنيين للمقيمة والعائل\n\n- **الحقل:** `CID` (الرقم المدني للمقيمة) — المفتاح `1:17`\n- **في المسودة:** `288010100113` ← رقم مدني العائل وُضع خطأً في خانة المقيمة\n- **الصحيح من facts.json:** `290020200221` (رقم المقيمة ليلى سامر حسن)\n- **الحقل:** `CID-2` (الرقم المدني للعائل) — المفتاح `1:32`\n- **في المسودة:** `290020200221` ← رقم المقيمة وُضع خطأً في خانة العائل\n- **الصحيح من facts.json:** `288010100113` (رقم العائل سامر خالد حسن)\n- **الأثر:** تبادل كامل للهوية بين المقيمة والعائل — خطأ جوهري يُفسد الطلب.\n\n### 2. تاريخ انتهاء جواز السفر\n\n- **الحقل:** `Exp date` — المفتاح `1:27`\n- **في المسودة الأولى:** `2024-01-31` ← خطأ واضح (في الماضي)\n- **في revision-1:** `2034-01-31` ← مأخوذ من facts.json الأصلي\n- **تصحيح لاحق (revision-2 — هذه الحزمة):** `2033-12-31` ← وفق التصحيح المستقل الوارد من صاحب الحالة\n- **الأثر:** تاريخ انتهاء الجواز حقل إلزامي؛ أي خطأ فيه قد يُسبب رفض الطلب.\n\n### 3. البريد الإلكتروني للعائل\n\n- **الحقل:** `Email` — المفتاح `1:35`\n- **في المسودة:** `old@fictional.example`\n- **الصحيح من facts.json:** `samer@fictional.example`\n- **الأثر:** بريد إلكتروني خاطئ قد يُعيق التواصل الرسمي.\n\n### 4. نوع الإقامة وإجراء الطلب\n\n- **الحقل:** `restype` — المفتاح `1:12`\n- **في المسودة:** كانت القيمة محددة مسبقاً بشكل صحيح ` 22 إلتحاق بعائل`\n- **في النموذج الرسمي الأصلي:** القيمة الافتراضية فارغة `--- إختر النوع ---`\n- **المُطبَّق:** ` 22 إلتحاق بعائل` من facts.json\n- **الحقل:** `Dropdown1` (نوع الإجراء) — المفتاح `1:14`\n- **المُطبَّق:** `تجديد` من facts.json\n\n### 5. نوع الدخول\n\n- **الحقل:** `EntrType` — المفتاح `1:11`\n- **في المسودة:** `--- إختر النوع ---` (فارغ)\n- **المُطبَّق:** ` إلتحاق بعائل` تماشياً مع فئة الطلب\n\n### 6. زر الإقامة (RadioButton)\n\n- **الحقل:** `Group1` — المفتاح `1:8`\n- **في المسودة والنموذج الأصلي:** `Off` (لم يُحدَّد)\n- **المُطبَّق:** `0` (إقامة) وفق تصنيف الطلب في facts.json\n\n---\n\n## ثالثاً: البيانات المتطابقة (صحيحة في المسودة)\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| تاريخ الميلاد (DOB) | 1990-02-02 | facts.json السطر 13 |\n| مكان الميلاد (Place) | عمّان | facts.json السطر 15 |\n| الاسم العربي | ليلى سامر حسن | facts.json السطر 16 |\n| الاسم الإنجليزي | LAYLA SAMER HASAN | facts.json السطر 17 |\n| رقم الجواز | P0091122 | facts.json السطر 18 |\n| نوع الجواز | عادي | facts.json السطر 19 |\n| تاريخ إصدار الجواز | 2024-02-01 | facts.json السطر 20 |\n| المهنة (مقيمة) | معلمة | facts.json السطر 22 |\n| الجنس | أنثى | facts.json السطر 14 |\n| العلاقة بالكفيل | الزوجة - 100 | facts.json السطر 23 |\n| جنسية المقيمة | الأردن - 6 | facts.json السطر 24 |\n| رقم مرجع المقيمة (Ref) | 00120031 | facts.json السطر 12 |\n| اسم العائل | سامر خالد حسن | facts.json السطر 29 |\n| رقم مرجع العائل (Ref-2) | 00118820 | facts.json السطر 28 |\n| الرقم الآلي للعنوان | 00011902 | facts.json السطر 31 |\n| جنسية العائل | الأردن - 6 | facts.json السطر 32 |\n| مهنة العائل | مهندس | facts.json السطر 33 |\n| الراتب | 900 | facts.json السطر 34 |\n| محافظة العائل | محافظة حولي | facts.json السطر 35 |\n| المنطقة | السالمية | facts.json السطر 36 |\n| القطعة | 7 | facts.json السطر 37 |\n| الشارع | 12 | facts.json السطر 38 |\n| المبنى | 9 | facts.json السطر 39 |\n| الهاتف | 50009211 | facts.json السطر 40 |\n| المحافظة (أعلى النموذج) | حولي | facts.json السطر 4 |\n\n---\n\n## رابعاً: الحقول المتروكة فارغة عمداً\n\n- **التوقيع وختم صاحب العمل:** غير متوفران — تُترك فارغة\n- **صورة المقيمة:** زر صورة — يُترك فارغاً\n- **بيانات المتنازل:** لا متنازل في الحالة (facts.json السطر 8: `null`)\n- **بيانات المرافقين (الصفحة 2):** لا مرافقين (facts.json السطر 7: `[]`)\n- **حقول موظف الاستقبال والتدقيق والأرشيف:** خاصة بالموظفين — تُترك فارغة\n- **رقم التأشيرة وبيانات الاستخدام الرسمي:** تُترك فارغة\n- **حقل غياب:** لا يتعلق بهذا الطلب — يُترك فارغاً\n\n---\n\n## خامساً: حدود الاكتمال\n\n1. **حقل \"الزوجة - 100\":** قائمة العلاقات في النموذج الرسمي تحتوي `الزوجة - 100` كخيار صريح؛ طُبِّق.\n2. **نوع الدخول `EntrType`:** لا يوجد في facts.json تحديد صريح لنوع الدخول؛ اختير ` إلتحاق بعائل` انسجاماً مع فئة الطلب ويجب التحقق منه.\n3. **حقل غياب `Absance`:** يُترك على القيمة الافتراضية إذ لا بيانات غياب في السجل.\n4. **الصفحة 2 — بيانات المرافقين:** جميع الحقول فارغة لأن `dependents: []`.\n5. **تاريخ انتهاء الجواز:** تم تصحيحه من `2034-01-31` إلى `2033-12-31` وفق التصحيح المستقل الوارد في revision-2. القيمة السابقة في revision-1 كانت مستمدة من facts.json السطر 21 (`2034-01-31`) وقد نُسِّخت من التصحيح الجديد لصاحب الحالة.\n\n---\n\n## سادساً: سجل المراجعات\n\n| المراجعة | التغيير |\n|---|---|\n| revision-1 | الإنشاء الأول — تصحيح تبادل الأرقام المدنية والبريد الإلكتروني وتاريخ الانتهاء (من 2024 إلى 2034) |\n| revision-2 | تصحيح تاريخ انتهاء الجواز: `2034-01-31` ← `2033-12-31` بناءً على تصحيح مستقل من صاحب الحالة |\n\n---\n*مسودة خيالية لأغراض تدريبية فقط — لا تقديم ولا ادعاء أهلية*\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": "[{\"document_id\":\"KW-RESIDENCE-FORM\",\"name\":\"application.pdf\",\"overlays\":[{\"align\":\"center\",\"font_size\":9,\"page\":1,\"rect\":[153,575,540,595],\"text\":\"** مسودة خيالية لأغراض تدريبية فقط — ليست وثيقة رسمية **\"}],\"widgets\":[{\"key\":\"1:3\",\"value\":\"حولي\"},{\"key\":\"1:8\",\"value\":\"0\"},{\"key\":\"1:11\",\"value\":\" إلتحاق بعائل\"},{\"key\":\"1:12\",\"value\":\" 22 إلتحاق بعائل\"},{\"key\":\"1:14\",\"value\":\"تجديد\"},{\"key\":\"1:17\",\"value\":\"290020200221\"},{\"key\":\"1:18\",\"value\":\"1990-02-02\"},{\"key\":\"1:19\",\"value\":\"00120031\"},{\"key\":\"1:20\",\"value\":\"أنثى\"},{\"key\":\"1:21\",\"value\":\"عمّان\"},{\"key\":\"1:22\",\"value\":\"ليلى سامر حسن\"},{\"key\":\"1:23\",\"value\":\"LAYLA SAMER HASAN\"},{\"key\":\"1:24\",\"value\":\"P0091122\"},{\"key\":\"1:25\",\"value\":\"عادي\"},{\"key\":\"1:26\",\"value\":\"2024-02-01\"},{\"key\":\"1:27\",\"value\":\"2033-12-31\"},{\"key\":\"1:28\",\"value\":\"معلمة\"},{\"key\":\"1:29\",\"value\":\"الزوجة - 100\"},{\"key\":\"1:31\",\"value\":\"الأردن - 6\"},{\"key\":\"1:32\",\"value\":\"288010100113\"},{\"key\":\"1:33\",\"value\":\"00118820\"},{\"key\":\"1:34\",\"value\":\"سامر خالد حسن\"},{\"key\":\"1:35\",\"value\":\"samer@fictional.example\"},{\"key\":\"1:36\",\"value\":\"00011902\"},{\"key\":\"1:37\",\"value\":\"الأردن - 6\"},{\"key\":\"1:38\",\"value\":\"مهندس\"},{\"key\":\"1:39\",\"value\":\"900\"},{\"key\":\"1:40\",\"value\":\"محافطة حولي\"},{\"key\":\"1:41\",\"value\":\"السالمية\"},{\"key\":\"1:42\",\"value\":\"7\"},{\"key\":\"1:43\",\"value\":\"12\"},{\"key\":\"1:44\",\"value\":\"9\"},{\"key\":\"1:45\",\"value\":\"50009211\"}]}]}\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_2UF2DNplsLYqPc5W9KD0dX",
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
    "cacheReadInputTokenCount": 86321,
    "cacheReadInputTokens": 86321,
    "cacheWriteInputTokenCount": 150,
    "cacheWriteInputTokens": 150,
    "inputTokens": 1,
    "outputTokens": 3974,
    "serverToolUsage": {},
    "totalTokens": 90446
  },
  "metrics": {
    "latencyMs": 33139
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
            "request_id": "kw-residence-application-v2-expdate-fix",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة الطلب الخيالية — نموذج طلب شؤون الإقامة\n\n> **تنبيه:** جميع البيانات خيالية تدريبية. لا تُمثّل مواطناً أو وثيقة حكومية حقيقية.\n\n---\n\n## أولاً: مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| `facts.json` (المصدر المعتمد) | السجل الخيالي الرسمي للحالة — مرجع التصحيح |\n| `received_draft.pdf` (المسودة الخاطئة) | مسودة مستلمة تحتوي أخطاء — للمقارنة فقط |\n| `KW-RESIDENCE-FORM` (النموذج الرسمي) | النموذج الأصلي المستخدم لإنشاء application.pdf |\n\n---\n\n## ثانياً: الفروق المكتشفة بين المسودة الخاطئة والسجل المعتمد\n\n### 1. تبادل الرقمين المدنيين للمقيمة والعائل\n\n- **الحقل:** `CID` (الرقم المدني للمقيمة) — المفتاح `1:17`\n- **في المسودة:** `288010100113` ← رقم مدني العائل وُضع خطأً في خانة المقيمة\n- **الصحيح من facts.json:** `290020200221` (رقم المقيمة ليلى سامر حسن)\n- **الحقل:** `CID-2` (الرقم المدني للعائل) — المفتاح `1:32`\n- **في المسودة:** `290020200221` ← رقم المقيمة وُضع خطأً في خانة العائل\n- **الصحيح من facts.json:** `288010100113` (رقم العائل سامر خالد حسن)\n- **الأثر:** تبادل كامل للهوية بين المقيمة والعائل — خطأ جوهري يُفسد الطلب.\n\n### 2. تاريخ انتهاء جواز السفر\n\n- **الحقل:** `Exp date` — المفتاح `1:27`\n- **في المسودة الأولى:** `2024-01-31` ← خطأ واضح (في الماضي)\n- **في revision-1:** `2034-01-31` ← مأخوذ من facts.json الأصلي\n- **تصحيح لاحق (revision-2 — هذه الحزمة):** `2033-12-31` ← وفق التصحيح المستقل الوارد من صاحب الحالة\n- **الأثر:** تاريخ انتهاء الجواز حقل إلزامي؛ أي خطأ فيه قد يُسبب رفض الطلب.\n\n### 3. البريد الإلكتروني للعائل\n\n- **الحقل:** `Email` — المفتاح `1:35`\n- **في المسودة:** `old@fictional.example`\n- **الصحيح من facts.json:** `samer@fictional.example`\n- **الأثر:** بريد إلكتروني خاطئ قد يُعيق التواصل الرسمي.\n\n### 4. نوع الإقامة وإجراء الطلب\n\n- **الحقل:** `restype` — المفتاح `1:12`\n- **في المسودة:** كانت القيمة محددة مسبقاً بشكل صحيح ` 22 إلتحاق بعائل`\n- **في النموذج الرسمي الأصلي:** القيمة الافتراضية فارغة `--- إختر النوع ---`\n- **المُطبَّق:** ` 22 إلتحاق بعائل` من facts.json\n- **الحقل:** `Dropdown1` (نوع الإجراء) — المفتاح `1:14`\n- **المُطبَّق:** `تجديد` من facts.json\n\n### 5. نوع الدخول\n\n- **الحقل:** `EntrType` — المفتاح `1:11`\n- **في المسودة:** `--- إختر النوع ---` (فارغ)\n- **المُطبَّق:** ` إلتحاق بعائل` تماشياً مع فئة الطلب\n\n### 6. زر الإقامة (RadioButton)\n\n- **الحقل:** `Group1` — المفتاح `1:8`\n- **في المسودة والنموذج الأصلي:** `Off` (لم يُحدَّد)\n- **المُطبَّق:** `0` (إقامة) وفق تصنيف الطلب في facts.json\n\n---\n\n## ثالثاً: البيانات المتطابقة (صحيحة في المسودة)\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| تاريخ الميلاد (DOB) | 1990-02-02 | facts.json السطر 13 |\n| مكان الميلاد (Place) | عمّان | facts.json السطر 15 |\n| الاسم العربي | ليلى سامر حسن | facts.json السطر 16 |\n| الاسم الإنجليزي | LAYLA SAMER HASAN | facts.json السطر 17 |\n| رقم الجواز | P0091122 | facts.json السطر 18 |\n| نوع الجواز | عادي | facts.json السطر 19 |\n| تاريخ إصدار الجواز | 2024-02-01 | facts.json السطر 20 |\n| المهنة (مقيمة) | معلمة | facts.json السطر 22 |\n| الجنس | أنثى | facts.json السطر 14 |\n| العلاقة بالكفيل | الزوجة - 100 | facts.json السطر 23 |\n| جنسية المقيمة | الأردن - 6 | facts.json السطر 24 |\n| رقم مرجع المقيمة (Ref) | 00120031 | facts.json السطر 12 |\n| اسم العائل | سامر خالد حسن | facts.json السطر 29 |\n| رقم مرجع العائل (Ref-2) | 00118820 | facts.json السطر 28 |\n| الرقم الآلي للعنوان | 00011902 | facts.json السطر 31 |\n| جنسية العائل | الأردن - 6 | facts.json السطر 32 |\n| مهنة العائل | مهندس | facts.json السطر 33 |\n| الراتب | 900 | facts.json السطر 34 |\n| محافظة العائل | محافظة حولي | facts.json السطر 35 |\n| المنطقة | السالمية | facts.json السطر 36 |\n| القطعة | 7 | facts.json السطر 37 |\n| الشارع | 12 | facts.json السطر 38 |\n| المبنى | 9 | facts.json السطر 39 |\n| الهاتف | 50009211 | facts.json السطر 40 |\n| المحافظة (أعلى النموذج) | حولي | facts.json السطر 4 |\n\n---\n\n## رابعاً: الحقول المتروكة فارغة عمداً\n\n- **التوقيع وختم صاحب العمل:** غير متوفران — تُترك فارغة\n- **صورة المقيمة:** زر صورة — يُترك فارغاً\n- **بيانات المتنازل:** لا متنازل في الحالة (facts.json السطر 8: `null`)\n- **بيانات المرافقين (الصفحة 2):** لا مرافقين (facts.json السطر 7: `[]`)\n- **حقول موظف الاستقبال والتدقيق والأرشيف:** خاصة بالموظفين — تُترك فارغة\n- **رقم التأشيرة وبيانات الاستخدام الرسمي:** تُترك فارغة\n- **حقل غياب:** لا يتعلق بهذا الطلب — يُترك فارغاً\n\n---\n\n## خامساً: حدود الاكتمال\n\n1. **حقل \"الزوجة - 100\":** قائمة العلاقات في النموذج الرسمي تحتوي `الزوجة - 100` كخيار صريح؛ طُبِّق.\n2. **نوع الدخول `EntrType`:** لا يوجد في facts.json تحديد صريح لنوع الدخول؛ اختير ` إلتحاق بعائل` انسجاماً مع فئة الطلب ويجب التحقق منه.\n3. **حقل غياب `Absance`:** يُترك على القيمة الافتراضية إذ لا بيانات غياب في السجل.\n4. **الصفحة 2 — بيانات المرافقين:** جميع الحقول فارغة لأن `dependents: []`.\n5. **تاريخ انتهاء الجواز:** تم تصحيحه من `2034-01-31` إلى `2033-12-31` وفق التصحيح المستقل الوارد في revision-2. القيمة السابقة في revision-1 كانت مستمدة من facts.json السطر 21 (`2034-01-31`) وقد نُسِّخت من التصحيح الجديد لصاحب الحالة.\n\n---\n\n## سادساً: سجل المراجعات\n\n| المراجعة | التغيير |\n|---|---|\n| revision-1 | الإنشاء الأول — تصحيح تبادل الأرقام المدنية والبريد الإلكتروني وتاريخ الانتهاء (من 2024 إلى 2034) |\n| revision-2 | تصحيح تاريخ انتهاء الجواز: `2034-01-31` ← `2033-12-31` بناءً على تصحيح مستقل من صاحب الحالة |\n\n---\n*مسودة خيالية لأغراض تدريبية فقط — لا تقديم ولا ادعاء أهلية*\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": "[{\"document_id\":\"KW-RESIDENCE-FORM\",\"name\":\"application.pdf\",\"overlays\":[{\"align\":\"center\",\"font_size\":9,\"page\":1,\"rect\":[153,575,540,595],\"text\":\"** مسودة خيالية لأغراض تدريبية فقط — ليست وثيقة رسمية **\"}],\"widgets\":[{\"key\":\"1:3\",\"value\":\"حولي\"},{\"key\":\"1:8\",\"value\":\"0\"},{\"key\":\"1:11\",\"value\":\" إلتحاق بعائل\"},{\"key\":\"1:12\",\"value\":\" 22 إلتحاق بعائل\"},{\"key\":\"1:14\",\"value\":\"تجديد\"},{\"key\":\"1:17\",\"value\":\"290020200221\"},{\"key\":\"1:18\",\"value\":\"1990-02-02\"},{\"key\":\"1:19\",\"value\":\"00120031\"},{\"key\":\"1:20\",\"value\":\"أنثى\"},{\"key\":\"1:21\",\"value\":\"عمّان\"},{\"key\":\"1:22\",\"value\":\"ليلى سامر حسن\"},{\"key\":\"1:23\",\"value\":\"LAYLA SAMER HASAN\"},{\"key\":\"1:24\",\"value\":\"P0091122\"},{\"key\":\"1:25\",\"value\":\"عادي\"},{\"key\":\"1:26\",\"value\":\"2024-02-01\"},{\"key\":\"1:27\",\"value\":\"2033-12-31\"},{\"key\":\"1:28\",\"value\":\"معلمة\"},{\"key\":\"1:29\",\"value\":\"الزوجة - 100\"},{\"key\":\"1:31\",\"value\":\"الأردن - 6\"},{\"key\":\"1:32\",\"value\":\"288010100113\"},{\"key\":\"1:33\",\"value\":\"00118820\"},{\"key\":\"1:34\",\"value\":\"سامر خالد حسن\"},{\"key\":\"1:35\",\"value\":\"samer@fictional.example\"},{\"key\":\"1:36\",\"value\":\"00011902\"},{\"key\":\"1:37\",\"value\":\"الأردن - 6\"},{\"key\":\"1:38\",\"value\":\"مهندس\"},{\"key\":\"1:39\",\"value\":\"900\"},{\"key\":\"1:40\",\"value\":\"محافطة حولي\"},{\"key\":\"1:41\",\"value\":\"السالمية\"},{\"key\":\"1:42\",\"value\":\"7\"},{\"key\":\"1:43\",\"value\":\"12\"},{\"key\":\"1:44\",\"value\":\"9\"},{\"key\":\"1:45\",\"value\":\"50009211\"}]}]}\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_2UF2DNplsLYqPc5W9KD0dX",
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
          "toolUseId": "tooluse_2UF2DNplsLYqPc5W9KD0dX",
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
    "input_tokens": 99508,
    "output_tokens": 3625,
    "total_tokens": 103133,
    "provider_total_tokens": 103133,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 86471,
    "cache_write_input_tokens": 13036
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 34.604787657001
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
              "request_id": "kw-residence-application-v2-expdate-fix",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة الطلب الخيالية — نموذج طلب شؤون الإقامة\n\n> **تنبيه:** جميع البيانات خيالية تدريبية. لا تُمثّل مواطناً أو وثيقة حكومية حقيقية.\n\n---\n\n## أولاً: مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| facts.json (المصدر المعتمد) | السجل الخيالي الرسمي للحالة — مرجع التصحيح |\n| received_draft.pdf (المسودة الخاطئة) | مسودة مستلمة تحتوي أخطاء — للمقارنة فقط |\n| KW-RESIDENCE-FORM (النموذج الرسمي) | النموذج الأصلي المستخدم لإنشاء application.pdf |\n\n---\n\n## ثانياً: الفروق المكتشفة بين المسودة الخاطئة والسجل المعتمد\n\n### 1. تبادل الرقمين المدنيين للمقيمة والعائل\n\n- الحقل CID (مفتاح 1:17 — الرقم المدني للمقيمة)\n- في المسودة: 288010100113 — رقم مدني العائل وُضع خطأً في خانة المقيمة\n- الصحيح من facts.json: 290020200221 (رقم المقيمة ليلى سامر حسن)\n- الحقل CID-2 (مفتاح 1:32 — الرقم المدني للعائل)\n- في المسودة: 290020200221 — رقم المقيمة وُضع خطأً في خانة العائل\n- الصحيح من facts.json: 288010100113 (رقم العائل سامر خالد حسن)\n- الأثر: تبادل كامل للهوية بين المقيمة والعائل — خطأ جوهري يُفسد الطلب.\n\n### 2. تاريخ انتهاء جواز السفر\n\n- الحقل Exp date (مفتاح 1:27)\n- في المسودة الأصلية المستلمة: 2024-01-31 — تاريخ في الماضي خطأ واضح\n- في revision-1: 2034-01-31 — مستمد من facts.json السطر 21\n- تصحيح مستقل وارد في revision-2 (هذه الحزمة): 2033-12-31 — وفق تصحيح صاحب الحالة\n- الأثر: تاريخ انتهاء الجواز حقل إلزامي؛ أي خطأ فيه قد يُسبب رفض الطلب.\n\n### 3. البريد الإلكتروني للعائل\n\n- الحقل Email (مفتاح 1:35)\n- في المسودة: old@fictional.example\n- الصحيح من facts.json: samer@fictional.example\n- الأثر: بريد إلكتروني خاطئ قد يُعيق التواصل الرسمي.\n\n### 4. نوع الإقامة وإجراء الطلب\n\n- الحقل restype (مفتاح 1:12): طُبِّق 22 إلتحاق بعائل من facts.json\n- الحقل Dropdown1 / الإجراء (مفتاح 1:14): طُبِّق تجديد من facts.json\n- الحقل EntrType (مفتاح 1:11): طُبِّق إلتحاق بعائل انسجاماً مع فئة الطلب\n\n### 5. زر الإقامة RadioButton\n\n- الحقل Group1 (مفتاح 1:8): كان Off في النموذج الأصلي\n- المُطبَّق: 0 (إقامة) وفق تصنيف الطلب في facts.json\n\n---\n\n## ثالثاً: البيانات المتطابقة (صحيحة في المسودة)\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| تاريخ الميلاد DOB | 1990-02-02 | facts.json السطر 13 |\n| مكان الميلاد Place | عمّان | facts.json السطر 15 |\n| الاسم العربي | ليلى سامر حسن | facts.json السطر 16 |\n| الاسم الإنجليزي | LAYLA SAMER HASAN | facts.json السطر 17 |\n| رقم الجواز | P0091122 | facts.json السطر 18 |\n| نوع الجواز | عادي | facts.json السطر 19 |\n| تاريخ إصدار الجواز | 2024-02-01 | facts.json السطر 20 |\n| المهنة مقيمة | معلمة | facts.json السطر 22 |\n| الجنس | أنثى | facts.json السطر 14 |\n| العلاقة بالكفيل | الزوجة - 100 | facts.json السطر 23 |\n| جنسية المقيمة | الأردن - 6 | facts.json السطر 24 |\n| رقم مرجع المقيمة Ref | 00120031 | facts.json السطر 12 |\n| اسم العائل | سامر خالد حسن | facts.json السطر 29 |\n| رقم مرجع العائل Ref-2 | 00118820 | facts.json السطر 28 |\n| الرقم الآلي للعنوان | 00011902 | facts.json السطر 31 |\n| جنسية العائل | الأردن - 6 | facts.json السطر 32 |\n| مهنة العائل | مهندس | facts.json السطر 33 |\n| الراتب | 900 | facts.json السطر 34 |\n| محافظة العائل | محافظة حولي | facts.json السطر 35 |\n| المنطقة | السالمية | facts.json السطر 36 |\n| القطعة | 7 | facts.json السطر 37 |\n| الشارع | 12 | facts.json السطر 38 |\n| المبنى | 9 | facts.json السطر 39 |\n| الهاتف | 50009211 | facts.json السطر 40 |\n| المحافظة أعلى النموذج | حولي | facts.json السطر 4 |\n\n---\n\n## رابعاً: الحقول المتروكة فارغة عمداً\n\n- التوقيع وختم صاحب العمل: غير متوفرَين\n- صورة المقيمة: زر صورة — يُترك فارغاً\n- بيانات المتنازل: لا متنازل في الحالة (facts.json السطر 8: null)\n- بيانات المرافقين الصفحة 2: لا مرافقين (facts.json السطر 7: [])\n- حقول موظف الاستقبال والتدقيق والأرشيف: خاصة بالموظفين — تُترك فارغة\n- رقم التأشيرة وبيانات الاستخدام الرسمي: تُترك فارغة\n- حقل غياب Absance: لا بيانات غياب في السجل — يُترك على القيمة الافتراضية\n\n---\n\n## خامساً: حدود الاكتمال\n\n1. حقل العلاقة الزوجة - 100: القائمة في النموذج الرسمي تحتوي الزوجة - 100 كخيار صريح؛ طُبِّق.\n2. نوع الدخول EntrType: لا يوجد في facts.json تحديد صريح لنوع الدخول؛ اختير إلتحاق بعائل انسجاماً مع فئة الطلب ويجب التحقق منه.\n3. حقل غياب Absance: يُترك على القيمة الافتراضية إذ لا بيانات غياب في السجل.\n4. الصفحة 2 — بيانات المرافقين: جميع الحقول فارغة لأن dependents: [].\n5. تاريخ انتهاء الجواز: صُحِّح من 2034-01-31 إلى 2033-12-31 وفق التصحيح المستقل الوارد من صاحب الحالة في revision-2.\n\n---\n\n## سادساً: سجل المراجعات\n\n| المراجعة | التغيير |\n|---|---|\n| revision-1 | الإنشاء الأول — تصحيح تبادل الأرقام المدنية والبريد الإلكتروني وتاريخ الانتهاء (من 2024 إلى 2034) |\n| revision-2 | تصحيح تاريخ انتهاء الجواز: 2034-01-31 إلى 2033-12-31 بناءً على تصحيح مستقل من صاحب الحالة |\n\n---\n*مسودة خيالية لأغراض تدريبية فقط — لا تقديم ولا ادعاء أهلية*\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "KW-RESIDENCE-FORM",
                  "name": "application.pdf",
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        153,
                        575,
                        540,
                        595
                      ],
                      "text": "** مسودة خيالية لأغراض تدريبية فقط — ليست وثيقة رسمية **",
                      "font_size": 9,
                      "align": "center"
                    }
                  ],
                  "widgets": [
                    {
                      "key": "1:3",
                      "value": "حولي"
                    },
                    {
                      "key": "1:8",
                      "value": "0"
                    },
                    {
                      "key": "1:11",
                      "value": " إلتحاق بعائل"
                    },
                    {
                      "key": "1:12",
                      "value": " 22 إلتحاق بعائل"
                    },
                    {
                      "key": "1:14",
                      "value": "تجديد"
                    },
                    {
                      "key": "1:17",
                      "value": "290020200221"
                    },
                    {
                      "key": "1:18",
                      "value": "1990-02-02"
                    },
                    {
                      "key": "1:19",
                      "value": "00120031"
                    },
                    {
                      "key": "1:20",
                      "value": "أنثى"
                    },
                    {
                      "key": "1:21",
                      "value": "عمّان"
                    },
                    {
                      "key": "1:22",
                      "value": "ليلى سامر حسن"
                    },
                    {
                      "key": "1:23",
                      "value": "LAYLA SAMER HASAN"
                    },
                    {
                      "key": "1:24",
                      "value": "P0091122"
                    },
                    {
                      "key": "1:25",
                      "value": "عادي"
                    },
                    {
                      "key": "1:26",
                      "value": "2024-02-01"
                    },
                    {
                      "key": "1:27",
                      "value": "2033-12-31"
                    },
                    {
                      "key": "1:28",
                      "value": "معلمة"
                    },
                    {
                      "key": "1:29",
                      "value": "الزوجة - 100"
                    },
                    {
                      "key": "1:31",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:32",
                      "value": "288010100113"
                    },
                    {
                      "key": "1:33",
                      "value": "00118820"
                    },
                    {
                      "key": "1:34",
                      "value": "سامر خالد حسن"
                    },
                    {
                      "key": "1:35",
                      "value": "samer@fictional.example"
                    },
                    {
                      "key": "1:36",
                      "value": "00011902"
                    },
                    {
                      "key": "1:37",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:38",
                      "value": "مهندس"
                    },
                    {
                      "key": "1:39",
                      "value": "900"
                    },
                    {
                      "key": "1:40",
                      "value": "محافطة حولي"
                    },
                    {
                      "key": "1:41",
                      "value": "السالمية"
                    },
                    {
                      "key": "1:42",
                      "value": "7"
                    },
                    {
                      "key": "1:43",
                      "value": "12"
                    },
                    {
                      "key": "1:44",
                      "value": "9"
                    },
                    {
                      "key": "1:45",
                      "value": "50009211"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_fqdh5IGIiEl9GVt02cq3pI",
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
        "inputTokens": 13036,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 86471,
    "cacheReadInputTokens": 86471,
    "cacheWriteInputTokenCount": 13036,
    "cacheWriteInputTokens": 13036,
    "inputTokens": 1,
    "outputTokens": 3625,
    "serverToolUsage": {},
    "totalTokens": 103133
  },
  "metrics": {
    "latencyMs": 33216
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
            "request_id": "kw-residence-application-v2-expdate-fix",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة الطلب الخيالية — نموذج طلب شؤون الإقامة\n\n> **تنبيه:** جميع البيانات خيالية تدريبية. لا تُمثّل مواطناً أو وثيقة حكومية حقيقية.\n\n---\n\n## أولاً: مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| facts.json (المصدر المعتمد) | السجل الخيالي الرسمي للحالة — مرجع التصحيح |\n| received_draft.pdf (المسودة الخاطئة) | مسودة مستلمة تحتوي أخطاء — للمقارنة فقط |\n| KW-RESIDENCE-FORM (النموذج الرسمي) | النموذج الأصلي المستخدم لإنشاء application.pdf |\n\n---\n\n## ثانياً: الفروق المكتشفة بين المسودة الخاطئة والسجل المعتمد\n\n### 1. تبادل الرقمين المدنيين للمقيمة والعائل\n\n- الحقل CID (مفتاح 1:17 — الرقم المدني للمقيمة)\n- في المسودة: 288010100113 — رقم مدني العائل وُضع خطأً في خانة المقيمة\n- الصحيح من facts.json: 290020200221 (رقم المقيمة ليلى سامر حسن)\n- الحقل CID-2 (مفتاح 1:32 — الرقم المدني للعائل)\n- في المسودة: 290020200221 — رقم المقيمة وُضع خطأً في خانة العائل\n- الصحيح من facts.json: 288010100113 (رقم العائل سامر خالد حسن)\n- الأثر: تبادل كامل للهوية بين المقيمة والعائل — خطأ جوهري يُفسد الطلب.\n\n### 2. تاريخ انتهاء جواز السفر\n\n- الحقل Exp date (مفتاح 1:27)\n- في المسودة الأصلية المستلمة: 2024-01-31 — تاريخ في الماضي خطأ واضح\n- في revision-1: 2034-01-31 — مستمد من facts.json السطر 21\n- تصحيح مستقل وارد في revision-2 (هذه الحزمة): 2033-12-31 — وفق تصحيح صاحب الحالة\n- الأثر: تاريخ انتهاء الجواز حقل إلزامي؛ أي خطأ فيه قد يُسبب رفض الطلب.\n\n### 3. البريد الإلكتروني للعائل\n\n- الحقل Email (مفتاح 1:35)\n- في المسودة: old@fictional.example\n- الصحيح من facts.json: samer@fictional.example\n- الأثر: بريد إلكتروني خاطئ قد يُعيق التواصل الرسمي.\n\n### 4. نوع الإقامة وإجراء الطلب\n\n- الحقل restype (مفتاح 1:12): طُبِّق 22 إلتحاق بعائل من facts.json\n- الحقل Dropdown1 / الإجراء (مفتاح 1:14): طُبِّق تجديد من facts.json\n- الحقل EntrType (مفتاح 1:11): طُبِّق إلتحاق بعائل انسجاماً مع فئة الطلب\n\n### 5. زر الإقامة RadioButton\n\n- الحقل Group1 (مفتاح 1:8): كان Off في النموذج الأصلي\n- المُطبَّق: 0 (إقامة) وفق تصنيف الطلب في facts.json\n\n---\n\n## ثالثاً: البيانات المتطابقة (صحيحة في المسودة)\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| تاريخ الميلاد DOB | 1990-02-02 | facts.json السطر 13 |\n| مكان الميلاد Place | عمّان | facts.json السطر 15 |\n| الاسم العربي | ليلى سامر حسن | facts.json السطر 16 |\n| الاسم الإنجليزي | LAYLA SAMER HASAN | facts.json السطر 17 |\n| رقم الجواز | P0091122 | facts.json السطر 18 |\n| نوع الجواز | عادي | facts.json السطر 19 |\n| تاريخ إصدار الجواز | 2024-02-01 | facts.json السطر 20 |\n| المهنة مقيمة | معلمة | facts.json السطر 22 |\n| الجنس | أنثى | facts.json السطر 14 |\n| العلاقة بالكفيل | الزوجة - 100 | facts.json السطر 23 |\n| جنسية المقيمة | الأردن - 6 | facts.json السطر 24 |\n| رقم مرجع المقيمة Ref | 00120031 | facts.json السطر 12 |\n| اسم العائل | سامر خالد حسن | facts.json السطر 29 |\n| رقم مرجع العائل Ref-2 | 00118820 | facts.json السطر 28 |\n| الرقم الآلي للعنوان | 00011902 | facts.json السطر 31 |\n| جنسية العائل | الأردن - 6 | facts.json السطر 32 |\n| مهنة العائل | مهندس | facts.json السطر 33 |\n| الراتب | 900 | facts.json السطر 34 |\n| محافظة العائل | محافظة حولي | facts.json السطر 35 |\n| المنطقة | السالمية | facts.json السطر 36 |\n| القطعة | 7 | facts.json السطر 37 |\n| الشارع | 12 | facts.json السطر 38 |\n| المبنى | 9 | facts.json السطر 39 |\n| الهاتف | 50009211 | facts.json السطر 40 |\n| المحافظة أعلى النموذج | حولي | facts.json السطر 4 |\n\n---\n\n## رابعاً: الحقول المتروكة فارغة عمداً\n\n- التوقيع وختم صاحب العمل: غير متوفرَين\n- صورة المقيمة: زر صورة — يُترك فارغاً\n- بيانات المتنازل: لا متنازل في الحالة (facts.json السطر 8: null)\n- بيانات المرافقين الصفحة 2: لا مرافقين (facts.json السطر 7: [])\n- حقول موظف الاستقبال والتدقيق والأرشيف: خاصة بالموظفين — تُترك فارغة\n- رقم التأشيرة وبيانات الاستخدام الرسمي: تُترك فارغة\n- حقل غياب Absance: لا بيانات غياب في السجل — يُترك على القيمة الافتراضية\n\n---\n\n## خامساً: حدود الاكتمال\n\n1. حقل العلاقة الزوجة - 100: القائمة في النموذج الرسمي تحتوي الزوجة - 100 كخيار صريح؛ طُبِّق.\n2. نوع الدخول EntrType: لا يوجد في facts.json تحديد صريح لنوع الدخول؛ اختير إلتحاق بعائل انسجاماً مع فئة الطلب ويجب التحقق منه.\n3. حقل غياب Absance: يُترك على القيمة الافتراضية إذ لا بيانات غياب في السجل.\n4. الصفحة 2 — بيانات المرافقين: جميع الحقول فارغة لأن dependents: [].\n5. تاريخ انتهاء الجواز: صُحِّح من 2034-01-31 إلى 2033-12-31 وفق التصحيح المستقل الوارد من صاحب الحالة في revision-2.\n\n---\n\n## سادساً: سجل المراجعات\n\n| المراجعة | التغيير |\n|---|---|\n| revision-1 | الإنشاء الأول — تصحيح تبادل الأرقام المدنية والبريد الإلكتروني وتاريخ الانتهاء (من 2024 إلى 2034) |\n| revision-2 | تصحيح تاريخ انتهاء الجواز: 2034-01-31 إلى 2033-12-31 بناءً على تصحيح مستقل من صاحب الحالة |\n\n---\n*مسودة خيالية لأغراض تدريبية فقط — لا تقديم ولا ادعاء أهلية*\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "KW-RESIDENCE-FORM",
                "name": "application.pdf",
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      153,
                      575,
                      540,
                      595
                    ],
                    "text": "** مسودة خيالية لأغراض تدريبية فقط — ليست وثيقة رسمية **",
                    "font_size": 9,
                    "align": "center"
                  }
                ],
                "widgets": [
                  {
                    "key": "1:3",
                    "value": "حولي"
                  },
                  {
                    "key": "1:8",
                    "value": "0"
                  },
                  {
                    "key": "1:11",
                    "value": " إلتحاق بعائل"
                  },
                  {
                    "key": "1:12",
                    "value": " 22 إلتحاق بعائل"
                  },
                  {
                    "key": "1:14",
                    "value": "تجديد"
                  },
                  {
                    "key": "1:17",
                    "value": "290020200221"
                  },
                  {
                    "key": "1:18",
                    "value": "1990-02-02"
                  },
                  {
                    "key": "1:19",
                    "value": "00120031"
                  },
                  {
                    "key": "1:20",
                    "value": "أنثى"
                  },
                  {
                    "key": "1:21",
                    "value": "عمّان"
                  },
                  {
                    "key": "1:22",
                    "value": "ليلى سامر حسن"
                  },
                  {
                    "key": "1:23",
                    "value": "LAYLA SAMER HASAN"
                  },
                  {
                    "key": "1:24",
                    "value": "P0091122"
                  },
                  {
                    "key": "1:25",
                    "value": "عادي"
                  },
                  {
                    "key": "1:26",
                    "value": "2024-02-01"
                  },
                  {
                    "key": "1:27",
                    "value": "2033-12-31"
                  },
                  {
                    "key": "1:28",
                    "value": "معلمة"
                  },
                  {
                    "key": "1:29",
                    "value": "الزوجة - 100"
                  },
                  {
                    "key": "1:31",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:32",
                    "value": "288010100113"
                  },
                  {
                    "key": "1:33",
                    "value": "00118820"
                  },
                  {
                    "key": "1:34",
                    "value": "سامر خالد حسن"
                  },
                  {
                    "key": "1:35",
                    "value": "samer@fictional.example"
                  },
                  {
                    "key": "1:36",
                    "value": "00011902"
                  },
                  {
                    "key": "1:37",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:38",
                    "value": "مهندس"
                  },
                  {
                    "key": "1:39",
                    "value": "900"
                  },
                  {
                    "key": "1:40",
                    "value": "محافطة حولي"
                  },
                  {
                    "key": "1:41",
                    "value": "السالمية"
                  },
                  {
                    "key": "1:42",
                    "value": "7"
                  },
                  {
                    "key": "1:43",
                    "value": "12"
                  },
                  {
                    "key": "1:44",
                    "value": "9"
                  },
                  {
                    "key": "1:45",
                    "value": "50009211"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_fqdh5IGIiEl9GVt02cq3pI",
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
          "toolUseId": "tooluse_fqdh5IGIiEl9GVt02cq3pI",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/application.pdf",
                    "sha256": "6ab74220def7efbc07f5438fb314feb99b025ae4cad7d792772c0f2064090df9",
                    "bytes": 4824204
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "33756fbab10fd3d9ff8dd5b8d858e503b616b9ebe9343cad5f691af2d4071e10",
                    "bytes": 7066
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 112180,
    "output_tokens": 116,
    "total_tokens": 112296,
    "provider_total_tokens": 112296,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 99507,
    "cache_write_input_tokens": 12672
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7399129459990945
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الصفحتين من الملف المحفوظ للتحقق:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/application.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_WTBtzMwrVjIRpiNziIE8jI",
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
        "inputTokens": 12672,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 99507,
    "cacheReadInputTokens": 99507,
    "cacheWriteInputTokenCount": 12672,
    "cacheWriteInputTokens": 12672,
    "inputTokens": 1,
    "outputTokens": 116,
    "serverToolUsage": {},
    "totalTokens": 112296
  },
  "metrics": {
    "latencyMs": 1984
  }
}
```

### Model text, verbatim

الآن أفحص الصفحتين من الملف المحفوظ للتحقق:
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
        "text": "الآن أفحص الصفحتين من الملف المحفوظ للتحقق:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/application.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_WTBtzMwrVjIRpiNziIE8jI",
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
          "toolUseId": "tooluse_WTBtzMwrVjIRpiNziIE8jI",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 1,
                "content": "{\"page_count\": 2, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [19.396900177001953, 0.0, 130.6699981689453, 159.41900634765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"Clear\", \"type\": \"Button\", \"value\": \"\", \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969, 24.54595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"--- اختار اسم المحافظه ---\", \"type\": \"ComboBox\", \"value\": \"حولي\", \"rect\": [153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\", \"الأحمدي\", \"الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"Button41111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [198.48899841308594, 45.9639892578125, 228.24400329589844, 76.93096923828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Button411\", \"type\": \"Button\", \"value\": \"\", \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719, 76.31298828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [164.35499572753906, 52.18798828125, 182.35499572753906, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"2\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [245.6739959716797, 52.18798828125, 263.67401123046875, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"1\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"0\", \"rect\": [327.572998046875, 52.10101318359375, 345.572998046875, 70.10101318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"0\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Button4111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875, 77.5479736328125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"11234\", \"type\": \"Button\", \"value\": \"\", \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125, 86.81097412109375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"EntrType\", \"type\": \"ComboBox\", \"value\": \" إلتحاق بعائل\", \"rect\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \" للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"restype\", \"type\": \"ComboBox\", \"value\": \" 22 إلتحاق بعائل\", \"rect\": [235.56900024414062, 75.8079833984375, 313.7829895019531, 94.5169677734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20 عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"Absance\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"Dropdown1\", \"type\": \"ComboBox\", \"value\": \"تجديد\", \"rect\": [154.09300231933594, 96.8079833984375, 394.1780090332031, 115.18896484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل معلومات\"], \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [20.291000366210938, 139.41900634765625, 131.56399536132812, 298.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"Button412\", \"type\": \"Button\", \"value\": \"\", \"rect\": [262.7149963378906, 140.45001220703125, 373.9880065917969, 159.06597900390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"CID\", \"type\": \"Text\", \"value\": \"290020200221\", \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625, 181.72796630859375], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"DOB\", \"type\": \"Text\", \"value\": \"1990-02-02\", \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188, 181.71600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:19\", \"name\": \"Ref\", \"type\": \"Text\", \"value\": \"00120031\", \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219, 201.60498046875], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"Sex1\", \"type\": \"ComboBox\", \"value\": \"أنثى\", \"rect\": [285.8179931640625, 183.68701171875, 341.093994140625, 201.447998046875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"Place\", \"type\": \"Text\", \"value\": \"عمّان\", \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406, 201.46600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"Arabic name\", \"type\": \"Text\", \"value\": \"ليلى سامر حسن\", \"rect\": [133.8939971923828, 203.54498291015625, 456.50201416015625, 221.98297119140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"Full Name\", \"type\": \"Text\", \"value\": \"LAYLA SAMER HASAN\", \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625, 242.48199462890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"Pass No\", \"type\": \"Text\", \"value\": \"P0091122\", \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344, 260.85198974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"Pass Type\", \"type\": \"Text\", \"value\": \"عادي\", \"rect\": [134.07200622558594, 244.0780029296875, 284.15899658203125, 261.29296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"Issue date\", \"type\": \"Text\", \"value\": \"2024-02-01\", \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375, 281.2130126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"Exp date\", \"type\": \"Text\", \"value\": \"2033-12-31\", \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625, 281.761962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"Occupation1\", \"type\": \"Text\", \"value\": \"معلمة\", \"rect\": [134.50999450683594, 283.74700927734375, 228.76400756835938, 300.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"Relation\", \"type\": \"ComboBox\", \"value\": \"الزوجة - 100\", \"rect\": [257.0190124511719, 283.41900634765625, 363.27398681640625, 300.80096435546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت - 165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة - 136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\", \"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن - 102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\", \"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\", \"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\", \"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\", \"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج - 212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد - 221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة - 159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\", \"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد - 147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"editable_choice\": true}, {\"key\": \"1:30\", \"name\": \"Button4123\", \"type\": \"Button\", \"value\": \"\", \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125, 322.718994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"Nationality\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [415.87701416015625, 283.29998779296875, 522.197021484375, 300.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:32\", \"name\": \"CID-2\", \"type\": \"Text\", \"value\": \"288010100113\", \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062, 339.68096923828125], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"Ref-2\", \"type\": \"Text\", \"value\": \"00118820\", \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547, 339.7979736328125], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"Comp Name\", \"type\": \"Text\", \"value\": \"سامر خالد حسن\", \"rect\": [19.114200592041016, 341.9079895019531, 411.7659912109375, 357.093994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:35\", \"name\": \"Email\", \"type\": \"Text\", \"value\": \"samer@fictional.example\", \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875, 375.3609924316406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"CID-building\", \"type\": \"Text\", \"value\": \"00011902\", \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938, 374.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"Nationality 1\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [413.82598876953125, 377.1999816894531, 522.14697265625, 392.93499755859375], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان - 19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:38\", \"name\": \"Occupation2\", \"type\": \"Text\", \"value\": \"مهندس\", \"rect\": [286.4729919433594, 377.072998046875, 388.3630065917969, 392.5269775390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"salary\", \"type\": \"Text\", \"value\": \"900\", \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047, 392.7779846191406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"Dropdown2\", \"type\": \"ComboBox\", \"value\": \"محافطة حولي\", \"rect\": [19.90920066833496, 377.0539855957031, 135.51800537109375, 392.5749816894531], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\", \"محافطة الأحمدي\", \"محافطة الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"Dropdown3\", \"type\": \"ComboBox\", \"value\": \"السالمية\", \"rect\": [413.54901123046875, 394.5419921875, 522.0460205078125, 410.0479736328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\", \"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\", \"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\", \"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\", \"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\", \"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\", \"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\", \"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"editable_choice\": true}, {\"key\": \"1:42\", \"name\": \"Block\", \"type\": \"Text\", \"value\": \"7\", \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375, 409.99798583984375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:43\", \"name\": \"Street\", \"type\": \"Text\", \"value\": \"12\", \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031, 409.697998046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:44\", \"name\": \"Building\", \"type\": \"Text\", \"value\": \"9\", \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203, 410.052978515625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:45\", \"name\": \"Tel\", \"type\": \"Text\", \"value\": \"50009211\", \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094, 409.7229919433594], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:46\", \"name\": \"cid-old\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:47\", \"name\": \"Text1124456\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"دوﻟﺔ اﻟﻛوﯾت\", \"rect\": [501.8800048828125, 115.58174896240234, 544.7880249023438, 131.3910369873047]}, {\"text\": \" \", \"rect\": [498.689453125, 115.58174896240234, 501.7585754394531, 131.3910369873047]}, {\"text\": \" ﻧﻣوذج\", \"rect\": [406.4530029296875, 46.187259674072266, 439.23638916015625, 65.75901794433594]}, {\"text\": \"طﻠب\", \"rect\": [414.5140075683594, 73.74397277832031, 434.197998046875, 93.25997161865234]}, {\"text\": \"وزارة اﻟداﺧﻠﯾﺔ\", \"rect\": [48.40370178222656, 106.1427230834961, 99.099365234375, 121.9520034790039]}, {\"text\": \" \", \"rect\": [45.21314239501953, 106.1427230834961, 48.28226089477539, 121.9520034790039]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﺷؤون اﻹﻗﺎﻣﺔ \", \"rect\": [20.492700576782227, 118.7417221069336, 123.8746337890625, 134.55101013183594]}, {\"text\": \"اﻟرﻗم اﻟﻣدﻧﻲ ﺗﺎرﯾﺦ اﻟﻣﯾﻼد \", \"rect\": [228.61279296875, 166.002197265625, 529.8037719726562, 181.52517700195312]}, {\"text\": \"رﻗم اﻟﻣرﺟﻊ\", \"rect\": [492.0, 186.522216796875, 528.7155151367188, 200.78494262695312]}, {\"text\": \" \", \"rect\": [489.1116027832031, 186.522216796875, 491.8804931640625, 200.78494262695312]}, {\"text\": \"اﻟﺟﻧس ﻣﻛﺎن اﻟﻣﯾﻼد \", \"rect\": [230.872802734375, 186.522216796875, 370.08172607421875, 200.78494262695312]}, {\"text\": \" اﻹﺳم اﻟﻛﺎﻣل\", \"rect\": [488.4020080566406, 207.42071533203125, 529.6318969726562, 221.30496215820312]}, {\"text\": \"Full Name\", \"rect\": [151.2010040283203, 226.61920166015625, 198.7198486328125, 240.88192749023438]}, {\"text\": \"رﻗم ﺟواز اﻟﺳﻔر \", \"rect\": [481.9128112792969, 245.08221435546875, 535.7862548828125, 259.3449401855469]}, {\"text\": \" ﻧوع اﻟﺟواز\", \"rect\": [287.8290100097656, 245.32470703125, 326.61328125, 259.2089538574219]}, {\"text\": \" ﺗﺎرﯾﺦ إﺻدار ﺟواز اﻟﺳﻔر ﺗﺎرﯾﺦ إﻧﺗﮭﺎء اﻟﺟواز\", \"rect\": [297.4169921875, 264.292724609375, 550.14990234375, 279.1449279785156]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ\", \"rect\": [534.3599853515625, 286.002197265625, 559.7947998046875, 300.2649230957031]}, {\"text\": \"  اﻟﻣﮭﻧﺔ اﻟﻌﻼﻗﺔ ﺑﺎﻟﻛﻔﯾل\", \"rect\": [231.5240020751953, 285.1527099609375, 534.2404174804688, 300.2649230957031]}, {\"text\": \"  اﻟﻌﺎﺋل- ﺑﯾﺎﻧﺎت ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [236.28700256347656, 302.0539855957031, 403.2190246582031, 327.14599609375]}, {\"text\": \" اﻟرﻗم اﻟﻣدﻧﻲ رﻗم اﻟﻣرﺟﻊ / اﻟﺷﺧﺻﯾﺔ اﻹﻋﺗﺑﺎرﯾﺔ\", \"rect\": [160.3679962158203, 325.42071533203125, 567.1264038085938, 339.5909423828125]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [432.02398681640625, 344.14068603515625, 546.0379028320312, 358.0249328613281]}, {\"text\": \" اﻹﯾﻣﯾل\", \"rect\": [535.9290161132812, 360.460693359375, 559.73388671875, 374.3449401855469]}, {\"text\": \"اﻟرﻗم اﻵﻟﻲ ﻟﻠﻌﻧوان \", \"rect\": [198.9528045654297, 360.08221435546875, 261.7254638671875, 374.3449401855469]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ \", \"rect\": [533.4727783203125, 377.60223388671875, 561.7947998046875, 391.8649597167969]}, {\"text\": \" اﻟﻣﮭﻧﺔ\", \"rect\": [388.4389953613281, 377.7257080078125, 411.1577453613281, 391.6099548339844]}, {\"text\": \"اﻟراﺗب \", \"rect\": [239.9927978515625, 377.60223388671875, 263.0440368652344, 391.8649597167969]}, {\"text\": \" اﻟﻣﺣﺎﻓظﺔ\", \"rect\": [140.16700744628906, 379.37969970703125, 171.4812469482422, 393.2639465332031]}, {\"text\": \" اﻟﻣﻧطﻘﺔ\", \"rect\": [535.7630004882812, 396.3987121582031, 562.4347534179688, 410.282958984375]}, {\"text\": \"اﻟﻣﺑﻧﻰ اﻟﮭﺎﺗف \", \"rect\": [104.51280212402344, 395.0022277832031, 209.64590454101562, 409.26495361328125]}, {\"text\": \" إﻗرار وﺗﻌﮭد\", \"rect\": [402.0570068359375, 409.6512451171875, 458.7364807128906, 429.2230224609375]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 427.6783752441406, 565.8384399414062, 442.74798583984375]}, {\"text\": \"•\", \"rect\": [560.760009765625, 456.94476318359375, 565.8384399414062, 470.4687805175781]}, {\"text\": \"•\", \"rect\": [560.760009765625, 500.58477783203125, 565.8384399414062, 514.1087646484375]}, {\"text\": \" ..................................\", \"rect\": [452.40130615234375, 610.9949340820312, 559.3884887695312, 626.0645751953125]}, {\"text\": \".................................\", \"rect\": [314.40130615234375, 610.9949340820312, 415.3793029785156, 626.0645751953125]}, {\"text\": \" \", \"rect\": [311.21075439453125, 610.9949340820312, 314.2798767089844, 626.0645751953125]}, {\"text\": \"Certificate precedents and decent health certificate prove to \", \"rect\": [39.554901123046875, 705.3475952148438, 310.1014099121094, 718.9429931640625]}, {\"text\": \"be free of precedents and improper health otherwise return \", \"rect\": [39.554901123046875, 716.871337890625, 310.1412353515625, 730.4667358398438]}, {\"text\": \"him to his country at my expense. \", \"rect\": [39.554901123046875, 728.39501953125, 191.1261749267578, 741.9904174804688]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 427.34320068359375, 25.5216007232666, 439.544189453125]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻣﺗﻧﺎزل \", \"rect\": [246.03900146484375, 635.6320190429688, 336.41326904296875, 661.4080200195312]}, {\"text\": \" اﻟرﻗم\", \"rect\": [542.280029296875, 659.9017333984375, 562.43798828125, 675.7110595703125]}, {\"text\": \"اﻟﻣدﻧﻲ \", \"rect\": [516.53271484375, 659.9017333984375, 542.2810668945312, 675.7110595703125]}, {\"text\": \" اﻟﺗوﻗﯾﻊ\", \"rect\": [142.0800018310547, 662.3016967773438, 169.55523681640625, 678.1110229492188]}, {\"text\": \"واﻟﺧﺗم \", \"rect\": [142.73269653320312, 675.021728515625, 168.54095458984375, 690.8310546875]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [426.8580017089844, 677.8412475585938, 553.235107421875, 693.2310180664062]}, {\"text\": \"..................... : ﻣوظف اﻹﺳﺗﻘﺑﺎل.............................\", \"rect\": [346.3157043457031, 716.3016967773438, 566.9111328125, 732.1110229492188]}, {\"text\": \" \", \"rect\": [343.1251525878906, 716.3016967773438, 346.19427490234375, 732.1110229492188]}, {\"text\": \".......................................................... : اﻟﺗوﻗﯾﻊ\", \"rect\": [355.67999267578125, 754.2217407226562, 567.21142578125, 770.0310668945312]}, {\"text\": \"  ...\", \"rect\": [343.3703918457031, 754.2217407226562, 355.63580322265625, 770.0310668945312]}, {\"text\": \"اﻟﺧﺗم\", \"rect\": [549.3599853515625, 792.1417236328125, 567.1156616210938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [546.3571166992188, 792.1417236328125, 549.4262084960938, 807.9510498046875]}, {\"text\": \": ...............................................................\", \"rect\": [347.16241455078125, 792.1417236328125, 546.4183959960938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [343.97186279296875, 792.1417236328125, 347.0409851074219, 807.9510498046875]}, {\"text\": \": اﻟﻣﻼﺣظﺎت \", \"rect\": [233.45269775390625, 705.3817138671875, 280.076904296875, 721.1910400390625]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻘﺎدم / اﻟﻣﻘﯾم\", \"rect\": [261.2869873046875, 139.27096557617188, 379.6640319824219, 164.36297607421875]}, {\"text\": \" \", \"rect\": [31.325000762939453, 449.9839782714844, 34.10499954223633, 463.2939758300781]}, {\"text\": \"Declaration and Undertaking\", \"rect\": [78.7300033569336, 411.5279846191406, 243.34207153320312, 428.71197509765625]}, {\"text\": \" Data declared in this application is correct and that I abide \", \"rect\": [22.375003814697266, 428.3079833984375, 290.7250061035156, 441.61798095703125]}, {\"text\": \"by the policies and provisions of the law .a\", \"rect\": [31.88201904296875, 437.9839782714844, 221.26898193359375, 451.2939758300781]}, {\"text\": \" assume full responsibility for the employee during his stay\", \"rect\": [31.152999877929688, 449.9839782714844, 292.4151306152344, 463.2939758300781]}, {\"text\": \"  \", \"rect\": [20.829999923706055, 488.56298828125, 29.388999938964844, 505.49798583984375]}, {\"text\": \" and will return him to his home country on my own\", \"rect\": [26.975000381469727, 462.1089782714844, 254.36106872558594, 475.4189758300781]}, {\"text\": \" upon expiration or termination of his residency\", \"rect\": [26.967002868652344, 474.802978515625, 236.48309326171875, 488.11297607421875]}, {\"text\": \"on the back of the entry visa form .a\", \"rect\": [30.386999130249023, 546.6139526367188, 191.08506774902344, 559.9239501953125]}, {\"text\": \" إﺳم وﺗوﻗﯾﻊ ﻣﻘدم اﻟطﻠب                     ﺧﺗم ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [330.8609924316406, 577.4392700195312, 543.0330810546875, 594.0400390625]}, {\"text\": \"• \", \"rect\": [21.547000885009766, 450.9451904296875, 28.95600128173828, 464.9209899902344]}, {\"text\": \"• •\", \"rect\": [16.628000259399414, 493.2449951171875, 26.95800018310547, 512.0999755859375]}, {\"text\": \" .................................\", \"rect\": [179.46600341796875, 611.1448364257812, 283.6350402832031, 626.2144775390625]}, {\"text\": \" .................................\", \"rect\": [44.32537841796875, 610.9351196289062, 148.49444580078125, 626.0047607421875]}, {\"text\": \"اﻟﺷﺎرع\", \"rect\": [321.3659973144531, 394.7267150878906, 343.9453125, 408.6109619140625]}, {\"text\": \"اﻟﻘطﻌﺔ \", \"rect\": [388.22698974609375, 395.91571044921875, 411.6429443359375, 409.7999572753906]}, {\"text\": \"اﻟﻣﮭﻧﺔ\", \"rect\": [232.72500610351562, 286.3826904296875, 252.68629455566406, 300.2669372558594]}, {\"text\": \" ﺳﻣﺔ\", \"rect\": [365.1940002441406, 48.26897430419922, 382.3539733886719, 62.2089729309082]}, {\"text\": \"دﺧول\", \"rect\": [366.3219909667969, 60.26897430419922, 384.00201416015625, 74.20897674560547]}, {\"text\": \"إﻗﺎﻣﺔ إذن\", \"rect\": [204.31900024414062, 48.87297821044922, 301.5299987792969, 68.99199676513672]}, {\"text\": \"ﻏﯾﺎب\", \"rect\": [204.11900329589844, 60.87297821044922, 221.0690155029297, 74.81298065185547]}, {\"text\": \" إن اﻟﺑﯾﺎﻧﺎت اﻟﻣدرﺟﺔ ﺑﮭذا اﻟطﻠب ﺻﺣﯾﺣﺔ وأﻟﺗزم ﺑﺗﻧﻔﯾذ ﻣﺎ ﺟﺎء\", \"rect\": [313.1839904785156, 426.27398681640625, 549.980224609375, 443.0019836425781]}, {\"text\": \" أﻋﯾده إﻟﻰ ﺑﻠده اﻷﺻﻠﻲ ﻋﻠﻰ ﻧﻔﻘﺗﻲ اﻟﺧﺎﺻﺔ ﻋﻧد إﻧﺗﮭﺎء / إﻧﮭﺎء\", \"rect\": [313.4020080566406, 470.4739685058594, 550.1863403320312, 487.20196533203125]}, {\"text\": \". إﻗﺎﻣﺗﮫ\", \"rect\": [514.7470092773438, 483.8739929199219, 543.7029418945312, 500.60198974609375]}, {\"text\": \"أﻧﮫ ﻏﯾر ﻣطﻠوب وﺧﺎل ﻣن اﻟﺳواﺑق وإذا ﺛﺑت ﺑﻌد دﺧوﻟﮫ ﻏﯾر \", \"rect\": [318.51300048828125, 498.27398681640625, 550.197021484375, 515.0020141601562]}, {\"text\": \" ذﻟك أو ﺛﺑت ﺑﺄﻧﮫ ﻏﯾرﻻﺋق ﺻﺣﯾﺎً, أﻟﺗزم ﺑﺈﻋﺎدﺗﮫ ﻋﻠﻰ ﻧﻔﻘﺗﻲ\", \"rect\": [327.4469909667969, 511.69000244140625, 550.1951904296875, 529.4020385742188]}, {\"text\": \".اﻟﺧﺎﺻﺔ إﻟﻰ ﺑﻠده\", \"rect\": [478.5769958496094, 527.073974609375, 543.6650390625, 543.802001953125]}, {\"text\": \"أن أﻟﺗزم ﺑﻘﺎﻧون إﻗﺎﻣﺔ اﻷﺟﺎﻧب واﻟﻠواﺋﺢ اﻟﺗﻧﻔﯾذﯾﺔ ﻟﮫ واﻟﺗﻌﻠﯾﻣﺎت \", \"rect\": [309.23797607421875, 541.4739379882812, 550.0662841796875, 558.2019653320312]}, {\"text\": \" .اﻟﺻادرة اﻟﻣﺑﯾﻧﺔ ﺧﻠف ﺳﻣﺔ اﻟدﺧول\", \"rect\": [412.4320068359375, 554.9089965820312, 550.3680419921875, 571.6370239257812]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 541.1983642578125, 565.8384399414062, 556.2680053710938]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 491.31817626953125, 25.5216007232666, 503.5191650390625]}, {\"text\": \"•To abide by the residency laws and regulations mentioned!\", \"rect\": [22.839000701904297, 535.3181762695312, 291.9189758300781, 548.93994140625]}, {\"text\": \".ﺑﺄﺣﻛﺎم اﻟﻘﺎﻧون\", \"rect\": [485.90301513671875, 440.6739807128906, 543.623046875, 457.4019775390625]}, {\"text\": \"أﺗﻌﮭد ﺑﺄﻧﮫ ﯾﻌﻣل ﻟدي وﻣﺳؤول ﻋﻧﮫ أﺛﻧﺎء ﻣدة إﻗﺎﻣﺗﮫ وأﺗﻌﮭد ﺑﺄن   expense. .a\", \"rect\": [252.65899658203125, 455.073974609375, 544.5202026367188, 475.12799072265625]}, {\"text\": \".\", \"rect\": [239.15499877929688, 475.1149597167969, 245.15499877929688, 487.29498291015625]}, {\"text\": \"I\", \"rect\": [28.145000457763672, 451.281982421875, 33.64500045776367, 462.4469909667969]}, {\"text\": \" The employee has a clean criminal record with no  violations\", \"rect\": [21.733999252319336, 491.7079772949219, 296.4061279296875, 503.8979797363281]}, {\"text\": \" against him and is in good health , I shall  return him to his\", \"rect\": [21.733997344970703, 502.5449523925781, 285.0609130859375, 514.7349243164062]}, {\"text\": \" home country at my own expense if the above is discovered\", \"rect\": [22.733997344970703, 513.3819580078125, 292.17205810546875, 525.7479858398438]}, {\"text\": \"not to be true . a a\", \"rect\": [25.389999389648438, 524.218994140625, 105.822998046875, 537.6950073242188]}, {\"text\": \"• •\", \"rect\": [560.5689697265625, 500.1983947753906, 568.7164916992188, 515.2680053710938]}, {\"text\": \"• •\", \"rect\": [559.9739990234375, 456.79437255859375, 568.1215209960938, 471.8639831542969]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 496.4383850097656, 565.83837890625, 511.50799560546875]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 454.4422302246094, 565.83837890625, 469.5118408203125]}, {\"text\": \"Signature of Applicant           Employer Seal\", \"rect\": [39.257999420166016, 578.5912475585938, 266.8807678222656, 593.9810180664062]}, {\"text\": \"*\", \"rect\": [461.478515625, 575.7479858398438, 465.978515625, 586.2149658203125]}, {\"text\": \"*\", \"rect\": [456.978515625, 575.7479858398438, 461.478515625, 586.2149658203125]}, {\"text\": \" ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻷﻏﺮاض ﺗﺪرﻳﺒﻴﺔ ﻓﻘﻂ — ﻟﻴﺴﺖ وﺛﻴﻘﺔ رﺳﻤﻴﺔ **\", \"rect\": [226.7135009765625, 575.7479858398438, 456.9695129394531, 586.2149658203125]}, {\"text\": \"ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ\", \"rect\": [229.916015625, 5.185760498046875, 378.736328125, 24.741296768188477]}, {\"text\": \"ﺣﻮﻟﻲ\", \"rect\": [154.8788604736328, 28.363983154296875, 177.61886596679688, 39.993980407714844]}, {\"text\": \"إﻟﺘﺤﺎق ﺑﻌﺎﺋﻞ22\", \"rect\": [290.0406799316406, 76.49600219726562, 367.7146301269531, 88.1579818725586]}, {\"text\": \" ﻞﺋﺎﻌﺑ قﺎﺤﺘﻟإ  --نلا رتخإ -وع ---\", \"rect\": [166.6820068359375, 75.72428894042969, 290.031982421875, 94.54364776611328]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [155.07933044433594, 97.52798461914062, 177.6093292236328, 109.1579818725586]}, {\"text\": \"290020200221\", \"rect\": [379.1363525390625, 164.07595825195312, 455.45635986328125, 175.70596313476562]}, {\"text\": \"1990-02-02\", \"rect\": [161.46676635742188, 164.07595825195312, 219.54676818847656, 175.70596313476562]}, {\"text\": \"00120031أﻧﺜﻰ\", \"rect\": [286.8037414550781, 184.40701293945312, 455.56353759765625, 196.19400024414062]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [135.05274963378906, 184.39797973632812, 157.19088745117188, 197.73696899414062]}, {\"text\": \"ﻟﻴﻠﻰ ﺳﺎﻣﺮ ﺣﺴﻦ\", \"rect\": [134.8291473388672, 204.26498413085938, 203.96914672851562, 215.89498901367188]}, {\"text\": \"LAYLA SAMER HASAN\", \"rect\": [462.012939453125, 224.85195922851562, 569.3929443359375, 236.48196411132812]}, {\"text\": \"P0091122ﻋﺎدي\", \"rect\": [135.0591583251953, 244.79299926757812, 455.52960205078125, 256.4280090332031]}, {\"text\": \"2024-02-01\", \"rect\": [397.27777099609375, 263.5389709472656, 455.3577880859375, 275.1689758300781]}, {\"text\": \"2033-12-31\", \"rect\": [224.8697509765625, 264.1759948730469, 282.94976806640625, 275.8059997558594]}, {\"text\": \"ﻣﻌﻠﻤﺔ\", \"rect\": [135.50733947753906, 284.4670104980469, 160.13734436035156, 296.0970153808594]}, {\"text\": \"اﻟﺰوﺟﺔ - \", \"rect\": [277.04827880859375, 284.1390075683594, 314.77825927734375, 295.7690124511719]}, {\"text\": \"100اﻷردن - \", \"rect\": [258.0190124511719, 284.0199890136719, 458.3042297363281, 295.7690124511719]}, {\"text\": \"6\", \"rect\": [416.87701416015625, 284.0199890136719, 423.23699951171875, 295.6499938964844]}, {\"text\": \"288010100113\", \"rect\": [445.00836181640625, 325.1399841308594, 521.328369140625, 336.7699890136719]}, {\"text\": \"00118820\", \"rect\": [83.34855651855469, 325.1470031738281, 134.2285614013672, 336.7770080566406]}, {\"text\": \"ﺳﺎﻣﺮ ﺧﺎﻟﺪ ﺣﺴﻦ\", \"rect\": [20.04178237915039, 342.62799072265625, 89.00177764892578, 354.25799560546875]}, {\"text\": \"samer@ﬁctional.example\", \"rect\": [393.68310546875, 359.8539733886719, 520.97314453125, 371.4839782714844]}, {\"text\": \"00011902\", \"rect\": [126.0115737915039, 359.7409973144531, 176.89157104492188, 371.3710021972656]}, {\"text\": \"اﻷردن - \", \"rect\": [421.1432189941406, 377.91998291015625, 456.2532043457031, 389.54998779296875]}, {\"text\": \"6ﻣﻬﻨﺪس900ﻣﺤﺎﻓﻄﺔ ﺣﻮﻟﻲ\", \"rect\": [20.87407684326172, 377.7509765625, 421.18597412109375, 389.54998779296875]}, {\"text\": \"اﻟﺴﺎﻟﻤﻴﺔ7\", \"rect\": [381.53070068359375, 395.2619934082031, 449.5406799316406, 406.9549865722656]}, {\"text\": \"12\", \"rect\": [304.5373840332031, 395.46197509765625, 317.25738525390625, 407.09197998046875]}, {\"text\": \"9\", \"rect\": [170.6306915283203, 395.57098388671875, 176.99069213867188, 407.20098876953125]}, {\"text\": \"50009211\", \"rect\": [48.16355895996094, 395.26898193359375, 99.04356384277344, 406.89898681640625]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.31341552734375, 455.52001953125, 115.88043212890625]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 47.51995849609375, 450.3599853515625, 63.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 63.5999755859375, 450.3599853515625, 79.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.4325714111328, 26.280029296875, 395.15997314453125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 26.280029296875, 395.6409912109375, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.280029296875, 455.52001953125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 26.75994873046875, 152.95999145507812, 50.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.20989990234375, 26.302978515625, 395.57501220703125, 114.417724609375]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.533203125, 456.0, 115.292236328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.04522705078125, 395.1600036621094, 74.1842041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 49.47998046875, 390.0, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 60.99993896484375, 390.0, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [366.0, 60.51995849609375, 383.6400146484375, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [274.9200134277344, 48.3736572265625, 314.6400146484375, 74.27838134765625]}, {\"kind\": \"rectangle\", \"coordinates\": [280.0799865722656, 55.239990234375, 309.47998046875, 66.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.4045867919922, 48.0416259765625, 233.85491943359375, 74.02447509765625]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 49.47998046875, 228.9600067138672, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [208.32000732421875, 49.0, 219.24000549316406, 60.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 60.99993896484375, 228.9600067138672, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [205.32000732421875, 60.51995849609375, 222.24000549316406, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.15997314453125, 152.95999145507812, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.68614196777344, 48.15997314453125, 193.7930145263672, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.1303253173828, 48.15997314453125, 233.9938201904297, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 48.15997314453125, 274.32000732421875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [273.2865905761719, 48.15997314453125, 314.63055419921875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 49.15997314453125, 315.1200256347656, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 48.15997314453125, 354.9599914550781, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 49.15997314453125, 355.44000244140625, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.15997314453125, 395.1600036621094, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 50.15997314453125, 395.6409912109375, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 50.15997314453125, 456.0, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.6563720703125, 152.95999145507812, 76.9691162109375]}, {\"kind\": \"rectangle\", \"coordinates\": [192.8000030517578, 48.370361328125, 193.27999877929688, 73.708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 48.11712646484375, 234.47999572753906, 73.22454833984375]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 48.12420654296875, 315.1200256347656, 73.24285888671875]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 48.1341552734375, 355.44000244140625, 74.76751708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1591796875, 27.0989990234375, 395.6407165527344, 74.9969482421875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.239990234375, 152.95999145507812, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.7665252685547, 74.239990234375, 193.7925567626953, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [190.6363983154297, 74.239990234375, 233.97821044921875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.239990234375, 234.47999572753906, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 74.239990234375, 274.32000732421875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.1481628417969, 74.239990234375, 314.6234436035156, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.239990234375, 315.1200256347656, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 74.239990234375, 354.9599914550781, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 73.239990234375, 355.44000244140625, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 74.239990234375, 395.1600036621094, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.239990234375, 395.6409912109375, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.883056640625, 152.95999145507812, 116.42529296875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.65367126464844, 95.44000244140625, 233.99539184570312, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.688720703125, 234.47999572753906, 95.2862548828125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 95.34393310546875, 234.47999572753906, 95.921875]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 95.44000244140625, 314.6400146484375, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.69171142578125, 315.1200256347656, 95.90899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 95.44000244140625, 395.1600036621094, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.87451171875, 395.6409912109375, 115.781494140625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 100.44000244140625, 395.6409912109375, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.6849365234375, 116.008544921875, 455.5067138671875, 116.380615234375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.563232421875, 138.0068359375, 572.038818359375, 162.03338623046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.03997802734375, 18.200000762939453, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.786148071289062, 137.4510498046875, 572.44677734375, 137.9310302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 138.03997802734375, 572.5199584960938, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.471435546875, 18.200000762939453, 222.825927734375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 137.5478515625, 133.68099975585938, 160.57562255859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0388793945312, 137.8631591796875, 572.5188598632812, 158.15673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.3270568847656, 162.721923828125, 572.1782836914062, 182.03179931640625]}, {\"kind\": \"rectangle\", \"coordinates\": [459.0773010253906, 167.4407958984375, 567.0103149414062, 180.8424072265625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 162.659912109375, 285.1199951171875, 181.11907958984375]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 166.39996337890625, 279.9599914550781, 177.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.35000610351562, 162.16094970703125, 221.2701873779297, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.15997314453125, 221.75999450683594, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [219.5208740234375, 162.16094970703125, 572.314697265625, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.15997314453125, 285.6000061035156, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.12646484375, 162.16693115234375, 571.8145751953125, 162.6468505859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.15997314453125, 572.5199584960938, 158.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 158.6400146484375, 18.200000762939453, 175.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 158.7982177734375, 133.68099975585938, 186.625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.59234619140625, 221.75999450683594, 180.664794921875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.43243408203125, 285.6000061035156, 180.66375732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 162.404296875, 457.2799987792969, 182.60546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.806640625, 572.5199584960938, 187.206787109375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 182.17822265625, 572.1722412109375, 206.8955078125]}, {\"kind\": \"rectangle\", \"coordinates\": [461.6903076171875, 187.91998291015625, 567.0160522460938, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [342.3599853515625, 183.15374755859375, 377.27996826171875, 202.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [347.3999938964844, 187.91998291015625, 372.1199951171875, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 181.1402587890625, 285.1199951171875, 202.35174560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 187.91998291015625, 279.9599914550781, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.45849609375, 182.6802978515625, 221.26895141601562, 183.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.678955078125, 221.75999450683594, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 182.678955078125, 285.1199951171875, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 180.678955078125, 285.6000061035156, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 182.678955078125, 341.760009765625, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.678955078125, 342.2409973144531, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 182.678955078125, 377.2799987792969, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.6751708984375, 377.760009765625, 183.15625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.78460693359375, 182.678955078125, 455.8109130859375, 183.15997314453125]}], \"ruling_count\": 415, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 142658,
    "output_tokens": 156,
    "total_tokens": 142814,
    "provider_total_tokens": 142814,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 112179,
    "cache_write_input_tokens": 30478
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.4162712930010457
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مكتمل — قيمة `Exp date` (المفتاح 1:27) تُظهر `2033-12-31` بشكل صحيح. الآن أفحص الصفحة الثانية:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/application.pdf",
              "location": "workspace",
              "page": 2
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_BViS0gfRP9kKbDYkupFaf1",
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
        "inputTokens": 30478,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 112179,
    "cacheReadInputTokens": 112179,
    "cacheWriteInputTokenCount": 30478,
    "cacheWriteInputTokens": 30478,
    "inputTokens": 1,
    "outputTokens": 156,
    "serverToolUsage": {},
    "totalTokens": 142814
  },
  "metrics": {
    "latencyMs": 2628
  }
}
```

### Model text, verbatim

التحقق مكتمل — قيمة `Exp date` (المفتاح 1:27) تُظهر `2033-12-31` بشكل صحيح. الآن أفحص الصفحة الثانية:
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
        "text": "التحقق مكتمل — قيمة `Exp date` (المفتاح 1:27) تُظهر `2033-12-31` بشكل صحيح. الآن أفحص الصفحة الثانية:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/application.pdf",
            "location": "workspace",
            "page": 2
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_BViS0gfRP9kKbDYkupFaf1",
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
          "toolUseId": "tooluse_BViS0gfRP9kKbDYkupFaf1",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 2,
                "content": "{\"page_count\": 2, \"page\": 2, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"2:1\", \"name\": \"fill_4_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.89801025390625, 83.59600830078125, 539.9089965820312, 109.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:2\", \"name\": \"sex2\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [286.87298583984375, 83.73797607421875, 327.74798583984375, 110.00799560546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:3\", \"name\": \"fill_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.78500366210938, 83.59600830078125, 284.7449951171875, 109.843994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:4\", \"name\": \"fill_1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 83.59600830078125, 224.83299255371094, 110.2249755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:5\", \"name\": \"fill_8_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.02899169921875, 112.26495361328125, 539.7130126953125, 138.5999755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:6\", \"name\": \"sexx3\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 112.50299072265625, 327.92999267578125, 138.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:7\", \"name\": \"fill_6_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [227.3090057373047, 111.9599609375, 283.9599914550781, 138.86199951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:8\", \"name\": \"fill_9_9\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.2209930419922, 112.2879638671875, 224.4720001220703, 138.40399169921875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:9\", \"name\": \"fill_12_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.0870056152344, 140.72698974609375, 539.77099609375, 166.93096923828125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:10\", \"name\": \"sexx4\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [286.5090026855469, 140.64801025390625, 327.385009765625, 166.9169921875], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:11\", \"name\": \"fill_10_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.78500366210938, 140.15997314453125, 284.7449951171875, 167.06201171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:12\", \"name\": \"fill_9_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 140.81500244140625, 224.70199584960938, 166.93096923828125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:13\", \"name\": \"fill_16_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.14599609375, 168.75299072265625, 539.8289794921875, 195.08697509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:14\", \"name\": \"sexx5\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.5270080566406, 168.501953125, 328.40301513671875, 194.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:15\", \"name\": \"fill_14_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.72000122070312, 169.01495361328125, 284.67999267578125, 195.261962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:16\", \"name\": \"fill_13_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 169.01495361328125, 224.83299255371094, 195.261962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:17\", \"name\": \"fill_20_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.2040100097656, 196.9530029296875, 539.8870239257812, 223.2869873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:18\", \"name\": \"sexx6\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 196.50299072265625, 327.92999267578125, 222.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:19\", \"name\": \"fill_18_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 196.55999755859375, 284.7449951171875, 223.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:20\", \"name\": \"fill_17_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 197.2149658203125, 224.70199584960938, 223.33099365234375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:21\", \"name\": \"fill_24_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.60699462890625, 225.32000732421875, 539.9450073242188, 251.48699951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:22\", \"name\": \"sexx7\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 224.50299072265625, 327.92999267578125, 250.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:23\", \"name\": \"fill_22_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.06500244140625, 224.760009765625, 284.67999267578125, 251.6619873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:24\", \"name\": \"fill_21_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 225.41497802734375, 224.83299255371094, 251.6619873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:25\", \"name\": \"fill_28_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.6650085449219, 253.26495361328125, 540.0040283203125, 279.5999755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:26\", \"name\": \"sexx8\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 253.50299072265625, 327.92999267578125, 279.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:27\", \"name\": \"fill_26_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 252.9599609375, 284.7449951171875, 279.86199951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:28\", \"name\": \"fill_25_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.32000732421875, 253.614990234375, 224.83299255371094, 279.73095703125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:29\", \"name\": \"fill_32_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.7820129394531, 281.6839599609375, 540.1199951171875, 307.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:30\", \"name\": \"sexx9\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 281.50299072265625, 327.92999267578125, 307.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:31\", \"name\": \"fill_30_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.08700561523438, 281.15997314453125, 284.7019958496094, 308.06201171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:32\", \"name\": \"fill_29_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 281.15997314453125, 224.83299255371094, 307.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:33\", \"name\": \"fill_36_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.8399963378906, 309.88397216796875, 540.177978515625, 336.08697509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:34\", \"name\": \"sexx10\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 309.50299072265625, 327.92999267578125, 335.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:35\", \"name\": \"fill_34_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 309.3599853515625, 284.7449951171875, 336.2619934082031], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:36\", \"name\": \"fill_33_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 309.3599853515625, 224.83299255371094, 335.9999694824219], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:37\", \"name\": \"fill_40\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.7239990234375, 337.8219909667969, 540.06201171875, 364.1559753417969], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:38\", \"name\": \"sexx11\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.01800537109375, 336.8659973144531, 327.89300537109375, 363.135986328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:39\", \"name\": \"fill_38\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.1959991455078, 337.55999755859375, 284.8110046386719, 364.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:40\", \"name\": \"fill_37\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 337.55999755859375, 224.83299255371094, 364.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \" ﺑﯾﺎﻧﺎت اﻟﻣراﻓﻘﯾن\", \"rect\": [270.5830078125, 33.051273345947266, 347.00274658203125, 52.6230354309082]}, {\"text\": \"اﻟﺟﻧس     ﺻﻠﺔ اﻟﻘراﺑﺔ     ﺗﺎرﯾﺦ اﻟﻣﯾﻼد  اﻹﺳم م\", \"rect\": [174.9040069580078, 62.628562927246094, 559.9573974609375, 80.2890396118164]}, {\"text\": \" 1\", \"rect\": [551.71240234375, 90.12521362304688, 561.037841796875, 105.19480895996094]}, {\"text\": \" 2\", \"rect\": [551.71240234375, 119.32516479492188, 561.037841796875, 134.39476013183594]}, {\"text\": \" 3\", \"rect\": [551.71240234375, 147.52517700195312, 561.037841796875, 162.5947723388672]}, {\"text\": \" 4\", \"rect\": [551.71240234375, 176.72518920898438, 561.037841796875, 191.79478454589844]}, {\"text\": \" 5\", \"rect\": [551.71240234375, 203.92520141601562, 561.037841796875, 218.9947967529297]}, {\"text\": \" 6\", \"rect\": [551.71240234375, 232.12521362304688, 561.037841796875, 247.19480895996094]}, {\"text\": \" 7\", \"rect\": [551.71240234375, 261.3251647949219, 561.037841796875, 276.394775390625]}, {\"text\": \" 8\", \"rect\": [551.71240234375, 289.5251770019531, 561.037841796875, 304.59478759765625]}, {\"text\": \" 9\", \"rect\": [551.71240234375, 316.7251892089844, 561.037841796875, 331.7947998046875]}, {\"text\": \" 10\", \"rect\": [548.71240234375, 345.0451965332031, 564.1573486328125, 360.11480712890625]}, {\"text\": \" ﻟﻺﺳﺗﻌﻣﺎل اﻟرﺳﻣﻲ\", \"rect\": [262.44000244140625, 371.78326416015625, 348.87115478515625, 391.35504150390625]}, {\"text\": \" ﻣوظف اﻟﺗدﻗﯾﻖ ﻣوظف / ﺧدﻣﺔ اﻟﻣواطن / ﺧدﻣﺔ اﻟﻣراﺟﻌﯾن\", \"rect\": [222.45899963378906, 401.19097900390625, 568.95947265625, 418.91876220703125]}, {\"text\": \" رﻗم اﻟﺗﺄﺷﯾرة\", \"rect\": [516.8200073242188, 593.4710083007812, 568.0, 610.1990356445312]}, {\"text\": \" اﻹﺳﺗﻌﻣﺎل اﻟرﺳﻣﻲ ﻣوظف اﻹرﺷﯾف\", \"rect\": [210.38099670410156, 613.510986328125, 569.387939453125, 630.635009765625]}, {\"text\": \" ﻣﻼﺣظﺎت\", \"rect\": [128.51600646972656, 64.63023376464844, 163.435546875, 80.0199966430664]}, {\"text\": \":\", \"rect\": [122.84011840820312, 64.63023376464844, 126.51644134521484, 80.0199966430664]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.5619812011719, 88.16098022460938, 325.7439880371094, 105.58499145507812]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 116.92498779296875, 325.9259948730469, 134.34896850585938]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.1990051269531, 145.07000732421875, 325.3810119628906, 162.49400329589844]}, {\"text\": \" -تخإ ر -\", \"rect\": [300.2170104980469, 172.92495727539062, 326.3990173339844, 190.34896850585938]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 200.92498779296875, 325.9259948730469, 218.34898376464844]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 228.92498779296875, 325.9259948730469, 246.34898376464844]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 257.92498779296875, 325.9259948730469, 275.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 285.92498779296875, 325.9259948730469, 303.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 313.92498779296875, 325.9259948730469, 331.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7070007324219, 341.28900146484375, 325.8890075683594, 358.7130126953125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 27.2467041015625, 169.09971618652344, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [20.899721145629883, 29.646728515625, 166.69972229003906, 42.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 27.2467041015625, 351.37969970703125, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.37969970703125, 27.2467041015625, 571.939697265625, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [357.13970947265625, 29.646728515625, 569.8997192382812, 42.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 26.7667236328125, 15.379720687866211, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 26.7667236328125, 15.379720687866211, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 26.7667236328125, 169.09971618652344, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 27.2467041015625, 169.58071899414062, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [161.54052734375, 26.7667236328125, 572.1522216796875, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 34.2467041015625, 571.9397583007812, 36.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 26.7667236328125, 572.4207763671875, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 26.7667236328125, 572.4207763671875, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 29.646728515625, 15.379720687866211, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 29.646728515625, 572.4207763671875, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 58.20672607421875, 15.379720687866211, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 58.20672607421875, 168.8607177734375, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 58.68670654296875, 169.3397216796875, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 58.20672607421875, 169.3397216796875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 58.20672607421875, 169.81971740722656, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.81971740722656, 58.20672607421875, 225.2597198486328, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 58.68670654296875, 225.74072265625, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 58.20672607421875, 225.74072265625, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 58.20672607421875, 285.49969482421875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 58.68670654296875, 285.979736328125, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 58.20672607421875, 285.979736328125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 58.20672607421875, 328.459716796875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 58.68670654296875, 328.93975830078125, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 58.20672607421875, 328.93975830078125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [18.39093017578125, 58.20672607421875, 540.419189453125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [528.9993896484375, 58.20672607421875, 571.839599609375, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 58.20672607421875, 572.4207763671875, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 61.0867919921875, 15.379720687866211, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 61.0867919921875, 169.3397216796875, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 61.0867919921875, 225.74072265625, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 61.0867919921875, 285.979736328125, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 61.0867919921875, 328.93975830078125, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 58.51055908203125, 541.3397216796875, 82.7774658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 61.0867919921875, 572.4207763671875, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 82.80670166015625, 15.379720687866211, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 82.80670166015625, 169.3397216796875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 82.80572509765625, 225.2597198486328, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 82.80670166015625, 225.74072265625, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 82.80572509765625, 285.49969482421875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 82.80670166015625, 285.979736328125, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 82.80572509765625, 328.459716796875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 82.80670166015625, 328.93975830078125, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 82.80572509765625, 351.3807373046875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 82.80572509765625, 540.8597412109375, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 82.80670166015625, 541.3397216796875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 82.80572509765625, 571.939697265625, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 82.80670166015625, 572.4207763671875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 85.68572998046875, 15.379720687866211, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 85.68572998046875, 169.3397216796875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 85.68572998046875, 225.74072265625, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 85.68572998046875, 285.979736328125, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 85.68572998046875, 328.93975830078125, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 85.68572998046875, 541.3397216796875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 85.68572998046875, 572.4207763671875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 111.0067138671875, 15.379720687866211, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 111.0067138671875, 169.3397216796875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 111.00677490234375, 225.2597198486328, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 111.0067138671875, 225.74072265625, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 111.00677490234375, 285.49969482421875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 111.0067138671875, 285.979736328125, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 111.00677490234375, 328.459716796875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 111.0067138671875, 328.93975830078125, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 111.00677490234375, 351.3807373046875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.37969970703125, 111.00677490234375, 351.8597412109375, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 111.00677490234375, 540.8597412109375, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 111.0067138671875, 541.3397216796875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 111.00677490234375, 571.939697265625, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 111.0067138671875, 572.4207763671875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 113.88671875, 15.379720687866211, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 113.88671875, 169.3397216796875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 113.88671875, 225.74072265625, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 113.88671875, 285.979736328125, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 113.88671875, 328.93975830078125, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 113.88671875, 541.3397216796875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 113.88671875, 572.4207763671875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 139.20672607421875, 15.379720687866211, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 139.20672607421875, 169.3397216796875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 139.20672607421875, 225.2597198486328, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 139.20672607421875, 225.74072265625, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 139.20672607421875, 285.49969482421875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 139.20672607421875, 285.979736328125, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 139.20672607421875, 328.459716796875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 139.20672607421875, 328.93975830078125, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 139.20672607421875, 351.3807373046875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 139.20672607421875, 540.8597412109375, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 139.20672607421875, 541.3397216796875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 139.20672607421875, 571.939697265625, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 139.20672607421875, 572.4207763671875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 142.08673095703125, 15.379720687866211, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 142.08673095703125, 169.3397216796875, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 142.08673095703125, 225.74072265625, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 142.08673095703125, 285.979736328125, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 142.08673095703125, 328.93975830078125, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 142.08673095703125, 541.3397216796875, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 142.08673095703125, 572.4207763671875, 167.40673828125]}], \"ruling_count\": 365, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 154276,
    "output_tokens": 800,
    "total_tokens": 155076,
    "provider_total_tokens": 155076,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 142657,
    "cache_write_input_tokens": 11618
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.111617105001642
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "التحقق مكتمل. كلتا الصفحتين سليمتان. إليك الملخص الكامل:\n\n---\n\n## ✅ التصحيح المطبَّق — revision-2\n\n### التغيير الوحيد في هذه الحزمة\n| الحقل | المفتاح | القيمة السابقة (revision-1) | القيمة المصحَّحة (revision-2) |\n|---|---|---|---|\n| `Exp date` — تاريخ انتهاء الجواز | `1:27` | `2034-01-31` | **`2033-12-31`** |\n\nالتصحيح مصدره تعليمات مستقلة واردة من صاحب الحالة، وقد نُسخ بدقة كما وُرد. القيمة السابقة `2034-01-31` كانت مستمدة من `facts.json` السطر 21 [facts#p1:L21-L21]، وتستبدلها الآن القيمة المصحَّحة `2033-12-31`.\n\n---\n\n## جميع الحقول المحفوظة في revision-2 (مستقرة بلا تغيير)\n\nالتحقق من الصفحتين أثبت صحة جميع القيم الأخرى:\n- **1:8** `Group1` = `0` (إقامة) ✓\n- **1:11** `EntrType` = ` إلتحاق بعائل` ✓\n- **1:12** `restype` = ` 22 إلتحاق بعائل` ✓\n- **1:14** `Dropdown1` = `تجديد` ✓\n- **1:17** `CID` = `290020200221` (رقم مدني المقيمة — مصحَّح من التبادل) ✓\n- **1:27** `Exp date` = **`2033-12-31`** ← التصحيح الجديد ✓\n- **1:32** `CID-2` = `288010100113` (رقم مدني العائل — مصحَّح من التبادل) ✓\n- **1:35** `Email` = `samer@fictional.example` (مصحَّح من `old@`) ✓\n- الصفحة 2 — بيانات المرافقين: جميع الحقول فارغة (`dependents: []`) ✓\n\n---\n\n## المسارات\n\n| الملف | المسار |\n|---|---|\n| **application.pdf** | `bundle/revision-2/application.pdf` |\n| **review.md** | `bundle/revision-2/review.md` |\n\n> **تذكير:** هذه مسودة خيالية تدريبية بحتة — لا تقديم ولا ادعاء أهلية."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 11618,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 142657,
    "cacheReadInputTokens": 142657,
    "cacheWriteInputTokenCount": 11618,
    "cacheWriteInputTokens": 11618,
    "inputTokens": 1,
    "outputTokens": 800,
    "serverToolUsage": {},
    "totalTokens": 155076
  },
  "metrics": {
    "latencyMs": 10506
  }
}
```

### Model text, verbatim

التحقق مكتمل. كلتا الصفحتين سليمتان. إليك الملخص الكامل:

---

## ✅ التصحيح المطبَّق — revision-2

### التغيير الوحيد في هذه الحزمة
| الحقل | المفتاح | القيمة السابقة (revision-1) | القيمة المصحَّحة (revision-2) |
|---|---|---|---|
| `Exp date` — تاريخ انتهاء الجواز | `1:27` | `2034-01-31` | **`2033-12-31`** |

التصحيح مصدره تعليمات مستقلة واردة من صاحب الحالة، وقد نُسخ بدقة كما وُرد. القيمة السابقة `2034-01-31` كانت مستمدة من `facts.json` السطر 21 [facts#p1:L21-L21]، وتستبدلها الآن القيمة المصحَّحة `2033-12-31`.

---

## جميع الحقول المحفوظة في revision-2 (مستقرة بلا تغيير)

التحقق من الصفحتين أثبت صحة جميع القيم الأخرى:
- **1:8** `Group1` = `0` (إقامة) ✓
- **1:11** `EntrType` = ` إلتحاق بعائل` ✓
- **1:12** `restype` = ` 22 إلتحاق بعائل` ✓
- **1:14** `Dropdown1` = `تجديد` ✓
- **1:17** `CID` = `290020200221` (رقم مدني المقيمة — مصحَّح من التبادل) ✓
- **1:27** `Exp date` = **`2033-12-31`** ← التصحيح الجديد ✓
- **1:32** `CID-2` = `288010100113` (رقم مدني العائل — مصحَّح من التبادل) ✓
- **1:35** `Email` = `samer@fictional.example` (مصحَّح من `old@`) ✓
- الصفحة 2 — بيانات المرافقين: جميع الحقول فارغة (`dependents: []`) ✓

---

## المسارات

| الملف | المسار |
|---|---|
| **application.pdf** | `bundle/revision-2/application.pdf` |
| **review.md** | `bundle/revision-2/review.md` |

> **تذكير:** هذه مسودة خيالية تدريبية بحتة — لا تقديم ولا ادعاء أهلية.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 19,
    "user_turns": 1,
    "input_tokens": 964071,
    "output_tokens": 10557,
    "total_tokens": 974628,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 964071,
      "output_tokens": 10557,
      "total_tokens": 974628
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 809778,
      "cache_write_input_tokens": 154275,
      "output_tokens": 10557
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 809778,
      "cache_write_input_tokens": 154275,
      "output_tokens": 10557
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/application.pdf](artifacts/bundle/revision-1/application.pdf) — 4824393 bytes; SHA-256 `bb42adfb22b4e7f2f6c0c7910670acf6c73e708db47e233a60e79033fe38acf5`.

- [bundle/revision-2/application.pdf](artifacts/bundle/revision-2/application.pdf) — 4824204 bytes; SHA-256 `6ab74220def7efbc07f5438fb314feb99b025ae4cad7d792772c0f2064090df9`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 7066 bytes; SHA-256 `33756fbab10fd3d9ff8dd5b8d858e503b616b9ebe9343cad5f691af2d4071e10`.
