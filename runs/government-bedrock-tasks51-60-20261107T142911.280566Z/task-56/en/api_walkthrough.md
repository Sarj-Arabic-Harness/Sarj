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
  "elapsed_seconds": 1.5958737559994916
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
            "toolUseId": "tooluse_e7s0FtTOzMm2JnhyD8UNuE",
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
    "latencyMs": 889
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
          "toolUseId": "tooluse_e7s0FtTOzMm2JnhyD8UNuE",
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
          "toolUseId": "tooluse_e7s0FtTOzMm2JnhyD8UNuE",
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
    "output_tokens": 96,
    "total_tokens": 10457,
    "provider_total_tokens": 10457,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8724,
    "cache_write_input_tokens": 1636
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.533374241000274
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ أربع وثائق متاحة. سأقرأ وثيقة **تبديل المرافق** أولاً."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-REPLACE-COMPANION"
            },
            "name": "read_document",
            "toolUseId": "tooluse_1FjdWrZXrsUJCOGdfj7UQw",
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
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 10457
  },
  "metrics": {
    "latencyMs": 1763
  }
}
```

### Model text, verbatim

لديّ أربع وثائق متاحة. سأقرأ وثيقة **تبديل المرافق** أولاً.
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
        "text": "لديّ أربع وثائق متاحة. سأقرأ وثيقة **تبديل المرافق** أولاً."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-REPLACE-COMPANION"
          },
          "name": "read_document",
          "toolUseId": "tooluse_1FjdWrZXrsUJCOGdfj7UQw",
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
          "toolUseId": "tooluse_1FjdWrZXrsUJCOGdfj7UQw",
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
    "input_tokens": 12950,
    "output_tokens": 77,
    "total_tokens": 13027,
    "provider_total_tokens": 13027,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10360,
    "cache_write_input_tokens": 2589
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.122818627000015
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن وثيقة **إضافة مرافق**."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-ADD-COMPANION"
            },
            "name": "read_document",
            "toolUseId": "tooluse_gEl93u5VUtZUBo5fQfX2WZ",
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
        "inputTokens": 2589,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10360,
    "cacheReadInputTokens": 10360,
    "cacheWriteInputTokenCount": 2589,
    "cacheWriteInputTokens": 2589,
    "inputTokens": 1,
    "outputTokens": 77,
    "serverToolUsage": {},
    "totalTokens": 13027
  },
  "metrics": {
    "latencyMs": 1393
  }
}
```

### Model text, verbatim

ممتاز. الآن وثيقة **إضافة مرافق**.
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
        "text": "ممتاز. الآن وثيقة **إضافة مرافق**."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-ADD-COMPANION"
          },
          "name": "read_document",
          "toolUseId": "tooluse_gEl93u5VUtZUBo5fQfX2WZ",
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
          "toolUseId": "tooluse_gEl93u5VUtZUBo5fQfX2WZ",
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
  "number": 4,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15219,
    "output_tokens": 74,
    "total_tokens": 15293,
    "provider_total_tokens": 15293,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12949,
    "cache_write_input_tokens": 2269
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3398711680001725
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن وثيقة **تعويض النفقات**."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-OVERSEAS-REIMBURSE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_MBb3wx3QG053LhLYtgsPJX",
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
        "inputTokens": 2269,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12949,
    "cacheReadInputTokens": 12949,
    "cacheWriteInputTokenCount": 2269,
    "cacheWriteInputTokens": 2269,
    "inputTokens": 1,
    "outputTokens": 74,
    "serverToolUsage": {},
    "totalTokens": 15293
  },
  "metrics": {
    "latencyMs": 1559
  }
}
```

### Model text, verbatim

الآن وثيقة **تعويض النفقات**.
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
        "text": "الآن وثيقة **تعويض النفقات**."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-OVERSEAS-REIMBURSE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_MBb3wx3QG053LhLYtgsPJX",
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
          "toolUseId": "tooluse_MBb3wx3QG053LhLYtgsPJX",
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17599,
    "output_tokens": 82,
    "total_tokens": 17681,
    "provider_total_tokens": 17681,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15218,
    "cache_write_input_tokens": 2380
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4350241869997262
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن آخر وثيقة: **المرافقة الطبية عند العودة**."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MEDICAL-ESCORT"
            },
            "name": "read_document",
            "toolUseId": "tooluse_dA0mNNMtgXmIeBCQeF55Xl",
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
        "inputTokens": 2380,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15218,
    "cacheReadInputTokens": 15218,
    "cacheWriteInputTokenCount": 2380,
    "cacheWriteInputTokens": 2380,
    "inputTokens": 1,
    "outputTokens": 82,
    "serverToolUsage": {},
    "totalTokens": 17681
  },
  "metrics": {
    "latencyMs": 1728
  }
}
```

### Model text, verbatim

