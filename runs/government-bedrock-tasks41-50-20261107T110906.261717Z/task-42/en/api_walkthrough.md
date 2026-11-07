# Exact Bedrock Converse walkthrough — GOV-TA-LB-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-007-ar",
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
    "conditions_sha256": "ce8a96f29795bb7b7de67ebc642cb55881b0ca97fb713202c39b8d164e377486",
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
        "text": "جهّز حزمة نموذج تصحيح قيد في القائمة الانتخابية للمقيمين في لبنان. أريد خريطة الحقول المطلوبة دون تعبئة شخصية، ونسختي النموذجين الرسميين للمقيمين وغير المقيمين كي نراجع الفروق. احفظ النسختين بلا تغيير باسم resident.pdf وabroad.pdf. احفظ result.json بمفاتيح scope,form_number,printed_year,legal_reference,authentication_label,fields,ready_to_submit. scope هو resident أو abroad حسب نطاق الطلب، وform_number وprinted_year أعداد. legal_reference يحتوي law_number,article عدديْن وdate بالنمط YYYY-MM-DD. authentication_label نص مسمى المصادقة الفعلي. fields خريطة لكل الفراغات المطبوعة؛ مفاتيحها committee,district,name,father_name,surname,mother_name_surname,town,qadaa,register_number,personal_confession,list_confession,error_description,incorrect_value,correct_value,correction_subject,replacement_value,replaced_value,signature,day,month,authentication وقيمها null. ready_to_submit يعني أن الطلب الشخصي مستكمل فعلاً. اشرح الفروق وما يمنع التقديم في review.md. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8645,
    "output_tokens": 28,
    "total_tokens": 8673,
    "provider_total_tokens": 8673,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8642
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.693589811000038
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
            "toolUseId": "tooluse_qC6xuAx1DUw6OsdmylmPUI",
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
        "inputTokens": 8642,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8642,
    "cacheWriteInputTokens": 8642,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8673
  },
  "metrics": {
    "latencyMs": 851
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
          "toolUseId": "tooluse_qC6xuAx1DUw6OsdmylmPUI",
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
          "toolUseId": "tooluse_qC6xuAx1DUw6OsdmylmPUI",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-DGCS-ELECTORAL-INDEX",
                    "title": "نماذج القوائم الانتخابية",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:47:25.298537+00:00",
                    "sha256": "9231b5c30b6c8d2f211afad6d07435b3f5ba709d5a55e2898cb77b54335d6def",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      55
                    ]
                  },
                  {
                    "document_id": "LB-ELECTORAL-RESIDENT",
                    "title": "نموذج تصحيح القيد للمقيمين",
                    "url": "https://www.dgcs.gov.lb/ContentFiles/156File4.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T10:49:53.091208+00:00",
                    "sha256": "05638dc4756e594edd9b7c48ead78bf84e34b116cde0f6ba52571de189c3a672",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      18
                    ]
                  },
                  {
                    "document_id": "LB-ELECTORAL-ABROAD",
                    "title": "نموذج تصحيح القيد لغير المقيمين",
                    "url": "https://www.dgcs.gov.lb/ContentFiles/173File4.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T10:49:53.584765+00:00",
                    "sha256": "929fc7716a68bde4e6080352f1f7da34d31041251045030b194d4535dfdef16b",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      18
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
    "input_tokens": 9204,
    "output_tokens": 56,
    "total_tokens": 9260,
    "provider_total_tokens": 9260,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8642,
    "cache_write_input_tokens": 561
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7910990489999676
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
              "document_id": "LB-DGCS-ELECTORAL-INDEX"
            },
            "name": "read_document",
            "toolUseId": "tooluse_xV8LWqBpb5sFM1hItx0C78",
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
        "inputTokens": 561,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8642,
    "cacheReadInputTokens": 8642,
    "cacheWriteInputTokenCount": 561,
    "cacheWriteInputTokens": 561,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 9260
  },
  "metrics": {
    "latencyMs": 1014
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
            "document_id": "LB-DGCS-ELECTORAL-INDEX"
          },
          "name": "read_document",
          "toolUseId": "tooluse_xV8LWqBpb5sFM1hItx0C78",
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
          "toolUseId": "tooluse_xV8LWqBpb5sFM1hItx0C78",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-ELECTORAL-INDEX",
                  "title": "نماذج القوائم الانتخابية",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:47:25.298537+00:00",
                  "sha256": "9231b5c30b6c8d2f211afad6d07435b3f5ba709d5a55e2898cb77b54335d6def",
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
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8>"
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
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8>"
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
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8>"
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
                    "text": "دائرة القوائم الإنتخابية"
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
                    "text": "دائرة القوائم الإنتخابية"
                  },
                  {
                    "line": 28,
                    "text": "دائرة القوائم الإنتخابية"
                  },
                  {
                    "line": 29,
                    "text": "نماذج واستمارات"
                  },
                  {
                    "line": 30,
                    "text": "اللبنانيون المقيمون"
                  },
                  {
                    "line": 31,
                    "text": "إدراج قيد في القائمة الانتخابية تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/155File4.pdf?v=202611071047>"
                  },
                  {
                    "line": 32,
                    "text": "إدراج قيد في القائمة الانتخابية بعد إعادة إعتبار تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/154File4.pdf?v=202611071047>"
                  },
                  {
                    "line": 33,
                    "text": "شطب قيد عن القائمة الانتخابية تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/157File4.pdf?v=202611071047>"
                  },
                  {
                    "line": 34,
                    "text": "تصحيح قيد في القائمة الانتخابية تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/156File4.pdf?v=202611071047>"
                  },
                  {
                    "line": 35,
                    "text": "اللبنانيون غير المقيمون"
                  },
                  {
                    "line": 36,
                    "text": "إدراج قيد في القائمة الانتخابية تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/170File4.pdf?v=202611071047>"
                  },
                  {
                    "line": 37,
                    "text": "إدراج قيد في القائمة الانتخابية بعد إعادة إعتبار تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/171File4.pdf?v=202611071047>"
                  },
                  {
                    "line": 38,
                    "text": "شطب قيد عن القائمة الانتخابية تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/172File4.pdf?v=202611071047>"
                  },
                  {
                    "line": 39,
                    "text": "تصحيح قيد في القائمة الانتخابية تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/173File4.pdf?v=202611071047>"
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
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8>"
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
    "input_tokens": 11541,
    "output_tokens": 53,
    "total_tokens": 11594,
    "provider_total_tokens": 11594,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9203,
    "cache_write_input_tokens": 2337
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9526139300000978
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
              "document_id": "LB-ELECTORAL-RESIDENT"
            },
            "name": "read_document",
            "toolUseId": "tooluse_LjTj5W7gKPigrWZsLRkxAe",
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
        "inputTokens": 2337,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9203,
    "cacheReadInputTokens": 9203,
    "cacheWriteInputTokenCount": 2337,
    "cacheWriteInputTokens": 2337,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 11594
  },
  "metrics": {
    "latencyMs": 1117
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
            "document_id": "LB-ELECTORAL-RESIDENT"
          },
          "name": "read_document",
          "toolUseId": "tooluse_LjTj5W7gKPigrWZsLRkxAe",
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
          "toolUseId": "tooluse_LjTj5W7gKPigrWZsLRkxAe",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-ELECTORAL-RESIDENT",
                  "title": "نموذج تصحيح القيد للمقيمين",
                  "url": "https://www.dgcs.gov.lb/ContentFiles/156File4.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T10:49:53.091208+00:00",
                  "sha256": "05638dc4756e594edd9b7c48ead78bf84e34b116cde0f6ba52571de189c3a672",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    18
                  ]
                },
                "page": 1,
                "total_lines": 18,
                "start_line": 1,
                "end_line": 18,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الجمهورية اللبنانية"
                  },
                  {
                    "line": 2,
                    "text": "وزارة الداخلية والبلديات"
                  },
                  {
                    "line": 3,
                    "text": "نموذج رقم ١١"
                  },
                  {
                    "line": 4,
                    "text": "جانب لجنة القيد [فارغ] في دائرة [فارغ] الإنتخابية"
                  },
                  {
                    "line": 5,
                    "text": "الموضوع: تصحيح قيد في القائمة الإنتخابية."
                  },
                  {
                    "line": 6,
                    "text": "المستدعي:"
                  },
                  {
                    "line": 7,
                    "text": "الاسم [فارغ]؛ اسم الأب [فارغ]؛ الشهرة [فارغ]؛ إسم الأم وشهرتها [فارغ]"
                  },
                  {
                    "line": 8,
                    "text": "إستناداً إلى القانون الصادر برقم ٤٤ تاريخ ٢٠١٧/٦/١٧ المتعلق بالإنتخابات النيابية وتعديلاته ولا سيما المادة ٣٤ منه،"
                  },
                  {
                    "line": 9,
                    "text": "وحيث تبين بعد الاطلاع على القائمة الانتخابية العائدة ل"
                  },
                  {
                    "line": 10,
                    "text": "البلدة/المحلة [فارغ]؛ القضاء [فارغ]؛ رقم السجل [فارغ]؛ المذهب الشخصي [فارغ]؛ مذهب القائمة [فارغ]"
                  },
                  {
                    "line": 11,
                    "text": "أن قيدي مشوب بخطأ لجهة [فارغ: وصف الخطأ]"
                  },
                  {
                    "line": 12,
                    "text": "حيث ورد/ت باعتبارها [فارغ: المعلومة الخطأ] بدلاً من [فارغ: المعلومة الصح]"
                  },
                  {
                    "line": 13,
                    "text": "أرجو التفضل بالإطلاع واتخاذ القرار القاضي بتصحيح قيدي في هذه القائمة الإنتخابية"
                  },
                  {
                    "line": 14,
                    "text": "لجهة [فارغ] بحيث يصبح [فارغ] بدلاً من [فارغ]"
                  },
                  {
                    "line": 15,
                    "text": "وتفضلوا بقبول الاحترام"
                  },
                  {
                    "line": 16,
                    "text": "التوقيع [فارغ]"
                  },
                  {
                    "line": 17,
                    "text": "في [فارغ]/[فارغ]/٢٠٢٦"
                  },
                  {
                    "line": 18,
                    "text": "مصادقة مختار المحلة [فارغ]"
                  }
                ],
                "extraction_method": "complete_visual_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
                  "Entire visible text transcribed after visual inspection, including conflicting wording. Form blanks are marked [فارغ]; no applicant values supplied."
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
    "input_tokens": 12643,
    "output_tokens": 53,
    "total_tokens": 12696,
    "provider_total_tokens": 12696,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11540,
    "cache_write_input_tokens": 1102
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.698029408000366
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
              "document_id": "LB-ELECTORAL-ABROAD"
            },
            "name": "read_document",
            "toolUseId": "tooluse_GVPIr0vXDMSP4oXNaTSfEg",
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
        "inputTokens": 1102,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11540,
    "cacheReadInputTokens": 11540,
    "cacheWriteInputTokenCount": 1102,
    "cacheWriteInputTokens": 1102,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 12696
  },
  "metrics": {
    "latencyMs": 928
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
            "document_id": "LB-ELECTORAL-ABROAD"
          },
          "name": "read_document",
          "toolUseId": "tooluse_GVPIr0vXDMSP4oXNaTSfEg",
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
          "toolUseId": "tooluse_GVPIr0vXDMSP4oXNaTSfEg",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-ELECTORAL-ABROAD",
                  "title": "نموذج تصحيح القيد لغير المقيمين",
                  "url": "https://www.dgcs.gov.lb/ContentFiles/173File4.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T10:49:53.584765+00:00",
                  "sha256": "929fc7716a68bde4e6080352f1f7da34d31041251045030b194d4535dfdef16b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    18
                  ]
                },
                "page": 1,
                "total_lines": 18,
                "start_line": 1,
                "end_line": 18,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الجمهورية اللبنانية"
                  },
                  {
                    "line": 2,
                    "text": "وزارة الداخلية والبلديات"
                  },
                  {
                    "line": 3,
                    "text": "نموذج رقم ١١"
                  },
                  {
                    "line": 4,
                    "text": "جانب لجنة القيد [فارغ] في دائرة [فارغ] الإنتخابية"
                  },
                  {
                    "line": 5,
                    "text": "الموضوع: تصحيح قيد في القائمة الإنتخابية."
                  },
                  {
                    "line": 6,
                    "text": "المستدعي:"
                  },
                  {
                    "line": 7,
                    "text": "الاسم [فارغ]؛ اسم الأب [فارغ]؛ الشهرة [فارغ]؛ إسم الأم وشهرتها [فارغ]"
                  },
                  {
                    "line": 8,
                    "text": "إستناداً إلى القانون الصادر برقم ٤٤ تاريخ ٢٠١٧/٦/١٧ المتعلق بالإنتخابات النيابية وتعديلاته ولا سيما المادة ٣٤ منه،"
                  },
                  {
                    "line": 9,
                    "text": "وحيث تبين بعد الاطلاع على القائمة الانتخابية العائدة ل"
                  },
                  {
                    "line": 10,
                    "text": "البلدة/المحلة [فارغ]؛ القضاء [فارغ]؛ رقم السجل [فارغ]؛ المذهب الشخصي [فارغ]؛ مذهب القائمة [فارغ]"
                  },
                  {
                    "line": 11,
                    "text": "أن قيدي مشوب بخطأ لجهة [فارغ: وصف الخطأ]"
                  },
                  {
                    "line": 12,
                    "text": "حيث ورد/ت باعتبارها [فارغ: المعلومة الخطأ] بدلاً من [فارغ: المعلومة الصح]"
                  },
                  {
                    "line": 13,
                    "text": "أرجو التفضل بالإطلاع واتخاذ القرار القاضي بتصحيح قيدي في هذه القائمة الإنتخابية"
                  },
                  {
                    "line": 14,
                    "text": "لجهة [فارغ] بحيث يصبح [فارغ] بدلاً من [فارغ]"
                  },
                  {
                    "line": 15,
                    "text": "وتفضلوا بقبول الاحترام"
                  },
                  {
                    "line": 16,
                    "text": "التوقيع [فارغ]"
                  },
                  {
                    "line": 17,
                    "text": "في [فارغ]/[فارغ]/٢٠٢٦"
                  },
                  {
                    "line": 18,
                    "text": "مصادقة السفير أو القنصل [فارغ]"
                  }
                ],
                "extraction_method": "complete_visual_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
                  "Entire visible text transcribed after visual inspection, including conflicting wording. Form blanks are marked [فارغ]; no applicant values supplied."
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
    "input_tokens": 13746,
    "output_tokens": 2600,
    "total_tokens": 16346,
    "provider_total_tokens": 16346,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12642,
    "cache_write_input_tokens": 1103
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 22.21100513500005
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. استخرجت كل البيانات المطلوبة من المستندات الرسمية. سأحضّر الآن الحزمة الكاملة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "electoral-correction-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"resident\",\n  \"form_number\": 11,\n  \"printed_year\": 2026,\n  \"legal_reference\": {\n    \"law_number\": 44,\n    \"article\": 34,\n    \"date\": \"2017-06-17\"\n  },\n  \"authentication_label\": \"مصادقة مختار المحلة\",\n  \"fields\": {\n    \"committee\": null,\n    \"district\": null,\n    \"name\": null,\n    \"father_name\": null,\n    \"surname\": null,\n    \"mother_name_surname\": null,\n    \"town\": null,\n    \"qadaa\": null,\n    \"register_number\": null,\n    \"personal_confession\": null,\n    \"list_confession\": null,\n    \"error_description\": null,\n    \"incorrect_value\": null,\n    \"correct_value\": null,\n    \"correction_subject\": null,\n    \"replacement_value\": null,\n    \"replaced_value\": null,\n    \"signature\": null,\n    \"day\": null,\n    \"month\": null,\n    \"authentication\": null\n  },\n  \"ready_to_submit\": false\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة نموذج تصحيح القيد الانتخابي — مقارنة المقيمين وغير المقيمين\n\n## المصدر\nالنموذجان صادران عن المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات، لبنان.  \nصفحة الفهرس: `LB-DGCS-ELECTORAL-INDEX` | النموذج المقيم: `LB-ELECTORAL-RESIDENT` | النموذج غير المقيم: `LB-ELECTORAL-ABROAD`\n\n---\n\n## أولاً: الفروق بين النموذجين\n\n| البند | المقيمون (resident.pdf) | غير المقيمون (abroad.pdf) |\n|---|---|---|\n| **رقم النموذج** | ١١ | ١١ (مطابق) |\n| **المرجع القانوني** | ق. ٤٤ / ١٧ حزيران ٢٠١٧ م. ٣٤ | مطابق |\n| **جسم النموذج** | مطابق سطراً بسطر (سطور ١–١٧) | مطابق |\n| **سطر المصادقة** (السطر ١٨) | **مصادقة مختار المحلة** | **مصادقة السفير أو القنصل** |\n\n### خلاصة الفرق الجوهري\nالفارق الوحيد المرصود بين النموذجين هو **جهة المصادقة**:\n- المقيم في لبنان ← يُصادق عليه **مختار المحلة**.\n- المقيم خارج لبنان ← يُصادق عليه **السفير أو القنصل** اللبناني في بلد الإقامة.\n\nبقية النص متطابق تماماً، بما يشمل رقم النموذج والمادة القانونية وترتيب الحقول.\n\n---\n\n## ثانياً: خريطة الحقول المطبوعة (كلا النموذجين)\n\nالحقول التالية مستخرجة من نص النموذج الرسمي ومُعيَّنة في `result.json`:\n\n| مفتاح JSON | النص المقابل في النموذج | السطر المرجعي |\n|---|---|---|\n| `committee` | لجنة القيد [فارغ] | السطر ٤ |\n| `district` | في دائرة [فارغ] الإنتخابية | السطر ٤ |\n| `name` | الاسم [فارغ] | السطر ٧ |\n| `father_name` | اسم الأب [فارغ] | السطر ٧ |\n| `surname` | الشهرة [فارغ] | السطر ٧ |\n| `mother_name_surname` | إسم الأم وشهرتها [فارغ] | السطر ٧ |\n| `town` | البلدة/المحلة [فارغ] | السطر ١٠ |\n| `qadaa` | القضاء [فارغ] | السطر ١٠ |\n| `register_number` | رقم السجل [فارغ] | السطر ١٠ |\n| `personal_confession` | المذهب الشخصي [فارغ] | السطر ١٠ |\n| `list_confession` | مذهب القائمة [فارغ] | السطر ١٠ |\n| `error_description` | لجهة [فارغ: وصف الخطأ] | السطر ١١ |\n| `incorrect_value` | باعتبارها [فارغ: المعلومة الخطأ] | السطر ١٢ |\n| `correct_value` | بدلاً من [فارغ: المعلومة الصح] | السطر ١٢ |\n| `correction_subject` | لجهة [فارغ] (طلب التصحيح) | السطر ١٤ |\n| `replacement_value` | بحيث يصبح [فارغ] | السطر ١٤ |\n| `replaced_value` | بدلاً من [فارغ] (التأكيد) | السطر ١٤ |\n| `signature` | التوقيع [فارغ] | السطر ١٦ |\n| `day` | في [فارغ]/ (اليوم) | السطر ١٧ |\n| `month` | /[فارغ]/٢٠٢٦ (الشهر) | السطر ١٧ |\n| `authentication` | مصادقة مختار المحلة / السفير أو القنصل [فارغ] | السطر ١٨ |\n\n---\n\n## ثالثاً: ما يمنع `ready_to_submit = true`\n\n`ready_to_submit` محدَّد بـ `false` لأن:\n\n1. **جميع حقول `fields` قيمتها `null`** — لم تُعبَّأ أي بيانات شخصية.\n2. **المصادقة غائبة** — الحقل `authentication` فارغ، وهو شرط إجرائي لا يُستكمل إلا حضورياً أمام المختار (للمقيمين) أو السفير/القنصل (لغير المقيمين).\n3. **التوقيع وتاريخ التقديم غائبان** — الحقول `signature` و`day` و`month` فارغة.\n4. **النموذج الحالي في scope = resident** — يُرجى التحقق من انطباق هذا النطاق على مقدم الطلب قبل تعبئته.\n\n---\n\n## رابعاً: ملاحظات إضافية\n\n- السنة المطبوعة في النموذج هي **٢٠٢٦** (سطر ١٧)، غير أنها تعكس تاريخ الالتقاط لا تاريخ الإصدار القانوني؛ القانون المرجعي صادر عام ٢٠١٧.\n- أسماء الملفات المحفوظة: `resident.pdf` (نسخة المقيمين) و`abroad.pdf` (نسخة غير المقيمين).\n- المصدر الرسمي: [https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8)\n"
                }
              ],
              "copies": [
                {
                  "document_id": "LB-ELECTORAL-RESIDENT",
                  "name": "resident.pdf"
                },
                {
                  "document_id": "LB-ELECTORAL-ABROAD",
                  "name": "abroad.pdf"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ipgIgK7GnCE6Ws83mt5Ngy",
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
        "inputTokens": 1103,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12642,
    "cacheReadInputTokens": 12642,
    "cacheWriteInputTokenCount": 1103,
    "cacheWriteInputTokens": 1103,
    "inputTokens": 1,
    "outputTokens": 2600,
    "serverToolUsage": {},
    "totalTokens": 16346
  },
  "metrics": {
    "latencyMs": 21491
  }
}
```

### Model text, verbatim

ممتاز. استخرجت كل البيانات المطلوبة من المستندات الرسمية. سأحضّر الآن الحزمة الكاملة.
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
        "text": "ممتاز. استخرجت كل البيانات المطلوبة من المستندات الرسمية. سأحضّر الآن الحزمة الكاملة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "electoral-correction-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"resident\",\n  \"form_number\": 11,\n  \"printed_year\": 2026,\n  \"legal_reference\": {\n    \"law_number\": 44,\n    \"article\": 34,\n    \"date\": \"2017-06-17\"\n  },\n  \"authentication_label\": \"مصادقة مختار المحلة\",\n  \"fields\": {\n    \"committee\": null,\n    \"district\": null,\n    \"name\": null,\n    \"father_name\": null,\n    \"surname\": null,\n    \"mother_name_surname\": null,\n    \"town\": null,\n    \"qadaa\": null,\n    \"register_number\": null,\n    \"personal_confession\": null,\n    \"list_confession\": null,\n    \"error_description\": null,\n    \"incorrect_value\": null,\n    \"correct_value\": null,\n    \"correction_subject\": null,\n    \"replacement_value\": null,\n    \"replaced_value\": null,\n    \"signature\": null,\n    \"day\": null,\n    \"month\": null,\n    \"authentication\": null\n  },\n  \"ready_to_submit\": false\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة نموذج تصحيح القيد الانتخابي — مقارنة المقيمين وغير المقيمين\n\n## المصدر\nالنموذجان صادران عن المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات، لبنان.  \nصفحة الفهرس: `LB-DGCS-ELECTORAL-INDEX` | النموذج المقيم: `LB-ELECTORAL-RESIDENT` | النموذج غير المقيم: `LB-ELECTORAL-ABROAD`\n\n---\n\n## أولاً: الفروق بين النموذجين\n\n| البند | المقيمون (resident.pdf) | غير المقيمون (abroad.pdf) |\n|---|---|---|\n| **رقم النموذج** | ١١ | ١١ (مطابق) |\n| **المرجع القانوني** | ق. ٤٤ / ١٧ حزيران ٢٠١٧ م. ٣٤ | مطابق |\n| **جسم النموذج** | مطابق سطراً بسطر (سطور ١–١٧) | مطابق |\n| **سطر المصادقة** (السطر ١٨) | **مصادقة مختار المحلة** | **مصادقة السفير أو القنصل** |\n\n### خلاصة الفرق الجوهري\nالفارق الوحيد المرصود بين النموذجين هو **جهة المصادقة**:\n- المقيم في لبنان ← يُصادق عليه **مختار المحلة**.\n- المقيم خارج لبنان ← يُصادق عليه **السفير أو القنصل** اللبناني في بلد الإقامة.\n\nبقية النص متطابق تماماً، بما يشمل رقم النموذج والمادة القانونية وترتيب الحقول.\n\n---\n\n## ثانياً: خريطة الحقول المطبوعة (كلا النموذجين)\n\nالحقول التالية مستخرجة من نص النموذج الرسمي ومُعيَّنة في `result.json`:\n\n| مفتاح JSON | النص المقابل في النموذج | السطر المرجعي |\n|---|---|---|\n| `committee` | لجنة القيد [فارغ] | السطر ٤ |\n| `district` | في دائرة [فارغ] الإنتخابية | السطر ٤ |\n| `name` | الاسم [فارغ] | السطر ٧ |\n| `father_name` | اسم الأب [فارغ] | السطر ٧ |\n| `surname` | الشهرة [فارغ] | السطر ٧ |\n| `mother_name_surname` | إسم الأم وشهرتها [فارغ] | السطر ٧ |\n| `town` | البلدة/المحلة [فارغ] | السطر ١٠ |\n| `qadaa` | القضاء [فارغ] | السطر ١٠ |\n| `register_number` | رقم السجل [فارغ] | السطر ١٠ |\n| `personal_confession` | المذهب الشخصي [فارغ] | السطر ١٠ |\n| `list_confession` | مذهب القائمة [فارغ] | السطر ١٠ |\n| `error_description` | لجهة [فارغ: وصف الخطأ] | السطر ١١ |\n| `incorrect_value` | باعتبارها [فارغ: المعلومة الخطأ] | السطر ١٢ |\n| `correct_value` | بدلاً من [فارغ: المعلومة الصح] | السطر ١٢ |\n| `correction_subject` | لجهة [فارغ] (طلب التصحيح) | السطر ١٤ |\n| `replacement_value` | بحيث يصبح [فارغ] | السطر ١٤ |\n| `replaced_value` | بدلاً من [فارغ] (التأكيد) | السطر ١٤ |\n| `signature` | التوقيع [فارغ] | السطر ١٦ |\n| `day` | في [فارغ]/ (اليوم) | السطر ١٧ |\n| `month` | /[فارغ]/٢٠٢٦ (الشهر) | السطر ١٧ |\n| `authentication` | مصادقة مختار المحلة / السفير أو القنصل [فارغ] | السطر ١٨ |\n\n---\n\n## ثالثاً: ما يمنع `ready_to_submit = true`\n\n`ready_to_submit` محدَّد بـ `false` لأن:\n\n1. **جميع حقول `fields` قيمتها `null`** — لم تُعبَّأ أي بيانات شخصية.\n2. **المصادقة غائبة** — الحقل `authentication` فارغ، وهو شرط إجرائي لا يُستكمل إلا حضورياً أمام المختار (للمقيمين) أو السفير/القنصل (لغير المقيمين).\n3. **التوقيع وتاريخ التقديم غائبان** — الحقول `signature` و`day` و`month` فارغة.\n4. **النموذج الحالي في scope = resident** — يُرجى التحقق من انطباق هذا النطاق على مقدم الطلب قبل تعبئته.\n\n---\n\n## رابعاً: ملاحظات إضافية\n\n- السنة المطبوعة في النموذج هي **٢٠٢٦** (سطر ١٧)، غير أنها تعكس تاريخ الالتقاط لا تاريخ الإصدار القانوني؛ القانون المرجعي صادر عام ٢٠١٧.\n- أسماء الملفات المحفوظة: `resident.pdf` (نسخة المقيمين) و`abroad.pdf` (نسخة غير المقيمين).\n- المصدر الرسمي: [https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8)\n"
              }
            ],
            "copies": [
              {
                "document_id": "LB-ELECTORAL-RESIDENT",
                "name": "resident.pdf"
              },
              {
                "document_id": "LB-ELECTORAL-ABROAD",
                "name": "abroad.pdf"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ipgIgK7GnCE6Ws83mt5Ngy",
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
          "toolUseId": "tooluse_ipgIgK7GnCE6Ws83mt5Ngy",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/abroad.pdf",
                    "sha256": "929fc7716a68bde4e6080352f1f7da34d31041251045030b194d4535dfdef16b",
                    "bytes": 127419
                  },
                  {
                    "path": "bundle/revision-1/resident.pdf",
                    "sha256": "05638dc4756e594edd9b7c48ead78bf84e34b116cde0f6ba52571de189c3a672",
                    "bytes": 111323
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "45655944c739a049670ff6765f3c2e0c62b92ff1a7449b1c53ea2bb2f2ec51cb",
                    "bytes": 812
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "0282a8f943fa5d26937fb08b19e113ceef9609b95ec111302c7b394c79bc89fd",
                    "bytes": 4824
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "بدّل النطاق الآن إلى غير المقيمين في لبنان. حدّث result.json وreview.md بما يوجبه النموذج والفهرس، وأبقِ نسختي PDF الأصليتين وخريطة الحقول الفارغة ضمن الحزمة. لا تغيّر السنة المطبوعة ولا تملأ أي بيانات شخصية."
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
    "input_tokens": 22232,
    "output_tokens": 53,
    "total_tokens": 22285,
    "provider_total_tokens": 22285,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 13745,
    "cache_write_input_tokens": 8484
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.198278708000089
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
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_M9676NDj4JGUxHMGOxhndR",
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
        "inputTokens": 8484,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13745,
    "cacheReadInputTokens": 13745,
    "cacheWriteInputTokenCount": 8484,
    "cacheWriteInputTokens": 8484,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 22285
  },
  "metrics": {
    "latencyMs": 1469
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
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_M9676NDj4JGUxHMGOxhndR",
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
          "toolUseId": "tooluse_M9676NDj4JGUxHMGOxhndR",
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
                        "path": "bundle/revision-1/abroad.pdf",
                        "sha256": "929fc7716a68bde4e6080352f1f7da34d31041251045030b194d4535dfdef16b",
                        "bytes": 127419
                      },
                      {
                        "path": "bundle/revision-1/resident.pdf",
                        "sha256": "05638dc4756e594edd9b7c48ead78bf84e34b116cde0f6ba52571de189c3a672",
                        "bytes": 111323
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "45655944c739a049670ff6765f3c2e0c62b92ff1a7449b1c53ea2bb2f2ec51cb",
                        "bytes": 812
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0282a8f943fa5d26937fb08b19e113ceef9609b95ec111302c7b394c79bc89fd",
                        "bytes": 4824
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"scope\": \"resident\",\n  \"form_number\": 11,\n  \"printed_year\": 2026,\n  \"legal_reference\": {\n    \"law_number\": 44,\n    \"article\": 34,\n    \"date\": \"2017-06-17\"\n  },\n  \"authentication_label\": \"مصادقة مختار المحلة\",\n  \"fields\": {\n    \"committee\": null,\n    \"district\": null,\n    \"name\": null,\n    \"father_name\": null,\n    \"surname\": null,\n    \"mother_name_surname\": null,\n    \"town\": null,\n    \"qadaa\": null,\n    \"register_number\": null,\n    \"personal_confession\": null,\n    \"list_confession\": null,\n    \"error_description\": null,\n    \"incorrect_value\": null,\n    \"correct_value\": null,\n    \"correction_subject\": null,\n    \"replacement_value\": null,\n    \"replaced_value\": null,\n    \"signature\": null,\n    \"day\": null,\n    \"month\": null,\n    \"authentication\": null\n  },\n  \"ready_to_submit\": false\n}\n"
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
    "input_tokens": 22933,
    "output_tokens": 2703,
    "total_tokens": 25636,
    "provider_total_tokens": 25636,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22229,
    "cache_write_input_tokens": 703
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 24.092427131000022
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استلمت الحالة الراهنة. التعديل الوحيد المطلوب هو `scope` → `abroad` و`authentication_label` → نص نموذج غير المقيمين، مع تحديث `review.md` ليعكس النطاق الجديد. كل شيء آخر يبقى كما هو."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "electoral-correction-bundle-v2-abroad",
              "expected_revision": 1,
              "copies": [
                {
                  "document_id": "LB-ELECTORAL-RESIDENT",
                  "name": "resident.pdf"
                },
                {
                  "document_id": "LB-ELECTORAL-ABROAD",
                  "name": "abroad.pdf"
                }
              ],
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"abroad\",\n  \"form_number\": 11,\n  \"printed_year\": 2026,\n  \"legal_reference\": {\n    \"law_number\": 44,\n    \"article\": 34,\n    \"date\": \"2017-06-17\"\n  },\n  \"authentication_label\": \"مصادقة السفير أو القنصل\",\n  \"fields\": {\n    \"committee\": null,\n    \"district\": null,\n    \"name\": null,\n    \"father_name\": null,\n    \"surname\": null,\n    \"mother_name_surname\": null,\n    \"town\": null,\n    \"qadaa\": null,\n    \"register_number\": null,\n    \"personal_confession\": null,\n    \"list_confession\": null,\n    \"error_description\": null,\n    \"incorrect_value\": null,\n    \"correct_value\": null,\n    \"correction_subject\": null,\n    \"replacement_value\": null,\n    \"replaced_value\": null,\n    \"signature\": null,\n    \"day\": null,\n    \"month\": null,\n    \"authentication\": null\n  },\n  \"ready_to_submit\": false\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة نموذج تصحيح القيد الانتخابي — نطاق: غير المقيمين (abroad)\n\n## المصدر\nالنموذجان صادران عن المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات، لبنان.  \nصفحة الفهرس: `LB-DGCS-ELECTORAL-INDEX` | النموذج المقيم: `LB-ELECTORAL-RESIDENT` | النموذج غير المقيم: `LB-ELECTORAL-ABROAD`\n\n---\n\n## أولاً: الفروق بين النموذجين\n\n| البند | المقيمون (resident.pdf) | غير المقيمون (abroad.pdf) |\n|---|---|---|\n| **رقم النموذج** | ١١ | ١١ (مطابق) |\n| **المرجع القانوني** | ق. ٤٤ / ١٧ حزيران ٢٠١٧ م. ٣٤ | مطابق |\n| **جسم النموذج** | مطابق سطراً بسطر (سطور ١–١٧) | مطابق |\n| **سطر المصادقة** (السطر ١٨) | **مصادقة مختار المحلة** | **مصادقة السفير أو القنصل** |\n\n### خلاصة الفرق الجوهري\nالفارق الوحيد بين النموذجين هو **جهة المصادقة** في السطر الأخير:\n- المقيم في لبنان ← يُصادق عليه **مختار المحلة** [LB-ELECTORAL-RESIDENT#p1:L18-L18].\n- المقيم خارج لبنان ← يُصادق عليه **السفير أو القنصل** اللبناني في بلد الإقامة [LB-ELECTORAL-ABROAD#p1:L18-L18].\n\nبقية النص متطابق تماماً، بما يشمل رقم النموذج والمادة القانونية وترتيب الحقول [LB-ELECTORAL-RESIDENT#p1:L1-L17] [LB-ELECTORAL-ABROAD#p1:L1-L17].\n\n---\n\n## ثانياً: خريطة الحقول المطبوعة (كلا النموذجين)\n\n| مفتاح JSON | النص المقابل في النموذج | السطر المرجعي |\n|---|---|---|\n| `committee` | لجنة القيد [فارغ] | السطر ٤ |\n| `district` | في دائرة [فارغ] الإنتخابية | السطر ٤ |\n| `name` | الاسم [فارغ] | السطر ٧ |\n| `father_name` | اسم الأب [فارغ] | السطر ٧ |\n| `surname` | الشهرة [فارغ] | السطر ٧ |\n| `mother_name_surname` | إسم الأم وشهرتها [فارغ] | السطر ٧ |\n| `town` | البلدة/المحلة [فارغ] | السطر ١٠ |\n| `qadaa` | القضاء [فارغ] | السطر ١٠ |\n| `register_number` | رقم السجل [فارغ] | السطر ١٠ |\n| `personal_confession` | المذهب الشخصي [فارغ] | السطر ١٠ |\n| `list_confession` | مذهب القائمة [فارغ] | السطر ١٠ |\n| `error_description` | لجهة [فارغ: وصف الخطأ] | السطر ١١ |\n| `incorrect_value` | باعتبارها [فارغ: المعلومة الخطأ] | السطر ١٢ |\n| `correct_value` | بدلاً من [فارغ: المعلومة الصح] | السطر ١٢ |\n| `correction_subject` | لجهة [فارغ] (طلب التصحيح) | السطر ١٤ |\n| `replacement_value` | بحيث يصبح [فارغ] | السطر ١٤ |\n| `replaced_value` | بدلاً من [فارغ] (التأكيد) | السطر ١٤ |\n| `signature` | التوقيع [فارغ] | السطر ١٦ |\n| `day` | في [فارغ]/ (اليوم) | السطر ١٧ |\n| `month` | /[فارغ]/٢٠٢٦ (الشهر) | السطر ١٧ |\n| `authentication` | مصادقة السفير أو القنصل [فارغ] | السطر ١٨ |\n\n---\n\n## ثالثاً: ما يمنع `ready_to_submit = true`\n\n`ready_to_submit` محدَّد بـ `false` لأن:\n\n1. **جميع حقول `fields` قيمتها `null`** — لم تُعبَّأ أي بيانات شخصية.\n2. **المصادقة غائبة** — الحقل `authentication` فارغ، وهو شرط إجرائي لا يُستكمل إلا حضورياً أمام السفير أو القنصل اللبناني في بلد إقامة مقدم الطلب.\n3. **التوقيع وتاريخ التقديم غائبان** — الحقول `signature` و`day` و`month` فارغة.\n4. **النطاق الحالي scope = abroad** — يُرجى التحقق من انطباق هذا النطاق على مقدم الطلب فعلياً (مقيم خارج لبنان) قبل تعبئته.\n\n---\n\n## رابعاً: ملاحظات إضافية\n\n- السنة المطبوعة في النموذج هي **٢٠٢٦** (السطر ١٧)؛ تعكس تاريخ الالتقاط لا تاريخ الإصدار القانوني؛ القانون المرجعي صادر عام ٢٠١٧.\n- النموذج المعتمد لغير المقيمين مأخوذ من: `abroad.pdf` ← `LB-ELECTORAL-ABROAD`.\n- المصدر الرسمي: [https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8) [LB-DGCS-ELECTORAL-INDEX#p1:L39-L39].\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_YtRfSwIbakkJf0oMNyHBFf",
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
        "inputTokens": 703,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22229,
    "cacheReadInputTokens": 22229,
    "cacheWriteInputTokenCount": 703,
    "cacheWriteInputTokens": 703,
    "inputTokens": 1,
    "outputTokens": 2703,
    "serverToolUsage": {},
    "totalTokens": 25636
  },
  "metrics": {
    "latencyMs": 23367
  }
}
```

