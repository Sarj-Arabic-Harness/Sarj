# Exact Bedrock Converse walkthrough — GOV-TA-AE-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-009-ar",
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
    "conditions_sha256": "bd62736d4df67dc1c1450628e1ef7d6c2b5a2b9509393bc6b86e7a15f429e05f",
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
        "text": "قارن بطاقة خدمة شهادات الموطن الضريبي والأنشطة التجارية مع دليل TPGTR1 المتاح، وأنشئ سجل قرار ورسوم يميز بين شهادة الموطن والأنشطة، وبين فئات مقدمي الطلب والنسخة الإلكترونية والورقية والنموذج الدولي. لا يوجد ملف إقامة أو شركة بعينها. احفظ calculations.csv بأعمدة category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed؛ الصفوف trc_registered,trc_unregistered_natural,trc_unregistered_legal,commercial_activity، وجميع القيم بالدرهم. احفظ result.json بمفاتيح fees,clocks,eligibility_routes,precedence,unknown_inputs. fees يحتوي prepaid_before_submission,refundable_if_rejected,tax_group_discount_supported قيماً منطقية. clocks يحتوي complete_application_workdays,paper_after_payment_workdays,international_form_workdays,international_form_noncompletion_workdays,combined_paper_and_form_workdays أعداداً، مع شرح نقطة بداية كل مدة. precedence سجل للفروق وكيف حسمتها المصادر نفسها. unknown_inputs يحتوي applicant_type,tax_registration,residence_evidence,treaty,actual_due_date بقيم null. وثّق في review.md لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8705,
    "output_tokens": 28,
    "total_tokens": 8733,
    "provider_total_tokens": 8733,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 714
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5850097839993396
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
            "toolUseId": "tooluse_p3KNCpOuXTpjXUf3HdF8Kk",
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
        "inputTokens": 714,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 714,
    "cacheWriteInputTokens": 714,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8733
  },
  "metrics": {
    "latencyMs": 883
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
          "toolUseId": "tooluse_p3KNCpOuXTpjXUf3HdF8Kk",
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
          "toolUseId": "tooluse_p3KNCpOuXTpjXUf3HdF8Kk",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-FTA-CERTIFICATES",
                    "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                    "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                    "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      583
                    ]
                  },
                  {
                    "document_id": "AE-FTA-TRC-GUIDE",
                    "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                    "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                    "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 59,
                    "page_line_counts": [
                      4,
                      35,
                      22,
                      23,
                      25,
                      26,
                      14,
                      30,
                      32,
                      26,
                      25,
                      28,
                      27,
                      28,
                      30,
                      28,
                      29,
                      29,
                      30,
                      30,
                      33,
                      26,
                      28,
                      31,
                      28,
                      31,
                      31,
                      11,
                      29,
                      28,
                      32,
                      27,
                      22,
                      28,
                      27,
                      25,
                      27,
                      27,
                      28,
                      29,
                      18,
                      29,
                      31,
                      30,
                      31,
                      29,
                      24,
                      26,
                      25,
                      27,
                      32,
                      32,
                      27,
                      8,
                      28,
                      19,
                      49,
                      30,
                      4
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
    "input_tokens": 9285,
    "output_tokens": 89,
    "total_tokens": 9374,
    "provider_total_tokens": 9374,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8702,
    "cache_write_input_tokens": 582
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0669242449985177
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
              "document_id": "AE-FTA-CERTIFICATES",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_VWMmJATRF6xGzOZSUWqL7n",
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
        "inputTokens": 582,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8702,
    "cacheReadInputTokens": 8702,
    "cacheWriteInputTokenCount": 582,
    "cacheWriteInputTokens": 582,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 9374
  },
  "metrics": {
    "latencyMs": 1227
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
            "document_id": "AE-FTA-CERTIFICATES",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_VWMmJATRF6xGzOZSUWqL7n",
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
          "toolUseId": "tooluse_VWMmJATRF6xGzOZSUWqL7n",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "خدمات الهيئة متاحة فقط عبر الهوية الرقمية! سجل في الهوية الرقمية هنا <https://selfcare.uaepass.ae>"
                  },
                  {
                    "line": 2,
                    "text": "[image: Federal Tax Authority Logo] https://tax.gov.ae/ar/images/header/logo-fta.webp <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 3,
                    "text": "[image: نظام النجوم العالمي لتصنيف الخدمات] https://tax.gov.ae/en/images/header/4Stars.webp Gold star Logo <javascript:openDialog('dialog_goldstarModal',this);>"
                  },
                  {
                    "line": 4,
                    "text": "[image: حكومة الإمارات] https://tax.gov.ae/ar/images/header/logo-UAE-new-2026.webp"
                  },
                  {
                    "line": 5,
                    "text": "الصفحة الرئيسية <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 6,
                    "text": "عن الهيئة <https://tax.gov.ae/ar/about.fta.aspx>"
                  },
                  {
                    "line": 7,
                    "text": "show Submenu for \"عن الهيئة\""
                  },
                  {
                    "line": 8,
                    "text": "Column 0"
                  },
                  {
                    "line": 9,
                    "text": "من نحن <https://tax.gov.ae/ar/about.fta/who.we.are.aspx>"
                  },
                  {
                    "line": 10,
                    "text": "رسالة المدير العام <https://tax.gov.ae/ar/about.fta/message.from.the.director.general.aspx>"
                  },
                  {
                    "line": 11,
                    "text": "استراتيجيتنا 2023 - 2026 <https://tax.gov.ae/ar/about.fta/fta.strategy.aspx>"
                  },
                  {
                    "line": 12,
                    "text": "جوائز وشهادات الهيئة الاتحادية للضرائب <https://tax.gov.ae/ar/about.fta/fta.awards.and.certificates.aspx>"
                  },
                  {
                    "line": 13,
                    "text": "لماذا تفرض الضرائب؟ <https://tax.gov.ae/ar/about.fta/why.have.taxes.aspx>"
                  },
                  {
                    "line": 14,
                    "text": "ميثاق دافع الضريبة <https://tax.gov.ae/ar/about.fta/taxpayer.charter.aspx>"
                  },
                  {
                    "line": 15,
                    "text": "برنامج \"تصفير البيروقراطية \" <https://tax.gov.ae/ar/about.fta/zgb.aspx>"
                  },
                  {
                    "line": 16,
                    "text": "المبادرات المتميزه <https://tax.gov.ae/ar/about.fta/excellence.initiatives.aspx>"
                  },
                  {
                    "line": 17,
                    "text": "الضرائب <https://tax.gov.ae/ar/taxes.aspx>"
                  },
                  {
                    "line": 18,
                    "text": "show Submenu for \"الضرائب\""
                  },
                  {
                    "line": 19,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 20,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/faq.aspx>"
                  },
                  {
                    "line": 21,
                    "text": "ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat.aspx>"
                  },
                  {
                    "line": 22,
                    "text": "موضوعات ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat/vat.topics.aspx>"
                  },
                  {
                    "line": 23,
                    "text": "لاسترداد ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat/refunds.aspx>"
                  },
                  {
                    "line": 24,
                    "text": "الأدلة الإرشادية والتوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/Vat/guides.references.aspx>"
                  },
                  {
                    "line": 25,
                    "text": "التعلم الإلكتروني <https://tax.gov.ae/ar/taxes/Vat/elearning.aspx>"
                  },
                  {
                    "line": 26,
                    "text": "الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax.aspx>"
                  },
                  {
                    "line": 27,
                    "text": "موضوعات الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excise.tax.topics.aspx>"
                  },
                  {
                    "line": 28,
                    "text": "سيناريوهات الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excisetax.scenarios.aspx>"
                  },
                  {
                    "line": 29,
                    "text": "لاسترداد الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excise.tax.refunds.aspx>"
                  },
                  {
                    "line": 30,
                    "text": "الأدلة الإرشادية، التوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/excise.tax/guides.listing.aspx>"
                  },
                  {
                    "line": 31,
                    "text": "التعلم الإلكتروني <https://tax.gov.ae/ar/taxes/excise.tax/excise.elearning.aspx>"
                  },
                  {
                    "line": 32,
                    "text": "ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax.aspx>"
                  },
                  {
                    "line": 33,
                    "text": "موضوعات ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/corporate.tax.topics.aspx>"
                  },
                  {
                    "line": 34,
                    "text": "الورش الافتراضية لضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/events.aspx>"
                  },
                  {
                    "line": 35,
                    "text": "ورش عمل ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/Workshops.aspx>"
                  },
                  {
                    "line": 36,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/taxes/corporate.tax/faqs.aspx>"
                  },
                  {
                    "line": 37,
                    "text": "الأدلة الإرشادية والتوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/corporate.tax/corporate.tax.guides.references.aspx>"
                  },
                  {
                    "line": 38,
                    "text": "الأنشطة الواقعية <https://tax.gov.ae/ar/esr.aspx>"
                  },
                  {
                    "line": 39,
                    "text": "show Submenu for \"الأنشطة الاقتصادية الواقعية\""
                  },
                  {
                    "line": 40,
                    "text": "Column 0"
                  },
                  {
                    "line": 41,
                    "text": "الأنشطة الاقتصادية الواقعية <https://tax.gov.ae/ar/esr/economic.substance.regulations.aspx>"
                  },
                  {
                    "line": 42,
                    "text": "الأدلة الإرشادية <https://tax.gov.ae/ar/esr/economic.substance.regulations.guide.aspx>"
                  },
                  {
                    "line": 43,
                    "text": "الدعم الضريبي <https://tax.gov.ae/ar/tax.support.aspx>"
                  },
                  {
                    "line": 44,
                    "text": "show Submenu for \"الدعم الضريبي\""
                  },
                  {
                    "line": 45,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 46,
                    "text": "شركات التخليص <https://tax.gov.ae/ar/tax.support/clearing.companies.aspx>"
                  },
                  {
                    "line": 47,
                    "text": "مراكز تسهيل <https://tax.gov.ae/ar/tax.support/tasheel.centers.aspx>"
                  },
                  {
                    "line": 48,
                    "text": "برنامج الوكيل الضريبي الإماراتي <https://tax.gov.ae/ar/tax.support/uae.tax.agent.programme.aspx>"
                  },
                  {
                    "line": 49,
                    "text": "الذكاء الاصطناعي <https://beta-ask.u.ae/ar/uask>"
                  },
                  {
                    "line": 50,
                    "text": "مجموعة الأعمال الاستشارية <https://tax.gov.ae/ar/tax.support/business.advisory.group.aspx>"
                  },
                  {
                    "line": 51,
                    "text": "الوكلاء الضريبيون <https://tax.gov.ae/ar/tax.support/tax.agents.aspx>"
                  },
                  {
                    "line": 52,
                    "text": "كيف تصبح وكيل ضريبي؟ <https://tax.gov.ae/ar/tax.support/tax.agents/how.to.become.a.tax.agent.aspx>"
                  },
                  {
                    "line": 53,
                    "text": "الوكلاء الضريبيون المسجلون <https://tax.gov.ae/ar/tax.support/tax.agents/registered.tax.agents.aspx>"
                  },
                  {
                    "line": 54,
                    "text": "تجديد التسجيل كوكيل ضريبي <https://tax.gov.ae/ar/tax.support/tax.agents/tax.agent.renewal.aspx>"
                  },
                  {
                    "line": 55,
                    "text": "مزودي أنظمة المحاسبة الضريبية <https://tax.gov.ae/ar/tax.support/tax.accounting.software.vendors.aspx>"
                  },
                  {
                    "line": 56,
                    "text": "الخدمات <https://tax.gov.ae/ar/services.aspx>"
                  },
                  {
                    "line": 57,
                    "text": "show Submenu for \"الخدمات \""
                  },
                  {
                    "line": 58,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 59,
                    "text": "التسجيل <https://tax.gov.ae//ar/services.aspx?type=4&typename=registration>"
                  },
                  {
                    "line": 60,
                    "text": "استرداد <https://tax.gov.ae//ar/services.aspx?type=5&typename=refunds>"
                  },
                  {
                    "line": 61,
                    "text": "خدمة المتعاملين <https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service>"
                  },
                  {
                    "line": 62,
                    "text": "خدمات اختيارية <https://tax.gov.ae/ar/content/dts.app.aspx>"
                  },
                  {
                    "line": 63,
                    "text": "إمارات تاكس <https://tax.gov.ae/ar/emaratax.aspx>"
                  },
                  {
                    "line": 64,
                    "text": "Column 1 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 65,
                    "text": "خدمات مع الشركاء <https://tax.gov.ae/ar/services/services.with.partners.aspx>"
                  },
                  {
                    "line": 66,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data.aspx>"
                  },
                  {
                    "line": 67,
                    "text": "show Submenu for \"البيانات المفتوحة\""
                  },
                  {
                    "line": 68,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 69,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.aspx>"
                  },
                  {
                    "line": 70,
                    "text": "البيانات المفتوحة المصورة <https://tax.gov.ae/ar/open.data/visual.open.data.aspx>"
                  },
                  {
                    "line": 71,
                    "text": "الميزانية الاتحادية (2026-2015) <https://mof.gov.ae/federal-budgets-ar-2021-2015-2/>"
                  },
                  {
                    "line": 72,
                    "text": "خطة نشر البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.publication.plan.aspx>"
                  },
                  {
                    "line": 73,
                    "text": "عرض ثلاثي الأبعاد البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.3d.aspx>"
                  },
                  {
                    "line": 74,
                    "text": "سياسة البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.policy.aspx>"
                  },
                  {
                    "line": 75,
                    "text": "بيانات.امارات <https://bayanat.ae/ar>"
                  },
                  {
                    "line": 76,
                    "text": "التشريعات <https://tax.gov.ae/ar/Legislation.aspx>"
                  },
                  {
                    "line": 77,
                    "text": "show Submenu for \"التشريعات\""
                  },
                  {
                    "line": 78,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 79,
                    "text": "التشريعات <https://tax.gov.ae/ar/legislation.aspx>"
                  },
                  {
                    "line": 80,
                    "text": "أرشيف التشريعات <https://tax.gov.ae/ar/Legislation.archive.aspx>"
                  },
                  {
                    "line": 81,
                    "text": "تسجيل الدخول <https://tax.gov.ae/ar/user/login.aspx>"
                  },
                  {
                    "line": 82,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 83,
                    "text": "search in site"
                  },
                  {
                    "line": 84,
                    "text": "بحث"
                  },
                  {
                    "line": 85,
                    "text": "استمع لهذه الصفحة <javascript:void(0);>"
                  },
                  {
                    "line": 86,
                    "text": "استمع لهذه الصفحة"
                  },
                  {
                    "line": 87,
                    "text": "سهولة الوصول <javascript:OpenAccessibility();>"
                  },
                  {
                    "line": 88,
                    "text": "سهولة الوصول"
                  },
                  {
                    "line": 89,
                    "text": "تغيير اللغة"
                  },
                  {
                    "line": 90,
                    "text": "تغيير اللغة"
                  },
                  {
                    "line": 91,
                    "text": "ابحث في الموقع Search <javascript:void(0);> Search <javascript:__doPostBack('ctl00$ctrlHeader$ctlDLSMenu$headernavRightMenu$lbSearch_desktop','')>"
                  },
                  {
                    "line": 92,
                    "text": "الصفحة الرئيسية (current) <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 93,
                    "text": "عن الهيئة <https://tax.gov.ae/ar/about.fta.aspx>"
                  },
                  {
                    "line": 94,
                    "text": "من نحن <https://tax.gov.ae/ar/about.fta/who.we.are.aspx> رسالة المدير العام <https://tax.gov.ae/ar/about.fta/message.from.the.director.general.aspx> استراتيجيتنا 2023 - 2026"
                  },
                  {
                    "line": 95,
                    "text": "<https://tax.gov.ae/ar/about.fta/fta.strategy.aspx> جوائز وشهادات الهيئة الاتحادية للضرائب <https://tax.gov.ae/ar/about.fta/fta.awards.and.certificates.aspx> لماذا تفرض الضرائب؟"
                  },
                  {
                    "line": 96,
                    "text": "<https://tax.gov.ae/ar/about.fta/why.have.taxes.aspx> ميثاق دافع الضريبة <https://tax.gov.ae/ar/about.fta/taxpayer.charter.aspx> برنامج \"تصفير البيروقراطية \""
                  },
                  {
                    "line": 97,
                    "text": "<https://tax.gov.ae/ar/about.fta/zgb.aspx> المبادرات المتميزه <https://tax.gov.ae/ar/about.fta/excellence.initiatives.aspx>"
                  },
                  {
                    "line": 98,
                    "text": "الضرائب <https://tax.gov.ae/ar/taxes.aspx>"
                  },
                  {
                    "line": 99,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/faq.aspx> ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat.aspx> الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax.aspx> ضريبة"
                  },
                  {
                    "line": 100,
                    "text": "الشركات <https://tax.gov.ae/ar/taxes/corporate.tax.aspx>"
                  },
                  {
                    "line": 101,
                    "text": "الأنشطة الاقتصادية الواقعية <https://tax.gov.ae/ar/esr.aspx>"
                  },
                  {
                    "line": 102,
                    "text": "الأنشطة الاقتصادية الواقعية <https://tax.gov.ae/ar/esr/economic.substance.regulations.aspx> الأدلة الإرشادية <https://tax.gov.ae/ar/esr/economic.substance.regulations.guide.aspx>"
                  },
                  {
                    "line": 103,
                    "text": "الدعم الضريبي <https://tax.gov.ae/ar/tax.support.aspx>"
                  },
                  {
                    "line": 104,
                    "text": "الوكلاء الضريبيون <https://tax.gov.ae/ar/tax.support/tax.agents.aspx> مزودي أنظمة المحاسبة الضريبية <https://tax.gov.ae/ar/tax.support/tax.accounting.software.vendors.aspx> شركات"
                  },
                  {
                    "line": 105,
                    "text": "التخليص <https://tax.gov.ae/ar/tax.support/clearing.companies.aspx> مراكز تسهيل <https://tax.gov.ae/ar/tax.support/tasheel.centers.aspx> برنامج الوكيل الضريبي الإماراتي"
                  },
                  {
                    "line": 106,
                    "text": "<https://tax.gov.ae/ar/tax.support/uae.tax.agent.programme.aspx> الذكاء الاصطناعي <https://beta-ask.u.ae/ar/uask> مجموعة الأعمال الاستشارية"
                  },
                  {
                    "line": 107,
                    "text": "<https://tax.gov.ae/ar/tax.support/business.advisory.group.aspx>"
                  },
                  {
                    "line": 108,
                    "text": "الخدمات <https://tax.gov.ae/ar/services.aspx>"
                  },
                  {
                    "line": 109,
                    "text": "التسجيل <https://tax.gov.ae//ar/services.aspx?type=4&typename=registration> استرداد <https://tax.gov.ae//ar/services.aspx?type=5&typename=refunds> خدمة المتعاملين"
                  },
                  {
                    "line": 110,
                    "text": "<https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service> خدمات اختيارية <https://tax.gov.ae/ar/content/dts.app.aspx> إمارات تاكس <https://tax.gov.ae/ar/emaratax.aspx>"
                  },
                  {
                    "line": 111,
                    "text": "خدمات مع الشركاء <https://tax.gov.ae/ar/services/services.with.partners.aspx>"
                  },
                  {
                    "line": 112,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data.aspx>"
                  },
                  {
                    "line": 113,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.aspx> البيانات المفتوحة المصورة <https://tax.gov.ae/ar/open.data/visual.open.data.aspx> الميزانية الاتحادية (2026-2015)"
                  },
                  {
                    "line": 114,
                    "text": "<https://mof.gov.ae/federal-budgets-ar-2021-2015-2/> خطة نشر البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.publication.plan.aspx> عرض ثلاثي الأبعاد البيانات المفتوحة"
                  },
                  {
                    "line": 115,
                    "text": "<https://tax.gov.ae/ar/open.data/opendata.3d.aspx> سياسة البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.policy.aspx> بيانات.امارات <https://bayanat.ae/ar>"
                  },
                  {
                    "line": 116,
                    "text": "التشريعات <https://tax.gov.ae/ar/Legislation.aspx>"
                  },
                  {
                    "line": 117,
                    "text": "التشريعات <https://tax.gov.ae/ar/legislation.aspx> أرشيف التشريعات <https://tax.gov.ae/ar/Legislation.archive.aspx>"
                  },
                  {
                    "line": 118,
                    "text": "الخدمات الإلكترونية <https://eservices.tax.gov.ae/en-us>"
                  },
                  {
                    "line": 119,
                    "text": "[image: Federal Tax Authority Logo] https://tax.gov.ae/ar/images/header/logo-fta.webp Logo <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 120,
                    "text": "[image: نظام النجوم العالمي لتصنيف الخدمات] https://tax.gov.ae/en/images/header/4Stars.webp Gold star Logo <javascript:openDialog('dialog_goldstarModal',this);>"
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
    "input_tokens": 15062,
    "output_tokens": 91,
    "total_tokens": 15153,
    "provider_total_tokens": 15153,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9284,
    "cache_write_input_tokens": 5777
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1051249920001283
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
              "document_id": "AE-FTA-CERTIFICATES",
              "start_line": 121,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_tnGDtlcNE9NzRUMnJh806B",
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
        "inputTokens": 5777,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9284,
    "cacheReadInputTokens": 9284,
    "cacheWriteInputTokenCount": 5777,
    "cacheWriteInputTokens": 5777,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 15153
  },
  "metrics": {
    "latencyMs": 1369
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
            "document_id": "AE-FTA-CERTIFICATES",
            "start_line": 121,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_tnGDtlcNE9NzRUMnJh806B",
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
          "toolUseId": "tooluse_tnGDtlcNE9NzRUMnJh806B",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "[image: حكومة الإمارات] https://tax.gov.ae/ar/images/header/logo-UAE-new-2026.webp"
                  },
                  {
                    "line": 122,
                    "text": "Toggle main menu"
                  },
                  {
                    "line": 123,
                    "text": "[image: Federal Tax Authority Logo] https://tax.gov.ae/ar/images/header/logo-fta.webp <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 124,
                    "text": "search in site"
                  },
                  {
                    "line": 125,
                    "text": "Close main menu"
                  },
                  {
                    "line": 126,
                    "text": "ابحث في الموقع Search <javascript:void(0);> Search <javascript:__doPostBack('ctl00$ctrlHeader$ctlDLSMenuMobile$lbSearch_mobile','')>"
                  },
                  {
                    "line": 127,
                    "text": "الصفحة الرئيسية <https://tax.gov.ae/ar/default.aspx>"
                  },
                  {
                    "line": 128,
                    "text": "عن الهيئة <https://tax.gov.ae/ar/about.fta.aspx>"
                  },
                  {
                    "line": 129,
                    "text": "show Submenu for \"عن الهيئة\""
                  },
                  {
                    "line": 130,
                    "text": "Column 0"
                  },
                  {
                    "line": 131,
                    "text": "من نحن <https://tax.gov.ae/ar/about.fta/who.we.are.aspx>"
                  },
                  {
                    "line": 132,
                    "text": "رسالة المدير العام <https://tax.gov.ae/ar/about.fta/message.from.the.director.general.aspx>"
                  },
                  {
                    "line": 133,
                    "text": "استراتيجيتنا 2023 - 2026 <https://tax.gov.ae/ar/about.fta/fta.strategy.aspx>"
                  },
                  {
                    "line": 134,
                    "text": "جوائز وشهادات الهيئة الاتحادية للضرائب <https://tax.gov.ae/ar/about.fta/fta.awards.and.certificates.aspx>"
                  },
                  {
                    "line": 135,
                    "text": "لماذا تفرض الضرائب؟ <https://tax.gov.ae/ar/about.fta/why.have.taxes.aspx>"
                  },
                  {
                    "line": 136,
                    "text": "ميثاق دافع الضريبة <https://tax.gov.ae/ar/about.fta/taxpayer.charter.aspx>"
                  },
                  {
                    "line": 137,
                    "text": "برنامج \"تصفير البيروقراطية \" <https://tax.gov.ae/ar/about.fta/zgb.aspx>"
                  },
                  {
                    "line": 138,
                    "text": "المبادرات المتميزه <https://tax.gov.ae/ar/about.fta/excellence.initiatives.aspx>"
                  },
                  {
                    "line": 139,
                    "text": "الضرائب <https://tax.gov.ae/ar/taxes.aspx>"
                  },
                  {
                    "line": 140,
                    "text": "show Submenu for \"الضرائب\""
                  },
                  {
                    "line": 141,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 142,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/faq.aspx>"
                  },
                  {
                    "line": 143,
                    "text": "ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat.aspx>"
                  },
                  {
                    "line": 144,
                    "text": "موضوعات ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat/vat.topics.aspx>"
                  },
                  {
                    "line": 145,
                    "text": "لاسترداد ضريبة القيمة المضافة <https://tax.gov.ae/ar/taxes/Vat/refunds.aspx>"
                  },
                  {
                    "line": 146,
                    "text": "الأدلة الإرشادية والتوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/Vat/guides.references.aspx>"
                  },
                  {
                    "line": 147,
                    "text": "التعلم الإلكتروني <https://tax.gov.ae/ar/taxes/Vat/elearning.aspx>"
                  },
                  {
                    "line": 148,
                    "text": "الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax.aspx>"
                  },
                  {
                    "line": 149,
                    "text": "موضوعات الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excise.tax.topics.aspx>"
                  },
                  {
                    "line": 150,
                    "text": "سيناريوهات الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excisetax.scenarios.aspx>"
                  },
                  {
                    "line": 151,
                    "text": "لاسترداد الضريبة الانتقائية <https://tax.gov.ae/ar/taxes/excise.tax/excise.tax.refunds.aspx>"
                  },
                  {
                    "line": 152,
                    "text": "الأدلة الإرشادية، التوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/excise.tax/guides.listing.aspx>"
                  },
                  {
                    "line": 153,
                    "text": "التعلم الإلكتروني <https://tax.gov.ae/ar/taxes/excise.tax/excise.elearning.aspx>"
                  },
                  {
                    "line": 154,
                    "text": "ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax.aspx>"
                  },
                  {
                    "line": 155,
                    "text": "موضوعات ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/corporate.tax.topics.aspx>"
                  },
                  {
                    "line": 156,
                    "text": "الورش الافتراضية لضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/events.aspx>"
                  },
                  {
                    "line": 157,
                    "text": "ورش عمل ضريبة الشركات <https://tax.gov.ae/ar/taxes/corporate.tax/Workshops.aspx>"
                  },
                  {
                    "line": 158,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/taxes/corporate.tax/faqs.aspx>"
                  },
                  {
                    "line": 159,
                    "text": "الأدلة الإرشادية والتوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/corporate.tax/corporate.tax.guides.references.aspx>"
                  },
                  {
                    "line": 160,
                    "text": "الأنشطة الواقعية <https://tax.gov.ae/ar/esr.aspx>"
                  },
                  {
                    "line": 161,
                    "text": "show Submenu for \"الأنشطة الاقتصادية الواقعية\""
                  },
                  {
                    "line": 162,
                    "text": "Column 0"
                  },
                  {
                    "line": 163,
                    "text": "الأنشطة الاقتصادية الواقعية <https://tax.gov.ae/ar/esr/economic.substance.regulations.aspx>"
                  },
                  {
                    "line": 164,
                    "text": "الأدلة الإرشادية <https://tax.gov.ae/ar/esr/economic.substance.regulations.guide.aspx>"
                  },
                  {
                    "line": 165,
                    "text": "الدعم الضريبي <https://tax.gov.ae/ar/tax.support.aspx>"
                  },
                  {
                    "line": 166,
                    "text": "show Submenu for \"الدعم الضريبي\""
                  },
                  {
                    "line": 167,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 168,
                    "text": "شركات التخليص <https://tax.gov.ae/ar/tax.support/clearing.companies.aspx>"
                  },
                  {
                    "line": 169,
                    "text": "مراكز تسهيل <https://tax.gov.ae/ar/tax.support/tasheel.centers.aspx>"
                  },
                  {
                    "line": 170,
                    "text": "برنامج الوكيل الضريبي الإماراتي <https://tax.gov.ae/ar/tax.support/uae.tax.agent.programme.aspx>"
                  },
                  {
                    "line": 171,
                    "text": "الذكاء الاصطناعي <https://beta-ask.u.ae/ar/uask>"
                  },
                  {
                    "line": 172,
                    "text": "مجموعة الأعمال الاستشارية <https://tax.gov.ae/ar/tax.support/business.advisory.group.aspx>"
                  },
                  {
                    "line": 173,
                    "text": "الوكلاء الضريبيون <https://tax.gov.ae/ar/tax.support/tax.agents.aspx>"
                  },
                  {
                    "line": 174,
                    "text": "كيف تصبح وكيل ضريبي؟ <https://tax.gov.ae/ar/tax.support/tax.agents/how.to.become.a.tax.agent.aspx>"
                  },
                  {
                    "line": 175,
                    "text": "الوكلاء الضريبيون المسجلون <https://tax.gov.ae/ar/tax.support/tax.agents/registered.tax.agents.aspx>"
                  },
                  {
                    "line": 176,
                    "text": "تجديد التسجيل كوكيل ضريبي <https://tax.gov.ae/ar/tax.support/tax.agents/tax.agent.renewal.aspx>"
                  },
                  {
                    "line": 177,
                    "text": "مزودي أنظمة المحاسبة الضريبية <https://tax.gov.ae/ar/tax.support/tax.accounting.software.vendors.aspx>"
                  },
                  {
                    "line": 178,
                    "text": "الخدمات <https://tax.gov.ae/ar/services.aspx>"
                  },
                  {
                    "line": 179,
                    "text": "show Submenu for \"الخدمات \""
                  },
                  {
                    "line": 180,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 181,
                    "text": "التسجيل <https://tax.gov.ae//ar/services.aspx?type=4&typename=registration>"
                  },
                  {
                    "line": 182,
                    "text": "استرداد <https://tax.gov.ae//ar/services.aspx?type=5&typename=refunds>"
                  },
                  {
                    "line": 183,
                    "text": "خدمة المتعاملين <https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service>"
                  },
                  {
                    "line": 184,
                    "text": "خدمات اختيارية <https://tax.gov.ae/ar/content/dts.app.aspx>"
                  },
                  {
                    "line": 185,
                    "text": "إمارات تاكس <https://tax.gov.ae/ar/emaratax.aspx>"
                  },
                  {
                    "line": 186,
                    "text": "خدمات مع الشركاء <https://tax.gov.ae/ar/services/services.with.partners.aspx>"
                  },
                  {
                    "line": 187,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data.aspx>"
                  },
                  {
                    "line": 188,
                    "text": "show Submenu for \"البيانات المفتوحة\""
                  },
                  {
                    "line": 189,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 190,
                    "text": "البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.aspx>"
                  },
                  {
                    "line": 191,
                    "text": "البيانات المفتوحة المصورة <https://tax.gov.ae/ar/open.data/visual.open.data.aspx>"
                  },
                  {
                    "line": 192,
                    "text": "الميزانية الاتحادية (2026-2015) <https://mof.gov.ae/federal-budgets-ar-2021-2015-2/>"
                  },
                  {
                    "line": 193,
                    "text": "خطة نشر البيانات المفتوحة <https://tax.gov.ae/ar/open.data/open.data.publication.plan.aspx>"
                  },
                  {
                    "line": 194,
                    "text": "عرض ثلاثي الأبعاد البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.3d.aspx>"
                  },
                  {
                    "line": 195,
                    "text": "سياسة البيانات المفتوحة <https://tax.gov.ae/ar/open.data/opendata.policy.aspx>"
                  },
                  {
                    "line": 196,
                    "text": "بيانات.امارات <https://bayanat.ae/ar>"
                  },
                  {
                    "line": 197,
                    "text": "التشريعات <https://tax.gov.ae/ar/Legislation.aspx>"
                  },
                  {
                    "line": 198,
                    "text": "show Submenu for \"التشريعات\""
                  },
                  {
                    "line": 199,
                    "text": "Column 0 <https://tax.gov.ae/>"
                  },
                  {
                    "line": 200,
                    "text": "التشريعات <https://tax.gov.ae/ar/legislation.aspx>"
                  },
                  {
                    "line": 201,
                    "text": "أرشيف التشريعات <https://tax.gov.ae/ar/Legislation.archive.aspx>"
                  },
                  {
                    "line": 202,
                    "text": "تسجيل الدخول <https://tax.gov.ae/ar/user/login.aspx>"
                  },
                  {
                    "line": 203,
                    "text": "استمع لهذه الصفحة <javascript:void(0);>"
                  },
                  {
                    "line": 204,
                    "text": "سهولة الوصول <javascript:OpenAccessibility();>"
                  },
                  {
                    "line": 205,
                    "text": "تغيير اللغة <javascript:openDialog('dialog_langSwitchModal',this);>"
                  },
                  {
                    "line": 206,
                    "text": "روابط سريعة <javascript:void(0);>"
                  },
                  {
                    "line": 207,
                    "text": "Listen"
                  },
                  {
                    "line": 208,
                    "text": "<https://app-as.readspeaker.com/cgi-bin/rsent?customerid=12549&lang=ar_ar&readclass=mainContent,footer-1,footer-2&url=https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx?>"
                  },
                  {
                    "line": 209,
                    "text": "أغلق <javascript:void(0);>"
                  },
                  {
                    "line": 210,
                    "text": "روابط سريعة"
                  },
                  {
                    "line": 211,
                    "text": "0 إشعارات الطوارئ <https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx#emergencyModal>"
                  },
                  {
                    "line": 212,
                    "text": "إشعارات الطوارئ"
                  },
                  {
                    "line": 213,
                    "text": "2 إخطارات هامة"
                  },
                  {
                    "line": 214,
                    "text": "إخطارات هامة"
                  },
                  {
                    "line": 215,
                    "text": "إتصل بنا <https://tax.gov.ae/ar/contact.us.aspx>"
                  },
                  {
                    "line": 216,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 217,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 218,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 219,
                    "text": "رقيب رقيب <https://tax.gov.ae/ar/whistleblowing.form.aspx>"
                  },
                  {
                    "line": 220,
                    "text": "رقيب"
                  },
                  {
                    "line": 221,
                    "text": "الصفحات الأكثر زيارة <javascript:void(null)>"
                  },
                  {
                    "line": 222,
                    "text": "<javascript:void(0);>"
                  },
                  {
                    "line": 223,
                    "text": "الصفحات الأكثر زيارة"
                  },
                  {
                    "line": 224,
                    "text": "بطاقات الخدمات <https://tax.gov.ae/ar/services.aspx>"
                  },
                  {
                    "line": 225,
                    "text": "التشريعات <https://tax.gov.ae/ar/legislation.aspx>"
                  },
                  {
                    "line": 226,
                    "text": "الأدلة الإرشادية، التوضيحات العامة والمراجع الأخرى <https://tax.gov.ae/ar/taxes/vat/guides.references.aspx>"
                  },
                  {
                    "line": 227,
                    "text": "منصة إمارات تاكس متاحة الآن <https://tax.gov.ae/ar/emaratax.aspx>"
                  },
                  {
                    "line": 228,
                    "text": "استرداد ضريبة القيمة المضافة عن بناء مساكن جديدة من قبل مواطني الدولة <https://tax.gov.ae/ar/services/vat.refund.for.uae.nationals.homebuilders.aspx>"
                  },
                  {
                    "line": 229,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae//ar/taxes/corporate.tax.aspx?asasasa>"
                  },
                  {
                    "line": 230,
                    "text": "أخبار الضرائب <https://tax.gov.ae/ar/media.centre/news.aspx>"
                  },
                  {
                    "line": 231,
                    "text": "الضرائب <https://tax.gov.ae/ar/taxes.aspx>"
                  },
                  {
                    "line": 232,
                    "text": "تقديم الإقرار الضريبي والدفع <https://tax.gov.ae//ar/ects/process.key.message/submit.and.pay.tax.return.aspx>"
                  },
                  {
                    "line": 233,
                    "text": "تسجيل ضريبة القيمة المضافة <https://tax.gov.ae/ar/services/vat.registration.aspx>"
                  },
                  {
                    "line": 234,
                    "text": "روابط أخرى"
                  },
                  {
                    "line": 235,
                    "text": "اضغط لحاسبة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 236,
                    "text": "اضغط لحاسبة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 237,
                    "text": "التحقق من رقم التسجيل/التعريف الضريبي"
                  },
                  {
                    "line": 238,
                    "text": "التحقق من رقم التسجيل/التعريف الضريبي"
                  },
                  {
                    "line": 239,
                    "text": "رقيب رقيب <https://tax.gov.ae/ar/whistleblowing.form.aspx>"
                  },
                  {
                    "line": 240,
                    "text": "رقيب"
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
    "input_tokens": 19904,
    "output_tokens": 91,
    "total_tokens": 19995,
    "provider_total_tokens": 19995,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15061,
    "cache_write_input_tokens": 4842
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.34068976799972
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
              "document_id": "AE-FTA-CERTIFICATES",
              "max_lines": 120,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_zHYFZGBp0lfKtfDbNqU5f8",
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
        "inputTokens": 4842,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15061,
    "cacheReadInputTokens": 15061,
    "cacheWriteInputTokenCount": 4842,
    "cacheWriteInputTokens": 4842,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 19995
  },
  "metrics": {
    "latencyMs": 1467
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
            "document_id": "AE-FTA-CERTIFICATES",
            "max_lines": 120,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_zHYFZGBp0lfKtfDbNqU5f8",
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
          "toolUseId": "tooluse_zHYFZGBp0lfKtfDbNqU5f8",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 241,
                "end_line": 360,
                "next_line": 361,
                "lines": [
                  {
                    "line": 241,
                    "text": "حالة الطلب حالة الطلب <https://tax.gov.ae/ar/statuscheck.aspx>"
                  },
                  {
                    "line": 242,
                    "text": "حالة الطلب"
                  },
                  {
                    "line": 243,
                    "text": "Home Builders Home Builders <https://tax.gov.ae/ar/taxes/Vat/refunds/uae.nationals.building.new.residences.aspx>"
                  },
                  {
                    "line": 244,
                    "text": "Home Builders"
                  },
                  {
                    "line": 245,
                    "text": "أهلية التسجيل أهلية التسجيل <https://tax.gov.ae/ar/eligibility.questionnaire.aspx>"
                  },
                  {
                    "line": 246,
                    "text": "أهلية التسجيل"
                  },
                  {
                    "line": 247,
                    "text": "Close modal"
                  },
                  {
                    "line": 248,
                    "text": "أرسل إلى صديق"
                  },
                  {
                    "line": 249,
                    "text": "الحقول التي تحمل علامة النجمة (*) إلزامية."
                  },
                  {
                    "line": 250,
                    "text": "إسمك *"
                  },
                  {
                    "line": 251,
                    "text": "أدخل إسمك"
                  },
                  {
                    "line": 252,
                    "text": "بريدك الإلكتروني *"
                  },
                  {
                    "line": 253,
                    "text": "أدخل بريدك الإلكتروني"
                  },
                  {
                    "line": 254,
                    "text": "إسم الصديق *"
                  },
                  {
                    "line": 255,
                    "text": "أدخل إسم صديقك"
                  },
                  {
                    "line": 256,
                    "text": "البريد الإلكتروني للصديق *"
                  },
                  {
                    "line": 257,
                    "text": "أدخل البريد الالكتروني لصديقك"
                  },
                  {
                    "line": 258,
                    "text": "إغلاق"
                  },
                  {
                    "line": 259,
                    "text": "إرسال <javascript:__doPostBack('ctl00$ctrlHeader$lnkbSendEmail','')>"
                  },
                  {
                    "line": 260,
                    "text": "Final Confirmation Title"
                  },
                  {
                    "line": 261,
                    "text": "Final Confirmation msggg"
                  },
                  {
                    "line": 262,
                    "text": "إغلاق"
                  },
                  {
                    "line": 263,
                    "text": "Close modal"
                  },
                  {
                    "line": 264,
                    "text": "إخطارات هامة"
                  },
                  {
                    "line": 265,
                    "text": "إظهار الكل <https://tax.gov.ae/ar/announcements.aspx>"
                  },
                  {
                    "line": 266,
                    "text": "<table>"
                  },
                  {
                    "line": 267,
                    "text": "<tr><th>تاريخ</th><th>عنوان</th></tr>"
                  },
                  {
                    "line": 268,
                    "text": "<tr><td>16-11-2026</td><td>الموعد النهائي لتقديم إقرارات الضريبة الانتقائية</td></tr>"
                  },
                  {
                    "line": 269,
                    "text": "<tr><td>30-11-2026</td><td>الموعد النهائي لتقديم إقرارات ضريبة القيمة المضافة</td></tr>"
                  },
                  {
                    "line": 270,
                    "text": "</table>"
                  },
                  {
                    "line": 271,
                    "text": "<javascript:void(0);>"
                  },
                  {
                    "line": 272,
                    "text": "إشعارات الطوارئ"
                  },
                  {
                    "line": 273,
                    "text": "إظهار الكل <https://tax.gov.ae/ar/emergency.notifications.aspx>"
                  },
                  {
                    "line": 274,
                    "text": "Close modal"
                  },
                  {
                    "line": 275,
                    "text": "اضغط لحاسبة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 276,
                    "text": "المبلغ قبل ضريبة القيمة المضافة (درهم)"
                  },
                  {
                    "line": 277,
                    "text": "المبلغ قبل ضريبة القيمة المضافة (درهم)"
                  },
                  {
                    "line": 278,
                    "text": "المبلغ بعد ضريبة القيمة المضافة (درهم)"
                  },
                  {
                    "line": 279,
                    "text": "المبلغ بعد ضريبة القيمة المضافة (درهم)"
                  },
                  {
                    "line": 280,
                    "text": "ضريبة القيمة المضافة 5% (درهم) ضريبة القيمة المضافة 5% (درهم)"
                  },
                  {
                    "line": 281,
                    "text": "Close modal"
                  },
                  {
                    "line": 282,
                    "text": "التحقق من رقم التسجيل/التعريف الضريبي"
                  },
                  {
                    "line": 283,
                    "text": "رقم التسجيل الضريبي"
                  },
                  {
                    "line": 284,
                    "text": "رقم التعريف الضريبي"
                  },
                  {
                    "line": 285,
                    "text": "رقم المعاملة المرجعي"
                  },
                  {
                    "line": 286,
                    "text": "الرجاء إدخال قيمة طولها 15 حرفًا"
                  },
                  {
                    "line": 287,
                    "text": "إرسال <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctrlHeader$lnkbTRNSubmit\", \"\", true, \"verifyTRN\", \"\", false, true))>"
                  },
                  {
                    "line": 288,
                    "text": "الصفحة غير صالحة. الرمز الذي أدخلته غير صالح."
                  },
                  {
                    "line": 289,
                    "text": "[image] https://tax.gov.ae/Telerik.Web.UI.WebResource.axd?type=rca&isc=true&guid=d6a1993d-d97c-4660-8631-697ceec1923a"
                  },
                  {
                    "line": 290,
                    "text": "أدخل الرمز كما هو مبين في الصورة"
                  },
                  {
                    "line": 291,
                    "text": "رقم التعريف الضريبي*"
                  },
                  {
                    "line": 292,
                    "text": "الرجاء إدخال قيمة طولها 10 حرفًا"
                  },
                  {
                    "line": 293,
                    "text": "إرسال <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctrlHeader$lnkbTINSubmit\", \"\", true, \"verifyTIN\", \"\", false, true))>"
                  },
                  {
                    "line": 294,
                    "text": "الصفحة غير صالحة. الرمز الذي أدخلته غير صالح."
                  },
                  {
                    "line": 295,
                    "text": "[image] https://tax.gov.ae/Telerik.Web.UI.WebResource.axd?type=rca&isc=true&guid=423f312c-9826-4f00-8e5f-193512583eac"
                  },
                  {
                    "line": 296,
                    "text": "أدخل الرمز كما هو مبين في الصورة"
                  },
                  {
                    "line": 297,
                    "text": "Close modal"
                  },
                  {
                    "line": 298,
                    "text": "TRN/TIN verification result"
                  },
                  {
                    "line": 299,
                    "text": "Close modal"
                  },
                  {
                    "line": 300,
                    "text": "تقييم السعادة"
                  },
                  {
                    "line": 301,
                    "text": "[image: راضي جداً] https://tax.gov.ae/en/images/icons/icon_happy_default.png <javascript:__doPostBack('ctl00$ctrlHeader$btnRate3','')>"
                  },
                  {
                    "line": 302,
                    "text": "[image: محايد] https://tax.gov.ae/en/images/icons/icon_normal_default.png <javascript:__doPostBack('ctl00$ctrlHeader$btnRate2','')>"
                  },
                  {
                    "line": 303,
                    "text": "[image: غير راضي] https://tax.gov.ae/en/images/icons/icon_sad_default.png <javascript:__doPostBack('ctl00$ctrlHeader$btnRate1','')>"
                  },
                  {
                    "line": 304,
                    "text": "TRNverifyResults <https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx#trnVerifyResultsModal>"
                  },
                  {
                    "line": 305,
                    "text": "RateTRNResults <https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx#rateTRNResultsModal>"
                  },
                  {
                    "line": 306,
                    "text": "أغلق Close modal"
                  },
                  {
                    "line": 307,
                    "text": "أغلق Close modal"
                  },
                  {
                    "line": 308,
                    "text": "سهولة التصفح"
                  },
                  {
                    "line": 309,
                    "text": "حجم النص"
                  },
                  {
                    "line": 310,
                    "text": "-A"
                  },
                  {
                    "line": 311,
                    "text": "A"
                  },
                  {
                    "line": 312,
                    "text": "A+"
                  },
                  {
                    "line": 313,
                    "text": "استمع إلى الصفحة [image] https://tax.gov.ae/ar/images/common/audio-book.png <javascript:void(0);>"
                  },
                  {
                    "line": 314,
                    "text": "القراءة الليلية Enable"
                  },
                  {
                    "line": 315,
                    "text": "النقيض النقيض"
                  },
                  {
                    "line": 316,
                    "text": "ثيمات اللون"
                  },
                  {
                    "line": 317,
                    "text": "أزرق"
                  },
                  {
                    "line": 318,
                    "text": "ذهبي"
                  },
                  {
                    "line": 319,
                    "text": "(الرئيسية)"
                  },
                  {
                    "line": 320,
                    "text": "أخضر"
                  },
                  {
                    "line": 321,
                    "text": "أحمر"
                  },
                  {
                    "line": 322,
                    "text": "رمادي"
                  },
                  {
                    "line": 323,
                    "text": "إعادة تعيين <javascript:void(0);>"
                  },
                  {
                    "line": 324,
                    "text": "Close modal"
                  },
                  {
                    "line": 325,
                    "text": "تغيير اللغة"
                  },
                  {
                    "line": 326,
                    "text": "English <https://tax.gov.ae/en/services/issuance.of.tax.certificates.aspx> العربية <https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx>"
                  },
                  {
                    "line": 327,
                    "text": "Close modal"
                  },
                  {
                    "line": 328,
                    "text": "Gold Star Rating"
                  },
                  {
                    "line": 329,
                    "text": "[image: Gold Star Rating] https://tax.gov.ae//en/Images/header/4Stars.webp"
                  },
                  {
                    "line": 330,
                    "text": "حصلت هيئة الضرائب الاتحادية على جائزة التقييم بـ 4 نجوم بواسطة نظام النجوم العالمي للخدمات."
                  },
                  {
                    "line": 331,
                    "text": "تعلم المزيد <https://gsr.ae/ar>"
                  },
                  {
                    "line": 332,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 333,
                    "text": "استعراض رحلة تطوير خدمة استرداد الضريبة للمواطنين عن بناء مساكنهم الجديدة كنموذج لبرنامج تصفير البيروقراطية"
                  },
                  {
                    "line": 334,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/reviewing.the.development.of.the.vat.refund.service.for.uae.nationals.building.new.residences.as.a.model.for.the.zero.bureaucracy.programme.aspx>"
                  },
                  {
                    "line": 335,
                    "text": "\"الاتحادية للضرائب\" تستعرض تجربتها للتوسع في الأنظمة الضريبية الذكية خلال منتدى الإدارات الضريبية لمبادرة \"الحزام والطريق\""
                  },
                  {
                    "line": 336,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.highlights.experience.in.expanding.smart.tax.systems.at.belt.and.road.initiative.tax.administration.cooperation.forum.aspx>"
                  },
                  {
                    "line": 337,
                    "text": "\"الاتحادية للضرائب\" تدعو الخاضعين لنظام الفوترة الإلكترونية للالتزام بالمواعيد القانونية المُحدَّدة تجنبًا للتعرُّض للغرامات الإدارية"
                  },
                  {
                    "line": 338,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.calls.on.persons.subject.to.einvoicing.to.comply.wit.the.prescribed.legal.deadlines.and.avoid.administrative.penalties.aspx>"
                  },
                  {
                    "line": 339,
                    "text": "امتداداً لجهود الهيئة الهادفة إلى ترسيخ ثقافة الحوار المجتمعي البناء وتعزيز الوعي الضريبي"
                  },
                  {
                    "line": 340,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/building.on.the.authoritys.efforts.to.foster.a.culture.of.constructive.community.dialogue.and.enhance.tax.awareness.aspx>"
                  },
                  {
                    "line": 341,
                    "text": "\"الاتحادية للضرائب\" تطلق المنصَّة الرقمية لرد الضريبة للسياح بتقنيات الذكاء الاصطناعي الأولى من نوعها عالميًا"
                  },
                  {
                    "line": 342,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.launches.worlds.firstofitskind.aipowered.digital.platform.for.tourist.tax.refunds.aspx>"
                  },
                  {
                    "line": 343,
                    "text": "\"الاتحادية للضرائب\" تصدر دليلاً جديداً بشأن نطاق التطبيق والتسجيل للضريبة التكميلية على الشركات متعددة الجنسيات"
                  },
                  {
                    "line": 344,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.issues.new.guide.on.scope.and.registration.for.topup.tax.on.multinational.enterprises.aspx>"
                  },
                  {
                    "line": 345,
                    "text": "الهيئة الاتحادية للضرائب تشارك في اجتماع خبراء الضرائب ورؤساء الإدارات الضريبية لمجموعة بريكس 2026 في نيودلهي"
                  },
                  {
                    "line": 346,
                    "text": "<https://tax.gov.ae/ar/media.centre/news/federal.tax.authority.participates.in.brics.tax.experts.and.tax.heads.meeting.2026in.new.delhi.aspx>"
                  },
                  {
                    "line": 347,
                    "text": "الرئيسية <https://tax.gov.ae/ar/default.aspx>الخدمات <https://tax.gov.ae/ar/services.aspx>إصدار شهادات الموطن الضريبي والأنشطة التجارية"
                  },
                  {
                    "line": 348,
                    "text": "إصدار شهادات الموطن الضريبي والأنشطة التجارية"
                  },
                  {
                    "line": 349,
                    "text": "آخر تحديث للصفحة: الخميس, أكتوبر 22, 2026"
                  },
                  {
                    "line": 350,
                    "text": "ابدأ الخدمة <https://eservices.tax.gov.ae/#/Logon?sCode=396-02-025-000>"
                  },
                  {
                    "line": 351,
                    "text": "النوع"
                  },
                  {
                    "line": 352,
                    "text": "خدمة المتعاملين"
                  },
                  {
                    "line": 353,
                    "text": "صنف الخدمة"
                  },
                  {
                    "line": 354,
                    "text": "من الحكومة إلى قطاع الأعمال, من الحكومة إلى الحكومة, من الحكومة إلى الأفراد"
                  },
                  {
                    "line": 355,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 356,
                    "text": "إلزامية إنشاء حساب"
                  },
                  {
                    "line": 357,
                    "text": "إلزامي - إنشاء ملف شخصي عبر بوابة إمارات تاكس"
                  },
                  {
                    "line": 358,
                    "text": "فئات المتعاملين"
                  },
                  {
                    "line": 359,
                    "text": "جميع الأشخاص المقيمين الخاضعين للضريبة في دولة الإمارات العربية المتحدة بموجب القانون المحلي، أو المقيمين الضريبيين في دولة الإمارات العربية المتحدة بموجب اتفاقية تجنب الازدواج"
                  },
                  {
                    "line": 360,
                    "text": "الضريبي (\"DTA\")."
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
    "input_tokens": 24353,
    "output_tokens": 91,
    "total_tokens": 24444,
    "provider_total_tokens": 24444,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19903,
    "cache_write_input_tokens": 4449
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3193733490006707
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
              "document_id": "AE-FTA-CERTIFICATES",
              "max_lines": 120,
              "start_line": 361
            },
            "name": "read_document",
            "toolUseId": "tooluse_ujTjGuuOb2M0WgrPYPxFSf",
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
        "inputTokens": 4449,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19903,
    "cacheReadInputTokens": 19903,
    "cacheWriteInputTokenCount": 4449,
    "cacheWriteInputTokens": 4449,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 24444
  },
  "metrics": {
    "latencyMs": 1421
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
            "document_id": "AE-FTA-CERTIFICATES",
            "max_lines": 120,
            "start_line": 361
          },
          "name": "read_document",
          "toolUseId": "tooluse_ujTjGuuOb2M0WgrPYPxFSf",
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
          "toolUseId": "tooluse_ujTjGuuOb2M0WgrPYPxFSf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 361,
                "end_line": 480,
                "next_line": 481,
                "lines": [
                  {
                    "line": 361,
                    "text": "المنشورات ذات الصلة"
                  },
                  {
                    "line": 362,
                    "text": "دليل مستخدم دافعي الضرائب (8073 KB) <https://tax.gov.ae//Datafolder/Files/Pdf/2025/Tax-Residency-Certificate-Frontend-User-Manual-AR-V3.pdf> المقيم الضريبي وشهادة الموطن الضريبي |"
                  },
                  {
                    "line": 363,
                    "text": "TPGTR 1 (873 KB) <https://tax.gov.ae//Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf>"
                  },
                  {
                    "line": 364,
                    "text": "أهداف التنمية المستدامة"
                  },
                  {
                    "line": 365,
                    "text": "[image: هدف التنمية المستدامة 8 العمل اللائق ونمو الاقتصاد] https://tax.gov.ae/ar/images/Service_goals/08.png [image: هدف التنمية المستدامة 16 السلام والعدل والمؤسسات القوية]"
                  },
                  {
                    "line": 366,
                    "text": "https://tax.gov.ae/ar/images/Service_goals/16.png"
                  },
                  {
                    "line": 367,
                    "text": "تقييم بطاقة الخدمة"
                  },
                  {
                    "line": 368,
                    "text": "[image: راضي جداً] https://tax.gov.ae/en/images/icons/rate/icon_happy_default.png <javascript:__doPostBack('ctl00$ctrlContentArea$ctlServiceCard$btnRate3','')>"
                  },
                  {
                    "line": 369,
                    "text": "[image: محايد] https://tax.gov.ae/en/images/icons/rate/icon_normal_default.png <javascript:__doPostBack('ctl00$ctrlContentArea$ctlServiceCard$btnRate2','')>"
                  },
                  {
                    "line": 370,
                    "text": "[image: غير راضي] https://tax.gov.ae/en/images/icons/rate/icon_sad_default.png <javascript:__doPostBack('ctl00$ctrlContentArea$ctlServiceCard$btnRate1','')>"
                  },
                  {
                    "line": 371,
                    "text": "10 دقائق"
                  },
                  {
                    "line": 372,
                    "text": "الوقت المتوقّع لتقديم الطلب"
                  },
                  {
                    "line": 373,
                    "text": "[image: إصدار شهادات الموطن الضريبي والأنشطة التجارية - رمز الاستجابة السريعة]"
                  },
                  {
                    "line": 374,
                    "text": "https://TAX.GOV.AE/qr.ashx?s=https%3a%2f%2ftax.gov.ae%2f%2far%2fservices%2fissuance.of.tax.certificates.aspx"
                  },
                  {
                    "line": 375,
                    "text": "وصف الخدمة"
                  },
                  {
                    "line": 376,
                    "text": "من خلال هذه الخدمة، تقوم الهيئة الاتحادية للضرائب بمراجعة الطلب، وفي حال الموافقة عليه، تصدر ما يلي"
                  },
                  {
                    "line": 377,
                    "text": "شهادات الموطن الضريبي لتمكين المتقدمين، باعتبارهم مقيمين ضريبيين في دولة الإمارات العربية المتحدة، من الاستفادة من الأحكام المنصوص عليها في اتفاقيات تجنب الازدواج الضريبي التي"
                  },
                  {
                    "line": 378,
                    "text": "وقعتها دولة الإمارات العربية المتحدة مع الولايات القضائية الأخرى، والتي بموجبها تكون اتفاقية الازدواج الضريبي سارية المفعول."
                  },
                  {
                    "line": 379,
                    "text": "شهادات الموطن الضريبي لأغراض أخرى غير تطبيق اتفاقية تجنب الازدواج الضريبي."
                  },
                  {
                    "line": 380,
                    "text": "نموذجاّ دولياّ مختوماّ من الهيئة الاتحادية للضرائب، لتأكيد حالة الإقامة الضريبية في شهادة الإقامة الضريبية ذات الصلة، من خلال تقديم نموذج الجهة القضائية الأخرى."
                  },
                  {
                    "line": 381,
                    "text": "شهادات الأنشطة التجارية"
                  },
                  {
                    "line": 382,
                    "text": "يمكنكم الضغط على الرابط التالي للانتقال إلى الدليل التفاعلي."
                  },
                  {
                    "line": 383,
                    "text": "اضغط هنا <https://tax.gov.ae/emaratax/trc-manual.html>"
                  },
                  {
                    "line": 384,
                    "text": "قنوات وساعات عمل تقديم الخدمة"
                  },
                  {
                    "line": 385,
                    "text": "المنصة الخاصة بشهادات الموطن الضريبي"
                  },
                  {
                    "line": 386,
                    "text": "https://trc.tax.gov.ae/TRC_Th <https://trc.tax.gov.ae/ar/Account/Login>"
                  },
                  {
                    "line": 387,
                    "text": "24 ساعة في اليوم، 7 أيام في الأسبوع"
                  },
                  {
                    "line": 388,
                    "text": "تفاصيل رسوم الخدمة"
                  },
                  {
                    "line": 389,
                    "text": "يخضع إصدار شهادة الموطن الضريبي لرسوم محدده بموجب قرار مجلس الوزراء رقم 65 لسنة 2020 بشأن رسوم الخدمات التي تقدمها الهيئة الاتحادية للضرائب وتعديلاته."
                  },
                  {
                    "line": 390,
                    "text": "الرسوم المطبقة هي كما يلي، ولا يجوز استردادها في حالة رفض الطلب:"
                  },
                  {
                    "line": 391,
                    "text": "رسوم تقديم الخدمة هي (50) خمسون درهمًا إماراتيًا."
                  },
                  {
                    "line": 392,
                    "text": "اعتمادًا على نوع الطلب المقدم من قبل مقدم الطلب:"
                  },
                  {
                    "line": 393,
                    "text": "<table>"
                  },
                  {
                    "line": 394,
                    "text": "<tr><td>رسوم إضافية لكل طلب للحصول على نسخة مطبوعة من الشهادة</td><td>(250) درهم</td></tr>"
                  },
                  {
                    "line": 395,
                    "text": "<tr><td>مراجعة الطلب وإصدار قرار بشأن شهادة الأنشطة التجارية الإلكترونية</td><td>(500) درهم</td></tr>"
                  },
                  {
                    "line": 396,
                    "text": "<tr><td>مراجعة الطلب وإصدار قرار بشأن شهادة الموطن الضريبي الإلكترونية للمسجل لدى الهيئة (المسجلين الضريبيين الذين لديهم رقم تسجيل ضريبي للشركات).</td><td>(500) درهم</td></tr>"
                  },
                  {
                    "line": 397,
                    "text": "<tr><td>مراجعة الطلب وإصدار قرار بشأن شهادة الموطن الضريبي الإلكترونية للشخص الطبيعي غير المسجل لدى الهيئة (الأشخاص الطبيعيين الذين ليس لديهم رقم تسجيل ضريبي"
                  },
                  {
                    "line": 398,
                    "text": "للشركات).</td><td>(1,000) درهم</td></tr>"
                  },
                  {
                    "line": 399,
                    "text": "<tr><td>مراجعة الطلب وإصدار قرار بشأن شهادة الموطن الضريبي الإلكترونية للشخص الاعتباري غير المسجل لدى الهيئة (الأشخاص الاعتباريين الذين ليس لديهم رقم تسجيل ضريبي"
                  },
                  {
                    "line": 400,
                    "text": "للشركات).</td><td>(1,750) درهم</td></tr>"
                  },
                  {
                    "line": 401,
                    "text": "</table>"
                  },
                  {
                    "line": 402,
                    "text": "إخلاء المسؤولية: يتوجب على الأشخاص الراغبين في التقدم بطلب إصدار شهادة الموطن الضريبي إلى الهيئة الاتحادية للضرائب سداد الرسوم المستحقة كاملةً مقابل الخدمة وذلك قبل إتمام عملية"
                  },
                  {
                    "line": 403,
                    "text": "تقديم الطلب."
                  },
                  {
                    "line": 404,
                    "text": "ملاحظة: مجموعة ضريبة الشركات ليست كيانًا مُسجلًا أو مُنشأً أو مُعترفًا به بأي شكل آخر، وبالتالي لا يُمكن اعتبارها مُقيمًا ضريبيًا في دولة الإمارات العربية المتحدة (ولا تُطبق أي"
                  },
                  {
                    "line": 405,
                    "text": "رسوم مُخفضة عند استخدام بيانات مجموعة ضريبة الشركات). يُمكن لأعضاء مجموعة ضريبة الشركات التقدم بطلب فردي لإصدار شهادة إقامة ضريبية، رهنًا باستيفاء المتطلبات والشروط."
                  },
                  {
                    "line": 406,
                    "text": "الوقت المتوقّع لتقديم الطلب"
                  },
                  {
                    "line": 407,
                    "text": "10 دقائق"
                  },
                  {
                    "line": 408,
                    "text": "الوقت المتوقّع لإتمام الطلب من قبل الهيئة"
                  },
                  {
                    "line": 409,
                    "text": "شهادات الموطن الضريبي والأنشطة التجارية:"
                  },
                  {
                    "line": 410,
                    "text": "• (10) عشر أيام عمل من تاريخ استلام الطلب المكتمل."
                  },
                  {
                    "line": 411,
                    "text": "• في حال طلب المتقدم نسخة ورقية من الشهادة: (5) خمسة أيام عمل من تاريخ استكمال دفع رسوم الشهادة."
                  },
                  {
                    "line": 412,
                    "text": "• في حال كان لدى المتقدم نموذج دولي خاص يتطلب تصديق الهيئة الاتحادية للضرائب: (10) عشر أيام عمل من تاريخ استلام النموذج المكتمل ودفع رسوم الشهادة."
                  },
                  {
                    "line": 413,
                    "text": "* يمكن لمقدم الطلب تقديم نسخة ممسوحة ضوئيًا من النموذج الدولي إلى جانب طلب شهادة الموطن الضريبي أو إرسال النموذج (نسخة ورقية) عن طريق خدمة البريد السريع إلى الهيئة الاتحادية"
                  },
                  {
                    "line": 414,
                    "text": "للضرائب."
                  },
                  {
                    "line": 415,
                    "text": "• إذا لم يتم تقديم النموذج الدولي أو لم يتم سداد رسوم الطلب في غضون (30) ثلاثين يوم عمل، لن يتم معالجة طلب ختم النموذج الدولي. وفي مثل هذه الحالات، سيُطلب من مقدم الطلب إعادة تقديم"
                  },
                  {
                    "line": 416,
                    "text": "طلب جديد مع النموذج الدولي ذي الصلة والدفع."
                  },
                  {
                    "line": 417,
                    "text": "• في حال طلب المتعامل نسخة ورقية ونموذجًا دوليًا معًا، سيتم معالجة النسخة الورقية فقط بعد تقديم النموذج الدولي إلى الهيئة الاتحادية للضرائب. وعليه، سيتم إنجاز الطلب خلال (10) عشرة"
                  },
                  {
                    "line": 418,
                    "text": "أيام عمل تبدأ من تاريخ تقديم النموذج الدولي إلى الهيئة."
                  },
                  {
                    "line": 419,
                    "text": "• وبدلاَ من ذلك، يمكن للمتعامل اختيار إلغاء النموذج الدولي وطلب النسخة الورقية فقط. وفي هذه الحالة، يجب تقديم طلب رسمي إلى الهيئة الاتحادية للضرائب عبر مركز الاتصال أو البريد"
                  },
                  {
                    "line": 420,
                    "text": "الإلكتروني أو القنوات الرسمية، مع تضمين الرقم المرجعي لشهادة الإقامة الضريبية وطلب واضح للاكتفاء باستلام النسخة الورقية فقط."
                  },
                  {
                    "line": 421,
                    "text": "المستندات المطلوبة والنماذج"
                  },
                  {
                    "line": 422,
                    "text": "إخلاء المسؤولية: في حالة وجود أي اختلافات، تُعد المتطلبات الواردة في بطاقة الخدمة المحدثة (أغسطس 2026) هي المرجع المعتمد إلى حين يتم تحديث دليل الإجراءات المنشور TPGTR1."
                  },
                  {
                    "line": 423,
                    "text": "يرجى الرجوع إلى دليل الإجراءات المنشور"
                  },
                  {
                    "line": 424,
                    "text": "المقيم الضريبي وشهادة الموطن الضريبي | TPGTR 1 <https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf>"
                  },
                  {
                    "line": 425,
                    "text": "المستندات اللازمة للتقدم بطلب شهادة الموطن الضريبي لأغراض أخرى غير تطبيق اتفاقية تجنب الازدواج الضريبي"
                  },
                  {
                    "line": 426,
                    "text": "شخص طبيعي:"
                  },
                  {
                    "line": 427,
                    "text": "الحالة 1 – 183 يومًا أو أكثر:"
                  },
                  {
                    "line": 428,
                    "text": "- الهوية الإماراتية أو جواز السفر مع تقرير دخول وخروج من الهيئة الاتحادية للهوية والجنسية أو جهة حكومية مختصة محلية"
                  },
                  {
                    "line": 429,
                    "text": "الحالة 2 – من 90 إلى 182 يومًا:"
                  },
                  {
                    "line": 430,
                    "text": "- الهوية الإماراتية وجواز السفر مع تقرير رسمي للدخول والخروج،"
                  },
                  {
                    "line": 431,
                    "text": "- إثبات التوظيف / العمل في دولة الإمارات أو وجود محل إقامة دائم في الدولة."
                  },
                  {
                    "line": 432,
                    "text": "الحالة 3 – محل الإقامة الرئيسي ومركز المصالح:"
                  },
                  {
                    "line": 433,
                    "text": "- الهوية الإماراتية وجواز السفر مع تقرير رسمي للدخول والخروج،"
                  },
                  {
                    "line": 434,
                    "text": "- إثبات المصالح المالية والشخصية في دولة الإمارات،"
                  },
                  {
                    "line": 435,
                    "text": "- إثبات محل الإقامة المعتاد أو الرئيسي في الدولة،"
                  },
                  {
                    "line": 436,
                    "text": "- وإثبات مصدر الدخل، إن وجد."
                  },
                  {
                    "line": 437,
                    "text": "شخص اعتباري:"
                  },
                  {
                    "line": 438,
                    "text": "- رخصة سارية وعقد إيجار"
                  },
                  {
                    "line": 439,
                    "text": "- شهادة التأسيس"
                  },
                  {
                    "line": 440,
                    "text": "- رقم التسجيل الضريبي لضريبة الشركات في دولة الإمارات (إن وجد)"
                  },
                  {
                    "line": 441,
                    "text": "- عقد التأسيس"
                  },
                  {
                    "line": 442,
                    "text": "- الهوية الإماراتية وجواز السفر المفوّض بالتوقيع مع إثبات التفويض"
                  },
                  {
                    "line": 443,
                    "text": "- وإثبات الإدارة والسيطرة الفعلية في دولة الإمارات، حيثما ينطبق."
                  },
                  {
                    "line": 444,
                    "text": "المستندات اللازمة للتقدم بطلب شهادة الموطن الضريبي لأغراض اتفاقية تجنب ازدواج ضريبي"
                  },
                  {
                    "line": 445,
                    "text": "شخص طبيعي:"
                  },
                  {
                    "line": 446,
                    "text": "- الهوية الإماراتية أو جواز السفر مع تقرير رسمي للدخول والخروج؛"
                  },
                  {
                    "line": 447,
                    "text": "- إثبات الدخل أو الراتب في دولة الإمارات، إن وجد. كما يجب على مقدم الطلب تقديم أي مستندات إضافية مطلوبة وفقًا لاتفاقية تجنب الازدواج الضريبي ذات الصلة. وفي حال أشارت الاتفاقية إلى"
                  },
                  {
                    "line": 448,
                    "text": "قواعد الإقامة الضريبية في دولة الإمارات، فيجب أيضًا استيفاء متطلبات الإقامة الضريبية المعمول بها في الدولة."
                  },
                  {
                    "line": 449,
                    "text": "شخص اعتباري:"
                  },
                  {
                    "line": 450,
                    "text": "- رخصة سارية وعقد إيجار،"
                  },
                  {
                    "line": 451,
                    "text": "- رقم التسجيل الضريبي لضريبة الشركات في دولة الإمارات (إن وجد)،"
                  },
                  {
                    "line": 452,
                    "text": "- شهادة التأسيس،"
                  },
                  {
                    "line": 453,
                    "text": "- عقد التأسيس المصدّق،"
                  },
                  {
                    "line": 454,
                    "text": "- الهوية الإماراتية وجواز السفر للمفوّض بالتوقيع مع إثبات التفويض،"
                  },
                  {
                    "line": 455,
                    "text": "- وإثبات الإدارة والسيطرة الفعلية في دولة الإمارات، حيثما ينطبق."
                  },
                  {
                    "line": 456,
                    "text": "شهادات الأنشطة التجارية:"
                  },
                  {
                    "line": 457,
                    "text": "- رقم تسجيل ضريبة القيمة المضافة (يجب أن يكون لدى مقدم الطلب رقم تسجيل ضريبي نشط)"
                  },
                  {
                    "line": 458,
                    "text": "- خطاب طلب صادر عن مقدم الطلب للحصول على شهادة الأنشطة التجارية"
                  },
                  {
                    "line": 459,
                    "text": "ملاحظة 1: قد تختلف الأهلية والمستندات الإضافية المطلوبة حسب أحكام الإقامة الواردة في اتفاقية تجنب الازدواج الضريبي ذات الصلة."
                  },
                  {
                    "line": 460,
                    "text": "ملاحظة 2: في حالة طلب الشهادة بموجب الاتفاقية (شخص طبيعي)، يُعد جواز السفر إلزاميًا لإصدار شهادة الاتفاقية."
                  },
                  {
                    "line": 461,
                    "text": "لوحة معلومات المعاهدات الدولية: https://mof.gov.ae/ar/open-data/international-treaties-dashboard/ <https://mof.gov.ae/ar/open-data/international-treaties-dashboard/>"
                  },
                  {
                    "line": 462,
                    "text": "صفحة التحقق من الشهادة: https://trc.tax.gov.ae/ar/certificate-requests/VFJDLTk3MjQxLTIwMjY=/verification"
                  },
                  {
                    "line": 463,
                    "text": "<https://trc.tax.gov.ae/ar/certificate-requests/VFJDLTk3MjQxLTIwMjY=/verification>"
                  },
                  {
                    "line": 464,
                    "text": "الإجراءات والخطوات"
                  },
                  {
                    "line": 465,
                    "text": "الخطوة 1: الدخول نظام إمارات تاكس <https://trc.tax.gov.ae/ar/Account/Login>"
                  },
                  {
                    "line": 466,
                    "text": "الخطوة 2: إنشاء حساب."
                  },
                  {
                    "line": 467,
                    "text": "يمكنك استخدام حساب حالي على إمارات تاكس، أو إنشاء حساب جديد، أو ربط الحساب القديم المرتبط ببوابة شهادة الموطن الضريبي السابقة."
                  },
                  {
                    "line": 468,
                    "text": "الخطوة 3: بعد تسجيل الدخول، اختر \"خدمات أخرى\" ثم حدد \"شهادة الموطن الضريبي\"."
                  },
                  {
                    "line": 469,
                    "text": "الخطوة 4: حدد \"شهادة الموطن الضريبي\"."
                  },
                  {
                    "line": 470,
                    "text": "الخطوة 5: إذا كان متاحًا/قابلًا للتطبيق، حدد رقم التسجيل الضريبي (\"TRN\") لضريبة الشركات الخاص بمقدم الطلب."
                  },
                  {
                    "line": 471,
                    "text": "إذا لم يكن لمقدم الطلب رقم تسجيل ضريبي للشركات، فاختر الخيار الأخير \"لا يوجد رقم تسجيل ضريبي\". ومع ذلك، إذا كنت تتقدم بطلب للحصول على شهادة الموطن الضريبي لأغراض اتفاقية تنجب"
                  },
                  {
                    "line": 472,
                    "text": "الازدواج الضريبي، فقد تشترط الدولة المتعاقدة الأخرى أن تكون مسجلاً في ضريبة الشركات في دولة الإمارات العربية المتحدة."
                  },
                  {
                    "line": 473,
                    "text": "إن توفير رقم التسجيل الضريبي لضريبة الشركات يؤدي إلى خفض رسوم الطلب، كما يتيح لمقدم الطلب تعبئة تفاصيل الطلب تلقائيًا"
                  },
                  {
                    "line": 474,
                    "text": "الخطوة 6: حدد نوع شهادة الموطن الضريبي المطلوبة."
                  },
                  {
                    "line": 475,
                    "text": "سيكون ذلك إما لأغراض اتفاقية الازدواج الضريبي أو غير ذلك. بالنسبة للمتقدمين بطلب شهادة بموجب اتفاقية تجنب الازدواج الضريبي يجب اختيار الدولة الأخرى المعنية أولًا"
                  },
                  {
                    "line": 476,
                    "text": "الخطوة 7: أكمل الحقول المتبقية وقم بتحميل المستندات الداعمة."
                  },
                  {
                    "line": 477,
                    "text": "وسيتضمن ذلك القدرة على طلب الشهادات المطبوعة وطلب من الهيئة الاتحادية للضرائب التصديق على نموذج دولي."
                  },
                  {
                    "line": 478,
                    "text": "الخطوة 8: دفع رسوم الطلب الكاملة ورسوم المراجعة."
                  },
                  {
                    "line": 479,
                    "text": "الخطوة 9: تقديم الطلب."
                  },
                  {
                    "line": 480,
                    "text": "الخطوة 10: تحميل الشهادة."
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
    "input_tokens": 31508,
    "output_tokens": 91,
    "total_tokens": 31599,
    "provider_total_tokens": 31599,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24352,
    "cache_write_input_tokens": 7155
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.540077599000142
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
              "document_id": "AE-FTA-CERTIFICATES",
              "max_lines": 103,
              "start_line": 481
            },
            "name": "read_document",
            "toolUseId": "tooluse_vGdPv8fZAVtKhLVUUTphel",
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
        "inputTokens": 7155,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24352,
    "cacheReadInputTokens": 24352,
    "cacheWriteInputTokenCount": 7155,
    "cacheWriteInputTokens": 7155,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 31599
  },
  "metrics": {
    "latencyMs": 1494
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
            "document_id": "AE-FTA-CERTIFICATES",
            "max_lines": 103,
            "start_line": 481
          },
          "name": "read_document",
          "toolUseId": "tooluse_vGdPv8fZAVtKhLVUUTphel",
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
          "toolUseId": "tooluse_vGdPv8fZAVtKhLVUUTphel",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-CERTIFICATES",
                  "title": "إصدار شهادات الموطن الضريبي والأنشطة التجارية",
                  "url": "https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:07:31.311604+00:00",
                  "sha256": "2718549ef8b9a27363fb044c7357d7e44c44082d2f9f87d57ae7e25489b18e9c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    583
                  ]
                },
                "page": 1,
                "total_lines": 583,
                "start_line": 481,
                "end_line": 583,
                "next_line": null,
                "lines": [
                  {
                    "line": 481,
                    "text": "بمجرد الموافقة على الطلب، سيتم عرض أيقونة التحميل للطلب المحدد من منصة شهادة الموطن الضريبي، حيث يمكن لمقدم الطلب الضغط على تحميل شهادة الموطن الضريبي الرقمية."
                  },
                  {
                    "line": 482,
                    "text": "سيتم أيضًا إرسال شهادة الموطن الضريبي إلى البريد الإلكتروني المسجل."
                  },
                  {
                    "line": 483,
                    "text": "في حالة تم طلب شهادة مطبوعة، سيتم تسليمها عن طريق البريد."
                  },
                  {
                    "line": 484,
                    "text": "أسئلة متكررة"
                  },
                  {
                    "line": 485,
                    "text": "1. كيف يتم الحصول على شهادة الموطن الضريبي؟"
                  },
                  {
                    "line": 486,
                    "text": "بمجرد الموافقة على الطلب، يمكن تحميل شهادة الموطن الضريبي من إمارات تاكس عبر منصة أو صفحة خدمة شهادة الموطن الضريبي."
                  },
                  {
                    "line": 487,
                    "text": "2. ما هي الفترة التي تغطيها شهادة الموطن الضريبي؟"
                  },
                  {
                    "line": 488,
                    "text": "تغطي شهادة الموطن الضريبي فترة ضريبية أو أي فترة أخرى مدتها 12 شهرًا يختارها مقدم الطلب. إذا تم اختيار فترة ضريبية، فلا يمكن أن تكون إلا الفترة الضريبية الحالية أو فترة ضريبية"
                  },
                  {
                    "line": 489,
                    "text": "سابقة."
                  },
                  {
                    "line": 490,
                    "text": "ومع ذلك، لا يمكن الحصول على شهادة الموطن الضريبي لفترة مستقبلية (أي لفترة ضريبية أو فترة (12) اثني عشر شهرًا لم تبدأ بعد)، أو لفترة تتجاوز (12) اثني عشر شهرًا."
                  },
                  {
                    "line": 491,
                    "text": "3. كيف يمكنني الحصول على نموذج دولي مختوم / مصدق عليه؟"
                  },
                  {
                    "line": 492,
                    "text": "يمكن للهيئة الاتحادية للضرائب، بناءً على الطلب، ختم النماذج المقدمة من هيئات قضائية أخرى. يتم تضمين تكلفة ذلك في رسوم معالجة شهادة الموطن الضريبي."
                  },
                  {
                    "line": 493,
                    "text": "يجب تعبئة النموذج الدولي بشكل صحيح (ولا يمكن للهيئة الاتحادية للضرائب تعبئته نيابة عن مقدم الطلب والتوقيع عليه بشكل صحيح (وختمه بالنسبة للشخص الاعتباري المتقدم) من قبل مقدم الطلب"
                  },
                  {
                    "line": 494,
                    "text": "قبل تقديمه إلى الهيئة الاتحادية للضرائب. يجب أن يغطي أيضًا نفس فترة (12) اثني عشر شهرًا والبلد مثل شهادة الموطن الضريبي ذات الصلة لمقدم الطلب. في حالات الشخص الاعتباري، يلزم أيضًا"
                  },
                  {
                    "line": 495,
                    "text": "ختم من قبل المفوض بالتوقيع."
                  },
                  {
                    "line": 496,
                    "text": "يمكن إرفاق نموذج دولي إلكترونياً أو نسخة ممسوحة ضوئيًا مع الطلب عبر بوابة شهادة الموطن الضريبي وسيتم إعادته من خلال الطلب مع التوقيع المطلوب."
                  },
                  {
                    "line": 497,
                    "text": "إذا تم طلب نموذج دولي مطبوع، فيجب على مقدم الطلب إرسال النموذج عبر خدمة البريد إلى الهيئة الاتحادية للضرائب. وبمجرد ختم النموذج الدولي، سيتم إرساله بالبريد إلى مقدم الطلب، بشرط"
                  },
                  {
                    "line": 498,
                    "text": "تحمّل مقدم الطلب الرسوم. وبدلاً من ذلك، يمكن لمقدم الطلب استلامه شخصيًا من مكتب الهيئة الاتحادية للضرائب ذي الصلة."
                  },
                  {
                    "line": 499,
                    "text": "4. لماذا يمكن للهيئة الاتحادية للضرائب رفض طلب ختم / إثبات النموذج في حال كان الدولي؟"
                  },
                  {
                    "line": 500,
                    "text": "لم يتم طلب ختم النموذج الدولي ضمن الطلب المقدم."
                  },
                  {
                    "line": 501,
                    "text": "لم يتم تعبئة النموذج الدولي بشكل صحيح، أو لم يتم استكماله بالكامل أو لم يتم توقيعه (وختمه) بشكل صحيح من قبل مقدم الطلب."
                  },
                  {
                    "line": 502,
                    "text": "لم تستلم الهيئة الاتحادية للضرائب النموذج الدولي."
                  },
                  {
                    "line": 503,
                    "text": "الفترة في النموذج لا تتطابق مع الفترة المحددة في طلب شهادة الموطن الضريبي ذات الصلة."
                  },
                  {
                    "line": 504,
                    "text": "الدولة المذكورة في النموذج الدولي لا تتطابق مع الدولة المذكورة في طلب شهادة الموطن الضريبي."
                  },
                  {
                    "line": 505,
                    "text": "5. كيف يحصل المتقدم على شهادة الموطن الضريبي؟"
                  },
                  {
                    "line": 506,
                    "text": "في حال قيام مقدم الطلب بدفع الرسوم وموافقة الهيئة الاتحادية للضرائب على الطلب، سيتم إرسال شهادة الموطن الضريبي الرقمي إلى البريد الإلكتروني المسجل، كما يمكن تحميلها أيضاً من منصة"
                  },
                  {
                    "line": 507,
                    "text": "شهادة الموطن الضريبي على إمارات تاكس."
                  },
                  {
                    "line": 508,
                    "text": "إذا طلب مقدم الطلب شهادة مطبوعة، فسيتم تسليمها عن طريق البريد. وتطبق رسوم إضافية (250 درهمًا إماراتيًا) لكل نسخة مطبوعة."
                  },
                  {
                    "line": 509,
                    "text": "سيتم استخدام العنوان المقدم في الطلب لتسليم النسخة المطبوعة. إذا كان عنوان التسليم مختلفاً، فيجب تقديم ذلك عند استكمال نموذج الطلب. يتوفر التوصيل فقط إلى عناوين داخل دولة الإمارات"
                  },
                  {
                    "line": 510,
                    "text": "العربية المتحدة."
                  },
                  {
                    "line": 511,
                    "text": "6. هل يمكنني التقدم بطلب للحصول على شهادة الموطن الضريبي لفترة 12 شهرًا لم تنته بعد؟"
                  },
                  {
                    "line": 512,
                    "text": "نعم، ولكن يختلف المعيار حسب مقدم الطلب:"
                  },
                  {
                    "line": 513,
                    "text": "الشخص الاعتباري: بعد (3) ثلاثة أشهر من بدء الفترة."
                  },
                  {
                    "line": 514,
                    "text": "الشخص الطبيعي: بمجرد استيفاء معايير الموطن الضريبي."
                  },
                  {
                    "line": 515,
                    "text": "الكيانات الحكومية والكيانات الخاضعة لسيطرة الحكومة: بعد (1) يوم واحد من بدأ الفترة."
                  },
                  {
                    "line": 516,
                    "text": "7. ما هو أقرب موعد يمكنني فيه التقدم بطلب للحصول على شهادة الموطن الضريبي لشركة حديثة التأسيس أو منشأة حديثاً"
                  },
                  {
                    "line": 517,
                    "text": "يجب أن تكون الشركة قد تأسست لمدة 12 شهرًا قبل أن تكون مؤهلة للتقدم بطلب الحصول على شهادة الموطن الضريبي."
                  },
                  {
                    "line": 518,
                    "text": "8. ما هي فترة صلاحية شهادة الأنشطة التجارية؟"
                  },
                  {
                    "line": 519,
                    "text": "تسري الشهدة مدة عام واحد من التاريخ الذي يحدده مقدم الطلب"
                  },
                  {
                    "line": 520,
                    "text": "9. أين يمكنني العثور على قائمة المعاهدات المتعلقة باتفاقيات تجنب الازدواج الضريبي؟"
                  },
                  {
                    "line": 521,
                    "text": "يمكنك الاطلاع على قائمة المعاهدات وتفاصيلها والوثائق ذات الصلة على موقع وزارة المالية الإلكتروني، في الصفحة التالية: لوحة معلومات المعاهدات الدولية"
                  },
                  {
                    "line": 522,
                    "text": "<https://mof.gov.ae/ar/open-data/international-treaties-dashboard/>."
                  },
                  {
                    "line": 523,
                    "text": "10. كيف يمكنني التحقق من صحة شهادة الموطن الضريبي؟"
                  },
                  {
                    "line": 524,
                    "text": "للتحقق من شهادة الموطن الضريبي يرجى زيارة صفحة صفحة التحقق من الشهادة <https://trc.tax.gov.ae/ar/certificate-requests/VFJDLTk3MjQxLTIwMjY=/verification>."
                  },
                  {
                    "line": 525,
                    "text": "أو مسح الباركود الموجود على الشهادة للوصول للصفحة ذاتها والتحقق من الشهادة."
                  },
                  {
                    "line": 526,
                    "text": "الشروط والأحكام"
                  },
                  {
                    "line": 527,
                    "text": "يجب أن يكون مقدم الطلب شخص اعتبارياً ويتقدم بطلب للحصول على شهادة الموطن الضريبي قد تم تأسيسه بالفعل لمدة 12 شهرًا على الأقل."
                  },
                  {
                    "line": 528,
                    "text": "سيتم إصدار شهادة الموطن الضريبي لأغراض اتفاقية الازدواج الضريبي بناءً على القرار الوزاري رقم 247 لسنة 2023 بشأن إصدار شهادة الموطن الضريبي لأغراض الاتفاقيات الدولية."
                  },
                  {
                    "line": 529,
                    "text": "يجب على مقدم الطلب، إذا كان شخصًا اعتباريًا ويتقدم بطلب للحصول على شهادة الموطن الضريبي لأغراض غير متعلقة بتطبيق اتفاقية الازدواج الضريبي، استيفاء المعايير المنصوص عليها في قرار"
                  },
                  {
                    "line": 530,
                    "text": "مجلس الوزراء رقم (85) لسنة 2022 للفترة ذات الصلة البالغة 12 شهرًا."
                  },
                  {
                    "line": 531,
                    "text": "يجب على مقدم الطلب، إذا كان شخصًا طبيعيًا ويتقدم بطلب للحصول على شهادة الموطن الضريبي لأغراض غير متعلقة بتطبيق اتفاقية الازدواج الضريبي، استيفاء المعايير المنصوص عليها في قرار مجلس"
                  },
                  {
                    "line": 532,
                    "text": "الوزراء رقم (85) لسنة 2022 للفترة ذات الصلة البالغة 12 شهرًا، وذلك مع مراعاة القرار الوزاري رقم (27) لسنة 2023 بشأن تنفيذ بعض أحكام قرار مجلس الوزراء رقم (85) لسنة 2022 بشأن تحديد"
                  },
                  {
                    "line": 533,
                    "text": "الموطن الضريبي."
                  },
                  {
                    "line": 534,
                    "text": "لا تُعد فروع الشركات الأجنبية والشركات الخارجية (Offshore companies) مؤهلة، إذ لا تُعتبر مؤسسة داخل دولة الإمارات العربية المتحدة."
                  },
                  {
                    "line": 535,
                    "text": "لا تغطي شهادة الموطن الضريبي أي فترة تلي تاريخ بدء السنة المالية المختار؛ وينطبق ذلك على الشهادات المخصصة لأغراض الاتفاقيات الضريبية وتلك المخصصة للأغراض المحلية على حد سواء."
                  },
                  {
                    "line": 536,
                    "text": "للحصول على شهادة الأنشطة التجارية، يجب أن يكون الشخص الاعتباري مسجلاً لغايات ضريبة القيمة المضافة (وأن يكون لديه رقم تسجيل ضريبي نشط)."
                  },
                  {
                    "line": 537,
                    "text": "عودة <javascript:goback();>"
                  },
                  {
                    "line": 538,
                    "text": "هل وجدت هذا المحتوى مفيدًا؟"
                  },
                  {
                    "line": 539,
                    "text": "يمكنك مساعدتنا على التحسين من خلال تقديم تعليقاتك حول تجربتك."
                  },
                  {
                    "line": 540,
                    "text": "نعم"
                  },
                  {
                    "line": 541,
                    "text": "لا"
                  },
                  {
                    "line": 542,
                    "text": "آخر تحديث للصفحة : الخميس, أكتوبر 22,2026"
                  },
                  {
                    "line": 543,
                    "text": "عدد الزيارات : 71454 زيارة"
                  },
                  {
                    "line": 544,
                    "text": "روابط مفيدة"
                  },
                  {
                    "line": 545,
                    "text": "الفوترة الإلكترونية <https://tax.gov.ae/ar/content/uae.einvoicing.aspx>"
                  },
                  {
                    "line": 546,
                    "text": "موفق <https://tax.gov.ae/ar/muwafaq.aspx>"
                  },
                  {
                    "line": 547,
                    "text": "رقيب <https://tax.gov.ae/en/whistleblowing.form.aspx>"
                  },
                  {
                    "line": 548,
                    "text": "المركز الاعلامي <https://tax.gov.ae/ar/media.centre.aspx>"
                  },
                  {
                    "line": 549,
                    "text": "أخبار <https://tax.gov.ae/ar/media.centre/news.aspx>"
                  },
                  {
                    "line": 550,
                    "text": "المشاركة الرقمية <https://tax.gov.ae/ar/eparticipation.aspx>"
                  },
                  {
                    "line": 551,
                    "text": "تشريعات الإمارات العربية المتحدة <https://uaelegislation.gov.ae/ar>"
                  },
                  {
                    "line": 552,
                    "text": "شركات التحصيل المعتمدة <https://tax.gov.ae/ar/content/accredited.collection.agencies.aspx>"
                  },
                  {
                    "line": 553,
                    "text": "عن الهيئة"
                  },
                  {
                    "line": 554,
                    "text": "الوظائف <https://tax.gov.ae/ar/careers.aspx>"
                  },
                  {
                    "line": 555,
                    "text": "التطبيقات الذكية <https://tax.gov.ae/ar/about.fta/smart.applications.aspx>"
                  },
                  {
                    "line": 556,
                    "text": "عن الهيئة <https://tax.gov.ae/ar/about.fta.aspx>"
                  },
                  {
                    "line": 557,
                    "text": "لبيه <https://tax.gov.ae/ar/about.fta/labaih.aspx>"
                  },
                  {
                    "line": 558,
                    "text": "ميثاق دافع الضريبة <https://tax.gov.ae/ar/about.fta/taxpayer.charter.aspx>"
                  },
                  {
                    "line": 559,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 560,
                    "text": "سياسة الشكاوى <https://tax.gov.ae/ar/content/complaints.policy.aspx>"
                  },
                  {
                    "line": 561,
                    "text": "خريطة الموقع <https://tax.gov.ae/ar/ftasitemap.aspx>"
                  },
                  {
                    "line": 562,
                    "text": "حل النزاعات الضريبية <https://tax.gov.ae/ar/tax.dispute.resolution.aspx>"
                  },
                  {
                    "line": 563,
                    "text": "قائمة المصطلحات <https://tax.gov.ae/ar/content/glossary.aspx>"
                  },
                  {
                    "line": 564,
                    "text": "مركز المعرفة <https://tax.gov.ae/ar/about.fta/knowledge.Center.Page.aspx>"
                  },
                  {
                    "line": 565,
                    "text": "الأسئلة الشائعة <https://tax.gov.ae/ar/faq.aspx>"
                  },
                  {
                    "line": 566,
                    "text": "سياسة الوصول <https://tax.gov.ae/ar/content/accessibility.policy.aspx>"
                  },
                  {
                    "line": 567,
                    "text": "إتصل بنا <https://tax.gov.ae/ar/contact.us.aspx>"
                  },
                  {
                    "line": 568,
                    "text": "عن الموقع"
                  },
                  {
                    "line": 569,
                    "text": "بيان النفاذية الرقمية <https://tax.gov.ae/ar/content/accessibility.policy.aspx>"
                  },
                  {
                    "line": 570,
                    "text": "إخلاء مسؤولية <https://tax.gov.ae/ar/content/disclaimer.aspx>"
                  },
                  {
                    "line": 571,
                    "text": "سياسة الخصوصية <https://tax.gov.ae/ar/content/privacy.policy.aspx>"
                  },
                  {
                    "line": 572,
                    "text": "الشروط والأحكام <https://tax.gov.ae/ar/content/terms.conditions.aspx>"
                  },
                  {
                    "line": 573,
                    "text": "[image: Tawasul] https://tax.gov.ae/datafolder/Images/2026/tawasul.png <https://171.ae/ar>"
                  },
                  {
                    "line": 574,
                    "text": "171 04-7771777"
                  },
                  {
                    "line": 575,
                    "text": "رقم المجاني: 80082923 <tel:80082923>"
                  },
                  {
                    "line": 576,
                    "text": "حقوق الطبع والنشر © 2026 هيئة الضرائب الاتحادية جميع الحقوق محفوظة تاريخ آخر تحديث: نوفمبر 06 2026 الساعة‎ 16:31 - مجموع الزوار 46244272"
                  },
                  {
                    "line": 577,
                    "text": "تابعونا على:"
                  },
                  {
                    "line": 578,
                    "text": "<https://www.youtube.com/channel/UCgBXwwAIAHrHjK-XwWJU1VA/videos>"
                  },
                  {
                    "line": 579,
                    "text": "<https://twitter.com/uaetax>"
                  },
                  {
                    "line": 580,
                    "text": "<https://www.linkedin.com/company/federal-tax-authority>"
                  },
                  {
                    "line": 581,
                    "text": "<https://www.instagram.com/uaetax/>"
                  },
                  {
                    "line": 582,
                    "text": "<https://www.facebook.com/Theuaetaxes/>"
                  },
                  {
                    "line": 583,
                    "text": "AI -Search <https://ask.u.ae/ar/>"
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37497,
    "output_tokens": 141,
    "total_tokens": 37638,
    "provider_total_tokens": 37638,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31507,
    "cache_write_input_tokens": 5989
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.057251438000094
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز — حصلت على كامل بيانات بطاقة الخدمة. الآن أقرأ الدليل TPGTR1."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 35,
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZQd7Hli4rFdkXv6oSnXW2o",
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
        "inputTokens": 5989,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31507,
    "cacheReadInputTokens": 31507,
    "cacheWriteInputTokenCount": 5989,
    "cacheWriteInputTokens": 5989,
    "inputTokens": 1,
    "outputTokens": 141,
    "serverToolUsage": {},
    "totalTokens": 37638
  },
  "metrics": {
    "latencyMs": 2159
  }
}
```

### Model text, verbatim

ممتاز — حصلت على كامل بيانات بطاقة الخدمة. الآن أقرأ الدليل TPGTR1.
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
        "text": "ممتاز — حصلت على كامل بيانات بطاقة الخدمة. الآن أقرأ الدليل TPGTR1."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 35,
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZQd7Hli4rFdkXv6oSnXW2o",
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
          "toolUseId": "tooluse_ZQd7Hli4rFdkXv6oSnXW2o",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 1,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المقيم الضريبي وشهادة الموطن"
                  },
                  {
                    "line": 2,
                    "text": "الضريبي"
                  },
                  {
                    "line": 3,
                    "text": "دليل اإلجراءات الضريبية | TPGTR1"
                  },
                  {
                    "line": 4,
                    "text": "أكتوبر 2024"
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
    "input_tokens": 38238,
    "output_tokens": 92,
    "total_tokens": 38330,
    "provider_total_tokens": 38330,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37496,
    "cache_write_input_tokens": 741
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1205460880009923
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "page": 2,
              "max_lines": 35
            },
            "name": "read_document",
            "toolUseId": "tooluse_Prwd9KHnOUtCirE3m6nLzk",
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
        "inputTokens": 741,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37496,
    "cacheReadInputTokens": 37496,
    "cacheWriteInputTokenCount": 741,
    "cacheWriteInputTokens": 741,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 38330
  },
  "metrics": {
    "latencyMs": 1185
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "page": 2,
            "max_lines": 35
          },
          "name": "read_document",
          "toolUseId": "tooluse_Prwd9KHnOUtCirE3m6nLzk",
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
          "toolUseId": "tooluse_Prwd9KHnOUtCirE3m6nLzk",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 2,
                "total_lines": 35,
                "start_line": 1,
                "end_line": 35,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قائمة المحتويات"
                  },
                  {
                    "line": 2,
                    "text": "1 ............................................................................................................              قائمة المصطلحات        .1"
                  },
                  {
                    "line": 3,
                    "text": "5 ............................................................................................................                          المقدّمة   .2"
                  },
                  {
                    "line": 4,
                    "text": "2.1لمحة عا ّمة 5 ...................................................................................................................."
                  },
                  {
                    "line": 5,
                    "text": "2.2الهدف من هذا الدليل5 .........................................................................................................."
                  },
                  {
                    "line": 6,
                    "text": "َ 2.3م ْن الذي تجب عليه قراءة هذا الدليل؟ 5 ......................................................................................."
                  },
                  {
                    "line": 7,
                    "text": "2.4كيفية استخدام هذا الدليل 5 ......................................................................................................"
                  },
                  {
                    "line": 8,
                    "text": "2.5المراجع التشريعية 6 ............................................................................................................"
                  },
                  {
                    "line": 9,
                    "text": "2.6حالة الدليل 7 ...................................................................................................................."
                  },
                  {
                    "line": 10,
                    "text": "مفهوم اإلقامة الضريبية 8 ...........................................................................................................               .3"
                  },
                  {
                    "line": 11,
                    "text": "9 ..............................................................................          الشخص المقيم بموجب قانون ضريبة الشركات                   .4"
                  },
                  {
                    "line": 12,
                    "text": "4.1الشخص المقيم الذي يكون شخصا ً اعتباريا ً9 .................................................................................."
                  },
                  {
                    "line": 13,
                    "text": "4.1.1الشخص االعتباري الذي تم تأسيسه أو إنشاؤه في الدولة10 ...................................................................."
                  },
                  {
                    "line": 14,
                    "text": "4.1.2المناطق الحرة12 ......................................................................................................................."
                  },
                  {
                    "line": 15,
                    "text": "4.1.3األشخاص المعفيون 12 ................................................................................................................"
                  },
                  {
                    "line": 16,
                    "text": "4.1.4اإلدارة والتحكم الفعّال 12 ............................................................................................................."
                  },
                  {
                    "line": 17,
                    "text": "4.1.5معايير تحديد الشخص الذي يتخذ القرارات اإلدارية والتجارية األساسية 14 ................................................"
                  },
                  {
                    "line": 18,
                    "text": "4.1.6المكان الذي يتم فيه اتخاذ القرارات اإلدارية والتجارية الرئيسية17 ..........................................................."
                  },
                  {
                    "line": 19,
                    "text": "4.1.7الدخل الخاضع لضريبة الشركات 22 ..............................................................................................."
                  },
                  {
                    "line": 20,
                    "text": "4.1.8الدخل الذي يتلقاه شخص مقيم اعتباري من مصادر أجنبية 22 ................................................................."
                  },
                  {
                    "line": 21,
                    "text": "4.2الشخص المقيم الذي يكون شخصا ً طبيعيا ً 24 ................................................................................."
                  },
                  {
                    "line": 22,
                    "text": "26 ................................................................            اإلقامة الضريبية بموجب القانون المحلي لدولة اإلمارات                .5"
                  },
                  {
                    "line": 23,
                    "text": "5.1الشخص االعتباري الذي يكون مقيما ً ضريبيا ً بموجب القانون المحلي لدولة اإلمارات 26 .................................."
                  },
                  {
                    "line": 24,
                    "text": "5.1.1الشخص االعتباري الذي تم تأسيسه أو تشكيله أو االعتراف به في الدولة 26 ..............................................."
                  },
                  {
                    "line": 25,
                    "text": "5.1.2األشخاص االعتباريين الذين يُعدوا مقيمين ضريبيا ً بموجب قوانين ضريبية أخرى في الدولة 27 ....................."
                  },
                  {
                    "line": 26,
                    "text": "5.1.3اإلقامة الضريبية للشركات األجنبية التي لديها فروع في دولة اإلمارات 28 ..............................................."
                  },
                  {
                    "line": 27,
                    "text": "5.1.4اإلقامة الضريبية لألشخاص المعفيين 28 ........................................................................................."
                  },
                  {
                    "line": 28,
                    "text": "5.2الشخص الطبيعي الذي يكون مقيما ً ضريبيا َ بموجب القانون المحلي للدولة 29 .............................................."
                  },
                  {
                    "line": 29,
                    "text": "5.2.1اختبار تواجد الشخص فعليا ً لمدة  183يوم أو أكثر31 ........................................................................"
                  },
                  {
                    "line": 30,
                    "text": "5.2.2اختبار تواجد الشخص فعليا ً لمدة  90يوم أو أكثر 32 .........................................................................."
                  },
                  {
                    "line": 31,
                    "text": "5.2.3الظروف االستثنائية التي تؤدي إلى التواجد الفعلي 35 ........................................................................."
                  },
                  {
                    "line": 32,
                    "text": "5.2.4اختبار مكان اإلقامة المعتاد أو األساسي ومركز المصالح المالية والشخصية 36 ........................................."
                  },
                  {
                    "line": 33,
                    "text": "39 ............................ ................................           اإلقامة الضريبية بموجب اتفاقيات تجنب االزدواج الضريبي                   .6"
                  },
                  {
                    "line": 34,
                    "text": "األشخاص االعتباريون الذين يت ّم اعتبارهم مقيمين ضريبيا ً بموجب اتفاقيات تجنب االزدواج الضريبي 39 .............                              6.1"
                  },
                  {
                    "line": 35,
                    "text": "1                                                            دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
    "input_tokens": 40430,
    "output_tokens": 87,
    "total_tokens": 40517,
    "provider_total_tokens": 40517,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38237,
    "cache_write_input_tokens": 2192
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.440553235999687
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "رسوم تقديم الطلب درهم"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_eoBmwYCo2KP7wGdq8KvBJT",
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
        "inputTokens": 2192,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38237,
    "cacheReadInputTokens": 38237,
    "cacheWriteInputTokenCount": 2192,
    "cacheWriteInputTokens": 2192,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 40517
  },
  "metrics": {
    "latencyMs": 1370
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "رسوم تقديم الطلب درهم"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_eoBmwYCo2KP7wGdq8KvBJT",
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
          "toolUseId": "tooluse_eoBmwYCo2KP7wGdq8KvBJT",
          "content": [
            {
              "json": {
                "query": "رسوم تقديم الطلب درهم",
                "normalized_terms": [
                  "رسوم",
                  "تقديم",
                  "الطلب",
                  "درهم"
                ],
                "offset": 0,
                "total_matches": 2,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "ذات الصلة (كتجديد الرخصة أو جواز سفر على سبيل المثال)."
                      },
                      {
                        "line": 18,
                        "text": "في حال طلب مق ّدم الطلب نسخا ً مطبوعة من الشهادة ،سيستغرق رد الهيئة  5أيام عمل من تاريخ إتمام سداد رسوم الشهادة."
                      },
                      {
                        "line": 19,
                        "text": "ترسل الهيئة الشهادة المطبوعة إلى عناوين داخل الدولة فقط ،وتكون تكلفة هذه الخدمة متضمنة في رسوم طلب نسخة"
                      },
                      {
                        "line": 20,
                        "text": "مطبوعة من الشهادة."
                      },
                      {
                        "line": 21,
                        "text": "7.7الرسوم"
                      },
                      {
                        "line": 22,
                        "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                      },
                      {
                        "line": 23,
                        "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                      },
                      {
                        "line": 24,
                        "text": "معالجة الطلب كما يأتي:"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 21,
                    "end_line": 27,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 21,
                        "text": "7.7الرسوم"
                      },
                      {
                        "line": 22,
                        "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                      },
                      {
                        "line": 23,
                        "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                      },
                      {
                        "line": 24,
                        "text": "معالجة الطلب كما يأتي:"
                      },
                      {
                        "line": 25,
                        "text": "500درهم                         مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة"
                      },
                      {
                        "line": 26,
                        "text": "(مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)."
                      },
                      {
                        "line": 27,
                        "text": "50                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42371,
    "output_tokens": 92,
    "total_tokens": 42463,
    "provider_total_tokens": 42463,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40429,
    "cache_write_input_tokens": 1941
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3227461530004803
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 28,
              "page": 54
            },
            "name": "read_document",
            "toolUseId": "tooluse_PUE1ohQwXw3OItAg0S92Uy",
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
        "inputTokens": 1941,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40429,
    "cacheReadInputTokens": 40429,
    "cacheWriteInputTokenCount": 1941,
    "cacheWriteInputTokens": 1941,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 42463
  },
  "metrics": {
    "latencyMs": 1302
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 28,
            "page": 54
          },
          "name": "read_document",
          "toolUseId": "tooluse_PUE1ohQwXw3OItAg0S92Uy",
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
          "toolUseId": "tooluse_PUE1ohQwXw3OItAg0S92Uy",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 54,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "1,000درهم    مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لشخص طبيعي غير"
                  },
                  {
                    "line": 2,
                    "text": "مسجل لدى الهيئة (أشخاص طبيعيون ليس لديهم رقم تسجيل ضريبي لضريبة"
                  },
                  {
                    "line": 3,
                    "text": "الشركات)."
                  },
                  {
                    "line": 4,
                    "text": "1,750درهم   مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لشخص اعتباري غير"
                  },
                  {
                    "line": 5,
                    "text": "مسجل لدى الهيئة (أشخاص اعتباريون ليس لديهم رقم تسجيل ضريبي لضريبة"
                  },
                  {
                    "line": 6,
                    "text": "الشركات)."
                  },
                  {
                    "line": 7,
                    "text": "تضاف رسوم إضافية قدرها  250درهم لكل طلب لشهادة مطبوعة."
                  },
                  {
                    "line": 8,
                    "text": "51                      دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
    "input_tokens": 43337,
    "output_tokens": 91,
    "total_tokens": 43428,
    "provider_total_tokens": 43428,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42370,
    "cache_write_input_tokens": 966
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1666158130010444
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "أيام عمل معالجة الطلب المكتمل"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_QT4zWRQc8KPlkCNqcfhkVL",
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
        "inputTokens": 966,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42370,
    "cacheReadInputTokens": 42370,
    "cacheWriteInputTokenCount": 966,
    "cacheWriteInputTokens": 966,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 43428
  },
  "metrics": {
    "latencyMs": 1361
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "أيام عمل معالجة الطلب المكتمل"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_QT4zWRQc8KPlkCNqcfhkVL",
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
          "toolUseId": "tooluse_QT4zWRQc8KPlkCNqcfhkVL",
          "content": [
            {
              "json": {
                "query": "أيام عمل معالجة الطلب المكتمل",
                "normalized_terms": [
                  "ايام",
                  "عمل",
                  "معالجة",
                  "الطلب",
                  "المكتمل"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 43521,
    "output_tokens": 86,
    "total_tokens": 43607,
    "provider_total_tokens": 43607,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43336,
    "cache_write_input_tokens": 184
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.127974028000608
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "أيام عمل شهادة الموطن"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_DsDjmK8r4xF1YpKXHUoHu2",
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
        "inputTokens": 184,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43336,
    "cacheReadInputTokens": 43336,
    "cacheWriteInputTokenCount": 184,
    "cacheWriteInputTokens": 184,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 43607
  },
  "metrics": {
    "latencyMs": 1106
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "أيام عمل شهادة الموطن"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_DsDjmK8r4xF1YpKXHUoHu2",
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
          "toolUseId": "tooluse_DsDjmK8r4xF1YpKXHUoHu2",
          "content": [
            {
              "json": {
                "query": "أيام عمل شهادة الموطن",
                "normalized_terms": [
                  "ايام",
                  "عمل",
                  "شهادة",
                  "الموطن"
                ],
                "offset": 0,
                "total_matches": 4,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 9,
                    "end_line": 16,
                    "next_line": 17,
                    "lines": [
                      {
                        "line": 9,
                        "text": "مقدمو الطلبات بتنزيلها .يمكن للمستخدمين أن يطلبوا نسخا ً مطبوعة من شهاداتهم نظير رسوم إضافية."
                      },
                      {
                        "line": 10,
                        "text": "وتسري شهادة الموطن الضريبي على الفترة التي اختارها مق ّدم الطلب فقطّ ."
                      },
                      {
                        "line": 11,
                        "text": "لكن للهيئة سلطة سحب شهادة الموطن الضريبي"
                      },
                      {
                        "line": 12,
                        "text": "في حال وصل إلى علمها وجود معلومات غير صحيحة أو حدوث تغير في الحقائق تحول دون أن يكون مق ّدم الطلب مقيما ً"
                      },
                      {
                        "line": 13,
                        "text": "ضريبيا ً."
                      },
                      {
                        "line": 14,
                        "text": "بشكل عام ،يستغرق رد الهيئة على الطلب  10أيام عمل من تاريخ استالم الطلب كامالً .ويكون الرد على شكل موافقة أو"
                      },
                      {
                        "line": 15,
                        "text": "رفض أو طلب معلومات إضافية .في حال طلب معلومات إضافية ،يكون لدى مق ّدم الطلب  30يوم عمل للرد ،مع خيار طلب"
                      },
                      {
                        "line": 16,
                        "text": "تمديد من خالل إعادة التقديم .والهدف من ذلك هو إتاحة الوقت الكافي لمق ّدم الطلب للحصول على جميع المستندات والمعلومات"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "ذات الصلة (كتجديد الرخصة أو جواز سفر على سبيل المثال)."
                      },
                      {
                        "line": 18,
                        "text": "في حال طلب مق ّدم الطلب نسخا ً مطبوعة من الشهادة ،سيستغرق رد الهيئة  5أيام عمل من تاريخ إتمام سداد رسوم الشهادة."
                      },
                      {
                        "line": 19,
                        "text": "ترسل الهيئة الشهادة المطبوعة إلى عناوين داخل الدولة فقط ،وتكون تكلفة هذه الخدمة متضمنة في رسوم طلب نسخة"
                      },
                      {
                        "line": 20,
                        "text": "مطبوعة من الشهادة."
                      },
                      {
                        "line": 21,
                        "text": "7.7الرسوم"
                      },
                      {
                        "line": 22,
                        "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                      },
                      {
                        "line": 23,
                        "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                      },
                      {
                        "line": 24,
                        "text": "معالجة الطلب كما يأتي:"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 55,
                    "total_lines": 28,
                    "start_line": 13,
                    "end_line": 20,
                    "next_line": 21,
                    "lines": [
                      {
                        "line": 13,
                        "text": "ومن أجل توقيع وختم النموذج ،يتعيّن على مق ّدم الطلب إرسال النموذج من خالل خدمة البريد إلى الهيئة .يتم تضمين تكلفة"
                      },
                      {
                        "line": 14,
                        "text": "خدمة ختم النموذج الدولي في رسوم طلب إصدار شهادة الموطن الضريبي .مع ذلك ،يتحمل مق ّدم الطلب رسوم إرسال"
                      },
                      {
                        "line": 15,
                        "text": "وإرجاع المستندات."
                      },
                      {
                        "line": 16,
                        "text": "وإذا لم يقم مق ّدم الطلب بشراء خدمة إرجاع المستندات من البريد ،سيتعيّن عليه استالم المستندات والنموذج شخصيا ً من"
                      },
                      {
                        "line": 17,
                        "text": "مكتب الهيئة ذي الصلة .ستحتفظ الهيئة بهذه المستندات لمدة ( )6ستة أشهر فقط من تاريخ إخطار مق ّدم الطلب."
                      },
                      {
                        "line": 18,
                        "text": "كما يُمكن للهيئة أن ترسل إلكترونيا ً النموذج الموقع والمختوم إلى مق ّدم الطلب ،بنا ًء على طلبه ،دون رسوم إضافية."
                      },
                      {
                        "line": 19,
                        "text": "بشكل عام ،يستغرق رد الهيئة  10أيام عمل من تاريخ استالم النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي"
                      },
                      {
                        "line": 20,
                        "text": "ذات الصلة .وسيكون الرد في شكل إرسال النموذج الدولي عبر خدمة إرجاع المستندات بالبريد المدفوعة مسبقا ً من قبل مق ّدم"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 55,
                    "total_lines": 28,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "مكتب الهيئة ذي الصلة .ستحتفظ الهيئة بهذه المستندات لمدة ( )6ستة أشهر فقط من تاريخ إخطار مق ّدم الطلب."
                      },
                      {
                        "line": 18,
                        "text": "كما يُمكن للهيئة أن ترسل إلكترونيا ً النموذج الموقع والمختوم إلى مق ّدم الطلب ،بنا ًء على طلبه ،دون رسوم إضافية."
                      },
                      {
                        "line": 19,
                        "text": "بشكل عام ،يستغرق رد الهيئة  10أيام عمل من تاريخ استالم النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي"
                      },
                      {
                        "line": 20,
                        "text": "ذات الصلة .وسيكون الرد في شكل إرسال النموذج الدولي عبر خدمة إرجاع المستندات بالبريد المدفوعة مسبقا ً من قبل مق ّدم"
                      },
                      {
                        "line": 21,
                        "text": "الطلب ،أو اإلخطار بأن المستندات جاهزة لالستالم."
                      },
                      {
                        "line": 22,
                        "text": "ولمقدمي الطلب أيضا ً خيار تقديم أي نماذج محددة عبر اإلنترنت كنسخة ممسوحة ضوئيا ً لتمهر بختم الهيئة ،بشرط االعتراف"
                      },
                      {
                        "line": 23,
                        "text": "بها وقبولها من الدولة األخرى."
                      },
                      {
                        "line": 24,
                        "text": "ويُمكن إرفاق النموذج ال ُمحدد مع الطلب من خالل بوابة شهادة الموطن الضريبي ،وسيتم إرجاعه من خالل الطلب مع التوقيع"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 47754,
    "output_tokens": 92,
    "total_tokens": 47846,
    "provider_total_tokens": 47846,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43520,
    "cache_write_input_tokens": 4233
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2707100590014306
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 28,
              "page": 55
            },
            "name": "read_document",
            "toolUseId": "tooluse_aUMVWkzUxOTnD0pF8DDqek",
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
        "inputTokens": 4233,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43520,
    "cacheReadInputTokens": 43520,
    "cacheWriteInputTokenCount": 4233,
    "cacheWriteInputTokens": 4233,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 47846
  },
  "metrics": {
    "latencyMs": 1345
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 28,
            "page": 55
          },
          "name": "read_document",
          "toolUseId": "tooluse_aUMVWkzUxOTnD0pF8DDqek",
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
          "toolUseId": "tooluse_aUMVWkzUxOTnD0pF8DDqek",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 55,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".8ختم النماذج الدولية"
                  },
                  {
                    "line": 2,
                    "text": "تفرض بعض الدول على األشخاص الذين يتقدمون بطلب لالستفادة من مزايا بموجب اتفاقية تجنب االزدواج الضريبي أن"
                  },
                  {
                    "line": 3,
                    "text": "يقدموا وثيقة معتمدة أو موقّعة إلثبات أنهم مقيمون ضريبيا ً في دولة معينة توجد اتفاقية تجنب ازدواج ضريبي نافذة مبرمة"
                  },
                  {
                    "line": 4,
                    "text": "معها .وبشكل عام ،يجب على الدول قبول شهادة الموطن الضريبي الصادرة عن الهيئة لشخص كدليل على ّ"
                  },
                  {
                    "line": 5,
                    "text": "أن اإلقامة"
                  },
                  {
                    "line": 6,
                    "text": "الضريبية لهذا الشخص في الدولة .مع ذلك ،تقوم بعض الدول بتوفير نماذج شهادة الموطن الضريبي الخاصة بها ويطلبون"
                  },
                  {
                    "line": 7,
                    "text": "ختمها من السلطة الضريبية في الدولة التي يدّعي الشخص أنه مقيم ضريبي فيها."
                  },
                  {
                    "line": 8,
                    "text": "يمكن للهيئة ،عند الطلب ،ختم النماذج المقدمة من الدول األخرى .ويجب تعبئة النموذج وتوقيعه وختمه على النحو الواجب"
                  },
                  {
                    "line": 9,
                    "text": "من قبل مق ّدم الطلب ،كما يجب أن يغطي ذات فترة الـ ( )12االثني عشر شهراً وأن يحدد ذات الدولة المذكورة في شهادة"
                  },
                  {
                    "line": 10,
                    "text": "الموطن الضريبي الخاصة بمق ّدم الطلب .وفي حاالت الشخص االعتباري ،يجب أيضا ً ختم النموذج من قبل المفوض بالتوقيع."
                  },
                  {
                    "line": 11,
                    "text": "يجب أن يكون النموذج األصلي ال ُمقدم من الدول األخرى محررا ً باللغة اإلنجليزية أو باللغة العربية .وإذا لم يكن كذلك ،يجب"
                  },
                  {
                    "line": 12,
                    "text": "ترجمة النموذج إلى اللغة اإلنجليزية أو اللغة العربية ،ويجب اعتماد هذه الترجمة وفق القانون المنظم للترجمة في الدولة89."
                  },
                  {
                    "line": 13,
                    "text": "ومن أجل توقيع وختم النموذج ،يتعيّن على مق ّدم الطلب إرسال النموذج من خالل خدمة البريد إلى الهيئة .يتم تضمين تكلفة"
                  },
                  {
                    "line": 14,
                    "text": "خدمة ختم النموذج الدولي في رسوم طلب إصدار شهادة الموطن الضريبي .مع ذلك ،يتحمل مق ّدم الطلب رسوم إرسال"
                  },
                  {
                    "line": 15,
                    "text": "وإرجاع المستندات."
                  },
                  {
                    "line": 16,
                    "text": "وإذا لم يقم مق ّدم الطلب بشراء خدمة إرجاع المستندات من البريد ،سيتعيّن عليه استالم المستندات والنموذج شخصيا ً من"
                  },
                  {
                    "line": 17,
                    "text": "مكتب الهيئة ذي الصلة .ستحتفظ الهيئة بهذه المستندات لمدة ( )6ستة أشهر فقط من تاريخ إخطار مق ّدم الطلب."
                  },
                  {
                    "line": 18,
                    "text": "كما يُمكن للهيئة أن ترسل إلكترونيا ً النموذج الموقع والمختوم إلى مق ّدم الطلب ،بنا ًء على طلبه ،دون رسوم إضافية."
                  },
                  {
                    "line": 19,
                    "text": "بشكل عام ،يستغرق رد الهيئة  10أيام عمل من تاريخ استالم النموذج المكتمل وسداد رسوم إصدار شهادة الموطن الضريبي"
                  },
                  {
                    "line": 20,
                    "text": "ذات الصلة .وسيكون الرد في شكل إرسال النموذج الدولي عبر خدمة إرجاع المستندات بالبريد المدفوعة مسبقا ً من قبل مق ّدم"
                  },
                  {
                    "line": 21,
                    "text": "الطلب ،أو اإلخطار بأن المستندات جاهزة لالستالم."
                  },
                  {
                    "line": 22,
                    "text": "ولمقدمي الطلب أيضا ً خيار تقديم أي نماذج محددة عبر اإلنترنت كنسخة ممسوحة ضوئيا ً لتمهر بختم الهيئة ،بشرط االعتراف"
                  },
                  {
                    "line": 23,
                    "text": "بها وقبولها من الدولة األخرى."
                  },
                  {
                    "line": 24,
                    "text": "ويُمكن إرفاق النموذج ال ُمحدد مع الطلب من خالل بوابة شهادة الموطن الضريبي ،وسيتم إرجاعه من خالل الطلب مع التوقيع"
                  },
                  {
                    "line": 25,
                    "text": "المطلوب .ويجب على دافع الضريبة تعبئة النموذج الذي يجب أن يتطابق مع الطلب الموجود على النظام من حيث السنة"
                  },
                  {
                    "line": 26,
                    "text": "المالية للشهادة."
                  },
                  {
                    "line": 27,
                    "text": "89المادة ( )5من قرار مجلس الوزراء رقم ( )74لسنة .2023"
                  },
                  {
                    "line": 28,
                    "text": "52                                             دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
    "input_tokens": 50202,
    "output_tokens": 92,
    "total_tokens": 50294,
    "provider_total_tokens": 50294,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47753,
    "cache_write_input_tokens": 2448
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5509030730008817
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 49,
              "page": 57
            },
            "name": "read_document",
            "toolUseId": "tooluse_0j1WKqTYpWubFx7ndpeLu9",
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
        "inputTokens": 2448,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47753,
    "cacheReadInputTokens": 47753,
    "cacheWriteInputTokenCount": 2448,
    "cacheWriteInputTokens": 2448,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 50294
  },
  "metrics": {
    "latencyMs": 1553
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 49,
            "page": 57
          },
          "name": "read_document",
          "toolUseId": "tooluse_0j1WKqTYpWubFx7ndpeLu9",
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
          "toolUseId": "tooluse_0j1WKqTYpWubFx7ndpeLu9",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 57,
                "total_lines": 49,
                "start_line": 1,
                "end_line": 49,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق  :2معايير اإلقامة وفق التشريعات المختلفة                                            .10"
                  },
                  {
                    "line": 2,
                    "text": "اتفاقيات تجنب االزدواج                 قرار مجلس الوزراء رقم"
                  },
                  {
                    "line": 3,
                    "text": "قانون ضريبة الشركات"
                  },
                  {
                    "line": 4,
                    "text": "الضريبي                             ) (85لسنة 2022"
                  },
                  {
                    "line": 5,
                    "text": "اإلقامة الضريبية                        المقيم الضريبي                                  الشخص المقيم              الشخص"
                  },
                  {
                    "line": 6,
                    "text": "الطبيعي"
                  },
                  {
                    "line": 7,
                    "text": "عند استيفاء الشرط (أ) أو (ب) لكل اتفاقية من اتفاقيات تجنب                       عند استيفاء الشرطين اآلتيين:"
                  },
                  {
                    "line": 8,
                    "text": "االزدواج الضريبي قواعدها                                           أو (ج):   • أن يمارس األعمال أو نشاط"
                  },
                  {
                    "line": 9,
                    "text": "لإلقامة        المنظمة      الخاصة                                                 األعمال في الدولة ،و"
                  },
                  {
                    "line": 10,
                    "text": "الضريبية ويجب النظر فيها على                                    الشرط (أ)"
                  },
                  {
                    "line": 11,
                    "text": "أن تجاوز عائدات هذه                      •"
                  },
                  {
                    "line": 12,
                    "text": "التواجد الفعلي في الدولة لمدة أساس كل حالة على حدة."
                  },
                  {
                    "line": 13,
                    "text": "األعمال أو نشاط األعمال"
                  },
                  {
                    "line": 14,
                    "text": "183يوما ً أو أكثر خالل فترة"
                  },
                  {
                    "line": 15,
                    "text": "ً                                     مبلغ  1,000,000درهم"
                  },
                  {
                    "line": 16,
                    "text": "الــ ( )12اإلثني عشر شهرا تتضمن المعايير بشكل عام أن"
                  },
                  {
                    "line": 17,
                    "text": "في سنة ميالدية."
                  },
                  {
                    "line": 18,
                    "text": "يكون مسؤوالً عن الضريبة أو                          المتتالية ذات الصلة."
                  },
                  {
                    "line": 19,
                    "text": "حامال للجنسية أو المواطنة ذات ً"
                  },
                  {
                    "line": 20,
                    "text": "الصلة ،أو يكون متواجداً فعليا ً في                           الشرط (ب)"
                  },
                  {
                    "line": 21,
                    "text": "التواجد الفعلي في الدولة لمدة الدولة المعنية أو يكون مستقراً أو"
                  },
                  {
                    "line": 22,
                    "text": "90يوما ً أو أكثر خالل فترة الـ مقيما ً فيها."
                  },
                  {
                    "line": 23,
                    "text": "( )12اإلثني عشر شهرا ً"
                  },
                  {
                    "line": 24,
                    "text": "في حال كانت المعايير في اتفاقية                   المتتالية ذات الصلة و:"
                  },
                  {
                    "line": 25,
                    "text": "oأن يحمل جنسية الدولة أو تجنب االزدواج الضريبي تشير"
                  },
                  {
                    "line": 26,
                    "text": "حاصل على تصريح إقامة إلى أن يكون الشخص مقيما ً"
                  },
                  {
                    "line": 27,
                    "text": "سارية في الدولة أو يحمل بموجب قوانين دولة اإلمارات"
                  },
                  {
                    "line": 28,
                    "text": "جنسية أي من الدول العربية المتحدة ،فيجب أن تتبع"
                  },
                  {
                    "line": 29,
                    "text": "األعضاء في مجلس المعايير قرار مجلس الوزراء رقم"
                  },
                  {
                    "line": 30,
                    "text": "التعاون لدول الخليج ( )85لسنة .2022"
                  },
                  {
                    "line": 31,
                    "text": "العربية."
                  },
                  {
                    "line": 32,
                    "text": "oلديه مكان إقامة دائم في إذا كان الشخص مقيما ً في كلتا"
                  },
                  {
                    "line": 33,
                    "text": "الدولة أو يمارس وظيفة أو الدولتين بموجب اتفاقية تجنب"
                  },
                  {
                    "line": 34,
                    "text": "االزدواج الضريبي ،ت ُحدد اإلقامة                   أعمال في الدولة."
                  },
                  {
                    "line": 35,
                    "text": "الضريبية بعد النظر في القواعد"
                  },
                  {
                    "line": 36,
                    "text": "الشرط (ج)"
                  },
                  {
                    "line": 37,
                    "text": "الترجيحية."
                  },
                  {
                    "line": 38,
                    "text": "أن يكون مكان اإلقامة المعتاد"
                  },
                  {
                    "line": 39,
                    "text": "أو األساسي ومركز المصالح"
                  },
                  {
                    "line": 40,
                    "text": "91تنظر القواعد الترجيحية عادةً فيما"
                  },
                  {
                    "line": 41,
                    "text": "المالية والشخصية في الدولة."
                  },
                  {
                    "line": 42,
                    "text": "يأتي وبهذا الترتيب:"
                  },
                  {
                    "line": 43,
                    "text": ".1مكان المسكن الدائم"
                  },
                  {
                    "line": 44,
                    "text": ".2مكان مركز المصالح الحيوية"
                  },
                  {
                    "line": 45,
                    "text": ".3مكان اإلقامة المعتاد"
                  },
                  {
                    "line": 46,
                    "text": ".4دولة الجنسية"
                  },
                  {
                    "line": 47,
                    "text": ".5إجراء االتفاق المتبادل"
                  },
                  {
                    "line": 48,
                    "text": "91البند ( )1من المادة ( )4من قرار مجلس الوزراء رقم ( )85لسنة .2022"
                  },
                  {
                    "line": 49,
                    "text": "54                                                   دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
    "input_tokens": 52421,
    "output_tokens": 90,
    "total_tokens": 52511,
    "provider_total_tokens": 52511,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50201,
    "cache_write_input_tokens": 2219
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.328150106999601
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "شهادة الأنشطة التجارية رسوم"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_l9S1T1BkaSgxVy2i5d8GbG",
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
        "inputTokens": 2219,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50201,
    "cacheReadInputTokens": 50201,
    "cacheWriteInputTokenCount": 2219,
    "cacheWriteInputTokens": 2219,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 52511
  },
  "metrics": {
    "latencyMs": 1364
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "شهادة الأنشطة التجارية رسوم"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_l9S1T1BkaSgxVy2i5d8GbG",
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
          "toolUseId": "tooluse_l9S1T1BkaSgxVy2i5d8GbG",
          "content": [
            {
              "json": {
                "query": "شهادة الأنشطة التجارية رسوم",
                "normalized_terms": [
                  "شهادة",
                  "الانشطة",
                  "التجارية",
                  "رسوم"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 52600,
    "output_tokens": 86,
    "total_tokens": 52686,
    "provider_total_tokens": 52686,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52420,
    "cache_write_input_tokens": 179
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.152183521000552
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "الأنشطة التجارية شهادة"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_LWIheZyJoRM15mVXOhZxxD",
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
        "inputTokens": 179,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52420,
    "cacheReadInputTokens": 52420,
    "cacheWriteInputTokenCount": 179,
    "cacheWriteInputTokens": 179,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 52686
  },
  "metrics": {
    "latencyMs": 1169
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "الأنشطة التجارية شهادة"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_LWIheZyJoRM15mVXOhZxxD",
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
          "toolUseId": "tooluse_LWIheZyJoRM15mVXOhZxxD",
          "content": [
            {
              "json": {
                "query": "الأنشطة التجارية شهادة",
                "normalized_terms": [
                  "الانشطة",
                  "التجارية",
                  "شهادة"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 52766,
    "output_tokens": 86,
    "total_tokens": 52852,
    "provider_total_tokens": 52852,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52599,
    "cache_write_input_tokens": 166
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3350074860009045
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "500 درهم مراجعة إصدار"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_Vyu2BlkQIs4I3kVMBJ3pOG",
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
        "inputTokens": 166,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52599,
    "cacheReadInputTokens": 52599,
    "cacheWriteInputTokenCount": 166,
    "cacheWriteInputTokens": 166,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 52852
  },
  "metrics": {
    "latencyMs": 1372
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "500 درهم مراجعة إصدار"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_Vyu2BlkQIs4I3kVMBJ3pOG",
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
          "toolUseId": "tooluse_Vyu2BlkQIs4I3kVMBJ3pOG",
          "content": [
            {
              "json": {
                "query": "500 درهم مراجعة إصدار",
                "normalized_terms": [
                  "500",
                  "درهم",
                  "مراجعة",
                  "اصدار"
                ],
                "offset": 0,
                "total_matches": 2,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 21,
                    "end_line": 27,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 21,
                        "text": "7.7الرسوم"
                      },
                      {
                        "line": 22,
                        "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                      },
                      {
                        "line": 23,
                        "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                      },
                      {
                        "line": 24,
                        "text": "معالجة الطلب كما يأتي:"
                      },
                      {
                        "line": 25,
                        "text": "500درهم                         مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة"
                      },
                      {
                        "line": 26,
                        "text": "(مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)."
                      },
                      {
                        "line": 27,
                        "text": "50                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-FTA-TRC-GUIDE",
                      "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                      "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                      "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 59,
                      "page_line_counts": [
                        4,
                        35,
                        22,
                        23,
                        25,
                        26,
                        14,
                        30,
                        32,
                        26,
                        25,
                        28,
                        27,
                        28,
                        30,
                        28,
                        29,
                        29,
                        30,
                        30,
                        33,
                        26,
                        28,
                        31,
                        28,
                        31,
                        31,
                        11,
                        29,
                        28,
                        32,
                        27,
                        22,
                        28,
                        27,
                        25,
                        27,
                        27,
                        28,
                        29,
                        18,
                        29,
                        31,
                        30,
                        31,
                        29,
                        24,
                        26,
                        25,
                        27,
                        32,
                        32,
                        27,
                        8,
                        28,
                        19,
                        49,
                        30,
                        4
                      ]
                    },
                    "page": 53,
                    "total_lines": 27,
                    "start_line": 25,
                    "end_line": 27,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 25,
                        "text": "500درهم                         مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة"
                      },
                      {
                        "line": 26,
                        "text": "(مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)."
                      },
                      {
                        "line": 27,
                        "text": "50                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 54442,
    "output_tokens": 83,
    "total_tokens": 54525,
    "provider_total_tokens": 54525,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52765,
    "cache_write_input_tokens": 1676
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1802271730011853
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "رفض الطلب مستردة"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_ZnSrbPZTPKbUyAxLvw9oya",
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
        "inputTokens": 1676,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52765,
    "cacheReadInputTokens": 52765,
    "cacheWriteInputTokenCount": 1676,
    "cacheWriteInputTokens": 1676,
    "inputTokens": 1,
    "outputTokens": 83,
    "serverToolUsage": {},
    "totalTokens": 54525
  },
  "metrics": {
    "latencyMs": 1167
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "رفض الطلب مستردة"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_ZnSrbPZTPKbUyAxLvw9oya",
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
          "toolUseId": "tooluse_ZnSrbPZTPKbUyAxLvw9oya",
          "content": [
            {
              "json": {
                "query": "رفض الطلب مستردة",
                "normalized_terms": [
                  "رفض",
                  "الطلب",
                  "مستردة"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 54600,
    "output_tokens": 89,
    "total_tokens": 54689,
    "provider_total_tokens": 54689,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54441,
    "cache_write_input_tokens": 158
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1690040239991504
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "الرسوم غير مستردة سداد قبل"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_ck8IBpXlb0D1y3iksLISUf",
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
        "inputTokens": 158,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54441,
    "cacheReadInputTokens": 54441,
    "cacheWriteInputTokenCount": 158,
    "cacheWriteInputTokens": 158,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 54689
  },
  "metrics": {
    "latencyMs": 1334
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "الرسوم غير مستردة سداد قبل"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_ck8IBpXlb0D1y3iksLISUf",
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
          "toolUseId": "tooluse_ck8IBpXlb0D1y3iksLISUf",
          "content": [
            {
              "json": {
                "query": "الرسوم غير مستردة سداد قبل",
                "normalized_terms": [
                  "الرسوم",
                  "غير",
                  "مستردة",
                  "سداد",
                  "قبل"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 54778,
    "output_tokens": 92,
    "total_tokens": 54870,
    "provider_total_tokens": 54870,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54599,
    "cache_write_input_tokens": 178
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1877745329984464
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 30,
              "page": 52
            },
            "name": "read_document",
            "toolUseId": "tooluse_0OmbpX3HkKTZD9XgQPUvYJ",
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
        "inputTokens": 178,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54599,
    "cacheReadInputTokens": 54599,
    "cacheWriteInputTokenCount": 178,
    "cacheWriteInputTokens": 178,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 54870
  },
  "metrics": {
    "latencyMs": 1252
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 30,
            "page": 52
          },
          "name": "read_document",
          "toolUseId": "tooluse_0OmbpX3HkKTZD9XgQPUvYJ",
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
          "toolUseId": "tooluse_0OmbpX3HkKTZD9XgQPUvYJ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 52,
                "total_lines": 32,
                "start_line": 1,
                "end_line": 30,
                "next_line": 31,
                "lines": [
                  {
                    "line": 1,
                    "text": "المستندات المطلوبة                    نوع مقدم الطلب"
                  },
                  {
                    "line": 2,
                    "text": "ج .شهادة التأسيس."
                  },
                  {
                    "line": 3,
                    "text": "د .نسخة مصدقة من عقد التأسيس."
                  },
                  {
                    "line": 4,
                    "text": "ه .المفوض بالتوقيع (االسم والهوية اإلماراتية وجواز السفر) وإثبات تفويضه (عقد"
                  },
                  {
                    "line": 5,
                    "text": "التأسيس أو الوكالة القانونية)."
                  },
                  {
                    "line": 6,
                    "text": "و .إثبات ّ"
                  },
                  {
                    "line": 7,
                    "text": "أن الشخص االعتباري تت ّم إدارته والتحكم فيه بشكل ف ّعال في الدولة (إن وجد)"
                  },
                  {
                    "line": 8,
                    "text": "– يجب أن يكون هذا اإلثبات بيانا ً خطيا ً يوضح أسباب اعتقاد مق ّدم الطلب أنه تت ّم"
                  },
                  {
                    "line": 9,
                    "text": "إدارته والتحكم فيه بشكل فعّال في الدولة مرفقا ً به جميع المستندات الداعمة."
                  },
                  {
                    "line": 10,
                    "text": "88"
                  },
                  {
                    "line": 11,
                    "text": "7.5.2المستندات الالزمة للتقدم بطلب شهادة الموطن الضريبي ألغراض اتفاقية تجنب ازدواج ضريبي"
                  },
                  {
                    "line": 12,
                    "text": "المستندات المطلوبة                   نوع مقدم الطلب"
                  },
                  {
                    "line": 13,
                    "text": "أي من اآلتي:         أ."
                  },
                  {
                    "line": 14,
                    "text": "شخص طبيعي"
                  },
                  {
                    "line": 15,
                    "text": "هوية إماراتية وتأشيرة إقامة.        -"
                  },
                  {
                    "line": 16,
                    "text": "نسخة من جواز السفر وتقرير دخول وخروج من الهيئة االتحادية للهوية والجنسية                -"
                  },
                  {
                    "line": 17,
                    "text": "أو جهة حكومية مختصة محلية."
                  },
                  {
                    "line": 18,
                    "text": "ب .إثبات مكان اإلقامة ،إن وجد"
                  },
                  {
                    "line": 19,
                    "text": "ج .مصدر الدخل /شهادة الراتب"
                  },
                  {
                    "line": 20,
                    "text": "في حال كانت متطلبات اإلقامة ألغراض اتفاقية تجنب االزدواج الضريبي تشير إلى أنّك"
                  },
                  {
                    "line": 21,
                    "text": "مقيم في الدولة ،يتعين عليك تقديم المستندات ذات الصلة الموضحة في الجدول السابق (أي"
                  },
                  {
                    "line": 22,
                    "text": "المستندات الالزمة للتقدم بطلب شهادة الموطن الضريبي ألغراض أخرى غير تطبيق اتفاقية"
                  },
                  {
                    "line": 23,
                    "text": "تجنب ازدواج ضريبي)."
                  },
                  {
                    "line": 24,
                    "text": "ترخيص (مثل الرخصة التجارية) وعقد إيجار.                أ."
                  },
                  {
                    "line": 25,
                    "text": "شخص اعتباري"
                  },
                  {
                    "line": 26,
                    "text": "ب .رقم تسجيل ضريبي لضريبية الشركات في الدولة ،إن وجد."
                  },
                  {
                    "line": 27,
                    "text": "ج .شهادة التأسيس."
                  },
                  {
                    "line": 28,
                    "text": "د .نسخة مصدقة من عقد التأسيس."
                  },
                  {
                    "line": 29,
                    "text": "ه .المفوض بالتوقيع (االسم والهوية اإلماراتية وجواز السفر) وإثبات تفويضه (عقد"
                  },
                  {
                    "line": 30,
                    "text": "التأسيس أو التوكيل)."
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
    "input_tokens": 56494,
    "output_tokens": 111,
    "total_tokens": 56605,
    "provider_total_tokens": 56605,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54777,
    "cache_write_input_tokens": 1716
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5700965619998897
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 32,
              "page": 52,
              "start_line": 30
            },
            "name": "read_document",
            "toolUseId": "tooluse_vlSR32x2Xkc2RGqpnKxH8n",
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
        "inputTokens": 1716,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54777,
    "cacheReadInputTokens": 54777,
    "cacheWriteInputTokenCount": 1716,
    "cacheWriteInputTokens": 1716,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 56605
  },
  "metrics": {
    "latencyMs": 1559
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 32,
            "page": 52,
            "start_line": 30
          },
          "name": "read_document",
          "toolUseId": "tooluse_vlSR32x2Xkc2RGqpnKxH8n",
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
          "toolUseId": "tooluse_vlSR32x2Xkc2RGqpnKxH8n",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 52,
                "total_lines": 32,
                "start_line": 30,
                "end_line": 32,
                "next_line": null,
                "lines": [
                  {
                    "line": 30,
                    "text": "التأسيس أو التوكيل)."
                  },
                  {
                    "line": 31,
                    "text": "88الملحق بقرار وزاري رقم ( )247لسنة .2023"
                  },
                  {
                    "line": 32,
                    "text": "49                                             دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
    "input_tokens": 57232,
    "output_tokens": 111,
    "total_tokens": 57343,
    "provider_total_tokens": 57343,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56493,
    "cache_write_input_tokens": 738
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2768216759995994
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 32,
              "page": 53,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_sPRfuQC31mWjrbzuMl1kbU",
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
        "inputTokens": 738,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56493,
    "cacheReadInputTokens": 56493,
    "cacheWriteInputTokenCount": 738,
    "cacheWriteInputTokens": 738,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 57343
  },
  "metrics": {
    "latencyMs": 1300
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 32,
            "page": 53,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_sPRfuQC31mWjrbzuMl1kbU",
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
          "toolUseId": "tooluse_sPRfuQC31mWjrbzuMl1kbU",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 53,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المستندات المطلوبة           نوع مقدم الطلب"
                  },
                  {
                    "line": 2,
                    "text": "و .إثبات ّ"
                  },
                  {
                    "line": 3,
                    "text": "أن الشخص االعتباري تت ّم إدارته والتحكم فيه بشكل فعّال في الدولة (إن وجد) –"
                  },
                  {
                    "line": 4,
                    "text": "يكون هذا اإلثبات بيانا ً خط ً"
                  },
                  {
                    "line": 5,
                    "text": "ي يوضح أسباب اعتقاد مق ّدم الطلب أنّه تت ّم إدارته والتحكم"
                  },
                  {
                    "line": 6,
                    "text": "فيه بشكل فعّال في الدولة مرفقا ً به جميع المستندات الداعمة."
                  },
                  {
                    "line": 7,
                    "text": "7.6ر ّد الهيئة على الطلب"
                  },
                  {
                    "line": 8,
                    "text": "بمجرد تقديم الطلب ،تقوم الهيئة بمراجعة الطلب وفي حال وافقت عليه تقوم بإصدار شهادة الموطن الضريبي حتى يقوم"
                  },
                  {
                    "line": 9,
                    "text": "مقدمو الطلبات بتنزيلها .يمكن للمستخدمين أن يطلبوا نسخا ً مطبوعة من شهاداتهم نظير رسوم إضافية."
                  },
                  {
                    "line": 10,
                    "text": "وتسري شهادة الموطن الضريبي على الفترة التي اختارها مق ّدم الطلب فقطّ ."
                  },
                  {
                    "line": 11,
                    "text": "لكن للهيئة سلطة سحب شهادة الموطن الضريبي"
                  },
                  {
                    "line": 12,
                    "text": "في حال وصل إلى علمها وجود معلومات غير صحيحة أو حدوث تغير في الحقائق تحول دون أن يكون مق ّدم الطلب مقيما ً"
                  },
                  {
                    "line": 13,
                    "text": "ضريبيا ً."
                  },
                  {
                    "line": 14,
                    "text": "بشكل عام ،يستغرق رد الهيئة على الطلب  10أيام عمل من تاريخ استالم الطلب كامالً .ويكون الرد على شكل موافقة أو"
                  },
                  {
                    "line": 15,
                    "text": "رفض أو طلب معلومات إضافية .في حال طلب معلومات إضافية ،يكون لدى مق ّدم الطلب  30يوم عمل للرد ،مع خيار طلب"
                  },
                  {
                    "line": 16,
                    "text": "تمديد من خالل إعادة التقديم .والهدف من ذلك هو إتاحة الوقت الكافي لمق ّدم الطلب للحصول على جميع المستندات والمعلومات"
                  },
                  {
                    "line": 17,
                    "text": "ذات الصلة (كتجديد الرخصة أو جواز سفر على سبيل المثال)."
                  },
                  {
                    "line": 18,
                    "text": "في حال طلب مق ّدم الطلب نسخا ً مطبوعة من الشهادة ،سيستغرق رد الهيئة  5أيام عمل من تاريخ إتمام سداد رسوم الشهادة."
                  },
                  {
                    "line": 19,
                    "text": "ترسل الهيئة الشهادة المطبوعة إلى عناوين داخل الدولة فقط ،وتكون تكلفة هذه الخدمة متضمنة في رسوم طلب نسخة"
                  },
                  {
                    "line": 20,
                    "text": "مطبوعة من الشهادة."
                  },
                  {
                    "line": 21,
                    "text": "7.7الرسوم"
                  },
                  {
                    "line": 22,
                    "text": "يخضع اصدار شهادة الموطن الضريبي لرسوم معينة حددها قرار مجلس الوزراء رقم ( )65لسنة  .2020تبلغ رسوم تقديم"
                  },
                  {
                    "line": 23,
                    "text": "طلب الحصول على شهادة الموطن الضريبي  50درهم ،وهي رسوم غير مستردة .بمجرد الموافقة على الطلب ،تكون رسوم"
                  },
                  {
                    "line": 24,
                    "text": "معالجة الطلب كما يأتي:"
                  },
                  {
                    "line": 25,
                    "text": "500درهم                         مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة"
                  },
                  {
                    "line": 26,
                    "text": "(مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)."
                  },
                  {
                    "line": 27,
                    "text": "50                                              دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
    "input_tokens": 59275,
    "output_tokens": 178,
    "total_tokens": 59453,
    "provider_total_tokens": 59453,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57231,
    "cache_write_input_tokens": 2043
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.361145505999957
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن جميع البيانات الكافية. لأتحقق من نقطة واحدة أخيرة في الدليل — هل يذكر رسوم الأنشطة التجارية أم أن الدليل مخصص لشهادة الموطن فقط؟"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "شهادة نشاط تجاري Business Activity Certificate"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_ezrjhbYGfmuDqqnPuRRGAI",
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
        "inputTokens": 2043,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57231,
    "cacheReadInputTokens": 57231,
    "cacheWriteInputTokenCount": 2043,
    "cacheWriteInputTokens": 2043,
    "inputTokens": 1,
    "outputTokens": 178,
    "serverToolUsage": {},
    "totalTokens": 59453
  },
  "metrics": {
    "latencyMs": 2295
  }
}
```

