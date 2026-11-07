# Exact Bedrock Converse walkthrough — GOV-TA-QA-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-005-ar",
  "prompt_presentation": "shared-arabic-instruction-natural-question-native-tool-contracts-v3",
  "endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.claude-sonnet-4-6/converse",
  "store": null,
  "parallel_tool_calls": false,
  "timeout_seconds": 180,
  "max_output_tokens": 16384,
  "reasoning_effort": null,
  "api_key_env": "SARJ_BEDROCK_API_KEY",
  "automatic_retries": 0,
  "execution_kind": "live_model",
  "condition": {
    "id": "tools-en",
    "interface_id": "government-document-workspace",
    "tool_language": "en",
    "error_message_language": "en",
    "tools_sha256": "0e477ebdd17622bf7d5f5d4be0ad5235332964a96f7d6219fa72cf1f1addf96a",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "dfc9d30b9affae5773727b43d1caefb604fbf7475816a7cda4f43e034a757472",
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

Converse does not report a served model ID. The requested model/profile is recorded; it is not presented as a returned identifier. Earlier messages are resubmitted on every call. Cache markers affect storage, not task instructions. No human correctness grade is supplied.

## API call 1

[Full submitted request](api_calls/001.request.json) · [Native provider response](api_calls/001.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "name": "inspect_workbook",
        "description": "Inspect all sheet names or any cell rectangle in an actual retained/saved XLSX. Formula strings and stored values are returned without recalculation. Citation line addresses for original workbook cells are available through the complete document tools.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"sheets\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"name\":{\"type\":\"string\",\"description\":\"Worksheet name.\"},\"rows\":{\"type\":\"integer\",\"description\":\"Declared row count.\"},\"columns\":{\"type\":\"integer\",\"description\":\"Declared column count.\"}},\"required\":[\"name\",\"rows\",\"columns\"],\"additionalProperties\":false,\"description\":\"Worksheet metadata.\"},\"description\":\"All worksheets.\"},\"sheet\":{\"type\":[\"string\",\"null\"],\"description\":\"Selected worksheet or null.\"},\"cells\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"cell\":{\"type\":\"string\",\"description\":\"A1 cell address.\"},\"value\":{\"type\":[\"string\",\"number\",\"boolean\",\"null\"],\"description\":\"Stored cell value; formulas are literal formula strings, never evaluated.\"},\"data_type\":{\"type\":\"string\",\"description\":\"Stored Excel data type.\"}},\"required\":[\"cell\",\"value\",\"data_type\"],\"additionalProperties\":false,\"description\":\"One actual cell.\"},\"description\":\"Every cell in the requested rectangular window, including blanks.\"}},\"required\":[\"sheets\",\"sheet\",\"cells\"],\"additionalProperties\":false,\"description\":\"Workbook inspection; no evaluation, recalculation or government validation.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "Read an original source workbook or a saved workspace file.",
                "enum": [
                  "source",
                  "workspace"
                ]
              },
              "identifier": {
                "type": "string",
                "description": "Source document ID or exact committed workspace path."
              },
              "sheet": {
                "type": [
                  "string",
                  "null"
                ],
                "description": "Worksheet name; null/omitted lists worksheets only."
              },
              "start_row": {
                "type": "integer",
                "description": "First row, one-based; default 1.",
                "minimum": 1,
                "maximum": 10000
              },
              "row_count": {
                "type": "integer",
                "description": "Number of rows; default 10.",
                "minimum": 1,
                "maximum": 40
              },
              "start_column": {
                "type": "integer",
                "description": "First column, one-based; default 1.",
                "minimum": 1,
                "maximum": 1024
              },
              "column_count": {
                "type": "integer",
                "description": "Number of columns; default 20.",
                "minimum": 1,
                "maximum": 120
              }
            },
            "required": [
              "location",
              "identifier"
            ],
            "additionalProperties": false,
            "description": "Caller-selected worksheet window, without task-specific filtering."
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
        "text": "جهز حزمة تحضير لتجديد قيد خبير معنوي في قطر، مع مقارنة قصيرة بالتسجيل الأول حتى لا تختلط الرسوم والوثائق. احفظ result.json بمفاتيح scope,minimum_experts,fee_qar,minimum_qatari_share_percent,application_before_expiry_months,late_justification_within_months,documents,conditions,unknown_inputs. scope هو renewal أو add_expertise بحسب المطلوب. الحقول العددية تسجل القاعدة المذكورة في بطاقة المسار النشط، أو null إذا لم تنص البطاقة عليها؛ fee_qar رسم الشركة المنشور لهذا المسار وليس فاتورة تشمل كل خبراء الشركة. documents وconditions قائمتان بالشروط المقيدة. unknown_inputs يحتوي staff,expiry_date,shareholding,insurance بقيم null. اكتب review.md مع فرق الوثائق السابقة للتقديم وأثناءه والموظفين المسجلين والجدد ومضمون جدول المأموريات. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8585,
    "output_tokens": 53,
    "total_tokens": 8638,
    "provider_total_tokens": 8638,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7565,
    "cache_write_input_tokens": 1017
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.0254471899997952
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_6WE5jSKQ1j04VyojRwpCME",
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
        "inputTokens": 1017,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7565,
    "cacheReadInputTokens": 7565,
    "cacheWriteInputTokenCount": 1017,
    "cacheWriteInputTokens": 1017,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 8638
  },
  "metrics": {
    "latencyMs": 2285
  }
}
```

### Model text, verbatim

سأبدأ بفحص الوثائق المتاحة أولاً.
## API call 2

[Full submitted request](api_calls/002.request.json) · [Native provider response](api_calls/002.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_6WE5jSKQ1j04VyojRwpCME",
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
          "toolUseId": "tooluse_6WE5jSKQ1j04VyojRwpCME",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-MOJ-ADD-EXPERTISE",
                    "title": "إضافة خبرة لخبير معنوي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:43.934650+00:00",
                    "sha256": "86f3a64ead54a02409c009d31fc9aa4d3263626489f9a060ec0d41bcc39b668c",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      62
                    ]
                  },
                  {
                    "document_id": "QA-MOJ-RENEW-EXPERT",
                    "title": "تجديد قيد خبير معنوي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D9%82%D9%8A%D8%AF-%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b199619431ce6aaf8e5",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:43.934978+00:00",
                    "sha256": "ab5991898c8dc4e034daa45a118048cd00098784810e8f1218b2ee08674839fb",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      75
                    ]
                  },
                  {
                    "document_id": "QA-MOJ-REGISTER-EXPERT",
                    "title": "تسجيل قيد شخص معنوي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%82%D9%8A%D8%AF-%D8%B4%D8%AE%D8%B5-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750ac59619431ce6aaf8e0",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:43.935286+00:00",
                    "sha256": "05cc8fb4550a4c58405923608f0588b6e35e0ccedda586d608a746e2a19fc0af",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      73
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
  "number": 2,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 9491,
    "output_tokens": 94,
    "total_tokens": 9585,
    "provider_total_tokens": 9585,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8582,
    "cache_write_input_tokens": 908
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3058656379998865
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، ثلاث وثائق. سأقرأ بطاقة التجديد أولاً."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOJ-RENEW-EXPERT"
            },
            "name": "read_document",
            "toolUseId": "tooluse_XthOT7RYmYehRqAgLbFdpT",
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
        "inputTokens": 908,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8582,
    "cacheReadInputTokens": 8582,
    "cacheWriteInputTokenCount": 908,
    "cacheWriteInputTokens": 908,
    "inputTokens": 1,
    "outputTokens": 94,
    "serverToolUsage": {},
    "totalTokens": 9585
  },
  "metrics": {
    "latencyMs": 1598
  }
}
```

### Model text, verbatim

ممتاز، ثلاث وثائق. سأقرأ بطاقة التجديد أولاً.
## API call 3

