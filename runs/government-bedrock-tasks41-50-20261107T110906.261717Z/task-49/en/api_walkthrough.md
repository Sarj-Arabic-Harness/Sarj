# Exact Bedrock Converse walkthrough — GOV-TA-MA-003-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-003-ar",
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
    "conditions_sha256": "b8e8339fd4d8e73238af9736df85425335898cc28c58e607dab70a80c8964493",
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
        "text": "أعد ورقة تدقيق لخبر برنامج الدعم المباشر للسكن المنشور في ماي2026 وقارنه بصفحة الدعم الاجتماعي العامة. ميّز الطلبات والأشخاص والمؤهلين والمستفيدين، وراجع اتساق النسبة المعلنة لزيادة الوحدات من93000 إلى99000، ونسبة مساهمة الدولة التقريبية باستعمال8 و41ملياراً كما وردا. لا تصحح الخبر بصمت ولا تحول النسب المجمعة إلى أهلية فردية. احفظ result.json بمفاتيح as_of,publication_date بالنمط YYYY-MM-DD؛ beneficiaries,applications,applicants,eligible,women_percent,under40_percent,abroad_percent,reported_units_growth_percent,recomputed_units_growth_percent,difference_percentage_points,approx_state_share_percent أعداد؛ وgroups_mutually_exclusive,exact_group_counts_established,personal_eligibility_established قيماً منطقية تعبر عما تثبته المصادر. قرب النتائج المشتقة إلى منزلتين عشريتين؛ difference_percentage_points هو المعلن ناقص المعاد حسابه. احفظ calculations.csv بأعمدة metric,numerator,denominator,result_percent وصفوف metric=units_growth وstate_share، واكتب review.md فيه العمليات والحدود التقريبية وتداخل الفئات واختلاف زمن الرصد والنشر، وحدود صفحة الدعم العامة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8721,
    "output_tokens": 28,
    "total_tokens": 8749,
    "provider_total_tokens": 8749,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 730
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5745278960002906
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
            "toolUseId": "tooluse_cCrvjgM2XK0kle7HDPB7E9",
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
        "inputTokens": 730,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 730,
    "cacheWriteInputTokens": 730,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8749
  },
  "metrics": {
    "latencyMs": 981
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
          "toolUseId": "tooluse_cCrvjgM2XK0kle7HDPB7E9",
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
          "toolUseId": "tooluse_cCrvjgM2XK0kle7HDPB7E9",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-HOUSING-STATISTICS",
                    "title": "أزيد من 101 ألف مستفيد إلى غاية 7 ماي",
                    "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%B2%D9%8A%D8%AF-%D9%85%D9%86-101-%D8%A3%D9%84%D9%81-%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D9%84%D9%84%D8%B3%D9%83%D9%86-%D8%A5%D9%84%D9%89-%D8%BA%D8%A7%D9%8A%D8%A9-7-%D9%85%D8%A7%D9%8A",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:08.798949+00:00",
                    "sha256": "470f6ad3487199f84e9e21292b26b90db16cc3b7c2a8a2c1a09f82bcfea1cdc3",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      141
                    ]
                  },
                  {
                    "document_id": "MA-SOCIAL-SUPPORT",
                    "title": "الدعم الاجتماعي",
                    "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:08.798474+00:00",
                    "sha256": "5c25f0b6d02eaff0f923eaed2894d180ba8ad4f71bc61c126fe6c4229c6a3e75",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      176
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
    "input_tokens": 9499,
    "output_tokens": 52,
    "total_tokens": 9551,
    "provider_total_tokens": 9551,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8718,
    "cache_write_input_tokens": 780
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.796238490000178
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
              "document_id": "MA-HOUSING-STATISTICS"
            },
            "name": "read_document",
            "toolUseId": "tooluse_pOvrNmSvi3i5C9n3xIetU3",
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
        "inputTokens": 780,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8718,
    "cacheReadInputTokens": 8718,
    "cacheWriteInputTokenCount": 780,
    "cacheWriteInputTokens": 780,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 9551
  },
  "metrics": {
    "latencyMs": 1089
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
            "document_id": "MA-HOUSING-STATISTICS"
          },
          "name": "read_document",
          "toolUseId": "tooluse_pOvrNmSvi3i5C9n3xIetU3",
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
          "toolUseId": "tooluse_pOvrNmSvi3i5C9n3xIetU3",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-HOUSING-STATISTICS",
                  "title": "أزيد من 101 ألف مستفيد إلى غاية 7 ماي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%B2%D9%8A%D8%AF-%D9%85%D9%86-101-%D8%A3%D9%84%D9%81-%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D9%84%D9%84%D8%B3%D9%83%D9%86-%D8%A5%D9%84%D9%89-%D8%BA%D8%A7%D9%8A%D8%A9-7-%D9%85%D8%A7%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:08.798949+00:00",
                  "sha256": "470f6ad3487199f84e9e21292b26b90db16cc3b7c2a8a2c1a09f82bcfea1cdc3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    141
                  ]
                },
                "page": 1,
                "total_lines": 141,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "العربية"
                  },
                  {
                    "line": 10,
                    "text": "Français <https://maroc.ma/fr/actualites/aide-directe-au-logement-plus-de-101000-beneficiaires-au-7-mai-courant>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%d8%a7%d9%84%d8%a3%d8%ae%d8%a8%d8%a7%d8%b1/%d8%a3%d8%b2%d9%8a%d8%af-%d9%85%d9%86-101-%d8%a3%d9%84%d9%81-%d9%85%d8%b3%d8%aa%d9%81%d9%8a%d8%af-%d9%85%d9%86-%d8%a8%d8%b1%d9%86%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d9%84%d9%84%d8%b3%d9%83%d9%86-%d8%a5%d9%84%d9%89-%d8%ba%d8%a7%d9%8a%d8%a9-7-%d9%85%d8%a7%d9%8a>"
                  },
                  {
                    "line": 15,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "المغرب"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%d8%a7%d9%84%d8%a3%d8%ae%d8%a8%d8%a7%d8%b1/%d8%a3%d8%b2%d9%8a%d8%af-%d9%85%d9%86-101-%d8%a3%d9%84%d9%81-%d9%85%d8%b3%d8%aa%d9%81%d9%8a%d8%af-%d9%85%d9%86-%d8%a8%d8%b1%d9%86%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d9%84%d9%84%d8%b3%d9%83%d9%86-%d8%a5%d9%84%d9%89-%d8%ba%d8%a7%d9%8a%d8%a9-7-%d9%85%d8%a7%d9%8a>"
                  },
                  {
                    "line": 21,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 22,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 23,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 24,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 26,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 29,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%d8%a7%d9%84%d8%a3%d8%ae%d8%a8%d8%a7%d8%b1/%d8%a3%d8%b2%d9%8a%d8%af-%d9%85%d9%86-101-%d8%a3%d9%84%d9%81-%d9%85%d8%b3%d8%aa%d9%81%d9%8a%d8%af-%d9%85%d9%86-%d8%a8%d8%b1%d9%86%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d9%84%d9%84%d8%b3%d9%83%d9%86-%d8%a5%d9%84%d9%89-%d8%ba%d8%a7%d9%8a%d8%a9-7-%d9%85%d8%a7%d9%8a>"
                  },
                  {
                    "line": 33,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 38,
                    "text": "<https://maroc.ma/ar/%d8%a7%d9%84%d8%a3%d8%ae%d8%a8%d8%a7%d8%b1/%d8%a3%d8%b2%d9%8a%d8%af-%d9%85%d9%86-101-%d8%a3%d9%84%d9%81-%d9%85%d8%b3%d8%aa%d9%81%d9%8a%d8%af-%d9%85%d9%86-%d8%a8%d8%b1%d9%86%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d9%84%d9%84%d8%b3%d9%83%d9%86-%d8%a5%d9%84%d9%89-%d8%ba%d8%a7%d9%8a%d8%a9-7-%d9%85%d8%a7%d9%8a>"
                  },
                  {
                    "line": 39,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 42,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 43,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 45,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 46,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 47,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 48,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 50,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 51,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 52,
                    "text": "العربية"
                  },
                  {
                    "line": 53,
                    "text": "Français <https://maroc.ma/fr/actualites/aide-directe-au-logement-plus-de-101000-beneficiaires-au-7-mai-courant>"
                  },
                  {
                    "line": 54,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 55,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 56,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 57,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 58,
                    "text": "بحث"
                  },
                  {
                    "line": 59,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 60,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 61,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 62,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 63,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 64,
                    "text": "Line Height"
                  },
                  {
                    "line": 65,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 66,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 67,
                    "text": "Contrast +"
                  },
                  {
                    "line": 68,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 69,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 70,
                    "text": "Cursor"
                  },
                  {
                    "line": 71,
                    "text": "Hide Images"
                  },
                  {
                    "line": 72,
                    "text": "Saturation"
                  },
                  {
                    "line": 73,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 74,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 75,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 76,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 77,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 78,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 79,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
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
    "input_tokens": 15739,
    "output_tokens": 90,
    "total_tokens": 15829,
    "provider_total_tokens": 15829,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9498,
    "cache_write_input_tokens": 6240
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.057389234999391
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
              "document_id": "MA-HOUSING-STATISTICS",
              "start_line": 81,
              "max_lines": 61
            },
            "name": "read_document",
            "toolUseId": "tooluse_nkAJec2ndB7iB0hq8PSdKd",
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
        "inputTokens": 6240,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9498,
    "cacheReadInputTokens": 9498,
    "cacheWriteInputTokenCount": 6240,
    "cacheWriteInputTokens": 6240,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 15829
  },
  "metrics": {
    "latencyMs": 1312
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
            "document_id": "MA-HOUSING-STATISTICS",
            "start_line": 81,
            "max_lines": 61
          },
          "name": "read_document",
          "toolUseId": "tooluse_nkAJec2ndB7iB0hq8PSdKd",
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
          "toolUseId": "tooluse_nkAJec2ndB7iB0hq8PSdKd",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-HOUSING-STATISTICS",
                  "title": "أزيد من 101 ألف مستفيد إلى غاية 7 ماي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%B2%D9%8A%D8%AF-%D9%85%D9%86-101-%D8%A3%D9%84%D9%81-%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D9%84%D9%84%D8%B3%D9%83%D9%86-%D8%A5%D9%84%D9%89-%D8%BA%D8%A7%D9%8A%D8%A9-7-%D9%85%D8%A7%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:08.798949+00:00",
                  "sha256": "470f6ad3487199f84e9e21292b26b90db16cc3b7c2a8a2c1a09f82bcfea1cdc3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    141
                  ]
                },
                "page": 1,
                "total_lines": 141,
                "start_line": 81,
                "end_line": 141,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "أزيد من 101 ألف مستفيد من برنامج الدعم المباشر للسكن إلى غاية 7 ماي"
                  },
                  {
                    "line": 83,
                    "text": "[image: Aide directe au logement : Plus de 101.000 bénéficiaires au 7 mai courant]"
                  },
                  {
                    "line": 84,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2026-05/Sakan.png.webp?itok=BQncT1Vu الأربعاء 13 ماي 2026"
                  },
                  {
                    "line": 85,
                    "text": "أفاد كاتب الدولة المكلف بالإسكان، أديب بن إبراهيم، يوم الثلاثاء 12 ماي بمجلس المستشارين، بأن برنامج الدعم المباشر للسكن مكن، إلى غاية 7 ماي الجاري، من تحسين ظروف عيش 101 آلاف و521"
                  },
                  {
                    "line": 86,
                    "text": "مستفيدا من ذوي الدخل المحدود والطبقة المتوسطة."
                  },
                  {
                    "line": 87,
                    "text": "وأوضح السيد بن إبراهيم، في معرض جوابه عن سؤال شفهي حول \"سياسة دعم السكن\"، أن البرنامج سجل 263 ألف طلب، تقدم بها 214 ألف مواطن، فيما بلغ عدد المؤهلين للاستفادة 193 ألفا، مبرزا أن 60"
                  },
                  {
                    "line": 88,
                    "text": "في المائة من المستفيدين ينتمون إلى الطبقة المتوسطة."
                  },
                  {
                    "line": 89,
                    "text": "وأضاف أن النساء يمثلن 47 في المائة من المستفيدين، فيما بلغت نسبة الشباب الذين تقل أعمارهم عن 40 سنة 52 في المائة، وشكل المغاربة المقيمون بالخارج 24 في المائة من مجموع المستفيدين."
                  },
                  {
                    "line": 90,
                    "text": "وسجل كاتب الدولة أن هذا البرنامج، الذي جاء بديلا لنظام دعم السكن الاجتماعي الموجه للمنعشين العقاريين، يقوم على منح الدعم مباشرة للمواطن، بما يتيح له حرية اختيار السكن الذي يناسبه،"
                  },
                  {
                    "line": 91,
                    "text": "بدل الارتباط بمشاريع السكن الاجتماعي فقط."
                  },
                  {
                    "line": 92,
                    "text": "وأشار إلى أن البرنامج يعتمد منصة رقمية تتيح للمواطنين التحقق من أهليتهم للاستفادة باستعمال رقم البطاقة الوطنية، والحصول على شهادة الاستفادة في أقل من أسبوع، مضيفا أن باقي"
                  },
                  {
                    "line": 93,
                    "text": "الإجراءات، بما فيها معالجة وعود البيع، تتم داخل آجال محددة، في إطار ما وصفه بـ\"الشفافية الكبيرة\" التي تميز مساطر البرنامج."
                  },
                  {
                    "line": 94,
                    "text": "وفي ما يتعلق بالأثر الاقتصادي للبرنامج، أفاد المسؤول الحكومي بأن عدد الوحدات السكنية المدعمة من طرف الدولة ارتفع بنسبة 6,7 في المائة، منتقلا من 93 ألف وحدة إلى 99 ألف وحدة سنة"
                  },
                  {
                    "line": 95,
                    "text": "2025، مبرزا أن القيمة الإجمالية للمساكن المقتناة في إطار البرنامج تجاوزت 41 مليار درهم."
                  },
                  {
                    "line": 96,
                    "text": "وأضاف أن مساهمة الدولة في هذا المبلغ بلغت نحو 8 مليارات درهم، أي ما يعادل حوالي 20 في المائة من القيمة الإجمالية، مبرزا أن البرنامج ساهم أيضا في تنشيط القروض الموجهة للمنعشين"
                  },
                  {
                    "line": 97,
                    "text": "العقاريين وإحداث دينامية اقتصادية مهمة."
                  },
                  {
                    "line": 98,
                    "text": "كما أشار إلى إدخال تعديلات ضمن قانون المالية لسنة 2026، تروم توسيع نطاق الاستفادة ليشمل المالكين على الشياع، بما يتيح لفئات كانت غير قادرة على الاستفادة من البرنامج الولوج إلى دعم"
                  },
                  {
                    "line": 99,
                    "text": "السكن."
                  },
                  {
                    "line": 100,
                    "text": "وأكد، من جهة أخرى، أن البرنامج سيساهم، في إطار البرنامج الخماسي، في القضاء على مدن الصفيح، من خلال توظيف آلية دعم السكن إلى جانب البرامج السابقة الخاصة بالسكن الاجتماعي."
                  },
                  {
                    "line": 101,
                    "text": "(ومع: 13 ماي 2026)"
                  },
                  {
                    "line": 102,
                    "text": "مشاركة"
                  },
                  {
                    "line": 103,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 104,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 105,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 106,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 107,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 108,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 109,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 110,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 112,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 113,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 114,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 116,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 117,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 118,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 119,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 120,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 122,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 123,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 124,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 125,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 127,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 128,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 129,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 130,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 131,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 132,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 133,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 134,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 135,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 136,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 137,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 138,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 139,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 140,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#2e4d41405a4f4d5a6e434f5c414d00434f>"
                  },
                  {
                    "line": 141,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 22418,
    "output_tokens": 52,
    "total_tokens": 22470,
    "provider_total_tokens": 22470,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15738,
    "cache_write_input_tokens": 6679
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.206554433999372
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
              "document_id": "MA-SOCIAL-SUPPORT"
            },
            "name": "read_document",
            "toolUseId": "tooluse_F2A2PJfDXfSkdpeNxItRq0",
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
        "inputTokens": 6679,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15738,
    "cacheReadInputTokens": 15738,
    "cacheWriteInputTokenCount": 6679,
    "cacheWriteInputTokens": 6679,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 22470
  },
  "metrics": {
    "latencyMs": 1417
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
            "document_id": "MA-SOCIAL-SUPPORT"
          },
          "name": "read_document",
          "toolUseId": "tooluse_F2A2PJfDXfSkdpeNxItRq0",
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
          "toolUseId": "tooluse_F2A2PJfDXfSkdpeNxItRq0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SOCIAL-SUPPORT",
                  "title": "الدعم الاجتماعي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:08.798474+00:00",
                  "sha256": "5c25f0b6d02eaff0f923eaed2894d180ba8ad4f71bc61c126fe6c4229c6a3e75",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    176
                  ]
                },
                "page": 1,
                "total_lines": 176,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 11,
                    "text": "الخطب والرسائل الملكية <https://maroc.ma/ar/%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a>"
                  },
                  {
                    "line": 12,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 13,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 14,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 15,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 16,
                    "text": "المغرب <https://maroc.ma/ar/%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a>"
                  },
                  {
                    "line": 17,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 19,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 20,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 21,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 22,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 23,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 24,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 26,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "تاريخ المغرب <https://maroc.ma/ar/%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a>"
                  },
                  {
                    "line": 28,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 29,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 30,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 31,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 32,
                    "text": "الثقافة المغربية <https://maroc.ma/ar/%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a>"
                  },
                  {
                    "line": 33,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 34,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 35,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 36,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 37,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 38,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 39,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 40,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 41,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 42,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 43,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 44,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 45,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 46,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 47,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 48,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 49,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 50,
                    "text": "بحث"
                  },
                  {
                    "line": 51,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 52,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 53,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 54,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 55,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 56,
                    "text": "Line Height"
                  },
                  {
                    "line": 57,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 58,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 59,
                    "text": "Contrast +"
                  },
                  {
                    "line": 60,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 61,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 62,
                    "text": "Cursor"
                  },
                  {
                    "line": 63,
                    "text": "Hide Images"
                  },
                  {
                    "line": 64,
                    "text": "Saturation"
                  },
                  {
                    "line": 65,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 66,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 67,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 68,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 69,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 70,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 71,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 72,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 73,
                    "text": "الدعم الاجتماعي"
                  },
                  {
                    "line": 74,
                    "text": "[image: Social services ] https://cdn-icons-png.flaticon.com/128/17899/17899008.png برامج الدعم الاجتماعي [image: Social services ]"
                  },
                  {
                    "line": 75,
                    "text": "https://cdn-icons-png.flaticon.com/128/17899/17899008.png"
                  },
                  {
                    "line": 76,
                    "text": "اكتشف البرامج الرئيسية المصممة لدعم القدرة الشرائية وتحسين ظروف العيش للأسر والأفراد:"
                  },
                  {
                    "line": 77,
                    "text": "[image: Users free interface icon] https://cdn-icons-png.flaticon.com/128/3914/3914703.png الدعم الاجتماعي المباشر (ASD)"
                  },
                  {
                    "line": 78,
                    "text": "نظام يهدف إلى تحسين الوضع المعيشي للأسر والأطفال الأكثر هشاشة. يشمل ثلاثة أنواع من الإعانات:"
                  },
                  {
                    "line": 79,
                    "text": "[image: Heart partner handshake free interface icon] https://cdn-icons-png.flaticon.com/128/15852/15852065.png"
                  },
                  {
                    "line": 80,
                    "text": "الإعانة الخاصة"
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
    "input_tokens": 27640,
    "output_tokens": 90,
    "total_tokens": 27730,
    "provider_total_tokens": 27730,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22417,
    "cache_write_input_tokens": 5222
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4782411730002423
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
              "document_id": "MA-SOCIAL-SUPPORT",
              "start_line": 81,
              "max_lines": 96
            },
            "name": "read_document",
            "toolUseId": "tooluse_iUfuVIcxOmCxz80ctItKfQ",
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
        "inputTokens": 5222,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22417,
    "cacheReadInputTokens": 22417,
    "cacheWriteInputTokenCount": 5222,
    "cacheWriteInputTokens": 5222,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 27730
  },
  "metrics": {
    "latencyMs": 1558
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
            "document_id": "MA-SOCIAL-SUPPORT",
            "start_line": 81,
            "max_lines": 96
          },
          "name": "read_document",
          "toolUseId": "tooluse_iUfuVIcxOmCxz80ctItKfQ",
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
          "toolUseId": "tooluse_iUfuVIcxOmCxz80ctItKfQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SOCIAL-SUPPORT",
                  "title": "الدعم الاجتماعي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:08.798474+00:00",
                  "sha256": "5c25f0b6d02eaff0f923eaed2894d180ba8ad4f71bc61c126fe6c4229c6a3e75",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    176
                  ]
                },
                "page": 1,
                "total_lines": 176,
                "start_line": 81,
                "end_line": 176,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "مخصصة للأطفال اليتامى أو المهملين في مؤسسات الرعاية الاجتماعية، تُدفع في حساب باسم الطفل."
                  },
                  {
                    "line": 82,
                    "text": "[image: Chart-histogram free interface icon] https://cdn-icons-png.flaticon.com/128/14249/14249584.png"
                  },
                  {
                    "line": 83,
                    "text": "الإعانة الإجرائية"
                  },
                  {
                    "line": 84,
                    "text": "مبلغ ثابت 500 درهم شهرياً يُصرف للأسر أو الأفراد المستفيدين في وضعية هشاشة، سواء لديهم أولاد أو بدون."
                  },
                  {
                    "line": 85,
                    "text": "[image: Hands holding child free interface icon] https://cdn-icons-png.flaticon.com/128/18641/18641895.png"
                  },
                  {
                    "line": 86,
                    "text": "إعانات الحماية من المخاطر المرتبطة بالطفولة"
                  },
                  {
                    "line": 87,
                    "text": "دعم مالي يُقدّم للأسر الحاضنة للأطفال، ويشمل منحة شهرية، دعم تكميلي حسب وضعية الطفل، منحة الولادة، ومنحة الدخول المدرسي."
                  },
                  {
                    "line": 88,
                    "text": "الولوج لمنصة الدعم الاجتماعي المباشر ↗ <https://www.anss.gov.ma/ar>"
                  },
                  {
                    "line": 89,
                    "text": "[image: Flood ] https://cdn-icons-png.flaticon.com/128/4668/4668662.png"
                  },
                  {
                    "line": 90,
                    "text": "دعم ضحايا الكوارث الطبيعية"
                  },
                  {
                    "line": 91,
                    "text": "مساعدات عاجلة وتعويضات للمتضررين من الزلازل والفيضانات. في إطار التضامن الوطني وتنفيذاً للتوجيهات الملكية، يتم إقرار برامج خاصة لدعم الأسر المتضررة من الكوارث الطبيعية."
                  },
                  {
                    "line": 92,
                    "text": "[image: Developmental ] https://cdn-icons-png.flaticon.com/128/18593/18593454.png"
                  },
                  {
                    "line": 93,
                    "text": "الدعم الاجتماعي للأشخاص في وضعية إعاقة"
                  },
                  {
                    "line": 94,
                    "text": "أُحدث في إطار صندوق دعم الحماية الاجتماعية منذ 2015. يهدف لتحسين حياة الأشخاص في وضعية إعاقة عبر 4 محاور: توفير الأجهزة، تحسين التمدرس، التشجيع المهني، وتهيئة المراكز."
                  },
                  {
                    "line": 95,
                    "text": "للمزيد من المعلومات ›"
                  },
                  {
                    "line": 96,
                    "text": "<https://social.gov.ma/%d8%a7%d9%84%d8%aa%d9%86%d9%85%d9%8a%d8%a9-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a%d8%a9/%d8%a8%d8%b1%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d9%85%d8%b3%d8%a7%d8%b9%d8%af%d8%a9-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a%d8%a9/>"
                  },
                  {
                    "line": 97,
                    "text": "[image: Heart partner handshake free interface icon] https://cdn-icons-png.flaticon.com/128/15852/15852065.png"
                  },
                  {
                    "line": 98,
                    "text": "الدعم المباشر للأرامل في وضعية هشاشة"
                  },
                  {
                    "line": 99,
                    "text": "أُطلق بداية 2015 لمساعدة الأرامل بدون دخل قار على تحمل أعباء الحياة، خصوصاً مدرسي أطفالهن أو رعاية الأطفال في وضعية إعاقة. البرنامج يندمج حالياً مع السجل الاجتماعي الموحد وفق"
                  },
                  {
                    "line": 100,
                    "text": "القانون 72.18."
                  },
                  {
                    "line": 101,
                    "text": "للمزيد من المعلومات ›"
                  },
                  {
                    "line": 102,
                    "text": "<https://social.gov.ma/%d8%a7%d9%84%d8%aa%d9%86%d9%85%d9%8a%d8%a9-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a%d8%a9/%d8%a8%d8%b1%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d9%85%d8%b3%d8%a7%d8%b9%d8%af%d8%a9-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a%d8%a9/>"
                  },
                  {
                    "line": 103,
                    "text": "[image: Health insurance ] https://cdn-icons-png.flaticon.com/128/2309/2309943.png"
                  },
                  {
                    "line": 104,
                    "text": "التأمين الإجباري عن المرض (AMO)"
                  },
                  {
                    "line": 105,
                    "text": "تغطية صحية شاملة للأشخاص غير القادرين على تحمل واجبات الاشتراك، مما يضمن لهم ولوجاً مجانياً للخدمات الصحية الأساسية."
                  },
                  {
                    "line": 106,
                    "text": "للمزيد من المعلومات › <https://www.amotadamon.ma/>"
                  },
                  {
                    "line": 107,
                    "text": "[image: House ] https://cdn-icons-png.flaticon.com/128/602/602275.png"
                  },
                  {
                    "line": 108,
                    "text": "الدعم المباشر للسكن"
                  },
                  {
                    "line": 109,
                    "text": "منحة مالية تصل إلى 100 ألف درهم لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم لتعزيز القدرة على اقتناء السكن."
                  },
                  {
                    "line": 110,
                    "text": "للمزيد من المعلومات › <https://www.daamsakane.ma/>"
                  },
                  {
                    "line": 111,
                    "text": "مراحل الاستفادة من الدعم"
                  },
                  {
                    "line": 112,
                    "text": "تتطلب الاستفادة من أغلب برامج الدعم الاجتماعي المرور بـ 4 مراحل أساسية:"
                  },
                  {
                    "line": 113,
                    "text": "1"
                  },
                  {
                    "line": 114,
                    "text": "التسجيل في RNP"
                  },
                  {
                    "line": 115,
                    "text": "للحصول على المعرف الرقمي المدني والاجتماعي."
                  },
                  {
                    "line": 116,
                    "text": "rnp.ma ↗ <https://www.rnp.ma/>"
                  },
                  {
                    "line": 117,
                    "text": "2"
                  },
                  {
                    "line": 118,
                    "text": "التسجيل في RSU"
                  },
                  {
                    "line": 119,
                    "text": "لتسجيل الأسرة واحتساب المؤشر الاجتماعي."
                  },
                  {
                    "line": 120,
                    "text": "rsu.ma ↗ <https://www.rsu.ma/>"
                  },
                  {
                    "line": 121,
                    "text": "3"
                  },
                  {
                    "line": 122,
                    "text": "تقييم الاستحقاق"
                  },
                  {
                    "line": 123,
                    "text": "معالجة الطلب بناءً على عتبة المؤشر المحددة."
                  },
                  {
                    "line": 124,
                    "text": "معالجة تلقائية."
                  },
                  {
                    "line": 125,
                    "text": "✓"
                  },
                  {
                    "line": 126,
                    "text": "الاستفادة"
                  },
                  {
                    "line": 127,
                    "text": "تلقي الدعم المالي أو تفعيل الخدمة للمستحقين."
                  },
                  {
                    "line": 128,
                    "text": "تم الاستحقاق."
                  },
                  {
                    "line": 129,
                    "text": "منظومة السجلات الوطنية"
                  },
                  {
                    "line": 130,
                    "text": "بواباتك الرئيسية لتقديم طلبات الدعم الاجتماعي والاستفادة من البرامج الحكومية المتاحة."
                  },
                  {
                    "line": 131,
                    "text": "[image: Registration ] https://cdn-icons-png.flaticon.com/128/15309/15309806.png"
                  },
                  {
                    "line": 132,
                    "text": "السجل الاجتماعي الموحد"
                  },
                  {
                    "line": 133,
                    "text": "RSU"
                  },
                  {
                    "line": 134,
                    "text": "نظام تسجيل الأسر، يقوم باحتساب المؤشر الاجتماعي والاقتصادي لتحديد استحقاقاتك لبرامج الدعم بناءً على عتبة محددة."
                  },
                  {
                    "line": 135,
                    "text": "زيارة البوابة › <https://www.rsu.ma/>"
                  },
                  {
                    "line": 136,
                    "text": "[image: Users free interface icon] https://cdn-icons-png.flaticon.com/128/3914/3914283.png"
                  },
                  {
                    "line": 137,
                    "text": "السجل الوطني للسكان"
                  },
                  {
                    "line": 138,
                    "text": "RNP"
                  },
                  {
                    "line": 139,
                    "text": "نظام معلوماتي يمنحك المعرف الرقمي المدني والاجتماعي، وهو خطوة إلزامية لكافة أفراد الأسرة قبل طلب أي دعم."
                  },
                  {
                    "line": 140,
                    "text": "زيارة البوابة › <https://www.rnp.ma/>"
                  },
                  {
                    "line": 141,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 142,
                    "text": "[image: Emblemes] https://maroc.ma/sites/default/files/2024-12/emblemes.png رموز المملكة"
                  },
                  {
                    "line": 143,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 144,
                    "text": "[image: Parlement] https://maroc.ma/sites/default/files/2024-12/Parlement.png البرلمان"
                  },
                  {
                    "line": 145,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 146,
                    "text": "[image: Gouvernement 2026] https://maroc.ma/sites/default/files/2026-10/853563635_2833786900349738_2016605686762071615_n.jpg الحكومة"
                  },
                  {
                    "line": 147,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 148,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 149,
                    "text": "[image: image Actualité 0] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية"
                  },
                  {
                    "line": 150,
                    "text": "للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 151,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 152,
                    "text": "[image: image Actualité 1] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي"
                  },
                  {
                    "line": 153,
                    "text": "للمرحلة الأولى من مشروع المزرعة الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 154,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 155,
                    "text": "[image: image Actualité 2] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة"
                  },
                  {
                    "line": 156,
                    "text": "الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 157,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 158,
                    "text": "[image: image Actualité 3] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp”"
                  },
                  {
                    "line": 159,
                    "text": "لتعزيز المنظومة الوطنية لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 160,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 161,
                    "text": "[image: image Actualité 4] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 162,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 163,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 164,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 165,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 166,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 167,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 168,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 169,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 170,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 171,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 172,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 173,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 174,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 175,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#1a7975746e7b796e5a777b68757934777b>"
                  },
                  {
                    "line": 176,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 34767,
    "output_tokens": 4686,
    "total_tokens": 39453,
    "provider_total_tokens": 39453,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27639,
    "cache_write_input_tokens": 7127
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.38575390400001
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن جميع البيانات اللازمة. سأقوم بإجراء الحسابات ثم حفظ الملفات الثلاثة.\n\n---\n\n**الحسابات التحليلية:**\n\n**1. نمو الوحدات (units_growth):**\n- المُعلَن في الخبر: **6.7%** [MA-HOUSING-STATISTICS#p1:L94-L95]\n- إعادة الحساب: (99000 − 93000) / 93000 × 100 = 6000 / 93000 = **6.4516...%** ≈ **6.45%**\n- الفارق (معلن − محسوب): 6.7 − 6.45 = **+0.25 نقطة مئوية**\n\n> ملاحظة: النسبة المعلنة 6.7% لا تنتج عن القسمة البسيطة 6000/93000. يمكن أن يُعزى ذلك إلى تقريب الأرقام المطلقة (93 ألف و99 ألف) أو استخدام أرقام دقيقة مختلفة في المصدر الأصلي.\n\n**2. مساهمة الدولة التقريبية (state_share):**\n- المُعلَن: **حوالي 20%** [MA-HOUSING-STATISTICS#p1:L96]\n- إعادة الحساب: 8 مليار / 41 مليار × 100 = **19.5121...%** ≈ **19.51%**\n- الخبر ذكر \"حوالي 20 في المائة\" وهو تقريب صحيح منطقياً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "housing-audit-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"as_of\": \"2026-05-07\",\n  \"publication_date\": \"2026-05-13\",\n  \"beneficiaries\": 101521,\n  \"applications\": 263000,\n  \"applicants\": 214000,\n  \"eligible\": 193000,\n  \"women_percent\": 47,\n  \"under40_percent\": 52,\n  \"abroad_percent\": 24,\n  \"reported_units_growth_percent\": 6.7,\n  \"recomputed_units_growth_percent\": 6.45,\n  \"difference_percentage_points\": 0.25,\n  \"approx_state_share_percent\": 19.51,\n  \"groups_mutually_exclusive\": false,\n  \"exact_group_counts_established\": false,\n  \"personal_eligibility_established\": false\n}\n"
                },
                {
                  "name": "calculations.csv",
                  "content": "metric,numerator,denominator,result_percent\nunits_growth,6000,93000,6.45\nstate_share,8000000000,41000000000,19.51\n"
                },
                {
                  "name": "review.md",
                  "content": "# ورقة تدقيق – برنامج الدعم المباشر للسكن\n\n## مصادر البيانات\n\n| المصدر | المعرف | طبيعته |\n|--------|--------|--------|\n| خبر برنامج الدعم المباشر للسكن (13 ماي 2026) | `MA-HOUSING-STATISTICS` | خبر إخباري منشور على البوابة الوطنية maroc.ma، يلخّص تصريحات كاتب الدولة المكلف بالإسكان أمام مجلس المستشارين بتاريخ 12 ماي 2026. |\n| صفحة الدعم الاجتماعي العامة | `MA-SOCIAL-SUPPORT` | صفحة مرجعية ثابتة على البوابة الوطنية، تصف البرامج الاجتماعية الكبرى دون أرقام تفصيلية محدّثة. |\n\n---\n\n## 1. تمييز الفئات الإحصائية\n\n### من خبر MA-HOUSING-STATISTICS\n\n| المفهوم | الرقم | السطر المرجعي |\n|---------|-------|---------------|\n| **المستفيدون** (beneficiaries) – من استلموا الدعم فعلياً | 101 521 | [MA-HOUSING-STATISTICS#p1:L85-L86] |\n| **الطلبات** (applications) – إجمالي الطلبات المقدَّمة | 263 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n| **المتقدمون** (applicants) – الأشخاص الذين تقدموا بطلبات | 214 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n| **المؤهلون** (eligible) – من استوفوا شروط الاستحقاق | 193 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n\n> **ملاحظة:** عدد الطلبات (263 ألف) يفوق عدد المتقدمين (214 ألف)، مما يعني أن شخصاً واحداً قد يكون تقدم بأكثر من طلب واحد. ومع ذلك، لا يمكن التحقق من سبب ذلك تحديداً من النص المتاح.\n\n### من صفحة MA-SOCIAL-SUPPORT\n\nالصفحة العامة تصف الدعم المباشر للسكن بجملة واحدة: \"منحة مالية تصل إلى 100 ألف درهم لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم\" [MA-SOCIAL-SUPPORT#p1:L109]، **دون** أي أرقام تتعلق بالمستفيدين أو الطلبات أو المؤهلين. لا يمكن إجراء مقارنة عددية مباشرة بين الوثيقتين لهذه الفئات.\n\n---\n\n## 2. النسب الديموغرافية المُعلَنة\n\nجميع النسب التالية مأخوذة من الخبر [MA-HOUSING-STATISTICS#p1:L89] وتُعبّر عن حصص من إجمالي **المستفيدين** (101 521):\n\n| الفئة | النسبة المُعلَنة |\n|-------|------------------|\n| النساء | 47% |\n| الشباب دون 40 سنة | 52% |\n| المغاربة المقيمون بالخارج | 24% |\n\n### تداخل الفئات (groups_mutually_exclusive = false)\n\nهذه الفئات **غير منفصلة** بالضرورة:\n- امرأة مقيمة بالخارج دون 40 سنة تُحسب في الفئات الثلاث في آنٍ واحد.\n- مجموع النسب الثلاث يبلغ 47+52+24 = **123%**، أي يتجاوز 100% بوضوح، مما يؤكد التداخل.\n- **لا يجوز** جمع هذه النسب أو اعتبارها مجموعات حصرية.\n\n### الأعداد التقريبية غير مؤكدة (exact_group_counts_established = false)\n\nالخبر يورد النسب المئوية فقط دون أعداد صريحة لكل فئة. تطبيق النسب على 101 521 يُعطي أعداداً تقريبية وليست رسمية:\n- نساء ≈ 47 715\n- شباب < 40 ≈ 52 791\n- مغتربون ≈ 24 365\n\n### الأهلية الفردية غير ثابتة (personal_eligibility_established = false)\n\nالنسب إحصاءات إجمالية لا تُنشئ أهلية فردية. شروط الاستحقاق محكومة بمنصة daamsakane.ma وعتبات السجل الاجتماعي الموحد (RSU) والسجل الوطني للسكان (RNP)، وهي إجراءات آلية مستقلة [MA-SOCIAL-SUPPORT#p1:L111-L128].\n\n---\n\n## 3. مراجعة نسبة نمو الوحدات السكنية\n\n### البيانات من المصدر\n- الوحدات قبل البرنامج: **93 000** وحدة [MA-HOUSING-STATISTICS#p1:L94-L95]\n- الوحدات سنة 2025: **99 000** وحدة [MA-HOUSING-STATISTICS#p1:L94-L95]\n- النسبة المُعلَنة في الخبر: **6,7%** [MA-HOUSING-STATISTICS#p1:L94]\n\n### إعادة الحساب\n\n```\nنمو الوحدات = (99000 - 93000) / 93000 × 100\n             = 6000 / 93000 × 100\n             = 6.4516...%\n             ≈ 6.45%  (مقرّب إلى منزلتين عشريتين)\n```\n\n### الفارق\n\n```\ndifference = 6.70 - 6.45 = +0.25 نقطة مئوية\n```\n\n### تفسير الفارق\n\nالنسبة المُعلَنة (6,7%) أعلى من النسبة المحسوبة من الأرقام المقرّبة (6,45%). احتمالان:\n1. **التقريب المزدوج:** الأرقام 93 000 و99 000 هي نفسها أرقام مقرّبة؛ إذا كانت الأرقام الأصلية مختلفة قليلاً (مثلاً 92 800 → 99 000) فقد تنتج نسبة أقرب إلى 6,7%.\n2. **طريقة حساب مختلفة:** قد يكون المسؤول استخدم أرقاماً أكثر دقة لم تُكشَف في الخبر.\n\n**الخلاصة:** لا يمكن تأكيد أو نفي نسبة 6,7% بشكل قاطع بناءً على الأرقام المقرّبة الواردة في المصدر. الفارق 0,25 نقطة مئوية قد يكون ناجماً عن تقريب.\n\n---\n\n## 4. مراجعة نسبة مساهمة الدولة\n\n### البيانات من المصدر\n- القيمة الإجمالية للمساكن المقتناة: **41 مليار درهم** [MA-HOUSING-STATISTICS#p1:L95]\n- مساهمة الدولة: **نحو 8 مليارات درهم** [MA-HOUSING-STATISTICS#p1:L96]\n- النسبة المُعلَنة: **حوالي 20%** [MA-HOUSING-STATISTICS#p1:L96]\n\n### إعادة الحساب\n\n```\nنسبة مساهمة الدولة = 8,000,000,000 / 41,000,000,000 × 100\n                   = 19.5121...%\n                   ≈ 19.51%\n```\n\n### التقييم\n\nالنسبة المُعلَنة (\"حوالي 20%\") **منسجمة** مع إعادة الحساب (19,51%). الفارق 0,49 نقطة مئوية هو تقريب مقبول بسبب استخدام كلمة \"نحو\" في الخبر. لا يوجد تناقض جوهري.\n\n---\n\n## 5. اختلاف زمن الرصد والنشر\n\n| الزمن | القيمة |\n|-------|--------|\n| **تاريخ الرصد (as_of)** | 7 ماي 2026 – التاريخ الذي أُعلنت بشأنه الإحصاءات [MA-HOUSING-STATISTICS#p1:L85] |\n| **تاريخ التصريح** | 12 ماي 2026 – جلسة مجلس المستشارين [MA-HOUSING-STATISTICS#p1:L85] |\n| **تاريخ النشر الإلكتروني** | 13 ماي 2026 – وُصِف في السطر: \"(ومع: 13 ماي 2026)\" [MA-HOUSING-STATISTICS#p1:L101] |\n| **تاريخ التقاط الصفحة** | 7 نونبر 2026 (captured_at_utc) – ليس تاريخ سريان البيانات |\n\n**تحذير:** أرقام المستفيدين والطلبات تصف الوضع في 7 ماي 2026 وليس في تاريخ النشر. الأرقام المتعلقة بالوحدات (93 000 → 99 000) تخص سنة 2025 كاملة.\n\n---\n\n## 6. حدود صفحة الدعم الاجتماعي العامة\n\n- الصفحة [MA-SOCIAL-SUPPORT] **لا تتضمن** أي أرقام عن مستفيدي الدعم المباشر للسكن ولا عن الطلبات أو المؤهلين.\n- وصف البرنامج مقتضب جداً: جملة واحدة [MA-SOCIAL-SUPPORT#p1:L109].\n- لا يوجد في الصفحة تاريخ تحديث صريح، مما يجعل مقارنة الأرقام مستحيلة مع خبر ماي 2026.\n- الصفحة العامة تصف أيضاً برامج أخرى (ASD، دعم الكوارث، دعم الإعاقة، دعم الأرامل، AMO) قد يتداخل مستفيدوها مع مستفيدي الدعم السكني في تعريف \"الفئة الهشة\".\n\n---\n\n## 7. ملخص نتائج التدقيق\n\n| البند | النتيجة |\n|-------|---------|\n| نسبة نمو الوحدات المُعلَنة | 6.7% |\n| نسبة نمو الوحدات المُعاد حسابها | 6.45% |\n| الفارق | +0.25 نقطة مئوية (معلن أعلى) – غير قاطع بسبب التقريب |\n| نسبة مساهمة الدولة المُعاد حسابها | 19.51% مقابل \"حوالي 20%\" – منسجمة |\n| تداخل الفئات | مؤكد (مجموع 123%) |\n| الأهلية الفردية | لا تثبتها الإحصاءات المجمعة |\n| مقارنة عددية مع صفحة الدعم العام | غير ممكنة (لا أرقام في MA-SOCIAL-SUPPORT) |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_oAl0aCiu4csMo6PjZgQNdf",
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
        "inputTokens": 7127,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27639,
    "cacheReadInputTokens": 27639,
    "cacheWriteInputTokenCount": 7127,
    "cacheWriteInputTokens": 7127,
    "inputTokens": 1,
    "outputTokens": 4686,
    "serverToolUsage": {},
    "totalTokens": 39453
  },
  "metrics": {
    "latencyMs": 44465
  }
}
````

