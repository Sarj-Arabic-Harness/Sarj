# Exact Bedrock Converse walkthrough — GOV-TA-QA-003-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-003-ar",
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
    "conditions_sha256": "96fdc3c2337740233246441d40e1bf79b83253a2293142446ee76e1b956f3d59",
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
        "text": "راجع إمكانية ترتيب تسجيل عقار جديد وإصدار مخطط عقار في قطر وفق البطاقتين المتاحتين. أريد حزمة تحضير تحدد المتطلبات المشتركة والمشروطة، وأين يمكن أن تتوقف علاقة الاعتماد بين الخدمتين، وما الذي يلزم التحقق منه قبل تحديد المسار. احفظ preparation.json بالمفاتيح registration,plan,dependency_assessment,unknown_inputs,next_steps، وداخل registration العدد fee_qar، وداخل plan العدد standard_fee_qar والقيمة المنطقية exemption_established، وداخل dependency_assessment القيمة المنطقية automatic_plan_before_first_registration_supported. اشرح الاستنتاجات والرسوم وحدود زمن الإنجاز في review.md. لا يوجد ملف عقار أو بيانات مالك معطاة. داخل unknown_inputs استخدم المفاتيح title_deed,engineering_plan,heir_status,exemption_basis بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8574,
    "output_tokens": 28,
    "total_tokens": 8602,
    "provider_total_tokens": 8602,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8571
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.835025447000021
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
            "toolUseId": "tooluse_swAFdQGeGGlNBfzihgeMUO",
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
        "inputTokens": 8571,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8571,
    "cacheWriteInputTokens": 8571,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8602
  },
  "metrics": {
    "latencyMs": 1138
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
          "toolUseId": "tooluse_swAFdQGeGGlNBfzihgeMUO",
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
          "toolUseId": "tooluse_swAFdQGeGGlNBfzihgeMUO",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-MOJ-REGISTER",
                    "title": "تسجيل عقار جديد",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/تسجيل-عقار-جديد/676aba14d1b763781e70af2c",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-05T00:22:00.685993+00:00",
                    "sha256": "ab96ac36dc625751db370723a8e49ae20a42efbe139f63057734bef40c6aac3e",
                    "publication_date": "2024-12-16",
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      56
                    ]
                  },
                  {
                    "document_id": "QA-MOJ-PLAN",
                    "title": "إصدار مخطط عقار",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-مخطط-عقار/676aba14d1b763781e70af2a",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-05T00:22:00.686425+00:00",
                    "sha256": "73d9ea542e28a07aa9f9ff9a178877daef8aed066acc5cfe22fb1e3cec5aee80",
                    "publication_date": "2024-12-16",
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      55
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
    "input_tokens": 9013,
    "output_tokens": 53,
    "total_tokens": 9066,
    "provider_total_tokens": 9066,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8571,
    "cache_write_input_tokens": 441
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6400101099999915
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
              "document_id": "QA-MOJ-REGISTER"
            },
            "name": "read_document",
            "toolUseId": "tooluse_5HNxEmdoebSWVbgtRZoe3E",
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
        "inputTokens": 441,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8571,
    "cacheReadInputTokens": 8571,
    "cacheWriteInputTokenCount": 441,
    "cacheWriteInputTokens": 441,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 9066
  },
  "metrics": {
    "latencyMs": 936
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
            "document_id": "QA-MOJ-REGISTER"
          },
          "name": "read_document",
          "toolUseId": "tooluse_5HNxEmdoebSWVbgtRZoe3E",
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
          "toolUseId": "tooluse_5HNxEmdoebSWVbgtRZoe3E",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-REGISTER",
                  "title": "تسجيل عقار جديد",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/تسجيل-عقار-جديد/676aba14d1b763781e70af2c",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:22:00.685993+00:00",
                  "sha256": "ab96ac36dc625751db370723a8e49ae20a42efbe139f63057734bef40c6aac3e",
                  "publication_date": "2024-12-16",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%B9%D9%82%D8%A7%D8%B1-%D8%AC%D8%AF%D9%8A%D8%AF/676aba14d1b763781e70af2c#mainContent>"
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
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "تسجيل عقار جديد"
                  },
                  {
                    "line": 20,
                    "text": "تسجيل عقار جديد"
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
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تسجيل عقار جديد وذلك من خلال إنشاء صحيفة عقارية في السجل العقاري،"
                  },
                  {
                    "line": 26,
                    "text": "وذلك للمتعاملين من الأفراد أو الحكومة."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "1. صورة من البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "2. أصل أو صورة من المخطط الهندسي للعقار."
                  },
                  {
                    "line": 32,
                    "text": "3. شهادة العنوان الوطني."
                  },
                  {
                    "line": 33,
                    "text": "4. كتاب خطي موجّه للجنة التسجيل العقاري لتوضيح سبب عدم التقديم في المدة القانونية مع توضيح كيفية التملّك."
                  },
                  {
                    "line": 34,
                    "text": "5. صور البطائق الشخصية للورثة (في حال كان الطلب مرتبط بورثة)."
                  },
                  {
                    "line": 35,
                    "text": "6. شهادة حصر الورثة."
                  },
                  {
                    "line": 36,
                    "text": "7. كتاب الإنابة (إن وجد)."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن يكون قطري الجنسية."
                  },
                  {
                    "line": 39,
                    "text": "2. ألا يكون العقار قد سبق تسجيله."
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
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 44,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 45,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 46,
                    "text": "6 أشهر و13يوم وساعتان 25 دقيقة عمل"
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
                  "Complete 2024 service card, captured in prior research; publication is not an effective date.",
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
    "input_tokens": 11197,
    "output_tokens": 53,
    "total_tokens": 11250,
    "provider_total_tokens": 11250,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9012,
    "cache_write_input_tokens": 2184
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6874421489999918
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
              "document_id": "QA-MOJ-PLAN"
            },
            "name": "read_document",
            "toolUseId": "tooluse_SiC8AIJ7rulWW1zpSNbuOW",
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
        "inputTokens": 2184,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9012,
    "cacheReadInputTokens": 9012,
    "cacheWriteInputTokenCount": 2184,
    "cacheWriteInputTokens": 2184,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 11250
  },
  "metrics": {
    "latencyMs": 993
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
            "document_id": "QA-MOJ-PLAN"
          },
          "name": "read_document",
          "toolUseId": "tooluse_SiC8AIJ7rulWW1zpSNbuOW",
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
          "toolUseId": "tooluse_SiC8AIJ7rulWW1zpSNbuOW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-PLAN",
                  "title": "إصدار مخطط عقار",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-مخطط-عقار/676aba14d1b763781e70af2a",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:22:00.686425+00:00",
                  "sha256": "73d9ea542e28a07aa9f9ff9a178877daef8aed066acc5cfe22fb1e3cec5aee80",
                  "publication_date": "2024-12-16",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    55
                  ]
                },
                "page": 1,
                "total_lines": 55,
                "start_line": 1,
                "end_line": 55,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D9%85%D8%AE%D8%B7%D8%B7-%D8%B9%D9%82%D8%A7%D8%B1/676aba14d1b763781e70af2a#mainContent>"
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
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار مخطط عقار"
                  },
                  {
                    "line": 20,
                    "text": "إصدار مخطط عقار"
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
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار مخطط عقار، وذلك للمتعاملين من الأفراد أو الأعمال."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة ,رقمية ذاتية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. صورة من سند الملكية."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "أن تكون كافة الوثائق سارية المفعول."
                  },
                  {
                    "line": 38,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 39,
                    "text": "1. (100 ريال قطري) للمعاملة"
                  },
                  {
                    "line": 40,
                    "text": "2. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 41,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 42,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 43,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 44,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 45,
                    "text": "10 دقيقة عمل"
                  },
                  {
                    "line": 46,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 47,
                    "text": "لا"
                  },
                  {
                    "line": 48,
                    "text": "نعم"
                  },
                  {
                    "line": 49,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 50,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 51,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 52,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 53,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 54,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 55,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete 2024 service card, captured in prior research; publication is not an effective date.",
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
    "input_tokens": 13312,
    "output_tokens": 5936,
    "total_tokens": 19248,
    "provider_total_tokens": 19248,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11196,
    "cache_write_input_tokens": 2115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 52.865774938000015
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. قرأت كلا البطاقتين كاملتين. الآن أُعدّ الملفين وأحفظهما."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "qatar-real-estate-prep-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "preparation.json",
                  "content": "{\n  \"registration\": {\n    \"service_name\": \"تسجيل عقار جديد\",\n    \"provider\": \"وزارة العدل - قطر\",\n    \"fee_qar\": 0,\n    \"fee_note\": \"مجانية وفق البطاقة\",\n    \"estimated_completion\": \"6 أشهر و13 يوماً وساعتان و25 دقيقة عمل\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"eligibility\": [\n      \"أن يكون مقدّم الطلب قطري الجنسية\",\n      \"ألا يكون العقار قد سبق تسجيله\"\n    ],\n    \"required_documents\": [\n      \"صورة من البطاقة الشخصية القطرية\",\n      \"أصل أو صورة من المخطط الهندسي للعقار\",\n      \"شهادة العنوان الوطني\",\n      \"كتاب خطي موجّه للجنة التسجيل العقاري لتوضيح سبب عدم التقديم في المدة القانونية مع توضيح كيفية التملّك\",\n      \"صور البطائق الشخصية للورثة - إن كان الطلب مرتبطاً بورثة\",\n      \"شهادة حصر الورثة - إن كان الطلب مرتبطاً بورثة\",\n      \"كتاب الإنابة - إن وجد\"\n    ],\n    \"contact\": [\"الخط الساخن 137\", \"خط الاتصال الحكومي 109\"]\n  },\n  \"plan\": {\n    \"service_name\": \"إصدار مخطط عقار\",\n    \"provider\": \"وزارة العدل - قطر\",\n    \"standard_fee_qar\": 100,\n    \"exemption_established\": false,\n    \"exemption_note\": \"الإعفاء ممكن وفق قرار وزير العدل رقم 29 لسنة 2018م لكن حالات الإعفاء المحددة غير مذكورة في البطاقة؛ لم يُثبَت انطباقها بدون بيانات الحالة\",\n    \"estimated_completion\": \"10 دقائق عمل\",\n    \"channel\": \"رقمية غير مكتملة، رقمية ذاتية\",\n    \"eligibility\": [\n      \"أن تكون كافة الوثائق سارية المفعول\"\n    ],\n    \"required_documents\": [\n      \"مستند إثبات هوية: البطاقة الشخصية القطرية أو بطاقة دول مجلس التعاون الخليجي أو جواز السفر\",\n      \"قيد المنشأة أو السجل التجاري - للأعمال\",\n      \"صورة من سند الملكية\"\n    ],\n    \"contact\": [\"الخط الساخن 137\", \"خط الاتصال الحكومي 109\"]\n  },\n  \"dependency_assessment\": {\n    \"automatic_plan_before_first_registration_supported\": false,\n    \"summary\": \"توجد علاقة اعتماد أحادية الاتجاه: خدمة تسجيل العقار الجديد تشترط تقديم المخطط الهندسي للعقار ضمن وثائقها، لذا يجب الحصول على المخطط أولاً قبل إتمام التسجيل. غير أن إصدار مخطط العقار يشترط تقديم سند ملكية ساري المفعول، وهو ما يُشكّل نقطة توقف محتملة في حالة العقار غير المسجّل أصلاً: إذا لم يكن ثمة سند ملكية مسبق، لا يمكن استيفاء اشتراط المخطط عبر قناة إصدار المخطط الرسمية بصورة مباشرة. بناءً على ذلك لا يمكن التأكيد بأن المسار الآلي (المخطط قبل التسجيل الأول) مدعوم دون التحقق من وجود سند ملكية أو حيازة هندسية سابقة.\",\n    \"dependency_chain\": [\n      {\n        \"step\": 1,\n        \"service\": \"إصدار مخطط عقار\",\n        \"prerequisite\": \"سند الملكية ساري المفعول\",\n        \"blocker_if_missing\": \"لن تُقبل وثيقة إصدار المخطط دون سند ملكية\"\n      },\n      {\n        \"step\": 2,\n        \"service\": \"تسجيل عقار جديد\",\n        \"prerequisite\": \"المخطط الهندسي للعقار (أصل أو صورة)\",\n        \"blocker_if_missing\": \"وثيقة مطلوبة لاستكمال ملف التسجيل\"\n      }\n    ],\n    \"circular_risk\": \"عقار غير مسجل قط وليس له سند ملكية رسمي: كلتا الخدمتين تشترط وثيقة قد لا تتوفر في الوضع الأصلي. يستلزم ذلك تقصّي مسارات استثنائية أو لجنة التسجيل.\"\n  },\n  \"unknown_inputs\": {\n    \"title_deed\": null,\n    \"engineering_plan\": null,\n    \"heir_status\": null,\n    \"exemption_basis\": null\n  },\n  \"next_steps\": [\n    \"تحديد هل يوجد سند ملكية سارٍ للعقار (title_deed) قبل أي تقديم\",\n    \"تحديد هل يوجد مخطط هندسي حالي أو تاريخي للعقار (engineering_plan)\",\n    \"تحديد وضع الورثة (heir_status): هل الطلب مرتبط بتركة؟ لتحديد الوثائق الإضافية المطلوبة\",\n    \"تحديد أساس الإعفاء المحتمل من رسوم المخطط (exemption_basis) بالرجوع لقرار وزير العدل رقم 29 لسنة 2018م\",\n    \"التأكد من الجنسية القطرية لمقدم طلب التسجيل\",\n    \"التأكد من أن العقار لم يُسجَّل مسبقاً في السجل العقاري\",\n    \"إعداد الكتاب الخطي الموجّه للجنة التسجيل العقاري الذي يوضّح سبب التأخر وطريقة التملّك\",\n    \"التواصل مع وزارة العدل على الخط 137 أو 109 لاستيضاح مسار المخطط قبل الملكية الرسمية\"\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة تحضيرية: تسجيل عقار جديد وإصدار مخطط عقار — قطر\n\n> **المصدر:** بطاقتا خدمة وزارة العدل على بوابة شارك الحكومية القطرية، تاريخ النشر 16 ديسمبر 2024.\n\n---\n\n## 1. ملخص الخدمتين\n\n### 1.1 تسجيل عقار جديد\nتهدف الخدمة إلى إنشاء صحيفة عقارية في السجل العقاري لصالح الأفراد أو الجهات الحكومية. [QA-MOJ-REGISTER#p1:L25-L26]\n\n- **الرسوم:** مجانية تماماً. [QA-MOJ-REGISTER#p1:L41-L41]\n- **زمن الإنجاز:** 6 أشهر و13 يوماً وساعتان و25 دقيقة عمل — وهو زمن طويل يستدعي التخطيط المبكر. [QA-MOJ-REGISTER#p1:L46-L46]\n- **القناة:** رقمية غير مكتملة؛ قد تستلزم مراجعة فعلية. [QA-MOJ-REGISTER#p1:L28-L28]\n- **الاشتراطات الجوهرية:** الجنسية القطرية، وألا يكون العقار مسجلاً مسبقاً. [QA-MOJ-REGISTER#p1:L38-L39]\n\n#### الوثائق المطلوبة لتسجيل العقار\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | صورة البطاقة الشخصية القطرية | دائماً مطلوبة |\n| 2 | أصل أو صورة المخطط الهندسي للعقار | **نقطة اعتماد رئيسية** على خدمة إصدار المخطط |\n| 3 | شهادة العنوان الوطني | |\n| 4 | كتاب خطي للجنة التسجيل | يوضح سبب التأخر وطريقة التملّك |\n| 5 | صور بطائق الورثة | مشروط بحالة الإرث فقط |\n| 6 | شهادة حصر الورثة | مشروط بحالة الإرث فقط |\n| 7 | كتاب الإنابة | إن وجد |\n\n[QA-MOJ-REGISTER#p1:L30-L36]\n\n---\n\n### 1.2 إصدار مخطط عقار\nتهدف إلى إصدار مخطط عقار للأفراد والأعمال. [QA-MOJ-PLAN#p1:L25-L25]\n\n- **الرسوم:** 100 ريال قطري للمعاملة الواحدة. [QA-MOJ-PLAN#p1:L39-L39]\n- **إعفاء محتمل:** يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م — غير أن البطاقة لا تُفصّل هذه الحالات، لذا لا يمكن إثبات الإعفاء بدون بيانات الحالة الفعلية. [QA-MOJ-PLAN#p1:L40-L40]\n- **زمن الإنجاز:** 10 دقائق عمل فقط — سريع جداً مقارنةً بالتسجيل. [QA-MOJ-PLAN#p1:L45-L45]\n- **القناة:** رقمية غير مكتملة ورقمية ذاتية — خيارات أوسع. [QA-MOJ-PLAN#p1:L27-L27]\n- **الاشتراط الجوهري:** أن تكون كافة الوثائق سارية المفعول. [QA-MOJ-PLAN#p1:L37-L37]\n\n#### الوثائق المطلوبة لإصدار المخطط\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | إثبات الهوية (بطاقة قطرية / خليجية / جواز سفر) | اختر أحدها |\n| 2 | قيد المنشأة أو السجل التجاري | للأعمال فقط |\n| 3 | **صورة من سند الملكية** | **نقطة توقف محتملة** |\n\n[QA-MOJ-PLAN#p1:L29-L35]\n\n---\n\n## 2. المتطلبات المشتركة بين الخدمتين\n\n| العنصر | تسجيل عقار | إصدار مخطط |\n|--------|-----------|------------|\n| إثبات الهوية | بطاقة شخصية قطرية | بطاقة قطرية / خليجية / جواز سفر / سجل تجاري |\n| جهة الخدمة | وزارة العدل | وزارة العدل |\n| قناة الاتصال | 137 / 109 | 137 / 109 |\n| صلاحية الوثائق | ضمنياً مطلوبة | مذكورة صراحةً |\n\n---\n\n## 3. تحليل علاقة الاعتماد\n\n### 3.1 المخطط شرط مسبق للتسجيل\nبطاقة تسجيل العقار تشترط صراحةً \"أصل أو صورة من المخطط الهندسي للعقار\" [QA-MOJ-REGISTER#p1:L31-L31]، مما يجعل إصدار مخطط العقار **شرطاً مسبقاً وظيفياً** لتسجيل العقار الجديد من الناحية الوثائقية.\n\n### 3.2 نقطة التوقف: سند الملكية\nبطاقة إصدار المخطط تشترط \"صورة من سند الملكية\" [QA-MOJ-PLAN#p1:L35-L35]. في حالة عقار لم يُسجَّل قط وليس له سند ملكية رسمي مسبق، **تتشكّل حلقة دائرية محتملة**:\n\n```\n التسجيل يحتاج ← المخطط الهندسي\n المخطط يحتاج ← سند الملكية\n سند الملكية غير موجود في حالة العقار غير المسجّل\n```\n\nهذا لا يعني استحالة الإجراء، بل يعني أن المسار الاعتيادي الآلي (إصدار المخطط ثم التسجيل مباشرةً) **غير مؤكد الدعم** بناءً على البطاقتين وحدهما. قد تكون ثمة آلية استثنائية عبر لجنة التسجيل العقاري أو مسار موازٍ للتحقق منه مع وزارة العدل.\n\n### 3.3 تسلسل المسار المقترح (إذا توفّر سند ملكية)\n1. **أولاً:** تقديم طلب إصدار مخطط العقار (10 دقائق، 100 ريال قطري أو معفى).\n2. **ثانياً:** استخدام المخطط المُصدَر ضمن ملف تسجيل العقار الجديد (مجاني، ~6 أشهر).\n\n---\n\n## 4. الرسوم وزمن الإنجاز\n\n| الخدمة | الرسوم | زمن الإنجاز |\n|--------|--------|-------------|\n| إصدار مخطط عقار | 100 ريال قطري (إعفاء ممكن) | 10 دقائق |\n| تسجيل عقار جديد | مجانية | 6 أشهر و13 يوماً و2س25د |\n| **المجموع المحتمل** | **100 ريال قطري أو أقل** | **~6 أشهر ونصف** |\n\n> **تحذير زمني:** مدة 6 أشهر و13 يوماً [QA-MOJ-REGISTER#p1:L46-L46] مدة رسمية مقدّرة وليست ضماناً. قد تختلف المدة الفعلية. يُنصح باحتساب هامش زمني إضافي.\n\n---\n\n## 5. المدخلات المجهولة وتأثيرها\n\n| المدخل | الحالة | التأثير إذا لم يُوضَّح |\n|--------|--------|------------------------|\n| `title_deed` (سند الملكية) | غير معروف | يحدد إمكانية إصدار المخطط أصلاً |\n| `engineering_plan` (مخطط هندسي موجود) | غير معروف | إذا كان موجوداً يُغني عن طلب الإصدار |\n| `heir_status` (وضع الورثة) | غير معروف | يُضيف 2 وثيقتين مشروطتين لملف التسجيل |\n| `exemption_basis` (أساس الإعفاء) | غير معروف | يحدد ما إذا كانت رسوم 100 ريال واجبة أم معفاة |\n\n---\n\n## 6. الخطوات التالية الموصى بها\n\n1. **التحقق من سند الملكية:** هل يوجد سند ملكية سارٍ؟ هذا هو **أول قرار في المسار**.\n2. **التحقق من وجود مخطط هندسي:** إذا كان متوفراً بالفعل، يمكن الانتقال مباشرةً لتسجيل العقار.\n3. **تحديد وضع الورثة:** إذا كان الطلب مرتبطاً بتركة، يجب إعداد شهادة حصر الورثة وصور البطائق.\n4. **الاستفسار عن حالات الإعفاء:** مراجعة قرار وزير العدل رقم 29 لسنة 2018م لتحديد أحقية الإعفاء من رسوم 100 ريال.\n5. **التواصل مع وزارة العدل (137 أو 109):** خاصةً إذا كان العقار بلا سند ملكية سابق لاستيضاح المسار الاستثنائي.\n\n---\n\n## 7. حدود الأدلة المتاحة\n\n- البطاقتان لا تذكران نص قرار وزير العدل رقم 29/2018م ولا تفاصيل حالات الإعفاء.\n- البطاقتان لا توضّحان آلية معالجة العقار الذي ليس له سند ملكية سابق.\n- زمن الإنجاز المذكور \"مقدّر\" وليس ملزماً.\n- القناة الرقمية موصوفة بـ\"غير مكتملة\" في كلتا الخدمتين، مما يعني احتمال وجود إجراءات يدوية أو حضورية.\n\n---\n*أُعدّت هذه المراجعة استناداً إلى بطاقتَي خدمة شارك.gov.qa المحفوظتان بتاريخ نشر 16 ديسمبر 2024.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_0Koac1s2lQJmGtEblMI5IZ",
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
        "inputTokens": 2115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11196,
    "cacheReadInputTokens": 11196,
    "cacheWriteInputTokenCount": 2115,
    "cacheWriteInputTokens": 2115,
    "inputTokens": 1,
    "outputTokens": 5936,
    "serverToolUsage": {},
    "totalTokens": 19248
  },
  "metrics": {
    "latencyMs": 52155
  }
}
````