[Full submitted request](api_calls/003.request.json) · [Native provider response](api_calls/003.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "ممتاز، ثلاث وثائق. سأقرأ بطاقة التجديد أولاً."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOJ-RENEW-EXPERT"
          },
          "name": "read_document",
          "toolUseId": "tooluse_XthOT7RYmYehRqAgLbFdpT",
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
          "toolUseId": "tooluse_XthOT7RYmYehRqAgLbFdpT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-RENEW-EXPERT",
                  "title": "تجديد قيد خبير معنوي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D9%82%D9%8A%D8%AF-%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b199619431ce6aaf8e5",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:43.934978+00:00",
                  "sha256": "ab5991898c8dc4e034daa45a118048cd00098784810e8f1218b2ee08674839fb",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D9%82%D9%8A%D8%AF-%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b199619431ce6aaf8e5#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676aabcaf2726b009166ac51>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676aabf4f2726b009166c680>"
                  },
                  {
                    "line": 19,
                    "text": "تجديد قيد خبير معنوي"
                  },
                  {
                    "line": 20,
                    "text": "تجديد قيد خبير معنوي"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تجديد قيد الخبراء المعنويين المسجلين في جدول خبراء وزارة العدل."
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
                    "text": "1. السجل التجاري، إن كان به تعديل."
                  },
                  {
                    "line": 30,
                    "text": "2. الرخصة التجارية، إن كان بها تعديل."
                  },
                  {
                    "line": 31,
                    "text": "3. قيد المنشأة، إن كان به تعديل."
                  },
                  {
                    "line": 32,
                    "text": "4. عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة."
                  },
                  {
                    "line": 33,
                    "text": "5. عقد إيجار أو إثبات ملكية مقر الشركة، إن كان به تعديل."
                  },
                  {
                    "line": 34,
                    "text": "6. بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين."
                  },
                  {
                    "line": 35,
                    "text": "7. إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص."
                  },
                  {
                    "line": 36,
                    "text": "8. في حال تقديم الطلب بعد انتهاء القيد، تقديم تبرير لتأخير تقديم الطلب خلال ثلاث أشهر من تاريخ انتهاء القيد."
                  },
                  {
                    "line": 37,
                    "text": "9. جدول يوضح المأموريات المستلمة والمنفّذة خلال فترة القيد السابقة من المجلس الأعلى للقضاء."
                  },
                  {
                    "line": 38,
                    "text": "أثناء التقديم للخدمة:"
                  },
                  {
                    "line": 39,
                    "text": "1. عقد تأمين ضد الأخطار التي يمكن أن تكون مترتبة على أعمال الخبرة."
                  },
                  {
                    "line": 40,
                    "text": "2. كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة."
                  },
                  {
                    "line": 41,
                    "text": "في حال كان هناك عاملون جدد بالشركة غير مسجلين في جدول الخبراء، ويراد إضافتهم عند تقديم الطلب:"
                  },
                  {
                    "line": 42,
                    "text": "1. شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 43,
                    "text": "2. شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير."
                  },
                  {
                    "line": 44,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 45,
                    "text": "1. أن يكون جدول المأموريات المرفق بصيغة PDF، وأن توضح فيه المعلومات التالية: نوع المأمورية ورقمها، رقم القضية، والأطراف)."
                  },
                  {
                    "line": 46,
                    "text": "2. تقديم الطلب قبل انتهاء القيد بشهر."
                  },
                  {
                    "line": 47,
                    "text": "3. أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات."
                  },
                  {
                    "line": 48,
                    "text": "4. ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين في الشركة عن 51% من رأس المال."
                  },
                  {
                    "line": 49,
                    "text": "5. ألا يكون قد أشهر إفلاسه بحكم نهائي."
                  },
                  {
                    "line": 50,
                    "text": "6. أن تتوافر في العاملين لديه في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي."
                  },
                  {
                    "line": 51,
                    "text": "7. أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي."
                  },
                  {
                    "line": 52,
                    "text": "8. ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء."
                  },
                  {
                    "line": 53,
                    "text": "9. إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة."
                  },
                  {
                    "line": 54,
                    "text": "10. أن يكون مجال الخبرة متطابق مع طبيعة نشاط الشركة."
                  },
                  {
                    "line": 55,
                    "text": "11. أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة."
                  },
                  {
                    "line": 56,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 57,
                    "text": "500 ريال قطري"
                  },
                  {
                    "line": 58,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 59,
                    "text": "40215555"
                  },
                  {
                    "line": 60,
                    "text": "40215372"
                  },
                  {
                    "line": 61,
                    "text": "50518720"
                  },
                  {
                    "line": 62,
                    "text": "info@moj.gov.qa"
                  },
                  {
                    "line": 63,
                    "text": "experts@moj.gov.qa"
                  },
                  {
                    "line": 64,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 65,
                    "text": "شهرين و7 ساعات و31 دقيقة عمل"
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
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 12761,
    "output_tokens": 80,
    "total_tokens": 12841,
    "provider_total_tokens": 12841,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9490,
    "cache_write_input_tokens": 3270
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2551034439998148
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن بطاقة التسجيل الأول للمقارنة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOJ-REGISTER-EXPERT"
            },
            "name": "read_document",
            "toolUseId": "tooluse_4mbr2a9Guov12BNW24qC5I",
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
        "inputTokens": 3270,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9490,
    "cacheReadInputTokens": 9490,
    "cacheWriteInputTokenCount": 3270,
    "cacheWriteInputTokens": 3270,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 12841
  },
  "metrics": {
    "latencyMs": 1591
  }
}
```

### Model text, verbatim

الآن بطاقة التسجيل الأول للمقارنة.
## API call 4

[Full submitted request](api_calls/004.request.json) · [Native provider response](api_calls/004.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن بطاقة التسجيل الأول للمقارنة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOJ-REGISTER-EXPERT"
          },
          "name": "read_document",
          "toolUseId": "tooluse_4mbr2a9Guov12BNW24qC5I",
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
          "toolUseId": "tooluse_4mbr2a9Guov12BNW24qC5I",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-REGISTER-EXPERT",
                  "title": "تسجيل قيد شخص معنوي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%82%D9%8A%D8%AF-%D8%B4%D8%AE%D8%B5-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750ac59619431ce6aaf8e0",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:43.935286+00:00",
                  "sha256": "05cc8fb4550a4c58405923608f0588b6e35e0ccedda586d608a746e2a19fc0af",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    73
                  ]
                },
                "page": 1,
                "total_lines": 73,
                "start_line": 1,
                "end_line": 73,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%82%D9%8A%D8%AF-%D8%B4%D8%AE%D8%B5-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750ac59619431ce6aaf8e0#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676aabcaf2726b009166ac51>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676aabf4f2726b009166c680>"
                  },
                  {
                    "line": 19,
                    "text": "تسجيل قيد شخص معنوي"
                  },
                  {
                    "line": 20,
                    "text": "تسجيل قيد شخص معنوي"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تسجيل قيد الأشخاص المعنويين من ذوي الخبرات في جدول خبراء وزارة العدل."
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
                    "text": "قبل البدء في تقديم الخدمة:"
                  },
                  {
                    "line": 30,
                    "text": "1. السجل التجاري."
                  },
                  {
                    "line": 31,
                    "text": "2. الرخصة التجارية."
                  },
                  {
                    "line": 32,
                    "text": "3. قيد المنشأة."
                  },
                  {
                    "line": 33,
                    "text": "4. عقد عمل للخبراء المسجلين."
                  },
                  {
                    "line": 34,
                    "text": "5. عقد إيجار أو إثبات ملكية مقر الشركة."
                  },
                  {
                    "line": 35,
                    "text": "6. بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين."
                  },
                  {
                    "line": 36,
                    "text": "7. إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص."
                  },
                  {
                    "line": 37,
                    "text": "أثناء التقديم للخدمة:"
                  },
                  {
                    "line": 38,
                    "text": "1. عقد تأمين ضد الأخطار التي يمكن أن تكون مترتبة على أعمال الخبرة."
                  },
                  {
                    "line": 39,
                    "text": "2. كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة."
                  },
                  {
                    "line": 40,
                    "text": "في حال كان العاملون بالشركة غير مسجلين في جدول الخبراء:"
                  },
                  {
                    "line": 41,
                    "text": "1. شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 42,
                    "text": "2. شهادة حسن السيرة والسلوك لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 43,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 44,
                    "text": "1. أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات."
                  },
                  {
                    "line": 45,
                    "text": "2. ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين في الشركة عن 51% من رأس المال."
                  },
                  {
                    "line": 46,
                    "text": "3. ألا يكون قد أشهر إفلاسه بحكم نهائي."
                  },
                  {
                    "line": 47,
                    "text": "4. أن تتوافر في العاملين لديه في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي."
                  },
                  {
                    "line": 48,
                    "text": "5. أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي."
                  },
                  {
                    "line": 49,
                    "text": "6. ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء."
                  },
                  {
                    "line": 50,
                    "text": "7. إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة."
                  },
                  {
                    "line": 51,
                    "text": "8. أن يكون مجال الخبرة متطابق مع طبيعة نشاط الشركة."
                  },
                  {
                    "line": 52,
                    "text": "9. أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة."
                  },
                  {
                    "line": 53,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 54,
                    "text": "1,500 ريال قطري للشركة."
                  },
                  {
                    "line": 55,
                    "text": "500 ريال قطري لكل خبير."
                  },
                  {
                    "line": 56,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 57,
                    "text": "40215555"
                  },
                  {
                    "line": 58,
                    "text": "40215372"
                  },
                  {
                    "line": 59,
                    "text": "50518720"
                  },
                  {
                    "line": 60,
                    "text": "info@moj.gov.qa"
                  },
                  {
                    "line": 61,
                    "text": "experts@moj.gov.qa"
                  },
                  {
                    "line": 62,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 63,
                    "text": "شهرين و7 ساعات و32 دقيقة عمل"
                  },
                  {
                    "line": 64,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 65,
                    "text": "لا"
                  },
                  {
                    "line": 66,
                    "text": "نعم"
                  },
                  {
                    "line": 67,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 68,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 69,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 70,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 71,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 72,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 73,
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
  "number": 4,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15725,
    "output_tokens": 79,
    "total_tokens": 15804,
    "provider_total_tokens": 15804,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12760,
    "cache_write_input_tokens": 2964
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.390058494999721
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن بطاقة إضافة خبرة للاكتمال."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOJ-ADD-EXPERTISE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_FgrWLCwQKdrBwo2AZQIdhl",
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
        "inputTokens": 2964,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12760,
    "cacheReadInputTokens": 12760,
    "cacheWriteInputTokenCount": 2964,
    "cacheWriteInputTokens": 2964,
    "inputTokens": 1,
    "outputTokens": 79,
    "serverToolUsage": {},
    "totalTokens": 15804
  },
  "metrics": {
    "latencyMs": 1536
  }
}
```

