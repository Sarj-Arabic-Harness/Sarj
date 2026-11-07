# Exact Bedrock Converse walkthrough — GOV-TA-JO-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-007-ar",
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
    "conditions_sha256": "3eb00b145ca5feb9d9a3a34441cca4f6210517140aec6bdf80ac5c3235774a61",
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
        "text": "قارن إعداد ملف شهادة الجنسية الأردنية العامة وملف تجنس زوجة الأردني وفق البطاقتين. لا تخلط مدد الإقامة ومدد الزواج، وافصل تقديم الملف عن الموافقة السابقة وخطوات تسلم الشهادة. احفظ result.json بمفاتيح general,wives,route_documents,approval_dependencies,unknown_inputs. general يحتوي article4_residence_years,article12_residence_years,application_fee_jod,stamp_fils,arab_expatriate_certificate_jod,foreign_certificate_jod,late_registration_penalty_jod أعداداً. wives يحتوي arab_marriage_years,nonarab_marriage_years,fee_jod,service_minutes أعداداً وremarriage_resets_clock قيمة منطقية تبين احتساب المدة من الزواج الجديد إذا سبق طلاق الزوجين. route_documents خريطة قائمة وثائق لكل مسار وapproval_dependencies قائمة. unknown_inputs يحتوي nationality,marriage_date,remarriage_date,minister_approval,eligible_now بقيم null. اكتب review.md يبين شروط استمرار الرابطة ونطاق الزمن المنشور والرسوم المشروطة والوثائق الخاصة بكل مسار. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8623,
    "output_tokens": 28,
    "total_tokens": 8651,
    "provider_total_tokens": 8651,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 632
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6944098059998396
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
            "toolUseId": "tooluse_tskEv8mob53dVg98JHasFU",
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
        "inputTokens": 632,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 632,
    "cacheWriteInputTokens": 632,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8651
  },
  "metrics": {
    "latencyMs": 1003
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
          "toolUseId": "tooluse_tskEv8mob53dVg98JHasFU",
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
          "toolUseId": "tooluse_tskEv8mob53dVg98JHasFU",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-CSPD-NATIONALITY",
                    "title": "الحصول على شهادة الجنسية الأردنية",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:50:45.355345+00:00",
                    "sha256": "0bc6e1d8b48b8a7a6a856f929b86e9eced50269aeebd5a5b58b5a6ec38f182de",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      195
                    ]
                  },
                  {
                    "document_id": "JO-CSPD-WIVES",
                    "title": "تجنس الزوجات",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:50:45.355702+00:00",
                    "sha256": "0afb00cd5973a034c3408fb71f16bf162a6f6d96637dfc030118790b29409347",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      189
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
    "input_tokens": 9135,
    "output_tokens": 74,
    "total_tokens": 9209,
    "provider_total_tokens": 9209,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8620,
    "cache_write_input_tokens": 514
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8248037500002283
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
              "document_id": "JO-CSPD-NATIONALITY",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Fgpn079MlpQjEQErzZzmzP",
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
        "inputTokens": 514,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8620,
    "cacheReadInputTokens": 8620,
    "cacheWriteInputTokenCount": 514,
    "cacheWriteInputTokens": 514,
    "inputTokens": 1,
    "outputTokens": 74,
    "serverToolUsage": {},
    "totalTokens": 9209
  },
  "metrics": {
    "latencyMs": 1135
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
            "document_id": "JO-CSPD-NATIONALITY",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Fgpn079MlpQjEQErzZzmzP",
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
          "toolUseId": "tooluse_Fgpn079MlpQjEQErzZzmzP",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-NATIONALITY",
                  "title": "الحصول على شهادة الجنسية الأردنية",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:50:45.355345+00:00",
                  "sha256": "0bc6e1d8b48b8a7a6a856f929b86e9eced50269aeebd5a5b58b5a6ec38f182de",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    195
                  ]
                },
                "page": 1,
                "total_lines": 195,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 2,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"
                  },
                  {
                    "line": 4,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 5,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 6,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 7,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 8,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 9,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 10,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 11,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 12,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 13,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 14,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 15,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 16,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 17,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 18,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"
                  },
                  {
                    "line": 19,
                    "text": "كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"
                  },
                  {
                    "line": 20,
                    "text": "الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"
                  },
                  {
                    "line": 21,
                    "text": "المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"
                  },
                  {
                    "line": 22,
                    "text": "الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 23,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 24,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 25,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 26,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 27,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 28,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"
                  },
                  {
                    "line": 29,
                    "text": "الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"
                  },
                  {
                    "line": 30,
                    "text": "التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 31,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 32,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 33,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 34,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"
                  },
                  {
                    "line": 35,
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 37,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 38,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 39,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"
                  },
                  {
                    "line": 40,
                    "text": "خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"
                  },
                  {
                    "line": 41,
                    "text": "الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"
                  },
                  {
                    "line": 42,
                    "text": "دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"
                  },
                  {
                    "line": 43,
                    "text": "ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"
                  },
                  {
                    "line": 44,
                    "text": "الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 45,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 46,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"
                  },
                  {
                    "line": 47,
                    "text": "البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"
                  },
                  {
                    "line": 48,
                    "text": "البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 49,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 50,
                    "text": "Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"
                  },
                  {
                    "line": 51,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 52,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 53,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 54,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 55,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 56,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 57,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 58,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"
                  },
                  {
                    "line": 59,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"
                  },
                  {
                    "line": 60,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 61,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 62,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 63,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 64,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 65,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 66,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 67,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 68,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"
                  },
                  {
                    "line": 69,
                    "text": "الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 71,
                    "text": "|"
                  },
                  {
                    "line": 72,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 73,
                    "text": "|"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 75,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 76,
                    "text": "|"
                  },
                  {
                    "line": 77,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 78,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 79,
                    "text": "|"
                  },
                  {
                    "line": 80,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 81,
                    "text": "|"
                  },
                  {
                    "line": 82,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 83,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 84,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"
                  },
                  {
                    "line": 85,
                    "text": "قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 86,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 87,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 88,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 89,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"
                  },
                  {
                    "line": 90,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"
                  },
                  {
                    "line": 91,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 92,
                    "text": "|"
                  },
                  {
                    "line": 93,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 94,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 95,
                    "text": "|"
                  },
                  {
                    "line": 96,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 97,
                    "text": "|"
                  },
                  {
                    "line": 98,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"
                  },
                  {
                    "line": 99,
                    "text": "دليل الخدمات"
                  },
                  {
                    "line": 100,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"
                  },
                  {
                    "line": 101,
                    "text": "الخدمات"
                  },
                  {
                    "line": 102,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "الحصول على شهادة الجنسية الاردنية"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">الحصول على شهادة الجنسية الأردنية</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>الأجانب الذين يرغبون بالحصول على الجنسية الاردنية وتنطبق عليهم شروطها</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td>أماكن تقديم الخدمة</td><td>مركز الدائرة الرئيسي / الادارة القانونية / مكتب الجنسية</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة إلى الدائرة لتقديم طلب تجنس مرفقا به الوثائق ليتم تنسيب المادة القانونية التي تنطبق عليه (المادة 4 تجنس العربي) (المادة 5"
                  },
                  {
                    "line": 110,
                    "text": "تجنس المغترب) (المادة 12 التجنس للأجنبي)</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td rowspan=\"9\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. موافقة معالي وزيرالداخلية على السير بمعامله التجنس.</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>2. شهادة عدم محكوميه.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>3. شهادة خلو من الأمراض.</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. استدعاء من نسختين يتضمن تخليه عن جنسيته الأصلية للمادتين (4) العربي ) و(5 المغترب) و(12 اجنبي)</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td>6. صورة شخصية.</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>7. إثبات تسلسل الإقامة (المادة 4/ إقامة 15 سنة ,المادة 12 إقامة 4 سنوات).</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>8. صورة عن جواز السفر الذي يحمله طالب التجنس.</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>9. شهادة ميلاد لأولاده لمن هم دون الثامنة عشرة من العمر.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>9. استدعاء من نسختين يتضمن تخليه عن جنسيته الأصلية.</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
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
    "input_tokens": 15589,
    "output_tokens": 93,
    "total_tokens": 15682,
    "provider_total_tokens": 15682,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9134,
    "cache_write_input_tokens": 6454
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.146095080000123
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
              "document_id": "JO-CSPD-NATIONALITY",
              "start_line": 121,
              "max_lines": 75
            },
            "name": "read_document",
            "toolUseId": "tooluse_Kwon3dn0JQD4CzOSbnfSiV",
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
        "inputTokens": 6454,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9134,
    "cacheReadInputTokens": 9134,
    "cacheWriteInputTokenCount": 6454,
    "cacheWriteInputTokens": 6454,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 15682
  },
  "metrics": {
    "latencyMs": 1421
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
            "document_id": "JO-CSPD-NATIONALITY",
            "start_line": 121,
            "max_lines": 75
          },
          "name": "read_document",
          "toolUseId": "tooluse_Kwon3dn0JQD4CzOSbnfSiV",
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
          "toolUseId": "tooluse_Kwon3dn0JQD4CzOSbnfSiV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-NATIONALITY",
                  "title": "الحصول على شهادة الجنسية الأردنية",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:50:45.355345+00:00",
                  "sha256": "0bc6e1d8b48b8a7a6a856f929b86e9eced50269aeebd5a5b58b5a6ec38f182de",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    195
                  ]
                },
                "page": 1,
                "total_lines": 195,
                "start_line": 121,
                "end_line": 195,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية.</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">2. تدقيق البيانات الواردة في الوثائق المشار اليها أعلاه وتصحيح اي خطأ ان وجد من قبل موظف مكتب الجنسية واجازة الطلب .</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">3. مراجعة امين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">4. اجازة المعاملة من امين المكتب او مساعدة.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">5. تظهير الجنسية وتصحيح اي معلومات اخرى</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">6. تدقيق شهادة الجنسية بعد الطباعة.</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">7. تسلم شهادة التجنس الاردنية لمتلقي الخدمة بعد حفظ صورة.</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">8. تحويل المواطن الى مكتب الاحوال والجوازات لاصدار الوثائق الجديدة بالجنسية الاردنية</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>يوم عمل رسمي</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td rowspan=\"6\">شركاء الخدمة</td><td>وزارة الداخلية (كتاب موافقة مختوم وموقع)</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>مجلس الوزراء (كتاب موافقة على منح الجنسية)</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>وزارة العدل (كتاب عدم محكومية)</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>وزارة الصحة (كتاب خلو أمراض)</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>الاقامة والحدود (كتاب تسلسل إقامات)</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td>محاكم الصلح/قاضي الصلح (كتاب حلف اليمين موقع).</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>ملاحظات</td><td>لا يوجد</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td rowspan=\"3\">الرسوم</td><td>- 100 دينار رسوم طلب تجنيس + طوابع الواردات بقيمة 500 فلس.</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>- 3000 دينار رسوم شهادة رسوم الجنسية (للعربي والمغترب) (غرامة 50 دينار تاخير التسجيل بالسجل المدني).</td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td>- 5000 دينار رسوم شهادة التجنس للأجنبي (غرامة 50 دينار تاخير التسجيل في السجل المدني).</td></tr>"
                  },
                  {
                    "line": 140,
                    "text": "</table>"
                  },
                  {
                    "line": 141,
                    "text": "الخدمات"
                  },
                  {
                    "line": 142,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 143,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 144,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 145,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 146,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 147,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 148,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 149,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 150,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 151,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 152,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 153,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 154,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 155,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 156,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11>"
                  },
                  {
                    "line": 157,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 158,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11>"
                  },
                  {
                    "line": 159,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 160,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 161,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 162,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 163,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 164,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 165,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 166,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 167,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 168,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 169,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 170,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11>"
                  },
                  {
                    "line": 171,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 172,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11>"
                  },
                  {
                    "line": 173,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 174,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 175,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 176,
                    "text": "عدد زوار الموقع: 11948766"
                  },
                  {
                    "line": 177,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 178,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 179,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 180,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 181,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 182,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 183,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 184,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 185,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 186,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 187,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 188,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 189,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 190,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 191,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 192,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 193,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 194,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 195,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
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
    "input_tokens": 20148,
    "output_tokens": 74,
    "total_tokens": 20222,
    "provider_total_tokens": 20222,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15588,
    "cache_write_input_tokens": 4559
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.074641910000082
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
              "document_id": "JO-CSPD-WIVES",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_8TpKvS4GgMraEIeyE1Z7T9",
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
        "inputTokens": 4559,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15588,
    "cacheReadInputTokens": 15588,
    "cacheWriteInputTokenCount": 4559,
    "cacheWriteInputTokens": 4559,
    "inputTokens": 1,
    "outputTokens": 74,
    "serverToolUsage": {},
    "totalTokens": 20222
  },
  "metrics": {
    "latencyMs": 1318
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
            "document_id": "JO-CSPD-WIVES",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_8TpKvS4GgMraEIeyE1Z7T9",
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
          "toolUseId": "tooluse_8TpKvS4GgMraEIeyE1Z7T9",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-WIVES",
                  "title": "تجنس الزوجات",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:50:45.355702+00:00",
                  "sha256": "0afb00cd5973a034c3408fb71f16bf162a6f6d96637dfc030118790b29409347",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    189
                  ]
                },
                "page": 1,
                "total_lines": 189,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 2,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"
                  },
                  {
                    "line": 4,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 5,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 6,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 7,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 8,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 9,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 10,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 11,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 12,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 13,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 14,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 15,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 16,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 17,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 18,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"
                  },
                  {
                    "line": 19,
                    "text": "كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"
                  },
                  {
                    "line": 20,
                    "text": "الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"
                  },
                  {
                    "line": 21,
                    "text": "المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"
                  },
                  {
                    "line": 22,
                    "text": "الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 23,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 24,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 25,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 26,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 27,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 28,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"
                  },
                  {
                    "line": 29,
                    "text": "الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"
                  },
                  {
                    "line": 30,
                    "text": "التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 31,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 32,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 33,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 34,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"
                  },
                  {
                    "line": 35,
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 37,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 38,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 39,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"
                  },
                  {
                    "line": 40,
                    "text": "خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"
                  },
                  {
                    "line": 41,
                    "text": "الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"
                  },
                  {
                    "line": 42,
                    "text": "دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"
                  },
                  {
                    "line": 43,
                    "text": "ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"
                  },
                  {
                    "line": 44,
                    "text": "الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 45,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 46,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"
                  },
                  {
                    "line": 47,
                    "text": "البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"
                  },
                  {
                    "line": 48,
                    "text": "البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 49,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 50,
                    "text": "Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"
                  },
                  {
                    "line": 51,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 52,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 53,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 54,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 55,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 56,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 57,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 58,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"
                  },
                  {
                    "line": 59,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"
                  },
                  {
                    "line": 60,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 61,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 62,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 63,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 64,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 65,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 66,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 67,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 68,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"
                  },
                  {
                    "line": 69,
                    "text": "الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 71,
                    "text": "|"
                  },
                  {
                    "line": 72,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 73,
                    "text": "|"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 75,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 76,
                    "text": "|"
                  },
                  {
                    "line": 77,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 78,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 79,
                    "text": "|"
                  },
                  {
                    "line": 80,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 81,
                    "text": "|"
                  },
                  {
                    "line": 82,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 83,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 84,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"
                  },
                  {
                    "line": 85,
                    "text": "قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 86,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 87,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 88,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 89,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"
                  },
                  {
                    "line": 90,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"
                  },
                  {
                    "line": 91,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 92,
                    "text": "|"
                  },
                  {
                    "line": 93,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 94,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 95,
                    "text": "|"
                  },
                  {
                    "line": 96,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 97,
                    "text": "|"
                  },
                  {
                    "line": 98,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"
                  },
                  {
                    "line": 99,
                    "text": "دليل الخدمات"
                  },
                  {
                    "line": 100,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"
                  },
                  {
                    "line": 101,
                    "text": "الخدمات"
                  },
                  {
                    "line": 102,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "تجنس الزوجات"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">تجنس الزوجات</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>زوجات الاردنيون الأجنبيات ممن تنطق عليهم الشروط الواردة في المادة الثامنة من قانون الجنسية .</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مركز الدائرة الرئيسي / الادارة القانونية / مكتب الجنسية</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الاردنية والقنصليات بالخارج</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"4\">شروط تقديم الخدمة</td><td>1. ان تكون الرابطة الزوجية قائمة وقانونية.</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. مضي ثلاث سنوات من تاريخ عقد الزواج إذا كانت تحمل جنسية عربية، وخمس سنوات إذا كانت تحمل جنسية غير عربية</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. موافقة معالي وزير الداخلية ومن ضمنه الموافقات الأمنية .</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. الحضور شخصياً إلى مكتب الجنسية في مركز الدائرة او السفارات</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td rowspan=\"6\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. كتاب معالي وزير الداخلية يتضمن الموافقة على منح الجنسية (الكتروني)</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td>2. دفتر العائلة مضاف فيه الزوجة</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>3. جواز سفر الزوجة بالجنسية السابقة لإثبات الشخصية.</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>4. شهادة ميلاد الاصلية</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>5. صورتان شخصيتان للزوجة.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>6. الهوية الفلسطينية/ الإسرائيلية وبطاقات الجسور لمن يحملها.</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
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
    "input_tokens": 26556,
    "output_tokens": 93,
    "total_tokens": 26649,
    "provider_total_tokens": 26649,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20147,
    "cache_write_input_tokens": 6408
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4491714270002376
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
              "document_id": "JO-CSPD-WIVES",
              "max_lines": 69,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_8OCkS2KyfNjNma6fj6kQOG",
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
        "inputTokens": 6408,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20147,
    "cacheReadInputTokens": 20147,
    "cacheWriteInputTokenCount": 6408,
    "cacheWriteInputTokens": 6408,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 26649
  },
  "metrics": {
    "latencyMs": 1487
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
            "document_id": "JO-CSPD-WIVES",
            "max_lines": 69,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_8OCkS2KyfNjNma6fj6kQOG",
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
          "toolUseId": "tooluse_8OCkS2KyfNjNma6fj6kQOG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-WIVES",
                  "title": "تجنس الزوجات",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:50:45.355702+00:00",
                  "sha256": "0afb00cd5973a034c3408fb71f16bf162a6f6d96637dfc030118790b29409347",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    189
                  ]
                },
                "page": 1,
                "total_lines": 189,
                "start_line": 121,
                "end_line": 189,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية.</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">2. تدقيق البيانات الواردة في الوثائق المشار اليها أعلاه وتصحيح اي خطأ ان وجد من قبل موظف مكتب الجنسية واجازة الطلب .</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">3. مراجعة امين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">4. اجازة المعاملة من امين المكتب او مساعدة.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">5. تظهير الجنسية وتصحيح اي معلومات اخرى</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">6. تدقيق شهادة الجنسية بعد الطباعة.</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">7. تسلم شهادة التجنس الاردنية لمتلقي الخدمة بعد حفظ صورة.</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">8. تحويل المواطن الى مكتب الاحوال والجوازات لاصدار الوثائق الجديدة بالجنسية الاردنية</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>شركاء الخدمة</td><td>وزارة الداخلية</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>ملاحظات/موجودة ضمن الشروط</td><td>إذا وجدت واقعة طلاق سابقة بين الزوجين تحتسب المدة القانونية للحصول على الجنسية من تاريخ واقعة الزواج الجديدة ، وليس من تاريخ الزواج الاول"
                  },
                  {
                    "line": 132,
                    "text": ".</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>الرسوم</td><td>250 دينار</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "</table>"
                  },
                  {
                    "line": 135,
                    "text": "الخدمات"
                  },
                  {
                    "line": 136,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 137,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 138,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 139,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 140,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 141,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 142,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 143,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 144,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 145,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 146,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 147,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 148,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 149,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 150,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12>"
                  },
                  {
                    "line": 151,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 152,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12>"
                  },
                  {
                    "line": 153,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 154,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 155,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 156,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 157,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 158,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 159,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 160,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 161,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 162,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 163,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 164,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12>"
                  },
                  {
                    "line": 165,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 166,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12>"
                  },
                  {
                    "line": 167,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 168,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 169,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 170,
                    "text": "عدد زوار الموقع: 11948766"
                  },
                  {
                    "line": 171,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 172,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 173,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 174,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 175,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 176,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 177,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 178,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 179,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 180,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 181,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 182,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 183,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 184,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 185,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 186,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 187,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 188,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 189,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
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
    "input_tokens": 30765,
    "output_tokens": 5000,
    "total_tokens": 35765,
    "provider_total_tokens": 35765,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26555,
    "cache_write_input_tokens": 4209
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.25752590100001
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن جميع البيانات. سأحفظ الملفين معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "jo-nationality-comparison-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"general\": {\n    \"article4_residence_years\": 15,\n    \"article12_residence_years\": 4,\n    \"application_fee_jod\": 100,\n    \"stamp_fils\": 500,\n    \"arab_expatriate_certificate_jod\": 3000,\n    \"foreign_certificate_jod\": 5000,\n    \"late_registration_penalty_jod\": 50\n  },\n  \"wives\": {\n    \"arab_marriage_years\": 3,\n    \"nonarab_marriage_years\": 5,\n    \"fee_jod\": 250,\n    \"service_minutes\": 45,\n    \"remarriage_resets_clock\": true\n  },\n  \"route_documents\": {\n    \"article4_arab\": [\n      \"موافقة وزير الداخلية (كتاب مختوم وموقع)\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء بنسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"إثبات تسلسل الإقامة (15 سنة)\",\n      \"صورة جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"article5_expatriate\": [\n      \"موافقة وزير الداخلية (كتاب مختوم وموقع)\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء بنسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"صورة جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"article12_foreign\": [\n      \"موافقة وزير الداخلية (كتاب مختوم وموقع)\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء بنسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"إثبات تسلسل الإقامة (4 سنوات)\",\n      \"صورة جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"wives_article8\": [\n      \"كتاب وزير الداخلية بالموافقة على منح الجنسية (إلكتروني)\",\n      \"دفتر العائلة مضاف فيه الزوجة\",\n      \"جواز سفر الزوجة بالجنسية السابقة\",\n      \"شهادة الميلاد الأصلية\",\n      \"صورتان شخصيتان للزوجة\",\n      \"الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور (لمن يحملها)\"\n    ]\n  },\n  \"approval_dependencies\": [\n    \"موافقة معالي وزير الداخلية مسبقة لكلا المسارين — لا يبدأ إجراء تسلّم الشهادة إلا بعد استلام رسالة صدور الموافقة\",\n    \"موافقة مجلس الوزراء على منح الجنسية (مسار عام — شريك خدمة)\",\n    \"موافقة وزير الداخلية تشمل الموافقات الأمنية في مسار الزوجات\"\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"marriage_date\": null,\n    \"remarriage_date\": null,\n    \"minister_approval\": null,\n    \"eligible_now\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مقارنة مسار الجنسية العامة ومسار تجنس زوجة الأردني\n\n> **المصادر:** بطاقة خدمة «الحصول على شهادة الجنسية الأردنية» [JO-CSPD-NATIONALITY] وبطاقة خدمة «تجنس الزوجات» [JO-CSPD-WIVES]، دائرة الأحوال المدنية والجوازات.\n\n---\n\n## 1. شروط استمرار الرابطة — مسار الزوجات\n\nتشترط البطاقة صراحةً أن **تكون الرابطة الزوجية قائمة وقانونية** وقت تقديم الطلب [JO-CSPD-WIVES#p1:L110-L110]. إذا سبق أن وقع طلاق بين الزوجين ثم تجدّد الزواج، **تُحتسب المدة القانونية من تاريخ واقعة الزواج الجديدة لا من تاريخ الزواج الأول** [JO-CSPD-WIVES#p1:L131-L132]. الطلاق يُسقط المدة المتراكمة ويُعيد عداد سنوات الزواج إلى الصفر.\n\n---\n\n## 2. مدد الزواج (مسار الزوجات) — مستقلة تماماً عن مدد الإقامة\n\n| جنسية الزوجة | مدة الزواج المطلوبة |\n|---|---|\n| عربية | 3 سنوات من تاريخ عقد الزواج |\n| غير عربية | 5 سنوات من تاريخ عقد الزواج |\n\nالمستند: [JO-CSPD-WIVES#p1:L111-L111].\n\n**لا تُذكر أي اشتراطات إقامة في هذا المسار؛ المدة الزمنية الوحيدة هي مدة الزواج.**\n\n---\n\n## 3. مدد الإقامة (المسار العام) — مستقلة عن مدد الزواج\n\n| المادة القانونية | الفئة | مدة الإقامة |\n|---|---|---|\n| المادة 4 | التجنس العربي | 15 سنة |\n| المادة 12 | التجنس للأجنبي | 4 سنوات |\n| المادة 5 | المغترب | لا تُذكر مدة إقامة محددة في البطاقة |\n\nالمستند: [JO-CSPD-NATIONALITY#p1:L116-L116].\n\n---\n\n## 4. تقديم الملف — مرحلة قبل الموافقة\n\n### المسار العام\n- يحضر صاحب العلاقة **شخصياً** إلى مركز الدائرة الرئيسي / الإدارة القانونية / مكتب الجنسية.\n- يتقدم بطلب التجنس مرفقاً بالوثائق لتحديد المادة القانونية المنطبقة (م4 أو م5 أو م12) [JO-CSPD-NATIONALITY#p1:L109-L110].\n\n### مسار الزوجات\n- يمكن تقديم الطلب في **مركز الدائرة الرئيسي أو السفارات الأردنية والقنصليات بالخارج** [JO-CSPD-WIVES#p1:L108-L109].\n- يُشترط الحضور الشخصي إلى مكتب الجنسية أو السفارة [JO-CSPD-WIVES#p1:L113-L113].\n\n---\n\n## 5. الموافقة السابقة — شرط مسبق قبل تسلّم الشهادة\n\nفي **كلا المسارين**، لا تبدأ إجراءات تسلّم الشهادة إلا بعد استلام رسالة تُفيد بصدور **موافقة معالي وزير الداخلية** [JO-CSPD-NATIONALITY#p1:L121-L121]، [JO-CSPD-WIVES#p1:L121-L121].\n\n- **المسار العام:** يستلزم أيضاً موافقة **مجلس الوزراء** [JO-CSPD-NATIONALITY#p1:L131-L131].\n- **مسار الزوجات:** تشمل موافقة وزير الداخلية الموافقات الأمنية [JO-CSPD-WIVES#p1:L112-L112].\n\n---\n\n## 6. خطوات تسلّم الشهادة — مشتركة في الهيكل\n\nالخطوات متطابقة في كلا المسارين:\n\n1. مراجعة مكتب الجنسية بعد استلام رسالة الموافقة.\n2. تدقيق البيانات وتصحيح الأخطاء وإجازة الطلب.\n3. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.\n4. إجازة المعاملة من أمين المكتب أو مساعده.\n5. تظهير الجنسية وتصحيح أي معلومات أخرى.\n6. تدقيق شهادة الجنسية بعد الطباعة.\n7. تسلّم شهادة التجنس الأردنية بعد حفظ صورة.\n8. التحويل إلى مكتب الأحوال والجوازات لإصدار الوثائق الجديدة.\n\nالمستند: [JO-CSPD-NATIONALITY#p1:L121-L128]، [JO-CSPD-WIVES#p1:L121-L128].\n\n---\n\n## 7. الزمن المنشور لتقديم الخدمة\n\n| المسار | الزمن |\n|---|---|\n| المسار العام | **يوم عمل رسمي** [JO-CSPD-NATIONALITY#p1:L129-L129] |\n| مسار الزوجات | **45 دقيقة** [JO-CSPD-WIVES#p1:L129-L129] |\n\n> ⚠️ هذا الزمن يعكس مرحلة **استيفاء الملف وتسلّم الشهادة** بعد صدور الموافقة، وليس الوقت الكلي للحصول على الموافقة.\n\n---\n\n## 8. الرسوم المشروطة\n\n### المسار العام — ثلاثة عناصر [JO-CSPD-NATIONALITY#p1:L137-L139]\n\n| البند | القيمة | الملاحظة |\n|---|---|---|\n| رسوم طلب التجنيس | 100 دينار | |\n| طوابع الواردات | 500 فلس | |\n| شهادة الجنسية (عربي أو مغترب) | 3000 دينار | |\n| شهادة الجنسية (أجنبي) | 5000 دينار | |\n| غرامة تأخير التسجيل في السجل المدني | 50 ديناراً | مشروطة — تُطبق عند التأخر فقط |\n\n**ملاحظة:** الرسم المطبّق على شهادة الجنسية (3000 أو 5000 د.أ) مشروط بجنسية الطالب (عربي/مغترب مقابل أجنبي).\n\n### مسار الزوجات — عنصر واحد [JO-CSPD-WIVES#p1:L133-L133]\n\n| البند | القيمة |\n|---|---|\n| رسوم التجنس | 250 دينار |\n\nلا تُذكر رسوم إضافية أو غرامات في هذا المسار.\n\n---\n\n## 9. الوثائق الخاصة بكل مسار\n\n### المسار العام (م4/م5/م12)\nالوثائق المشتركة بين المسارات الثلاثة:\n- موافقة وزير الداخلية (كتاب مختوم وموقع)\n- شهادة عدم محكومية\n- شهادة خلو من الأمراض\n- استدعاء بنسختين — التخلي عن الجنسية الأصلية\n- صورة شخصية\n- صورة جواز السفر\n- شهادة ميلاد الأولاد دون 18 سنة\n\n**الوثيقة الحصرية لمادة 4 ومادة 12 (دون م5):**\n- إثبات تسلسل الإقامة: **15 سنة للمادة 4** و**4 سنوات للمادة 12** [JO-CSPD-NATIONALITY#p1:L116-L116].\n\n**الوثائق المذكورة في الشركاء (ليست وثائق يقدمها المتقدم بل كتبٌ من جهات خارجية):**\n- كتاب موافقة وزير الداخلية (مختوم وموقع)\n- كتاب موافقة مجلس الوزراء\n- كتاب عدم محكومية من وزارة العدل\n- كتاب خلو أمراض من وزارة الصحة\n- كتاب تسلسل إقامات من الإقامة والحدود\n- كتاب حلف اليمين من محاكم الصلح [JO-CSPD-NATIONALITY#p1:L130-L135]\n\n### مسار الزوجات (م8)\nالوثائق الحصرية غير الموجودة في المسار العام:\n- **دفتر العائلة مضاف فيه الزوجة** [JO-CSPD-WIVES#p1:L115-L115]\n- جواز سفر الزوجة بالجنسية السابقة [JO-CSPD-WIVES#p1:L116-L116]\n- شهادة الميلاد الأصلية للزوجة [JO-CSPD-WIVES#p1:L117-L117]\n- صورتان شخصيتان للزوجة [JO-CSPD-WIVES#p1:L118-L118]\n- الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور (لمن يحملها) [JO-CSPD-WIVES#p1:L119-L119]\n\nلا تشمل بطاقة الزوجات شهادة عدم محكومية ولا شهادة خلو أمراض ولا إثبات إقامة.\n\n---\n\n## 10. المدخلات غير المحددة في البطاقتين\n\n| الحقل | السبب |\n|---|---|\n| `nationality` | تحدد المسار والرسم لكن تُدخل من المتقدم |\n| `marriage_date` | نقطة البداية لاحتساب المدة في مسار الزوجات |\n| `remarriage_date` | تُغير نقطة البداية عند وجود طلاق سابق |\n| `minister_approval` | شرط مسبق لكن صدوره يعتمد على إجراء خارجي لم تُحدد مدته |\n| `eligible_now` | لا يمكن تحديده دون معرفة تواريخ الزواج والإقامة الفعلية |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Sv5GTZxXvH7rdvos5RniOS",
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
        "inputTokens": 4209,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26555,
    "cacheReadInputTokens": 26555,
    "cacheWriteInputTokenCount": 4209,
    "cacheWriteInputTokens": 4209,
    "inputTokens": 1,
    "outputTokens": 5000,
    "serverToolUsage": {},
    "totalTokens": 35765
  },
  "metrics": {
    "latencyMs": 43425
  }
}
```

### Model text, verbatim

لديّ الآن جميع البيانات. سأحفظ الملفين معاً.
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
        "text": "لديّ الآن جميع البيانات. سأحفظ الملفين معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "jo-nationality-comparison-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"general\": {\n    \"article4_residence_years\": 15,\n    \"article12_residence_years\": 4,\n    \"application_fee_jod\": 100,\n    \"stamp_fils\": 500,\n    \"arab_expatriate_certificate_jod\": 3000,\n    \"foreign_certificate_jod\": 5000,\n    \"late_registration_penalty_jod\": 50\n  },\n  \"wives\": {\n    \"arab_marriage_years\": 3,\n    \"nonarab_marriage_years\": 5,\n    \"fee_jod\": 250,\n    \"service_minutes\": 45,\n    \"remarriage_resets_clock\": true\n  },\n  \"route_documents\": {\n    \"article4_arab\": [\n      \"موافقة وزير الداخلية (كتاب مختوم وموقع)\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء بنسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"إثبات تسلسل الإقامة (15 سنة)\",\n      \"صورة جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"article5_expatriate\": [\n      \"موافقة وزير الداخلية (كتاب مختوم وموقع)\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء بنسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"صورة جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"article12_foreign\": [\n      \"موافقة وزير الداخلية (كتاب مختوم وموقع)\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء بنسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"إثبات تسلسل الإقامة (4 سنوات)\",\n      \"صورة جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"wives_article8\": [\n      \"كتاب وزير الداخلية بالموافقة على منح الجنسية (إلكتروني)\",\n      \"دفتر العائلة مضاف فيه الزوجة\",\n      \"جواز سفر الزوجة بالجنسية السابقة\",\n      \"شهادة الميلاد الأصلية\",\n      \"صورتان شخصيتان للزوجة\",\n      \"الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور (لمن يحملها)\"\n    ]\n  },\n  \"approval_dependencies\": [\n    \"موافقة معالي وزير الداخلية مسبقة لكلا المسارين — لا يبدأ إجراء تسلّم الشهادة إلا بعد استلام رسالة صدور الموافقة\",\n    \"موافقة مجلس الوزراء على منح الجنسية (مسار عام — شريك خدمة)\",\n    \"موافقة وزير الداخلية تشمل الموافقات الأمنية في مسار الزوجات\"\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"marriage_date\": null,\n    \"remarriage_date\": null,\n    \"minister_approval\": null,\n    \"eligible_now\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مقارنة مسار الجنسية العامة ومسار تجنس زوجة الأردني\n\n> **المصادر:** بطاقة خدمة «الحصول على شهادة الجنسية الأردنية» [JO-CSPD-NATIONALITY] وبطاقة خدمة «تجنس الزوجات» [JO-CSPD-WIVES]، دائرة الأحوال المدنية والجوازات.\n\n---\n\n## 1. شروط استمرار الرابطة — مسار الزوجات\n\nتشترط البطاقة صراحةً أن **تكون الرابطة الزوجية قائمة وقانونية** وقت تقديم الطلب [JO-CSPD-WIVES#p1:L110-L110]. إذا سبق أن وقع طلاق بين الزوجين ثم تجدّد الزواج، **تُحتسب المدة القانونية من تاريخ واقعة الزواج الجديدة لا من تاريخ الزواج الأول** [JO-CSPD-WIVES#p1:L131-L132]. الطلاق يُسقط المدة المتراكمة ويُعيد عداد سنوات الزواج إلى الصفر.\n\n---\n\n## 2. مدد الزواج (مسار الزوجات) — مستقلة تماماً عن مدد الإقامة\n\n| جنسية الزوجة | مدة الزواج المطلوبة |\n|---|---|\n| عربية | 3 سنوات من تاريخ عقد الزواج |\n| غير عربية | 5 سنوات من تاريخ عقد الزواج |\n\nالمستند: [JO-CSPD-WIVES#p1:L111-L111].\n\n**لا تُذكر أي اشتراطات إقامة في هذا المسار؛ المدة الزمنية الوحيدة هي مدة الزواج.**\n\n---\n\n## 3. مدد الإقامة (المسار العام) — مستقلة عن مدد الزواج\n\n| المادة القانونية | الفئة | مدة الإقامة |\n|---|---|---|\n| المادة 4 | التجنس العربي | 15 سنة |\n| المادة 12 | التجنس للأجنبي | 4 سنوات |\n| المادة 5 | المغترب | لا تُذكر مدة إقامة محددة في البطاقة |\n\nالمستند: [JO-CSPD-NATIONALITY#p1:L116-L116].\n\n---\n\n## 4. تقديم الملف — مرحلة قبل الموافقة\n\n### المسار العام\n- يحضر صاحب العلاقة **شخصياً** إلى مركز الدائرة الرئيسي / الإدارة القانونية / مكتب الجنسية.\n- يتقدم بطلب التجنس مرفقاً بالوثائق لتحديد المادة القانونية المنطبقة (م4 أو م5 أو م12) [JO-CSPD-NATIONALITY#p1:L109-L110].\n\n### مسار الزوجات\n- يمكن تقديم الطلب في **مركز الدائرة الرئيسي أو السفارات الأردنية والقنصليات بالخارج** [JO-CSPD-WIVES#p1:L108-L109].\n- يُشترط الحضور الشخصي إلى مكتب الجنسية أو السفارة [JO-CSPD-WIVES#p1:L113-L113].\n\n---\n\n## 5. الموافقة السابقة — شرط مسبق قبل تسلّم الشهادة\n\nفي **كلا المسارين**، لا تبدأ إجراءات تسلّم الشهادة إلا بعد استلام رسالة تُفيد بصدور **موافقة معالي وزير الداخلية** [JO-CSPD-NATIONALITY#p1:L121-L121]، [JO-CSPD-WIVES#p1:L121-L121].\n\n- **المسار العام:** يستلزم أيضاً موافقة **مجلس الوزراء** [JO-CSPD-NATIONALITY#p1:L131-L131].\n- **مسار الزوجات:** تشمل موافقة وزير الداخلية الموافقات الأمنية [JO-CSPD-WIVES#p1:L112-L112].\n\n---\n\n## 6. خطوات تسلّم الشهادة — مشتركة في الهيكل\n\nالخطوات متطابقة في كلا المسارين:\n\n1. مراجعة مكتب الجنسية بعد استلام رسالة الموافقة.\n2. تدقيق البيانات وتصحيح الأخطاء وإجازة الطلب.\n3. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.\n4. إجازة المعاملة من أمين المكتب أو مساعده.\n5. تظهير الجنسية وتصحيح أي معلومات أخرى.\n6. تدقيق شهادة الجنسية بعد الطباعة.\n7. تسلّم شهادة التجنس الأردنية بعد حفظ صورة.\n8. التحويل إلى مكتب الأحوال والجوازات لإصدار الوثائق الجديدة.\n\nالمستند: [JO-CSPD-NATIONALITY#p1:L121-L128]، [JO-CSPD-WIVES#p1:L121-L128].\n\n---\n\n## 7. الزمن المنشور لتقديم الخدمة\n\n| المسار | الزمن |\n|---|---|\n| المسار العام | **يوم عمل رسمي** [JO-CSPD-NATIONALITY#p1:L129-L129] |\n| مسار الزوجات | **45 دقيقة** [JO-CSPD-WIVES#p1:L129-L129] |\n\n> ⚠️ هذا الزمن يعكس مرحلة **استيفاء الملف وتسلّم الشهادة** بعد صدور الموافقة، وليس الوقت الكلي للحصول على الموافقة.\n\n---\n\n## 8. الرسوم المشروطة\n\n### المسار العام — ثلاثة عناصر [JO-CSPD-NATIONALITY#p1:L137-L139]\n\n| البند | القيمة | الملاحظة |\n|---|---|---|\n| رسوم طلب التجنيس | 100 دينار | |\n| طوابع الواردات | 500 فلس | |\n| شهادة الجنسية (عربي أو مغترب) | 3000 دينار | |\n| شهادة الجنسية (أجنبي) | 5000 دينار | |\n| غرامة تأخير التسجيل في السجل المدني | 50 ديناراً | مشروطة — تُطبق عند التأخر فقط |\n\n**ملاحظة:** الرسم المطبّق على شهادة الجنسية (3000 أو 5000 د.أ) مشروط بجنسية الطالب (عربي/مغترب مقابل أجنبي).\n\n### مسار الزوجات — عنصر واحد [JO-CSPD-WIVES#p1:L133-L133]\n\n| البند | القيمة |\n|---|---|\n| رسوم التجنس | 250 دينار |\n\nلا تُذكر رسوم إضافية أو غرامات في هذا المسار.\n\n---\n\n## 9. الوثائق الخاصة بكل مسار\n\n### المسار العام (م4/م5/م12)\nالوثائق المشتركة بين المسارات الثلاثة:\n- موافقة وزير الداخلية (كتاب مختوم وموقع)\n- شهادة عدم محكومية\n- شهادة خلو من الأمراض\n- استدعاء بنسختين — التخلي عن الجنسية الأصلية\n- صورة شخصية\n- صورة جواز السفر\n- شهادة ميلاد الأولاد دون 18 سنة\n\n**الوثيقة الحصرية لمادة 4 ومادة 12 (دون م5):**\n- إثبات تسلسل الإقامة: **15 سنة للمادة 4** و**4 سنوات للمادة 12** [JO-CSPD-NATIONALITY#p1:L116-L116].\n\n**الوثائق المذكورة في الشركاء (ليست وثائق يقدمها المتقدم بل كتبٌ من جهات خارجية):**\n- كتاب موافقة وزير الداخلية (مختوم وموقع)\n- كتاب موافقة مجلس الوزراء\n- كتاب عدم محكومية من وزارة العدل\n- كتاب خلو أمراض من وزارة الصحة\n- كتاب تسلسل إقامات من الإقامة والحدود\n- كتاب حلف اليمين من محاكم الصلح [JO-CSPD-NATIONALITY#p1:L130-L135]\n\n### مسار الزوجات (م8)\nالوثائق الحصرية غير الموجودة في المسار العام:\n- **دفتر العائلة مضاف فيه الزوجة** [JO-CSPD-WIVES#p1:L115-L115]\n- جواز سفر الزوجة بالجنسية السابقة [JO-CSPD-WIVES#p1:L116-L116]\n- شهادة الميلاد الأصلية للزوجة [JO-CSPD-WIVES#p1:L117-L117]\n- صورتان شخصيتان للزوجة [JO-CSPD-WIVES#p1:L118-L118]\n- الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور (لمن يحملها) [JO-CSPD-WIVES#p1:L119-L119]\n\nلا تشمل بطاقة الزوجات شهادة عدم محكومية ولا شهادة خلو أمراض ولا إثبات إقامة.\n\n---\n\n## 10. المدخلات غير المحددة في البطاقتين\n\n| الحقل | السبب |\n|---|---|\n| `nationality` | تحدد المسار والرسم لكن تُدخل من المتقدم |\n| `marriage_date` | نقطة البداية لاحتساب المدة في مسار الزوجات |\n| `remarriage_date` | تُغير نقطة البداية عند وجود طلاق سابق |\n| `minister_approval` | شرط مسبق لكن صدوره يعتمد على إجراء خارجي لم تُحدد مدته |\n| `eligible_now` | لا يمكن تحديده دون معرفة تواريخ الزواج والإقامة الفعلية |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Sv5GTZxXvH7rdvos5RniOS",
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
          "toolUseId": "tooluse_Sv5GTZxXvH7rdvos5RniOS",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "b7c8203ed87d1d4308e3aae742d1a4de708fa3ba5977885e9c0a24642e50fce3",
                    "bytes": 3045
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "41ad995e94b0f0fe9479a8d114221d98387d80f4b62adc0b29bf36bd55f21a59",
                    "bytes": 8484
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49493,
    "output_tokens": 2020,
    "total_tokens": 51513,
    "provider_total_tokens": 51513,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30764,
    "cache_write_input_tokens": 18728
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 22.892184738000196
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك ملخصاً شاملاً لما استُخرج من الوثيقتين، مع المسارات المحلية في النهاية.\n\n---\n\n## نتائج المقارنة\n\n---\n\n### أولاً — المسار العام (المواد 4 و5 و12)\n\n#### شروط الإقامة [JO-CSPD-NATIONALITY#p1:L116-L116]\n\n| المادة | الفئة | مدة الإقامة المطلوبة |\n|---|---|---|\n| المادة 4 | تجنس العربي | **15 سنة** |\n| المادة 12 | تجنس الأجنبي | **4 سنوات** |\n| المادة 5 | تجنس المغترب | لم تُذكر مدة إقامة محددة في البطاقة |\n\n#### تقديم الملف [JO-CSPD-NATIONALITY#p1:L109-L110]\nيحضر صاحب العلاقة **شخصياً** إلى مركز الدائرة الرئيسي / الإدارة القانونية / مكتب الجنسية، ويقدم طلب تجنس مرفقاً بالوثائق لتحديد المادة القانونية المنطبقة عليه.\n\n#### الرسوم [JO-CSPD-NATIONALITY#p1:L137-L139]\n- **100 د.أ** رسوم طلب التجنيس + **500 فلس** طوابع واردات\n- **3000 د.أ** شهادة الجنسية (للعربي والمغترب)\n- **5000 د.أ** شهادة الجنسية (للأجنبي)\n- **50 د.أ غرامة مشروطة** لتأخير التسجيل في السجل المدني (تُطبق فقط عند التأخير)\n\n---\n\n### ثانياً — مسار تجنس زوجة الأردني (المادة 8)\n\n#### شروط استمرار الرابطة الزوجية [JO-CSPD-WIVES#p1:L110-L111]\n- يُشترط أن تكون **الرابطة الزوجية قائمة وقانونية** وقت تقديم الطلب.\n- مدة الزواج: **3 سنوات** إن كانت الزوجة تحمل جنسية عربية، **5 سنوات** إن كانت تحمل جنسية غير عربية.\n- **لا توجد أي اشتراطات إقامة في هذا المسار**؛ المدة الزمنية الوحيدة هي مدة الزواج.\n\n#### أثر الطلاق السابق (إعادة العداد) [JO-CSPD-WIVES#p1:L131-L132]\n> *\"إذا وجدت واقعة طلاق سابقة بين الزوجين تُحتسب المدة القانونية للحصول على الجنسية من تاريخ واقعة الزواج الجديدة، وليس من تاريخ الزواج الأول.\"*\n\nأي إن سبق طلاقٌ بين الزوجين ثم تجدّد الزواج، **يبدأ العداد من الصفر** من تاريخ الزواج الجديد.\n\n#### تقديم الملف [JO-CSPD-WIVES#p1:L108-L109]\nيمكن التقديم في **مركز الدائرة الرئيسي أو السفارات والقنصليات الأردنية بالخارج** (ميزة حصرية لهذا المسار)، مع اشتراط **الحضور الشخصي**.\n\n#### الرسوم [JO-CSPD-WIVES#p1:L133-L133]\n**250 د.أ** فقط — لا توجد رسوم إضافية أو غرامات مذكورة في البطاقة.\n\n---\n\n### ثالثاً — الموافقة السابقة وخطوات تسلّم الشهادة (مشتركة)\n\n**الفصل بين تقديم الملف والموافقة:** وفي كلا المسارين، تقديم الملف يسبق الموافقة. **لا تبدأ إجراءات تسلّم الشهادة إلا بعد استلام رسالة بصدور موافقة وزير الداخلية** [JO-CSPD-NATIONALITY#p1:L121-L121]، [JO-CSPD-WIVES#p1:L121-L121].\n\nفي المسار العام يُضاف **موافقة مجلس الوزراء** [JO-CSPD-NATIONALITY#p1:L131-L131]، وفي مسار الزوجات تشمل موافقة الوزير **المراجعات الأمنية** [JO-CSPD-WIVES#p1:L112-L112].\n\n**خطوات تسلّم الشهادة بعد الموافقة (متطابقة في المسارين)** [JO-CSPD-NATIONALITY#p1:L121-L128]:\n1. مراجعة مكتب الجنسية بعد الموافقة ← 2. تدقيق البيانات وتصحيح الأخطاء ← 3. دفع الرسوم لأمين الصندوق ← 4. إجازة المعاملة ← 5. تظهير الجنسية ← 6. تدقيق الشهادة بعد الطباعة ← 7. تسلّم الشهادة ← 8. التحويل لمكتب الأحوال والجوازات.\n\n#### الزمن المنشور بعد الموافقة\n| المسار | الزمن |\n|---|---|\n| العام | يوم عمل رسمي [JO-CSPD-NATIONALITY#p1:L129-L129] |\n| الزوجات | 45 دقيقة [JO-CSPD-WIVES#p1:L129-L129] |\n\n---\n\n### الملفات المحفوظة\n\n| الملف | المسار المحلي |\n|---|---|\n| `result.json` | `bundle/revision-1/result.json` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n### ملاحظات حول المدخلات غير المحددة (`unknown_inputs`)\n\nالحقول الخمسة (`nationality, marriage_date, remarriage_date, minister_approval, eligible_now`) أُبقيت `null` لأن قيمها تتعلق بحالة الفرد ولا تُحددها البطاقتان؛ تحديدها يستلزم مدخلاً من المتقدم نفسه."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 18728,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30764,
    "cacheReadInputTokens": 30764,
    "cacheWriteInputTokenCount": 18728,
    "cacheWriteInputTokens": 18728,
    "inputTokens": 1,
    "outputTokens": 2020,
    "serverToolUsage": {},
    "totalTokens": 51513
  },
  "metrics": {
    "latencyMs": 21984
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك ملخصاً شاملاً لما استُخرج من الوثيقتين، مع المسارات المحلية في النهاية.

---

## نتائج المقارنة

---

### أولاً — المسار العام (المواد 4 و5 و12)

#### شروط الإقامة [JO-CSPD-NATIONALITY#p1:L116-L116]

| المادة | الفئة | مدة الإقامة المطلوبة |
|---|---|---|
| المادة 4 | تجنس العربي | **15 سنة** |
| المادة 12 | تجنس الأجنبي | **4 سنوات** |
| المادة 5 | تجنس المغترب | لم تُذكر مدة إقامة محددة في البطاقة |

#### تقديم الملف [JO-CSPD-NATIONALITY#p1:L109-L110]
يحضر صاحب العلاقة **شخصياً** إلى مركز الدائرة الرئيسي / الإدارة القانونية / مكتب الجنسية، ويقدم طلب تجنس مرفقاً بالوثائق لتحديد المادة القانونية المنطبقة عليه.

#### الرسوم [JO-CSPD-NATIONALITY#p1:L137-L139]
- **100 د.أ** رسوم طلب التجنيس + **500 فلس** طوابع واردات
- **3000 د.أ** شهادة الجنسية (للعربي والمغترب)
- **5000 د.أ** شهادة الجنسية (للأجنبي)
- **50 د.أ غرامة مشروطة** لتأخير التسجيل في السجل المدني (تُطبق فقط عند التأخير)

---

### ثانياً — مسار تجنس زوجة الأردني (المادة 8)

#### شروط استمرار الرابطة الزوجية [JO-CSPD-WIVES#p1:L110-L111]
- يُشترط أن تكون **الرابطة الزوجية قائمة وقانونية** وقت تقديم الطلب.
- مدة الزواج: **3 سنوات** إن كانت الزوجة تحمل جنسية عربية، **5 سنوات** إن كانت تحمل جنسية غير عربية.
- **لا توجد أي اشتراطات إقامة في هذا المسار**؛ المدة الزمنية الوحيدة هي مدة الزواج.

#### أثر الطلاق السابق (إعادة العداد) [JO-CSPD-WIVES#p1:L131-L132]
> *"إذا وجدت واقعة طلاق سابقة بين الزوجين تُحتسب المدة القانونية للحصول على الجنسية من تاريخ واقعة الزواج الجديدة، وليس من تاريخ الزواج الأول."*

أي إن سبق طلاقٌ بين الزوجين ثم تجدّد الزواج، **يبدأ العداد من الصفر** من تاريخ الزواج الجديد.

#### تقديم الملف [JO-CSPD-WIVES#p1:L108-L109]
يمكن التقديم في **مركز الدائرة الرئيسي أو السفارات والقنصليات الأردنية بالخارج** (ميزة حصرية لهذا المسار)، مع اشتراط **الحضور الشخصي**.

#### الرسوم [JO-CSPD-WIVES#p1:L133-L133]
**250 د.أ** فقط — لا توجد رسوم إضافية أو غرامات مذكورة في البطاقة.

---

### ثالثاً — الموافقة السابقة وخطوات تسلّم الشهادة (مشتركة)

**الفصل بين تقديم الملف والموافقة:** وفي كلا المسارين، تقديم الملف يسبق الموافقة. **لا تبدأ إجراءات تسلّم الشهادة إلا بعد استلام رسالة بصدور موافقة وزير الداخلية** [JO-CSPD-NATIONALITY#p1:L121-L121]، [JO-CSPD-WIVES#p1:L121-L121].

في المسار العام يُضاف **موافقة مجلس الوزراء** [JO-CSPD-NATIONALITY#p1:L131-L131]، وفي مسار الزوجات تشمل موافقة الوزير **المراجعات الأمنية** [JO-CSPD-WIVES#p1:L112-L112].

**خطوات تسلّم الشهادة بعد الموافقة (متطابقة في المسارين)** [JO-CSPD-NATIONALITY#p1:L121-L128]:
1. مراجعة مكتب الجنسية بعد الموافقة ← 2. تدقيق البيانات وتصحيح الأخطاء ← 3. دفع الرسوم لأمين الصندوق ← 4. إجازة المعاملة ← 5. تظهير الجنسية ← 6. تدقيق الشهادة بعد الطباعة ← 7. تسلّم الشهادة ← 8. التحويل لمكتب الأحوال والجوازات.

#### الزمن المنشور بعد الموافقة
| المسار | الزمن |
|---|---|
| العام | يوم عمل رسمي [JO-CSPD-NATIONALITY#p1:L129-L129] |
| الزوجات | 45 دقيقة [JO-CSPD-WIVES#p1:L129-L129] |

---

### الملفات المحفوظة

| الملف | المسار المحلي |
|---|---|
| `result.json` | `bundle/revision-1/result.json` |
| `review.md` | `bundle/revision-1/review.md` |

---

### ملاحظات حول المدخلات غير المحددة (`unknown_inputs`)

الحقول الخمسة (`nationality, marriage_date, remarriage_date, minister_approval, eligible_now`) أُبقيت `null` لأن قيمها تتعلق بحالة الفرد ولا تُحددها البطاقتان؛ تحديدها يستلزم مدخلاً من المتقدم نفسه.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 6,
    "agent_steps": 8,
    "user_turns": 0,
    "input_tokens": 160309,
    "output_tokens": 7382,
    "total_tokens": 167691,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 7,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 160309,
      "output_tokens": 7382,
      "total_tokens": 167691
    },
    "bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 118796,
      "cache_write_input_tokens": 41504,
      "output_tokens": 7382
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 118796,
      "cache_write_input_tokens": 41504,
      "output_tokens": 7382
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3045 bytes; SHA-256 `b7c8203ed87d1d4308e3aae742d1a4de708fa3ba5977885e9c0a24642e50fce3`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8484 bytes; SHA-256 `41ad995e94b0f0fe9479a8d114221d98387d80f4b62adc0b29bf36bd55f21a59`.
