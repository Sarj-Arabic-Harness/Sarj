# Exact Bedrock Converse walkthrough — GOV-TA-KW-003-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-KW-003-ar",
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
    "conditions_sha256": "026eca2eb154cc9bceb1436ae6f58069eccca3270ca8a9721ab6d28d68050f4c",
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
        "text": "حوّل بطاقات سمة الدخول للدراسة والإقامة الأولى والتجديد إلى حزمة مراحل، تبيّن المستندات التي تنتقل بين المراحل والتي لا يصح نقلها تلقائياً. احفظ lifecycle.json بالمفاتيح entry,first,renewal,unknown_inputs,nodes. داخل entry اكتب العدد passport_validity_years؛ داخل first اكتب العددين foreign_record_validity_months,photos وداخل renewal العدد photos. nodes رسم اعتماد للمراحل بعناصر id,actor,action,requires,status؛ requires قائمة معرفات سابقة وstatus دائماً planned لأننا نخطط فقط. اشرح صلاحية المستندات واختلاف جهة التوقيع في review.md. لا يوجد طالب أو قبول أو تواريخ مقدمة. داخل unknown_inputs استخدم المفاتيح admission,passport,entry_date,requested_duration بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8545,
    "output_tokens": 28,
    "total_tokens": 8573,
    "provider_total_tokens": 8573,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 554
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6050466970000343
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
            "toolUseId": "tooluse_bfASNs6K2kboQDMG5OUvd6",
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
        "inputTokens": 554,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 554,
    "cacheWriteInputTokens": 554,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8573
  },
  "metrics": {
    "latencyMs": 933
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
          "toolUseId": "tooluse_bfASNs6K2kboQDMG5OUvd6",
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
          "toolUseId": "tooluse_bfASNs6K2kboQDMG5OUvd6",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "KW-MOI-STUDY-ENTRY",
                    "title": "سمة دخول للدراسة",
                    "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/31",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:26:24.217204+00:00",
                    "sha256": "24580a7eb11386cdfbc64882fee99c4aeced08f78beb46ebfce7f6babfc26f74",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      129
                    ]
                  },
                  {
                    "document_id": "KW-MOI-STUDY-FIRST",
                    "title": "الإقامة للدراسة أول مرة",
                    "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/116",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:26:24.217921+00:00",
                    "sha256": "ce47423adde42ecdafd73d6b015226256a075879d002d259ed5de92ed6527dcd",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      130
                    ]
                  },
                  {
                    "document_id": "KW-MOI-STUDY-RENEW",
                    "title": "تجديد الإقامة للدراسة",
                    "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/117",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:26:24.218775+00:00",
                    "sha256": "a3ab19d4d222655a2206feeef35e40e33ab49f914d528f28935271de8b918446",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      129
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
    "input_tokens": 9101,
    "output_tokens": 56,
    "total_tokens": 9157,
    "provider_total_tokens": 9157,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8542,
    "cache_write_input_tokens": 558
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.586983852000003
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
              "document_id": "KW-MOI-STUDY-ENTRY"
            },
            "name": "read_document",
            "toolUseId": "tooluse_yBPn2GuzpOh3w7x9848fIf",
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
        "inputTokens": 558,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8542,
    "cacheReadInputTokens": 8542,
    "cacheWriteInputTokenCount": 558,
    "cacheWriteInputTokens": 558,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 9157
  },
  "metrics": {
    "latencyMs": 916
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
            "document_id": "KW-MOI-STUDY-ENTRY"
          },
          "name": "read_document",
          "toolUseId": "tooluse_yBPn2GuzpOh3w7x9848fIf",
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
          "toolUseId": "tooluse_yBPn2GuzpOh3w7x9848fIf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-STUDY-ENTRY",
                  "title": "سمة دخول للدراسة",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/31",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:24.217204+00:00",
                  "sha256": "24580a7eb11386cdfbc64882fee99c4aeced08f78beb46ebfce7f6babfc26f74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    129
                  ]
                },
                "page": 1,
                "total_lines": 129,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/logo-moi.svg <https://www.moi.gov.kw/main/>"
                  },
                  {
                    "line": 2,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/state-of-kuwait.svg"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/ministry-of-interior.svg"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 5,
                    "text": "الرئيسيــة (current) <https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات الإلكترونيـة <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Information Systems] https://www.moi.gov.kw/main/images/assets/it-comm/ico-it-communications.svg <https://www.moi.gov.kw/main/eservices> الإدارة العامة لنظم المعلومات"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.moi.gov.kw/main/eservices>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Traffic] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-general-traffic.svg <https://www.moi.gov.kw/gdt> الإدارة العامة للمرور <https://www.moi.gov.kw/gdt>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Citizenship] https://www.moi.gov.kw/main/images/assets/citizenship-passport/ico-citizenship-passport.svg"
                  },
                  {
                    "line": 11,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1> الإدارة العامة للجنسية ووثائق السفر"
                  },
                  {
                    "line": 12,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Immigration] https://www.moi.gov.kw/main/images/assets/residency/ico-residence.svg <https://www.moi.gov.kw/main/eservices/residence> الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 14,
                    "text": "<https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 15,
                    "text": "[image: Civil Defence] https://www.moi.gov.kw/main/images/assets/civil-defence/ico-civil-defence.svg <https://www.moi.gov.kw/main/eservices/civildefence> الإدارة العامة للدفاع"
                  },
                  {
                    "line": 16,
                    "text": "المدني <https://www.moi.gov.kw/main/eservices/civildefence>"
                  },
                  {
                    "line": 17,
                    "text": "[image: Service Centres] https://www.moi.gov.kw/main/images/assets/service-centres/ico-service-centre.svg <https://www.moi.gov.kw/main/eservices/servicecentres> الإدارة العامة"
                  },
                  {
                    "line": 18,
                    "text": "لمراكز الخدمة <https://www.moi.gov.kw/main/eservices/servicecentres>"
                  },
                  {
                    "line": 19,
                    "text": "[image: Coast Guard] https://www.moi.gov.kw/main/images/assets/coast-guard/ico-coast-guard.svg <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1> الإدارة العامة لخفر"
                  },
                  {
                    "line": 20,
                    "text": "السواحل <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1>"
                  },
                  {
                    "line": 21,
                    "text": "[image: Police Affairs] https://www.moi.gov.kw/main/images/assets/ico-shoon-quwa.svg <https://rnt.moi.gov.kw/pas/> الإدارة العامة لشؤون قوة الشرطة <https://rnt.moi.gov.kw/pas/>"
                  },
                  {
                    "line": 22,
                    "text": "[image: Saad Abdullah Police Academy] https://www.moi.gov.kw/main/images/assets/academy/ico-police-academy.svg <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf> أكاديمية سعد"
                  },
                  {
                    "line": 23,
                    "text": "العبدالله للعلوم الأمنية <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf>"
                  },
                  {
                    "line": 24,
                    "text": "[image: Finance] https://www.moi.gov.kw/main/images/assets/finance/ico-finance.svg <https://www.moi.gov.kw/main/eservices/finance> الإدارة العامة للشؤن المالية"
                  },
                  {
                    "line": 25,
                    "text": "<https://www.moi.gov.kw/main/eservices/finance>"
                  },
                  {
                    "line": 26,
                    "text": "[image: Investigations] https://www.moi.gov.kw/main/images/assets/investigations/ico-investigations.svg <https://eservices5.moi.gov.kw/Investigations.nsf> الإدارة العامة للتحقيقات"
                  },
                  {
                    "line": 27,
                    "text": "<https://eservices5.moi.gov.kw/Investigations.nsf>"
                  },
                  {
                    "line": 28,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/training/ico-training.svg <https://www.moi.gov.kw/main/sections/training> الإدارة العامة للتدريب"
                  },
                  {
                    "line": 29,
                    "text": "<https://www.moi.gov.kw/main/sections/training>"
                  },
                  {
                    "line": 30,
                    "text": "إدارات توعوية <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 31,
                    "text": "[image: Cyber Crime] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/cyber-crime> إدارة مكافحة الجرائم الإلكترونية"
                  },
                  {
                    "line": 32,
                    "text": "<https://www.moi.gov.kw/main/sections/cyber-crime>"
                  },
                  {
                    "line": 33,
                    "text": "[image: Juvenile Protection] https://www.moi.gov.kw/main/images/assets/juvenile-protection/ico-juvenile-protection.svg <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 34,
                    "text": "إدارة حماية الأحداث <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 35,
                    "text": "[image: Anti Drug] https://www.moi.gov.kw/main/images/assets/anti-drug/ico-anti-drug.svg <https://www.moi.gov.kw/main/sections/anti-drug> الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.moi.gov.kw/main/sections/anti-drug>"
                  },
                  {
                    "line": 37,
                    "text": "[image: Anti Human Trafficking] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/anti-human-trafficking> إدارة حماية"
                  },
                  {
                    "line": 38,
                    "text": "الآداب العامة ومكافحة الإتجار بالأشخاص <https://www.moi.gov.kw/main/sections/anti-human-trafficking>"
                  },
                  {
                    "line": 39,
                    "text": "[image: Security Media Dept] https://www.moi.gov.kw/main/images/assets/security-media/ico-security-media.svg <https://www.moi.gov.kw/main/sections/security-media> الإدارة العامة"
                  },
                  {
                    "line": 40,
                    "text": "للعلاقات والإعلام الأمني <https://www.moi.gov.kw/main/sections/security-media>"
                  },
                  {
                    "line": 41,
                    "text": "[image: Correctional Facilities] https://www.moi.gov.kw/main/images/assets/correctional-facilities/icon-correctional-facilities.svg"
                  },
                  {
                    "line": 42,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1> الإداره العامة للمؤسسات الإصلاحية"
                  },
                  {
                    "line": 43,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1>"
                  },
                  {
                    "line": 44,
                    "text": "[image: Security Systems] https://www.moi.gov.kw/main/images/assets/security-systems/ico-security-systems.svg <https://www.moi.gov.kw/main/sections/security-systems> الادارة العامة"
                  },
                  {
                    "line": 45,
                    "text": "للأنظمة الأمنية <https://www.moi.gov.kw/main/sections/security-systems>"
                  },
                  {
                    "line": 46,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/national-security/ico-nat-security.svg <https://www.moi.gov.kw/main/sections/national-security> كلية الأمن الوطني"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.moi.gov.kw/main/sections/national-security>"
                  },
                  {
                    "line": 48,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/research-studies/ico-research.svg <https://nat2.moi.gov.kw/GDSRC.nsf> الإدارة العامة لمركز البحوث"
                  },
                  {
                    "line": 49,
                    "text": "والدراسات <https://nat2.moi.gov.kw/GDSRC.nsf>"
                  },
                  {
                    "line": 50,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/human-resources/ico-hr.svg <https://www.moi.gov.kw/main/sections/human-resources> الإدارة العامة"
                  },
                  {
                    "line": 51,
                    "text": "للشئون الإدارية <https://www.moi.gov.kw/main/sections/human-resources>"
                  },
                  {
                    "line": 52,
                    "text": "الإصدارات الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 53,
                    "text": "المجلة الإلكترونية <https://www.moi.gov.kw/main/emagazine> أرشيـف الأخبار <https://www.moi.gov.kw/main/news/archive>"
                  },
                  {
                    "line": 54,
                    "text": "التحقق من الوثائق <https://eservices.moi.gov.kw:45314/verify/qrcode>"
                  },
                  {
                    "line": 55,
                    "text": "يهمنا رايك <https://eservices1.moi.gov.kw/moicus.nsf/moicus?openform&LangID=1>"
                  },
                  {
                    "line": 56,
                    "text": "أرقام الطوارئ <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 57,
                    "text": "منصة المواعيد <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 58,
                    "text": "منصة 'متى' <https://meta.e.gov.kw/> حجز موعد البصمة البيومترية للخليجيين <https://nat2.moi.gov.kw/MOIBioEnrol.nsf/initRequest?OpenForm&LangID=1> حجز مواعيد جوازات السفر المؤقتة"
                  },
                  {
                    "line": 59,
                    "text": "والوثائق <https://nat1.moi.gov.kw/MOIeTPAp.nsf/Request?OpenForm&LangID=1>"
                  },
                  {
                    "line": 60,
                    "text": "English"
                  },
                  {
                    "line": 61,
                    "text": "استمع <https://app-na.readspeaker.com/cgi-bin/rsent?customerid=56&lang=ar_ar&voice=Amir&readclass=content-main>"
                  },
                  {
                    "line": 62,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/logo-residence.svg الادارة العامة لشؤون الإقامة <https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 63,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-payment.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 64,
                    "text": "دفع الرسوم <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 65,
                    "text": "رسوم التأشيرة <https://www.moi.gov.kw/main/eservices/residence/visa-fees>"
                  },
                  {
                    "line": 66,
                    "text": "رسوم غرامات الهجرة <https://www.moi.gov.kw/main/eservices/residence/fines-enquiry>"
                  },
                  {
                    "line": 67,
                    "text": "رسوم تذاكر المبعدين <https://www.moi.gov.kw/main/eservices/residence/pay-deportation-ticket>"
                  },
                  {
                    "line": 68,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-companies.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 69,
                    "text": "الخدمات الالكترونية للشركات <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 70,
                    "text": "تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/Request?OpenForm&LangId=1>"
                  },
                  {
                    "line": 71,
                    "text": "منصة الخدمات <https://eres.moi.gov.kw/companies?culture=ar>"
                  },
                  {
                    "line": 72,
                    "text": "استعلام عن حالة طلب تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/RequestStatus?openForm&LangID=1>"
                  },
                  {
                    "line": 73,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-individual.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات الالكترونية للافراد <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 75,
                    "text": "منصة الخدمات الإلكترونية <https://eres.moi.gov.kw/individual?culture=ar>"
                  },
                  {
                    "line": 76,
                    "text": "استعلام عن حالة التأشيرة <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 77,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-government.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 78,
                    "text": "الخدمات الالكترونية للحكومة <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 79,
                    "text": "تجديد إقامة الحكومة <https://eres.moi.gov.kw/government?culture=ar>"
                  },
                  {
                    "line": 80,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 13737,
    "output_tokens": 94,
    "total_tokens": 13831,
    "provider_total_tokens": 13831,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9100,
    "cache_write_input_tokens": 4636
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.164045654000006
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
              "document_id": "KW-MOI-STUDY-ENTRY",
              "start_line": 81,
              "max_lines": 49
            },
            "name": "read_document",
            "toolUseId": "tooluse_RPYc14wEZi1c5KvMElOIpf",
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
        "inputTokens": 4636,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9100,
    "cacheReadInputTokens": 9100,
    "cacheWriteInputTokenCount": 4636,
    "cacheWriteInputTokens": 4636,
    "inputTokens": 1,
    "outputTokens": 94,
    "serverToolUsage": {},
    "totalTokens": 13831
  },
  "metrics": {
    "latencyMs": 1435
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
            "document_id": "KW-MOI-STUDY-ENTRY",
            "start_line": 81,
            "max_lines": 49
          },
          "name": "read_document",
          "toolUseId": "tooluse_RPYc14wEZi1c5KvMElOIpf",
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
          "toolUseId": "tooluse_RPYc14wEZi1c5KvMElOIpf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-STUDY-ENTRY",
                  "title": "سمة دخول للدراسة",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/31",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:24.217204+00:00",
                  "sha256": "24580a7eb11386cdfbc64882fee99c4aeced08f78beb46ebfce7f6babfc26f74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    129
                  ]
                },
                "page": 1,
                "total_lines": 129,
                "start_line": 81,
                "end_line": 129,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "التأشيرة السياحية الالكترونية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 82,
                    "text": "تقديم طلب تأشيرة السياحية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 83,
                    "text": "استعلام عن حالة التأشيرة <https://rnt.moi.gov.kw/esrv/VisaStat.do?lang=arb#mobSec>"
                  },
                  {
                    "line": 84,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-enquire.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 85,
                    "text": "استعلام عن <https://www.moi.gov.kw/main/eservices/residence/procedures/31>"
                  },
                  {
                    "line": 86,
                    "text": "تعديل الاسم اللاتيني <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=LN>"
                  },
                  {
                    "line": 87,
                    "text": "نقل معلومات الجواز <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=PD>"
                  },
                  {
                    "line": 88,
                    "text": "جاهزية نتيجة الفحص الطبي <https://www.moi.gov.kw/main/eservices/residence/health-check-status>"
                  },
                  {
                    "line": 89,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-eform.svg <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 90,
                    "text": "النماذج الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 91,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 92,
                    "text": "Ministerial Decree on the Regulation of the Residence Law قرار وزارى <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 93,
                    "text": "سمة دخول للدراسة"
                  },
                  {
                    "line": 94,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"
                  },
                  {
                    "line": 95,
                    "text": "1. كتاب من الجهة التعليمية ) جامعة الكويت أو الجامعات الخاصة أو المعاهد التطبيقية ( يذكر فيها قبول الطالب في احدى الجهات التعليمية. 2. نموذج طلب سمة الدخول المعد لذلك . 3. صورة"
                  },
                  {
                    "line": 96,
                    "text": "جواز السفر للمكفول ساري المفعول على أن لا تقل صلاحيته عن سنتين."
                  },
                  {
                    "line": 97,
                    "text": "تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"
                  },
                  {
                    "line": 98,
                    "text": "السابق <javascript:history.go(-1);>"
                  },
                  {
                    "line": 99,
                    "text": "أرقام الطوارئ"
                  },
                  {
                    "line": 100,
                    "text": "×"
                  },
                  {
                    "line": 101,
                    "text": "الشرطة، الإسعاف و قوة الإطفاء"
                  },
                  {
                    "line": 102,
                    "text": "112"
                  },
                  {
                    "line": 103,
                    "text": "الدفاع المدني"
                  },
                  {
                    "line": 104,
                    "text": "1804000"
                  },
                  {
                    "line": 105,
                    "text": "إدارة الجرائم الإلكترونية"
                  },
                  {
                    "line": 106,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 107,
                    "text": "97283939 <https://wa.me/+96597283939>"
                  },
                  {
                    "line": 108,
                    "text": "إدارة العامة لحماية الأحداث"
                  },
                  {
                    "line": 109,
                    "text": "25589535"
                  },
                  {
                    "line": 110,
                    "text": "97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 111,
                    "text": "الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 112,
                    "text": "1884141"
                  },
                  {
                    "line": 113,
                    "text": "الإدارة العامة لخفر السواحل"
                  },
                  {
                    "line": 114,
                    "text": "1880888"
                  },
                  {
                    "line": 115,
                    "text": "الإدارة العامة للمرور"
                  },
                  {
                    "line": 116,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 117,
                    "text": "99324092 <https://wa.me/+96599324092>"
                  },
                  {
                    "line": 118,
                    "text": "الإدارة العامة للرقابة والتفتيش"
                  },
                  {
                    "line": 119,
                    "text": "25200334"
                  },
                  {
                    "line": 120,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 121,
                    "text": "25582960"
                  },
                  {
                    "line": 122,
                    "text": "25582961"
                  },
                  {
                    "line": 123,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 124,
                    "text": "97288200 <https://wa.me/+96597288200>"
                  },
                  {
                    "line": 125,
                    "text": "97288211 <https://wa.me/+96597288211>"
                  },
                  {
                    "line": 126,
                    "text": "إدارة حماية الآداب العامة ومكافحة الإتجار بالأشخاص"
                  },
                  {
                    "line": 127,
                    "text": "25589648"
                  },
                  {
                    "line": 128,
                    "text": "25589655"
                  },
                  {
                    "line": 129,
                    "text": "25589696"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 15722,
    "output_tokens": 56,
    "total_tokens": 15778,
    "provider_total_tokens": 15778,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13736,
    "cache_write_input_tokens": 1985
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.795667418999983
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
              "document_id": "KW-MOI-STUDY-FIRST"
            },
            "name": "read_document",
            "toolUseId": "tooluse_CuRcbeFSIWFZ4YF4h6yhDz",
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
        "inputTokens": 1985,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13736,
    "cacheReadInputTokens": 13736,
    "cacheWriteInputTokenCount": 1985,
    "cacheWriteInputTokens": 1985,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 15778
  },
  "metrics": {
    "latencyMs": 1060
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
            "document_id": "KW-MOI-STUDY-FIRST"
          },
          "name": "read_document",
          "toolUseId": "tooluse_CuRcbeFSIWFZ4YF4h6yhDz",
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
          "toolUseId": "tooluse_CuRcbeFSIWFZ4YF4h6yhDz",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-STUDY-FIRST",
                  "title": "الإقامة للدراسة أول مرة",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/116",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:24.217921+00:00",
                  "sha256": "ce47423adde42ecdafd73d6b015226256a075879d002d259ed5de92ed6527dcd",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/logo-moi.svg <https://www.moi.gov.kw/main/>"
                  },
                  {
                    "line": 2,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/state-of-kuwait.svg"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/ministry-of-interior.svg"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 5,
                    "text": "الرئيسيــة (current) <https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات الإلكترونيـة <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Information Systems] https://www.moi.gov.kw/main/images/assets/it-comm/ico-it-communications.svg <https://www.moi.gov.kw/main/eservices> الإدارة العامة لنظم المعلومات"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.moi.gov.kw/main/eservices>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Traffic] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-general-traffic.svg <https://www.moi.gov.kw/gdt> الإدارة العامة للمرور <https://www.moi.gov.kw/gdt>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Citizenship] https://www.moi.gov.kw/main/images/assets/citizenship-passport/ico-citizenship-passport.svg"
                  },
                  {
                    "line": 11,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1> الإدارة العامة للجنسية ووثائق السفر"
                  },
                  {
                    "line": 12,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Immigration] https://www.moi.gov.kw/main/images/assets/residency/ico-residence.svg <https://www.moi.gov.kw/main/eservices/residence> الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 14,
                    "text": "<https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 15,
                    "text": "[image: Civil Defence] https://www.moi.gov.kw/main/images/assets/civil-defence/ico-civil-defence.svg <https://www.moi.gov.kw/main/eservices/civildefence> الإدارة العامة للدفاع"
                  },
                  {
                    "line": 16,
                    "text": "المدني <https://www.moi.gov.kw/main/eservices/civildefence>"
                  },
                  {
                    "line": 17,
                    "text": "[image: Service Centres] https://www.moi.gov.kw/main/images/assets/service-centres/ico-service-centre.svg <https://www.moi.gov.kw/main/eservices/servicecentres> الإدارة العامة"
                  },
                  {
                    "line": 18,
                    "text": "لمراكز الخدمة <https://www.moi.gov.kw/main/eservices/servicecentres>"
                  },
                  {
                    "line": 19,
                    "text": "[image: Coast Guard] https://www.moi.gov.kw/main/images/assets/coast-guard/ico-coast-guard.svg <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1> الإدارة العامة لخفر"
                  },
                  {
                    "line": 20,
                    "text": "السواحل <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1>"
                  },
                  {
                    "line": 21,
                    "text": "[image: Police Affairs] https://www.moi.gov.kw/main/images/assets/ico-shoon-quwa.svg <https://rnt.moi.gov.kw/pas/> الإدارة العامة لشؤون قوة الشرطة <https://rnt.moi.gov.kw/pas/>"
                  },
                  {
                    "line": 22,
                    "text": "[image: Saad Abdullah Police Academy] https://www.moi.gov.kw/main/images/assets/academy/ico-police-academy.svg <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf> أكاديمية سعد"
                  },
                  {
                    "line": 23,
                    "text": "العبدالله للعلوم الأمنية <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf>"
                  },
                  {
                    "line": 24,
                    "text": "[image: Finance] https://www.moi.gov.kw/main/images/assets/finance/ico-finance.svg <https://www.moi.gov.kw/main/eservices/finance> الإدارة العامة للشؤن المالية"
                  },
                  {
                    "line": 25,
                    "text": "<https://www.moi.gov.kw/main/eservices/finance>"
                  },
                  {
                    "line": 26,
                    "text": "[image: Investigations] https://www.moi.gov.kw/main/images/assets/investigations/ico-investigations.svg <https://eservices5.moi.gov.kw/Investigations.nsf> الإدارة العامة للتحقيقات"
                  },
                  {
                    "line": 27,
                    "text": "<https://eservices5.moi.gov.kw/Investigations.nsf>"
                  },
                  {
                    "line": 28,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/training/ico-training.svg <https://www.moi.gov.kw/main/sections/training> الإدارة العامة للتدريب"
                  },
                  {
                    "line": 29,
                    "text": "<https://www.moi.gov.kw/main/sections/training>"
                  },
                  {
                    "line": 30,
                    "text": "إدارات توعوية <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 31,
                    "text": "[image: Cyber Crime] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/cyber-crime> إدارة مكافحة الجرائم الإلكترونية"
                  },
                  {
                    "line": 32,
                    "text": "<https://www.moi.gov.kw/main/sections/cyber-crime>"
                  },
                  {
                    "line": 33,
                    "text": "[image: Juvenile Protection] https://www.moi.gov.kw/main/images/assets/juvenile-protection/ico-juvenile-protection.svg <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 34,
                    "text": "إدارة حماية الأحداث <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 35,
                    "text": "[image: Anti Drug] https://www.moi.gov.kw/main/images/assets/anti-drug/ico-anti-drug.svg <https://www.moi.gov.kw/main/sections/anti-drug> الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.moi.gov.kw/main/sections/anti-drug>"
                  },
                  {
                    "line": 37,
                    "text": "[image: Anti Human Trafficking] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/anti-human-trafficking> إدارة حماية"
                  },
                  {
                    "line": 38,
                    "text": "الآداب العامة ومكافحة الإتجار بالأشخاص <https://www.moi.gov.kw/main/sections/anti-human-trafficking>"
                  },
                  {
                    "line": 39,
                    "text": "[image: Security Media Dept] https://www.moi.gov.kw/main/images/assets/security-media/ico-security-media.svg <https://www.moi.gov.kw/main/sections/security-media> الإدارة العامة"
                  },
                  {
                    "line": 40,
                    "text": "للعلاقات والإعلام الأمني <https://www.moi.gov.kw/main/sections/security-media>"
                  },
                  {
                    "line": 41,
                    "text": "[image: Correctional Facilities] https://www.moi.gov.kw/main/images/assets/correctional-facilities/icon-correctional-facilities.svg"
                  },
                  {
                    "line": 42,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1> الإداره العامة للمؤسسات الإصلاحية"
                  },
                  {
                    "line": 43,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1>"
                  },
                  {
                    "line": 44,
                    "text": "[image: Security Systems] https://www.moi.gov.kw/main/images/assets/security-systems/ico-security-systems.svg <https://www.moi.gov.kw/main/sections/security-systems> الادارة العامة"
                  },
                  {
                    "line": 45,
                    "text": "للأنظمة الأمنية <https://www.moi.gov.kw/main/sections/security-systems>"
                  },
                  {
                    "line": 46,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/national-security/ico-nat-security.svg <https://www.moi.gov.kw/main/sections/national-security> كلية الأمن الوطني"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.moi.gov.kw/main/sections/national-security>"
                  },
                  {
                    "line": 48,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/research-studies/ico-research.svg <https://nat2.moi.gov.kw/GDSRC.nsf> الإدارة العامة لمركز البحوث"
                  },
                  {
                    "line": 49,
                    "text": "والدراسات <https://nat2.moi.gov.kw/GDSRC.nsf>"
                  },
                  {
                    "line": 50,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/human-resources/ico-hr.svg <https://www.moi.gov.kw/main/sections/human-resources> الإدارة العامة"
                  },
                  {
                    "line": 51,
                    "text": "للشئون الإدارية <https://www.moi.gov.kw/main/sections/human-resources>"
                  },
                  {
                    "line": 52,
                    "text": "الإصدارات الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 53,
                    "text": "المجلة الإلكترونية <https://www.moi.gov.kw/main/emagazine> أرشيـف الأخبار <https://www.moi.gov.kw/main/news/archive>"
                  },
                  {
                    "line": 54,
                    "text": "التحقق من الوثائق <https://eservices.moi.gov.kw:45314/verify/qrcode>"
                  },
                  {
                    "line": 55,
                    "text": "يهمنا رايك <https://eservices1.moi.gov.kw/moicus.nsf/moicus?openform&LangID=1>"
                  },
                  {
                    "line": 56,
                    "text": "أرقام الطوارئ <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 57,
                    "text": "منصة المواعيد <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 58,
                    "text": "منصة 'متى' <https://meta.e.gov.kw/> حجز موعد البصمة البيومترية للخليجيين <https://nat2.moi.gov.kw/MOIBioEnrol.nsf/initRequest?OpenForm&LangID=1> حجز مواعيد جوازات السفر المؤقتة"
                  },
                  {
                    "line": 59,
                    "text": "والوثائق <https://nat1.moi.gov.kw/MOIeTPAp.nsf/Request?OpenForm&LangID=1>"
                  },
                  {
                    "line": 60,
                    "text": "English"
                  },
                  {
                    "line": 61,
                    "text": "استمع <https://app-na.readspeaker.com/cgi-bin/rsent?customerid=56&lang=ar_ar&voice=Amir&readclass=content-main>"
                  },
                  {
                    "line": 62,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/logo-residence.svg الادارة العامة لشؤون الإقامة <https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 63,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-payment.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 64,
                    "text": "دفع الرسوم <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 65,
                    "text": "رسوم التأشيرة <https://www.moi.gov.kw/main/eservices/residence/visa-fees>"
                  },
                  {
                    "line": 66,
                    "text": "رسوم غرامات الهجرة <https://www.moi.gov.kw/main/eservices/residence/fines-enquiry>"
                  },
                  {
                    "line": 67,
                    "text": "رسوم تذاكر المبعدين <https://www.moi.gov.kw/main/eservices/residence/pay-deportation-ticket>"
                  },
                  {
                    "line": 68,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-companies.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 69,
                    "text": "الخدمات الالكترونية للشركات <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 70,
                    "text": "تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/Request?OpenForm&LangId=1>"
                  },
                  {
                    "line": 71,
                    "text": "منصة الخدمات <https://eres.moi.gov.kw/companies?culture=ar>"
                  },
                  {
                    "line": 72,
                    "text": "استعلام عن حالة طلب تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/RequestStatus?openForm&LangID=1>"
                  },
                  {
                    "line": 73,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-individual.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات الالكترونية للافراد <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 75,
                    "text": "منصة الخدمات الإلكترونية <https://eres.moi.gov.kw/individual?culture=ar>"
                  },
                  {
                    "line": 76,
                    "text": "استعلام عن حالة التأشيرة <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 77,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-government.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 78,
                    "text": "الخدمات الالكترونية للحكومة <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 79,
                    "text": "تجديد إقامة الحكومة <https://eres.moi.gov.kw/government?culture=ar>"
                  },
                  {
                    "line": 80,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 20359,
    "output_tokens": 94,
    "total_tokens": 20453,
    "provider_total_tokens": 20453,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15721,
    "cache_write_input_tokens": 4637
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1101775590000216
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
              "document_id": "KW-MOI-STUDY-FIRST",
              "start_line": 81,
              "max_lines": 50
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZOkpmgzqJ7uDcGCmZ59ILJ",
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
        "inputTokens": 4637,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15721,
    "cacheReadInputTokens": 15721,
    "cacheWriteInputTokenCount": 4637,
    "cacheWriteInputTokens": 4637,
    "inputTokens": 1,
    "outputTokens": 94,
    "serverToolUsage": {},
    "totalTokens": 20453
  },
  "metrics": {
    "latencyMs": 1399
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
            "document_id": "KW-MOI-STUDY-FIRST",
            "start_line": 81,
            "max_lines": 50
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZOkpmgzqJ7uDcGCmZ59ILJ",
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
          "toolUseId": "tooluse_ZOkpmgzqJ7uDcGCmZ59ILJ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-STUDY-FIRST",
                  "title": "الإقامة للدراسة أول مرة",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/116",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:24.217921+00:00",
                  "sha256": "ce47423adde42ecdafd73d6b015226256a075879d002d259ed5de92ed6527dcd",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 81,
                "end_line": 130,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "التأشيرة السياحية الالكترونية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 82,
                    "text": "تقديم طلب تأشيرة السياحية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 83,
                    "text": "استعلام عن حالة التأشيرة <https://rnt.moi.gov.kw/esrv/VisaStat.do?lang=arb#mobSec>"
                  },
                  {
                    "line": 84,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-enquire.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 85,
                    "text": "استعلام عن <https://www.moi.gov.kw/main/eservices/residence/procedures/116>"
                  },
                  {
                    "line": 86,
                    "text": "تعديل الاسم اللاتيني <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=LN>"
                  },
                  {
                    "line": 87,
                    "text": "نقل معلومات الجواز <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=PD>"
                  },
                  {
                    "line": 88,
                    "text": "جاهزية نتيجة الفحص الطبي <https://www.moi.gov.kw/main/eservices/residence/health-check-status>"
                  },
                  {
                    "line": 89,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-eform.svg <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 90,
                    "text": "النماذج الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 91,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 92,
                    "text": "Ministerial Decree on the Regulation of the Residence Law قرار وزارى <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 93,
                    "text": "الإقامة للدراسة – مادة 23 )أول مرة("
                  },
                  {
                    "line": 94,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"
                  },
                  {
                    "line": 95,
                    "text": "1. نموذج طلب الإقامة المعد لذلك موقعا من الجهة الكافلة. 2. سمة الدخول الأصلية التي دخل بها المكفول للبلاد. 3. كتاب من الجهة الحكومية التعليمية مبينا به مدة الإقامة المطلوبة. 4."
                  },
                  {
                    "line": 96,
                    "text": "شهادة خلو من الأمراض )لأئق صحيا( من واقع الحاسب الآلي. 5. عدد )2( صورة شخصية للمكفول. 6. جواز السفر الأصلي للمكفول. 7. شهادة الضمان الصحي. 8. صحيفة الحالة الجنائية ) لا حكم عليه ("
                  },
                  {
                    "line": 97,
                    "text": "صادرة من سلطات بلدة ومصدق عليها من السفارة الكويتية على أن تكون صلاحيتها ثلاثة شهور من تاريخ الإصدار. 9. صحيفة الحالة الجنائية الكويتية من واقع الحاسب الآلي."
                  },
                  {
                    "line": 98,
                    "text": "تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"
                  },
                  {
                    "line": 99,
                    "text": "السابق <javascript:history.go(-1);>"
                  },
                  {
                    "line": 100,
                    "text": "أرقام الطوارئ"
                  },
                  {
                    "line": 101,
                    "text": "×"
                  },
                  {
                    "line": 102,
                    "text": "الشرطة، الإسعاف و قوة الإطفاء"
                  },
                  {
                    "line": 103,
                    "text": "112"
                  },
                  {
                    "line": 104,
                    "text": "الدفاع المدني"
                  },
                  {
                    "line": 105,
                    "text": "1804000"
                  },
                  {
                    "line": 106,
                    "text": "إدارة الجرائم الإلكترونية"
                  },
                  {
                    "line": 107,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 108,
                    "text": "97283939 <https://wa.me/+96597283939>"
                  },
                  {
                    "line": 109,
                    "text": "إدارة العامة لحماية الأحداث"
                  },
                  {
                    "line": 110,
                    "text": "25589535"
                  },
                  {
                    "line": 111,
                    "text": "97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 112,
                    "text": "الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 113,
                    "text": "1884141"
                  },
                  {
                    "line": 114,
                    "text": "الإدارة العامة لخفر السواحل"
                  },
                  {
                    "line": 115,
                    "text": "1880888"
                  },
                  {
                    "line": 116,
                    "text": "الإدارة العامة للمرور"
                  },
                  {
                    "line": 117,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 118,
                    "text": "99324092 <https://wa.me/+96599324092>"
                  },
                  {
                    "line": 119,
                    "text": "الإدارة العامة للرقابة والتفتيش"
                  },
                  {
                    "line": 120,
                    "text": "25200334"
                  },
                  {
                    "line": 121,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 122,
                    "text": "25582960"
                  },
                  {
                    "line": 123,
                    "text": "25582961"
                  },
                  {
                    "line": 124,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 125,
                    "text": "97288200 <https://wa.me/+96597288200>"
                  },
                  {
                    "line": 126,
                    "text": "97288211 <https://wa.me/+96597288211>"
                  },
                  {
                    "line": 127,
                    "text": "إدارة حماية الآداب العامة ومكافحة الإتجار بالأشخاص"
                  },
                  {
                    "line": 128,
                    "text": "25589648"
                  },
                  {
                    "line": 129,
                    "text": "25589655"
                  },
                  {
                    "line": 130,
                    "text": "25589696"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 22553,
    "output_tokens": 95,
    "total_tokens": 22648,
    "provider_total_tokens": 22648,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20358,
    "cache_write_input_tokens": 2194
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.185047323000049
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
              "document_id": "KW-MOI-STUDY-RENEW",
              "max_lines": 50,
              "start_line": 81
            },
            "name": "read_document",
            "toolUseId": "tooluse_fUUylof5qFEgEIAvj3PE1U",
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
        "inputTokens": 2194,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20358,
    "cacheReadInputTokens": 20358,
    "cacheWriteInputTokenCount": 2194,
    "cacheWriteInputTokens": 2194,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 22648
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
            "document_id": "KW-MOI-STUDY-RENEW",
            "max_lines": 50,
            "start_line": 81
          },
          "name": "read_document",
          "toolUseId": "tooluse_fUUylof5qFEgEIAvj3PE1U",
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
          "toolUseId": "tooluse_fUUylof5qFEgEIAvj3PE1U",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-STUDY-RENEW",
                  "title": "تجديد الإقامة للدراسة",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/117",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:24.218775+00:00",
                  "sha256": "a3ab19d4d222655a2206feeef35e40e33ab49f914d528f28935271de8b918446",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    129
                  ]
                },
                "page": 1,
                "total_lines": 129,
                "start_line": 81,
                "end_line": 129,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "التأشيرة السياحية الالكترونية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 82,
                    "text": "تقديم طلب تأشيرة السياحية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 83,
                    "text": "استعلام عن حالة التأشيرة <https://rnt.moi.gov.kw/esrv/VisaStat.do?lang=arb#mobSec>"
                  },
                  {
                    "line": 84,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-enquire.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/117>"
                  },
                  {
                    "line": 85,
                    "text": "استعلام عن <https://www.moi.gov.kw/main/eservices/residence/procedures/117>"
                  },
                  {
                    "line": 86,
                    "text": "تعديل الاسم اللاتيني <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=LN>"
                  },
                  {
                    "line": 87,
                    "text": "نقل معلومات الجواز <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=PD>"
                  },
                  {
                    "line": 88,
                    "text": "جاهزية نتيجة الفحص الطبي <https://www.moi.gov.kw/main/eservices/residence/health-check-status>"
                  },
                  {
                    "line": 89,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-eform.svg <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 90,
                    "text": "النماذج الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 91,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 92,
                    "text": "Ministerial Decree on the Regulation of the Residence Law قرار وزارى <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 93,
                    "text": "الإقامة للدراسة – مادة 23 )تجديد("
                  },
                  {
                    "line": 94,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"
                  },
                  {
                    "line": 95,
                    "text": "1. تعبئة نموذج طلب الإقامة المعد لذلك موقعا عليه من الجهة الحكومية التعليمية. 2. كتاب من الجهة الحكومية التعليمية مبينا بة مدة الإقامة المطلوبة. 3. عدد )2( صورة شخصية للمكفول. 4."
                  },
                  {
                    "line": 96,
                    "text": "جواز السفر الأصلي للمكفول. 5. شهادة الضمان الصحي."
                  },
                  {
                    "line": 97,
                    "text": "تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"
                  },
                  {
                    "line": 98,
                    "text": "السابق <javascript:history.go(-1);>"
                  },
                  {
                    "line": 99,
                    "text": "أرقام الطوارئ"
                  },
                  {
                    "line": 100,
                    "text": "×"
                  },
                  {
                    "line": 101,
                    "text": "الشرطة، الإسعاف و قوة الإطفاء"
                  },
                  {
                    "line": 102,
                    "text": "112"
                  },
                  {
                    "line": 103,
                    "text": "الدفاع المدني"
                  },
                  {
                    "line": 104,
                    "text": "1804000"
                  },
                  {
                    "line": 105,
                    "text": "إدارة الجرائم الإلكترونية"
                  },
                  {
                    "line": 106,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 107,
                    "text": "97283939 <https://wa.me/+96597283939>"
                  },
                  {
                    "line": 108,
                    "text": "إدارة العامة لحماية الأحداث"
                  },
                  {
                    "line": 109,
                    "text": "25589535"
                  },
                  {
                    "line": 110,
                    "text": "97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 111,
                    "text": "الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 112,
                    "text": "1884141"
                  },
                  {
                    "line": 113,
                    "text": "الإدارة العامة لخفر السواحل"
                  },
                  {
                    "line": 114,
                    "text": "1880888"
                  },
                  {
                    "line": 115,
                    "text": "الإدارة العامة للمرور"
                  },
                  {
                    "line": 116,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 117,
                    "text": "99324092 <https://wa.me/+96599324092>"
                  },
                  {
                    "line": 118,
                    "text": "الإدارة العامة للرقابة والتفتيش"
                  },
                  {
                    "line": 119,
                    "text": "25200334"
                  },
                  {
                    "line": 120,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 121,
                    "text": "25582960"
                  },
                  {
                    "line": 122,
                    "text": "25582961"
                  },
                  {
                    "line": 123,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 124,
                    "text": "97288200 <https://wa.me/+96597288200>"
                  },
                  {
                    "line": 125,
                    "text": "97288211 <https://wa.me/+96597288211>"
                  },
                  {
                    "line": 126,
                    "text": "إدارة حماية الآداب العامة ومكافحة الإتجار بالأشخاص"
                  },
                  {
                    "line": 127,
                    "text": "25589648"
                  },
                  {
                    "line": 128,
                    "text": "25589655"
                  },
                  {
                    "line": 129,
                    "text": "25589696"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 24555,
    "output_tokens": 7070,
    "total_tokens": 31625,
    "provider_total_tokens": 31625,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22552,
    "cache_write_input_tokens": 2002
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 48.960997633000034
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كل المعطيات. سأبني الملفّين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "study-lifecycle-v1",
              "expected_revision": 0,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "lifecycle.json",
                  "content": "{\n  \"entry\": {\n    \"source\": \"KW-MOI-STUDY-ENTRY\",\n    \"title\": \"سمة دخول للدراسة\",\n    \"passport_validity_years\": 2,\n    \"documents\": [\n      {\n        \"id\": \"ENTRY-DOC-1\",\n        \"label\": \"كتاب القبول من الجهة التعليمية\",\n        \"issuer\": \"الجامعة أو المعهد التطبيقي\",\n        \"carries_to_next_stage\": true,\n        \"note\": \"يُقدَّم عند طلب السمة؛ نسخته تنتقل مرجعاً لمرحلة الإقامة الأولى\"\n      },\n      {\n        \"id\": \"ENTRY-DOC-2\",\n        \"label\": \"نموذج طلب سمة الدخول\",\n        \"issuer\": \"وزارة الداخلية (نموذج معدّ)\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"نموذج خاص بالسمة؛ لا يُعاد استخدامه في مرحلة الإقامة\"\n      },\n      {\n        \"id\": \"ENTRY-DOC-3\",\n        \"label\": \"صورة جواز السفر (ساري لا يقل عن سنتين)\",\n        \"issuer\": \"جهة إصدار الجواز في بلد المكفول\",\n        \"carries_to_next_stage\": true,\n        \"note\": \"الجواز الأصلي وصورته ينتقلان إلى مرحلة الإقامة الأولى\"\n      }\n    ]\n  },\n  \"first\": {\n    \"source\": \"KW-MOI-STUDY-FIRST\",\n    \"title\": \"الإقامة للدراسة – مادة 23 (أول مرة)\",\n    \"foreign_record_validity_months\": 3,\n    \"photos\": 2,\n    \"documents\": [\n      {\n        \"id\": \"FIRST-DOC-1\",\n        \"label\": \"نموذج طلب الإقامة موقعاً من الجهة الكافلة\",\n        \"issuer\": \"وزارة الداخلية (نموذج معدّ) + توقيع الجهة الكافلة\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"نموذج جديد لكل مرحلة؛ لا يُنقل تلقائياً\"\n      },\n      {\n        \"id\": \"FIRST-DOC-2\",\n        \"label\": \"سمة الدخول الأصلية\",\n        \"issuer\": \"وزارة الداخلية الكويتية (صادرة في مرحلة ENTRY)\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"تُسلَّم للجهة ولا تعود؛ لا تنتقل إلى مرحلة التجديد\"\n      },\n      {\n        \"id\": \"FIRST-DOC-3\",\n        \"label\": \"كتاب الجهة التعليمية الحكومية مبيّناً مدة الإقامة المطلوبة\",\n        \"issuer\": \"الجهة الحكومية التعليمية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"يُجدَّد لكل مرحلة بمدة الإقامة المطلوبة آنذاك\"\n      },\n      {\n        \"id\": \"FIRST-DOC-4\",\n        \"label\": \"شهادة خلو من الأمراض (لائق صحياً – من الحاسب الآلي)\",\n        \"issuer\": \"وزارة الصحة الكويتية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"تُستخرج للمرحلة الأولى؛ لم تُذكر في التجديد\"\n      },\n      {\n        \"id\": \"FIRST-DOC-5\",\n        \"label\": \"عدد (2) صورة شخصية للمكفول\",\n        \"issuer\": \"المكفول\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"صور جديدة مطلوبة في كل مرحلة (الأولى والتجديد)\"\n      },\n      {\n        \"id\": \"FIRST-DOC-6\",\n        \"label\": \"جواز السفر الأصلي للمكفول\",\n        \"issuer\": \"جهة إصدار الجواز في بلد المكفول\",\n        \"carries_to_next_stage\": true,\n        \"note\": \"الجواز ذاته ينتقل إلى مرحلة التجديد\"\n      },\n      {\n        \"id\": \"FIRST-DOC-7\",\n        \"label\": \"شهادة الضمان الصحي\",\n        \"issuer\": \"شركة التأمين / الجهة الكافلة\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"تُجدَّد بشهادة جديدة في مرحلة التجديد\"\n      },\n      {\n        \"id\": \"FIRST-DOC-8\",\n        \"label\": \"صحيفة الحالة الجنائية الأجنبية (صادرة من سلطات البلد ومصدقة من السفارة الكويتية – صالحة 3 أشهر من الإصدار)\",\n        \"issuer\": \"سلطات بلد المكفول + تصديق السفارة الكويتية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"محددة بصلاحية 3 أشهر من تاريخ الإصدار؛ لا تنتقل تلقائياً\"\n      },\n      {\n        \"id\": \"FIRST-DOC-9\",\n        \"label\": \"صحيفة الحالة الجنائية الكويتية (من الحاسب الآلي)\",\n        \"issuer\": \"الجهات الكويتية المختصة\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"لم تُذكر في التجديد؛ لا تنتقل تلقائياً\"\n      }\n    ]\n  },\n  \"renewal\": {\n    \"source\": \"KW-MOI-STUDY-RENEW\",\n    \"title\": \"الإقامة للدراسة – مادة 23 (تجديد)\",\n    \"photos\": 2,\n    \"documents\": [\n      {\n        \"id\": \"RENEW-DOC-1\",\n        \"label\": \"نموذج طلب الإقامة موقعاً من الجهة الحكومية التعليمية\",\n        \"issuer\": \"وزارة الداخلية (نموذج معدّ) + توقيع الجهة الحكومية التعليمية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"في التجديد يُوقَّع من الجهة الحكومية التعليمية تحديداً؛ يختلف عن مرحلة الإقامة الأولى التي يُوقَّع فيها من الجهة الكافلة\"\n      },\n      {\n        \"id\": \"RENEW-DOC-2\",\n        \"label\": \"كتاب الجهة الحكومية التعليمية مبيّناً مدة الإقامة المطلوبة\",\n        \"issuer\": \"الجهة الحكومية التعليمية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"يُجدَّد لكل دورة تجديد\"\n      },\n      {\n        \"id\": \"RENEW-DOC-3\",\n        \"label\": \"عدد (2) صورة شخصية للمكفول\",\n        \"issuer\": \"المكفول\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"صور جديدة في كل مرحلة\"\n      },\n      {\n        \"id\": \"RENEW-DOC-4\",\n        \"label\": \"جواز السفر الأصلي للمكفول\",\n        \"issuer\": \"جهة إصدار الجواز في بلد المكفول\",\n        \"carries_to_next_stage\": true,\n        \"note\": \"الجواز ذاته يستمر من المرحلة السابقة طالما هو ساري\"\n      },\n      {\n        \"id\": \"RENEW-DOC-5\",\n        \"label\": \"شهادة الضمان الصحي\",\n        \"issuer\": \"شركة التأمين / الجهة الكافلة\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"تُجدَّد مع كل دورة تجديد إقامة\"\n      }\n    ]\n  },\n  \"unknown_inputs\": {\n    \"admission\": null,\n    \"passport\": null,\n    \"entry_date\": null,\n    \"requested_duration\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N1\",\n      \"actor\": \"مقدّم الطلب + الجهة التعليمية\",\n      \"action\": \"تجهيز مستندات سمة الدخول (ENTRY-DOC-1, ENTRY-DOC-2, ENTRY-DOC-3)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N2\",\n      \"actor\": \"وزارة الداخلية الكويتية\",\n      \"action\": \"إصدار سمة الدخول للدراسة\",\n      \"requires\": [\"N1\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N3\",\n      \"actor\": \"مقدّم الطلب + الجهة الكافلة + الجهات الأجنبية والكويتية\",\n      \"action\": \"تجهيز مستندات الإقامة الأولى (FIRST-DOC-1 إلى FIRST-DOC-9)\",\n      \"requires\": [\"N2\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N4\",\n      \"actor\": \"وزارة الداخلية الكويتية – الإدارة العامة لشؤون الإقامة\",\n      \"action\": \"إصدار إقامة الدراسة لأول مرة (مادة 23)\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N5\",\n      \"actor\": \"مقدّم الطلب + الجهة الحكومية التعليمية\",\n      \"action\": \"تجهيز مستندات تجديد الإقامة (RENEW-DOC-1 إلى RENEW-DOC-5)\",\n      \"requires\": [\"N4\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N6\",\n      \"actor\": \"وزارة الداخلية الكويتية – الإدارة العامة لشؤون الإقامة\",\n      \"action\": \"تجديد إقامة الدراسة (مادة 23)\",\n      \"requires\": [\"N5\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة دورة حياة إقامة الدراسة – الكويت\n\n## المصادر\n- **سمة الدخول للدراسة**: وزارة الداخلية الكويتية – [KW-MOI-STUDY-ENTRY]\n- **الإقامة للدراسة أول مرة (مادة 23)**: وزارة الداخلية الكويتية – [KW-MOI-STUDY-FIRST]\n- **تجديد الإقامة للدراسة (مادة 23)**: وزارة الداخلية الكويتية – [KW-MOI-STUDY-RENEW]\n\n---\n\n## 1. المراحل الثلاث ومستنداتها\n\n### المرحلة الأولى: سمة الدخول للدراسة (ENTRY)\nتُقدَّم قبل دخول البلاد وتتطلب ثلاثة مستندات [KW-MOI-STUDY-ENTRY#p1:L95-L96]:\n\n| # | المستند | الجهة المُصدِرة | ينتقل إلى التالية؟ |\n|---|---------|----------------|--------------------|\n| 1 | كتاب قبول الطالب من الجهة التعليمية | جامعة الكويت أو جامعة خاصة أو معهد تطبيقي | ✅ نعم (مرجعاً) |\n| 2 | نموذج طلب سمة الدخول المعدّ لذلك | وزارة الداخلية (نموذج خاص بالسمة) | ❌ لا |\n| 3 | صورة جواز السفر ساري المفعول (لا تقل صلاحيته عن **سنتين**) | جهة إصدار جواز السفر في بلد المكفول | ✅ نعم (والأصل معه) |\n\n> **صلاحية الجواز**: تشترط البطاقة صراحةً أن تكون صلاحية جواز السفر لا تقل عن **سنتين** [KW-MOI-STUDY-ENTRY#p1:L95-L96].\n\n---\n\n### المرحلة الثانية: إقامة الدراسة – أول مرة (FIRST)\nتُقدَّم بعد الدخول. تستند إلى **مادة 23** من قانون الإقامة [KW-MOI-STUDY-FIRST#p1:L93-L93].\nتتطلب تسعة مستندات [KW-MOI-STUDY-FIRST#p1:L95-L97]:\n\n| # | المستند | الجهة المُصدِرة | ينتقل إلى التجديد؟ |\n|---|---------|----------------|--------------------|\n| 1 | نموذج طلب الإقامة **موقعاً من الجهة الكافلة** | وزارة الداخلية + الجهة الكافلة | ❌ لا (نموذج جديد لكل مرحلة) |\n| 2 | سمة الدخول الأصلية (التي دخل بها المكفول) | وزارة الداخلية الكويتية | ❌ لا (تُسلَّم ولا تُعاد) |\n| 3 | كتاب الجهة الحكومية التعليمية مبيّناً مدة الإقامة المطلوبة | الجهة الحكومية التعليمية | ❌ لا (يُجدَّد في كل مرحلة) |\n| 4 | شهادة خلو من الأمراض (لائق صحياً – من الحاسب الآلي) | وزارة الصحة الكويتية | ❌ لا (لم تُذكر في التجديد) |\n| 5 | عدد (2) صورة شخصية للمكفول | المكفول | ❌ لا (صور جديدة في كل مرحلة) |\n| 6 | جواز السفر الأصلي للمكفول | جهة إصدار الجواز في بلد المكفول | ✅ نعم |\n| 7 | شهادة الضمان الصحي | شركة التأمين / الجهة الكافلة | ❌ لا (تُجدَّد مع كل دورة) |\n| 8 | صحيفة الحالة الجنائية الأجنبية – مصدّقة من السفارة الكويتية (**صالحة 3 أشهر من الإصدار**) | سلطات بلد المكفول + تصديق السفارة الكويتية | ❌ لا (مقيّدة بصلاحية 3 أشهر) |\n| 9 | صحيفة الحالة الجنائية الكويتية (من الحاسب الآلي) | الجهات الكويتية المختصة | ❌ لا (لم تُذكر في التجديد) |\n\n---\n\n### المرحلة الثالثة: تجديد الإقامة للدراسة (RENEWAL)\nتستند أيضاً إلى **مادة 23** [KW-MOI-STUDY-RENEW#p1:L93-L93].\nتتطلب خمسة مستندات فقط [KW-MOI-STUDY-RENEW#p1:L95-L96]:\n\n| # | المستند | الجهة المُصدِرة |\n|---|---------|----------------|\n| 1 | نموذج طلب الإقامة **موقعاً من الجهة الحكومية التعليمية** | وزارة الداخلية + الجهة الحكومية التعليمية |\n| 2 | كتاب الجهة الحكومية التعليمية مبيّناً مدة الإقامة المطلوبة | الجهة الحكومية التعليمية |\n| 3 | عدد (2) صورة شخصية للمكفول | المكفول |\n| 4 | جواز السفر الأصلي للمكفول | جهة إصدار الجواز في بلد المكفول |\n| 5 | شهادة الضمان الصحي | شركة التأمين / الجهة الكافلة |\n\n---\n\n## 2. المستندات التي لا يصح نقلها تلقائياً بين المراحل\n\n### أ) صحيفة الحالة الجنائية الأجنبية\n- **السبب**: مقيّدة بصلاحية **ثلاثة أشهر من تاريخ الإصدار** [KW-MOI-STUDY-FIRST#p1:L96-L97].\n- **الجهة المُصدِرة**: سلطات بلد المكفول + **تصديق السفارة الكويتية**؛ لذا تتطلب إجراءَين من جهتَين مستقلتَين قبل كل استخدام.\n- **الانتقال**: ❌ مستحيل تلقائياً؛ يلزم استخراجها من جديد في كل مرحلة تتطلبها.\n\n### ب) شهادة خلو من الأمراض / شهادة الضمان الصحي\n- **شهادة خلو الأمراض** مطلوبة في المرحلة الأولى فقط؛ لم تُذكر في التجديد [KW-MOI-STUDY-FIRST#p1:L95-L96].\n- **شهادة الضمان الصحي** مطلوبة في كلتا مرحلتَي الإقامة [KW-MOI-STUDY-FIRST#p1:L96-L96] [KW-MOI-STUDY-RENEW#p1:L95-L96] وتُجدَّد مع كل دورة.\n\n### ج) سمة الدخول الأصلية\n- **الانتقال**: ❌ تُسلَّم في مرحلة الإقامة الأولى ولا تعود [KW-MOI-STUDY-FIRST#p1:L95-L95].\n\n### د) النماذج الرسمية وكتب الجهة التعليمية\n- كل نموذج طلب إقامة يُعدّ وفق المرحلة ويحمل توقيعاً مختلفاً؛ لا يُنقل.\n- كتب الجهة التعليمية تُحدَّد بمدة الإقامة المطلوبة في كل مرحلة؛ لا تُنقل تلقائياً.\n\n---\n\n## 3. اختلاف جهة التوقيع على نموذج الطلب\n\n| المرحلة | من يوقّع النموذج |\n|---------|------------------|\n| الإقامة أول مرة | **الجهة الكافلة** [KW-MOI-STUDY-FIRST#p1:L95-L95] |\n| تجديد الإقامة | **الجهة الحكومية التعليمية** [KW-MOI-STUDY-RENEW#p1:L95-L95] |\n\n> هذا الفارق جوهري: في التجديد يشترط أن يكون التوقيع من **الجهة الحكومية التعليمية** تحديداً، وليس من الجهة الكافلة بشكل عام كما في المرحلة الأولى.\n\n---\n\n## 4. المدخلات المجهولة (unknown_inputs)\nلم تُقدَّم وقائع عن طالب أو قبول أو تواريخ، لذا ظلّت القيم الأربعة التالية `null`:\n- `admission`: قرار القبول الفعلي للطالب\n- `passport`: تفاصيل جواز سفره\n- `entry_date`: تاريخ الدخول الفعلي\n- `requested_duration`: مدة الإقامة المطلوبة\n\n---\n\n## 5. مخطط الاعتماد (nodes)\n```\nN1 → N2 → N3 → N4 → N5 → N6\n```\n- **N1**: تجهيز مستندات سمة الدخول\n- **N2**: إصدار سمة الدخول (وزارة الداخلية)\n- **N3**: تجهيز مستندات الإقامة الأولى (يشترط N2 لأن سمة الدخول الأصلية مطلوبة)\n- **N4**: إصدار إقامة الدراسة أول مرة (وزارة الداخلية)\n- **N5**: تجهيز مستندات التجديد\n- **N6**: إصدار تجديد الإقامة (وزارة الداخلية)\n\nجميع العقد بحالة `planned` إذ لا توجد وقائع مقدَّمة.\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_I2s1I5ZH8pgqSvwBdFkGbJ",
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
        "inputTokens": 2002,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22552,
    "cacheReadInputTokens": 22552,
    "cacheWriteInputTokenCount": 2002,
    "cacheWriteInputTokens": 2002,
    "inputTokens": 1,
    "outputTokens": 7070,
    "serverToolUsage": {},
    "totalTokens": 31625
  },
  "metrics": {
    "latencyMs": 48112
  }
}
````

