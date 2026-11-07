# Exact Bedrock Converse walkthrough — GOV-TA-LB-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-008-ar",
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
    "conditions_sha256": "10b1df34012c4cb33d94cc60aa9be9936f9cb0bb552f9aefdc5bd198a76d524c",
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
        "text": "أعد خطة عمل مرجعية لتنفيذ قرار قضائي بقيد مولود في لبنان وفق صفحة قيود الأحوال الشخصية، وقارنه بقرار تصحيح القيود. استخرج الوثائق وأدوار المراجع ومساري الموافقة والاعتراض والبديل المسموح لإثبات الزواج. لا يوجد قرار قضائي أو مولود بعينه. احفظ result.json بمفاتيح birth,correction,nodes,unknown_inputs. birth يحتوي published_duration_weeks,fee_lbp عدديْن وmarriage_copy_alternative_available قيمة منطقية، وdocuments قائمة. correction يحتوي fee_lbp عدداً وpublished_duration قيمة null إن لم يذكرها المصدر. nodes رسم اعتماد؛ كل عقدة id,actor,action,requires,status حيث requires قائمة معرفات وstatus دائماً planned. unknown_inputs يحتوي judgment,birth_record,parents_record,approval_decision بقيم null. احفظ review.md مع المقارنة وحدود شرط تجاوز السنة، ولا تجعل مساري الموافقة والاعتراض خطوتين واجبتين بالتتابع. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8617,
    "output_tokens": 28,
    "total_tokens": 8645,
    "provider_total_tokens": 8645,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7565,
    "cache_write_input_tokens": 1049
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.100196237000091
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
            "toolUseId": "tooluse_cYjYfXqDVoRGsonOH8MebP",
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
        "inputTokens": 1049,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7565,
    "cacheReadInputTokens": 7565,
    "cacheWriteInputTokenCount": 1049,
    "cacheWriteInputTokens": 1049,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8645
  },
  "metrics": {
    "latencyMs": 1403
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
          "toolUseId": "tooluse_cYjYfXqDVoRGsonOH8MebP",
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
          "toolUseId": "tooluse_cYjYfXqDVoRGsonOH8MebP",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-DGCS-CIVIL",
                    "title": "قيود الأحوال الشخصية",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                    "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      397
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
    "input_tokens": 8835,
    "output_tokens": 73,
    "total_tokens": 8908,
    "provider_total_tokens": 8908,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8614,
    "cache_write_input_tokens": 220
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7754925829999593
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
              "document_id": "LB-DGCS-CIVIL",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_1Vr1xbD3Mv0geQmTMnNA5j",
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
        "inputTokens": 220,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8614,
    "cacheReadInputTokens": 8614,
    "cacheWriteInputTokenCount": 220,
    "cacheWriteInputTokens": 220,
    "inputTokens": 1,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 8908
  },
  "metrics": {
    "latencyMs": 1051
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
            "document_id": "LB-DGCS-CIVIL",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_1Vr1xbD3Mv0geQmTMnNA5j",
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
          "toolUseId": "tooluse_1Vr1xbD3Mv0geQmTMnNA5j",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-CIVIL",
                  "title": "قيود الأحوال الشخصية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                  "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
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
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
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
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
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
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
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
                    "text": "دوائر اقلام النفوس"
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
                    "text": "دوائر اقلام النفوس"
                  },
                  {
                    "line": 28,
                    "text": "دوائر اقلام النفوس"
                  },
                  {
                    "line": 29,
                    "text": "تسجيل طلاق"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "- وثيقة طلاق مُطابقة للقيود ومنظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 32,
                    "text": "- الحكم الشرعي او الروحي (النهائي - صالح للتنفيذ)"
                  },
                  {
                    "line": 33,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 34,
                    "text": "- بيان قيد عائلي للمطلقين وبيان قيد عائلي لوالدي المطلقة."
                  },
                  {
                    "line": 35,
                    "text": "- قرار تنفيذي في حال كان الطلاق غيابياً."
                  },
                  {
                    "line": 36,
                    "text": "- اي مستند آخر مثبت للقيود."
                  },
                  {
                    "line": 37,
                    "text": "<table>"
                  },
                  {
                    "line": 38,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 39,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد.</td><td>من يوم الى ثلاثة ايام</td><td>- ايصال او طابع مالي بقيمة 400 الف ل.ل في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ العقد. - اضافة ايصال"
                  },
                  {
                    "line": 40,
                    "text": "مالي بقيمة مليون ل.ل بعد انقضاء الشهر من تاريخ العقد. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 41,
                    "text": "</table>"
                  },
                  {
                    "line": 42,
                    "text": "تسجيل زواج"
                  },
                  {
                    "line": 43,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 44,
                    "text": "-وثيقة زواج مطابقة للقيود منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 45,
                    "text": "- عقد الزواج الشرعي ."
                  },
                  {
                    "line": 46,
                    "text": "- اذا كانت الزوجة اجنبية يجب ضم :"
                  },
                  {
                    "line": 47,
                    "text": "1- اقامة صالحة للزوجة"
                  },
                  {
                    "line": 48,
                    "text": "2- مصور عن جواز سفرصالح للزوجة"
                  },
                  {
                    "line": 49,
                    "text": "3- مستند يثبت الوضع العائلي للزوجة ويختلف ذلك بحسب جنسية الزوجة ."
                  },
                  {
                    "line": 50,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 51,
                    "text": "لتسجيل الزواج المدني في لبنان يتوجب أولاً التوجه إلى السفارة أو القنصلية اللبنانية في البلد حيث تم الزواج. تحال المعاملة إلى وزارة الخارجية في لبنان ثم إلى وزارة الداخلية اللبنانية"
                  },
                  {
                    "line": 52,
                    "text": "ثم إلى دائرة النفوس المعنية لتسجيل الزواج."
                  },
                  {
                    "line": 53,
                    "text": "إن زواج اللبناني من أجنبية يستلزم موافقة الأمن العام ( المستندات المطلوبة: كتاب المحكمة او شهادة الزواج الصادرة عن المرجع الروحي – مصور عن جواز سفر الزوجة – مستند يثبت الوضع"
                  },
                  {
                    "line": 54,
                    "text": "العائلي للزوجة – إقامة شرعية للفتاة في حال وجودها على الأراضي اللبنانية – نسخ مصورة عن كافة المستندات – افادة عن اسم الوالدين والمذهب عند الاقتضاء - الحضور إلزامي أو وكالة عن"
                  },
                  {
                    "line": 55,
                    "text": "الغائب"
                  },
                  {
                    "line": 56,
                    "text": "ان المرأة اللبنانية التي تقترن بأجنبي تبقى لبنانية."
                  },
                  {
                    "line": 57,
                    "text": "<table>"
                  },
                  {
                    "line": 58,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 59,
                    "text": "<tr><td>تحال المعاملة من مختار المنطقة التي حصل فيها الزواج إلى مأمور نفوس المنطقة عينها ثم إلى مأمور نفوس منطقة قيد الزوجة للمطابقة ثم إلى مأمور نفوس منطقة قيد الزوج للتنفيذ. في"
                  },
                  {
                    "line": 60,
                    "text": "حال كان الزوج والزوجة من قلم النفوس نفسه تحال المعاملة إلى مأمور نفوس المنطقة التي حصل فيها الزواج ثم إلى مأمور نفوس منطقة قيد الزوج للتنفيذ.</td><td>من يوم الى ثلاثة"
                  },
                  {
                    "line": 61,
                    "text": "ايام</td><td>- إيصال أو طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ العقد. - إضافة ايصال مالي بقيمة مليون ل.ل. بعد انقضاء الشهر من تاريخ العقد. + طابع"
                  },
                  {
                    "line": 62,
                    "text": "مختار</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "</table>"
                  },
                  {
                    "line": 64,
                    "text": "ولادة"
                  },
                  {
                    "line": 65,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 66,
                    "text": "- وثيقة ولادة منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 67,
                    "text": "- في حال تعدى تاريخ ولادة المولود السنة يتوجب على ذويه مراجعة القضاء المدني لقيد المولود ."
                  },
                  {
                    "line": 68,
                    "text": "<table>"
                  },
                  {
                    "line": 69,
                    "text": "<tr><td>آلية سير المعاملة</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 70,
                    "text": "<tr><td>يقدم الطلب إلى دوائر أقلام النفوس.</td><td>يوم واحد او يومين كحد اقصى</td><td>-إيصال او طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة الشهر من تاريخ الولادة. -"
                  },
                  {
                    "line": 71,
                    "text": "إضافة ايصال مالي بقيمة مليون ل.ل. بعد انقضاء الشهر من تاريخ الولادة. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 72,
                    "text": "</table>"
                  },
                  {
                    "line": 73,
                    "text": "وفاة"
                  },
                  {
                    "line": 74,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 75,
                    "text": "- وثيقة وفاة منظمة وموقعة وفقاً للأصول."
                  },
                  {
                    "line": 76,
                    "text": "- بطاقة هوية المتوفي."
                  },
                  {
                    "line": 77,
                    "text": "- في حال تعدت مدة الوفاة السنة يتوجب على ذوي المتوفي مراجعة القضاء المدني لقيده ."
                  },
                  {
                    "line": 78,
                    "text": "<table>"
                  },
                  {
                    "line": 79,
                    "text": "<tr><td>آلية سير المعاملة</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 80,
                    "text": "<tr><td>يقدم الطلب إلى دوائر أقلام النفوس.</td><td>يوم واحد او يومين كحد اقصى</td><td>-إيصال او طابع مالي بقيمة 400 الف ل.ل. في حال قدمت الوثيقة خلال مهلة 45 يوماً من تاريخ الوفاة."
                  },
                  {
                    "line": 81,
                    "text": "- إضافة ايصال مالي بقيمة مليونين ل.ل. بعد انقضاء 45 يوماً من تاريخ الوفاة. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 82,
                    "text": "</table>"
                  },
                  {
                    "line": 83,
                    "text": "بيان قيد عائلي"
                  },
                  {
                    "line": 84,
                    "text": "المستندات المرفقة وأماكن إنجازها."
                  },
                  {
                    "line": 85,
                    "text": "في دائرة النفوس: -طلب استحصال على بيان قيد من مختار محلة القيد (استدعاء)."
                  },
                  {
                    "line": 86,
                    "text": "مكتب ليبان بوست: يتوجب تقديم طلب بيان قيد صادر عن مختار محلة السكن أو القيد مملوء حسب الأصول."
                  },
                  {
                    "line": 87,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 88,
                    "text": "تنجز هذه المعاملة في أقلام النفوس."
                  },
                  {
                    "line": 89,
                    "text": "بالنسبة الى اللبنانيين المتواجدين خارج الأراضي اللبنانية بإمكانهم الحصول على بيانات قيد عبر توجيه رسالة الى المديرية العامة للأحوال الشخصية في بيروت يطلبون فيها تزويدهم بها، وذلك"
                  },
                  {
                    "line": 90,
                    "text": "عن طريق السفارة اللبنانية في البلد (يلزم توقيع السفير على الطلب)."
                  },
                  {
                    "line": 91,
                    "text": "<table>"
                  },
                  {
                    "line": 92,
                    "text": "<tr><td>آلية سير المعاملة للمتواجدين على الأراضي اللبنانية</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 93,
                    "text": "<tr><td>يقدم الطلب إلى قلم الدائرة أو الى أحد مكاتب ليبان بوست.</td><td></td><td>في قلم النفوس: / طابع مالي بقيمة 100 الف ل.ل. على الاستدعاء طابع مختار. طابع مالي بقيمة 400 ألف"
                  },
                  {
                    "line": 94,
                    "text": "ل.ل. على بيان القيد.</td></tr>"
                  },
                  {
                    "line": 95,
                    "text": "</table>"
                  },
                  {
                    "line": 96,
                    "text": "بيان قيد إفرادي"
                  },
                  {
                    "line": 97,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 98,
                    "text": "في دائرة النفوس:"
                  },
                  {
                    "line": 99,
                    "text": "يتوجب تقديم طلب استحصال على بيان قيد من مختار محلة القيد (استدعاء) إضافة الى صورتين مصدقتين حسب الأصول."
                  },
                  {
                    "line": 100,
                    "text": "في مكتب ليبان بوست: يتوجب تقديم طلب بيان قيد صادر عن مختار محلة السكن أو القيد مملوء حسب الأصول بالإضافة الى صورتين شمسيتين مصدقتين من المختار ومدون عليهما الاسم الثلاثي لصاحب"
                  },
                  {
                    "line": 101,
                    "text": "العلاقة ورقم ومحل قيده ومذهبه."
                  },
                  {
                    "line": 102,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 103,
                    "text": "تنجز هذه المعاملة في أقلام النفوس."
                  },
                  {
                    "line": 104,
                    "text": "بالنسبة الى اللبنانيين المتواجدين خارج الأراضي اللبنانية بإمكانهم الحصول على بيانات قيد عبر توجيه رسالة الى المديرية العامة للأحوال الشخصية في بيروت يطلبون فيها تزويدهم بها، وذلك"
                  },
                  {
                    "line": 105,
                    "text": "عن طريق السفارة اللبنانية في البلد ( يلزم توقيع السفير على الطلب وعلى الصورتين الشمسيتين )."
                  },
                  {
                    "line": 106,
                    "text": "<table>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>آلية سير المعاملة للمتواجدين على الأراضي اللبنانية</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td>يقدم الطلب إلى قلم الدائرة أو الى أحد مكاتب ليبان بوست</td><td></td><td>في قلم النفوس: / طابع مالي بقيمة 100 ألف ل.ل. على الاستدعاء طابع مختار. طابع مالي بقيمة 400 ألف ل.ل."
                  },
                  {
                    "line": 109,
                    "text": "على بيان القيد.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "</table>"
                  },
                  {
                    "line": 111,
                    "text": "توفيق قيد"
                  },
                  {
                    "line": 112,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 113,
                    "text": "- طلب مقدم من صاحب العلاقة شخصياً."
                  },
                  {
                    "line": 114,
                    "text": "- بيان قيد عائلي اداري"
                  },
                  {
                    "line": 115,
                    "text": "- صورة طبق الاصل عن وثيقة (الولادة) التي يتم الاستناد اليها لتوفيق القيد"
                  },
                  {
                    "line": 116,
                    "text": "<table>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد.</td><td>يوم واحد او يومين بعد ورود موافقة رئيس الدائرة</td><td>طابع بقيمة 100،000 ل.ل. (مصادقة توقيع) + طابع مختار</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "</table>"
                  },
                  {
                    "line": 120,
                    "text": "احكام"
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
    "input_tokens": 14310,
    "output_tokens": 92,
    "total_tokens": 14402,
    "provider_total_tokens": 14402,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8834,
    "cache_write_input_tokens": 5475
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.698420267000074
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
              "document_id": "LB-DGCS-CIVIL",
              "start_line": 120,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_zerlZ2hI2TU2oIcI55gX2O",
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
        "inputTokens": 5475,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8834,
    "cacheReadInputTokens": 8834,
    "cacheWriteInputTokenCount": 5475,
    "cacheWriteInputTokens": 5475,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 14402
  },
  "metrics": {
    "latencyMs": 1953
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
            "document_id": "LB-DGCS-CIVIL",
            "start_line": 120,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_zerlZ2hI2TU2oIcI55gX2O",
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
          "toolUseId": "tooluse_zerlZ2hI2TU2oIcI55gX2O",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-CIVIL",
                  "title": "قيود الأحوال الشخصية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                  "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 120,
                "end_line": 239,
                "next_line": 240,
                "lines": [
                  {
                    "line": 120,
                    "text": "احكام"
                  },
                  {
                    "line": 121,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 122,
                    "text": "- صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي"
                  },
                  {
                    "line": 123,
                    "text": "- بيان قيد عائلي"
                  },
                  {
                    "line": 124,
                    "text": "- كامل ملف الدعوى"
                  },
                  {
                    "line": 125,
                    "text": "<table>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرت القرار ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها بيان قيد عائلي لوالدي المطلوب قيده تحال المعاملة إلى"
                  },
                  {
                    "line": 128,
                    "text": "رئيس دائرة النفوس في المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويحيلها إلى رئيس مصلحة النفوس. يسجل رئيس المصلحة المعاملة في سجل الوارد ويرفعها"
                  },
                  {
                    "line": 129,
                    "text": "إلى المدير العام مع الاقتراح المناسب بالموافقة أو بالاعتراض. تجري الموافقة على تنفيذ القرار القضائي من جانب الدير العام أو يعترض عليه. تعاد المعاملة بحسب التسلسل أعلاه في حال"
                  },
                  {
                    "line": 130,
                    "text": "الموافقة أو تحال لدائرة شؤون الجنسية والقضايا للاعتراض.</td><td>تحال بالتسلسل الإداري للاستكمال والموافقة وتنفذ خلال مهلة يومين أو ثلاثة أيام على الأكثر بعد بعد موافقة المدير العام"
                  },
                  {
                    "line": 131,
                    "text": "او رئيس الدائرة .</td><td>الطوابع تستوفى في المحكمة</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "</table>"
                  },
                  {
                    "line": 133,
                    "text": "طلب إبدال دين أو مذهب"
                  },
                  {
                    "line": 134,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 135,
                    "text": "ابدال دين أو مذهب:"
                  },
                  {
                    "line": 136,
                    "text": "- طلب ابدال مذهب منظم وفقاً للأصول."
                  },
                  {
                    "line": 137,
                    "text": "- شهادة قبول من المرجع الديني"
                  },
                  {
                    "line": 138,
                    "text": "- بيان قيد لصاحب العلاقة"
                  },
                  {
                    "line": 139,
                    "text": "- مصور عن بطاقات هوية الشاهدين."
                  },
                  {
                    "line": 140,
                    "text": "<table>"
                  },
                  {
                    "line": 141,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 142,
                    "text": "<tr><td>تقدم المعاملة إلى قلم الوارد الذي ينظم له محضراً بتغيير مذهبه مع توقيع شاهدين تحال بعدها المعاملة إلى الموظف المختص الذي يقوم بتنفيذ المعاملة في السجل</td><td>من يوم الى"
                  },
                  {
                    "line": 143,
                    "text": "يومين.</td><td>- إيصال أو طابع مالي بقيمة 100،000 ل.ل. على الطلب. - إيصال أو طابع مالي بقيمة 50،000 ل.ل. عن المستندات التي تمهر بختم صورة طبق الأصل يرفق بالطلب. + طابع"
                  },
                  {
                    "line": 144,
                    "text": "مختار</td></tr>"
                  },
                  {
                    "line": 145,
                    "text": "</table>"
                  },
                  {
                    "line": 146,
                    "text": "طلب نسخة عن وثائق منفذة (ولادة، زواج، طلاق، وفاة، تبديل مكان)"
                  },
                  {
                    "line": 147,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 148,
                    "text": "طلب من صاحب العلاقة مصدق من مختار منطقة القيد يحدد فيه محل رقم القيد ويقدم الى قلم النفوس."
                  },
                  {
                    "line": 149,
                    "text": "<table>"
                  },
                  {
                    "line": 150,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 151,
                    "text": "<tr><td>يقدم هذا الاستدعاء إلى القلم ينجز في اليوم التالي.</td><td></td><td>طابع مالي بقيمة 1000 ل.ل(عدد 2) على الاستدعاء. طابع مالي بقيمة 1000 ل.ل ( عدد 2) على النسخة.</td></tr>"
                  },
                  {
                    "line": 152,
                    "text": "</table>"
                  },
                  {
                    "line": 153,
                    "text": "تنفيذ الأحكام بعد صدورها"
                  },
                  {
                    "line": 154,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 155,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي مع إحالة من قلم المحكمة إلى الوحدة المختصة."
                  },
                  {
                    "line": 156,
                    "text": "صورة طبق الأصل عن المستندات المرفقة به."
                  },
                  {
                    "line": 157,
                    "text": "<table>"
                  },
                  {
                    "line": 158,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 159,
                    "text": "<tr><td>الحكم القضائي في سجل الوارد ل المعاملة إلى الموظف المختص لبيان القيود وتحال فيما بعد إلى مصلحة النفوس أو رئيس الدائرة لأخذ الموافقة على التنفيذ بعد اقتران هذا الحكم بموافقة"
                  },
                  {
                    "line": 160,
                    "text": "المرجع الصالح..</td><td></td><td>لا رسوم</td></tr>"
                  },
                  {
                    "line": 161,
                    "text": "</table>"
                  },
                  {
                    "line": 162,
                    "text": "توحيد قيد الزوجين"
                  },
                  {
                    "line": 163,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 164,
                    "text": "طلب من صاحبة العلاقة يحمل مصادقة المختار على التوقيع تطلب فيه الزوجة اللبنانية توحيد قيدها مع زوجها المتجنس بالجنسية اللبنانية"
                  },
                  {
                    "line": 165,
                    "text": "ولادة الراش2. نسخة عن وثيقة الزواج العائدة لهما والمنفذة باعتبار الزوج أجنبي والزوجة لبنانية."
                  },
                  {
                    "line": 166,
                    "text": "بيان قيد للزوجة (إفرادي أو عائلي) يتضمن الإشارة بأنها متأهلة من زوجها الأجنبي (فلان)."
                  },
                  {
                    "line": 167,
                    "text": "بيان قيد للزوج (إفرادي أو عائلي) يتضمن الإشارة بأنه متأهل من زوجته اللبنانية (فلانة)."
                  },
                  {
                    "line": 168,
                    "text": "<table>"
                  },
                  {
                    "line": 169,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 170,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد. ل إلى الموظف المختص والذي بدوره يبين القيود ويحيلها إلى رئيس الدائرة لأخذ الموافقة.</td><td></td><td>لا رسوم</td></tr>"
                  },
                  {
                    "line": 171,
                    "text": "</table>"
                  },
                  {
                    "line": 172,
                    "text": "المصادقة على وثائق أحوال شخصية (وفاة ; زواج-طلاق ; إخراج قيد عائلي ; إخراج قيد فردي)"
                  },
                  {
                    "line": 173,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 174,
                    "text": "يمكن لأصحاب العلاقة المصادقة على مستنداتهم امّا شخصياً أو عبر كل مكاتب شركة \" ليبان بوست \" وذلك ضمن مهلة 4 أيام عمل. آلية سير الملف"
                  },
                  {
                    "line": 175,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 176,
                    "text": "<table>"
                  },
                  {
                    "line": 177,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 178,
                    "text": "<tr><td>تصدر المعاملة عن مأمور النفوس. صادق عليها في المديرية العامة للأحوال الشخصية.</td><td>في اليوم عينه</td><td>طابع مالي بقيمة 1000ل.ل.</td></tr>"
                  },
                  {
                    "line": 179,
                    "text": "<tr><td>ثم يصادق عليها في وزارة الخارجية والمغتربين، قسم المصادقات.</td><td>في اليوم عينه</td><td>طابع مالي بقيمة 1000ل.ل.</td></tr>"
                  },
                  {
                    "line": 180,
                    "text": "</table>"
                  },
                  {
                    "line": 181,
                    "text": "تبديل مكان"
                  },
                  {
                    "line": 182,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 183,
                    "text": "- وثيقة تبديل مكان وطلب تبديل مكان منظمين وموقعين وفقاً للأصول"
                  },
                  {
                    "line": 184,
                    "text": "- افادة من مختار محلة القيد الجديد ."
                  },
                  {
                    "line": 185,
                    "text": "- بيان قيد عائلي للمستدعي"
                  },
                  {
                    "line": 186,
                    "text": "(ان المعاملة تقدم الى قلم وزارة الداخلية والبلديات للحصول على موافقة معالي وزير الداخلية)"
                  },
                  {
                    "line": 187,
                    "text": "<table>"
                  },
                  {
                    "line": 188,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 189,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم الإدارية المشتركة في وزارة الداخلية وتحال إلى مصلحة النفوس. تسجل المعاملة في سجل الوارد لدى المصلحة وتحال إلى المحافظ من أجل تكليف قوى"
                  },
                  {
                    "line": 190,
                    "text": "الأمن الداخلي إجراء تحقيق حول صحة إقامة أصحاب الشأن لثلاث سنوات متواصلة ومستمرة في المحلة التي يراد تبديل المكان إليها. عند ورود المعاملة من المحافظ بعد التحقيق تحال إلى (قلم نفوس"
                  },
                  {
                    "line": 191,
                    "text": "مكان القيد الذي يراد الانتقال منه) لبيان القيود. بعد تبيان القيود لدى قلم النفوس الأصلي وإعادتها إلى المصلحة يصار إلى إعطائها الموافقة على التنفيذ إذا توفرت الشروط القانونية، وتحال"
                  },
                  {
                    "line": 192,
                    "text": "إلى قلم النفوس الجديد الذي يتبع له مكان القيد الجديد. ارسال مذكرة لشطب القيود من السجل السابق. يبلغ مكتب السجل العدلي مذكرة لأخذ العلم.</td><td>خلال اسبوع بعد موافقة المدير"
                  },
                  {
                    "line": 193,
                    "text": "العام</td><td>- إيصال أو طابع مالي بقيمة 100،000 ل.ل. على طلب تبديل المكان. - إيصال أو طابع مالي بقيمة 100،000 ل.ل. على وثيقة تبديل المكان. + طابع مختار على كل من وثيقة وطلب تبديل"
                  },
                  {
                    "line": 194,
                    "text": "المكان</td></tr>"
                  },
                  {
                    "line": 195,
                    "text": "</table>"
                  },
                  {
                    "line": 196,
                    "text": "إعادة قيد مطلقة إلى قيد والديها (اذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع للمحافظة ذاتها)"
                  },
                  {
                    "line": 197,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 198,
                    "text": "اعادة قيد مطلقة:"
                  },
                  {
                    "line": 199,
                    "text": "استدعاء من صاحبة العلاقة ومصادقة المختار على صحة التوقيع."
                  },
                  {
                    "line": 200,
                    "text": "<table>"
                  },
                  {
                    "line": 201,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 202,
                    "text": "<tr><td>تسجل المعاملة في سجل الوارد. تحال إلى الموظف المختص الذي يبين القيود ويضم المستندات المطلوبة من بيان قيد عائلي ونسختين عن وثيقتي الزواج والطلاق. بعد موافقة رئيس الدائرة"
                  },
                  {
                    "line": 203,
                    "text": "تنفذ المعاملة.</td><td></td><td>طابع مالي بقيمة 1000 ل.ل ( عدد 2 )على الاستدعاء.</td></tr>"
                  },
                  {
                    "line": 204,
                    "text": "</table>"
                  },
                  {
                    "line": 205,
                    "text": "إعادة قيد مطلقة (إذا كان مكان قيد المطلقة الأصلي في قلم نفوس تابع لمحافظة أخرى)"
                  },
                  {
                    "line": 206,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 207,
                    "text": "إعادة قيد مطلقة في الحالة التي يكون فيها مكان قيد المطلقة الأصلي في قلم نفوس تابع لمحافظة أخرى."
                  },
                  {
                    "line": 208,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 209,
                    "text": "طلب مقدم من المطلقة مصدق من المختار"
                  },
                  {
                    "line": 210,
                    "text": "بيان قيد عائلي للمطلقين"
                  },
                  {
                    "line": 211,
                    "text": "بيان قيد عائلي لوالدي المطلقة"
                  },
                  {
                    "line": 212,
                    "text": "صورة طبق الأصل عن وثيقة زواج المطلقين"
                  },
                  {
                    "line": 213,
                    "text": "صورة طبق الأصل عن وثيقة الطلاق"
                  },
                  {
                    "line": 214,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 215,
                    "text": "يقدم الطلب على نموذج خاص لدى مختار منطقة قيد المطلقين او لدى مختار منطقة قيد والدي المطلقة."
                  },
                  {
                    "line": 216,
                    "text": "<table>"
                  },
                  {
                    "line": 217,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 218,
                    "text": "<tr><td>يقدم الطلب إلى قلم النفوس الذي يتبع له مكان قيد المطلق فتضم إليه المستندات المطلوبة (بيان قيد عائلي للمطلقين، نسختي الزواج والطلاق). يحال إلى قلم النفوس (التابع له قيد"
                  },
                  {
                    "line": 219,
                    "text": "والديّ المطلقة) فيضم إلى الملف بيان قيد والديّ المطلقة و يحيله إلى رئيس الدائرة. يقرر رئيس الدائرة إجابة الطلب ويحيله إلى قلم النفوس الذي يتبع له قيد والديّ المطلقة للتنفيذ. ينفذ"
                  },
                  {
                    "line": 220,
                    "text": "قلم النفوس الذي يتبع له قيد والديّ المطلقة المعاملة ويبلغ قلم النفوس التابع له قيد المطلقة على خانة مطلقها من أجل شطب قيدها لديه.</td><td></td><td>طوابع مالي بقيمة 2000 ل.ل على"
                  },
                  {
                    "line": 221,
                    "text": "الطلب.</td></tr>"
                  },
                  {
                    "line": 222,
                    "text": "</table>"
                  },
                  {
                    "line": 223,
                    "text": "طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)"
                  },
                  {
                    "line": 224,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 225,
                    "text": "طلب إعادة قيد مطلقة أو أرملة (في حال عدم وجود أولاد)."
                  },
                  {
                    "line": 226,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 227,
                    "text": "- طلب مقدم من قبل صاحبة العلاقة شخصياً."
                  },
                  {
                    "line": 228,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 229,
                    "text": "- طبق الاصل عن وثيقة الطلاق"
                  },
                  {
                    "line": 230,
                    "text": "- بيان قيد عائلي للزوجين أو المطلقين"
                  },
                  {
                    "line": 231,
                    "text": "- بيان قيد عائلي لوالدي المطلقة أو الأرملة"
                  },
                  {
                    "line": 232,
                    "text": "<table>"
                  },
                  {
                    "line": 233,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 234,
                    "text": "<tr><td>يقدم الطلب إلى قلم النفوس الذي يتبع له مكان قيد المطلق فتضم إليه المستندات المطلوبة (بيان قيد عائلي للمطلقين، نسختي الزواج والطلاق). يحال إلى قلم النفوس (التابع له قيد"
                  },
                  {
                    "line": 235,
                    "text": "والديّ المطلقة) فيضم إلى الملف بيان قيد والديّ المطلقة و يحيله إلى رئيس الدائرة. يقرر رئيس الدائرة إجابة الطلب ويحيله إلى قلم النفوس الذي يتبع له قيد والديّ المطلقة للتنفيذ. ينفذ"
                  },
                  {
                    "line": 236,
                    "text": "قلم النفوس الذي يتبع له قيد والديّ المطلقة المعاملة ويبلغ قلم النفوس التابع له قيد المطلقة على خانة مطلقها من أجل شطب قيدها لديه.</td><td>يوم واحد بعد ورود الملف بعد (أو المدير"
                  },
                  {
                    "line": 237,
                    "text": "العام)الموافقة من قبل رئيس الدائرة .</td><td>إيصال أو طابع مالي بقيمة 100،000 ل.ل. + طابع مختار</td></tr>"
                  },
                  {
                    "line": 238,
                    "text": "</table>"
                  },
                  {
                    "line": 239,
                    "text": "قيد مولود غير شرعي"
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
    "input_tokens": 20640,
    "output_tokens": 92,
    "total_tokens": 20732,
    "provider_total_tokens": 20732,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14309,
    "cache_write_input_tokens": 6330
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.442390135000096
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
              "document_id": "LB-DGCS-CIVIL",
              "max_lines": 120,
              "start_line": 239
            },
            "name": "read_document",
            "toolUseId": "tooluse_4D8aiYaI2L4R41ERtgbUR4",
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
        "inputTokens": 6330,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14309,
    "cacheReadInputTokens": 14309,
    "cacheWriteInputTokenCount": 6330,
    "cacheWriteInputTokens": 6330,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 20732
  },
  "metrics": {
    "latencyMs": 1796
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
            "document_id": "LB-DGCS-CIVIL",
            "max_lines": 120,
            "start_line": 239
          },
          "name": "read_document",
          "toolUseId": "tooluse_4D8aiYaI2L4R41ERtgbUR4",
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
          "toolUseId": "tooluse_4D8aiYaI2L4R41ERtgbUR4",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-CIVIL",
                  "title": "قيود الأحوال الشخصية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                  "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 239,
                "end_line": 358,
                "next_line": 359,
                "lines": [
                  {
                    "line": 239,
                    "text": "قيد مولود غير شرعي"
                  },
                  {
                    "line": 240,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 241,
                    "text": "وثيقة ولادة منظمة من قبل الشخص الذي اعترف بنسب المولود إليه، موقعة من شاهدين ومصدقة من المختار الذي يتبع له محل ولادة المولود."
                  },
                  {
                    "line": 242,
                    "text": "إقرار أو اعتراف من قبل الشخص الذي يعترف بنسب المولود إليه، (إذا كان الاعتراف من قبل رجل وامرأة معاً فإن الإقرار أو الاعتراف يصرّحان به في مستند واحد)."
                  },
                  {
                    "line": 243,
                    "text": "يان قيد إفرادي أو عائلي للشخص الذي يعترف بنسب المولود إليه بحسب مقتضى الحال."
                  },
                  {
                    "line": 244,
                    "text": "<table>"
                  },
                  {
                    "line": 245,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 246,
                    "text": "<tr><td>تقدم الوثيقة ومرفقاتها إلى قلم النفوس الذي يتبع له قيد الشخص الذي اعترف بنسب المولود إليه. يقوم قلم النفوس بتسجيل الوثيقة في سجل الوارد ويرفعها إلى رئيس الدائرة مشفوعة"
                  },
                  {
                    "line": 247,
                    "text": "بالمستندات اللازمة. تحال الوثيقة من رئيس الدائرة إلى رئيس مصلحة النفوس مقترنة بمطالعة رئيس الدائرة. يرفع رئيس المصلحة المعاملة الى المدير العام مع اقتراحه المناسب ولرئيس المصلحة أن"
                  },
                  {
                    "line": 248,
                    "text": "يكلف من يلزم (المحافظ ، الأمن العام) إجراء التحقيق حول صحة المعاملة عند الاقتضاء. يتخذ المدير العام القرار المناسب بشأنها ومن ثم تعاد المعاملة بطريقة التسلسل الإداري إلى قلم النفوس"
                  },
                  {
                    "line": 249,
                    "text": "للتنفيذ.</td><td></td><td>طابع بقيمة 1000 ل.ل على كل توقيع أو مصادقة على متن محضر الاعتراف.</td></tr>"
                  },
                  {
                    "line": 250,
                    "text": "</table>"
                  },
                  {
                    "line": 251,
                    "text": "قيد مولود حديث الولادة في سجلات النفوس اللبنانية"
                  },
                  {
                    "line": 252,
                    "text": "موضوع المعاملة"
                  },
                  {
                    "line": 253,
                    "text": "المولود حديث الولادة هو المولود المجهول الأب والأم."
                  },
                  {
                    "line": 254,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 255,
                    "text": "وثيقة ولادة منظمة من رئيس المؤسسة الاجتماعية التي سُلم إليها الطفل، مصدقة من مختار المحلة التي عثر فيها على الطفل."
                  },
                  {
                    "line": 256,
                    "text": "محضر منظم من مختار المحلة التي عثر فيها على الطفل."
                  },
                  {
                    "line": 257,
                    "text": "محضر تحقيق القوى الأمنية."
                  },
                  {
                    "line": 258,
                    "text": "<table>"
                  },
                  {
                    "line": 259,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 260,
                    "text": "<tr><td>تقدم الوثيقة مع مرفقاتها إلى قلم النفوس الذي يتبع له المختار أو الذي يتبع له المكان الذي عثر فيه على الطفل فتسجل في سجل الوارد ويحيلها إلى رئيس الدائرة. تسجل في سجل الوارد"
                  },
                  {
                    "line": 261,
                    "text": "لدى الدائرة ويرفعها رئيس الدائرة مع مطالعته إلى رئيس المصلحة. تسجل في سجل الوارد لدى المصلحة ويرفعها رئيس المصلحة إلى المدير العام مع الاقتراح المناسب بشأنها. يوافق المدير العام"
                  },
                  {
                    "line": 262,
                    "text": "على التنفيذ وتعاد تسلسلاً إلى قلم النفوس الذي تقوم المؤسسة في نطاقه أو يعيدها تسلسلاً مع تعذر التنفيذ إذا كانت مخالفة للقانون والنظام.</td><td></td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 263,
                    "text": "</table>"
                  },
                  {
                    "line": 264,
                    "text": "تنفيذ قرار قضائي بتصحيح قيود (في السجلات)"
                  },
                  {
                    "line": 265,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 266,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي"
                  },
                  {
                    "line": 267,
                    "text": "بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح. وعند اللزوم بيان قيد عائلي أو إفادة بالقيود المرتبطة بقرار التصحيح والعائدة لأصول أفراد العائلة الذين يتناولهم قرار"
                  },
                  {
                    "line": 268,
                    "text": "التصحيح."
                  },
                  {
                    "line": 269,
                    "text": "صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في إصدار قراره.."
                  },
                  {
                    "line": 270,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 271,
                    "text": "يتوجب استصدار قرار قضائي لتسجيل مولود في لبنان تعدى عمر السنة ولم يتم تسجيله في قلم النفوس المعني."
                  },
                  {
                    "line": 272,
                    "text": "<table>"
                  },
                  {
                    "line": 273,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 274,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرته ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها المستندات المطلوبة. تحال المعاملة إلى رئيس دائرة النفوس في"
                  },
                  {
                    "line": 275,
                    "text": "المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويرفعها إلى رئيس مصلحة النفوس. تسجل المعاملة في سجل الوارد لدى مصلحة النفوس ويعد رئيس المصلحة"
                  },
                  {
                    "line": 276,
                    "text": "الاقتراح المناسب بشأنها ويرفع الملف إلى المدير العام في حال الموافقة يعيدها تسلسلاً إلى مرجعها للتنفيذ. أما في حال الاعتراض فيودعها دائرة شؤون الجنسية والقضايا من اجل إعداد كتاب"
                  },
                  {
                    "line": 277,
                    "text": "الاعتراض.</td><td></td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 278,
                    "text": "</table>"
                  },
                  {
                    "line": 279,
                    "text": "تنفيذ قرار قضائي بقيد مولود"
                  },
                  {
                    "line": 280,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 281,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي."
                  },
                  {
                    "line": 282,
                    "text": "صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها."
                  },
                  {
                    "line": 283,
                    "text": "بيان قيد عائلي لوالدي المطلوب قيده."
                  },
                  {
                    "line": 284,
                    "text": "صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده ويمكن الاستغناء عن صورة الزواج هذه بتدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس."
                  },
                  {
                    "line": 285,
                    "text": "<table>"
                  },
                  {
                    "line": 286,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 287,
                    "text": "<tr><td>عند ورود صورة القرار القضائي من قلم المحكمة التي أصدرت القرار ، يسجل قلم النفوس المعاملة في سجل الوارد ، ثم يضم إليها بيان قيد عائلي لوالدي المطلوب قيده تحال المعاملة إلى"
                  },
                  {
                    "line": 288,
                    "text": "رئيس دائرة النفوس في المحافظة. يسجل رئيس الدائرة المعاملة في سجل الوارد ويعد المطالعة اللازمة بشأنها ويحيلها إلى رئيس مصلحة النفوس. يسجل رئيس المصلحة المعاملة في سجل الوارد ويرفعها"
                  },
                  {
                    "line": 289,
                    "text": "إلى المدير العام مع الاقتراح المناسب بالموافقة أو بالاعتراض. تجري الموافقة على تنفيذ القرار القضائي من جانب الدير العام أو يعترض عليه. تعاد المعاملة بحسب التسلسل أعلاه في حال"
                  },
                  {
                    "line": 290,
                    "text": "الموافقة أو تحال لدائرة شؤون الجنسية والقضايا للاعتراض.</td><td>أسبوع واحد</td><td>لا يتوجب أي رسم</td></tr>"
                  },
                  {
                    "line": 291,
                    "text": "</table>"
                  },
                  {
                    "line": 292,
                    "text": "تنفيذ وثيقة طلاق بعد إبدال دين أو مذهب"
                  },
                  {
                    "line": 293,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 294,
                    "text": "وثيقة طلاق منظمة من قبل أحد المطلقين موقعة من شاهدين ومصدقة من رئاسة المحكمة الدينية التي اتخذت قرار الطلاق ومن مختار محلة المحكمة التي قررت الطلاق."
                  },
                  {
                    "line": 295,
                    "text": "صورة طبق الأصل عن القرار الديني القاضي بالطلاق ممهورة بخاتم صالح للتنفيذ مستوفية الطوابع القانونية."
                  },
                  {
                    "line": 296,
                    "text": "صورة طبق الأصل عن القرار التنفيذي الصادر عن رئيس دائرة التنفيذ المدنية المختصة إذا اقتضى الامر."
                  },
                  {
                    "line": 297,
                    "text": "بيان قيد عائلي للمطلقين مع إفادة تشير إلى رقم وتاريخ إبدال الدين أو المذهب."
                  },
                  {
                    "line": 298,
                    "text": "صورة طبق الأصل عن وثيقة زواج المطلقين."
                  },
                  {
                    "line": 299,
                    "text": "<table>"
                  },
                  {
                    "line": 300,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 301,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم النفوس وتضم إليها المستندات المطلوبة وتحال إلى رئيس دائرة النفوس في المحافظة. تسجل المعاملة لدى دائرة النفوس. ينظر رئيس الدائرة في"
                  },
                  {
                    "line": 302,
                    "text": "المعاملة ويعيدها الى قلم النفوس اما بالموافقة أو عدم الموافقة مع تبرير الأسباب.</td><td></td><td></td></tr>"
                  },
                  {
                    "line": 303,
                    "text": "</table>"
                  },
                  {
                    "line": 304,
                    "text": "تنفيذ وثيقة زواج بعد إبدال دين أو مذهب"
                  },
                  {
                    "line": 305,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 306,
                    "text": "وثيقة زواج منظمة من قبل أحد الزوجين موقعة من شاهدين ومصدقة من الرئيس الديني الذي عقد الزواج لديه ومن مختار المحلة التي عقد فيها الزواج."
                  },
                  {
                    "line": 307,
                    "text": "بيان قيد عائلي أو إفرادي للزوجين بحسب مقتضى الحال مع صورة طبق الأصل عن كل واقعة منفذة على خانة أي من الزوجين سابقاً (زواج أو طلاق) مع إفادة برقم وتاريخ تنفيذ معاملة تبديل الدين أو"
                  },
                  {
                    "line": 308,
                    "text": "المذهب على خانة أي من الزوجين."
                  },
                  {
                    "line": 309,
                    "text": "صورة عن جواز السفر إذا كان أحد الزوجين أجنبياً."
                  },
                  {
                    "line": 310,
                    "text": "موافقة الأمن العام إذا كانت الزوجة أجنبية والزوج لبنانياً عند الاقتضاء."
                  },
                  {
                    "line": 311,
                    "text": "<table>"
                  },
                  {
                    "line": 312,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 313,
                    "text": "<tr><td>تسجل الوثيقة في سجل الوارد لدى قلم النفوس وتضم إليها المستندات المطلوبة وتحال إلى رئيس الدائرة في المحافظة. تسجل المعاملة لدى دائرة النفوس. ينظر رئيس الدائرة في المعاملة"
                  },
                  {
                    "line": 314,
                    "text": "ويعيدها الى مرجعها اما بالموافقة أو عدم الموافقة على ضوء توفر أو عدم توفر الشروط القانونية.</td><td>أسبوع واحد</td><td>طوابع مالي بقيمة 4000 ل.ل. على الوثيقة</td></tr>"
                  },
                  {
                    "line": 315,
                    "text": "</table>"
                  },
                  {
                    "line": 316,
                    "text": "طلب اكتساب جنسية بالزواج"
                  },
                  {
                    "line": 317,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 318,
                    "text": "- طلب مقدم وموقع من الزوجة"
                  },
                  {
                    "line": 319,
                    "text": "- طبق الاصل عن وثيقة الزواج"
                  },
                  {
                    "line": 320,
                    "text": "- بيان قيد عائلي للزوج"
                  },
                  {
                    "line": 321,
                    "text": "- طبق الاصل عن جواز سفر صالح للزوجة او بيان قيد افرادي سوري حديث او بيان قيد فلسطيني حديث ."
                  },
                  {
                    "line": 322,
                    "text": "- اقامة صالحة او تأشيرة دخول او بطاقة دخول صالحة."
                  },
                  {
                    "line": 323,
                    "text": "- وثيقة ولادة للزوجة مترجمة ومصدقة."
                  },
                  {
                    "line": 324,
                    "text": "<table>"
                  },
                  {
                    "line": 325,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 326,
                    "text": "<tr><td>يقدم الطلب في قلم النفوس التابع له قيد الزوج. يحول إلى دائرة شؤون الجنسية والقضايا التي تدرس الملف. ينظم قرار بنقل قيد الزوجة من سجل الأجانب إلى سجل المقيمين على خانة"
                  },
                  {
                    "line": 327,
                    "text": "زوجها. يحول كامل الملف إلى المدير العام لتوقيعه. يحول كامل الملف إلى دائرة النفوس للتنفيذ لدى قلم النفوس.</td><td>تحال بالتسلسل الإداري للاستكمال والموافقة وتنفذ خلال مهلة يومين او"
                  },
                  {
                    "line": 328,
                    "text": "ثلاثة أيام على الأكثر بعد موافقة المدير العام. .</td><td>- يعفى الطلب المقدم من المستدعية من أي رسم. يستوفى إيصال أو طابع مالي بقيمة 50،000 ل.ل. عن كل مستند يمهر بختم صورة طبق"
                  },
                  {
                    "line": 329,
                    "text": "الأصل يرفق بالطلب.</td></tr>"
                  },
                  {
                    "line": 330,
                    "text": "</table>"
                  },
                  {
                    "line": 331,
                    "text": "إعادة الجنسية اللبنانية للمرأة اللبنانية التي خسرت جنسيتها اللبنانية لزواجها قبل 11/1/1960 من أجنبي"
                  },
                  {
                    "line": 332,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 333,
                    "text": "طلب مقدم من صاحبة العلاقة، مع تصديق المختار على التوقيع."
                  },
                  {
                    "line": 334,
                    "text": "صورة عن جواز السفر على أن يذكر فيه الوضع العائلي واسم الزوج الأجنبي ."
                  },
                  {
                    "line": 335,
                    "text": "بالنسبة للمرأة اللبنانية التي اكتسبت الجنسية السورية لزواجها من رجل سوري:"
                  },
                  {
                    "line": 336,
                    "text": "بيان قيد سوري ( يذكر فيه الوضع العائلي مع ذكر اسم الزوج وجنسيته على أن لا يتعدى تاريخ إصداره الستة اشهر مصدق) مع صورة عن الهوية ."
                  },
                  {
                    "line": 337,
                    "text": "بالنسبة للمرأة اللبنانية التي اكتسبت الجنسية الفلسطينية لزواجها من رجل فلسطيني:"
                  },
                  {
                    "line": 338,
                    "text": "بيان قيد (صادر عن إدارة شؤون اللاجئين الفلسطينيين يذكر فيه اسم الزوج وجنسيته على أن لا يتعدى تاريخ إصداره الستة اشهر) مع صورة عن الهوية يذكر فيها الوضع العائلي"
                  },
                  {
                    "line": 339,
                    "text": "إقامة صالحة أو تأشيرة دخول صالحة لتاريخ تقديم الطلب لدى قلم النفوس."
                  },
                  {
                    "line": 340,
                    "text": "<table>"
                  },
                  {
                    "line": 341,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 342,
                    "text": "<tr><td>يقدم الطلب في قلم النفوس التابع له قيد صاحبة العلاقة، أساساً. / يحول إلى دائرة النفوس. يحول إلى دائرة شؤون الجنسية والقضايا التي تدرس الملف. يحول إلى دائرة المغتربين"
                  },
                  {
                    "line": 343,
                    "text": "لمراجعة سجل الترخيص . يحول إلى الأمن العام لإجراء تحقيق. ينظم إحالة ومشروع قرار بإعادة قيد صاحبة العلاقة إلى سجل والديها. يحول كامل الملف إلى المدير العام لتوقيعه. يحول كامل الملف"
                  },
                  {
                    "line": 344,
                    "text": "إلى دائرة النفوس للتنفيذ لدى قلم النفوس.</td><td></td><td>طوابع مالية بقيمة 2000 ل.ل على الاستدعاء وبقيمة 1000 ل.ل على كل من المستندات المذكورة أعلاه.</td></tr>"
                  },
                  {
                    "line": 345,
                    "text": "</table>"
                  },
                  {
                    "line": 346,
                    "text": "الاعتراض مع وقف التنفيذ على القرارات الرجائية"
                  },
                  {
                    "line": 347,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 348,
                    "text": "القرار الصادر عن المحكمة مع المستندات المرفقة."
                  },
                  {
                    "line": 349,
                    "text": "إحالة مصلحة النفوس بطلب الاعتراض./li>"
                  },
                  {
                    "line": 350,
                    "text": "<table>"
                  },
                  {
                    "line": 351,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 352,
                    "text": "<tr><td>يحال الملف إلى دائرة شؤون الجنسية والقضايا لتنظيم كتاب الاعتراض مع وقف تنفيذ القرار المعترض عليه. يحال إلى المدير العام لتوقيعه. يودع الملف جانب هيئة القضايا في وزارة"
                  },
                  {
                    "line": 353,
                    "text": "العدل. يحفظ نسخة عنه للمتابعة.</td><td></td><td></td></tr>"
                  },
                  {
                    "line": 354,
                    "text": "</table>"
                  },
                  {
                    "line": 355,
                    "text": "إلغاء مراسيم الترخيص"
                  },
                  {
                    "line": 356,
                    "text": "المستندات المرفقة و أماكن إنجازها"
                  },
                  {
                    "line": 357,
                    "text": "طلب مقدم من صاحب العلاقة لدى قلم النفوس التابع له قيده يصرح فيه بأنه عاد نهائيا إلى لبنان ويريد استعادة جنسيته وإلغاء مرسوم الترخيص مع تصديق المختار على التوقيع."
                  },
                  {
                    "line": 358,
                    "text": "صورة عن جواز السفر الاجنبي."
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
    "input_tokens": 27853,
    "output_tokens": 92,
    "total_tokens": 27945,
    "provider_total_tokens": 27945,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20639,
    "cache_write_input_tokens": 7213
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.725090017000184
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
              "document_id": "LB-DGCS-CIVIL",
              "max_lines": 40,
              "start_line": 359
            },
            "name": "read_document",
            "toolUseId": "tooluse_GsTIYKL068mE0a4YQJIKLK",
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
        "inputTokens": 7213,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20639,
    "cacheReadInputTokens": 20639,
    "cacheWriteInputTokenCount": 7213,
    "cacheWriteInputTokens": 7213,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 27945
  },
  "metrics": {
    "latencyMs": 1676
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
            "document_id": "LB-DGCS-CIVIL",
            "max_lines": 40,
            "start_line": 359
          },
          "name": "read_document",
          "toolUseId": "tooluse_GsTIYKL068mE0a4YQJIKLK",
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
          "toolUseId": "tooluse_GsTIYKL068mE0a4YQJIKLK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-CIVIL",
                  "title": "قيود الأحوال الشخصية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:38.141221+00:00",
                  "sha256": "5ba134af3d19c9496ee469d1aee50ec32d7e49547a765a8ea55342a618efaf94",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    397
                  ]
                },
                "page": 1,
                "total_lines": 397,
                "start_line": 359,
                "end_line": 397,
                "next_line": null,
                "lines": [
                  {
                    "line": 359,
                    "text": "تأشيرة دخول صالحة أو بطاقة إقامة صالحة."
                  },
                  {
                    "line": 360,
                    "text": "صورة عن مرسوم الترخيص"
                  },
                  {
                    "line": 361,
                    "text": "<table>"
                  },
                  {
                    "line": 362,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 363,
                    "text": "<tr><td>يحول الطلب إلى دائرة شؤون الجنسية والقضايا. يحول كامل الملف إلى المدير العام. موافقة وزير الداخلية والبلديات على إعداد مشروع إلغاء مرسوم الترخيص. يحول مشروع المرسوم إلى"
                  },
                  {
                    "line": 364,
                    "text": "جانب رئاسة مجلس الوزراء. يحول نسخة عن المرسوم إلى قلم النفوس للتنفيذ.</td><td>90 يوماً تقريباً</td><td>طابع مالي بقيمة 5000 ل.ل.</td></tr>"
                  },
                  {
                    "line": 365,
                    "text": "</table>"
                  },
                  {
                    "line": 366,
                    "text": "نماذج واستمارات"
                  },
                  {
                    "line": 367,
                    "text": "دوائر أقلام النفوس"
                  },
                  {
                    "line": 368,
                    "text": "الطوابع الواجب استيفائها على المعاملات تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/259File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 369,
                    "text": "طلب إبدال مذهب تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/113File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 370,
                    "text": "طلب توحيد قيد زوجين تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/114File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 371,
                    "text": "طلب توفيق قيد تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/115File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 372,
                    "text": "نموذج استدعاء - طلب إعادة قيد مطلقة تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/116File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 373,
                    "text": "نموذج طلب الجنسية اللبنانية بمفعول الزواج تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/117File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 374,
                    "text": "نموذج استدعاء - طلب إعادة قيد ارملة تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/183File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 375,
                    "text": "جدول بعدد ونوع المعاملات في اقلام النفوس تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/240File4.docx?v=202611071048>"
                  },
                  {
                    "line": 376,
                    "text": "نماذج خاصة بالمخاتير"
                  },
                  {
                    "line": 377,
                    "text": "افادة مختار تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/118File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 378,
                    "text": "طلب اخراج قيد او وثيقة من دائرة النفوس ن 1 تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/119File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 379,
                    "text": "طلب اخراج قيد او وثيقة من دائرة النفوس ن 2 تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/120File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 380,
                    "text": "نموذج طلب تنفيذ مرسوم تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/121File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 381,
                    "text": "نموذج طلب نقل قيود - جانب معالي وزير الداخلية والبلديات تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/122File4.pdf?v=202611071048>"
                  },
                  {
                    "line": 382,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 383,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 384,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 385,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4>"
                  },
                  {
                    "line": 386,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 387,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 388,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 389,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 390,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 391,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 392,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 393,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 394,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 395,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 396,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 397,
                    "text": "كل الحقوق محفوظة."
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
    "input_tokens": 30037,
    "output_tokens": 373,
    "total_tokens": 30410,
    "provider_total_tokens": 30410,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27852,
    "cache_write_input_tokens": 2184
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.203367098999934
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، الآن لديّ جميع البيانات اللازمة. سأحضّر الملفين وأحفظهما معاً.\n\nالبيانات المستخرجة من الوثيقة:\n\n**قيد مولود (تنفيذ قرار قضائي بقيد مولود)** [LB-DGCS-CIVIL#p1:L279-L291]:\n- المدة: أسبوع واحد بعد موافقة المدير العام أو رئيس الدائرة\n- الرسم: لا يتوجب أي رسم\n- وثيقة الزواج البديلة: تدوين تاريخ العقد في بيان القيد أو على مطالعة قلم النفوس [L284]\n- شرط تجاوز السنة: يوجب مراجعة القضاء [L271]\n\n**تنفيذ قرار بتصحيح القيود** [LB-DGCS-CIVIL#p1:L264-L278]:\n- الرسم: لا يتوجب أي رسم [L277]\n- المدة: غير مذكورة صراحةً في المصدر"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_C0YKFj8aa0tlLuHMplhlYB",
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
    "cacheReadInputTokenCount": 27852,
    "cacheReadInputTokens": 27852,
    "cacheWriteInputTokenCount": 2184,
    "cacheWriteInputTokens": 2184,
    "inputTokens": 1,
    "outputTokens": 373,
    "serverToolUsage": {},
    "totalTokens": 30410
  },
  "metrics": {
    "latencyMs": 5338
  }
}
```

### Model text, verbatim

ممتاز، الآن لديّ جميع البيانات اللازمة. سأحضّر الملفين وأحفظهما معاً.

البيانات المستخرجة من الوثيقة:

**قيد مولود (تنفيذ قرار قضائي بقيد مولود)** [LB-DGCS-CIVIL#p1:L279-L291]:
- المدة: أسبوع واحد بعد موافقة المدير العام أو رئيس الدائرة
- الرسم: لا يتوجب أي رسم
- وثيقة الزواج البديلة: تدوين تاريخ العقد في بيان القيد أو على مطالعة قلم النفوس [L284]
- شرط تجاوز السنة: يوجب مراجعة القضاء [L271]

**تنفيذ قرار بتصحيح القيود** [LB-DGCS-CIVIL#p1:L264-L278]:
- الرسم: لا يتوجب أي رسم [L277]
- المدة: غير مذكورة صراحةً في المصدر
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
        "text": "ممتاز، الآن لديّ جميع البيانات اللازمة. سأحضّر الملفين وأحفظهما معاً.\n\nالبيانات المستخرجة من الوثيقة:\n\n**قيد مولود (تنفيذ قرار قضائي بقيد مولود)** [LB-DGCS-CIVIL#p1:L279-L291]:\n- المدة: أسبوع واحد بعد موافقة المدير العام أو رئيس الدائرة\n- الرسم: لا يتوجب أي رسم\n- وثيقة الزواج البديلة: تدوين تاريخ العقد في بيان القيد أو على مطالعة قلم النفوس [L284]\n- شرط تجاوز السنة: يوجب مراجعة القضاء [L271]\n\n**تنفيذ قرار بتصحيح القيود** [LB-DGCS-CIVIL#p1:L264-L278]:\n- الرسم: لا يتوجب أي رسم [L277]\n- المدة: غير مذكورة صراحةً في المصدر"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_C0YKFj8aa0tlLuHMplhlYB",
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
          "toolUseId": "tooluse_C0YKFj8aa0tlLuHMplhlYB",
          "content": [
            {
              "json": {
                "revision": 0,
                "versions": [],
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30447,
    "output_tokens": 4557,
    "total_tokens": 35004,
    "provider_total_tokens": 35004,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30036,
    "cache_write_input_tokens": 410
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.2283916209999
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "request_id": "civil-birth-correction-plan-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"birth\\\": {\\n    \\\"published_duration_weeks\\\": 1,\\n    \\\"fee_lbp\\\": 0,\\n    \\\"marriage_copy_alternative_available\\\": true,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\\\",\\n      \\\"بيان قيد عائلي لوالدي المطلوب قيده\\\",\\n      \\\"صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده — أو بديلاً: تدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس\\\"\\n    ]\\n  },\\n  \\\"correction\\\": {\\n    \\\"fee_lbp\\\": 0,\\n    \\\"published_duration\\\": null,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\\",\\n      \\\"عند اللزوم: بيان قيد عائلي أو إفادة بالقيود المرتبطة بقرار التصحيح والعائدة لأصول أفراد العائلة\\\",\\n      \\\"صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في إصدار قراره\\\"\\n    ]\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"قلم المحكمة\\\",\\n      \\\"action\\\": \\\"إرسال صورة القرار القضائي إلى قلم النفوس المعني\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي لوالدي المطلوب قيده\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"إحالة الملف إلى رئيس دائرة النفوس في المحافظة\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"رئيس دائرة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وإعداد المطالعة اللازمة وإحالتها إلى رئيس مصلحة النفوس\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"رئيس مصلحة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد ورفعها إلى المدير العام مع الاقتراح المناسب بالموافقة أو الاعتراض\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06A\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الموافقة على تنفيذ القرار القضائي وإعادة الملف تسلسلاً إلى قلم النفوس للتنفيذ\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06B\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الاعتراض على القرار القضائي وإحالة الملف إلى دائرة شؤون الجنسية والقضايا لإعداد كتاب الاعتراض\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تنفيذ قيد المولود في السجل بعد العودة التسلسلية للملف\\\",\\n      \\\"requires\\\": [\\\"N06A\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"دائرة شؤون الجنسية والقضايا\\\",\\n      \\\"action\\\": \\\"إعداد كتاب الاعتراض ورفعه للمتابعة القانونية\\\",\\n      \\\"requires\\\": [\\\"N06B\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"judgment\\\": null,\\n    \\\"birth_record\\\": null,\\n    \\\"parents_record\\\": null,\\n    \\\"approval_decision\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح القيود\\n\\n> **المصدر الوحيد:** صفحة قيود الأحوال الشخصية — المديرية العامة للأحوال الشخصية  \\n> `LB-DGCS-CIVIL` (تصفّح مؤرخ 2026-11-07)\\n\\n---\\n\\n## 1. الوثائق المطلوبة\\n\\n### أ) تنفيذ قرار قضائي بقيد مولود [LB-DGCS-CIVIL#p1:L279-L284]\\n\\n| # | الوثيقة |\\n|---|---------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\\n| 2 | صورة طبق الأصل عن وثيقة الولادة التي قضى القرار بتنفيذها |\\n| 3 | بيان قيد عائلي لوالدي المطلوب قيده |\\n| 4 | صورة طبق الأصل عن وثيقة زواج الوالدين **أو البديل المسموح به** (انظر §4) |\\n\\n### ب) تنفيذ قرار قضائي بتصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]\\n\\n| # | الوثيقة |\\n|---|---------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\\n| 2 | بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح |\\n| 3 | عند اللزوم: بيان قيد عائلي أو إفادة بالقيود المرتبطة لأصول أفراد العائلة |\\n| 4 | صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي |\\n\\n**الفرق الجوهري:** قيد المولود يستلزم وثيقة ولادة وبيان قيد الوالدين، بينما التصحيح يستلزم المستندات الثبوتية التي استند إليها القاضي ذاته ولا يشترط وثيقة ولادة منفصلة.\\n\\n---\\n\\n## 2. أدوار المراجع\\n\\n### قيد المولود [LB-DGCS-CIVIL#p1:L287-L290]\\n\\n| المرجع | الدور |\\n|--------|-------|\\n| قلم المحكمة | يرسل صورة القرار ابتداءً |\\n| قلم النفوس | يسجّل في الوارد ويضم بيان القيد ويُحيل |\\n| رئيس دائرة النفوس (المحافظة) | يُسجّل ويُعدّ المطالعة ويُحيل لرئيس المصلحة |\\n| رئيس مصلحة النفوس | يُسجّل ويرفع للمدير العام مع الاقتراح |\\n| المدير العام | يوافق أو يعترض |\\n| دائرة شؤون الجنسية والقضايا | تتلقى الملف في حال الاعتراض وتعدّ كتابه |\\n\\n### تصحيح القيود [LB-DGCS-CIVIL#p1:L274-L277]\\n\\n| المرجع | الدور |\\n|--------|-------|\\n| قلم المحكمة | يرسل صورة القرار ابتداءً |\\n| قلم النفوس | يُسجّل ويضم المستندات ويُحيل |\\n| رئيس دائرة النفوس (المحافظة) | يُسجّل ويُعدّ المطالعة ويرفع لرئيس المصلحة |\\n| رئيس مصلحة النفوس | يُعدّ الاقتراح ويرفع للمدير العام |\\n| المدير العام | يوافق (فيُعاد الملف تسلسلاً للتنفيذ) أو يعترض (فيُودَع دائرة الجنسية والقضايا) |\\n| دائرة شؤون الجنسية والقضايا | تتلقى الملف في حال الاعتراض وتعدّ كتابه |\\n\\n**خلاصة:** التسلسل الإداري متطابق في المسارَين. الفارق الوحيد يكمن في الوثائق لا في الأدوار.\\n\\n---\\n\\n## 3. مسارا الموافقة والاعتراض\\n\\nالمساران **بديلان لا متتاليان**؛ ينبثق كل منهما من قرار المدير العام:\\n\\n```\\nرئيس مصلحة النفوس\\n        │  يرفع الملف مع الاقتراح\\n        ▼\\n   المدير العام\\n    ┌────────────────────┐\\n    │                    │\\n [موافقة]          [اعتراض]\\n    │                    │\\n    ▼                    ▼\\nيُعاد الملف     دائرة شؤون الجنسية\\nتسلسلاً إلى     والقضايا → كتاب\\nقلم النفوس       اعتراض → حفظ نسخة\\nللتنفيذ          للمتابعة\\n```\\n\\nالمصدر: [LB-DGCS-CIVIL#p1:L288-L290] (قيد مولود) و [LB-DGCS-CIVIL#p1:L275-L277] (تصحيح).\\n\\n---\\n\\n## 4. البديل المسموح لإثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nفي مسار **قيد المولود** تحديداً، يُسمح بالاستغناء عن صورة طبق الأصل عن وثيقة الزواج بأحد البديلين:\\n\\n1. **تدوين تاريخ عقد الزواج في بيان القيد العائلي** لوالدَي المولود، أو\\n2. **تدوينه على متن مطالعة قلم النفوس**\\n\\nلا يُذكر هذا البديل في مسار تصحيح القيود.\\n\\n---\\n\\n## 5. شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nإذا **تجاوز عمر المولود السنة** ولم يُسجَّل في قلم النفوس المعني، **يجب استصدار قرار قضائي** أولاً قبل تقديم أي طلب تسجيل مباشر. أما المولود الذي لم يتجاوز السنة فيُقدَّم طلبه مباشرةً مع وثيقة الولادة دون الحاجة إلى قرار قضائي [LB-DGCS-CIVIL#p1:L66-L71].\\n\\nبالمقابل، لا تُشير الصفحة إلى حدٍّ زمني مماثل لطلبات **تصحيح القيود**، إذ يُفترض مسبقاً وجود قرار قضائي في كلا المسارَين.\\n\\n---\\n\\n## 6. الرسوم والمُدد\\n\\n| البند | قيد المولود | تصحيح القيود |\\n|-------|------------|---------------|\\n| الرسم | لا يتوجب أي رسم [LB-DGCS-CIVIL#p1:L290-L290] | لا يتوجب أي رسم [LB-DGCS-CIVIL#p1:L277-L277] |\\n| المدة المنشورة | أسبوع واحد بعد موافقة المدير العام أو رئيس الدائرة [LB-DGCS-CIVIL#p1:L290-L290] | غير مذكورة في المصدر (null) |\\n\\n---\\n\\n## 7. حدود ما تكفي له الأدلة\\n\\n- لا تُحدّد الصفحة النماذج الرسمية الواجب استخدامها في مسار قيد المولود القضائي.\\n- لا تذكر مدة إنجاز تصحيح القيود صراحةً.\\n- لا يُشرح المقصود بـ«قلم المحكمة» (مدنية / شرعية / روحية).\\n- لا تُحدَّد الجهة التي تُبادر إلى إرسال الملف في مسار التصحيح عند الاعتراض (يُفترض من سياق النص أنه رئيس المصلحة).\\n- المعلومات في الوثيقة المحتجزة مؤرخة بتاريخ التصفّح ولا يُعلم تاريخ نفاذها الفعلي.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_aZ9mJQLXMFMhbLEKHLJ0Vf",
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
        "inputTokens": 410,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30036,
    "cacheReadInputTokens": 30036,
    "cacheWriteInputTokenCount": 410,
    "cacheWriteInputTokens": 410,
    "inputTokens": 1,
    "outputTokens": 4557,
    "serverToolUsage": {},
    "totalTokens": 35004
  },
  "metrics": {
    "latencyMs": 37319
  }
}
````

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
        "toolUse": {
          "input": {
            "request_id": "civil-birth-correction-plan-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"birth\\\": {\\n    \\\"published_duration_weeks\\\": 1,\\n    \\\"fee_lbp\\\": 0,\\n    \\\"marriage_copy_alternative_available\\\": true,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\\\",\\n      \\\"بيان قيد عائلي لوالدي المطلوب قيده\\\",\\n      \\\"صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده — أو بديلاً: تدوين تاريخ عقد الزواج في بيان القيد العائلي أو على متن مطالعة قلم النفوس\\\"\\n    ]\\n  },\\n  \\\"correction\\\": {\\n    \\\"fee_lbp\\\": 0,\\n    \\\"published_duration\\\": null,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\\",\\n      \\\"عند اللزوم: بيان قيد عائلي أو إفادة بالقيود المرتبطة بقرار التصحيح والعائدة لأصول أفراد العائلة\\\",\\n      \\\"صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في إصدار قراره\\\"\\n    ]\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"قلم المحكمة\\\",\\n      \\\"action\\\": \\\"إرسال صورة القرار القضائي إلى قلم النفوس المعني\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي لوالدي المطلوب قيده\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"إحالة الملف إلى رئيس دائرة النفوس في المحافظة\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"رئيس دائرة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وإعداد المطالعة اللازمة وإحالتها إلى رئيس مصلحة النفوس\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"رئيس مصلحة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد ورفعها إلى المدير العام مع الاقتراح المناسب بالموافقة أو الاعتراض\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06A\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الموافقة على تنفيذ القرار القضائي وإعادة الملف تسلسلاً إلى قلم النفوس للتنفيذ\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06B\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الاعتراض على القرار القضائي وإحالة الملف إلى دائرة شؤون الجنسية والقضايا لإعداد كتاب الاعتراض\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تنفيذ قيد المولود في السجل بعد العودة التسلسلية للملف\\\",\\n      \\\"requires\\\": [\\\"N06A\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"دائرة شؤون الجنسية والقضايا\\\",\\n      \\\"action\\\": \\\"إعداد كتاب الاعتراض ورفعه للمتابعة القانونية\\\",\\n      \\\"requires\\\": [\\\"N06B\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"judgment\\\": null,\\n    \\\"birth_record\\\": null,\\n    \\\"parents_record\\\": null,\\n    \\\"approval_decision\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح القيود\\n\\n> **المصدر الوحيد:** صفحة قيود الأحوال الشخصية — المديرية العامة للأحوال الشخصية  \\n> `LB-DGCS-CIVIL` (تصفّح مؤرخ 2026-11-07)\\n\\n---\\n\\n## 1. الوثائق المطلوبة\\n\\n### أ) تنفيذ قرار قضائي بقيد مولود [LB-DGCS-CIVIL#p1:L279-L284]\\n\\n| # | الوثيقة |\\n|---|---------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\\n| 2 | صورة طبق الأصل عن وثيقة الولادة التي قضى القرار بتنفيذها |\\n| 3 | بيان قيد عائلي لوالدي المطلوب قيده |\\n| 4 | صورة طبق الأصل عن وثيقة زواج الوالدين **أو البديل المسموح به** (انظر §4) |\\n\\n### ب) تنفيذ قرار قضائي بتصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]\\n\\n| # | الوثيقة |\\n|---|---------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\\n| 2 | بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح |\\n| 3 | عند اللزوم: بيان قيد عائلي أو إفادة بالقيود المرتبطة لأصول أفراد العائلة |\\n| 4 | صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي |\\n\\n**الفرق الجوهري:** قيد المولود يستلزم وثيقة ولادة وبيان قيد الوالدين، بينما التصحيح يستلزم المستندات الثبوتية التي استند إليها القاضي ذاته ولا يشترط وثيقة ولادة منفصلة.\\n\\n---\\n\\n## 2. أدوار المراجع\\n\\n### قيد المولود [LB-DGCS-CIVIL#p1:L287-L290]\\n\\n| المرجع | الدور |\\n|--------|-------|\\n| قلم المحكمة | يرسل صورة القرار ابتداءً |\\n| قلم النفوس | يسجّل في الوارد ويضم بيان القيد ويُحيل |\\n| رئيس دائرة النفوس (المحافظة) | يُسجّل ويُعدّ المطالعة ويُحيل لرئيس المصلحة |\\n| رئيس مصلحة النفوس | يُسجّل ويرفع للمدير العام مع الاقتراح |\\n| المدير العام | يوافق أو يعترض |\\n| دائرة شؤون الجنسية والقضايا | تتلقى الملف في حال الاعتراض وتعدّ كتابه |\\n\\n### تصحيح القيود [LB-DGCS-CIVIL#p1:L274-L277]\\n\\n| المرجع | الدور |\\n|--------|-------|\\n| قلم المحكمة | يرسل صورة القرار ابتداءً |\\n| قلم النفوس | يُسجّل ويضم المستندات ويُحيل |\\n| رئيس دائرة النفوس (المحافظة) | يُسجّل ويُعدّ المطالعة ويرفع لرئيس المصلحة |\\n| رئيس مصلحة النفوس | يُعدّ الاقتراح ويرفع للمدير العام |\\n| المدير العام | يوافق (فيُعاد الملف تسلسلاً للتنفيذ) أو يعترض (فيُودَع دائرة الجنسية والقضايا) |\\n| دائرة شؤون الجنسية والقضايا | تتلقى الملف في حال الاعتراض وتعدّ كتابه |\\n\\n**خلاصة:** التسلسل الإداري متطابق في المسارَين. الفارق الوحيد يكمن في الوثائق لا في الأدوار.\\n\\n---\\n\\n## 3. مسارا الموافقة والاعتراض\\n\\nالمساران **بديلان لا متتاليان**؛ ينبثق كل منهما من قرار المدير العام:\\n\\n```\\nرئيس مصلحة النفوس\\n        │  يرفع الملف مع الاقتراح\\n        ▼\\n   المدير العام\\n    ┌────────────────────┐\\n    │                    │\\n [موافقة]          [اعتراض]\\n    │                    │\\n    ▼                    ▼\\nيُعاد الملف     دائرة شؤون الجنسية\\nتسلسلاً إلى     والقضايا → كتاب\\nقلم النفوس       اعتراض → حفظ نسخة\\nللتنفيذ          للمتابعة\\n```\\n\\nالمصدر: [LB-DGCS-CIVIL#p1:L288-L290] (قيد مولود) و [LB-DGCS-CIVIL#p1:L275-L277] (تصحيح).\\n\\n---\\n\\n## 4. البديل المسموح لإثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nفي مسار **قيد المولود** تحديداً، يُسمح بالاستغناء عن صورة طبق الأصل عن وثيقة الزواج بأحد البديلين:\\n\\n1. **تدوين تاريخ عقد الزواج في بيان القيد العائلي** لوالدَي المولود، أو\\n2. **تدوينه على متن مطالعة قلم النفوس**\\n\\nلا يُذكر هذا البديل في مسار تصحيح القيود.\\n\\n---\\n\\n## 5. شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nإذا **تجاوز عمر المولود السنة** ولم يُسجَّل في قلم النفوس المعني، **يجب استصدار قرار قضائي** أولاً قبل تقديم أي طلب تسجيل مباشر. أما المولود الذي لم يتجاوز السنة فيُقدَّم طلبه مباشرةً مع وثيقة الولادة دون الحاجة إلى قرار قضائي [LB-DGCS-CIVIL#p1:L66-L71].\\n\\nبالمقابل، لا تُشير الصفحة إلى حدٍّ زمني مماثل لطلبات **تصحيح القيود**، إذ يُفترض مسبقاً وجود قرار قضائي في كلا المسارَين.\\n\\n---\\n\\n## 6. الرسوم والمُدد\\n\\n| البند | قيد المولود | تصحيح القيود |\\n|-------|------------|---------------|\\n| الرسم | لا يتوجب أي رسم [LB-DGCS-CIVIL#p1:L290-L290] | لا يتوجب أي رسم [LB-DGCS-CIVIL#p1:L277-L277] |\\n| المدة المنشورة | أسبوع واحد بعد موافقة المدير العام أو رئيس الدائرة [LB-DGCS-CIVIL#p1:L290-L290] | غير مذكورة في المصدر (null) |\\n\\n---\\n\\n## 7. حدود ما تكفي له الأدلة\\n\\n- لا تُحدّد الصفحة النماذج الرسمية الواجب استخدامها في مسار قيد المولود القضائي.\\n- لا تذكر مدة إنجاز تصحيح القيود صراحةً.\\n- لا يُشرح المقصود بـ«قلم المحكمة» (مدنية / شرعية / روحية).\\n- لا تُحدَّد الجهة التي تُبادر إلى إرسال الملف في مسار التصحيح عند الاعتراض (يُفترض من سياق النص أنه رئيس المصلحة).\\n- المعلومات في الوثيقة المحتجزة مؤرخة بتاريخ التصفّح ولا يُعلم تاريخ نفاذها الفعلي.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_aZ9mJQLXMFMhbLEKHLJ0Vf",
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
          "toolUseId": "tooluse_aZ9mJQLXMFMhbLEKHLJ0Vf",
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
````

### Attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35068,
    "output_tokens": 4288,
    "total_tokens": 39356,
    "provider_total_tokens": 39356,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30446,
    "cache_write_input_tokens": 4621
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 29.98360904099991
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
              "expected_revision": 0,
              "request_id": "civil-birth-correction-plan-v1",
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"birth\\\": {\\n    \\\"published_duration_weeks\\\": 1,\\n    \\\"fee_lbp\\\": 0,\\n    \\\"marriage_copy_alternative_available\\\": true,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\\\",\\n      \\\"بيان قيد عائلي لوالدي المطلوب قيده\\\",\\n      \\\"صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده او بديلا: تدوين تاريخ عقد الزواج في بيان القيد العائلي او على متن مطالعة قلم النفوس\\\"\\n    ]\\n  },\\n  \\\"correction\\\": {\\n    \\\"fee_lbp\\\": 0,\\n    \\\"published_duration\\\": null,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\\",\\n      \\\"عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة الذين يتناولهم القرار\\\",\\n      \\\"صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في اصدار قراره\\\"\\n    ]\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"قلم المحكمة\\\",\\n      \\\"action\\\": \\\"ارسال صورة القرار القضائي الى قلم النفوس المعني\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي لوالدي المطلوب قيده\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"احالة الملف الى رئيس دائرة النفوس في المحافظة\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"رئيس دائرة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد واعداد المطالعة اللازمة واحالتها الى رئيس مصلحة النفوس\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"رئيس مصلحة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد ورفعها الى المدير العام مع الاقتراح المناسب بالموافقة او الاعتراض\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06A\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الموافقة على تنفيذ القرار القضائي واعادة الملف تسلسلا الى قلم النفوس للتنفيذ\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06B\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الاعتراض على القرار القضائي واحالة الملف الى دائرة شؤون الجنسية والقضايا لاعداد كتاب الاعتراض\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تنفيذ قيد المولود في السجل بعد العودة التسلسلية للملف\\\",\\n      \\\"requires\\\": [\\\"N06A\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"دائرة شؤون الجنسية والقضايا\\\",\\n      \\\"action\\\": \\\"اعداد كتاب الاعتراض ورفعه للمتابعة القانونية\\\",\\n      \\\"requires\\\": [\\\"N06B\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"judgment\\\": null,\\n    \\\"birth_record\\\": null,\\n    \\\"parents_record\\\": null,\\n    \\\"approval_decision\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح القيود\\n\\nالمصدر: صفحة قيود الاحوال الشخصية - المديرية العامة للاحوال الشخصية\\nمعرف الوثيقة: LB-DGCS-CIVIL (تصفح مؤرخ 2026-11-07)\\n\\n---\\n\\n## 1. الوثائق المطلوبة\\n\\n### أ) تنفيذ قرار قضائي بقيد مولود [LB-DGCS-CIVIL#p1:L279-L284]\\n\\n| الرقم | الوثيقة |\\n|-------|---------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\\n| 2 | صورة طبق الأصل عن وثيقة الولادة التي قضى القرار بتنفيذها |\\n| 3 | بيان قيد عائلي لوالدي المطلوب قيده |\\n| 4 | صورة طبق الأصل عن وثيقة زواج الوالدين او البديل المسموح به (انظر البند 4) |\\n\\n### ب) تنفيذ قرار قضائي بتصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]\\n\\n| الرقم | الوثيقة |\\n|-------|---------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\\n| 2 | بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح |\\n| 3 | عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة |\\n| 4 | صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي |\\n\\nالفرق الجوهري: قيد المولود يستلزم وثيقة ولادة وبيان قيد الوالدين، بينما التصحيح يستلزم المستندات الثبوتية التي استند اليها القاضي ذاته ولا يشترط وثيقة ولادة منفصلة.\\n\\n---\\n\\n## 2. ادوار المراجع\\n\\n### مسار قيد المولود [LB-DGCS-CIVIL#p1:L287-L290]\\n\\n| المرجع | الدور |\\n|--------|-------|\\n| قلم المحكمة | يرسل صورة القرار ابتداء |\\n| قلم النفوس | يسجل في الوارد ويضم بيان القيد ويحيل |\\n| رئيس دائرة النفوس (المحافظة) | يسجل ويعد المطالعة ويحيل لرئيس المصلحة |\\n| رئيس مصلحة النفوس | يسجل ويرفع للمدير العام مع الاقتراح |\\n| المدير العام | يوافق او يعترض |\\n| دائرة شؤون الجنسية والقضايا | تتلقى الملف في حال الاعتراض وتعد كتابه |\\n\\n### مسار تصحيح القيود [LB-DGCS-CIVIL#p1:L274-L277]\\n\\n| المرجع | الدور |\\n|--------|-------|\\n| قلم المحكمة | يرسل صورة القرار ابتداء |\\n| قلم النفوس | يسجل ويضم المستندات ويحيل |\\n| رئيس دائرة النفوس (المحافظة) | يسجل ويعد المطالعة ويرفع لرئيس المصلحة |\\n| رئيس مصلحة النفوس | يعد الاقتراح ويرفع للمدير العام |\\n| المدير العام | يوافق (يعاد الملف تسلسلا للتنفيذ) او يعترض (يودع دائرة الجنسية والقضايا) |\\n| دائرة شؤون الجنسية والقضايا | تتلقى الملف في حال الاعتراض وتعد كتابه |\\n\\nخلاصة: التسلسل الاداري متطابق في المسارين. الفارق يكمن في الوثائق لا في الادوار.\\n\\n---\\n\\n## 3. مسارا الموافقة والاعتراض\\n\\nالمساران بديلان لا متتاليان؛ ينبثق كل منهما من قرار المدير العام [LB-DGCS-CIVIL#p1:L288-L290]:\\n\\n  رئيس مصلحة النفوس\\n       يرفع الملف مع الاقتراح\\n       المدير العام\\n       /              \\\\\\n  [موافقة]        [اعتراض]\\n       /              \\\\\\n  يعاد الملف      دائرة شؤون الجنسية\\n  تسلسلا الى      والقضايا\\n  قلم النفوس      تعد كتاب الاعتراض\\n  للتنفيذ         وتحفظ نسخة للمتابعة\\n\\n---\\n\\n## 4. البديل المسموح لاثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nفي مسار قيد المولود تحديدا، يسمح بالاستغناء عن صورة وثيقة الزواج باحد البديلين:\\n1. تدوين تاريخ عقد الزواج في بيان القيد العائلي لوالدَي المولود\\n2. تدوين تاريخ عقد الزواج على متن مطالعة قلم النفوس\\n\\nلا يُذكر هذا البديل في مسار تصحيح القيود.\\n\\n---\\n\\n## 5. شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nاذا تجاوز عمر المولود السنة ولم يُسجَّل في قلم النفوس المعني وجب استصدار قرار قضائي اولا قبل تقديم اي طلب تسجيل مباشر. اما المولود الذي لم يتجاوز السنة فيُقدَّم طلبه مباشرة مع وثيقة الولادة دون الحاجة الى قرار قضائي [LB-DGCS-CIVIL#p1:L66-L71].\\n\\nبالمقابل لا تشير الصفحة الى حد زمني مماثل لطلبات تصحيح القيود، اذ يفترض مسبقا وجود قرار قضائي في كلا المسارين.\\n\\n---\\n\\n## 6. الرسوم والمدد\\n\\n| البند | قيد المولود | تصحيح القيود |\\n|-------|------------|---------------|\\n| الرسم | لا يتوجب اي رسم [LB-DGCS-CIVIL#p1:L290-L290] | لا يتوجب اي رسم [LB-DGCS-CIVIL#p1:L277-L277] |\\n| المدة المنشورة | اسبوع واحد بعد موافقة المدير العام او رئيس الدائرة [LB-DGCS-CIVIL#p1:L290-L290] | غير مذكورة في المصدر |\\n\\n---\\n\\n## 7. حدود ما تكفي له الادلة\\n\\n- لا تحدد الصفحة النماذج الرسمية الواجب استخدامها في مسار قيد المولود القضائي.\\n- لا تذكر مدة انجاز تصحيح القيود صراحة (published_duration = null).\\n- لا يشرح النص المقصود بقلم المحكمة (مدنية / شرعية / روحية).\\n- المعلومات مؤرخة بتاريخ التصفح ولا يعلم تاريخ نفاذها الفعلي.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_PFf5VGyuaZeyxkQV4QcsCA",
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
        "inputTokens": 4621,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30446,
    "cacheReadInputTokens": 30446,
    "cacheWriteInputTokenCount": 4621,
    "cacheWriteInputTokens": 4621,
    "inputTokens": 1,
    "outputTokens": 4288,
    "serverToolUsage": {},
    "totalTokens": 39356
  },
  "metrics": {
    "latencyMs": 28982
  }
}
```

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
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "civil-birth-correction-plan-v1",
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"birth\\\": {\\n    \\\"published_duration_weeks\\\": 1,\\n    \\\"fee_lbp\\\": 0,\\n    \\\"marriage_copy_alternative_available\\\": true,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"صورة طبق الأصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\\\",\\n      \\\"بيان قيد عائلي لوالدي المطلوب قيده\\\",\\n      \\\"صورة طبق الأصل عن وثيقة زواج والدي المطلوب قيده او بديلا: تدوين تاريخ عقد الزواج في بيان القيد العائلي او على متن مطالعة قلم النفوس\\\"\\n    ]\\n  },\\n  \\\"correction\\\": {\\n    \\\"fee_lbp\\\": 0,\\n    \\\"published_duration\\\": null,\\n    \\\"documents\\\": [\\n      \\\"صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي\\\",\\n      \\\"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\\",\\n      \\\"عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة الذين يتناولهم القرار\\\",\\n      \\\"صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي في اصدار قراره\\\"\\n    ]\\n  },\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"قلم المحكمة\\\",\\n      \\\"action\\\": \\\"ارسال صورة القرار القضائي الى قلم النفوس المعني\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي لوالدي المطلوب قيده\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"احالة الملف الى رئيس دائرة النفوس في المحافظة\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"رئيس دائرة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد واعداد المطالعة اللازمة واحالتها الى رئيس مصلحة النفوس\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"رئيس مصلحة النفوس\\\",\\n      \\\"action\\\": \\\"تسجيل المعاملة في سجل الوارد ورفعها الى المدير العام مع الاقتراح المناسب بالموافقة او الاعتراض\\\",\\n      \\\"requires\\\": [\\\"N04\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06A\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الموافقة على تنفيذ القرار القضائي واعادة الملف تسلسلا الى قلم النفوس للتنفيذ\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06B\\\",\\n      \\\"actor\\\": \\\"المدير العام\\\",\\n      \\\"action\\\": \\\"الاعتراض على القرار القضائي واحالة الملف الى دائرة شؤون الجنسية والقضايا لاعداد كتاب الاعتراض\\\",\\n      \\\"requires\\\": [\\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"قلم النفوس\\\",\\n      \\\"action\\\": \\\"تنفيذ قيد المولود في السجل بعد العودة التسلسلية للملف\\\",\\n      \\\"requires\\\": [\\\"N06A\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"دائرة شؤون الجنسية والقضايا\\\",\\n      \\\"action\\\": \\\"اعداد كتاب الاعتراض ورفعه للمتابعة القانونية\\\",\\n      \\\"requires\\\": [\\\"N06B\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": {\\n    \\\"judgment\\\": null,\\n    \\\"birth_record\\\": null,\\n    \\\"parents_record\\\": null,\\n    \\\"approval_decision\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح القيود\\n\\nالمصدر: صفحة قيود الاحوال الشخصية - المديرية العامة للاحوال الشخصية\\nمعرف الوثيقة: LB-DGCS-CIVIL (تصفح مؤرخ 2026-11-07)\\n\\n---\\n\\n## 1. الوثائق المطلوبة\\n\\n### أ) تنفيذ قرار قضائي بقيد مولود [LB-DGCS-CIVIL#p1:L279-L284]\\n\\n| الرقم | الوثيقة |\\n|-------|---------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\\n| 2 | صورة طبق الأصل عن وثيقة الولادة التي قضى القرار بتنفيذها |\\n| 3 | بيان قيد عائلي لوالدي المطلوب قيده |\\n| 4 | صورة طبق الأصل عن وثيقة زواج الوالدين او البديل المسموح به (انظر البند 4) |\\n\\n### ب) تنفيذ قرار قضائي بتصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]\\n\\n| الرقم | الوثيقة |\\n|-------|---------|\\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\\n| 2 | بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح |\\n| 3 | عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة |\\n| 4 | صورة طبق الأصل عن المستندات الثبوتية التي اعتمدها القاضي |\\n\\nالفرق الجوهري: قيد المولود يستلزم وثيقة ولادة وبيان قيد الوالدين، بينما التصحيح يستلزم المستندات الثبوتية التي استند اليها القاضي ذاته ولا يشترط وثيقة ولادة منفصلة.\\n\\n---\\n\\n## 2. ادوار المراجع\\n\\n### مسار قيد المولود [LB-DGCS-CIVIL#p1:L287-L290]\\n\\n| المرجع | الدور |\\n|--------|-------|\\n| قلم المحكمة | يرسل صورة القرار ابتداء |\\n| قلم النفوس | يسجل في الوارد ويضم بيان القيد ويحيل |\\n| رئيس دائرة النفوس (المحافظة) | يسجل ويعد المطالعة ويحيل لرئيس المصلحة |\\n| رئيس مصلحة النفوس | يسجل ويرفع للمدير العام مع الاقتراح |\\n| المدير العام | يوافق او يعترض |\\n| دائرة شؤون الجنسية والقضايا | تتلقى الملف في حال الاعتراض وتعد كتابه |\\n\\n### مسار تصحيح القيود [LB-DGCS-CIVIL#p1:L274-L277]\\n\\n| المرجع | الدور |\\n|--------|-------|\\n| قلم المحكمة | يرسل صورة القرار ابتداء |\\n| قلم النفوس | يسجل ويضم المستندات ويحيل |\\n| رئيس دائرة النفوس (المحافظة) | يسجل ويعد المطالعة ويرفع لرئيس المصلحة |\\n| رئيس مصلحة النفوس | يعد الاقتراح ويرفع للمدير العام |\\n| المدير العام | يوافق (يعاد الملف تسلسلا للتنفيذ) او يعترض (يودع دائرة الجنسية والقضايا) |\\n| دائرة شؤون الجنسية والقضايا | تتلقى الملف في حال الاعتراض وتعد كتابه |\\n\\nخلاصة: التسلسل الاداري متطابق في المسارين. الفارق يكمن في الوثائق لا في الادوار.\\n\\n---\\n\\n## 3. مسارا الموافقة والاعتراض\\n\\nالمساران بديلان لا متتاليان؛ ينبثق كل منهما من قرار المدير العام [LB-DGCS-CIVIL#p1:L288-L290]:\\n\\n  رئيس مصلحة النفوس\\n       يرفع الملف مع الاقتراح\\n       المدير العام\\n       /              \\\\\\n  [موافقة]        [اعتراض]\\n       /              \\\\\\n  يعاد الملف      دائرة شؤون الجنسية\\n  تسلسلا الى      والقضايا\\n  قلم النفوس      تعد كتاب الاعتراض\\n  للتنفيذ         وتحفظ نسخة للمتابعة\\n\\n---\\n\\n## 4. البديل المسموح لاثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nفي مسار قيد المولود تحديدا، يسمح بالاستغناء عن صورة وثيقة الزواج باحد البديلين:\\n1. تدوين تاريخ عقد الزواج في بيان القيد العائلي لوالدَي المولود\\n2. تدوين تاريخ عقد الزواج على متن مطالعة قلم النفوس\\n\\nلا يُذكر هذا البديل في مسار تصحيح القيود.\\n\\n---\\n\\n## 5. شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nاذا تجاوز عمر المولود السنة ولم يُسجَّل في قلم النفوس المعني وجب استصدار قرار قضائي اولا قبل تقديم اي طلب تسجيل مباشر. اما المولود الذي لم يتجاوز السنة فيُقدَّم طلبه مباشرة مع وثيقة الولادة دون الحاجة الى قرار قضائي [LB-DGCS-CIVIL#p1:L66-L71].\\n\\nبالمقابل لا تشير الصفحة الى حد زمني مماثل لطلبات تصحيح القيود، اذ يفترض مسبقا وجود قرار قضائي في كلا المسارين.\\n\\n---\\n\\n## 6. الرسوم والمدد\\n\\n| البند | قيد المولود | تصحيح القيود |\\n|-------|------------|---------------|\\n| الرسم | لا يتوجب اي رسم [LB-DGCS-CIVIL#p1:L290-L290] | لا يتوجب اي رسم [LB-DGCS-CIVIL#p1:L277-L277] |\\n| المدة المنشورة | اسبوع واحد بعد موافقة المدير العام او رئيس الدائرة [LB-DGCS-CIVIL#p1:L290-L290] | غير مذكورة في المصدر |\\n\\n---\\n\\n## 7. حدود ما تكفي له الادلة\\n\\n- لا تحدد الصفحة النماذج الرسمية الواجب استخدامها في مسار قيد المولود القضائي.\\n- لا تذكر مدة انجاز تصحيح القيود صراحة (published_duration = null).\\n- لا يشرح النص المقصود بقلم المحكمة (مدنية / شرعية / روحية).\\n- المعلومات مؤرخة بتاريخ التصفح ولا يعلم تاريخ نفاذها الفعلي.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_PFf5VGyuaZeyxkQV4QcsCA",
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
          "toolUseId": "tooluse_PFf5VGyuaZeyxkQV4QcsCA",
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39423,
    "output_tokens": 268,
    "total_tokens": 39691,
    "provider_total_tokens": 39691,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35067,
    "cache_write_input_tokens": 4355
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.242783450999923
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأختبر بملف نصي واحد بسيط أولاً لتشخيص المشكلة:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "test-v1",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"test\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null},\"nodes\":[],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_fugVzXMhp9iLbehuAOoimK",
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
        "inputTokens": 4355,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35067,
    "cacheReadInputTokens": 35067,
    "cacheWriteInputTokenCount": 4355,
    "cacheWriteInputTokens": 4355,
    "inputTokens": 1,
    "outputTokens": 268,
    "serverToolUsage": {},
    "totalTokens": 39691
  },
  "metrics": {
    "latencyMs": 3214
  }
}
```

### Model text, verbatim

سأختبر بملف نصي واحد بسيط أولاً لتشخيص المشكلة:
## API call 10

[Full submitted request](api_calls/010.request.json) · [Native provider response](api_calls/010.response.json)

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

17 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "سأختبر بملف نصي واحد بسيط أولاً لتشخيص المشكلة:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "test-v1",
            "texts": [
              {
                "name": "result.json",
                "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"test\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null},\"nodes\":[],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_fugVzXMhp9iLbehuAOoimK",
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
          "toolUseId": "tooluse_fugVzXMhp9iLbehuAOoimK",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "08a6c88780b02040f91c4de5bd4aa9d017c38090fbf5b76ae26d0ab8e2f39798",
                    "bytes": 282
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39795,
    "output_tokens": 3263,
    "total_tokens": 43058,
    "provider_total_tokens": 43058,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39422,
    "cache_write_input_tokens": 372
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 24.488913761000276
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
              "copies": [],
              "expected_revision": 1,
              "request_id": "full-plan-v2",
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\\\",\\\"صورة طبق الاصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\\\",\\\"بيان قيد عائلي لوالدي المطلوب قيده\\\",\\\"صورة طبق الاصل عن وثيقة زواج والدي المطلوب قيده او بديلا: تدوين تاريخ عقد الزواج في بيان القيد العائلي او على متن مطالعة قلم النفوس\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\\\",\\\"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\\",\\\"عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة الذين يتناولهم القرار\\\",\\\"صورة طبق الاصل عن المستندات الثبوتية التي اعتمدها القاضي في اصدار قراره\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"قلم المحكمة\\\",\\\"action\\\":\\\"ارسال صورة القرار القضائي الى قلم النفوس المعني\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"قلم النفوس\\\",\\\"action\\\":\\\"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي لوالدي المطلوب قيده\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"قلم النفوس\\\",\\\"action\\\":\\\"احالة الملف الى رئيس دائرة النفوس في المحافظة\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"رئيس دائرة النفوس\\\",\\\"action\\\":\\\"تسجيل المعاملة في سجل الوارد واعداد المطالعة اللازمة واحالتها الى رئيس مصلحة النفوس\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"رئيس مصلحة النفوس\\\",\\\"action\\\":\\\"تسجيل المعاملة في سجل الوارد ورفعها الى المدير العام مع الاقتراح المناسب بالموافقة او الاعتراض\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"المدير العام\\\",\\\"action\\\":\\\"الموافقة على تنفيذ القرار القضائي واعادة الملف تسلسلا الى قلم النفوس للتنفيذ\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"المدير العام\\\",\\\"action\\\":\\\"الاعتراض على القرار القضائي واحالة الملف الى دائرة شؤون الجنسية والقضايا لاعداد كتاب الاعتراض\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"قلم النفوس\\\",\\\"action\\\":\\\"تنفيذ قيد المولود في السجل بعد العودة التسلسلية للملف\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"دائرة شؤون الجنسية والقضايا\\\",\\\"action\\\":\\\"اعداد كتاب الاعتراض ورفعه للمتابعة القانونية\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح القيود\\n\\nالمصدر: LB-DGCS-CIVIL - صفحة قيود الاحوال الشخصية (تصفح 2026-11-07)\\n\\n## 1. الوثائق المطلوبة\\n\\n### أ) قيد مولود [LB-DGCS-CIVIL#p1:L279-L284]\\n1. صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\\n2. صورة طبق الاصل عن وثيقة الولادة التي قضى القرار بتنفيذها\\n3. بيان قيد عائلي لوالدي المطلوب قيده\\n4. صورة طبق الاصل عن وثيقة زواج الوالدين - او البديل المسموح به (البند 4)\\n\\n### ب) تصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]\\n1. صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\\n2. بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\n3. عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة\\n4. صورة طبق الاصل عن المستندات الثبوتية التي اعتمدها القاضي\\n\\nالفرق الجوهري: قيد المولود يستلزم وثيقة ولادة وبيان قيد الوالدين، بينما التصحيح يستلزم المستندات الثبوتية ذاتها التي اعتمدها القاضي.\\n\\n## 2. ادوار المراجع\\n\\nقلم المحكمة: يرسل صورة القرار ابتداء [LB-DGCS-CIVIL#p1:L287-L287]\\nقلم النفوس: يسجل في الوارد ويضم بيان القيد ويحيل [LB-DGCS-CIVIL#p1:L287-L288]\\nرئيس دائرة النفوس: يسجل ويعد المطالعة ويحيل لرئيس المصلحة [LB-DGCS-CIVIL#p1:L288-L288]\\nرئيس مصلحة النفوس: يسجل ويرفع للمدير العام مع الاقتراح [LB-DGCS-CIVIL#p1:L288-L289]\\nالمدير العام: يوافق او يعترض [LB-DGCS-CIVIL#p1:L289-L290]\\nدائرة شؤون الجنسية والقضايا: تتلقى الملف حال الاعتراض وتعد كتابه [LB-DGCS-CIVIL#p1:L290-L290]\\n\\nالتسلسل نفسه ينطبق على تصحيح القيود [LB-DGCS-CIVIL#p1:L274-L277].\\n\\n## 3. مسارا الموافقة والاعتراض\\n\\nالمساران بديلان لا متتاليان؛ كلاهما ينبثق من قرار المدير العام في N05.\\n[LB-DGCS-CIVIL#p1:L288-L290] (قيد مولود)\\n[LB-DGCS-CIVIL#p1:L275-L277] (تصحيح)\\n\\n- موافقة (N06A): يعاد الملف تسلسلا الى قلم النفوس للتنفيذ (N07)\\n- اعتراض (N06B): يحال الى دائرة شؤون الجنسية والقضايا لاعداد كتاب الاعتراض (N08)\\n\\nN06A و N06B ليسا خطوتين واجبتين بالتتابع بل مساران متنافيان.\\n\\n## 4. البديل المسموح لاثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nفي مسار قيد المولود فقط، يمكن الاستغناء عن صورة وثيقة الزواج بـ:\\n1. تدوين تاريخ عقد الزواج في بيان القيد العائلي لوالدَي المولود\\n2. تدوين تاريخ عقد الزواج على متن مطالعة قلم النفوس\\n\\nهذا البديل غير مذكور في مسار تصحيح القيود.\\n\\n## 5. شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nاذا تجاوز عمر المولود السنة ولم يُسجَّل يجب استصدار قرار قضائي اولا.\\nالمولود دون السنة يُسجَّل مباشرة دون قرار قضائي [LB-DGCS-CIVIL#p1:L66-L71].\\nلا يوجد حد زمني مماثل مذكور صراحة في مسار تصحيح القيود.\\n\\n## 6. الرسوم والمدد\\n\\nقيد المولود: لا رسوم، مدة اسبوع واحد [LB-DGCS-CIVIL#p1:L290-L290]\\nتصحيح القيود: لا رسوم [LB-DGCS-CIVIL#p1:L277-L277]، المدة غير مذكورة (null)\\n\\n## 7. حدود ما تكفي له الادلة\\n\\n- لا تحدد الصفحة النماذج الرسمية لمسار قيد المولود القضائي\\n- مدة تصحيح القيود غير مذكورة صراحة\\n- لا يشرح النص نوع المحكمة المختصة (مدنية/شرعية/روحية)\\n- تاريخ نفاذ المعلومات غير محدد\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_GZFRAOU20HQXBtyH3DWMUM",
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
        "inputTokens": 372,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39422,
    "cacheReadInputTokens": 39422,
    "cacheWriteInputTokenCount": 372,
    "cacheWriteInputTokens": 372,
    "inputTokens": 1,
    "outputTokens": 3263,
    "serverToolUsage": {},
    "totalTokens": 43058
  },
  "metrics": {
    "latencyMs": 23532
  }
}
```