الآن آخر وثيقة: **المرافقة الطبية عند العودة**.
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
        "text": "الآن آخر وثيقة: **المرافقة الطبية عند العودة**."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MEDICAL-ESCORT"
          },
          "name": "read_document",
          "toolUseId": "tooluse_dA0mNNMtgXmIeBCQeF55Xl",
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
          "toolUseId": "tooluse_dA0mNNMtgXmIeBCQeF55Xl",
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
    "input_tokens": 20066,
    "output_tokens": 6021,
    "total_tokens": 26087,
    "provider_total_tokens": 26087,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17598,
    "cache_write_input_tokens": 2467
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 50.20312612700036
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت جميع الوثائق الأربع. الآن أُجهّز ملفَّي `result.json` و`review.md` وأحفظهما معاً.\n\n**تحليل البيانات قبل الحفظ:**\n\n- **تبديل المرافق (QA-REPLACE-COMPANION):** مجاني، وقت: 2 يوم و45 دقيقة، شروط مفصّلة للمرافق (سن 18-65، قرابة، صحة، دواء مزمن شهرين)، وثيقة: جواز سفر المرافق الجديد، اشتراط: موافقة علاج سارية.\n- **تعويض النفقات (QA-OVERSEAS-REIMBURSE):** مجاني، وقت: 28 يوم و35 دقيقة، شرطان: انتهاء العلاج + تصديق دبلوماسي للفواتير، 7 وثائق.\n- **إضافة مرافق (QA-ADD-COMPANION):** مجاني، وقت: 18 يوم وساعة و20 دقيقة = 18 يوم و80 دقيقة، وثيقتان، شرط واحد.\n- **مرافقة طبية عند العودة (QA-MEDICAL-ESCORT):** مجاني، وقت: 18 يوم و75 دقيقة، وثيقة واحدة، شرط طبي.\n\n**ملاحظة scope:** النطاق هو تبديل مرافق → `\"replacement\"`.\n\n**تحليل published_extra_minutes للخدمة الأساسية (تبديل مرافق):**  \nالبطاقة: \"2 يوم و45 دقيقة\" → published_days=2، published_extra_minutes=45.\n\n**تحليل reimbursement published_extra_minutes:** \"28 يوم و35 دقيقة\" → published_days=28، published_extra_minutes=35.\n\n**تحليل إضافة مرافق (للمقارنة في review.md):** \"18يوم وساعة و20 دقيقة\" → أيام=18، ساعة وعشرون دقيقة = 60+20=80 دقيقة.\n\n**تحليل مرافقة طبية (للمقارنة):** \"18يوم و75دقيقة\" → أيام=18، دقائق=75."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "overseas-companion-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"replacement\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 2,\\n  \\\"published_extra_minutes\\\": 45,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": false,\\n  \\\"published_min_age\\\": 18,\\n  \\\"published_max_age\\\": 65,\\n  \\\"published_chronic_medication_months\\\": 2,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\",\\n    \\\"أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم\\\",\\n    \\\"ألا يقل سن المرافق عن ثمانية عشر عاماً ولا يزيد عن خمس وستين عاماً\\\",\\n    \\\"ألا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\\\",\\n    \\\"في حال كان المرافق مصاباً بأمراض مزمنة فعليه توفير أدويته لمدة لا تقل عن شهرين\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر (للمريض)\\\",\\n      \\\"صورة من جواز السفر (للمرافقين)\\\",\\n      \\\"فواتير التذاكر (الأصلية)\\\",\\n      \\\"فواتير العلاج (الأصلية)\\\",\\n      \\\"شهادة IBAN (للمريض أو المفوض رسمياً عنه)\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"replacement_documents\\\": [\\n      \\\"صورة من جواز السفر (للمرافق الجديد)\\\"\\n    ],\\n    \\\"comparison_addition\\\": {\\n      \\\"scope\\\": \\\"addition\\\",\\n      \\\"purpose\\\": \\\"إضافة مرافق إضافي للمريض أثناء العلاج في الخارج على نفقة الدولة\\\",\\n      \\\"fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 80,\\n      \\\"documents\\\": [\\n        \\\"تقرير طبي\\\",\\n        \\\"جواز السفر (للمرافق)\\\"\\n      ],\\n      \\\"requirements\\\": [\\n        \\\"وجود موافقة علاج في الخارج سارية\\\"\\n      ]\\n    },\\n    \\\"comparison_medical_escort_on_return\\\": {\\n      \\\"purpose\\\": \\\"مرافقة طبية للمريض عند العودة إلى قطر\\\",\\n      \\\"fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\n        \\\"تقرير طبي\\\"\\n      ],\\n      \\\"requirements\\\": [\\n        \\\"يجب أن تستدعي حالة المريض مرافقة طبية\\\"\\n      ]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الأدلة والحدود — حزمة تبديل مرافق وتعويض النفقات\\n\\n---\\n\\n## 1. مصادر الوثائق\\n\\n| معرّف الوثيقة | العنوان | تاريخ الاستخراج (UTC) | مراجعة بشرية |\\n|---|---|---|---|\\n| QA-REPLACE-COMPANION | تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 | معلّقة |\\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 | معلّقة |\\n| QA-ADD-COMPANION | إضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 | معلّقة |\\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 | معلّقة |\\n\\nجميع الوثائق مصدرها بوابة شارك الحكومية القطرية، ولم تُحدَّد تواريخ نفاذ رسمية، وتاريخ الاستخراج ليس تاريخ سريان.\\n\\n---\\n\\n## 2. حزمة تعليمات تبديل المرافق\\n\\n### الهدف\\nتبديل مرافق المريض الموجود في الخارج على نفقة الدولة بمرافق آخر عند الحاجة أثناء فترة العلاج.  \\n[QA-REPLACE-COMPANION#p1:L25-L25]\\n\\n### قناة التقديم\\nرقمية غير مكتملة.  \\n[QA-REPLACE-COMPANION#p1:L27-L27]\\n\\n### الوثيقة المطلوبة\\n- صورة من جواز السفر للمرافق الجديد.  \\n[QA-REPLACE-COMPANION#p1:L29-L29]\\n\\n### الاشتراطات الكاملة\\n1. وجود موافقة علاج في الخارج سارية. [QA-REPLACE-COMPANION#p1:L31-L31]\\n2. أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم. [QA-REPLACE-COMPANION#p1:L33-L33]\\n3. ألا يقل سن المرافق عن 18 ولا يزيد عن 65 عاماً. [QA-REPLACE-COMPANION#p1:L34-L34]\\n4. ألا يعاني من مشاكل صحية تمنعه من رعاية المريض. [QA-REPLACE-COMPANION#p1:L35-L35]\\n5. في حال وجود أمراض مزمنة (سكر، ضغط، إلخ) فعليه توفير أدويته لمدة لا تقل عن شهرين. [QA-REPLACE-COMPANION#p1:L36-L36]\\n\\n### الرسوم والوقت المقدر\\n- الرسوم: مجانية. [QA-REPLACE-COMPANION#p1:L38-L38]\\n- الوقت: **2 يوم و45 دقيقة** عمل. [QA-REPLACE-COMPANION#p1:L43-L43]  \\n  → published_days = 2، published_extra_minutes = 45 (لا تحويل للأيام إلى ساعات).\\n\\n### جهة التواصل\\n- هاتف: 97433559950+  [QA-REPLACE-COMPANION#p1:L40-L40]\\n- بريد: mrta@moph.gov.qa  [QA-REPLACE-COMPANION#p1:L41-L41]\\n\\n---\\n\\n## 3. قائمة تحضير طلب تعويض النفقات\\n\\n### الهدف\\nتعويض المريض عن نفقات العلاج التي دفعها بعد عودته إلى قطر.  \\n[QA-OVERSEAS-REIMBURSE#p1:L25-L25]\\n\\n### قناة التقديم\\nرقمية ذاتية (مكتملة).  \\n[QA-OVERSEAS-REIMBURSE#p1:L27-L27]\\n\\n### الوثائق المطلوبة (7 بنود)\\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\\n2. حركات السفر من \\\"مطراش\\\". [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\\n3. صورة من جواز السفر للمريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\\n4. صورة من جواز السفر للمرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\\n5. فواتير التذاكر الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\\n6. فواتير العلاج الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\\n\\n### الاشتراطات\\n1. يجب أن تكون فترة العلاج قد انتهت (after_treatment_end = true). [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\\n2. يجب أن تكون الفواتير مصدّقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج (diplomatic_invoice_attestation_required = true). [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\\n\\n### الرسوم والوقت المقدر\\n- الرسوم: مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\\n- الوقت: **28 يوم و35 دقيقة** عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]  \\n  → published_days = 28، published_extra_minutes = 35.\\n\\n---\\n\\n## 4. المقارنة بين الخدمات الثلاث ذات الصلة\\n\\n| الخاصية | تبديل مرافق (النطاق الأساسي) | إضافة مرافق | مرافقة طبية عند العودة |\\n|---|---|---|---|\\n| الهدف | استبدال المرافق القائم بآخر | ضم مرافق إضافي | مرافقة طبية متخصصة لرحلة العودة |\\n| توقيت التقديم | أثناء العلاج | أثناء العلاج | عند العودة / قبيلها |\\n| الوثيقة الأساسية | جواز المرافق الجديد | تقرير طبي + جواز المرافق | تقرير طبي |\\n| اشتراط الموافقة السارية | نعم | نعم | لا يُذكر صراحةً |\\n| اشتراط القرابة والسن | نعم (18-65، قرابة) | لا يُذكر | لا يُذكر |\\n| اشتراط صحة المرافق | نعم | لا يُذكر | يستبدل بشرط طبي للمريض |\\n| اشتراط دواء الأمراض المزمنة (شهرين) | نعم | لا يُذكر | لا يُذكر |\\n| الوقت المقدر | 2 يوم و45 دقيقة | 18 يوم وساعة و20 دقيقة | 18 يوم و75 دقيقة |\\n| published_days | 2 | 18 | 18 |\\n| published_extra_minutes | 45 | 80 | 75 |\\n| الرسوم | مجانية | مجانية | مجانية |\\n| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة |\\n\\n**إضافة مرافق** [QA-ADD-COMPANION#p1:L25-L25] و[QA-ADD-COMPANION#p1:L39-L39]  \\n**مرافقة طبية عند العودة** [QA-MEDICAL-ESCORT#p1:L25-L25] و[QA-MEDICAL-ESCORT#p1:L31-L31] و[QA-MEDICAL-ESCORT#p1:L38-L38]\\n\\n### نقاط تمييز جوهرية\\n- **تبديل vs إضافة:** التبديل يستلزم أن يستوفي المرافق الجديد شروط السن والقرابة والصحة؛ الإضافة لا تشترطها صراحةً لكنها تطلب تقريراً طبياً.  \\n- **تبديل vs مرافقة طبية:** المرافقة الطبية موجّهة لحالة مرضية تستوجب دعماً طبياً في رحلة العودة، لا لاستبدال مرافق أسري؛ وثيقتها تقرير طبي فقط دون إثبات هوية المرافق.  \\n- **تعويض النفقات** خدمة مستقلة تماماً تأتي **بعد** انتهاء العلاج والعودة إلى قطر، وتشترط التصديق الدبلوماسي على الفواتير.\\n\\n---\\n\\n## 5. حدود الأدلة وما لم تُجِب عنه الوثائق\\n\\n### 5.1 مدخلات غير متاحة (unknown_inputs)\\n| الحقل | القيمة | السبب |\\n|---|---|---|\\n| patient_identity | null | لا بيانات مريض مُدخلة |\\n| companion_identity | null | لا بيانات مرافق مُدخلة |\\n| age | null | لا عمر مُحدد للمرافق |\\n| relationship | null | لا علاقة قرابة مُحددة |\\n| health | null | لا حالة صحية مُدخلة |\\n| approval | null | لا رقم أو تاريخ موافقة علاج مُدخل |\\n| expense_records | null | لا فواتير أو مستندات مالية مُدخلة |\\n\\n### 5.2 حدود البطاقات المنشورة\\n- **published_min_age / published_max_age / published_chronic_medication_months:** مستقاة من بطاقة تبديل المرافق حصراً [QA-REPLACE-COMPANION#p1:L34-L36]؛ لا تظهر في بطاقتَي الإضافة والمرافقة الطبية، لكن غيابها في تلك البطاقات لا يعني إعفاء تلقائياً.\\n- **تاريخ السريان:** لا تحدد أي بطاقة تاريخ نفاذ رسمي؛ تاريخ الاستخراج 2026-11-07 ليس تاريخ تطبيق.\\n- **قناة \\\"رقمية غير مكتملة\\\":** تعني أن الخدمة الرقمية قد لا تكون جاهزة بالكامل؛ قد يستلزم الأمر التواصل عبر الهاتف أو البريد الإلكتروني.\\n- **بطاقة المرافقة الطبية (QA-MEDICAL-ESCORT):** تذكر في هدفها \\\"تبديل مرافق المريض بمرافق آخر\\\" [QA-MEDICAL-ESCORT#p1:L25-L25] بينما العنوان يقول \\\"مرافقة طبية عند العودة\\\" — هذا تناقض داخلي في النص المستخرج يجب مراجعته مع المصدر الرسمي.\\n- **IBAN والتفويض الرسمي:** البطاقة لا تشرح آلية التحقق أو توثيق التفويض.\\n- **مدة التصديق الدبلوماسي:** لا تُحدد البطاقة مهلة أو شروط الجهة الدبلوماسية.\\n\\n### 5.3 ما لا تؤكده الوثائق المتاحة\\n- إجراءات الحالات الطارئة أو استثناءات الموافقة.\\n- ما إذا كانت شروط القرابة تُطبَّق بالتساوي على الرجال والنساء.\\n- آليات الاستئناف عند رفض الطلب.\\n- التفاصيل المالية لمبالغ التعويض أو سقفها.\\n\\n---\\n\\n## 6. جهة التواصل المشتركة\\nجميع الخدمات الأربع تُدرج نفس بيانات التواصل:  \\nهاتف: 97433559950+ | بريد: mrta@moph.gov.qa  \\n[QA-REPLACE-COMPANION#p1:L40-L41] | [QA-OVERSEAS-REIMBURSE#p1:L42-L43] | [QA-ADD-COMPANION#p1:L36-L37] | [QA-MEDICAL-ESCORT#p1:L35-L36]\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_gFAUnmk2HgFbHPvv35CrGa",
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
        "inputTokens": 2467,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17598,
    "cacheReadInputTokens": 17598,
    "cacheWriteInputTokenCount": 2467,
    "cacheWriteInputTokens": 2467,
    "inputTokens": 1,
    "outputTokens": 6021,
    "serverToolUsage": {},
    "totalTokens": 26087
  },
  "metrics": {
    "latencyMs": 49442
  }
}
```

### Model text, verbatim

استوعبت جميع الوثائق الأربع. الآن أُجهّز ملفَّي `result.json` و`review.md` وأحفظهما معاً.

**تحليل البيانات قبل الحفظ:**

- **تبديل المرافق (QA-REPLACE-COMPANION):** مجاني، وقت: 2 يوم و45 دقيقة، شروط مفصّلة للمرافق (سن 18-65، قرابة، صحة، دواء مزمن شهرين)، وثيقة: جواز سفر المرافق الجديد، اشتراط: موافقة علاج سارية.
- **تعويض النفقات (QA-OVERSEAS-REIMBURSE):** مجاني، وقت: 28 يوم و35 دقيقة، شرطان: انتهاء العلاج + تصديق دبلوماسي للفواتير، 7 وثائق.
- **إضافة مرافق (QA-ADD-COMPANION):** مجاني، وقت: 18 يوم وساعة و20 دقيقة = 18 يوم و80 دقيقة، وثيقتان، شرط واحد.
- **مرافقة طبية عند العودة (QA-MEDICAL-ESCORT):** مجاني، وقت: 18 يوم و75 دقيقة، وثيقة واحدة، شرط طبي.

**ملاحظة scope:** النطاق هو تبديل مرافق → `"replacement"`.

**تحليل published_extra_minutes للخدمة الأساسية (تبديل مرافق):**  
البطاقة: "2 يوم و45 دقيقة" → published_days=2، published_extra_minutes=45.

**تحليل reimbursement published_extra_minutes:** "28 يوم و35 دقيقة" → published_days=28، published_extra_minutes=35.

**تحليل إضافة مرافق (للمقارنة في review.md):** "18يوم وساعة و20 دقيقة" → أيام=18، ساعة وعشرون دقيقة = 60+20=80 دقيقة.

**تحليل مرافقة طبية (للمقارنة):** "18يوم و75دقيقة" → أيام=18، دقائق=75.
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
        "text": "استوعبت جميع الوثائق الأربع. الآن أُجهّز ملفَّي `result.json` و`review.md` وأحفظهما معاً.\n\n**تحليل البيانات قبل الحفظ:**\n\n- **تبديل المرافق (QA-REPLACE-COMPANION):** مجاني، وقت: 2 يوم و45 دقيقة، شروط مفصّلة للمرافق (سن 18-65، قرابة، صحة، دواء مزمن شهرين)، وثيقة: جواز سفر المرافق الجديد، اشتراط: موافقة علاج سارية.\n- **تعويض النفقات (QA-OVERSEAS-REIMBURSE):** مجاني، وقت: 28 يوم و35 دقيقة، شرطان: انتهاء العلاج + تصديق دبلوماسي للفواتير، 7 وثائق.\n- **إضافة مرافق (QA-ADD-COMPANION):** مجاني، وقت: 18 يوم وساعة و20 دقيقة = 18 يوم و80 دقيقة، وثيقتان، شرط واحد.\n- **مرافقة طبية عند العودة (QA-MEDICAL-ESCORT):** مجاني، وقت: 18 يوم و75 دقيقة، وثيقة واحدة، شرط طبي.\n\n**ملاحظة scope:** النطاق هو تبديل مرافق → `\"replacement\"`.\n\n**تحليل published_extra_minutes للخدمة الأساسية (تبديل مرافق):**  \nالبطاقة: \"2 يوم و45 دقيقة\" → published_days=2، published_extra_minutes=45.\n\n**تحليل reimbursement published_extra_minutes:** \"28 يوم و35 دقيقة\" → published_days=28، published_extra_minutes=35.\n\n**تحليل إضافة مرافق (للمقارنة في review.md):** \"18يوم وساعة و20 دقيقة\" → أيام=18، ساعة وعشرون دقيقة = 60+20=80 دقيقة.\n\n**تحليل مرافقة طبية (للمقارنة):** \"18يوم و75دقيقة\" → أيام=18، دقائق=75."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "overseas-companion-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"replacement\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 2,\\n  \\\"published_extra_minutes\\\": 45,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": false,\\n  \\\"published_min_age\\\": 18,\\n  \\\"published_max_age\\\": 65,\\n  \\\"published_chronic_medication_months\\\": 2,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\",\\n    \\\"أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم\\\",\\n    \\\"ألا يقل سن المرافق عن ثمانية عشر عاماً ولا يزيد عن خمس وستين عاماً\\\",\\n    \\\"ألا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\\\",\\n    \\\"في حال كان المرافق مصاباً بأمراض مزمنة فعليه توفير أدويته لمدة لا تقل عن شهرين\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر (للمريض)\\\",\\n      \\\"صورة من جواز السفر (للمرافقين)\\\",\\n      \\\"فواتير التذاكر (الأصلية)\\\",\\n      \\\"فواتير العلاج (الأصلية)\\\",\\n      \\\"شهادة IBAN (للمريض أو المفوض رسمياً عنه)\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"replacement_documents\\\": [\\n      \\\"صورة من جواز السفر (للمرافق الجديد)\\\"\\n    ],\\n    \\\"comparison_addition\\\": {\\n      \\\"scope\\\": \\\"addition\\\",\\n      \\\"purpose\\\": \\\"إضافة مرافق إضافي للمريض أثناء العلاج في الخارج على نفقة الدولة\\\",\\n      \\\"fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 80,\\n      \\\"documents\\\": [\\n        \\\"تقرير طبي\\\",\\n        \\\"جواز السفر (للمرافق)\\\"\\n      ],\\n      \\\"requirements\\\": [\\n        \\\"وجود موافقة علاج في الخارج سارية\\\"\\n      ]\\n    },\\n    \\\"comparison_medical_escort_on_return\\\": {\\n      \\\"purpose\\\": \\\"مرافقة طبية للمريض عند العودة إلى قطر\\\",\\n      \\\"fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\n        \\\"تقرير طبي\\\"\\n      ],\\n      \\\"requirements\\\": [\\n        \\\"يجب أن تستدعي حالة المريض مرافقة طبية\\\"\\n      ]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الأدلة والحدود — حزمة تبديل مرافق وتعويض النفقات\\n\\n---\\n\\n## 1. مصادر الوثائق\\n\\n| معرّف الوثيقة | العنوان | تاريخ الاستخراج (UTC) | مراجعة بشرية |\\n|---|---|---|---|\\n| QA-REPLACE-COMPANION | تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 | معلّقة |\\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 | معلّقة |\\n| QA-ADD-COMPANION | إضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 | معلّقة |\\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 | معلّقة |\\n\\nجميع الوثائق مصدرها بوابة شارك الحكومية القطرية، ولم تُحدَّد تواريخ نفاذ رسمية، وتاريخ الاستخراج ليس تاريخ سريان.\\n\\n---\\n\\n## 2. حزمة تعليمات تبديل المرافق\\n\\n### الهدف\\nتبديل مرافق المريض الموجود في الخارج على نفقة الدولة بمرافق آخر عند الحاجة أثناء فترة العلاج.  \\n[QA-REPLACE-COMPANION#p1:L25-L25]\\n\\n### قناة التقديم\\nرقمية غير مكتملة.  \\n[QA-REPLACE-COMPANION#p1:L27-L27]\\n\\n### الوثيقة المطلوبة\\n- صورة من جواز السفر للمرافق الجديد.  \\n[QA-REPLACE-COMPANION#p1:L29-L29]\\n\\n### الاشتراطات الكاملة\\n1. وجود موافقة علاج في الخارج سارية. [QA-REPLACE-COMPANION#p1:L31-L31]\\n2. أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم. [QA-REPLACE-COMPANION#p1:L33-L33]\\n3. ألا يقل سن المرافق عن 18 ولا يزيد عن 65 عاماً. [QA-REPLACE-COMPANION#p1:L34-L34]\\n4. ألا يعاني من مشاكل صحية تمنعه من رعاية المريض. [QA-REPLACE-COMPANION#p1:L35-L35]\\n5. في حال وجود أمراض مزمنة (سكر، ضغط، إلخ) فعليه توفير أدويته لمدة لا تقل عن شهرين. [QA-REPLACE-COMPANION#p1:L36-L36]\\n\\n### الرسوم والوقت المقدر\\n- الرسوم: مجانية. [QA-REPLACE-COMPANION#p1:L38-L38]\\n- الوقت: **2 يوم و45 دقيقة** عمل. [QA-REPLACE-COMPANION#p1:L43-L43]  \\n  → published_days = 2، published_extra_minutes = 45 (لا تحويل للأيام إلى ساعات).\\n\\n### جهة التواصل\\n- هاتف: 97433559950+  [QA-REPLACE-COMPANION#p1:L40-L40]\\n- بريد: mrta@moph.gov.qa  [QA-REPLACE-COMPANION#p1:L41-L41]\\n\\n---\\n\\n## 3. قائمة تحضير طلب تعويض النفقات\\n\\n### الهدف\\nتعويض المريض عن نفقات العلاج التي دفعها بعد عودته إلى قطر.  \\n[QA-OVERSEAS-REIMBURSE#p1:L25-L25]\\n\\n### قناة التقديم\\nرقمية ذاتية (مكتملة).  \\n[QA-OVERSEAS-REIMBURSE#p1:L27-L27]\\n\\n### الوثائق المطلوبة (7 بنود)\\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\\n2. حركات السفر من \\\"مطراش\\\". [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\\n3. صورة من جواز السفر للمريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\\n4. صورة من جواز السفر للمرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\\n5. فواتير التذاكر الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\\n6. فواتير العلاج الأصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\\n\\n### الاشتراطات\\n1. يجب أن تكون فترة العلاج قد انتهت (after_treatment_end = true). [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\\n2. يجب أن تكون الفواتير مصدّقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج (diplomatic_invoice_attestation_required = true). [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\\n\\n### الرسوم والوقت المقدر\\n- الرسوم: مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\\n- الوقت: **28 يوم و35 دقيقة** عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]  \\n  → published_days = 28، published_extra_minutes = 35.\\n\\n---\\n\\n## 4. المقارنة بين الخدمات الثلاث ذات الصلة\\n\\n| الخاصية | تبديل مرافق (النطاق الأساسي) | إضافة مرافق | مرافقة طبية عند العودة |\\n|---|---|---|---|\\n| الهدف | استبدال المرافق القائم بآخر | ضم مرافق إضافي | مرافقة طبية متخصصة لرحلة العودة |\\n| توقيت التقديم | أثناء العلاج | أثناء العلاج | عند العودة / قبيلها |\\n| الوثيقة الأساسية | جواز المرافق الجديد | تقرير طبي + جواز المرافق | تقرير طبي |\\n| اشتراط الموافقة السارية | نعم | نعم | لا يُذكر صراحةً |\\n| اشتراط القرابة والسن | نعم (18-65، قرابة) | لا يُذكر | لا يُذكر |\\n| اشتراط صحة المرافق | نعم | لا يُذكر | يستبدل بشرط طبي للمريض |\\n| اشتراط دواء الأمراض المزمنة (شهرين) | نعم | لا يُذكر | لا يُذكر |\\n| الوقت المقدر | 2 يوم و45 دقيقة | 18 يوم وساعة و20 دقيقة | 18 يوم و75 دقيقة |\\n| published_days | 2 | 18 | 18 |\\n| published_extra_minutes | 45 | 80 | 75 |\\n| الرسوم | مجانية | مجانية | مجانية |\\n| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة |\\n\\n**إضافة مرافق** [QA-ADD-COMPANION#p1:L25-L25] و[QA-ADD-COMPANION#p1:L39-L39]  \\n**مرافقة طبية عند العودة** [QA-MEDICAL-ESCORT#p1:L25-L25] و[QA-MEDICAL-ESCORT#p1:L31-L31] و[QA-MEDICAL-ESCORT#p1:L38-L38]\\n\\n### نقاط تمييز جوهرية\\n- **تبديل vs إضافة:** التبديل يستلزم أن يستوفي المرافق الجديد شروط السن والقرابة والصحة؛ الإضافة لا تشترطها صراحةً لكنها تطلب تقريراً طبياً.  \\n- **تبديل vs مرافقة طبية:** المرافقة الطبية موجّهة لحالة مرضية تستوجب دعماً طبياً في رحلة العودة، لا لاستبدال مرافق أسري؛ وثيقتها تقرير طبي فقط دون إثبات هوية المرافق.  \\n- **تعويض النفقات** خدمة مستقلة تماماً تأتي **بعد** انتهاء العلاج والعودة إلى قطر، وتشترط التصديق الدبلوماسي على الفواتير.\\n\\n---\\n\\n## 5. حدود الأدلة وما لم تُجِب عنه الوثائق\\n\\n### 5.1 مدخلات غير متاحة (unknown_inputs)\\n| الحقل | القيمة | السبب |\\n|---|---|---|\\n| patient_identity | null | لا بيانات مريض مُدخلة |\\n| companion_identity | null | لا بيانات مرافق مُدخلة |\\n| age | null | لا عمر مُحدد للمرافق |\\n| relationship | null | لا علاقة قرابة مُحددة |\\n| health | null | لا حالة صحية مُدخلة |\\n| approval | null | لا رقم أو تاريخ موافقة علاج مُدخل |\\n| expense_records | null | لا فواتير أو مستندات مالية مُدخلة |\\n\\n### 5.2 حدود البطاقات المنشورة\\n- **published_min_age / published_max_age / published_chronic_medication_months:** مستقاة من بطاقة تبديل المرافق حصراً [QA-REPLACE-COMPANION#p1:L34-L36]؛ لا تظهر في بطاقتَي الإضافة والمرافقة الطبية، لكن غيابها في تلك البطاقات لا يعني إعفاء تلقائياً.\\n- **تاريخ السريان:** لا تحدد أي بطاقة تاريخ نفاذ رسمي؛ تاريخ الاستخراج 2026-11-07 ليس تاريخ تطبيق.\\n- **قناة \\\"رقمية غير مكتملة\\\":** تعني أن الخدمة الرقمية قد لا تكون جاهزة بالكامل؛ قد يستلزم الأمر التواصل عبر الهاتف أو البريد الإلكتروني.\\n- **بطاقة المرافقة الطبية (QA-MEDICAL-ESCORT):** تذكر في هدفها \\\"تبديل مرافق المريض بمرافق آخر\\\" [QA-MEDICAL-ESCORT#p1:L25-L25] بينما العنوان يقول \\\"مرافقة طبية عند العودة\\\" — هذا تناقض داخلي في النص المستخرج يجب مراجعته مع المصدر الرسمي.\\n- **IBAN والتفويض الرسمي:** البطاقة لا تشرح آلية التحقق أو توثيق التفويض.\\n- **مدة التصديق الدبلوماسي:** لا تُحدد البطاقة مهلة أو شروط الجهة الدبلوماسية.\\n\\n### 5.3 ما لا تؤكده الوثائق المتاحة\\n- إجراءات الحالات الطارئة أو استثناءات الموافقة.\\n- ما إذا كانت شروط القرابة تُطبَّق بالتساوي على الرجال والنساء.\\n- آليات الاستئناف عند رفض الطلب.\\n- التفاصيل المالية لمبالغ التعويض أو سقفها.\\n\\n---\\n\\n## 6. جهة التواصل المشتركة\\nجميع الخدمات الأربع تُدرج نفس بيانات التواصل:  \\nهاتف: 97433559950+ | بريد: mrta@moph.gov.qa  \\n[QA-REPLACE-COMPANION#p1:L40-L41] | [QA-OVERSEAS-REIMBURSE#p1:L42-L43] | [QA-ADD-COMPANION#p1:L36-L37] | [QA-MEDICAL-ESCORT#p1:L35-L36]\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_gFAUnmk2HgFbHPvv35CrGa",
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
          "toolUseId": "tooluse_gFAUnmk2HgFbHPvv35CrGa",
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 26151,
    "output_tokens": 5141,
    "total_tokens": 31292,
    "provider_total_tokens": 31292,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20065,
    "cache_write_input_tokens": 6085
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 34.755101035001644
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من المشكلة وأعيد المحاولة مع إزالة أي أحرف غير مسموح بها."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "overseas-companion-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"replacement\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 2,\\n  \\\"published_extra_minutes\\\": 45,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": false,\\n  \\\"published_min_age\\\": 18,\\n  \\\"published_max_age\\\": 65,\\n  \\\"published_chronic_medication_months\\\": 2,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\",\\n    \\\"ان يكون المرافق الجديد من درجة القرابة الاولى او الثانية او من المحارم\\\",\\n    \\\"الا يقل سن المرافق عن ثمانية عشر عاما ولا يزيد عن خمس وستين عاما\\\",\\n    \\\"الا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\\\",\\n    \\\"في حال كان المرافق مصابا بامراض مزمنة فعليه توفير ادويته لمدة لا تقل عن شهرين\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر للمريض\\\",\\n      \\\"صورة من جواز السفر للمرافقين\\\",\\n      \\\"فواتير التذاكر الاصلية\\\",\\n      \\\"فواتير العلاج الاصلية\\\",\\n      \\\"شهادة IBAN للمريض او المفوض رسميا عنه\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"replacement_documents\\\": [\\n      \\\"صورة من جواز السفر للمرافق الجديد\\\"\\n    ],\\n    \\\"comparison_addition\\\": {\\n      \\\"scope\\\": \\\"addition\\\",\\n      \\\"purpose\\\": \\\"اضافة مرافق اضافي للمريض اثناء العلاج في الخارج على نفقة الدولة\\\",\\n      \\\"fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 80,\\n      \\\"documents\\\": [\\n        \\\"تقرير طبي\\\",\\n        \\\"جواز السفر للمرافق\\\"\\n      ],\\n      \\\"requirements\\\": [\\n        \\\"وجود موافقة علاج في الخارج سارية\\\"\\n      ]\\n    },\\n    \\\"comparison_medical_escort_on_return\\\": {\\n      \\\"purpose\\\": \\\"مرافقة طبية للمريض عند العودة الى قطر\\\",\\n      \\\"fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\n        \\\"تقرير طبي\\\"\\n      ],\\n      \\\"requirements\\\": [\\n        \\\"يجب ان تستدعي حالة المريض مرافقة طبية\\\"\\n      ]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الادلة والحدود - حزمة تبديل مرافق وتعويض النفقات\\n\\n---\\n\\n## 1. مصادر الوثائق\\n\\n| معرف الوثيقة | العنوان | تاريخ الاستخراج (UTC) | مراجعة بشرية |\\n|---|---|---|---|\\n| QA-REPLACE-COMPANION | تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 | معلقة |\\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 | معلقة |\\n| QA-ADD-COMPANION | اضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 | معلقة |\\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 | معلقة |\\n\\nجميع الوثائق مصدرها بوابة شارك الحكومية القطرية. لم تحدد تواريخ نفاذ رسمية. تاريخ الاستخراج ليس تاريخ سريان.\\n\\n---\\n\\n## 2. حزمة تعليمات تبديل المرافق\\n\\n### الهدف\\nتبديل مرافق المريض الموجود في الخارج على نفقة الدولة بمرافق اخر عند الحاجة اثناء فترة العلاج.\\n[QA-REPLACE-COMPANION#p1:L25-L25]\\n\\n### قناة التقديم\\nرقمية غير مكتملة.\\n[QA-REPLACE-COMPANION#p1:L27-L27]\\n\\n### الوثيقة المطلوبة\\n- صورة من جواز السفر للمرافق الجديد.\\n[QA-REPLACE-COMPANION#p1:L29-L29]\\n\\n### الاشتراطات الكاملة\\n1. وجود موافقة علاج في الخارج سارية. [QA-REPLACE-COMPANION#p1:L31-L31]\\n2. ان يكون المرافق الجديد من درجة القرابة الاولى او الثانية او من المحارم. [QA-REPLACE-COMPANION#p1:L33-L33]\\n3. الا يقل سن المرافق عن 18 ولا يزيد عن 65 عاما. [QA-REPLACE-COMPANION#p1:L34-L34]\\n4. الا يعاني من مشاكل صحية تمنعه من رعاية المريض. [QA-REPLACE-COMPANION#p1:L35-L35]\\n5. في حال وجود امراض مزمنة (سكر، ضغط، الخ) فعليه توفير ادويته لمدة لا تقل عن شهرين. [QA-REPLACE-COMPANION#p1:L36-L36]\\n\\n### الرسوم والوقت المقدر\\n- الرسوم: مجانية. [QA-REPLACE-COMPANION#p1:L38-L38]\\n- الوقت: 2 يوم و45 دقيقة عمل. [QA-REPLACE-COMPANION#p1:L43-L43]\\n  published_days = 2, published_extra_minutes = 45 (لا تحويل للايام الى ساعات).\\n\\n### جهة التواصل\\n- هاتف: 97433559950+ [QA-REPLACE-COMPANION#p1:L40-L40]\\n- بريد: mrta@moph.gov.qa [QA-REPLACE-COMPANION#p1:L41-L41]\\n\\n---\\n\\n## 3. قائمة تحضير طلب تعويض النفقات\\n\\n### الهدف\\nتعويض المريض عن نفقات العلاج التي دفعها بعد عودته الى قطر.\\n[QA-OVERSEAS-REIMBURSE#p1:L25-L25]\\n\\n### قناة التقديم\\nرقمية ذاتية (مكتملة).\\n[QA-OVERSEAS-REIMBURSE#p1:L27-L27]\\n\\n### الوثائق المطلوبة (7 بنود)\\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\\n2. حركات السفر من مطراش. [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\\n3. صورة من جواز السفر للمريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\\n4. صورة من جواز السفر للمرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\\n5. فواتير التذاكر الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\\n6. فواتير العلاج الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\\n7. شهادة IBAN للمريض او المفوض رسميا عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\\n\\n### الاشتراطات\\n1. يجب ان تكون فترة العلاج قد انتهت (after_treatment_end = true). [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\\n2. يجب ان تكون الفواتير مصدقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج (diplomatic_invoice_attestation_required = true). [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\\n\\n### الرسوم والوقت المقدر\\n- الرسوم: مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\\n- الوقت: 28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]\\n  published_days = 28, published_extra_minutes = 35.\\n\\n---\\n\\n## 4. المقارنة بين الخدمات الثلاث ذات الصلة\\n\\n| الخاصية | تبديل مرافق (النطاق الاساسي) | اضافة مرافق | مرافقة طبية عند العودة |\\n|---|---|---|---|\\n| الهدف | استبدال المرافق القائم بآخر | ضم مرافق اضافي | مرافقة طبية متخصصة لرحلة العودة |\\n| توقيت التقديم | اثناء العلاج | اثناء العلاج | عند العودة او قبيلها |\\n| الوثيقة الاساسية | جواز المرافق الجديد | تقرير طبي + جواز المرافق | تقرير طبي |\\n| اشتراط الموافقة السارية | نعم | نعم | لا يذكر صراحة |\\n| اشتراط القرابة والسن | نعم (18-65، قرابة) | لا يذكر | لا يذكر |\\n| اشتراط صحة المرافق | نعم | لا يذكر | يستبدل بشرط طبي للمريض |\\n| اشتراط دواء الامراض المزمنة (شهرين) | نعم | لا يذكر | لا يذكر |\\n| الوقت المقدر | 2 يوم و45 دقيقة | 18 يوم وساعة و20 دقيقة | 18 يوم و75 دقيقة |\\n| published_days | 2 | 18 | 18 |\\n| published_extra_minutes | 45 | 80 | 75 |\\n| الرسوم | مجانية | مجانية | مجانية |\\n| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة |\\n\\nمصادر بيانات الاضافة: [QA-ADD-COMPANION#p1:L25-L25] و[QA-ADD-COMPANION#p1:L39-L39]\\nمصادر بيانات المرافقة الطبية: [QA-MEDICAL-ESCORT#p1:L25-L25] و[QA-MEDICAL-ESCORT#p1:L31-L31] و[QA-MEDICAL-ESCORT#p1:L38-L38]\\n\\n### نقاط تمييز جوهرية\\n- تبديل vs اضافة: التبديل يستلزم ان يستوفي المرافق الجديد شروط السن والقرابة والصحة؛ الاضافة لا تشترطها صراحة لكنها تطلب تقريرا طبيا.\\n- تبديل vs مرافقة طبية: المرافقة الطبية موجهة لحالة مرضية تستوجب دعما طبيا في رحلة العودة، لا لاستبدال مرافق اسري.\\n- تعويض النفقات خدمة مستقلة تاتي بعد انتهاء العلاج والعودة الى قطر وتشترط التصديق الدبلوماسي على الفواتير.\\n\\n---\\n\\n## 5. حدود الادلة وما لم تجب عنه الوثائق\\n\\n### 5.1 مدخلات غير متاحة (unknown_inputs)\\n| الحقل | القيمة | السبب |\\n|---|---|---|\\n| patient_identity | null | لا بيانات مريض مدخلة |\\n| companion_identity | null | لا بيانات مرافق مدخلة |\\n| age | null | لا عمر محدد للمرافق |\\n| relationship | null | لا علاقة قرابة محددة |\\n| health | null | لا حالة صحية مدخلة |\\n| approval | null | لا رقم او تاريخ موافقة علاج مدخل |\\n| expense_records | null | لا فواتير او مستندات مالية مدخلة |\\n\\n### 5.2 حدود البطاقات المنشورة\\n- published_min_age / published_max_age / published_chronic_medication_months: مستقاة من بطاقة تبديل المرافق حصرا [QA-REPLACE-COMPANION#p1:L34-L36]. لا تظهر في بطاقتي الاضافة والمرافقة الطبية، لكن غيابها لا يعني اعفاء تلقائيا.\\n- تاريخ السريان: لا تحدد اي بطاقة تاريخ نفاذ رسمي؛ تاريخ الاستخراج 2026-11-07 ليس تاريخ تطبيق.\\n- قناة رقمية غير مكتملة: قد يستلزم التواصل عبر الهاتف او البريد الالكتروني.\\n- بطاقة المرافقة الطبية (QA-MEDICAL-ESCORT): تذكر في هدفها عبارة تبديل مرافق المريض [QA-MEDICAL-ESCORT#p1:L25-L25] بينما العنوان يقول مرافقة طبية عند العودة [QA-MEDICAL-ESCORT#p1:L20-L20] - هذا تناقض داخلي في النص المستخرج يجب مراجعته مع المصدر الرسمي.\\n- IBAN والتفويض الرسمي: البطاقة لا تشرح الية التحقق او توثيق التفويض.\\n- مدة التصديق الدبلوماسي: لا تحدد البطاقة مهلة او شروط الجهة الدبلوماسية.\\n\\n### 5.3 ما لا تؤكده الوثائق المتاحة\\n- اجراءات الحالات الطارئة او استثناءات الموافقة.\\n- ما اذا كانت شروط القرابة تطبق بالتساوي.\\n- اليات الاستئناف عند رفض الطلب.\\n- التفاصيل المالية لمبالغ التعويض او سقفها.\\n\\n---\\n\\n## 6. جهة التواصل المشتركة\\nجميع الخدمات الاربع تدرج نفس بيانات التواصل:\\nهاتف: 97433559950+ | بريد: mrta@moph.gov.qa\\n[QA-REPLACE-COMPANION#p1:L40-L41] | [QA-OVERSEAS-REIMBURSE#p1:L42-L43] | [QA-ADD-COMPANION#p1:L36-L37] | [QA-MEDICAL-ESCORT#p1:L35-L36]\\n\"\n  }\n]\n<parameter name=\"copies\">[]</parameter>\n<parameter name=\"workbooks\">[]"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_K208j1jelkWOabHGjMtogX",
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
        "inputTokens": 6085,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20065,
    "cacheReadInputTokens": 20065,
    "cacheWriteInputTokenCount": 6085,
    "cacheWriteInputTokens": 6085,
    "inputTokens": 1,
    "outputTokens": 5141,
    "serverToolUsage": {},
    "totalTokens": 31292
  },
  "metrics": {
    "latencyMs": 33864
  }
}
```

### Model text, verbatim

سأتحقق من المشكلة وأعيد المحاولة مع إزالة أي أحرف غير مسموح بها.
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
        "text": "سأتحقق من المشكلة وأعيد المحاولة مع إزالة أي أحرف غير مسموح بها."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "overseas-companion-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"replacement\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 2,\\n  \\\"published_extra_minutes\\\": 45,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": false,\\n  \\\"published_min_age\\\": 18,\\n  \\\"published_max_age\\\": 65,\\n  \\\"published_chronic_medication_months\\\": 2,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\",\\n    \\\"ان يكون المرافق الجديد من درجة القرابة الاولى او الثانية او من المحارم\\\",\\n    \\\"الا يقل سن المرافق عن ثمانية عشر عاما ولا يزيد عن خمس وستين عاما\\\",\\n    \\\"الا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\\\",\\n    \\\"في حال كان المرافق مصابا بامراض مزمنة فعليه توفير ادويته لمدة لا تقل عن شهرين\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر للمريض\\\",\\n      \\\"صورة من جواز السفر للمرافقين\\\",\\n      \\\"فواتير التذاكر الاصلية\\\",\\n      \\\"فواتير العلاج الاصلية\\\",\\n      \\\"شهادة IBAN للمريض او المفوض رسميا عنه\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"replacement_documents\\\": [\\n      \\\"صورة من جواز السفر للمرافق الجديد\\\"\\n    ],\\n    \\\"comparison_addition\\\": {\\n      \\\"scope\\\": \\\"addition\\\",\\n      \\\"purpose\\\": \\\"اضافة مرافق اضافي للمريض اثناء العلاج في الخارج على نفقة الدولة\\\",\\n      \\\"fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 80,\\n      \\\"documents\\\": [\\n        \\\"تقرير طبي\\\",\\n        \\\"جواز السفر للمرافق\\\"\\n      ],\\n      \\\"requirements\\\": [\\n        \\\"وجود موافقة علاج في الخارج سارية\\\"\\n      ]\\n    },\\n    \\\"comparison_medical_escort_on_return\\\": {\\n      \\\"purpose\\\": \\\"مرافقة طبية للمريض عند العودة الى قطر\\\",\\n      \\\"fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\n        \\\"تقرير طبي\\\"\\n      ],\\n      \\\"requirements\\\": [\\n        \\\"يجب ان تستدعي حالة المريض مرافقة طبية\\\"\\n      ]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الادلة والحدود - حزمة تبديل مرافق وتعويض النفقات\\n\\n---\\n\\n## 1. مصادر الوثائق\\n\\n| معرف الوثيقة | العنوان | تاريخ الاستخراج (UTC) | مراجعة بشرية |\\n|---|---|---|---|\\n| QA-REPLACE-COMPANION | تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 | معلقة |\\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 | معلقة |\\n| QA-ADD-COMPANION | اضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 | معلقة |\\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | 2026-11-07 | معلقة |\\n\\nجميع الوثائق مصدرها بوابة شارك الحكومية القطرية. لم تحدد تواريخ نفاذ رسمية. تاريخ الاستخراج ليس تاريخ سريان.\\n\\n---\\n\\n## 2. حزمة تعليمات تبديل المرافق\\n\\n### الهدف\\nتبديل مرافق المريض الموجود في الخارج على نفقة الدولة بمرافق اخر عند الحاجة اثناء فترة العلاج.\\n[QA-REPLACE-COMPANION#p1:L25-L25]\\n\\n### قناة التقديم\\nرقمية غير مكتملة.\\n[QA-REPLACE-COMPANION#p1:L27-L27]\\n\\n### الوثيقة المطلوبة\\n- صورة من جواز السفر للمرافق الجديد.\\n[QA-REPLACE-COMPANION#p1:L29-L29]\\n\\n### الاشتراطات الكاملة\\n1. وجود موافقة علاج في الخارج سارية. [QA-REPLACE-COMPANION#p1:L31-L31]\\n2. ان يكون المرافق الجديد من درجة القرابة الاولى او الثانية او من المحارم. [QA-REPLACE-COMPANION#p1:L33-L33]\\n3. الا يقل سن المرافق عن 18 ولا يزيد عن 65 عاما. [QA-REPLACE-COMPANION#p1:L34-L34]\\n4. الا يعاني من مشاكل صحية تمنعه من رعاية المريض. [QA-REPLACE-COMPANION#p1:L35-L35]\\n5. في حال وجود امراض مزمنة (سكر، ضغط، الخ) فعليه توفير ادويته لمدة لا تقل عن شهرين. [QA-REPLACE-COMPANION#p1:L36-L36]\\n\\n### الرسوم والوقت المقدر\\n- الرسوم: مجانية. [QA-REPLACE-COMPANION#p1:L38-L38]\\n- الوقت: 2 يوم و45 دقيقة عمل. [QA-REPLACE-COMPANION#p1:L43-L43]\\n  published_days = 2, published_extra_minutes = 45 (لا تحويل للايام الى ساعات).\\n\\n### جهة التواصل\\n- هاتف: 97433559950+ [QA-REPLACE-COMPANION#p1:L40-L40]\\n- بريد: mrta@moph.gov.qa [QA-REPLACE-COMPANION#p1:L41-L41]\\n\\n---\\n\\n## 3. قائمة تحضير طلب تعويض النفقات\\n\\n### الهدف\\nتعويض المريض عن نفقات العلاج التي دفعها بعد عودته الى قطر.\\n[QA-OVERSEAS-REIMBURSE#p1:L25-L25]\\n\\n### قناة التقديم\\nرقمية ذاتية (مكتملة).\\n[QA-OVERSEAS-REIMBURSE#p1:L27-L27]\\n\\n### الوثائق المطلوبة (7 بنود)\\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\\n2. حركات السفر من مطراش. [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\\n3. صورة من جواز السفر للمريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\\n4. صورة من جواز السفر للمرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\\n5. فواتير التذاكر الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\\n6. فواتير العلاج الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\\n7. شهادة IBAN للمريض او المفوض رسميا عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\\n\\n### الاشتراطات\\n1. يجب ان تكون فترة العلاج قد انتهت (after_treatment_end = true). [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\\n2. يجب ان تكون الفواتير مصدقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج (diplomatic_invoice_attestation_required = true). [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\\n\\n### الرسوم والوقت المقدر\\n- الرسوم: مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\\n- الوقت: 28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]\\n  published_days = 28, published_extra_minutes = 35.\\n\\n---\\n\\n## 4. المقارنة بين الخدمات الثلاث ذات الصلة\\n\\n| الخاصية | تبديل مرافق (النطاق الاساسي) | اضافة مرافق | مرافقة طبية عند العودة |\\n|---|---|---|---|\\n| الهدف | استبدال المرافق القائم بآخر | ضم مرافق اضافي | مرافقة طبية متخصصة لرحلة العودة |\\n| توقيت التقديم | اثناء العلاج | اثناء العلاج | عند العودة او قبيلها |\\n| الوثيقة الاساسية | جواز المرافق الجديد | تقرير طبي + جواز المرافق | تقرير طبي |\\n| اشتراط الموافقة السارية | نعم | نعم | لا يذكر صراحة |\\n| اشتراط القرابة والسن | نعم (18-65، قرابة) | لا يذكر | لا يذكر |\\n| اشتراط صحة المرافق | نعم | لا يذكر | يستبدل بشرط طبي للمريض |\\n| اشتراط دواء الامراض المزمنة (شهرين) | نعم | لا يذكر | لا يذكر |\\n| الوقت المقدر | 2 يوم و45 دقيقة | 18 يوم وساعة و20 دقيقة | 18 يوم و75 دقيقة |\\n| published_days | 2 | 18 | 18 |\\n| published_extra_minutes | 45 | 80 | 75 |\\n| الرسوم | مجانية | مجانية | مجانية |\\n| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة |\\n\\nمصادر بيانات الاضافة: [QA-ADD-COMPANION#p1:L25-L25] و[QA-ADD-COMPANION#p1:L39-L39]\\nمصادر بيانات المرافقة الطبية: [QA-MEDICAL-ESCORT#p1:L25-L25] و[QA-MEDICAL-ESCORT#p1:L31-L31] و[QA-MEDICAL-ESCORT#p1:L38-L38]\\n\\n### نقاط تمييز جوهرية\\n- تبديل vs اضافة: التبديل يستلزم ان يستوفي المرافق الجديد شروط السن والقرابة والصحة؛ الاضافة لا تشترطها صراحة لكنها تطلب تقريرا طبيا.\\n- تبديل vs مرافقة طبية: المرافقة الطبية موجهة لحالة مرضية تستوجب دعما طبيا في رحلة العودة، لا لاستبدال مرافق اسري.\\n- تعويض النفقات خدمة مستقلة تاتي بعد انتهاء العلاج والعودة الى قطر وتشترط التصديق الدبلوماسي على الفواتير.\\n\\n---\\n\\n## 5. حدود الادلة وما لم تجب عنه الوثائق\\n\\n### 5.1 مدخلات غير متاحة (unknown_inputs)\\n| الحقل | القيمة | السبب |\\n|---|---|---|\\n| patient_identity | null | لا بيانات مريض مدخلة |\\n| companion_identity | null | لا بيانات مرافق مدخلة |\\n| age | null | لا عمر محدد للمرافق |\\n| relationship | null | لا علاقة قرابة محددة |\\n| health | null | لا حالة صحية مدخلة |\\n| approval | null | لا رقم او تاريخ موافقة علاج مدخل |\\n| expense_records | null | لا فواتير او مستندات مالية مدخلة |\\n\\n### 5.2 حدود البطاقات المنشورة\\n- published_min_age / published_max_age / published_chronic_medication_months: مستقاة من بطاقة تبديل المرافق حصرا [QA-REPLACE-COMPANION#p1:L34-L36]. لا تظهر في بطاقتي الاضافة والمرافقة الطبية، لكن غيابها لا يعني اعفاء تلقائيا.\\n- تاريخ السريان: لا تحدد اي بطاقة تاريخ نفاذ رسمي؛ تاريخ الاستخراج 2026-11-07 ليس تاريخ تطبيق.\\n- قناة رقمية غير مكتملة: قد يستلزم التواصل عبر الهاتف او البريد الالكتروني.\\n- بطاقة المرافقة الطبية (QA-MEDICAL-ESCORT): تذكر في هدفها عبارة تبديل مرافق المريض [QA-MEDICAL-ESCORT#p1:L25-L25] بينما العنوان يقول مرافقة طبية عند العودة [QA-MEDICAL-ESCORT#p1:L20-L20] - هذا تناقض داخلي في النص المستخرج يجب مراجعته مع المصدر الرسمي.\\n- IBAN والتفويض الرسمي: البطاقة لا تشرح الية التحقق او توثيق التفويض.\\n- مدة التصديق الدبلوماسي: لا تحدد البطاقة مهلة او شروط الجهة الدبلوماسية.\\n\\n### 5.3 ما لا تؤكده الوثائق المتاحة\\n- اجراءات الحالات الطارئة او استثناءات الموافقة.\\n- ما اذا كانت شروط القرابة تطبق بالتساوي.\\n- اليات الاستئناف عند رفض الطلب.\\n- التفاصيل المالية لمبالغ التعويض او سقفها.\\n\\n---\\n\\n## 6. جهة التواصل المشتركة\\nجميع الخدمات الاربع تدرج نفس بيانات التواصل:\\nهاتف: 97433559950+ | بريد: mrta@moph.gov.qa\\n[QA-REPLACE-COMPANION#p1:L40-L41] | [QA-OVERSEAS-REIMBURSE#p1:L42-L43] | [QA-ADD-COMPANION#p1:L36-L37] | [QA-MEDICAL-ESCORT#p1:L35-L36]\\n\"\n  }\n]\n<parameter name=\"copies\">[]</parameter>\n<parameter name=\"workbooks\">[]"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_K208j1jelkWOabHGjMtogX",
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
          "toolUseId": "tooluse_K208j1jelkWOabHGjMtogX",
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31356,
    "output_tokens": 183,
    "total_tokens": 31539,
    "provider_total_tokens": 31539,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26150,
    "cache_write_input_tokens": 5205
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.2289936500001204
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول بمحتوى أقصر أولاً للتأكد من أن الأداة تعمل."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "test-min-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"scope\": \"replacement\"}"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_FzXGxtf7dwpqs6CeBylX61",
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
        "inputTokens": 5205,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26150,
    "cacheReadInputTokens": 26150,
    "cacheWriteInputTokenCount": 5205,
    "cacheWriteInputTokens": 5205,
    "inputTokens": 1,
    "outputTokens": 183,
    "serverToolUsage": {},
    "totalTokens": 31539
  },
  "metrics": {
    "latencyMs": 2336
  }
}
```