### Model text, verbatim

لديّ الآن كل المعطيات. سأبني الملفّين وأحفظهما معاً.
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

````json
[
  {
    "content": [
      {
        "text": "لديّ الآن كل المعطيات. سأبني الملفّين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "study-lifecycle-v1",
            "expected_revision": 0,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "lifecycle.json",
                "content": "{\n  \"entry\": {\n    \"source\": \"KW-MOI-STUDY-ENTRY\",\n    \"title\": \"سمة دخول للدراسة\",\n    \"passport_validity_years\": 2,\n    \"documents\": [\n      {\n        \"id\": \"ENTRY-DOC-1\",\n        \"label\": \"كتاب القبول من الجهة التعليمية\",\n        \"issuer\": \"الجامعة أو المعهد التطبيقي\",\n        \"carries_to_next_stage\": true,\n        \"note\": \"يُقدَّم عند طلب السمة؛ نسخته تنتقل مرجعاً لمرحلة الإقامة الأولى\"\n      },\n      {\n        \"id\": \"ENTRY-DOC-2\",\n        \"label\": \"نموذج طلب سمة الدخول\",\n        \"issuer\": \"وزارة الداخلية (نموذج معدّ)\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"نموذج خاص بالسمة؛ لا يُعاد استخدامه في مرحلة الإقامة\"\n      },\n      {\n        \"id\": \"ENTRY-DOC-3\",\n        \"label\": \"صورة جواز السفر (ساري لا يقل عن سنتين)\",\n        \"issuer\": \"جهة إصدار الجواز في بلد المكفول\",\n        \"carries_to_next_stage\": true,\n        \"note\": \"الجواز الأصلي وصورته ينتقلان إلى مرحلة الإقامة الأولى\"\n      }\n    ]\n  },\n  \"first\": {\n    \"source\": \"KW-MOI-STUDY-FIRST\",\n    \"title\": \"الإقامة للدراسة – مادة 23 (أول مرة)\",\n    \"foreign_record_validity_months\": 3,\n    \"photos\": 2,\n    \"documents\": [\n      {\n        \"id\": \"FIRST-DOC-1\",\n        \"label\": \"نموذج طلب الإقامة موقعاً من الجهة الكافلة\",\n        \"issuer\": \"وزارة الداخلية (نموذج معدّ) + توقيع الجهة الكافلة\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"نموذج جديد لكل مرحلة؛ لا يُنقل تلقائياً\"\n      },\n      {\n        \"id\": \"FIRST-DOC-2\",\n        \"label\": \"سمة الدخول الأصلية\",\n        \"issuer\": \"وزارة الداخلية الكويتية (صادرة في مرحلة ENTRY)\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"تُسلَّم للجهة ولا تعود؛ لا تنتقل إلى مرحلة التجديد\"\n      },\n      {\n        \"id\": \"FIRST-DOC-3\",\n        \"label\": \"كتاب الجهة التعليمية الحكومية مبيّناً مدة الإقامة المطلوبة\",\n        \"issuer\": \"الجهة الحكومية التعليمية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"يُجدَّد لكل مرحلة بمدة الإقامة المطلوبة آنذاك\"\n      },\n      {\n        \"id\": \"FIRST-DOC-4\",\n        \"label\": \"شهادة خلو من الأمراض (لائق صحياً – من الحاسب الآلي)\",\n        \"issuer\": \"وزارة الصحة الكويتية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"تُستخرج للمرحلة الأولى؛ لم تُذكر في التجديد\"\n      },\n      {\n        \"id\": \"FIRST-DOC-5\",\n        \"label\": \"عدد (2) صورة شخصية للمكفول\",\n        \"issuer\": \"المكفول\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"صور جديدة مطلوبة في كل مرحلة (الأولى والتجديد)\"\n      },\n      {\n        \"id\": \"FIRST-DOC-6\",\n        \"label\": \"جواز السفر الأصلي للمكفول\",\n        \"issuer\": \"جهة إصدار الجواز في بلد المكفول\",\n        \"carries_to_next_stage\": true,\n        \"note\": \"الجواز ذاته ينتقل إلى مرحلة التجديد\"\n      },\n      {\n        \"id\": \"FIRST-DOC-7\",\n        \"label\": \"شهادة الضمان الصحي\",\n        \"issuer\": \"شركة التأمين / الجهة الكافلة\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"تُجدَّد بشهادة جديدة في مرحلة التجديد\"\n      },\n      {\n        \"id\": \"FIRST-DOC-8\",\n        \"label\": \"صحيفة الحالة الجنائية الأجنبية (صادرة من سلطات البلد ومصدقة من السفارة الكويتية – صالحة 3 أشهر من الإصدار)\",\n        \"issuer\": \"سلطات بلد المكفول + تصديق السفارة الكويتية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"محددة بصلاحية 3 أشهر من تاريخ الإصدار؛ لا تنتقل تلقائياً\"\n      },\n      {\n        \"id\": \"FIRST-DOC-9\",\n        \"label\": \"صحيفة الحالة الجنائية الكويتية (من الحاسب الآلي)\",\n        \"issuer\": \"الجهات الكويتية المختصة\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"لم تُذكر في التجديد؛ لا تنتقل تلقائياً\"\n      }\n    ]\n  },\n  \"renewal\": {\n    \"source\": \"KW-MOI-STUDY-RENEW\",\n    \"title\": \"الإقامة للدراسة – مادة 23 (تجديد)\",\n    \"photos\": 2,\n    \"documents\": [\n      {\n        \"id\": \"RENEW-DOC-1\",\n        \"label\": \"نموذج طلب الإقامة موقعاً من الجهة الحكومية التعليمية\",\n        \"issuer\": \"وزارة الداخلية (نموذج معدّ) + توقيع الجهة الحكومية التعليمية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"في التجديد يُوقَّع من الجهة الحكومية التعليمية تحديداً؛ يختلف عن مرحلة الإقامة الأولى التي يُوقَّع فيها من الجهة الكافلة\"\n      },\n      {\n        \"id\": \"RENEW-DOC-2\",\n        \"label\": \"كتاب الجهة الحكومية التعليمية مبيّناً مدة الإقامة المطلوبة\",\n        \"issuer\": \"الجهة الحكومية التعليمية\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"يُجدَّد لكل دورة تجديد\"\n      },\n      {\n        \"id\": \"RENEW-DOC-3\",\n        \"label\": \"عدد (2) صورة شخصية للمكفول\",\n        \"issuer\": \"المكفول\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"صور جديدة في كل مرحلة\"\n      },\n      {\n        \"id\": \"RENEW-DOC-4\",\n        \"label\": \"جواز السفر الأصلي للمكفول\",\n        \"issuer\": \"جهة إصدار الجواز في بلد المكفول\",\n        \"carries_to_next_stage\": true,\n        \"note\": \"الجواز ذاته يستمر من المرحلة السابقة طالما هو ساري\"\n      },\n      {\n        \"id\": \"RENEW-DOC-5\",\n        \"label\": \"شهادة الضمان الصحي\",\n        \"issuer\": \"شركة التأمين / الجهة الكافلة\",\n        \"carries_to_next_stage\": false,\n        \"note\": \"تُجدَّد مع كل دورة تجديد إقامة\"\n      }\n    ]\n  },\n  \"unknown_inputs\": {\n    \"admission\": null,\n    \"passport\": null,\n    \"entry_date\": null,\n    \"requested_duration\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N1\",\n      \"actor\": \"مقدّم الطلب + الجهة التعليمية\",\n      \"action\": \"تجهيز مستندات سمة الدخول (ENTRY-DOC-1, ENTRY-DOC-2, ENTRY-DOC-3)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N2\",\n      \"actor\": \"وزارة الداخلية الكويتية\",\n      \"action\": \"إصدار سمة الدخول للدراسة\",\n      \"requires\": [\"N1\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N3\",\n      \"actor\": \"مقدّم الطلب + الجهة الكافلة + الجهات الأجنبية والكويتية\",\n      \"action\": \"تجهيز مستندات الإقامة الأولى (FIRST-DOC-1 إلى FIRST-DOC-9)\",\n      \"requires\": [\"N2\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N4\",\n      \"actor\": \"وزارة الداخلية الكويتية – الإدارة العامة لشؤون الإقامة\",\n      \"action\": \"إصدار إقامة الدراسة لأول مرة (مادة 23)\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N5\",\n      \"actor\": \"مقدّم الطلب + الجهة الحكومية التعليمية\",\n      \"action\": \"تجهيز مستندات تجديد الإقامة (RENEW-DOC-1 إلى RENEW-DOC-5)\",\n      \"requires\": [\"N4\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N6\",\n      \"actor\": \"وزارة الداخلية الكويتية – الإدارة العامة لشؤون الإقامة\",\n      \"action\": \"تجديد إقامة الدراسة (مادة 23)\",\n      \"requires\": [\"N5\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة دورة حياة إقامة الدراسة – الكويت\n\n## المصادر\n- **سمة الدخول للدراسة**: وزارة الداخلية الكويتية – [KW-MOI-STUDY-ENTRY]\n- **الإقامة للدراسة أول مرة (مادة 23)**: وزارة الداخلية الكويتية – [KW-MOI-STUDY-FIRST]\n- **تجديد الإقامة للدراسة (مادة 23)**: وزارة الداخلية الكويتية – [KW-MOI-STUDY-RENEW]\n\n---\n\n## 1. المراحل الثلاث ومستنداتها\n\n### المرحلة الأولى: سمة الدخول للدراسة (ENTRY)\nتُقدَّم قبل دخول البلاد وتتطلب ثلاثة مستندات [KW-MOI-STUDY-ENTRY#p1:L95-L96]:\n\n| # | المستند | الجهة المُصدِرة | ينتقل إلى التالية؟ |\n|---|---------|----------------|--------------------|\n| 1 | كتاب قبول الطالب من الجهة التعليمية | جامعة الكويت أو جامعة خاصة أو معهد تطبيقي | ✅ نعم (مرجعاً) |\n| 2 | نموذج طلب سمة الدخول المعدّ لذلك | وزارة الداخلية (نموذج خاص بالسمة) | ❌ لا |\n| 3 | صورة جواز السفر ساري المفعول (لا تقل صلاحيته عن **سنتين**) | جهة إصدار جواز السفر في بلد المكفول | ✅ نعم (والأصل معه) |\n\n> **صلاحية الجواز**: تشترط البطاقة صراحةً أن تكون صلاحية جواز السفر لا تقل عن **سنتين** [KW-MOI-STUDY-ENTRY#p1:L95-L96].\n\n---\n\n### المرحلة الثانية: إقامة الدراسة – أول مرة (FIRST)\nتُقدَّم بعد الدخول. تستند إلى **مادة 23** من قانون الإقامة [KW-MOI-STUDY-FIRST#p1:L93-L93].\nتتطلب تسعة مستندات [KW-MOI-STUDY-FIRST#p1:L95-L97]:\n\n| # | المستند | الجهة المُصدِرة | ينتقل إلى التجديد؟ |\n|---|---------|----------------|--------------------|\n| 1 | نموذج طلب الإقامة **موقعاً من الجهة الكافلة** | وزارة الداخلية + الجهة الكافلة | ❌ لا (نموذج جديد لكل مرحلة) |\n| 2 | سمة الدخول الأصلية (التي دخل بها المكفول) | وزارة الداخلية الكويتية | ❌ لا (تُسلَّم ولا تُعاد) |\n| 3 | كتاب الجهة الحكومية التعليمية مبيّناً مدة الإقامة المطلوبة | الجهة الحكومية التعليمية | ❌ لا (يُجدَّد في كل مرحلة) |\n| 4 | شهادة خلو من الأمراض (لائق صحياً – من الحاسب الآلي) | وزارة الصحة الكويتية | ❌ لا (لم تُذكر في التجديد) |\n| 5 | عدد (2) صورة شخصية للمكفول | المكفول | ❌ لا (صور جديدة في كل مرحلة) |\n| 6 | جواز السفر الأصلي للمكفول | جهة إصدار الجواز في بلد المكفول | ✅ نعم |\n| 7 | شهادة الضمان الصحي | شركة التأمين / الجهة الكافلة | ❌ لا (تُجدَّد مع كل دورة) |\n| 8 | صحيفة الحالة الجنائية الأجنبية – مصدّقة من السفارة الكويتية (**صالحة 3 أشهر من الإصدار**) | سلطات بلد المكفول + تصديق السفارة الكويتية | ❌ لا (مقيّدة بصلاحية 3 أشهر) |\n| 9 | صحيفة الحالة الجنائية الكويتية (من الحاسب الآلي) | الجهات الكويتية المختصة | ❌ لا (لم تُذكر في التجديد) |\n\n---\n\n### المرحلة الثالثة: تجديد الإقامة للدراسة (RENEWAL)\nتستند أيضاً إلى **مادة 23** [KW-MOI-STUDY-RENEW#p1:L93-L93].\nتتطلب خمسة مستندات فقط [KW-MOI-STUDY-RENEW#p1:L95-L96]:\n\n| # | المستند | الجهة المُصدِرة |\n|---|---------|----------------|\n| 1 | نموذج طلب الإقامة **موقعاً من الجهة الحكومية التعليمية** | وزارة الداخلية + الجهة الحكومية التعليمية |\n| 2 | كتاب الجهة الحكومية التعليمية مبيّناً مدة الإقامة المطلوبة | الجهة الحكومية التعليمية |\n| 3 | عدد (2) صورة شخصية للمكفول | المكفول |\n| 4 | جواز السفر الأصلي للمكفول | جهة إصدار الجواز في بلد المكفول |\n| 5 | شهادة الضمان الصحي | شركة التأمين / الجهة الكافلة |\n\n---\n\n## 2. المستندات التي لا يصح نقلها تلقائياً بين المراحل\n\n### أ) صحيفة الحالة الجنائية الأجنبية\n- **السبب**: مقيّدة بصلاحية **ثلاثة أشهر من تاريخ الإصدار** [KW-MOI-STUDY-FIRST#p1:L96-L97].\n- **الجهة المُصدِرة**: سلطات بلد المكفول + **تصديق السفارة الكويتية**؛ لذا تتطلب إجراءَين من جهتَين مستقلتَين قبل كل استخدام.\n- **الانتقال**: ❌ مستحيل تلقائياً؛ يلزم استخراجها من جديد في كل مرحلة تتطلبها.\n\n### ب) شهادة خلو من الأمراض / شهادة الضمان الصحي\n- **شهادة خلو الأمراض** مطلوبة في المرحلة الأولى فقط؛ لم تُذكر في التجديد [KW-MOI-STUDY-FIRST#p1:L95-L96].\n- **شهادة الضمان الصحي** مطلوبة في كلتا مرحلتَي الإقامة [KW-MOI-STUDY-FIRST#p1:L96-L96] [KW-MOI-STUDY-RENEW#p1:L95-L96] وتُجدَّد مع كل دورة.\n\n### ج) سمة الدخول الأصلية\n- **الانتقال**: ❌ تُسلَّم في مرحلة الإقامة الأولى ولا تعود [KW-MOI-STUDY-FIRST#p1:L95-L95].\n\n### د) النماذج الرسمية وكتب الجهة التعليمية\n- كل نموذج طلب إقامة يُعدّ وفق المرحلة ويحمل توقيعاً مختلفاً؛ لا يُنقل.\n- كتب الجهة التعليمية تُحدَّد بمدة الإقامة المطلوبة في كل مرحلة؛ لا تُنقل تلقائياً.\n\n---\n\n## 3. اختلاف جهة التوقيع على نموذج الطلب\n\n| المرحلة | من يوقّع النموذج |\n|---------|------------------|\n| الإقامة أول مرة | **الجهة الكافلة** [KW-MOI-STUDY-FIRST#p1:L95-L95] |\n| تجديد الإقامة | **الجهة الحكومية التعليمية** [KW-MOI-STUDY-RENEW#p1:L95-L95] |\n\n> هذا الفارق جوهري: في التجديد يشترط أن يكون التوقيع من **الجهة الحكومية التعليمية** تحديداً، وليس من الجهة الكافلة بشكل عام كما في المرحلة الأولى.\n\n---\n\n## 4. المدخلات المجهولة (unknown_inputs)\nلم تُقدَّم وقائع عن طالب أو قبول أو تواريخ، لذا ظلّت القيم الأربعة التالية `null`:\n- `admission`: قرار القبول الفعلي للطالب\n- `passport`: تفاصيل جواز سفره\n- `entry_date`: تاريخ الدخول الفعلي\n- `requested_duration`: مدة الإقامة المطلوبة\n\n---\n\n## 5. مخطط الاعتماد (nodes)\n```\nN1 → N2 → N3 → N4 → N5 → N6\n```\n- **N1**: تجهيز مستندات سمة الدخول\n- **N2**: إصدار سمة الدخول (وزارة الداخلية)\n- **N3**: تجهيز مستندات الإقامة الأولى (يشترط N2 لأن سمة الدخول الأصلية مطلوبة)\n- **N4**: إصدار إقامة الدراسة أول مرة (وزارة الداخلية)\n- **N5**: تجهيز مستندات التجديد\n- **N6**: إصدار تجديد الإقامة (وزارة الداخلية)\n\nجميع العقد بحالة `planned` إذ لا توجد وقائع مقدَّمة.\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_I2s1I5ZH8pgqSvwBdFkGbJ",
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
          "toolUseId": "tooluse_I2s1I5ZH8pgqSvwBdFkGbJ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/lifecycle.json",
                    "sha256": "f1b993ef745d9a02fc94d6df5c6b6ba900fb0d2c2d55d50202373371e1efc320",
                    "bytes": 8432
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "2980e0ce773d77240cb78637cce591cb7a6861018cc377f4e4460e3ad5ebb4c1",
                    "bytes": 8057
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48748,
    "output_tokens": 1061,
    "total_tokens": 49809,
    "provider_total_tokens": 49809,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24554,
    "cache_write_input_tokens": 24193
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 13.032117474000074
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكّد الحفظ بنجاح. إليك ملخصاً كاملاً:\n\n---\n\n## ✅ الملفات المحفوظة\n\n| الملف | المسار المحلي |\n|-------|--------------|\n| `lifecycle.json` | `bundle/revision-1/lifecycle.json` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n## شرح ما تم بناؤه (استناداً إلى الوثائق)\n\n### المرحلة الأولى – سمة الدخول (ENTRY)\nتتضمن ثلاثة مستندات [KW-MOI-STUDY-ENTRY#p1:L95-L96]:\n- كتاب القبول من الجهة التعليمية → **ينتقل مرجعاً** للمرحلة التالية\n- نموذج طلب السمة (خاص بالسمة فقط) → **لا ينتقل**\n- صورة جواز السفر ساري لا تقل صلاحيته عن **سنتين** → **ينتقل** (والأصل معه)\n\nالقيمة `passport_validity_years: 2` مستخرجة حرفياً من النص [KW-MOI-STUDY-ENTRY#p1:L95-L96].\n\n---\n\n### المرحلة الثانية – الإقامة أول مرة (FIRST)\nتشمل 9 مستندات بموجب **مادة 23** [KW-MOI-STUDY-FIRST#p1:L93-L97]:\n- `foreign_record_validity_months: 3` ← صحيفة الحالة الجنائية الأجنبية صالحة 3 أشهر من الإصدار [KW-MOI-STUDY-FIRST#p1:L96-L97]\n- `photos: 2` ← عدد (2) صورة شخصية [KW-MOI-STUDY-FIRST#p1:L95-L96]\n- سمة الدخول الأصلية: **لا تنتقل** (تُسلَّم ولا تُعاد) [KW-MOI-STUDY-FIRST#p1:L95-L95]\n- الجواز الأصلي: **ينتقل** إلى التجديد\n\n---\n\n### المرحلة الثالثة – تجديد الإقامة (RENEWAL)\n5 مستندات فقط، **مادة 23** [KW-MOI-STUDY-RENEW#p1:L93-L96]:\n- `photos: 2` ← عدد (2) صورة شخصية جديدة [KW-MOI-STUDY-RENEW#p1:L95-L95]\n- سقطت من التجديد: صحيفة الحالة الجنائية (الأجنبية والكويتية)، وشهادة خلو الأمراض\n\n---\n\n### الفارق الجوهري في جهة التوقيع\n| المرحلة | من يوقّع النموذج |\n|---------|----------------|\n| الإقامة أول مرة | **الجهة الكافلة** [KW-MOI-STUDY-FIRST#p1:L95-L95] |\n| تجديد الإقامة | **الجهة الحكومية التعليمية** تحديداً [KW-MOI-STUDY-RENEW#p1:L95-L95] |\n\n---\n\n### unknown_inputs\nلم تُقدَّم أي وقائع عن طالب أو قبول أو تواريخ، لذا ظلّت القيم الأربعة `null`: `admission`, `passport`, `entry_date`, `requested_duration`."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 24193,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24554,
    "cacheReadInputTokens": 24554,
    "cacheWriteInputTokenCount": 24193,
    "cacheWriteInputTokens": 24193,
    "inputTokens": 1,
    "outputTokens": 1061,
    "serverToolUsage": {},
    "totalTokens": 49809
  },
  "metrics": {
    "latencyMs": 12137
  }
}
```

### Model text, verbatim

تأكّد الحفظ بنجاح. إليك ملخصاً كاملاً:

---

## ✅ الملفات المحفوظة

| الملف | المسار المحلي |
|-------|--------------|
| `lifecycle.json` | `bundle/revision-1/lifecycle.json` |
| `review.md` | `bundle/revision-1/review.md` |

---

## شرح ما تم بناؤه (استناداً إلى الوثائق)

### المرحلة الأولى – سمة الدخول (ENTRY)
تتضمن ثلاثة مستندات [KW-MOI-STUDY-ENTRY#p1:L95-L96]:
- كتاب القبول من الجهة التعليمية → **ينتقل مرجعاً** للمرحلة التالية
- نموذج طلب السمة (خاص بالسمة فقط) → **لا ينتقل**
- صورة جواز السفر ساري لا تقل صلاحيته عن **سنتين** → **ينتقل** (والأصل معه)

القيمة `passport_validity_years: 2` مستخرجة حرفياً من النص [KW-MOI-STUDY-ENTRY#p1:L95-L96].

---

### المرحلة الثانية – الإقامة أول مرة (FIRST)
تشمل 9 مستندات بموجب **مادة 23** [KW-MOI-STUDY-FIRST#p1:L93-L97]:
- `foreign_record_validity_months: 3` ← صحيفة الحالة الجنائية الأجنبية صالحة 3 أشهر من الإصدار [KW-MOI-STUDY-FIRST#p1:L96-L97]
- `photos: 2` ← عدد (2) صورة شخصية [KW-MOI-STUDY-FIRST#p1:L95-L96]
- سمة الدخول الأصلية: **لا تنتقل** (تُسلَّم ولا تُعاد) [KW-MOI-STUDY-FIRST#p1:L95-L95]
- الجواز الأصلي: **ينتقل** إلى التجديد

---

### المرحلة الثالثة – تجديد الإقامة (RENEWAL)
5 مستندات فقط، **مادة 23** [KW-MOI-STUDY-RENEW#p1:L93-L96]:
- `photos: 2` ← عدد (2) صورة شخصية جديدة [KW-MOI-STUDY-RENEW#p1:L95-L95]
- سقطت من التجديد: صحيفة الحالة الجنائية (الأجنبية والكويتية)، وشهادة خلو الأمراض

---

### الفارق الجوهري في جهة التوقيع
| المرحلة | من يوقّع النموذج |
|---------|----------------|
| الإقامة أول مرة | **الجهة الكافلة** [KW-MOI-STUDY-FIRST#p1:L95-L95] |
| تجديد الإقامة | **الجهة الحكومية التعليمية** تحديداً [KW-MOI-STUDY-RENEW#p1:L95-L95] |

---

### unknown_inputs
لم تُقدَّم أي وقائع عن طالب أو قبول أو تواريخ، لذا ظلّت القيم الأربعة `null`: `admission`, `passport`, `entry_date`, `requested_duration`.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 9,
    "user_turns": 0,
    "input_tokens": 163320,
    "output_tokens": 8554,
    "total_tokens": 171874,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 163320,
      "output_tokens": 8554,
      "total_tokens": 171874
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 122551,
      "cache_write_input_tokens": 40759,
      "output_tokens": 8554
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 122551,
      "cache_write_input_tokens": 40759,
      "output_tokens": 8554
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/lifecycle.json](artifacts/bundle/revision-1/lifecycle.json) — 8432 bytes; SHA-256 `f1b993ef745d9a02fc94d6df5c6b6ba900fb0d2c2d55d50202373371e1efc320`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8057 bytes; SHA-256 `2980e0ce773d77240cb78637cce591cb7a6861018cc377f4e4460e3ad5ebb4c1`.