## API call 11

[Full submitted request](api_calls/011.request.json) · [Native provider response](api_calls/011.response.json)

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

19 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "full-plan-v2",
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\\\",\\\"صورة طبق الاصل عن وثيقة الولادة التي قضى القرار القضائي بتنفيذها\\\",\\\"بيان قيد عائلي لوالدي المطلوب قيده\\\",\\\"صورة طبق الاصل عن وثيقة زواج والدي المطلوب قيده او بديلا: تدوين تاريخ عقد الزواج في بيان القيد العائلي او على متن مطالعة قلم النفوس\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\\\",\\\"بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\\",\\\"عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة الذين يتناولهم القرار\\\",\\\"صورة طبق الاصل عن المستندات الثبوتية التي اعتمدها القاضي في اصدار قراره\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"قلم المحكمة\\\",\\\"action\\\":\\\"ارسال صورة القرار القضائي الى قلم النفوس المعني\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"قلم النفوس\\\",\\\"action\\\":\\\"تسجيل المعاملة في سجل الوارد وضم بيان القيد العائلي لوالدي المطلوب قيده\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"قلم النفوس\\\",\\\"action\\\":\\\"احالة الملف الى رئيس دائرة النفوس في المحافظة\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"رئيس دائرة النفوس\\\",\\\"action\\\":\\\"تسجيل المعاملة في سجل الوارد واعداد المطالعة اللازمة واحالتها الى رئيس مصلحة النفوس\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"رئيس مصلحة النفوس\\\",\\\"action\\\":\\\"تسجيل المعاملة في سجل الوارد ورفعها الى المدير العام مع الاقتراح المناسب بالموافقة او الاعتراض\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"المدير العام\\\",\\\"action\\\":\\\"الموافقة على تنفيذ القرار القضائي واعادة الملف تسلسلا الى قلم النفوس للتنفيذ\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"المدير العام\\\",\\\"action\\\":\\\"الاعتراض على القرار القضائي واحالة الملف الى دائرة شؤون الجنسية والقضايا لاعداد كتاب الاعتراض\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"قلم النفوس\\\",\\\"action\\\":\\\"تنفيذ قيد المولود في السجل بعد العودة التسلسلية للملف\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"دائرة شؤون الجنسية والقضايا\\\",\\\"action\\\":\\\"اعداد كتاب الاعتراض ورفعه للمتابعة القانونية\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مقارنة: تنفيذ قرار قضائي بقيد مولود مقابل تصحيح القيود\\n\\nالمصدر: LB-DGCS-CIVIL - صفحة قيود الاحوال الشخصية (تصفح 2026-11-07)\\n\\n## 1. الوثائق المطلوبة\\n\\n### أ) قيد مولود [LB-DGCS-CIVIL#p1:L279-L284]\\n1. صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\\n2. صورة طبق الاصل عن وثيقة الولادة التي قضى القرار بتنفيذها\\n3. بيان قيد عائلي لوالدي المطلوب قيده\\n4. صورة طبق الاصل عن وثيقة زواج الوالدين - او البديل المسموح به (البند 4)\\n\\n### ب) تصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]\\n1. صورة طبق الاصل صالحة للتنفيذ عن القرار القضائي\\n2. بيان قيد عائلي يتضمن كافة القيود التي يشملها قرار التصحيح\\n3. عند اللزوم: بيان قيد عائلي او افادة بالقيود المرتبطة لاصول افراد العائلة\\n4. صورة طبق الاصل عن المستندات الثبوتية التي اعتمدها القاضي\\n\\nالفرق الجوهري: قيد المولود يستلزم وثيقة ولادة وبيان قيد الوالدين، بينما التصحيح يستلزم المستندات الثبوتية ذاتها التي اعتمدها القاضي.\\n\\n## 2. ادوار المراجع\\n\\nقلم المحكمة: يرسل صورة القرار ابتداء [LB-DGCS-CIVIL#p1:L287-L287]\\nقلم النفوس: يسجل في الوارد ويضم بيان القيد ويحيل [LB-DGCS-CIVIL#p1:L287-L288]\\nرئيس دائرة النفوس: يسجل ويعد المطالعة ويحيل لرئيس المصلحة [LB-DGCS-CIVIL#p1:L288-L288]\\nرئيس مصلحة النفوس: يسجل ويرفع للمدير العام مع الاقتراح [LB-DGCS-CIVIL#p1:L288-L289]\\nالمدير العام: يوافق او يعترض [LB-DGCS-CIVIL#p1:L289-L290]\\nدائرة شؤون الجنسية والقضايا: تتلقى الملف حال الاعتراض وتعد كتابه [LB-DGCS-CIVIL#p1:L290-L290]\\n\\nالتسلسل نفسه ينطبق على تصحيح القيود [LB-DGCS-CIVIL#p1:L274-L277].\\n\\n## 3. مسارا الموافقة والاعتراض\\n\\nالمساران بديلان لا متتاليان؛ كلاهما ينبثق من قرار المدير العام في N05.\\n[LB-DGCS-CIVIL#p1:L288-L290] (قيد مولود)\\n[LB-DGCS-CIVIL#p1:L275-L277] (تصحيح)\\n\\n- موافقة (N06A): يعاد الملف تسلسلا الى قلم النفوس للتنفيذ (N07)\\n- اعتراض (N06B): يحال الى دائرة شؤون الجنسية والقضايا لاعداد كتاب الاعتراض (N08)\\n\\nN06A و N06B ليسا خطوتين واجبتين بالتتابع بل مساران متنافيان.\\n\\n## 4. البديل المسموح لاثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nفي مسار قيد المولود فقط، يمكن الاستغناء عن صورة وثيقة الزواج بـ:\\n1. تدوين تاريخ عقد الزواج في بيان القيد العائلي لوالدَي المولود\\n2. تدوين تاريخ عقد الزواج على متن مطالعة قلم النفوس\\n\\nهذا البديل غير مذكور في مسار تصحيح القيود.\\n\\n## 5. شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nاذا تجاوز عمر المولود السنة ولم يُسجَّل يجب استصدار قرار قضائي اولا.\\nالمولود دون السنة يُسجَّل مباشرة دون قرار قضائي [LB-DGCS-CIVIL#p1:L66-L71].\\nلا يوجد حد زمني مماثل مذكور صراحة في مسار تصحيح القيود.\\n\\n## 6. الرسوم والمدد\\n\\nقيد المولود: لا رسوم، مدة اسبوع واحد [LB-DGCS-CIVIL#p1:L290-L290]\\nتصحيح القيود: لا رسوم [LB-DGCS-CIVIL#p1:L277-L277]، المدة غير مذكورة (null)\\n\\n## 7. حدود ما تكفي له الادلة\\n\\n- لا تحدد الصفحة النماذج الرسمية لمسار قيد المولود القضائي\\n- مدة تصحيح القيود غير مذكورة صراحة\\n- لا يشرح النص نوع المحكمة المختصة (مدنية/شرعية/روحية)\\n- تاريخ نفاذ المعلومات غير محدد\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_GZFRAOU20HQXBtyH3DWMUM",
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
          "toolUseId": "tooluse_GZFRAOU20HQXBtyH3DWMUM",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43125,
    "output_tokens": 855,
    "total_tokens": 43980,
    "provider_total_tokens": 43980,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39794,
    "cache_write_input_tokens": 3330
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.196189606000189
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
              "copies": [],
              "expected_revision": 1,
              "request_id": "full-plan-v3",
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment copy\\\",\\\"birth record copy\\\",\\\"parents family register\\\",\\\"marriage deed or alternative date notation\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment copy\\\",\\\"family register covering all corrected entries\\\",\\\"supporting family registers for ancestors if needed\\\",\\\"evidentiary documents relied on by judge\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry\\\",\\\"action\\\":\\\"send judgment copy to civil registry\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"log in incoming register and attach parents family statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"refer file to district civil registry chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district registry chief\\\",\\\"action\\\":\\\"log and prepare review memo then refer to records service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"records service chief\\\",\\\"action\\\":\\\"log and submit to director general with approval or objection recommendation\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve execution and return file sequentially to registry for implementation\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object and refer file to nationality and litigation department for objection letter\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"execute birth registration in the register\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality and litigation department\\\",\\\"action\\\":\\\"prepare and file objection letter for legal follow-up\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# Comparative Review\\n\\nSource: LB-DGCS-CIVIL\\n\\n## Birth registration vs correction\\n\\nBirth: 1 week, 0 LBP, marriage alternative allowed.\\nCorrection: 0 LBP, duration not stated.\\nOne-year rule applies to birth only.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_w1iWW2k7WFHZv7El5WQXUL",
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
        "inputTokens": 3330,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39794,
    "cacheReadInputTokens": 39794,
    "cacheWriteInputTokenCount": 3330,
    "cacheWriteInputTokens": 3330,
    "inputTokens": 1,
    "outputTokens": 855,
    "serverToolUsage": {},
    "totalTokens": 43980
  },
  "metrics": {
    "latencyMs": 8258
  }
}
```

## API call 12

[Full submitted request](api_calls/012.request.json) · [Native provider response](api_calls/012.response.json)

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

21 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "full-plan-v3",
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment copy\\\",\\\"birth record copy\\\",\\\"parents family register\\\",\\\"marriage deed or alternative date notation\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment copy\\\",\\\"family register covering all corrected entries\\\",\\\"supporting family registers for ancestors if needed\\\",\\\"evidentiary documents relied on by judge\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry\\\",\\\"action\\\":\\\"send judgment copy to civil registry\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"log in incoming register and attach parents family statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"refer file to district civil registry chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district registry chief\\\",\\\"action\\\":\\\"log and prepare review memo then refer to records service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"records service chief\\\",\\\"action\\\":\\\"log and submit to director general with approval or objection recommendation\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve execution and return file sequentially to registry for implementation\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object and refer file to nationality and litigation department for objection letter\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"execute birth registration in the register\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality and litigation department\\\",\\\"action\\\":\\\"prepare and file objection letter for legal follow-up\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# Comparative Review\\n\\nSource: LB-DGCS-CIVIL\\n\\n## Birth registration vs correction\\n\\nBirth: 1 week, 0 LBP, marriage alternative allowed.\\nCorrection: 0 LBP, duration not stated.\\nOne-year rule applies to birth only.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_w1iWW2k7WFHZv7El5WQXUL",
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
          "toolUseId": "tooluse_w1iWW2k7WFHZv7El5WQXUL",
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44047,
    "output_tokens": 701,
    "total_tokens": 44748,
    "provider_total_tokens": 44748,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43124,
    "cache_write_input_tokens": 922
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.183423015999779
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
              "copies": [],
              "expected_revision": 1,
              "request_id": "full-plan-v4",
              "texts": "[{\"name\":\"result.json\",\"content\":\"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment copy\\\",\\\"birth record copy\\\",\\\"parents family register\\\",\\\"marriage deed or alternative\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment copy\\\",\\\"family register\\\",\\\"evidentiary documents\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry\\\",\\\"action\\\":\\\"send judgment\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry\\\",\\\"action\\\":\\\"log and attach parents statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry\\\",\\\"action\\\":\\\"refer to district chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district chief\\\",\\\"action\\\":\\\"review and refer to service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"service chief\\\",\\\"action\\\":\\\"submit to director general\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry\\\",\\\"action\\\":\\\"execute registration\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality dept\\\",\\\"action\\\":\\\"prepare objection letter\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\"},{\"name\":\"review.md\",\"content\":\"# Review\\nSource: LB-DGCS-CIVIL\\nBirth: 1 week no fee marriage alternative allowed.\\nCorrection: no fee duration null.\\nOne-year rule birth only.\\n\"}]\n<parameter name=\"workbooks\">[]"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_dYxBdFp9QL8Hrw8ovshUiw",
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
        "inputTokens": 922,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43124,
    "cacheReadInputTokens": 43124,
    "cacheWriteInputTokenCount": 922,
    "cacheWriteInputTokens": 922,
    "inputTokens": 1,
    "outputTokens": 701,
    "serverToolUsage": {},
    "totalTokens": 44748
  },
  "metrics": {
    "latencyMs": 4310
  }
}
```