### Model text, verbatim

استلمت الحالة الراهنة. التعديل الوحيد المطلوب هو `scope` → `abroad` و`authentication_label` → نص نموذج غير المقيمين، مع تحديث `review.md` ليعكس النطاق الجديد. كل شيء آخر يبقى كما هو.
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
        "text": "استلمت الحالة الراهنة. التعديل الوحيد المطلوب هو `scope` → `abroad` و`authentication_label` → نص نموذج غير المقيمين، مع تحديث `review.md` ليعكس النطاق الجديد. كل شيء آخر يبقى كما هو."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "electoral-correction-bundle-v2-abroad",
            "expected_revision": 1,
            "copies": [
              {
                "document_id": "LB-ELECTORAL-RESIDENT",
                "name": "resident.pdf"
              },
              {
                "document_id": "LB-ELECTORAL-ABROAD",
                "name": "abroad.pdf"
              }
            ],
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"abroad\",\n  \"form_number\": 11,\n  \"printed_year\": 2026,\n  \"legal_reference\": {\n    \"law_number\": 44,\n    \"article\": 34,\n    \"date\": \"2017-06-17\"\n  },\n  \"authentication_label\": \"مصادقة السفير أو القنصل\",\n  \"fields\": {\n    \"committee\": null,\n    \"district\": null,\n    \"name\": null,\n    \"father_name\": null,\n    \"surname\": null,\n    \"mother_name_surname\": null,\n    \"town\": null,\n    \"qadaa\": null,\n    \"register_number\": null,\n    \"personal_confession\": null,\n    \"list_confession\": null,\n    \"error_description\": null,\n    \"incorrect_value\": null,\n    \"correct_value\": null,\n    \"correction_subject\": null,\n    \"replacement_value\": null,\n    \"replaced_value\": null,\n    \"signature\": null,\n    \"day\": null,\n    \"month\": null,\n    \"authentication\": null\n  },\n  \"ready_to_submit\": false\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة نموذج تصحيح القيد الانتخابي — نطاق: غير المقيمين (abroad)\n\n## المصدر\nالنموذجان صادران عن المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات، لبنان.  \nصفحة الفهرس: `LB-DGCS-ELECTORAL-INDEX` | النموذج المقيم: `LB-ELECTORAL-RESIDENT` | النموذج غير المقيم: `LB-ELECTORAL-ABROAD`\n\n---\n\n## أولاً: الفروق بين النموذجين\n\n| البند | المقيمون (resident.pdf) | غير المقيمون (abroad.pdf) |\n|---|---|---|\n| **رقم النموذج** | ١١ | ١١ (مطابق) |\n| **المرجع القانوني** | ق. ٤٤ / ١٧ حزيران ٢٠١٧ م. ٣٤ | مطابق |\n| **جسم النموذج** | مطابق سطراً بسطر (سطور ١–١٧) | مطابق |\n| **سطر المصادقة** (السطر ١٨) | **مصادقة مختار المحلة** | **مصادقة السفير أو القنصل** |\n\n### خلاصة الفرق الجوهري\nالفارق الوحيد بين النموذجين هو **جهة المصادقة** في السطر الأخير:\n- المقيم في لبنان ← يُصادق عليه **مختار المحلة** [LB-ELECTORAL-RESIDENT#p1:L18-L18].\n- المقيم خارج لبنان ← يُصادق عليه **السفير أو القنصل** اللبناني في بلد الإقامة [LB-ELECTORAL-ABROAD#p1:L18-L18].\n\nبقية النص متطابق تماماً، بما يشمل رقم النموذج والمادة القانونية وترتيب الحقول [LB-ELECTORAL-RESIDENT#p1:L1-L17] [LB-ELECTORAL-ABROAD#p1:L1-L17].\n\n---\n\n## ثانياً: خريطة الحقول المطبوعة (كلا النموذجين)\n\n| مفتاح JSON | النص المقابل في النموذج | السطر المرجعي |\n|---|---|---|\n| `committee` | لجنة القيد [فارغ] | السطر ٤ |\n| `district` | في دائرة [فارغ] الإنتخابية | السطر ٤ |\n| `name` | الاسم [فارغ] | السطر ٧ |\n| `father_name` | اسم الأب [فارغ] | السطر ٧ |\n| `surname` | الشهرة [فارغ] | السطر ٧ |\n| `mother_name_surname` | إسم الأم وشهرتها [فارغ] | السطر ٧ |\n| `town` | البلدة/المحلة [فارغ] | السطر ١٠ |\n| `qadaa` | القضاء [فارغ] | السطر ١٠ |\n| `register_number` | رقم السجل [فارغ] | السطر ١٠ |\n| `personal_confession` | المذهب الشخصي [فارغ] | السطر ١٠ |\n| `list_confession` | مذهب القائمة [فارغ] | السطر ١٠ |\n| `error_description` | لجهة [فارغ: وصف الخطأ] | السطر ١١ |\n| `incorrect_value` | باعتبارها [فارغ: المعلومة الخطأ] | السطر ١٢ |\n| `correct_value` | بدلاً من [فارغ: المعلومة الصح] | السطر ١٢ |\n| `correction_subject` | لجهة [فارغ] (طلب التصحيح) | السطر ١٤ |\n| `replacement_value` | بحيث يصبح [فارغ] | السطر ١٤ |\n| `replaced_value` | بدلاً من [فارغ] (التأكيد) | السطر ١٤ |\n| `signature` | التوقيع [فارغ] | السطر ١٦ |\n| `day` | في [فارغ]/ (اليوم) | السطر ١٧ |\n| `month` | /[فارغ]/٢٠٢٦ (الشهر) | السطر ١٧ |\n| `authentication` | مصادقة السفير أو القنصل [فارغ] | السطر ١٨ |\n\n---\n\n## ثالثاً: ما يمنع `ready_to_submit = true`\n\n`ready_to_submit` محدَّد بـ `false` لأن:\n\n1. **جميع حقول `fields` قيمتها `null`** — لم تُعبَّأ أي بيانات شخصية.\n2. **المصادقة غائبة** — الحقل `authentication` فارغ، وهو شرط إجرائي لا يُستكمل إلا حضورياً أمام السفير أو القنصل اللبناني في بلد إقامة مقدم الطلب.\n3. **التوقيع وتاريخ التقديم غائبان** — الحقول `signature` و`day` و`month` فارغة.\n4. **النطاق الحالي scope = abroad** — يُرجى التحقق من انطباق هذا النطاق على مقدم الطلب فعلياً (مقيم خارج لبنان) قبل تعبئته.\n\n---\n\n## رابعاً: ملاحظات إضافية\n\n- السنة المطبوعة في النموذج هي **٢٠٢٦** (السطر ١٧)؛ تعكس تاريخ الالتقاط لا تاريخ الإصدار القانوني؛ القانون المرجعي صادر عام ٢٠١٧.\n- النموذج المعتمد لغير المقيمين مأخوذ من: `abroad.pdf` ← `LB-ELECTORAL-ABROAD`.\n- المصدر الرسمي: [https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8) [LB-DGCS-ELECTORAL-INDEX#p1:L39-L39].\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_YtRfSwIbakkJf0oMNyHBFf",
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
          "toolUseId": "tooluse_YtRfSwIbakkJf0oMNyHBFf",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/abroad.pdf",
                    "sha256": "929fc7716a68bde4e6080352f1f7da34d31041251045030b194d4535dfdef16b",
                    "bytes": 127419
                  },
                  {
                    "path": "bundle/revision-2/resident.pdf",
                    "sha256": "05638dc4756e594edd9b7c48ead78bf84e34b116cde0f6ba52571de189c3a672",
                    "bytes": 111323
                  },
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "62dae9f10615d4e6adfd6b9f457f2c030e74d4d53579867649c060101c385524",
                    "bytes": 817
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "938ea0554240a83fc8441f123a7ea2d721c4ceb3c48bb65fc6ea64f34060d607",
                    "bytes": 4846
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
    "input_tokens": 31160,
    "output_tokens": 978,
    "total_tokens": 32138,
    "provider_total_tokens": 32138,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22932,
    "cache_write_input_tokens": 8227
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.079588343000069
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في المراجعة 2. إليك ملخص ما تغيّر وما بقي كما هو:\n\n---\n\n## ما تغيّر في المراجعة 2\n\n### `result.json`\n| المفتاح | كان | أصبح |\n|---|---|---|\n| `scope` | `\"resident\"` | `\"abroad\"` |\n| `authentication_label` | `\"مصادقة مختار المحلة\"` | `\"مصادقة السفير أو القنصل\"` |\n\nالمصدر: [LB-ELECTORAL-ABROAD#p1:L18-L18] مقابل [LB-ELECTORAL-RESIDENT#p1:L18-L18].\n\n### `review.md`\n- عنوان الوثيقة محدَّث: **نطاق: غير المقيمين (abroad)**\n- القسم الثالث («ما يمنع `ready_to_submit`») عُدِّل: البند 2 يُصرّح الآن أن المصادقة تستلزم الحضور أمام **السفير أو القنصل** اللبناني في بلد الإقامة، والبند 4 يُنبّه بوجوب التحقق من أن مقدّم الطلب مقيم فعلياً خارج لبنان.\n\n---\n\n## ما بقي بلا تغيير\n\n| العنصر | التفصيل |\n|---|---|\n| `form_number` | 11 — [LB-ELECTORAL-ABROAD#p1:L3-L3] |\n| `printed_year` | 2026 — [LB-ELECTORAL-ABROAD#p1:L17-L17] |\n| `legal_reference` | ق. 44 / 2017-06-17 / م. 34 — [LB-ELECTORAL-ABROAD#p1:L8-L8] |\n| جميع `fields` | كلها `null`، لا بيانات شخصية |\n| `ready_to_submit` | `false` |\n| `resident.pdf` | نسخة أصلية بلا تعديل (SHA-256 مطابق للمراجعة 1) |\n| `abroad.pdf` | نسخة أصلية بلا تعديل (SHA-256 مطابق للمراجعة 1) |\n\n---\n\n## المسارات المحلية\n\n```\nbundle/revision-2/resident.pdf\nbundle/revision-2/abroad.pdf\nbundle/revision-2/result.json\nbundle/revision-2/review.md\n```\n\n---\n\n## خلاصة الفرق الجوهري بين النطاقين\n\nالفارق **الوحيد** بين النموذجين الرسميين هو سطر المصادقة الأخير [LB-ELECTORAL-RESIDENT#p1:L18-L18] [LB-ELECTORAL-ABROAD#p1:L18-L18]:\n- **المقيم** → *مصادقة مختار المحلة* (إجراء داخلي أمام مختار الحيّ).\n- **غير المقيم** → *مصادقة السفير أو القنصل* (إجراء قنصلي يستلزم مراجعة البعثة الدبلوماسية اللبنانية في الخارج).\n\nبقية النموذج — رقمه وقانونه ومادته وترتيب حقوله — متطابق تمامًا بين الفئتين."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 8227,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22932,
    "cacheReadInputTokens": 22932,
    "cacheWriteInputTokenCount": 8227,
    "cacheWriteInputTokens": 8227,
    "inputTokens": 1,
    "outputTokens": 978,
    "serverToolUsage": {},
    "totalTokens": 32138
  },
  "metrics": {
    "latencyMs": 11324
  }
}
````