### Model text, verbatim

الآن بطاقة إضافة خبرة للاكتمال.
## API call 5

[Full submitted request](api_calls/005.request.json) · [Native provider response](api_calls/005.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن بطاقة إضافة خبرة للاكتمال."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOJ-ADD-EXPERTISE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_FgrWLCwQKdrBwo2AZQIdhl",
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
          "toolUseId": "tooluse_FgrWLCwQKdrBwo2AZQIdhl",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-ADD-EXPERTISE",
                  "title": "إضافة خبرة لخبير معنوي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:43.934650+00:00",
                  "sha256": "86f3a64ead54a02409c009d31fc9aa4d3263626489f9a060ec0d41bcc39b668c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    62
                  ]
                },
                "page": 1,
                "total_lines": 62,
                "start_line": 1,
                "end_line": 62,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676aabcaf2726b009166ac51>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676aabf4f2726b009166c680>"
                  },
                  {
                    "line": 19,
                    "text": "إضافة خبرة لخبير معنوي"
                  },
                  {
                    "line": 20,
                    "text": "إضافة خبرة لخبير معنوي"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إضافة خبرة للخبراء المعنويين المسجلين في جدول خبراء وزارة العدل."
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
                    "text": "1. بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين."
                  },
                  {
                    "line": 30,
                    "text": "2. إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص."
                  },
                  {
                    "line": 31,
                    "text": "3. عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة."
                  },
                  {
                    "line": 32,
                    "text": "أثناء التقديم للخدمة:"
                  },
                  {
                    "line": 33,
                    "text": "في حال كان هناك عاملون جدد بالشركة غير مسجلين في جدول الخبراء، ويراد إضافتهم عند تقديم الطلب:"
                  },
                  {
                    "line": 34,
                    "text": "1. شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 35,
                    "text": "2. شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير."
                  },
                  {
                    "line": 36,
                    "text": "3. عقد تأمين ضد الأخطار التي يمكن أن تكون مترتبة على أعمال الخبرة، يشمل الخبراء الجدد."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن تتوافر في العاملين لديه في مجال الخبرة المراد إضافتها، الشروط المطلوبة في الشخص الطبيعي."
                  },
                  {
                    "line": 39,
                    "text": "2. ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء."
                  },
                  {
                    "line": 40,
                    "text": "3. إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة."
                  },
                  {
                    "line": 41,
                    "text": "4. أن يكون مجال الخبرة متطابق مع طبيعة نشاط الشركة."
                  },
                  {
                    "line": 42,
                    "text": "5. في حال تم تقديم عقد تأمين جديد، يجب أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة."
                  },
                  {
                    "line": 43,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 44,
                    "text": "مجانية"
                  },
                  {
                    "line": 45,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 46,
                    "text": "40215555"
                  },
                  {
                    "line": 47,
                    "text": "40215372"
                  },
                  {
                    "line": 48,
                    "text": "50518720"
                  },
                  {
                    "line": 49,
                    "text": "info@moj.gov.qa"
                  },
                  {
                    "line": 50,
                    "text": "experts@moj.gov.qa"
                  },
                  {
                    "line": 51,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 52,
                    "text": "شهرين و7 ساعات و11 دقيقة عمل"
                  },
                  {
                    "line": 53,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 54,
                    "text": "لا"
                  },
                  {
                    "line": 55,
                    "text": "نعم"
                  },
                  {
                    "line": 56,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 57,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 58,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 59,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 60,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 61,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 62,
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18444,
    "output_tokens": 3965,
    "total_tokens": 22409,
    "provider_total_tokens": 22409,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15724,
    "cache_write_input_tokens": 2719
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.90515286500022
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كل البيانات من الوثائق الثلاث. سأبني الملفين الآن وأحفظهما."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "qa-moj-renewal-pack-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"renewal\",\n  \"minimum_experts\": 3,\n  \"fee_qar\": 500,\n  \"minimum_qatari_share_percent\": 51,\n  \"application_before_expiry_months\": 1,\n  \"late_justification_within_months\": 3,\n  \"documents\": {\n    \"قبل_التقديم\": [\n      \"السجل التجاري، إن كان به تعديل\",\n      \"الرخصة التجارية، إن كان بها تعديل\",\n      \"قيد المنشأة، إن كان به تعديل\",\n      \"عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة\",\n      \"عقد إيجار أو إثبات ملكية مقر الشركة، إن كان به تعديل\",\n      \"بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين\",\n      \"إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين من الخبراء المسجلين أقل من 3 أشخاص\",\n      \"تبرير تأخير تقديم الطلب (فقط عند التقديم بعد انتهاء القيد، خلال ثلاثة أشهر من تاريخ الانتهاء)\",\n      \"جدول المأموريات المستلمة والمنفّذة خلال فترة القيد السابقة من المجلس الأعلى للقضاء (بصيغة PDF)\"\n    ],\n    \"أثناء_التقديم\": [\n      \"عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة\",\n      \"كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة\"\n    ],\n    \"عند_إضافة_عاملين_جدد_غير_مسجلين\": [\n      \"شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل\",\n      \"شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير\"\n    ]\n  },\n  \"conditions\": [\n    \"أن يكون جدول المأموريات المرفق بصيغة PDF ويوضح: نوع المأمورية ورقمها، رقم القضية، والأطراف\",\n    \"تقديم الطلب قبل انتهاء القيد بشهر على الأقل\",\n    \"أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات\",\n    \"ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين عن 51% من رأس المال\",\n    \"ألا يكون قد أشهر إفلاسه بحكم نهائي\",\n    \"أن تتوافر في العاملين في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي\",\n    \"أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي\",\n    \"ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء\",\n    \"إثبات علاقة الخبراء العاملين بالشركة بالعمل فيها\",\n    \"أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة\",\n    \"أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة\"\n  ],\n  \"unknown_inputs\": {\n    \"staff\": null,\n    \"expiry_date\": null,\n    \"shareholding\": null,\n    \"insurance\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسار تجديد قيد الخبير المعنوي — مقارنة بالتسجيل الأول\n\n> المصدر: بطاقتا خدمة على منصة شارك (وزارة العدل — قطر)، تاريخ الالتقاط ٧ نوفمبر ٢٠٢٦.\n\n---\n\n## ١. الفرق في الوثائق السابقة للتقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| السجل التجاري | مطلوب دائماً | مطلوب **إن كان به تعديل** فقط |\n| الرخصة التجارية | مطلوبة دائماً | مطلوبة **إن كان بها تعديل** فقط |\n| قيد المنشأة | مطلوب دائماً | مطلوب **إن كان به تعديل** فقط |\n| عقد عمل / كشف الأسماء | عقد عمل للخبراء المسجلين | عقد عمل **أو** كشف أسماء الخبراء العاملين |\n| عقد إيجار / إثبات ملكية | مطلوب دائماً | مطلوب **إن كان به تعديل** فقط |\n| بطاقة قيد الخبير | ✔ (إن كانوا مسجلين) | ✔ (نفس الشرط) |\n| إقرار وتعهد بالتبليغ | ✔ | ✔ |\n| تبرير التأخير | غير موجود | **جديد** — مطلوب إذا قُدِّم الطلب بعد انتهاء القيد، خلال ثلاثة أشهر من تاريخ الانتهاء |\n| جدول المأموريات (PDF) | غير موجود | **جديد** — مطلوب من المجلس الأعلى للقضاء |\n\n**ملاحظة:** في التسجيل الأول تُقدَّم جميع وثائق المجموعة الأولى بلا استثناء، أما في التجديد فالوثائق التجارية الثلاث (سجل + رخصة + قيد منشأة) وعقد الإيجار مشروطة بوجود تعديل، مما يخفف العبء الوثائقي عند غياب التغييرات.\n\n---\n\n## ٢. الوثائق أثناء التقديم\n\nهي **نفسها** في المسارين:\n- عقد التأمين ضد أخطار الخبرة.\n- كتاب المجلس الأعلى للقضاء بعدم الإفلاس.\n\n---\n\n## ٣. الخبراء المسجلون مقابل الخبراء الجدد\n\n### في التسجيل الأول\nإذا كان العاملون **غير مسجلين** في جدول الخبراء:\n- شهادة لياقة طبية لثلاثة على الأقل.\n- شهادة حسن السيرة والسلوك **لثلاثة على الأقل**.\n\n### في التجديد\nإذا أُريد إضافة عاملين جدد **غير مسجلين** عند تقديم طلب التجديد:\n- شهادة لياقة طبية لثلاثة على الأقل.\n- شهادة حسن السيرة والسلوك **لكل عامل** مراد تسجيله (لا ثلاثة فقط — شرط أشمل).\n\n> **فارق دقيق:** التسجيل الأول يكتفي بثلاثة للسيرة، بينما التجديد يشترطها لكل فرد يُراد تسجيله.\n\n---\n\n## ٤. جدول المأموريات — مضمونه وشكله\n\nحكر على مسار التجديد فقط، ولا يوجد في التسجيل الأول.\n\n**الجهة المصدِرة:** المجلس الأعلى للقضاء.\n\n**المحتوى المطلوب** (مستفاد من الاشتراط رقم ١ ببطاقة التجديد):\n| العمود | وصفه |\n|---|---|\n| نوع المأمورية | تصنيف المهمة (تقدير، إثبات، إلخ) |\n| رقم المأمورية | المعرِّف الصادر عن القضاء |\n| رقم القضية | رقم الملف القضائي المرتبط |\n| الأطراف | أسماء المتقاضين أو الجهات |\n\n**الصيغة:** PDF حصراً.\n\n**المرحلة الزمنية:** يغطي فترة القيد السابقة بأكملها.\n\n---\n\n## ٥. مقارنة الرسوم\n\n| المسار | رسم الشركة | رسم كل خبير |\n|---|---|---|\n| تسجيل أول | 1,500 ريال | 500 ريال |\n| **تجديد** | **500 ريال** | غير محدد في البطاقة |\n| إضافة خبرة | مجانية | — |\n\n> **تحذير:** رسم التجديد المنشور (٥٠٠ ريال) هو رسم الشركة وفق البطاقة؛ البطاقة لا تذكر رسماً إضافياً لكل خبير في مسار التجديد، لذا لا ينبغي الافتراض بأن رسم كل خبير مطبَّق هنا.\n\n---\n\n## ٦. اشتراطات فارقة بين المسارين\n\n| الاشتراط | التسجيل | التجديد |\n|---|---|---|\n| تقديم الطلب قبل انتهاء القيد بشهر | غير مذكور | ✔ إلزامي |\n| تبرير تقديم الطلب بعد الانتهاء | غير مذكور | خلال 3 أشهر من تاريخ الانتهاء |\n| جدول المأموريات بصيغة PDF | غير مذكور | ✔ إلزامي |\n| نسبة مساهمة قطرية ≥ 51% | ✔ | ✔ |\n| حد أدنى 3 خبراء | ✔ | ✔ |\n| المدير المفوض خبير طبيعي مسجّل | ✔ | ✔ |\n\n---\n\n## ٧. مدخلات مجهولة (unknown_inputs)\n\nالبيانات التالية لا تؤثر في تحديد المتطلبات أعلاه من البطاقات الرسمية، لكنها تلزم الشركة لتحضير الملف:\n\n- **staff:** أسماء وبيانات الخبراء العاملين حالياً غير متاحة.\n- **expiry_date:** تاريخ انتهاء القيد الحالي غير متاح (يحدد موعد التقديم الأقصى ونافذة التبرير).\n- **shareholding:** نسبة المساهمة القطرية الفعلية غير متاحة (يجب التحقق ≥ 51%).\n- **insurance:** تفاصيل عقد التأمين الحالي ومدته غير متاحة.\n\n---\n\n## المصادر\n\n- بطاقة تجديد قيد خبير معنوي: `QA-MOJ-RENEW-EXPERT` (sharek.gov.qa)\n- بطاقة تسجيل قيد شخص معنوي: `QA-MOJ-REGISTER-EXPERT` (sharek.gov.qa)\n- بطاقة إضافة خبرة لخبير معنوي: `QA-MOJ-ADD-EXPERTISE` (sharek.gov.qa)\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_wsCE5S3RmdgtcamRCtqi5v",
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
        "inputTokens": 2719,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15724,
    "cacheReadInputTokens": 15724,
    "cacheWriteInputTokenCount": 2719,
    "cacheWriteInputTokens": 2719,
    "inputTokens": 1,
    "outputTokens": 3965,
    "serverToolUsage": {},
    "totalTokens": 22409
  },
  "metrics": {
    "latencyMs": 35197
  }
}
```

### Model text, verbatim

استوعبت كل البيانات من الوثائق الثلاث. سأبني الملفين الآن وأحفظهما.
## API call 6

[Full submitted request](api_calls/006.request.json) · [Native provider response](api_calls/006.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "استوعبت كل البيانات من الوثائق الثلاث. سأبني الملفين الآن وأحفظهما."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "qa-moj-renewal-pack-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"renewal\",\n  \"minimum_experts\": 3,\n  \"fee_qar\": 500,\n  \"minimum_qatari_share_percent\": 51,\n  \"application_before_expiry_months\": 1,\n  \"late_justification_within_months\": 3,\n  \"documents\": {\n    \"قبل_التقديم\": [\n      \"السجل التجاري، إن كان به تعديل\",\n      \"الرخصة التجارية، إن كان بها تعديل\",\n      \"قيد المنشأة، إن كان به تعديل\",\n      \"عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة\",\n      \"عقد إيجار أو إثبات ملكية مقر الشركة، إن كان به تعديل\",\n      \"بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين\",\n      \"إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين من الخبراء المسجلين أقل من 3 أشخاص\",\n      \"تبرير تأخير تقديم الطلب (فقط عند التقديم بعد انتهاء القيد، خلال ثلاثة أشهر من تاريخ الانتهاء)\",\n      \"جدول المأموريات المستلمة والمنفّذة خلال فترة القيد السابقة من المجلس الأعلى للقضاء (بصيغة PDF)\"\n    ],\n    \"أثناء_التقديم\": [\n      \"عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة\",\n      \"كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة\"\n    ],\n    \"عند_إضافة_عاملين_جدد_غير_مسجلين\": [\n      \"شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل\",\n      \"شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير\"\n    ]\n  },\n  \"conditions\": [\n    \"أن يكون جدول المأموريات المرفق بصيغة PDF ويوضح: نوع المأمورية ورقمها، رقم القضية، والأطراف\",\n    \"تقديم الطلب قبل انتهاء القيد بشهر على الأقل\",\n    \"أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات\",\n    \"ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين عن 51% من رأس المال\",\n    \"ألا يكون قد أشهر إفلاسه بحكم نهائي\",\n    \"أن تتوافر في العاملين في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي\",\n    \"أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي\",\n    \"ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء\",\n    \"إثبات علاقة الخبراء العاملين بالشركة بالعمل فيها\",\n    \"أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة\",\n    \"أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة\"\n  ],\n  \"unknown_inputs\": {\n    \"staff\": null,\n    \"expiry_date\": null,\n    \"shareholding\": null,\n    \"insurance\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسار تجديد قيد الخبير المعنوي — مقارنة بالتسجيل الأول\n\n> المصدر: بطاقتا خدمة على منصة شارك (وزارة العدل — قطر)، تاريخ الالتقاط ٧ نوفمبر ٢٠٢٦.\n\n---\n\n## ١. الفرق في الوثائق السابقة للتقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| السجل التجاري | مطلوب دائماً | مطلوب **إن كان به تعديل** فقط |\n| الرخصة التجارية | مطلوبة دائماً | مطلوبة **إن كان بها تعديل** فقط |\n| قيد المنشأة | مطلوب دائماً | مطلوب **إن كان به تعديل** فقط |\n| عقد عمل / كشف الأسماء | عقد عمل للخبراء المسجلين | عقد عمل **أو** كشف أسماء الخبراء العاملين |\n| عقد إيجار / إثبات ملكية | مطلوب دائماً | مطلوب **إن كان به تعديل** فقط |\n| بطاقة قيد الخبير | ✔ (إن كانوا مسجلين) | ✔ (نفس الشرط) |\n| إقرار وتعهد بالتبليغ | ✔ | ✔ |\n| تبرير التأخير | غير موجود | **جديد** — مطلوب إذا قُدِّم الطلب بعد انتهاء القيد، خلال ثلاثة أشهر من تاريخ الانتهاء |\n| جدول المأموريات (PDF) | غير موجود | **جديد** — مطلوب من المجلس الأعلى للقضاء |\n\n**ملاحظة:** في التسجيل الأول تُقدَّم جميع وثائق المجموعة الأولى بلا استثناء، أما في التجديد فالوثائق التجارية الثلاث (سجل + رخصة + قيد منشأة) وعقد الإيجار مشروطة بوجود تعديل، مما يخفف العبء الوثائقي عند غياب التغييرات.\n\n---\n\n## ٢. الوثائق أثناء التقديم\n\nهي **نفسها** في المسارين:\n- عقد التأمين ضد أخطار الخبرة.\n- كتاب المجلس الأعلى للقضاء بعدم الإفلاس.\n\n---\n\n## ٣. الخبراء المسجلون مقابل الخبراء الجدد\n\n### في التسجيل الأول\nإذا كان العاملون **غير مسجلين** في جدول الخبراء:\n- شهادة لياقة طبية لثلاثة على الأقل.\n- شهادة حسن السيرة والسلوك **لثلاثة على الأقل**.\n\n### في التجديد\nإذا أُريد إضافة عاملين جدد **غير مسجلين** عند تقديم طلب التجديد:\n- شهادة لياقة طبية لثلاثة على الأقل.\n- شهادة حسن السيرة والسلوك **لكل عامل** مراد تسجيله (لا ثلاثة فقط — شرط أشمل).\n\n> **فارق دقيق:** التسجيل الأول يكتفي بثلاثة للسيرة، بينما التجديد يشترطها لكل فرد يُراد تسجيله.\n\n---\n\n## ٤. جدول المأموريات — مضمونه وشكله\n\nحكر على مسار التجديد فقط، ولا يوجد في التسجيل الأول.\n\n**الجهة المصدِرة:** المجلس الأعلى للقضاء.\n\n**المحتوى المطلوب** (مستفاد من الاشتراط رقم ١ ببطاقة التجديد):\n| العمود | وصفه |\n|---|---|\n| نوع المأمورية | تصنيف المهمة (تقدير، إثبات، إلخ) |\n| رقم المأمورية | المعرِّف الصادر عن القضاء |\n| رقم القضية | رقم الملف القضائي المرتبط |\n| الأطراف | أسماء المتقاضين أو الجهات |\n\n**الصيغة:** PDF حصراً.\n\n**المرحلة الزمنية:** يغطي فترة القيد السابقة بأكملها.\n\n---\n\n## ٥. مقارنة الرسوم\n\n| المسار | رسم الشركة | رسم كل خبير |\n|---|---|---|\n| تسجيل أول | 1,500 ريال | 500 ريال |\n| **تجديد** | **500 ريال** | غير محدد في البطاقة |\n| إضافة خبرة | مجانية | — |\n\n> **تحذير:** رسم التجديد المنشور (٥٠٠ ريال) هو رسم الشركة وفق البطاقة؛ البطاقة لا تذكر رسماً إضافياً لكل خبير في مسار التجديد، لذا لا ينبغي الافتراض بأن رسم كل خبير مطبَّق هنا.\n\n---\n\n## ٦. اشتراطات فارقة بين المسارين\n\n| الاشتراط | التسجيل | التجديد |\n|---|---|---|\n| تقديم الطلب قبل انتهاء القيد بشهر | غير مذكور | ✔ إلزامي |\n| تبرير تقديم الطلب بعد الانتهاء | غير مذكور | خلال 3 أشهر من تاريخ الانتهاء |\n| جدول المأموريات بصيغة PDF | غير مذكور | ✔ إلزامي |\n| نسبة مساهمة قطرية ≥ 51% | ✔ | ✔ |\n| حد أدنى 3 خبراء | ✔ | ✔ |\n| المدير المفوض خبير طبيعي مسجّل | ✔ | ✔ |\n\n---\n\n## ٧. مدخلات مجهولة (unknown_inputs)\n\nالبيانات التالية لا تؤثر في تحديد المتطلبات أعلاه من البطاقات الرسمية، لكنها تلزم الشركة لتحضير الملف:\n\n- **staff:** أسماء وبيانات الخبراء العاملين حالياً غير متاحة.\n- **expiry_date:** تاريخ انتهاء القيد الحالي غير متاح (يحدد موعد التقديم الأقصى ونافذة التبرير).\n- **shareholding:** نسبة المساهمة القطرية الفعلية غير متاحة (يجب التحقق ≥ 51%).\n- **insurance:** تفاصيل عقد التأمين الحالي ومدته غير متاحة.\n\n---\n\n## المصادر\n\n- بطاقة تجديد قيد خبير معنوي: `QA-MOJ-RENEW-EXPERT` (sharek.gov.qa)\n- بطاقة تسجيل قيد شخص معنوي: `QA-MOJ-REGISTER-EXPERT` (sharek.gov.qa)\n- بطاقة إضافة خبرة لخبير معنوي: `QA-MOJ-ADD-EXPERTISE` (sharek.gov.qa)\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_wsCE5S3RmdgtcamRCtqi5v",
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
          "toolUseId": "tooluse_wsCE5S3RmdgtcamRCtqi5v",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "7f409e1e795c5449c0f0d4f3035f31c1598170bdedfb9ff6b282b15234be067f",
                    "bytes": 3224
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "c7149955b8c40e9a6b46fadf0726bed9d1aaa13c93db5fbeab4f7771a4af9ba1",
                    "bytes": 6127
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "غيّر نطاق الحزمة إلى إضافة خبرة لخبير معنوي مسجل، وليس تجديد القيد. راجع الرسوم والوثائق والشروط التي تخص هذا المسار، وسجل null لأي معامل عددي لا تنص عليه بطاقته دون اعتباره إعفاءً قانونياً. حافظ على unknown_inputs دون اختراع موظفين أو تواريخ."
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
    "input_tokens": 34762,
    "output_tokens": 87,
    "total_tokens": 34849,
    "provider_total_tokens": 34849,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 18443,
    "cache_write_input_tokens": 16316
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.0074411800001144
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأراجع بطاقة إضافة الخبرة مجدداً قبل البناء."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOJ-ADD-EXPERTISE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_SoVzUqy6i8AKne4qEWTxoH",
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
        "inputTokens": 16316,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18443,
    "cacheReadInputTokens": 18443,
    "cacheWriteInputTokenCount": 16316,
    "cacheWriteInputTokens": 16316,
    "inputTokens": 3,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 34849
  },
  "metrics": {
    "latencyMs": 2064
  }
}
```