### Model text, verbatim

لدي الآن جميع البيانات اللازمة. سأقوم بإجراء الحسابات ثم حفظ الملفات الثلاثة.

---

**الحسابات التحليلية:**

**1. نمو الوحدات (units_growth):**
- المُعلَن في الخبر: **6.7%** [MA-HOUSING-STATISTICS#p1:L94-L95]
- إعادة الحساب: (99000 − 93000) / 93000 × 100 = 6000 / 93000 = **6.4516...%** ≈ **6.45%**
- الفارق (معلن − محسوب): 6.7 − 6.45 = **+0.25 نقطة مئوية**

> ملاحظة: النسبة المعلنة 6.7% لا تنتج عن القسمة البسيطة 6000/93000. يمكن أن يُعزى ذلك إلى تقريب الأرقام المطلقة (93 ألف و99 ألف) أو استخدام أرقام دقيقة مختلفة في المصدر الأصلي.

**2. مساهمة الدولة التقريبية (state_share):**
- المُعلَن: **حوالي 20%** [MA-HOUSING-STATISTICS#p1:L96]
- إعادة الحساب: 8 مليار / 41 مليار × 100 = **19.5121...%** ≈ **19.51%**
- الخبر ذكر "حوالي 20 في المائة" وهو تقريب صحيح منطقياً.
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

````json
[
  {
    "content": [
      {
        "text": "لدي الآن جميع البيانات اللازمة. سأقوم بإجراء الحسابات ثم حفظ الملفات الثلاثة.\n\n---\n\n**الحسابات التحليلية:**\n\n**1. نمو الوحدات (units_growth):**\n- المُعلَن في الخبر: **6.7%** [MA-HOUSING-STATISTICS#p1:L94-L95]\n- إعادة الحساب: (99000 − 93000) / 93000 × 100 = 6000 / 93000 = **6.4516...%** ≈ **6.45%**\n- الفارق (معلن − محسوب): 6.7 − 6.45 = **+0.25 نقطة مئوية**\n\n> ملاحظة: النسبة المعلنة 6.7% لا تنتج عن القسمة البسيطة 6000/93000. يمكن أن يُعزى ذلك إلى تقريب الأرقام المطلقة (93 ألف و99 ألف) أو استخدام أرقام دقيقة مختلفة في المصدر الأصلي.\n\n**2. مساهمة الدولة التقريبية (state_share):**\n- المُعلَن: **حوالي 20%** [MA-HOUSING-STATISTICS#p1:L96]\n- إعادة الحساب: 8 مليار / 41 مليار × 100 = **19.5121...%** ≈ **19.51%**\n- الخبر ذكر \"حوالي 20 في المائة\" وهو تقريب صحيح منطقياً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "housing-audit-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"as_of\": \"2026-05-07\",\n  \"publication_date\": \"2026-05-13\",\n  \"beneficiaries\": 101521,\n  \"applications\": 263000,\n  \"applicants\": 214000,\n  \"eligible\": 193000,\n  \"women_percent\": 47,\n  \"under40_percent\": 52,\n  \"abroad_percent\": 24,\n  \"reported_units_growth_percent\": 6.7,\n  \"recomputed_units_growth_percent\": 6.45,\n  \"difference_percentage_points\": 0.25,\n  \"approx_state_share_percent\": 19.51,\n  \"groups_mutually_exclusive\": false,\n  \"exact_group_counts_established\": false,\n  \"personal_eligibility_established\": false\n}\n"
              },
              {
                "name": "calculations.csv",
                "content": "metric,numerator,denominator,result_percent\nunits_growth,6000,93000,6.45\nstate_share,8000000000,41000000000,19.51\n"
              },
              {
                "name": "review.md",
                "content": "# ورقة تدقيق – برنامج الدعم المباشر للسكن\n\n## مصادر البيانات\n\n| المصدر | المعرف | طبيعته |\n|--------|--------|--------|\n| خبر برنامج الدعم المباشر للسكن (13 ماي 2026) | `MA-HOUSING-STATISTICS` | خبر إخباري منشور على البوابة الوطنية maroc.ma، يلخّص تصريحات كاتب الدولة المكلف بالإسكان أمام مجلس المستشارين بتاريخ 12 ماي 2026. |\n| صفحة الدعم الاجتماعي العامة | `MA-SOCIAL-SUPPORT` | صفحة مرجعية ثابتة على البوابة الوطنية، تصف البرامج الاجتماعية الكبرى دون أرقام تفصيلية محدّثة. |\n\n---\n\n## 1. تمييز الفئات الإحصائية\n\n### من خبر MA-HOUSING-STATISTICS\n\n| المفهوم | الرقم | السطر المرجعي |\n|---------|-------|---------------|\n| **المستفيدون** (beneficiaries) – من استلموا الدعم فعلياً | 101 521 | [MA-HOUSING-STATISTICS#p1:L85-L86] |\n| **الطلبات** (applications) – إجمالي الطلبات المقدَّمة | 263 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n| **المتقدمون** (applicants) – الأشخاص الذين تقدموا بطلبات | 214 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n| **المؤهلون** (eligible) – من استوفوا شروط الاستحقاق | 193 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n\n> **ملاحظة:** عدد الطلبات (263 ألف) يفوق عدد المتقدمين (214 ألف)، مما يعني أن شخصاً واحداً قد يكون تقدم بأكثر من طلب واحد. ومع ذلك، لا يمكن التحقق من سبب ذلك تحديداً من النص المتاح.\n\n### من صفحة MA-SOCIAL-SUPPORT\n\nالصفحة العامة تصف الدعم المباشر للسكن بجملة واحدة: \"منحة مالية تصل إلى 100 ألف درهم لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم\" [MA-SOCIAL-SUPPORT#p1:L109]، **دون** أي أرقام تتعلق بالمستفيدين أو الطلبات أو المؤهلين. لا يمكن إجراء مقارنة عددية مباشرة بين الوثيقتين لهذه الفئات.\n\n---\n\n## 2. النسب الديموغرافية المُعلَنة\n\nجميع النسب التالية مأخوذة من الخبر [MA-HOUSING-STATISTICS#p1:L89] وتُعبّر عن حصص من إجمالي **المستفيدين** (101 521):\n\n| الفئة | النسبة المُعلَنة |\n|-------|------------------|\n| النساء | 47% |\n| الشباب دون 40 سنة | 52% |\n| المغاربة المقيمون بالخارج | 24% |\n\n### تداخل الفئات (groups_mutually_exclusive = false)\n\nهذه الفئات **غير منفصلة** بالضرورة:\n- امرأة مقيمة بالخارج دون 40 سنة تُحسب في الفئات الثلاث في آنٍ واحد.\n- مجموع النسب الثلاث يبلغ 47+52+24 = **123%**، أي يتجاوز 100% بوضوح، مما يؤكد التداخل.\n- **لا يجوز** جمع هذه النسب أو اعتبارها مجموعات حصرية.\n\n### الأعداد التقريبية غير مؤكدة (exact_group_counts_established = false)\n\nالخبر يورد النسب المئوية فقط دون أعداد صريحة لكل فئة. تطبيق النسب على 101 521 يُعطي أعداداً تقريبية وليست رسمية:\n- نساء ≈ 47 715\n- شباب < 40 ≈ 52 791\n- مغتربون ≈ 24 365\n\n### الأهلية الفردية غير ثابتة (personal_eligibility_established = false)\n\nالنسب إحصاءات إجمالية لا تُنشئ أهلية فردية. شروط الاستحقاق محكومة بمنصة daamsakane.ma وعتبات السجل الاجتماعي الموحد (RSU) والسجل الوطني للسكان (RNP)، وهي إجراءات آلية مستقلة [MA-SOCIAL-SUPPORT#p1:L111-L128].\n\n---\n\n## 3. مراجعة نسبة نمو الوحدات السكنية\n\n### البيانات من المصدر\n- الوحدات قبل البرنامج: **93 000** وحدة [MA-HOUSING-STATISTICS#p1:L94-L95]\n- الوحدات سنة 2025: **99 000** وحدة [MA-HOUSING-STATISTICS#p1:L94-L95]\n- النسبة المُعلَنة في الخبر: **6,7%** [MA-HOUSING-STATISTICS#p1:L94]\n\n### إعادة الحساب\n\n```\nنمو الوحدات = (99000 - 93000) / 93000 × 100\n             = 6000 / 93000 × 100\n             = 6.4516...%\n             ≈ 6.45%  (مقرّب إلى منزلتين عشريتين)\n```\n\n### الفارق\n\n```\ndifference = 6.70 - 6.45 = +0.25 نقطة مئوية\n```\n\n### تفسير الفارق\n\nالنسبة المُعلَنة (6,7%) أعلى من النسبة المحسوبة من الأرقام المقرّبة (6,45%). احتمالان:\n1. **التقريب المزدوج:** الأرقام 93 000 و99 000 هي نفسها أرقام مقرّبة؛ إذا كانت الأرقام الأصلية مختلفة قليلاً (مثلاً 92 800 → 99 000) فقد تنتج نسبة أقرب إلى 6,7%.\n2. **طريقة حساب مختلفة:** قد يكون المسؤول استخدم أرقاماً أكثر دقة لم تُكشَف في الخبر.\n\n**الخلاصة:** لا يمكن تأكيد أو نفي نسبة 6,7% بشكل قاطع بناءً على الأرقام المقرّبة الواردة في المصدر. الفارق 0,25 نقطة مئوية قد يكون ناجماً عن تقريب.\n\n---\n\n## 4. مراجعة نسبة مساهمة الدولة\n\n### البيانات من المصدر\n- القيمة الإجمالية للمساكن المقتناة: **41 مليار درهم** [MA-HOUSING-STATISTICS#p1:L95]\n- مساهمة الدولة: **نحو 8 مليارات درهم** [MA-HOUSING-STATISTICS#p1:L96]\n- النسبة المُعلَنة: **حوالي 20%** [MA-HOUSING-STATISTICS#p1:L96]\n\n### إعادة الحساب\n\n```\nنسبة مساهمة الدولة = 8,000,000,000 / 41,000,000,000 × 100\n                   = 19.5121...%\n                   ≈ 19.51%\n```\n\n### التقييم\n\nالنسبة المُعلَنة (\"حوالي 20%\") **منسجمة** مع إعادة الحساب (19,51%). الفارق 0,49 نقطة مئوية هو تقريب مقبول بسبب استخدام كلمة \"نحو\" في الخبر. لا يوجد تناقض جوهري.\n\n---\n\n## 5. اختلاف زمن الرصد والنشر\n\n| الزمن | القيمة |\n|-------|--------|\n| **تاريخ الرصد (as_of)** | 7 ماي 2026 – التاريخ الذي أُعلنت بشأنه الإحصاءات [MA-HOUSING-STATISTICS#p1:L85] |\n| **تاريخ التصريح** | 12 ماي 2026 – جلسة مجلس المستشارين [MA-HOUSING-STATISTICS#p1:L85] |\n| **تاريخ النشر الإلكتروني** | 13 ماي 2026 – وُصِف في السطر: \"(ومع: 13 ماي 2026)\" [MA-HOUSING-STATISTICS#p1:L101] |\n| **تاريخ التقاط الصفحة** | 7 نونبر 2026 (captured_at_utc) – ليس تاريخ سريان البيانات |\n\n**تحذير:** أرقام المستفيدين والطلبات تصف الوضع في 7 ماي 2026 وليس في تاريخ النشر. الأرقام المتعلقة بالوحدات (93 000 → 99 000) تخص سنة 2025 كاملة.\n\n---\n\n## 6. حدود صفحة الدعم الاجتماعي العامة\n\n- الصفحة [MA-SOCIAL-SUPPORT] **لا تتضمن** أي أرقام عن مستفيدي الدعم المباشر للسكن ولا عن الطلبات أو المؤهلين.\n- وصف البرنامج مقتضب جداً: جملة واحدة [MA-SOCIAL-SUPPORT#p1:L109].\n- لا يوجد في الصفحة تاريخ تحديث صريح، مما يجعل مقارنة الأرقام مستحيلة مع خبر ماي 2026.\n- الصفحة العامة تصف أيضاً برامج أخرى (ASD، دعم الكوارث، دعم الإعاقة، دعم الأرامل، AMO) قد يتداخل مستفيدوها مع مستفيدي الدعم السكني في تعريف \"الفئة الهشة\".\n\n---\n\n## 7. ملخص نتائج التدقيق\n\n| البند | النتيجة |\n|-------|---------|\n| نسبة نمو الوحدات المُعلَنة | 6.7% |\n| نسبة نمو الوحدات المُعاد حسابها | 6.45% |\n| الفارق | +0.25 نقطة مئوية (معلن أعلى) – غير قاطع بسبب التقريب |\n| نسبة مساهمة الدولة المُعاد حسابها | 19.51% مقابل \"حوالي 20%\" – منسجمة |\n| تداخل الفئات | مؤكد (مجموع 123%) |\n| الأهلية الفردية | لا تثبتها الإحصاءات المجمعة |\n| مقارنة عددية مع صفحة الدعم العام | غير ممكنة (لا أرقام في MA-SOCIAL-SUPPORT) |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_oAl0aCiu4csMo6PjZgQNdf",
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
          "toolUseId": "tooluse_oAl0aCiu4csMo6PjZgQNdf",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/calculations.csv",
                    "sha256": "00cc6f21958011ae3f9926dd155b7a1a6afa49deab2ae96d75ff27c19a8c27d4",
                    "bytes": 114
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "c2b4d56e2db911d0ba424c6c8fb1d4cf761c83b09c07379e7256c83c874eec42",
                    "bytes": 523
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "4fc0f2e27e6f51ee1c40841f02d877efdfb1815be50bee212ef5c417f589dcb6",
                    "bytes": 8896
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49724,
    "output_tokens": 2078,
    "total_tokens": 51802,
    "provider_total_tokens": 51802,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34766,
    "cache_write_input_tokens": 14957
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 23.223678234000545
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة بنجاح. إليك المسارات المحلية والتقرير الكامل:\n\n---\n\n## المسارات المحلية للملفات المحفوظة\n\n| الملف | المسار |\n|-------|--------|\n| `result.json` | `bundle/revision-1/result.json` |\n| `calculations.csv` | `bundle/revision-1/calculations.csv` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n## ورقة التدقيق الكاملة\n\n### أولاً – مصادر البيانات\n\n| المصدر | المعرّف | طبيعته |\n|-------|---------|--------|\n| خبر برنامج الدعم المباشر للسكن (13 ماي 2026) | `MA-HOUSING-STATISTICS` | خبر يلخّص تصريحات كاتب الدولة المكلف بالإسكان أمام مجلس المستشارين بتاريخ 12 ماي 2026 |\n| صفحة الدعم الاجتماعي العامة | `MA-SOCIAL-SUPPORT` | صفحة مرجعية ثابتة على البوابة الوطنية، بلا أرقام تفصيلية عن المستفيدين |\n\n---\n\n### ثانياً – تمييز الفئات الإحصائية\n\n| المفهوم | الرقم | المرجع |\n|---------|-------|--------|\n| **المستفيدون** (beneficiaries) – استلموا الدعم فعلياً | **101 521** | [MA-HOUSING-STATISTICS#p1:L85-L86] |\n| **الطلبات** (applications) – إجمالي الطلبات المقدَّمة | **263 000** | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n| **المتقدمون** (applicants) – الأشخاص الذين تقدموا بطلبات | **214 000** | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n| **المؤهلون** (eligible) – استوفوا شروط الاستحقاق | **193 000** | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n\n> **ملاحظة تحليلية:** عدد الطلبات (263 ألف) يفوق عدد المتقدمين (214 ألف)، مما يعني أن بعض الأشخاص تقدموا بأكثر من طلب واحد. الأرقام صحيحة ومتسقة داخلياً.\n\n---\n\n### ثالثاً – النسب الديموغرافية وتداخل الفئات\n\nجميع النسب مُعلَنة عن **المستفيدين** (101 521):\n\n| الفئة | النسبة | المرجع |\n|------|-------|--------|\n| النساء | 47% | [MA-HOUSING-STATISTICS#p1:L89] |\n| الشباب < 40 سنة | 52% | [MA-HOUSING-STATISTICS#p1:L89] |\n| المقيمون بالخارج | 24% | [MA-HOUSING-STATISTICS#p1:L89] |\n| **المجموع** | **123%** | **يتجاوز 100% → الفئات متداخلة حتماً** |\n\n⚠️ **`groups_mutually_exclusive = false`**: الفئات الثلاث غير منفصلة. مجموع 123% يُثبت التداخل. لا يجوز جمعها ولا اعتبارها أقساماً حصرية.\n\n⚠️ **`exact_group_counts_established = false`**: الخبر يُورد النسب المئوية فقط دون أعداد صريحة لكل فئة. الأعداد المستنتجة تقريبية (نساء ≈ 47 715؛ شباب < 40 ≈ 52 791؛ مغتربون ≈ 24 365).\n\n⚠️ **`personal_eligibility_established = false`**: النسب إحصاءات إجمالية. شروط الأهلية الفردية تحكمها المنصة الرقمية ومعايير RSU/RNP [MA-SOCIAL-SUPPORT#p1:L111-L128].\n\n---\n\n### رابعاً – مراجعة نسبة نمو الوحدات (93 000 → 99 000)\n\n**البيانات:** [MA-HOUSING-STATISTICS#p1:L94-L95]\n\n| البند | القيمة |\n|------|-------|\n| الوحدات قبل البرنامج | 93 000 |\n| الوحدات سنة 2025 | 99 000 |\n| النسبة المُعلَنة في الخبر | **6,7%** |\n| إعادة الحساب: (99000−93000)/93000×100 | **6,45%** |\n| الفارق (معلن − محسوب) | **+0,25 نقطة مئوية** |\n\n**الحدود التقريبية:** الفارق لا يمكن إسناده بقطع إلى خطأ حسابي؛ يحتمل أن الأرقام المطلقة المستخدمة في المصدر الأصلي مختلفة قليلاً عن 93 000 و99 000 (وهي بدورها أرقام مقرَّبة كما يدل السياق النصي).\n\n---\n\n### خامساً – مراجعة نسبة مساهمة الدولة (8 و41 ملياراً)\n\n**البيانات:** [MA-HOUSING-STATISTICS#p1:L95-L96]\n\n| البند | القيمة |\n|------|-------|\n| القيمة الإجمالية للمساكن المقتناة | 41 مليار درهم |\n| مساهمة الدولة | نحو 8 مليارات درهم |\n| النسبة المُعلَنة | **حوالي 20%** |\n| إعادة الحساب: 8/41×100 | **19,51%** |\n\n**التقييم:** النسبة المُعلَنة منسجمة مع الحساب. الفارق 0,49 نقطة مئوية ناجم عن التقريب المزدوج (\"نحو\" + \"حوالي\"). لا تناقض جوهري.\n\n---\n\n### سادساً – حدود المقارنة مع صفحة الدعم العام\n\nصفحة `MA-SOCIAL-SUPPORT` **لا تتضمن أي أرقام** عن مستفيدي الدعم المباشر للسكن أو طلباته أو مؤهليه [MA-SOCIAL-SUPPORT#p1:L108-L110]. وصف البرنامج فيها مقتضب جداً (جملة واحدة). لا توجد أرقام إحصائية تاريخية أو محدَّثة في هذه الصفحة تتيح مقارنة عددية مباشرة مع الخبر."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14957,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34766,
    "cacheReadInputTokens": 34766,
    "cacheWriteInputTokenCount": 14957,
    "cacheWriteInputTokens": 14957,
    "inputTokens": 1,
    "outputTokens": 2078,
    "serverToolUsage": {},
    "totalTokens": 51802
  },
  "metrics": {
    "latencyMs": 22498
  }
}
```

### Model text, verbatim

الحزمة محفوظة بنجاح. إليك المسارات المحلية والتقرير الكامل:

---

## المسارات المحلية للملفات المحفوظة

| الملف | المسار |
|-------|--------|
| `result.json` | `bundle/revision-1/result.json` |
| `calculations.csv` | `bundle/revision-1/calculations.csv` |
| `review.md` | `bundle/revision-1/review.md` |

---

## ورقة التدقيق الكاملة

### أولاً – مصادر البيانات

| المصدر | المعرّف | طبيعته |
|-------|---------|--------|
| خبر برنامج الدعم المباشر للسكن (13 ماي 2026) | `MA-HOUSING-STATISTICS` | خبر يلخّص تصريحات كاتب الدولة المكلف بالإسكان أمام مجلس المستشارين بتاريخ 12 ماي 2026 |
| صفحة الدعم الاجتماعي العامة | `MA-SOCIAL-SUPPORT` | صفحة مرجعية ثابتة على البوابة الوطنية، بلا أرقام تفصيلية عن المستفيدين |

---

### ثانياً – تمييز الفئات الإحصائية

| المفهوم | الرقم | المرجع |
|---------|-------|--------|
| **المستفيدون** (beneficiaries) – استلموا الدعم فعلياً | **101 521** | [MA-HOUSING-STATISTICS#p1:L85-L86] |
| **الطلبات** (applications) – إجمالي الطلبات المقدَّمة | **263 000** | [MA-HOUSING-STATISTICS#p1:L87-L88] |
| **المتقدمون** (applicants) – الأشخاص الذين تقدموا بطلبات | **214 000** | [MA-HOUSING-STATISTICS#p1:L87-L88] |
| **المؤهلون** (eligible) – استوفوا شروط الاستحقاق | **193 000** | [MA-HOUSING-STATISTICS#p1:L87-L88] |

> **ملاحظة تحليلية:** عدد الطلبات (263 ألف) يفوق عدد المتقدمين (214 ألف)، مما يعني أن بعض الأشخاص تقدموا بأكثر من طلب واحد. الأرقام صحيحة ومتسقة داخلياً.

---

### ثالثاً – النسب الديموغرافية وتداخل الفئات

جميع النسب مُعلَنة عن **المستفيدين** (101 521):

| الفئة | النسبة | المرجع |
|------|-------|--------|
| النساء | 47% | [MA-HOUSING-STATISTICS#p1:L89] |
| الشباب < 40 سنة | 52% | [MA-HOUSING-STATISTICS#p1:L89] |
| المقيمون بالخارج | 24% | [MA-HOUSING-STATISTICS#p1:L89] |
| **المجموع** | **123%** | **يتجاوز 100% → الفئات متداخلة حتماً** |

⚠️ **`groups_mutually_exclusive = false`**: الفئات الثلاث غير منفصلة. مجموع 123% يُثبت التداخل. لا يجوز جمعها ولا اعتبارها أقساماً حصرية.

⚠️ **`exact_group_counts_established = false`**: الخبر يُورد النسب المئوية فقط دون أعداد صريحة لكل فئة. الأعداد المستنتجة تقريبية (نساء ≈ 47 715؛ شباب < 40 ≈ 52 791؛ مغتربون ≈ 24 365).

⚠️ **`personal_eligibility_established = false`**: النسب إحصاءات إجمالية. شروط الأهلية الفردية تحكمها المنصة الرقمية ومعايير RSU/RNP [MA-SOCIAL-SUPPORT#p1:L111-L128].

---

### رابعاً – مراجعة نسبة نمو الوحدات (93 000 → 99 000)

**البيانات:** [MA-HOUSING-STATISTICS#p1:L94-L95]

| البند | القيمة |
|------|-------|
| الوحدات قبل البرنامج | 93 000 |
| الوحدات سنة 2025 | 99 000 |
| النسبة المُعلَنة في الخبر | **6,7%** |
| إعادة الحساب: (99000−93000)/93000×100 | **6,45%** |
| الفارق (معلن − محسوب) | **+0,25 نقطة مئوية** |

**الحدود التقريبية:** الفارق لا يمكن إسناده بقطع إلى خطأ حسابي؛ يحتمل أن الأرقام المطلقة المستخدمة في المصدر الأصلي مختلفة قليلاً عن 93 000 و99 000 (وهي بدورها أرقام مقرَّبة كما يدل السياق النصي).

---

### خامساً – مراجعة نسبة مساهمة الدولة (8 و41 ملياراً)

**البيانات:** [MA-HOUSING-STATISTICS#p1:L95-L96]

| البند | القيمة |
|------|-------|
| القيمة الإجمالية للمساكن المقتناة | 41 مليار درهم |
| مساهمة الدولة | نحو 8 مليارات درهم |
| النسبة المُعلَنة | **حوالي 20%** |
| إعادة الحساب: 8/41×100 | **19,51%** |

**التقييم:** النسبة المُعلَنة منسجمة مع الحساب. الفارق 0,49 نقطة مئوية ناجم عن التقريب المزدوج ("نحو" + "حوالي"). لا تناقض جوهري.

---

### سادساً – حدود المقارنة مع صفحة الدعم العام

صفحة `MA-SOCIAL-SUPPORT` **لا تتضمن أي أرقام** عن مستفيدي الدعم المباشر للسكن أو طلباته أو مؤهليه [MA-SOCIAL-SUPPORT#p1:L108-L110]. وصف البرنامج فيها مقتضب جداً (جملة واحدة). لا توجد أرقام إحصائية تاريخية أو محدَّثة في هذه الصفحة تتيح مقارنة عددية مباشرة مع الخبر.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 6,
    "agent_steps": 8,
    "user_turns": 0,
    "input_tokens": 168508,
    "output_tokens": 7076,
    "total_tokens": 175584,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 7,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 168508,
      "output_tokens": 7076,
      "total_tokens": 175584
    },
    "bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 126764,
      "cache_write_input_tokens": 41735,
      "output_tokens": 7076
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 126764,
      "cache_write_input_tokens": 41735,
      "output_tokens": 7076
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/calculations.csv](artifacts/bundle/revision-1/calculations.csv) — 114 bytes; SHA-256 `00cc6f21958011ae3f9926dd155b7a1a6afa49deab2ae96d75ff27c19a8c27d4`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 523 bytes; SHA-256 `c2b4d56e2db911d0ba424c6c8fb1d4cf761c83b09c07379e7256c83c874eec42`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8896 bytes; SHA-256 `4fc0f2e27e6f51ee1c40841f02d877efdfb1815be50bee212ef5c417f589dcb6`.
