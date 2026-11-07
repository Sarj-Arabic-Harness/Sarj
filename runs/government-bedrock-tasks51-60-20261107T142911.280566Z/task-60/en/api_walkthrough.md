# Exact Bedrock Converse walkthrough — GOV-TA-EG-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-EG-007-ar",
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
    "conditions_sha256": "416621dee76a1cda3e1c7f0f475c2686a0f8c588e8780ffe6afbcbb9c4d384a8",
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
        "text": "حوّل دليل الأسئلة الشائعة لمنظومة التصرفات العقارية إلى خطة عمل قابلة للمراجعة من التحضير حتى المخالصة، تتضمن المسار عند اختلاف القيمة أو فحص الطلب أو خصم الدفع دون تحديث الحالة. لا توجد عملية بيع أو عقد أو هوية معطاة، ولا نستخدم المنصة الحية. احفظ result.json بمفاتيح filing_rules,tax_rules,payment_rules,clearance_rules,nodes,unknown_inputs. filing_rules يحتوي tax_registration_number_mandatory,cancel_after_submission,replace_attachment_after_submission قيماً منطقية وcontract_format نص صيغة الملف. tax_rules يحتوي stated_percent عدداً وfinal_before_audit قيمة منطقية. payment_rules يحتوي partial_payment_allowed,penalty_after_full_principal,retry_immediately_after_debit قيماً منطقية. clearance_rules يحتوي payment_alone_sufficient,incorrect_certificate_usable قيماً منطقية وverification_identifiers قائمة. unknown_inputs يحتوي sale_contract,sale_value,sale_date,ownership_shares,audit_result,payment_status,clearance_number بقيم null. اكتب review.md يربط الوثائق والبوابات ونقاط عدم الرجوع والتعافي والأدلة؛ بيّن حدود التغطية الجغرافية واختلاف تسمية الإصدار إن وجد. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus=\"planned\". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8771,
    "output_tokens": 28,
    "total_tokens": 8799,
    "provider_total_tokens": 8799,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 780
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6104295709992584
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
            "toolUseId": "tooluse_GR2lu9pUAZYPZEpxWhBgv3",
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
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 780,
    "cacheWriteInputTokens": 780,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8799
  },
  "metrics": {
    "latencyMs": 911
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
          "toolUseId": "tooluse_GR2lu9pUAZYPZEpxWhBgv3",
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
          "toolUseId": "tooluse_GR2lu9pUAZYPZEpxWhBgv3",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "EG-ETA-PROPERTY-FAQ",
                    "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                    "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                    "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 31,
                    "page_line_counts": [
                      5,
                      8,
                      8,
                      9,
                      13,
                      12,
                      12,
                      13,
                      12,
                      11,
                      12,
                      12,
                      11,
                      11,
                      13,
                      12,
                      13,
                      12,
                      12,
                      12,
                      11,
                      13,
                      12,
                      12,
                      13,
                      11,
                      9,
                      13,
                      12,
                      13,
                      5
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
    "input_tokens": 9115,
    "output_tokens": 91,
    "total_tokens": 9206,
    "provider_total_tokens": 9206,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8768,
    "cache_write_input_tokens": 346
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7965483790030703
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_9aTqf5iO504AHRTUeg3IQv",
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
        "inputTokens": 346,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8768,
    "cacheReadInputTokens": 8768,
    "cacheWriteInputTokenCount": 346,
    "cacheWriteInputTokens": 346,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 9206
  },
  "metrics": {
    "latencyMs": 1231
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_9aTqf5iO504AHRTUeg3IQv",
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
          "toolUseId": "tooluse_9aTqf5iO504AHRTUeg3IQv",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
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
                    "text": "مصلحة الضرائب المصرية"
                  },
                  {
                    "line": 2,
                    "text": "دليل األسئلة الشائعة"
                  },
                  {
                    "line": 3,
                    "text": "منظومة وتطبيق التصرفات العقارية"
                  },
                  {
                    "line": 4,
                    "text": "اإلصدار  -أكتوبر 2026"
                  },
                  {
                    "line": 5,
                    "text": "للممولين ·مكاتب المحاسبة ·موظفي الدعم والمختصين"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 9803,
    "output_tokens": 91,
    "total_tokens": 9894,
    "provider_total_tokens": 9894,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9114,
    "cache_write_input_tokens": 688
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8236839580022206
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "page": 2,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_yMjgEh2fLRB2hqmwZWPm2R",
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
        "inputTokens": 688,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9114,
    "cacheReadInputTokens": 9114,
    "cacheWriteInputTokenCount": 688,
    "cacheWriteInputTokens": 688,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 9894
  },
  "metrics": {
    "latencyMs": 1084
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "page": 2,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_yMjgEh2fLRB2hqmwZWPm2R",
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
          "toolUseId": "tooluse_yMjgEh2fLRB2hqmwZWPm2R",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 2,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "حول هذا الدليل"
                  },
                  {
                    "line": 2,
                    "text": "إجابات عملية لكل خطوة في رحلتك"
                  },
                  {
                    "line": 3,
                    "text": "يقدّم الدليل إجابات واضحة عن إنشاء الحساب ،وتسجيل الطلب ،ورفع المستندات ،واالحتساب والسداد ،والمتابعة ،وشهادة المخالصة ،والدعم الفني."
                  },
                  {
                    "line": 4,
                    "text": "عرض تفاعلي :اقرأ السؤال ،فكّر في اإلجابة"
                  },
                  {
                    "line": 5,
                    "text": "16395                                         2                                   بدون                           الخط الساخن"
                  },
                  {
                    "line": 6,
                    "text": "الرقم المختصر للدعم          المرحلة الحالية :القاهرة الكبرى ومحافظة    ال يُشترط رقم تسجيل ضريبي؛ الخدمة           يوميا من 9ص ل 5م عدا العطالت"
                  },
                  {
                    "line": 7,
                    "text": "واالستفسارات والشكاوى                     اإلسكندرية                            للمس ّجل وغير المس ّجل                األسبوعية واإلجازات الرسمية"
                  },
                  {
                    "line": 8,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية · 2"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 10773,
    "output_tokens": 91,
    "total_tokens": 10864,
    "provider_total_tokens": 10864,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9802,
    "cache_write_input_tokens": 970
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9044891240009747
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_0RZOargOsqxbSw1epWrNJj",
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
        "inputTokens": 970,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9802,
    "cacheReadInputTokens": 9802,
    "cacheWriteInputTokenCount": 970,
    "cacheWriteInputTokens": 970,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 10864
  },
  "metrics": {
    "latencyMs": 1062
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_0RZOargOsqxbSw1epWrNJj",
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
          "toolUseId": "tooluse_0RZOargOsqxbSw1epWrNJj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 3,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "رحلة المستخدم"
                  },
                  {
                    "line": 2,
                    "text": "ست خطوات من الحساب حتى المخالصة"
                  },
                  {
                    "line": 3,
                    "text": "6                        5                             4                             3                              2                                  1"
                  },
                  {
                    "line": 4,
                    "text": "شهادة المخالصة                 السداد                احتساب الضريبة                   رفع المستندات               تسجيل عملية البيع                    إنشاء الحساب"
                  },
                  {
                    "line": 5,
                    "text": "يمكن حفظها وطباعتها   بالبطاقات داخل المنظومة أو   إلكترونيا وفق أحكام القانون   العقد ومستندات الملكية بصيغة   بيانات المشتري والعقار ومبلغ       بالرقم القومي وهاتف ُمس ّجل"
                  },
                  {
                    "line": 6,
                    "text": "والتحقق من صحتها            بفروع البنك                                                    PDF                             البيع                   باسمك في شركه المحمول"
                  },
                  {
                    "line": 7,
                    "text": "قد تُحال بعض التصرفات إلى الفحص وفق قواعد العمل؛ وعندها تصدر المخالصة بعد استكمال الفحص وسداد أي فروق."
                  },
                  {
                    "line": 8,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية · 3"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 11740,
    "output_tokens": 91,
    "total_tokens": 11831,
    "provider_total_tokens": 11831,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10772,
    "cache_write_input_tokens": 967
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8538783639996836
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_ao3rE54uq1AdefFV7OQHAp",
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
        "inputTokens": 967,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10772,
    "cacheReadInputTokens": 10772,
    "cacheWriteInputTokenCount": 967,
    "cacheWriteInputTokens": 967,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 11831
  },
  "metrics": {
    "latencyMs": 1073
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_ao3rE54uq1AdefFV7OQHAp",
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
          "toolUseId": "tooluse_ao3rE54uq1AdefFV7OQHAp",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 4,
                "total_lines": 9,
                "start_line": 1,
                "end_line": 9,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "فهرس المحاور"
                  },
                  {
                    "line": 2,
                    "text": "69سؤاال في  9محاور"
                  },
                  {
                    "line": 3,
                    "text": "طلب التصرف                الحساب والدخول                                 أسئلة عامة"
                  },
                  {
                    "line": 4,
                    "text": "10أسئلة -الشريحة 11   03        8أسئلة -الشريحة 8   02                 9أسئلة -الشريحة 5        01"
                  },
                  {
                    "line": 5,
                    "text": "احتساب الضريبة            المستندات والمرفقات                  العقار وأنواع التصرف"
                  },
                  {
                    "line": 6,
                    "text": "8أسئلة -الشريحة 19   06       7أسئلة -الشريحة 16   05                 3أسئلة -الشريحة 15       04"
                  },
                  {
                    "line": 7,
                    "text": "الدعم الفني          المتابعة والمخالصة                        السداد اإللكتروني"
                  },
                  {
                    "line": 8,
                    "text": "9أسئلة -الشريحة 28   09       7أسئلة -الشريحة 25   08                 8أسئلة -الشريحة 22       07"
                  },
                  {
                    "line": 9,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 4"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 12659,
    "output_tokens": 91,
    "total_tokens": 12750,
    "provider_total_tokens": 12750,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11739,
    "cache_write_input_tokens": 919
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7922159059999103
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_HrPEMiptuWkNLp0e7S282T",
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
        "inputTokens": 919,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11739,
    "cacheReadInputTokens": 11739,
    "cacheWriteInputTokenCount": 919,
    "cacheWriteInputTokens": 919,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 12750
  },
  "metrics": {
    "latencyMs": 1090
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_HrPEMiptuWkNLp0e7S282T",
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
          "toolUseId": "tooluse_HrPEMiptuWkNLp0e7S282T",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 5,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 01من 3"
                  },
                  {
                    "line": 2,
                    "text": "أسئلة عامة"
                  },
                  {
                    "line": 3,
                    "text": "ما هي منظومة وتطبيق التصرفات العقارية؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "خدمة إلكترونية تابعة لمصلحة الضرائب المصرية تتيح لك تسجيل التصرف العقاري ،وإدخال البيانات ورفع المستندات ،ومتابعة حالة الطلب ،وسداد المستحقات إلكترونيا،"
                  },
                  {
                    "line": 6,
                    "text": "واستخراج شهادة المخالصة والتحقق منها ،وفقا للخدمات المتاحة بالمنظومة."
                  },
                  {
                    "line": 7,
                    "text": "ما الهدف من التطبيق؟"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "تبسيط اإلجراءات ،وتقليل الحاجة إلى التوجه للمأمورية ،وتوحيد البيانات ،وتمكين الممول من متابعة معاملته إلكترونيا."
                  },
                  {
                    "line": 10,
                    "text": "هل التطبيق متاح لجميع المحافظات؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "يُطلق التطبيق ويتوسع تدريجيا وفق المراحل التي تعلنها المصلحة .المرحلة الحالية متاحة لممولي محافظات القاهرة و الجيزه و القليوبيه ومحافظة اإلسكندرية."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 5"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 13746,
    "output_tokens": 91,
    "total_tokens": 13837,
    "provider_total_tokens": 13837,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12658,
    "cache_write_input_tokens": 1087
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.756002398997225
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_ScsxqXQv6jRgSd5IDcaQIh",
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
        "inputTokens": 1087,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12658,
    "cacheReadInputTokens": 12658,
    "cacheWriteInputTokenCount": 1087,
    "cacheWriteInputTokens": 1087,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 13837
  },
  "metrics": {
    "latencyMs": 1049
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_ScsxqXQv6jRgSd5IDcaQIh",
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
          "toolUseId": "tooluse_ScsxqXQv6jRgSd5IDcaQIh",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 6,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  2- 01من 3"
                  },
                  {
                    "line": 2,
                    "text": "أسئلة عامة"
                  },
                  {
                    "line": 3,
                    "text": "من يمكنه استخدام التطبيق في المرحلة المتاحة؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "يُحدَّد نطاق المستفيدين وفق مرحلة التشغيل المعلنة ،سواء للممول المس ّجل بمصلحه الضرائب أو غير المس ّجل ،وبحسب محل اإلقامة أو ملف النشاط الرئيسي."
                  },
                  {
                    "line": 6,
                    "text": "هل يُشترط وجود رقم تسجيل ضريبي الستخدام المنظومة؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "ال .تتيح المنظومة الخدمة لكل من الممول المس ّجل وغير المس ّجل ،وفقا لنطاق الخدمة وإجراءات المنظومة."
                  },
                  {
                    "line": 9,
                    "text": "هل يمكن إنجاز اإلجراءات دون زيارة المأمورية؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "نعم ،في الحاالت التي يمكن استكمالها إلكترونيا .وقد تتطلب بعض الحاالت استكمال مستندات أو إجراءات إضافية وفقا لحالة الطلب ونتيجة المراجعة أو الفحص."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 6"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 14803,
    "output_tokens": 91,
    "total_tokens": 14894,
    "provider_total_tokens": 14894,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13745,
    "cache_write_input_tokens": 1057
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7558927680001943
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_2HFvXe5N3r4pT2IcXl4gIU",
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
        "inputTokens": 1057,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13745,
    "cacheReadInputTokens": 13745,
    "cacheWriteInputTokenCount": 1057,
    "cacheWriteInputTokens": 1057,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 14894
  },
  "metrics": {
    "latencyMs": 1057
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_2HFvXe5N3r4pT2IcXl4gIU",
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
          "toolUseId": "tooluse_2HFvXe5N3r4pT2IcXl4gIU",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 7,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 01من 3"
                  },
                  {
                    "line": 2,
                    "text": "أسئلة عامة"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن استخدام التطبيق من الهاتف المحمول؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "نعم .يمكنك الدخول إلى المنصة اإللكترونية من أي جهاز متصل باإلنترنت ،أو تحميل تطبيق التصرفات العقارية ،مع مراعاة المتطلبات الفنية المعلنة."
                  },
                  {
                    "line": 6,
                    "text": "هل الخدمة متاحة على مدار الساعة؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،الخدمة متاحة إلكترونيا على مدار الساعة ،باستثناء فترات الصيانة أو التحديثات الفنية التي قد يُعلن عنها."
                  },
                  {
                    "line": 9,
                    "text": "ما رقم الدعم والشكاوى؟"
                  },
                  {
                    "line": 10,
                    "text": "9"
                  },
                  {
                    "line": 11,
                    "text": "الرقم المختصر للدعم 16395"
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 7"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 15743,
    "output_tokens": 91,
    "total_tokens": 15834,
    "provider_total_tokens": 15834,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14802,
    "cache_write_input_tokens": 940
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7987895810001646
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_Tln1p978vGa22Nm4gjzqh6",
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
        "inputTokens": 940,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14802,
    "cacheReadInputTokens": 14802,
    "cacheWriteInputTokenCount": 940,
    "cacheWriteInputTokens": 940,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 15834
  },
  "metrics": {
    "latencyMs": 1082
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_Tln1p978vGa22Nm4gjzqh6",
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
          "toolUseId": "tooluse_Tln1p978vGa22Nm4gjzqh6",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 8,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 02من 3"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء الحساب وتسجيل الدخول"
                  },
                  {
                    "line": 3,
                    "text": "كيف يتم إنشاء حساب جديد؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "اختر «إنشاء حساب جديد ← »أدخل البيانات المطلوبة ←أدخل رقم الهاتف ←أكمل التحقق من رقم الهاتف ←أنشئ كلمة المرور .بعد إتمام التسجيل يمكنك تسجيل الدخول"
                  },
                  {
                    "line": 6,
                    "text": "إلى حسابك."
                  },
                  {
                    "line": 7,
                    "text": "ما البيانات األساسية المطلوبة إلنشاء الحساب؟"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "تتضمن عادة بيانات الهوية ورقم الهاتف وبيانات التواصل ،وقد تختلف الحقول بحسب صفة المستخدم وحالة التسجيل الضريبي."
                  },
                  {
                    "line": 10,
                    "text": "هل يجب أن يكون رقم الهاتف مس ّجل باسم صاحب الحساب؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "نعم .استخدم رقم هاتف صحيحا ومتاحا الستقبال رسائل التحقق ،ويكون مرتبطا بالرقم القومي للممول المصري صاحب الحساب وفقا لضوابط المنظومة."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 8"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 16823,
    "output_tokens": 91,
    "total_tokens": 16914,
    "provider_total_tokens": 16914,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15742,
    "cache_write_input_tokens": 1080
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8650644709996413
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_EpWYfhmo0vPW37j8mkGKoJ",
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
        "inputTokens": 1080,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15742,
    "cacheReadInputTokens": 15742,
    "cacheWriteInputTokenCount": 1080,
    "cacheWriteInputTokens": 1080,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 16914
  },
  "metrics": {
    "latencyMs": 1119
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_EpWYfhmo0vPW37j8mkGKoJ",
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
          "toolUseId": "tooluse_EpWYfhmo0vPW37j8mkGKoJ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 9,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 02من 3"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء الحساب وتسجيل الدخول"
                  },
                  {
                    "line": 3,
                    "text": "ماذا أفعل إذا نسيت كلمة المرور؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "استخدم خيار «هل نسيت كلمة المرور؟ »واتبع خطوات التحقق وإعادة التعيين."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن تغيير رقم الهاتف الخاص بالحساب؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،من خالل إعدادات الحساب ،ويجب أن يكون الرقم الجديد مس ّجال بالرقم القومي الخاص بالممول."
                  },
                  {
                    "line": 9,
                    "text": "ماذا أفعل إذا ارتبط الرقم القومي بأكثر من رقم تسجيل ضريبي؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "تو ّجه إلى المأمورية المختصة أو اإلدارة المركزية للحاسب اآللي لتوحيد بيانات التسجيل."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 9"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 17794,
    "output_tokens": 91,
    "total_tokens": 17885,
    "provider_total_tokens": 17885,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16822,
    "cache_write_input_tokens": 971
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.948975404000521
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_gBG3PZqMlLOPWhtEWffW4X",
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
        "inputTokens": 971,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16822,
    "cacheReadInputTokens": 16822,
    "cacheWriteInputTokenCount": 971,
    "cacheWriteInputTokens": 971,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 17885
  },
  "metrics": {
    "latencyMs": 1071
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_gBG3PZqMlLOPWhtEWffW4X",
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
          "toolUseId": "tooluse_gBG3PZqMlLOPWhtEWffW4X",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 10,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  3 - 02من 3"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء الحساب وتسجيل الدخول"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن إنشاء أكثر من حساب للرقم القومي نفسه؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "ال .يجوز إنشاء أكثر من حساب للرقم القومي نفسه."
                  },
                  {
                    "line": 6,
                    "text": "ماذا أفعل عند ظهور رسالة »بيانات الدخول غير صحيحة«؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "أعد إدخال البيانات بعناية ،ثم استخدم استعادة كلمة المرور ،وتواصل مع الدعم على 16395إذا استمرت الرسالة."
                  },
                  {
                    "line": 9,
                    "text": "نصيحة سريعة"
                  },
                  {
                    "line": 10,
                    "text": "حساب واحد لكل رقم قومي ،وهاتف مس ّجل باسمك؛ احفظ بيانات الدخول وال تشاركها مع أي جهة."
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 10"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 18734,
    "output_tokens": 91,
    "total_tokens": 18825,
    "provider_total_tokens": 18825,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17793,
    "cache_write_input_tokens": 940
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7801030259979598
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZYh3lfbwGIUWsovDMHBcMA",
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
        "inputTokens": 940,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17793,
    "cacheReadInputTokens": 17793,
    "cacheWriteInputTokenCount": 940,
    "cacheWriteInputTokens": 940,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 18825
  },
  "metrics": {
    "latencyMs": 1055
  }
}
```

## API call 13

[Full submitted request](api_calls/013.request.json) · [Native provider response](api_calls/013.response.json)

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

23 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZYh3lfbwGIUWsovDMHBcMA",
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
          "toolUseId": "tooluse_ZYh3lfbwGIUWsovDMHBcMA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 11,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 03من 4"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء طلب التصرف العقاري"
                  },
                  {
                    "line": 3,
                    "text": "كيف أقوم بتقديم عملية بيع جديدة؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "أرفق عقد البيع وأي مستند آخر يدل على الملكية ،ثم استكمل بيانات الطلب."
                  },
                  {
                    "line": 6,
                    "text": "ما البيانات المطلوبة عن المتصرف (البائع)؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "تُستخدم بياناتك الشخصية المس ّجلة عند إنشاء الحساب ،وتُراجع أثناء تسجيل عملية البيع للتأكد من صحتها ومطابقتها لمتطلبات المنظومة."
                  },
                  {
                    "line": 9,
                    "text": "ما البيانات المطلوبة عن المشتري (المتصرف إليه)؟"
                  },
                  {
                    "line": 10,
                    "text": "3"
                  },
                  {
                    "line": 11,
                    "text": "بيانات الهوية و رقم الهاتف والصفة ،وأي بيانات أخرى يطلبها التطبيق بحسب نوع التصرف."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 11"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19711,
    "output_tokens": 91,
    "total_tokens": 19802,
    "provider_total_tokens": 19802,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18733,
    "cache_write_input_tokens": 977
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8818915119991289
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_YSkWxhvPr2oj9rVCNk7M32",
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
        "inputTokens": 977,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18733,
    "cacheReadInputTokens": 18733,
    "cacheWriteInputTokenCount": 977,
    "cacheWriteInputTokens": 977,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 19802
  },
  "metrics": {
    "latencyMs": 1160
  }
}
```