## API call 13

[Full submitted request](api_calls/013.request.json) · [Native provider response](api_calls/013.response.json)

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

23 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "full-plan-v4",
            "texts": "[{\"name\":\"result.json\",\"content\":\"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment copy\\\",\\\"birth record copy\\\",\\\"parents family register\\\",\\\"marriage deed or alternative\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment copy\\\",\\\"family register\\\",\\\"evidentiary documents\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry\\\",\\\"action\\\":\\\"send judgment\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry\\\",\\\"action\\\":\\\"log and attach parents statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry\\\",\\\"action\\\":\\\"refer to district chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district chief\\\",\\\"action\\\":\\\"review and refer to service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"service chief\\\",\\\"action\\\":\\\"submit to director general\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry\\\",\\\"action\\\":\\\"execute registration\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality dept\\\",\\\"action\\\":\\\"prepare objection letter\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\"},{\"name\":\"review.md\",\"content\":\"# Review\\nSource: LB-DGCS-CIVIL\\nBirth: 1 week no fee marriage alternative allowed.\\nCorrection: no fee duration null.\\nOne-year rule birth only.\\n\"}]\n<parameter name=\"workbooks\">[]"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_dYxBdFp9QL8Hrw8ovshUiw",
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
          "toolUseId": "tooluse_dYxBdFp9QL8Hrw8ovshUiw",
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44812,
    "output_tokens": 144,
    "total_tokens": 44956,
    "provider_total_tokens": 44956,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44046,
    "cache_write_input_tokens": 765
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2972005700003137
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
              "copies": [],
              "expected_revision": 1,
              "request_id": "simple-two-v1",
              "texts": "[{\"name\":\"result.json\",\"content\":\"{\\\"test\\\":1}\"},{\"name\":\"review.md\",\"content\":\"hello\"}]\n<parameter name=\"workbooks\">[]"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_kiENdZJ64CgUIUB9syFmLs",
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
        "inputTokens": 765,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44046,
    "cacheReadInputTokens": 44046,
    "cacheWriteInputTokenCount": 765,
    "cacheWriteInputTokens": 765,
    "inputTokens": 1,
    "outputTokens": 144,
    "serverToolUsage": {},
    "totalTokens": 44956
  },
  "metrics": {
    "latencyMs": 1392
  }
}
```

## API call 14

[Full submitted request](api_calls/014.request.json) · [Native provider response](api_calls/014.response.json)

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

25 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "simple-two-v1",
            "texts": "[{\"name\":\"result.json\",\"content\":\"{\\\"test\\\":1}\"},{\"name\":\"review.md\",\"content\":\"hello\"}]\n<parameter name=\"workbooks\">[]"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_kiENdZJ64CgUIUB9syFmLs",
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
          "toolUseId": "tooluse_kiENdZJ64CgUIUB9syFmLs",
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45020,
    "output_tokens": 150,
    "total_tokens": 45170,
    "provider_total_tokens": 45170,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44811,
    "cache_write_input_tokens": 208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3533962310002607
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
              "copies": [],
              "expected_revision": 1,
              "request_id": "two-files-v1",
              "workbooks": [],
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"test\":1}"
                },
                {
                  "name": "review.md",
                  "content": "hello"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_i64ZEHKDqR9efr4Dx1fa0H",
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
        "inputTokens": 208,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44811,
    "cacheReadInputTokens": 44811,
    "cacheWriteInputTokenCount": 208,
    "cacheWriteInputTokens": 208,
    "inputTokens": 1,
    "outputTokens": 150,
    "serverToolUsage": {},
    "totalTokens": 45170
  },
  "metrics": {
    "latencyMs": 1386
  }
}
```