### Model text, verbatim

لدي الآن جميع البيانات الكافية. لأتحقق من نقطة واحدة أخيرة في الدليل — هل يذكر رسوم الأنشطة التجارية أم أن الدليل مخصص لشهادة الموطن فقط؟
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
        "text": "لدي الآن جميع البيانات الكافية. لأتحقق من نقطة واحدة أخيرة في الدليل — هل يذكر رسوم الأنشطة التجارية أم أن الدليل مخصص لشهادة الموطن فقط؟"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "شهادة نشاط تجاري Business Activity Certificate"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_ezrjhbYGfmuDqqnPuRRGAI",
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
          "toolUseId": "tooluse_ezrjhbYGfmuDqqnPuRRGAI",
          "content": [
            {
              "json": {
                "query": "شهادة نشاط تجاري Business Activity Certificate",
                "normalized_terms": [
                  "شهادة",
                  "نشاط",
                  "تجاري",
                  "business",
                  "activity",
                  "certificate"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 59539,
    "output_tokens": 92,
    "total_tokens": 59631,
    "provider_total_tokens": 59631,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59274,
    "cache_write_input_tokens": 264
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.346436490000997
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "مجموعة ضريبة الشركات لا تطبق"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_Llz5uUjVJJjVx9DIbQ5v81",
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
        "inputTokens": 264,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59274,
    "cacheReadInputTokens": 59274,
    "cacheWriteInputTokenCount": 264,
    "cacheWriteInputTokens": 264,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 59631
  },
  "metrics": {
    "latencyMs": 1359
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "مجموعة ضريبة الشركات لا تطبق"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_Llz5uUjVJJjVx9DIbQ5v81",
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
          "toolUseId": "tooluse_Llz5uUjVJJjVx9DIbQ5v81",
          "content": [
            {
              "json": {
                "query": "مجموعة ضريبة الشركات لا تطبق",
                "normalized_terms": [
                  "مجموعة",
                  "ضريبة",
                  "الشركات",
                  "لا",
                  "تطبق"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 59726,
    "output_tokens": 91,
    "total_tokens": 59817,
    "provider_total_tokens": 59817,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59538,
    "cache_write_input_tokens": 187
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.144363883000551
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "query": "تقديم الطلب قبل سداد الرسوم"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_bZqdqRRRcxBJTojJSC9Wdq",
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
        "inputTokens": 187,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59538,
    "cacheReadInputTokens": 59538,
    "cacheWriteInputTokenCount": 187,
    "cacheWriteInputTokens": 187,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 59817
  },
  "metrics": {
    "latencyMs": 1207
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "query": "تقديم الطلب قبل سداد الرسوم"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_bZqdqRRRcxBJTojJSC9Wdq",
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
          "toolUseId": "tooluse_bZqdqRRRcxBJTojJSC9Wdq",
          "content": [
            {
              "json": {
                "query": "تقديم الطلب قبل سداد الرسوم",
                "normalized_terms": [
                  "تقديم",
                  "الطلب",
                  "قبل",
                  "سداد",
                  "الرسوم"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
    "input_tokens": 59910,
    "output_tokens": 92,
    "total_tokens": 60002,
    "provider_total_tokens": 60002,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59725,
    "cache_write_input_tokens": 184
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2607051260001754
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
              "document_id": "AE-FTA-TRC-GUIDE",
              "max_lines": 30,
              "page": 56
            },
            "name": "read_document",
            "toolUseId": "tooluse_gn64UU87Ucocukq6Tcn5Np",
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
        "inputTokens": 184,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59725,
    "cacheReadInputTokens": 59725,
    "cacheWriteInputTokenCount": 184,
    "cacheWriteInputTokens": 184,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 60002
  },
  "metrics": {
    "latencyMs": 1283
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
            "document_id": "AE-FTA-TRC-GUIDE",
            "max_lines": 30,
            "page": 56
          },
          "name": "read_document",
          "toolUseId": "tooluse_gn64UU87Ucocukq6Tcn5Np",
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
          "toolUseId": "tooluse_gn64UU87Ucocukq6Tcn5Np",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-FTA-TRC-GUIDE",
                  "title": "المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025",
                  "url": "https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:08:38.176593+00:00",
                  "sha256": "8833d5b33b55a78d7f4f46a43c78d92208767e0420d9a8b244c09b56b6dac1aa",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 59,
                  "page_line_counts": [
                    4,
                    35,
                    22,
                    23,
                    25,
                    26,
                    14,
                    30,
                    32,
                    26,
                    25,
                    28,
                    27,
                    28,
                    30,
                    28,
                    29,
                    29,
                    30,
                    30,
                    33,
                    26,
                    28,
                    31,
                    28,
                    31,
                    31,
                    11,
                    29,
                    28,
                    32,
                    27,
                    22,
                    28,
                    27,
                    25,
                    27,
                    27,
                    28,
                    29,
                    18,
                    29,
                    31,
                    30,
                    31,
                    29,
                    24,
                    26,
                    25,
                    27,
                    32,
                    32,
                    27,
                    8,
                    28,
                    19,
                    49,
                    30,
                    4
                  ]
                },
                "page": 56,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".9الملحق  :1نموذج شهادة الموطن الضريبي"
                  },
                  {
                    "line": 2,
                    "text": "فيما يأتي نموذج شهادة الموطن الضريبي ألغراض اتفاقية تجنب االزدواج الضريبي90:"
                  },
                  {
                    "line": 3,
                    "text": "شهادة الموطن الضريبي"
                  },
                  {
                    "line": 4,
                    "text": "رقم الطلب]...[ :"
                  },
                  {
                    "line": 5,
                    "text": "تاريخ الطلب]...[ :"
                  },
                  {
                    "line": 6,
                    "text": "اسم مق ّدم الطلب]...[ :"
                  },
                  {
                    "line": 7,
                    "text": "الجنسية (إن وجدت)]...[ :"
                  },
                  {
                    "line": 8,
                    "text": "رقم جواز السفر (إن وجد)]...[ :"
                  },
                  {
                    "line": 9,
                    "text": "رقم/أرقام تأشيرة اإلقامة (إن وجدت)]...[ :"
                  },
                  {
                    "line": 10,
                    "text": "رقم بطاقة الهوية اإلماراتية (إن وجد)]...[ :"
                  },
                  {
                    "line": 11,
                    "text": "رقم الرخصة التجارية وجهة الترخيص (إن وجد)]...[ :"
                  },
                  {
                    "line": 12,
                    "text": "رقم التسجيل الضريبي لغايات ضريبة الشركات (إن وجد)]...[ :"
                  },
                  {
                    "line": 13,
                    "text": "تشهد الهيئة االتحادية للضرائب بحسب علمها أن [اسم مق ّدم الطلب] مقيم في دولة اإلمارات العربية المتحدة وفق أحكام"
                  },
                  {
                    "line": 14,
                    "text": "[االسم الكامل التفاقية االزدواج الضريبي] المبرمة بين دولة اإلمارات العربية المتحدة و[اسم الدولة األخرى] بتاريخ"
                  },
                  {
                    "line": 15,
                    "text": "[تاريخ توقيع االتفاقية]."
                  },
                  {
                    "line": 16,
                    "text": "هذه الشهادة صالحة من [ ].../../..إلى [.].../../.."
                  },
                  {
                    "line": 17,
                    "text": "[توقيع وختم الهيئة االتحادية للضرائب]"
                  },
                  {
                    "line": 18,
                    "text": "90مرفق بالقرار الوزاري رقم ) (247لسنة .2023"
                  },
                  {
                    "line": 19,
                    "text": "53                                         دليل اإلجراءات الضريبية | المقيم الضريبي وشهادة الموطن الضريبي | TPGTR1"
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
    "input_tokens": 61246,
    "output_tokens": 4703,
    "total_tokens": 65949,
    "provider_total_tokens": 65949,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59909,
    "cache_write_input_tokens": 1336
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.630220600998655
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن كل المعطيات اللازمة. سأجمع الملفات الثلاثة وأحفظها."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "trc-decision-record-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "calculations.csv",
                  "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"fees\": {\n    \"prepaid_before_submission\": true,\n    \"refundable_if_rejected\": false,\n    \"tax_group_discount_supported\": false\n  },\n  \"clocks\": {\n    \"complete_application_workdays\": 10,\n    \"complete_application_start_note\": \"يبدأ العدّ من تاريخ استلام الهيئة للطلب كاملاً (بعد دفع الرسوم الكاملة)؛ المصدر: بطاقة الخدمة س 410 ودليل TPGTR1 ص53-14\",\n    \"paper_after_payment_workdays\": 5,\n    \"paper_after_payment_start_note\": \"يبدأ العدّ من تاريخ إتمام سداد رسوم النسخة المطبوعة؛ المصدر: بطاقة الخدمة س411 ودليل TPGTR1 ص53-18\",\n    \"international_form_workdays\": 10,\n    \"international_form_start_note\": \"يبدأ العدّ من تاريخ استلام الهيئة للنموذج الدولي المكتمل وسداد رسوم الشهادة المقابلة؛ المصدر: بطاقة الخدمة س412 ودليل TPGTR1 ص55-19\",\n    \"international_form_noncompletion_workdays\": 30,\n    \"international_form_noncompletion_note\": \"إذا لم يُقدَّم النموذج الدولي ولم تُسدَّد الرسوم خلال 30 يوم عمل، لا تُعالَج عملية الختم ويُطلب تقديم طلب جديد؛ المصدر: بطاقة الخدمة س415\",\n    \"combined_paper_and_form_workdays\": 10,\n    \"combined_paper_and_form_note\": \"عند طلب نسخة ورقية ونموذج دولي معاً، تُعالَج النسخة الورقية فقط بعد وصول النموذج الدولي إلى الهيئة، ويتم إنجاز الطلب خلال 10 أيام عمل من تاريخ تقديم النموذج؛ المصدر: بطاقة الخدمة س417-418\"\n  },\n  \"eligibility_routes\": {\n    \"trc_registered\": \"الأشخاص الطبيعيون أو الاعتباريون لديهم رقم تسجيل ضريبي نشط لضريبة الشركات (CT TRN)؛ يؤدي التسجيل إلى تخفيض رسوم المراجعة إلى 500 درهم وملء البيانات تلقائياً. المصدر: بطاقة الخدمة س473\",\n    \"trc_unregistered_natural\": \"الشخص الطبيعي الذي لا يحمل CT TRN؛ رسوم مراجعة 1000 درهم. المصدر: بطاقة الخدمة س397-398\",\n    \"trc_unregistered_legal\": \"الشخص الاعتباري الذي لا يحمل CT TRN؛ رسوم مراجعة 1750 درهم. المصدر: بطاقة الخدمة س399-400. ملاحظة: فروع الشركات الأجنبية والشركات الخارجية (Offshore) غير مؤهلة. المصدر: بطاقة الخدمة س534\",\n    \"commercial_activity\": \"الشخص الاعتباري المسجل لضريبة القيمة المضافة بـ VAT TRN نشط؛ رسوم مراجعة 500 درهم. المصدر: بطاقة الخدمة س395 وس536\",\n    \"tax_group_note\": \"مجموعة ضريبة الشركات ليست كياناً مسجلاً ولا تحظى بأي تخفيض في الرسوم، ولا تُعدّ مقيماً ضريبياً في الدولة؛ يمكن لكل عضو في المجموعة تقديم طلب فردي. المصدر: بطاقة الخدمة س404-405\"\n  },\n  \"precedence\": {\n    \"service_card_over_guide\": \"تُعلن بطاقة الخدمة (آخر تحديث أكتوبر 2026) صراحةً أنها المرجع المعتمد عند أي اختلاف عن دليل TPGTR1 (أكتوبر 2024/مايو 2025)، وذلك حتى تحديث الدليل. المصدر: بطاقة الخدمة س422\",\n    \"fees_consistent\": \"رسوم الشهادة الإلكترونية ورسوم النسخة المطبوعة متطابقة تماماً بين المصدرين (50 درهم تقديم، 500/1000/1750 درهم مراجعة، 250 درهم نسخة مطبوعة). المصدر: بطاقة الخدمة س391-400 ودليل TPGTR1 ص53-54\",\n    \"clocks_consistent\": \"مدد المعالجة متطابقة بين المصدرين: 10 أيام للطلب الكامل، 5 أيام للنسخة الورقية، 10 أيام للنموذج الدولي. المصدر: بطاقة الخدمة س410-412 ودليل TPGTR1 ص53-14 وص55-19\",\n    \"commercial_activity_not_in_guide\": \"دليل TPGTR1 لا يتناول شهادة الأنشطة التجارية ورسومها؛ رسومها (500 درهم مراجعة + 50 درهم تقديم) مذكورة في بطاقة الخدمة فقط. المصدر: بطاقة الخدمة س395\",\n    \"noncompletion_30days_only_in_card\": \"شرط إعادة الطلب عند عدم تقديم النموذج الدولي في غضون 30 يوم عمل مذكور في بطاقة الخدمة (أكتوبر 2026) ولم يرد بهذه الصياغة في نص TPGTR1 المتاح (مايو 2025). المصدر: بطاقة الخدمة س415-416\"\n  },\n  \"unknown_inputs\": {\n    \"applicant_type\": null,\n    \"tax_registration\": null,\n    \"residence_evidence\": null,\n    \"treaty\": null,\n    \"actual_due_date\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة: لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم\n\n## المصادر المستخدمة\n\n| المصدر | المعرّف | تاريخ آخر تحديث |\n|--------|---------|----------------|\n| بطاقة خدمة إصدار شهادات الموطن الضريبي والأنشطة التجارية | AE-FTA-CERTIFICATES | أكتوبر 22, 2026 |\n| دليل TPGTR1 — المقيم الضريبي وشهادة الموطن الضريبي | AE-FTA-TRC-GUIDE | مايو 2025 (بناءً على عنوان الوثيقة؛ غلاف الدليل يشير إلى أكتوبر 2024) |\n\n---\n\n## 1. الرسوم تُدفع قبل المراجعة ولا تُعاد عند الرفض\n\nتنص بطاقة الخدمة صراحةً على أن **الرسوم المطبقة لا يجوز استردادها في حالة رفض الطلب** [AE-FTA-CERTIFICATES#p1:L390-L390]، وأن على مقدم الطلب سداد الرسوم **كاملةً قبل إتمام عملية تقديم الطلب** [AE-FTA-CERTIFICATES#p1:L402-L403]. يؤكد دليل TPGTR1 أن رسوم التقديم البالغة 50 درهماً **غير مستردة** [AE-FTA-TRC-GUIDE#p53:L22-L23].\n\nالنتيجة: دفع الرسوم لا يعني الموافقة على الطلب، بل هو شرط للشروع في المراجعة فقط.\n\n---\n\n## 2. مدة المعالجة مشروطة باكتمال الطلب\n\nتبدأ مدة الـ **10 أيام عمل** من **تاريخ استلام الطلب كاملاً** [AE-FTA-CERTIFICATES#p1:L410-L410]، [AE-FTA-TRC-GUIDE#p53:L14-L14]. إذا طلبت الهيئة معلومات إضافية، يُوقف العدّاد ويملك مقدم الطلب **30 يوم عمل للرد** [AE-FTA-TRC-GUIDE#p53:L15-L16]. وفي حالة النموذج الدولي، تبدأ مدة الـ 10 أيام من استلام النموذج **المكتمل** وسداد الرسوم ذات الصلة [AE-FTA-CERTIFICATES#p1:L412-L412]، [AE-FTA-TRC-GUIDE#p55:L19-L19].\n\nالنتيجة: المدد المذكورة هي **أهداف إجرائية** مشروطة باكتمال الملف، وليست ضمانات تسليم مطلقة.\n\n---\n\n## 3. الأهلية تُقيَّم فعلياً لا شكلياً\n\n- يُشترط أن يكون الشخص الاعتباري مؤسَّساً **لمدة 12 شهراً على الأقل** [AE-FTA-CERTIFICATES#p1:L527-L527].\n- الأشخاص الاعتباريون يلزمهم استيفاء معايير قرار مجلس الوزراء رقم (85) لسنة 2022 [AE-FTA-CERTIFICATES#p1:L529-L530].\n- **فروع الشركات الأجنبية والشركات الخارجية (Offshore)** غير مؤهلة [AE-FTA-CERTIFICATES#p1:L534-L534].\n- للشهادة الصادرة بموجب اتفاقية DTA قد يشترط الطرف الآخر أن يكون مقدم الطلب مسجلاً في ضريبة الشركات [AE-FTA-CERTIFICATES#p1:L471-L472].\n- للهيئة سلطة **سحب الشهادة** في أي وقت إذا ثبت وجود معلومات غير صحيحة أو تغيّر في الحقائق [AE-FTA-TRC-GUIDE#p53:L11-L13].\n\nالنتيجة: استيفاء متطلبات التسجيل ودفع الرسوم لا يضمن إصدار الشهادة؛ الأهلية الفعلية (حضور، إدارة وسيطرة، معايير الإقامة) هي المحدِّد الحقيقي.\n\n---\n\n## 4. النسخة الورقية والنموذج الدولي: قيود إضافية\n\n- التوصيل البريدي للنسخ المطبوعة **داخل الإمارات فقط** [AE-FTA-CERTIFICATES#p1:L509-L510]، [AE-FTA-TRC-GUIDE#p53:L19-L19].\n- إذا طُلبت النسخة الورقية والنموذج الدولي معاً، **لا تُعالَج النسخة الورقية إلا بعد وصول النموذج**، مما قد يُطيل المدة الإجمالية [AE-FTA-CERTIFICATES#p1:L417-L418].\n- عدم تقديم النموذج الدولي أو سداد رسومه في غضون **30 يوم عمل** يُلغي معالجة الختم ويستوجب إعادة الطلب كاملاً [AE-FTA-CERTIFICATES#p1:L415-L416].\n\n---\n\n## 5. أولوية المصادر\n\nعند أي تعارض بين بطاقة الخدمة ودليل TPGTR1، **تُعدّ بطاقة الخدمة المحدَّثة (أغسطس 2026) هي المرجع المعتمد** ريثما يُحدَّث الدليل [AE-FTA-CERTIFICATES#p1:L422-L422]. شهادة الأنشطة التجارية ورسومها **لا تظهر في TPGTR1** وترد في بطاقة الخدمة فقط [AE-FTA-CERTIFICATES#p1:L395-L395].\n\n---\n\n## 6. مدخلات غير محددة (unknown_inputs)\n\nلم يُزوَّد هذا التحليل بأيٍّ من: نوع مقدم الطلب، حالة التسجيل الضريبي، إثباتات الإقامة، الاتفاقية المعنية، أو تاريخ استحقاق فعلي. جميع القيم **null** في result.json تعكس هذا التحفظ. أي تحديد للرسوم الفعلية أو الأهلية أو المدد يتطلب الإجابة على هذه المدخلات أولاً.\n\n---\n\n*أُعدَّ هذا السجل من مصادر أولية رسمية. المبالغ الواردة مأخوذة من قرار مجلس الوزراء رقم (65) لسنة 2020 كما وثّقه المصدران. لا يُعدّ هذا السجل استشارة قانونية أو ضريبية.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_33KHphhCzzDl6XZkVnT7IF",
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
        "inputTokens": 1336,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59909,
    "cacheReadInputTokens": 59909,
    "cacheWriteInputTokenCount": 1336,
    "cacheWriteInputTokens": 1336,
    "inputTokens": 1,
    "outputTokens": 4703,
    "serverToolUsage": {},
    "totalTokens": 65949
  },
  "metrics": {
    "latencyMs": 43689
  }
}
```

### Model text, verbatim

لدي الآن كل المعطيات اللازمة. سأجمع الملفات الثلاثة وأحفظها.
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
        "text": "لدي الآن كل المعطيات اللازمة. سأجمع الملفات الثلاثة وأحفظها."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "trc-decision-record-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "calculations.csv",
                "content": "category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed\ntrc_registered,50,500,550,250,800\ntrc_unregistered_natural,50,1000,1050,250,1300\ntrc_unregistered_legal,50,1750,1800,250,2050\ncommercial_activity,50,500,550,250,800\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"fees\": {\n    \"prepaid_before_submission\": true,\n    \"refundable_if_rejected\": false,\n    \"tax_group_discount_supported\": false\n  },\n  \"clocks\": {\n    \"complete_application_workdays\": 10,\n    \"complete_application_start_note\": \"يبدأ العدّ من تاريخ استلام الهيئة للطلب كاملاً (بعد دفع الرسوم الكاملة)؛ المصدر: بطاقة الخدمة س 410 ودليل TPGTR1 ص53-14\",\n    \"paper_after_payment_workdays\": 5,\n    \"paper_after_payment_start_note\": \"يبدأ العدّ من تاريخ إتمام سداد رسوم النسخة المطبوعة؛ المصدر: بطاقة الخدمة س411 ودليل TPGTR1 ص53-18\",\n    \"international_form_workdays\": 10,\n    \"international_form_start_note\": \"يبدأ العدّ من تاريخ استلام الهيئة للنموذج الدولي المكتمل وسداد رسوم الشهادة المقابلة؛ المصدر: بطاقة الخدمة س412 ودليل TPGTR1 ص55-19\",\n    \"international_form_noncompletion_workdays\": 30,\n    \"international_form_noncompletion_note\": \"إذا لم يُقدَّم النموذج الدولي ولم تُسدَّد الرسوم خلال 30 يوم عمل، لا تُعالَج عملية الختم ويُطلب تقديم طلب جديد؛ المصدر: بطاقة الخدمة س415\",\n    \"combined_paper_and_form_workdays\": 10,\n    \"combined_paper_and_form_note\": \"عند طلب نسخة ورقية ونموذج دولي معاً، تُعالَج النسخة الورقية فقط بعد وصول النموذج الدولي إلى الهيئة، ويتم إنجاز الطلب خلال 10 أيام عمل من تاريخ تقديم النموذج؛ المصدر: بطاقة الخدمة س417-418\"\n  },\n  \"eligibility_routes\": {\n    \"trc_registered\": \"الأشخاص الطبيعيون أو الاعتباريون لديهم رقم تسجيل ضريبي نشط لضريبة الشركات (CT TRN)؛ يؤدي التسجيل إلى تخفيض رسوم المراجعة إلى 500 درهم وملء البيانات تلقائياً. المصدر: بطاقة الخدمة س473\",\n    \"trc_unregistered_natural\": \"الشخص الطبيعي الذي لا يحمل CT TRN؛ رسوم مراجعة 1000 درهم. المصدر: بطاقة الخدمة س397-398\",\n    \"trc_unregistered_legal\": \"الشخص الاعتباري الذي لا يحمل CT TRN؛ رسوم مراجعة 1750 درهم. المصدر: بطاقة الخدمة س399-400. ملاحظة: فروع الشركات الأجنبية والشركات الخارجية (Offshore) غير مؤهلة. المصدر: بطاقة الخدمة س534\",\n    \"commercial_activity\": \"الشخص الاعتباري المسجل لضريبة القيمة المضافة بـ VAT TRN نشط؛ رسوم مراجعة 500 درهم. المصدر: بطاقة الخدمة س395 وس536\",\n    \"tax_group_note\": \"مجموعة ضريبة الشركات ليست كياناً مسجلاً ولا تحظى بأي تخفيض في الرسوم، ولا تُعدّ مقيماً ضريبياً في الدولة؛ يمكن لكل عضو في المجموعة تقديم طلب فردي. المصدر: بطاقة الخدمة س404-405\"\n  },\n  \"precedence\": {\n    \"service_card_over_guide\": \"تُعلن بطاقة الخدمة (آخر تحديث أكتوبر 2026) صراحةً أنها المرجع المعتمد عند أي اختلاف عن دليل TPGTR1 (أكتوبر 2024/مايو 2025)، وذلك حتى تحديث الدليل. المصدر: بطاقة الخدمة س422\",\n    \"fees_consistent\": \"رسوم الشهادة الإلكترونية ورسوم النسخة المطبوعة متطابقة تماماً بين المصدرين (50 درهم تقديم، 500/1000/1750 درهم مراجعة، 250 درهم نسخة مطبوعة). المصدر: بطاقة الخدمة س391-400 ودليل TPGTR1 ص53-54\",\n    \"clocks_consistent\": \"مدد المعالجة متطابقة بين المصدرين: 10 أيام للطلب الكامل، 5 أيام للنسخة الورقية، 10 أيام للنموذج الدولي. المصدر: بطاقة الخدمة س410-412 ودليل TPGTR1 ص53-14 وص55-19\",\n    \"commercial_activity_not_in_guide\": \"دليل TPGTR1 لا يتناول شهادة الأنشطة التجارية ورسومها؛ رسومها (500 درهم مراجعة + 50 درهم تقديم) مذكورة في بطاقة الخدمة فقط. المصدر: بطاقة الخدمة س395\",\n    \"noncompletion_30days_only_in_card\": \"شرط إعادة الطلب عند عدم تقديم النموذج الدولي في غضون 30 يوم عمل مذكور في بطاقة الخدمة (أكتوبر 2026) ولم يرد بهذه الصياغة في نص TPGTR1 المتاح (مايو 2025). المصدر: بطاقة الخدمة س415-416\"\n  },\n  \"unknown_inputs\": {\n    \"applicant_type\": null,\n    \"tax_registration\": null,\n    \"residence_evidence\": null,\n    \"treaty\": null,\n    \"actual_due_date\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة: لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم\n\n## المصادر المستخدمة\n\n| المصدر | المعرّف | تاريخ آخر تحديث |\n|--------|---------|----------------|\n| بطاقة خدمة إصدار شهادات الموطن الضريبي والأنشطة التجارية | AE-FTA-CERTIFICATES | أكتوبر 22, 2026 |\n| دليل TPGTR1 — المقيم الضريبي وشهادة الموطن الضريبي | AE-FTA-TRC-GUIDE | مايو 2025 (بناءً على عنوان الوثيقة؛ غلاف الدليل يشير إلى أكتوبر 2024) |\n\n---\n\n## 1. الرسوم تُدفع قبل المراجعة ولا تُعاد عند الرفض\n\nتنص بطاقة الخدمة صراحةً على أن **الرسوم المطبقة لا يجوز استردادها في حالة رفض الطلب** [AE-FTA-CERTIFICATES#p1:L390-L390]، وأن على مقدم الطلب سداد الرسوم **كاملةً قبل إتمام عملية تقديم الطلب** [AE-FTA-CERTIFICATES#p1:L402-L403]. يؤكد دليل TPGTR1 أن رسوم التقديم البالغة 50 درهماً **غير مستردة** [AE-FTA-TRC-GUIDE#p53:L22-L23].\n\nالنتيجة: دفع الرسوم لا يعني الموافقة على الطلب، بل هو شرط للشروع في المراجعة فقط.\n\n---\n\n## 2. مدة المعالجة مشروطة باكتمال الطلب\n\nتبدأ مدة الـ **10 أيام عمل** من **تاريخ استلام الطلب كاملاً** [AE-FTA-CERTIFICATES#p1:L410-L410]، [AE-FTA-TRC-GUIDE#p53:L14-L14]. إذا طلبت الهيئة معلومات إضافية، يُوقف العدّاد ويملك مقدم الطلب **30 يوم عمل للرد** [AE-FTA-TRC-GUIDE#p53:L15-L16]. وفي حالة النموذج الدولي، تبدأ مدة الـ 10 أيام من استلام النموذج **المكتمل** وسداد الرسوم ذات الصلة [AE-FTA-CERTIFICATES#p1:L412-L412]، [AE-FTA-TRC-GUIDE#p55:L19-L19].\n\nالنتيجة: المدد المذكورة هي **أهداف إجرائية** مشروطة باكتمال الملف، وليست ضمانات تسليم مطلقة.\n\n---\n\n## 3. الأهلية تُقيَّم فعلياً لا شكلياً\n\n- يُشترط أن يكون الشخص الاعتباري مؤسَّساً **لمدة 12 شهراً على الأقل** [AE-FTA-CERTIFICATES#p1:L527-L527].\n- الأشخاص الاعتباريون يلزمهم استيفاء معايير قرار مجلس الوزراء رقم (85) لسنة 2022 [AE-FTA-CERTIFICATES#p1:L529-L530].\n- **فروع الشركات الأجنبية والشركات الخارجية (Offshore)** غير مؤهلة [AE-FTA-CERTIFICATES#p1:L534-L534].\n- للشهادة الصادرة بموجب اتفاقية DTA قد يشترط الطرف الآخر أن يكون مقدم الطلب مسجلاً في ضريبة الشركات [AE-FTA-CERTIFICATES#p1:L471-L472].\n- للهيئة سلطة **سحب الشهادة** في أي وقت إذا ثبت وجود معلومات غير صحيحة أو تغيّر في الحقائق [AE-FTA-TRC-GUIDE#p53:L11-L13].\n\nالنتيجة: استيفاء متطلبات التسجيل ودفع الرسوم لا يضمن إصدار الشهادة؛ الأهلية الفعلية (حضور، إدارة وسيطرة، معايير الإقامة) هي المحدِّد الحقيقي.\n\n---\n\n## 4. النسخة الورقية والنموذج الدولي: قيود إضافية\n\n- التوصيل البريدي للنسخ المطبوعة **داخل الإمارات فقط** [AE-FTA-CERTIFICATES#p1:L509-L510]، [AE-FTA-TRC-GUIDE#p53:L19-L19].\n- إذا طُلبت النسخة الورقية والنموذج الدولي معاً، **لا تُعالَج النسخة الورقية إلا بعد وصول النموذج**، مما قد يُطيل المدة الإجمالية [AE-FTA-CERTIFICATES#p1:L417-L418].\n- عدم تقديم النموذج الدولي أو سداد رسومه في غضون **30 يوم عمل** يُلغي معالجة الختم ويستوجب إعادة الطلب كاملاً [AE-FTA-CERTIFICATES#p1:L415-L416].\n\n---\n\n## 5. أولوية المصادر\n\nعند أي تعارض بين بطاقة الخدمة ودليل TPGTR1، **تُعدّ بطاقة الخدمة المحدَّثة (أغسطس 2026) هي المرجع المعتمد** ريثما يُحدَّث الدليل [AE-FTA-CERTIFICATES#p1:L422-L422]. شهادة الأنشطة التجارية ورسومها **لا تظهر في TPGTR1** وترد في بطاقة الخدمة فقط [AE-FTA-CERTIFICATES#p1:L395-L395].\n\n---\n\n## 6. مدخلات غير محددة (unknown_inputs)\n\nلم يُزوَّد هذا التحليل بأيٍّ من: نوع مقدم الطلب، حالة التسجيل الضريبي، إثباتات الإقامة، الاتفاقية المعنية، أو تاريخ استحقاق فعلي. جميع القيم **null** في result.json تعكس هذا التحفظ. أي تحديد للرسوم الفعلية أو الأهلية أو المدد يتطلب الإجابة على هذه المدخلات أولاً.\n\n---\n\n*أُعدَّ هذا السجل من مصادر أولية رسمية. المبالغ الواردة مأخوذة من قرار مجلس الوزراء رقم (65) لسنة 2020 كما وثّقه المصدران. لا يُعدّ هذا السجل استشارة قانونية أو ضريبية.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_33KHphhCzzDl6XZkVnT7IF",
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
          "toolUseId": "tooluse_33KHphhCzzDl6XZkVnT7IF",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/calculations.csv",
                    "sha256": "4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb",
                    "bytes": 258
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "a96d1bc412f20947ea966d5434b7b8e12b50eed5e47e33c0f331124101fd9b22",
                    "bytes": 5021
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "f2a345912ee8d5924778e25cc5509e0b131b6e79fd9e93d3b50f3ec1f0405995",
                    "bytes": 5492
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
  "number": 28,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 78126,
    "output_tokens": 1890,
    "total_tokens": 80016,
    "provider_total_tokens": 80016,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 61245,
    "cache_write_input_tokens": 16880
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 20.609523434999574
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ. إليك ملخص شامل لكل ما أُنجز:\n\n---\n\n## ✅ المسارات المحلية للملفات المحفوظة\n\n| الملف | المسار |\n|-------|--------|\n| `calculations.csv` | `bundle/revision-1/calculations.csv` |\n| `result.json` | `bundle/revision-1/result.json` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n## 📊 ملخص سجل القرار والرسوم\n\n### أولاً: calculations.csv — الرسوم بالدرهم\n\n| الفئة | رسوم التقديم | رسوم المراجعة | إجمالي إلكتروني | رسوم النسخة الورقية | إجمالي نسخة ورقية واحدة |\n|-------|------------|-------------|----------------|-------------------|----------------------|\n| **trc_registered** (مسجل CT) | 50 | 500 | **550** | 250 | **800** |\n| **trc_unregistered_natural** (طبيعي غير مسجل) | 50 | 1,000 | **1,050** | 250 | **1,300** |\n| **trc_unregistered_legal** (اعتباري غير مسجل) | 50 | 1,750 | **1,800** | 250 | **2,050** |\n| **commercial_activity** (الأنشطة التجارية) | 50 | 500 | **550** | 250 | **800** |\n\n> مصدر الرسوم: بطاقة الخدمة [AE-FTA-CERTIFICATES#p1:L391-L400] ودليل TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L26] و[AE-FTA-TRC-GUIDE#p54:L1-L7] — الرقمان متطابقان تماماً.\n> ملاحظة على الأنشطة التجارية: رسومها ذُكرت في بطاقة الخدمة فقط [AE-FTA-CERTIFICATES#p1:L395-L395] ولا تظهر في TPGTR1 لأن الدليل مخصص لشهادة الموطن فقط.\n\n---\n\n### ثانياً: result.json — نقاط جوهرية\n\n**fees (الرسوم):**\n- `prepaid_before_submission: true` — الدفع الكامل **قبل** إتمام التقديم [AE-FTA-CERTIFICATES#p1:L402-L403]\n- `refundable_if_rejected: false` — لا استرداد عند الرفض [AE-FTA-CERTIFICATES#p1:L390-L390]، [AE-FTA-TRC-GUIDE#p53:L22-L23]\n- `tax_group_discount_supported: false` — مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً ولا تستفيد من أي تخفيض [AE-FTA-CERTIFICATES#p1:L404-L405]\n\n**clocks (المدد):**\n- **10 أيام عمل** لمعالجة الطلب الكامل (من تاريخ الاستلام الكامل) [AE-FTA-CERTIFICATES#p1:L410-L410]، [AE-FTA-TRC-GUIDE#p53:L14-L14]\n- **5 أيام عمل** للنسخة الورقية (من تاريخ إتمام سداد رسومها) [AE-FTA-CERTIFICATES#p1:L411-L411]، [AE-FTA-TRC-GUIDE#p53:L18-L18]\n- **10 أيام عمل** للنموذج الدولي (من استلام النموذج المكتمل والرسوم) [AE-FTA-CERTIFICATES#p1:L412-L412]، [AE-FTA-TRC-GUIDE#p55:L19-L19]\n- **30 يوم عمل** حد أقصى لتقديم النموذج الدولي وإلا أُلغي الطلب [AE-FTA-CERTIFICATES#p1:L415-L416]\n- **10 أيام عمل** عند الجمع بين نسخة ورقية ونموذج دولي (تُعالَج النسخة بعد وصول النموذج) [AE-FTA-CERTIFICATES#p1:L417-L418]\n\n**unknown_inputs:** جميعها **null** لأن الطلب لم يتضمن: نوع مقدم الطلب، حالة التسجيل الضريبي، إثبات الإقامة، الاتفاقية المعنية، أو تاريخ استحقاق فعلي.\n\n---\n\n### ثالثاً: الأولوية بين المصدرين (precedence)\n\n- بطاقة الخدمة (آخر تحديث أكتوبر 2026) **تُقدَّم على** دليل TPGTR1 (مايو 2025) عند أي تعارض [AE-FTA-CERTIFICATES#p1:L422-L422]\n- الرسوم والمدد **متطابقة** بين المصدرين\n- شرط إعادة الطلب عند عدم تقديم النموذج الدولي خلال 30 يوماً: **وارد في البطاقة فقط** [AE-FTA-CERTIFICATES#p1:L415-L416]، غير موجود بهذه الصياغة في TPGTR1 المتاح\n\n---\n\n### رابعاً: review.md — لماذا الرسوم والمدد لا تضمن الأهلية ولا التسليم\n\nالملف يوثّق أربعة محاور:\n1. **الرسوم تُدفع قبل المراجعة** لا مقابل نتيجة محددة — الرفض ممكن وبلا استرداد\n2. **المدد مشروطة** بكمال الملف — توقف عند طلب معلومات إضافية\n3. **الأهلية تُقيَّم فعلياً** بمعايير الإقامة والإدارة والسيطرة — للهيئة حق سحب الشهادة لاحقاً\n4. **النسخة الورقية والنموذج الدولي** مقيَّدة بقيود جغرافية وإجرائية إضافية"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 16880,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 61245,
    "cacheReadInputTokens": 61245,
    "cacheWriteInputTokenCount": 16880,
    "cacheWriteInputTokens": 16880,
    "inputTokens": 1,
    "outputTokens": 1890,
    "serverToolUsage": {},
    "totalTokens": 80016
  },
  "metrics": {
    "latencyMs": 19594
  }
}
```

### Model text, verbatim

تم الحفظ. إليك ملخص شامل لكل ما أُنجز:

---

## ✅ المسارات المحلية للملفات المحفوظة

| الملف | المسار |
|-------|--------|
| `calculations.csv` | `bundle/revision-1/calculations.csv` |
| `result.json` | `bundle/revision-1/result.json` |
| `review.md` | `bundle/revision-1/review.md` |

---

## 📊 ملخص سجل القرار والرسوم

### أولاً: calculations.csv — الرسوم بالدرهم

| الفئة | رسوم التقديم | رسوم المراجعة | إجمالي إلكتروني | رسوم النسخة الورقية | إجمالي نسخة ورقية واحدة |
|-------|------------|-------------|----------------|-------------------|----------------------|
| **trc_registered** (مسجل CT) | 50 | 500 | **550** | 250 | **800** |
| **trc_unregistered_natural** (طبيعي غير مسجل) | 50 | 1,000 | **1,050** | 250 | **1,300** |
| **trc_unregistered_legal** (اعتباري غير مسجل) | 50 | 1,750 | **1,800** | 250 | **2,050** |
| **commercial_activity** (الأنشطة التجارية) | 50 | 500 | **550** | 250 | **800** |

> مصدر الرسوم: بطاقة الخدمة [AE-FTA-CERTIFICATES#p1:L391-L400] ودليل TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L26] و[AE-FTA-TRC-GUIDE#p54:L1-L7] — الرقمان متطابقان تماماً.
> ملاحظة على الأنشطة التجارية: رسومها ذُكرت في بطاقة الخدمة فقط [AE-FTA-CERTIFICATES#p1:L395-L395] ولا تظهر في TPGTR1 لأن الدليل مخصص لشهادة الموطن فقط.

---

### ثانياً: result.json — نقاط جوهرية

**fees (الرسوم):**
- `prepaid_before_submission: true` — الدفع الكامل **قبل** إتمام التقديم [AE-FTA-CERTIFICATES#p1:L402-L403]
- `refundable_if_rejected: false` — لا استرداد عند الرفض [AE-FTA-CERTIFICATES#p1:L390-L390]، [AE-FTA-TRC-GUIDE#p53:L22-L23]
- `tax_group_discount_supported: false` — مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً ولا تستفيد من أي تخفيض [AE-FTA-CERTIFICATES#p1:L404-L405]

**clocks (المدد):**
- **10 أيام عمل** لمعالجة الطلب الكامل (من تاريخ الاستلام الكامل) [AE-FTA-CERTIFICATES#p1:L410-L410]، [AE-FTA-TRC-GUIDE#p53:L14-L14]
- **5 أيام عمل** للنسخة الورقية (من تاريخ إتمام سداد رسومها) [AE-FTA-CERTIFICATES#p1:L411-L411]، [AE-FTA-TRC-GUIDE#p53:L18-L18]
- **10 أيام عمل** للنموذج الدولي (من استلام النموذج المكتمل والرسوم) [AE-FTA-CERTIFICATES#p1:L412-L412]، [AE-FTA-TRC-GUIDE#p55:L19-L19]
- **30 يوم عمل** حد أقصى لتقديم النموذج الدولي وإلا أُلغي الطلب [AE-FTA-CERTIFICATES#p1:L415-L416]
- **10 أيام عمل** عند الجمع بين نسخة ورقية ونموذج دولي (تُعالَج النسخة بعد وصول النموذج) [AE-FTA-CERTIFICATES#p1:L417-L418]

**unknown_inputs:** جميعها **null** لأن الطلب لم يتضمن: نوع مقدم الطلب، حالة التسجيل الضريبي، إثبات الإقامة، الاتفاقية المعنية، أو تاريخ استحقاق فعلي.

---

### ثالثاً: الأولوية بين المصدرين (precedence)

- بطاقة الخدمة (آخر تحديث أكتوبر 2026) **تُقدَّم على** دليل TPGTR1 (مايو 2025) عند أي تعارض [AE-FTA-CERTIFICATES#p1:L422-L422]
- الرسوم والمدد **متطابقة** بين المصدرين
- شرط إعادة الطلب عند عدم تقديم النموذج الدولي خلال 30 يوماً: **وارد في البطاقة فقط** [AE-FTA-CERTIFICATES#p1:L415-L416]، غير موجود بهذه الصياغة في TPGTR1 المتاح

---

### رابعاً: review.md — لماذا الرسوم والمدد لا تضمن الأهلية ولا التسليم

الملف يوثّق أربعة محاور:
1. **الرسوم تُدفع قبل المراجعة** لا مقابل نتيجة محددة — الرفض ممكن وبلا استرداد
2. **المدد مشروطة** بكمال الملف — توقف عند طلب معلومات إضافية
3. **الأهلية تُقيَّم فعلياً** بمعايير الإقامة والإدارة والسيطرة — للهيئة حق سحب الشهادة لاحقاً
4. **النسخة الورقية والنموذج الدولي** مقيَّدة بقيود جغرافية وإجرائية إضافية
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 27,
    "agent_steps": 31,
    "user_turns": 0,
    "input_tokens": 1265322,
    "output_tokens": 9048,
    "total_tokens": 1274370,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 28,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1265322,
      "output_tokens": 9048,
      "total_tokens": 1274370
    },
    "bedrock_usage": {
      "uncached_input_tokens": 30,
      "cache_read_input_tokens": 1195155,
      "cache_write_input_tokens": 70137,
      "output_tokens": 9048
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 30,
      "cache_read_input_tokens": 1195155,
      "cache_write_input_tokens": 70137,
      "output_tokens": 9048
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/calculations.csv](artifacts/bundle/revision-1/calculations.csv) — 258 bytes; SHA-256 `4e15abb938181d90f2e5efbcd9c330062dae2da9f1a7cd30e604fce81b37c7cb`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 5021 bytes; SHA-256 `a96d1bc412f20947ea966d5434b7b8e12b50eed5e47e33c0f331124101fd9b22`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5492 bytes; SHA-256 `f2a345912ee8d5924778e25cc5509e0b131b6e79fd9e93d3b50f3ec1f0405995`.