## API call 14

[Full submitted request](api_calls/014.request.json) · [Native provider response](api_calls/014.response.json)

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

25 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_YSkWxhvPr2oj9rVCNk7M32",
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
          "toolUseId": "tooluse_YSkWxhvPr2oj9rVCNk7M32",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 12,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 -03من 4"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء طلب التصرف العقاري"
                  },
                  {
                    "line": 3,
                    "text": "ما البيانات المطلوبة عن العقار؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "العنوان والمحافظة والمنطقة ونوع العقار ومساحته وبيانات الملكية ،وأي محددات أخرى تظهر بالنموذج."
                  },
                  {
                    "line": 6,
                    "text": "ما المقصود بتاريخ التصرف؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "هو التاريخ المثبت بعقد البيع أو محرر التصرف ،ويُدخل كما هو مثبت بالمستند."
                  },
                  {
                    "line": 9,
                    "text": "ما المقصود بقيمة التصرف؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "هي مبلغ البيع المثبت بعقد البيع أو محرر التصرف ،ويُدخل كما هو مثبت بالمستند ،ويخضع للمراجعة وفق أحكام القانون."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 12"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20657,
    "output_tokens": 91,
    "total_tokens": 20748,
    "provider_total_tokens": 20748,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19710,
    "cache_write_input_tokens": 946
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8821360420006386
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_vvMUYhh5G26IXegwDFpPRZ",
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
        "inputTokens": 946,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19710,
    "cacheReadInputTokens": 19710,
    "cacheWriteInputTokenCount": 946,
    "cacheWriteInputTokens": 946,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 20748
  },
  "metrics": {
    "latencyMs": 1111
  }
}
```

## API call 15

[Full submitted request](api_calls/015.request.json) · [Native provider response](api_calls/015.response.json)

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

27 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_vvMUYhh5G26IXegwDFpPRZ",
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
          "toolUseId": "tooluse_vvMUYhh5G26IXegwDFpPRZ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 13,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 03من 4"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء طلب التصرف العقاري"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن تقديم طلب يشمل أكثر من عقار أو وحدة أو شقة؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "ال .إذا كانت العقارات مستقلة يلزم إنشاء طلب مستقل لكل عقار أو وحدة أو شقة."
                  },
                  {
                    "line": 6,
                    "text": "إذا كان العقار مملوكا ألكثر من شخص ،فكيف يتم تسجيل البيع؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "يلتزم كل متصرف (بائع) بإنشاء واستخدام حسابه الخاص ،وتسجيل واقعة البيع من خالله ،وإدخال نسبة حصته من التصرف وفقا للمستندات المؤيدة للملكية."
                  },
                  {
                    "line": 9,
                    "text": "القاعدة الذهبية :طلب واحد =عقار واحد ،وبائع واحد =حساب واحد."
                  },
                  {
                    "line": 10,
                    "text": "مثال  :شقه مملوكه الخوين يتم تسجيل حصه كل بائع بحسابه و بحصته و بنسبه ملكيته في الوحده المباعه"
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 13"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 21685,
    "output_tokens": 91,
    "total_tokens": 21776,
    "provider_total_tokens": 21776,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20656,
    "cache_write_input_tokens": 1028
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9786028359994816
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_40Js1tgiHmGNig0o24Sq9d",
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
        "inputTokens": 1028,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20656,
    "cacheReadInputTokens": 20656,
    "cacheWriteInputTokenCount": 1028,
    "cacheWriteInputTokens": 1028,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 21776
  },
  "metrics": {
    "latencyMs": 1113
  }
}
```

## API call 16

[Full submitted request](api_calls/016.request.json) · [Native provider response](api_calls/016.response.json)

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

