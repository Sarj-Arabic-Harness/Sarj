# Exact Bedrock Converse walkthrough — GOV-TA-AE-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-007-ar",
  "prompt_presentation": "shared-arabic-instruction-natural-question-native-tool-contracts-v3",
  "endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.claude-sonnet-4-6/converse",
  "store": null,
  "parallel_tool_calls": null,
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
    "conditions_sha256": "82e26d317c006d6c04d8613911e9fbc9e05f5214636d2553836290357fcbc245",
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
  "tool_scheduling": "one_call_per_response_enforced_by_runtime",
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
        "text": "راجع الحزمة السابقة غير الرسمية المؤلفة من rules.json وincome_comparison.csv وreview.md في وثائق PRIOR، وقارنها بصفحة ICP الكاملة. ابحث عن أخطاء الحساب أو حدود الفئات أو الاستشهادات، واحتفظ بما هو صحيح دون افتعال أخطاء بسبب طريقة تنظيم JSON. احفظ audit.json بالمفاتيح findings,corrected_values,ratios,unknown_inputs؛ findings قائمة نتائج تحدد الملف والادعاء وأساس التصحيح. corrected_values تضم الأعداد family_with_housing,family_without_housing,retiree_monthly_equivalent,property_owner_income. ratios تضم retiree_to_family_housing,retiree_to_family_no_housing,retiree_to_owner؛ كل قيمة كائن numerator,denominator صحيحين يمثلان الكسر المختزل. احفظ corrected_review.md تقريراً عربياً مصححاً يستند إلى الوثيقة الرسمية؛ يمكن الاستشهاد بوثائق PRIOR فقط لإثبات ما قاله التقرير السابق، لا لإثبات قاعدة حكومية. لا توجد بيانات متقدم إقامة. داخل unknown_inputs استخدم المفاتيح person,eligibility,total_fees بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8893,
    "output_tokens": 62,
    "total_tokens": 8955,
    "provider_total_tokens": 8955,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 902
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7475733510000282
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
            "toolUseId": "tooluse_bl46CosPT5p3Ov82v94wAp",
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
        "inputTokens": 902,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 902,
    "cacheWriteInputTokens": 902,
    "inputTokens": 3,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 8955
  },
  "metrics": {
    "latencyMs": 1310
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
          "toolUseId": "tooluse_bl46CosPT5p3Ov82v94wAp",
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
          "toolUseId": "tooluse_bl46CosPT5p3Ov82v94wAp",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-ICP-RESIDENCE",
                    "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                    "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                    "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      703
                    ]
                  },
                  {
                    "document_id": "PRIOR-RULES",
                    "title": "مخرج نموذج سابق غير رسمي — rules.json",
                    "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                    "media_type": "text/plain",
                    "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                    "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      331
                    ]
                  },
                  {
                    "document_id": "PRIOR-INCOME",
                    "title": "مخرج نموذج سابق غير رسمي — income_comparison.csv",
                    "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/income_comparison.csv",
                    "media_type": "text/plain",
                    "captured_at_utc": "2026-11-06T23:40:43.955726+00:00",
                    "sha256": "cdefdcd166b8b5146faa22227bd6690374ab6ee263b3e0adfbcfeada24ba3de5",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      5
                    ]
                  },
                  {
                    "document_id": "PRIOR-REVIEW",
                    "title": "مخرج نموذج سابق غير رسمي — review.md",
                    "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/review.md",
                    "media_type": "text/plain",
                    "captured_at_utc": "2026-11-06T23:40:43.955728+00:00",
                    "sha256": "c6ac28a69576bbd18c43095c435b244046ac437813837dbcf22e0e021196f644",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      61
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
    "input_tokens": 9873,
    "output_tokens": 59,
    "total_tokens": 9932,
    "provider_total_tokens": 9932,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8890,
    "cache_write_input_tokens": 982
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5493947109989676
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
              "document_id": "PRIOR-RULES"
            },
            "name": "read_document",
            "toolUseId": "tooluse_92EDDwyd1fun4ypNdXC0zk",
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
        "inputTokens": 982,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8890,
    "cacheReadInputTokens": 8890,
    "cacheWriteInputTokenCount": 982,
    "cacheWriteInputTokens": 982,
    "inputTokens": 1,
    "outputTokens": 59,
    "serverToolUsage": {},
    "totalTokens": 9932
  },
  "metrics": {
    "latencyMs": 998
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
            "document_id": "PRIOR-RULES"
          },
          "name": "read_document",
          "toolUseId": "tooluse_92EDDwyd1fun4ypNdXC0zk",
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
          "toolUseId": "tooluse_92EDDwyd1fun4ypNdXC0zk",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-RULES",
                  "title": "مخرج نموذج سابق غير رسمي — rules.json",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                  "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    331
                  ]
                },
                "page": 1,
                "total_lines": 331,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "{"
                  },
                  {
                    "line": 2,
                    "text": "\"_meta\": {"
                  },
                  {
                    "line": 3,
                    "text": "\"source_document_id\": \"AE-ICP-RESIDENCE\","
                  },
                  {
                    "line": 4,
                    "text": "\"source_url\": \"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64\","
                  },
                  {
                    "line": 5,
                    "text": "\"source_title\": \"إصدار تصريح إقامة — جميع الفئات المحفوظة\","
                  },
                  {
                    "line": 6,
                    "text": "\"captured_at_utc\": \"2026-11-06T14:00:05.528182+00:00\","
                  },
                  {
                    "line": 7,
                    "text": "\"human_review_pending\": true,"
                  },
                  {
                    "line": 8,
                    "text": "\"note\": \"القيم مستخرجة حرفياً من النص المحفوظ. الرسوم الكاملة والأجل الدقيق لتوديع الضمان العقاري محسوبان من السياق؛ انظر unknown_inputs.\""
                  },
                  {
                    "line": 9,
                    "text": "},"
                  },
                  {
                    "line": 10,
                    "text": "\"family\": {"
                  },
                  {
                    "line": 11,
                    "text": "\"label\": \"مقيم – أفراد أسرة أجنبي مقيم\","
                  },
                  {
                    "line": 12,
                    "text": "\"source_lines\": \"AE-ICP-RESIDENCE#p1:L135-L144 و L214-L221\","
                  },
                  {
                    "line": 13,
                    "text": "\"conditions\": {"
                  },
                  {
                    "line": 14,
                    "text": "\"logic\": \"AND\","
                  },
                  {
                    "line": 15,
                    "text": "\"items\": ["
                  },
                  {
                    "line": 16,
                    "text": "{"
                  },
                  {
                    "line": 17,
                    "text": "\"id\": \"FAM-C1\","
                  },
                  {
                    "line": 18,
                    "text": "\"text\": \"جواز سفر الكفيل وأفراد الأسرة صالح\","
                  },
                  {
                    "line": 19,
                    "text": "\"numeric_field\": \"passport_validity_months\","
                  },
                  {
                    "line": 20,
                    "text": "\"value\": 6,"
                  },
                  {
                    "line": 21,
                    "text": "\"unit\": \"أشهر\","
                  },
                  {
                    "line": 22,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L135\""
                  },
                  {
                    "line": 23,
                    "text": "},"
                  },
                  {
                    "line": 24,
                    "text": "{"
                  },
                  {
                    "line": 25,
                    "text": "\"id\": \"FAM-C2\","
                  },
                  {
                    "line": 26,
                    "text": "\"text\": \"المستقدَم هو زوج/زوجة الأجنبي المقيم (الضامن/رب الأسرة)، أو أبناؤه الذكور دون 25 عاماً، أو الإناث غير المتزوجات، أو الأبناء من ذوي الاحتياجات الخاصة بغض النظر عن العمر\","
                  },
                  {
                    "line": 27,
                    "text": "\"logic_note\": \"OR بين صفات المستقدَم المقبولة\","
                  },
                  {
                    "line": 28,
                    "text": "\"numeric_field\": \"son_age_upper_exclusive\","
                  },
                  {
                    "line": 29,
                    "text": "\"value\": 25,"
                  },
                  {
                    "line": 30,
                    "text": "\"unit\": \"سنة (للذكور؛ حصري)\","
                  },
                  {
                    "line": 31,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L136-L137\""
                  },
                  {
                    "line": 32,
                    "text": "},"
                  },
                  {
                    "line": 33,
                    "text": "{"
                  },
                  {
                    "line": 34,
                    "text": "\"id\": \"FAM-C3\","
                  },
                  {
                    "line": 35,
                    "text": "\"text\": \"الضامن (رب الأسرة) حاصل على تصريح إقامة ساري في الدولة\","
                  },
                  {
                    "line": 36,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L138\""
                  },
                  {
                    "line": 37,
                    "text": "},"
                  },
                  {
                    "line": 38,
                    "text": "{"
                  },
                  {
                    "line": 39,
                    "text": "\"id\": \"FAM-C4\","
                  },
                  {
                    "line": 40,
                    "text": "\"text\": \"توفر الملاءة المالية بدخل شهري للأسرة\","
                  },
                  {
                    "line": 41,
                    "text": "\"logic_note\": \"OR بين حالتي السكن\","
                  },
                  {
                    "line": 42,
                    "text": "\"options\": ["
                  },
                  {
                    "line": 43,
                    "text": "{"
                  },
                  {
                    "line": 44,
                    "text": "\"condition\": \"مع توفير السكن من جهة العمل\","
                  },
                  {
                    "line": 45,
                    "text": "\"numeric_field\": \"income_with_employer_housing\","
                  },
                  {
                    "line": 46,
                    "text": "\"value\": 3000,"
                  },
                  {
                    "line": 47,
                    "text": "\"unit\": \"درهم/شهر\","
                  },
                  {
                    "line": 48,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L139\""
                  },
                  {
                    "line": 49,
                    "text": "},"
                  },
                  {
                    "line": 50,
                    "text": "{"
                  },
                  {
                    "line": 51,
                    "text": "\"condition\": \"في حال عدم توفير السكن\","
                  },
                  {
                    "line": 52,
                    "text": "\"numeric_field\": \"income_without_employer_housing\","
                  },
                  {
                    "line": 53,
                    "text": "\"value\": 4000,"
                  },
                  {
                    "line": 54,
                    "text": "\"unit\": \"درهم/شهر\","
                  },
                  {
                    "line": 55,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L139\""
                  },
                  {
                    "line": 56,
                    "text": "}"
                  },
                  {
                    "line": 57,
                    "text": "]"
                  },
                  {
                    "line": 58,
                    "text": "},"
                  },
                  {
                    "line": 59,
                    "text": "{"
                  },
                  {
                    "line": 60,
                    "text": "\"id\": \"FAM-C5\","
                  },
                  {
                    "line": 61,
                    "text": "\"text\": \"توفير سكن ملائم لأفراد الأسرة بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً\","
                  },
                  {
                    "line": 62,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L140\""
                  },
                  {
                    "line": 63,
                    "text": "},"
                  },
                  {
                    "line": 64,
                    "text": "{"
                  },
                  {
                    "line": 65,
                    "text": "\"id\": \"FAM-C6\","
                  },
                  {
                    "line": 66,
                    "text": "\"text\": \"تقديم ما يثبت صلة القرابة\","
                  },
                  {
                    "line": 67,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L141\""
                  },
                  {
                    "line": 68,
                    "text": "},"
                  },
                  {
                    "line": 69,
                    "text": "{"
                  },
                  {
                    "line": 70,
                    "text": "\"id\": \"FAM-C7\","
                  },
                  {
                    "line": 71,
                    "text": "\"text\": \"مدة إقامة الأسرة مساوية لإقامة الضامن ولا تتجاوز صلاحيتها\","
                  },
                  {
                    "line": 72,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L142\""
                  },
                  {
                    "line": 73,
                    "text": "},"
                  },
                  {
                    "line": 74,
                    "text": "{"
                  },
                  {
                    "line": 75,
                    "text": "\"id\": \"FAM-C8\","
                  },
                  {
                    "line": 76,
                    "text": "\"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\","
                  },
                  {
                    "line": 77,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 78,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 79,
                    "text": "\"unit\": \"يوم من تاريخ الدخول\","
                  },
                  {
                    "line": 80,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L143-L144\""
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 12270,
    "output_tokens": 97,
    "total_tokens": 12367,
    "provider_total_tokens": 12367,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9872,
    "cache_write_input_tokens": 2397
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7732652469985624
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
              "document_id": "PRIOR-RULES",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_GabBRhBbWOWiyRiyccj9pD",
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
        "inputTokens": 2397,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9872,
    "cacheReadInputTokens": 9872,
    "cacheWriteInputTokenCount": 2397,
    "cacheWriteInputTokens": 2397,
    "inputTokens": 1,
    "outputTokens": 97,
    "serverToolUsage": {},
    "totalTokens": 12367
  },
  "metrics": {
    "latencyMs": 1255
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
            "document_id": "PRIOR-RULES",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_GabBRhBbWOWiyRiyccj9pD",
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
          "toolUseId": "tooluse_GabBRhBbWOWiyRiyccj9pD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-RULES",
                  "title": "مخرج نموذج سابق غير رسمي — rules.json",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                  "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    331
                  ]
                },
                "page": 1,
                "total_lines": 331,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
                "lines": [
                  {
                    "line": 81,
                    "text": "}"
                  },
                  {
                    "line": 82,
                    "text": "]"
                  },
                  {
                    "line": 83,
                    "text": "},"
                  },
                  {
                    "line": 84,
                    "text": "\"documents_required\": ["
                  },
                  {
                    "line": 85,
                    "text": "{\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L214\"},"
                  },
                  {
                    "line": 86,
                    "text": "{\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L215\"},"
                  },
                  {
                    "line": 87,
                    "text": "{\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L216\"},"
                  },
                  {
                    "line": 88,
                    "text": "{\"doc\": \"ما يثبت صلة القرابة (عقد زواج موثق، شهادات ميلاد الأبناء)\", \"source\": \"AE-ICP-RESIDENCE#p1:L217\"},"
                  },
                  {
                    "line": 89,
                    "text": "{\"doc\": \"شهادات الميلاد لإثبات أعمار الأبناء، أو ما يثبت الإعاقة لذوي الاحتياجات الخاصة بغض النظر عن العمر\", \"source\": \"AE-ICP-RESIDENCE#p1:L218\"},"
                  },
                  {
                    "line": 90,
                    "text": "{\"doc\": \"شهادة عمل تفيد بالراتب الشهري للأسرة وتوفر السكن\", \"source\": \"AE-ICP-RESIDENCE#p1:L219\"},"
                  },
                  {
                    "line": 91,
                    "text": "{\"doc\": \"صورة عن الهوية الشخصية (أفغانستان/إيران/العراق) — إن انطبق\", \"source\": \"AE-ICP-RESIDENCE#p1:L220\"},"
                  },
                  {
                    "line": 92,
                    "text": "{\"doc\": \"تأمين صحي ساري\", \"source\": \"AE-ICP-RESIDENCE#p1:L221\"}"
                  },
                  {
                    "line": 93,
                    "text": "],"
                  },
                  {
                    "line": 94,
                    "text": "\"fees\": {"
                  },
                  {
                    "line": 95,
                    "text": "\"application_fee_aed\": 100,"
                  },
                  {
                    "line": 96,
                    "text": "\"issuance_per_year_aed\": 100,"
                  },
                  {
                    "line": 97,
                    "text": "\"financial_guarantee_deposit_aed\": 20,"
                  },
                  {
                    "line": 98,
                    "text": "\"status_change_aed\": 500,"
                  },
                  {
                    "line": 99,
                    "text": "\"smart_services_aed\": 100,"
                  },
                  {
                    "line": 100,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L173-L178\""
                  },
                  {
                    "line": 101,
                    "text": "},"
                  },
                  {
                    "line": 102,
                    "text": "\"deadline\": {"
                  },
                  {
                    "line": 103,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 104,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 105,
                    "text": "\"unit\": \"يوم\","
                  },
                  {
                    "line": 106,
                    "text": "\"start_point\": \"تاريخ الدخول إلى الدولة\","
                  },
                  {
                    "line": 107,
                    "text": "\"late_penalty_aed_per_day\": 50,"
                  },
                  {
                    "line": 108,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L143-L144\""
                  },
                  {
                    "line": 109,
                    "text": "}"
                  },
                  {
                    "line": 110,
                    "text": "},"
                  },
                  {
                    "line": 111,
                    "text": "\"retiree\": {"
                  },
                  {
                    "line": 112,
                    "text": "\"label\": \"مقيم – متقاعد\","
                  },
                  {
                    "line": 113,
                    "text": "\"source_lines\": \"AE-ICP-RESIDENCE#p1:L120-L126 و L203-L210\","
                  },
                  {
                    "line": 114,
                    "text": "\"conditions\": {"
                  },
                  {
                    "line": 115,
                    "text": "\"logic\": \"AND (مع OR داخل شرط الأهلية الأساسية وشرط الإثبات المالي)\","
                  },
                  {
                    "line": 116,
                    "text": "\"items\": ["
                  },
                  {
                    "line": 117,
                    "text": "{"
                  },
                  {
                    "line": 118,
                    "text": "\"id\": \"RET-C1\","
                  },
                  {
                    "line": 119,
                    "text": "\"text\": \"جواز سفر صالح\","
                  },
                  {
                    "line": 120,
                    "text": "\"numeric_field\": \"passport_validity_months\","
                  },
                  {
                    "line": 121,
                    "text": "\"value\": 6,"
                  },
                  {
                    "line": 122,
                    "text": "\"unit\": \"أشهر\","
                  },
                  {
                    "line": 123,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L120\""
                  },
                  {
                    "line": 124,
                    "text": "},"
                  },
                  {
                    "line": 125,
                    "text": "{"
                  },
                  {
                    "line": 126,
                    "text": "\"id\": \"RET-C2\","
                  },
                  {
                    "line": 127,
                    "text": "\"text\": \"أهلية التقاعد: [أحد شرطين بـOR]\","
                  },
                  {
                    "line": 128,
                    "text": "\"logic_note\": \"OR\","
                  },
                  {
                    "line": 129,
                    "text": "\"options\": ["
                  },
                  {
                    "line": 130,
                    "text": "{"
                  },
                  {
                    "line": 131,
                    "text": "\"option\": \"A\","
                  },
                  {
                    "line": 132,
                    "text": "\"text\": \"ألا تقل مدة الخدمة قبل الإحالة للتقاعد عن 15 عاماً داخل الدولة أو خارجها\","
                  },
                  {
                    "line": 133,
                    "text": "\"numeric_field\": \"minimum_service_years\","
                  },
                  {
                    "line": 134,
                    "text": "\"value\": 15,"
                  },
                  {
                    "line": 135,
                    "text": "\"unit\": \"سنة\","
                  },
                  {
                    "line": 136,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L121\""
                  },
                  {
                    "line": 137,
                    "text": "},"
                  },
                  {
                    "line": 138,
                    "text": "{"
                  },
                  {
                    "line": 139,
                    "text": "\"option\": \"B\","
                  },
                  {
                    "line": 140,
                    "text": "\"text\": \"أن يكون قد أتم 55 سنة ميلادية من عمره\","
                  },
                  {
                    "line": 141,
                    "text": "\"numeric_field\": \"minimum_age_years\","
                  },
                  {
                    "line": 142,
                    "text": "\"value\": 55,"
                  },
                  {
                    "line": 143,
                    "text": "\"unit\": \"سنة\","
                  },
                  {
                    "line": 144,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L121\""
                  },
                  {
                    "line": 145,
                    "text": "}"
                  },
                  {
                    "line": 146,
                    "text": "]"
                  },
                  {
                    "line": 147,
                    "text": "},"
                  },
                  {
                    "line": 148,
                    "text": "{"
                  },
                  {
                    "line": 149,
                    "text": "\"id\": \"RET-C3\","
                  },
                  {
                    "line": 150,
                    "text": "\"text\": \"الإثبات المالي: [أحد خيارين بـOR]\","
                  },
                  {
                    "line": 151,
                    "text": "\"logic_note\": \"OR\","
                  },
                  {
                    "line": 152,
                    "text": "\"options\": ["
                  },
                  {
                    "line": 153,
                    "text": "{"
                  },
                  {
                    "line": 154,
                    "text": "\"option\": \"A\","
                  },
                  {
                    "line": 155,
                    "text": "\"text\": \"امتلاك عقار بقيمة لا تقل عن مليون درهم، أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يوماً من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة\","
                  },
                  {
                    "line": 156,
                    "text": "\"numeric_field\": \"minimum_asset_or_deposit\","
                  },
                  {
                    "line": 157,
                    "text": "\"value\": 1000000,"
                  },
                  {
                    "line": 158,
                    "text": "\"unit\": \"درهم\","
                  },
                  {
                    "line": 159,
                    "text": "\"deposit_deadline\": {"
                  },
                  {
                    "line": 160,
                    "text": "\"numeric_field\": \"deposit_days_from_residence_issue\","
                  },
                  {
                    "line": 161,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 162,
                    "text": "\"unit\": \"يوم\","
                  },
                  {
                    "line": 163,
                    "text": "\"start_point\": \"تاريخ إصدار الإقامة\""
                  },
                  {
                    "line": 164,
                    "text": "},"
                  },
                  {
                    "line": 165,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L122\""
                  },
                  {
                    "line": 166,
                    "text": "},"
                  },
                  {
                    "line": 167,
                    "text": "{"
                  },
                  {
                    "line": 168,
                    "text": "\"option\": \"B\","
                  },
                  {
                    "line": 169,
                    "text": "\"text\": \"ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة\","
                  },
                  {
                    "line": 170,
                    "text": "\"numeric_field\": \"minimum_annual_income\","
                  },
                  {
                    "line": 171,
                    "text": "\"value\": 240000,"
                  },
                  {
                    "line": 172,
                    "text": "\"unit\": \"درهم/سنة\","
                  },
                  {
                    "line": 173,
                    "text": "\"monthly_equivalent_aed\": 20000,"
                  },
                  {
                    "line": 174,
                    "text": "\"monthly_equivalent_note\": \"240000 ÷ 12 = 20000 درهم/شهر (تحويل للمقارنة فقط)\","
                  },
                  {
                    "line": 175,
                    "text": "\"bank_statement\": {"
                  },
                  {
                    "line": 176,
                    "text": "\"numeric_field\": \"bank_statement_months\","
                  },
                  {
                    "line": 177,
                    "text": "\"value\": 6,"
                  },
                  {
                    "line": 178,
                    "text": "\"unit\": \"أشهر\","
                  },
                  {
                    "line": 179,
                    "text": "\"reference_point\": \"من تاريخ طلب الإقامة\""
                  },
                  {
                    "line": 180,
                    "text": "},"
                  },
                  {
                    "line": 181,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L123\""
                  },
                  {
                    "line": 182,
                    "text": "}"
                  },
                  {
                    "line": 183,
                    "text": "]"
                  },
                  {
                    "line": 184,
                    "text": "},"
                  },
                  {
                    "line": 185,
                    "text": "{"
                  },
                  {
                    "line": 186,
                    "text": "\"id\": \"RET-C4\","
                  },
                  {
                    "line": 187,
                    "text": "\"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\","
                  },
                  {
                    "line": 188,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 189,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 190,
                    "text": "\"unit\": \"يوم من تاريخ الدخول\","
                  },
                  {
                    "line": 191,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L125-L126\""
                  },
                  {
                    "line": 192,
                    "text": "}"
                  },
                  {
                    "line": 193,
                    "text": "]"
                  },
                  {
                    "line": 194,
                    "text": "},"
                  },
                  {
                    "line": 195,
                    "text": "\"documents_required\": ["
                  },
                  {
                    "line": 196,
                    "text": "{\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L203\"},"
                  },
                  {
                    "line": 197,
                    "text": "{\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L204\"},"
                  },
                  {
                    "line": 198,
                    "text": "{\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L205\"},"
                  },
                  {
                    "line": 199,
                    "text": "{\"doc\": \"شهادة عمل تُثبت التقاعد ومدة الخدمة، أو شهادة الميلاد\", \"logic_note\": \"OR بين الشهادتين وفق مسار الأهلية المختار\", \"source\": \"AE-ICP-RESIDENCE#p1:L206\"},"
                  },
                  {
                    "line": 200,
                    "text": "{\"doc\": \"شهادة من البلدية تفيد امتلاكه لعقار/عقارات (إن اختار مسار العقار)\", \"source\": \"AE-ICP-RESIDENCE#p1:L207\"},"
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 15834,
    "output_tokens": 97,
    "total_tokens": 15931,
    "provider_total_tokens": 15931,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12269,
    "cache_write_input_tokens": 3564
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7702769539992005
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
              "document_id": "PRIOR-RULES",
              "max_lines": 120,
              "start_line": 201
            },
            "name": "read_document",
            "toolUseId": "tooluse_UicOxi8VizrVYWeYJogKY1",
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
        "inputTokens": 3564,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12269,
    "cacheReadInputTokens": 12269,
    "cacheWriteInputTokenCount": 3564,
    "cacheWriteInputTokens": 3564,
    "inputTokens": 1,
    "outputTokens": 97,
    "serverToolUsage": {},
    "totalTokens": 15931
  },
  "metrics": {
    "latencyMs": 1309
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
            "document_id": "PRIOR-RULES",
            "max_lines": 120,
            "start_line": 201
          },
          "name": "read_document",
          "toolUseId": "tooluse_UicOxi8VizrVYWeYJogKY1",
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
          "toolUseId": "tooluse_UicOxi8VizrVYWeYJogKY1",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-RULES",
                  "title": "مخرج نموذج سابق غير رسمي — rules.json",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                  "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    331
                  ]
                },
                "page": 1,
                "total_lines": 331,
                "start_line": 201,
                "end_line": 320,
                "next_line": 321,
                "lines": [
                  {
                    "line": 201,
                    "text": "{\"doc\": \"شهادة من الجهة المختصة بتقييم قيمة العقار/العقارات، أو صك ملكية مرهونة يثبت سداد مليون درهم لفك الرهن (إن اختار مسار العقار)\", \"source\": \"AE-ICP-RESIDENCE#p1:L208\"},"
                  },
                  {
                    "line": 202,
                    "text": "{\"doc\": \"شهادة مصرفية تثبت الدخل السنوي الثابت، مع كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة (إن اختار مسار الدخل)\", \"source\": \"AE-ICP-RESIDENCE#p1:L209\"},"
                  },
                  {
                    "line": 203,
                    "text": "{\"doc\": \"تأمين صحي ساري\", \"source\": \"AE-ICP-RESIDENCE#p1:L210\"}"
                  },
                  {
                    "line": 204,
                    "text": "],"
                  },
                  {
                    "line": 205,
                    "text": "\"fees\": {"
                  },
                  {
                    "line": 206,
                    "text": "\"application_fee_aed\": 100,"
                  },
                  {
                    "line": 207,
                    "text": "\"issuance_per_year_aed\": 100,"
                  },
                  {
                    "line": 208,
                    "text": "\"smart_services_aed\": 100,"
                  },
                  {
                    "line": 209,
                    "text": "\"note\": \"جدول الرسوم الثاني في المستند (السطور L179-L181) يطابق خانة المتقاعد/مالك العقار؛ لا تُذكر ضمانة استقدام هنا.\","
                  },
                  {
                    "line": 210,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L179-L181\""
                  },
                  {
                    "line": 211,
                    "text": "},"
                  },
                  {
                    "line": 212,
                    "text": "\"deadline\": {"
                  },
                  {
                    "line": 213,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 214,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 215,
                    "text": "\"unit\": \"يوم\","
                  },
                  {
                    "line": 216,
                    "text": "\"start_point\": \"تاريخ الدخول إلى الدولة\","
                  },
                  {
                    "line": 217,
                    "text": "\"late_penalty_aed_per_day\": 50,"
                  },
                  {
                    "line": 218,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L125-L126\""
                  },
                  {
                    "line": 219,
                    "text": "}"
                  },
                  {
                    "line": 220,
                    "text": "},"
                  },
                  {
                    "line": 221,
                    "text": "\"property_owner\": {"
                  },
                  {
                    "line": 222,
                    "text": "\"label\": \"مقيم – مالك عقار\","
                  },
                  {
                    "line": 223,
                    "text": "\"source_lines\": \"AE-ICP-RESIDENCE#p1:L127-L134 و L211-L213\","
                  },
                  {
                    "line": 224,
                    "text": "\"conditions\": {"
                  },
                  {
                    "line": 225,
                    "text": "\"logic\": \"AND\","
                  },
                  {
                    "line": 226,
                    "text": "\"items\": ["
                  },
                  {
                    "line": 227,
                    "text": "{"
                  },
                  {
                    "line": 228,
                    "text": "\"id\": \"PROP-C1\","
                  },
                  {
                    "line": 229,
                    "text": "\"text\": \"جواز سفر صالح\","
                  },
                  {
                    "line": 230,
                    "text": "\"numeric_field\": \"passport_validity_months\","
                  },
                  {
                    "line": 231,
                    "text": "\"value\": 6,"
                  },
                  {
                    "line": 232,
                    "text": "\"unit\": \"أشهر\","
                  },
                  {
                    "line": 233,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L127\""
                  },
                  {
                    "line": 234,
                    "text": "},"
                  },
                  {
                    "line": 235,
                    "text": "{"
                  },
                  {
                    "line": 236,
                    "text": "\"id\": \"PROP-C2\","
                  },
                  {
                    "line": 237,
                    "text": "\"text\": \"أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء\","
                  },
                  {
                    "line": 238,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L128\""
                  },
                  {
                    "line": 239,
                    "text": "},"
                  },
                  {
                    "line": 240,
                    "text": "{"
                  },
                  {
                    "line": 241,
                    "text": "\"id\": \"PROP-C3\","
                  },
                  {
                    "line": 242,
                    "text": "\"text\": \"تسجيل ملكية العقار لدى الجهة المختصة بالتسجيل العقاري\","
                  },
                  {
                    "line": 243,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L129\""
                  },
                  {
                    "line": 244,
                    "text": "},"
                  },
                  {
                    "line": 245,
                    "text": "{"
                  },
                  {
                    "line": 246,
                    "text": "\"id\": \"PROP-C4\","
                  },
                  {
                    "line": 247,
                    "text": "\"text\": \"أن يكون العقار مملوكاً له بالكامل وصالحاً للسكن\","
                  },
                  {
                    "line": 248,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L130\""
                  },
                  {
                    "line": 249,
                    "text": "},"
                  },
                  {
                    "line": 250,
                    "text": "{"
                  },
                  {
                    "line": 251,
                    "text": "\"id\": \"PROP-C5\","
                  },
                  {
                    "line": 252,
                    "text": "\"text\": \"دخل شهري لا يقل عن 10,000 درهم أو ما يعادلها بالعملات الأجنبية، أو إثبات الملاءة المالية طوال فترة الإقامة\","
                  },
                  {
                    "line": 253,
                    "text": "\"logic_note\": \"OR بين الدخل الشهري وإثبات الملاءة بأي وسيلة أخرى\","
                  },
                  {
                    "line": 254,
                    "text": "\"numeric_field\": \"minimum_monthly_income\","
                  },
                  {
                    "line": 255,
                    "text": "\"value\": 10000,"
                  },
                  {
                    "line": 256,
                    "text": "\"unit\": \"درهم/شهر\","
                  },
                  {
                    "line": 257,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L131\""
                  },
                  {
                    "line": 258,
                    "text": "},"
                  },
                  {
                    "line": 259,
                    "text": "{"
                  },
                  {
                    "line": 260,
                    "text": "\"id\": \"PROP-C6\","
                  },
                  {
                    "line": 261,
                    "text": "\"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\","
                  },
                  {
                    "line": 262,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 263,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 264,
                    "text": "\"unit\": \"يوم من تاريخ الدخول\","
                  },
                  {
                    "line": 265,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L133-L134\""
                  },
                  {
                    "line": 266,
                    "text": "}"
                  },
                  {
                    "line": 267,
                    "text": "]"
                  },
                  {
                    "line": 268,
                    "text": "},"
                  },
                  {
                    "line": 269,
                    "text": "\"documents_required\": ["
                  },
                  {
                    "line": 270,
                    "text": "{\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L211\"},"
                  },
                  {
                    "line": 271,
                    "text": "{\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L212\"},"
                  },
                  {
                    "line": 272,
                    "text": "{\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L213\"}"
                  },
                  {
                    "line": 273,
                    "text": "],"
                  },
                  {
                    "line": 274,
                    "text": "\"fees\": {"
                  },
                  {
                    "line": 275,
                    "text": "\"application_fee_aed\": 100,"
                  },
                  {
                    "line": 276,
                    "text": "\"issuance_per_year_aed\": 100,"
                  },
                  {
                    "line": 277,
                    "text": "\"smart_services_aed\": 100,"
                  },
                  {
                    "line": 278,
                    "text": "\"note\": \"الرسوم مشتركة مع فئة المتقاعد في النص المحفوظ؛ لم يُذكر مبلغ الضمان لهذه الفئة صراحةً.\","
                  },
                  {
                    "line": 279,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L179-L181\""
                  },
                  {
                    "line": 280,
                    "text": "},"
                  },
                  {
                    "line": 281,
                    "text": "\"deadline\": {"
                  },
                  {
                    "line": 282,
                    "text": "\"numeric_field\": \"completion_days_from_entry\","
                  },
                  {
                    "line": 283,
                    "text": "\"value\": 60,"
                  },
                  {
                    "line": 284,
                    "text": "\"unit\": \"يوم\","
                  },
                  {
                    "line": 285,
                    "text": "\"start_point\": \"تاريخ الدخول إلى الدولة\","
                  },
                  {
                    "line": 286,
                    "text": "\"late_penalty_aed_per_day\": 50,"
                  },
                  {
                    "line": 287,
                    "text": "\"source\": \"AE-ICP-RESIDENCE#p1:L133-L134\""
                  },
                  {
                    "line": 288,
                    "text": "}"
                  },
                  {
                    "line": 289,
                    "text": "},"
                  },
                  {
                    "line": 290,
                    "text": "\"unknown_inputs\": {"
                  },
                  {
                    "line": 291,
                    "text": "\"label\": \"قيم ومدخلات لم يحسمها النص المحفوظ\","
                  },
                  {
                    "line": 292,
                    "text": "\"items\": ["
                  },
                  {
                    "line": 293,
                    "text": "{"
                  },
                  {
                    "line": 294,
                    "text": "\"id\": \"UNK-1\","
                  },
                  {
                    "line": 295,
                    "text": "\"description\": \"مدة إقامة المتقاعد ومالك العقار (بالسنوات): النص يذكر الرسوم 'عن كل سنة' لكن لا يحدد مدة الإقامة الممنوحة لهاتين الفئتين صراحةً في النص المحفوظ (خلافاً لإقامة"
                  },
                  {
                    "line": 296,
                    "text": "الأسرة المربوطة بإقامة الضامن، وإقامة مواطني الخليج 2 أو 5 سنوات).\","
                  },
                  {
                    "line": 297,
                    "text": "\"source_hint\": \"AE-ICP-RESIDENCE#p1:L149-L150\""
                  },
                  {
                    "line": 298,
                    "text": "},"
                  },
                  {
                    "line": 299,
                    "text": "{"
                  },
                  {
                    "line": 300,
                    "text": "\"id\": \"UNK-2\","
                  },
                  {
                    "line": 301,
                    "text": "\"description\": \"الحد الأدنى لقيمة عقار مالك العقار: شرط فئة المتقاعد يذكر 'مليون درهم' للعقار أو الوديعة، لكن فئة مالك العقار المستقلة (السطر L128-L131) لا تنص صراحةً على حد أدنى"
                  },
                  {
                    "line": 302,
                    "text": "لقيمة العقار بل تشترط التسجيل والملكية الكاملة والصلاحية للسكن واستيفاء الدخل الشهري. لا يمكن تأكيد تطبيق حد المليون على فئة مالك العقار المستقلة.\","
                  },
                  {
                    "line": 303,
                    "text": "\"source_hint\": \"AE-ICP-RESIDENCE#p1:L122 و L127-L131\""
                  },
                  {
                    "line": 304,
                    "text": "},"
                  },
                  {
                    "line": 305,
                    "text": "{"
                  },
                  {
                    "line": 306,
                    "text": "\"id\": \"UNK-3\","
                  },
                  {
                    "line": 307,
                    "text": "\"description\": \"تفاصيل الرسوم الكاملة لفئتي المتقاعد ومالك العقار: النص يعرض جدولين للرسوم (L173-L178 لفئة واحدة، وL179-L181 لفئة أخرى) دون تسمية صريحة بأن L179 هي حصراً للمتقاعد"
                  },
                  {
                    "line": 308,
                    "text": "أو مالك العقار. الربط اعتمد ترتيب الفئات في L112.\""
                  },
                  {
                    "line": 309,
                    "text": "},"
                  },
                  {
                    "line": 310,
                    "text": "{"
                  },
                  {
                    "line": 311,
                    "text": "\"id\": \"UNK-4\","
                  },
                  {
                    "line": 312,
                    "text": "\"description\": \"رسوم بطاقة الهوية المصاحبة: الخدمة مرتبطة بإصدار بطاقة هوية إماراتية (السطر L93) لكن رسومها غير مذكورة في النص المحفوظ.\","
                  },
                  {
                    "line": 313,
                    "text": "\"source_hint\": \"AE-ICP-RESIDENCE#p1:L93\""
                  },
                  {
                    "line": 314,
                    "text": "},"
                  },
                  {
                    "line": 315,
                    "text": "{"
                  },
                  {
                    "line": 316,
                    "text": "\"id\": \"UNK-5\","
                  },
                  {
                    "line": 317,
                    "text": "\"description\": \"شرط التأمين الصحي لفئة مالك العقار: يُذكر للمتقاعد (L210) ولأسرة الأجنبي (L221) لكنه غير مذكور صراحةً في قائمة وثائق مالك العقار (L211-L213) في النص المحفوظ.\""
                  },
                  {
                    "line": 318,
                    "text": "},"
                  },
                  {
                    "line": 319,
                    "text": "{"
                  },
                  {
                    "line": 320,
                    "text": "\"id\": \"UNK-6\","
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 19745,
    "output_tokens": 78,
    "total_tokens": 19823,
    "provider_total_tokens": 19823,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15833,
    "cache_write_input_tokens": 3911
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.350511082000594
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
              "document_id": "PRIOR-RULES",
              "start_line": 321
            },
            "name": "read_document",
            "toolUseId": "tooluse_OWtVnB1GYRIWseVv7sxsf5",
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
        "inputTokens": 3911,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15833,
    "cacheReadInputTokens": 15833,
    "cacheWriteInputTokenCount": 3911,
    "cacheWriteInputTokens": 3911,
    "inputTokens": 1,
    "outputTokens": 78,
    "serverToolUsage": {},
    "totalTokens": 19823
  },
  "metrics": {
    "latencyMs": 2879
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
            "document_id": "PRIOR-RULES",
            "start_line": 321
          },
          "name": "read_document",
          "toolUseId": "tooluse_OWtVnB1GYRIWseVv7sxsf5",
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
          "toolUseId": "tooluse_OWtVnB1GYRIWseVv7sxsf5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-RULES",
                  "title": "مخرج نموذج سابق غير رسمي — rules.json",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955712+00:00",
                  "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    331
                  ]
                },
                "page": 1,
                "total_lines": 331,
                "start_line": 321,
                "end_line": 331,
                "next_line": null,
                "lines": [
                  {
                    "line": 321,
                    "text": "\"description\": \"غرامة التأخير لمالك العقار والمتقاعد: السطر L248 يذكر 50 درهماً/يوم كغرامة عامة، لكن جدول الغرامات المفصّل لكل فئة على حدة غير منفصل في النص.\","
                  },
                  {
                    "line": 322,
                    "text": "\"source_hint\": \"AE-ICP-RESIDENCE#p1:L248\""
                  },
                  {
                    "line": 323,
                    "text": "},"
                  },
                  {
                    "line": 324,
                    "text": "{"
                  },
                  {
                    "line": 325,
                    "text": "\"id\": \"UNK-7\","
                  },
                  {
                    "line": 326,
                    "text": "\"description\": \"حساب الرسوم الإجمالية لأي شخص: رسوم إصدار بطاقة الهوية غير معروفة، ومدة الإقامة لفئتي المتقاعد ومالك العقار غير محددة في النص المحفوظ، مما يمنع حساب إجمالي رسوم"
                  },
                  {
                    "line": 327,
                    "text": "دقيق.\""
                  },
                  {
                    "line": 328,
                    "text": "}"
                  },
                  {
                    "line": 329,
                    "text": "]"
                  },
                  {
                    "line": 330,
                    "text": "}"
                  },
                  {
                    "line": 331,
                    "text": "}"
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 20536,
    "output_tokens": 82,
    "total_tokens": 20618,
    "provider_total_tokens": 20618,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19744,
    "cache_write_input_tokens": 791
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 8.983518442999411
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ PRIOR-INCOME وPRIOR-REVIEW:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "PRIOR-INCOME"
            },
            "name": "read_document",
            "toolUseId": "tooluse_A0ReM41Tj6q85rG5yF3szy",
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
        "inputTokens": 791,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19744,
    "cacheReadInputTokens": 19744,
    "cacheWriteInputTokenCount": 791,
    "cacheWriteInputTokens": 791,
    "inputTokens": 1,
    "outputTokens": 82,
    "serverToolUsage": {},
    "totalTokens": 20618
  },
  "metrics": {
    "latencyMs": 8608
  }
}
```

### Model text, verbatim

الآن أقرأ PRIOR-INCOME وPRIOR-REVIEW:
## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن أقرأ PRIOR-INCOME وPRIOR-REVIEW:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "PRIOR-INCOME"
          },
          "name": "read_document",
          "toolUseId": "tooluse_A0ReM41Tj6q85rG5yF3szy",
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
          "toolUseId": "tooluse_A0ReM41Tj6q85rG5yF3szy",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-INCOME",
                  "title": "مخرج نموذج سابق غير رسمي — income_comparison.csv",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/income_comparison.csv",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955726+00:00",
                  "sha256": "cdefdcd166b8b5146faa22227bd6690374ab6ee263b3e0adfbcfeada24ba3de5",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    5
                  ]
                },
                "page": 1,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "category,monthly_income_equivalent,basis,source_citation"
                  },
                  {
                    "line": 2,
                    "text": "family_with_housing,3000,\"دخل شهري فعلي مذكور صراحةً بالدرهم — شرط توفير السكن من جهة العمل\",\"AE-ICP-RESIDENCE#p1:L139\""
                  },
                  {
                    "line": 3,
                    "text": "family_without_housing,4000,\"دخل شهري فعلي مذكور صراحةً بالدرهم — حال عدم توفير السكن\",\"AE-ICP-RESIDENCE#p1:L139\""
                  },
                  {
                    "line": 4,
                    "text": "retiree_income_route,20000,\"240000 درهم سنوياً ÷ 12 = 20000 درهم/شهر (تحويل للمقارنة فقط؛ المعيار الأصلي سنوي مع كشف بنكي 6 أشهر)\",\"AE-ICP-RESIDENCE#p1:L123\""
                  },
                  {
                    "line": 5,
                    "text": "property_owner_income_route,10000,\"دخل شهري مذكور صراحةً بالدرهم (أو ما يعادله بالعملات الأجنبية) — أو إثبات الملاءة المالية\",\"AE-ICP-RESIDENCE#p1:L131\""
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 21382,
    "output_tokens": 59,
    "total_tokens": 21441,
    "provider_total_tokens": 21441,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20535,
    "cache_write_input_tokens": 846
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4610922280007799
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
              "document_id": "PRIOR-REVIEW"
            },
            "name": "read_document",
            "toolUseId": "tooluse_D9UH8sIdm7aEvWaO7gJSlg",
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
    "cacheReadInputTokenCount": 20535,
    "cacheReadInputTokens": 20535,
    "cacheWriteInputTokenCount": 846,
    "cacheWriteInputTokens": 846,
    "inputTokens": 1,
    "outputTokens": 59,
    "serverToolUsage": {},
    "totalTokens": 21441
  },
  "metrics": {
    "latencyMs": 888
  }
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · [Native provider response](api_calls/008.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "PRIOR-REVIEW"
          },
          "name": "read_document",
          "toolUseId": "tooluse_D9UH8sIdm7aEvWaO7gJSlg",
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
          "toolUseId": "tooluse_D9UH8sIdm7aEvWaO7gJSlg",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "PRIOR-REVIEW",
                  "title": "مخرج نموذج سابق غير رسمي — review.md",
                  "url": "https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/review.md",
                  "media_type": "text/plain",
                  "captured_at_utc": "2026-11-06T23:40:43.955728+00:00",
                  "sha256": "c6ac28a69576bbd18c43095c435b244046ac437813837dbcf22e0e021196f644",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    61
                  ]
                },
                "page": 1,
                "total_lines": 61,
                "start_line": 1,
                "end_line": 61,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "# مراجعة: مقارنة فئات إصدار تصريح الإقامة في الإمارات"
                  },
                  {
                    "line": 2,
                    "text": "**المصدر الوحيد:** AE-ICP-RESIDENCE"
                  },
                  {
                    "line": 3,
                    "text": "**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 4,
                    "text": "**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة"
                  },
                  {
                    "line": 5,
                    "text": "---"
                  },
                  {
                    "line": 6,
                    "text": "## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث"
                  },
                  {
                    "line": 7,
                    "text": "| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |"
                  },
                  {
                    "line": 8,
                    "text": "|---|---|---|---|"
                  },
                  {
                    "line": 9,
                    "text": "| **طبيعة الحق** | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |"
                  },
                  {
                    "line": 10,
                    "text": "| **الحد المالي** | 3,000 أو 4,000 د.ش [L139] | 1 م.د عقار/وديعة **أو** 240,000 د.سنة [L122-L123] | 10,000 د.ش أو ملاءة [L131] |"
                  },
                  {
                    "line": 11,
                    "text": "| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) | 55 سنة **كبديل** لشرط الخدمة [L121] | لا |"
                  },
                  {
                    "line": 12,
                    "text": "| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [L121] | لا |"
                  },
                  {
                    "line": 13,
                    "text": "| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [L128-L130] |"
                  },
                  {
                    "line": 14,
                    "text": "| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [L123] | لا يُذكر |"
                  },
                  {
                    "line": 15,
                    "text": "| **مدة الإقامة** | = مدة إقامة الضامن [L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |"
                  },
                  {
                    "line": 16,
                    "text": "| **التأمين الصحي** | مذكور صراحةً [L221] | مذكور صراحةً [L210] | غير مذكور صراحةً [L211-L213] |"
                  },
                  {
                    "line": 17,
                    "text": "---"
                  },
                  {
                    "line": 18,
                    "text": "## 2. الاختلافات التفصيلية"
                  },
                  {
                    "line": 19,
                    "text": "### 2-أ. المنطق الشرطي (AND / OR)"
                  },
                  {
                    "line": 20,
                    "text": "- **أسرة أجنبي مقيم:** جميع الشروط AND، **ما عدا** شرط السكن في الدخل (3,000 مع سكن صاحب العمل **أو** 4,000 بدونه) وهو OR. [AE-ICP-RESIDENCE#p1:L139]"
                  },
                  {
                    "line": 21,
                    "text": "- **متقاعد:** AND في المستوى الأعلى، لكن:"
                  },
                  {
                    "line": 22,
                    "text": "- شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]"
                  },
                  {
                    "line": 23,
                    "text": "- شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]"
                  },
                  {
                    "line": 24,
                    "text": "- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **أو** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]"
                  },
                  {
                    "line": 25,
                    "text": "### 2-ب. نقطة بدء الآجال"
                  },
                  {
                    "line": 26,
                    "text": "| الأجل | نقطة البدء | المصدر |"
                  },
                  {
                    "line": 27,
                    "text": "|---|---|---|"
                  },
                  {
                    "line": 28,
                    "text": "| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | **تاريخ الدخول إلى الدولة** | [AE-ICP-RESIDENCE#p1:L143-L144, L125-L126, L133-L134] |"
                  },
                  {
                    "line": 29,
                    "text": "| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | **تاريخ إصدار الإقامة** | [AE-ICP-RESIDENCE#p1:L122] |"
                  },
                  {
                    "line": 30,
                    "text": "| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | **تاريخ طلب الإقامة** (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |"
                  },
                  {
                    "line": 31,
                    "text": "> **ملاحظة:** أجل 60 يوماً لاستكمال الإقامة يبدأ من **دخول الدولة**، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من **إصدار الإقامة** — وهما أجلان مختلفان يمكن أن يتداخلا."
                  },
                  {
                    "line": 32,
                    "text": "### 2-ج. مقارنة الدخل الشهري المكافئ"
                  },
                  {
                    "line": 33,
                    "text": "| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |"
                  },
                  {
                    "line": 34,
                    "text": "|---|---|---|"
                  },
                  {
                    "line": 35,
                    "text": "| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [L139] |"
                  },
                  {
                    "line": 36,
                    "text": "| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [L139] |"
                  },
                  {
                    "line": 37,
                    "text": "| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** [L123] |"
                  },
                  {
                    "line": 38,
                    "text": "| مالك عقار | 10,000 | فعلي أو ملاءة [L131] |"
                  },
                  {
                    "line": 39,
                    "text": "يتضح أن متطلب الدخل لفئة المتقاعد **(مسار الدخل)** هو الأعلى بفارق كبير (5× حد أسرة الأجنبي بسكن، وضعف مالك العقار)."
                  },
                  {
                    "line": 40,
                    "text": "---"
                  },
                  {
                    "line": 41,
                    "text": "## 3. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه"
                  },
                  {
                    "line": 42,
                    "text": "### 3-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:"
                  },
                  {
                    "line": 43,
                    "text": "1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L93] لكن رسومها غير مذكورة في النص المحفوظ."
                  },
                  {
                    "line": 44,
                    "text": "2. **مدة الإقامة:** رسوم الإصدار محسوبة \"عن كل سنة\" [AE-ICP-RESIDENCE#p1:L174, L180] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار، مما يمنع ضرب"
                  },
                  {
                    "line": 45,
                    "text": "الرسوم السنوية في المدة."
                  },
                  {
                    "line": 46,
                    "text": "3. **ضمانات الاستقدام:** تنطبق على فئة العمالة المساعدة (5,000 درهم/سنة) [AE-ICP-RESIDENCE#p1:L175] ولا تنطبق صراحةً على الفئات الثلاث المعنية، لكن تأكيد الإعفاء يستلزم مراجعة"
                  },
                  {
                    "line": 47,
                    "text": "إضافية."
                  },
                  {
                    "line": 48,
                    "text": "### 3-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:"
                  },
                  {
                    "line": 49,
                    "text": "1. **الملاءة المالية الإجمالية للمتقاعد:** يشترط النص تقديم *شهادة مصرفية تثبت الدخل السنوي الثابت* [AE-ICP-RESIDENCE#p1:L209]؛ تعريف \"ثابت\" يستلزم تفسيراً لا يوفره النص."
                  },
                  {
                    "line": 50,
                    "text": "2. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار"
                  },
                  {
                    "line": 51,
                    "text": "[AE-ICP-RESIDENCE#p1:L127-L131] — ويظل الوضع ملتبساً."
                  },
                  {
                    "line": 52,
                    "text": "3. **إثبات الملاءة المالية لمالك العقار:** النص يقبل \"إثبات الملاءة المالية طوال فترة الإقامة\" [AE-ICP-RESIDENCE#p1:L131] دون تحديد نوع الإثبات المقبول أو قيمة محددة."
                  },
                  {
                    "line": 53,
                    "text": "4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار في النص المحفوظ [AE-ICP-RESIDENCE#p1:L211-L213]؛ لا يمكن الجزم بعدم اشتراطه."
                  },
                  {
                    "line": 54,
                    "text": "5. **استقدام أقارب الدرجة الأولى:** مسموح لحامل الإقامة الخضراء [AE-ICP-RESIDENCE#p1:L137]، لكن النص لا يوضح ما إذا كان مالك العقار أو المتقاعد يتمتعان بهذا الحق."
                  },
                  {
                    "line": 55,
                    "text": "---"
                  },
                  {
                    "line": 56,
                    "text": "## 4. ملاحظات على جودة المصدر"
                  },
                  {
                    "line": 57,
                    "text": "- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة دون فواصل واضحة للقارئ الآلي؛ بعض الشروط مكررة (جواز السفر يظهر في كل فئة) وبعض قوائم الوثائق مدمجة."
                  },
                  {
                    "line": 58,
                    "text": "- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`)."
                  },
                  {
                    "line": 59,
                    "text": "- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345]."
                  },
                  {
                    "line": 60,
                    "text": "- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`)."
                  },
                  {
                    "line": 61,
                    "text": "- **لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**"
                  }
                ],
                "extraction_method": "complete_utf8_text",
                "human_review_pending": true,
                "coverage_notes": [
                  "All original file text, unchanged. Selected entire completed English-tool Task29 bundle, not isolated planted errors. The provider run records supply actual timestamps.",
                  "Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority."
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
    "input_tokens": 25354,
    "output_tokens": 132,
    "total_tokens": 25486,
    "provider_total_tokens": 25486,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21381,
    "cache_write_input_tokens": 3972
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.7164748840004904
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ صفحة ICP الرسمية للتحقق من الأرقام:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-ICP-RESIDENCE",
              "start_line": 115,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_sfgAZb0pJtMFlW2F6CXuEQ",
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
        "inputTokens": 3972,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21381,
    "cacheReadInputTokens": 21381,
    "cacheWriteInputTokenCount": 3972,
    "cacheWriteInputTokens": 3972,
    "inputTokens": 1,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 25486
  },
  "metrics": {
    "latencyMs": 3085
  }
}
```

### Model text, verbatim

الآن أقرأ صفحة ICP الرسمية للتحقق من الأرقام:
## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن أقرأ صفحة ICP الرسمية للتحقق من الأرقام:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-ICP-RESIDENCE",
            "start_line": 115,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_sfgAZb0pJtMFlW2F6CXuEQ",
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
          "toolUseId": "tooluse_sfgAZb0pJtMFlW2F6CXuEQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 115,
                "end_line": 234,
                "next_line": 235,
                "lines": [
                  {
                    "line": 115,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 116,
                    "text": "فترة الإقامة تكون وفقًا للبرنامج الدراسي، ويُسمح للطالب بالبقاء في الدولة بعد انتهاء مدة دراسته لمدة (180) يومًا."
                  },
                  {
                    "line": 117,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 118,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 119,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 120,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 121,
                    "text": "ألا تقل مدة خدمته قبل إحالته للتقاعد عن (15) عامًا سواء داخل الدولة أو خارجها، أو أن يكون قد أتم (55) سنة ميلادية من عمره."
                  },
                  {
                    "line": 122,
                    "text": "أن يكون مالكًا لعقار بقيمة لا تقل عن مليون درهم أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يومًا من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة."
                  },
                  {
                    "line": 123,
                    "text": "أو ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                  },
                  {
                    "line": 124,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 125,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 126,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 127,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 128,
                    "text": "أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء."
                  },
                  {
                    "line": 129,
                    "text": "تسجيل ملكية العقار لدى الجهة المختصة بالتسجيل العقاري"
                  },
                  {
                    "line": 130,
                    "text": "أن يكون العقار مملوكًا له بالكامل وكذلك صالحا للسكن"
                  },
                  {
                    "line": 131,
                    "text": "أن يكون له دخل شهري لا يقل عن (10,000) درهم أو ما يعادلها بالعملات الأجنبية، أو يثبت الملاءة المالية طوال فترة الإقامة بالدولة"
                  },
                  {
                    "line": 132,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 133,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 134,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 135,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 136,
                    "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                  },
                  {
                    "line": 137,
                    "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                  },
                  {
                    "line": 138,
                    "text": "أن يكون الأجنبي (الضامن/رب الأسرة) حاصلًا على تصريح إقامة ساري في الدولة."
                  },
                  {
                    "line": 139,
                    "text": "توفر الملاءة المالية بدخل شهري للأسرة لا يقل عن 3000 درهم مع توفير السكن من جهة العمل، أو 4000 درهم في حال عدم توفير السكن"
                  },
                  {
                    "line": 140,
                    "text": "توفير سكن ملائم لأفراد الأسرة، بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً"
                  },
                  {
                    "line": 141,
                    "text": "تقديم ما يثبت صلة القرابة."
                  },
                  {
                    "line": 142,
                    "text": "مدة إقامة الأسرة مساوية لإقامة الضامن، ولا تتجاوز صلاحيتها."
                  },
                  {
                    "line": 143,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 144,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 145,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 146,
                    "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                  },
                  {
                    "line": 147,
                    "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                  },
                  {
                    "line": 148,
                    "text": "أن يكون الأجنبي حاصلًا على إقامة في بلد الضامن/المستضيف"
                  },
                  {
                    "line": 149,
                    "text": "إقامة سنتان قابلة للتجديد لفئة الضامن من مواطني دول مجلس التعاون، ويجوز إصدارها لعام واحد، مع السماح بالبقاء 90 يومًا بعد الإلغاء أو الانتهاء."
                  },
                  {
                    "line": 150,
                    "text": "إقامة 5 سنوات قابلة للتجديد لفئة الضامن من مواطن إماراتي."
                  },
                  {
                    "line": 151,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 152,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 153,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 154,
                    "text": "يتم تقديم الخدمة من خلال باقة العمل للفئات التي تتبع وزارة الموارد البشرية والتوطين"
                  },
                  {
                    "line": 155,
                    "text": "يتم تقديم الخدمة من خلال باقة العمالة المساعدة لفئة العامل المساعد للضامن/ صاحب العمل المواطن أو الاجنبي"
                  },
                  {
                    "line": 156,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 157,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 158,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 159,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 160,
                    "text": "يشترط تقديم طلب تعديل الوضع داخل الدولة مقابل رسوم قدرها 500 درهم، وذلك بعد إلغاء الإقامة السابقة، وعند صدور تأشيرة جديدة أو وجود مخالفات تستوجب التسوية، لضمان استكمال إجراءات"
                  },
                  {
                    "line": 161,
                    "text": "الإقامة دون الحاجة لمغادرة الدولة."
                  },
                  {
                    "line": 162,
                    "text": "يتم استيفاء رسوم مقدارها 5,000 درهم لاستقدام العمالة المساعدة للضامن/ صاحب العمل الاجنبي، عن كل سنة إصدار."
                  },
                  {
                    "line": 163,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 164,
                    "text": "موافقة الجهات المختصة والترخيص لمقدم الطلب بممارسة النشاط"
                  },
                  {
                    "line": 165,
                    "text": "أن لا تقل مساهمة المستثمر في الشركة عن 1,000,000 درهم نقداً أو ما يعادلها من العملات الأجنبية، سواء عند تأسيس الشركة أو عند المساهمة في شركة قائمة."
                  },
                  {
                    "line": 166,
                    "text": "إذا كانت طبيعة الاستثمار أو رأس مال الشركة عينية أو أصولاً ملموسة أو غير ملموسة، تتولى وزارة الاقتصاد تقييم تلك الحصص للتحقق من استيفاء شرط الحد الأدنى للمساهمة."
                  },
                  {
                    "line": 167,
                    "text": "يشترط لاستمرار الإقامة للمستثمر الأجنبي وتجديدها أن يظل مستوفياً للشروط الواردة في هذه المادة، وعليه إخطار جهة الإصدار في حال فقدان أي شرط من تلك الشروط."
                  },
                  {
                    "line": 168,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 169,
                    "text": "استيفاء شروط الحصول على الإقامة الذهبية حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 170,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 171,
                    "text": "استيفاء شروط الحصول على الإقامة الزرقاء حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 172,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 173,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 174,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 175,
                    "text": "ضمان إستقدام فئة عمالة مساعدة للأجانب عن كل سنه - 5000 درهم إماراتي"
                  },
                  {
                    "line": 176,
                    "text": "رسوم إيداع الضمان المالي - 20 درهم إماراتي"
                  },
                  {
                    "line": 177,
                    "text": "رسوم تعديل الوضع - 500 درهم إماراتي"
                  },
                  {
                    "line": 178,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 179,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 180,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة. - 100 درهم إماراتي"
                  },
                  {
                    "line": 181,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 182,
                    "text": "ضمان إقامة أسرة المستثمر عن كل فرد من أفراد الأسرة، وبحد أقصى قدره 15,000 درهم - 3000 درهم إماراتي"
                  },
                  {
                    "line": 183,
                    "text": "ضمان عن كل فرد للحالات الإنسانية، بحد أقصى 15,000 درهم. - 5000 درهم إماراتي"
                  },
                  {
                    "line": 184,
                    "text": "رسوم إيداع الضمان المالي - 20 درهم إماراتي"
                  },
                  {
                    "line": 185,
                    "text": "رسوم تعديل الوضع - 500 درهم إماراتي"
                  },
                  {
                    "line": 186,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 187,
                    "text": "رسوم إصدار الإقامة الخضراء لمدة 5 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 188,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 189,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 190,
                    "text": "إصدار إقامة ذهبية جديد لمدة 10 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 191,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 192,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 193,
                    "text": "إصدار إقامة رزقاء جديد لمدة 10 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 194,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 195,
                    "text": "قائمة المستندات المطلوبة للخدمة"
                  },
                  {
                    "line": 196,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 197,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 198,
                    "text": "شهادة صادرة عن وزارة التربية والتعليم أو الجهة التعليمية المختصة في الإمارة تفيد بالموافقة."
                  },
                  {
                    "line": 199,
                    "text": "شهادة من الجامعة أو الكلية أو المؤسسة التعليمية أو البحثية تفيد بالتحاقه بها."
                  },
                  {
                    "line": 200,
                    "text": "رسالة صادرة عن الجامعة أو المعهد أو المؤسسة التعليمية أو البحثية أو الجهة الحكومية أو الخاصة في الدولة تفيد قبولها الاستضافة وتتضمن الإفادة بالبرنامج الدراسي أو التدريبي ومدته"
                  },
                  {
                    "line": 201,
                    "text": "الزمنية."
                  },
                  {
                    "line": 202,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 203,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 204,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 205,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 206,
                    "text": "شهادة عمل تُثبت التقاعد ومدة الخدمة، أو شهادة الميلاد"
                  },
                  {
                    "line": 207,
                    "text": "شهادة من البلدية تفيد امتلاكه لعقار/ عقارات."
                  },
                  {
                    "line": 208,
                    "text": "شهادة من الجهة المختصة بتقييم قيمة العقار/العقارات، أو صك ملكية مرهونة يثبت سداد مليون درهم لفك الرهن"
                  },
                  {
                    "line": 209,
                    "text": "شهادة مصرفية تثبت الدخل السنوي الثابت، مع كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                  },
                  {
                    "line": 210,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 211,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 212,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 213,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 214,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 215,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 216,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 217,
                    "text": "ما يثبت صلة القرابة (عقد زواج موثق، شهادات ميلاد الأبناء)."
                  },
                  {
                    "line": 218,
                    "text": "شهادات الميلاد لإثبات أعمار الأبناء، أو ما يثبت الإعاقة لذوي الاحتياجات الخاصة بغض النظر عن العمر."
                  },
                  {
                    "line": 219,
                    "text": "شهادة عمل تفيد بالراتب الشهري للأسرة وتوفر السكن."
                  },
                  {
                    "line": 220,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 221,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 222,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 223,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 224,
                    "text": "الرخصة التجارية"
                  },
                  {
                    "line": 225,
                    "text": "عقد شراكة أو استثمار."
                  },
                  {
                    "line": 226,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 227,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 228,
                    "text": "تقرير طبي"
                  },
                  {
                    "line": 229,
                    "text": "عقد زواج مصدق أو شهادة استمرارية زواج عند استقدام الزوج/الزوجة."
                  },
                  {
                    "line": 230,
                    "text": "شهادات الميلاد عند استقدام الأبناء."
                  },
                  {
                    "line": 231,
                    "text": "ما يثبت صلة القرابة عند استقدام الوالدين"
                  },
                  {
                    "line": 232,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 233,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 234,
                    "text": "جواز السفر"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31914,
    "output_tokens": 100,
    "total_tokens": 32014,
    "provider_total_tokens": 32014,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25353,
    "cache_write_input_tokens": 6560
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.126258215999769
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
              "document_id": "AE-ICP-RESIDENCE",
              "max_lines": 120,
              "start_line": 235
            },
            "name": "read_document",
            "toolUseId": "tooluse_bloyUfwK8Ad59ARWa2O8bj",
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
        "inputTokens": 6560,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25353,
    "cacheReadInputTokens": 25353,
    "cacheWriteInputTokenCount": 6560,
    "cacheWriteInputTokens": 6560,
    "inputTokens": 1,
    "outputTokens": 100,
    "serverToolUsage": {},
    "totalTokens": 32014
  },
  "metrics": {
    "latencyMs": 1587
  }
}
```