### Model text, verbatim

سأحاول بمحتوى أقصر أولاً للتأكد من أن الأداة تعمل.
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
        "text": "سأحاول بمحتوى أقصر أولاً للتأكد من أن الأداة تعمل."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "test-min-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\"scope\": \"replacement\"}"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_FzXGxtf7dwpqs6CeBylX61",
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
          "toolUseId": "tooluse_FzXGxtf7dwpqs6CeBylX61",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "964679512d014ead73a78634455f103d8ed57def4433bd433a54ab7f581965ed",
                    "bytes": 24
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31771,
    "output_tokens": 53,
    "total_tokens": 31824,
    "provider_total_tokens": 31824,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 31355,
    "cache_write_input_tokens": 413
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8900666999998066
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
            "toolUseId": "tooluse_e7ASaEhEcfsVKZ06bkwjuB",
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
        "inputTokens": 413,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31355,
    "cacheReadInputTokens": 31355,
    "cacheWriteInputTokenCount": 413,
    "cacheWriteInputTokens": 413,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 31824
  },
  "metrics": {
    "latencyMs": 1018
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
            "document_id": "QA-ADD-COMPANION"
          },
          "name": "read_document",
          "toolUseId": "tooluse_e7ASaEhEcfsVKZ06bkwjuB",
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
          "toolUseId": "tooluse_e7ASaEhEcfsVKZ06bkwjuB",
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34016,
    "output_tokens": 293,
    "total_tokens": 34309,
    "provider_total_tokens": 34309,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31768,
    "cache_write_input_tokens": 2247
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.178720860001704
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد. البيانات المحدَّثة للنطاق الجديد:\n- **scope:** `addition`\n- **published_days:** 18، **published_extra_minutes:** 80 (ساعة = 60 د + 20 د)\n- **medical_report_listed:** `true` (مدرج في الوثائق)\n- **published_min_age / published_max_age / published_chronic_medication_months:** `null` (بطاقة الإضافة لا تذكرها)\n- **requirements:** شرط واحد فقط (موافقة علاج سارية)\n- **وثائق الخدمة:** تقرير طبي + جواز سفر المرافق\n\nبقية الحقول (reimbursement، escort_note، unknown_inputs) تُحفظ كما هي. الآن أحفظ المراجعة المحدَّثة والـ JSON معاً في حزمة جديدة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_HQm2UWlh4kKF83tDRSeh9L",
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
    "cacheReadInputTokenCount": 31768,
    "cacheReadInputTokens": 31768,
    "cacheWriteInputTokenCount": 2247,
    "cacheWriteInputTokens": 2247,
    "inputTokens": 1,
    "outputTokens": 293,
    "serverToolUsage": {},
    "totalTokens": 34309
  },
  "metrics": {
    "latencyMs": 4410
  }
}
```

### Model text, verbatim

جيد. البيانات المحدَّثة للنطاق الجديد:
- **scope:** `addition`
- **published_days:** 18، **published_extra_minutes:** 80 (ساعة = 60 د + 20 د)
- **medical_report_listed:** `true` (مدرج في الوثائق)
- **published_min_age / published_max_age / published_chronic_medication_months:** `null` (بطاقة الإضافة لا تذكرها)
- **requirements:** شرط واحد فقط (موافقة علاج سارية)
- **وثائق الخدمة:** تقرير طبي + جواز سفر المرافق

بقية الحقول (reimbursement، escort_note، unknown_inputs) تُحفظ كما هي. الآن أحفظ المراجعة المحدَّثة والـ JSON معاً في حزمة جديدة.
## API call 11

[Full submitted request](api_calls/011.request.json) · [Native provider response](api_calls/011.response.json)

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

19 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "جيد. البيانات المحدَّثة للنطاق الجديد:\n- **scope:** `addition`\n- **published_days:** 18، **published_extra_minutes:** 80 (ساعة = 60 د + 20 د)\n- **medical_report_listed:** `true` (مدرج في الوثائق)\n- **published_min_age / published_max_age / published_chronic_medication_months:** `null` (بطاقة الإضافة لا تذكرها)\n- **requirements:** شرط واحد فقط (موافقة علاج سارية)\n- **وثائق الخدمة:** تقرير طبي + جواز سفر المرافق\n\nبقية الحقول (reimbursement، escort_note، unknown_inputs) تُحفظ كما هي. الآن أحفظ المراجعة المحدَّثة والـ JSON معاً في حزمة جديدة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_HQm2UWlh4kKF83tDRSeh9L",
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
          "toolUseId": "tooluse_HQm2UWlh4kKF83tDRSeh9L",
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
                        "sha256": "964679512d014ead73a78634455f103d8ed57def4433bd433a54ab7f581965ed",
                        "bytes": 24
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34417,
    "output_tokens": 5111,
    "total_tokens": 39528,
    "provider_total_tokens": 39528,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34015,
    "cache_write_input_tokens": 401
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 43.90506500900119
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الإصدار الحالي هو 1. سأحفظ الإصدار 2 بالملفين الكاملين."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "scope-addition-bundle-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز السفر للمريض\",\n      \"صورة من جواز السفر للمرافقين\",\n      \"فواتير التذاكر الاصلية\",\n      \"فواتير العلاج الاصلية\",\n      \"شهادة IBAN للمريض او المفوض رسميا عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"addition_documents\": [\n      \"تقرير طبي\",\n      \"جواز السفر للمرافق\"\n    ],\n    \"comparison_replacement\": {\n      \"scope\": \"replacement\",\n      \"purpose\": \"استبدال المرافق القائم بمرافق اخر عند الحاجة اثناء العلاج في الخارج\",\n      \"fee_qar\": 0,\n      \"published_days\": 2,\n      \"published_extra_minutes\": 45,\n      \"documents\": [\n        \"صورة من جواز السفر للمرافق الجديد\"\n      ],\n      \"requirements\": [\n        \"وجود موافقة علاج في الخارج سارية\",\n        \"ان يكون المرافق الجديد من درجة القرابة الاولى او الثانية او من المحارم\",\n        \"الا يقل سن المرافق عن 18 ولا يزيد عن 65 عاما\",\n        \"الا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\",\n        \"في حال وجود امراض مزمنة فعليه توفير ادويته لمدة لا تقل عن شهرين\"\n      ],\n      \"published_min_age\": 18,\n      \"published_max_age\": 65,\n      \"published_chronic_medication_months\": 2\n    },\n    \"comparison_medical_escort_on_return\": {\n      \"purpose\": \"مرافقة طبية للمريض عند العودة الى قطر\",\n      \"fee_qar\": 0,\n      \"published_days\": 18,\n      \"published_extra_minutes\": 75,\n      \"documents\": [\n        \"تقرير طبي\"\n      ],\n      \"requirements\": [\n        \"يجب ان تستدعي حالة المريض مرافقة طبية\"\n      ]\n    }\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الادلة والحدود - حزمة اضافة مرافق وتعويض النفقات (المراجعة 2)\n\n---\n\n## 1. تغيير النطاق\n\nالطلب الاصلي كان تبديل مرافق (replacement). تم تعديل النطاق في هذه المراجعة الى اضافة مرافق (addition) بناء على توجيه المستخدم. لا تغيير في بيانات اشخاص.\n\n---\n\n## 2. مصادر الوثائق\n\n| معرف الوثيقة | العنوان | تاريخ الاستخراج (UTC) | مراجعة بشرية |\n|---|---|---|---|\n| QA-ADD-COMPANION | اضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 | معلقة |\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 | معلقة |\n| QA-REPLACE-COMPANION | تبديل مرافق (محتفظ به للمقارنة) | 2026-11-07 | معلقة |\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة (محتفظ به للمقارنة) | 2026-11-07 | معلقة |\n\nجميع الوثائق مصدرها بوابة شارك الحكومية القطرية. تاريخ الاستخراج ليس تاريخ سريان رسمي.\n\n---\n\n## 3. حزمة تعليمات اضافة مرافق (النطاق الاساسي)\n\n### الهدف\nاضافة مرافق اضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة اثناء فترة العلاج.\n[QA-ADD-COMPANION#p1:L25-L25]\n\n### قناة التقديم\nرقمية غير مكتملة.\n[QA-ADD-COMPANION#p1:L27-L27]\n\n### الوثائق المطلوبة\n1. تقرير طبي. [QA-ADD-COMPANION#p1:L29-L29]\n2. جواز السفر للمرافق. [QA-ADD-COMPANION#p1:L30-L30]\n\n### الاشتراطات\n- وجود موافقة علاج في الخارج سارية. [QA-ADD-COMPANION#p1:L32-L32]\n\n### الرسوم والوقت المقدر\n- الرسوم: مجانية. [QA-ADD-COMPANION#p1:L34-L34]\n- الوقت المنشور: 18 يوم وساعة و20 دقيقة عمل. [QA-ADD-COMPANION#p1:L39-L39]\n  published_days = 18\n  published_extra_minutes = 80 (ساعة = 60 دقيقة + 20 دقيقة؛ الايام لم تحوّل الى ساعات)\n\n### ما لا تذكره بطاقة الاضافة\n- لا تشترط سن المرافق (18-65) ولا درجة القرابة ولا الحالة الصحية ولا توفير دواء الامراض المزمنة.\n- غياب هذه الشروط في البطاقة لا يعني اعفاء تلقائيا؛ قد تنطبق لوائح اخرى غير مدرجة في هذه البطاقة.\n\n### جهة التواصل\n- هاتف: 97433559950+ [QA-ADD-COMPANION#p1:L36-L36]\n- بريد: mrta@moph.gov.qa [QA-ADD-COMPANION#p1:L37-L37]\n\n---\n\n## 4. قائمة تحضير طلب تعويض النفقات (محتفظ به كما هو)\n\n### الهدف\nتعويض المريض عن نفقات العلاج التي دفعها بعد عودته الى قطر.\n[QA-OVERSEAS-REIMBURSE#p1:L25-L25]\n\n### قناة التقديم\nرقمية ذاتية (مكتملة).\n[QA-OVERSEAS-REIMBURSE#p1:L27-L27]\n\n### الوثائق المطلوبة (7 بنود)\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\n2. حركات السفر من مطراش. [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\n3. صورة من جواز السفر للمريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\n4. صورة من جواز السفر للمرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\n5. فواتير التذاكر الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\n6. فواتير العلاج الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\n7. شهادة IBAN للمريض او المفوض رسميا عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\n\n### الاشتراطات\n1. يجب ان تكون فترة العلاج قد انتهت (after_treatment_end = true). [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\n2. يجب ان تكون الفواتير مصدقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج (diplomatic_invoice_attestation_required = true). [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\n\n### الرسوم والوقت المقدر\n- الرسوم: مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\n- الوقت المنشور: 28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]\n  published_days = 28, published_extra_minutes = 35.\n\n---\n\n## 5. المقارنة بين الخدمات الثلاث ذات الصلة\n\n| الخاصية | اضافة مرافق (النطاق الاساسي) | تبديل مرافق | مرافقة طبية عند العودة |\n|---|---|---|---|\n| الهدف | ضم مرافق اضافي اثناء العلاج | استبدال المرافق القائم بآخر | مرافقة طبية متخصصة لرحلة العودة |\n| توقيت التقديم | اثناء العلاج | اثناء العلاج | عند العودة او قبيلها |\n| الوثيقة الاساسية | تقرير طبي + جواز المرافق | جواز المرافق الجديد فقط | تقرير طبي فقط |\n| اشتراط الموافقة السارية | نعم | نعم | لا يذكر صراحة |\n| اشتراط القرابة والسن | لا يذكر | نعم (18-65، قرابة) | لا يذكر |\n| اشتراط صحة المرافق | لا يذكر | نعم | يستبدل بشرط طبي للمريض |\n| اشتراط دواء الامراض المزمنة (شهرين) | لا يذكر | نعم | لا يذكر |\n| published_days | 18 | 2 | 18 |\n| published_extra_minutes | 80 | 45 | 75 |\n| الرسوم | مجانية | مجانية | مجانية |\n| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة |\n\nمصادر بيانات التبديل: [QA-REPLACE-COMPANION#p1:L31-L36] و[QA-REPLACE-COMPANION#p1:L43-L43]\nمصادر بيانات المرافقة الطبية: [QA-MEDICAL-ESCORT#p1:L31-L31] و[QA-MEDICAL-ESCORT#p1:L38-L38]\n\n### نقاط تمييز جوهرية\n- اضافة vs تبديل: الاضافة لا تستلزم سن المرافق ولا درجة قرابته ولا توفير دوائه؛ وتطلب تقريرا طبيا اضافيا لا تطلبه بطاقة التبديل. الاضافة تستغرق 18 يوما بينما التبديل يستغرق يومين فقط.\n- اضافة vs مرافقة طبية عند العودة: كلتاهما تطلب تقريرا طبيا واوقاتهما متقاربة (18 يوم)، لكن الاضافة تطلب جواز المرافق ايضا وتشترط الموافقة السارية، بينما المرافقة الطبية تشترط ان تستدعي الحالة المرضية مرافقة طبية ولا تذكر الموافقة.\n- تعويض النفقات خدمة مستقلة تاتي بعد انتهاء العلاج والعودة وتشترط التصديق الدبلوماسي على الفواتير.\n\n---\n\n## 6. حدود الادلة وما لم تجب عنه الوثائق\n\n### 6.1 مدخلات غير متاحة (unknown_inputs - لم تتغير)\n| الحقل | القيمة |\n|---|---|\n| patient_identity | null |\n| companion_identity | null |\n| age | null |\n| relationship | null |\n| health | null |\n| approval | null |\n| expense_records | null |\n\n### 6.2 حدود بطاقة الاضافة تحديدا\n- published_min_age و published_max_age و published_chronic_medication_months جميعها null لان بطاقة QA-ADD-COMPANION لا تذكرها [QA-ADD-COMPANION#p1:L31-L32]. هذا لا يثبت اعفاء.\n- الاشتراط الوحيد المنشور هو وجود موافقة علاج سارية [QA-ADD-COMPANION#p1:L32-L32]. لا تذكر البطاقة اشتراطات اضافية للمرافق.\n- قناة رقمية غير مكتملة: قد يستلزم التواصل عبر الهاتف او البريد الالكتروني.\n\n### 6.3 تناقض داخلي في بطاقة المرافقة الطبية\nبطاقة QA-MEDICAL-ESCORT تذكر في نص هدفها عبارة تبديل مرافق المريض [QA-MEDICAL-ESCORT#p1:L25-L25] بينما عنوانها يقول مرافقة طبية عند العودة [QA-MEDICAL-ESCORT#p1:L20-L20]. هذا تناقض داخلي في النص المستخرج يجب مراجعته مع المصدر الرسمي.\n\n### 6.4 ما لا تؤكده الوثائق المتاحة\n- اجراءات الحالات الطارئة او استثناءات الموافقة.\n- التفاصيل المالية لمبالغ التعويض او سقفها.\n- اليات الاستئناف عند رفض الطلب.\n- ما اذا كانت بطاقة الاضافة تسري على مريض سبق ان صدرت بحقه موافقة بدون مرافق اصلا او على اضافة ثانٍ بجانب مرافق قائم.\n\n---\n\n## 7. جهة التواصل المشتركة\nجميع الخدمات الاربع تدرج نفس بيانات التواصل:\nهاتف: 97433559950+ | بريد: mrta@moph.gov.qa\n[QA-ADD-COMPANION#p1:L36-L37] | [QA-OVERSEAS-REIMBURSE#p1:L42-L43] | [QA-REPLACE-COMPANION#p1:L40-L41] | [QA-MEDICAL-ESCORT#p1:L35-L36]\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_nJwpNN0xFZd80CIkItikBD",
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
        "inputTokens": 401,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34015,
    "cacheReadInputTokens": 34015,
    "cacheWriteInputTokenCount": 401,
    "cacheWriteInputTokens": 401,
    "inputTokens": 1,
    "outputTokens": 5111,
    "serverToolUsage": {},
    "totalTokens": 39528
  },
  "metrics": {
    "latencyMs": 43118
  }
}
```