29 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_40Js1tgiHmGNig0o24Sq9d",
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
          "toolUseId": "tooluse_40Js1tgiHmGNig0o24Sq9d",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 14,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 4 - 03من 4"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء طلب التصرف العقاري"
                  },
                  {
                    "line": 3,
                    "text": "هل توجد محددات لتحويل التصرف العقاري للفحص؟"
                  },
                  {
                    "line": 4,
                    "text": "9"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،يتم تحويل بعض التصرفات العقارية للفحص وفقا لقواعد ومعايير العمل المعتمدة لدى مصلحة الضرائب المصرية."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن إلغاء الطلب؟"
                  },
                  {
                    "line": 7,
                    "text": "10"
                  },
                  {
                    "line": 8,
                    "text": "ال .يمكن إلغاء الطلب بعد تقديمه."
                  },
                  {
                    "line": 9,
                    "text": "قبل الضغط على »إرسال«"
                  },
                  {
                    "line": 10,
                    "text": "راجع بيانات المشتري والعقار والقيمة والمرفقات جيدا؛ فالطلب المقدَّم ال يمكن إلغاؤه."
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 14"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 16,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22595,
    "output_tokens": 91,
    "total_tokens": 22686,
    "provider_total_tokens": 22686,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21684,
    "cache_write_input_tokens": 910
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0181192550007836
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_FP2n3wSZ1x1S52fPUWxBUg",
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
        "inputTokens": 910,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21684,
    "cacheReadInputTokens": 21684,
    "cacheWriteInputTokenCount": 910,
    "cacheWriteInputTokens": 910,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 22686
  },
  "metrics": {
    "latencyMs": 1089
  }
}
```

## API call 17

[Full submitted request](api_calls/017.request.json) · [Native provider response](api_calls/017.response.json)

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

31 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_FP2n3wSZ1x1S52fPUWxBUg",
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
          "toolUseId": "tooluse_FP2n3wSZ1x1S52fPUWxBUg",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 15,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 04"
                  },
                  {
                    "line": 2,
                    "text": "بيانات العقار وأنواع التصرف"
                  },
                  {
                    "line": 3,
                    "text": "ما أنواع العقارات التي يمكن تسجيلها؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "تُحدَّد األنواع من القائمة المتاحة بالتطبيق ،مثل الوحدات السكنية والتجارية واألراضي وغيرها بحسب نطاق الخدمة."
                  },
                  {
                    "line": 6,
                    "text": "ما المقصود بنسبة حصة المتصرف؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "هي نسبة ملكية المتصرف في العقار أو الوحدة محل التصرف وفقا للمستندات المؤيدة للملكية ،وليست نسبة مساحة الوحدة من مساحة العقار أو األرض و في حاله وجود بائع"
                  },
                  {
                    "line": 9,
                    "text": "واحد بالعقد تكون نسبه الملكيه.%100"
                  },
                  {
                    "line": 10,
                    "text": "كيف يُعالَج التصرف في عقار موروث؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "كل وارث يقدّم من حسابه                                            حصة كل وارث                                              إعلم الوراثة"
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 15"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 23597,
    "output_tokens": 91,
    "total_tokens": 23688,
    "provider_total_tokens": 23688,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22594,
    "cache_write_input_tokens": 1002
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9341957149990776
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_j3Jr95w4QnSh96wpSzDAOt",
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
        "inputTokens": 1002,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22594,
    "cacheReadInputTokens": 22594,
    "cacheWriteInputTokenCount": 1002,
    "cacheWriteInputTokens": 1002,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 23688
  },
  "metrics": {
    "latencyMs": 1073
  }
}
```

## API call 18

[Full submitted request](api_calls/018.request.json) · [Native provider response](api_calls/018.response.json)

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

33 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_j3Jr95w4QnSh96wpSzDAOt",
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
          "toolUseId": "tooluse_j3Jr95w4QnSh96wpSzDAOt",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 16,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 05من 3"
                  },
                  {
                    "line": 2,
                    "text": "المستندات والمرفقات"
                  },
                  {
                    "line": 3,
                    "text": "كيف يتم إضافة مستندات العقار؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "تختلف المستندات المطلوبة وفقا لنوع التصرف وحالة العقار .يجب رفع عقد البيع والمستندات المطلوبة للحالة كما تظهر بالمنظومة."
                  },
                  {
                    "line": 6,
                    "text": "هل تختلف المستندات باختلف نوع التصرف؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،بحسب طبيعة وحالة التصرف ،وفقا لما تحدده المنظومة لكل حالة:"
                  },
                  {
                    "line": 9,
                    "text": "بيع بالتقسيط                                    عقار موروث"
                  },
                  {
                    "line": 10,
                    "text": "عقود البيع ومستندات الحالة تُرفع بصيغة PDFفقط"
                  },
                  {
                    "line": 11,
                    "text": "صور الهاتف مقبولة لرفع الرقم القومي للبائع فقط                 PDF"
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 16"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 24544,
    "output_tokens": 91,
    "total_tokens": 24635,
    "provider_total_tokens": 24635,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23596,
    "cache_write_input_tokens": 947
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0705305880001106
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_fwT9l8Iysq2sHngyZBKzPR",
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
        "inputTokens": 947,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23596,
    "cacheReadInputTokens": 23596,
    "cacheWriteInputTokenCount": 947,
    "cacheWriteInputTokens": 947,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 24635
  },
  "metrics": {
    "latencyMs": 1087
  }
}
```

## API call 19

[Full submitted request](api_calls/019.request.json) · [Native provider response](api_calls/019.response.json)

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

35 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_fwT9l8Iysq2sHngyZBKzPR",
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
          "toolUseId": "tooluse_fwT9l8Iysq2sHngyZBKzPR",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 17,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 05من 3"
                  },
                  {
                    "line": 2,
                    "text": "المستندات والمرفقات"
                  },
                  {
                    "line": 3,
                    "text": "ما الصيغ المقبولة للملفات؟"
                  },
                  {
                    "line": 4,
                    "text": "3"
                  },
                  {
                    "line": 5,
                    "text": "يُشترط رفع عقد البيع والمستندات المتعلقة بحالة البيع بصيغة  ،PDFوفقا للضوابط الفنية الظاهرة في شاشة رفع المستندات."
                  },
                  {
                    "line": 6,
                    "text": "هل يوجد حد أقصى لحجم المرفق؟"
                  },
                  {
                    "line": 7,
                    "text": "4"
                  },
                  {
                    "line": 8,
                    "text": "نعم .التزم بالحجم األقصى الظاهر في شاشة الرفع ،وقد يختلف حسب نوع المستند أو تحديثات النظام."
                  },
                  {
                    "line": 9,
                    "text": "لماذا يتم رفض المرفق؟"
                  },
                  {
                    "line": 10,
                    "text": "5"
                  },
                  {
                    "line": 11,
                    "text": "ألحد األسباب األربعة التالية:"
                  },
                  {
                    "line": 12,
                    "text": "ملف تالف         اسم ملف غير مقبول                            حجم زائد                           صيغة غير مدعومة"
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 17"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25500,
    "output_tokens": 91,
    "total_tokens": 25591,
    "provider_total_tokens": 25591,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24543,
    "cache_write_input_tokens": 956
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.984683856000629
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_H1ozlDPrLmjZllpBy12eJW",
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
        "inputTokens": 956,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24543,
    "cacheReadInputTokens": 24543,
    "cacheWriteInputTokenCount": 956,
    "cacheWriteInputTokens": 956,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 25591
  },
  "metrics": {
    "latencyMs": 1132
  }
}
```

## API call 20

[Full submitted request](api_calls/020.request.json) · [Native provider response](api_calls/020.response.json)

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

37 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_H1ozlDPrLmjZllpBy12eJW",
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
          "toolUseId": "tooluse_H1ozlDPrLmjZllpBy12eJW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 18,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 05من 3"
                  },
                  {
                    "line": 2,
                    "text": "المستندات والمرفقات"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن استبدال المرفق؟"
                  },
                  {
                    "line": 4,
                    "text": "6"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،قبل تقديم عملية البيع فقط."
                  },
                  {
                    "line": 6,
                    "text": "هل تُقبل الصور الملتقطة بالهاتف؟"
                  },
                  {
                    "line": 7,
                    "text": "7"
                  },
                  {
                    "line": 8,
                    "text": "تُقبل إذا كانت الصيغة مدعومة والصورة واضحة ،ويُفضّل المسح الضوئي عالي الوضوح .تُستخدم الصور لرفع هوية المتصرف فقط ،أما عقود البيع فتُرفق بصيغة PDF"
                  },
                  {
                    "line": 9,
                    "text": "فقط."
                  },
                  {
                    "line": 10,
                    "text": "ملف ← PDFالعقود ومستندات الحالة                                                            صورة بالهاتف ←بطاقة الهوية"
                  },
                  {
                    "line": 11,
                    "text": "مسح ضوئي عالي الوضوح بحجم مناسب                                                  واضحة ،كاملة الحواف ،بدون انعكاس ضوء"
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 18"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 26469,
    "output_tokens": 91,
    "total_tokens": 26560,
    "provider_total_tokens": 26560,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25499,
    "cache_write_input_tokens": 969
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.93375364700114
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_5F91B4uwUcp4roX81dux5t",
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
        "inputTokens": 969,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25499,
    "cacheReadInputTokens": 25499,
    "cacheWriteInputTokenCount": 969,
    "cacheWriteInputTokens": 969,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 26560
  },
  "metrics": {
    "latencyMs": 1090
  }
}
```

## API call 21

[Full submitted request](api_calls/021.request.json) · [Native provider response](api_calls/021.response.json)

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

39 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_5F91B4uwUcp4roX81dux5t",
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
          "toolUseId": "tooluse_5F91B4uwUcp4roX81dux5t",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 19,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  1 - 06من 3"
                  },
                  {
                    "line": 2,
                    "text": "احتساب الضريبة"
                  },
                  {
                    "line": 3,
                    "text": "كيف يتم احتساب ضريبة التصرفات العقارية؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "تُحتسب الضريبة إلكترونيا وفقا ألحكام القانون وقواعد االحتساب المعتمدة بالمنظومة بواقع  %2.5من اجمالي مبلغ البيع."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن تعديل قيمة التصرف بعد االحتساب؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "ال يمكن تعديل قيمه التصرف بعد تقديم عمليه البيع لكن يمكن تعديلها فقط قبل تقديم عمليه البيع و في حاله عدم توافق مبلغ البيع مع القيمه االسترشاديه."
                  },
                  {
                    "line": 9,
                    "text": "لماذا قد تختلف قيمة الضريبة بعد الفحص؟"
                  },
                  {
                    "line": 10,
                    "text": "3"
                  },
                  {
                    "line": 11,
                    "text": "إذا كان التصرف العقاري قيد الفحص ،تتحدد قيمة الضريبة النهائية وفقا لنتيجة الفحص."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 19"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 27479,
    "output_tokens": 91,
    "total_tokens": 27570,
    "provider_total_tokens": 27570,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26468,
    "cache_write_input_tokens": 1010
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.001919419002661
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_pXnh93MallSpDl3kXPxP3R",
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
        "inputTokens": 1010,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26468,
    "cacheReadInputTokens": 26468,
    "cacheWriteInputTokenCount": 1010,
    "cacheWriteInputTokens": 1010,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 27570
  },
  "metrics": {
    "latencyMs": 1137
  }
}
```

## API call 22

[Full submitted request](api_calls/022.request.json) · [Native provider response](api_calls/022.response.json)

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

41 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_pXnh93MallSpDl3kXPxP3R",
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
          "toolUseId": "tooluse_pXnh93MallSpDl3kXPxP3R",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 20,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 06من 3"
                  },
                  {
                    "line": 2,
                    "text": "احتساب الضريبة"
                  },
                  {
                    "line": 3,
                    "text": "كيف يتم تطبيق الغرامات على التصرف؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "تُطبَّق الغرامات وفقا الحكام القانون  91لسنه  2005الخاصة بغرامات التصرفات العقارية."
                  },
                  {
                    "line": 6,
                    "text": "كيف يتم إخطار الممول بالفروق الضريبية؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "تظهر الفروق على حالة الطلب أو من خالل اإلشعارات ،ويمكن سدادها إلكترونيا وفق ما يتيحه التطبيق."
                  },
                  {
                    "line": 9,
                    "text": "هل يمكن االعتراض على الفروق؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "نعم ،من خالل مسار الطعن المقرر قانونا مع تقديم المستندات المؤيدة."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 20"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 22,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28403,
    "output_tokens": 91,
    "total_tokens": 28494,
    "provider_total_tokens": 28494,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27478,
    "cache_write_input_tokens": 924
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1888545990004786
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_QJkk8bDWcr043I3eV9lZsj",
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
        "inputTokens": 924,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27478,
    "cacheReadInputTokens": 27478,
    "cacheWriteInputTokenCount": 924,
    "cacheWriteInputTokens": 924,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 28494
  },
  "metrics": {
    "latencyMs": 1159
  }
}
```

## API call 23

[Full submitted request](api_calls/023.request.json) · [Native provider response](api_calls/023.response.json)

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

43 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_QJkk8bDWcr043I3eV9lZsj",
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
          "toolUseId": "tooluse_QJkk8bDWcr043I3eV9lZsj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 21,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 06من 3"
                  },
                  {
                    "line": 2,
                    "text": "احتساب الضريبة"
                  },
                  {
                    "line": 3,
                    "text": "هل يؤثر اختلف القيمة بين العقد والمستندات األخرى؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،قد يؤدي االختالف إلى طلب إيضاح أو مستندات إضافية أو إعادة مراجعة القيمة."
                  },
                  {
                    "line": 6,
                    "text": "متى أحتاج إلى مراجعة المأمورية؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "في الحاالت القانونية أو الضريبية المعقدة يُفضّل الرجوع إلى المختصين أو المأمورية وقنوات الدعم الرسمية."
                  },
                  {
                    "line": 9,
                    "text": "لتجنّب الفروق والمراجعة"
                  },
                  {
                    "line": 10,
                    "text": "أدخل القيمة والتاريخ كما هما في العقد تماما ،وتأكد من تطابقهما مع باقي المستندات."
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 21"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 29329,
    "output_tokens": 91,
    "total_tokens": 29420,
    "provider_total_tokens": 29420,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28402,
    "cache_write_input_tokens": 926
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0600929879983596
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_9wG4XhcZteoGtM5oV2UmA0",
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
        "inputTokens": 926,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28402,
    "cacheReadInputTokens": 28402,
    "cacheWriteInputTokenCount": 926,
    "cacheWriteInputTokens": 926,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 29420
  },
  "metrics": {
    "latencyMs": 1058
  }
}
```