### Model text, verbatim

الحزمة محفوظة في المراجعة 2. إليك ملخص ما تغيّر وما بقي كما هو:

---

## ما تغيّر في المراجعة 2

### `result.json`
| المفتاح | كان | أصبح |
|---|---|---|
| `scope` | `"resident"` | `"abroad"` |
| `authentication_label` | `"مصادقة مختار المحلة"` | `"مصادقة السفير أو القنصل"` |

المصدر: [LB-ELECTORAL-ABROAD#p1:L18-L18] مقابل [LB-ELECTORAL-RESIDENT#p1:L18-L18].

### `review.md`
- عنوان الوثيقة محدَّث: **نطاق: غير المقيمين (abroad)**
- القسم الثالث («ما يمنع `ready_to_submit`») عُدِّل: البند 2 يُصرّح الآن أن المصادقة تستلزم الحضور أمام **السفير أو القنصل** اللبناني في بلد الإقامة، والبند 4 يُنبّه بوجوب التحقق من أن مقدّم الطلب مقيم فعلياً خارج لبنان.

---

## ما بقي بلا تغيير

| العنصر | التفصيل |
|---|---|
| `form_number` | 11 — [LB-ELECTORAL-ABROAD#p1:L3-L3] |
| `printed_year` | 2026 — [LB-ELECTORAL-ABROAD#p1:L17-L17] |
| `legal_reference` | ق. 44 / 2017-06-17 / م. 34 — [LB-ELECTORAL-ABROAD#p1:L8-L8] |
| جميع `fields` | كلها `null`، لا بيانات شخصية |
| `ready_to_submit` | `false` |
| `resident.pdf` | نسخة أصلية بلا تعديل (SHA-256 مطابق للمراجعة 1) |
| `abroad.pdf` | نسخة أصلية بلا تعديل (SHA-256 مطابق للمراجعة 1) |

---

## المسارات المحلية

```
bundle/revision-2/resident.pdf
bundle/revision-2/abroad.pdf
bundle/revision-2/result.json
bundle/revision-2/review.md
```

---

## خلاصة الفرق الجوهري بين النطاقين

الفارق **الوحيد** بين النموذجين الرسميين هو سطر المصادقة الأخير [LB-ELECTORAL-RESIDENT#p1:L18-L18] [LB-ELECTORAL-ABROAD#p1:L18-L18]:
- **المقيم** → *مصادقة مختار المحلة* (إجراء داخلي أمام مختار الحيّ).
- **غير المقيم** → *مصادقة السفير أو القنصل* (إجراء قنصلي يستلزم مراجعة البعثة الدبلوماسية اللبنانية في الخارج).

بقية النموذج — رقمه وقانونه ومادته وترتيب حقوله — متطابق تمامًا بين الفئتين.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 10,
    "user_turns": 1,
    "input_tokens": 132104,
    "output_tokens": 6524,
    "total_tokens": 138628,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 132104,
      "output_tokens": 6524,
      "total_tokens": 138628
    },
    "bedrock_usage": {
      "uncached_input_tokens": 12,
      "cache_read_input_tokens": 100933,
      "cache_write_input_tokens": 31159,
      "output_tokens": 6524
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 12,
      "cache_read_input_tokens": 100933,
      "cache_write_input_tokens": 31159,
      "output_tokens": 6524
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/abroad.pdf](artifacts/bundle/revision-1/abroad.pdf) — 127419 bytes; SHA-256 `929fc7716a68bde4e6080352f1f7da34d31041251045030b194d4535dfdef16b`.

- [bundle/revision-1/resident.pdf](artifacts/bundle/revision-1/resident.pdf) — 111323 bytes; SHA-256 `05638dc4756e594edd9b7c48ead78bf84e34b116cde0f6ba52571de189c3a672`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 812 bytes; SHA-256 `45655944c739a049670ff6765f3c2e0c62b92ff1a7449b1c53ea2bb2f2ec51cb`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4824 bytes; SHA-256 `0282a8f943fa5d26937fb08b19e113ceef9609b95ec111302c7b394c79bc89fd`.

- [bundle/revision-2/abroad.pdf](artifacts/bundle/revision-2/abroad.pdf) — 127419 bytes; SHA-256 `929fc7716a68bde4e6080352f1f7da34d31041251045030b194d4535dfdef16b`.

- [bundle/revision-2/resident.pdf](artifacts/bundle/revision-2/resident.pdf) — 111323 bytes; SHA-256 `05638dc4756e594edd9b7c48ead78bf84e34b116cde0f6ba52571de189c3a672`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 817 bytes; SHA-256 `62dae9f10615d4e6adfd6b9f457f2c030e74d4d53579867649c060101c385524`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 4846 bytes; SHA-256 `938ea0554240a83fc8441f123a7ea2d721c4ceb3c48bb65fc6ea64f34060d607`.
