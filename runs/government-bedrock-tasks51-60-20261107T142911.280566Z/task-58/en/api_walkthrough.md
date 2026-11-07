# Exact Bedrock Converse walkthrough — GOV-TA-LB-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-009-ar",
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
    "interface_id": "government-document-workspace",
    "tool_language": "en",
    "error_message_language": "en",
    "tools_sha256": "0e477ebdd17622bf7d5f5d4be0ad5235332964a96f7d6219fa72cf1f1addf96a",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "b2c9c654e428eb1441f90fb3d89063fd3d4dc0f92fcc36df4df0468868b2195e",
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
        "text": "أعد خريطة مسارات لوفاة أجنبي وتحصيل نسخة عن وثيقة منفذة في لبنان. فرّق بين تسجيل وفاة جديدة داخل بيروت أو خارجها، وطلب نسخة من الخارج، وطلب نسخة عبر دائرة الإحصاء والميكروفيلم. لا توجد واقعة وفاة أو هوية أو تاريخ معطى. احفظ result.json بمفاتيح registration,abroad_copy,archive_copy,fee_scope,nodes,unknown_inputs. registration يحتوي beirut_published_days,delay_threshold_days أعداداً وsyrian_or_understudy_passport_substitution قيمة منطقية. archive_copy يحتوي application_stamp_lbp,document_stamp_lbp,one_request_one_copy_stamp_total_lbp,with_number_and_date_minutes أعداداً وwithout_number_and_date_minutes رقماً أو null بحسب المنشور. fee_scope يشرح اختلاف رسوم الصفحتين وحدود تطبيق الأرقام القديمة وعدم خلطها. unknown_inputs يحتوي nationality,event_place,event_date,document_number,execution_date,applicant_authority بقيم null. اكتب review.md بالمرفقات والجهات وقنوات الطلب والمراجعة وحدود المدد. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus=\"planned\". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8734,
    "output_tokens": 55,
    "total_tokens": 8789,
    "provider_total_tokens": 8789,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 743
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.031014989999676
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بمطالعة الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_VsXDQxnF7IZpY5p1Mu68tf",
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
        "inputTokens": 743,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 743,
    "cacheWriteInputTokens": 743,
    "inputTokens": 3,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 8789
  },
  "metrics": {
    "latencyMs": 1138
  }
}
```

### Model text, verbatim

سأبدأ بمطالعة الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بمطالعة الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_VsXDQxnF7IZpY5p1Mu68tf",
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
          "toolUseId": "tooluse_VsXDQxnF7IZpY5p1Mu68tf",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-DGCS-FOREIGN",
                    "title": "دائرة وقوعات الأجانب",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:08:02.447318+00:00",
                    "sha256": "8c22e5a0648182f784545bdcab47ae45b3b994077032123f7881e3a7131df104",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      160
                    ]
                  },
                  {
                    "document_id": "LB-DGCS-ARCHIVE",
                    "title": "دائرة الإحصاء والميكروفيلم — نسخ الوثائق المنفذة",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:08:03.391738+00:00",
                    "sha256": "8e82655549b588d15bdf9c8e5b4680905703771d2e8b01a81d39432b01ce10bb",
                    "publication_date": null,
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
    "input_tokens": 9165,
    "output_tokens": 54,
    "total_tokens": 9219,
    "provider_total_tokens": 9219,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8731,
    "cache_write_input_tokens": 433
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6198282350014779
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
              "document_id": "LB-DGCS-FOREIGN"
            },
            "name": "read_document",
            "toolUseId": "tooluse_tGh4jne4ltA5RQfajtHOHw",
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
        "inputTokens": 433,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8731,
    "cacheReadInputTokens": 8731,
    "cacheWriteInputTokenCount": 433,
    "cacheWriteInputTokens": 433,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 9219
  },
  "metrics": {
    "latencyMs": 958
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
            "document_id": "LB-DGCS-FOREIGN"
          },
          "name": "read_document",
          "toolUseId": "tooluse_tGh4jne4ltA5RQfajtHOHw",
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
          "toolUseId": "tooluse_tGh4jne4ltA5RQfajtHOHw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN",
                  "title": "دائرة وقوعات الأجانب",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:08:02.447318+00:00",
                  "sha256": "8c22e5a0648182f784545bdcab47ae45b3b994077032123f7881e3a7131df104",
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
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 13454,
    "output_tokens": 92,
    "total_tokens": 13546,
    "provider_total_tokens": 13546,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9164,
    "cache_write_input_tokens": 4289
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.224328713000432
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
              "document_id": "LB-DGCS-FOREIGN",
              "start_line": 81,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_C91MdcxMELcRaBExrSR2qB",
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
        "inputTokens": 4289,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9164,
    "cacheReadInputTokens": 9164,
    "cacheWriteInputTokenCount": 4289,
    "cacheWriteInputTokens": 4289,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 13546
  },
  "metrics": {
    "latencyMs": 1531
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
            "document_id": "LB-DGCS-FOREIGN",
            "start_line": 81,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_C91MdcxMELcRaBExrSR2qB",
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
          "toolUseId": "tooluse_C91MdcxMELcRaBExrSR2qB",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN",
                  "title": "دائرة وقوعات الأجانب",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:08:02.447318+00:00",
                  "sha256": "8c22e5a0648182f784545bdcab47ae45b3b994077032123f7881e3a7131df104",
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
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 18603,
    "output_tokens": 54,
    "total_tokens": 18657,
    "provider_total_tokens": 18657,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13453,
    "cache_write_input_tokens": 5149
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7721279420002247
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
              "document_id": "LB-DGCS-ARCHIVE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_VwRt2ZS9eGOgrXbMX7wZb8",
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
        "inputTokens": 5149,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13453,
    "cacheReadInputTokens": 13453,
    "cacheWriteInputTokenCount": 5149,
    "cacheWriteInputTokens": 5149,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 18657
  },
  "metrics": {
    "latencyMs": 1162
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
            "document_id": "LB-DGCS-ARCHIVE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_VwRt2ZS9eGOgrXbMX7wZb8",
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
          "toolUseId": "tooluse_VwRt2ZS9eGOgrXbMX7wZb8",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-ARCHIVE",
                  "title": "دائرة الإحصاء والميكروفيلم — نسخ الوثائق المنفذة",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:08:03.391738+00:00",
                  "sha256": "8e82655549b588d15bdf9c8e5b4680905703771d2e8b01a81d39432b01ce10bb",
                  "publication_date": null,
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
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1>"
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
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1>"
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
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1>"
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
                    "text": "دائرة الاحصاء والميكروفيلم"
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
                    "text": "دائرة الاحصاء والميكروفيلم"
                  },
                  {
                    "line": 28,
                    "text": "دائرة الاحصاء والميكروفيلم"
                  },
                  {
                    "line": 29,
                    "text": "طلب نسخة عن وثائق منفذة (ولادة، زواج، طلاق، وفاة، تبديل مكان)"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "طلب من صاحب العلاقة مصدق من المختار محول من قبل مأمور النفوس وعليه رقم وتاريخ الوثيقة المطلوبة (وفي حال تعذر ضم رقم وتاريخ الوثيقة ضم الهوية القديمة و/أو هوية الوالدة القديمة، و/أو"
                  },
                  {
                    "line": 32,
                    "text": "هوية أحد الأخوة القديمة)."
                  },
                  {
                    "line": 33,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 34,
                    "text": "<table>"
                  },
                  {
                    "line": 35,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 36,
                    "text": "<tr><td>يقدم الطلب إلى مأمور النفوس المختص الذي يحيله إلى دائرة الإحصاء: إما بالبريد الرسمي، أو بيد صاحب العلاقة أو بيد وكيله القانوني. تصل المعاملة إلى دائرة الإحصاء حيث تسجل"
                  },
                  {
                    "line": 37,
                    "text": "وتعطى رقماً. في حال وجود رقم وتاريخ تنفيذ الوثيقة، تعطى النسخة فوراً للمستدعي صاحب العلاقة أو وكيله القانوني. في حال ورودها بالبريد الرسمي، يعاد إرسالها إلى مرجعها الأساسي الذي"
                  },
                  {
                    "line": 38,
                    "text": "وردت منه</td><td>15دقيقة في حال وجود رقم وتاريخ تنفيذ الوثيقة.</td><td>طابع مالي بقيمة 100 ألف ل.ل. على الطلب. طابع مالي بقيمة 100 ألف ل.ل.على الوثيقة.</td></tr>"
                  },
                  {
                    "line": 39,
                    "text": "</table>"
                  },
                  {
                    "line": 40,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 41,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 42,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 43,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1>"
                  },
                  {
                    "line": 44,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 45,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 46,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 47,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 48,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 49,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 50,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 51,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 52,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 53,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 54,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 55,
                    "text": "كل الحقوق محفوظة."
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 21097,
    "output_tokens": 5769,
    "total_tokens": 26866,
    "provider_total_tokens": 26866,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18602,
    "cache_write_input_tokens": 2494
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 48.98526885600222
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن لديّ كامل المعلومات. سأبني الملفين."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "foreign-death-roadmap-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"registration\": {\n    \"beirut_published_days\": 1,\n    \"delay_threshold_days\": 45,\n    \"syrian_or_understudy_passport_substitution\": true\n  },\n  \"abroad_copy\": {\n    \"channel_from_abroad\": \"السفارة اللبنانية في بلد الإقامة أو البعثة الدبلوماسية لبلد المتوفى في لبنان\",\n    \"minimum_info_required\": \"صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل\",\n    \"source\": \"LB-DGCS-FOREIGN#p1:L36-L38\"\n  },\n  \"archive_copy\": {\n    \"application_stamp_lbp\": 100000,\n    \"document_stamp_lbp\": 100000,\n    \"one_request_one_copy_stamp_total_lbp\": 200000,\n    \"with_number_and_date_minutes\": 15,\n    \"without_number_and_date_minutes\": null,\n    \"source\": \"LB-DGCS-ARCHIVE#p1:L35-L38\"\n  },\n  \"fee_scope\": {\n    \"description\": \"رسوم دائرة الإحصاء والميكروفيلم تتكوّن من طابعَين ماليَّين مستقلَّين: 100,000 ل.ل. على الطلب + 100,000 ل.ل. على الوثيقة = 200,000 ل.ل. إجمالاً لكل طلب-نسخة. هذه الأرقام ظهرت في نشرة موقع المديرية العامة للأحوال الشخصية المحتجزة؛ هي قيم مالية قديمة لا تُخلط مع رسوم تسجيل واقعة الوفاة الأصلية (1,000 ل.ل. على كل مستند ثبوتي + غرامة تأخير). رسوم تسجيل الوفاة في دائرة وقوعات الأجانب منشورة بقيم مختلفة (طابع 1,000 ل.ل. / مستند ثبوتي، وغرامة 5,000-10,000 ل.ل. للوفيات قبل 29/12/1997، وغرامة 100,000 ل.ل. لتجاوز 45 يوماً للوفيات بعد ذلك التاريخ). لا يجوز تطبيق سقف الغرامة القديم على وفيات ما بعد 29/12/1997. مصدر الرسوم: LB-DGCS-FOREIGN#p1:L44-L45 وLB-DGCS-ARCHIVE#p1:L38-L38.\",\n    \"registration_fee_per_supporting_doc_lbp\": 1000,\n    \"late_penalty_pre_1997_range_lbp\": \"5000-10000\",\n    \"late_penalty_post_1997_lbp\": 100000,\n    \"late_threshold_days\": 45,\n    \"cutoff_date\": \"1997-12-29\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"أسرة المتوفى / صاحب العلاقة\",\n      \"action\": \"تجهيز وثيقة الوفاة: تنظيمها وتصديقها من مختار المحلة وتوقيعها من شاهدين والطبيب فاحص الجثة (عند وجوده)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"أسرة المتوفى / صاحب العلاقة\",\n      \"action\": \"تجهيز المستندات الداعمة: (أ) صورة جواز سفر المتوفى — أو مطابقة القيد بديلاً إن كان المتوفى سوري التبعية أو من جنسية قيد الدرس؛ (ب) إفادة من السفارة المختصة بقيوده ووضعه العائلي\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03-BEIRUT\",\n      \"actor\": \"صاحب العلاقة\",\n      \"action\": \"[مسار بيروت] تقديم الملف إلى دائرة وقوعات الأجانب — وزارة الداخلية، الحمراء-الصنائع — إذا كانت الوفاة وقعت ضمن نطاق محافظة بيروت\",\n      \"requires\": [\"N01\", \"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03-OUTSIDE\",\n      \"actor\": \"صاحب العلاقة\",\n      \"action\": \"[مسار خارج بيروت] تقديم الملف إلى قلم النفوس أو قسم النفوس في المحافظة التي وقعت فيها الوفاة\",\n      \"requires\": [\"N01\", \"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"دائرة وقوعات الأجانب / قسم النفوس المحافظة\",\n      \"action\": \"تسجيل المعاملة في سجل الوارد، التدقيق، ثم التنفيذ. تحويل للمطابقة إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس\",\n      \"requires\": [\"N03-BEIRUT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"دائرة وقوعات الأجانب\",\n      \"action\": \"إحالة نسخة عن وثيقة الوفاة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس) لتنفيذها لدى تلك السلطات\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06-ABROAD\",\n      \"actor\": \"صاحب العلاقة من الخارج\",\n      \"action\": \"[مسار طلب النسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الدبلوماسية لبلد المتوفى في لبنان. تزويدها بصورة الوثيقة أو على الأقل تاريخ الوفاة بالتفصيل\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07-ARCHIVE-PREP\",\n      \"actor\": \"صاحب العلاقة\",\n      \"action\": \"[مسار دائرة الإحصاء والميكروفيلم] تحضير الطلب مصدقاً من المختار، محولاً من مأمور النفوس، مرفقاً برقم وتاريخ الوثيقة المطلوبة. إن تعذّر ذلك: ضمّ الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08-ARCHIVE-SUBMIT\",\n      \"actor\": \"صاحب العلاقة / وكيله القانوني / مأمور النفوس\",\n      \"action\": \"تقديم الطلب إلى مأمور النفوس المختص الذي يحيله إلى دائرة الإحصاء: إما بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني\",\n      \"requires\": [\"N07-ARCHIVE-PREP\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09-ARCHIVE-RECEIVE\",\n      \"actor\": \"دائرة الإحصاء والميكروفيلم\",\n      \"action\": \"استلام المعاملة وتسجيلها وإعطاؤها رقماً. إن وُجد رقم وتاريخ التنفيذ: تسليم النسخة فوراً (15 دقيقة). إن وردت بالبريد الرسمي: إعادة إرسالها إلى مرجعها الأصلي. إن لم يوجد رقم وتاريخ: المدة غير محددة في المنشور\",\n      \"requires\": [\"N08-ARCHIVE-SUBMIT\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"event_place\": null,\n    \"event_date\": null,\n    \"document_number\": null,\n    \"execution_date\": null,\n    \"applicant_authority\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسارات وفاة أجنبي وتحصيل نسخة عن وثيقة منفذة في لبنان\n\n> **المصادر المعتمدة**  \n> - `LB-DGCS-FOREIGN` — دائرة وقوعات الأجانب (موقع المديرية العامة للأحوال الشخصية)  \n> - `LB-DGCS-ARCHIVE` — دائرة الإحصاء والميكروفيلم — نسخ الوثائق المنفذة\n\n---\n\n## 1. تسجيل وفاة أجنبي (Registration)\n\n### 1-أ. المرفقات المطلوبة [LB-DGCS-FOREIGN#p1:L31-L33]\n\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | وثيقة وفاة منظّمة، مصدّقة من مختار المحلة، موقّعة من شاهدين ومن الطبيب فاحص الجثة | عند وجود الطبيب |\n| 2 | صورة جواز سفر المتوفى | يُستعاض عنه بمطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس [LB-DGCS-FOREIGN#p1:L32-L32] |\n| 3 | إفادة من السفارة المختصة بقيوده ووضعه العائلي | |\n\n### 1-ب. الجهة المختصة حسب مكان الواقعة [LB-DGCS-FOREIGN#p1:L35-L35]\n\n- **داخل نطاق محافظة بيروت:** دائرة وقوعات الأجانب — وزارة الداخلية، الحمراء-الصنائع.  \n- **خارج نطاق محافظة بيروت:** قلم النفوس أو قسم النفوس في المحافظة التي وقعت فيها الوفاة.\n\n### 1-ج. آلية سير الملف [LB-DGCS-FOREIGN#p1:L42-L45]\n\n1. تُقدَّم الوثيقة مرفقةً بالمستندات إلى دائرة وقوعات الأجانب.\n2. تُدقَّق وتُسجَّل، ثم تُنفَّذ.\n3. تُحال للمطابقة إلى المديرية العامة للأمن العام **إذا كان المتوفى من جنسية قيد الدرس**.\n4. تُحال نسخة عن وثيقة الوفاة المنفَّذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس).\n\n### 1-د. مدة الإنجاز والرسوم [LB-DGCS-FOREIGN#p1:L44-L45]\n\n- **مدة الإنجاز:** يوم واحد.\n- **طابع مالي:** 1,000 ل.ل. على كل مستند ثبوتي يُقدَّم للإدارة.\n- **غرامة تأخير (وفاة قبل 29/12/1997):** 5,000 – 10,000 ل.ل.\n- **غرامة تأخير (وفاة بعد 29/12/1997) إذا تجاوز 45 يوماً:** 100,000 ل.ل.\n- المادة المرجعية: المادة 33 وتعديلاتها من قانون قيد وثائق الأحوال الشخصية — قانون 665 تاريخ 30/12/1997.\n\n---\n\n## 2. طلب نسخة من الخارج (Abroad Copy)\n\n[LB-DGCS-FOREIGN#p1:L36-L38]\n\n- يتوجب على صاحب العلاقة **الاتصال بالسفارة اللبنانية في بلد الإقامة** أو **بالبعثة الدبلوماسية لبلده في لبنان**.\n- الورقة المطلوبة: صورة عن الوثيقة المطلوبة **أو** على الأقل تاريخ الوفاة بالتفصيل.\n- **ملاحظة:** لا يوجد في المنشور ذكر لرسوم أو مدة إنجاز محددة لهذا المسار؛ هذا **مدخل مجهول**.\n\n---\n\n## 3. طلب نسخة عبر دائرة الإحصاء والميكروفيلم (Archive Copy)\n\n### 3-أ. المرفقات [LB-DGCS-ARCHIVE#p1:L30-L32]\n\n- طلب من صاحب العلاقة **مصدَّق من المختار**، **محوَّل من مأمور النفوس**.\n- يجب أن يتضمن الطلب **رقم وتاريخ الوثيقة المطلوبة**.\n- **إن تعذّر ذلك:** ضمّ الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة.\n\n### 3-ب. قنوات التقديم [LB-DGCS-ARCHIVE#p1:L36-L38]\n\nيُقدَّم الطلب أولاً إلى **مأمور النفوس المختص** الذي يُحيله إلى دائرة الإحصاء عبر إحدى ثلاث قنوات:\n1. البريد الرسمي.\n2. بيد صاحب العلاقة شخصياً.\n3. بيد وكيله القانوني.\n\n### 3-ج. مدة الإنجاز [LB-DGCS-ARCHIVE#p1:L37-L38]\n\n| الحالة | المدة |\n|--------|-------|\n| وُجد رقم وتاريخ تنفيذ الوثيقة | **15 دقيقة** (تُسلَّم فوراً لصاحب العلاقة أو وكيله) |\n| وردت بالبريد الرسمي | تُعاد إلى مرجعها الأصلي (مدة غير محددة) |\n| لم يُوجد رقم وتاريخ تنفيذ | **غير مذكورة في المنشور** — مدخل مجهول |\n\n### 3-د. الرسوم [LB-DGCS-ARCHIVE#p1:L38-L38]\n\n- طابع مالي **100,000 ل.ل.** على الطلب.\n- طابع مالي **100,000 ل.ل.** على الوثيقة.\n- **الإجمالي لكل طلب-نسخة: 200,000 ل.ل.**\n\n---\n\n## 4. حدود المعلومات والمدخلات المجهولة\n\n| الحقل | الوضع |\n|-------|-------|\n| جنسية المتوفى (`nationality`) | **مجهول** — يحدد ما إذا كانت المطابقة تمر بالأمن العام أم الخارجية |\n| مكان الواقعة (`event_place`) | **مجهول** — يحدد الجهة المستقبِلة (بيروت أم محافظة أخرى) |\n| تاريخ الواقعة (`event_date`) | **مجهول** — يحدد نوع الغرامة وما إذا تجاوزت الـ 45 يوماً |\n| رقم الوثيقة وتاريخ التنفيذ (`document_number`, `execution_date`) | **مجهول** — يحدد مدة إنجاز طلب الأرشيف (15 دقيقة أم غير محددة) |\n| صفة مقدّم الطلب (`applicant_authority`) | **مجهول** — يحدد قناة التقديم في مسار الأرشيف (بريد رسمي / شخصياً / وكيل) |\n\n> **تنبيه عام:** الأرقام المالية الواردة (ل.ل.) مستخرجة من نص المنشور المحتجز. لا تُجرى بموجب هذه الخريطة أي معاملة حكومية منفّذة. ينبغي التحقق من النصوص القانونية السارية لدى المديرية العامة للأحوال الشخصية قبل أي إجراء.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_16J5dRKtYm6OrWninVTaqr",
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
        "inputTokens": 2494,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18602,
    "cacheReadInputTokens": 18602,
    "cacheWriteInputTokenCount": 2494,
    "cacheWriteInputTokens": 2494,
    "inputTokens": 1,
    "outputTokens": 5769,
    "serverToolUsage": {},
    "totalTokens": 26866
  },
  "metrics": {
    "latencyMs": 48207
  }
}
```

