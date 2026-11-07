# Exact Bedrock Converse walkthrough — GOV-TA-SA-006-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-006-ar",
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
    "conditions_sha256": "8d2f58f1c1f43496fca9383ea303b158060947e0a2931950d123bb8cae12988d",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "أعد دليلاً عملياً للمعلومات التي تثبتها بطاقتا إدارة الاعتراضات وإدارة المدد الإضافية للأراضي البيضاء. نريد تحديد خطوات استعراض ملف قائم والتمييز بينها وبين إنشاء طلب جديد أو صدور قرار فيه. احفظ result.json بمفاتيح objection,extension,contradictions,follow_up,unknown_inputs. objection يحتوي existing_case_required,active_account_required قيماً منطقية وfiling_deadline_days,decision_deadline_days أعداداً أو null إذا لم يرد حد. extension يحتوي existing_case_required,active_account_required قيماً منطقية وallowed_extension_days,decision_deadline_days أعداداً أو null. contradictions قائمة بالفروق داخل البطاقات، وfollow_up قائمة الاستفسارات الدقيقة قبل بناء دليل تقديم كامل. unknown_inputs يحتوي case_id,land,fee_decision,progress_report بقيم null. اكتب review.md يحفظ الخطوات المدعومة والجمهور المستهدف والقيود الزمنية دون تحويل وصف عام إلى إجراء غير موثق. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8615,
    "output_tokens": 28,
    "total_tokens": 8643,
    "provider_total_tokens": 8643,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 624
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6080809459999728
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
            "toolUseId": "tooluse_tS2uNU1hXBbtAgmqGSGEdI",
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
        "inputTokens": 624,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 624,
    "cacheWriteInputTokens": 624,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8643
  },
  "metrics": {
    "latencyMs": 901
  }
}
```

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
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_tS2uNU1hXBbtAgmqGSGEdI",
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
          "toolUseId": "tooluse_tS2uNU1hXBbtAgmqGSGEdI",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-MOMAH-OBJECTIONS",
                    "title": "إدارة الاعتراضات",
                    "url": "https://momah.gov.sa/ar/e-services/adart-alatradat",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:26:29.202232+00:00",
                    "sha256": "9e5ddfffc0593b0259ac019b796a81723bf29311640a06812368388cccda3de3",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      293
                    ]
                  },
                  {
                    "document_id": "SA-MOMAH-EXTENSIONS",
                    "title": "إدارة المدد الإضافية",
                    "url": "https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:26:29.710013+00:00",
                    "sha256": "2cb5bbed891c23ccaa276007d24e17661dba8363a4c68da29b769e1068902588",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      299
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
    "input_tokens": 8993,
    "output_tokens": 54,
    "total_tokens": 9047,
    "provider_total_tokens": 9047,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8612,
    "cache_write_input_tokens": 380
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6466600680000738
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
              "document_id": "SA-MOMAH-OBJECTIONS"
            },
            "name": "read_document",
            "toolUseId": "tooluse_SQ7GhAerltJnOoZeV7Agpi",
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
        "inputTokens": 380,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8612,
    "cacheReadInputTokens": 8612,
    "cacheWriteInputTokenCount": 380,
    "cacheWriteInputTokens": 380,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 9047
  },
  "metrics": {
    "latencyMs": 945
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-MOMAH-OBJECTIONS"
          },
          "name": "read_document",
          "toolUseId": "tooluse_SQ7GhAerltJnOoZeV7Agpi",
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
          "toolUseId": "tooluse_SQ7GhAerltJnOoZeV7Agpi",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OBJECTIONS",
                  "title": "إدارة الاعتراضات",
                  "url": "https://momah.gov.sa/ar/e-services/adart-alatradat",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.202232+00:00",
                  "sha256": "9e5ddfffc0593b0259ac019b796a81723bf29311640a06812368388cccda3de3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    293
                  ]
                },
                "page": 1,
                "total_lines": 293,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/adart-alatradat#main-content>"
                  },
                  {
                    "line": 2,
                    "text": "﻿"
                  },
                  {
                    "line": 3,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعوديةكيف تتحقق"
                  },
                  {
                    "line": 4,
                    "text": "الإعدادات"
                  },
                  {
                    "line": 5,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 6,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 14,
                    "text": "طباعة"
                  },
                  {
                    "line": 15,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 16,
                    "text": "أدوات سهولة الوصول"
                  },
                  {
                    "line": 17,
                    "text": "روابط المواقع الالكترونية الرسمية السعودية تنتهي بgov.saجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـgov.sa"
                  },
                  {
                    "line": 18,
                    "text": "المواقع الالكترونية الحكومية تستخدم بروتوكولHTTPS للتشفير و الأمان.تحقق من الموقع يستخدم بروتكول HTTPS"
                  },
                  {
                    "line": 19,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم:20260115074 <https://momah.gov.sa/ministry/raqmi>"
                  },
                  {
                    "line": 20,
                    "text": "[image: الرئيسية] https://momah.gov.sa/themes/custom/momrah-theme/logo.svg <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 21,
                    "text": "القائمة الرئيسية"
                  },
                  {
                    "line": 22,
                    "text": "الوزارة <https://momah.gov.sa/menu/ministry>"
                  },
                  {
                    "line": 23,
                    "text": "عن الوزارة"
                  },
                  {
                    "line": 24,
                    "text": "من نحن <https://momah.gov.sa/ar/about>"
                  },
                  {
                    "line": 25,
                    "text": "الهيكل التنظيمي <https://momah.gov.sa/ar/organizational-structure>"
                  },
                  {
                    "line": 26,
                    "text": "السيرة الذاتية لمعالي الوزير <https://momah.gov.sa/ar/ministercv>"
                  },
                  {
                    "line": 27,
                    "text": "المبادرات المساهمة في 2030 <https://momah.gov.sa/ar/initiatives>"
                  },
                  {
                    "line": 28,
                    "text": "البيانات والمشاركة"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الإلكترونية <https://momah.gov.sa/ar/node/16369>"
                  },
                  {
                    "line": 30,
                    "text": "البيانات المفتوحة <https://momah.gov.sa/ar/open-data>"
                  },
                  {
                    "line": 31,
                    "text": "مكتبة الدراسات <https://momah.gov.sa/ar/studies-library>"
                  },
                  {
                    "line": 32,
                    "text": "المصطلحات <https://momah.gov.sa/ar/dictionary>"
                  },
                  {
                    "line": 33,
                    "text": "الأنظمة والسياسات"
                  },
                  {
                    "line": 34,
                    "text": "الأنظمة واللوائح <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 35,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 36,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 37,
                    "text": "سياسة الإستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 38,
                    "text": "خطط الكوارث <https://momah.gov.sa/ar/disaster-plans>"
                  },
                  {
                    "line": 39,
                    "text": "المنصات <https://momah.gov.sa/menu/programs>"
                  },
                  {
                    "line": 40,
                    "text": "بلدي <https://balady.gov.sa>"
                  },
                  {
                    "line": 41,
                    "text": "فرص <https://furas.momah.gov.sa/>"
                  },
                  {
                    "line": 42,
                    "text": "إتمام <https://etmam.momah.gov.sa/>"
                  },
                  {
                    "line": 43,
                    "text": "سكني <https://sakani.sa>"
                  },
                  {
                    "line": 44,
                    "text": "إيجار <https://momah.gov.sa/ar/node/17078>"
                  },
                  {
                    "line": 45,
                    "text": "التحفيز العقاري <https://lo.momah.gov.sa/>"
                  },
                  {
                    "line": 46,
                    "text": "مُـلاّك <https://mullak.rega.gov.sa/>"
                  },
                  {
                    "line": 47,
                    "text": "الإسكان التنموي <https://tanmawi.momah.gov.sa/>"
                  },
                  {
                    "line": 48,
                    "text": "البناء المستدام <https://mostadam.sa/ar>"
                  },
                  {
                    "line": 49,
                    "text": "فرز الوحدات العقارية <https://subdivision-services.rega.gov.sa/>"
                  },
                  {
                    "line": 50,
                    "text": "المعهد العقاري السعودي <https://momah.gov.sa/ar/node/16790>"
                  },
                  {
                    "line": 51,
                    "text": "مبادرة البناء الحديث <https://mc.momah.gov.sa/>"
                  },
                  {
                    "line": 52,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 53,
                    "text": "المركز الإعلامي <https://momah.gov.sa/menu/media-center>"
                  },
                  {
                    "line": 54,
                    "text": "أخبار الوزارة <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 55,
                    "text": "المجلة <https://momah.gov.sa/ar/housing-magazine>"
                  },
                  {
                    "line": 56,
                    "text": "الأدلة والهويات الاتصالية <https://momah.gov.sa/ar/identity>"
                  },
                  {
                    "line": 57,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 58,
                    "text": "الاعلانات <https://momah.gov.sa/ar/announcements>"
                  },
                  {
                    "line": 59,
                    "text": "الاستبيانات <https://momah.gov.sa/ar/surveys>"
                  },
                  {
                    "line": 60,
                    "text": "وسائل التواصل الاجتماعي <https://momah.gov.sa/ar/social-media>"
                  },
                  {
                    "line": 61,
                    "text": "نشرة الإسكان <https://momah.gov.sa/ar/housing-periodical>"
                  },
                  {
                    "line": 62,
                    "text": "تواصل معنا <https://momah.gov.sa/menu/contacts>"
                  },
                  {
                    "line": 63,
                    "text": "المساعدة والدعم <https://momah.gov.sa/ar/help-and-support>"
                  },
                  {
                    "line": 64,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 65,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 66,
                    "text": "رأيك يهمنا <https://momah.gov.sa/form/your-opinion>"
                  },
                  {
                    "line": 67,
                    "text": "مركز الابتكار <https://momah.gov.sa/ar/innovationplatform>"
                  },
                  {
                    "line": 68,
                    "text": "الوظائف <https://momah.gov.sa/ar/node/14717>"
                  },
                  {
                    "line": 69,
                    "text": "تواصل مع معالي الوزير <https://momah.gov.sa/ar/node/15032>"
                  },
                  {
                    "line": 70,
                    "text": "الشراكات و التعاون الدولي <https://momah.gov.sa/form/partnerships-and-cooperation>"
                  },
                  {
                    "line": 71,
                    "text": "الاستعلام عن المعاملات <https://momah.gov.sa/ar/node/16900>"
                  },
                  {
                    "line": 72,
                    "text": "بحث"
                  },
                  {
                    "line": 73,
                    "text": "بحث"
                  },
                  {
                    "line": 74,
                    "text": "بحث"
                  },
                  {
                    "line": 75,
                    "text": "البحث المتقدم <https://momah.gov.sa/ar/content-search>"
                  },
                  {
                    "line": 76,
                    "text": "نتائج البحث"
                  },
                  {
                    "line": 77,
                    "text": "ترتيب حسب"
                  },
                  {
                    "line": 78,
                    "text": "تصفية"
                  },
                  {
                    "line": 79,
                    "text": "نوع المحتوى"
                  },
                  {
                    "line": 80,
                    "text": "news الأخبار"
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
    "input_tokens": 11929,
    "output_tokens": 92,
    "total_tokens": 12021,
    "provider_total_tokens": 12021,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8992,
    "cache_write_input_tokens": 2936
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8493085889999747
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
              "document_id": "SA-MOMAH-OBJECTIONS",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_71DpMeUvfc3tpzMVaFLFtx",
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
        "inputTokens": 2936,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8992,
    "cacheReadInputTokens": 8992,
    "cacheWriteInputTokenCount": 2936,
    "cacheWriteInputTokens": 2936,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 12021
  },
  "metrics": {
    "latencyMs": 1241
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-MOMAH-OBJECTIONS",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_71DpMeUvfc3tpzMVaFLFtx",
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
          "toolUseId": "tooluse_71DpMeUvfc3tpzMVaFLFtx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OBJECTIONS",
                  "title": "إدارة الاعتراضات",
                  "url": "https://momah.gov.sa/ar/e-services/adart-alatradat",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.202232+00:00",
                  "sha256": "9e5ddfffc0593b0259ac019b796a81723bf29311640a06812368388cccda3de3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    293
                  ]
                },
                "page": 1,
                "total_lines": 293,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
                "lines": [
                  {
                    "line": 81,
                    "text": "identities الأدلة والهويات الإتصالية"
                  },
                  {
                    "line": 82,
                    "text": "faq الأسئلة الشائعة"
                  },
                  {
                    "line": 83,
                    "text": "announcements الإعلانات"
                  },
                  {
                    "line": 84,
                    "text": "open_data البيانات المفتوحة"
                  },
                  {
                    "line": 85,
                    "text": "challenges التحديات"
                  },
                  {
                    "line": 86,
                    "text": "apps التطبيقات"
                  },
                  {
                    "line": 87,
                    "text": "e_services الخدمات الإلكترونية"
                  },
                  {
                    "line": 88,
                    "text": "curriculum_vitae السيرة الذاتية"
                  },
                  {
                    "line": 89,
                    "text": "disasters الطوارئ والكوارث"
                  },
                  {
                    "line": 90,
                    "text": "events الفعاليات"
                  },
                  {
                    "line": 91,
                    "text": "regulations اللوائح والاشتراطات"
                  },
                  {
                    "line": 92,
                    "text": "initiatives المبادرات"
                  },
                  {
                    "line": 93,
                    "text": "electronic_participation المشاركة الإلكترونية"
                  },
                  {
                    "line": 94,
                    "text": "programs برامج"
                  },
                  {
                    "line": 95,
                    "text": "branches دليل الفروع"
                  },
                  {
                    "line": 96,
                    "text": "partner شريك"
                  },
                  {
                    "line": 97,
                    "text": "page صفحة أساسية"
                  },
                  {
                    "line": 98,
                    "text": "request_open_data طلب بيانات مفتوحة"
                  },
                  {
                    "line": 99,
                    "text": "housing_magazine مجلة الإسكان"
                  },
                  {
                    "line": 100,
                    "text": "systems نظم وتطبيقات الوزارة"
                  },
                  {
                    "line": 101,
                    "text": "minister وزير"
                  },
                  {
                    "line": 102,
                    "text": "agency وكالات الوزارة"
                  },
                  {
                    "line": 103,
                    "text": "عمل تصفية"
                  },
                  {
                    "line": 104,
                    "text": "ازالة التصفية"
                  },
                  {
                    "line": 105,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 106,
                    "text": "الأخبار <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 107,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 108,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 109,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 110,
                    "text": "English <https://momah.gov.sa/en/e-services/appeal-management>"
                  },
                  {
                    "line": 111,
                    "text": "Breadcrumb"
                  },
                  {
                    "line": 112,
                    "text": "الرئيسية <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 113,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 114,
                    "text": "إدارة الاعتراضات"
                  },
                  {
                    "line": 115,
                    "text": "إدارة الاعتراضات"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 117,
                    "text": "الاعتراضات"
                  },
                  {
                    "line": 118,
                    "text": "اعتراض على الرسوم"
                  },
                  {
                    "line": 119,
                    "text": "حالة الاعتراض"
                  },
                  {
                    "line": 120,
                    "text": "قرار الرسوم."
                  },
                  {
                    "line": 121,
                    "text": "رسوم الأراضي البيضاء."
                  },
                  {
                    "line": 122,
                    "text": "تتيح الخدمة تقديم اعتراض على قرار فرض الرسم ومتابعة الاعتراض المقدم ورفع الوثائق الداعمة."
                  },
                  {
                    "line": 123,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 124,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 125,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 126,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 127,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 128,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 129,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 130,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 131,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 132,
                    "text": "طباعة"
                  },
                  {
                    "line": 133,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 134,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 135,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 136,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 137,
                    "text": "1. تسجيل الدخول عبر \"النفاذ الوطني الموحد\"."
                  },
                  {
                    "line": 138,
                    "text": "2. اختيار خدمة \"إدارة الاعتراضات\" من قائمة الخدمات."
                  },
                  {
                    "line": 139,
                    "text": "3. عرض قائمة الاعتراضات وتصفية النتائج باستخدام معايير البحث."
                  },
                  {
                    "line": 140,
                    "text": "4. اختيار الاعتراض المطلوب لاستعراض حالته وتفاصيله."
                  },
                  {
                    "line": 141,
                    "text": "منصة الأراضي البيضاء - ويب"
                  },
                  {
                    "line": 142,
                    "text": "لا يوجد اشتراطات أو غرامات"
                  },
                  {
                    "line": 143,
                    "text": "امتلاك حساب نشط على منصة الأراضي البيضاء"
                  },
                  {
                    "line": 144,
                    "text": "يلزم وجود اعتراض مقدم مسبقًا للاستفادة من إجراءات الخدمة.\""
                  },
                  {
                    "line": 145,
                    "text": "لا تتطلب هذه الخدمة أي مستندات."
                  },
                  {
                    "line": 146,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 147,
                    "text": "ملاك الأراضي ووكلاؤهم والمفوَّضون عنهم"
                  },
                  {
                    "line": 148,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 149,
                    "text": "فوري"
                  },
                  {
                    "line": 150,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 151,
                    "text": "منصة الأراضي البيضاء - ويب"
                  },
                  {
                    "line": 152,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 153,
                    "text": "29/04/2017"
                  },
                  {
                    "line": 154,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 155,
                    "text": "إنجليزي, عربي"
                  },
                  {
                    "line": 156,
                    "text": "رسوم تقديم الخدمة"
                  },
                  {
                    "line": 157,
                    "text": "حاسبة الرسوم <https://momah.gov.sa/ar/e-services/%D9%85%D8%AC%D8%A7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 158,
                    "text": "قنوات الدفع"
                  },
                  {
                    "line": 159,
                    "text": "تحميل دليل المستخدم <https://momah.gov.sa/sites/default/files/2026-10/_%D8%A7%D9%95%D8%AF%D8%A7%D8%B1%D8%A9%20%D8%A7%D9%84%D8%A7%D8%B9%D8%AA%D8%B1%D8%A7%D8%B6%D8%A7%D8%AA.pdf>"
                  },
                  {
                    "line": 160,
                    "text": "خدمة العملاء"
                  },
                  {
                    "line": 161,
                    "text": "الهاتف"
                  },
                  {
                    "line": 162,
                    "text": "920022440 <tel:920022440>"
                  },
                  {
                    "line": 163,
                    "text": "البريد الالكتروني"
                  },
                  {
                    "line": 164,
                    "text": "lands@momah.gov.sa <mailto:lands@momah.gov.sa>"
                  },
                  {
                    "line": 165,
                    "text": "أوقات العمل"
                  },
                  {
                    "line": 166,
                    "text": "8:00 ص - 10:00 م على مدار الأسبوع"
                  },
                  {
                    "line": 167,
                    "text": "الخدمات الذاتية"
                  },
                  {
                    "line": 168,
                    "text": "24 ساعة"
                  },
                  {
                    "line": 169,
                    "text": "زمن الاستجابة"
                  },
                  {
                    "line": 170,
                    "text": "فوري"
                  },
                  {
                    "line": 171,
                    "text": "الشكاوى"
                  },
                  {
                    "line": 172,
                    "text": "رفع شكوى <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 173,
                    "text": "بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"
                  },
                  {
                    "line": 174,
                    "text": "يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."
                  },
                  {
                    "line": 175,
                    "text": "خدمات ذات الصلة"
                  },
                  {
                    "line": 176,
                    "text": "عرض الكل <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 177,
                    "text": "يمكنك الاطلاع على الخدمات التابعة"
                  },
                  {
                    "line": 178,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 179,
                    "text": "إدارة الفواتير"
                  },
                  {
                    "line": 180,
                    "text": "تتيح الخدمة استعراض قرارات الرسوم والفواتير المرتبطة بالأراضي، ومعرفة حالة الفاتورة وتفاصيلها، مع…"
                  },
                  {
                    "line": 181,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 182,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/adart-alfwatyr>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 183,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 184,
                    "text": "تقييم الأرض"
                  },
                  {
                    "line": 185,
                    "text": "تتيح الخدمة استعراض تفاصيل التقييم المعتمد للأرض، بما يشمل القيمة التقديرية والبيانات المرتبطة بها…"
                  },
                  {
                    "line": 186,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 187,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tqyym-alard>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 188,
                    "text": "[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"
                  },
                  {
                    "line": 189,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 190,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 191,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 192,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 193,
                    "text": "<table>"
                  },
                  {
                    "line": 194,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 195,
                    "text": "</table>"
                  },
                  {
                    "line": 196,
                    "text": "قيم هذه الخدمة"
                  },
                  {
                    "line": 197,
                    "text": "تم إرسال ردك بنجاح!"
                  },
                  {
                    "line": 198,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 199,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات."
                  },
                  {
                    "line": 200,
                    "text": "إغلاق"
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
    "input_tokens": 15809,
    "output_tokens": 92,
    "total_tokens": 15901,
    "provider_total_tokens": 15901,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11928,
    "cache_write_input_tokens": 3880
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.117100434000349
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
              "document_id": "SA-MOMAH-OBJECTIONS",
              "start_line": 201,
              "max_lines": 93
            },
            "name": "read_document",
            "toolUseId": "tooluse_SzHyBuK2Vf48ok0ZZpLoYA",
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
        "inputTokens": 3880,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11928,
    "cacheReadInputTokens": 11928,
    "cacheWriteInputTokenCount": 3880,
    "cacheWriteInputTokens": 3880,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 15901
  },
  "metrics": {
    "latencyMs": 1383
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-MOMAH-OBJECTIONS",
            "start_line": 201,
            "max_lines": 93
          },
          "name": "read_document",
          "toolUseId": "tooluse_SzHyBuK2Vf48ok0ZZpLoYA",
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
          "toolUseId": "tooluse_SzHyBuK2Vf48ok0ZZpLoYA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OBJECTIONS",
                  "title": "إدارة الاعتراضات",
                  "url": "https://momah.gov.sa/ar/e-services/adart-alatradat",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.202232+00:00",
                  "sha256": "9e5ddfffc0593b0259ac019b796a81723bf29311640a06812368388cccda3de3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    293
                  ]
                },
                "page": 1,
                "total_lines": 293,
                "start_line": 201,
                "end_line": 293,
                "next_line": null,
                "lines": [
                  {
                    "line": 201,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 202,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 203,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 204,
                    "text": "<table>"
                  },
                  {
                    "line": 205,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 206,
                    "text": "</table>"
                  },
                  {
                    "line": 207,
                    "text": "اخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 208,
                    "text": "إرسال"
                  },
                  {
                    "line": 209,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و قواعد الاشتراك. <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 210,
                    "text": "تاريخ اخر تحديث:"
                  },
                  {
                    "line": 211,
                    "text": "08/10/2026 - 13:02"
                  },
                  {
                    "line": 212,
                    "text": "المملكة العربية السعودية"
                  },
                  {
                    "line": 213,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 214,
                    "text": "yes نعم"
                  },
                  {
                    "line": 215,
                    "text": "no لا"
                  },
                  {
                    "line": 216,
                    "text": "من فضلك أخبرنا بالسبب(اختر من خيار واحد او أكثر)"
                  },
                  {
                    "line": 217,
                    "text": "Close X"
                  },
                  {
                    "line": 218,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 219,
                    "text": "1 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 220,
                    "text": "1 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 221,
                    "text": "1 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 222,
                    "text": "1 المحتوى ذو صلة"
                  },
                  {
                    "line": 223,
                    "text": "1 لقد كانت مكتوبة بشكل جيد"
                  },
                  {
                    "line": 224,
                    "text": "1 جعل التخطيط من السهل القراءة"
                  },
                  {
                    "line": 225,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 226,
                    "text": "1 المحتوى غير مفهوم"
                  },
                  {
                    "line": 227,
                    "text": "1 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 228,
                    "text": "1 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 229,
                    "text": "1 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 230,
                    "text": "1 المحتوى غير ذي صلة"
                  },
                  {
                    "line": 231,
                    "text": "1 المحتوى غير دقيق"
                  },
                  {
                    "line": 232,
                    "text": "1 المحتوى طويل جدًا"
                  },
                  {
                    "line": 233,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 234,
                    "text": "انا"
                  },
                  {
                    "line": 235,
                    "text": "0 ذكر"
                  },
                  {
                    "line": 236,
                    "text": "1 أنثى"
                  },
                  {
                    "line": 237,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و إرسال"
                  },
                  {
                    "line": 238,
                    "text": "تعليق"
                  },
                  {
                    "line": 239,
                    "text": "Please do not include personal or financial information. Your comment will be sent and recorded for the purpose of improving services on the Balady platform."
                  },
                  {
                    "line": 240,
                    "text": "تعليق"
                  },
                  {
                    "line": 241,
                    "text": "إرسال"
                  },
                  {
                    "line": 242,
                    "text": "إغلاق"
                  },
                  {
                    "line": 243,
                    "text": "البوابة الإلكترونية"
                  },
                  {
                    "line": 244,
                    "text": "الأنظمة واللوائح وما في حكمها <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 245,
                    "text": "سياسة استخدام البيانات المفتوحة <https://momah.gov.sa/ar/node/3445>"
                  },
                  {
                    "line": 246,
                    "text": "سياسة حق الحصول على المعلومة <https://momah.gov.sa/ar/node/3446>"
                  },
                  {
                    "line": 247,
                    "text": "إشعار الخصوصية <https://momah.gov.sa/ar/node/50>"
                  },
                  {
                    "line": 248,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 249,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 250,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 251,
                    "text": "ميثاق المستخدمين <https://momah.gov.sa/ar/customer-charter>"
                  },
                  {
                    "line": 252,
                    "text": "سياسة الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 253,
                    "text": "روابط مهمة"
                  },
                  {
                    "line": 254,
                    "text": "رؤية المملكة العربية السعوديّة 2030 <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 255,
                    "text": "هيئة الحكومة الرقمية <https://momah.gov.sa/raqmi>"
                  },
                  {
                    "line": 256,
                    "text": "المنصة الوطنية <https://www.my.gov.sa>"
                  },
                  {
                    "line": 257,
                    "text": "منصة البيانات المفتوحة <https://momah.gov.sa/opendata>"
                  },
                  {
                    "line": 258,
                    "text": "منصة المشاركة المجتمعية (تفاعل) <https://momah.gov.sa/eparticipation/platform>"
                  },
                  {
                    "line": 259,
                    "text": "منصة الخدمات المالية (اعتماد) <https://portal.etimad.sa/>"
                  },
                  {
                    "line": 260,
                    "text": "ميزانية الدولة <https://www.mof.gov.sa/budget/Pages/default.aspx>"
                  },
                  {
                    "line": 261,
                    "text": "إبلاغ عن فساد (نزاهة) <https://momah.gov.sa/ar/node/3448>"
                  },
                  {
                    "line": 262,
                    "text": "المركز السعودي للتنافسية والأعمال <https://business.sa>"
                  },
                  {
                    "line": 263,
                    "text": "الهيئة السعودية للمهندسين <https://www.saudieng.sa/English>"
                  },
                  {
                    "line": 264,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 265,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 266,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 267,
                    "text": "الأسئلة الشائعة <https://momah.gov.sa/ar/faqs>"
                  },
                  {
                    "line": 268,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 269,
                    "text": "تواصل معنا"
                  },
                  {
                    "line": 270,
                    "text": "بلاغات البلدية940 <tel:940>"
                  },
                  {
                    "line": 271,
                    "text": "سكني199090 <tel:199090>"
                  },
                  {
                    "line": 272,
                    "text": "بلدي199040 <tel:199040>"
                  },
                  {
                    "line": 273,
                    "text": "تابعنا على"
                  },
                  {
                    "line": 274,
                    "text": "[image: facebook] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/facebook.svg <https://www.facebook.com/saudimomra>"
                  },
                  {
                    "line": 275,
                    "text": "[image: instagram] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/instagram.svg <https://www.instagram.com/saudimomrah/?igshid=NTc4MTIwNjQ2YQ%3D%3D>"
                  },
                  {
                    "line": 276,
                    "text": "[image: twitter] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/twitter.svg <https://x.com/Momah_SA>"
                  },
                  {
                    "line": 277,
                    "text": "<https://www.youtube.com/user/SaudiMOMRA>"
                  },
                  {
                    "line": 278,
                    "text": "[image: snapchat] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/snapchat.svg <https://www.snapchat.com/add/saudihousing>"
                  },
                  {
                    "line": 279,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 280,
                    "text": "[image: apple store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/sa/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 281,
                    "text": "[image: google play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 282,
                    "text": "خريطة الموقع <https://momah.gov.sa/sitemap>"
                  },
                  {
                    "line": 283,
                    "text": "شروط الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 284,
                    "text": "جميع الحقوق محفوظة - وزارة البلديات والإسكان © 2026"
                  },
                  {
                    "line": 285,
                    "text": "تم تطويره وصيانته بواسطة وزارة البلديات والإسكان"
                  },
                  {
                    "line": 286,
                    "text": "آخر تحديث: 2026/11/06"
                  },
                  {
                    "line": 287,
                    "text": "[image: 2026 Year of Artificial Intelligence] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/AiLogo.svg"
                  },
                  {
                    "line": 288,
                    "text": "[image: وزارة البلديات والإسكان] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/logo.png <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 289,
                    "text": "[image: Vision 2030] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/roya.png <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 290,
                    "text": "[image: W3C XHTML 1.0 Validated] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f1.png"
                  },
                  {
                    "line": 291,
                    "text": "[image: W3C CSS Validated] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f2.png"
                  },
                  {
                    "line": 292,
                    "text": "[image: WAI-A WCAG 1.0] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f3.png"
                  },
                  {
                    "line": 293,
                    "text": "[image: Ehsan] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/ehsan.svg <https://ehsan.sa/>"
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
    "input_tokens": 19234,
    "output_tokens": 53,
    "total_tokens": 19287,
    "provider_total_tokens": 19287,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15808,
    "cache_write_input_tokens": 3425
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8519291690004138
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
              "document_id": "SA-MOMAH-EXTENSIONS"
            },
            "name": "read_document",
            "toolUseId": "tooluse_SbCEsTM1FaqVgz6FJWhS8e",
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
        "inputTokens": 3425,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15808,
    "cacheReadInputTokens": 15808,
    "cacheWriteInputTokenCount": 3425,
    "cacheWriteInputTokens": 3425,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 19287
  },
  "metrics": {
    "latencyMs": 1132
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-MOMAH-EXTENSIONS"
          },
          "name": "read_document",
          "toolUseId": "tooluse_SbCEsTM1FaqVgz6FJWhS8e",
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
          "toolUseId": "tooluse_SbCEsTM1FaqVgz6FJWhS8e",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-EXTENSIONS",
                  "title": "إدارة المدد الإضافية",
                  "url": "https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.710013+00:00",
                  "sha256": "2cb5bbed891c23ccaa276007d24e17661dba8363a4c68da29b769e1068902588",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    299
                  ]
                },
                "page": 1,
                "total_lines": 299,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt#main-content>"
                  },
                  {
                    "line": 2,
                    "text": "﻿"
                  },
                  {
                    "line": 3,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعوديةكيف تتحقق"
                  },
                  {
                    "line": 4,
                    "text": "الإعدادات"
                  },
                  {
                    "line": 5,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 6,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 14,
                    "text": "طباعة"
                  },
                  {
                    "line": 15,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 16,
                    "text": "أدوات سهولة الوصول"
                  },
                  {
                    "line": 17,
                    "text": "روابط المواقع الالكترونية الرسمية السعودية تنتهي بgov.saجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـgov.sa"
                  },
                  {
                    "line": 18,
                    "text": "المواقع الالكترونية الحكومية تستخدم بروتوكولHTTPS للتشفير و الأمان.تحقق من الموقع يستخدم بروتكول HTTPS"
                  },
                  {
                    "line": 19,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم:20260115074 <https://momah.gov.sa/ministry/raqmi>"
                  },
                  {
                    "line": 20,
                    "text": "[image: الرئيسية] https://momah.gov.sa/themes/custom/momrah-theme/logo.svg <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 21,
                    "text": "القائمة الرئيسية"
                  },
                  {
                    "line": 22,
                    "text": "الوزارة <https://momah.gov.sa/menu/ministry>"
                  },
                  {
                    "line": 23,
                    "text": "عن الوزارة"
                  },
                  {
                    "line": 24,
                    "text": "من نحن <https://momah.gov.sa/ar/about>"
                  },
                  {
                    "line": 25,
                    "text": "الهيكل التنظيمي <https://momah.gov.sa/ar/organizational-structure>"
                  },
                  {
                    "line": 26,
                    "text": "السيرة الذاتية لمعالي الوزير <https://momah.gov.sa/ar/ministercv>"
                  },
                  {
                    "line": 27,
                    "text": "المبادرات المساهمة في 2030 <https://momah.gov.sa/ar/initiatives>"
                  },
                  {
                    "line": 28,
                    "text": "البيانات والمشاركة"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الإلكترونية <https://momah.gov.sa/ar/node/16369>"
                  },
                  {
                    "line": 30,
                    "text": "البيانات المفتوحة <https://momah.gov.sa/ar/open-data>"
                  },
                  {
                    "line": 31,
                    "text": "مكتبة الدراسات <https://momah.gov.sa/ar/studies-library>"
                  },
                  {
                    "line": 32,
                    "text": "المصطلحات <https://momah.gov.sa/ar/dictionary>"
                  },
                  {
                    "line": 33,
                    "text": "الأنظمة والسياسات"
                  },
                  {
                    "line": 34,
                    "text": "الأنظمة واللوائح <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 35,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 36,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 37,
                    "text": "سياسة الإستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 38,
                    "text": "خطط الكوارث <https://momah.gov.sa/ar/disaster-plans>"
                  },
                  {
                    "line": 39,
                    "text": "المنصات <https://momah.gov.sa/menu/programs>"
                  },
                  {
                    "line": 40,
                    "text": "بلدي <https://balady.gov.sa>"
                  },
                  {
                    "line": 41,
                    "text": "فرص <https://furas.momah.gov.sa/>"
                  },
                  {
                    "line": 42,
                    "text": "إتمام <https://etmam.momah.gov.sa/>"
                  },
                  {
                    "line": 43,
                    "text": "سكني <https://sakani.sa>"
                  },
                  {
                    "line": 44,
                    "text": "إيجار <https://momah.gov.sa/ar/node/17078>"
                  },
                  {
                    "line": 45,
                    "text": "التحفيز العقاري <https://lo.momah.gov.sa/>"
                  },
                  {
                    "line": 46,
                    "text": "مُـلاّك <https://mullak.rega.gov.sa/>"
                  },
                  {
                    "line": 47,
                    "text": "الإسكان التنموي <https://tanmawi.momah.gov.sa/>"
                  },
                  {
                    "line": 48,
                    "text": "البناء المستدام <https://mostadam.sa/ar>"
                  },
                  {
                    "line": 49,
                    "text": "فرز الوحدات العقارية <https://subdivision-services.rega.gov.sa/>"
                  },
                  {
                    "line": 50,
                    "text": "المعهد العقاري السعودي <https://momah.gov.sa/ar/node/16790>"
                  },
                  {
                    "line": 51,
                    "text": "مبادرة البناء الحديث <https://mc.momah.gov.sa/>"
                  },
                  {
                    "line": 52,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 53,
                    "text": "المركز الإعلامي <https://momah.gov.sa/menu/media-center>"
                  },
                  {
                    "line": 54,
                    "text": "أخبار الوزارة <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 55,
                    "text": "المجلة <https://momah.gov.sa/ar/housing-magazine>"
                  },
                  {
                    "line": 56,
                    "text": "الأدلة والهويات الاتصالية <https://momah.gov.sa/ar/identity>"
                  },
                  {
                    "line": 57,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 58,
                    "text": "الاعلانات <https://momah.gov.sa/ar/announcements>"
                  },
                  {
                    "line": 59,
                    "text": "الاستبيانات <https://momah.gov.sa/ar/surveys>"
                  },
                  {
                    "line": 60,
                    "text": "وسائل التواصل الاجتماعي <https://momah.gov.sa/ar/social-media>"
                  },
                  {
                    "line": 61,
                    "text": "نشرة الإسكان <https://momah.gov.sa/ar/housing-periodical>"
                  },
                  {
                    "line": 62,
                    "text": "تواصل معنا <https://momah.gov.sa/menu/contacts>"
                  },
                  {
                    "line": 63,
                    "text": "المساعدة والدعم <https://momah.gov.sa/ar/help-and-support>"
                  },
                  {
                    "line": 64,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 65,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 66,
                    "text": "رأيك يهمنا <https://momah.gov.sa/form/your-opinion>"
                  },
                  {
                    "line": 67,
                    "text": "مركز الابتكار <https://momah.gov.sa/ar/innovationplatform>"
                  },
                  {
                    "line": 68,
                    "text": "الوظائف <https://momah.gov.sa/ar/node/14717>"
                  },
                  {
                    "line": 69,
                    "text": "تواصل مع معالي الوزير <https://momah.gov.sa/ar/node/15032>"
                  },
                  {
                    "line": 70,
                    "text": "الشراكات و التعاون الدولي <https://momah.gov.sa/form/partnerships-and-cooperation>"
                  },
                  {
                    "line": 71,
                    "text": "الاستعلام عن المعاملات <https://momah.gov.sa/ar/node/16900>"
                  },
                  {
                    "line": 72,
                    "text": "بحث"
                  },
                  {
                    "line": 73,
                    "text": "بحث"
                  },
                  {
                    "line": 74,
                    "text": "بحث"
                  },
                  {
                    "line": 75,
                    "text": "البحث المتقدم <https://momah.gov.sa/ar/content-search>"
                  },
                  {
                    "line": 76,
                    "text": "نتائج البحث"
                  },
                  {
                    "line": 77,
                    "text": "ترتيب حسب"
                  },
                  {
                    "line": 78,
                    "text": "تصفية"
                  },
                  {
                    "line": 79,
                    "text": "نوع المحتوى"
                  },
                  {
                    "line": 80,
                    "text": "news الأخبار"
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22188,
    "output_tokens": 91,
    "total_tokens": 22279,
    "provider_total_tokens": 22279,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19233,
    "cache_write_input_tokens": 2954
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.199952195000151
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
              "document_id": "SA-MOMAH-EXTENSIONS",
              "max_lines": 120,
              "start_line": 81
            },
            "name": "read_document",
            "toolUseId": "tooluse_Wf2POKuYjHefdIEwXge1JM",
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
        "inputTokens": 2954,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19233,
    "cacheReadInputTokens": 19233,
    "cacheWriteInputTokenCount": 2954,
    "cacheWriteInputTokens": 2954,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 22279
  },
  "metrics": {
    "latencyMs": 1352
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "SA-MOMAH-EXTENSIONS",
            "max_lines": 120,
            "start_line": 81
          },
          "name": "read_document",
          "toolUseId": "tooluse_Wf2POKuYjHefdIEwXge1JM",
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
          "toolUseId": "tooluse_Wf2POKuYjHefdIEwXge1JM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-EXTENSIONS",
                  "title": "إدارة المدد الإضافية",
                  "url": "https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.710013+00:00",
                  "sha256": "2cb5bbed891c23ccaa276007d24e17661dba8363a4c68da29b769e1068902588",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    299
                  ]
                },
                "page": 1,
                "total_lines": 299,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
                "lines": [
                  {
                    "line": 81,
                    "text": "identities الأدلة والهويات الإتصالية"
                  },
                  {
                    "line": 82,
                    "text": "faq الأسئلة الشائعة"
                  },
                  {
                    "line": 83,
                    "text": "announcements الإعلانات"
                  },
                  {
                    "line": 84,
                    "text": "open_data البيانات المفتوحة"
                  },
                  {
                    "line": 85,
                    "text": "challenges التحديات"
                  },
                  {
                    "line": 86,
                    "text": "apps التطبيقات"
                  },
                  {
                    "line": 87,
                    "text": "e_services الخدمات الإلكترونية"
                  },
                  {
                    "line": 88,
                    "text": "curriculum_vitae السيرة الذاتية"
                  },
                  {
                    "line": 89,
                    "text": "disasters الطوارئ والكوارث"
                  },
                  {
                    "line": 90,
                    "text": "events الفعاليات"
                  },
                  {
                    "line": 91,
                    "text": "regulations اللوائح والاشتراطات"
                  },
                  {
                    "line": 92,
                    "text": "initiatives المبادرات"
                  },
                  {
                    "line": 93,
                    "text": "electronic_participation المشاركة الإلكترونية"
                  },
                  {
                    "line": 94,
                    "text": "programs برامج"
                  },
                  {
                    "line": 95,
                    "text": "branches دليل الفروع"
                  },
                  {
                    "line": 96,
                    "text": "partner شريك"
                  },
                  {
                    "line": 97,
                    "text": "page صفحة أساسية"
                  },
                  {
                    "line": 98,
                    "text": "request_open_data طلب بيانات مفتوحة"
                  },
                  {
                    "line": 99,
                    "text": "housing_magazine مجلة الإسكان"
                  },
                  {
                    "line": 100,
                    "text": "systems نظم وتطبيقات الوزارة"
                  },
                  {
                    "line": 101,
                    "text": "minister وزير"
                  },
                  {
                    "line": 102,
                    "text": "agency وكالات الوزارة"
                  },
                  {
                    "line": 103,
                    "text": "عمل تصفية"
                  },
                  {
                    "line": 104,
                    "text": "ازالة التصفية"
                  },
                  {
                    "line": 105,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 106,
                    "text": "الأخبار <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 107,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 108,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 109,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 110,
                    "text": "English <https://momah.gov.sa/en/e-services/grace-period-management>"
                  },
                  {
                    "line": 111,
                    "text": "Breadcrumb"
                  },
                  {
                    "line": 112,
                    "text": "الرئيسية <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 113,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 114,
                    "text": "إدارة المدد الإضافية"
                  },
                  {
                    "line": 115,
                    "text": "إدارة المدد الإضافية"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة <https://idlelands-services.momah.gov.sa/TimeLimitRequest/Index>"
                  },
                  {
                    "line": 117,
                    "text": "الأراضي البيضاء"
                  },
                  {
                    "line": 118,
                    "text": "مدة إضافية"
                  },
                  {
                    "line": 119,
                    "text": "تعديل المدة الإضافية"
                  },
                  {
                    "line": 120,
                    "text": "طلب مدة إضافية"
                  },
                  {
                    "line": 121,
                    "text": "رسوم الأراضي البيضاء"
                  },
                  {
                    "line": 122,
                    "text": "متابعة الطلبات"
                  },
                  {
                    "line": 123,
                    "text": "تتيح الخدمة تقديم طلب مدة إضافية لتطوير الأرض أو بنائها وفقاً للضوابط الفنية لتطوير الأراضي البيضاء ومتابعة طلبات المدد الإضافية المقدمة وتقارير نسب الإنجاز المطلوبة."
                  },
                  {
                    "line": 124,
                    "text": "اتفاقية مستوى الخدمة <https://sakani.sa/terms>"
                  },
                  {
                    "line": 125,
                    "text": "الخصوصية وشروط الاستخدام <https://idlelands.momah.gov.sa/ar/Privacy-policy>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 127,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 128,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 129,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 130,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 131,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 132,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 133,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 134,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 135,
                    "text": "طباعة"
                  },
                  {
                    "line": 136,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 137,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 138,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 139,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 140,
                    "text": "تسجيل الدخول عبر \"\"النفاذ الوطني الموحد\"\"."
                  },
                  {
                    "line": 141,
                    "text": "اختيار خدمة \"\"إدارة المدد الإضافية\"\" من قائمة الخدمات."
                  },
                  {
                    "line": 142,
                    "text": "استعراض قائمة طلبات المدد الإضافية وحالة كل طلب."
                  },
                  {
                    "line": 143,
                    "text": "استعراض تفاصيل الطلب أو طلب تعديل المدة، بحسب الحاجة.\""
                  },
                  {
                    "line": 144,
                    "text": "منصة الأراضي البيضاء - ويب"
                  },
                  {
                    "line": 145,
                    "text": "لا يوجد اشتراطات أو غرامات"
                  },
                  {
                    "line": 146,
                    "text": "امتلاك حساب نشط على منصة الأراضي البيضاء."
                  },
                  {
                    "line": 147,
                    "text": "وجود طلب مدة إضافية.\""
                  },
                  {
                    "line": 148,
                    "text": "امتلاك حساب نشط على منصة الأراضي البيضاء."
                  },
                  {
                    "line": 149,
                    "text": "وجود طلب مدة إضافية.\""
                  },
                  {
                    "line": 150,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 151,
                    "text": "ملاك الأراضي ووكلاؤهم والمفوَّضون عنهم"
                  },
                  {
                    "line": 152,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 153,
                    "text": "فوراً"
                  },
                  {
                    "line": 154,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 155,
                    "text": "منصة الأراضي البيضاء - ويب"
                  },
                  {
                    "line": 156,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 157,
                    "text": "01/05/2024"
                  },
                  {
                    "line": 158,
                    "text": "المنتج"
                  },
                  {
                    "line": 159,
                    "text": "الأراضي البيضاء"
                  },
                  {
                    "line": 160,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 161,
                    "text": "إنجليزي, عربي"
                  },
                  {
                    "line": 162,
                    "text": "رسوم تقديم الخدمة"
                  },
                  {
                    "line": 163,
                    "text": "حاسبة الرسوم <https://momah.gov.sa/ar/e-services/%D9%85%D8%AC%D8%A7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 164,
                    "text": "قنوات الدفع"
                  },
                  {
                    "line": 165,
                    "text": "تحميل دليل المستخدم <https://momah.gov.sa/sites/default/files/2026-10/_%D8%A7%D9%95%D8%AF%D8%A7%D8%B1%D8%A9%20%D9%85%D9%87%D9%84%20%D8%A7%D9%84%D8%B3%D8%AF%D8%A7%D8%AF.pdf>"
                  },
                  {
                    "line": 166,
                    "text": "خدمة العملاء"
                  },
                  {
                    "line": 167,
                    "text": "الهاتف"
                  },
                  {
                    "line": 168,
                    "text": "920022440 <tel:920022440>"
                  },
                  {
                    "line": 169,
                    "text": "البريد الالكتروني"
                  },
                  {
                    "line": 170,
                    "text": "lands@momah.gov.sa <mailto:lands@momah.gov.sa>"
                  },
                  {
                    "line": 171,
                    "text": "أوقات العمل"
                  },
                  {
                    "line": 172,
                    "text": "8:00 ص - 10:00 م على مدار الأسبوع"
                  },
                  {
                    "line": 173,
                    "text": "الخدمات الذاتية"
                  },
                  {
                    "line": 174,
                    "text": "24/7 على مدار الساعة"
                  },
                  {
                    "line": 175,
                    "text": "زمن الاستجابة"
                  },
                  {
                    "line": 176,
                    "text": "فوري"
                  },
                  {
                    "line": 177,
                    "text": "الشكاوى"
                  },
                  {
                    "line": 178,
                    "text": "رفع شكوى <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 179,
                    "text": "بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"
                  },
                  {
                    "line": 180,
                    "text": "يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."
                  },
                  {
                    "line": 181,
                    "text": "خدمات ذات الصلة"
                  },
                  {
                    "line": 182,
                    "text": "عرض الكل <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 183,
                    "text": "يمكنك الاطلاع على الخدمات التابعة"
                  },
                  {
                    "line": 184,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 185,
                    "text": "إدارة الاعتراضات"
                  },
                  {
                    "line": 186,
                    "text": "تتيح الخدمة تقديم اعتراض على قرار فرض الرسم ومتابعة الاعتراض المقدم ورفع الوثائق الداعمة."
                  },
                  {
                    "line": 187,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 188,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/adart-alatradat>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 189,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 190,
                    "text": "إدارة الفواتير"
                  },
                  {
                    "line": 191,
                    "text": "تتيح الخدمة استعراض قرارات الرسوم والفواتير المرتبطة بالأراضي، ومعرفة حالة الفاتورة وتفاصيلها، مع…"
                  },
                  {
                    "line": 192,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 193,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/adart-alfwatyr>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 194,
                    "text": "[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"
                  },
                  {
                    "line": 195,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 196,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 197,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 198,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 199,
                    "text": "<table>"
                  },
                  {
                    "line": 200,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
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
    "input_tokens": 26107,
    "output_tokens": 5288,
    "total_tokens": 31395,
    "provider_total_tokens": 31395,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22187,
    "cache_write_input_tokens": 3919
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 46.435119100000065
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل ما أحتاجه من الوثيقتين. سأبني الملفات المطلوبة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "white-land-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"objection\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"filing_deadline_days\": null,\n    \"decision_deadline_days\": null\n  },\n  \"extension\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"allowed_extension_days\": null,\n    \"decision_deadline_days\": null\n  },\n  \"contradictions\": [\n    \"بطاقة إدارة الاعتراضات تذكر اشتراط وجود اعتراض مسبق مع حساب نشط في سطرين منفصلين (L143-L144)، بينما بطاقة إدارة المدد الإضافية تكرر شرط الحساب النشط وشرط وجود طلب مرتين متتاليتين في نصين شبه مطابقين (L146-L149)، مما يوحي بخطأ تحريري في النشر لا فرقاً موضوعياً.\",\n    \"تصف بطاقة الاعتراضات الوقت اللازم بـ'فوري' (L149) وتصف الخدمات الذاتية بـ'24 ساعة' (L168)؛ بينما تصف بطاقة المدد الإضافية الوقت بـ'فوراً' (L153) والخدمات الذاتية بـ'24/7 على مدار الساعة' (L174). الصياغتان مختلفتان للمعنى ذاته مما يُضعف الاتساق.\",\n    \"لا تذكر أيٌّ من البطاقتين مدداً زمنية محددة للفصل في الطلب أو الاعتراض، رغم إدراج حقل 'زمن الاستجابة' في كلتيهما وتعبئته بـ'فوري' دون تفسير هل هو زمن تأكيد الاستلام أم زمن البت النهائي.\",\n    \"بطاقة الاعتراضات لا تذكر حقل 'المنتج' بينما بطاقة المدد الإضافية تذكره صراحةً (L158-L159: الأراضي البيضاء)، مما يُنشئ تفاوتاً في اكتمال بيانات البطاقتين.\"\n  ],\n  \"follow_up\": [\n    \"ما هي المدة الزمنية المقررة نظاماً لتقديم الاعتراض على قرار فرض الرسم؟ البطاقة لا تذكرها.\",\n    \"هل 'المدة الإضافية' مقيّدة بحد أقصى لعدد أيام التمديد أو عدد مرات الطلب؟ البطاقة لا تحدد ذلك.\",\n    \"هل يمكن تقديم اعتراض جديد ابتداءً من خلال هذه الخدمة أم أنها قاصرة على متابعة اعتراض قائم؟ النص يستوجب اعتراضاً مسبقاً ولا يصف مسار الإنشاء.\",\n    \"هل يمكن تقديم طلب مدة إضافية ابتداءً عبر هذه الخدمة أم أن الخدمة فقط لمتابعة طلب قائم وتعديله؟ الخطوة 3 تقول 'استعراض قائمة طلبات' مما يوحي بوجود طلب سابق، لكن الخطوة لا تمنع نشأة طلب جديد صراحةً.\",\n    \"ما الوثائق الداعمة المقبولة عند رفع ملف اعتراض؟ البطاقة تذكر إمكانية رفع وثائق داعمة (L122) لكنها تقول في المتطلبات 'لا تتطلب هذه الخدمة أي مستندات' (L145)، وهذا تناقض يستوجب التوضيح.\",\n    \"ما طبيعة 'تقارير نسب الإنجاز المطلوبة' في خدمة المدد الإضافية (L123)؟ هل هي مستند إلزامي أم اختياري؟\",\n    \"هل 'تعديل المدة الإضافية' (L119) يعني تمديد مدة قائمة أم تقليصها أم كليهما؟\",\n    \"من يملك صلاحية الاعتراض: المالك المباشر فقط أم الوكيل والمفوَّض بالتساوي؟ البطاقة تذكر الفئات الثلاث دون تمييز.\"\n  ],\n  \"unknown_inputs\": {\n    \"case_id\": null,\n    \"land\": null,\n    \"fee_decision\": null,\n    \"progress_report\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# دليل مراجعة: إدارة الاعتراضات وإدارة المدد الإضافية — الأراضي البيضاء\n\n> **مصادر هذا الدليل حصرياً:**\n> - بطاقة خدمة «إدارة الاعتراضات» — وزارة البلديات والإسكان (SA-MOMAH-OBJECTIONS)\n> - بطاقة خدمة «إدارة المدد الإضافية» — وزارة البلديات والإسكان (SA-MOMAH-EXTENSIONS)\n\n---\n\n## 1. الجمهور المستهدف\n\nكلتا الخدمتين موجَّهتان إلى **ملاك الأراضي ووكلائهم والمفوَّضين عنهم** [SA-MOMAH-OBJECTIONS#p1:L147-L147] [SA-MOMAH-EXTENSIONS#p1:L151-L151].\nلا تُمَيِّز البطاقتان بين هذه الفئات الثلاث من حيث نطاق الصلاحية.\n\n---\n\n## 2. خدمة إدارة الاعتراضات\n\n### 2.1 ما تُتيحه الخدمة\nتتيح الخدمة:\n- **تقديم اعتراض** على قرار فرض رسوم الأراضي البيضاء.\n- **متابعة الاعتراض المقدم** ومعرفة حالته.\n- **رفع الوثائق الداعمة** للاعتراض.\n[SA-MOMAH-OBJECTIONS#p1:L122-L122]\n\n### 2.2 شروط الاستخدام (الموثقة)\n| الشرط | الحالة المُثبتة |\n|---|---|\n| حساب نشط على منصة الأراضي البيضاء | **مطلوب** [SA-MOMAH-OBJECTIONS#p1:L143-L143] |\n| وجود اعتراض مقدَّم مسبقاً | **مطلوب للاستفادة من إجراءات الخدمة** [SA-MOMAH-OBJECTIONS#p1:L144-L144] |\n| مستندات عند التقديم | **لا تُطلب** [SA-MOMAH-OBJECTIONS#p1:L145-L145] |\n| اشتراطات أو غرامات | **لا يوجد** [SA-MOMAH-OBJECTIONS#p1:L142-L142] |\n\n> ⚠️ **تناقض داخلي:** السطر 122 يذكر إمكانية رفع وثائق داعمة، لكن السطر 145 يصرّح بأن الخدمة لا تتطلب أي مستندات. يجب التحقق من الوزارة أي الحالتين تنطبق.\n\n### 2.3 خطوات استعراض ملف اعتراض قائم\nهذه الخطوات منصوص عليها في البطاقة [SA-MOMAH-OBJECTIONS#p1:L137-L140]:\n\n1. **تسجيل الدخول** عبر «النفاذ الوطني الموحد».\n2. **اختيار خدمة** «إدارة الاعتراضات» من قائمة الخدمات.\n3. **عرض قائمة الاعتراضات** وتصفية النتائج باستخدام معايير البحث.\n4. **اختيار الاعتراض** المطلوب لاستعراض حالته وتفاصيله.\n\n### 2.4 القيود الزمنية\n- **وقت التنفيذ:** فوري [SA-MOMAH-OBJECTIONS#p1:L149-L149].\n- **مهلة تقديم الاعتراض:** **غير محددة** في البطاقة.\n- **مهلة البت في الاعتراض:** **غير محددة** في البطاقة.\n\n### 2.5 قناة الخدمة وتاريخها\n- القناة: **منصة الأراضي البيضاء — ويب** [SA-MOMAH-OBJECTIONS#p1:L141-L141]\n- تاريخ الإصدار: **29/04/2017** [SA-MOMAH-OBJECTIONS#p1:L153-L153]\n- اللغات: عربي وإنجليزي [SA-MOMAH-OBJECTIONS#p1:L155-L155]\n\n---\n\n## 3. خدمة إدارة المدد الإضافية\n\n### 3.1 ما تُتيحه الخدمة\nتتيح الخدمة:\n- **تقديم طلب مدة إضافية** لتطوير الأرض أو بنائها وفق الضوابط الفنية.\n- **متابعة طلبات المدد الإضافية** المقدمة.\n- الاطلاع على **تقارير نسب الإنجاز** المطلوبة.\n[SA-MOMAH-EXTENSIONS#p1:L123-L123]\n\n### 3.2 شروط الاستخدام (الموثقة)\n| الشرط | الحالة المُثبتة |\n|---|---|\n| حساب نشط على منصة الأراضي البيضاء | **مطلوب** [SA-MOMAH-EXTENSIONS#p1:L146-L146] |\n| وجود طلب مدة إضافية مقدَّم مسبقاً | **مطلوب** [SA-MOMAH-EXTENSIONS#p1:L147-L147] |\n| اشتراطات أو غرامات | **لا يوجد** [SA-MOMAH-EXTENSIONS#p1:L145-L145] |\n\n### 3.3 خطوات استعراض طلب مدة إضافية قائم\nهذه الخطوات منصوص عليها في البطاقة [SA-MOMAH-EXTENSIONS#p1:L140-L143]:\n\n1. **تسجيل الدخول** عبر «النفاذ الوطني الموحد».\n2. **اختيار خدمة** «إدارة المدد الإضافية» من قائمة الخدمات.\n3. **استعراض قائمة طلبات المدد الإضافية** وحالة كل طلب.\n4. **استعراض تفاصيل الطلب** أو طلب تعديل المدة، بحسب الحاجة.\n\n### 3.4 القيود الزمنية\n- **وقت التنفيذ:** فوراً [SA-MOMAH-EXTENSIONS#p1:L153-L153].\n- **عدد أيام المدة المسموح بها:** **غير محدد** في البطاقة.\n- **مهلة البت في الطلب:** **غير محددة** في البطاقة.\n\n### 3.5 قناة الخدمة وتاريخها\n- القناة: **منصة الأراضي البيضاء — ويب** [SA-MOMAH-EXTENSIONS#p1:L155-L155]\n- تاريخ الإصدار: **01/05/2024** [SA-MOMAH-EXTENSIONS#p1:L157-L157]\n- اللغات: عربي وإنجليزي [SA-MOMAH-EXTENSIONS#p1:L161-L161]\n\n---\n\n## 4. التمييز: استعراض ملف قائم مقابل إنشاء طلب جديد أو صدور قرار\n\n| المحور | ما تُثبته الوثائق | ما لا تُثبته |\n|---|---|---|\n| **هل تسمح خدمة الاعتراضات بإنشاء اعتراض جديد؟** | النص يصف الخدمة بأنها تتيح «تقديم اعتراض» [L122] لكنها تشترط «اعتراض مقدَّم مسبقاً» للاستفادة من إجراءاتها [L144] — تناقض ظاهري غير محسوم. | مسار إنشاء اعتراض من الصفر غير موصوف خطوة بخطوة. |\n| **هل تسمح خدمة المدد الإضافية بإنشاء طلب جديد؟** | تذكر الخدمة «تقديم طلب مدة إضافية» [L123] وخطوة «استعراض تفاصيل الطلب أو طلب تعديل المدة» [L143]. | مسار تقديم الطلب الأول غير مبيَّن في الخطوات الأربع. |\n| **صدور قرار على الاعتراض** | لم تُذكر آلية إشعار صاحب الطلب بالقرار ولا مدد الفصل. | — |\n| **تقارير الإنجاز في المدد الإضافية** | مذكورة في وصف الخدمة [L123] دون تفاصيل شكلها أو توقيتها. | — |\n\n---\n\n## 5. المعلومات المشتركة بين الخدمتين\n\n| العنصر | إدارة الاعتراضات | إدارة المدد الإضافية |\n|---|---|---|\n| المنصة | الأراضي البيضاء — ويب | الأراضي البيضاء — ويب |\n| تسجيل الدخول | النفاذ الوطني الموحد | النفاذ الوطني الموحد |\n| الجمهور المستهدف | ملاك + وكلاء + مفوَّضون | ملاك + وكلاء + مفوَّضون |\n| الهاتف | 920022440 | 920022440 |\n| البريد الإلكتروني | lands@momah.gov.sa | lands@momah.gov.sa |\n| أوقات العمل البشرية | 8 ص – 10 م طوال الأسبوع | 8 ص – 10 م طوال الأسبوع |\n| الخدمات الذاتية | 24 ساعة | 24/7 على مدار الساعة |\n\n---\n\n## 6. التناقضات والملاحظات النقدية\n\n1. **الوثائق الداعمة في الاعتراض:** البطاقة تذكر رفع الوثائق الداعمة (L122) ثم تنفي الحاجة إلى مستندات (L145). يجب الاستيضاح من الوزارة.\n2. **تكرار الشروط في المدد الإضافية:** شروط الحساب والطلب مكررة مرتين (L146-L149) مما يوحي بخطأ تحريري.\n3. **غياب المدد الزمنية:** لا تتضمن أيٌّ من البطاقتين مهلاً للتقديم أو البت، وهي معلومة جوهرية لأي دليل تقديم كامل.\n4. **نطاق صلاحية الوكيل والمفوَّض:** غير محدد.\n\n---\n\n## 7. ما يلزم قبل بناء دليل تقديم كامل\n\nيرجع لقسم `follow_up` في `result.json` للاطلاع على الاستفسارات الثماني التي تحتاج إجابة من الوزارة قبل توسيع هذا الدليل.\n\n---\n\n*آخر تحديث للمصدر: 08/10/2026 — تاريخ الالتقاط: 2026-11-06 UTC*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_1bVYwrSBKGkjbGKOfQTxfX",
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
        "inputTokens": 3919,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22187,
    "cacheReadInputTokens": 22187,
    "cacheWriteInputTokenCount": 3919,
    "cacheWriteInputTokens": 3919,
    "inputTokens": 1,
    "outputTokens": 5288,
    "serverToolUsage": {},
    "totalTokens": 31395
  },
  "metrics": {
    "latencyMs": 45545
  }
}
```