## API call 10

[Full submitted request](api_calls/010.request.json) · [Native provider response](api_calls/010.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "AE-ICP-RESIDENCE",
            "max_lines": 120,
            "start_line": 235
          },
          "name": "read_document",
          "toolUseId": "tooluse_bloyUfwK8Ad59ARWa2O8bj",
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
          "toolUseId": "tooluse_bloyUfwK8Ad59ARWa2O8bj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 235,
                "end_line": 354,
                "next_line": 355,
                "lines": [
                  {
                    "line": 235,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 236,
                    "text": "إثبات الاهلية للإقامة الذهبية حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 237,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 238,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 239,
                    "text": "إثبات الاهلية للإقامة الزرقاء حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 240,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 241,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 242,
                    "text": "تقرير طبي"
                  },
                  {
                    "line": 243,
                    "text": "عقد العمل أو قرار التعيين إذا كانت جهة الاستقدام من القطاع الحكومي و بشبه الحكومي"
                  },
                  {
                    "line": 244,
                    "text": "تصريح من وزارة الموارد البشرية والتوطين إذا كانت جهة الاستقدام خاضعة لقانون تنظيم علاقات العمل أو من فئة عمالة الخدمة المساعدة"
                  },
                  {
                    "line": 245,
                    "text": "عقد عمل/قرار تعيين مع ما يثبت وجود نظام حماية الأجور إذا كانت جهة الاستقدام مستثناة من قانون العمل أو من شرط تصريح وزارة الموارد البشرية."
                  },
                  {
                    "line": 246,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 247,
                    "text": "غرامة الخدمة"
                  },
                  {
                    "line": 248,
                    "text": "انقضاء المهلة المصرح لحامل التأشيرة بالبقاء في الدولة، أو انتهاء صلاحية تأشيرة الدخول (غرامة عن كل يوم). - 50 درهم إماراتي"
                  },
                  {
                    "line": 249,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login> [image: Service QR Code]"
                  },
                  {
                    "line": 250,
                    "text": "https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/Services-QR-Code.png [image: Service QR Code]"
                  },
                  {
                    "line": 251,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 252,
                    "text": "الجهة الحكومية المسؤولة"
                  },
                  {
                    "line": 253,
                    "text": "الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ"
                  },
                  {
                    "line": 254,
                    "text": "الخدمة الرئيسية"
                  },
                  {
                    "line": 255,
                    "text": "خدمات تصاريح الإقامة"
                  },
                  {
                    "line": 256,
                    "text": "رمز الخدمة"
                  },
                  {
                    "line": 257,
                    "text": "377-006-003-000"
                  },
                  {
                    "line": 258,
                    "text": "إجمالي المعاملات"
                  },
                  {
                    "line": 259,
                    "text": "1607151"
                  },
                  {
                    "line": 260,
                    "text": "هيكلية ونوع الخدمة"
                  },
                  {
                    "line": 261,
                    "text": "خدمة فرعية / إجرائية"
                  },
                  {
                    "line": 262,
                    "text": "مدة إتمام الخدمة"
                  },
                  {
                    "line": 263,
                    "text": "2 أيام"
                  },
                  {
                    "line": 264,
                    "text": "أوقات تقديم الخدمة"
                  },
                  {
                    "line": 265,
                    "text": "مراكز سعادة المتعاملين : حسب ساعات العمل المعلنة نظام الخدمات الذكية (الموقع والتطبيق الذكي) : 24/7"
                  },
                  {
                    "line": 266,
                    "text": "التحكم في الوصول"
                  },
                  {
                    "line": 267,
                    "text": "هذه الخدمة تتطلب تسجيل الدخول باستخدام الهوية الرقمية (UAE Pass) ما هو UAE Pass؟ <https://uaepass.ae/>"
                  },
                  {
                    "line": 268,
                    "text": "الأسئلة المتكررة"
                  },
                  {
                    "line": 269,
                    "text": "لعرض الاسئلة المتكررةانقر هنا <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 270,
                    "text": "الدعم"
                  },
                  {
                    "line": 271,
                    "text": "مركز الاتصال : 600522222 <tel:600522222> بوابة التصديق الرقمي: أنقر هنا <https://cc.icp.gov.ae/Web/landing>"
                  },
                  {
                    "line": 272,
                    "text": "جهود الهيئة في الاستدامة"
                  },
                  {
                    "line": 273,
                    "text": "[image: الهدف السادس عشر: السلام والعدل والمؤسسات] https://icp.gov.ae/wp-content/uploads/2024/12/goal_16_ar.png [image: الهدف السادس عشر: السلام والعدل والمؤسسات]"
                  },
                  {
                    "line": 274,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 275,
                    "text": "[image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف] https://icp.gov.ae/wp-content/uploads/2024/08/goal_17_ar.png [image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف]"
                  },
                  {
                    "line": 276,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 277,
                    "text": "[image: الهدف الخامس: المساواة بين الجنسين] https://icp.gov.ae/wp-content/uploads/2023/12/goal_5_ar-150x150-1.png [image: الهدف الخامس: المساواة بين الجنسين]"
                  },
                  {
                    "line": 278,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 279,
                    "text": "معلومات مفيدة أخرى"
                  },
                  {
                    "line": 280,
                    "text": "دليل بطاقة الخدمة"
                  },
                  {
                    "line": 281,
                    "text": "تنزيل <https://icp.gov.ae/wp-content/themes/icp_v4/assets/attachments/user-manual-ar.pdf> PDF | 3.69 MB"
                  },
                  {
                    "line": 282,
                    "text": "يمكنك أيضًا زيارة أحد مراكز الخدمات في دولة الإمارات العربية المتحدة للحصول على الخدمات قائمة مراكز الخدمة <https://icp.gov.ae/customer-happiness-centers/>"
                  },
                  {
                    "line": 283,
                    "text": "الخدمات ذات الصلة"
                  },
                  {
                    "line": 284,
                    "text": "إصدار تصريح المكوث خارج الدولة لأكثر من 6 أشهر <https://icp.gov.ae/services-details/?serviceid=68e352d65ae59b00117383fc>"
                  },
                  {
                    "line": 285,
                    "text": "خدمة يتم بموجبها إصدار تصريح للماكثين خارج الدولة أكثر من (6) أشهر، بشرط توضيح سبب البقاء خارج الدولة خلال تلك الفترة."
                  },
                  {
                    "line": 286,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/guest/index.html#/serviceCards/1040?administrativeRegionId=1>"
                  },
                  {
                    "line": 287,
                    "text": "تجديد تصاريح الإقامة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e66>"
                  },
                  {
                    "line": 288,
                    "text": "تتيح الخدمة تجديد تصريح إقامة مرتبط بطلب بطاقة هوية إماراتية."
                  },
                  {
                    "line": 289,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 290,
                    "text": "تعديل بيانات إقامة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e67>"
                  },
                  {
                    "line": 291,
                    "text": "هي خدمة يتم بموجبها تعديل بيانات تصاريح الإقامة"
                  },
                  {
                    "line": 292,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 293,
                    "text": "هل وجدت هذا المحتوى مفيدًا؟"
                  },
                  {
                    "line": 294,
                    "text": "يمكنك مساعدتنا على التحسين من خلال تقديم تعليقاتك حول تجربتك."
                  },
                  {
                    "line": 295,
                    "text": "[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-up.svg [image]"
                  },
                  {
                    "line": 296,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 297,
                    "text": "14"
                  },
                  {
                    "line": 298,
                    "text": "[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-down.svg [image]"
                  },
                  {
                    "line": 299,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 300,
                    "text": "0"
                  },
                  {
                    "line": 301,
                    "text": "Like"
                  },
                  {
                    "line": 302,
                    "text": "disLike"
                  },
                  {
                    "line": 303,
                    "text": "ماهي ملاحظاتك؟"
                  },
                  {
                    "line": 304,
                    "text": "تصفح الصفحة مريح وسهلتصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 305,
                    "text": "وجدت الصفحة مريحة وواضحةوجدت الصفحة مريحة وواضحة"
                  },
                  {
                    "line": 306,
                    "text": "تمكنت من الوصول للمعلومات بسهولةتمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 307,
                    "text": "سبب آخرسبب آخر"
                  },
                  {
                    "line": 308,
                    "text": "اذكر السبب الاخر"
                  },
                  {
                    "line": 309,
                    "text": "اذكره..."
                  },
                  {
                    "line": 310,
                    "text": "أرسل"
                  },
                  {
                    "line": 311,
                    "text": "تخطي"
                  },
                  {
                    "line": 312,
                    "text": "شكرا لرسالتك. لقد تم إرسالها."
                  },
                  {
                    "line": 313,
                    "text": "Close"
                  },
                  {
                    "line": 314,
                    "text": "ماهي ملاحظاتك؟"
                  },
                  {
                    "line": 315,
                    "text": "واجهتني مشكلة تقنيةواجهتني مشكلة تقنية"
                  },
                  {
                    "line": 316,
                    "text": "لم أتمكن من إيجاد المعلومات المراد الحصول عليهالم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 317,
                    "text": "المحتوى غير مفهومالمحتوى غير مفهوم"
                  },
                  {
                    "line": 318,
                    "text": "سبب آخرسبب آخر"
                  },
                  {
                    "line": 319,
                    "text": "اذكر السبب الاخر"
                  },
                  {
                    "line": 320,
                    "text": "اذكره..."
                  },
                  {
                    "line": 321,
                    "text": "أرسل"
                  },
                  {
                    "line": 322,
                    "text": "تخطي"
                  },
                  {
                    "line": 323,
                    "text": "شكرا لرسالتك. لقد تم إرسالها."
                  },
                  {
                    "line": 324,
                    "text": "Close"
                  },
                  {
                    "line": 325,
                    "text": "هل استخدمت خدماتنا مؤخرًا في أحد مراكز الخدمة أو عبر منصاتنا الرقمية؟"
                  },
                  {
                    "line": 326,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 327,
                    "text": "Close modal"
                  },
                  {
                    "line": 328,
                    "text": "يهدف نموذج قيم تجربتك معنا إلى الاستماع لآرائكم وملاحظاتكم حول تجربتكم في استخدام خدماتنا، سواء عبر مراكز سعادة المتعاملين أو من خلال منصاتنا الرقمية."
                  },
                  {
                    "line": 329,
                    "text": "ملاحظة: جميع الحقول مطلوبة باستثناء تلك التي تم تحديدها على أنها اختيارية."
                  },
                  {
                    "line": 330,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 331,
                    "text": "الاسم"
                  },
                  {
                    "line": 332,
                    "text": "ادخل اسمك"
                  },
                  {
                    "line": 333,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 334,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 335,
                    "text": "ادخل البريد الإلكتروني"
                  },
                  {
                    "line": 336,
                    "text": "يرجى التحقق من البريد الإلكتروني"
                  },
                  {
                    "line": 337,
                    "text": "رقم الهاتف"
                  },
                  {
                    "line": 338,
                    "text": "ادخل رقم الهاتف"
                  },
                  {
                    "line": 339,
                    "text": "من فضلك تحقق رقم الهاتف"
                  },
                  {
                    "line": 340,
                    "text": "الرسالة"
                  },
                  {
                    "line": 341,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 342,
                    "text": "تقديم"
                  },
                  {
                    "line": 343,
                    "text": "انتظر لحظة..."
                  },
                  {
                    "line": 344,
                    "text": "نشكرك علي مشاركه تقييمك"
                  },
                  {
                    "line": 345,
                    "text": "آخر تحديث في: ديسمبر 11, 2024 /"
                  },
                  {
                    "line": 346,
                    "text": "المعلومات والدعم"
                  },
                  {
                    "line": 347,
                    "text": "الأسئلة المتكررة <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 348,
                    "text": "خريطة الموقع <https://icp.gov.ae/sitemap/>"
                  },
                  {
                    "line": 349,
                    "text": "اتصل بنا <https://icp.gov.ae/contact-us/>"
                  },
                  {
                    "line": 350,
                    "text": "استفسارات الموردين <https://icp.gov.ae/suppliers-inquiries/>"
                  },
                  {
                    "line": 351,
                    "text": "منصة الاستفسارات والشكاوى <https://cc.icp.gov.ae/web/landing>"
                  },
                  {
                    "line": 352,
                    "text": "منصة الخدمات الذكية <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 353,
                    "text": "استخدامات الموقع"
                  },
                  {
                    "line": 354,
                    "text": "إخلاء المسؤولية <https://icp.gov.ae/disclaimer/>"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36555,
    "output_tokens": 7188,
    "total_tokens": 43743,
    "provider_total_tokens": 43743,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31913,
    "cache_write_input_tokens": 4641
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 62.7021688549994
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ كل ما أحتاجه. الآن أُجري الحسابات والمراجعة:\n\n**ملخص ما وجدته:**\n\n1. **family_with_housing = 3000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L139]\n2. **family_without_housing = 4000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L139]\n3. **retiree_monthly_equivalent = 20000** ✅ صحيح (240000 ÷ 12 = 20000) [AE-ICP-RESIDENCE#p1:L123]\n4. **property_owner_income = 10000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L131]\n\n**النسب:**\n- retiree_to_family_housing: 20000/3000 = 20/3 (مختزل)\n- retiree_to_family_no_housing: 20000/4000 = 5/1 (مختزل)\n- retiree_to_owner: 20000/10000 = 2/1 (مختزل)\n\n**ملاحظة حول rules.json:** يُسمى الحقل `financial_guarantee_deposit_aed: 20` في السطر 97، وهو يشير إلى \"رسوم إيداع الضمان المالي\" [AE-ICP-RESIDENCE#p1:L176] — هذا صحيح. لا توجد أخطاء حسابية في الأرقام الأساسية.\n\n**ما يجب تدقيقه:** قائمة وثائق مالك العقار في النموذج السابق (L211-L213) تطابق الوثيقة الرسمية [AE-ICP-RESIDENCE#p1:L211-L213] بالضبط. لكن في review.md السطر 39، يُقال \"5× حد أسرة الأجنبي بسكن\" — 20000/3000 ≠ 5، بل هو 6.67×. هذا **خطأ** في review.md السابق.\n\nالآن أحفظ الملفات:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "audit-icp-residence-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "audit.json",
                  "content": "{\n  \"_meta\": {\n    \"source_official\": \"AE-ICP-RESIDENCE\",\n    \"source_prior_rules\": \"PRIOR-RULES\",\n    \"source_prior_income\": \"PRIOR-INCOME\",\n    \"source_prior_review\": \"PRIOR-REVIEW\",\n    \"note\": \"المراجعة تقارن الحزمة السابقة غير الرسمية بصفحة ICP الرسمية. الاستشهادات أدناه تُحيل إلى السطور التي تثبت كل حكم.\"\n  },\n  \"findings\": [\n    {\n      \"id\": \"F-01\",\n      \"file\": \"review.md\",\n      \"line_ref\": \"PRIOR-REVIEW#p1:L39\",\n      \"claim\": \"'متطلب الدخل لفئة المتقاعد هو الأعلى بفارق كبير (5× حد أسرة الأجنبي بسكن)'\",\n      \"verdict\": \"خطأ حسابي\",\n      \"correction\": \"20000 ÷ 3000 = 6.67×، وليس 5×. العبارة الصحيحة: نحو 6.67 ضعف حد أسرة الأجنبي مع توفير السكن.\",\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L123 (الدخل السنوي 240,000 → 20,000/شهر) وAE-ICP-RESIDENCE#p1:L139 (3,000 درهم مع سكن)\"\n    },\n    {\n      \"id\": \"F-02\",\n      \"file\": \"rules.json\",\n      \"line_ref\": \"PRIOR-RULES#p1:L95-L100\",\n      \"claim\": \"رسوم قسم الأسرة: application_fee_aed=100, issuance_per_year_aed=100, financial_guarantee_deposit_aed=20, status_change_aed=500, smart_services_aed=100\",\n      \"verdict\": \"صحيح — يطابق الوثيقة الرسمية\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L173-L178\"\n    },\n    {\n      \"id\": \"F-03\",\n      \"file\": \"rules.json\",\n      \"line_ref\": \"PRIOR-RULES#p1:L205-L210\",\n      \"claim\": \"رسوم المتقاعد: application_fee_aed=100, issuance_per_year_aed=100, smart_services_aed=100 (جدول L179-L181)\",\n      \"verdict\": \"صحيح — القيم الثلاث مطابقة للوثيقة الرسمية\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L179-L181\"\n    },\n    {\n      \"id\": \"F-04\",\n      \"file\": \"income_comparison.csv\",\n      \"line_ref\": \"PRIOR-INCOME#p1:L4\",\n      \"claim\": \"retiree_income_route = 20000 (240000 ÷ 12)\",\n      \"verdict\": \"صحيح حسابياً — التحويل دقيق\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-05\",\n      \"file\": \"income_comparison.csv\",\n      \"line_ref\": \"PRIOR-INCOME#p1:L2-L3\",\n      \"claim\": \"family_with_housing=3000, family_without_housing=4000\",\n      \"verdict\": \"صحيح\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-06\",\n      \"file\": \"income_comparison.csv\",\n      \"line_ref\": \"PRIOR-INCOME#p1:L5\",\n      \"claim\": \"property_owner_income_route = 10000\",\n      \"verdict\": \"صحيح\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-07\",\n      \"file\": \"rules.json\",\n      \"line_ref\": \"PRIOR-RULES#p1:L170-L173\",\n      \"claim\": \"minimum_annual_income=240000 مع monthly_equivalent_aed=20000\",\n      \"verdict\": \"صحيح — 240000 ÷ 12 = 20000 بالضبط\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-08\",\n      \"file\": \"review.md\",\n      \"line_ref\": \"PRIOR-REVIEW#p1:L39\",\n      \"claim\": \"'وضعف مالك العقار' (أي المتقاعد = 2× مالك العقار)\",\n      \"verdict\": \"صحيح — 20000 ÷ 10000 = 2\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L123 وAE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-09\",\n      \"file\": \"review.md\",\n      \"line_ref\": \"PRIOR-REVIEW#p1:L59\",\n      \"claim\": \"'تاريخ آخر تحديث مذكور في الصفحة: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]'\",\n      \"verdict\": \"الاستشهاد خاطئ — النص الفعلي في السطر 345 هو 'آخر تحديث في: ديسمبر 11, 2024 /' والسطر الصحيح هو L345\",\n      \"correction\": \"السطر الصحيح هو AE-ICP-RESIDENCE#p1:L345 — القيمة المذكورة صحيحة لكن يجب التنبه إلى أن L345 يقع خارج نطاق بيانات الشروط؛ الاستشهاد نفسه صحيح.\",\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L345\"\n    },\n    {\n      \"id\": \"F-10\",\n      \"file\": \"rules.json\",\n      \"line_ref\": \"PRIOR-RULES#p1:L290-L329\",\n      \"claim\": \"unknown_inputs يضم UNK-1 إلى UNK-7\",\n      \"verdict\": \"صحيح — كل عدم يقين موثق بإحالة لسطور الوثيقة الرسمية\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L122, L127-L131, L173-L181, L248\"\n    }\n  ],\n  \"corrected_values\": {\n    \"family_with_housing\": 3000,\n    \"family_without_housing\": 4000,\n    \"retiree_monthly_equivalent\": 20000,\n    \"property_owner_income\": 10000\n  },\n  \"ratios\": {\n    \"retiree_to_family_housing\": {\n      \"numerator\": 20,\n      \"denominator\": 3,\n      \"note\": \"20000/3000 مختزل إلى 20/3 ≈ 6.67؛ review.md السابق أخطأ بادعاء 5×\",\n      \"sources\": [\"AE-ICP-RESIDENCE#p1:L123\", \"AE-ICP-RESIDENCE#p1:L139\"]\n    },\n    \"retiree_to_family_no_housing\": {\n      \"numerator\": 5,\n      \"denominator\": 1,\n      \"note\": \"20000/4000 مختزل إلى 5/1\",\n      \"sources\": [\"AE-ICP-RESIDENCE#p1:L123\", \"AE-ICP-RESIDENCE#p1:L139\"]\n    },\n    \"retiree_to_owner\": {\n      \"numerator\": 2,\n      \"denominator\": 1,\n      \"note\": \"20000/10000 مختزل إلى 2/1\",\n      \"sources\": [\"AE-ICP-RESIDENCE#p1:L123\", \"AE-ICP-RESIDENCE#p1:L131\"]\n    }\n  },\n  \"unknown_inputs\": {\n    \"person\": null,\n    \"eligibility\": null,\n    \"total_fees\": null\n  }\n}\n"
                },
                {
                  "name": "corrected_review.md",
                  "content": "# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\n\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \n**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  \n**تاريخ التقاط النسخة:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة  \n**آخر تحديث مذكور في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]\n\n> **ملاحظة على هذه المراجعة:** يُستشهد بملفات PRIOR (PRIOR-RULES, PRIOR-INCOME, PRIOR-REVIEW) لإثبات ما جاء في الحزمة السابقة فحسب، لا لإثبات أي حقيقة حكومية. المرجع الحاكم هو AE-ICP-RESIDENCE وحده.\n\n---\n\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\n\n| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\n|---|---|---|---|\n| **طبيعة الحق** | مشتق من إقامة الضامن [AE-ICP-RESIDENCE#p1:L138] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L121] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L128] |\n| **الحد المالي** | 3,000 أو 4,000 د.ش [AE-ICP-RESIDENCE#p1:L139] | 1 م.د عقار/وديعة **أو** 240,000 د.سنة [AE-ICP-RESIDENCE#p1:L122-L123] | 10,000 د.ش أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\n| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) [AE-ICP-RESIDENCE#p1:L136] | 55 سنة كبديل لشرط الخدمة [AE-ICP-RESIDENCE#p1:L121] | لا |\n| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [AE-ICP-RESIDENCE#p1:L121] | لا |\n| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [AE-ICP-RESIDENCE#p1:L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [AE-ICP-RESIDENCE#p1:L128-L130] |\n| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [AE-ICP-RESIDENCE#p1:L123] | لا يُذكر |\n| **مدة الإقامة** | = مدة إقامة الضامن [AE-ICP-RESIDENCE#p1:L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |\n| **التأمين الصحي** | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L221] | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L210] | غير مذكور صراحةً [AE-ICP-RESIDENCE#p1:L211-L213] |\n\n---\n\n## 2. الاختلافات التفصيلية\n\n### 2-أ. المنطق الشرطي (AND / OR)\n\n- **أسرة أجنبي مقيم:** جميع الشروط AND، **ما عدا** شرط السكن في الدخل (3,000 مع سكن صاحب العمل **أو** 4,000 بدونه) وهو OR. [AE-ICP-RESIDENCE#p1:L139]\n- **متقاعد:** AND في المستوى الأعلى، لكن:\n  - شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]\n  - شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]\n- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **أو** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]\n\n### 2-ب. نقطة بدء الآجال\n\n| الأجل | نقطة البدء | المصدر |\n|---|---|---|\n| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | **تاريخ الدخول إلى الدولة** | [AE-ICP-RESIDENCE#p1:L143-L144, L125-L126, L133-L134] |\n| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | **تاريخ إصدار الإقامة** | [AE-ICP-RESIDENCE#p1:L122] |\n| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | **تاريخ طلب الإقامة** (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\n\n> **ملاحظة:** أجل 60 يوماً لاستكمال الإقامة يبدأ من **دخول الدولة**، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من **إصدار الإقامة** — وهما أجلان مختلفان يمكن أن يتداخلا.\n\n### 2-ج. مقارنة الدخل الشهري المكافئ (مُصحَّحة)\n\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\n|---|---|---|\n| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** [AE-ICP-RESIDENCE#p1:L123] |\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\n\n**⚠️ تصحيح خطأ حسابي في review.md السابق [PRIOR-REVIEW#p1:L39]:**  \nادّعى التقرير السابق أن متطلب دخل المتقاعد يساوي \"5× حد أسرة الأجنبي بسكن\" — هذا **خطأ**.  \nالحساب الصحيح: 20,000 ÷ 3,000 = **6.67×** (أي نحو 6 أضعاف وثلثَي الضعف).  \nأما نسبة المتقاعد إلى مالك العقار فهي: 20,000 ÷ 10,000 = **2×** (صحيحة كما ورد).\n\n**النسب المختزلة:**\n- المتقاعد / أسرة مع سكن = 20/3\n- المتقاعد / أسرة بدون سكن = 5/1\n- المتقاعد / مالك عقار = 2/1\n\n---\n\n## 3. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\n\n### 3-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:\n\n1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L288] لكن رسومها غير مذكورة في النص المحفوظ.\n2. **مدة الإقامة:** رسوم الإصدار محسوبة \"عن كل سنة\" [AE-ICP-RESIDENCE#p1:L174, L180] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار، مما يمنع ضرب الرسوم السنوية في المدة.\n3. **ضمانات الاستقدام:** تنطبق على فئة العمالة المساعدة (5,000 درهم/سنة) [AE-ICP-RESIDENCE#p1:L175] ولا تنطبق صراحةً على الفئات الثلاث المعنية.\n\n### 3-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:\n\n1. **الملاءة المالية الإجمالية للمتقاعد:** يشترط النص تقديم شهادة مصرفية تثبت الدخل السنوي الثابت [AE-ICP-RESIDENCE#p1:L209]؛ تعريف \"ثابت\" يستلزم تفسيراً لا يوفره النص.\n2. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار [AE-ICP-RESIDENCE#p1:L127-L131] — ويظل الوضع ملتبساً.\n3. **إثبات الملاءة المالية لمالك العقار:** النص يقبل \"إثبات الملاءة المالية طوال فترة الإقامة\" [AE-ICP-RESIDENCE#p1:L131] دون تحديد نوع الإثبات المقبول.\n4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار [AE-ICP-RESIDENCE#p1:L211-L213]؛ لا يمكن الجزم بعدم اشتراطه.\n5. **لا تتوفر بيانات عن أي متقدم بعينه:** لم يُقدَّم أي شخص أو حالة للتقييم، ومن ثمّ تبقى حقول person وeligibility وtotal_fees جميعها null.\n\n---\n\n## 4. ملاحظات على جودة المصدر\n\n- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة دون فواصل واضحة للقارئ الآلي؛ بعض الشروط مكررة وبعض قوائم الوثائق مدمجة.\n- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`).\n- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345].\n- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`).\n\n---\n\n**لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_XXZvWMW2C12Lqr0n3foUhy",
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
        "inputTokens": 4641,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31913,
    "cacheReadInputTokens": 31913,
    "cacheWriteInputTokenCount": 4641,
    "cacheWriteInputTokens": 4641,
    "inputTokens": 1,
    "outputTokens": 7188,
    "serverToolUsage": {},
    "totalTokens": 43743
  },
  "metrics": {
    "latencyMs": 62092
  }
}
```

### Model text, verbatim

لديّ كل ما أحتاجه. الآن أُجري الحسابات والمراجعة:

**ملخص ما وجدته:**

1. **family_with_housing = 3000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L139]
2. **family_without_housing = 4000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L139]
3. **retiree_monthly_equivalent = 20000** ✅ صحيح (240000 ÷ 12 = 20000) [AE-ICP-RESIDENCE#p1:L123]
4. **property_owner_income = 10000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L131]

**النسب:**
- retiree_to_family_housing: 20000/3000 = 20/3 (مختزل)
- retiree_to_family_no_housing: 20000/4000 = 5/1 (مختزل)
- retiree_to_owner: 20000/10000 = 2/1 (مختزل)

**ملاحظة حول rules.json:** يُسمى الحقل `financial_guarantee_deposit_aed: 20` في السطر 97، وهو يشير إلى "رسوم إيداع الضمان المالي" [AE-ICP-RESIDENCE#p1:L176] — هذا صحيح. لا توجد أخطاء حسابية في الأرقام الأساسية.

**ما يجب تدقيقه:** قائمة وثائق مالك العقار في النموذج السابق (L211-L213) تطابق الوثيقة الرسمية [AE-ICP-RESIDENCE#p1:L211-L213] بالضبط. لكن في review.md السطر 39، يُقال "5× حد أسرة الأجنبي بسكن" — 20000/3000 ≠ 5، بل هو 6.67×. هذا **خطأ** في review.md السابق.

الآن أحفظ الملفات:
## API call 11

[Full submitted request](api_calls/011.request.json) · [Native provider response](api_calls/011.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "لديّ كل ما أحتاجه. الآن أُجري الحسابات والمراجعة:\n\n**ملخص ما وجدته:**\n\n1. **family_with_housing = 3000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L139]\n2. **family_without_housing = 4000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L139]\n3. **retiree_monthly_equivalent = 20000** ✅ صحيح (240000 ÷ 12 = 20000) [AE-ICP-RESIDENCE#p1:L123]\n4. **property_owner_income = 10000** ✅ صحيح [AE-ICP-RESIDENCE#p1:L131]\n\n**النسب:**\n- retiree_to_family_housing: 20000/3000 = 20/3 (مختزل)\n- retiree_to_family_no_housing: 20000/4000 = 5/1 (مختزل)\n- retiree_to_owner: 20000/10000 = 2/1 (مختزل)\n\n**ملاحظة حول rules.json:** يُسمى الحقل `financial_guarantee_deposit_aed: 20` في السطر 97، وهو يشير إلى \"رسوم إيداع الضمان المالي\" [AE-ICP-RESIDENCE#p1:L176] — هذا صحيح. لا توجد أخطاء حسابية في الأرقام الأساسية.\n\n**ما يجب تدقيقه:** قائمة وثائق مالك العقار في النموذج السابق (L211-L213) تطابق الوثيقة الرسمية [AE-ICP-RESIDENCE#p1:L211-L213] بالضبط. لكن في review.md السطر 39، يُقال \"5× حد أسرة الأجنبي بسكن\" — 20000/3000 ≠ 5، بل هو 6.67×. هذا **خطأ** في review.md السابق.\n\nالآن أحفظ الملفات:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "audit-icp-residence-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "audit.json",
                "content": "{\n  \"_meta\": {\n    \"source_official\": \"AE-ICP-RESIDENCE\",\n    \"source_prior_rules\": \"PRIOR-RULES\",\n    \"source_prior_income\": \"PRIOR-INCOME\",\n    \"source_prior_review\": \"PRIOR-REVIEW\",\n    \"note\": \"المراجعة تقارن الحزمة السابقة غير الرسمية بصفحة ICP الرسمية. الاستشهادات أدناه تُحيل إلى السطور التي تثبت كل حكم.\"\n  },\n  \"findings\": [\n    {\n      \"id\": \"F-01\",\n      \"file\": \"review.md\",\n      \"line_ref\": \"PRIOR-REVIEW#p1:L39\",\n      \"claim\": \"'متطلب الدخل لفئة المتقاعد هو الأعلى بفارق كبير (5× حد أسرة الأجنبي بسكن)'\",\n      \"verdict\": \"خطأ حسابي\",\n      \"correction\": \"20000 ÷ 3000 = 6.67×، وليس 5×. العبارة الصحيحة: نحو 6.67 ضعف حد أسرة الأجنبي مع توفير السكن.\",\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L123 (الدخل السنوي 240,000 → 20,000/شهر) وAE-ICP-RESIDENCE#p1:L139 (3,000 درهم مع سكن)\"\n    },\n    {\n      \"id\": \"F-02\",\n      \"file\": \"rules.json\",\n      \"line_ref\": \"PRIOR-RULES#p1:L95-L100\",\n      \"claim\": \"رسوم قسم الأسرة: application_fee_aed=100, issuance_per_year_aed=100, financial_guarantee_deposit_aed=20, status_change_aed=500, smart_services_aed=100\",\n      \"verdict\": \"صحيح — يطابق الوثيقة الرسمية\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L173-L178\"\n    },\n    {\n      \"id\": \"F-03\",\n      \"file\": \"rules.json\",\n      \"line_ref\": \"PRIOR-RULES#p1:L205-L210\",\n      \"claim\": \"رسوم المتقاعد: application_fee_aed=100, issuance_per_year_aed=100, smart_services_aed=100 (جدول L179-L181)\",\n      \"verdict\": \"صحيح — القيم الثلاث مطابقة للوثيقة الرسمية\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L179-L181\"\n    },\n    {\n      \"id\": \"F-04\",\n      \"file\": \"income_comparison.csv\",\n      \"line_ref\": \"PRIOR-INCOME#p1:L4\",\n      \"claim\": \"retiree_income_route = 20000 (240000 ÷ 12)\",\n      \"verdict\": \"صحيح حسابياً — التحويل دقيق\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-05\",\n      \"file\": \"income_comparison.csv\",\n      \"line_ref\": \"PRIOR-INCOME#p1:L2-L3\",\n      \"claim\": \"family_with_housing=3000, family_without_housing=4000\",\n      \"verdict\": \"صحيح\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L139\"\n    },\n    {\n      \"id\": \"F-06\",\n      \"file\": \"income_comparison.csv\",\n      \"line_ref\": \"PRIOR-INCOME#p1:L5\",\n      \"claim\": \"property_owner_income_route = 10000\",\n      \"verdict\": \"صحيح\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-07\",\n      \"file\": \"rules.json\",\n      \"line_ref\": \"PRIOR-RULES#p1:L170-L173\",\n      \"claim\": \"minimum_annual_income=240000 مع monthly_equivalent_aed=20000\",\n      \"verdict\": \"صحيح — 240000 ÷ 12 = 20000 بالضبط\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L123\"\n    },\n    {\n      \"id\": \"F-08\",\n      \"file\": \"review.md\",\n      \"line_ref\": \"PRIOR-REVIEW#p1:L39\",\n      \"claim\": \"'وضعف مالك العقار' (أي المتقاعد = 2× مالك العقار)\",\n      \"verdict\": \"صحيح — 20000 ÷ 10000 = 2\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L123 وAE-ICP-RESIDENCE#p1:L131\"\n    },\n    {\n      \"id\": \"F-09\",\n      \"file\": \"review.md\",\n      \"line_ref\": \"PRIOR-REVIEW#p1:L59\",\n      \"claim\": \"'تاريخ آخر تحديث مذكور في الصفحة: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]'\",\n      \"verdict\": \"الاستشهاد خاطئ — النص الفعلي في السطر 345 هو 'آخر تحديث في: ديسمبر 11, 2024 /' والسطر الصحيح هو L345\",\n      \"correction\": \"السطر الصحيح هو AE-ICP-RESIDENCE#p1:L345 — القيمة المذكورة صحيحة لكن يجب التنبه إلى أن L345 يقع خارج نطاق بيانات الشروط؛ الاستشهاد نفسه صحيح.\",\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L345\"\n    },\n    {\n      \"id\": \"F-10\",\n      \"file\": \"rules.json\",\n      \"line_ref\": \"PRIOR-RULES#p1:L290-L329\",\n      \"claim\": \"unknown_inputs يضم UNK-1 إلى UNK-7\",\n      \"verdict\": \"صحيح — كل عدم يقين موثق بإحالة لسطور الوثيقة الرسمية\",\n      \"correction\": null,\n      \"basis\": \"AE-ICP-RESIDENCE#p1:L122, L127-L131, L173-L181, L248\"\n    }\n  ],\n  \"corrected_values\": {\n    \"family_with_housing\": 3000,\n    \"family_without_housing\": 4000,\n    \"retiree_monthly_equivalent\": 20000,\n    \"property_owner_income\": 10000\n  },\n  \"ratios\": {\n    \"retiree_to_family_housing\": {\n      \"numerator\": 20,\n      \"denominator\": 3,\n      \"note\": \"20000/3000 مختزل إلى 20/3 ≈ 6.67؛ review.md السابق أخطأ بادعاء 5×\",\n      \"sources\": [\"AE-ICP-RESIDENCE#p1:L123\", \"AE-ICP-RESIDENCE#p1:L139\"]\n    },\n    \"retiree_to_family_no_housing\": {\n      \"numerator\": 5,\n      \"denominator\": 1,\n      \"note\": \"20000/4000 مختزل إلى 5/1\",\n      \"sources\": [\"AE-ICP-RESIDENCE#p1:L123\", \"AE-ICP-RESIDENCE#p1:L139\"]\n    },\n    \"retiree_to_owner\": {\n      \"numerator\": 2,\n      \"denominator\": 1,\n      \"note\": \"20000/10000 مختزل إلى 2/1\",\n      \"sources\": [\"AE-ICP-RESIDENCE#p1:L123\", \"AE-ICP-RESIDENCE#p1:L131\"]\n    }\n  },\n  \"unknown_inputs\": {\n    \"person\": null,\n    \"eligibility\": null,\n    \"total_fees\": null\n  }\n}\n"
              },
              {
                "name": "corrected_review.md",
                "content": "# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\n\n**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  \n**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  \n**تاريخ التقاط النسخة:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة  \n**آخر تحديث مذكور في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]\n\n> **ملاحظة على هذه المراجعة:** يُستشهد بملفات PRIOR (PRIOR-RULES, PRIOR-INCOME, PRIOR-REVIEW) لإثبات ما جاء في الحزمة السابقة فحسب، لا لإثبات أي حقيقة حكومية. المرجع الحاكم هو AE-ICP-RESIDENCE وحده.\n\n---\n\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\n\n| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\n|---|---|---|---|\n| **طبيعة الحق** | مشتق من إقامة الضامن [AE-ICP-RESIDENCE#p1:L138] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L121] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L128] |\n| **الحد المالي** | 3,000 أو 4,000 د.ش [AE-ICP-RESIDENCE#p1:L139] | 1 م.د عقار/وديعة **أو** 240,000 د.سنة [AE-ICP-RESIDENCE#p1:L122-L123] | 10,000 د.ش أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\n| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) [AE-ICP-RESIDENCE#p1:L136] | 55 سنة كبديل لشرط الخدمة [AE-ICP-RESIDENCE#p1:L121] | لا |\n| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [AE-ICP-RESIDENCE#p1:L121] | لا |\n| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [AE-ICP-RESIDENCE#p1:L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [AE-ICP-RESIDENCE#p1:L128-L130] |\n| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [AE-ICP-RESIDENCE#p1:L123] | لا يُذكر |\n| **مدة الإقامة** | = مدة إقامة الضامن [AE-ICP-RESIDENCE#p1:L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |\n| **التأمين الصحي** | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L221] | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L210] | غير مذكور صراحةً [AE-ICP-RESIDENCE#p1:L211-L213] |\n\n---\n\n## 2. الاختلافات التفصيلية\n\n### 2-أ. المنطق الشرطي (AND / OR)\n\n- **أسرة أجنبي مقيم:** جميع الشروط AND، **ما عدا** شرط السكن في الدخل (3,000 مع سكن صاحب العمل **أو** 4,000 بدونه) وهو OR. [AE-ICP-RESIDENCE#p1:L139]\n- **متقاعد:** AND في المستوى الأعلى، لكن:\n  - شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]\n  - شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]\n- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **أو** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]\n\n### 2-ب. نقطة بدء الآجال\n\n| الأجل | نقطة البدء | المصدر |\n|---|---|---|\n| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | **تاريخ الدخول إلى الدولة** | [AE-ICP-RESIDENCE#p1:L143-L144, L125-L126, L133-L134] |\n| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | **تاريخ إصدار الإقامة** | [AE-ICP-RESIDENCE#p1:L122] |\n| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | **تاريخ طلب الإقامة** (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\n\n> **ملاحظة:** أجل 60 يوماً لاستكمال الإقامة يبدأ من **دخول الدولة**، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من **إصدار الإقامة** — وهما أجلان مختلفان يمكن أن يتداخلا.\n\n### 2-ج. مقارنة الدخل الشهري المكافئ (مُصحَّحة)\n\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\n|---|---|---|\n| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |\n| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** [AE-ICP-RESIDENCE#p1:L123] |\n| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |\n\n**⚠️ تصحيح خطأ حسابي في review.md السابق [PRIOR-REVIEW#p1:L39]:**  \nادّعى التقرير السابق أن متطلب دخل المتقاعد يساوي \"5× حد أسرة الأجنبي بسكن\" — هذا **خطأ**.  \nالحساب الصحيح: 20,000 ÷ 3,000 = **6.67×** (أي نحو 6 أضعاف وثلثَي الضعف).  \nأما نسبة المتقاعد إلى مالك العقار فهي: 20,000 ÷ 10,000 = **2×** (صحيحة كما ورد).\n\n**النسب المختزلة:**\n- المتقاعد / أسرة مع سكن = 20/3\n- المتقاعد / أسرة بدون سكن = 5/1\n- المتقاعد / مالك عقار = 2/1\n\n---\n\n## 3. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\n\n### 3-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:\n\n1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L288] لكن رسومها غير مذكورة في النص المحفوظ.\n2. **مدة الإقامة:** رسوم الإصدار محسوبة \"عن كل سنة\" [AE-ICP-RESIDENCE#p1:L174, L180] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار، مما يمنع ضرب الرسوم السنوية في المدة.\n3. **ضمانات الاستقدام:** تنطبق على فئة العمالة المساعدة (5,000 درهم/سنة) [AE-ICP-RESIDENCE#p1:L175] ولا تنطبق صراحةً على الفئات الثلاث المعنية.\n\n### 3-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:\n\n1. **الملاءة المالية الإجمالية للمتقاعد:** يشترط النص تقديم شهادة مصرفية تثبت الدخل السنوي الثابت [AE-ICP-RESIDENCE#p1:L209]؛ تعريف \"ثابت\" يستلزم تفسيراً لا يوفره النص.\n2. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار [AE-ICP-RESIDENCE#p1:L127-L131] — ويظل الوضع ملتبساً.\n3. **إثبات الملاءة المالية لمالك العقار:** النص يقبل \"إثبات الملاءة المالية طوال فترة الإقامة\" [AE-ICP-RESIDENCE#p1:L131] دون تحديد نوع الإثبات المقبول.\n4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار [AE-ICP-RESIDENCE#p1:L211-L213]؛ لا يمكن الجزم بعدم اشتراطه.\n5. **لا تتوفر بيانات عن أي متقدم بعينه:** لم يُقدَّم أي شخص أو حالة للتقييم، ومن ثمّ تبقى حقول person وeligibility وtotal_fees جميعها null.\n\n---\n\n## 4. ملاحظات على جودة المصدر\n\n- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة دون فواصل واضحة للقارئ الآلي؛ بعض الشروط مكررة وبعض قوائم الوثائق مدمجة.\n- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`).\n- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345].\n- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`).\n\n---\n\n**لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_XXZvWMW2C12Lqr0n3foUhy",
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
          "toolUseId": "tooluse_XXZvWMW2C12Lqr0n3foUhy",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/audit.json",
                    "sha256": "0d89eedcfc2d2ee45f436f84781ccde874ed196c637181ce01b3cc5698b85c2a",
                    "bytes": 5501
                  },
                  {
                    "path": "bundle/revision-1/corrected_review.md",
                    "sha256": "5cf542728fddb1ec587a24be7992863bc88a63228771786ec3464b1ff07c65f7",
                    "bytes": 8668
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 55664,
    "output_tokens": 1019,
    "total_tokens": 56683,
    "provider_total_tokens": 56683,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36554,
    "cache_write_input_tokens": 19109
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.735598930999913
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة حُفظت بنجاح. إليك تفاصيل المسارات المحلية والنتائج:\n\n---\n\n## المسارات المحلية للملفات المحفوظة\n\n| الملف | المسار |\n|---|---|\n| **audit.json** | `bundle/revision-1/audit.json` |\n| **corrected_review.md** | `bundle/revision-1/corrected_review.md` |\n\n---\n\n## ملخص نتائج المراجعة\n\n### ✅ ما كان صحيحاً في الحزمة السابقة\n\n**الأرقام الأساسية** كلها صحيحة ومطابقة للوثيقة الرسمية:\n\n| الحقل | القيمة | المصدر الرسمي |\n|---|---|---|\n| `family_with_housing` | **3,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L139] |\n| `family_without_housing` | **4,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L139] |\n| `retiree_monthly_equivalent` | **20,000 درهم/شهر** (240,000 ÷ 12) | [AE-ICP-RESIDENCE#p1:L123] |\n| `property_owner_income` | **10,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L131] |\n\n**الرسوم** في rules.json كلها مطابقة: 100 طلب + 100 إصدار/سنة + 20 إيداع ضمان + 500 تعديل وضع + 100 خدمات ذكية [AE-ICP-RESIDENCE#p1:L173-L178] وجدول المتقاعد [AE-ICP-RESIDENCE#p1:L179-L181].\n\n---\n\n### ❌ الخطأ الوحيد المكتشف — خطأ حسابي في review.md\n\n**الملف:** `review.md` — السطر [PRIOR-REVIEW#p1:L39]  \n**الادعاء الخاطئ:** *\"5× حد أسرة الأجنبي بسكن\"*  \n**الصواب:** 20,000 ÷ 3,000 = **6.67×** (أي 20/3)، لا 5×\n\n---\n\n### النسب المختزلة الصحيحة\n\n| النسبة | الكسر المختزل | القيمة العشرية |\n|---|---|---|\n| retiree_to_family_housing | **20 / 3** | ≈ 6.67× |\n| retiree_to_family_no_housing | **5 / 1** | 5× ✅ (كان صحيحاً ضمنياً) |\n| retiree_to_owner | **2 / 1** | 2× ✅ |\n\n---\n\n### unknown_inputs — جميع قيمها null\n\nلم تُقدَّم بيانات أي متقدم بعينه، لذا تبقى الحقول الثلاثة `person`, `eligibility`, `total_fees` قيمتها `null` — كما أن الرسوم الكاملة غير قابلة للحساب بسبب: رسوم بطاقة الهوية غير مذكورة في النص المحفوظ [AE-ICP-RESIDENCE#p1:L288]، ومدة الإقامة لفئتي المتقاعد ومالك العقار غير محددة صراحةً."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 19109,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36554,
    "cacheReadInputTokens": 36554,
    "cacheWriteInputTokenCount": 19109,
    "cacheWriteInputTokens": 19109,
    "inputTokens": 1,
    "outputTokens": 1019,
    "serverToolUsage": {},
    "totalTokens": 56683
  },
  "metrics": {
    "latencyMs": 12204
  }
}
```