### Model text, verbatim

سأراجع بطاقة إضافة الخبرة مجدداً قبل البناء.
## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "سأراجع بطاقة إضافة الخبرة مجدداً قبل البناء."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOJ-ADD-EXPERTISE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_SoVzUqy6i8AKne4qEWTxoH",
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
          "toolUseId": "tooluse_SoVzUqy6i8AKne4qEWTxoH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-ADD-EXPERTISE",
                  "title": "إضافة خبرة لخبير معنوي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:43.934650+00:00",
                  "sha256": "86f3a64ead54a02409c009d31fc9aa4d3263626489f9a060ec0d41bcc39b668c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    62
                  ]
                },
                "page": 1,
                "total_lines": 62,
                "start_line": 1,
                "end_line": 62,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676aabcaf2726b009166ac51>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676aabf4f2726b009166c680>"
                  },
                  {
                    "line": 19,
                    "text": "إضافة خبرة لخبير معنوي"
                  },
                  {
                    "line": 20,
                    "text": "إضافة خبرة لخبير معنوي"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إضافة خبرة للخبراء المعنويين المسجلين في جدول خبراء وزارة العدل."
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
                    "text": "1. بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين."
                  },
                  {
                    "line": 30,
                    "text": "2. إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص."
                  },
                  {
                    "line": 31,
                    "text": "3. عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة."
                  },
                  {
                    "line": 32,
                    "text": "أثناء التقديم للخدمة:"
                  },
                  {
                    "line": 33,
                    "text": "في حال كان هناك عاملون جدد بالشركة غير مسجلين في جدول الخبراء، ويراد إضافتهم عند تقديم الطلب:"
                  },
                  {
                    "line": 34,
                    "text": "1. شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 35,
                    "text": "2. شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير."
                  },
                  {
                    "line": 36,
                    "text": "3. عقد تأمين ضد الأخطار التي يمكن أن تكون مترتبة على أعمال الخبرة، يشمل الخبراء الجدد."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن تتوافر في العاملين لديه في مجال الخبرة المراد إضافتها، الشروط المطلوبة في الشخص الطبيعي."
                  },
                  {
                    "line": 39,
                    "text": "2. ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء."
                  },
                  {
                    "line": 40,
                    "text": "3. إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة."
                  },
                  {
                    "line": 41,
                    "text": "4. أن يكون مجال الخبرة متطابق مع طبيعة نشاط الشركة."
                  },
                  {
                    "line": 42,
                    "text": "5. في حال تم تقديم عقد تأمين جديد، يجب أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة."
                  },
                  {
                    "line": 43,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 44,
                    "text": "مجانية"
                  },
                  {
                    "line": 45,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 46,
                    "text": "40215555"
                  },
                  {
                    "line": 47,
                    "text": "40215372"
                  },
                  {
                    "line": 48,
                    "text": "50518720"
                  },
                  {
                    "line": 49,
                    "text": "info@moj.gov.qa"
                  },
                  {
                    "line": 50,
                    "text": "experts@moj.gov.qa"
                  },
                  {
                    "line": 51,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 52,
                    "text": "شهرين و7 ساعات و11 دقيقة عمل"
                  },
                  {
                    "line": 53,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 54,
                    "text": "لا"
                  },
                  {
                    "line": 55,
                    "text": "نعم"
                  },
                  {
                    "line": 56,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 57,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 58,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 59,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 60,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 61,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 62,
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37489,
    "output_tokens": 85,
    "total_tokens": 37574,
    "provider_total_tokens": 37574,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34759,
    "cache_write_input_tokens": 2729
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.69628271900001
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كل تفاصيل بطاقة إضافة الخبرة. الآن أراجع الحزمة الحالية قبل الكتابة فوقها."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_2RpgFQLPtJSHIF5jRIneH0",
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
        "inputTokens": 2729,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34759,
    "cacheReadInputTokens": 34759,
    "cacheWriteInputTokenCount": 2729,
    "cacheWriteInputTokens": 2729,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 37574
  },
  "metrics": {
    "latencyMs": 1766
  }
}
```

### Model text, verbatim

استوعبت كل تفاصيل بطاقة إضافة الخبرة. الآن أراجع الحزمة الحالية قبل الكتابة فوقها.
## API call 8

[Full submitted request](api_calls/008.request.json) · [Native provider response](api_calls/008.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "استوعبت كل تفاصيل بطاقة إضافة الخبرة. الآن أراجع الحزمة الحالية قبل الكتابة فوقها."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_2RpgFQLPtJSHIF5jRIneH0",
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
          "toolUseId": "tooluse_2RpgFQLPtJSHIF5jRIneH0",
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
                        "sha256": "7f409e1e795c5449c0f0d4f3035f31c1598170bdedfb9ff6b282b15234be067f",
                        "bytes": 3224
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "c7149955b8c40e9a6b46fadf0726bed9d1aaa13c93db5fbeab4f7771a4af9ba1",
                        "bytes": 6127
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
    "input_tokens": 37756,
    "output_tokens": 3932,
    "total_tokens": 41688,
    "provider_total_tokens": 41688,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37488,
    "cache_write_input_tokens": 267
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 34.04872971800023
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة مكتملة. أبني الملفين الجديدين الآن:\n\n**ملاحظات التحليل قبل الكتابة:**\n\nمن بطاقة `QA-MOJ-ADD-EXPERTISE`:\n- الرسوم: **مجانية** [QA-MOJ-ADD-EXPERTISE#p1:L44-L44] → `fee_qar = 0`\n- لا تُذكر: نسبة مساهمة قطرية، تقديم قبل الانتهاء بشهر، تبرير تأخير → كلها `null`\n- الحد الأدنى للخبراء: 3 [QA-MOJ-ADD-EXPERTISE#p1:L39-L39]\n- لا يوجد جدول مأموريات في هذا المسار على الإطلاق"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "qa-moj-add-expertise-pack-v1",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"add_expertise\",\n  \"minimum_experts\": 3,\n  \"fee_qar\": 0,\n  \"minimum_qatari_share_percent\": null,\n  \"application_before_expiry_months\": null,\n  \"late_justification_within_months\": null,\n  \"documents\": {\n    \"قبل_التقديم\": [\n      \"بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين\",\n      \"إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين من الخبراء المسجلين أقل من 3 أشخاص\",\n      \"عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة\"\n    ],\n    \"أثناء_التقديم_عند_إضافة_عاملين_جدد_غير_مسجلين\": [\n      \"شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل\",\n      \"شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير\",\n      \"عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة يشمل الخبراء الجدد\"\n    ]\n  },\n  \"conditions\": [\n    \"أن تتوافر في العاملين في مجال الخبرة المراد إضافتها الشروط المطلوبة في الشخص الطبيعي\",\n    \"ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء\",\n    \"إثبات علاقة الخبراء العاملين بالشركة بالعمل فيها\",\n    \"أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة\",\n    \"في حال تقديم عقد تأمين جديد يجب أن يكون من شركات معتمدة في الدولة\"\n  ],\n  \"unknown_inputs\": {\n    \"staff\": null,\n    \"expiry_date\": null,\n    \"shareholding\": null,\n    \"insurance\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسار إضافة خبرة لخبير معنوي — مقارنة بالتسجيل الأول\n\n> **المصدر:** بطاقات خدمة على منصة شارك (وزارة العدل — قطر)، تاريخ الالتقاط 7 نوفمبر 2026.  \n> **المسار النشط:** إضافة خبرة لخبير معنوي مسجل (`QA-MOJ-ADD-EXPERTISE`)  \n> **مسار المقارنة:** تسجيل قيد شخص معنوي (`QA-MOJ-REGISTER-EXPERT`)\n\n---\n\n## 1. الوثائق السابقة للتقديم\n\n| الوثيقة | التسجيل الأول | إضافة خبرة |\n|---|---|---|\n| السجل التجاري | ✔ مطلوب دائماً | **غير مذكور** |\n| الرخصة التجارية | ✔ مطلوبة دائماً | **غير مذكورة** |\n| قيد المنشأة | ✔ مطلوب دائماً | **غير مذكور** |\n| عقد إيجار / إثبات ملكية المقر | ✔ مطلوب دائماً | **غير مذكور** |\n| عقد عمل للخبراء المسجلين أو كشف الأسماء | عقد عمل فقط | عقد عمل **أو** كشف أسماء |\n| بطاقة قيد الخبير للعاملين (إن كانوا مسجلين) | ✔ | ✔ |\n| إقرار وتعهد بالتبليغ عند النقص عن 3 خبراء | ✔ | ✔ |\n| جدول المأموريات (PDF) | **غير مذكور** | **غير مذكور** |\n\n**خلاصة:** مسار إضافة الخبرة لا يستلزم إعادة تقديم الوثائق التأسيسية للشركة (السجل، الرخصة، قيد المنشأة، عقد الإيجار)، مما يُخفف العبء الوثائقي بشكل ملحوظ مقارنةً بالتسجيل الأول.\n\n---\n\n## 2. الوثائق أثناء التقديم\n\n### مشتركة في كلا المسارَين (عند وجود عاملين غير مسجلين)\n- شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل.\n\n### فارق دقيق في شهادة حسن السيرة والسلوك\n\n| المسار | الشرط |\n|---|---|\n| التسجيل الأول | لثلاثة من العاملين على الأقل |\n| **إضافة خبرة** | **لكل عامل مراد تسجيله كخبير** (أشمل) |\n\n> **تنبيه:** عند إضافة خبرة مع ضم عاملين جدد غير مسجلين، تشترط بطاقة الإضافة شهادة السيرة لكل فرد منهم فردياً، لا لثلاثة فحسب.\n\n### حكر على مسار إضافة الخبرة\n- عقد تأمين يشمل الخبراء الجدد تحديداً (إن قُدِّم عقد جديد).\n\n### غائب في مسار إضافة الخبرة\n- كتاب المجلس الأعلى للقضاء بعدم الإفلاس **غير مذكور** في بطاقة الإضافة.\n\n---\n\n## 3. الخبراء المسجلون مقابل الخبراء الجدد\n\n| الفئة | الحالة | المتطلب الإضافي |\n|---|---|---|\n| خبراء مسجلون حالياً | تقديم بطاقات قيدهم + عقود عمل أو كشف أسماء | لا يوجد |\n| عاملون جدد غير مسجلين يُراد إضافتهم | اختياري عند تقديم الطلب | شهادة لياقة + شهادة سيرة لكل فرد + عقد تأمين يشملهم |\n\n**ملاحظة:** الحد الأدنى للخبراء العاملين بالشركة يظل 3 خبراء في جميع الأحوال.\n\n---\n\n## 4. جدول المأموريات\n\n**غير موجود في بطاقة إضافة الخبرة.**  \nجدول المأموريات (بصيغة PDF، يتضمن: نوع المأمورية ورقمها، رقم القضية، والأطراف) **حكرٌ على مسار التجديد** وليس مطلوباً هنا.\n\n---\n\n## 5. مقارنة الرسوم والمعاملات العددية\n\n| المعامل | التسجيل الأول | التجديد | **إضافة خبرة** |\n|---|---|---|---|\n| رسم الشركة | 1,500 ريال | 500 ريال | **مجانية (0 ريال)** |\n| رسم كل خبير | 500 ريال | غير محدد في البطاقة | **مجانية** |\n| الحد الأدنى للخبراء | 3 | 3 | **3** |\n| نسبة مساهمة قطرية | 51% | 51% | **null — غير مذكورة في البطاقة** |\n| تقديم قبل انتهاء القيد | — | شهر | **null — غير مذكور** |\n| تبرير التأخير | — | خلال 3 أشهر | **null — غير مذكور** |\n\n> **تنبيه على null:** تسجيل القيمة `null` للمعاملات العددية غير المذكورة في بطاقة إضافة الخبرة لا يعني إعفاءً قانونياً؛ يعني فقط أن البطاقة لا تنص عليها صراحةً.\n\n---\n\n## 6. الاشتراطات الفارقة بين المسارات\n\n| الاشتراط | التسجيل الأول | **إضافة خبرة** |\n|---|---|---|\n| مطابقة مجال الخبرة لنشاط الشركة | ✔ | ✔ |\n| إثبات علاقة الخبراء بالشركة | ✔ | ✔ |\n| الحد الأدنى 3 خبراء | ✔ | ✔ |\n| نسبة الشريك القطري ≥ 51% | ✔ | **غير مذكورة في بطاقة الإضافة** |\n| صاحب الشركة أو المدير المفوض خبير طبيعي | ✔ | **غير مذكور في بطاقة الإضافة** |\n| عدم الإفلاس بحكم نهائي | ✔ | **غير مذكور في بطاقة الإضافة** |\n| التأمين من شركة معتمدة | ✔ | ✔ (مشروط بتقديم عقد جديد) |\n\n---\n\n## 7. مدخلات مجهولة (unknown_inputs)\n\nالحقول التالية مطلوبة لاستكمال الملف الفعلي وغير متاحة من البطاقات الرسمية:\n\n- **staff:** أسماء وبيانات الخبراء العاملين حالياً وأي عاملين جدد مراد إضافتهم.\n- **expiry_date:** تاريخ انتهاء القيد الحالي (لا يؤثر في مسار الإضافة لكنه مرجعي).\n- **shareholding:** نسبة المساهمة القطرية الفعلية (البطاقة لا تذكرها لكن قد تسري قواعد قانونية أخرى).\n- **insurance:** تفاصيل عقد التأمين السائد ومدى شموله للخبراء المراد إضافتهم.\n\n---\n\n## المصادر\n\n- بطاقة إضافة خبرة: `QA-MOJ-ADD-EXPERTISE` — الوثائق [L29-L36]، الاشتراطات [L38-L42]، الرسوم [L44-L44]\n- بطاقة تسجيل أول: `QA-MOJ-REGISTER-EXPERT` — الوثائق [L30-L42]، الاشتراطات [L44-L52]، الرسوم [L54-L55]\n- بطاقة تجديد: `QA-MOJ-RENEW-EXPERT` — للمقارنة المرجعية [L29-L57]\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_teJGXkkA0FP3PxnQYHcMQc",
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
        "inputTokens": 267,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37488,
    "cacheReadInputTokens": 37488,
    "cacheWriteInputTokenCount": 267,
    "cacheWriteInputTokens": 267,
    "inputTokens": 1,
    "outputTokens": 3932,
    "serverToolUsage": {},
    "totalTokens": 41688
  },
  "metrics": {
    "latencyMs": 33305
  }
}
```