## API call 15

[Full submitted request](api_calls/015.request.json) · [Native provider response](api_calls/015.response.json)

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

27 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "two-files-v1",
            "workbooks": [],
            "texts": [
              {
                "name": "result.json",
                "content": "{\"test\":1}"
              },
              {
                "name": "review.md",
                "content": "hello"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_i64ZEHKDqR9efr4Dx1fa0H",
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
          "toolUseId": "tooluse_i64ZEHKDqR9efr4Dx1fa0H",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "1da06016289bd76a5ada4f52fc805ae0c394612f17ec6d0f0c29b636473c8a9d",
                    "bytes": 10
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
                    "bytes": 5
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
  "number": 15,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45339,
    "output_tokens": 1793,
    "total_tokens": 47132,
    "provider_total_tokens": 47132,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45019,
    "cache_write_input_tokens": 319
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 16.042828339000152
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، حفظ الملفَين معاً نجح. الآن أحفظ المحتوى الكامل:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "request_id": "final-full-v1",
              "texts": "[\n  {\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"birth certificate copy\\\",\\\"parents family civil register\\\",\\\"parents marriage deed copy or alternative date notation in family register or registry memo\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"family register covering all entries subject to correction\\\",\\\"family register or statement for ancestors involved if needed\\\",\\\"evidentiary documents relied on by the judge\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry clerk\\\",\\\"action\\\":\\\"send certified judgment copy to competent civil registry\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"log transaction in incoming register and attach parents family statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"refer complete file to district civil registry chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district civil registry chief\\\",\\\"action\\\":\\\"log in incoming register prepare review memo and refer to records service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"records service chief\\\",\\\"action\\\":\\\"log in incoming register and submit to director general with appropriate approval or objection recommendation\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve execution of court judgment and return file sequentially to civil registry for implementation\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object to court judgment and refer file to nationality and litigation department to draft objection letter\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"execute birth registration entry in the civil register\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality and litigation department\\\",\\\"action\\\":\\\"draft and submit objection letter and retain copy for legal follow-up\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\",\n    \"name\": \"result.json\"\n  },\n  {\n    \"content\": \"# Comparative Review: Birth Registration vs Civil Record Correction\\n\\nSource: LB-DGCS-CIVIL (captured 2026-11-07)\\n\\n## 1 Documents\\n\\n### Birth registration via court judgment [LB-DGCS-CIVIL#p1:L279-L284]\\n1. Certified executable copy of court judgment\\n2. Copy of birth certificate covered by the judgment\\n3. Parents family civil register statement\\n4. Copy of parents marriage deed OR alternative: notation of marriage date in family register or in registry review memo\\n\\n### Correction of civil records via court judgment [LB-DGCS-CIVIL#p1:L264-L269]\\n1. Certified executable copy of court judgment\\n2. Family register covering all entries subject to correction\\n3. If needed: family register or statement for ancestors involved in the correction\\n4. Copies of evidentiary documents relied on by the judge\\n\\nKey difference: birth registration requires a birth certificate and parents civil register; correction requires the judges own evidentiary base documents.\\n\\n## 2 Actors and Roles\\n\\nBirth [LB-DGCS-CIVIL#p1:L287-L290]\\n- Court registry clerk: initiates by sending judgment\\n- Civil registry clerk: logs attaches parents statement refers\\n- District civil registry chief: logs prepares memo refers to service chief\\n- Records service chief: logs submits to director general with recommendation\\n- Director general: approves or objects\\n- Nationality and litigation department: receives file on objection drafts letter\\n\\nCorrection [LB-DGCS-CIVIL#p1:L274-L277]\\nIdentical sequence of actors and roles.\\n\\n## 3 Approval and Objection Paths\\n\\nBoth paths branch from a single decision by the director general [LB-DGCS-CIVIL#p1:L289-L290] and are mutually exclusive alternatives not sequential mandatory steps.\\n\\nApproval path N06A: file returned sequentially to civil registry for execution N07.\\nObjection path N06B: file referred to nationality and litigation department to draft objection letter N08 [LB-DGCS-CIVIL#p1:L290-L290].\\n\\n## 4 Marriage Proof Alternative [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nFor birth registration only, the copy of the marriage deed may be replaced by either:\\na. Noting the marriage contract date in the parents family civil register statement, or\\nb. Noting it in the body of the civil registry review memo.\\n\\nNo such alternative is mentioned for correction of records.\\n\\n## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nIf a child born in Lebanon has not been registered and is over one year old, a court judgment must first be obtained before any direct registration request.\\nChildren under one year are registered directly with a birth certificate without a court judgment [LB-DGCS-CIVIL#p1:L66-L71].\\nNo analogous time limit is stated for correction of records; both correction procedures already presuppose a court judgment.\\n\\n## 6 Fees and Duration\\n\\nBirth registration: no fee, published duration one week [LB-DGCS-CIVIL#p1:L290-L290].\\nCorrection: no fee [LB-DGCS-CIVIL#p1:L277-L277], duration not stated in source (null).\\n\\n## 7 Evidential Limits\\n\\n- The page does not specify which official forms to use for the judicial birth registration path.\\n- The duration for correction proceedings is not stated and is recorded as null.\\n- The type of court (civil, religious, spiritual) is not clarified in the source.\\n- The publication date of the source information is unknown; the document was captured on 2026-11-07.\\n\",\n    \"name\": \"review.md\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_LhFtFqNqhYfzAxdjRBdrYP",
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
        "inputTokens": 319,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45019,
    "cacheReadInputTokens": 45019,
    "cacheWriteInputTokenCount": 319,
    "cacheWriteInputTokens": 319,
    "inputTokens": 1,
    "outputTokens": 1793,
    "serverToolUsage": {},
    "totalTokens": 47132
  },
  "metrics": {
    "latencyMs": 15006
  }
}
```

### Model text, verbatim

ممتاز، حفظ الملفَين معاً نجح. الآن أحفظ المحتوى الكامل:
## API call 16

[Full submitted request](api_calls/016.request.json) · [Native provider response](api_calls/016.response.json)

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

29 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "ممتاز، حفظ الملفَين معاً نجح. الآن أحفظ المحتوى الكامل:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "final-full-v1",
            "texts": "[\n  {\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"birth certificate copy\\\",\\\"parents family civil register\\\",\\\"parents marriage deed copy or alternative date notation in family register or registry memo\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"family register covering all entries subject to correction\\\",\\\"family register or statement for ancestors involved if needed\\\",\\\"evidentiary documents relied on by the judge\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry clerk\\\",\\\"action\\\":\\\"send certified judgment copy to competent civil registry\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"log transaction in incoming register and attach parents family statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"refer complete file to district civil registry chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district civil registry chief\\\",\\\"action\\\":\\\"log in incoming register prepare review memo and refer to records service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"records service chief\\\",\\\"action\\\":\\\"log in incoming register and submit to director general with appropriate approval or objection recommendation\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve execution of court judgment and return file sequentially to civil registry for implementation\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object to court judgment and refer file to nationality and litigation department to draft objection letter\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"execute birth registration entry in the civil register\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality and litigation department\\\",\\\"action\\\":\\\"draft and submit objection letter and retain copy for legal follow-up\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\",\n    \"name\": \"result.json\"\n  },\n  {\n    \"content\": \"# Comparative Review: Birth Registration vs Civil Record Correction\\n\\nSource: LB-DGCS-CIVIL (captured 2026-11-07)\\n\\n## 1 Documents\\n\\n### Birth registration via court judgment [LB-DGCS-CIVIL#p1:L279-L284]\\n1. Certified executable copy of court judgment\\n2. Copy of birth certificate covered by the judgment\\n3. Parents family civil register statement\\n4. Copy of parents marriage deed OR alternative: notation of marriage date in family register or in registry review memo\\n\\n### Correction of civil records via court judgment [LB-DGCS-CIVIL#p1:L264-L269]\\n1. Certified executable copy of court judgment\\n2. Family register covering all entries subject to correction\\n3. If needed: family register or statement for ancestors involved in the correction\\n4. Copies of evidentiary documents relied on by the judge\\n\\nKey difference: birth registration requires a birth certificate and parents civil register; correction requires the judges own evidentiary base documents.\\n\\n## 2 Actors and Roles\\n\\nBirth [LB-DGCS-CIVIL#p1:L287-L290]\\n- Court registry clerk: initiates by sending judgment\\n- Civil registry clerk: logs attaches parents statement refers\\n- District civil registry chief: logs prepares memo refers to service chief\\n- Records service chief: logs submits to director general with recommendation\\n- Director general: approves or objects\\n- Nationality and litigation department: receives file on objection drafts letter\\n\\nCorrection [LB-DGCS-CIVIL#p1:L274-L277]\\nIdentical sequence of actors and roles.\\n\\n## 3 Approval and Objection Paths\\n\\nBoth paths branch from a single decision by the director general [LB-DGCS-CIVIL#p1:L289-L290] and are mutually exclusive alternatives not sequential mandatory steps.\\n\\nApproval path N06A: file returned sequentially to civil registry for execution N07.\\nObjection path N06B: file referred to nationality and litigation department to draft objection letter N08 [LB-DGCS-CIVIL#p1:L290-L290].\\n\\n## 4 Marriage Proof Alternative [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nFor birth registration only, the copy of the marriage deed may be replaced by either:\\na. Noting the marriage contract date in the parents family civil register statement, or\\nb. Noting it in the body of the civil registry review memo.\\n\\nNo such alternative is mentioned for correction of records.\\n\\n## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nIf a child born in Lebanon has not been registered and is over one year old, a court judgment must first be obtained before any direct registration request.\\nChildren under one year are registered directly with a birth certificate without a court judgment [LB-DGCS-CIVIL#p1:L66-L71].\\nNo analogous time limit is stated for correction of records; both correction procedures already presuppose a court judgment.\\n\\n## 6 Fees and Duration\\n\\nBirth registration: no fee, published duration one week [LB-DGCS-CIVIL#p1:L290-L290].\\nCorrection: no fee [LB-DGCS-CIVIL#p1:L277-L277], duration not stated in source (null).\\n\\n## 7 Evidential Limits\\n\\n- The page does not specify which official forms to use for the judicial birth registration path.\\n- The duration for correction proceedings is not stated and is recorded as null.\\n- The type of court (civil, religious, spiritual) is not clarified in the source.\\n- The publication date of the source information is unknown; the document was captured on 2026-11-07.\\n\",\n    \"name\": \"review.md\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_LhFtFqNqhYfzAxdjRBdrYP",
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
          "toolUseId": "tooluse_LhFtFqNqhYfzAxdjRBdrYP",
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
  "number": 16,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 47199,
    "output_tokens": 804,
    "total_tokens": 48003,
    "provider_total_tokens": 48003,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45338,
    "cache_write_input_tokens": 1860
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.247022188000301
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن المشكلة تظهر مع محتوى أطول. سأقسم الملفَين في حزمتين متتاليتين:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "request_id": "result-json-final-v1",
              "texts": [
                {
                  "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"court judgment certified copy\",\"birth certificate copy\",\"parents family civil register\",\"parents marriage deed copy or alternative date notation in family register or registry memo\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null,\"documents\":[\"court judgment certified copy\",\"family register covering all entries subject to correction\",\"family register or statement for ancestors involved if needed\",\"evidentiary documents relied on by the judge\"]},\"nodes\":[{\"id\":\"N01\",\"actor\":\"court registry clerk\",\"action\":\"send certified judgment copy to competent civil registry\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"civil registry clerk\",\"action\":\"log in incoming register and attach parents family statement\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"civil registry clerk\",\"action\":\"refer complete file to district civil registry chief\",\"requires\":[\"N02\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"district civil registry chief\",\"action\":\"log prepare review memo and refer to records service chief\",\"requires\":[\"N03\"],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"records service chief\",\"action\":\"log and submit to director general with approval or objection recommendation\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06A\",\"actor\":\"director general\",\"action\":\"approve execution and return file sequentially to civil registry\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N06B\",\"actor\":\"director general\",\"action\":\"object and refer file to nationality and litigation department\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"civil registry clerk\",\"action\":\"execute birth registration in the civil register\",\"requires\":[\"N06A\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"nationality and litigation department\",\"action\":\"draft objection letter and retain copy for legal follow-up\",\"requires\":[\"N06B\"],\"status\":\"planned\"}],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}",
                  "name": "result.json"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_P2YzyLIpp5QdJa1y2v3jHz",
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
        "inputTokens": 1860,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45338,
    "cacheReadInputTokens": 45338,
    "cacheWriteInputTokenCount": 1860,
    "cacheWriteInputTokens": 1860,
    "inputTokens": 1,
    "outputTokens": 804,
    "serverToolUsage": {},
    "totalTokens": 48003
  },
  "metrics": {
    "latencyMs": 4344
  }
}
```