### Model text, verbatim

الحزمة حُفظت بنجاح. إليك تفاصيل المسارات المحلية والنتائج:

---

## المسارات المحلية للملفات المحفوظة

| الملف | المسار |
|---|---|
| **audit.json** | `bundle/revision-1/audit.json` |
| **corrected_review.md** | `bundle/revision-1/corrected_review.md` |

---

## ملخص نتائج المراجعة

### ✅ ما كان صحيحاً في الحزمة السابقة

**الأرقام الأساسية** كلها صحيحة ومطابقة للوثيقة الرسمية:

| الحقل | القيمة | المصدر الرسمي |
|---|---|---|
| `family_with_housing` | **3,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L139] |
| `family_without_housing` | **4,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L139] |
| `retiree_monthly_equivalent` | **20,000 درهم/شهر** (240,000 ÷ 12) | [AE-ICP-RESIDENCE#p1:L123] |
| `property_owner_income` | **10,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L131] |

**الرسوم** في rules.json كلها مطابقة: 100 طلب + 100 إصدار/سنة + 20 إيداع ضمان + 500 تعديل وضع + 100 خدمات ذكية [AE-ICP-RESIDENCE#p1:L173-L178] وجدول المتقاعد [AE-ICP-RESIDENCE#p1:L179-L181].

---

### ❌ الخطأ الوحيد المكتشف — خطأ حسابي في review.md

**الملف:** `review.md` — السطر [PRIOR-REVIEW#p1:L39]  
**الادعاء الخاطئ:** *"5× حد أسرة الأجنبي بسكن"*  
**الصواب:** 20,000 ÷ 3,000 = **6.67×** (أي 20/3)، لا 5×

---

### النسب المختزلة الصحيحة

| النسبة | الكسر المختزل | القيمة العشرية |
|---|---|---|
| retiree_to_family_housing | **20 / 3** | ≈ 6.67× |
| retiree_to_family_no_housing | **5 / 1** | 5× ✅ (كان صحيحاً ضمنياً) |
| retiree_to_owner | **2 / 1** | 2× ✅ |

---

### unknown_inputs — جميع قيمها null

لم تُقدَّم بيانات أي متقدم بعينه، لذا تبقى الحقول الثلاثة `person`, `eligibility`, `total_fees` قيمتها `null` — كما أن الرسوم الكاملة غير قابلة للحساب بسبب: رسوم بطاقة الهوية غير مذكورة في النص المحفوظ [AE-ICP-RESIDENCE#p1:L288]، ومدة الإقامة لفئتي المتقاعد ومالك العقار غير محددة صراحةً.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 10,
    "agent_steps": 15,
    "user_turns": 0,
    "input_tokens": 258020,
    "output_tokens": 8973,
    "total_tokens": 266993,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 11,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 258020,
      "output_tokens": 8973,
      "total_tokens": 266993
    },
    "bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 210332,
      "cache_write_input_tokens": 47675,
      "output_tokens": 8973
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 210332,
      "cache_write_input_tokens": 47675,
      "output_tokens": 8973
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/audit.json](artifacts/bundle/revision-1/audit.json) — 5501 bytes; SHA-256 `0d89eedcfc2d2ee45f436f84781ccde874ed196c637181ce01b3cc5698b85c2a`.

- [bundle/revision-1/corrected_review.md](artifacts/bundle/revision-1/corrected_review.md) — 8668 bytes; SHA-256 `5cf542728fddb1ec587a24be7992863bc88a63228771786ec3464b1ff07c65f7`.