## API call 24

[Full submitted request](api_calls/024.request.json) · [Native provider response](api_calls/024.response.json)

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

45 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_9wG4XhcZteoGtM5oV2UmA0",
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
          "toolUseId": "tooluse_9wG4XhcZteoGtM5oV2UmA0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 22,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  1 - 07من 3"
                  },
                  {
                    "line": 2,
                    "text": "السداد اإللكتروني"
                  },
                  {
                    "line": 3,
                    "text": "ما طرق السداد المتاحة؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "عند صدور مطالبة واجبة السداد تتاح وسائل السداد اإللكتروني المعتمدة داخل المنظومة ،ومنها الدفع بالبطاقات االئتمانية ،وفقا لخيارات السداد الظاهرة لك .ويمكن أيضا السداد"
                  },
                  {
                    "line": 6,
                    "text": "من خالل فروع البنك."
                  },
                  {
                    "line": 7,
                    "text": "متى يمكن السداد؟"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "بعد اكتمال االحتساب وصدور مطالبة قابلة للسداد على االبلكيشن."
                  },
                  {
                    "line": 10,
                    "text": "متى يتم سداد مطالبة الغرامة؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "بعد سداد المطالبة األساسية كليا."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 22"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 24,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30262,
    "output_tokens": 91,
    "total_tokens": 30353,
    "provider_total_tokens": 30353,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29328,
    "cache_write_input_tokens": 933
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.115614825001103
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_mH1kjTIJ6MKpu9fDZies3M",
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
        "inputTokens": 933,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29328,
    "cacheReadInputTokens": 29328,
    "cacheWriteInputTokenCount": 933,
    "cacheWriteInputTokens": 933,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 30353
  },
  "metrics": {
    "latencyMs": 1113
  }
}
```

## API call 25

[Full submitted request](api_calls/025.request.json) · [Native provider response](api_calls/025.response.json)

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

47 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_mH1kjTIJ6MKpu9fDZies3M",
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
          "toolUseId": "tooluse_mH1kjTIJ6MKpu9fDZies3M",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 23,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 07من 3"
                  },
                  {
                    "line": 2,
                    "text": "السداد اإللكتروني"
                  },
                  {
                    "line": 3,
                    "text": "ماذا أفعل إذا فشلت عملية السداد؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "ال تكرر عملية الدفع فورا؛ تأكد أوال من كشف حسابك البنكي وحالة الطلب ،ثم أعد المحاولة أو تواصل مع الدعم مع االحتفاظ بالرقم المرجعي للعملية."
                  },
                  {
                    "line": 6,
                    "text": "تم الخصم ولم تتغير حالة الطلب ،ماذا أفعل؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "ال تعاود السداد قبل التأكد من حالة العملية .احتفظ بإيصال أو مرجع عملية السداد ،ثم تحقق من حالة الطلب .وإذا لم تُحدَّث الحالة ،تواصل مع الدعم ّ"
                  },
                  {
                    "line": 9,
                    "text": "وزودهم بمرجع العملية."
                  },
                  {
                    "line": 10,
                    "text": "ال تدفع مرتين!"
                  },
                  {
                    "line": 11,
                    "text": "انتظر تحديث الحالة واحتفظ بمرجع العملية ،فهو أول ما سيطلبه فريق الدعم."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 23"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 25,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31284,
    "output_tokens": 91,
    "total_tokens": 31375,
    "provider_total_tokens": 31375,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30261,
    "cache_write_input_tokens": 1022
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9948996140010422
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 24
            },
            "name": "read_document",
            "toolUseId": "tooluse_x151t2XG5J0uG9ci3JHqPc",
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
        "inputTokens": 1022,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30261,
    "cacheReadInputTokens": 30261,
    "cacheWriteInputTokenCount": 1022,
    "cacheWriteInputTokens": 1022,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 31375
  },
  "metrics": {
    "latencyMs": 1056
  }
}
```

## API call 26

[Full submitted request](api_calls/026.request.json) · [Native provider response](api_calls/026.response.json)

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

49 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 24
          },
          "name": "read_document",
          "toolUseId": "tooluse_x151t2XG5J0uG9ci3JHqPc",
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
          "toolUseId": "tooluse_x151t2XG5J0uG9ci3JHqPc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 24,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  3 - 07من 3"
                  },
                  {
                    "line": 2,
                    "text": "السداد اإللكتروني"
                  },
                  {
                    "line": 3,
                    "text": "هل يصدر إيصال إلكتروني؟"
                  },
                  {
                    "line": 4,
                    "text": "6"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،يمكن استخراج ما يثبت السداد بعد نجاح العملية وتحديث الطلب."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن طباعة إيصال السداد؟"
                  },
                  {
                    "line": 7,
                    "text": "7"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،من خالل خيار الطباعة ،أو بحفظ نسخة إلكترونية إذا كان ذلك متاحا."
                  },
                  {
                    "line": 9,
                    "text": "هل يمكن السداد الجزئي؟"
                  },
                  {
                    "line": 10,
                    "text": "8"
                  },
                  {
                    "line": 11,
                    "text": "نعم يمكن سداد الضريبه جزئيا مع مراعاه مدد السداد القانونيه لتجنب احتساب مقابل تأخير علي الجزء الغير مسدد ."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 24"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 26,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32201,
    "output_tokens": 91,
    "total_tokens": 32292,
    "provider_total_tokens": 32292,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31283,
    "cache_write_input_tokens": 917
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9684782749973238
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_MzsxPpYEsxCZ97eO12fwmM",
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
        "inputTokens": 917,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31283,
    "cacheReadInputTokens": 31283,
    "cacheWriteInputTokenCount": 917,
    "cacheWriteInputTokens": 917,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 32292
  },
  "metrics": {
    "latencyMs": 1026
  }
}
```

## API call 27

[Full submitted request](api_calls/027.request.json) · [Native provider response](api_calls/027.response.json)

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

51 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_MzsxPpYEsxCZ97eO12fwmM",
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
          "toolUseId": "tooluse_MzsxPpYEsxCZ97eO12fwmM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 25,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 08من 3"
                  },
                  {
                    "line": 2,
                    "text": "المتابعة وشهادة المخالصة"
                  },
                  {
                    "line": 3,
                    "text": "كيف أتابع حالة الطلب؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "من شاشة «إدارة عمليات البيع »بحسابك ،حيث تظهر الحالة وآخر إجراء والمطلوب منك."
                  },
                  {
                    "line": 6,
                    "text": "متى تصدر شهادة المخالصة؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "عند اكتمال الشروط األربعة التالية وفقا إلجراءات المنظومة:"
                  },
                  {
                    "line": 9,
                    "text": "انتهاء الفحص إن ُوجد   ال مبالغ مستحقة                    اعتماد السداد                         استكمال المتطلبات"
                  },
                  {
                    "line": 10,
                    "text": "كيف يتم استخراج شهادة المخالصة؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "من الطلب المكتمل عبر خيار استخراج أو تنزيل شهادة المخالصة."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 25"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 33146,
    "output_tokens": 91,
    "total_tokens": 33237,
    "provider_total_tokens": 33237,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32200,
    "cache_write_input_tokens": 945
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8955924980000418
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 26
            },
            "name": "read_document",
            "toolUseId": "tooluse_sjEepvaPXKWbDdYOMZK32c",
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
        "inputTokens": 945,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32200,
    "cacheReadInputTokens": 32200,
    "cacheWriteInputTokenCount": 945,
    "cacheWriteInputTokens": 945,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 33237
  },
  "metrics": {
    "latencyMs": 1096
  }
}
```

## API call 28

[Full submitted request](api_calls/028.request.json) · [Native provider response](api_calls/028.response.json)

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

53 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 26
          },
          "name": "read_document",
          "toolUseId": "tooluse_sjEepvaPXKWbDdYOMZK32c",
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
          "toolUseId": "tooluse_sjEepvaPXKWbDdYOMZK32c",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 26,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 08من 3"
                  },
                  {
                    "line": 2,
                    "text": "المتابعة وشهادة المخالصة"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن التحقق من صحة شهادة المخالصة؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،إلكترونيا من خالل خدمة المستعلم المتاحة بالمنظومة ،باستخدام رقم المخالصة والرقم القومي للبائع أو المشتري."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن إعادة تنزيل الشهادة؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،من سجل الطلبات ما دامت الشهادة متاحة بالحساب."
                  },
                  {
                    "line": 9,
                    "text": "للمشتري والجهات الرسمية"
                  },
                  {
                    "line": 10,
                    "text": "تحقق من الشهادة إلكترونيا قبل االعتماد عليها في أي إجراء."
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 26"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 28,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34046,
    "output_tokens": 91,
    "total_tokens": 34137,
    "provider_total_tokens": 34137,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33145,
    "cache_write_input_tokens": 900
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.121458375000657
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 27
            },
            "name": "read_document",
            "toolUseId": "tooluse_cyKppJB0hxe16QUw75RKhU",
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
        "inputTokens": 900,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33145,
    "cacheReadInputTokens": 33145,
    "cacheWriteInputTokenCount": 900,
    "cacheWriteInputTokens": 900,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 34137
  },
  "metrics": {
    "latencyMs": 1063
  }
}
```

## API call 29

[Full submitted request](api_calls/029.request.json) · [Native provider response](api_calls/029.response.json)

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

55 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 27
          },
          "name": "read_document",
          "toolUseId": "tooluse_cyKppJB0hxe16QUw75RKhU",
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
          "toolUseId": "tooluse_cyKppJB0hxe16QUw75RKhU",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 27,
                "total_lines": 9,
                "start_line": 1,
                "end_line": 9,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 08من 3"
                  },
                  {
                    "line": 2,
                    "text": "المتابعة وشهادة المخالصة"
                  },
                  {
                    "line": 3,
                    "text": "ماذا أفعل إذا كانت بيانات الشهادة غير صحيحة؟"
                  },
                  {
                    "line": 4,
                    "text": "6"
                  },
                  {
                    "line": 5,
                    "text": "ال تعتمد عليها في االستخدام الرسمي ،وقدّم طلب تصحيح أو تواصل مع الدعم لتقديم بالغ وفق اإلجراء المعتمد."
                  },
                  {
                    "line": 6,
                    "text": "هل الشهادة اإللكترونية قابلة للطباعة؟"
                  },
                  {
                    "line": 7,
                    "text": "7"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،يمكن حفظها وطباعتها."
                  },
                  {
                    "line": 9,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 29,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34878,
    "output_tokens": 91,
    "total_tokens": 34969,
    "provider_total_tokens": 34969,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34045,
    "cache_write_input_tokens": 832
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0018294860019523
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 28
            },
            "name": "read_document",
            "toolUseId": "tooluse_e6ljjavcz0u0Y6sD3m38qK",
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
        "inputTokens": 832,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34045,
    "cacheReadInputTokens": 34045,
    "cacheWriteInputTokenCount": 832,
    "cacheWriteInputTokens": 832,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 34969
  },
  "metrics": {
    "latencyMs": 1115
  }
}
```

## API call 30

[Full submitted request](api_calls/030.request.json) · [Native provider response](api_calls/030.response.json)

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