### Model text, verbatim

ممتاز. الآن لديّ كامل المعلومات. سأبني الملفين.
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
        "text": "ممتاز. الآن لديّ كامل المعلومات. سأبني الملفين."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "foreign-death-roadmap-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"registration\": {\n    \"beirut_published_days\": 1,\n    \"delay_threshold_days\": 45,\n    \"syrian_or_understudy_passport_substitution\": true\n  },\n  \"abroad_copy\": {\n    \"channel_from_abroad\": \"السفارة اللبنانية في بلد الإقامة أو البعثة الدبلوماسية لبلد المتوفى في لبنان\",\n    \"minimum_info_required\": \"صورة عن الوثيقة المطلوبة أو على الأقل تاريخ الوفاة بالتفصيل\",\n    \"source\": \"LB-DGCS-FOREIGN#p1:L36-L38\"\n  },\n  \"archive_copy\": {\n    \"application_stamp_lbp\": 100000,\n    \"document_stamp_lbp\": 100000,\n    \"one_request_one_copy_stamp_total_lbp\": 200000,\n    \"with_number_and_date_minutes\": 15,\n    \"without_number_and_date_minutes\": null,\n    \"source\": \"LB-DGCS-ARCHIVE#p1:L35-L38\"\n  },\n  \"fee_scope\": {\n    \"description\": \"رسوم دائرة الإحصاء والميكروفيلم تتكوّن من طابعَين ماليَّين مستقلَّين: 100,000 ل.ل. على الطلب + 100,000 ل.ل. على الوثيقة = 200,000 ل.ل. إجمالاً لكل طلب-نسخة. هذه الأرقام ظهرت في نشرة موقع المديرية العامة للأحوال الشخصية المحتجزة؛ هي قيم مالية قديمة لا تُخلط مع رسوم تسجيل واقعة الوفاة الأصلية (1,000 ل.ل. على كل مستند ثبوتي + غرامة تأخير). رسوم تسجيل الوفاة في دائرة وقوعات الأجانب منشورة بقيم مختلفة (طابع 1,000 ل.ل. / مستند ثبوتي، وغرامة 5,000-10,000 ل.ل. للوفيات قبل 29/12/1997، وغرامة 100,000 ل.ل. لتجاوز 45 يوماً للوفيات بعد ذلك التاريخ). لا يجوز تطبيق سقف الغرامة القديم على وفيات ما بعد 29/12/1997. مصدر الرسوم: LB-DGCS-FOREIGN#p1:L44-L45 وLB-DGCS-ARCHIVE#p1:L38-L38.\",\n    \"registration_fee_per_supporting_doc_lbp\": 1000,\n    \"late_penalty_pre_1997_range_lbp\": \"5000-10000\",\n    \"late_penalty_post_1997_lbp\": 100000,\n    \"late_threshold_days\": 45,\n    \"cutoff_date\": \"1997-12-29\"\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"أسرة المتوفى / صاحب العلاقة\",\n      \"action\": \"تجهيز وثيقة الوفاة: تنظيمها وتصديقها من مختار المحلة وتوقيعها من شاهدين والطبيب فاحص الجثة (عند وجوده)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"أسرة المتوفى / صاحب العلاقة\",\n      \"action\": \"تجهيز المستندات الداعمة: (أ) صورة جواز سفر المتوفى — أو مطابقة القيد بديلاً إن كان المتوفى سوري التبعية أو من جنسية قيد الدرس؛ (ب) إفادة من السفارة المختصة بقيوده ووضعه العائلي\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03-BEIRUT\",\n      \"actor\": \"صاحب العلاقة\",\n      \"action\": \"[مسار بيروت] تقديم الملف إلى دائرة وقوعات الأجانب — وزارة الداخلية، الحمراء-الصنائع — إذا كانت الوفاة وقعت ضمن نطاق محافظة بيروت\",\n      \"requires\": [\"N01\", \"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03-OUTSIDE\",\n      \"actor\": \"صاحب العلاقة\",\n      \"action\": \"[مسار خارج بيروت] تقديم الملف إلى قلم النفوس أو قسم النفوس في المحافظة التي وقعت فيها الوفاة\",\n      \"requires\": [\"N01\", \"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"دائرة وقوعات الأجانب / قسم النفوس المحافظة\",\n      \"action\": \"تسجيل المعاملة في سجل الوارد، التدقيق، ثم التنفيذ. تحويل للمطابقة إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس\",\n      \"requires\": [\"N03-BEIRUT\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"دائرة وقوعات الأجانب\",\n      \"action\": \"إحالة نسخة عن وثيقة الوفاة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس) لتنفيذها لدى تلك السلطات\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06-ABROAD\",\n      \"actor\": \"صاحب العلاقة من الخارج\",\n      \"action\": \"[مسار طلب النسخة من الخارج] الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الدبلوماسية لبلد المتوفى في لبنان. تزويدها بصورة الوثيقة أو على الأقل تاريخ الوفاة بالتفصيل\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07-ARCHIVE-PREP\",\n      \"actor\": \"صاحب العلاقة\",\n      \"action\": \"[مسار دائرة الإحصاء والميكروفيلم] تحضير الطلب مصدقاً من المختار، محولاً من مأمور النفوس، مرفقاً برقم وتاريخ الوثيقة المطلوبة. إن تعذّر ذلك: ضمّ الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08-ARCHIVE-SUBMIT\",\n      \"actor\": \"صاحب العلاقة / وكيله القانوني / مأمور النفوس\",\n      \"action\": \"تقديم الطلب إلى مأمور النفوس المختص الذي يحيله إلى دائرة الإحصاء: إما بالبريد الرسمي أو بيد صاحب العلاقة أو وكيله القانوني\",\n      \"requires\": [\"N07-ARCHIVE-PREP\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09-ARCHIVE-RECEIVE\",\n      \"actor\": \"دائرة الإحصاء والميكروفيلم\",\n      \"action\": \"استلام المعاملة وتسجيلها وإعطاؤها رقماً. إن وُجد رقم وتاريخ التنفيذ: تسليم النسخة فوراً (15 دقيقة). إن وردت بالبريد الرسمي: إعادة إرسالها إلى مرجعها الأصلي. إن لم يوجد رقم وتاريخ: المدة غير محددة في المنشور\",\n      \"requires\": [\"N08-ARCHIVE-SUBMIT\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"event_place\": null,\n    \"event_date\": null,\n    \"document_number\": null,\n    \"execution_date\": null,\n    \"applicant_authority\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسارات وفاة أجنبي وتحصيل نسخة عن وثيقة منفذة في لبنان\n\n> **المصادر المعتمدة**  \n> - `LB-DGCS-FOREIGN` — دائرة وقوعات الأجانب (موقع المديرية العامة للأحوال الشخصية)  \n> - `LB-DGCS-ARCHIVE` — دائرة الإحصاء والميكروفيلم — نسخ الوثائق المنفذة\n\n---\n\n## 1. تسجيل وفاة أجنبي (Registration)\n\n### 1-أ. المرفقات المطلوبة [LB-DGCS-FOREIGN#p1:L31-L33]\n\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | وثيقة وفاة منظّمة، مصدّقة من مختار المحلة، موقّعة من شاهدين ومن الطبيب فاحص الجثة | عند وجود الطبيب |\n| 2 | صورة جواز سفر المتوفى | يُستعاض عنه بمطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس [LB-DGCS-FOREIGN#p1:L32-L32] |\n| 3 | إفادة من السفارة المختصة بقيوده ووضعه العائلي | |\n\n### 1-ب. الجهة المختصة حسب مكان الواقعة [LB-DGCS-FOREIGN#p1:L35-L35]\n\n- **داخل نطاق محافظة بيروت:** دائرة وقوعات الأجانب — وزارة الداخلية، الحمراء-الصنائع.  \n- **خارج نطاق محافظة بيروت:** قلم النفوس أو قسم النفوس في المحافظة التي وقعت فيها الوفاة.\n\n### 1-ج. آلية سير الملف [LB-DGCS-FOREIGN#p1:L42-L45]\n\n1. تُقدَّم الوثيقة مرفقةً بالمستندات إلى دائرة وقوعات الأجانب.\n2. تُدقَّق وتُسجَّل، ثم تُنفَّذ.\n3. تُحال للمطابقة إلى المديرية العامة للأمن العام **إذا كان المتوفى من جنسية قيد الدرس**.\n4. تُحال نسخة عن وثيقة الوفاة المنفَّذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس).\n\n### 1-د. مدة الإنجاز والرسوم [LB-DGCS-FOREIGN#p1:L44-L45]\n\n- **مدة الإنجاز:** يوم واحد.\n- **طابع مالي:** 1,000 ل.ل. على كل مستند ثبوتي يُقدَّم للإدارة.\n- **غرامة تأخير (وفاة قبل 29/12/1997):** 5,000 – 10,000 ل.ل.\n- **غرامة تأخير (وفاة بعد 29/12/1997) إذا تجاوز 45 يوماً:** 100,000 ل.ل.\n- المادة المرجعية: المادة 33 وتعديلاتها من قانون قيد وثائق الأحوال الشخصية — قانون 665 تاريخ 30/12/1997.\n\n---\n\n## 2. طلب نسخة من الخارج (Abroad Copy)\n\n[LB-DGCS-FOREIGN#p1:L36-L38]\n\n- يتوجب على صاحب العلاقة **الاتصال بالسفارة اللبنانية في بلد الإقامة** أو **بالبعثة الدبلوماسية لبلده في لبنان**.\n- الورقة المطلوبة: صورة عن الوثيقة المطلوبة **أو** على الأقل تاريخ الوفاة بالتفصيل.\n- **ملاحظة:** لا يوجد في المنشور ذكر لرسوم أو مدة إنجاز محددة لهذا المسار؛ هذا **مدخل مجهول**.\n\n---\n\n## 3. طلب نسخة عبر دائرة الإحصاء والميكروفيلم (Archive Copy)\n\n### 3-أ. المرفقات [LB-DGCS-ARCHIVE#p1:L30-L32]\n\n- طلب من صاحب العلاقة **مصدَّق من المختار**، **محوَّل من مأمور النفوس**.\n- يجب أن يتضمن الطلب **رقم وتاريخ الوثيقة المطلوبة**.\n- **إن تعذّر ذلك:** ضمّ الهوية القديمة و/أو هوية الوالدة القديمة و/أو هوية أحد الإخوة القديمة.\n\n### 3-ب. قنوات التقديم [LB-DGCS-ARCHIVE#p1:L36-L38]\n\nيُقدَّم الطلب أولاً إلى **مأمور النفوس المختص** الذي يُحيله إلى دائرة الإحصاء عبر إحدى ثلاث قنوات:\n1. البريد الرسمي.\n2. بيد صاحب العلاقة شخصياً.\n3. بيد وكيله القانوني.\n\n### 3-ج. مدة الإنجاز [LB-DGCS-ARCHIVE#p1:L37-L38]\n\n| الحالة | المدة |\n|--------|-------|\n| وُجد رقم وتاريخ تنفيذ الوثيقة | **15 دقيقة** (تُسلَّم فوراً لصاحب العلاقة أو وكيله) |\n| وردت بالبريد الرسمي | تُعاد إلى مرجعها الأصلي (مدة غير محددة) |\n| لم يُوجد رقم وتاريخ تنفيذ | **غير مذكورة في المنشور** — مدخل مجهول |\n\n### 3-د. الرسوم [LB-DGCS-ARCHIVE#p1:L38-L38]\n\n- طابع مالي **100,000 ل.ل.** على الطلب.\n- طابع مالي **100,000 ل.ل.** على الوثيقة.\n- **الإجمالي لكل طلب-نسخة: 200,000 ل.ل.**\n\n---\n\n## 4. حدود المعلومات والمدخلات المجهولة\n\n| الحقل | الوضع |\n|-------|-------|\n| جنسية المتوفى (`nationality`) | **مجهول** — يحدد ما إذا كانت المطابقة تمر بالأمن العام أم الخارجية |\n| مكان الواقعة (`event_place`) | **مجهول** — يحدد الجهة المستقبِلة (بيروت أم محافظة أخرى) |\n| تاريخ الواقعة (`event_date`) | **مجهول** — يحدد نوع الغرامة وما إذا تجاوزت الـ 45 يوماً |\n| رقم الوثيقة وتاريخ التنفيذ (`document_number`, `execution_date`) | **مجهول** — يحدد مدة إنجاز طلب الأرشيف (15 دقيقة أم غير محددة) |\n| صفة مقدّم الطلب (`applicant_authority`) | **مجهول** — يحدد قناة التقديم في مسار الأرشيف (بريد رسمي / شخصياً / وكيل) |\n\n> **تنبيه عام:** الأرقام المالية الواردة (ل.ل.) مستخرجة من نص المنشور المحتجز. لا تُجرى بموجب هذه الخريطة أي معاملة حكومية منفّذة. ينبغي التحقق من النصوص القانونية السارية لدى المديرية العامة للأحوال الشخصية قبل أي إجراء.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_16J5dRKtYm6OrWninVTaqr",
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
          "toolUseId": "tooluse_16J5dRKtYm6OrWninVTaqr",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "c0c1b741d106e3b196393d308f956c723e10f69089a8519af8651a6a9230a0ab",
                    "bytes": 6919
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "c0fbe0390c28b19aa0adb6ae0bc73b5e71df316c4b537f1d20fb5d20e04146b0",
                    "bytes": 6404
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41587,
    "output_tokens": 1650,
    "total_tokens": 43237,
    "provider_total_tokens": 43237,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21096,
    "cache_write_input_tokens": 20490
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 23.28346650200183
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملفان محفوظان. إليك التقرير الكامل:\n\n---\n\n## نتيجة التنفيذ\n\nالملفان محفوظان في:\n- **`bundle/revision-1/result.json`**\n- **`bundle/revision-1/review.md`**\n\n---\n\n## ما تضمّنته الخريطة — شرح حرّ\n\n### مسار 1 — تسجيل وفاة أجنبي (Registration)\n\n**داخل نطاق محافظة بيروت** [LB-DGCS-FOREIGN#p1:L29-L35]:\nتُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في وزارة الداخلية (الحمراء-الصنائع). أما إذا وقعت الوفاة **خارج بيروت** فيقدّم الملف إلى **قلم النفوس أو قسم النفوس في المحافظة** المعنية.\n\n**المرفقات الثلاثة الأساسية** [LB-DGCS-FOREIGN#p1:L31-L33]:\n1. وثيقة وفاة منظَّمة ومصدَّقة من مختار المحلة + توقيع شاهدين + الطبيب فاحص الجثة.\n2. صورة جواز سفر المتوفى — **باستثناء** السوري التبعية أو من جنسية قيد الدرس إذ تُستعاض بمطابقة القيد [LB-DGCS-FOREIGN#p1:L32-L32].\n3. إفادة من السفارة المختصة بقيوده ووضعه العائلي.\n\n**مدة الإنجاز:** يوم واحد [LB-DGCS-FOREIGN#p1:L44-L44].\n\n**الرسوم والغرامات** [LB-DGCS-FOREIGN#p1:L44-L45]:\n| الحالة | الرسم/الغرامة |\n|--------|--------------|\n| طابع على كل مستند ثبوتي | 1,000 ل.ل. |\n| وفاة حصلت قبل 29/12/1997 (تأخير) | 5,000–10,000 ل.ل. |\n| وفاة بعد 29/12/1997 وتجاوز 45 يوماً | 100,000 ل.ل. |\n\n---\n\n### مسار 2 — طلب نسخة من الخارج (Abroad Copy)\n\n[LB-DGCS-FOREIGN#p1:L36-L38] — يتوجب على صاحب العلاقة **الاتصال بالسفارة اللبنانية في بلد الإقامة** أو بالبعثة الدبلوماسية لبلده في لبنان. الحد الأدنى المطلوب: صورة عن الوثيقة أو على الأقل **تاريخ الوفاة بالتفصيل**. لا تُذكر رسوم ولا مدة محددة في المنشور — هذا **مدخل مجهول**.\n\n---\n\n### مسار 3 — طلب نسخة عبر دائرة الإحصاء والميكروفيلم (Archive Copy)\n\n[LB-DGCS-ARCHIVE#p1:L30-L38]:\n- الطلب مصدَّق من المختار، محوَّل من مأمور النفوس، **مرفقاً برقم وتاريخ الوثيقة المطلوبة**.\n- إن تعذّر ذلك: تُضمّ الهوية القديمة و/أو هوية الوالدة و/أو هوية أحد الإخوة القديمة.\n- يُحيله مأمور النفوس عبر: البريد الرسمي، أو بيد صاحب العلاقة، أو وكيله القانوني.\n- **إذا وُجد رقم وتاريخ التنفيذ:** تُسلَّم النسخة فوراً خلال **15 دقيقة**.\n- **بدون رقم وتاريخ:** المدة **غير محددة** في المنشور → `without_number_and_date_minutes: null`.\n- **الرسم:** طابعان ماليان بـ 100,000 ل.ل. لكل منهما = **200,000 ل.ل. لكل طلب-نسخة**.\n\n---\n\n### حدود نطاق الرسوم (fee_scope)\n\nأرقام دائرة الإحصاء (100,000 ل.ل. × 2) ظهرت في منشور مختلف عن أرقام التسجيل (1,000 ل.ل./مستند + غرامة). هي قيم قديمة بأسعار لبنانية محتجزة **لا تُخلَط** ببعضها. الأرقام القديمة من قبل 1997 تخضع لسلّم غرامات مختلف عمّا بعدها، ولا يجوز تطبيق السقف القديم على وفيات ما بعد 29/12/1997.\n\n---\n\n### المدخلات المجهولة (unknown_inputs)\n\nجميع حقول `nationality, event_place, event_date, document_number, execution_date, applicant_authority` قيمتها `null` لعدم توفر أي واقعة أو هوية أو تاريخ في الطلب — وهي تتحكم في تفرّعات المسارات المختلفة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 20490,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21096,
    "cacheReadInputTokens": 21096,
    "cacheWriteInputTokenCount": 20490,
    "cacheWriteInputTokens": 20490,
    "inputTokens": 1,
    "outputTokens": 1650,
    "serverToolUsage": {},
    "totalTokens": 43237
  },
  "metrics": {
    "latencyMs": 22269
  }
}
```

### Model text, verbatim

الملفان محفوظان. إليك التقرير الكامل:

---

## نتيجة التنفيذ

الملفان محفوظان في:
- **`bundle/revision-1/result.json`**
- **`bundle/revision-1/review.md`**

---

## ما تضمّنته الخريطة — شرح حرّ

### مسار 1 — تسجيل وفاة أجنبي (Registration)

**داخل نطاق محافظة بيروت** [LB-DGCS-FOREIGN#p1:L29-L35]:
تُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في وزارة الداخلية (الحمراء-الصنائع). أما إذا وقعت الوفاة **خارج بيروت** فيقدّم الملف إلى **قلم النفوس أو قسم النفوس في المحافظة** المعنية.

**المرفقات الثلاثة الأساسية** [LB-DGCS-FOREIGN#p1:L31-L33]:
1. وثيقة وفاة منظَّمة ومصدَّقة من مختار المحلة + توقيع شاهدين + الطبيب فاحص الجثة.
2. صورة جواز سفر المتوفى — **باستثناء** السوري التبعية أو من جنسية قيد الدرس إذ تُستعاض بمطابقة القيد [LB-DGCS-FOREIGN#p1:L32-L32].
3. إفادة من السفارة المختصة بقيوده ووضعه العائلي.

**مدة الإنجاز:** يوم واحد [LB-DGCS-FOREIGN#p1:L44-L44].

**الرسوم والغرامات** [LB-DGCS-FOREIGN#p1:L44-L45]:
| الحالة | الرسم/الغرامة |
|--------|--------------|
| طابع على كل مستند ثبوتي | 1,000 ل.ل. |
| وفاة حصلت قبل 29/12/1997 (تأخير) | 5,000–10,000 ل.ل. |
| وفاة بعد 29/12/1997 وتجاوز 45 يوماً | 100,000 ل.ل. |

---

### مسار 2 — طلب نسخة من الخارج (Abroad Copy)

[LB-DGCS-FOREIGN#p1:L36-L38] — يتوجب على صاحب العلاقة **الاتصال بالسفارة اللبنانية في بلد الإقامة** أو بالبعثة الدبلوماسية لبلده في لبنان. الحد الأدنى المطلوب: صورة عن الوثيقة أو على الأقل **تاريخ الوفاة بالتفصيل**. لا تُذكر رسوم ولا مدة محددة في المنشور — هذا **مدخل مجهول**.

---

### مسار 3 — طلب نسخة عبر دائرة الإحصاء والميكروفيلم (Archive Copy)

[LB-DGCS-ARCHIVE#p1:L30-L38]:
- الطلب مصدَّق من المختار، محوَّل من مأمور النفوس، **مرفقاً برقم وتاريخ الوثيقة المطلوبة**.
- إن تعذّر ذلك: تُضمّ الهوية القديمة و/أو هوية الوالدة و/أو هوية أحد الإخوة القديمة.
- يُحيله مأمور النفوس عبر: البريد الرسمي، أو بيد صاحب العلاقة، أو وكيله القانوني.
- **إذا وُجد رقم وتاريخ التنفيذ:** تُسلَّم النسخة فوراً خلال **15 دقيقة**.
- **بدون رقم وتاريخ:** المدة **غير محددة** في المنشور → `without_number_and_date_minutes: null`.
- **الرسم:** طابعان ماليان بـ 100,000 ل.ل. لكل منهما = **200,000 ل.ل. لكل طلب-نسخة**.

---

### حدود نطاق الرسوم (fee_scope)

أرقام دائرة الإحصاء (100,000 ل.ل. × 2) ظهرت في منشور مختلف عن أرقام التسجيل (1,000 ل.ل./مستند + غرامة). هي قيم قديمة بأسعار لبنانية محتجزة **لا تُخلَط** ببعضها. الأرقام القديمة من قبل 1997 تخضع لسلّم غرامات مختلف عمّا بعدها، ولا يجوز تطبيق السقف القديم على وفيات ما بعد 29/12/1997.

---

### المدخلات المجهولة (unknown_inputs)

جميع حقول `nationality, event_place, event_date, document_number, execution_date, applicant_authority` قيمتها `null` لعدم توفر أي واقعة أو هوية أو تاريخ في الطلب — وهي تتحكم في تفرّعات المسارات المختلفة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 5,
    "agent_steps": 8,
    "user_turns": 0,
    "input_tokens": 112640,
    "output_tokens": 7674,
    "total_tokens": 120314,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 6,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 112640,
      "output_tokens": 7674,
      "total_tokens": 120314
    },
    "bedrock_usage": {
      "uncached_input_tokens": 8,
      "cache_read_input_tokens": 79034,
      "cache_write_input_tokens": 33598,
      "output_tokens": 7674
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 8,
      "cache_read_input_tokens": 79034,
      "cache_write_input_tokens": 33598,
      "output_tokens": 7674
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 6919 bytes; SHA-256 `c0c1b741d106e3b196393d308f956c723e10f69089a8519af8651a6a9230a0ab`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 6404 bytes; SHA-256 `c0fbe0390c28b19aa0adb6ae0bc73b5e71df316c4b537f1d20fb5d20e04146b0`.