### Model text, verbatim

يبدو أن المشكلة تظهر مع محتوى أطول. سأقسم الملفَين في حزمتين متتاليتين:
## API call 17

[Full submitted request](api_calls/017.request.json) · [Native provider response](api_calls/017.response.json)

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

31 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "يبدو أن المشكلة تظهر مع محتوى أطول. سأقسم الملفَين في حزمتين متتاليتين:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "result-json-final-v1",
            "texts": [
              {
                "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"court judgment certified copy\",\"birth certificate copy\",\"parents family civil register\",\"parents marriage deed copy or alternative date notation in family register or registry memo\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null,\"documents\":[\"court judgment certified copy\",\"family register covering all entries subject to correction\",\"family register or statement for ancestors involved if needed\",\"evidentiary documents relied on by the judge\"]},\"nodes\":[{\"id\":\"N01\",\"actor\":\"court registry clerk\",\"action\":\"send certified judgment copy to competent civil registry\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"civil registry clerk\",\"action\":\"log in incoming register and attach parents family statement\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"civil registry clerk\",\"action\":\"refer complete file to district civil registry chief\",\"requires\":[\"N02\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"district civil registry chief\",\"action\":\"log prepare review memo and refer to records service chief\",\"requires\":[\"N03\"],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"records service chief\",\"action\":\"log and submit to director general with approval or objection recommendation\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06A\",\"actor\":\"director general\",\"action\":\"approve execution and return file sequentially to civil registry\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N06B\",\"actor\":\"director general\",\"action\":\"object and refer file to nationality and litigation department\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"civil registry clerk\",\"action\":\"execute birth registration in the civil register\",\"requires\":[\"N06A\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"nationality and litigation department\",\"action\":\"draft objection letter and retain copy for legal follow-up\",\"requires\":[\"N06B\"],\"status\":\"planned\"}],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}",
                "name": "result.json"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_P2YzyLIpp5QdJa1y2v3jHz",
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
          "toolUseId": "tooluse_P2YzyLIpp5QdJa1y2v3jHz",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "e0da0d7e3ef6c829ee5502c3cc081ce85bcf362e73a40f3d6d3f9ecce88a8ffe",
                    "bytes": 2073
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48111,
    "output_tokens": 1043,
    "total_tokens": 49154,
    "provider_total_tokens": 49154,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47198,
    "cache_write_input_tokens": 912
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.155216603000099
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
              "copies": [],
              "expected_revision": 3,
              "request_id": "review-md-final-v1",
              "texts": [
                {
                  "content": "# Comparative Review: Birth Registration vs Civil Record Correction\n\nSource: LB-DGCS-CIVIL (captured 2026-11-07)\n\n## 1 Documents\n\n### Birth registration via court judgment [LB-DGCS-CIVIL#p1:L279-L284]\n1. Certified executable copy of court judgment\n2. Copy of birth certificate covered by the judgment\n3. Parents family civil register statement\n4. Copy of parents marriage deed OR alternative: notation of marriage date in family register or in registry review memo\n\n### Correction of civil records via court judgment [LB-DGCS-CIVIL#p1:L264-L269]\n1. Certified executable copy of court judgment\n2. Family register covering all entries subject to correction\n3. If needed: family register or statement for ancestors involved in the correction\n4. Copies of evidentiary documents relied on by the judge\n\nKey difference: birth registration requires a birth certificate and parents civil register; correction requires the judges own evidentiary base documents.\n\n## 2 Actors and Roles\n\nBirth path [LB-DGCS-CIVIL#p1:L287-L290]\n- Court registry clerk: initiates by sending judgment\n- Civil registry clerk: logs attaches parents statement refers\n- District civil registry chief: logs prepares memo refers to service chief\n- Records service chief: logs submits to director general with recommendation\n- Director general: approves or objects\n- Nationality and litigation department: receives file on objection drafts letter\n\nCorrection path [LB-DGCS-CIVIL#p1:L274-L277]: identical sequence.\n\n## 3 Approval and Objection Paths\n\nBoth paths branch from a single director general decision and are mutually exclusive alternatives not sequential mandatory steps [LB-DGCS-CIVIL#p1:L289-L290].\n\nApproval N06A: file returned sequentially to civil registry for execution N07.\nObjection N06B: file referred to nationality and litigation department to draft objection letter N08 [LB-DGCS-CIVIL#p1:L290-L290].\n\n## 4 Marriage Proof Alternative [LB-DGCS-CIVIL#p1:L284-L284]\n\nFor birth registration only the copy of the marriage deed may be replaced by either:\na. Noting the marriage contract date in the parents family civil register statement\nb. Noting it in the body of the civil registry review memo\n\nNo such alternative is mentioned for correction of records.\n\n## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\n\nIf a child born in Lebanon has not been registered and is over one year old a court judgment must first be obtained before any direct registration request. Children under one year are registered directly with a birth certificate without a court judgment [LB-DGCS-CIVIL#p1:L66-L71]. No analogous time limit is stated for correction of records.\n\n## 6 Fees and Duration\n\nBirth registration: no fee, published duration one week [LB-DGCS-CIVIL#p1:L290-L290].\nCorrection: no fee [LB-DGCS-CIVIL#p1:L277-L277], duration not stated in source (null).\n\n## 7 Evidential Limits\n\n- Official forms for the judicial birth registration path are not specified.\n- Duration for correction proceedings is not stated and is recorded as null.\n- Type of court is not clarified in the source.\n- Publication date of source information is unknown; document captured 2026-11-07.\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_dhfYPk1ro7jGKyoIbWaQyp",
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
        "inputTokens": 912,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47198,
    "cacheReadInputTokens": 47198,
    "cacheWriteInputTokenCount": 912,
    "cacheWriteInputTokens": 912,
    "inputTokens": 1,
    "outputTokens": 1043,
    "serverToolUsage": {},
    "totalTokens": 49154
  },
  "metrics": {
    "latencyMs": 5170
  }
}
```

## API call 18

[Full submitted request](api_calls/018.request.json) · [Native provider response](api_calls/018.response.json)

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

33 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "request_id": "review-md-final-v1",
            "texts": [
              {
                "content": "# Comparative Review: Birth Registration vs Civil Record Correction\n\nSource: LB-DGCS-CIVIL (captured 2026-11-07)\n\n## 1 Documents\n\n### Birth registration via court judgment [LB-DGCS-CIVIL#p1:L279-L284]\n1. Certified executable copy of court judgment\n2. Copy of birth certificate covered by the judgment\n3. Parents family civil register statement\n4. Copy of parents marriage deed OR alternative: notation of marriage date in family register or in registry review memo\n\n### Correction of civil records via court judgment [LB-DGCS-CIVIL#p1:L264-L269]\n1. Certified executable copy of court judgment\n2. Family register covering all entries subject to correction\n3. If needed: family register or statement for ancestors involved in the correction\n4. Copies of evidentiary documents relied on by the judge\n\nKey difference: birth registration requires a birth certificate and parents civil register; correction requires the judges own evidentiary base documents.\n\n## 2 Actors and Roles\n\nBirth path [LB-DGCS-CIVIL#p1:L287-L290]\n- Court registry clerk: initiates by sending judgment\n- Civil registry clerk: logs attaches parents statement refers\n- District civil registry chief: logs prepares memo refers to service chief\n- Records service chief: logs submits to director general with recommendation\n- Director general: approves or objects\n- Nationality and litigation department: receives file on objection drafts letter\n\nCorrection path [LB-DGCS-CIVIL#p1:L274-L277]: identical sequence.\n\n## 3 Approval and Objection Paths\n\nBoth paths branch from a single director general decision and are mutually exclusive alternatives not sequential mandatory steps [LB-DGCS-CIVIL#p1:L289-L290].\n\nApproval N06A: file returned sequentially to civil registry for execution N07.\nObjection N06B: file referred to nationality and litigation department to draft objection letter N08 [LB-DGCS-CIVIL#p1:L290-L290].\n\n## 4 Marriage Proof Alternative [LB-DGCS-CIVIL#p1:L284-L284]\n\nFor birth registration only the copy of the marriage deed may be replaced by either:\na. Noting the marriage contract date in the parents family civil register statement\nb. Noting it in the body of the civil registry review memo\n\nNo such alternative is mentioned for correction of records.\n\n## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\n\nIf a child born in Lebanon has not been registered and is over one year old a court judgment must first be obtained before any direct registration request. Children under one year are registered directly with a birth certificate without a court judgment [LB-DGCS-CIVIL#p1:L66-L71]. No analogous time limit is stated for correction of records.\n\n## 6 Fees and Duration\n\nBirth registration: no fee, published duration one week [LB-DGCS-CIVIL#p1:L290-L290].\nCorrection: no fee [LB-DGCS-CIVIL#p1:L277-L277], duration not stated in source (null).\n\n## 7 Evidential Limits\n\n- Official forms for the judicial birth registration path are not specified.\n- Duration for correction proceedings is not stated and is recorded as null.\n- Type of court is not clarified in the source.\n- Publication date of source information is unknown; document captured 2026-11-07.\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_dhfYPk1ro7jGKyoIbWaQyp",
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
          "toolUseId": "tooluse_dhfYPk1ro7jGKyoIbWaQyp",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/review.md",
                    "sha256": "c5a0a7a94545ae5b2473dcd269616be38ed85316e1800de0b0a89412c798a26d",
                    "bytes": 3136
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49240,
    "output_tokens": 1413,
    "total_tokens": 50653,
    "provider_total_tokens": 50653,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48110,
    "cache_write_input_tokens": 1129
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.228699156999937
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أحفظ الحزمة النهائية الكاملة التي تضم الملفَين معاً في مراجعة واحدة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 4,
              "request_id": "complete-bundle-v1",
              "texts": "[\n  {\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"birth certificate copy\\\",\\\"parents family civil register\\\",\\\"parents marriage deed copy or alternative date notation in family register or registry memo\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"family register covering all entries subject to correction\\\",\\\"family register or statement for ancestors involved if needed\\\",\\\"evidentiary documents relied on by the judge\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry clerk\\\",\\\"action\\\":\\\"send certified judgment copy to competent civil registry\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"log in incoming register and attach parents family statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"refer complete file to district civil registry chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district civil registry chief\\\",\\\"action\\\":\\\"log prepare review memo and refer to records service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"records service chief\\\",\\\"action\\\":\\\"log and submit to director general with approval or objection recommendation\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve execution and return file sequentially to civil registry\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object and refer file to nationality and litigation department\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"execute birth registration in the civil register\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality and litigation department\\\",\\\"action\\\":\\\"draft objection letter and retain copy for legal follow-up\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\",\n    \"name\": \"result.json\"\n  },\n  {\n    \"content\": \"# Comparative Review\\n\\nSource: LB-DGCS-CIVIL (captured 2026-11-07)\\n\\n## 1 Documents\\n\\n### Birth [LB-DGCS-CIVIL#p1:L279-L284]\\n1. Certified executable judgment copy\\n2. Birth certificate copy\\n3. Parents family register\\n4. Marriage deed copy OR date notation in family register or registry memo\\n\\n### Correction [LB-DGCS-CIVIL#p1:L264-L269]\\n1. Certified executable judgment copy\\n2. Family register covering corrected entries\\n3. Ancestor family registers if needed\\n4. Evidentiary documents used by judge\\n\\n## 2 Roles [LB-DGCS-CIVIL#p1:L287-L290] and [LB-DGCS-CIVIL#p1:L274-L277]\\n\\nCourt registry > civil registry clerk > district chief > service chief > director general > approval or objection. Identical for both paths.\\n\\n## 3 Approval vs Objection\\n\\nMutually exclusive alternatives branching from director general decision [LB-DGCS-CIVIL#p1:L289-L290]. N06A approval leads to N07 execution. N06B objection leads to N08 objection letter.\\n\\n## 4 Marriage Alternative [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nBirth path only: marriage deed replaceable by date notation in family register or in registry memo.\\n\\n## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nChild over one year not yet registered requires court judgment first. Child under one year registered directly [LB-DGCS-CIVIL#p1:L66-L71]. No analogous limit for correction.\\n\\n## 6 Fees and Duration\\n\\nBirth: 0 LBP, one week [LB-DGCS-CIVIL#p1:L290-L290].\\nCorrection: 0 LBP [LB-DGCS-CIVIL#p1:L277-L277], duration null.\\n\\n## 7 Limits\\n\\nForms not specified. Correction duration not stated. Court type not clarified. Source effective date unknown.\\n\",\n    \"name\": \"review.md\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_RG1a5Hf4xsaBC4TasHkJzM",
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
        "inputTokens": 1129,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48110,
    "cacheReadInputTokens": 48110,
    "cacheWriteInputTokenCount": 1129,
    "cacheWriteInputTokens": 1129,
    "inputTokens": 1,
    "outputTokens": 1413,
    "serverToolUsage": {},
    "totalTokens": 50653
  },
  "metrics": {
    "latencyMs": 8250
  }
}
```

### Model text, verbatim

الآن أحفظ الحزمة النهائية الكاملة التي تضم الملفَين معاً في مراجعة واحدة:
## API call 19

[Full submitted request](api_calls/019.request.json) · [Native provider response](api_calls/019.response.json)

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

35 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الآن أحفظ الحزمة النهائية الكاملة التي تضم الملفَين معاً في مراجعة واحدة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "request_id": "complete-bundle-v1",
            "texts": "[\n  {\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"birth certificate copy\\\",\\\"parents family civil register\\\",\\\"parents marriage deed copy or alternative date notation in family register or registry memo\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"family register covering all entries subject to correction\\\",\\\"family register or statement for ancestors involved if needed\\\",\\\"evidentiary documents relied on by the judge\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry clerk\\\",\\\"action\\\":\\\"send certified judgment copy to competent civil registry\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"log in incoming register and attach parents family statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"refer complete file to district civil registry chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district civil registry chief\\\",\\\"action\\\":\\\"log prepare review memo and refer to records service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"records service chief\\\",\\\"action\\\":\\\"log and submit to director general with approval or objection recommendation\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve execution and return file sequentially to civil registry\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object and refer file to nationality and litigation department\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"execute birth registration in the civil register\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality and litigation department\\\",\\\"action\\\":\\\"draft objection letter and retain copy for legal follow-up\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\",\n    \"name\": \"result.json\"\n  },\n  {\n    \"content\": \"# Comparative Review\\n\\nSource: LB-DGCS-CIVIL (captured 2026-11-07)\\n\\n## 1 Documents\\n\\n### Birth [LB-DGCS-CIVIL#p1:L279-L284]\\n1. Certified executable judgment copy\\n2. Birth certificate copy\\n3. Parents family register\\n4. Marriage deed copy OR date notation in family register or registry memo\\n\\n### Correction [LB-DGCS-CIVIL#p1:L264-L269]\\n1. Certified executable judgment copy\\n2. Family register covering corrected entries\\n3. Ancestor family registers if needed\\n4. Evidentiary documents used by judge\\n\\n## 2 Roles [LB-DGCS-CIVIL#p1:L287-L290] and [LB-DGCS-CIVIL#p1:L274-L277]\\n\\nCourt registry > civil registry clerk > district chief > service chief > director general > approval or objection. Identical for both paths.\\n\\n## 3 Approval vs Objection\\n\\nMutually exclusive alternatives branching from director general decision [LB-DGCS-CIVIL#p1:L289-L290]. N06A approval leads to N07 execution. N06B objection leads to N08 objection letter.\\n\\n## 4 Marriage Alternative [LB-DGCS-CIVIL#p1:L284-L284]\\n\\nBirth path only: marriage deed replaceable by date notation in family register or in registry memo.\\n\\n## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\\n\\nChild over one year not yet registered requires court judgment first. Child under one year registered directly [LB-DGCS-CIVIL#p1:L66-L71]. No analogous limit for correction.\\n\\n## 6 Fees and Duration\\n\\nBirth: 0 LBP, one week [LB-DGCS-CIVIL#p1:L290-L290].\\nCorrection: 0 LBP [LB-DGCS-CIVIL#p1:L277-L277], duration null.\\n\\n## 7 Limits\\n\\nForms not specified. Correction duration not stated. Court type not clarified. Source effective date unknown.\\n\",\n    \"name\": \"review.md\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_RG1a5Hf4xsaBC4TasHkJzM",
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
          "toolUseId": "tooluse_RG1a5Hf4xsaBC4TasHkJzM",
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50720,
    "output_tokens": 803,
    "total_tokens": 51523,
    "provider_total_tokens": 51523,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49239,
    "cache_write_input_tokens": 1480
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.96482553099986
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن النظام لا يقبل حزمتَي ملفَّين في مراجعة واحدة مع محتوى كبير. سأحفظ الملفَين واحداً تلو الآخر، ثم أتأكد أن الحزمة النهائية تحوي كليهما:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 4,
              "request_id": "result-v5",
              "texts": [
                {
                  "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"court judgment certified copy\",\"birth certificate copy\",\"parents family civil register\",\"parents marriage deed copy or alternative date notation\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null,\"documents\":[\"court judgment certified copy\",\"family register covering corrected entries\",\"ancestor registers if needed\",\"evidentiary documents relied on by judge\"]},\"nodes\":[{\"id\":\"N01\",\"actor\":\"court registry clerk\",\"action\":\"send certified judgment to civil registry\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"civil registry clerk\",\"action\":\"log and attach parents family statement\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"civil registry clerk\",\"action\":\"refer to district chief\",\"requires\":[\"N02\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"district chief\",\"action\":\"log prepare memo refer to service chief\",\"requires\":[\"N03\"],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"service chief\",\"action\":\"log submit to director general with recommendation\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06A\",\"actor\":\"director general\",\"action\":\"approve and return file sequentially for execution\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N06B\",\"actor\":\"director general\",\"action\":\"object and refer to nationality and litigation department\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"civil registry clerk\",\"action\":\"execute birth registration\",\"requires\":[\"N06A\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"nationality and litigation department\",\"action\":\"draft objection letter and retain copy\",\"requires\":[\"N06B\"],\"status\":\"planned\"}],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}",
                  "name": "result.json"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_109JHn1k2YbrpEABRXMKFR",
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
        "inputTokens": 1480,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49239,
    "cacheReadInputTokens": 49239,
    "cacheWriteInputTokenCount": 1480,
    "cacheWriteInputTokens": 1480,
    "inputTokens": 1,
    "outputTokens": 803,
    "serverToolUsage": {},
    "totalTokens": 51523
  },
  "metrics": {
    "latencyMs": 4929
  }
}
```

### Model text, verbatim

يبدو أن النظام لا يقبل حزمتَي ملفَّين في مراجعة واحدة مع محتوى كبير. سأحفظ الملفَين واحداً تلو الآخر، ثم أتأكد أن الحزمة النهائية تحوي كليهما:
## API call 20

[Full submitted request](api_calls/020.request.json) · [Native provider response](api_calls/020.response.json)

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

37 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "يبدو أن النظام لا يقبل حزمتَي ملفَّين في مراجعة واحدة مع محتوى كبير. سأحفظ الملفَين واحداً تلو الآخر، ثم أتأكد أن الحزمة النهائية تحوي كليهما:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "request_id": "result-v5",
            "texts": [
              {
                "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"court judgment certified copy\",\"birth certificate copy\",\"parents family civil register\",\"parents marriage deed copy or alternative date notation\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null,\"documents\":[\"court judgment certified copy\",\"family register covering corrected entries\",\"ancestor registers if needed\",\"evidentiary documents relied on by judge\"]},\"nodes\":[{\"id\":\"N01\",\"actor\":\"court registry clerk\",\"action\":\"send certified judgment to civil registry\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"civil registry clerk\",\"action\":\"log and attach parents family statement\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"civil registry clerk\",\"action\":\"refer to district chief\",\"requires\":[\"N02\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"district chief\",\"action\":\"log prepare memo refer to service chief\",\"requires\":[\"N03\"],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"service chief\",\"action\":\"log submit to director general with recommendation\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06A\",\"actor\":\"director general\",\"action\":\"approve and return file sequentially for execution\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N06B\",\"actor\":\"director general\",\"action\":\"object and refer to nationality and litigation department\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"civil registry clerk\",\"action\":\"execute birth registration\",\"requires\":[\"N06A\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"nationality and litigation department\",\"action\":\"draft objection letter and retain copy\",\"requires\":[\"N06B\"],\"status\":\"planned\"}],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}",
                "name": "result.json"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_109JHn1k2YbrpEABRXMKFR",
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
          "toolUseId": "tooluse_109JHn1k2YbrpEABRXMKFR",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 5,
                "directory": "bundle/revision-5",
                "files": [
                  {
                    "path": "bundle/revision-5/result.json",
                    "sha256": "23cb19b31f4b4c02935c29ed590525a6659982a811f6b8b0144f2917f68fe3bd",
                    "bytes": 1790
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
  "number": 20,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51626,
    "output_tokens": 901,
    "total_tokens": 52527,
    "provider_total_tokens": 52527,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50719,
    "cache_write_input_tokens": 906
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.756224271000065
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
              "copies": [],
              "expected_revision": 5,
              "request_id": "review-v5",
              "texts": [
                {
                  "content": "# Comparative Review: Birth Registration vs Correction\n\nSource LB-DGCS-CIVIL captured 2026-11-07\n\n## 1 Documents\n\nBirth [LB-DGCS-CIVIL#p1:L279-L284]\n1 court judgment certified copy\n2 birth certificate copy covered by judgment\n3 parents family civil register statement\n4 parents marriage deed copy OR alternative: date notation in family register or in registry review memo [LB-DGCS-CIVIL#p1:L284-L284]\n\nCorrection [LB-DGCS-CIVIL#p1:L264-L269]\n1 court judgment certified copy\n2 family register covering all corrected entries\n3 ancestor family registers or statements if needed\n4 evidentiary documents relied on by the judge\n\nKey difference: birth requires birth certificate and parents register; correction requires judges evidentiary documents.\n\n## 2 Actors and Roles\n\nBirth [LB-DGCS-CIVIL#p1:L287-L290]\ncourt registry clerk sends judgment\ncivil registry clerk logs attaches parents statement refers to district chief\ndistrict civil registry chief logs prepares memo refers to service chief\nrecords service chief logs submits to director general with recommendation\ndirector general approves or objects\nnationality and litigation department receives file on objection drafts letter\n\nCorrection [LB-DGCS-CIVIL#p1:L274-L277] same sequence.\n\n## 3 Approval and Objection\n\nBoth paths are mutually exclusive branches from director general decision [LB-DGCS-CIVIL#p1:L289-L290] not sequential mandatory steps.\nApproval N06A leads to execution N07.\nObjection N06B leads to objection letter N08 [LB-DGCS-CIVIL#p1:L290-L290].\n\n## 4 Marriage Alternative [LB-DGCS-CIVIL#p1:L284-L284]\n\nBirth path only. Marriage deed replaceable by notation of marriage contract date in family register or in registry memo. Not available for correction path.\n\n## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\n\nChild over one year unregistered requires court judgment first.\nChild under one year registered directly with birth certificate [LB-DGCS-CIVIL#p1:L66-L71].\nNo analogous limit stated for correction of records.\n\n## 6 Fees and Duration\n\nBirth: 0 LBP one week duration [LB-DGCS-CIVIL#p1:L290-L290]\nCorrection: 0 LBP [LB-DGCS-CIVIL#p1:L277-L277] duration not stated null\n\n## 7 Evidential Limits\n\nOfficial forms for judicial birth path not specified in source.\nCorrection duration not stated recorded as null.\nCourt type civil religious spiritual not clarified.\nEffective date of source unknown document captured 2026-11-07.\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_dMzrnzOMiwrQWdBWR29Yep",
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
        "inputTokens": 906,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50719,
    "cacheReadInputTokens": 50719,
    "cacheWriteInputTokenCount": 906,
    "cacheWriteInputTokens": 906,
    "inputTokens": 1,
    "outputTokens": 901,
    "serverToolUsage": {},
    "totalTokens": 52527
  },
  "metrics": {
    "latencyMs": 6667
  }
}
```

## API call 21

[Full submitted request](api_calls/021.request.json) · [Native provider response](api_calls/021.response.json)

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

39 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 5,
            "request_id": "review-v5",
            "texts": [
              {
                "content": "# Comparative Review: Birth Registration vs Correction\n\nSource LB-DGCS-CIVIL captured 2026-11-07\n\n## 1 Documents\n\nBirth [LB-DGCS-CIVIL#p1:L279-L284]\n1 court judgment certified copy\n2 birth certificate copy covered by judgment\n3 parents family civil register statement\n4 parents marriage deed copy OR alternative: date notation in family register or in registry review memo [LB-DGCS-CIVIL#p1:L284-L284]\n\nCorrection [LB-DGCS-CIVIL#p1:L264-L269]\n1 court judgment certified copy\n2 family register covering all corrected entries\n3 ancestor family registers or statements if needed\n4 evidentiary documents relied on by the judge\n\nKey difference: birth requires birth certificate and parents register; correction requires judges evidentiary documents.\n\n## 2 Actors and Roles\n\nBirth [LB-DGCS-CIVIL#p1:L287-L290]\ncourt registry clerk sends judgment\ncivil registry clerk logs attaches parents statement refers to district chief\ndistrict civil registry chief logs prepares memo refers to service chief\nrecords service chief logs submits to director general with recommendation\ndirector general approves or objects\nnationality and litigation department receives file on objection drafts letter\n\nCorrection [LB-DGCS-CIVIL#p1:L274-L277] same sequence.\n\n## 3 Approval and Objection\n\nBoth paths are mutually exclusive branches from director general decision [LB-DGCS-CIVIL#p1:L289-L290] not sequential mandatory steps.\nApproval N06A leads to execution N07.\nObjection N06B leads to objection letter N08 [LB-DGCS-CIVIL#p1:L290-L290].\n\n## 4 Marriage Alternative [LB-DGCS-CIVIL#p1:L284-L284]\n\nBirth path only. Marriage deed replaceable by notation of marriage contract date in family register or in registry memo. Not available for correction path.\n\n## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\n\nChild over one year unregistered requires court judgment first.\nChild under one year registered directly with birth certificate [LB-DGCS-CIVIL#p1:L66-L71].\nNo analogous limit stated for correction of records.\n\n## 6 Fees and Duration\n\nBirth: 0 LBP one week duration [LB-DGCS-CIVIL#p1:L290-L290]\nCorrection: 0 LBP [LB-DGCS-CIVIL#p1:L277-L277] duration not stated null\n\n## 7 Evidential Limits\n\nOfficial forms for judicial birth path not specified in source.\nCorrection duration not stated recorded as null.\nCourt type civil religious spiritual not clarified.\nEffective date of source unknown document captured 2026-11-07.\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_dMzrnzOMiwrQWdBWR29Yep",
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
          "toolUseId": "tooluse_dMzrnzOMiwrQWdBWR29Yep",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 6,
                "directory": "bundle/revision-6",
                "files": [
                  {
                    "path": "bundle/revision-6/review.md",
                    "sha256": "ac28829f45bc7a214888e32b90b4448234f9a20e043b64ba6e2c9eb6b9aa7341",
                    "bytes": 2398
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
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52631,
    "output_tokens": 1301,
    "total_tokens": 53932,
    "provider_total_tokens": 53932,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51625,
    "cache_write_input_tokens": 1005
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.157949443000234
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أحفظ الحزمة النهائية الكاملة التي تجمع كلا الملفَين في مراجعة واحدة:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 6,
              "request_id": "final-complete-bundle-v1",
              "texts": "[\n  {\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"birth certificate copy\\\",\\\"parents family civil register\\\",\\\"parents marriage deed copy or alternative date notation\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"family register covering corrected entries\\\",\\\"ancestor registers if needed\\\",\\\"evidentiary documents relied on by judge\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry clerk\\\",\\\"action\\\":\\\"send certified judgment to civil registry\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"log and attach parents family statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"refer to district chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district chief\\\",\\\"action\\\":\\\"log prepare memo refer to service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"service chief\\\",\\\"action\\\":\\\"log submit to director general with recommendation\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve and return file sequentially for execution\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object and refer to nationality and litigation department\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"execute birth registration\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality and litigation department\\\",\\\"action\\\":\\\"draft objection letter and retain copy\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\",\n    \"name\": \"result.json\"\n  },\n  {\n    \"content\": \"# Review Birth vs Correction\\nSource LB-DGCS-CIVIL 2026-11-07\\n\\n## Docs Birth [LB-DGCS-CIVIL#p1:L279-L284]\\n1 judgment 2 birth cert 3 parents register 4 marriage deed or date notation\\n\\n## Docs Correction [LB-DGCS-CIVIL#p1:L264-L269]\\n1 judgment 2 full family register 3 ancestor registers if needed 4 evidentiary docs\\n\\n## Roles Birth [LB-DGCS-CIVIL#p1:L287-L290]\\ncourt clerk > civil clerk > district chief > service chief > DG > approve or object\\n\\n## Roles Correction [LB-DGCS-CIVIL#p1:L274-L277]\\nSame sequence.\\n\\n## Paths\\nMutually exclusive branches from DG [LB-DGCS-CIVIL#p1:L289-L290]. N06A approve > N07 execute. N06B object > N08 objection letter [LB-DGCS-CIVIL#p1:L290-L290].\\n\\n## Marriage Alternative [LB-DGCS-CIVIL#p1:L284-L284]\\nBirth only. Deed replaceable by date notation in family register or registry memo.\\n\\n## One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\\nOver one year: court judgment required first. Under one year: direct registration [LB-DGCS-CIVIL#p1:L66-L71]. No limit for correction.\\n\\n## Fees Duration\\nBirth 0 LBP 1 week [LB-DGCS-CIVIL#p1:L290-L290]. Correction 0 LBP null duration [LB-DGCS-CIVIL#p1:L277-L277].\\n\\n## Limits\\nForms not specified. Correction duration null. Court type not clarified. Effective date unknown.\\n\",\n    \"name\": \"review.md\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_7SXFBwOaNee3lFcOpGph8I",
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
        "inputTokens": 1005,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51625,
    "cacheReadInputTokens": 51625,
    "cacheWriteInputTokenCount": 1005,
    "cacheWriteInputTokens": 1005,
    "inputTokens": 1,
    "outputTokens": 1301,
    "serverToolUsage": {},
    "totalTokens": 53932
  },
  "metrics": {
    "latencyMs": 8181
  }
}
```

### Model text, verbatim

الآن أحفظ الحزمة النهائية الكاملة التي تجمع كلا الملفَين في مراجعة واحدة:
## API call 22

[Full submitted request](api_calls/022.request.json) · [Native provider response](api_calls/022.response.json)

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

41 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الآن أحفظ الحزمة النهائية الكاملة التي تجمع كلا الملفَين في مراجعة واحدة:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "request_id": "final-complete-bundle-v1",
            "texts": "[\n  {\n    \"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"birth certificate copy\\\",\\\"parents family civil register\\\",\\\"parents marriage deed copy or alternative date notation\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"court judgment certified copy\\\",\\\"family register covering corrected entries\\\",\\\"ancestor registers if needed\\\",\\\"evidentiary documents relied on by judge\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court registry clerk\\\",\\\"action\\\":\\\"send certified judgment to civil registry\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"log and attach parents family statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"refer to district chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district chief\\\",\\\"action\\\":\\\"log prepare memo refer to service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"service chief\\\",\\\"action\\\":\\\"log submit to director general with recommendation\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"approve and return file sequentially for execution\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"director general\\\",\\\"action\\\":\\\"object and refer to nationality and litigation department\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil registry clerk\\\",\\\"action\\\":\\\"execute birth registration\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nationality and litigation department\\\",\\\"action\\\":\\\"draft objection letter and retain copy\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\",\n    \"name\": \"result.json\"\n  },\n  {\n    \"content\": \"# Review Birth vs Correction\\nSource LB-DGCS-CIVIL 2026-11-07\\n\\n## Docs Birth [LB-DGCS-CIVIL#p1:L279-L284]\\n1 judgment 2 birth cert 3 parents register 4 marriage deed or date notation\\n\\n## Docs Correction [LB-DGCS-CIVIL#p1:L264-L269]\\n1 judgment 2 full family register 3 ancestor registers if needed 4 evidentiary docs\\n\\n## Roles Birth [LB-DGCS-CIVIL#p1:L287-L290]\\ncourt clerk > civil clerk > district chief > service chief > DG > approve or object\\n\\n## Roles Correction [LB-DGCS-CIVIL#p1:L274-L277]\\nSame sequence.\\n\\n## Paths\\nMutually exclusive branches from DG [LB-DGCS-CIVIL#p1:L289-L290]. N06A approve > N07 execute. N06B object > N08 objection letter [LB-DGCS-CIVIL#p1:L290-L290].\\n\\n## Marriage Alternative [LB-DGCS-CIVIL#p1:L284-L284]\\nBirth only. Deed replaceable by date notation in family register or registry memo.\\n\\n## One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\\nOver one year: court judgment required first. Under one year: direct registration [LB-DGCS-CIVIL#p1:L66-L71]. No limit for correction.\\n\\n## Fees Duration\\nBirth 0 LBP 1 week [LB-DGCS-CIVIL#p1:L290-L290]. Correction 0 LBP null duration [LB-DGCS-CIVIL#p1:L277-L277].\\n\\n## Limits\\nForms not specified. Correction duration null. Court type not clarified. Effective date unknown.\\n\",\n    \"name\": \"review.md\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_7SXFBwOaNee3lFcOpGph8I",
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
          "toolUseId": "tooluse_7SXFBwOaNee3lFcOpGph8I",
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
  "number": 22,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53999,
    "output_tokens": 689,
    "total_tokens": 54688,
    "provider_total_tokens": 54688,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52630,
    "cache_write_input_tokens": 1368
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.50353128200004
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
              "copies": [],
              "expected_revision": 6,
              "request_id": "final-v7",
              "texts": "[\n  {\"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"judgment copy\\\",\\\"birth cert copy\\\",\\\"parents register\\\",\\\"marriage deed or date notation\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"judgment copy\\\",\\\"full family register\\\",\\\"ancestor registers if needed\\\",\\\"evidentiary docs\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court clerk\\\",\\\"action\\\":\\\"send judgment\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil clerk\\\",\\\"action\\\":\\\"log attach parents statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil clerk\\\",\\\"action\\\":\\\"refer to district chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district chief\\\",\\\"action\\\":\\\"log memo refer to service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"service chief\\\",\\\"action\\\":\\\"log submit to DG\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"DG\\\",\\\"action\\\":\\\"approve return file\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"DG\\\",\\\"action\\\":\\\"object refer to nat dept\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil clerk\\\",\\\"action\\\":\\\"execute registration\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nat dept\\\",\\\"action\\\":\\\"draft objection letter\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\", \"name\": \"result.json\"},\n  {\"content\": \"review text\", \"name\": \"review.md\"}\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ilKpw4iLFpsgArLeA5z4VX",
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
        "inputTokens": 1368,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52630,
    "cacheReadInputTokens": 52630,
    "cacheWriteInputTokenCount": 1368,
    "cacheWriteInputTokens": 1368,
    "inputTokens": 1,
    "outputTokens": 689,
    "serverToolUsage": {},
    "totalTokens": 54688
  },
  "metrics": {
    "latencyMs": 4549
  }
}
```

## API call 23

[Full submitted request](api_calls/023.request.json) · [Native provider response](api_calls/023.response.json)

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

43 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "request_id": "final-v7",
            "texts": "[\n  {\"content\": \"{\\\"birth\\\":{\\\"published_duration_weeks\\\":1,\\\"fee_lbp\\\":0,\\\"marriage_copy_alternative_available\\\":true,\\\"documents\\\":[\\\"judgment copy\\\",\\\"birth cert copy\\\",\\\"parents register\\\",\\\"marriage deed or date notation\\\"]},\\\"correction\\\":{\\\"fee_lbp\\\":0,\\\"published_duration\\\":null,\\\"documents\\\":[\\\"judgment copy\\\",\\\"full family register\\\",\\\"ancestor registers if needed\\\",\\\"evidentiary docs\\\"]},\\\"nodes\\\":[{\\\"id\\\":\\\"N01\\\",\\\"actor\\\":\\\"court clerk\\\",\\\"action\\\":\\\"send judgment\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02\\\",\\\"actor\\\":\\\"civil clerk\\\",\\\"action\\\":\\\"log attach parents statement\\\",\\\"requires\\\":[\\\"N01\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03\\\",\\\"actor\\\":\\\"civil clerk\\\",\\\"action\\\":\\\"refer to district chief\\\",\\\"requires\\\":[\\\"N02\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04\\\",\\\"actor\\\":\\\"district chief\\\",\\\"action\\\":\\\"log memo refer to service chief\\\",\\\"requires\\\":[\\\"N03\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05\\\",\\\"actor\\\":\\\"service chief\\\",\\\"action\\\":\\\"log submit to DG\\\",\\\"requires\\\":[\\\"N04\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06A\\\",\\\"actor\\\":\\\"DG\\\",\\\"action\\\":\\\"approve return file\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06B\\\",\\\"actor\\\":\\\"DG\\\",\\\"action\\\":\\\"object refer to nat dept\\\",\\\"requires\\\":[\\\"N05\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07\\\",\\\"actor\\\":\\\"civil clerk\\\",\\\"action\\\":\\\"execute registration\\\",\\\"requires\\\":[\\\"N06A\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08\\\",\\\"actor\\\":\\\"nat dept\\\",\\\"action\\\":\\\"draft objection letter\\\",\\\"requires\\\":[\\\"N06B\\\"],\\\"status\\\":\\\"planned\\\"}],\\\"unknown_inputs\\\":{\\\"judgment\\\":null,\\\"birth_record\\\":null,\\\"parents_record\\\":null,\\\"approval_decision\\\":null}}\", \"name\": \"result.json\"},\n  {\"content\": \"review text\", \"name\": \"review.md\"}\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ilKpw4iLFpsgArLeA5z4VX",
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
          "toolUseId": "tooluse_ilKpw4iLFpsgArLeA5z4VX",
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 54755,
    "output_tokens": 167,
    "total_tokens": 54922,
    "provider_total_tokens": 54922,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53998,
    "cache_write_input_tokens": 756
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.408164367000154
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
              "copies": [],
              "expected_revision": 6,
              "request_id": "final-v8-a",
              "texts": "[\n  {\"content\": \"{\\\"a\\\":1}\", \"name\": \"result.json\"},\n  {\"content\": \"b\", \"name\": \"review.md\"}\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AyJn6IqfJLIEeoi7kGNsDY",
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
        "inputTokens": 756,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53998,
    "cacheReadInputTokens": 53998,
    "cacheWriteInputTokenCount": 756,
    "cacheWriteInputTokens": 756,
    "inputTokens": 1,
    "outputTokens": 167,
    "serverToolUsage": {},
    "totalTokens": 54922
  },
  "metrics": {
    "latencyMs": 1478
  }
}
```

## API call 24

[Full submitted request](api_calls/024.request.json) · [Native provider response](api_calls/024.response.json)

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

45 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "request_id": "final-v8-a",
            "texts": "[\n  {\"content\": \"{\\\"a\\\":1}\", \"name\": \"result.json\"},\n  {\"content\": \"b\", \"name\": \"review.md\"}\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AyJn6IqfJLIEeoi7kGNsDY",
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
          "toolUseId": "tooluse_AyJn6IqfJLIEeoi7kGNsDY",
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
  "number": 24,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 54989,
    "output_tokens": 27,
    "total_tokens": 55016,
    "provider_total_tokens": 55016,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54754,
    "cache_write_input_tokens": 234
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9174088280001342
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
            "toolUseId": "tooluse_YxUwrf3vhoO3hFhLg8ohf4",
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
        "inputTokens": 234,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54754,
    "cacheReadInputTokens": 54754,
    "cacheWriteInputTokenCount": 234,
    "cacheWriteInputTokens": 234,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 55016
  },
  "metrics": {
    "latencyMs": 989
  }
}
```

## API call 25

[Full submitted request](api_calls/025.request.json) · [Native provider response](api_calls/025.response.json)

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

47 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_YxUwrf3vhoO3hFhLg8ohf4",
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
          "toolUseId": "tooluse_YxUwrf3vhoO3hFhLg8ohf4",
          "content": [
            {
              "json": {
                "revision": 6,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "08a6c88780b02040f91c4de5bd4aa9d017c38090fbf5b76ae26d0ab8e2f39798",
                        "bytes": 282
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "1da06016289bd76a5ada4f52fc805ae0c394612f17ec6d0f0c29b636473c8a9d",
                        "bytes": 10
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
                        "bytes": 5
                      }
                    ]
                  },
                  {
                    "revision": 3,
                    "directory": "bundle/revision-3",
                    "files": [
                      {
                        "path": "bundle/revision-3/result.json",
                        "sha256": "e0da0d7e3ef6c829ee5502c3cc081ce85bcf362e73a40f3d6d3f9ecce88a8ffe",
                        "bytes": 2073
                      }
                    ]
                  },
                  {
                    "revision": 4,
                    "directory": "bundle/revision-4",
                    "files": [
                      {
                        "path": "bundle/revision-4/review.md",
                        "sha256": "c5a0a7a94545ae5b2473dcd269616be38ed85316e1800de0b0a89412c798a26d",
                        "bytes": 3136
                      }
                    ]
                  },
                  {
                    "revision": 5,
                    "directory": "bundle/revision-5",
                    "files": [
                      {
                        "path": "bundle/revision-5/result.json",
                        "sha256": "23cb19b31f4b4c02935c29ed590525a6659982a811f6b8b0144f2917f68fe3bd",
                        "bytes": 1790
                      }
                    ]
                  },
                  {
                    "revision": 6,
                    "directory": "bundle/revision-6",
                    "files": [
                      {
                        "path": "bundle/revision-6/review.md",
                        "sha256": "ac28829f45bc7a214888e32b90b4448234f9a20e043b64ba6e2c9eb6b9aa7341",
                        "bytes": 2398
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
  "number": 25,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 55590,
    "output_tokens": 154,
    "total_tokens": 55744,
    "provider_total_tokens": 55744,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54988,
    "cache_write_input_tokens": 601
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.2767584059997716
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة الأكثر اكتمالاً حالياً هي المراجعة 2 التي تضم الملفَين. لكن محتواهما تجريبي. أحاول الآن تحديث الحزمة الأخيرة بالملف الثاني الحقيقي مع الأول السليم:"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-5/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_YQQpCCu8hojR0dsYw2DSM2",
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
        "inputTokens": 601,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54988,
    "cacheReadInputTokens": 54988,
    "cacheWriteInputTokenCount": 601,
    "cacheWriteInputTokens": 601,
    "inputTokens": 1,
    "outputTokens": 154,
    "serverToolUsage": {},
    "totalTokens": 55744
  },
  "metrics": {
    "latencyMs": 2313
  }
}
```

### Model text, verbatim

الحزمة الأكثر اكتمالاً حالياً هي المراجعة 2 التي تضم الملفَين. لكن محتواهما تجريبي. أحاول الآن تحديث الحزمة الأخيرة بالملف الثاني الحقيقي مع الأول السليم:
## API call 26

[Full submitted request](api_calls/026.request.json) · [Native provider response](api_calls/026.response.json)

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

49 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الحزمة الأكثر اكتمالاً حالياً هي المراجعة 2 التي تضم الملفَين. لكن محتواهما تجريبي. أحاول الآن تحديث الحزمة الأخيرة بالملف الثاني الحقيقي مع الأول السليم:"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-5/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_YQQpCCu8hojR0dsYw2DSM2",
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
          "toolUseId": "tooluse_YQQpCCu8hojR0dsYw2DSM2",
          "content": [
            {
              "json": {
                "revision": 6,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "08a6c88780b02040f91c4de5bd4aa9d017c38090fbf5b76ae26d0ab8e2f39798",
                        "bytes": 282
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "1da06016289bd76a5ada4f52fc805ae0c394612f17ec6d0f0c29b636473c8a9d",
                        "bytes": 10
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
                        "bytes": 5
                      }
                    ]
                  },
                  {
                    "revision": 3,
                    "directory": "bundle/revision-3",
                    "files": [
                      {
                        "path": "bundle/revision-3/result.json",
                        "sha256": "e0da0d7e3ef6c829ee5502c3cc081ce85bcf362e73a40f3d6d3f9ecce88a8ffe",
                        "bytes": 2073
                      }
                    ]
                  },
                  {
                    "revision": 4,
                    "directory": "bundle/revision-4",
                    "files": [
                      {
                        "path": "bundle/revision-4/review.md",
                        "sha256": "c5a0a7a94545ae5b2473dcd269616be38ed85316e1800de0b0a89412c798a26d",
                        "bytes": 3136
                      }
                    ]
                  },
                  {
                    "revision": 5,
                    "directory": "bundle/revision-5",
                    "files": [
                      {
                        "path": "bundle/revision-5/result.json",
                        "sha256": "23cb19b31f4b4c02935c29ed590525a6659982a811f6b8b0144f2917f68fe3bd",
                        "bytes": 1790
                      }
                    ]
                  },
                  {
                    "revision": 6,
                    "directory": "bundle/revision-6",
                    "files": [
                      {
                        "path": "bundle/revision-6/review.md",
                        "sha256": "ac28829f45bc7a214888e32b90b4448234f9a20e043b64ba6e2c9eb6b9aa7341",
                        "bytes": 2398
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-5/result.json",
                "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"court judgment certified copy\",\"birth certificate copy\",\"parents family civil register\",\"parents marriage deed copy or alternative date notation\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null,\"documents\":[\"court judgment certified copy\",\"family register covering corrected entries\",\"ancestor registers if needed\",\"evidentiary documents relied on by judge\"]},\"nodes\":[{\"id\":\"N01\",\"actor\":\"court registry clerk\",\"action\":\"send certified judgment to civil registry\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"civil registry clerk\",\"action\":\"log and attach parents family statement\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"civil registry clerk\",\"action\":\"refer to district chief\",\"requires\":[\"N02\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"district chief\",\"action\":\"log prepare memo refer to service chief\",\"requires\":[\"N03\"],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"service chief\",\"action\":\"log submit to director general with recommendation\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06A\",\"actor\":\"director general\",\"action\":\"approve and return file sequentially for execution\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N06B\",\"actor\":\"director general\",\"action\":\"object and refer to nationality and litigation department\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"civil registry clerk\",\"action\":\"execute birth registration\",\"requires\":[\"N06A\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"nationality and litigation department\",\"action\":\"draft objection letter and retain copy\",\"requires\":[\"N06B\"],\"status\":\"planned\"}],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}"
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
  "number": 26,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56896,
    "output_tokens": 1153,
    "total_tokens": 58049,
    "provider_total_tokens": 58049,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55589,
    "cache_write_input_tokens": 1306
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 8.817350665000049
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
              "copies": [],
              "expected_revision": 6,
              "request_id": "final-combined-v1",
              "texts": [
                {
                  "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"court judgment certified copy\",\"birth certificate copy\",\"parents family civil register\",\"parents marriage deed copy or alternative date notation\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null,\"documents\":[\"court judgment certified copy\",\"family register covering corrected entries\",\"ancestor registers if needed\",\"evidentiary documents relied on by judge\"]},\"nodes\":[{\"id\":\"N01\",\"actor\":\"court registry clerk\",\"action\":\"send certified judgment to civil registry\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"civil registry clerk\",\"action\":\"log and attach parents family statement\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"civil registry clerk\",\"action\":\"refer to district chief\",\"requires\":[\"N02\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"district chief\",\"action\":\"log prepare memo refer to service chief\",\"requires\":[\"N03\"],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"service chief\",\"action\":\"log submit to director general with recommendation\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06A\",\"actor\":\"director general\",\"action\":\"approve and return file sequentially for execution\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N06B\",\"actor\":\"director general\",\"action\":\"object and refer to nationality and litigation department\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"civil registry clerk\",\"action\":\"execute birth registration\",\"requires\":[\"N06A\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"nationality and litigation department\",\"action\":\"draft objection letter and retain copy\",\"requires\":[\"N06B\"],\"status\":\"planned\"}],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}",
                  "name": "result.json"
                },
                {
                  "content": "# Review Birth vs Correction\nSource LB-DGCS-CIVIL 2026-11-07\n\n## Docs Birth [LB-DGCS-CIVIL#p1:L279-L284]\n1 judgment 2 birth cert 3 parents register 4 marriage deed or date notation\n\n## Docs Correction [LB-DGCS-CIVIL#p1:L264-L269]\n1 judgment 2 full family register 3 ancestor registers if needed 4 evidentiary docs\n\n## Roles Birth [LB-DGCS-CIVIL#p1:L287-L290]\ncourt clerk civil clerk district chief service chief DG approve or object\n\n## Roles Correction [LB-DGCS-CIVIL#p1:L274-L277]\nSame sequence.\n\n## Paths [LB-DGCS-CIVIL#p1:L289-L290]\nN06A approve leads to N07 execute. N06B object leads to N08 letter. Mutually exclusive.\n\n## Marriage Alt [LB-DGCS-CIVIL#p1:L284-L284]\nBirth only. Deed replaceable by date notation in register or memo.\n\n## One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\nOver one year court judgment required. Under one year direct [LB-DGCS-CIVIL#p1:L66-L71].\n\n## Fees\nBirth 0 LBP 1 week [LB-DGCS-CIVIL#p1:L290-L290]. Correction 0 LBP null [LB-DGCS-CIVIL#p1:L277-L277].\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Z123Q569Wztq016gUFv8L8",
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
        "inputTokens": 1306,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55589,
    "cacheReadInputTokens": 55589,
    "cacheWriteInputTokenCount": 1306,
    "cacheWriteInputTokens": 1306,
    "inputTokens": 1,
    "outputTokens": 1153,
    "serverToolUsage": {},
    "totalTokens": 58049
  },
  "metrics": {
    "latencyMs": 7896
  }
}
```

## API call 27

[Full submitted request](api_calls/027.request.json) · [Native provider response](api_calls/027.response.json)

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

51 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 6,
            "request_id": "final-combined-v1",
            "texts": [
              {
                "content": "{\"birth\":{\"published_duration_weeks\":1,\"fee_lbp\":0,\"marriage_copy_alternative_available\":true,\"documents\":[\"court judgment certified copy\",\"birth certificate copy\",\"parents family civil register\",\"parents marriage deed copy or alternative date notation\"]},\"correction\":{\"fee_lbp\":0,\"published_duration\":null,\"documents\":[\"court judgment certified copy\",\"family register covering corrected entries\",\"ancestor registers if needed\",\"evidentiary documents relied on by judge\"]},\"nodes\":[{\"id\":\"N01\",\"actor\":\"court registry clerk\",\"action\":\"send certified judgment to civil registry\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02\",\"actor\":\"civil registry clerk\",\"action\":\"log and attach parents family statement\",\"requires\":[\"N01\"],\"status\":\"planned\"},{\"id\":\"N03\",\"actor\":\"civil registry clerk\",\"action\":\"refer to district chief\",\"requires\":[\"N02\"],\"status\":\"planned\"},{\"id\":\"N04\",\"actor\":\"district chief\",\"action\":\"log prepare memo refer to service chief\",\"requires\":[\"N03\"],\"status\":\"planned\"},{\"id\":\"N05\",\"actor\":\"service chief\",\"action\":\"log submit to director general with recommendation\",\"requires\":[\"N04\"],\"status\":\"planned\"},{\"id\":\"N06A\",\"actor\":\"director general\",\"action\":\"approve and return file sequentially for execution\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N06B\",\"actor\":\"director general\",\"action\":\"object and refer to nationality and litigation department\",\"requires\":[\"N05\"],\"status\":\"planned\"},{\"id\":\"N07\",\"actor\":\"civil registry clerk\",\"action\":\"execute birth registration\",\"requires\":[\"N06A\"],\"status\":\"planned\"},{\"id\":\"N08\",\"actor\":\"nationality and litigation department\",\"action\":\"draft objection letter and retain copy\",\"requires\":[\"N06B\"],\"status\":\"planned\"}],\"unknown_inputs\":{\"judgment\":null,\"birth_record\":null,\"parents_record\":null,\"approval_decision\":null}}",
                "name": "result.json"
              },
              {
                "content": "# Review Birth vs Correction\nSource LB-DGCS-CIVIL 2026-11-07\n\n## Docs Birth [LB-DGCS-CIVIL#p1:L279-L284]\n1 judgment 2 birth cert 3 parents register 4 marriage deed or date notation\n\n## Docs Correction [LB-DGCS-CIVIL#p1:L264-L269]\n1 judgment 2 full family register 3 ancestor registers if needed 4 evidentiary docs\n\n## Roles Birth [LB-DGCS-CIVIL#p1:L287-L290]\ncourt clerk civil clerk district chief service chief DG approve or object\n\n## Roles Correction [LB-DGCS-CIVIL#p1:L274-L277]\nSame sequence.\n\n## Paths [LB-DGCS-CIVIL#p1:L289-L290]\nN06A approve leads to N07 execute. N06B object leads to N08 letter. Mutually exclusive.\n\n## Marriage Alt [LB-DGCS-CIVIL#p1:L284-L284]\nBirth only. Deed replaceable by date notation in register or memo.\n\n## One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]\nOver one year court judgment required. Under one year direct [LB-DGCS-CIVIL#p1:L66-L71].\n\n## Fees\nBirth 0 LBP 1 week [LB-DGCS-CIVIL#p1:L290-L290]. Correction 0 LBP null [LB-DGCS-CIVIL#p1:L277-L277].\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Z123Q569Wztq016gUFv8L8",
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
          "toolUseId": "tooluse_Z123Q569Wztq016gUFv8L8",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 7,
                "directory": "bundle/revision-7",
                "files": [
                  {
                    "path": "bundle/revision-7/result.json",
                    "sha256": "23cb19b31f4b4c02935c29ed590525a6659982a811f6b8b0144f2917f68fe3bd",
                    "bytes": 1790
                  },
                  {
                    "path": "bundle/revision-7/review.md",
                    "sha256": "b392e61f101ef89190649c5723a046567b914b2d2e42f4d902a486add026c69b",
                    "bytes": 984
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
  "number": 27,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58208,
    "output_tokens": 2477,
    "total_tokens": 60685,
    "provider_total_tokens": 60685,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56895,
    "cache_write_input_tokens": 1312
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 27.093620217999614
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة الكاملة محفوظة في المراجعة 7. الآن أعرض الإجابة الكاملة بالعربية:\n\n---\n\n## خطة العمل المرجعية — تنفيذ قرار قضائي بقيد مولود في لبنان\n\n---\n\n### ✅ تأكيد الحفظ\n\n| الملف | المسار المحلي | المراجعة |\n|-------|--------------|---------|\n| `result.json` | `bundle/revision-7/result.json` | 7 |\n| `review.md` | `bundle/revision-7/review.md` | 7 |\n\n---\n\n## أولاً — مسار قيد المولود (تنفيذ قرار قضائي)\n\n### الوثائق المطلوبة [LB-DGCS-CIVIL#p1:L279-L284]\n\n| # | الوثيقة |\n|---|---------|\n| 1 | صورة طبق الأصل **صالحة للتنفيذ** عن القرار القضائي |\n| 2 | صورة طبق الأصل عن **وثيقة الولادة** التي قضى القرار بتنفيذها |\n| 3 | **بيان قيد عائلي** لوالدَي المطلوب قيده |\n| 4 | **صورة طبق الأصل عن وثيقة زواج الوالدين** — أو البديل (انظر §4) |\n\n### البديل المسموح به لإثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]\n\nيُسمح بالاستغناء عن نسخة وثيقة الزواج بأيٍّ من:\n- **أ)** تدوين تاريخ عقد الزواج داخل بيان القيد العائلي لوالدَي المولود، أو\n- **ب)** تدوينه على متن مطالعة قلم النفوس\n\n> هذا البديل **مقتصر على مسار قيد المولود**؛ لا يُذكر في مسار تصحيح القيود.\n\n### شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]\n\n- **المولود الذي تجاوز السنة** ولم يُسجَّل → **يجب استصدار قرار قضائي أولاً** قبل أي طلب تسجيل\n- **المولود دون السنة** → يُقدَّم طلب التسجيل المباشر مع وثيقة الولادة، في يوم إلى يومين، برسم 400 ألف ل.ل. خلال الشهر الأول ومليون ل.ل. بعده [LB-DGCS-CIVIL#p1:L66-L71]\n\n### الرسم والمدة [LB-DGCS-CIVIL#p1:L290-L290]\n\n| البند | القيمة |\n|-------|--------|\n| الرسم | **لا يتوجب أي رسم** (الطوابع تُستوفى في المحكمة) |\n| المدة | **أسبوع واحد** بعد موافقة المدير العام أو رئيس الدائرة |\n\n---\n\n## ثانياً — رسم اعتماد العقد (nodes)\n\n```\nN01: قلم المحكمة\n  يرسل صورة القرار القضائي\n  ↓\nN02: قلم النفوس\n  يسجّل في سجل الوارد + يضم بيان قيد الوالدين\n  ↓\nN03: قلم النفوس\n  يُحيل الملف إلى رئيس دائرة النفوس في المحافظة\n  ↓\nN04: رئيس دائرة النفوس\n  يسجّل + يُعدّ المطالعة + يُحيل لرئيس المصلحة\n  ↓\nN05: رئيس مصلحة النفوس\n  يسجّل + يرفع للمدير العام مع اقتراح (موافقة أو اعتراض)\n  ↓\n  ┌─────────────────────────────────┐\n  │                                 │\nN06A: المدير العام                N06B: المدير العام\n  يوافق                              يعترض\n  ↓                                  ↓\nN07: قلم النفوس                   N08: دائرة شؤون الجنسية\n  ينفذ القيد في السجل               والقضايا ← تُعدّ كتاب الاعتراض\n```\n\n**N06A و N06B مساران بديلان لا خطوتان واجبتان بالتتابع** [LB-DGCS-CIVIL#p1:L288-L290].\n\n---\n\n## ثالثاً — مقارنة قيد المولود بتصحيح القيود\n\n### الوثائق المطلوبة لتصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]\n\n| # | الوثيقة |\n|---|---------|\n| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |\n| 2 | بيان قيد عائلي يتضمن **كافة** القيود التي يشملها قرار التصحيح |\n| 3 | (عند اللزوم) بيان قيد عائلي أو إفادة بالقيود المرتبطة لأصول أفراد العائلة |\n| 4 | صورة طبق الأصل عن **المستندات الثبوتية** التي اعتمدها القاضي |\n\n### جدول المقارنة\n\n| البند | قيد المولود | تصحيح القيود |\n|-------|------------|--------------|\n| **القرار القضائي** | مطلوب (طبق أصل صالح للتنفيذ) | مطلوب (طبق أصل صالح للتنفيذ) |\n| **وثيقة الولادة** | مطلوبة [L282] | غير مطلوبة |\n| **بيان قيد الوالدين** | مطلوب [L283] | بيان قيد يشمل القيود المعنية [L267] |\n| **وثيقة الزواج** | مطلوبة أو بديلها [L284] | غير مذكورة |\n| **مستندات القاضي الثبوتية** | غير مذكورة | مطلوبة [L269] |\n| **الرسم** | لا رسوم [L290] | لا رسوم [L277] |\n| **المدة المنشورة** | أسبوع واحد [L290] | **غير مذكورة** (null) |\n| **التسلسل الإداري** | متطابق | متطابق |\n| **بديل إثبات الزواج** | ✅ متاح | ✗ غير مذكور |\n| **شرط السنة** | ✅ مذكور [L271] | ✗ غير مذكور |\n\n---\n\n## رابعاً — حدود ما تكفي له الأدلة (`unknown_inputs`)\n\n| المدخل | القيمة | السبب |\n|--------|--------|-------|\n| `judgment` | null | لا يوجد قرار قضائي بعينه |\n| `birth_record` | null | لا يوجد مولود بعينه |\n| `parents_record` | null | لا يوجد ملف والدَين بعينه |\n| `approval_decision` | null | قرار المدير العام غير معلوم مسبقاً |\n\n**محدودية إضافية مستخلصة من المصدر:**\n- لا تُحدَّد الصفحة النماذج الرسمية المستخدمة في مسار القيد القضائي\n- مدة تصحيح القيود غير مذكورة صراحةً في المصدر → `published_duration: null`\n- نوع المحكمة المختصة (مدنية / شرعية / روحية) غير محدد في النص\n- تاريخ نفاذ المعلومات غير معروف؛ الوثيقة مؤرَّخة بتاريخ التصفّح فحسب (2026-11-07)"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 1312,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56895,
    "cacheReadInputTokens": 56895,
    "cacheWriteInputTokenCount": 1312,
    "cacheWriteInputTokens": 1312,
    "inputTokens": 1,
    "outputTokens": 2477,
    "serverToolUsage": {},
    "totalTokens": 60685
  },
  "metrics": {
    "latencyMs": 26090
  }
}
````

### Model text, verbatim

الحزمة الكاملة محفوظة في المراجعة 7. الآن أعرض الإجابة الكاملة بالعربية:

---

## خطة العمل المرجعية — تنفيذ قرار قضائي بقيد مولود في لبنان

---

### ✅ تأكيد الحفظ

| الملف | المسار المحلي | المراجعة |
|-------|--------------|---------|
| `result.json` | `bundle/revision-7/result.json` | 7 |
| `review.md` | `bundle/revision-7/review.md` | 7 |

---

## أولاً — مسار قيد المولود (تنفيذ قرار قضائي)

### الوثائق المطلوبة [LB-DGCS-CIVIL#p1:L279-L284]

| # | الوثيقة |
|---|---------|
| 1 | صورة طبق الأصل **صالحة للتنفيذ** عن القرار القضائي |
| 2 | صورة طبق الأصل عن **وثيقة الولادة** التي قضى القرار بتنفيذها |
| 3 | **بيان قيد عائلي** لوالدَي المطلوب قيده |
| 4 | **صورة طبق الأصل عن وثيقة زواج الوالدين** — أو البديل (انظر §4) |

### البديل المسموح به لإثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]

يُسمح بالاستغناء عن نسخة وثيقة الزواج بأيٍّ من:
- **أ)** تدوين تاريخ عقد الزواج داخل بيان القيد العائلي لوالدَي المولود، أو
- **ب)** تدوينه على متن مطالعة قلم النفوس

> هذا البديل **مقتصر على مسار قيد المولود**؛ لا يُذكر في مسار تصحيح القيود.

### شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]

- **المولود الذي تجاوز السنة** ولم يُسجَّل → **يجب استصدار قرار قضائي أولاً** قبل أي طلب تسجيل
- **المولود دون السنة** → يُقدَّم طلب التسجيل المباشر مع وثيقة الولادة، في يوم إلى يومين، برسم 400 ألف ل.ل. خلال الشهر الأول ومليون ل.ل. بعده [LB-DGCS-CIVIL#p1:L66-L71]

### الرسم والمدة [LB-DGCS-CIVIL#p1:L290-L290]

| البند | القيمة |
|-------|--------|
| الرسم | **لا يتوجب أي رسم** (الطوابع تُستوفى في المحكمة) |
| المدة | **أسبوع واحد** بعد موافقة المدير العام أو رئيس الدائرة |

---

## ثانياً — رسم اعتماد العقد (nodes)

```
N01: قلم المحكمة
  يرسل صورة القرار القضائي
  ↓
N02: قلم النفوس
  يسجّل في سجل الوارد + يضم بيان قيد الوالدين
  ↓
N03: قلم النفوس
  يُحيل الملف إلى رئيس دائرة النفوس في المحافظة
  ↓
N04: رئيس دائرة النفوس
  يسجّل + يُعدّ المطالعة + يُحيل لرئيس المصلحة
  ↓
N05: رئيس مصلحة النفوس
  يسجّل + يرفع للمدير العام مع اقتراح (موافقة أو اعتراض)
  ↓
  ┌─────────────────────────────────┐
  │                                 │
N06A: المدير العام                N06B: المدير العام
  يوافق                              يعترض
  ↓                                  ↓
N07: قلم النفوس                   N08: دائرة شؤون الجنسية
  ينفذ القيد في السجل               والقضايا ← تُعدّ كتاب الاعتراض
```

**N06A و N06B مساران بديلان لا خطوتان واجبتان بالتتابع** [LB-DGCS-CIVIL#p1:L288-L290].

---

## ثالثاً — مقارنة قيد المولود بتصحيح القيود

### الوثائق المطلوبة لتصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]

| # | الوثيقة |
|---|---------|
| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |
| 2 | بيان قيد عائلي يتضمن **كافة** القيود التي يشملها قرار التصحيح |
| 3 | (عند اللزوم) بيان قيد عائلي أو إفادة بالقيود المرتبطة لأصول أفراد العائلة |
| 4 | صورة طبق الأصل عن **المستندات الثبوتية** التي اعتمدها القاضي |

### جدول المقارنة

| البند | قيد المولود | تصحيح القيود |
|-------|------------|--------------|
| **القرار القضائي** | مطلوب (طبق أصل صالح للتنفيذ) | مطلوب (طبق أصل صالح للتنفيذ) |
| **وثيقة الولادة** | مطلوبة [L282] | غير مطلوبة |
| **بيان قيد الوالدين** | مطلوب [L283] | بيان قيد يشمل القيود المعنية [L267] |
| **وثيقة الزواج** | مطلوبة أو بديلها [L284] | غير مذكورة |
| **مستندات القاضي الثبوتية** | غير مذكورة | مطلوبة [L269] |
| **الرسم** | لا رسوم [L290] | لا رسوم [L277] |
| **المدة المنشورة** | أسبوع واحد [L290] | **غير مذكورة** (null) |
| **التسلسل الإداري** | متطابق | متطابق |
| **بديل إثبات الزواج** | ✅ متاح | ✗ غير مذكور |
| **شرط السنة** | ✅ مذكور [L271] | ✗ غير مذكور |

---

## رابعاً — حدود ما تكفي له الأدلة (`unknown_inputs`)

| المدخل | القيمة | السبب |
|--------|--------|-------|
| `judgment` | null | لا يوجد قرار قضائي بعينه |
| `birth_record` | null | لا يوجد مولود بعينه |
| `parents_record` | null | لا يوجد ملف والدَين بعينه |
| `approval_decision` | null | قرار المدير العام غير معلوم مسبقاً |

**محدودية إضافية مستخلصة من المصدر:**
- لا تُحدَّد الصفحة النماذج الرسمية المستخدمة في مسار القيد القضائي
- مدة تصحيح القيود غير مذكورة صراحةً في المصدر → `published_duration: null`
- نوع المحكمة المختصة (مدنية / شرعية / روحية) غير محدد في النص
- تاريخ نفاذ المعلومات غير معروف؛ الوثيقة مؤرَّخة بتاريخ التصفّح فحسب (2026-11-07)
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 26,
    "agent_steps": 35,
    "user_turns": 0,
    "input_tokens": 1111332,
    "output_tokens": 27701,
    "total_tokens": 1139033,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 27,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1111332,
      "output_tokens": 27701,
      "total_tokens": 1139033
    },
    "bedrock_usage": {
      "uncached_input_tokens": 29,
      "cache_read_input_tokens": 1060661,
      "cache_write_input_tokens": 50642,
      "output_tokens": 27701
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 29,
      "cache_read_input_tokens": 1060661,
      "cache_write_input_tokens": 50642,
      "output_tokens": 27701
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 282 bytes; SHA-256 `08a6c88780b02040f91c4de5bd4aa9d017c38090fbf5b76ae26d0ab8e2f39798`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 10 bytes; SHA-256 `1da06016289bd76a5ada4f52fc805ae0c394612f17ec6d0f0c29b636473c8a9d`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 5 bytes; SHA-256 `2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 2073 bytes; SHA-256 `e0da0d7e3ef6c829ee5502c3cc081ce85bcf362e73a40f3d6d3f9ecce88a8ffe`.

- [bundle/revision-4/review.md](artifacts/bundle/revision-4/review.md) — 3136 bytes; SHA-256 `c5a0a7a94545ae5b2473dcd269616be38ed85316e1800de0b0a89412c798a26d`.

- [bundle/revision-5/result.json](artifacts/bundle/revision-5/result.json) — 1790 bytes; SHA-256 `23cb19b31f4b4c02935c29ed590525a6659982a811f6b8b0144f2917f68fe3bd`.

- [bundle/revision-6/review.md](artifacts/bundle/revision-6/review.md) — 2398 bytes; SHA-256 `ac28829f45bc7a214888e32b90b4448234f9a20e043b64ba6e2c9eb6b9aa7341`.

- [bundle/revision-7/result.json](artifacts/bundle/revision-7/result.json) — 1790 bytes; SHA-256 `23cb19b31f4b4c02935c29ed590525a6659982a811f6b8b0144f2917f68fe3bd`.

- [bundle/revision-7/review.md](artifacts/bundle/revision-7/review.md) — 984 bytes; SHA-256 `b392e61f101ef89190649c5723a046567b914b2d2e42f4d902a486add026c69b`.