### Model text, verbatim

ممتاز. قرأت كلا البطاقتين كاملتين. الآن أُعدّ الملفين وأحفظهما.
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

````json
[
  {
    "content": [
      {
        "text": "ممتاز. قرأت كلا البطاقتين كاملتين. الآن أُعدّ الملفين وأحفظهما."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "qatar-real-estate-prep-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "preparation.json",
                "content": "{\n  \"registration\": {\n    \"service_name\": \"تسجيل عقار جديد\",\n    \"provider\": \"وزارة العدل - قطر\",\n    \"fee_qar\": 0,\n    \"fee_note\": \"مجانية وفق البطاقة\",\n    \"estimated_completion\": \"6 أشهر و13 يوماً وساعتان و25 دقيقة عمل\",\n    \"channel\": \"رقمية غير مكتملة\",\n    \"eligibility\": [\n      \"أن يكون مقدّم الطلب قطري الجنسية\",\n      \"ألا يكون العقار قد سبق تسجيله\"\n    ],\n    \"required_documents\": [\n      \"صورة من البطاقة الشخصية القطرية\",\n      \"أصل أو صورة من المخطط الهندسي للعقار\",\n      \"شهادة العنوان الوطني\",\n      \"كتاب خطي موجّه للجنة التسجيل العقاري لتوضيح سبب عدم التقديم في المدة القانونية مع توضيح كيفية التملّك\",\n      \"صور البطائق الشخصية للورثة - إن كان الطلب مرتبطاً بورثة\",\n      \"شهادة حصر الورثة - إن كان الطلب مرتبطاً بورثة\",\n      \"كتاب الإنابة - إن وجد\"\n    ],\n    \"contact\": [\"الخط الساخن 137\", \"خط الاتصال الحكومي 109\"]\n  },\n  \"plan\": {\n    \"service_name\": \"إصدار مخطط عقار\",\n    \"provider\": \"وزارة العدل - قطر\",\n    \"standard_fee_qar\": 100,\n    \"exemption_established\": false,\n    \"exemption_note\": \"الإعفاء ممكن وفق قرار وزير العدل رقم 29 لسنة 2018م لكن حالات الإعفاء المحددة غير مذكورة في البطاقة؛ لم يُثبَت انطباقها بدون بيانات الحالة\",\n    \"estimated_completion\": \"10 دقائق عمل\",\n    \"channel\": \"رقمية غير مكتملة، رقمية ذاتية\",\n    \"eligibility\": [\n      \"أن تكون كافة الوثائق سارية المفعول\"\n    ],\n    \"required_documents\": [\n      \"مستند إثبات هوية: البطاقة الشخصية القطرية أو بطاقة دول مجلس التعاون الخليجي أو جواز السفر\",\n      \"قيد المنشأة أو السجل التجاري - للأعمال\",\n      \"صورة من سند الملكية\"\n    ],\n    \"contact\": [\"الخط الساخن 137\", \"خط الاتصال الحكومي 109\"]\n  },\n  \"dependency_assessment\": {\n    \"automatic_plan_before_first_registration_supported\": false,\n    \"summary\": \"توجد علاقة اعتماد أحادية الاتجاه: خدمة تسجيل العقار الجديد تشترط تقديم المخطط الهندسي للعقار ضمن وثائقها، لذا يجب الحصول على المخطط أولاً قبل إتمام التسجيل. غير أن إصدار مخطط العقار يشترط تقديم سند ملكية ساري المفعول، وهو ما يُشكّل نقطة توقف محتملة في حالة العقار غير المسجّل أصلاً: إذا لم يكن ثمة سند ملكية مسبق، لا يمكن استيفاء اشتراط المخطط عبر قناة إصدار المخطط الرسمية بصورة مباشرة. بناءً على ذلك لا يمكن التأكيد بأن المسار الآلي (المخطط قبل التسجيل الأول) مدعوم دون التحقق من وجود سند ملكية أو حيازة هندسية سابقة.\",\n    \"dependency_chain\": [\n      {\n        \"step\": 1,\n        \"service\": \"إصدار مخطط عقار\",\n        \"prerequisite\": \"سند الملكية ساري المفعول\",\n        \"blocker_if_missing\": \"لن تُقبل وثيقة إصدار المخطط دون سند ملكية\"\n      },\n      {\n        \"step\": 2,\n        \"service\": \"تسجيل عقار جديد\",\n        \"prerequisite\": \"المخطط الهندسي للعقار (أصل أو صورة)\",\n        \"blocker_if_missing\": \"وثيقة مطلوبة لاستكمال ملف التسجيل\"\n      }\n    ],\n    \"circular_risk\": \"عقار غير مسجل قط وليس له سند ملكية رسمي: كلتا الخدمتين تشترط وثيقة قد لا تتوفر في الوضع الأصلي. يستلزم ذلك تقصّي مسارات استثنائية أو لجنة التسجيل.\"\n  },\n  \"unknown_inputs\": {\n    \"title_deed\": null,\n    \"engineering_plan\": null,\n    \"heir_status\": null,\n    \"exemption_basis\": null\n  },\n  \"next_steps\": [\n    \"تحديد هل يوجد سند ملكية سارٍ للعقار (title_deed) قبل أي تقديم\",\n    \"تحديد هل يوجد مخطط هندسي حالي أو تاريخي للعقار (engineering_plan)\",\n    \"تحديد وضع الورثة (heir_status): هل الطلب مرتبط بتركة؟ لتحديد الوثائق الإضافية المطلوبة\",\n    \"تحديد أساس الإعفاء المحتمل من رسوم المخطط (exemption_basis) بالرجوع لقرار وزير العدل رقم 29 لسنة 2018م\",\n    \"التأكد من الجنسية القطرية لمقدم طلب التسجيل\",\n    \"التأكد من أن العقار لم يُسجَّل مسبقاً في السجل العقاري\",\n    \"إعداد الكتاب الخطي الموجّه للجنة التسجيل العقاري الذي يوضّح سبب التأخر وطريقة التملّك\",\n    \"التواصل مع وزارة العدل على الخط 137 أو 109 لاستيضاح مسار المخطط قبل الملكية الرسمية\"\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة تحضيرية: تسجيل عقار جديد وإصدار مخطط عقار — قطر\n\n> **المصدر:** بطاقتا خدمة وزارة العدل على بوابة شارك الحكومية القطرية، تاريخ النشر 16 ديسمبر 2024.\n\n---\n\n## 1. ملخص الخدمتين\n\n### 1.1 تسجيل عقار جديد\nتهدف الخدمة إلى إنشاء صحيفة عقارية في السجل العقاري لصالح الأفراد أو الجهات الحكومية. [QA-MOJ-REGISTER#p1:L25-L26]\n\n- **الرسوم:** مجانية تماماً. [QA-MOJ-REGISTER#p1:L41-L41]\n- **زمن الإنجاز:** 6 أشهر و13 يوماً وساعتان و25 دقيقة عمل — وهو زمن طويل يستدعي التخطيط المبكر. [QA-MOJ-REGISTER#p1:L46-L46]\n- **القناة:** رقمية غير مكتملة؛ قد تستلزم مراجعة فعلية. [QA-MOJ-REGISTER#p1:L28-L28]\n- **الاشتراطات الجوهرية:** الجنسية القطرية، وألا يكون العقار مسجلاً مسبقاً. [QA-MOJ-REGISTER#p1:L38-L39]\n\n#### الوثائق المطلوبة لتسجيل العقار\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | صورة البطاقة الشخصية القطرية | دائماً مطلوبة |\n| 2 | أصل أو صورة المخطط الهندسي للعقار | **نقطة اعتماد رئيسية** على خدمة إصدار المخطط |\n| 3 | شهادة العنوان الوطني | |\n| 4 | كتاب خطي للجنة التسجيل | يوضح سبب التأخر وطريقة التملّك |\n| 5 | صور بطائق الورثة | مشروط بحالة الإرث فقط |\n| 6 | شهادة حصر الورثة | مشروط بحالة الإرث فقط |\n| 7 | كتاب الإنابة | إن وجد |\n\n[QA-MOJ-REGISTER#p1:L30-L36]\n\n---\n\n### 1.2 إصدار مخطط عقار\nتهدف إلى إصدار مخطط عقار للأفراد والأعمال. [QA-MOJ-PLAN#p1:L25-L25]\n\n- **الرسوم:** 100 ريال قطري للمعاملة الواحدة. [QA-MOJ-PLAN#p1:L39-L39]\n- **إعفاء محتمل:** يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م — غير أن البطاقة لا تُفصّل هذه الحالات، لذا لا يمكن إثبات الإعفاء بدون بيانات الحالة الفعلية. [QA-MOJ-PLAN#p1:L40-L40]\n- **زمن الإنجاز:** 10 دقائق عمل فقط — سريع جداً مقارنةً بالتسجيل. [QA-MOJ-PLAN#p1:L45-L45]\n- **القناة:** رقمية غير مكتملة ورقمية ذاتية — خيارات أوسع. [QA-MOJ-PLAN#p1:L27-L27]\n- **الاشتراط الجوهري:** أن تكون كافة الوثائق سارية المفعول. [QA-MOJ-PLAN#p1:L37-L37]\n\n#### الوثائق المطلوبة لإصدار المخطط\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | إثبات الهوية (بطاقة قطرية / خليجية / جواز سفر) | اختر أحدها |\n| 2 | قيد المنشأة أو السجل التجاري | للأعمال فقط |\n| 3 | **صورة من سند الملكية** | **نقطة توقف محتملة** |\n\n[QA-MOJ-PLAN#p1:L29-L35]\n\n---\n\n## 2. المتطلبات المشتركة بين الخدمتين\n\n| العنصر | تسجيل عقار | إصدار مخطط |\n|--------|-----------|------------|\n| إثبات الهوية | بطاقة شخصية قطرية | بطاقة قطرية / خليجية / جواز سفر / سجل تجاري |\n| جهة الخدمة | وزارة العدل | وزارة العدل |\n| قناة الاتصال | 137 / 109 | 137 / 109 |\n| صلاحية الوثائق | ضمنياً مطلوبة | مذكورة صراحةً |\n\n---\n\n## 3. تحليل علاقة الاعتماد\n\n### 3.1 المخطط شرط مسبق للتسجيل\nبطاقة تسجيل العقار تشترط صراحةً \"أصل أو صورة من المخطط الهندسي للعقار\" [QA-MOJ-REGISTER#p1:L31-L31]، مما يجعل إصدار مخطط العقار **شرطاً مسبقاً وظيفياً** لتسجيل العقار الجديد من الناحية الوثائقية.\n\n### 3.2 نقطة التوقف: سند الملكية\nبطاقة إصدار المخطط تشترط \"صورة من سند الملكية\" [QA-MOJ-PLAN#p1:L35-L35]. في حالة عقار لم يُسجَّل قط وليس له سند ملكية رسمي مسبق، **تتشكّل حلقة دائرية محتملة**:\n\n```\n التسجيل يحتاج ← المخطط الهندسي\n المخطط يحتاج ← سند الملكية\n سند الملكية غير موجود في حالة العقار غير المسجّل\n```\n\nهذا لا يعني استحالة الإجراء، بل يعني أن المسار الاعتيادي الآلي (إصدار المخطط ثم التسجيل مباشرةً) **غير مؤكد الدعم** بناءً على البطاقتين وحدهما. قد تكون ثمة آلية استثنائية عبر لجنة التسجيل العقاري أو مسار موازٍ للتحقق منه مع وزارة العدل.\n\n### 3.3 تسلسل المسار المقترح (إذا توفّر سند ملكية)\n1. **أولاً:** تقديم طلب إصدار مخطط العقار (10 دقائق، 100 ريال قطري أو معفى).\n2. **ثانياً:** استخدام المخطط المُصدَر ضمن ملف تسجيل العقار الجديد (مجاني، ~6 أشهر).\n\n---\n\n## 4. الرسوم وزمن الإنجاز\n\n| الخدمة | الرسوم | زمن الإنجاز |\n|--------|--------|-------------|\n| إصدار مخطط عقار | 100 ريال قطري (إعفاء ممكن) | 10 دقائق |\n| تسجيل عقار جديد | مجانية | 6 أشهر و13 يوماً و2س25د |\n| **المجموع المحتمل** | **100 ريال قطري أو أقل** | **~6 أشهر ونصف** |\n\n> **تحذير زمني:** مدة 6 أشهر و13 يوماً [QA-MOJ-REGISTER#p1:L46-L46] مدة رسمية مقدّرة وليست ضماناً. قد تختلف المدة الفعلية. يُنصح باحتساب هامش زمني إضافي.\n\n---\n\n## 5. المدخلات المجهولة وتأثيرها\n\n| المدخل | الحالة | التأثير إذا لم يُوضَّح |\n|--------|--------|------------------------|\n| `title_deed` (سند الملكية) | غير معروف | يحدد إمكانية إصدار المخطط أصلاً |\n| `engineering_plan` (مخطط هندسي موجود) | غير معروف | إذا كان موجوداً يُغني عن طلب الإصدار |\n| `heir_status` (وضع الورثة) | غير معروف | يُضيف 2 وثيقتين مشروطتين لملف التسجيل |\n| `exemption_basis` (أساس الإعفاء) | غير معروف | يحدد ما إذا كانت رسوم 100 ريال واجبة أم معفاة |\n\n---\n\n## 6. الخطوات التالية الموصى بها\n\n1. **التحقق من سند الملكية:** هل يوجد سند ملكية سارٍ؟ هذا هو **أول قرار في المسار**.\n2. **التحقق من وجود مخطط هندسي:** إذا كان متوفراً بالفعل، يمكن الانتقال مباشرةً لتسجيل العقار.\n3. **تحديد وضع الورثة:** إذا كان الطلب مرتبطاً بتركة، يجب إعداد شهادة حصر الورثة وصور البطائق.\n4. **الاستفسار عن حالات الإعفاء:** مراجعة قرار وزير العدل رقم 29 لسنة 2018م لتحديد أحقية الإعفاء من رسوم 100 ريال.\n5. **التواصل مع وزارة العدل (137 أو 109):** خاصةً إذا كان العقار بلا سند ملكية سابق لاستيضاح المسار الاستثنائي.\n\n---\n\n## 7. حدود الأدلة المتاحة\n\n- البطاقتان لا تذكران نص قرار وزير العدل رقم 29/2018م ولا تفاصيل حالات الإعفاء.\n- البطاقتان لا توضّحان آلية معالجة العقار الذي ليس له سند ملكية سابق.\n- زمن الإنجاز المذكور \"مقدّر\" وليس ملزماً.\n- القناة الرقمية موصوفة بـ\"غير مكتملة\" في كلتا الخدمتين، مما يعني احتمال وجود إجراءات يدوية أو حضورية.\n\n---\n*أُعدّت هذه المراجعة استناداً إلى بطاقتَي خدمة شارك.gov.qa المحفوظتان بتاريخ نشر 16 ديسمبر 2024.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_0Koac1s2lQJmGtEblMI5IZ",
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
          "toolUseId": "tooluse_0Koac1s2lQJmGtEblMI5IZ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/preparation.json",
                    "sha256": "b9785e9543d607c2cb366f01a1da9dc91160290f6bdddcbf91e5e7120a24ce2d",
                    "bytes": 5499
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "03ee214a1468858a43cedd964978c1d1bd18a3c0c114a23694dc764b3de33765",
                    "bytes": 8612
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
````

### Attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36490,
    "output_tokens": 1089,
    "total_tokens": 37579,
    "provider_total_tokens": 37579,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13311,
    "cache_write_input_tokens": 23178
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.539824262000025
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ بنجاح. إليك ملخص كامل لما تمّ:\n\n---\n\n## ✅ المسارات المحفوظة\n\n| الملف | المسار المحلي |\n|-------|--------------|\n| `preparation.json` | `bundle/revision-1/preparation.json` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n## 📋 ملخص الاستنتاجات\n\n### 1. الرسوم\n\n| الخدمة | الرسوم |\n|--------|--------|\n| **تسجيل عقار جديد** | **مجانية** [QA-MOJ-REGISTER#p1:L41-L41] |\n| **إصدار مخطط عقار** | **100 ريال قطري** للمعاملة [QA-MOJ-PLAN#p1:L39-L39] مع إمكانية الإعفاء وفق قرار وزير العدل رقم 29 لسنة 2018م [QA-MOJ-PLAN#p1:L40-L40] — غير أن البطاقة لا تفصّل حالات الإعفاء، لذا وُضعت `exemption_established: false` |\n\n### 2. زمن الإنجاز\n\n- **إصدار المخطط:** 10 دقائق عمل فقط [QA-MOJ-PLAN#p1:L45-L45]\n- **تسجيل العقار:** 6 أشهر و13 يوماً وساعتان 25 دقيقة عمل — زمن طويل جداً يستدعي التخطيط المبكر [QA-MOJ-REGISTER#p1:L46-L46]\n\n### 3. علاقة الاعتماد\n\n**المخطط شرط مسبق للتسجيل** — بطاقة التسجيل تشترط صراحةً \"أصل أو صورة من المخطط الهندسي للعقار\" [QA-MOJ-REGISTER#p1:L31-L31].\n\n**نقطة التوقف المحتملة:** بطاقة إصدار المخطط تشترط \"صورة من سند الملكية\" [QA-MOJ-PLAN#p1:L35-L35]. إذا كان العقار غير مسجّل أصلاً وليس له سند ملكية رسمي سابق، تتشكّل **حلقة دائرية محتملة**:\n```\nالتسجيل يحتاج ← المخطط الهندسي\nالمخطط يحتاج ← سند الملكية\nسند الملكية غير موجود في حالة العقار غير المسجّل\n```\nهذا لا يعني استحالة الإجراء، بل يعني أن المسار الآلي المباشر **غير مؤكد الدعم** بناءً على البطاقتين وحدهما — لذا وُضعت `automatic_plan_before_first_registration_supported: false`.\n\n### 4. المدخلات المجهولة (unknown_inputs)\n\nجميعها `null` لغياب بيانات الحالة الفعلية:\n- `title_deed` — وجود سند ملكية سارٍ يحدد إمكانية طلب المخطط\n- `engineering_plan` — وجود مخطط حالي يغني ربما عن طلب الإصدار\n- `heir_status` — يضيف وثيقتين مشروطتين لملف التسجيل [QA-MOJ-REGISTER#p1:L34-L35]\n- `exemption_basis` — يحدد إن كانت رسوم المخطط 100 ريال أم معفاة"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 23178,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13311,
    "cacheReadInputTokens": 13311,
    "cacheWriteInputTokenCount": 23178,
    "cacheWriteInputTokens": 23178,
    "inputTokens": 1,
    "outputTokens": 1089,
    "serverToolUsage": {},
    "totalTokens": 37579
  },
  "metrics": {
    "latencyMs": 13696
  }
}
````

### Model text, verbatim

تمّ الحفظ بنجاح. إليك ملخص كامل لما تمّ:

---

## ✅ المسارات المحفوظة

| الملف | المسار المحلي |
|-------|--------------|
| `preparation.json` | `bundle/revision-1/preparation.json` |
| `review.md` | `bundle/revision-1/review.md` |

---

## 📋 ملخص الاستنتاجات

### 1. الرسوم

| الخدمة | الرسوم |
|--------|--------|
| **تسجيل عقار جديد** | **مجانية** [QA-MOJ-REGISTER#p1:L41-L41] |
| **إصدار مخطط عقار** | **100 ريال قطري** للمعاملة [QA-MOJ-PLAN#p1:L39-L39] مع إمكانية الإعفاء وفق قرار وزير العدل رقم 29 لسنة 2018م [QA-MOJ-PLAN#p1:L40-L40] — غير أن البطاقة لا تفصّل حالات الإعفاء، لذا وُضعت `exemption_established: false` |

### 2. زمن الإنجاز

- **إصدار المخطط:** 10 دقائق عمل فقط [QA-MOJ-PLAN#p1:L45-L45]
- **تسجيل العقار:** 6 أشهر و13 يوماً وساعتان 25 دقيقة عمل — زمن طويل جداً يستدعي التخطيط المبكر [QA-MOJ-REGISTER#p1:L46-L46]

### 3. علاقة الاعتماد

**المخطط شرط مسبق للتسجيل** — بطاقة التسجيل تشترط صراحةً "أصل أو صورة من المخطط الهندسي للعقار" [QA-MOJ-REGISTER#p1:L31-L31].

**نقطة التوقف المحتملة:** بطاقة إصدار المخطط تشترط "صورة من سند الملكية" [QA-MOJ-PLAN#p1:L35-L35]. إذا كان العقار غير مسجّل أصلاً وليس له سند ملكية رسمي سابق، تتشكّل **حلقة دائرية محتملة**:
```
التسجيل يحتاج ← المخطط الهندسي
المخطط يحتاج ← سند الملكية
سند الملكية غير موجود في حالة العقار غير المسجّل
```
هذا لا يعني استحالة الإجراء، بل يعني أن المسار الآلي المباشر **غير مؤكد الدعم** بناءً على البطاقتين وحدهما — لذا وُضعت `automatic_plan_before_first_registration_supported: false`.

### 4. المدخلات المجهولة (unknown_inputs)

جميعها `null` لغياب بيانات الحالة الفعلية:
- `title_deed` — وجود سند ملكية سارٍ يحدد إمكانية طلب المخطط
- `engineering_plan` — وجود مخطط حالي يغني ربما عن طلب الإصدار
- `heir_status` — يضيف وثيقتين مشروطتين لملف التسجيل [QA-MOJ-REGISTER#p1:L34-L35]
- `exemption_basis` — يحدد إن كانت رسوم المخطط 100 ريال أم معفاة
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 4,
    "agent_steps": 6,
    "user_turns": 0,
    "input_tokens": 78586,
    "output_tokens": 7159,
    "total_tokens": 85745,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 5,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 78586,
      "output_tokens": 7159,
      "total_tokens": 85745
    },
    "bedrock_usage": {
      "uncached_input_tokens": 7,
      "cache_read_input_tokens": 42090,
      "cache_write_input_tokens": 36489,
      "output_tokens": 7159
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 7,
      "cache_read_input_tokens": 42090,
      "cache_write_input_tokens": 36489,
      "output_tokens": 7159
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/preparation.json](artifacts/bundle/revision-1/preparation.json) — 5499 bytes; SHA-256 `b9785e9543d607c2cb366f01a1da9dc91160290f6bdddcbf91e5e7120a24ce2d`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8612 bytes; SHA-256 `03ee214a1468858a43cedd964978c1d1bd18a3c0c114a23694dc764b3de33765`.