### Model text, verbatim

المراجعة مكتملة. أبني الملفين الجديدين الآن:

**ملاحظات التحليل قبل الكتابة:**

من بطاقة `QA-MOJ-ADD-EXPERTISE`:
- الرسوم: **مجانية** [QA-MOJ-ADD-EXPERTISE#p1:L44-L44] → `fee_qar = 0`
- لا تُذكر: نسبة مساهمة قطرية، تقديم قبل الانتهاء بشهر، تبرير تأخير → كلها `null`
- الحد الأدنى للخبراء: 3 [QA-MOJ-ADD-EXPERTISE#p1:L39-L39]
- لا يوجد جدول مأموريات في هذا المسار على الإطلاق
## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "المراجعة مكتملة. أبني الملفين الجديدين الآن:\n\n**ملاحظات التحليل قبل الكتابة:**\n\nمن بطاقة `QA-MOJ-ADD-EXPERTISE`:\n- الرسوم: **مجانية** [QA-MOJ-ADD-EXPERTISE#p1:L44-L44] → `fee_qar = 0`\n- لا تُذكر: نسبة مساهمة قطرية، تقديم قبل الانتهاء بشهر، تبرير تأخير → كلها `null`\n- الحد الأدنى للخبراء: 3 [QA-MOJ-ADD-EXPERTISE#p1:L39-L39]\n- لا يوجد جدول مأموريات في هذا المسار على الإطلاق"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "qa-moj-add-expertise-pack-v1",
            "expected_revision": 1,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"add_expertise\",\n  \"minimum_experts\": 3,\n  \"fee_qar\": 0,\n  \"minimum_qatari_share_percent\": null,\n  \"application_before_expiry_months\": null,\n  \"late_justification_within_months\": null,\n  \"documents\": {\n    \"قبل_التقديم\": [\n      \"بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين\",\n      \"إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين من الخبراء المسجلين أقل من 3 أشخاص\",\n      \"عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة\"\n    ],\n    \"أثناء_التقديم_عند_إضافة_عاملين_جدد_غير_مسجلين\": [\n      \"شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل\",\n      \"شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير\",\n      \"عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة يشمل الخبراء الجدد\"\n    ]\n  },\n  \"conditions\": [\n    \"أن تتوافر في العاملين في مجال الخبرة المراد إضافتها الشروط المطلوبة في الشخص الطبيعي\",\n    \"ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء\",\n    \"إثبات علاقة الخبراء العاملين بالشركة بالعمل فيها\",\n    \"أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة\",\n    \"في حال تقديم عقد تأمين جديد يجب أن يكون من شركات معتمدة في الدولة\"\n  ],\n  \"unknown_inputs\": {\n    \"staff\": null,\n    \"expiry_date\": null,\n    \"shareholding\": null,\n    \"insurance\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسار إضافة خبرة لخبير معنوي — مقارنة بالتسجيل الأول\n\n> **المصدر:** بطاقات خدمة على منصة شارك (وزارة العدل — قطر)، تاريخ الالتقاط 7 نوفمبر 2026.  \n> **المسار النشط:** إضافة خبرة لخبير معنوي مسجل (`QA-MOJ-ADD-EXPERTISE`)  \n> **مسار المقارنة:** تسجيل قيد شخص معنوي (`QA-MOJ-REGISTER-EXPERT`)\n\n---\n\n## 1. الوثائق السابقة للتقديم\n\n| الوثيقة | التسجيل الأول | إضافة خبرة |\n|---|---|---|\n| السجل التجاري | ✔ مطلوب دائماً | **غير مذكور** |\n| الرخصة التجارية | ✔ مطلوبة دائماً | **غير مذكورة** |\n| قيد المنشأة | ✔ مطلوب دائماً | **غير مذكور** |\n| عقد إيجار / إثبات ملكية المقر | ✔ مطلوب دائماً | **غير مذكور** |\n| عقد عمل للخبراء المسجلين أو كشف الأسماء | عقد عمل فقط | عقد عمل **أو** كشف أسماء |\n| بطاقة قيد الخبير للعاملين (إن كانوا مسجلين) | ✔ | ✔ |\n| إقرار وتعهد بالتبليغ عند النقص عن 3 خبراء | ✔ | ✔ |\n| جدول المأموريات (PDF) | **غير مذكور** | **غير مذكور** |\n\n**خلاصة:** مسار إضافة الخبرة لا يستلزم إعادة تقديم الوثائق التأسيسية للشركة (السجل، الرخصة، قيد المنشأة، عقد الإيجار)، مما يُخفف العبء الوثائقي بشكل ملحوظ مقارنةً بالتسجيل الأول.\n\n---\n\n## 2. الوثائق أثناء التقديم\n\n### مشتركة في كلا المسارَين (عند وجود عاملين غير مسجلين)\n- شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل.\n\n### فارق دقيق في شهادة حسن السيرة والسلوك\n\n| المسار | الشرط |\n|---|---|\n| التسجيل الأول | لثلاثة من العاملين على الأقل |\n| **إضافة خبرة** | **لكل عامل مراد تسجيله كخبير** (أشمل) |\n\n> **تنبيه:** عند إضافة خبرة مع ضم عاملين جدد غير مسجلين، تشترط بطاقة الإضافة شهادة السيرة لكل فرد منهم فردياً، لا لثلاثة فحسب.\n\n### حكر على مسار إضافة الخبرة\n- عقد تأمين يشمل الخبراء الجدد تحديداً (إن قُدِّم عقد جديد).\n\n### غائب في مسار إضافة الخبرة\n- كتاب المجلس الأعلى للقضاء بعدم الإفلاس **غير مذكور** في بطاقة الإضافة.\n\n---\n\n## 3. الخبراء المسجلون مقابل الخبراء الجدد\n\n| الفئة | الحالة | المتطلب الإضافي |\n|---|---|---|\n| خبراء مسجلون حالياً | تقديم بطاقات قيدهم + عقود عمل أو كشف أسماء | لا يوجد |\n| عاملون جدد غير مسجلين يُراد إضافتهم | اختياري عند تقديم الطلب | شهادة لياقة + شهادة سيرة لكل فرد + عقد تأمين يشملهم |\n\n**ملاحظة:** الحد الأدنى للخبراء العاملين بالشركة يظل 3 خبراء في جميع الأحوال.\n\n---\n\n## 4. جدول المأموريات\n\n**غير موجود في بطاقة إضافة الخبرة.**  \nجدول المأموريات (بصيغة PDF، يتضمن: نوع المأمورية ورقمها، رقم القضية، والأطراف) **حكرٌ على مسار التجديد** وليس مطلوباً هنا.\n\n---\n\n## 5. مقارنة الرسوم والمعاملات العددية\n\n| المعامل | التسجيل الأول | التجديد | **إضافة خبرة** |\n|---|---|---|---|\n| رسم الشركة | 1,500 ريال | 500 ريال | **مجانية (0 ريال)** |\n| رسم كل خبير | 500 ريال | غير محدد في البطاقة | **مجانية** |\n| الحد الأدنى للخبراء | 3 | 3 | **3** |\n| نسبة مساهمة قطرية | 51% | 51% | **null — غير مذكورة في البطاقة** |\n| تقديم قبل انتهاء القيد | — | شهر | **null — غير مذكور** |\n| تبرير التأخير | — | خلال 3 أشهر | **null — غير مذكور** |\n\n> **تنبيه على null:** تسجيل القيمة `null` للمعاملات العددية غير المذكورة في بطاقة إضافة الخبرة لا يعني إعفاءً قانونياً؛ يعني فقط أن البطاقة لا تنص عليها صراحةً.\n\n---\n\n## 6. الاشتراطات الفارقة بين المسارات\n\n| الاشتراط | التسجيل الأول | **إضافة خبرة** |\n|---|---|---|\n| مطابقة مجال الخبرة لنشاط الشركة | ✔ | ✔ |\n| إثبات علاقة الخبراء بالشركة | ✔ | ✔ |\n| الحد الأدنى 3 خبراء | ✔ | ✔ |\n| نسبة الشريك القطري ≥ 51% | ✔ | **غير مذكورة في بطاقة الإضافة** |\n| صاحب الشركة أو المدير المفوض خبير طبيعي | ✔ | **غير مذكور في بطاقة الإضافة** |\n| عدم الإفلاس بحكم نهائي | ✔ | **غير مذكور في بطاقة الإضافة** |\n| التأمين من شركة معتمدة | ✔ | ✔ (مشروط بتقديم عقد جديد) |\n\n---\n\n## 7. مدخلات مجهولة (unknown_inputs)\n\nالحقول التالية مطلوبة لاستكمال الملف الفعلي وغير متاحة من البطاقات الرسمية:\n\n- **staff:** أسماء وبيانات الخبراء العاملين حالياً وأي عاملين جدد مراد إضافتهم.\n- **expiry_date:** تاريخ انتهاء القيد الحالي (لا يؤثر في مسار الإضافة لكنه مرجعي).\n- **shareholding:** نسبة المساهمة القطرية الفعلية (البطاقة لا تذكرها لكن قد تسري قواعد قانونية أخرى).\n- **insurance:** تفاصيل عقد التأمين السائد ومدى شموله للخبراء المراد إضافتهم.\n\n---\n\n## المصادر\n\n- بطاقة إضافة خبرة: `QA-MOJ-ADD-EXPERTISE` — الوثائق [L29-L36]، الاشتراطات [L38-L42]، الرسوم [L44-L44]\n- بطاقة تسجيل أول: `QA-MOJ-REGISTER-EXPERT` — الوثائق [L30-L42]، الاشتراطات [L44-L52]، الرسوم [L54-L55]\n- بطاقة تجديد: `QA-MOJ-RENEW-EXPERT` — للمقارنة المرجعية [L29-L57]\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_teJGXkkA0FP3PxnQYHcMQc",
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
          "toolUseId": "tooluse_teJGXkkA0FP3PxnQYHcMQc",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "bbb7534b83849b8e7d68dc6138591d8eaf85123a49db95abece2bf742224796c",
                    "bytes": 1869
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "879ce3b6b9a644b057fc4c54dee7a5ca88b97f86f9e426e1c183419a3576181e",
                    "bytes": 6795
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
    "input_tokens": 52648,
    "output_tokens": 861,
    "total_tokens": 53509,
    "provider_total_tokens": 53509,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37755,
    "cache_write_input_tokens": 14892
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.867283656999916
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة بنجاح في **المراجعة 2**. إليك ملخص ما تم:\n\n---\n\n## ما تغيّر عن الحزمة السابقة — بالاستناد إلى الوثائق\n\n### `result.json` — القرارات العددية\n\n| الحقل | الحزمة القديمة (تجديد) | الحزمة الجديدة (إضافة خبرة) | المستند |\n|---|---|---|---|\n| `scope` | `\"renewal\"` | **`\"add_expertise\"`** | — |\n| `fee_qar` | `500` | **`0`** | «مجانية» [QA-MOJ-ADD-EXPERTISE#p1:L44-L44] |\n| `minimum_qatari_share_percent` | `51` | **`null`** | البطاقة لا تذكرها [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |\n| `application_before_expiry_months` | `1` | **`null`** | البطاقة لا تذكره [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |\n| `late_justification_within_months` | `3` | **`null`** | البطاقة لا تذكره [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |\n| `minimum_experts` | `3` | **`3`** (بقي) | [QA-MOJ-ADD-EXPERTISE#p1:L39-L39] |\n\n> **تحذير:** `null` في الحقول العددية لا يعني إعفاءً قانونياً؛ يعني فقط أن بطاقة مسار إضافة الخبرة لا تنص على هذه القيود صراحةً.\n\n### `documents` — ما حُذف وما أُضيف\n- **حُذفت:** جميع وثائق التجديد الخاصة (السجل التجاري، الرخصة، قيد المنشأة، عقد الإيجار، جدول المأموريات، تبرير التأخير، كتاب عدم الإفلاس) [QA-MOJ-ADD-EXPERTISE#p1:L28-L36]\n- **بقي:** بطاقة القيد، الإقرار والتعهد، عقد العمل/كشف الأسماء [QA-MOJ-ADD-EXPERTISE#p1:L29-L31]\n- **فارق السيرة الذاتية:** التسجيل الأول يشترط حسن السيرة لثلاثة [QA-MOJ-REGISTER-EXPERT#p1:L42-L42]؛ إضافة الخبرة تشترطها **لكل عامل** مراد تسجيله [QA-MOJ-ADD-EXPERTISE#p1:L35-L35]\n\n### المسارات المحلية للملفات\n```\nbundle/revision-2/result.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14892,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37755,
    "cacheReadInputTokens": 37755,
    "cacheWriteInputTokenCount": 14892,
    "cacheWriteInputTokens": 14892,
    "inputTokens": 1,
    "outputTokens": 861,
    "serverToolUsage": {},
    "totalTokens": 53509
  },
  "metrics": {
    "latencyMs": 9946
  }
}
````

