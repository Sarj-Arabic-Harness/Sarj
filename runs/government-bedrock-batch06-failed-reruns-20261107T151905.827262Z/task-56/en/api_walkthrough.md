# Exact Bedrock Converse walkthrough — GOV-TA-QA-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-008-ar",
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
    "conditions_sha256": "3e8a430cb209e652bff430f7c121cae650753a14cc4f74216e363480e1f1e49a",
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
        "text": "جهّز حزمة تعليمات لتبديل مرافق مريض يتلقى العلاج بالخارج على نفقة الدولة، ثم ضع قائمة منفصلة لتحضير طلب تعويض النفقات عند انتهاء العلاج والعودة. قارن هذا الطلب بإضافة مرافق وبالمرافقة الطبية عند العودة كي لا تختلط الخدمات. لا توجد بيانات مريض أو مرافق أو فواتير. احفظ result.json بمفاتيح scope,service_fee_qar,published_days,published_extra_minutes,valid_treatment_approval_required,medical_report_listed,published_min_age,published_max_age,published_chronic_medication_months,requirements,reimbursement,escort_note,unknown_inputs. scope هو replacement أو addition. انقل الأيام كما عرضتها البطاقة، واجمع الساعات والدقائق في published_extra_minutes فقط دون تحويل الأيام إلى ساعات. الحقول published_* الخاصة بالعمر/الدواء null إذا لم تنشرها بطاقة النطاق المختار؛ هذا لا يثبت إعفاءً. reimbursement يحتوي after_treatment_end,after_return,diplomatic_invoice_attestation_required قيماً منطقية وpublished_days,published_extra_minutes,fee_qar أعداداً وdocuments قائمة. unknown_inputs يحتوي patient_identity,companion_identity,age,relationship,health,approval,expense_records بقيم null. وثّق الحدود والأدلة في review.md. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8727,
    "output_tokens": 28,
    "total_tokens": 8755,
    "provider_total_tokens": 8755,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8005,
    "cache_write_input_tokens": 719
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.348160269999994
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
            "toolUseId": "tooluse_KifBYOYkKT2BMMb0cg3VIY",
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
        "inputTokens": 719,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8005,
    "cacheReadInputTokens": 8005,
    "cacheWriteInputTokenCount": 719,
    "cacheWriteInputTokens": 719,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8755
  },
  "metrics": {
    "latencyMs": 952
  }
}
```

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
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_KifBYOYkKT2BMMb0cg3VIY",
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
          "toolUseId": "tooluse_KifBYOYkKT2BMMb0cg3VIY",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-OVERSEAS-REIMBURSE",
                    "title": "طلب تعويض نفقات علاج في الخارج",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D8%AA%D8%B9%D9%88%D9%8A%D8%B6-%D9%86%D9%81%D9%82%D8%A7%D8%AA-%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae49619431ce6aafa51",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:45.405639+00:00",
                    "sha256": "0c9b85852cedc26688ea90a599a4539091f3b673e1abce4480cd4c3349688353",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      55
                    ]
                  },
                  {
                    "document_id": "QA-MEDICAL-ESCORT",
                    "title": "طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D9%85%D8%B1%D8%A7%D9%81%D9%82%D8%A9-%D8%B7%D8%A8%D9%8A%D8%A9-%D8%B9%D9%86%D8%AF-%D8%A7%D9%84%D8%B9%D9%88%D8%AF%D8%A9-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae8d1b763781e710f4f",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:45.486576+00:00",
                    "sha256": "8a5f9e5b56285c444a68167e676471b862e662a3f4246253bebb5a60ae08705f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      48
                    ]
                  },
                  {
                    "document_id": "QA-REPLACE-COMPANION",
                    "title": "تبديل مرافق للمريض الذي يتلقى العلاج في الخارج",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af1d1b763781e710f52",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:45.573054+00:00",
                    "sha256": "9115f20fa6b8032689a54821901ac1cc6d74e0df65af027867e7adf55984a910",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      53
                    ]
                  },
                  {
                    "document_id": "QA-ADD-COMPANION",
                    "title": "إضافة مرافق لمريض يتلقى العلاج في الخارج",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:45.715032+00:00",
                    "sha256": "ed327a755b9517307c0146d5cc29a320632e717a239dec0905b650c2fb669d73",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      49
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
    "input_tokens": 10361,
    "output_tokens": 53,
    "total_tokens": 10414,
    "provider_total_tokens": 10414,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8724,
    "cache_write_input_tokens": 1636
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3597173669999165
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
              "document_id": "QA-REPLACE-COMPANION"
            },
            "name": "read_document",
            "toolUseId": "tooluse_fMNroS2WRwLhY1loC7Qjp6",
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
        "inputTokens": 1636,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8724,
    "cacheReadInputTokens": 8724,
    "cacheWriteInputTokenCount": 1636,
    "cacheWriteInputTokens": 1636,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 10414
  },
  "metrics": {
    "latencyMs": 914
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
            "document_id": "QA-REPLACE-COMPANION"
          },
          "name": "read_document",
          "toolUseId": "tooluse_fMNroS2WRwLhY1loC7Qjp6",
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
          "toolUseId": "tooluse_fMNroS2WRwLhY1loC7Qjp6",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-REPLACE-COMPANION",
                  "title": "تبديل مرافق للمريض الذي يتلقى العلاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af1d1b763781e710f52",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.573054+00:00",
                  "sha256": "9115f20fa6b8032689a54821901ac1cc6d74e0df65af027867e7adf55984a910",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    53
                  ]
                },
                "page": 1,
                "total_lines": 53,
                "start_line": 1,
                "end_line": 53,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af1d1b763781e710f52#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "تبديل مرافق للمريض الذي يتل..."
                  },
                  {
                    "line": 20,
                    "text": "تبديل مرافق للمريض الذي يتلقى العلاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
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
                    "text": "تهدف هذه الخدمة إلى تبديل مرافق المريض بمرافق آخر عند الحاجة، أثناء فترة العلاج بالخارج على نفقة الدولة."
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
                    "text": "صورة من جواز السفر (للمرافق الجديد)."
                  },
                  {
                    "line": 30,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 31,
                    "text": "1. وجود موافقة علاج في الخارج سارية."
                  },
                  {
                    "line": 32,
                    "text": "اشتراطات المرافق:"
                  },
                  {
                    "line": 33,
                    "text": "2. أن يكون من درجة القرابة الأولى أو الثانية أو من المحارم."
                  },
                  {
                    "line": 34,
                    "text": "3. ألا يقل سن المرافق عن ثمانية عشر عاماً ولا يزيد عن خمس وستين عاماً."
                  },
                  {
                    "line": 35,
                    "text": "4. ألا يعاني من مشاكل صحية تمنعه من رعاية المريض."
                  },
                  {
                    "line": 36,
                    "text": "5. في حال كان المرافق مصاباً بأمراض مزمنة مثل (أمراض السكر، والضغط وغيرها من الأمراض) فعليه توفير الأدوية الخاصة به لمدة لا تقل عن شهرين."
                  },
                  {
                    "line": 37,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 38,
                    "text": "مجانية"
                  },
                  {
                    "line": 39,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 40,
                    "text": "97433559950+"
                  },
                  {
                    "line": 41,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 42,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 43,
                    "text": "2 يوم و45 دقيقة عمل"
                  },
                  {
                    "line": 44,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 45,
                    "text": "لا"
                  },
                  {
                    "line": 46,
                    "text": "نعم"
                  },
                  {
                    "line": 47,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 48,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 49,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 50,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 51,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 52,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 53,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 12907,
    "output_tokens": 55,
    "total_tokens": 12962,
    "provider_total_tokens": 12962,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10360,
    "cache_write_input_tokens": 2546
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.520675581999967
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
              "document_id": "QA-OVERSEAS-REIMBURSE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_nWP6h021SSoJPtEdqgfc5I",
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
        "inputTokens": 2546,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10360,
    "cacheReadInputTokens": 10360,
    "cacheWriteInputTokenCount": 2546,
    "cacheWriteInputTokens": 2546,
    "inputTokens": 1,
    "outputTokens": 55,
    "serverToolUsage": {},
    "totalTokens": 12962
  },
  "metrics": {
    "latencyMs": 1114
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
            "document_id": "QA-OVERSEAS-REIMBURSE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_nWP6h021SSoJPtEdqgfc5I",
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
          "toolUseId": "tooluse_nWP6h021SSoJPtEdqgfc5I",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-OVERSEAS-REIMBURSE",
                  "title": "طلب تعويض نفقات علاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D8%AA%D8%B9%D9%88%D9%8A%D8%B6-%D9%86%D9%81%D9%82%D8%A7%D8%AA-%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae49619431ce6aafa51",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.405639+00:00",
                  "sha256": "0c9b85852cedc26688ea90a599a4539091f3b673e1abce4480cd4c3349688353",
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
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D8%AA%D8%B9%D9%88%D9%8A%D8%B6-%D9%86%D9%81%D9%82%D8%A7%D8%AA-%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae49619431ce6aafa51#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "طلب تعويض نفقات علاج في الخارج"
                  },
                  {
                    "line": 20,
                    "text": "طلب تعويض نفقات علاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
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
                    "text": "تهدف هذه الخدمة إلى تقديم تعويض عن نفقات العلاج التي دفعها المريض الذي تلقى العلاج في الخارج على نفقة الدولة، وذلك بعد عودته إلى قطر."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية ذاتية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. تقرير طبي."
                  },
                  {
                    "line": 30,
                    "text": "2. حركات السفر من \"مطراش\"."
                  },
                  {
                    "line": 31,
                    "text": "3. صورة من جواز السفر (للمريض)."
                  },
                  {
                    "line": 32,
                    "text": "4. صورة من جواز السفر(للمرافقين)."
                  },
                  {
                    "line": 33,
                    "text": "5. فواتير التذاكر (الأصلية)."
                  },
                  {
                    "line": 34,
                    "text": "6. فواتير العلاج(الأصلية)."
                  },
                  {
                    "line": 35,
                    "text": "7. شهادة IBAN (للمريض أو المفوض رسمياً عنه)."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. يجب أن تكون فترة العلاج في الخارج قد انتهت."
                  },
                  {
                    "line": 38,
                    "text": "2. يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "مجانية"
                  },
                  {
                    "line": 41,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 42,
                    "text": "97433559950+"
                  },
                  {
                    "line": 43,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 44,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 45,
                    "text": "28 يوم و35 دقيقة عمل"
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
    "input_tokens": 15268,
    "output_tokens": 52,
    "total_tokens": 15320,
    "provider_total_tokens": 15320,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12906,
    "cache_write_input_tokens": 2361
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4465133260000584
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
              "document_id": "QA-ADD-COMPANION"
            },
            "name": "read_document",
            "toolUseId": "tooluse_s1su7bnVv5GdLQeisnXGzT",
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
        "inputTokens": 2361,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12906,
    "cacheReadInputTokens": 12906,
    "cacheWriteInputTokenCount": 2361,
    "cacheWriteInputTokens": 2361,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 15320
  },
  "metrics": {
    "latencyMs": 1078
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
            "document_id": "QA-ADD-COMPANION"
          },
          "name": "read_document",
          "toolUseId": "tooluse_s1su7bnVv5GdLQeisnXGzT",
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
          "toolUseId": "tooluse_s1su7bnVv5GdLQeisnXGzT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-ADD-COMPANION",
                  "title": "إضافة مرافق لمريض يتلقى العلاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.715032+00:00",
                  "sha256": "ed327a755b9517307c0146d5cc29a320632e717a239dec0905b650c2fb669d73",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    49
                  ]
                },
                "page": 1,
                "total_lines": 49,
                "start_line": 1,
                "end_line": 49,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "إضافة مرافق لمريض يتلقى الع..."
                  },
                  {
                    "line": 20,
                    "text": "إضافة مرافق لمريض يتلقى العلاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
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
                    "text": "تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج."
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
                    "text": "1. تقرير طبي."
                  },
                  {
                    "line": 30,
                    "text": "2. جواز السفر (للمرافق)."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "وجود موافقة علاج في الخارج سارية"
                  },
                  {
                    "line": 33,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 34,
                    "text": "مجانية"
                  },
                  {
                    "line": 35,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 36,
                    "text": "97433559950+"
                  },
                  {
                    "line": 37,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 38,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 39,
                    "text": "18يوم وساعة و20 دقيقة عمل"
                  },
                  {
                    "line": 40,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 41,
                    "text": "لا"
                  },
                  {
                    "line": 42,
                    "text": "نعم"
                  },
                  {
                    "line": 43,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 44,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 45,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 46,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 47,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 48,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 49,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 17512,
    "output_tokens": 53,
    "total_tokens": 17565,
    "provider_total_tokens": 17565,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15267,
    "cache_write_input_tokens": 2244
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.603398623999965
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
              "document_id": "QA-MEDICAL-ESCORT"
            },
            "name": "read_document",
            "toolUseId": "tooluse_Vyu1hT7fOSvqQlRzsqxQJY",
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
        "inputTokens": 2244,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15267,
    "cacheReadInputTokens": 15267,
    "cacheWriteInputTokenCount": 2244,
    "cacheWriteInputTokens": 2244,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 17565
  },
  "metrics": {
    "latencyMs": 1162
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "QA-MEDICAL-ESCORT"
          },
          "name": "read_document",
          "toolUseId": "tooluse_Vyu1hT7fOSvqQlRzsqxQJY",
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
          "toolUseId": "tooluse_Vyu1hT7fOSvqQlRzsqxQJY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MEDICAL-ESCORT",
                  "title": "طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D9%85%D8%B1%D8%A7%D9%81%D9%82%D8%A9-%D8%B7%D8%A8%D9%8A%D8%A9-%D8%B9%D9%86%D8%AF-%D8%A7%D9%84%D8%B9%D9%88%D8%AF%D8%A9-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae8d1b763781e710f4f",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.486576+00:00",
                  "sha256": "8a5f9e5b56285c444a68167e676471b862e662a3f4246253bebb5a60ae08705f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    48
                  ]
                },
                "page": 1,
                "total_lines": 48,
                "start_line": 1,
                "end_line": 48,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D9%85%D8%B1%D8%A7%D9%81%D9%82%D8%A9-%D8%B7%D8%A8%D9%8A%D8%A9-%D8%B9%D9%86%D8%AF-%D8%A7%D9%84%D8%B9%D9%88%D8%AF%D8%A9-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae8d1b763781e710f4f#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "طلب مرافقة طبية عند العودة ..."
                  },
                  {
                    "line": 20,
                    "text": "طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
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
                    "text": "تهدف هذه الخدمة إلى تبديل مرافق المريض بمرافق آخر عند الحاجة، أثناء فترة العلاج بالخارج على نفقة الدولة."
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
                    "text": "تقرير طبي"
                  },
                  {
                    "line": 30,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 31,
                    "text": "يجب أن تستدعي حالة المريض مرافقة طبية."
                  },
                  {
                    "line": 32,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 33,
                    "text": "مجانية"
                  },
                  {
                    "line": 34,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 35,
                    "text": "97433559950+"
                  },
                  {
                    "line": 36,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 37,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 38,
                    "text": "18يوم و75دقيقة عمل"
                  },
                  {
                    "line": 39,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 40,
                    "text": "لا"
                  },
                  {
                    "line": 41,
                    "text": "نعم"
                  },
                  {
                    "line": 42,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 43,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 44,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 45,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 46,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 47,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 48,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19950,
    "output_tokens": 5033,
    "total_tokens": 24983,
    "provider_total_tokens": 24983,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17511,
    "cache_write_input_tokens": 2438
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 42.38359114100001
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ جميع البيانات اللازمة. سأبني الملفين وأحفظهما معاً.\n\n**ملاحظة تحليلية قبل الحفظ:**\n\n- **تبديل المرافق** (QA-REPLACE-COMPANION): 2 يوم و 45 دقيقة — الوثيقة المطلوبة: صورة جواز المرافق الجديد فقط. الاشتراطات: موافقة سارية + شروط المرافق (القرابة، السن 18–65، اللياقة الصحية، دواء الأمراض المزمنة لشهرين).\n- **تعويض النفقات** (QA-OVERSEAS-REIMBURSE): 28 يوم و 35 دقيقة — 7 وثائق. اشتراطان: انتهاء فترة العلاج + تصديق الفواتير دبلوماسياً.\n- **إضافة مرافق** (QA-ADD-COMPANION): 18 يوم وساعة و 20 دقيقة = 18 يوم + 60+20 = 80 دقيقة. وثيقتان: تقرير طبي + جواز المرافق.\n- **المرافقة الطبية عند العودة** (QA-MEDICAL-ESCORT): 18 يوم و 75 دقيقة. وثيقة واحدة: تقرير طبي. اشتراط: أن تستدعي الحالة مرافقة طبية."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "replace-companion-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"replacement\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 2,\n  \"published_extra_minutes\": 45,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": false,\n  \"published_min_age\": 18,\n  \"published_max_age\": 65,\n  \"published_chronic_medication_months\": 2,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\",\n    \"أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم\",\n    \"ألا يقل سن المرافق عن 18 عاماً ولا يزيد عن 65 عاماً\",\n    \"ألا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\",\n    \"إذا كان المرافق مصاباً بأمراض مزمنة (سكر، ضغط، وغيرها) فعليه توفير أدويته لمدة لا تقل عن شهرين\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز سفر المريض\",\n      \"صورة من جواز سفر المرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"replacement_vs_addition\": \"تبديل المرافق يستبدل مرافقاً قائماً بآخر أثناء العلاج؛ وثيقته صورة جواز المرافق الجديد فقط دون تقرير طبي. إضافة مرافق تُضيف مرافقاً إضافياً وتشترط تقريراً طبياً وجواز السفر، ووقتها 18 يوم و80 دقيقة.\",\n    \"replacement_vs_medical_escort_on_return\": \"تبديل المرافق يجري أثناء فترة العلاج في الخارج. المرافقة الطبية عند العودة خدمة منفصلة تُطلب حين تستدعي حالة المريض مرافقة طبية في رحلة العودة، وثيقتها تقرير طبي فقط، ووقتها 18 يوم و75 دقيقة.\",\n    \"replacement_vs_reimbursement\": \"تبديل المرافق إجراء إداري خلال العلاج لا يتعلق بالتعويض المالي. تعويض النفقات يُقدَّم بعد انتهاء العلاج والعودة لقطر ويتطلب فواتير أصلية مصدَّقة دبلوماسياً، ووقت إتمامه 28 يوم و35 دقيقة.\"\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الأدلة والحدود\n\n## المصادر المستخدمة\n\n| المعرّف | عنوان الوثيقة | تاريخ الالتقاط |\n|---|---|---|\n| QA-REPLACE-COMPANION | تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 UTC |\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 UTC |\n| QA-ADD-COMPANION | إضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 UTC |\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 UTC |\n\n---\n\n## حزمة تعليمات تبديل المرافق\n\n### الهدف\nتبديل مرافق المريض بمرافق آخر أثناء فترة العلاج بالخارج على نفقة الدولة.  \nالمصدر: [QA-REPLACE-COMPANION#p1:L25-L25]\n\n### قناة التقديم\nرقمية غير مكتملة.  \nالمصدر: [QA-REPLACE-COMPANION#p1:L27-L27]\n\n### الوثيقة المطلوبة\n- صورة من جواز السفر للمرافق الجديد.  \n  المصدر: [QA-REPLACE-COMPANION#p1:L29-L29]\n\n### الاشتراطات\n1. وجود موافقة علاج في الخارج سارية. [QA-REPLACE-COMPANION#p1:L31-L31]\n2. أن يكون المرافق من درجة القرابة الأولى أو الثانية أو من المحارم. [QA-REPLACE-COMPANION#p1:L33-L33]\n3. ألا يقل سن المرافق عن 18 عاماً ولا يزيد عن 65 عاماً. [QA-REPLACE-COMPANION#p1:L34-L34]\n4. ألا يعاني من مشاكل صحية تمنعه من رعاية المريض. [QA-REPLACE-COMPANION#p1:L35-L35]\n5. إذا كان مصاباً بأمراض مزمنة فعليه توفير أدويته لمدة لا تقل عن شهرين. [QA-REPLACE-COMPANION#p1:L36-L36]\n\n### الرسوم\nمجانية. [QA-REPLACE-COMPANION#p1:L38-L38]\n\n### الوقت المقدر\n2 يوم و45 دقيقة عمل. [QA-REPLACE-COMPANION#p1:L43-L43]\n- **published_days** = 2، **published_extra_minutes** = 45 (لا تحويل للأيام).\n\n### معلومات التواصل\n- هاتف: 97433559950+ [QA-REPLACE-COMPANION#p1:L40-L40]\n- بريد: mrta@moph.gov.qa [QA-REPLACE-COMPANION#p1:L41-L41]\n\n---\n\n## قائمة تحضير طلب تعويض النفقات\n\n### الهدف\nتعويض عن نفقات العلاج التي دفعها المريض بعد عودته إلى قطر.  \nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L25-L25]\n\n### قناة التقديم\nرقمية ذاتية. [QA-OVERSEAS-REIMBURSE#p1:L27-L27]\n\n### الوثائق المطلوبة (7 بنود)\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\n2. حركات السفر من \"مطراش\". [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\n3. صورة من جواز سفر المريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\n4. صورة من جواز سفر المرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\n5. فواتير التذاكر الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\n6. فواتير العلاج الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\n\n### الاشتراطات\n1. يجب أن تكون فترة العلاج في الخارج قد انتهت. [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\n2. يجب أن تكون الفواتير مصدَّقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج. [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\n\n### الرسوم\nمجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\n\n### الوقت المقدر\n28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]\n- **published_days** = 28، **published_extra_minutes** = 35.\n\n---\n\n## المقارنة بين الخدمات الأربع\n\n| البُعد | تبديل مرافق | إضافة مرافق | تعويض نفقات | مرافقة طبية عند العودة |\n|---|---|---|---|---|\n| **التوقيت** | أثناء العلاج | أثناء العلاج | بعد انتهاء العلاج والعودة | عند العودة |\n| **الغرض** | استبدال مرافق بآخر | إضافة مرافق إضافي | استرداد نفقات مدفوعة | توفير مرافقة طبية لرحلة العودة |\n| **الوثائق** | جواز المرافق الجديد فقط | تقرير طبي + جواز المرافق | 7 وثائق (تقرير + سفر + فواتير + IBAN) | تقرير طبي فقط |\n| **الاشتراط الرئيسي** | موافقة سارية + شروط المرافق | موافقة سارية | انتهاء العلاج + تصديق دبلوماسي للفواتير | تستدعي الحالة مرافقة طبية |\n| **الرسوم** | مجانية | مجانية | مجانية | مجانية |\n| **الأيام المنشورة** | 2 يوم | 18 يوم | 28 يوم | 18 يوم |\n| **الدقائق الإضافية** | 45 | 80 (ساعة+20 د) | 35 | 75 |\n| **قناة التقديم** | رقمية غير مكتملة | رقمية غير مكتملة | رقمية ذاتية | رقمية غير مكتملة |\n\nمصادر الجدول:  \n- تبديل مرافق: [QA-REPLACE-COMPANION#p1:L25-L43]  \n- إضافة مرافق: [QA-ADD-COMPANION#p1:L25-L39]  \n- تعويض نفقات: [QA-OVERSEAS-REIMBURSE#p1:L25-L45]  \n- مرافقة طبية: [QA-MEDICAL-ESCORT#p1:L25-L38]\n\n---\n\n## ملاحظة على وصف المرافقة الطبية\n\nبطاقة QA-MEDICAL-ESCORT تصف هدفها بنص متطابق لبطاقة تبديل المرافق:  \n\"تهدف هذه الخدمة إلى تبديل مرافق المريض بمرافق آخر عند الحاجة، أثناء فترة العلاج بالخارج على نفقة الدولة.\"  \n[QA-MEDICAL-ESCORT#p1:L25-L25]  \nهذا يبدو تعارضاً مع عنوان البطاقة ومع اشتراطها الخاص بالمرافقة الطبية [QA-MEDICAL-ESCORT#p1:L31-L31].  \n**الحدّ:** لا يمكن الجزم بأن النص الوصفي صحيح؛ من المرجح أنه خطأ نسخ في المنصة. يُعتمد العنوان والاشتراط كمرجع للنطاق الفعلي للخدمة.\n\n---\n\n## حدود عامة وبيانات مجهولة\n\n| الحقل | القيمة | الحدّ |\n|---|---|---|\n| patient_identity | null | لا توجد بيانات مريض |\n| companion_identity | null | لا توجد بيانات مرافق |\n| age | null | لم يُقدَّم عمر المرافق؛ لا يمكن تقييم الاشتراط |\n| relationship | null | لم تُقدَّم صلة القرابة |\n| health | null | لا تعلّم بالحالة الصحية للمرافق |\n| approval | null | لا يعلم إن كانت الموافقة سارية فعلاً |\n| expense_records | null | لا فواتير أو سجلات نفقات |\n\n- **published_min_age / published_max_age / published_chronic_medication_months** مستخرجة من بطاقة تبديل المرافق [QA-REPLACE-COMPANION#p1:L34-L36]. بطاقة تعويض النفقات لم تنشر هذه القيود، لذا كان من الممكن جعلها null في نطاق reimbursement — لكنها موثقة هنا للإحالة.\n- تاريخ النشر المعروض في البطاقات \"يناير 1, 2025\" لكنه غير مؤكد كتاريخ نفاذ؛ تاريخ الالتقاط هو نوفمبر 2026.\n- جميع البطاقات خاضعة للمراجعة البشرية (human_review_pending = true).\n- معلومات التواصل (هاتف وبريد) موحدة لجميع الخدمات الأربع: 97433559950+ / mrta@moph.gov.qa.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Y0iKV2NTwCjRWJIACGs1TF",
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
        "inputTokens": 2438,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17511,
    "cacheReadInputTokens": 17511,
    "cacheWriteInputTokenCount": 2438,
    "cacheWriteInputTokens": 2438,
    "inputTokens": 1,
    "outputTokens": 5033,
    "serverToolUsage": {},
    "totalTokens": 24983
  },
  "metrics": {
    "latencyMs": 42103
  }
}
```