57 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 28
          },
          "name": "read_document",
          "toolUseId": "tooluse_e6ljjavcz0u0Y6sD3m38qK",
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
          "toolUseId": "tooluse_e6ljjavcz0u0Y6sD3m38qK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 28,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 09من 3"
                  },
                  {
                    "line": 2,
                    "text": "الدعم الفني والمشكلت الشائعة"
                  },
                  {
                    "line": 3,
                    "text": "صفحة التطبيق ال تفتح ،ماذا أفعل؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "وجرب متصفحا حديثا وامسح الذاكرة المؤقتة ،او يتم تحديث التطبيق من الهاتف ثم تواصل مع الدعم."
                  },
                  {
                    "line": 6,
                    "text": "ّ   تحقق من اإلنترنت ومن الرابط الرسمي،"
                  },
                  {
                    "line": 7,
                    "text": "لماذا ال يتم حفظ الطلب؟"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "تحقق من الحقول اإللزامية وصيغ البيانات والمرفقات ،ثم أعد المحاولة."
                  },
                  {
                    "line": 10,
                    "text": "لماذا تظهر بيانات غير متطابقة؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "قد يكون السبب خطأ إدخال أو اختالفا مع بيانات التسجيل؛ راجع البيانات واستخدم مسار التصحيح."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 28"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 30,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35859,
    "output_tokens": 91,
    "total_tokens": 35950,
    "provider_total_tokens": 35950,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34877,
    "cache_write_input_tokens": 981
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9891923449977185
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 29
            },
            "name": "read_document",
            "toolUseId": "tooluse_s7Far1LsJGwnUbBgYVbM2x",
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
        "inputTokens": 981,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34877,
    "cacheReadInputTokens": 34877,
    "cacheWriteInputTokenCount": 981,
    "cacheWriteInputTokens": 981,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 35950
  },
  "metrics": {
    "latencyMs": 1086
  }
}
```

## API call 31

[Full submitted request](api_calls/031.request.json) · [Native provider response](api_calls/031.response.json)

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

59 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 29
          },
          "name": "read_document",
          "toolUseId": "tooluse_s7Far1LsJGwnUbBgYVbM2x",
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
          "toolUseId": "tooluse_s7Far1LsJGwnUbBgYVbM2x",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 29,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 09من 3"
                  },
                  {
                    "line": 2,
                    "text": "الدعم الفني والمشكلت الشائعة"
                  },
                  {
                    "line": 3,
                    "text": "لماذا ال يظهر الطلب بعد اإلرسال؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "حدّث الصفحة وتحقق من فالتر البحث ومن الحساب المستخدم ،ثم تواصل مع الدعم إذا لم يظهر."
                  },
                  {
                    "line": 6,
                    "text": "لماذا ال يظهر المرفق بعد الرفع؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "تأكد من اكتمال التحميل ومن الصيغة والحجم ،ثم أعد الرفع قبل اإلرسال."
                  },
                  {
                    "line": 9,
                    "text": "كيف أبلغ عن مشكلة تقنية؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "اتصل على 16395أو استخدم قناة الشكاوى والدعم المعلنة ،مع ذكر رقم العملية ووصف المشكلة."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 29"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 31,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36802,
    "output_tokens": 91,
    "total_tokens": 36893,
    "provider_total_tokens": 36893,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35858,
    "cache_write_input_tokens": 943
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.169244004002394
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 30
            },
            "name": "read_document",
            "toolUseId": "tooluse_wb11MbCvlstYr7CgCPviGb",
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
        "inputTokens": 943,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35858,
    "cacheReadInputTokens": 35858,
    "cacheWriteInputTokenCount": 943,
    "cacheWriteInputTokens": 943,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 36893
  },
  "metrics": {
    "latencyMs": 1145
  }
}
```

## API call 32

[Full submitted request](api_calls/032.request.json) · [Native provider response](api_calls/032.response.json)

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

