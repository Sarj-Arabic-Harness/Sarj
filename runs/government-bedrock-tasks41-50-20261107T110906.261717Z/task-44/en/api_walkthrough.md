# Exact Bedrock Converse walkthrough — GOV-TA-AE-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-008-ar",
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
    "conditions_sha256": "a61445d38a8c0974355c129662ef04558b51812449d9149ba32d7ec8b1cb8c53",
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
        "text": "ابنِ مقارنة قابلة للتدقيق لإصدار بطاقة منشأة بين الجهات الحكومية والقطاع الخاص وشركات المناطق الحرة. استخرج اشتراطات كل فئة ووثائقها، وافصل الرسوم السنوية والاشتراك والضمانات والغرامات. احفظ result.json بمفاتيح categories,penalties,unknown_inputs. categories كائن بمفتاحي government,private؛ لكل فئة application_fee_aed,annual_issue_fee_aed,smart_fee_aed,system_subscription_aed أعداد وrequirements,documents قائمتان. أضف داخل private tourism_guarantee_aed,system_guarantee_aed,guarantee_deposit_fee_aed أعداداً. penalties يحتوي noncompliance_aed,inactive_establishment_visas_aed,smart_services_misuse_aed أعداداً. unknown_inputs يحتوي applicant_category,years,tourism_status,local_emirate_requirements,payable_total بقيم null. اكتب review.md يوضح أي مبالغ لا يجوز جمعها في فاتورة عامة ولماذا، وبيّن مسار المنطقة الحرة وشروط المخولين بالتوقيع. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8604,
    "output_tokens": 28,
    "total_tokens": 8632,
    "provider_total_tokens": 8632,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7988,
    "cache_write_input_tokens": 613
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6959325679999893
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
            "toolUseId": "tooluse_QcgzXWLFJBnJqG9kzX43bx",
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
        "inputTokens": 613,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7988,
    "cacheReadInputTokens": 7988,
    "cacheWriteInputTokenCount": 613,
    "cacheWriteInputTokens": 613,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8632
  },
  "metrics": {
    "latencyMs": 971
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
          "toolUseId": "tooluse_QcgzXWLFJBnJqG9kzX43bx",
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
          "toolUseId": "tooluse_QcgzXWLFJBnJqG9kzX43bx",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-ICP-ESTABLISHMENT",
                    "title": "إصدار بطاقة منشأة",
                    "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:48:44.527034+00:00",
                    "sha256": "33f2375db5de4d983a79ffb64f56a3ccf9bcdc27c1e5698c38938dfba877c0cc",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      356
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
    "input_tokens": 8833,
    "output_tokens": 89,
    "total_tokens": 8922,
    "provider_total_tokens": 8922,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8601,
    "cache_write_input_tokens": 231
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.203903662999892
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
              "document_id": "AE-ICP-ESTABLISHMENT",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_o8oVqkYYju02i8l2SKds9G",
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
        "inputTokens": 231,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8601,
    "cacheReadInputTokens": 8601,
    "cacheWriteInputTokenCount": 231,
    "cacheWriteInputTokens": 231,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 8922
  },
  "metrics": {
    "latencyMs": 1474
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
            "document_id": "AE-ICP-ESTABLISHMENT",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_o8oVqkYYju02i8l2SKds9G",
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
          "toolUseId": "tooluse_o8oVqkYYju02i8l2SKds9G",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-ESTABLISHMENT",
                  "title": "إصدار بطاقة منشأة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:44.527034+00:00",
                  "sha256": "33f2375db5de4d983a79ffb64f56a3ccf9bcdc27c1e5698c38938dfba877c0cc",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    356
                  ]
                },
                "page": 1,
                "total_lines": 356,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "Skip to content <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d#primary>"
                  },
                  {
                    "line": 2,
                    "text": "[image: شعار الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ] https://icp.gov.ae/wp-content/uploads/2026/08/logo-resized.webp <https://icp.gov.ae> Logo"
                  },
                  {
                    "line": 3,
                    "text": "[image: نظام تصنيف النجوم العالمي للخدمات] https://icp.gov.ae/wp-content/uploads/2026/05/4-stars-img-resized.webp Gold star Logo"
                  },
                  {
                    "line": 4,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d>"
                  },
                  {
                    "line": 5,
                    "text": "[image: UAE GOV LOGO] https://icp.gov.ae/wp-content/uploads/2024/12/UAE-gov-logo-1-208x300-1.webp <https://u.ae/ar/>"
                  },
                  {
                    "line": 6,
                    "text": "الرئيسية <https://icp.gov.ae/>"
                  },
                  {
                    "line": 7,
                    "text": "عن الهيئة <https://icp.gov.ae/about-icp/>"
                  },
                  {
                    "line": 8,
                    "text": "show submenu for \"عن الهيئة\""
                  },
                  {
                    "line": 9,
                    "text": "نبذة <https://icp.gov.ae/about-icp/overview-ar/>"
                  },
                  {
                    "line": 10,
                    "text": "استراتيجية الهيئة 2023-2026 <https://icp.gov.ae/about-icp/ica-strategy/>"
                  },
                  {
                    "line": 11,
                    "text": "القوانين والتشريعات <https://icp.gov.ae/about-icp/laws-and-legislation/>"
                  },
                  {
                    "line": 12,
                    "text": "السياسات المؤسسية <https://icp.gov.ae/about-icp/icp-corporate-policies/>"
                  },
                  {
                    "line": 13,
                    "text": "الشركاء الاستراتيجيين <https://icp.gov.ae/about-icp/strategic-partners/>"
                  },
                  {
                    "line": 14,
                    "text": "المسؤولية المجتمعية <https://icp.gov.ae/about-icp/csr/>"
                  },
                  {
                    "line": 15,
                    "text": "رحلة تطوير جواز السفر الإماراتي <https://icp.gov.ae/about-icp/new-generation-of-uae-passport/>"
                  },
                  {
                    "line": 16,
                    "text": "جهود الهيئة في الاستدامة <https://icp.gov.ae/about-icp/ica-sustainability-efforts/>"
                  },
                  {
                    "line": 17,
                    "text": "جمارك الإمارات <https://icp.gov.ae/about-icp/uae-customs/>"
                  },
                  {
                    "line": 18,
                    "text": "منصات <https://icp.gov.ae/platform/>"
                  },
                  {
                    "line": 19,
                    "text": "مصطلحات الهيئة <https://icp.gov.ae/about-icp/ica-terminology/>"
                  },
                  {
                    "line": 20,
                    "text": "الخدمات <https://icp.gov.ae/services/>"
                  },
                  {
                    "line": 21,
                    "text": "show submenu for \"الخدمات\""
                  },
                  {
                    "line": 22,
                    "text": "دليل الخدمات التفاعلي <https://icp.gov.ae/services/interactive-services/>"
                  },
                  {
                    "line": 23,
                    "text": "دليل منظومة الإقامة الذهبية <https://icp.gov.ae/services/uae-golden-residency/>"
                  },
                  {
                    "line": 24,
                    "text": "دليل منظومة الإقامة الزرقاء <https://icp.gov.ae/services/uae-blue-residency/>"
                  },
                  {
                    "line": 25,
                    "text": "دليل منظومة الإقامة الخضراء <https://icp.gov.ae/services/uae-green-residency/>"
                  },
                  {
                    "line": 26,
                    "text": "وعد الإمارات <https://icp.gov.ae/services/happiness-formula/>"
                  },
                  {
                    "line": 27,
                    "text": "خدمات مشتركة <https://icp.gov.ae/services/shared-services/>"
                  },
                  {
                    "line": 28,
                    "text": "طلب المقارنة المعيارية <https://icp.gov.ae/services/benchmarking-service-request/>"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الرقمية <https://icp.gov.ae/digital-participation/>"
                  },
                  {
                    "line": 30,
                    "text": "show submenu for \"المشاركة الرقمية\""
                  },
                  {
                    "line": 31,
                    "text": "مدونة الهيئة <https://icp.gov.ae/digital-participation/blog/>"
                  },
                  {
                    "line": 32,
                    "text": "سياسة المشاركة الرقمية <https://icp.gov.ae/digital-participation/e-participation-policy/>"
                  },
                  {
                    "line": 33,
                    "text": "تواصل مع المدير العام <https://icp.gov.ae/digital-participation/contact-dg/>"
                  },
                  {
                    "line": 34,
                    "text": "نتائج القرار الإلكتروني <https://icp.gov.ae/digital-participation/e-decision/>"
                  },
                  {
                    "line": 35,
                    "text": "المشورات <https://icp.gov.ae/digital-participation/consultations/>"
                  },
                  {
                    "line": 36,
                    "text": "أرشيف الاستطلاعات <https://icp.gov.ae/digital-participation/poll-archive/>"
                  },
                  {
                    "line": 37,
                    "text": "التلعيب <https://icp.gov.ae/digital-participation/gamification/>"
                  },
                  {
                    "line": 38,
                    "text": "شارك.امارات <https://sharik.ae/ar-AE/>"
                  },
                  {
                    "line": 39,
                    "text": "البيانات المفتوحة <https://icp.gov.ae/huge-open-data/>"
                  },
                  {
                    "line": 40,
                    "text": "المركز الإعلامي <https://icp.gov.ae/media/>"
                  },
                  {
                    "line": 41,
                    "text": "show submenu for \"المركز الإعلامي\""
                  },
                  {
                    "line": 42,
                    "text": "أخبار الهيئة <https://icp.gov.ae/media/icp-news/>"
                  },
                  {
                    "line": 43,
                    "text": "معرض الوسائط <https://icp.gov.ae/media-gallery/>"
                  },
                  {
                    "line": 44,
                    "text": "إعلانات الهيئة <https://icp.gov.ae/media/advertisement/>"
                  },
                  {
                    "line": 45,
                    "text": "مبادرات الهيئة <https://icp.gov.ae/media/ica-initiatives/>"
                  },
                  {
                    "line": 46,
                    "text": "اتصل بنا <https://icp.gov.ae/contact-us/>"
                  },
                  {
                    "line": 47,
                    "text": "Search"
                  },
                  {
                    "line": 48,
                    "text": "بحث"
                  },
                  {
                    "line": 49,
                    "text": "Close modal"
                  },
                  {
                    "line": 50,
                    "text": "البحث في الموقع"
                  },
                  {
                    "line": 51,
                    "text": "Search ابدأ في الكتابه للبحث"
                  },
                  {
                    "line": 52,
                    "text": "Submit Search"
                  },
                  {
                    "line": 53,
                    "text": "البحث المتقدم <https://icp.gov.ae/?s=>"
                  },
                  {
                    "line": 54,
                    "text": "Login <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 55,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 56,
                    "text": "إمكانية الوصول"
                  },
                  {
                    "line": 57,
                    "text": "إمكانية الوصول"
                  },
                  {
                    "line": 58,
                    "text": "تغيير اللغة"
                  },
                  {
                    "line": 59,
                    "text": "Close modal"
                  },
                  {
                    "line": 60,
                    "text": "[image: Gold Star Rating] https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/global-star.webp [image: Gold Star Rating]"
                  },
                  {
                    "line": 61,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20180%20180%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 62,
                    "text": "حصلت الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ على تصنيف 4 نجوم من قبل نظام النجوم العالمي لتصنيف الخدمات بتاريخ 19/11/2023"
                  },
                  {
                    "line": 63,
                    "text": "Close modal"
                  },
                  {
                    "line": 64,
                    "text": "English <https://icp.gov.ae/en/services-details/> عربي <https://icp.gov.ae/services-details/>"
                  },
                  {
                    "line": 65,
                    "text": "لغات اخرى"
                  },
                  {
                    "line": 66,
                    "text": "[image: Flag of Spain] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Spain.webp [image: Flag of Spain]"
                  },
                  {
                    "line": 67,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Spanish"
                  },
                  {
                    "line": 68,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d>"
                  },
                  {
                    "line": 69,
                    "text": "[image: Flag of Germany] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Germany.webp [image: Flag of Germany]"
                  },
                  {
                    "line": 70,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E German"
                  },
                  {
                    "line": 71,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d>"
                  },
                  {
                    "line": 72,
                    "text": "[image: Flag of Portuguese] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Portugal_official.webp [image: Flag of Portuguese]"
                  },
                  {
                    "line": 73,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Portuguese"
                  },
                  {
                    "line": 74,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d>"
                  },
                  {
                    "line": 75,
                    "text": "[image: Flag of France] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_France.webp [image: Flag of France]"
                  },
                  {
                    "line": 76,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E French"
                  },
                  {
                    "line": 77,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d>"
                  },
                  {
                    "line": 78,
                    "text": "[image: Flag of Russian] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Russia.webp [image: Flag of Russian]"
                  },
                  {
                    "line": 79,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Russian"
                  },
                  {
                    "line": 80,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d>"
                  },
                  {
                    "line": 81,
                    "text": "[image: Flag of China] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_the_Peoples_Republic_of_China.webp [image: Flag of China]"
                  },
                  {
                    "line": 82,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Chinese"
                  },
                  {
                    "line": 83,
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d>"
                  },
                  {
                    "line": 84,
                    "text": "إخلاء مسؤولية: يعتمد عرض محتوى الموقع الإلكتروني للهيئة بلغات أخرى على خدمة الترجمة الآلية المقدمة من Google، وعليه فإن الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ لا"
                  },
                  {
                    "line": 85,
                    "text": "تتحمل أي مسؤولية عن دقة المحتوى المترجم."
                  },
                  {
                    "line": 86,
                    "text": "الرئيسة <https://icp.gov.ae/>"
                  },
                  {
                    "line": 87,
                    "text": "الخدمات <https://icp.gov.ae/services/>"
                  },
                  {
                    "line": 88,
                    "text": "دليل الخدمات التفاعلي <https://icp.gov.ae/interactive-services/>"
                  },
                  {
                    "line": 89,
                    "text": "اصدار بطاقة منشأة"
                  },
                  {
                    "line": 90,
                    "text": "اصدار بطاقة منشأة"
                  },
                  {
                    "line": 91,
                    "text": "<javascript:;>"
                  },
                  {
                    "line": 92,
                    "text": "حول هذه الخدمة"
                  },
                  {
                    "line": 93,
                    "text": "هي خدمة تتيح إصدار بطاقة المنشأة الإلكترونية، موضحًا بها بيانات المنشأة المسجلة مثل الاسم التجاري، رقم الرخصة، الشركاء، ونوع النشاط."
                  },
                  {
                    "line": 94,
                    "text": "خطوات الخدمة"
                  },
                  {
                    "line": 95,
                    "text": "خطوات رقمية"
                  },
                  {
                    "line": 96,
                    "text": "1 تقديم الطلب عبر القنوات المعتمدة للحصول على الخدمة."
                  },
                  {
                    "line": 97,
                    "text": "تقديم الطلب عبر القنوات المعتمدة للحصول على الخدمة."
                  },
                  {
                    "line": 98,
                    "text": "2 مراجعة بيانات الطلب وتحديثها عند الحاجة."
                  },
                  {
                    "line": 99,
                    "text": "مراجعة بيانات الطلب وتحديثها عند الحاجة."
                  },
                  {
                    "line": 100,
                    "text": "3 إرفاق المستندات المطلوبة في حال عدم توفرها من خلال الربط المؤسسي."
                  },
                  {
                    "line": 101,
                    "text": "إرفاق المستندات المطلوبة في حال عدم توفرها من خلال الربط المؤسسي."
                  },
                  {
                    "line": 102,
                    "text": "4 سداد الرسوم المقررة عن الخدمة."
                  },
                  {
                    "line": 103,
                    "text": "سداد الرسوم المقررة عن الخدمة."
                  },
                  {
                    "line": 104,
                    "text": "5 اعتماد الطلب إصدار بطاقة المنشأة الإلكترونية في النظام"
                  },
                  {
                    "line": 105,
                    "text": "اعتماد الطلب إصدار بطاقة المنشأة الإلكترونية في النظام"
                  },
                  {
                    "line": 106,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 107,
                    "text": "موقع الهيئة للخدمات الذكية - المواقع الالكترونية"
                  },
                  {
                    "line": 108,
                    "text": "تطبيق الهيئة الذكي - التطبيقات الذكية"
                  },
                  {
                    "line": 109,
                    "text": "يرجى اختيار الفئة المناسبة لك من القائمة أدناه لعرض الشروط والأحكام، الرسوم، بالإضافة إلى قائمة المستندات المطلوبة."
                  },
                  {
                    "line": 110,
                    "text": "الجهات الحكومية القطاع الخاص و شركات المناطق الحرة"
                  },
                  {
                    "line": 111,
                    "text": "الأحكام والشروط"
                  },
                  {
                    "line": 112,
                    "text": "تمنح الخدمة فقط في حال توفر رخصة تجارية سارية."
                  },
                  {
                    "line": 113,
                    "text": "استكمال الإجراءات المطلوبة لاستيفاء الطلب (في حال إرجاع الطلب للتعديل)."
                  },
                  {
                    "line": 114,
                    "text": "يشترط توفر بطاقة هوية / الرقم الموحد (للزائر من لم يتم اصدار بطاقة هوية له بعد) سارية المفعول لأحد الأشخاص المخوّلين بالتوقيع، إذ لا يمكن البدء بإجراءات إصدار بطاقة المنشأة دونها."
                  },
                  {
                    "line": 115,
                    "text": "يشترط أن يتم التقديم على طلب الموافقة المبدئية وإصدار بطاقة المنشأة من خلال مزودي الخدمة المعتمدين فقط."
                  },
                  {
                    "line": 116,
                    "text": "يشترط لتقديم الخدمة توفر رخصة تجارية سارية المفعول."
                  },
                  {
                    "line": 117,
                    "text": "لشركات التابعة لسلطة المنطقة الحرة يتم تقديم على الخدمة من خلال سلطة المنطقة الحرة التي تتبعها المنشاة"
                  },
                  {
                    "line": 118,
                    "text": "في حال مخالفة أي من التعليمات أو القرارات الصادرة من الهيئة، أو الإخلال بتعهدات المنشأة أو الأفراد تجاه الهيئة، تُفرض غرامة مقدارها 2,000 درهم."
                  },
                  {
                    "line": 119,
                    "text": "في حال تم ضبط استصدار تأشيرات دخول لمنشأة لا تزاول نشاطًا، يتم تطبيق غرامة قدرها 20,000 درهم."
                  },
                  {
                    "line": 120,
                    "text": "في حال تم ضبط إساءة استخدام الخدمات الذكية، تُفرض غرامة مقدارها 2,000 درهم."
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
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
    "input_tokens": 14108,
    "output_tokens": 91,
    "total_tokens": 14199,
    "provider_total_tokens": 14199,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8832,
    "cache_write_input_tokens": 5275
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1858050509999885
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
              "document_id": "AE-ICP-ESTABLISHMENT",
              "start_line": 121,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Xo79ZvRCDEBsjrxEzXposD",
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
        "inputTokens": 5275,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8832,
    "cacheReadInputTokens": 8832,
    "cacheWriteInputTokenCount": 5275,
    "cacheWriteInputTokens": 5275,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 14199
  },
  "metrics": {
    "latencyMs": 1340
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
            "document_id": "AE-ICP-ESTABLISHMENT",
            "start_line": 121,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Xo79ZvRCDEBsjrxEzXposD",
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
          "toolUseId": "tooluse_Xo79ZvRCDEBsjrxEzXposD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-ESTABLISHMENT",
                  "title": "إصدار بطاقة منشأة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:44.527034+00:00",
                  "sha256": "33f2375db5de4d983a79ffb64f56a3ccf9bcdc27c1e5698c38938dfba877c0cc",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    356
                  ]
                },
                "page": 1,
                "total_lines": 356,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "استخدام بطاقة الهوية للمخولين بالتوقيع."
                  },
                  {
                    "line": 122,
                    "text": "استكمال الإجراءات المطلوبة لاستيفاء الطلب (في حال إرجاع الطلب للتعديل)."
                  },
                  {
                    "line": 123,
                    "text": "يشترط وجود قرار او مرسوم او قانون بإنشاء الجهة الحكومية"
                  },
                  {
                    "line": 124,
                    "text": "يشترط أن يتم التقديم على طلب الموافقة المبدئية وإصدار بطاقة المنشأة من خلال مزودي الخدمة المعتمدين فقط."
                  },
                  {
                    "line": 125,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 126,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 127,
                    "text": "رسوم الاصدار عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 128,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 129,
                    "text": "الإشتراك في النظام الإلكتروني للهيئة للمنشآت - 2000 درهم إماراتي"
                  },
                  {
                    "line": 130,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 131,
                    "text": "رسوم الاصدار عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 132,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 133,
                    "text": "ضمان مالي للمنشأة سياحية - 75000 درهم إماراتي"
                  },
                  {
                    "line": 134,
                    "text": "ضمان الاشتراك في النظام - 1000 درهم إماراتي"
                  },
                  {
                    "line": 135,
                    "text": "رسوم إيداع الضمان المالي - 20 درهم إماراتي"
                  },
                  {
                    "line": 136,
                    "text": "الإشتراك في النظام الإلكتروني للهيئة للمنشآت - 2000 درهم إماراتي"
                  },
                  {
                    "line": 137,
                    "text": "قائمة المستندات المطلوبة للخدمة"
                  },
                  {
                    "line": 138,
                    "text": "صورة من المرسوم (الاتحادي/المحلي) لتأسيس الجهة الحكومية"
                  },
                  {
                    "line": 139,
                    "text": "صورة من قرار تشكيل مجلس الإدارة."
                  },
                  {
                    "line": 140,
                    "text": "رسالة رسمية موجهة إلى الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ لطلب فتح ملف، موقعة من رئيس مجلس الإدارة أو من يفوضه"
                  },
                  {
                    "line": 141,
                    "text": "رسالة اعتماد توقيع المخولين بالتوقيع"
                  },
                  {
                    "line": 142,
                    "text": "الرخصة التجارية"
                  },
                  {
                    "line": 143,
                    "text": "الرخصة التجارية، وإذا كانت شركة ذات مسؤولية محدودة يتم إرفاق الرخصة موضحًا بها أصحاب العلاقة."
                  },
                  {
                    "line": 144,
                    "text": "رسالة اعتماد توقيع."
                  },
                  {
                    "line": 145,
                    "text": "عقد التأسيس في حالة الشراكة"
                  },
                  {
                    "line": 146,
                    "text": "أي متطلبات من قبل الحكومة المحلية \"حسب الإمارة\"التي تتبع لها المنشأة"
                  },
                  {
                    "line": 147,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login> [image: Service QR Code]"
                  },
                  {
                    "line": 148,
                    "text": "https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/Services-QR-Code.png [image: Service QR Code]"
                  },
                  {
                    "line": 149,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 150,
                    "text": "الجهة الحكومية المسؤولة"
                  },
                  {
                    "line": 151,
                    "text": "الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ"
                  },
                  {
                    "line": 152,
                    "text": "الخدمة الرئيسية"
                  },
                  {
                    "line": 153,
                    "text": "خدمات المنشأت"
                  },
                  {
                    "line": 154,
                    "text": "رمز الخدمة"
                  },
                  {
                    "line": 155,
                    "text": "377-008-001-000"
                  },
                  {
                    "line": 156,
                    "text": "إجمالي المعاملات"
                  },
                  {
                    "line": 157,
                    "text": "54086"
                  },
                  {
                    "line": 158,
                    "text": "هيكلية ونوع الخدمة"
                  },
                  {
                    "line": 159,
                    "text": "خدمة فرعية / إجرائية"
                  },
                  {
                    "line": 160,
                    "text": "مدة إتمام الخدمة"
                  },
                  {
                    "line": 161,
                    "text": "2 أيام"
                  },
                  {
                    "line": 162,
                    "text": "أوقات تقديم الخدمة"
                  },
                  {
                    "line": 163,
                    "text": "مراكز سعادة المتعاملين : حسب ساعات العمل المعلنة نظام الخدمات الذكية (الموقع والتطبيق الذكي) : 24/7"
                  },
                  {
                    "line": 164,
                    "text": "التحكم في الوصول"
                  },
                  {
                    "line": 165,
                    "text": "هذه الخدمة تتطلب تسجيل الدخول باستخدام الهوية الرقمية (UAE Pass) ما هو UAE Pass؟ <https://uaepass.ae/>"
                  },
                  {
                    "line": 166,
                    "text": "الأسئلة المتكررة"
                  },
                  {
                    "line": 167,
                    "text": "لعرض الاسئلة المتكررةانقر هنا <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 168,
                    "text": "الدعم"
                  },
                  {
                    "line": 169,
                    "text": "مركز الاتصال : 600522222 <tel:600522222> بوابة التصديق الرقمي: أنقر هنا <https://cc.icp.gov.ae/Web/landing>"
                  },
                  {
                    "line": 170,
                    "text": "جهود الهيئة في الاستدامة"
                  },
                  {
                    "line": 171,
                    "text": "[image: الهدف السادس عشر: السلام والعدل والمؤسسات] https://icp.gov.ae/wp-content/uploads/2024/12/goal_16_ar.png [image: الهدف السادس عشر: السلام والعدل والمؤسسات]"
                  },
                  {
                    "line": 172,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 173,
                    "text": "[image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف] https://icp.gov.ae/wp-content/uploads/2024/08/goal_17_ar.png [image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف]"
                  },
                  {
                    "line": 174,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 175,
                    "text": "[image: الهدف الخامس: المساواة بين الجنسين] https://icp.gov.ae/wp-content/uploads/2023/12/goal_5_ar-150x150-1.png [image: الهدف الخامس: المساواة بين الجنسين]"
                  },
                  {
                    "line": 176,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 177,
                    "text": "[image: الهدف الثامن: العمل اللائق ونمو الاقتصاد] https://icp.gov.ae/wp-content/uploads/2024/12/goal_8_ar.png [image: الهدف الثامن: العمل اللائق ونمو الاقتصاد]"
                  },
                  {
                    "line": 178,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 179,
                    "text": "معلومات مفيدة أخرى"
                  },
                  {
                    "line": 180,
                    "text": "دليل بطاقة الخدمة"
                  },
                  {
                    "line": 181,
                    "text": "تنزيل <https://icp.gov.ae/wp-content/themes/icp_v4/assets/attachments/user-manual-ar.pdf> PDF | 3.69 MB"
                  },
                  {
                    "line": 182,
                    "text": "يمكنك أيضًا زيارة أحد مراكز الخدمات في دولة الإمارات العربية المتحدة للحصول على الخدمات قائمة مراكز الخدمة <https://icp.gov.ae/customer-happiness-centers/>"
                  },
                  {
                    "line": 183,
                    "text": "الخدمات ذات الصلة"
                  },
                  {
                    "line": 184,
                    "text": "تجديد بطاقة المنشأة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6e>"
                  },
                  {
                    "line": 185,
                    "text": "خدمة تتيح تجديد بطاقة المنشأة الإلكترونية، موضحًا بها بيانات المنشأة المسجلة"
                  },
                  {
                    "line": 186,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 187,
                    "text": "إلغاء بطاقة المنشأة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6f>"
                  },
                  {
                    "line": 188,
                    "text": "خدمة يتم بموجبها إلغاء بطاقة المنشآت الحكومية والخاصة والعاملة بالمناطق الحرة."
                  },
                  {
                    "line": 189,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 190,
                    "text": "تعديل /إضافة لبطاقة المنشأة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e70>"
                  },
                  {
                    "line": 191,
                    "text": "خدمة تتيح تعديل بيانات بطاقة المنشآت للجهات الحكومية والخاصة والمناطق الحرة، وذلك لإجراء تغييرات مثل تعديل الاسم التجاري، أو التنازل، أو إضافة/إلغاء شريك"
                  },
                  {
                    "line": 192,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 193,
                    "text": "هل وجدت هذا المحتوى مفيدًا؟"
                  },
                  {
                    "line": 194,
                    "text": "يمكنك مساعدتنا على التحسين من خلال تقديم تعليقاتك حول تجربتك."
                  },
                  {
                    "line": 195,
                    "text": "[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-up.svg [image]"
                  },
                  {
                    "line": 196,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 197,
                    "text": "14"
                  },
                  {
                    "line": 198,
                    "text": "[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-down.svg [image]"
                  },
                  {
                    "line": 199,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 200,
                    "text": "0"
                  },
                  {
                    "line": 201,
                    "text": "Like"
                  },
                  {
                    "line": 202,
                    "text": "disLike"
                  },
                  {
                    "line": 203,
                    "text": "ماهي ملاحظاتك؟"
                  },
                  {
                    "line": 204,
                    "text": "تصفح الصفحة مريح وسهلتصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 205,
                    "text": "وجدت الصفحة مريحة وواضحةوجدت الصفحة مريحة وواضحة"
                  },
                  {
                    "line": 206,
                    "text": "تمكنت من الوصول للمعلومات بسهولةتمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 207,
                    "text": "سبب آخرسبب آخر"
                  },
                  {
                    "line": 208,
                    "text": "اذكر السبب الاخر"
                  },
                  {
                    "line": 209,
                    "text": "اذكره..."
                  },
                  {
                    "line": 210,
                    "text": "أرسل"
                  },
                  {
                    "line": 211,
                    "text": "تخطي"
                  },
                  {
                    "line": 212,
                    "text": "شكرا لرسالتك. لقد تم إرسالها."
                  },
                  {
                    "line": 213,
                    "text": "Close"
                  },
                  {
                    "line": 214,
                    "text": "ماهي ملاحظاتك؟"
                  },
                  {
                    "line": 215,
                    "text": "واجهتني مشكلة تقنيةواجهتني مشكلة تقنية"
                  },
                  {
                    "line": 216,
                    "text": "لم أتمكن من إيجاد المعلومات المراد الحصول عليهالم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 217,
                    "text": "المحتوى غير مفهومالمحتوى غير مفهوم"
                  },
                  {
                    "line": 218,
                    "text": "سبب آخرسبب آخر"
                  },
                  {
                    "line": 219,
                    "text": "اذكر السبب الاخر"
                  },
                  {
                    "line": 220,
                    "text": "اذكره..."
                  },
                  {
                    "line": 221,
                    "text": "أرسل"
                  },
                  {
                    "line": 222,
                    "text": "تخطي"
                  },
                  {
                    "line": 223,
                    "text": "شكرا لرسالتك. لقد تم إرسالها."
                  },
                  {
                    "line": 224,
                    "text": "Close"
                  },
                  {
                    "line": 225,
                    "text": "هل استخدمت خدماتنا مؤخرًا في أحد مراكز الخدمة أو عبر منصاتنا الرقمية؟"
                  },
                  {
                    "line": 226,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 227,
                    "text": "Close modal"
                  },
                  {
                    "line": 228,
                    "text": "يهدف نموذج قيم تجربتك معنا إلى الاستماع لآرائكم وملاحظاتكم حول تجربتكم في استخدام خدماتنا، سواء عبر مراكز سعادة المتعاملين أو من خلال منصاتنا الرقمية."
                  },
                  {
                    "line": 229,
                    "text": "ملاحظة: جميع الحقول مطلوبة باستثناء تلك التي تم تحديدها على أنها اختيارية."
                  },
                  {
                    "line": 230,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 231,
                    "text": "الاسم"
                  },
                  {
                    "line": 232,
                    "text": "ادخل اسمك"
                  },
                  {
                    "line": 233,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 234,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 235,
                    "text": "ادخل البريد الإلكتروني"
                  },
                  {
                    "line": 236,
                    "text": "يرجى التحقق من البريد الإلكتروني"
                  },
                  {
                    "line": 237,
                    "text": "رقم الهاتف"
                  },
                  {
                    "line": 238,
                    "text": "ادخل رقم الهاتف"
                  },
                  {
                    "line": 239,
                    "text": "من فضلك تحقق رقم الهاتف"
                  },
                  {
                    "line": 240,
                    "text": "الرسالة"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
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
    "input_tokens": 19009,
    "output_tokens": 146,
    "total_tokens": 19155,
    "provider_total_tokens": 19155,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14107,
    "cache_write_input_tokens": 4901
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6841316260001804
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ كل المعلومات الكافية الآن. سأقرأ السطور المتبقية للتأكد من عدم وجود بيانات إضافية."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-ICP-ESTABLISHMENT",
              "max_lines": 120,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_qnnAjchMAZQUr1M0Z6Lmfr",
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
        "inputTokens": 4901,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14107,
    "cacheReadInputTokens": 14107,
    "cacheWriteInputTokenCount": 4901,
    "cacheWriteInputTokens": 4901,
    "inputTokens": 1,
    "outputTokens": 146,
    "serverToolUsage": {},
    "totalTokens": 19155
  },
  "metrics": {
    "latencyMs": 1987
  }
}
```

### Model text, verbatim

لديّ كل المعلومات الكافية الآن. سأقرأ السطور المتبقية للتأكد من عدم وجود بيانات إضافية.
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
        "text": "لديّ كل المعلومات الكافية الآن. سأقرأ السطور المتبقية للتأكد من عدم وجود بيانات إضافية."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-ICP-ESTABLISHMENT",
            "max_lines": 120,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_qnnAjchMAZQUr1M0Z6Lmfr",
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
          "toolUseId": "tooluse_qnnAjchMAZQUr1M0Z6Lmfr",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-ESTABLISHMENT",
                  "title": "إصدار بطاقة منشأة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:48:44.527034+00:00",
                  "sha256": "33f2375db5de4d983a79ffb64f56a3ccf9bcdc27c1e5698c38938dfba877c0cc",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    356
                  ]
                },
                "page": 1,
                "total_lines": 356,
                "start_line": 241,
                "end_line": 356,
                "next_line": null,
                "lines": [
                  {
                    "line": 241,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 242,
                    "text": "تقديم"
                  },
                  {
                    "line": 243,
                    "text": "انتظر لحظة..."
                  },
                  {
                    "line": 244,
                    "text": "نشكرك علي مشاركه تقييمك"
                  },
                  {
                    "line": 245,
                    "text": "آخر تحديث في: ديسمبر 11, 2024 /"
                  },
                  {
                    "line": 246,
                    "text": "المعلومات والدعم"
                  },
                  {
                    "line": 247,
                    "text": "الأسئلة المتكررة <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 248,
                    "text": "خريطة الموقع <https://icp.gov.ae/sitemap/>"
                  },
                  {
                    "line": 249,
                    "text": "اتصل بنا <https://icp.gov.ae/contact-us/>"
                  },
                  {
                    "line": 250,
                    "text": "استفسارات الموردين <https://icp.gov.ae/suppliers-inquiries/>"
                  },
                  {
                    "line": 251,
                    "text": "منصة الاستفسارات والشكاوى <https://cc.icp.gov.ae/web/landing>"
                  },
                  {
                    "line": 252,
                    "text": "منصة الخدمات الذكية <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 253,
                    "text": "استخدامات الموقع"
                  },
                  {
                    "line": 254,
                    "text": "إخلاء المسؤولية <https://icp.gov.ae/disclaimer/>"
                  },
                  {
                    "line": 255,
                    "text": "الشروط والأحكام <https://icp.gov.ae/terms-conditions/>"
                  },
                  {
                    "line": 256,
                    "text": "حقوق الطبع والنشر <https://icp.gov.ae/copyrights/>"
                  },
                  {
                    "line": 257,
                    "text": "إمكانية الوصول <https://icp.gov.ae/accessibility/>"
                  },
                  {
                    "line": 258,
                    "text": "بيان النفاذية الرقمية <https://icp.gov.ae/digital-accessibility-statement/>"
                  },
                  {
                    "line": 259,
                    "text": "مركز المعلومات"
                  },
                  {
                    "line": 260,
                    "text": "منصة الأفكار الإبداعية <https://afkar.icp.gov.ae/frmLogin.aspx>"
                  },
                  {
                    "line": 261,
                    "text": "مراكز سعادة المتعاملين <https://icp.gov.ae/customer-happiness-centers/>"
                  },
                  {
                    "line": 262,
                    "text": "الأسئلة المتكررة <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 263,
                    "text": "الجولة الافتراضية 360 <https://icp.gov.ae/360/>"
                  },
                  {
                    "line": 264,
                    "text": "برنامج القارئ الإلكتروني لبطاقة الهوية <https://icp.gov.ae/id-card-benefits/sdk-toolkit/>"
                  },
                  {
                    "line": 265,
                    "text": "بوابة التصديق الرقمي <https://icp.gov.ae/ica-validation-gateway/>"
                  },
                  {
                    "line": 266,
                    "text": "الخدمات الالكترونية"
                  },
                  {
                    "line": 267,
                    "text": "الاستعلام عن حالة الطلب <https://icp.gov.ae/id-card-status/>"
                  },
                  {
                    "line": 268,
                    "text": "إصدار بطاقة هوية جديدة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5a>"
                  },
                  {
                    "line": 269,
                    "text": "إصدار تأشيرة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e60>"
                  },
                  {
                    "line": 270,
                    "text": "إصدار تصريح إقامة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
                  },
                  {
                    "line": 271,
                    "text": "اصدار بطاقة منشأة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d>"
                  },
                  {
                    "line": 272,
                    "text": "إصدار بيانات أسرة جديدة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e76>"
                  },
                  {
                    "line": 273,
                    "text": "[image: Tawasul site] https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/tawasul.png [image: Tawasul site]"
                  },
                  {
                    "line": 274,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E <https://171.ae/ar/?lang=ar>"
                  },
                  {
                    "line": 275,
                    "text": "171 <tel:171>"
                  },
                  {
                    "line": 276,
                    "text": "للتواصل من داخل الدولة 600522222 <tel:600522222>"
                  },
                  {
                    "line": 277,
                    "text": "للتواصل من خارج الدولة +971600522222 <tel:+971600522222>"
                  },
                  {
                    "line": 278,
                    "text": "© 2026 الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ. جميع الحقوق محفوظة آخر تحديث تم في 07/11/2026"
                  },
                  {
                    "line": 279,
                    "text": "تابعنا على:"
                  },
                  {
                    "line": 280,
                    "text": "facebook <https://www.facebook.com/UAEICP/>"
                  },
                  {
                    "line": 281,
                    "text": "instagram <https://instagram.com/uaeicp?igshid=MmVlMjlkMTBhMg==>"
                  },
                  {
                    "line": 282,
                    "text": "LinkedIn <https://www.linkedin.com/company/uae-icp/>"
                  },
                  {
                    "line": 283,
                    "text": "X Platform <https://x.com/uaeicp?s=11&t=t0-rpqAj6wxXoZ5B4S5u2A>"
                  },
                  {
                    "line": 284,
                    "text": "YouTube <https://www.youtube.com/c/IdentityandCitizenshipUAE_ICAUAE>"
                  },
                  {
                    "line": 285,
                    "text": "اختيار الدردشة الفورية"
                  },
                  {
                    "line": 286,
                    "text": "نبض المتعامل <javascript:;>"
                  },
                  {
                    "line": 287,
                    "text": "بحث <https://icp.gov.ae/?s=>"
                  },
                  {
                    "line": 288,
                    "text": "الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ"
                  },
                  {
                    "line": 289,
                    "text": "انت تغادر https://icp.gov.ae وتدخل إلى موقع لا تتحكم فيه الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ و من الممكن ان يحتوي على سياسة محتوى و خصوصية مختلفتين"
                  },
                  {
                    "line": 290,
                    "text": "0 لا تظهر لي هذه الرسالة مرة أخرى"
                  },
                  {
                    "line": 291,
                    "text": "استمرار"
                  },
                  {
                    "line": 292,
                    "text": "البقاء في هذا الموقع"
                  },
                  {
                    "line": 293,
                    "text": "Close modal"
                  },
                  {
                    "line": 294,
                    "text": "الدردشة الحية"
                  },
                  {
                    "line": 295,
                    "text": "الدعم والمحادثة المباشرة مع موظف الدعم."
                  },
                  {
                    "line": 296,
                    "text": "ابدا الدردشة <https://icp.gov.ae/support-agent/>"
                  },
                  {
                    "line": 297,
                    "text": "المساعد الافتراضي"
                  },
                  {
                    "line": 298,
                    "text": "المساعد الافتراضي حمد استجابة سريعة دون انتظار"
                  },
                  {
                    "line": 299,
                    "text": "ابدا الدردشة"
                  },
                  {
                    "line": 300,
                    "text": "نحن نستخدم ملفات تعريف الارتباط لتخصيص هذا الموقع"
                  },
                  {
                    "line": 301,
                    "text": "يتيح موقعنا البرامج النصية (مثل ملفات تعريف الارتباط) القادرة على قراءة وتخزين وكتابة المعلومات على متصفحك وجهازك. باستخدام موقعنا، فإنك توافق على جمع البيانات كما هو موضح في سياسة"
                  },
                  {
                    "line": 302,
                    "text": "الخصوصية الخاصة بنا. <https://icp.gov.ae/privacy-policy/>"
                  },
                  {
                    "line": 303,
                    "text": "قبول <javascript:;> رفض <javascript:;>"
                  },
                  {
                    "line": 304,
                    "text": "Complete select-option/category associations from HTML attributes; no category is selected for the task."
                  },
                  {
                    "line": 305,
                    "text": "{\"select\": \"customerclassifications\", \"option_value\": \"GovernmentAuthorities\", \"label\": \"الجهات الحكومية\"}"
                  },
                  {
                    "line": 306,
                    "text": "{\"category\": \"GovernmentAuthorities\", \"panel_class\": \"info-table terms-info GovernmentAuthorities \"}"
                  },
                  {
                    "line": 307,
                    "text": "استخدام بطاقة الهوية  للمخولين بالتوقيع."
                  },
                  {
                    "line": 308,
                    "text": "استكمال الإجراءات المطلوبة لاستيفاء الطلب (في حال إرجاع الطلب للتعديل)."
                  },
                  {
                    "line": 309,
                    "text": "يشترط وجود قرار او مرسوم او قانون بإنشاء الجهة الحكومية"
                  },
                  {
                    "line": 310,
                    "text": "يشترط أن يتم التقديم على طلب الموافقة المبدئية وإصدار بطاقة المنشأة من خلال مزودي الخدمة المعتمدين فقط."
                  },
                  {
                    "line": 311,
                    "text": "{\"category\": \"GovernmentAuthorities\", \"panel_class\": \"info-table fees-info GovernmentAuthorities  \"}"
                  },
                  {
                    "line": 312,
                    "text": "رسوم الطلب                                                                             - 100                                                                             درهم"
                  },
                  {
                    "line": 313,
                    "text": "إماراتي"
                  },
                  {
                    "line": 314,
                    "text": "رسوم الاصدار عن كل سنة                                                                              - 100"
                  },
                  {
                    "line": 315,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 316,
                    "text": "رسوم الخدمات الذكية                                                                              - 100"
                  },
                  {
                    "line": 317,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 318,
                    "text": "الإشتراك في النظام الإلكتروني للهيئة للمنشآت                                                                             - 2000"
                  },
                  {
                    "line": 319,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 320,
                    "text": "{\"category\": \"GovernmentAuthorities\", \"panel_class\": \"info-table doc-info   GovernmentAuthorities  \"}"
                  },
                  {
                    "line": 321,
                    "text": "صورة من المرسوم (الاتحادي/المحلي) لتأسيس الجهة الحكومية"
                  },
                  {
                    "line": 322,
                    "text": "صورة من قرار تشكيل مجلس الإدارة."
                  },
                  {
                    "line": 323,
                    "text": "رسالة رسمية موجهة إلى الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ لطلب فتح ملف، موقعة من رئيس مجلس الإدارة أو من يفوضه"
                  },
                  {
                    "line": 324,
                    "text": "رسالة اعتماد توقيع المخولين بالتوقيع"
                  },
                  {
                    "line": 325,
                    "text": "{\"select\": \"customerclassifications\", \"option_value\": \"PrivatesectorandFreezonecompanies\", \"label\": \"القطاع الخاص و شركات المناطق الحرة\"}"
                  },
                  {
                    "line": 326,
                    "text": "{\"category\": \"PrivatesectorandFreezonecompanies\", \"panel_class\": \"info-table terms-info PrivatesectorandFreezonecompanies \"}"
                  },
                  {
                    "line": 327,
                    "text": "تمنح الخدمة فقط في حال توفر رخصة تجارية سارية."
                  },
                  {
                    "line": 328,
                    "text": "استكمال الإجراءات المطلوبة لاستيفاء الطلب (في حال إرجاع الطلب للتعديل)."
                  },
                  {
                    "line": 329,
                    "text": "يشترط توفر بطاقة هوية /  الرقم الموحد (للزائر من لم يتم اصدار بطاقة هوية له بعد) سارية المفعول لأحد الأشخاص المخوّلين بالتوقيع، إذ لا يمكن البدء بإجراءات إصدار بطاقة المنشأة دونها."
                  },
                  {
                    "line": 330,
                    "text": "يشترط أن يتم التقديم على طلب الموافقة المبدئية وإصدار بطاقة المنشأة من خلال مزودي الخدمة المعتمدين فقط."
                  },
                  {
                    "line": 331,
                    "text": "يشترط لتقديم الخدمة توفر رخصة تجارية سارية المفعول."
                  },
                  {
                    "line": 332,
                    "text": "لشركات التابعة لسلطة المنطقة الحرة يتم تقديم على الخدمة من خلال سلطة المنطقة الحرة التي تتبعها المنشاة"
                  },
                  {
                    "line": 333,
                    "text": "في حال مخالفة أي من التعليمات أو القرارات الصادرة من الهيئة، أو الإخلال بتعهدات المنشأة أو الأفراد تجاه الهيئة، تُفرض غرامة مقدارها 2,000 درهم."
                  },
                  {
                    "line": 334,
                    "text": "في حال تم ضبط استصدار تأشيرات دخول لمنشأة لا تزاول نشاطًا، يتم تطبيق غرامة قدرها 20,000 درهم."
                  },
                  {
                    "line": 335,
                    "text": "في حال تم ضبط إساءة استخدام الخدمات الذكية، تُفرض غرامة مقدارها 2,000 درهم."
                  },
                  {
                    "line": 336,
                    "text": "{\"category\": \"PrivatesectorandFreezonecompanies\", \"panel_class\": \"info-table fees-info PrivatesectorandFreezonecompanies  \"}"
                  },
                  {
                    "line": 337,
                    "text": "رسوم الطلب                                                                             - 100                                                                             درهم"
                  },
                  {
                    "line": 338,
                    "text": "إماراتي"
                  },
                  {
                    "line": 339,
                    "text": "رسوم الاصدار عن كل سنة                                                                              - 100"
                  },
                  {
                    "line": 340,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 341,
                    "text": "رسوم الخدمات الذكية                                                                              - 100"
                  },
                  {
                    "line": 342,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 343,
                    "text": "ضمان مالي للمنشأة سياحية                                                                             - 75000"
                  },
                  {
                    "line": 344,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 345,
                    "text": "ضمان الاشتراك في النظام                                                                              - 1000"
                  },
                  {
                    "line": 346,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 347,
                    "text": "رسوم إيداع الضمان المالي                                                                             - 20"
                  },
                  {
                    "line": 348,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 349,
                    "text": "الإشتراك في النظام الإلكتروني للهيئة للمنشآت                                                                             - 2000"
                  },
                  {
                    "line": 350,
                    "text": "درهم إماراتي"
                  },
                  {
                    "line": 351,
                    "text": "{\"category\": \"PrivatesectorandFreezonecompanies\", \"panel_class\": \"info-table doc-info   PrivatesectorandFreezonecompanies  \"}"
                  },
                  {
                    "line": 352,
                    "text": "الرخصة التجارية"
                  },
                  {
                    "line": 353,
                    "text": "الرخصة التجارية، وإذا كانت شركة ذات مسؤولية محدودة يتم إرفاق الرخصة موضحًا بها أصحاب العلاقة."
                  },
                  {
                    "line": 354,
                    "text": "رسالة اعتماد توقيع."
                  },
                  {
                    "line": 355,
                    "text": "عقد  التأسيس في حالة الشراكة"
                  },
                  {
                    "line": 356,
                    "text": "أي متطلبات من قبل الحكومة المحلية \"حسب الإمارة\"التي تتبع لها المنشأة"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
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
    "input_tokens": 23911,
    "output_tokens": 3835,
    "total_tokens": 27746,
    "provider_total_tokens": 27746,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19008,
    "cache_write_input_tokens": 4902
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 30.328735308999967
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لديّ كل البيانات المطلوبة. سأحفظ الآن الملفين معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "icp-establishment-card-comparison-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"categories\": {\n    \"government\": {\n      \"application_fee_aed\": 100,\n      \"annual_issue_fee_aed\": 100,\n      \"smart_fee_aed\": 100,\n      \"system_subscription_aed\": 2000,\n      \"requirements\": [\n        \"استخدام بطاقة الهوية للمخولين بالتوقيع\",\n        \"استكمال الإجراءات المطلوبة لاستيفاء الطلب في حال إرجاع الطلب للتعديل\",\n        \"يشترط وجود قرار أو مرسوم أو قانون بإنشاء الجهة الحكومية\",\n        \"يشترط أن يتم التقديم على طلب الموافقة المبدئية وإصدار بطاقة المنشأة من خلال مزودي الخدمة المعتمدين فقط\"\n      ],\n      \"documents\": [\n        \"صورة من المرسوم (الاتحادي/المحلي) لتأسيس الجهة الحكومية\",\n        \"صورة من قرار تشكيل مجلس الإدارة\",\n        \"رسالة رسمية موجهة إلى الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ لطلب فتح ملف، موقعة من رئيس مجلس الإدارة أو من يفوضه\",\n        \"رسالة اعتماد توقيع المخولين بالتوقيع\"\n      ]\n    },\n    \"private\": {\n      \"application_fee_aed\": 100,\n      \"annual_issue_fee_aed\": 100,\n      \"smart_fee_aed\": 100,\n      \"system_subscription_aed\": 2000,\n      \"tourism_guarantee_aed\": 75000,\n      \"system_guarantee_aed\": 1000,\n      \"guarantee_deposit_fee_aed\": 20,\n      \"requirements\": [\n        \"تمنح الخدمة فقط في حال توفر رخصة تجارية سارية\",\n        \"استكمال الإجراءات المطلوبة لاستيفاء الطلب في حال إرجاع الطلب للتعديل\",\n        \"يشترط توفر بطاقة هوية أو الرقم الموحد (للزائر من لم يتم إصدار بطاقة هوية له بعد) سارية المفعول لأحد الأشخاص المخوّلين بالتوقيع؛ لا يمكن البدء بإجراءات إصدار بطاقة المنشأة دونها\",\n        \"يشترط أن يتم التقديم على طلب الموافقة المبدئية وإصدار بطاقة المنشأة من خلال مزودي الخدمة المعتمدين فقط\",\n        \"يشترط لتقديم الخدمة توفر رخصة تجارية سارية المفعول\",\n        \"لشركات التابعة لسلطة المنطقة الحرة يتم تقديم الخدمة من خلال سلطة المنطقة الحرة التي تتبعها المنشأة\"\n      ],\n      \"documents\": [\n        \"الرخصة التجارية\",\n        \"الرخصة التجارية (وإذا كانت شركة ذات مسؤولية محدودة يتم إرفاق الرخصة موضحاً بها أصحاب العلاقة)\",\n        \"رسالة اعتماد توقيع\",\n        \"عقد التأسيس في حالة الشراكة\",\n        \"أي متطلبات من قبل الحكومة المحلية حسب الإمارة التي تتبع لها المنشأة\"\n      ]\n    }\n  },\n  \"penalties\": {\n    \"noncompliance_aed\": 2000,\n    \"inactive_establishment_visas_aed\": 20000,\n    \"smart_services_misuse_aed\": 2000\n  },\n  \"unknown_inputs\": {\n    \"applicant_category\": null,\n    \"years\": null,\n    \"tourism_status\": null,\n    \"local_emirate_requirements\": null,\n    \"payable_total\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة رسوم بطاقة المنشأة — ملاحظات تدقيقية\n\n## 1. المبالغ التي لا يجوز جمعها في فاتورة عامة واحدة\n\n### أ. الضمان المالي للمنشأة السياحية — 75,000 درهم\n- **السبب:** هذا المبلغ مشروط بكون المنشأة ذات طابع **سياحي**، ولا ينطبق على جميع منشآت القطاع الخاص. وفق ما ورد في الوثيقة [AE-ICP-ESTABLISHMENT#p1:L133-L133]، يُذكر هذا الضمان ضمن فئة \"القطاع الخاص وشركات المناطق الحرة\" دون تحديد المنشآت غير السياحية. وبالتالي إدراجه في أي فاتورة دون التحقق من `tourism_status` يُعدّ خطأً محاسبياً.\n- **القيمة المجهولة:** `tourism_status` = null في `unknown_inputs`.\n\n### ب. ضمان الاشتراك في النظام — 1,000 درهم ورسوم الإيداع — 20 درهم\n- **السبب:** هذان البندان [AE-ICP-ESTABLISHMENT#p1:L134-L135] مرتبطان بالضمان المالي وليسا رسوماً تشغيلية. لا يجوز دمجهما مع رسوم الإصدار الاعتيادية (100+100+100+2000 درهم) في فاتورة موحدة لأي منشأة دون التحقق من أنها تستوجب الضمان.\n\n### ج. رسوم الإصدار السنوية — تتوقف على عدد السنوات\n- **السبب:** رسوم الإصدار محددة \"عن كل سنة\" [AE-ICP-ESTABLISHMENT#p1:L127، L131]، ما يعني أن المبلغ الإجمالي رهن بعدد سنوات الإصدار المطلوبة (`years` = null). لا يمكن إصدار فاتورة إجمالية دون هذه المعلومة.\n\n### د. متطلبات الحكومة المحلية — مجهولة\n- **السبب:** الوثيقة تُشير إلى \"أي متطلبات من قبل الحكومة المحلية حسب الإمارة\" [AE-ICP-ESTABLISHMENT#p1:L146، L356] دون تحديد قيمة مالية أو إجراء ثابت. هذه المتطلبات تتفاوت بحسب الإمارة وتُسجَّل في `local_emirate_requirements` = null.\n\n---\n\n## 2. مسار المنطقة الحرة\n\nبموجب الاشتراط الصريح في الوثيقة [AE-ICP-ESTABLISHMENT#p1:L117، L332]:\n\n> \"لشركات التابعة لسلطة المنطقة الحرة يتم تقديم الخدمة من خلال سلطة المنطقة الحرة التي تتبعها المنشأة\"\n\n- شركات المناطق الحرة **لا تتقدم مباشرة** عبر منصة الهيئة الذكية، بل عبر **سلطة المنطقة الحرة المختصة**.\n- تندرج هذه الشركات تحت تصنيف **\"القطاع الخاص وشركات المناطق الحرة\"** في النظام [AE-ICP-ESTABLISHMENT#p1:L325]، مما يعني خضوعها للرسوم ذاتها في حال اكتمال الإجراءات.\n- المستندات المطلوبة لها هي ذاتها المطلوبة للقطاع الخاص [AE-ICP-ESTABLISHMENT#p1:L352-L356] مع احتمال وجود متطلبات إضافية من سلطة المنطقة الحرة غير مذكورة في هذه الوثيقة.\n\n---\n\n## 3. شروط المخوّلين بالتوقيع\n\n### للجهات الحكومية [AE-ICP-ESTABLISHMENT#p1:L307-L310، L321-L324]:\n- وجود قرار أو مرسوم أو قانون إنشاء الجهة.\n- تقديم رسالة رسمية موقعة من **رئيس مجلس الإدارة أو من يفوضه**.\n- رسالة اعتماد توقيع المخوّلين بالتوقيع.\n- بطاقة هوية سارية للمخوّلين بالتوقيع.\n\n### للقطاع الخاص وشركات المناطق الحرة [AE-ICP-ESTABLISHMENT#p1:L329-L330، L354]:\n- بطاقة هوية **أو الرقم الموحد** (للزوار الذين لم يُصدر لهم بطاقة هوية بعد) سارية المفعول لأحد المخوّلين — شرط لا يمكن البدء دونه.\n- رسالة اعتماد توقيع.\n- يجب التقديم من خلال **مزودي الخدمة المعتمدين** فقط (ينطبق على كلا الفئتين).\n\n---\n\n## 4. ملخص الرسوم القابلة للتحقق\n\n| البند | الجهات الحكومية | القطاع الخاص / المناطق الحرة |\n|---|---|---|\n| رسوم الطلب | 100 درهم | 100 درهم |\n| رسوم الإصدار (لكل سنة) | 100 درهم × عدد السنوات | 100 درهم × عدد السنوات |\n| رسوم الخدمات الذكية | 100 درهم | 100 درهم |\n| الاشتراك في النظام الإلكتروني | 2,000 درهم | 2,000 درهم |\n| ضمان مالي (منشآت سياحية فقط) | غير مطبق | 75,000 درهم |\n| ضمان الاشتراك في النظام | غير مطبق | 1,000 درهم |\n| رسوم إيداع الضمان | غير مطبق | 20 درهم |\n\n> **تنبيه:** لا يمكن احتساب `payable_total` دون معرفة: فئة المتقدم، عدد السنوات، الحالة السياحية للمنشأة.\n\n---\n\n## 5. مصادر الأدلة\n\nجميع البيانات مستخرجة من وثيقة واحدة محتجزة:\n- **الوثيقة:** `AE-ICP-ESTABLISHMENT` — \"إصدار بطاقة منشأة\"\n- **المصدر الأصلي:** https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d\n- **تاريخ الالتقاط:** 2026-11-07 (ليس تاريخ سريان)\n- **ملاحظة:** المراجعة البشرية المستقلة للاستخراج لا تزال معلقة (`human_review_pending: true`).\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_UhMjx1ztf0g7TCn12Z0ex9",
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
        "inputTokens": 4902,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19008,
    "cacheReadInputTokens": 19008,
    "cacheWriteInputTokenCount": 4902,
    "cacheWriteInputTokens": 4902,
    "inputTokens": 1,
    "outputTokens": 3835,
    "serverToolUsage": {},
    "totalTokens": 27746
  },
  "metrics": {
    "latencyMs": 29356
  }
}
```