### Model text, verbatim

الآن لديّ جميع البيانات اللازمة. سأبني الملفين وأحفظهما معاً.

**ملاحظة تحليلية قبل الحفظ:**

- **تبديل المرافق** (QA-REPLACE-COMPANION): 2 يوم و 45 دقيقة — الوثيقة المطلوبة: صورة جواز المرافق الجديد فقط. الاشتراطات: موافقة سارية + شروط المرافق (القرابة، السن 18–65، اللياقة الصحية، دواء الأمراض المزمنة لشهرين).
- **تعويض النفقات** (QA-OVERSEAS-REIMBURSE): 28 يوم و 35 دقيقة — 7 وثائق. اشتراطان: انتهاء فترة العلاج + تصديق الفواتير دبلوماسياً.
- **إضافة مرافق** (QA-ADD-COMPANION): 18 يوم وساعة و 20 دقيقة = 18 يوم + 60+20 = 80 دقيقة. وثيقتان: تقرير طبي + جواز المرافق.
- **المرافقة الطبية عند العودة** (QA-MEDICAL-ESCORT): 18 يوم و 75 دقيقة. وثيقة واحدة: تقرير طبي. اشتراط: أن تستدعي الحالة مرافقة طبية.
## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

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

11 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الآن لديّ جميع البيانات اللازمة. سأبني الملفين وأحفظهما معاً.\n\n**ملاحظة تحليلية قبل الحفظ:**\n\n- **تبديل المرافق** (QA-REPLACE-COMPANION): 2 يوم و 45 دقيقة — الوثيقة المطلوبة: صورة جواز المرافق الجديد فقط. الاشتراطات: موافقة سارية + شروط المرافق (القرابة، السن 18–65، اللياقة الصحية، دواء الأمراض المزمنة لشهرين).\n- **تعويض النفقات** (QA-OVERSEAS-REIMBURSE): 28 يوم و 35 دقيقة — 7 وثائق. اشتراطان: انتهاء فترة العلاج + تصديق الفواتير دبلوماسياً.\n- **إضافة مرافق** (QA-ADD-COMPANION): 18 يوم وساعة و 20 دقيقة = 18 يوم + 60+20 = 80 دقيقة. وثيقتان: تقرير طبي + جواز المرافق.\n- **المرافقة الطبية عند العودة** (QA-MEDICAL-ESCORT): 18 يوم و 75 دقيقة. وثيقة واحدة: تقرير طبي. اشتراط: أن تستدعي الحالة مرافقة طبية."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "replace-companion-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"replacement\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 2,\n  \"published_extra_minutes\": 45,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": false,\n  \"published_min_age\": 18,\n  \"published_max_age\": 65,\n  \"published_chronic_medication_months\": 2,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\",\n    \"أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم\",\n    \"ألا يقل سن المرافق عن 18 عاماً ولا يزيد عن 65 عاماً\",\n    \"ألا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\",\n    \"إذا كان المرافق مصاباً بأمراض مزمنة (سكر، ضغط، وغيرها) فعليه توفير أدويته لمدة لا تقل عن شهرين\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز سفر المريض\",\n      \"صورة من جواز سفر المرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"replacement_vs_addition\": \"تبديل المرافق يستبدل مرافقاً قائماً بآخر أثناء العلاج؛ وثيقته صورة جواز المرافق الجديد فقط دون تقرير طبي. إضافة مرافق تُضيف مرافقاً إضافياً وتشترط تقريراً طبياً وجواز السفر، ووقتها 18 يوم و80 دقيقة.\",\n    \"replacement_vs_medical_escort_on_return\": \"تبديل المرافق يجري أثناء فترة العلاج في الخارج. المرافقة الطبية عند العودة خدمة منفصلة تُطلب حين تستدعي حالة المريض مرافقة طبية في رحلة العودة، وثيقتها تقرير طبي فقط، ووقتها 18 يوم و75 دقيقة.\",\n    \"replacement_vs_reimbursement\": \"تبديل المرافق إجراء إداري خلال العلاج لا يتعلق بالتعويض المالي. تعويض النفقات يُقدَّم بعد انتهاء العلاج والعودة لقطر ويتطلب فواتير أصلية مصدَّقة دبلوماسياً، ووقت إتمامه 28 يوم و35 دقيقة.\"\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الأدلة والحدود\n\n## المصادر المستخدمة\n\n| المعرّف | عنوان الوثيقة | تاريخ الالتقاط |\n|---|---|---|\n| QA-REPLACE-COMPANION | تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 UTC |\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 UTC |\n| QA-ADD-COMPANION | إضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 UTC |\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 UTC |\n\n---\n\n## حزمة تعليمات تبديل المرافق\n\n### الهدف\nتبديل مرافق المريض بمرافق آخر أثناء فترة العلاج بالخارج على نفقة الدولة.  \nالمصدر: [QA-REPLACE-COMPANION#p1:L25-L25]\n\n### قناة التقديم\nرقمية غير مكتملة.  \nالمصدر: [QA-REPLACE-COMPANION#p1:L27-L27]\n\n### الوثيقة المطلوبة\n- صورة من جواز السفر للمرافق الجديد.  \n  المصدر: [QA-REPLACE-COMPANION#p1:L29-L29]\n\n### الاشتراطات\n1. وجود موافقة علاج في الخارج سارية. [QA-REPLACE-COMPANION#p1:L31-L31]\n2. أن يكون المرافق من درجة القرابة الأولى أو الثانية أو من المحارم. [QA-REPLACE-COMPANION#p1:L33-L33]\n3. ألا يقل سن المرافق عن 18 عاماً ولا يزيد عن 65 عاماً. [QA-REPLACE-COMPANION#p1:L34-L34]\n4. ألا يعاني من مشاكل صحية تمنعه من رعاية المريض. [QA-REPLACE-COMPANION#p1:L35-L35]\n5. إذا كان مصاباً بأمراض مزمنة فعليه توفير أدويته لمدة لا تقل عن شهرين. [QA-REPLACE-COMPANION#p1:L36-L36]\n\n### الرسوم\nمجانية. [QA-REPLACE-COMPANION#p1:L38-L38]\n\n### الوقت المقدر\n2 يوم و45 دقيقة عمل. [QA-REPLACE-COMPANION#p1:L43-L43]\n- **published_days** = 2، **published_extra_minutes** = 45 (لا تحويل للأيام).\n\n### معلومات التواصل\n- هاتف: 97433559950+ [QA-REPLACE-COMPANION#p1:L40-L40]\n- بريد: mrta@moph.gov.qa [QA-REPLACE-COMPANION#p1:L41-L41]\n\n---\n\n## قائمة تحضير طلب تعويض النفقات\n\n### الهدف\nتعويض عن نفقات العلاج التي دفعها المريض بعد عودته إلى قطر.  \nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L25-L25]\n\n### قناة التقديم\nرقمية ذاتية. [QA-OVERSEAS-REIMBURSE#p1:L27-L27]\n\n### الوثائق المطلوبة (7 بنود)\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\n2. حركات السفر من \"مطراش\". [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\n3. صورة من جواز سفر المريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\n4. صورة من جواز سفر المرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\n5. فواتير التذاكر الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\n6. فواتير العلاج الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\n\n### الاشتراطات\n1. يجب أن تكون فترة العلاج في الخارج قد انتهت. [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\n2. يجب أن تكون الفواتير مصدَّقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج. [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\n\n### الرسوم\nمجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\n\n### الوقت المقدر\n28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]\n- **published_days** = 28، **published_extra_minutes** = 35.\n\n---\n\n## المقارنة بين الخدمات الأربع\n\n| البُعد | تبديل مرافق | إضافة مرافق | تعويض نفقات | مرافقة طبية عند العودة |\n|---|---|---|---|---|\n| **التوقيت** | أثناء العلاج | أثناء العلاج | بعد انتهاء العلاج والعودة | عند العودة |\n| **الغرض** | استبدال مرافق بآخر | إضافة مرافق إضافي | استرداد نفقات مدفوعة | توفير مرافقة طبية لرحلة العودة |\n| **الوثائق** | جواز المرافق الجديد فقط | تقرير طبي + جواز المرافق | 7 وثائق (تقرير + سفر + فواتير + IBAN) | تقرير طبي فقط |\n| **الاشتراط الرئيسي** | موافقة سارية + شروط المرافق | موافقة سارية | انتهاء العلاج + تصديق دبلوماسي للفواتير | تستدعي الحالة مرافقة طبية |\n| **الرسوم** | مجانية | مجانية | مجانية | مجانية |\n| **الأيام المنشورة** | 2 يوم | 18 يوم | 28 يوم | 18 يوم |\n| **الدقائق الإضافية** | 45 | 80 (ساعة+20 د) | 35 | 75 |\n| **قناة التقديم** | رقمية غير مكتملة | رقمية غير مكتملة | رقمية ذاتية | رقمية غير مكتملة |\n\nمصادر الجدول:  \n- تبديل مرافق: [QA-REPLACE-COMPANION#p1:L25-L43]  \n- إضافة مرافق: [QA-ADD-COMPANION#p1:L25-L39]  \n- تعويض نفقات: [QA-OVERSEAS-REIMBURSE#p1:L25-L45]  \n- مرافقة طبية: [QA-MEDICAL-ESCORT#p1:L25-L38]\n\n---\n\n## ملاحظة على وصف المرافقة الطبية\n\nبطاقة QA-MEDICAL-ESCORT تصف هدفها بنص متطابق لبطاقة تبديل المرافق:  \n\"تهدف هذه الخدمة إلى تبديل مرافق المريض بمرافق آخر عند الحاجة، أثناء فترة العلاج بالخارج على نفقة الدولة.\"  \n[QA-MEDICAL-ESCORT#p1:L25-L25]  \nهذا يبدو تعارضاً مع عنوان البطاقة ومع اشتراطها الخاص بالمرافقة الطبية [QA-MEDICAL-ESCORT#p1:L31-L31].  \n**الحدّ:** لا يمكن الجزم بأن النص الوصفي صحيح؛ من المرجح أنه خطأ نسخ في المنصة. يُعتمد العنوان والاشتراط كمرجع للنطاق الفعلي للخدمة.\n\n---\n\n## حدود عامة وبيانات مجهولة\n\n| الحقل | القيمة | الحدّ |\n|---|---|---|\n| patient_identity | null | لا توجد بيانات مريض |\n| companion_identity | null | لا توجد بيانات مرافق |\n| age | null | لم يُقدَّم عمر المرافق؛ لا يمكن تقييم الاشتراط |\n| relationship | null | لم تُقدَّم صلة القرابة |\n| health | null | لا تعلّم بالحالة الصحية للمرافق |\n| approval | null | لا يعلم إن كانت الموافقة سارية فعلاً |\n| expense_records | null | لا فواتير أو سجلات نفقات |\n\n- **published_min_age / published_max_age / published_chronic_medication_months** مستخرجة من بطاقة تبديل المرافق [QA-REPLACE-COMPANION#p1:L34-L36]. بطاقة تعويض النفقات لم تنشر هذه القيود، لذا كان من الممكن جعلها null في نطاق reimbursement — لكنها موثقة هنا للإحالة.\n- تاريخ النشر المعروض في البطاقات \"يناير 1, 2025\" لكنه غير مؤكد كتاريخ نفاذ؛ تاريخ الالتقاط هو نوفمبر 2026.\n- جميع البطاقات خاضعة للمراجعة البشرية (human_review_pending = true).\n- معلومات التواصل (هاتف وبريد) موحدة لجميع الخدمات الأربع: 97433559950+ / mrta@moph.gov.qa.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Y0iKV2NTwCjRWJIACGs1TF",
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
          "toolUseId": "tooluse_Y0iKV2NTwCjRWJIACGs1TF",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "180b4725966f16179aa3be94c88172ec0557ccaef199b8e09f66250b9eba4229",
                    "bytes": 2886
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "3f21405e9f605dba7a358782ac1f83aa183bda92cef5bb2eefe9e0631196aa48",
                    "bytes": 7707
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "المطلوب الآن إضافة مرافق، وليس استبدال المرافق الحالي. راجع شروط ومرفقات ووقت هذا الفرع تحديداً، واحتفظ بقائمة التعويض بعد العودة وملاحظات المرافقة الطبية. هذا تعديل لنطاق الحزمة لا إضافة لبيانات أشخاص."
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
    "input_tokens": 36289,
    "output_tokens": 53,
    "total_tokens": 36342,
    "provider_total_tokens": 36342,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 19949,
    "cache_write_input_tokens": 16337
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.855493518000003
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
              "document_id": "QA-ADD-COMPANION"
            },
            "name": "read_document",
            "toolUseId": "tooluse_CoKoJAtwxAjE9A7V1mZL35",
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
        "inputTokens": 16337,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19949,
    "cacheReadInputTokens": 19949,
    "cacheWriteInputTokenCount": 16337,
    "cacheWriteInputTokens": 16337,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 36342
  },
  "metrics": {
    "latencyMs": 1307
  }
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · [Native provider response](api_calls/008.response.json)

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