61 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 30
          },
          "name": "read_document",
          "toolUseId": "tooluse_wb11MbCvlstYr7CgCPviGb",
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
          "toolUseId": "tooluse_wb11MbCvlstYr7CgCPviGb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 30,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 09من 3"
                  },
                  {
                    "line": 2,
                    "text": "الدعم الفني والمشكلت الشائعة"
                  },
                  {
                    "line": 3,
                    "text": "هل أعيد إنشاء الطلب عند حدوث خطأ تقني؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "ال ،ليس قبل التأكد من عدم تسجيل الطلب ،حتى ال تنشأ طلبات مكررة."
                  },
                  {
                    "line": 6,
                    "text": "كيف أتعامل مع بطء رفع الملفات؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "قلّل حجم الملف مع الحفاظ على وضوحه ،واستخدم اتصاال مستقرا باإلنترنت."
                  },
                  {
                    "line": 9,
                    "text": "ما البيانات التي يجب ذكرها في البلغ؟"
                  },
                  {
                    "line": 10,
                    "text": "9"
                  },
                  {
                    "line": 11,
                    "text": "لقطة شاشة دون كشف كلمة المرور          نص رسالة الخطأ   الخطوات التي قمت بها          تاريخ ووقت المشكلة"
                  },
                  {
                    "line": 12,
                    "text": "الرقم القومي أو رقم التسجيل     رقم الطلب"
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 30"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 32,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37778,
    "output_tokens": 91,
    "total_tokens": 37869,
    "provider_total_tokens": 37869,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36801,
    "cache_write_input_tokens": 976
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.092797162000352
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 31
            },
            "name": "read_document",
            "toolUseId": "tooluse_gfb0WQ6rhoIjbzE8EhEnmM",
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
        "inputTokens": 976,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36801,
    "cacheReadInputTokens": 36801,
    "cacheWriteInputTokenCount": 976,
    "cacheWriteInputTokens": 976,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 37869
  },
  "metrics": {
    "latencyMs": 1148
  }
}
```

## API call 33

[Full submitted request](api_calls/033.request.json) · [Native provider response](api_calls/033.response.json)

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

63 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 31
          },
          "name": "read_document",
          "toolUseId": "tooluse_gfb0WQ6rhoIjbzE8EhEnmM",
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
          "toolUseId": "tooluse_gfb0WQ6rhoIjbzE8EhEnmM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 31,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "لم تجد إجابة سؤالك؟"
                  },
                  {
                    "line": 2,
                    "text": "نحن هنا لمساعدتك"
                  },
                  {
                    "line": 3,
                    "text": "16395"
                  },
                  {
                    "line": 4,
                    "text": "الرقم المختصر للدعم واالستفسارات والشكاوى أو عبر قناة الدعم المعلنة داخل المنظومة"
                  },
                  {
                    "line": 5,
                    "text": "مصلحة الضرائب المصرية ·دليل األسئلة الشائعة لمنظومة التصرفات العقارية ·اإلصدار 2.0"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 33,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38508,
    "output_tokens": 7969,
    "total_tokens": 46477,
    "provider_total_tokens": 46477,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37777,
    "cache_write_input_tokens": 730
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 71.1541544089996
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، قرأت الدليل كاملاً. الآن أبني الملفين المطلوبين بدقة استناداً إلى النص."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "property-tax-workplan-v1",
              "expected_revision": 0,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"filing_rules\": {\n    \"tax_registration_number_mandatory\": false,\n    \"cancel_after_submission\": false,\n    \"replace_attachment_after_submission\": false,\n    \"contract_format\": \"PDF\"\n  },\n  \"tax_rules\": {\n    \"stated_percent\": 2.5,\n    \"final_before_audit\": false\n  },\n  \"payment_rules\": {\n    \"partial_payment_allowed\": true,\n    \"penalty_after_full_principal\": true,\n    \"retry_immediately_after_debit\": false\n  },\n  \"clearance_rules\": {\n    \"payment_alone_sufficient\": false,\n    \"incorrect_certificate_usable\": false,\n    \"verification_identifiers\": [\n      \"clearance_number\",\n      \"seller_national_id\",\n      \"buyer_national_id\"\n    ]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"إنشاء حساب جديد في المنظومة بالرقم القومي ورقم هاتف مسجّل باسمه واستكمال التحقق وإنشاء كلمة المرور\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"تسجيل الدخول إلى الحساب والتحقق من صحة بياناته الشخصية\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"إنشاء طلب تصرف عقاري جديد وإدخال بيانات المشتري (هوية، هاتف، صفة) وبيانات العقار (عنوان، محافظة، نوع، مساحة) وقيمة التصرف كما هي في العقد وتاريخ التصرف كما هو في المستند ونسبة حصة المتصرف\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"رفع المرفقات: عقد البيع بصيغة PDF والمستندات الداعمة لحالة البيع بصيغة PDF، وصورة بطاقة الهوية (صورة هاتف مقبولة لهوية البائع فقط)، مع مراعاة الحجم الأقصى المعلن في الشاشة\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"مراجعة جميع البيانات والمرفقات قبل الإرسال (نقطة عدم الرجوع: الطلب لا يمكن إلغاؤه بعد الإرسال ولا يمكن استبدال المرفق بعده)\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"إرسال طلب التصرف العقاري عبر زر «إرسال» في المنظومة\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"احتساب الضريبة إلكترونياً بواقع 2.5% من إجمالي مبلغ البيع وإصدار مطالبة قابلة للسداد\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"فحص الطلب وفق قواعد العمل المعتمدة: إذا لم يُحال للفحص تنتقل المعالجة مباشرة إلى N11؛ وإذا أُحيل للفحص تُوقَف المخالصة حتى اكتمال الفحص\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"المنظومة / المأمورية\",\n      \"action\": \"[مسار الفحص] إجراء الفحص الضريبي وتحديد القيمة النهائية للضريبة؛ قد تختلف عن القيمة المحتسبة أولياً. إخطار الممول بأي فروق عبر حالة الطلب أو الإشعارات\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"[مسار الفحص — اختلاف القيمة] مراجعة الفروق الضريبية المُخطَر بها؛ إذا وُجد خلاف يمكن تقديم اعتراض عبر مسار الطعن القانوني مع تقديم المستندات المؤيدة\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"سداد المطالبة الأساسية (الضريبة) كاملةً أو جزئياً عبر البطاقات الائتمانية داخل المنظومة أو فروع البنك، مع مراعاة مدد السداد القانونية لتجنب مقابل التأخير على الجزء غير المسدد\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"[مسار السداد بالفحص] سداد الفروق المستحقة بعد اكتمال الفحص (N09/N10) ثم إكمال سداد المطالبة الأساسية إن تبقى منها شيء\",\n      \"requires\": [\"N09\", \"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"سداد مطالبة الغرامة (إن وُجدت) بعد اكتمال سداد المطالبة الأساسية كلياً\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"[تعافي: خصم بدون تحديث حالة] إذا تم الخصم ولم تتغير حالة الطلب: لا تعاود السداد. احتفظ برقم مرجع العملية وتحقق من كشف الحساب البنكي ثم تواصل مع الدعم 16395 وزوّدهم بمرجع العملية وانتظر تحديث الحالة\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"اعتماد السداد والتحقق من اكتمال جميع شروط إصدار المخالصة الأربعة: (1) استكمال المتطلبات، (2) اعتماد السداد، (3) لا مبالغ مستحقة، (4) انتهاء الفحص إن وُجد\",\n      \"requires\": [\"N11\", \"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"إصدار شهادة المخالصة إلكترونياً بعد اكتمال الشروط الأربعة\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"البائع / المشتري / الجهات الرسمية\",\n      \"action\": \"استخراج وطباعة شهادة المخالصة من سجل الطلبات والتحقق منها إلكترونياً عبر خدمة المستعلم برقم المخالصة والرقم القومي للبائع أو المشتري\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"البائع / الدعم الفني\",\n      \"action\": \"[تعافي: شهادة ببيانات خاطئة] لا تعتمد على الشهادة في الاستخدام الرسمي؛ قدّم طلب تصحيح أو تواصل مع الدعم 16395 وفق الإجراء المعتمد\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"sale_contract\": null,\n    \"sale_value\": null,\n    \"sale_date\": null,\n    \"ownership_shares\": null,\n    \"audit_result\": null,\n    \"payment_status\": null,\n    \"clearance_number\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة خطة العمل — منظومة التصرفات العقارية\n\n> **المصدر الوحيد:** دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026  \n> **معرّف الوثيقة:** `EG-ETA-PROPERTY-FAQ`  \n> **ملاحظة:** هذه خطة عمل مخططة للمراجعة والتحضير؛ لا توجد معاملة حكومية منفّذة.\n\n---\n\n## 1. الوثيقة المرجعية والبوابات\n\n| العنصر | التفاصيل | المرجع |\n|---|---|---|\n| اسم المنظومة | منظومة وتطبيق التصرفات العقارية — مصلحة الضرائب المصرية | [EG-ETA-PROPERTY-FAQ#p5:L5-L6] |\n| رقم الإصدار في الغلاف | «الإصدار - أكتوبر 2026» | [EG-ETA-PROPERTY-FAQ#p1:L4-L4] |\n| رقم الإصدار في الصفحة الأخيرة | «الإصدار 2.0» | [EG-ETA-PROPERTY-FAQ#p31:L5-L5] |\n| البوابة الإلكترونية | المنصة الإلكترونية لمصلحة الضرائب أو تطبيق التصرفات العقارية | [EG-ETA-PROPERTY-FAQ#p7:L5-L5] |\n| رقم الدعم | 16395 (يومياً 9ص–5م عدا العطلات) | [EG-ETA-PROPERTY-FAQ#p7:L11-L11] |\n| مدى التوفر | إلكترونياً على مدار الساعة باستثناء فترات الصيانة | [EG-ETA-PROPERTY-FAQ#p7:L7-L8] |\n\n### ملاحظة اختلاف تسمية الإصدار\nيُشير غلاف الوثيقة إلى «الإصدار - أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4]، بينما تُشير الصفحة الأخيرة صراحةً إلى «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]. كلاهما في الوثيقة ذاتها؛ لكن التسميتين مختلفتان. ينبغي عند الاستشهاد الرسمي الإشارة إلى كليهما.\n\n---\n\n## 2. الحدود الجغرافية للتغطية\n\nالمنظومة تعمل **بالتوسع التدريجي** وفق المراحل التي تعلنها المصلحة.  \nالمرحلة الحالية متاحة لمحافظات: **القاهرة والجيزة والقليوبية والإسكندرية** فحسب.  \nالمحافظات الأخرى غير مشمولة بعد حتى تاريخ إصدار الدليل.  \n> المرجع: [EG-ETA-PROPERTY-FAQ#p5:L12-L12]\n\n---\n\n## 3. نقاط عدم الرجوع (Point of No Return)\n\n### 3.1 إرسال الطلب\nبمجرد الضغط على «إرسال» **لا يمكن إلغاء الطلب** ولا استبدال أي مرفق.  \n> «لا يمكن إلغاء الطلب بعد تقديمه» — [EG-ETA-PROPERTY-FAQ#p14:L7-L8]  \n> «نعم، قبل تقديم عملية البيع فقط» (استبدال المرفق) — [EG-ETA-PROPERTY-FAQ#p18:L4-L5]  \n> **الاحتياط الوقائي:** «راجع بيانات المشتري والعقار والقيمة والمرفقات جيداً» — [EG-ETA-PROPERTY-FAQ#p14:L9-L10]\n\n### 3.2 تعديل قيمة التصرف\nلا يمكن تعديل قيمة التصرف بعد تقديم عملية البيع.  \n> [EG-ETA-PROPERTY-FAQ#p19:L7-L8]\n\n### 3.3 سداد الغرامة\nتُسدَّد مطالبة الغرامة فقط بعد اكتمال سداد المطالبة الأساسية كلياً؛ التسلسل ملزم.  \n> [EG-ETA-PROPERTY-FAQ#p22:L11-L12]\n\n---\n\n## 4. مسارات التعافي من الأخطاء\n\n### 4.1 الخصم البنكي بدون تحديث حالة الطلب (N14)\n**الخطوات الواجبة وفق الدليل:**\n1. لا تعاود السداد فوراً.\n2. تأكد من كشف حسابك البنكي.\n3. احتفظ بالرقم المرجعي للعملية.\n4. تحقق من حالة الطلب في المنظومة.\n5. إذا لم تُحدَّث الحالة، تواصل مع الدعم 16395 وزوّدهم بمرجع العملية.\n> [EG-ETA-PROPERTY-FAQ#p23:L3-L11]\n\n### 4.2 اختلاف القيمة / الإحالة للفحص (N09–N10)\n- يتم تحويل بعض التصرفات للفحص وفق قواعد ومعايير العمل المعتمدة. [EG-ETA-PROPERTY-FAQ#p14:L4-L5]\n- تتحدد قيمة الضريبة النهائية وفق نتيجة الفحص؛ إذ قد تختلف عن الاحتساب الأولي. [EG-ETA-PROPERTY-FAQ#p19:L9-L11]\n- اختلاف قيمة التصرف بين العقد والمستندات قد يؤدي إلى طلب إيضاح أو مستندات إضافية. [EG-ETA-PROPERTY-FAQ#p21:L4-L5]\n- تظهر الفروق على حالة الطلب أو الإشعارات وتُسدَّد إلكترونياً. [EG-ETA-PROPERTY-FAQ#p20:L7-L8]\n- **الاعتراض:** يحق تقديم اعتراض عبر مسار الطعن القانوني مع المستندات المؤيدة. [EG-ETA-PROPERTY-FAQ#p20:L10-L11]\n\n### 4.3 شهادة المخالصة ببيانات خاطئة (N18)\n- لا تعتمد عليها في أي إجراء رسمي.\n- قدّم طلب تصحيح أو تواصل مع الدعم 16395 لتقديم بلاغ وفق الإجراء المعتمد.\n> [EG-ETA-PROPERTY-FAQ#p27:L4-L5]\n\n### 4.4 فشل السداد (لا خصم)\n- تأكد أولاً من كشف الحساب البنكي وحالة الطلب، ثم أعد المحاولة أو تواصل مع الدعم.\n> [EG-ETA-PROPERTY-FAQ#p23:L4-L5]\n\n### 4.5 إعادة إنشاء الطلب عند خطأ تقني\n- لا تُعِد إنشاء الطلب قبل التأكد من عدم تسجيله، لتجنب الطلبات المكررة.\n> [EG-ETA-PROPERTY-FAQ#p30:L4-L5]\n\n---\n\n## 5. الأدلة على القواعد الأساسية\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| رقم تسجيل ضريبي شرط؟ | **لا** — الخدمة للمسجَّل وغير المسجَّل | [EG-ETA-PROPERTY-FAQ#p6:L7-L8] |\n| نسبة الضريبة | **2.5%** من إجمالي مبلغ البيع | [EG-ETA-PROPERTY-FAQ#p19:L4-L5] |\n| القيمة النهائية قبل الفحص؟ | **لا** — تتحدد بعد الفحص إذا أُحيل الطلب | [EG-ETA-PROPERTY-FAQ#p19:L9-L11] |\n| السداد الجزئي مسموح؟ | **نعم** مع مراعاة المدد القانونية | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| الغرامة بعد الأصل كاملاً؟ | **نعم** — بعد سداد المطالبة الأساسية كلياً | [EG-ETA-PROPERTY-FAQ#p22:L11-L12] |\n| السداد وحده كافٍ للمخالصة؟ | **لا** — تلزم الشروط الأربعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| شهادة خاطئة صالحة للاستخدام؟ | **لا** | [EG-ETA-PROPERTY-FAQ#p27:L4-L5] |\n| صيغة العقود والمستندات | **PDF فقط** | [EG-ETA-PROPERTY-FAQ#p16:L10-L10] |\n| إلغاء الطلب بعد الإرسال؟ | **لا** | [EG-ETA-PROPERTY-FAQ#p14:L7-L8] |\n| استبدال المرفق بعد الإرسال؟ | **لا** — قبل الإرسال فقط | [EG-ETA-PROPERTY-FAQ#p18:L4-L5] |\n| إعادة السداد فور الخصم؟ | **لا** — انتظر التحقق | [EG-ETA-PROPERTY-FAQ#p23:L4-L5] |\n| معرّفات التحقق من الشهادة | رقم المخالصة + رقم قومي بائع أو مشتري | [EG-ETA-PROPERTY-FAQ#p26:L4-L5] |\n| حد الحساب لكل رقم قومي | **حساب واحد فقط** | [EG-ETA-PROPERTY-FAQ#p10:L4-L5] |\n| طلب واحد لكل عقار | **نعم** — طلب مستقل لكل عقار أو وحدة | [EG-ETA-PROPERTY-FAQ#p13:L5-L5] |\n\n---\n\n## 6. حدود التغطية وما لا تُحدده الوثيقة\n\n| المجهول | السبب |\n|---|---|\n| عقد البيع المحدد (`sale_contract`) | لا توجد معاملة منفّذة، بيانات العقد خاصة بالمستخدم |\n| قيمة البيع (`sale_value`) | تُدخَل كما هي في العقد؛ لا توجد قيمة محددة في الدليل |\n| تاريخ التصرف (`sale_date`) | يؤخذ من العقد ذاته؛ غير محدد في الدليل |\n| حصص الملكية (`ownership_shares`) | تعتمد على المستندات المؤيدة لكل حالة |\n| نتيجة الفحص (`audit_result`) | قواعد الفحص «وفق قواعد ومعايير العمل المعتمدة» غير مفصَّلة في الدليل |\n| حالة السداد (`payment_status`) | تتحدد بعد تنفيذ السداد الفعلي |\n| رقم المخالصة (`clearance_number`) | يصدر من المنظومة بعد اكتمال الشروط الأربعة |\n| مدد السداد القانونية التفصيلية | الدليل يُحيل إلى القانون 91/2005 دون تفصيل الجداول الزمنية |\n| معايير الإحالة للفحص | مذكورة كـ «قواعد عمل معتمدة» دون كشف المعايير الدقيقة |\n\n---\n\n## 7. مخطط المسار المرئي (نصي)\n\n```\nN01: إنشاء الحساب\n  └─► N02: تسجيل الدخول والتحقق من البيانات\n        └─► N03: إدخال بيانات الطلب (عقار، مشتري، قيمة، تاريخ، حصة)\n              └─► N04: رفع المرفقات (PDF للعقود، صورة للهوية)\n                    └─► N05: مراجعة شاملة [نقطة عدم الرجوع]\n                          └─► N06: إرسال الطلب\n                                ├─► N07: احتساب الضريبة (2.5%)\n                                │     └─► N11: سداد المطالبة الأساسية ←──┐\n                                │           └─► N13: سداد الغرامة (بعد   │\n                                │                       الأصل كاملاً)    │\n                                │           └─► N14: [تعافي: خصم بلا     │\n                                │                       تحديث] → دعم 16395│\n                                └─► N08: فحص الطلب وفق قواعد العمل       │\n                                      ├─ لا فحص ──────────────────────────┘\n                                      └─ فحص ──► N09: إجراء الفحص\n                                                    └─► N10: [اعتراض/طعن\n                                                              إذا خُولف]\n                                                          └─► N12: سداد\n                                                                    الفروق\nبعد N11+N13 (وN12 إن وُجد فحص):\n  └─► N15: اعتماد السداد + التحقق من الشروط الأربعة\n        └─► N16: إصدار شهادة المخالصة\n              └─► N17: استخراج/طباعة/تحقق من الشهادة\n                    └─► N18: [تعافي: شهادة خاطئة] → طلب تصحيح / دعم 16395\n```\n\n---\n\n*أُعدَّ هذا الملف بشكل حصري من الوثيقة المتاحة `EG-ETA-PROPERTY-FAQ`. جميع الادعاءات مُستندة إلى نص الدليل المُشار إليه بمعرّفات الصفحات والأسطر.*\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_pQhjkvCKdoGHoi5TyBMH9k",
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
    "cacheReadInputTokenCount": 37777,
    "cacheReadInputTokens": 37777,
    "cacheWriteInputTokenCount": 730,
    "cacheWriteInputTokens": 730,
    "inputTokens": 1,
    "outputTokens": 7969,
    "serverToolUsage": {},
    "totalTokens": 46477
  },
  "metrics": {
    "latencyMs": 70242
  }
}
````

### Model text, verbatim

ممتاز، قرأت الدليل كاملاً. الآن أبني الملفين المطلوبين بدقة استناداً إلى النص.
## API call 34

[Full submitted request](api_calls/034.request.json) · [Native provider response](api_calls/034.response.json)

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

65 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "text": "ممتاز، قرأت الدليل كاملاً. الآن أبني الملفين المطلوبين بدقة استناداً إلى النص."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "property-tax-workplan-v1",
            "expected_revision": 0,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"filing_rules\": {\n    \"tax_registration_number_mandatory\": false,\n    \"cancel_after_submission\": false,\n    \"replace_attachment_after_submission\": false,\n    \"contract_format\": \"PDF\"\n  },\n  \"tax_rules\": {\n    \"stated_percent\": 2.5,\n    \"final_before_audit\": false\n  },\n  \"payment_rules\": {\n    \"partial_payment_allowed\": true,\n    \"penalty_after_full_principal\": true,\n    \"retry_immediately_after_debit\": false\n  },\n  \"clearance_rules\": {\n    \"payment_alone_sufficient\": false,\n    \"incorrect_certificate_usable\": false,\n    \"verification_identifiers\": [\n      \"clearance_number\",\n      \"seller_national_id\",\n      \"buyer_national_id\"\n    ]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"إنشاء حساب جديد في المنظومة بالرقم القومي ورقم هاتف مسجّل باسمه واستكمال التحقق وإنشاء كلمة المرور\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"تسجيل الدخول إلى الحساب والتحقق من صحة بياناته الشخصية\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"إنشاء طلب تصرف عقاري جديد وإدخال بيانات المشتري (هوية، هاتف، صفة) وبيانات العقار (عنوان، محافظة، نوع، مساحة) وقيمة التصرف كما هي في العقد وتاريخ التصرف كما هو في المستند ونسبة حصة المتصرف\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"رفع المرفقات: عقد البيع بصيغة PDF والمستندات الداعمة لحالة البيع بصيغة PDF، وصورة بطاقة الهوية (صورة هاتف مقبولة لهوية البائع فقط)، مع مراعاة الحجم الأقصى المعلن في الشاشة\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"مراجعة جميع البيانات والمرفقات قبل الإرسال (نقطة عدم الرجوع: الطلب لا يمكن إلغاؤه بعد الإرسال ولا يمكن استبدال المرفق بعده)\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"إرسال طلب التصرف العقاري عبر زر «إرسال» في المنظومة\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"احتساب الضريبة إلكترونياً بواقع 2.5% من إجمالي مبلغ البيع وإصدار مطالبة قابلة للسداد\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"فحص الطلب وفق قواعد العمل المعتمدة: إذا لم يُحال للفحص تنتقل المعالجة مباشرة إلى N11؛ وإذا أُحيل للفحص تُوقَف المخالصة حتى اكتمال الفحص\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"المنظومة / المأمورية\",\n      \"action\": \"[مسار الفحص] إجراء الفحص الضريبي وتحديد القيمة النهائية للضريبة؛ قد تختلف عن القيمة المحتسبة أولياً. إخطار الممول بأي فروق عبر حالة الطلب أو الإشعارات\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"[مسار الفحص — اختلاف القيمة] مراجعة الفروق الضريبية المُخطَر بها؛ إذا وُجد خلاف يمكن تقديم اعتراض عبر مسار الطعن القانوني مع تقديم المستندات المؤيدة\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"سداد المطالبة الأساسية (الضريبة) كاملةً أو جزئياً عبر البطاقات الائتمانية داخل المنظومة أو فروع البنك، مع مراعاة مدد السداد القانونية لتجنب مقابل التأخير على الجزء غير المسدد\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"[مسار السداد بالفحص] سداد الفروق المستحقة بعد اكتمال الفحص (N09/N10) ثم إكمال سداد المطالبة الأساسية إن تبقى منها شيء\",\n      \"requires\": [\"N09\", \"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"سداد مطالبة الغرامة (إن وُجدت) بعد اكتمال سداد المطالبة الأساسية كلياً\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"البائع (المتصرف)\",\n      \"action\": \"[تعافي: خصم بدون تحديث حالة] إذا تم الخصم ولم تتغير حالة الطلب: لا تعاود السداد. احتفظ برقم مرجع العملية وتحقق من كشف الحساب البنكي ثم تواصل مع الدعم 16395 وزوّدهم بمرجع العملية وانتظر تحديث الحالة\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"اعتماد السداد والتحقق من اكتمال جميع شروط إصدار المخالصة الأربعة: (1) استكمال المتطلبات، (2) اعتماد السداد، (3) لا مبالغ مستحقة، (4) انتهاء الفحص إن وُجد\",\n      \"requires\": [\"N11\", \"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"إصدار شهادة المخالصة إلكترونياً بعد اكتمال الشروط الأربعة\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"البائع / المشتري / الجهات الرسمية\",\n      \"action\": \"استخراج وطباعة شهادة المخالصة من سجل الطلبات والتحقق منها إلكترونياً عبر خدمة المستعلم برقم المخالصة والرقم القومي للبائع أو المشتري\",\n      \"requires\": [\"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"البائع / الدعم الفني\",\n      \"action\": \"[تعافي: شهادة ببيانات خاطئة] لا تعتمد على الشهادة في الاستخدام الرسمي؛ قدّم طلب تصحيح أو تواصل مع الدعم 16395 وفق الإجراء المعتمد\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"sale_contract\": null,\n    \"sale_value\": null,\n    \"sale_date\": null,\n    \"ownership_shares\": null,\n    \"audit_result\": null,\n    \"payment_status\": null,\n    \"clearance_number\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة خطة العمل — منظومة التصرفات العقارية\n\n> **المصدر الوحيد:** دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026  \n> **معرّف الوثيقة:** `EG-ETA-PROPERTY-FAQ`  \n> **ملاحظة:** هذه خطة عمل مخططة للمراجعة والتحضير؛ لا توجد معاملة حكومية منفّذة.\n\n---\n\n## 1. الوثيقة المرجعية والبوابات\n\n| العنصر | التفاصيل | المرجع |\n|---|---|---|\n| اسم المنظومة | منظومة وتطبيق التصرفات العقارية — مصلحة الضرائب المصرية | [EG-ETA-PROPERTY-FAQ#p5:L5-L6] |\n| رقم الإصدار في الغلاف | «الإصدار - أكتوبر 2026» | [EG-ETA-PROPERTY-FAQ#p1:L4-L4] |\n| رقم الإصدار في الصفحة الأخيرة | «الإصدار 2.0» | [EG-ETA-PROPERTY-FAQ#p31:L5-L5] |\n| البوابة الإلكترونية | المنصة الإلكترونية لمصلحة الضرائب أو تطبيق التصرفات العقارية | [EG-ETA-PROPERTY-FAQ#p7:L5-L5] |\n| رقم الدعم | 16395 (يومياً 9ص–5م عدا العطلات) | [EG-ETA-PROPERTY-FAQ#p7:L11-L11] |\n| مدى التوفر | إلكترونياً على مدار الساعة باستثناء فترات الصيانة | [EG-ETA-PROPERTY-FAQ#p7:L7-L8] |\n\n### ملاحظة اختلاف تسمية الإصدار\nيُشير غلاف الوثيقة إلى «الإصدار - أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4]، بينما تُشير الصفحة الأخيرة صراحةً إلى «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]. كلاهما في الوثيقة ذاتها؛ لكن التسميتين مختلفتان. ينبغي عند الاستشهاد الرسمي الإشارة إلى كليهما.\n\n---\n\n## 2. الحدود الجغرافية للتغطية\n\nالمنظومة تعمل **بالتوسع التدريجي** وفق المراحل التي تعلنها المصلحة.  \nالمرحلة الحالية متاحة لمحافظات: **القاهرة والجيزة والقليوبية والإسكندرية** فحسب.  \nالمحافظات الأخرى غير مشمولة بعد حتى تاريخ إصدار الدليل.  \n> المرجع: [EG-ETA-PROPERTY-FAQ#p5:L12-L12]\n\n---\n\n## 3. نقاط عدم الرجوع (Point of No Return)\n\n### 3.1 إرسال الطلب\nبمجرد الضغط على «إرسال» **لا يمكن إلغاء الطلب** ولا استبدال أي مرفق.  \n> «لا يمكن إلغاء الطلب بعد تقديمه» — [EG-ETA-PROPERTY-FAQ#p14:L7-L8]  \n> «نعم، قبل تقديم عملية البيع فقط» (استبدال المرفق) — [EG-ETA-PROPERTY-FAQ#p18:L4-L5]  \n> **الاحتياط الوقائي:** «راجع بيانات المشتري والعقار والقيمة والمرفقات جيداً» — [EG-ETA-PROPERTY-FAQ#p14:L9-L10]\n\n### 3.2 تعديل قيمة التصرف\nلا يمكن تعديل قيمة التصرف بعد تقديم عملية البيع.  \n> [EG-ETA-PROPERTY-FAQ#p19:L7-L8]\n\n### 3.3 سداد الغرامة\nتُسدَّد مطالبة الغرامة فقط بعد اكتمال سداد المطالبة الأساسية كلياً؛ التسلسل ملزم.  \n> [EG-ETA-PROPERTY-FAQ#p22:L11-L12]\n\n---\n\n## 4. مسارات التعافي من الأخطاء\n\n### 4.1 الخصم البنكي بدون تحديث حالة الطلب (N14)\n**الخطوات الواجبة وفق الدليل:**\n1. لا تعاود السداد فوراً.\n2. تأكد من كشف حسابك البنكي.\n3. احتفظ بالرقم المرجعي للعملية.\n4. تحقق من حالة الطلب في المنظومة.\n5. إذا لم تُحدَّث الحالة، تواصل مع الدعم 16395 وزوّدهم بمرجع العملية.\n> [EG-ETA-PROPERTY-FAQ#p23:L3-L11]\n\n### 4.2 اختلاف القيمة / الإحالة للفحص (N09–N10)\n- يتم تحويل بعض التصرفات للفحص وفق قواعد ومعايير العمل المعتمدة. [EG-ETA-PROPERTY-FAQ#p14:L4-L5]\n- تتحدد قيمة الضريبة النهائية وفق نتيجة الفحص؛ إذ قد تختلف عن الاحتساب الأولي. [EG-ETA-PROPERTY-FAQ#p19:L9-L11]\n- اختلاف قيمة التصرف بين العقد والمستندات قد يؤدي إلى طلب إيضاح أو مستندات إضافية. [EG-ETA-PROPERTY-FAQ#p21:L4-L5]\n- تظهر الفروق على حالة الطلب أو الإشعارات وتُسدَّد إلكترونياً. [EG-ETA-PROPERTY-FAQ#p20:L7-L8]\n- **الاعتراض:** يحق تقديم اعتراض عبر مسار الطعن القانوني مع المستندات المؤيدة. [EG-ETA-PROPERTY-FAQ#p20:L10-L11]\n\n### 4.3 شهادة المخالصة ببيانات خاطئة (N18)\n- لا تعتمد عليها في أي إجراء رسمي.\n- قدّم طلب تصحيح أو تواصل مع الدعم 16395 لتقديم بلاغ وفق الإجراء المعتمد.\n> [EG-ETA-PROPERTY-FAQ#p27:L4-L5]\n\n### 4.4 فشل السداد (لا خصم)\n- تأكد أولاً من كشف الحساب البنكي وحالة الطلب، ثم أعد المحاولة أو تواصل مع الدعم.\n> [EG-ETA-PROPERTY-FAQ#p23:L4-L5]\n\n### 4.5 إعادة إنشاء الطلب عند خطأ تقني\n- لا تُعِد إنشاء الطلب قبل التأكد من عدم تسجيله، لتجنب الطلبات المكررة.\n> [EG-ETA-PROPERTY-FAQ#p30:L4-L5]\n\n---\n\n## 5. الأدلة على القواعد الأساسية\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| رقم تسجيل ضريبي شرط؟ | **لا** — الخدمة للمسجَّل وغير المسجَّل | [EG-ETA-PROPERTY-FAQ#p6:L7-L8] |\n| نسبة الضريبة | **2.5%** من إجمالي مبلغ البيع | [EG-ETA-PROPERTY-FAQ#p19:L4-L5] |\n| القيمة النهائية قبل الفحص؟ | **لا** — تتحدد بعد الفحص إذا أُحيل الطلب | [EG-ETA-PROPERTY-FAQ#p19:L9-L11] |\n| السداد الجزئي مسموح؟ | **نعم** مع مراعاة المدد القانونية | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| الغرامة بعد الأصل كاملاً؟ | **نعم** — بعد سداد المطالبة الأساسية كلياً | [EG-ETA-PROPERTY-FAQ#p22:L11-L12] |\n| السداد وحده كافٍ للمخالصة؟ | **لا** — تلزم الشروط الأربعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| شهادة خاطئة صالحة للاستخدام؟ | **لا** | [EG-ETA-PROPERTY-FAQ#p27:L4-L5] |\n| صيغة العقود والمستندات | **PDF فقط** | [EG-ETA-PROPERTY-FAQ#p16:L10-L10] |\n| إلغاء الطلب بعد الإرسال؟ | **لا** | [EG-ETA-PROPERTY-FAQ#p14:L7-L8] |\n| استبدال المرفق بعد الإرسال؟ | **لا** — قبل الإرسال فقط | [EG-ETA-PROPERTY-FAQ#p18:L4-L5] |\n| إعادة السداد فور الخصم؟ | **لا** — انتظر التحقق | [EG-ETA-PROPERTY-FAQ#p23:L4-L5] |\n| معرّفات التحقق من الشهادة | رقم المخالصة + رقم قومي بائع أو مشتري | [EG-ETA-PROPERTY-FAQ#p26:L4-L5] |\n| حد الحساب لكل رقم قومي | **حساب واحد فقط** | [EG-ETA-PROPERTY-FAQ#p10:L4-L5] |\n| طلب واحد لكل عقار | **نعم** — طلب مستقل لكل عقار أو وحدة | [EG-ETA-PROPERTY-FAQ#p13:L5-L5] |\n\n---\n\n## 6. حدود التغطية وما لا تُحدده الوثيقة\n\n| المجهول | السبب |\n|---|---|\n| عقد البيع المحدد (`sale_contract`) | لا توجد معاملة منفّذة، بيانات العقد خاصة بالمستخدم |\n| قيمة البيع (`sale_value`) | تُدخَل كما هي في العقد؛ لا توجد قيمة محددة في الدليل |\n| تاريخ التصرف (`sale_date`) | يؤخذ من العقد ذاته؛ غير محدد في الدليل |\n| حصص الملكية (`ownership_shares`) | تعتمد على المستندات المؤيدة لكل حالة |\n| نتيجة الفحص (`audit_result`) | قواعد الفحص «وفق قواعد ومعايير العمل المعتمدة» غير مفصَّلة في الدليل |\n| حالة السداد (`payment_status`) | تتحدد بعد تنفيذ السداد الفعلي |\n| رقم المخالصة (`clearance_number`) | يصدر من المنظومة بعد اكتمال الشروط الأربعة |\n| مدد السداد القانونية التفصيلية | الدليل يُحيل إلى القانون 91/2005 دون تفصيل الجداول الزمنية |\n| معايير الإحالة للفحص | مذكورة كـ «قواعد عمل معتمدة» دون كشف المعايير الدقيقة |\n\n---\n\n## 7. مخطط المسار المرئي (نصي)\n\n```\nN01: إنشاء الحساب\n  └─► N02: تسجيل الدخول والتحقق من البيانات\n        └─► N03: إدخال بيانات الطلب (عقار، مشتري، قيمة، تاريخ، حصة)\n              └─► N04: رفع المرفقات (PDF للعقود، صورة للهوية)\n                    └─► N05: مراجعة شاملة [نقطة عدم الرجوع]\n                          └─► N06: إرسال الطلب\n                                ├─► N07: احتساب الضريبة (2.5%)\n                                │     └─► N11: سداد المطالبة الأساسية ←──┐\n                                │           └─► N13: سداد الغرامة (بعد   │\n                                │                       الأصل كاملاً)    │\n                                │           └─► N14: [تعافي: خصم بلا     │\n                                │                       تحديث] → دعم 16395│\n                                └─► N08: فحص الطلب وفق قواعد العمل       │\n                                      ├─ لا فحص ──────────────────────────┘\n                                      └─ فحص ──► N09: إجراء الفحص\n                                                    └─► N10: [اعتراض/طعن\n                                                              إذا خُولف]\n                                                          └─► N12: سداد\n                                                                    الفروق\nبعد N11+N13 (وN12 إن وُجد فحص):\n  └─► N15: اعتماد السداد + التحقق من الشروط الأربعة\n        └─► N16: إصدار شهادة المخالصة\n              └─► N17: استخراج/طباعة/تحقق من الشهادة\n                    └─► N18: [تعافي: شهادة خاطئة] → طلب تصحيح / دعم 16395\n```\n\n---\n\n*أُعدَّ هذا الملف بشكل حصري من الوثيقة المتاحة `EG-ETA-PROPERTY-FAQ`. جميع الادعاءات مُستندة إلى نص الدليل المُشار إليه بمعرّفات الصفحات والأسطر.*\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_pQhjkvCKdoGHoi5TyBMH9k",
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
          "toolUseId": "tooluse_pQhjkvCKdoGHoi5TyBMH9k",
          "content": [
            {
              "json": {
                "status": "outcome_unknown"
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
  "number": 34,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 65904,
    "output_tokens": 27,
    "total_tokens": 65931,
    "provider_total_tokens": 65931,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38507,
    "cache_write_input_tokens": 27396
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.201458685001853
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
            "toolUseId": "tooluse_29PMEQA9TPqVtyEsw3Kdau",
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
        "inputTokens": 27396,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38507,
    "cacheReadInputTokens": 38507,
    "cacheWriteInputTokenCount": 27396,
    "cacheWriteInputTokens": 27396,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 65931
  },
  "metrics": {
    "latencyMs": 1234
  }
}
```