### Model text, verbatim

ممتاز. لديّ كل البيانات المطلوبة. سأحفظ الآن الملفين معاً.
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
        "text": "ممتاز. لديّ كل البيانات المطلوبة. سأحفظ الآن الملفين معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "icp-establishment-card-comparison-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"categories\": {\n    \"government\": {\n      \"application_fee_aed\": 100,\n      \"annual_issue_fee_aed\": 100,\n      \"smart_fee_aed\": 100,\n      \"system_subscription_aed\": 2000,\n      \"requirements\": [\n        \"استخدام بطاقة الهوية للمخولين بالتوقيع\",\n        \"استكمال الإجراءات المطلوبة لاستيفاء الطلب في حال إرجاع الطلب للتعديل\",\n        \"يشترط وجود قرار أو مرسوم أو قانون بإنشاء الجهة الحكومية\",\n        \"يشترط أن يتم التقديم على طلب الموافقة المبدئية وإصدار بطاقة المنشأة من خلال مزودي الخدمة المعتمدين فقط\"\n      ],\n      \"documents\": [\n        \"صورة من المرسوم (الاتحادي/المحلي) لتأسيس الجهة الحكومية\",\n        \"صورة من قرار تشكيل مجلس الإدارة\",\n        \"رسالة رسمية موجهة إلى الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ لطلب فتح ملف، موقعة من رئيس مجلس الإدارة أو من يفوضه\",\n        \"رسالة اعتماد توقيع المخولين بالتوقيع\"\n      ]\n    },\n    \"private\": {\n      \"application_fee_aed\": 100,\n      \"annual_issue_fee_aed\": 100,\n      \"smart_fee_aed\": 100,\n      \"system_subscription_aed\": 2000,\n      \"tourism_guarantee_aed\": 75000,\n      \"system_guarantee_aed\": 1000,\n      \"guarantee_deposit_fee_aed\": 20,\n      \"requirements\": [\n        \"تمنح الخدمة فقط في حال توفر رخصة تجارية سارية\",\n        \"استكمال الإجراءات المطلوبة لاستيفاء الطلب في حال إرجاع الطلب للتعديل\",\n        \"يشترط توفر بطاقة هوية أو الرقم الموحد (للزائر من لم يتم إصدار بطاقة هوية له بعد) سارية المفعول لأحد الأشخاص المخوّلين بالتوقيع؛ لا يمكن البدء بإجراءات إصدار بطاقة المنشأة دونها\",\n        \"يشترط أن يتم التقديم على طلب الموافقة المبدئية وإصدار بطاقة المنشأة من خلال مزودي الخدمة المعتمدين فقط\",\n        \"يشترط لتقديم الخدمة توفر رخصة تجارية سارية المفعول\",\n        \"لشركات التابعة لسلطة المنطقة الحرة يتم تقديم الخدمة من خلال سلطة المنطقة الحرة التي تتبعها المنشأة\"\n      ],\n      \"documents\": [\n        \"الرخصة التجارية\",\n        \"الرخصة التجارية (وإذا كانت شركة ذات مسؤولية محدودة يتم إرفاق الرخصة موضحاً بها أصحاب العلاقة)\",\n        \"رسالة اعتماد توقيع\",\n        \"عقد التأسيس في حالة الشراكة\",\n        \"أي متطلبات من قبل الحكومة المحلية حسب الإمارة التي تتبع لها المنشأة\"\n      ]\n    }\n  },\n  \"penalties\": {\n    \"noncompliance_aed\": 2000,\n    \"inactive_establishment_visas_aed\": 20000,\n    \"smart_services_misuse_aed\": 2000\n  },\n  \"unknown_inputs\": {\n    \"applicant_category\": null,\n    \"years\": null,\n    \"tourism_status\": null,\n    \"local_emirate_requirements\": null,\n    \"payable_total\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة رسوم بطاقة المنشأة — ملاحظات تدقيقية\n\n## 1. المبالغ التي لا يجوز جمعها في فاتورة عامة واحدة\n\n### أ. الضمان المالي للمنشأة السياحية — 75,000 درهم\n- **السبب:** هذا المبلغ مشروط بكون المنشأة ذات طابع **سياحي**، ولا ينطبق على جميع منشآت القطاع الخاص. وفق ما ورد في الوثيقة [AE-ICP-ESTABLISHMENT#p1:L133-L133]، يُذكر هذا الضمان ضمن فئة \"القطاع الخاص وشركات المناطق الحرة\" دون تحديد المنشآت غير السياحية. وبالتالي إدراجه في أي فاتورة دون التحقق من `tourism_status` يُعدّ خطأً محاسبياً.\n- **القيمة المجهولة:** `tourism_status` = null في `unknown_inputs`.\n\n### ب. ضمان الاشتراك في النظام — 1,000 درهم ورسوم الإيداع — 20 درهم\n- **السبب:** هذان البندان [AE-ICP-ESTABLISHMENT#p1:L134-L135] مرتبطان بالضمان المالي وليسا رسوماً تشغيلية. لا يجوز دمجهما مع رسوم الإصدار الاعتيادية (100+100+100+2000 درهم) في فاتورة موحدة لأي منشأة دون التحقق من أنها تستوجب الضمان.\n\n### ج. رسوم الإصدار السنوية — تتوقف على عدد السنوات\n- **السبب:** رسوم الإصدار محددة \"عن كل سنة\" [AE-ICP-ESTABLISHMENT#p1:L127، L131]، ما يعني أن المبلغ الإجمالي رهن بعدد سنوات الإصدار المطلوبة (`years` = null). لا يمكن إصدار فاتورة إجمالية دون هذه المعلومة.\n\n### د. متطلبات الحكومة المحلية — مجهولة\n- **السبب:** الوثيقة تُشير إلى \"أي متطلبات من قبل الحكومة المحلية حسب الإمارة\" [AE-ICP-ESTABLISHMENT#p1:L146، L356] دون تحديد قيمة مالية أو إجراء ثابت. هذه المتطلبات تتفاوت بحسب الإمارة وتُسجَّل في `local_emirate_requirements` = null.\n\n---\n\n## 2. مسار المنطقة الحرة\n\nبموجب الاشتراط الصريح في الوثيقة [AE-ICP-ESTABLISHMENT#p1:L117، L332]:\n\n> \"لشركات التابعة لسلطة المنطقة الحرة يتم تقديم الخدمة من خلال سلطة المنطقة الحرة التي تتبعها المنشأة\"\n\n- شركات المناطق الحرة **لا تتقدم مباشرة** عبر منصة الهيئة الذكية، بل عبر **سلطة المنطقة الحرة المختصة**.\n- تندرج هذه الشركات تحت تصنيف **\"القطاع الخاص وشركات المناطق الحرة\"** في النظام [AE-ICP-ESTABLISHMENT#p1:L325]، مما يعني خضوعها للرسوم ذاتها في حال اكتمال الإجراءات.\n- المستندات المطلوبة لها هي ذاتها المطلوبة للقطاع الخاص [AE-ICP-ESTABLISHMENT#p1:L352-L356] مع احتمال وجود متطلبات إضافية من سلطة المنطقة الحرة غير مذكورة في هذه الوثيقة.\n\n---\n\n## 3. شروط المخوّلين بالتوقيع\n\n### للجهات الحكومية [AE-ICP-ESTABLISHMENT#p1:L307-L310، L321-L324]:\n- وجود قرار أو مرسوم أو قانون إنشاء الجهة.\n- تقديم رسالة رسمية موقعة من **رئيس مجلس الإدارة أو من يفوضه**.\n- رسالة اعتماد توقيع المخوّلين بالتوقيع.\n- بطاقة هوية سارية للمخوّلين بالتوقيع.\n\n### للقطاع الخاص وشركات المناطق الحرة [AE-ICP-ESTABLISHMENT#p1:L329-L330، L354]:\n- بطاقة هوية **أو الرقم الموحد** (للزوار الذين لم يُصدر لهم بطاقة هوية بعد) سارية المفعول لأحد المخوّلين — شرط لا يمكن البدء دونه.\n- رسالة اعتماد توقيع.\n- يجب التقديم من خلال **مزودي الخدمة المعتمدين** فقط (ينطبق على كلا الفئتين).\n\n---\n\n## 4. ملخص الرسوم القابلة للتحقق\n\n| البند | الجهات الحكومية | القطاع الخاص / المناطق الحرة |\n|---|---|---|\n| رسوم الطلب | 100 درهم | 100 درهم |\n| رسوم الإصدار (لكل سنة) | 100 درهم × عدد السنوات | 100 درهم × عدد السنوات |\n| رسوم الخدمات الذكية | 100 درهم | 100 درهم |\n| الاشتراك في النظام الإلكتروني | 2,000 درهم | 2,000 درهم |\n| ضمان مالي (منشآت سياحية فقط) | غير مطبق | 75,000 درهم |\n| ضمان الاشتراك في النظام | غير مطبق | 1,000 درهم |\n| رسوم إيداع الضمان | غير مطبق | 20 درهم |\n\n> **تنبيه:** لا يمكن احتساب `payable_total` دون معرفة: فئة المتقدم، عدد السنوات، الحالة السياحية للمنشأة.\n\n---\n\n## 5. مصادر الأدلة\n\nجميع البيانات مستخرجة من وثيقة واحدة محتجزة:\n- **الوثيقة:** `AE-ICP-ESTABLISHMENT` — \"إصدار بطاقة منشأة\"\n- **المصدر الأصلي:** https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d\n- **تاريخ الالتقاط:** 2026-11-07 (ليس تاريخ سريان)\n- **ملاحظة:** المراجعة البشرية المستقلة للاستخراج لا تزال معلقة (`human_review_pending: true`).\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_UhMjx1ztf0g7TCn12Z0ex9",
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
          "toolUseId": "tooluse_UhMjx1ztf0g7TCn12Z0ex9",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "e0114d2c3ebc05e6fe0e1972d7055fa31ce4a9b63d80428b68c3329d6f1f9ec3",
                    "bytes": 3468
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "0cc054f71ea9b2312b72a6a91bac9d5eb8fc75e53a49903c319f61be044f7473",
                    "bytes": 5764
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
    "input_tokens": 38750,
    "output_tokens": 1603,
    "total_tokens": 40353,
    "provider_total_tokens": 40353,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23910,
    "cache_write_input_tokens": 14839
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 17.70756633300016
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الملخص الكامل:\n\n---\n\n## ✅ المسارات المحلية المحفوظة\n\n| الملف | المسار |\n|---|---|\n| `result.json` | `bundle/revision-1/result.json` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n## 📊 ملخص المقارنة القابلة للتدقيق\n\n### مصدر البيانات\nجميع البيانات مستخرجة حصراً من وثيقة `AE-ICP-ESTABLISHMENT` — صفحة \"إصدار بطاقة منشأة\" على موقع الهيئة الاتحادية للهوية والجنسية.\n\n---\n\n### الرسوم — مقارنة الفئتين\n\n| البند | الجهات الحكومية | القطاع الخاص / المناطق الحرة |\n|---|---|---|\n| رسوم الطلب | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L126-L126] | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L130-L130] |\n| رسوم الإصدار (عن كل سنة) | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L127-L127] | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L131-L131] |\n| رسوم الخدمات الذكية | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L128-L128] | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L132-L132] |\n| الاشتراك في النظام الإلكتروني | **2,000 درهم** [AE-ICP-ESTABLISHMENT#p1:L129-L129] | **2,000 درهم** [AE-ICP-ESTABLISHMENT#p1:L136-L136] |\n| ضمان مالي (منشأة سياحية فقط) | ❌ غير مطبّق | **75,000 درهم** [AE-ICP-ESTABLISHMENT#p1:L133-L133] |\n| ضمان الاشتراك في النظام | ❌ غير مطبّق | **1,000 درهم** [AE-ICP-ESTABLISHMENT#p1:L134-L134] |\n| رسوم إيداع الضمان المالي | ❌ غير مطبّق | **20 درهم** [AE-ICP-ESTABLISHMENT#p1:L135-L135] |\n\n---\n\n### الشروط والمستندات\n\n**الجهات الحكومية** [AE-ICP-ESTABLISHMENT#p1:L307-L324]:\n- شرط وجود قرار/مرسوم/قانون بإنشاء الجهة\n- رسالة رسمية موقعة من رئيس مجلس الإدارة أو من يفوضه\n- صورة قرار تشكيل مجلس الإدارة\n- رسالة اعتماد توقيع المخوّلين + بطاقات هويتهم\n\n**القطاع الخاص وشركات المناطق الحرة** [AE-ICP-ESTABLISHMENT#p1:L327-L356]:\n- رخصة تجارية سارية (شرط جوهري لا يُبدأ دونه)\n- بطاقة هوية أو الرقم الموحد للمخوّل بالتوقيع\n- رسالة اعتماد توقيع + عقد التأسيس في حالة الشراكة\n- أي متطلبات محلية حسب الإمارة (مجهولة القيمة)\n\n---\n\n### الغرامات [AE-ICP-ESTABLISHMENT#p1:L118-L120]\n\n| الحالة | المبلغ |\n|---|---|\n| مخالفة التعليمات أو الإخلال بالتعهدات | **2,000 درهم** |\n| استصدار تأشيرات لمنشأة لا تزاول نشاطاً | **20,000 درهم** |\n| إساءة استخدام الخدمات الذكية | **2,000 درهم** |\n\n---\n\n### مدخلات مجهولة (unknown_inputs = null)\n\n| المفتاح | السبب |\n|---|---|\n| `applicant_category` | لم يُحدَّد من أي فئة المتقدم |\n| `years` | رسوم الإصدار \"عن كل سنة\" — عدد السنوات غير معروف |\n| `tourism_status` | ضمان 75,000 درهم مشروط بالطابع السياحي |\n| `local_emirate_requirements` | متروكة لكل إمارة دون تحديد |\n| `payable_total` | لا يمكن حسابه دون المعلومات الأربع السابقة |\n\n---\n\n### مسار المنطقة الحرة\nشركات المناطق الحرة **لا تتقدم مباشرة** عبر منصة الهيئة، بل **عبر سلطة المنطقة الحرة التابعة لها** [AE-ICP-ESTABLISHMENT#p1:L117-L117، L332-L332]، وتقع ضمن تصنيف \"القطاع الخاص وشركات المناطق الحرة\" خاضعةً للرسوم الواردة في تلك الفئة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14839,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23910,
    "cacheReadInputTokens": 23910,
    "cacheWriteInputTokenCount": 14839,
    "cacheWriteInputTokens": 14839,
    "inputTokens": 1,
    "outputTokens": 1603,
    "serverToolUsage": {},
    "totalTokens": 40353
  },
  "metrics": {
    "latencyMs": 16797
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك الملخص الكامل:

---

## ✅ المسارات المحلية المحفوظة

| الملف | المسار |
|---|---|
| `result.json` | `bundle/revision-1/result.json` |
| `review.md` | `bundle/revision-1/review.md` |

---

## 📊 ملخص المقارنة القابلة للتدقيق

### مصدر البيانات
جميع البيانات مستخرجة حصراً من وثيقة `AE-ICP-ESTABLISHMENT` — صفحة "إصدار بطاقة منشأة" على موقع الهيئة الاتحادية للهوية والجنسية.

---

### الرسوم — مقارنة الفئتين

| البند | الجهات الحكومية | القطاع الخاص / المناطق الحرة |
|---|---|---|
| رسوم الطلب | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L126-L126] | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L130-L130] |
| رسوم الإصدار (عن كل سنة) | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L127-L127] | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L131-L131] |
| رسوم الخدمات الذكية | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L128-L128] | **100 درهم** [AE-ICP-ESTABLISHMENT#p1:L132-L132] |
| الاشتراك في النظام الإلكتروني | **2,000 درهم** [AE-ICP-ESTABLISHMENT#p1:L129-L129] | **2,000 درهم** [AE-ICP-ESTABLISHMENT#p1:L136-L136] |
| ضمان مالي (منشأة سياحية فقط) | ❌ غير مطبّق | **75,000 درهم** [AE-ICP-ESTABLISHMENT#p1:L133-L133] |
| ضمان الاشتراك في النظام | ❌ غير مطبّق | **1,000 درهم** [AE-ICP-ESTABLISHMENT#p1:L134-L134] |
| رسوم إيداع الضمان المالي | ❌ غير مطبّق | **20 درهم** [AE-ICP-ESTABLISHMENT#p1:L135-L135] |

---

### الشروط والمستندات

**الجهات الحكومية** [AE-ICP-ESTABLISHMENT#p1:L307-L324]:
- شرط وجود قرار/مرسوم/قانون بإنشاء الجهة
- رسالة رسمية موقعة من رئيس مجلس الإدارة أو من يفوضه
- صورة قرار تشكيل مجلس الإدارة
- رسالة اعتماد توقيع المخوّلين + بطاقات هويتهم

**القطاع الخاص وشركات المناطق الحرة** [AE-ICP-ESTABLISHMENT#p1:L327-L356]:
- رخصة تجارية سارية (شرط جوهري لا يُبدأ دونه)
- بطاقة هوية أو الرقم الموحد للمخوّل بالتوقيع
- رسالة اعتماد توقيع + عقد التأسيس في حالة الشراكة
- أي متطلبات محلية حسب الإمارة (مجهولة القيمة)

---

### الغرامات [AE-ICP-ESTABLISHMENT#p1:L118-L120]

| الحالة | المبلغ |
|---|---|
| مخالفة التعليمات أو الإخلال بالتعهدات | **2,000 درهم** |
| استصدار تأشيرات لمنشأة لا تزاول نشاطاً | **20,000 درهم** |
| إساءة استخدام الخدمات الذكية | **2,000 درهم** |

---

### مدخلات مجهولة (unknown_inputs = null)

| المفتاح | السبب |
|---|---|
| `applicant_category` | لم يُحدَّد من أي فئة المتقدم |
| `years` | رسوم الإصدار "عن كل سنة" — عدد السنوات غير معروف |
| `tourism_status` | ضمان 75,000 درهم مشروط بالطابع السياحي |
| `local_emirate_requirements` | متروكة لكل إمارة دون تحديد |
| `payable_total` | لا يمكن حسابه دون المعلومات الأربع السابقة |

---

### مسار المنطقة الحرة
شركات المناطق الحرة **لا تتقدم مباشرة** عبر منصة الهيئة، بل **عبر سلطة المنطقة الحرة التابعة لها** [AE-ICP-ESTABLISHMENT#p1:L117-L117، L332-L332]، وتقع ضمن تصنيف "القطاع الخاص وشركات المناطق الحرة" خاضعةً للرسوم الواردة في تلك الفئة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 5,
    "agent_steps": 8,
    "user_turns": 0,
    "input_tokens": 113215,
    "output_tokens": 5792,
    "total_tokens": 119007,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 6,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 113215,
      "output_tokens": 5792,
      "total_tokens": 119007
    },
    "bedrock_usage": {
      "uncached_input_tokens": 8,
      "cache_read_input_tokens": 82446,
      "cache_write_input_tokens": 30761,
      "output_tokens": 5792
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 8,
      "cache_read_input_tokens": 82446,
      "cache_write_input_tokens": 30761,
      "output_tokens": 5792
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3468 bytes; SHA-256 `e0114d2c3ebc05e6fe0e1972d7055fa31ce4a9b63d80428b68c3329d6f1f9ec3`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5764 bytes; SHA-256 `0cc054f71ea9b2312b72a6a91bac9d5eb8fc75e53a49903c319f61be044f7473`.