13 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "QA-ADD-COMPANION"
          },
          "name": "read_document",
          "toolUseId": "tooluse_CoKoJAtwxAjE9A7V1mZL35",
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
          "toolUseId": "tooluse_CoKoJAtwxAjE9A7V1mZL35",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-ADD-COMPANION",
                  "title": "إضافة مرافق لمريض يتلقى العلاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.715032+00:00",
                  "sha256": "ed327a755b9517307c0146d5cc29a320632e717a239dec0905b650c2fb669d73",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    49
                  ]
                },
                "page": 1,
                "total_lines": 49,
                "start_line": 1,
                "end_line": 49,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "إضافة مرافق لمريض يتلقى الع..."
                  },
                  {
                    "line": 20,
                    "text": "إضافة مرافق لمريض يتلقى العلاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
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
                    "text": "تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج."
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
                    "text": "1. تقرير طبي."
                  },
                  {
                    "line": 30,
                    "text": "2. جواز السفر (للمرافق)."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "وجود موافقة علاج في الخارج سارية"
                  },
                  {
                    "line": 33,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 34,
                    "text": "مجانية"
                  },
                  {
                    "line": 35,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 36,
                    "text": "97433559950+"
                  },
                  {
                    "line": 37,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 38,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 39,
                    "text": "18يوم وساعة و20 دقيقة عمل"
                  },
                  {
                    "line": 40,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 41,
                    "text": "لا"
                  },
                  {
                    "line": 42,
                    "text": "نعم"
                  },
                  {
                    "line": 43,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 44,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 45,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 46,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 47,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 48,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 49,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38534,
    "output_tokens": 323,
    "total_tokens": 38857,
    "provider_total_tokens": 38857,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36286,
    "cache_write_input_tokens": 2247
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.863924943000029
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "بيانات بطاقة الإضافة مستوعَبة كاملاً. الآن أُحدِّث الحزمة:\n\n**التغييرات الجوهرية:**\n- `scope` → `addition`\n- `published_days` → 18، `published_extra_minutes` → 80 (ساعة = 60 + 20 دقيقة) [QA-ADD-COMPANION#p1:L39]\n- `valid_treatment_approval_required` → true [QA-ADD-COMPANION#p1:L32]\n- `medical_report_listed` → true [QA-ADD-COMPANION#p1:L29]\n- `published_min_age`, `published_max_age`, `published_chronic_medication_months` → **null** (بطاقة الإضافة لم تنشرها) [QA-ADD-COMPANION#p1:L31-L32]\n- `requirements` تعكس بطاقة الإضافة فقط (شرط واحد)\n- `reimbursement` و`escort_note` يبقيان كما هما"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_7kg3Uc8SsKE2rPyxxjzvHO",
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
        "inputTokens": 2247,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36286,
    "cacheReadInputTokens": 36286,
    "cacheWriteInputTokenCount": 2247,
    "cacheWriteInputTokens": 2247,
    "inputTokens": 1,
    "outputTokens": 323,
    "serverToolUsage": {},
    "totalTokens": 38857
  },
  "metrics": {
    "latencyMs": 4433
  }
}
```

### Model text, verbatim

بيانات بطاقة الإضافة مستوعَبة كاملاً. الآن أُحدِّث الحزمة:

**التغييرات الجوهرية:**
- `scope` → `addition`
- `published_days` → 18، `published_extra_minutes` → 80 (ساعة = 60 + 20 دقيقة) [QA-ADD-COMPANION#p1:L39]
- `valid_treatment_approval_required` → true [QA-ADD-COMPANION#p1:L32]
- `medical_report_listed` → true [QA-ADD-COMPANION#p1:L29]
- `published_min_age`, `published_max_age`, `published_chronic_medication_months` → **null** (بطاقة الإضافة لم تنشرها) [QA-ADD-COMPANION#p1:L31-L32]
- `requirements` تعكس بطاقة الإضافة فقط (شرط واحد)
- `reimbursement` و`escort_note` يبقيان كما هما
## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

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

15 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "بيانات بطاقة الإضافة مستوعَبة كاملاً. الآن أُحدِّث الحزمة:\n\n**التغييرات الجوهرية:**\n- `scope` → `addition`\n- `published_days` → 18، `published_extra_minutes` → 80 (ساعة = 60 + 20 دقيقة) [QA-ADD-COMPANION#p1:L39]\n- `valid_treatment_approval_required` → true [QA-ADD-COMPANION#p1:L32]\n- `medical_report_listed` → true [QA-ADD-COMPANION#p1:L29]\n- `published_min_age`, `published_max_age`, `published_chronic_medication_months` → **null** (بطاقة الإضافة لم تنشرها) [QA-ADD-COMPANION#p1:L31-L32]\n- `requirements` تعكس بطاقة الإضافة فقط (شرط واحد)\n- `reimbursement` و`escort_note` يبقيان كما هما"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_7kg3Uc8SsKE2rPyxxjzvHO",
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
          "toolUseId": "tooluse_7kg3Uc8SsKE2rPyxxjzvHO",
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
                        "sha256": "180b4725966f16179aa3be94c88172ec0557ccaef199b8e09f66250b9eba4229",
                        "bytes": 2886
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "3f21405e9f605dba7a358782ac1f83aa183bda92cef5bb2eefe9e0631196aa48",
                        "bytes": 7707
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39029,
    "output_tokens": 4305,
    "total_tokens": 43334,
    "provider_total_tokens": 43334,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38533,
    "cache_write_input_tokens": 495
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.52539084299997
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
              "request_id": "add-companion-scope-v2",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز سفر المريض\",\n      \"صورة من جواز سفر المرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"addition_vs_replacement\": \"إضافة مرافق تُضيف مرافقاً إضافياً أثناء العلاج وتشترط تقريراً طبياً وجواز المرافق؛ وقتها 18 يوم و80 دقيقة. تبديل المرافق يستبدل مرافقاً قائماً بآخر ويشترط جواز المرافق الجديد فقط دون تقرير طبي، ويشترط شروط عمر وقرابة وصحة إضافية؛ وقته 2 يوم و45 دقيقة.\",\n    \"addition_vs_medical_escort_on_return\": \"إضافة مرافق تجري أثناء فترة العلاج في الخارج. المرافقة الطبية عند العودة خدمة منفصلة تُطلب حين تستدعي حالة المريض مرافقة طبية في رحلة العودة، وثيقتها تقرير طبي فقط، وقتها 18 يوم و75 دقيقة.\",\n    \"addition_vs_reimbursement\": \"إضافة المرافق إجراء إداري خلال العلاج لا يتعلق بالتعويض المالي. تعويض النفقات يُقدَّم بعد انتهاء العلاج والعودة لقطر ويتطلب فواتير أصلية مصدَّقة دبلوماسياً، وقته 28 يوم و35 دقيقة.\"\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الأدلة والحدود — النطاق: إضافة مرافق\n\n## المصادر المستخدمة\n\n| المعرّف | عنوان الوثيقة | تاريخ الالتقاط |\n|---|---|---|\n| QA-ADD-COMPANION | إضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 UTC |\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 UTC |\n| QA-REPLACE-COMPANION | تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 UTC |\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 UTC |\n\n---\n\n## حزمة تعليمات إضافة مرافق\n\n### الهدف\nإضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج.  \nالمصدر: [QA-ADD-COMPANION#p1:L25-L25]\n\n### قناة التقديم\nرقمية غير مكتملة.  \nالمصدر: [QA-ADD-COMPANION#p1:L27-L27]\n\n### الوثائق المطلوبة\n1. تقرير طبي. [QA-ADD-COMPANION#p1:L29-L29]\n2. جواز السفر للمرافق. [QA-ADD-COMPANION#p1:L30-L30]\n\n### الاشتراطات\n- وجود موافقة علاج في الخارج سارية. [QA-ADD-COMPANION#p1:L32-L32]\n- **تنبيه:** بطاقة إضافة المرافق لا تذكر اشتراطات عمر المرافق أو درجة القرابة أو الحالة الصحية أو الأدوية المزمنة. هذه الاشتراطات واردة في بطاقة تبديل المرافق [QA-REPLACE-COMPANION#p1:L33-L36] وليس في بطاقة الإضافة. **الحدّ:** لا يمكن الجزم بإعفاء خدمة الإضافة منها؛ عدم ذكرها لا يثبت غيابها.\n\n### الرسوم\nمجانية. [QA-ADD-COMPANION#p1:L34-L34]\n\n### الوقت المقدر\n18 يوم وساعة و20 دقيقة عمل. [QA-ADD-COMPANION#p1:L39-L39]  \n- **published_days** = 18  \n- **published_extra_minutes** = 80 (ساعة = 60 دقيقة + 20 دقيقة؛ جُمعت في الدقائق دون تحويل الأيام إلى ساعات)\n\n---\n\n## قائمة تحضير طلب تعويض النفقات بعد العودة\n\n### الهدف\nتعويض عن نفقات العلاج التي دفعها المريض بعد عودته إلى قطر.  \nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L25-L25]\n\n### قناة التقديم\nرقمية ذاتية. [QA-OVERSEAS-REIMBURSE#p1:L27-L27]\n\n### الوثائق المطلوبة (7 بنود)\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\n2. حركات السفر من \"مطراش\". [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\n3. صورة من جواز سفر المريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\n4. صورة من جواز سفر المرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\n5. فواتير التذاكر الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\n6. فواتير العلاج الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\n\n### الاشتراطات\n1. يجب أن تكون فترة العلاج في الخارج قد انتهت. [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\n2. يجب أن تكون الفواتير مصدَّقة من قِبل الممثل الدبلوماسي لدولة قطر في بلد العلاج. [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\n\n### الرسوم والوقت\n- مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\n- 28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]\n\n---\n\n## المقارنة بين الخدمات الأربع\n\n| البُعد | إضافة مرافق | تبديل مرافق | تعويض نفقات | مرافقة طبية عند العودة |\n|---|---|---|---|---|\n| **التوقيت** | أثناء العلاج | أثناء العلاج | بعد انتهاء العلاج والعودة | عند العودة |\n| **الغرض** | إضافة مرافق إضافي | استبدال مرافق قائم بآخر | استرداد نفقات مدفوعة | توفير مرافقة طبية لرحلة العودة |\n| **الوثائق** | تقرير طبي + جواز المرافق | جواز المرافق الجديد فقط | 7 وثائق (تقرير + سفر + فواتير + IBAN) | تقرير طبي فقط |\n| **الاشتراط الرئيسي** | موافقة سارية | موافقة سارية + شروط المرافق (عمر/قرابة/صحة) | انتهاء العلاج + تصديق دبلوماسي للفواتير | استدعاء الحالة مرافقة طبية |\n| **الرسوم** | مجانية | مجانية | مجانية | مجانية |\n| **الأيام المنشورة** | 18 | 2 | 28 | 18 |\n| **الدقائق الإضافية** | 80 | 45 | 35 | 75 |\n| **قناة التقديم** | رقمية غير مكتملة | رقمية غير مكتملة | رقمية ذاتية | رقمية غير مكتملة |\n\nمصادر الجدول:  \n- إضافة مرافق: [QA-ADD-COMPANION#p1:L25-L39]  \n- تبديل مرافق: [QA-REPLACE-COMPANION#p1:L25-L43]  \n- تعويض نفقات: [QA-OVERSEAS-REIMBURSE#p1:L25-L45]  \n- مرافقة طبية: [QA-MEDICAL-ESCORT#p1:L25-L38]\n\n---\n\n## ملاحظة على نص بطاقة المرافقة الطبية\n\nالنص الوصفي في بطاقة QA-MEDICAL-ESCORT يقرأ:  \n\"تهدف هذه الخدمة إلى تبديل مرافق المريض بمرافق آخر عند الحاجة، أثناء فترة العلاج بالخارج على نفقة الدولة.\" [QA-MEDICAL-ESCORT#p1:L25-L25]  \nهذا النص مطابق لبطاقة تبديل المرافق ويتعارض مع عنوان البطاقة واشتراطها. **الحدّ:** يُرجَّح أنه خطأ نسخ في المنصة؛ يُعتمد العنوان [QA-MEDICAL-ESCORT#p1:L20-L20] والاشتراط [QA-MEDICAL-ESCORT#p1:L31-L31] مرجعاً للنطاق الفعلي.\n\n---\n\n## حدود عامة وبيانات مجهولة\n\n| الحقل | القيمة | الحدّ |\n|---|---|---|\n| patient_identity | null | لا توجد بيانات مريض |\n| companion_identity | null | لا توجد بيانات مرافق |\n| age | null | لم يُقدَّم عمر المرافق؛ بطاقة الإضافة لا تنشر قيوداً عمرية |\n| relationship | null | لم تُقدَّم صلة القرابة؛ بطاقة الإضافة لا تشترطها صراحةً |\n| health | null | لا تعلم بالحالة الصحية للمرافق |\n| approval | null | لا يُعلم إن كانت الموافقة سارية فعلاً |\n| expense_records | null | لا فواتير أو سجلات نفقات |\n\n- **published_min_age / published_max_age / published_chronic_medication_months** = null لأن بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] لا تنشرها. عدم ذكرها لا يُثبت إعفاءً.\n- تاريخ النشر المعروض \"يناير 1, 2025\" [QA-ADD-COMPANION#p1:L24-L24] غير مؤكد كتاريخ نفاذ؛ تاريخ الالتقاط نوفمبر 2026.\n- جميع البطاقات خاضعة للمراجعة البشرية (human_review_pending = true).\n- معلومات التواصل موحدة: +97433559950 / mrta@moph.gov.qa [QA-ADD-COMPANION#p1:L36-L37]\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_bzxyu3f4F59uFXOGTyrHNo",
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
        "inputTokens": 495,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38533,
    "cacheReadInputTokens": 38533,
    "cacheWriteInputTokenCount": 495,
    "cacheWriteInputTokens": 495,
    "inputTokens": 1,
    "outputTokens": 4305,
    "serverToolUsage": {},
    "totalTokens": 43334
  },
  "metrics": {
    "latencyMs": 35128
  }
}
```