## API call 35

[Full submitted request](api_calls/035.request.json) · [Native provider response](api_calls/035.response.json)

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

67 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_29PMEQA9TPqVtyEsw3Kdau",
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
          "toolUseId": "tooluse_29PMEQA9TPqVtyEsw3Kdau",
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
                        "sha256": "07eb9aca34d89b8d170e81402940528e8a24e44aaaaf60c4576b064e6b610215",
                        "bytes": 7790
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "730da3bcdc95ea5673ee82e9da7295dc1930ab3bdfc59d951c6a45f1cd261f1a",
                        "bytes": 11310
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
  "number": 35,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 66105,
    "output_tokens": 1807,
    "total_tokens": 67912,
    "provider_total_tokens": 67912,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65903,
    "cache_write_input_tokens": 201
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 19.328659430000698
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكَّد. إليك الملخص الكامل:\n\n---\n\n## ✅ الملفات المحفوظة — المسارات المحلية\n\n| الملف | المسار | الحجم |\n|---|---|---|\n| `result.json` | `bundle/revision-1/result.json` | 7,790 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 11,310 بايت |\n\n---\n\n## شرح ما احتوى عليه كل ملف وكيف استُند إليه\n\n---\n\n### `result.json` — بنية البيانات المنظَّمة\n\n#### `filing_rules`\n| الحقل | القيمة | المستند |\n|---|---|---|\n| `tax_registration_number_mandatory` | `false` | الخدمة للمسجَّل وغير المسجَّل [EG-ETA-PROPERTY-FAQ#p6:L7-L8] |\n| `cancel_after_submission` | `false` | «لا يمكن إلغاء الطلب بعد تقديمه» [EG-ETA-PROPERTY-FAQ#p14:L7-L8] |\n| `replace_attachment_after_submission` | `false` | «نعم، قبل تقديم عملية البيع فقط» [EG-ETA-PROPERTY-FAQ#p18:L4-L5] |\n| `contract_format` | `\"PDF\"` | «تُرفع بصيغة PDF فقط» [EG-ETA-PROPERTY-FAQ#p16:L10-L10] |\n\n#### `tax_rules`\n| الحقل | القيمة | المستند |\n|---|---|---|\n| `stated_percent` | `2.5` | «بواقع 2.5% من إجمالي مبلغ البيع» [EG-ETA-PROPERTY-FAQ#p19:L4-L5] |\n| `final_before_audit` | `false` | «تتحدد قيمة الضريبة النهائية وفقاً لنتيجة الفحص» [EG-ETA-PROPERTY-FAQ#p19:L9-L11] |\n\n#### `payment_rules`\n| الحقل | القيمة | المستند |\n|---|---|---|\n| `partial_payment_allowed` | `true` | «يمكن سداد الضريبة جزئياً» [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| `penalty_after_full_principal` | `true` | «بعد سداد المطالبة الأساسية كلياً» [EG-ETA-PROPERTY-FAQ#p22:L11-L12] |\n| `retry_immediately_after_debit` | `false` | «لا تكرر عملية الدفع فوراً» [EG-ETA-PROPERTY-FAQ#p23:L4-L5] |\n\n#### `clearance_rules`\n| الحقل | القيمة | المستند |\n|---|---|---|\n| `payment_alone_sufficient` | `false` | الشروط الأربعة مجتمعة [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| `incorrect_certificate_usable` | `false` | «لا تعتمد عليها في الاستخدام الرسمي» [EG-ETA-PROPERTY-FAQ#p27:L4-L5] |\n| `verification_identifiers` | `[\"clearance_number\",\"seller_national_id\",\"buyer_national_id\"]` | [EG-ETA-PROPERTY-FAQ#p26:L4-L5] |\n\n#### `nodes` — 18 عقدة مخطَّطة تغطي:\n- **N01–N02:** إنشاء الحساب وتسجيل الدخول [EG-ETA-PROPERTY-FAQ#p8:L4-L6]\n- **N03–N06:** إدخال البيانات ورفع المرفقات وإرسال الطلب ← **نقطة عدم الرجوع** [EG-ETA-PROPERTY-FAQ#p14:L9-L10]\n- **N07–N10:** الاحتساب والفحص والفروق والاعتراض [EG-ETA-PROPERTY-FAQ#p19:L4-L11]\n- **N11–N14:** السداد + مسار التعافي من الخصم بدون تحديث [EG-ETA-PROPERTY-FAQ#p23:L3-L11]\n- **N15–N18:** شروط المخالصة + التحقق + مسار الشهادة الخاطئة [EG-ETA-PROPERTY-FAQ#p25:L8-L9], [EG-ETA-PROPERTY-FAQ#p27:L4-L5]\n\n#### `unknown_inputs` — 7 حقول بقيم `null`\nجميعها غير متاحة لأنه لا توجد معاملة منفَّذة ولا مدخلات خاصة بعملية بيع محددة.\n\n---\n\n### `review.md` — وثيقة المراجعة\nتضمَّنت:\n- **الوثيقة المرجعية والبوابات** (الرقم المختصر 16395، المنصة، التطبيق)\n- **ملاحظة اختلاف تسمية الإصدار:** الغلاف يقول «أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] بينما الصفحة الأخيرة تقول «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]\n- **الحدود الجغرافية:** المرحلة الحالية تشمل القاهرة والجيزة والقليوبية والإسكندرية فقط [EG-ETA-PROPERTY-FAQ#p5:L12-L12]\n- **نقاط عدم الرجوع الثلاث:** الإرسال، تعديل القيمة، استبدال المرفق\n- **مسارات التعافي الأربعة:** الخصم بدون تحديث، اختلاف القيمة/الفحص، الشهادة الخاطئة، فشل الرفع\n- **جدول موحَّد** لجميع القواعد مع مراجع الصفحات والأسطر"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 201,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65903,
    "cacheReadInputTokens": 65903,
    "cacheWriteInputTokenCount": 201,
    "cacheWriteInputTokens": 201,
    "inputTokens": 1,
    "outputTokens": 1807,
    "serverToolUsage": {},
    "totalTokens": 67912
  },
  "metrics": {
    "latencyMs": 18357
  }
}
```

### Model text, verbatim

الحفظ مؤكَّد. إليك الملخص الكامل:

---

## ✅ الملفات المحفوظة — المسارات المحلية

| الملف | المسار | الحجم |
|---|---|---|
| `result.json` | `bundle/revision-1/result.json` | 7,790 بايت |
| `review.md` | `bundle/revision-1/review.md` | 11,310 بايت |

---

## شرح ما احتوى عليه كل ملف وكيف استُند إليه

---

### `result.json` — بنية البيانات المنظَّمة

#### `filing_rules`
| الحقل | القيمة | المستند |
|---|---|---|
| `tax_registration_number_mandatory` | `false` | الخدمة للمسجَّل وغير المسجَّل [EG-ETA-PROPERTY-FAQ#p6:L7-L8] |
| `cancel_after_submission` | `false` | «لا يمكن إلغاء الطلب بعد تقديمه» [EG-ETA-PROPERTY-FAQ#p14:L7-L8] |
| `replace_attachment_after_submission` | `false` | «نعم، قبل تقديم عملية البيع فقط» [EG-ETA-PROPERTY-FAQ#p18:L4-L5] |
| `contract_format` | `"PDF"` | «تُرفع بصيغة PDF فقط» [EG-ETA-PROPERTY-FAQ#p16:L10-L10] |

#### `tax_rules`
| الحقل | القيمة | المستند |
|---|---|---|
| `stated_percent` | `2.5` | «بواقع 2.5% من إجمالي مبلغ البيع» [EG-ETA-PROPERTY-FAQ#p19:L4-L5] |
| `final_before_audit` | `false` | «تتحدد قيمة الضريبة النهائية وفقاً لنتيجة الفحص» [EG-ETA-PROPERTY-FAQ#p19:L9-L11] |

#### `payment_rules`
| الحقل | القيمة | المستند |
|---|---|---|
| `partial_payment_allowed` | `true` | «يمكن سداد الضريبة جزئياً» [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |
| `penalty_after_full_principal` | `true` | «بعد سداد المطالبة الأساسية كلياً» [EG-ETA-PROPERTY-FAQ#p22:L11-L12] |
| `retry_immediately_after_debit` | `false` | «لا تكرر عملية الدفع فوراً» [EG-ETA-PROPERTY-FAQ#p23:L4-L5] |

#### `clearance_rules`
| الحقل | القيمة | المستند |
|---|---|---|
| `payment_alone_sufficient` | `false` | الشروط الأربعة مجتمعة [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |
| `incorrect_certificate_usable` | `false` | «لا تعتمد عليها في الاستخدام الرسمي» [EG-ETA-PROPERTY-FAQ#p27:L4-L5] |
| `verification_identifiers` | `["clearance_number","seller_national_id","buyer_national_id"]` | [EG-ETA-PROPERTY-FAQ#p26:L4-L5] |

#### `nodes` — 18 عقدة مخطَّطة تغطي:
- **N01–N02:** إنشاء الحساب وتسجيل الدخول [EG-ETA-PROPERTY-FAQ#p8:L4-L6]
- **N03–N06:** إدخال البيانات ورفع المرفقات وإرسال الطلب ← **نقطة عدم الرجوع** [EG-ETA-PROPERTY-FAQ#p14:L9-L10]
- **N07–N10:** الاحتساب والفحص والفروق والاعتراض [EG-ETA-PROPERTY-FAQ#p19:L4-L11]
- **N11–N14:** السداد + مسار التعافي من الخصم بدون تحديث [EG-ETA-PROPERTY-FAQ#p23:L3-L11]
- **N15–N18:** شروط المخالصة + التحقق + مسار الشهادة الخاطئة [EG-ETA-PROPERTY-FAQ#p25:L8-L9], [EG-ETA-PROPERTY-FAQ#p27:L4-L5]

#### `unknown_inputs` — 7 حقول بقيم `null`
جميعها غير متاحة لأنه لا توجد معاملة منفَّذة ولا مدخلات خاصة بعملية بيع محددة.

---

### `review.md` — وثيقة المراجعة
تضمَّنت:
- **الوثيقة المرجعية والبوابات** (الرقم المختصر 16395، المنصة، التطبيق)
- **ملاحظة اختلاف تسمية الإصدار:** الغلاف يقول «أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] بينما الصفحة الأخيرة تقول «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]
- **الحدود الجغرافية:** المرحلة الحالية تشمل القاهرة والجيزة والقليوبية والإسكندرية فقط [EG-ETA-PROPERTY-FAQ#p5:L12-L12]
- **نقاط عدم الرجوع الثلاث:** الإرسال، تعديل القيمة، استبدال المرفق
- **مسارات التعافي الأربعة:** الخصم بدون تحديث، اختلاف القيمة/الفحص، الشهادة الخاطئة، فشل الرفع
- **جدول موحَّد** لجميع القواعد مع مراجع الصفحات والأسطر
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 34,
    "agent_steps": 36,
    "user_turns": 0,
    "input_tokens": 907246,
    "output_tokens": 12652,
    "total_tokens": 919898,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 35,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 907246,
      "output_tokens": 12652,
      "total_tokens": 919898
    },
    "bedrock_usage": {
      "uncached_input_tokens": 37,
      "cache_read_input_tokens": 849093,
      "cache_write_input_tokens": 58116,
      "output_tokens": 12652
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 37,
      "cache_read_input_tokens": 849093,
      "cache_write_input_tokens": 58116,
      "output_tokens": 12652
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 7790 bytes; SHA-256 `07eb9aca34d89b8d170e81402940528e8a24e44aaaaf60c4576b064e6b610215`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 11310 bytes; SHA-256 `730da3bcdc95ea5673ee82e9da7295dc1930ab3bdfc59d951c6a45f1cd261f1a`.