### Model text, verbatim

الحزمة محفوظة بنجاح في **المراجعة 2**. إليك ملخص ما تم:

---

## ما تغيّر عن الحزمة السابقة — بالاستناد إلى الوثائق

### `result.json` — القرارات العددية

| الحقل | الحزمة القديمة (تجديد) | الحزمة الجديدة (إضافة خبرة) | المستند |
|---|---|---|---|
| `scope` | `"renewal"` | **`"add_expertise"`** | — |
| `fee_qar` | `500` | **`0`** | «مجانية» [QA-MOJ-ADD-EXPERTISE#p1:L44-L44] |
| `minimum_qatari_share_percent` | `51` | **`null`** | البطاقة لا تذكرها [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |
| `application_before_expiry_months` | `1` | **`null`** | البطاقة لا تذكره [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |
| `late_justification_within_months` | `3` | **`null`** | البطاقة لا تذكره [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |
| `minimum_experts` | `3` | **`3`** (بقي) | [QA-MOJ-ADD-EXPERTISE#p1:L39-L39] |

> **تحذير:** `null` في الحقول العددية لا يعني إعفاءً قانونياً؛ يعني فقط أن بطاقة مسار إضافة الخبرة لا تنص على هذه القيود صراحةً.

### `documents` — ما حُذف وما أُضيف
- **حُذفت:** جميع وثائق التجديد الخاصة (السجل التجاري، الرخصة، قيد المنشأة، عقد الإيجار، جدول المأموريات، تبرير التأخير، كتاب عدم الإفلاس) [QA-MOJ-ADD-EXPERTISE#p1:L28-L36]
- **بقي:** بطاقة القيد، الإقرار والتعهد، عقد العمل/كشف الأسماء [QA-MOJ-ADD-EXPERTISE#p1:L29-L31]
- **فارق السيرة الذاتية:** التسجيل الأول يشترط حسن السيرة لثلاثة [QA-MOJ-REGISTER-EXPERT#p1:L42-L42]؛ إضافة الخبرة تشترطها **لكل عامل** مراد تسجيله [QA-MOJ-ADD-EXPERTISE#p1:L35-L35]

### المسارات المحلية للملفات
```
bundle/revision-2/result.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 8,
    "agent_steps": 17,
    "user_turns": 1,
    "input_tokens": 227661,
    "output_tokens": 9236,
    "total_tokens": 236897,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 227661,
      "output_tokens": 9236,
      "total_tokens": 236897
    },
    "bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 182566,
      "cache_write_input_tokens": 45082,
      "output_tokens": 9236
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 182566,
      "cache_write_input_tokens": 45082,
      "output_tokens": 9236
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3224 bytes; SHA-256 `7f409e1e795c5449c0f0d4f3035f31c1598170bdedfb9ff6b282b15234be067f`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 6127 bytes; SHA-256 `c7149955b8c40e9a6b46fadf0726bed9d1aaa13c93db5fbeab4f7771a4af9ba1`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1869 bytes; SHA-256 `bbb7534b83849b8e7d68dc6138591d8eaf85123a49db95abece2bf742224796c`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6795 bytes; SHA-256 `879ce3b6b9a644b057fc4c54dee7a5ca88b97f86f9e426e1c183419a3576181e`.