### Model text, verbatim

الإصدار الحالي هو 1. سأحفظ الإصدار 2 بالملفين الكاملين.
## API call 12

[Full submitted request](api_calls/012.request.json) · [Native provider response](api_calls/012.response.json)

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

21 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الإصدار الحالي هو 1. سأحفظ الإصدار 2 بالملفين الكاملين."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "scope-addition-bundle-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز السفر للمريض\",\n      \"صورة من جواز السفر للمرافقين\",\n      \"فواتير التذاكر الاصلية\",\n      \"فواتير العلاج الاصلية\",\n      \"شهادة IBAN للمريض او المفوض رسميا عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"addition_documents\": [\n      \"تقرير طبي\",\n      \"جواز السفر للمرافق\"\n    ],\n    \"comparison_replacement\": {\n      \"scope\": \"replacement\",\n      \"purpose\": \"استبدال المرافق القائم بمرافق اخر عند الحاجة اثناء العلاج في الخارج\",\n      \"fee_qar\": 0,\n      \"published_days\": 2,\n      \"published_extra_minutes\": 45,\n      \"documents\": [\n        \"صورة من جواز السفر للمرافق الجديد\"\n      ],\n      \"requirements\": [\n        \"وجود موافقة علاج في الخارج سارية\",\n        \"ان يكون المرافق الجديد من درجة القرابة الاولى او الثانية او من المحارم\",\n        \"الا يقل سن المرافق عن 18 ولا يزيد عن 65 عاما\",\n        \"الا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\",\n        \"في حال وجود امراض مزمنة فعليه توفير ادويته لمدة لا تقل عن شهرين\"\n      ],\n      \"published_min_age\": 18,\n      \"published_max_age\": 65,\n      \"published_chronic_medication_months\": 2\n    },\n    \"comparison_medical_escort_on_return\": {\n      \"purpose\": \"مرافقة طبية للمريض عند العودة الى قطر\",\n      \"fee_qar\": 0,\n      \"published_days\": 18,\n      \"published_extra_minutes\": 75,\n      \"documents\": [\n        \"تقرير طبي\"\n      ],\n      \"requirements\": [\n        \"يجب ان تستدعي حالة المريض مرافقة طبية\"\n      ]\n    }\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الادلة والحدود - حزمة اضافة مرافق وتعويض النفقات (المراجعة 2)\n\n---\n\n## 1. تغيير النطاق\n\nالطلب الاصلي كان تبديل مرافق (replacement). تم تعديل النطاق في هذه المراجعة الى اضافة مرافق (addition) بناء على توجيه المستخدم. لا تغيير في بيانات اشخاص.\n\n---\n\n## 2. مصادر الوثائق\n\n| معرف الوثيقة | العنوان | تاريخ الاستخراج (UTC) | مراجعة بشرية |\n|---|---|---|---|\n| QA-ADD-COMPANION | اضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 | معلقة |\n| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 | معلقة |\n| QA-REPLACE-COMPANION | تبديل مرافق (محتفظ به للمقارنة) | 2026-11-07 | معلقة |\n| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة (محتفظ به للمقارنة) | 2026-11-07 | معلقة |\n\nجميع الوثائق مصدرها بوابة شارك الحكومية القطرية. تاريخ الاستخراج ليس تاريخ سريان رسمي.\n\n---\n\n## 3. حزمة تعليمات اضافة مرافق (النطاق الاساسي)\n\n### الهدف\nاضافة مرافق اضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة اثناء فترة العلاج.\n[QA-ADD-COMPANION#p1:L25-L25]\n\n### قناة التقديم\nرقمية غير مكتملة.\n[QA-ADD-COMPANION#p1:L27-L27]\n\n### الوثائق المطلوبة\n1. تقرير طبي. [QA-ADD-COMPANION#p1:L29-L29]\n2. جواز السفر للمرافق. [QA-ADD-COMPANION#p1:L30-L30]\n\n### الاشتراطات\n- وجود موافقة علاج في الخارج سارية. [QA-ADD-COMPANION#p1:L32-L32]\n\n### الرسوم والوقت المقدر\n- الرسوم: مجانية. [QA-ADD-COMPANION#p1:L34-L34]\n- الوقت المنشور: 18 يوم وساعة و20 دقيقة عمل. [QA-ADD-COMPANION#p1:L39-L39]\n  published_days = 18\n  published_extra_minutes = 80 (ساعة = 60 دقيقة + 20 دقيقة؛ الايام لم تحوّل الى ساعات)\n\n### ما لا تذكره بطاقة الاضافة\n- لا تشترط سن المرافق (18-65) ولا درجة القرابة ولا الحالة الصحية ولا توفير دواء الامراض المزمنة.\n- غياب هذه الشروط في البطاقة لا يعني اعفاء تلقائيا؛ قد تنطبق لوائح اخرى غير مدرجة في هذه البطاقة.\n\n### جهة التواصل\n- هاتف: 97433559950+ [QA-ADD-COMPANION#p1:L36-L36]\n- بريد: mrta@moph.gov.qa [QA-ADD-COMPANION#p1:L37-L37]\n\n---\n\n## 4. قائمة تحضير طلب تعويض النفقات (محتفظ به كما هو)\n\n### الهدف\nتعويض المريض عن نفقات العلاج التي دفعها بعد عودته الى قطر.\n[QA-OVERSEAS-REIMBURSE#p1:L25-L25]\n\n### قناة التقديم\nرقمية ذاتية (مكتملة).\n[QA-OVERSEAS-REIMBURSE#p1:L27-L27]\n\n### الوثائق المطلوبة (7 بنود)\n1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]\n2. حركات السفر من مطراش. [QA-OVERSEAS-REIMBURSE#p1:L30-L30]\n3. صورة من جواز السفر للمريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]\n4. صورة من جواز السفر للمرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]\n5. فواتير التذاكر الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]\n6. فواتير العلاج الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]\n7. شهادة IBAN للمريض او المفوض رسميا عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]\n\n### الاشتراطات\n1. يجب ان تكون فترة العلاج قد انتهت (after_treatment_end = true). [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\n2. يجب ان تكون الفواتير مصدقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج (diplomatic_invoice_attestation_required = true). [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\n\n### الرسوم والوقت المقدر\n- الرسوم: مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]\n- الوقت المنشور: 28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]\n  published_days = 28, published_extra_minutes = 35.\n\n---\n\n## 5. المقارنة بين الخدمات الثلاث ذات الصلة\n\n| الخاصية | اضافة مرافق (النطاق الاساسي) | تبديل مرافق | مرافقة طبية عند العودة |\n|---|---|---|---|\n| الهدف | ضم مرافق اضافي اثناء العلاج | استبدال المرافق القائم بآخر | مرافقة طبية متخصصة لرحلة العودة |\n| توقيت التقديم | اثناء العلاج | اثناء العلاج | عند العودة او قبيلها |\n| الوثيقة الاساسية | تقرير طبي + جواز المرافق | جواز المرافق الجديد فقط | تقرير طبي فقط |\n| اشتراط الموافقة السارية | نعم | نعم | لا يذكر صراحة |\n| اشتراط القرابة والسن | لا يذكر | نعم (18-65، قرابة) | لا يذكر |\n| اشتراط صحة المرافق | لا يذكر | نعم | يستبدل بشرط طبي للمريض |\n| اشتراط دواء الامراض المزمنة (شهرين) | لا يذكر | نعم | لا يذكر |\n| published_days | 18 | 2 | 18 |\n| published_extra_minutes | 80 | 45 | 75 |\n| الرسوم | مجانية | مجانية | مجانية |\n| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة |\n\nمصادر بيانات التبديل: [QA-REPLACE-COMPANION#p1:L31-L36] و[QA-REPLACE-COMPANION#p1:L43-L43]\nمصادر بيانات المرافقة الطبية: [QA-MEDICAL-ESCORT#p1:L31-L31] و[QA-MEDICAL-ESCORT#p1:L38-L38]\n\n### نقاط تمييز جوهرية\n- اضافة vs تبديل: الاضافة لا تستلزم سن المرافق ولا درجة قرابته ولا توفير دوائه؛ وتطلب تقريرا طبيا اضافيا لا تطلبه بطاقة التبديل. الاضافة تستغرق 18 يوما بينما التبديل يستغرق يومين فقط.\n- اضافة vs مرافقة طبية عند العودة: كلتاهما تطلب تقريرا طبيا واوقاتهما متقاربة (18 يوم)، لكن الاضافة تطلب جواز المرافق ايضا وتشترط الموافقة السارية، بينما المرافقة الطبية تشترط ان تستدعي الحالة المرضية مرافقة طبية ولا تذكر الموافقة.\n- تعويض النفقات خدمة مستقلة تاتي بعد انتهاء العلاج والعودة وتشترط التصديق الدبلوماسي على الفواتير.\n\n---\n\n## 6. حدود الادلة وما لم تجب عنه الوثائق\n\n### 6.1 مدخلات غير متاحة (unknown_inputs - لم تتغير)\n| الحقل | القيمة |\n|---|---|\n| patient_identity | null |\n| companion_identity | null |\n| age | null |\n| relationship | null |\n| health | null |\n| approval | null |\n| expense_records | null |\n\n### 6.2 حدود بطاقة الاضافة تحديدا\n- published_min_age و published_max_age و published_chronic_medication_months جميعها null لان بطاقة QA-ADD-COMPANION لا تذكرها [QA-ADD-COMPANION#p1:L31-L32]. هذا لا يثبت اعفاء.\n- الاشتراط الوحيد المنشور هو وجود موافقة علاج سارية [QA-ADD-COMPANION#p1:L32-L32]. لا تذكر البطاقة اشتراطات اضافية للمرافق.\n- قناة رقمية غير مكتملة: قد يستلزم التواصل عبر الهاتف او البريد الالكتروني.\n\n### 6.3 تناقض داخلي في بطاقة المرافقة الطبية\nبطاقة QA-MEDICAL-ESCORT تذكر في نص هدفها عبارة تبديل مرافق المريض [QA-MEDICAL-ESCORT#p1:L25-L25] بينما عنوانها يقول مرافقة طبية عند العودة [QA-MEDICAL-ESCORT#p1:L20-L20]. هذا تناقض داخلي في النص المستخرج يجب مراجعته مع المصدر الرسمي.\n\n### 6.4 ما لا تؤكده الوثائق المتاحة\n- اجراءات الحالات الطارئة او استثناءات الموافقة.\n- التفاصيل المالية لمبالغ التعويض او سقفها.\n- اليات الاستئناف عند رفض الطلب.\n- ما اذا كانت بطاقة الاضافة تسري على مريض سبق ان صدرت بحقه موافقة بدون مرافق اصلا او على اضافة ثانٍ بجانب مرافق قائم.\n\n---\n\n## 7. جهة التواصل المشتركة\nجميع الخدمات الاربع تدرج نفس بيانات التواصل:\nهاتف: 97433559950+ | بريد: mrta@moph.gov.qa\n[QA-ADD-COMPANION#p1:L36-L37] | [QA-OVERSEAS-REIMBURSE#p1:L42-L43] | [QA-REPLACE-COMPANION#p1:L40-L41] | [QA-MEDICAL-ESCORT#p1:L35-L36]\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_nJwpNN0xFZd80CIkItikBD",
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
          "toolUseId": "tooluse_nJwpNN0xFZd80CIkItikBD",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "45618691aec922b267a5569041e56091e3555fda0a3033b97abf17c3bb2c8ec7",
                    "bytes": 2788
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "d7c4bb7a67b5d342c9aafeb941e013bd8884780eee02087cb0f517f142683102",
                    "bytes": 9186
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51844,
    "output_tokens": 983,
    "total_tokens": 52827,
    "provider_total_tokens": 52827,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34416,
    "cache_write_input_tokens": 17427
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.915439190999678
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ بنجاح في الإصدار 2. إليك ملخص ما جرى وما يحتويه كل ملف:\n\n---\n\n## ✅ الملفات المحفوظة — المسارات المحلية\n\n| الملف | المسار |\n|---|---|\n| `result.json` | `bundle/revision-2/result.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر في هذه المراجعة (scope: replacement → addition)\n\n### التعديلات على `result.json`\n\n| الحقل | القيمة السابقة (تبديل) | القيمة الجديدة (إضافة) | الدليل |\n|---|---|---|---|\n| `scope` | `\"replacement\"` | `\"addition\"` | — |\n| `published_days` | 2 | **18** | [QA-ADD-COMPANION#p1:L39-L39] |\n| `published_extra_minutes` | 45 | **80** | [QA-ADD-COMPANION#p1:L39-L39] — ساعة (60د) + 20د = 80د؛ الأيام لم تُحوَّل |\n| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] |\n| `published_min_age` | 18 | **null** | بطاقة الإضافة لا تذكره [QA-ADD-COMPANION#p1:L31-L32] |\n| `published_max_age` | 65 | **null** | بطاقة الإضافة لا تذكره |\n| `published_chronic_medication_months` | 2 | **null** | بطاقة الإضافة لا تذكره |\n| `requirements` | 5 شروط | **شرط واحد**: موافقة علاج سارية | [QA-ADD-COMPANION#p1:L32-L32] |\n| وثائق الخدمة (في escort_note) | جواز المرافق الجديد | **تقرير طبي + جواز المرافق** | [QA-ADD-COMPANION#p1:L29-L30] |\n\n### ما بقي كما هو\n- **`reimbursement`**: كامل (28 يوم و35 دقيقة، 7 وثائق، اشتراطا انتهاء العلاج والتصديق الدبلوماسي) [QA-OVERSEAS-REIMBURSE#p1:L37-L45]\n- **`comparison_medical_escort_on_return`**: محفوظ داخل `escort_note` (18 يوم، 75 دقيقة) [QA-MEDICAL-ESCORT#p1:L38-L38]\n- **`comparison_replacement`**: نُقل إلى داخل `escort_note` للمقارنة مع الحفاظ على بياناته كاملة\n- **`unknown_inputs`**: جميع القيم null كما طُلب\n\n### تنبيه من review.md\n> القيم `published_min_age / published_max_age / published_chronic_medication_months = null` تعكس فقط غياب هذه الشروط في **بطاقة الإضافة**؛ هذا لا يُثبت إعفاءً تلقائياً، إذ قد تنطبق لوائح أخرى غير مدرجة في هذه البطاقة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 17427,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34416,
    "cacheReadInputTokens": 34416,
    "cacheWriteInputTokenCount": 17427,
    "cacheWriteInputTokens": 17427,
    "inputTokens": 1,
    "outputTokens": 983,
    "serverToolUsage": {},
    "totalTokens": 52827
  },
  "metrics": {
    "latencyMs": 11069
  }
}
```

### Model text, verbatim

تمّ الحفظ بنجاح في الإصدار 2. إليك ملخص ما جرى وما يحتويه كل ملف:

---

## ✅ الملفات المحفوظة — المسارات المحلية

| الملف | المسار |
|---|---|
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر في هذه المراجعة (scope: replacement → addition)

### التعديلات على `result.json`

| الحقل | القيمة السابقة (تبديل) | القيمة الجديدة (إضافة) | الدليل |
|---|---|---|---|
| `scope` | `"replacement"` | `"addition"` | — |
| `published_days` | 2 | **18** | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | 45 | **80** | [QA-ADD-COMPANION#p1:L39-L39] — ساعة (60د) + 20د = 80د؛ الأيام لم تُحوَّل |
| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] |
| `published_min_age` | 18 | **null** | بطاقة الإضافة لا تذكره [QA-ADD-COMPANION#p1:L31-L32] |
| `published_max_age` | 65 | **null** | بطاقة الإضافة لا تذكره |
| `published_chronic_medication_months` | 2 | **null** | بطاقة الإضافة لا تذكره |
| `requirements` | 5 شروط | **شرط واحد**: موافقة علاج سارية | [QA-ADD-COMPANION#p1:L32-L32] |
| وثائق الخدمة (في escort_note) | جواز المرافق الجديد | **تقرير طبي + جواز المرافق** | [QA-ADD-COMPANION#p1:L29-L30] |

### ما بقي كما هو
- **`reimbursement`**: كامل (28 يوم و35 دقيقة، 7 وثائق، اشتراطا انتهاء العلاج والتصديق الدبلوماسي) [QA-OVERSEAS-REIMBURSE#p1:L37-L45]
- **`comparison_medical_escort_on_return`**: محفوظ داخل `escort_note` (18 يوم، 75 دقيقة) [QA-MEDICAL-ESCORT#p1:L38-L38]
- **`comparison_replacement`**: نُقل إلى داخل `escort_note` للمقارنة مع الحفاظ على بياناته كاملة
- **`unknown_inputs`**: جميع القيم null كما طُلب

### تنبيه من review.md
> القيم `published_min_age / published_max_age / published_chronic_medication_months = null` تعكس فقط غياب هذه الشروط في **بطاقة الإضافة**؛ هذا لا يُثبت إعفاءً تلقائياً، إذ قد تنطبق لوائح أخرى غير مدرجة في هذه البطاقة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 21,
    "user_turns": 1,
    "input_tokens": 294477,
    "output_tokens": 18142,
    "total_tokens": 312619,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 294477,
      "output_tokens": 18142,
      "total_tokens": 312619
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 250623,
      "cache_write_input_tokens": 43838,
      "output_tokens": 18142
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 250623,
      "cache_write_input_tokens": 43838,
      "output_tokens": 18142
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 24 bytes; SHA-256 `964679512d014ead73a78634455f103d8ed57def4433bd433a54ab7f581965ed`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 2788 bytes; SHA-256 `45618691aec922b267a5569041e56091e3555fda0a3033b97abf17c3bb2c8ec7`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 9186 bytes; SHA-256 `d7c4bb7a67b5d342c9aafeb941e013bd8884780eee02087cb0f517f142683102`.