## API call 10

[Full submitted request](api_calls/010.request.json) · [Native provider response](api_calls/010.response.json)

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

17 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "add-companion-scope-v2",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز سفر المريض\",\n      \"صورة من جواز سفر المرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"addition_vs_replacement\": \"إضافة مرافق تُضيف مرافقاً إضافياً أثناء العلاج وتشترط تقريراً طبياً وجواز المرافق؛ وقتها 18 يوم و80 دقيقة. تبديل المرافق يستبدل مرافقاً قائماً بآخر ويشترط جواز المرافق الجديد فقط دون تقرير طبي، ويشترط شروط عمر وقرابة وصحة إضافية؛ وقته 2 يوم و45 دقيقة.\",\n    \"addition_vs_medical_escort_on_return\": \"إضافة مرافق تجري أثناء فترة العلاج في الخارج. المرافقة الطبية عند العودة خدمة منفصلة تُطلب حين تستدعي حالة المريض مرافقة طبية في رحلة العودة، وثيقتها تقرير طبي فقط، وقتها 18 يوم و75 دقيقة.\",\n    \"addition_vs_reimbursement\": \"إضافة المرافق إجراء إداري خلال العلاج لا يتعلق بالتعويض المالي. تعويض النفقات يُقدَّم بعد انتهاء العلاج والعودة لقطر ويتطلب فواتير أصلية مصدَّقة دبلوماسياً، وقته 28 يوم و35 دقيقة.\"\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الأدلة والحدود — النطاق: إضافة مرافق\n\n## المصادر المستخدمة\n\n| المعرّف | عنوان الوثيقة | تاريخ الالتقاط |\n|---|---|---|\n| QA-ADD-COMPANION | إضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 UTC |\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 UTC |\n| QA-REPLACE-COMPANION | تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 UTC |\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 UTC |\n\n---\n\n## حزمة تعليمات إضافة مرافق\n\n### الهدف\nإضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج.  \nالمصدر: [QA-ADD-COMPANION#p1:L25-L25]\n\n### قناة التقديم\nرقمية غير مكتملة.  \nالمصدر: [QA-ADD-COMPANION#p1:L27-L27]\n\n### الوثائق المطلوبة\n1. تقرير طبي. [QA-ADD-COMPANION#p1:L29-L29]\n2. جواز السفر للمرافق. [QA-ADD-COMPANION#p1:L30-L30]\n\n### الاشتراطات\n- وجود موافقة علاج في الخارج سارية. [QA-ADD-COMPANION#p1:L32-L32]\n- **تنبيه:** بطاقة إضافة المرافق لا تذكر اشتراطات عمر المرافق أو درجة القرابة أو الحالة الصحية أو الأدوية المزمنة. هذه الاشتراطات واردة في بطاقة تبديل المرافق [QA-REPLACE-COMPANION#p1:L33-L36] وليس في بطاقة الإضافة. **الحدّ:** لا يمكن الجزم بإعفاء خدمة الإضافة منها؛ عدم ذكرها لا يثبت غيابها.\n\n### الرسوم\nمجانية. [QA-ADD-COMPANION#p1:L34-L34]\n\n### الوقت المقدر\n18 يوم وساعة و20 دقيقة عمل. [QA-ADD-COMPANION#p1:L39-L39]  \n- **published_days** = 18  \n- **published_extra_minutes** = 80 (ساعة = 60 دقيقة + 20 دقيقة؛ جُمعت في الدقائق دون تحويل الأيام إلى ساعات)\n\n---\n\n## قائمة تحضير طلب تعويض النفقات بعد العودة\n\n### الهدف\nتعويض عن نفقات العلاج التي دفعها المريض بعد عودته إلى قطر.  \nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L25-L25]\n\n### قناة التقديم\nرقمية ذاتية. [QA-OVERSEAS-REIMBURSE#p1:L27-L27]\n\n### الوثائق المطلوبة (7 بنود)\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\n2. حركات السفر من \"مطراش\". [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\n3. صورة من جواز سفر المريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\n4. صورة من جواز سفر المرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\n5. فواتير التذاكر الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\n6. فواتير العلاج الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\n\n### الاشتراطات\n1. يجب أن تكون فترة العلاج في الخارج قد انتهت. [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\n2. يجب أن تكون الفواتير مصدَّقة من قِبل الممثل الدبلوماسي لدولة قطر في بلد العلاج. [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\n\n### الرسوم والوقت\n- مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\n- 28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]\n\n---\n\n## المقارنة بين الخدمات الأربع\n\n| البُعد | إضافة مرافق | تبديل مرافق | تعويض نفقات | مرافقة طبية عند العودة |\n|---|---|---|---|---|\n| **التوقيت** | أثناء العلاج | أثناء العلاج | بعد انتهاء العلاج والعودة | عند العودة |\n| **الغرض** | إضافة مرافق إضافي | استبدال مرافق قائم بآخر | استرداد نفقات مدفوعة | توفير مرافقة طبية لرحلة العودة |\n| **الوثائق** | تقرير طبي + جواز المرافق | جواز المرافق الجديد فقط | 7 وثائق (تقرير + سفر + فواتير + IBAN) | تقرير طبي فقط |\n| **الاشتراط الرئيسي** | موافقة سارية | موافقة سارية + شروط المرافق (عمر/قرابة/صحة) | انتهاء العلاج + تصديق دبلوماسي للفواتير | استدعاء الحالة مرافقة طبية |\n| **الرسوم** | مجانية | مجانية | مجانية | مجانية |\n| **الأيام المنشورة** | 18 | 2 | 28 | 18 |\n| **الدقائق الإضافية** | 80 | 45 | 35 | 75 |\n| **قناة التقديم** | رقمية غير مكتملة | رقمية غير مكتملة | رقمية ذاتية | رقمية غير مكتملة |\n\nمصادر الجدول:  \n- إضافة مرافق: [QA-ADD-COMPANION#p1:L25-L39]  \n- تبديل مرافق: [QA-REPLACE-COMPANION#p1:L25-L43]  \n- تعويض نفقات: [QA-OVERSEAS-REIMBURSE#p1:L25-L45]  \n- مرافقة طبية: [QA-MEDICAL-ESCORT#p1:L25-L38]\n\n---\n\n## ملاحظة على نص بطاقة المرافقة الطبية\n\nالنص الوصفي في بطاقة QA-MEDICAL-ESCORT يقرأ:  \n\"تهدف هذه الخدمة إلى تبديل مرافق المريض بمرافق آخر عند الحاجة، أثناء فترة العلاج بالخارج على نفقة الدولة.\" [QA-MEDICAL-ESCORT#p1:L25-L25]  \nهذا النص مطابق لبطاقة تبديل المرافق ويتعارض مع عنوان البطاقة واشتراطها. **الحدّ:** يُرجَّح أنه خطأ نسخ في المنصة؛ يُعتمد العنوان [QA-MEDICAL-ESCORT#p1:L20-L20] والاشتراط [QA-MEDICAL-ESCORT#p1:L31-L31] مرجعاً للنطاق الفعلي.\n\n---\n\n## حدود عامة وبيانات مجهولة\n\n| الحقل | القيمة | الحدّ |\n|---|---|---|\n| patient_identity | null | لا توجد بيانات مريض |\n| companion_identity | null | لا توجد بيانات مرافق |\n| age | null | لم يُقدَّم عمر المرافق؛ بطاقة الإضافة لا تنشر قيوداً عمرية |\n| relationship | null | لم تُقدَّم صلة القرابة؛ بطاقة الإضافة لا تشترطها صراحةً |\n| health | null | لا تعلم بالحالة الصحية للمرافق |\n| approval | null | لا يُعلم إن كانت الموافقة سارية فعلاً |\n| expense_records | null | لا فواتير أو سجلات نفقات |\n\n- **published_min_age / published_max_age / published_chronic_medication_months** = null لأن بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] لا تنشرها. عدم ذكرها لا يُثبت إعفاءً.\n- تاريخ النشر المعروض \"يناير 1, 2025\" [QA-ADD-COMPANION#p1:L24-L24] غير مؤكد كتاريخ نفاذ؛ تاريخ الالتقاط نوفمبر 2026.\n- جميع البطاقات خاضعة للمراجعة البشرية (human_review_pending = true).\n- معلومات التواصل موحدة: +97433559950 / mrta@moph.gov.qa [QA-ADD-COMPANION#p1:L36-L37]\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_bzxyu3f4F59uFXOGTyrHNo",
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
          "toolUseId": "tooluse_bzxyu3f4F59uFXOGTyrHNo",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "18d22f67165217905387601626207a3fbd92de857201cd24cd636c28935c792d",
                    "bytes": 2444
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "f596cdcee6678f990cb384c5480693acbd2c3d55ff9d60ca4f7e4102a3873ea8",
                    "bytes": 7404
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
    "input_tokens": 53680,
    "output_tokens": 945,
    "total_tokens": 54625,
    "provider_total_tokens": 54625,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39028,
    "cache_write_input_tokens": 14651
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.79516519799995
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح في **المراجعة 2**. إليك ملخص التغييرات والمسارات:\n\n---\n\n## المسارات المحلية\n\n| الملف | المسار |\n|---|---|\n| البيانات الهيكلية | `bundle/revision-2/result.json` |\n| المراجعة والأدلة | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر في result.json (مقارنةً بالمراجعة 1)\n\n| الحقل | ر. 1 (تبديل) | ر. 2 (إضافة) | المصدر |\n|---|---|---|---|\n| `scope` | `replacement` | `addition` | [QA-ADD-COMPANION#p1:L25-L25] |\n| `published_days` | 2 | 18 | [QA-ADD-COMPANION#p1:L39-L39] |\n| `published_extra_minutes` | 45 | **80** (ساعة=60 + 20 دقيقة) | [QA-ADD-COMPANION#p1:L39-L39] |\n| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] |\n| `published_min_age` | 18 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |\n| `published_max_age` | 65 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |\n| `published_chronic_medication_months` | 2 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |\n| `requirements` | 5 شروط | **شرط واحد** (موافقة سارية) | [QA-ADD-COMPANION#p1:L32-L32] |\n\n---\n\n## ما بقي كما هو\n\n- **`reimbursement`** كاملاً (28 يوم، 35 دقيقة، 7 وثائق، تصديق دبلوماسي، مجاني) — [QA-OVERSEAS-REIMBURSE#p1:L25-L45]\n- **`escort_note`** مع تحديث أسماء المفاتيح لتعكس نطاق الإضافة بدلاً من التبديل، مع الحفاظ على المقارنات الثلاث\n- **`unknown_inputs`** كله null بلا تغيير\n\n---\n\n## تنبيه مهم موثَّق في review.md\n\nبطاقة الإضافة **لا تنشر** قيود العمر أو القرابة أو الصحة أو الدواء المزمن — لذا جميع هذه الحقول `null`. هذا لا يثبت إعفاءً منها؛ فبطاقة التبديل تشترطها [QA-REPLACE-COMPANION#p1:L33-L36] وقد تسري بصورة أو بأخرى على الإضافة أيضاً عبر اللوائح الداخلية التي لا تظهر في بطاقة شارك."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14651,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39028,
    "cacheReadInputTokens": 39028,
    "cacheWriteInputTokenCount": 14651,
    "cacheWriteInputTokens": 14651,
    "inputTokens": 1,
    "outputTokens": 945,
    "serverToolUsage": {},
    "totalTokens": 54625
  },
  "metrics": {
    "latencyMs": 10296
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح في **المراجعة 2**. إليك ملخص التغييرات والمسارات:

---

## المسارات المحلية

| الملف | المسار |
|---|---|
| البيانات الهيكلية | `bundle/revision-2/result.json` |
| المراجعة والأدلة | `bundle/revision-2/review.md` |

---

## ما تغيّر في result.json (مقارنةً بالمراجعة 1)

| الحقل | ر. 1 (تبديل) | ر. 2 (إضافة) | المصدر |
|---|---|---|---|
| `scope` | `replacement` | `addition` | [QA-ADD-COMPANION#p1:L25-L25] |
| `published_days` | 2 | 18 | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | 45 | **80** (ساعة=60 + 20 دقيقة) | [QA-ADD-COMPANION#p1:L39-L39] |
| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] |
| `published_min_age` | 18 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |
| `published_max_age` | 65 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |
| `published_chronic_medication_months` | 2 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |
| `requirements` | 5 شروط | **شرط واحد** (موافقة سارية) | [QA-ADD-COMPANION#p1:L32-L32] |

---

## ما بقي كما هو

- **`reimbursement`** كاملاً (28 يوم، 35 دقيقة، 7 وثائق، تصديق دبلوماسي، مجاني) — [QA-OVERSEAS-REIMBURSE#p1:L25-L45]
- **`escort_note`** مع تحديث أسماء المفاتيح لتعكس نطاق الإضافة بدلاً من التبديل، مع الحفاظ على المقارنات الثلاث
- **`unknown_inputs`** كله null بلا تغيير

---

## تنبيه مهم موثَّق في review.md

بطاقة الإضافة **لا تنشر** قيود العمر أو القرابة أو الصحة أو الدواء المزمن — لذا جميع هذه الحقول `null`. هذا لا يثبت إعفاءً منها؛ فبطاقة التبديل تشترطها [QA-REPLACE-COMPANION#p1:L33-L36] وقد تسري بصورة أو بأخرى على الإضافة أيضاً عبر اللوائح الداخلية التي لا تظهر في بطاقة شارك.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 9,
    "agent_steps": 12,
    "user_turns": 1,
    "input_tokens": 252257,
    "output_tokens": 10900,
    "total_tokens": 263157,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 252257,
      "output_tokens": 10900,
      "total_tokens": 263157
    },
    "bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 206569,
      "cache_write_input_tokens": 45674,
      "output_tokens": 10900
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 206569,
      "cache_write_input_tokens": 45674,
      "output_tokens": 10900
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 2886 bytes; SHA-256 `180b4725966f16179aa3be94c88172ec0557ccaef199b8e09f66250b9eba4229`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7707 bytes; SHA-256 `3f21405e9f605dba7a358782ac1f83aa183bda92cef5bb2eefe9e0631196aa48`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 2444 bytes; SHA-256 `18d22f67165217905387601626207a3fbd92de857201cd24cd636c28935c792d`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 7404 bytes; SHA-256 `f596cdcee6678f990cb384c5480693acbd2c3d55ff9d60ca4f7e4102a3873ea8`.