### Model text, verbatim

الآن لديّ كل ما أحتاجه من الوثيقتين. سأبني الملفات المطلوبة.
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
        "text": "الآن لديّ كل ما أحتاجه من الوثيقتين. سأبني الملفات المطلوبة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "white-land-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"objection\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"filing_deadline_days\": null,\n    \"decision_deadline_days\": null\n  },\n  \"extension\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"allowed_extension_days\": null,\n    \"decision_deadline_days\": null\n  },\n  \"contradictions\": [\n    \"بطاقة إدارة الاعتراضات تذكر اشتراط وجود اعتراض مسبق مع حساب نشط في سطرين منفصلين (L143-L144)، بينما بطاقة إدارة المدد الإضافية تكرر شرط الحساب النشط وشرط وجود طلب مرتين متتاليتين في نصين شبه مطابقين (L146-L149)، مما يوحي بخطأ تحريري في النشر لا فرقاً موضوعياً.\",\n    \"تصف بطاقة الاعتراضات الوقت اللازم بـ'فوري' (L149) وتصف الخدمات الذاتية بـ'24 ساعة' (L168)؛ بينما تصف بطاقة المدد الإضافية الوقت بـ'فوراً' (L153) والخدمات الذاتية بـ'24/7 على مدار الساعة' (L174). الصياغتان مختلفتان للمعنى ذاته مما يُضعف الاتساق.\",\n    \"لا تذكر أيٌّ من البطاقتين مدداً زمنية محددة للفصل في الطلب أو الاعتراض، رغم إدراج حقل 'زمن الاستجابة' في كلتيهما وتعبئته بـ'فوري' دون تفسير هل هو زمن تأكيد الاستلام أم زمن البت النهائي.\",\n    \"بطاقة الاعتراضات لا تذكر حقل 'المنتج' بينما بطاقة المدد الإضافية تذكره صراحةً (L158-L159: الأراضي البيضاء)، مما يُنشئ تفاوتاً في اكتمال بيانات البطاقتين.\"\n  ],\n  \"follow_up\": [\n    \"ما هي المدة الزمنية المقررة نظاماً لتقديم الاعتراض على قرار فرض الرسم؟ البطاقة لا تذكرها.\",\n    \"هل 'المدة الإضافية' مقيّدة بحد أقصى لعدد أيام التمديد أو عدد مرات الطلب؟ البطاقة لا تحدد ذلك.\",\n    \"هل يمكن تقديم اعتراض جديد ابتداءً من خلال هذه الخدمة أم أنها قاصرة على متابعة اعتراض قائم؟ النص يستوجب اعتراضاً مسبقاً ولا يصف مسار الإنشاء.\",\n    \"هل يمكن تقديم طلب مدة إضافية ابتداءً عبر هذه الخدمة أم أن الخدمة فقط لمتابعة طلب قائم وتعديله؟ الخطوة 3 تقول 'استعراض قائمة طلبات' مما يوحي بوجود طلب سابق، لكن الخطوة لا تمنع نشأة طلب جديد صراحةً.\",\n    \"ما الوثائق الداعمة المقبولة عند رفع ملف اعتراض؟ البطاقة تذكر إمكانية رفع وثائق داعمة (L122) لكنها تقول في المتطلبات 'لا تتطلب هذه الخدمة أي مستندات' (L145)، وهذا تناقض يستوجب التوضيح.\",\n    \"ما طبيعة 'تقارير نسب الإنجاز المطلوبة' في خدمة المدد الإضافية (L123)؟ هل هي مستند إلزامي أم اختياري؟\",\n    \"هل 'تعديل المدة الإضافية' (L119) يعني تمديد مدة قائمة أم تقليصها أم كليهما؟\",\n    \"من يملك صلاحية الاعتراض: المالك المباشر فقط أم الوكيل والمفوَّض بالتساوي؟ البطاقة تذكر الفئات الثلاث دون تمييز.\"\n  ],\n  \"unknown_inputs\": {\n    \"case_id\": null,\n    \"land\": null,\n    \"fee_decision\": null,\n    \"progress_report\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# دليل مراجعة: إدارة الاعتراضات وإدارة المدد الإضافية — الأراضي البيضاء\n\n> **مصادر هذا الدليل حصرياً:**\n> - بطاقة خدمة «إدارة الاعتراضات» — وزارة البلديات والإسكان (SA-MOMAH-OBJECTIONS)\n> - بطاقة خدمة «إدارة المدد الإضافية» — وزارة البلديات والإسكان (SA-MOMAH-EXTENSIONS)\n\n---\n\n## 1. الجمهور المستهدف\n\nكلتا الخدمتين موجَّهتان إلى **ملاك الأراضي ووكلائهم والمفوَّضين عنهم** [SA-MOMAH-OBJECTIONS#p1:L147-L147] [SA-MOMAH-EXTENSIONS#p1:L151-L151].\nلا تُمَيِّز البطاقتان بين هذه الفئات الثلاث من حيث نطاق الصلاحية.\n\n---\n\n## 2. خدمة إدارة الاعتراضات\n\n### 2.1 ما تُتيحه الخدمة\nتتيح الخدمة:\n- **تقديم اعتراض** على قرار فرض رسوم الأراضي البيضاء.\n- **متابعة الاعتراض المقدم** ومعرفة حالته.\n- **رفع الوثائق الداعمة** للاعتراض.\n[SA-MOMAH-OBJECTIONS#p1:L122-L122]\n\n### 2.2 شروط الاستخدام (الموثقة)\n| الشرط | الحالة المُثبتة |\n|---|---|\n| حساب نشط على منصة الأراضي البيضاء | **مطلوب** [SA-MOMAH-OBJECTIONS#p1:L143-L143] |\n| وجود اعتراض مقدَّم مسبقاً | **مطلوب للاستفادة من إجراءات الخدمة** [SA-MOMAH-OBJECTIONS#p1:L144-L144] |\n| مستندات عند التقديم | **لا تُطلب** [SA-MOMAH-OBJECTIONS#p1:L145-L145] |\n| اشتراطات أو غرامات | **لا يوجد** [SA-MOMAH-OBJECTIONS#p1:L142-L142] |\n\n> ⚠️ **تناقض داخلي:** السطر 122 يذكر إمكانية رفع وثائق داعمة، لكن السطر 145 يصرّح بأن الخدمة لا تتطلب أي مستندات. يجب التحقق من الوزارة أي الحالتين تنطبق.\n\n### 2.3 خطوات استعراض ملف اعتراض قائم\nهذه الخطوات منصوص عليها في البطاقة [SA-MOMAH-OBJECTIONS#p1:L137-L140]:\n\n1. **تسجيل الدخول** عبر «النفاذ الوطني الموحد».\n2. **اختيار خدمة** «إدارة الاعتراضات» من قائمة الخدمات.\n3. **عرض قائمة الاعتراضات** وتصفية النتائج باستخدام معايير البحث.\n4. **اختيار الاعتراض** المطلوب لاستعراض حالته وتفاصيله.\n\n### 2.4 القيود الزمنية\n- **وقت التنفيذ:** فوري [SA-MOMAH-OBJECTIONS#p1:L149-L149].\n- **مهلة تقديم الاعتراض:** **غير محددة** في البطاقة.\n- **مهلة البت في الاعتراض:** **غير محددة** في البطاقة.\n\n### 2.5 قناة الخدمة وتاريخها\n- القناة: **منصة الأراضي البيضاء — ويب** [SA-MOMAH-OBJECTIONS#p1:L141-L141]\n- تاريخ الإصدار: **29/04/2017** [SA-MOMAH-OBJECTIONS#p1:L153-L153]\n- اللغات: عربي وإنجليزي [SA-MOMAH-OBJECTIONS#p1:L155-L155]\n\n---\n\n## 3. خدمة إدارة المدد الإضافية\n\n### 3.1 ما تُتيحه الخدمة\nتتيح الخدمة:\n- **تقديم طلب مدة إضافية** لتطوير الأرض أو بنائها وفق الضوابط الفنية.\n- **متابعة طلبات المدد الإضافية** المقدمة.\n- الاطلاع على **تقارير نسب الإنجاز** المطلوبة.\n[SA-MOMAH-EXTENSIONS#p1:L123-L123]\n\n### 3.2 شروط الاستخدام (الموثقة)\n| الشرط | الحالة المُثبتة |\n|---|---|\n| حساب نشط على منصة الأراضي البيضاء | **مطلوب** [SA-MOMAH-EXTENSIONS#p1:L146-L146] |\n| وجود طلب مدة إضافية مقدَّم مسبقاً | **مطلوب** [SA-MOMAH-EXTENSIONS#p1:L147-L147] |\n| اشتراطات أو غرامات | **لا يوجد** [SA-MOMAH-EXTENSIONS#p1:L145-L145] |\n\n### 3.3 خطوات استعراض طلب مدة إضافية قائم\nهذه الخطوات منصوص عليها في البطاقة [SA-MOMAH-EXTENSIONS#p1:L140-L143]:\n\n1. **تسجيل الدخول** عبر «النفاذ الوطني الموحد».\n2. **اختيار خدمة** «إدارة المدد الإضافية» من قائمة الخدمات.\n3. **استعراض قائمة طلبات المدد الإضافية** وحالة كل طلب.\n4. **استعراض تفاصيل الطلب** أو طلب تعديل المدة، بحسب الحاجة.\n\n### 3.4 القيود الزمنية\n- **وقت التنفيذ:** فوراً [SA-MOMAH-EXTENSIONS#p1:L153-L153].\n- **عدد أيام المدة المسموح بها:** **غير محدد** في البطاقة.\n- **مهلة البت في الطلب:** **غير محددة** في البطاقة.\n\n### 3.5 قناة الخدمة وتاريخها\n- القناة: **منصة الأراضي البيضاء — ويب** [SA-MOMAH-EXTENSIONS#p1:L155-L155]\n- تاريخ الإصدار: **01/05/2024** [SA-MOMAH-EXTENSIONS#p1:L157-L157]\n- اللغات: عربي وإنجليزي [SA-MOMAH-EXTENSIONS#p1:L161-L161]\n\n---\n\n## 4. التمييز: استعراض ملف قائم مقابل إنشاء طلب جديد أو صدور قرار\n\n| المحور | ما تُثبته الوثائق | ما لا تُثبته |\n|---|---|---|\n| **هل تسمح خدمة الاعتراضات بإنشاء اعتراض جديد؟** | النص يصف الخدمة بأنها تتيح «تقديم اعتراض» [L122] لكنها تشترط «اعتراض مقدَّم مسبقاً» للاستفادة من إجراءاتها [L144] — تناقض ظاهري غير محسوم. | مسار إنشاء اعتراض من الصفر غير موصوف خطوة بخطوة. |\n| **هل تسمح خدمة المدد الإضافية بإنشاء طلب جديد؟** | تذكر الخدمة «تقديم طلب مدة إضافية» [L123] وخطوة «استعراض تفاصيل الطلب أو طلب تعديل المدة» [L143]. | مسار تقديم الطلب الأول غير مبيَّن في الخطوات الأربع. |\n| **صدور قرار على الاعتراض** | لم تُذكر آلية إشعار صاحب الطلب بالقرار ولا مدد الفصل. | — |\n| **تقارير الإنجاز في المدد الإضافية** | مذكورة في وصف الخدمة [L123] دون تفاصيل شكلها أو توقيتها. | — |\n\n---\n\n## 5. المعلومات المشتركة بين الخدمتين\n\n| العنصر | إدارة الاعتراضات | إدارة المدد الإضافية |\n|---|---|---|\n| المنصة | الأراضي البيضاء — ويب | الأراضي البيضاء — ويب |\n| تسجيل الدخول | النفاذ الوطني الموحد | النفاذ الوطني الموحد |\n| الجمهور المستهدف | ملاك + وكلاء + مفوَّضون | ملاك + وكلاء + مفوَّضون |\n| الهاتف | 920022440 | 920022440 |\n| البريد الإلكتروني | lands@momah.gov.sa | lands@momah.gov.sa |\n| أوقات العمل البشرية | 8 ص – 10 م طوال الأسبوع | 8 ص – 10 م طوال الأسبوع |\n| الخدمات الذاتية | 24 ساعة | 24/7 على مدار الساعة |\n\n---\n\n## 6. التناقضات والملاحظات النقدية\n\n1. **الوثائق الداعمة في الاعتراض:** البطاقة تذكر رفع الوثائق الداعمة (L122) ثم تنفي الحاجة إلى مستندات (L145). يجب الاستيضاح من الوزارة.\n2. **تكرار الشروط في المدد الإضافية:** شروط الحساب والطلب مكررة مرتين (L146-L149) مما يوحي بخطأ تحريري.\n3. **غياب المدد الزمنية:** لا تتضمن أيٌّ من البطاقتين مهلاً للتقديم أو البت، وهي معلومة جوهرية لأي دليل تقديم كامل.\n4. **نطاق صلاحية الوكيل والمفوَّض:** غير محدد.\n\n---\n\n## 7. ما يلزم قبل بناء دليل تقديم كامل\n\nيرجع لقسم `follow_up` في `result.json` للاطلاع على الاستفسارات الثماني التي تحتاج إجابة من الوزارة قبل توسيع هذا الدليل.\n\n---\n\n*آخر تحديث للمصدر: 08/10/2026 — تاريخ الالتقاط: 2026-11-06 UTC*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_1bVYwrSBKGkjbGKOfQTxfX",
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
          "toolUseId": "tooluse_1bVYwrSBKGkjbGKOfQTxfX",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "ee763019019964503c725b5825ecf1e1b12dccf3ce1eadc0844152a98cc1ad0d",
                    "bytes": 3837
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "7d4a79e580c413a8f20ec8942570c219e108f62b6136695c0e8388164df049a9",
                    "bytes": 8529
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46539,
    "output_tokens": 2253,
    "total_tokens": 48792,
    "provider_total_tokens": 48792,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26106,
    "cache_write_input_tokens": 20432
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 22.573374229000365
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك تقريراً مفصلاً بكل ما أثبته الدليل:\n\n---\n\n## ✅ الملفات المحفوظة\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `result.json` | `bundle/revision-1/result.json` | 3837 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 8529 بايت |\n\n---\n\n## 📋 ما تُثبته الوثيقتان — ملخص تحليلي\n\n---\n\n### أولاً: بطاقة إدارة الاعتراضات [SA-MOMAH-OBJECTIONS]\n\n#### ما تُتيحه الخدمة\nالخدمة تتيح ثلاثة أشياء منصوصاً عليها: (1) تقديم اعتراض على قرار فرض الرسم، (2) متابعة الاعتراض المقدم، (3) رفع الوثائق الداعمة [SA-MOMAH-OBJECTIONS#p1:L122-L122].\n\n#### شروط الاستخدام الموثقة\n- **حساب نشط** على منصة الأراضي البيضاء: مطلوب [SA-MOMAH-OBJECTIONS#p1:L143-L143].\n- **اعتراض مقدم مسبقاً:** مطلوب \"للاستفادة من إجراءات الخدمة\" [SA-MOMAH-OBJECTIONS#p1:L144-L144].\n- **مستندات عند التقديم:** لا تُطلب [SA-MOMAH-OBJECTIONS#p1:L145-L145].\n- **اشتراطات أو غرامات:** لا يوجد [SA-MOMAH-OBJECTIONS#p1:L142-L142].\n\n#### خطوات استعراض ملف الاعتراض القائم (4 خطوات منصوصة)\n1. تسجيل الدخول عبر \"النفاذ الوطني الموحد\" [SA-MOMAH-OBJECTIONS#p1:L137-L137].\n2. اختيار خدمة \"إدارة الاعتراضات\" من قائمة الخدمات [SA-MOMAH-OBJECTIONS#p1:L138-L138].\n3. عرض قائمة الاعتراضات وتصفية النتائج بمعايير البحث [SA-MOMAH-OBJECTIONS#p1:L139-L139].\n4. اختيار الاعتراض المطلوب لاستعراض حالته وتفاصيله [SA-MOMAH-OBJECTIONS#p1:L140-L140].\n\n---\n\n### ثانياً: بطاقة إدارة المدد الإضافية [SA-MOMAH-EXTENSIONS]\n\n#### ما تُتيحه الخدمة\nتتيح: (1) تقديم طلب مدة إضافية لتطوير الأرض أو بنائها، (2) متابعة طلبات المدد المقدمة، (3) الاطلاع على تقارير نسب الإنجاز المطلوبة [SA-MOMAH-EXTENSIONS#p1:L123-L123].\n\n#### شروط الاستخدام الموثقة\n- **حساب نشط** على منصة الأراضي البيضاء: مطلوب [SA-MOMAH-EXTENSIONS#p1:L146-L146].\n- **وجود طلب مدة إضافية مقدَّم مسبقاً:** مطلوب [SA-MOMAH-EXTENSIONS#p1:L147-L147].\n- **اشتراطات أو غرامات:** لا يوجد [SA-MOMAH-EXTENSIONS#p1:L145-L145].\n\n#### خطوات استعراض ملف المدة الإضافية القائم (4 خطوات منصوصة)\n1. تسجيل الدخول عبر \"النفاذ الوطني الموحد\" [SA-MOMAH-EXTENSIONS#p1:L140-L140].\n2. اختيار خدمة \"إدارة المدد الإضافية\" من قائمة الخدمات [SA-MOMAH-EXTENSIONS#p1:L141-L141].\n3. استعراض قائمة طلبات المدد الإضافية وحالة كل طلب [SA-MOMAH-EXTENSIONS#p1:L142-L142].\n4. استعراض تفاصيل الطلب **أو** طلب تعديل المدة، بحسب الحاجة [SA-MOMAH-EXTENSIONS#p1:L143-L143].\n\n---\n\n### ثالثاً: التمييز بين الاستعراض وإنشاء طلب جديد أو صدور قرار\n\n| المحور | ما تُثبته الوثيقتان | ما لا تُثبتانه |\n|---|---|---|\n| **إنشاء اعتراض جديد** | الخدمة تذكر \"تقديم اعتراض\" لكنها تشترط \"اعتراضاً مسبقاً\" للإجراءات | مسار الإنشاء من الصفر غير موصوف خطوة بخطوة |\n| **إنشاء طلب مدة إضافية جديد** | تذكر \"تقديم طلب مدة إضافية\" [L123] لكن خطوات الاستعراض تفترض وجود طلب قائم | آلية التقديم الأول غير مفصّلة في البطاقة |\n| **صدور قرار** | لا تذكر أي من البطاقتين مهلة للبت أو آلية إشعار | — |\n| **مهل التقديم والبت** | كلتا البطاقتين تقول \"فوري\" للاستجابة فقط | لا تُذكر أي مهلة للاعتراض أو للتمديد بالأيام |\n\n---\n\n### رابعاً: التناقضات الداخلية في البطاقتين\n\n1. **تناقض الوثائق في الاعتراضات:** السطر 122 يذكر رفع وثائق داعمة، السطر 145 يقول \"لا تتطلب أي مستندات\" [SA-MOMAH-OBJECTIONS#p1:L122-L122] [SA-MOMAH-OBJECTIONS#p1:L145-L145].\n2. **تكرار الشروط في المدد الإضافية:** الشرطان مكرران مرتين متتاليتين (L146-L149) — خطأ تحريري محتمل [SA-MOMAH-EXTENSIONS#p1:L146-L149].\n3. **صياغة ساعات الخدمة الذاتية:** \"24 ساعة\" في بطاقة الاعتراضات [SA-MOMAH-OBJECTIONS#p1:L168-L168] مقابل \"24/7 على مدار الساعة\" في المدد الإضافية [SA-MOMAH-EXTENSIONS#p1:L174-L174].\n4. **غياب حقل \"المنتج\"** في بطاقة الاعتراضات رغم وجوده في المدد الإضافية [SA-MOMAH-EXTENSIONS#p1:L158-L159].\n\n---\n\n### خامساً: المُدخلات المجهولة (unknown_inputs)\n\nجميع الحقول الأربعة `case_id` و`land` و`fee_decision` و`progress_report` قيمتها `null` لأن بيانات ملف بعينه لم تُقدَّم ولا تظهر في الوثائق."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 20432,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26106,
    "cacheReadInputTokens": 26106,
    "cacheWriteInputTokenCount": 20432,
    "cacheWriteInputTokens": 20432,
    "inputTokens": 1,
    "outputTokens": 2253,
    "serverToolUsage": {},
    "totalTokens": 48792
  },
  "metrics": {
    "latencyMs": 21678
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك تقريراً مفصلاً بكل ما أثبته الدليل:

---

## ✅ الملفات المحفوظة

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `result.json` | `bundle/revision-1/result.json` | 3837 بايت |
| `review.md` | `bundle/revision-1/review.md` | 8529 بايت |

---

## 📋 ما تُثبته الوثيقتان — ملخص تحليلي

---

### أولاً: بطاقة إدارة الاعتراضات [SA-MOMAH-OBJECTIONS]

#### ما تُتيحه الخدمة
الخدمة تتيح ثلاثة أشياء منصوصاً عليها: (1) تقديم اعتراض على قرار فرض الرسم، (2) متابعة الاعتراض المقدم، (3) رفع الوثائق الداعمة [SA-MOMAH-OBJECTIONS#p1:L122-L122].

#### شروط الاستخدام الموثقة
- **حساب نشط** على منصة الأراضي البيضاء: مطلوب [SA-MOMAH-OBJECTIONS#p1:L143-L143].
- **اعتراض مقدم مسبقاً:** مطلوب "للاستفادة من إجراءات الخدمة" [SA-MOMAH-OBJECTIONS#p1:L144-L144].
- **مستندات عند التقديم:** لا تُطلب [SA-MOMAH-OBJECTIONS#p1:L145-L145].
- **اشتراطات أو غرامات:** لا يوجد [SA-MOMAH-OBJECTIONS#p1:L142-L142].

#### خطوات استعراض ملف الاعتراض القائم (4 خطوات منصوصة)
1. تسجيل الدخول عبر "النفاذ الوطني الموحد" [SA-MOMAH-OBJECTIONS#p1:L137-L137].
2. اختيار خدمة "إدارة الاعتراضات" من قائمة الخدمات [SA-MOMAH-OBJECTIONS#p1:L138-L138].
3. عرض قائمة الاعتراضات وتصفية النتائج بمعايير البحث [SA-MOMAH-OBJECTIONS#p1:L139-L139].
4. اختيار الاعتراض المطلوب لاستعراض حالته وتفاصيله [SA-MOMAH-OBJECTIONS#p1:L140-L140].

---

### ثانياً: بطاقة إدارة المدد الإضافية [SA-MOMAH-EXTENSIONS]

#### ما تُتيحه الخدمة
تتيح: (1) تقديم طلب مدة إضافية لتطوير الأرض أو بنائها، (2) متابعة طلبات المدد المقدمة، (3) الاطلاع على تقارير نسب الإنجاز المطلوبة [SA-MOMAH-EXTENSIONS#p1:L123-L123].

#### شروط الاستخدام الموثقة
- **حساب نشط** على منصة الأراضي البيضاء: مطلوب [SA-MOMAH-EXTENSIONS#p1:L146-L146].
- **وجود طلب مدة إضافية مقدَّم مسبقاً:** مطلوب [SA-MOMAH-EXTENSIONS#p1:L147-L147].
- **اشتراطات أو غرامات:** لا يوجد [SA-MOMAH-EXTENSIONS#p1:L145-L145].

#### خطوات استعراض ملف المدة الإضافية القائم (4 خطوات منصوصة)
1. تسجيل الدخول عبر "النفاذ الوطني الموحد" [SA-MOMAH-EXTENSIONS#p1:L140-L140].
2. اختيار خدمة "إدارة المدد الإضافية" من قائمة الخدمات [SA-MOMAH-EXTENSIONS#p1:L141-L141].
3. استعراض قائمة طلبات المدد الإضافية وحالة كل طلب [SA-MOMAH-EXTENSIONS#p1:L142-L142].
4. استعراض تفاصيل الطلب **أو** طلب تعديل المدة، بحسب الحاجة [SA-MOMAH-EXTENSIONS#p1:L143-L143].

---

### ثالثاً: التمييز بين الاستعراض وإنشاء طلب جديد أو صدور قرار

| المحور | ما تُثبته الوثيقتان | ما لا تُثبتانه |
|---|---|---|
| **إنشاء اعتراض جديد** | الخدمة تذكر "تقديم اعتراض" لكنها تشترط "اعتراضاً مسبقاً" للإجراءات | مسار الإنشاء من الصفر غير موصوف خطوة بخطوة |
| **إنشاء طلب مدة إضافية جديد** | تذكر "تقديم طلب مدة إضافية" [L123] لكن خطوات الاستعراض تفترض وجود طلب قائم | آلية التقديم الأول غير مفصّلة في البطاقة |
| **صدور قرار** | لا تذكر أي من البطاقتين مهلة للبت أو آلية إشعار | — |
| **مهل التقديم والبت** | كلتا البطاقتين تقول "فوري" للاستجابة فقط | لا تُذكر أي مهلة للاعتراض أو للتمديد بالأيام |

---

### رابعاً: التناقضات الداخلية في البطاقتين

1. **تناقض الوثائق في الاعتراضات:** السطر 122 يذكر رفع وثائق داعمة، السطر 145 يقول "لا تتطلب أي مستندات" [SA-MOMAH-OBJECTIONS#p1:L122-L122] [SA-MOMAH-OBJECTIONS#p1:L145-L145].
2. **تكرار الشروط في المدد الإضافية:** الشرطان مكرران مرتين متتاليتين (L146-L149) — خطأ تحريري محتمل [SA-MOMAH-EXTENSIONS#p1:L146-L149].
3. **صياغة ساعات الخدمة الذاتية:** "24 ساعة" في بطاقة الاعتراضات [SA-MOMAH-OBJECTIONS#p1:L168-L168] مقابل "24/7 على مدار الساعة" في المدد الإضافية [SA-MOMAH-EXTENSIONS#p1:L174-L174].
4. **غياب حقل "المنتج"** في بطاقة الاعتراضات رغم وجوده في المدد الإضافية [SA-MOMAH-EXTENSIONS#p1:L158-L159].

---

### خامساً: المُدخلات المجهولة (unknown_inputs)

جميع الحقول الأربعة `case_id` و`land` و`fee_decision` و`progress_report` قيمتها `null` لأن بيانات ملف بعينه لم تُقدَّم ولا تظهر في الوثائق.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 9,
    "user_turns": 0,
    "input_tokens": 159414,
    "output_tokens": 7951,
    "total_tokens": 167365,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 159414,
      "output_tokens": 7951,
      "total_tokens": 167365
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 120854,
      "cache_write_input_tokens": 38550,
      "output_tokens": 7951
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 120854,
      "cache_write_input_tokens": 38550,
      "output_tokens": 7951
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3837 bytes; SHA-256 `ee763019019964503c725b5825ecf1e1b12dccf3ce1eadc0844152a98cc1ad0d`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8529 bytes; SHA-256 `7d4a79e580c413a8f20ec8942570c219e108f62b6136695c0e8388164df049a9`.
