# Exact Bedrock Converse walkthrough — GOV-TA-MA-004-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-004-ar",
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
    "conditions_sha256": "5c57e200f252d037966a696b03b34b235ccbe338217dc2fbc6027a6e4fe0bc0b",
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
        "text": "أعد جواباً إرشادياً مقارناً عن الدعم الاجتماعي المباشر بالمغرب: ماذا تفعل الأسرة قبل طلب الاستفادة، وكيف نفرّق إعانة الأسرة والأطفال والأيتام وبين التأمين الصحي ودعم السكن؟ وازن صفحة البرامج العامة وخبري الزيادة والأرامل. لا توجد بيانات أسرة. فسّر زمن كل خبر وما الذي يثبته وما لا يثبته عن الاستحقاق والمبالغ الحالية، وبيّن أي صياغة ملتبسة بدلاً من إصلاحها بصمت. احفظ guide.md بالشرح وأسئلة الاستكمال، وresult.json بمفاتيح increase_news_date (YYYY-MM-DD), announced_start_month (YYYY-MM), school_or_under6_first3_mad,non_school_child_mad,father_orphan_first3_mad,minimum_household_mad (أعداد تمثل القيم المعلنة في خبر الزيادة فقط)، reported_widows, widows_news_date, individual_entitlement,current_rate_verified (آخر قيمتين null عند عدم ثبوت الحالة الفردية أو استمرار الأسعار اليوم). لا تحوّل هذه الحقول إلى حاسبة تلقائية للأسر؛ فسّر شروط كل قيمة في الشرح. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 8706,
    "output_tokens": 57,
    "total_tokens": 8763,
    "provider_total_tokens": 8763,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8005,
    "cache_write_input_tokens": 698
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5644030140001632
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالاطلاع على الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_Rj1ZPKzpmjmRv14ORsIYtN",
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
        "inputTokens": 698,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8005,
    "cacheReadInputTokens": 8005,
    "cacheWriteInputTokenCount": 698,
    "cacheWriteInputTokens": 698,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 8763
  },
  "metrics": {
    "latencyMs": 1071
  }
}
```

### Model text, verbatim

سأبدأ بالاطلاع على الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بالاطلاع على الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_Rj1ZPKzpmjmRv14ORsIYtN",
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
          "toolUseId": "tooluse_Rj1ZPKzpmjmRv14ORsIYtN",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-SOCIAL",
                    "title": "الدعم الاجتماعي",
                    "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:53:37.452591+00:00",
                    "sha256": "84d6074da7f9b0c023552ca4564afca75e887035a23ac4202eba0a0119fefedf",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      176
                    ]
                  },
                  {
                    "document_id": "MA-ASD-INCREASE",
                    "title": "الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:08.939963+00:00",
                    "sha256": "5540e732ed3ed2c43546925dd3c5649e6fdaec32c266acf933d88a6ebc918505",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      137
                    ]
                  },
                  {
                    "document_id": "MA-ASD-WIDOWS",
                    "title": "استفادة390ألف أرملة من برنامج الدعم الاجتماعي المباشر",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:08.940645+00:00",
                    "sha256": "12fc434e3ae9d8b274ec185cf4380eff797fcde98f373aaff7491a492ffe5ce9",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      131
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
    "input_tokens": 10116,
    "output_tokens": 49,
    "total_tokens": 10165,
    "provider_total_tokens": 10165,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8703,
    "cache_write_input_tokens": 1412
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.377408583000033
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
              "document_id": "MA-SOCIAL"
            },
            "name": "read_document",
            "toolUseId": "tooluse_T3CLy1ivyk7yefYzPOJUBE",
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
        "inputTokens": 1412,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8703,
    "cacheReadInputTokens": 8703,
    "cacheWriteInputTokenCount": 1412,
    "cacheWriteInputTokens": 1412,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 10165
  },
  "metrics": {
    "latencyMs": 953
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
            "document_id": "MA-SOCIAL"
          },
          "name": "read_document",
          "toolUseId": "tooluse_T3CLy1ivyk7yefYzPOJUBE",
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
          "toolUseId": "tooluse_T3CLy1ivyk7yefYzPOJUBE",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SOCIAL",
                  "title": "الدعم الاجتماعي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:53:37.452591+00:00",
                  "sha256": "84d6074da7f9b0c023552ca4564afca75e887035a23ac4202eba0a0119fefedf",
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
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 15342,
    "output_tokens": 87,
    "total_tokens": 15429,
    "provider_total_tokens": 15429,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10115,
    "cache_write_input_tokens": 5226
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6381449029995565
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
              "document_id": "MA-SOCIAL",
              "start_line": 80,
              "max_lines": 96
            },
            "name": "read_document",
            "toolUseId": "tooluse_JiRqMGVB6k0mtlD8XECFM1",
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
        "inputTokens": 5226,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10115,
    "cacheReadInputTokens": 10115,
    "cacheWriteInputTokenCount": 5226,
    "cacheWriteInputTokens": 5226,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 15429
  },
  "metrics": {
    "latencyMs": 1218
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
            "document_id": "MA-SOCIAL",
            "start_line": 80,
            "max_lines": 96
          },
          "name": "read_document",
          "toolUseId": "tooluse_JiRqMGVB6k0mtlD8XECFM1",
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
          "toolUseId": "tooluse_JiRqMGVB6k0mtlD8XECFM1",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SOCIAL",
                  "title": "الدعم الاجتماعي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:53:37.452591+00:00",
                  "sha256": "84d6074da7f9b0c023552ca4564afca75e887035a23ac4202eba0a0119fefedf",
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
                "start_line": 80,
                "end_line": 175,
                "next_line": 176,
                "lines": [
                  {
                    "line": 80,
                    "text": "الإعانة الخاصة"
                  },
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
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#b7d4d8d9c3d6d4c3f7dad6c5d8d499dad6>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 22455,
    "output_tokens": 52,
    "total_tokens": 22507,
    "provider_total_tokens": 22507,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15341,
    "cache_write_input_tokens": 7113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6654128850004781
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
              "document_id": "MA-ASD-INCREASE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_7y6qvtYcGNaLoQoDAAyZ8X",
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
        "inputTokens": 7113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15341,
    "cacheReadInputTokens": 15341,
    "cacheWriteInputTokenCount": 7113,
    "cacheWriteInputTokens": 7113,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 22507
  },
  "metrics": {
    "latencyMs": 1188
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
            "document_id": "MA-ASD-INCREASE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_7y6qvtYcGNaLoQoDAAyZ8X",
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
          "toolUseId": "tooluse_7y6qvtYcGNaLoQoDAAyZ8X",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ASD-INCREASE",
                  "title": "الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:08.939963+00:00",
                  "sha256": "5540e732ed3ed2c43546925dd3c5649e6fdaec32c266acf933d88a6ebc918505",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    137
                  ]
                },
                "page": 1,
                "total_lines": 137,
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
                    "text": "Français <https://maroc.ma/fr/actualites/aide-sociale-directe-la-premiere-augmentation-entrera-en-vigueur-compter-de-la-fin-du-mois-de-novembre>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A>"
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
                    "text": "Français <https://maroc.ma/fr/actualites/aide-sociale-directe-la-premiere-augmentation-entrera-en-vigueur-compter-de-la-fin-du-mois-de-novembre>"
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
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 29556,
    "output_tokens": 90,
    "total_tokens": 29646,
    "provider_total_tokens": 29646,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22454,
    "cache_write_input_tokens": 7101
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8394289210000352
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
              "document_id": "MA-ASD-INCREASE",
              "start_line": 80,
              "max_lines": 57
            },
            "name": "read_document",
            "toolUseId": "tooluse_6p6cuH303i31N71TU7uEut",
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
        "inputTokens": 7101,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22454,
    "cacheReadInputTokens": 22454,
    "cacheWriteInputTokenCount": 7101,
    "cacheWriteInputTokens": 7101,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 29646
  },
  "metrics": {
    "latencyMs": 1286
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
            "document_id": "MA-ASD-INCREASE",
            "start_line": 80,
            "max_lines": 57
          },
          "name": "read_document",
          "toolUseId": "tooluse_6p6cuH303i31N71TU7uEut",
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
          "toolUseId": "tooluse_6p6cuH303i31N71TU7uEut",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ASD-INCREASE",
                  "title": "الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:08.939963+00:00",
                  "sha256": "5540e732ed3ed2c43546925dd3c5649e6fdaec32c266acf933d88a6ebc918505",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    137
                  ]
                },
                "page": 1,
                "total_lines": 137,
                "start_line": 80,
                "end_line": 136,
                "next_line": 137,
                "lines": [
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر ستدخل حيز التنفيذ ابتداء من نهاية نونبر الجاري"
                  },
                  {
                    "line": 83,
                    "text": "[image: Aide sociale directe: La première augmentation entrera en vigueur à compter de la fin du mois de novembre]"
                  },
                  {
                    "line": 84,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2025-11/Akhannouch.png.webp?itok=uYO7le64 الأربعاء 26 نونبر 2025"
                  },
                  {
                    "line": 85,
                    "text": "أعلن رئيس الحكومة، عزيز أخنوش، يوم الثلاثاء 25 نونبر بمجلس المستشارين، أنه في سياق مجهودات الحكومة الرامية إلى التنزيل التدريجي للورش الملكي المتعلق بنظام الدعم الاجتماعي المباشر،"
                  },
                  {
                    "line": 86,
                    "text": "وتعزيز أثره الإيجابي على المستوى المعيشي للأسر المستحقة، ستدخل الزيادة الأولى في مبالغ الدعم حيز التنفيذ ابتداء من نهاية نونبر الجاري، وذلك دون أي تغيير في سعر غاز البوتان."
                  },
                  {
                    "line": 87,
                    "text": "وأوضح السيد أخنوش خلال جلسة الأسئلة الشفوية الشهرية حول السياسة العامة، التي خصصت لموضوع \"التنمية الترابية ورهانات تحقيق العدالة المجالية\"، أنه بموجب هذه الزيادة، ستبلغ قيمة الدعم"
                  },
                  {
                    "line": 88,
                    "text": "250 درهما عن كل طفل من الأطفال الثلاثة المتمدرسين الأوائل أو دون سن السادسة، و175 درهما عن كل طفل غير متمدرس."
                  },
                  {
                    "line": 89,
                    "text": "وأضاف أنه بالنسبة للأطفال اليتامى من جهة الأب، الذين تقل أعمارهم عن ست سنوات وما زالوا يتابعون دراستهم، فسيبلغ مبلغ الدعم 375 درهما عن كل طفل من الأطفال الثلاثة الأوائل، على أن لا"
                  },
                  {
                    "line": 90,
                    "text": "يقل الحد الأدنى للدعم المباشر لكل أسرة عن 500 درهم كيف ما كانت تركيبتها، وعلى وجه التحديد الأسر التي ليس لها أطفال أو لها طفل واحد."
                  },
                  {
                    "line": 91,
                    "text": "وأبرز أن الحكومة ستعمل على تنزيل الدعم الموجه للأطفال اليتامى والمهملين، نزلاء مؤسسات الرعاية الاجتماعية لتمكينهم من الاستفادة من ثمار الدولة الاجتماعية والتضامن المؤسساتي، تجسيدا"
                  },
                  {
                    "line": 92,
                    "text": "لإرادة جلالة الملك محمد السادس، وتعزيز فرص إدماجهم اقتصاديا واجتماعيا حال بلوغهم سن الرشد."
                  },
                  {
                    "line": 93,
                    "text": "وشدد السيد أخنوش على أن خيار الدولة الاجتماعية الذي تبناه المغرب هو ثمرة مسار مهيكل نابع من إرادة ملكية سامية، تم ترسيخها بإصرار ووضوح على امتداد السنوات الخمسة والعشرين الماضية،"
                  },
                  {
                    "line": 94,
                    "text": "حيث توج هذا المسار بإطلاق ورش تعميم الحماية الاجتماعية، باعتباره امتدادا للمبادرات الملكية السامية الهادفة إلى صون كرامة المواطنين وترسيخ مقومات العدالة الاجتماعية."
                  },
                  {
                    "line": 95,
                    "text": "وأبرز أنه بفضل التعبئة الشاملة لمؤسسات الدولة ومختلف الفاعلين، تمكنت المملكة في وقت وجيز من تنفيذ برنامج الدعم الاجتماعي، حيث تشمل منظومة الدعم حاليا أزيد من 4 ملايين أسرة تضم أكثر"
                  },
                  {
                    "line": 96,
                    "text": "من 12 مليون مستفيد، من بينهم ما يفوق 5 ملايين طفل، مشمولين بالحماية ضد مخاطر الطفولة، فضلا عن ما يناهز مليون ونصف مليون مستفيد يتجاوز سنهم الستين."
                  },
                  {
                    "line": 97,
                    "text": "(ومع: 25 نونبر 2025)"
                  },
                  {
                    "line": 98,
                    "text": "مشاركة"
                  },
                  {
                    "line": 99,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 100,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 101,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 102,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 103,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 104,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 105,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 106,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 107,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 108,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 109,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 110,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 112,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 113,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 114,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 116,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 118,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 119,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 120,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 123,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 124,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 125,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 126,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 127,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 128,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 129,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 130,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 131,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 132,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 133,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 135,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 136,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#f2919d9c86939186b29f93809d91dc9f93>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 36329,
    "output_tokens": 53,
    "total_tokens": 36382,
    "provider_total_tokens": 36382,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29555,
    "cache_write_input_tokens": 6773
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7245092189996285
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
              "document_id": "MA-ASD-WIDOWS"
            },
            "name": "read_document",
            "toolUseId": "tooluse_OjCpfj3rMkDSr0gvKD15BO",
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
        "inputTokens": 6773,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29555,
    "cacheReadInputTokens": 29555,
    "cacheWriteInputTokenCount": 6773,
    "cacheWriteInputTokens": 6773,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 36382
  },
  "metrics": {
    "latencyMs": 1280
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
            "document_id": "MA-ASD-WIDOWS"
          },
          "name": "read_document",
          "toolUseId": "tooluse_OjCpfj3rMkDSr0gvKD15BO",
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
          "toolUseId": "tooluse_OjCpfj3rMkDSr0gvKD15BO",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ASD-WIDOWS",
                  "title": "استفادة390ألف أرملة من برنامج الدعم الاجتماعي المباشر",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:08.940645+00:00",
                  "sha256": "12fc434e3ae9d8b274ec185cf4380eff797fcde98f373aaff7491a492ffe5ce9",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    131
                  ]
                },
                "page": 1,
                "total_lines": 131,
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
                    "text": "Français <https://maroc.ma/fr/actualites/environ-390000-veuves-beneficient-du-programme-daide-sociale-directe>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1>"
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
                    "text": "Français <https://maroc.ma/fr/actualites/environ-390000-veuves-beneficient-du-programme-daide-sociale-directe>"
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
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 42415,
    "output_tokens": 91,
    "total_tokens": 42506,
    "provider_total_tokens": 42506,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36328,
    "cache_write_input_tokens": 6086
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9997059110000919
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
              "document_id": "MA-ASD-WIDOWS",
              "start_line": 80,
              "max_lines": 51
            },
            "name": "read_document",
            "toolUseId": "tooluse_DIciMxubtno9op9CJEoJf0",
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
        "inputTokens": 6086,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36328,
    "cacheReadInputTokens": 36328,
    "cacheWriteInputTokenCount": 6086,
    "cacheWriteInputTokens": 6086,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 42506
  },
  "metrics": {
    "latencyMs": 1521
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
            "document_id": "MA-ASD-WIDOWS",
            "start_line": 80,
            "max_lines": 51
          },
          "name": "read_document",
          "toolUseId": "tooluse_DIciMxubtno9op9CJEoJf0",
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
          "toolUseId": "tooluse_DIciMxubtno9op9CJEoJf0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ASD-WIDOWS",
                  "title": "استفادة390ألف أرملة من برنامج الدعم الاجتماعي المباشر",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:08.940645+00:00",
                  "sha256": "12fc434e3ae9d8b274ec185cf4380eff797fcde98f373aaff7491a492ffe5ce9",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    131
                  ]
                },
                "page": 1,
                "total_lines": 131,
                "start_line": 80,
                "end_line": 130,
                "next_line": 131,
                "lines": [
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "استفادة 390 ألف أرملة من برنامج الدعم الاجتماعي المباشر"
                  },
                  {
                    "line": 83,
                    "text": "[image: استفادة 390 ألف أرملة من برنامج الدعم الاجتماعي المباشر] https://maroc.ma/sites/default/files/styles/news_details/public/2026-01/Daam-veuves.png.webp?itok=q9vG_2F1 الجمعة"
                  },
                  {
                    "line": 84,
                    "text": "16 يناير 2026"
                  },
                  {
                    "line": 85,
                    "text": "أفاد الوزير المكلف بالعلاقات مع البرلمان، الناطق الرسمي باسم الحكومة، مصطفى بايتاس، يوم الخميس 15 يناير، بأن عدد الأرامل المستفيدات من برنامج الدعم الاجتماعي المباشر بلغ 390 ألف"
                  },
                  {
                    "line": 86,
                    "text": "أرملة."
                  },
                  {
                    "line": 87,
                    "text": "وأوضح السيد بايتاس، في معرض رده على سؤال خلال لقاء مع الصحافة عقب انعقاد مجلس الحكومة، أن منظومة الدعم الاجتماعي باتت تشمل 3,9 مليون أسرة، مذكرا بأن الغلاف المالي المخصص لورش تعميم"
                  },
                  {
                    "line": 88,
                    "text": "الحماية الاجتماعية بلغ 41,5 مليار درهم برسم السنة الجارية."
                  },
                  {
                    "line": 89,
                    "text": "وأكد الوزير أن أعداد المستفيدين من هذه المنظومة تضاعفت أربع مرات، لافتا إلى أن هذا الدعم يجسد أحد الركائز الأساسية لرؤية الحكومة في شقها المرتبط بإقرار الدولة الاجتماعية."
                  },
                  {
                    "line": 90,
                    "text": "وأضاف أن الحكومة منكبة على التنفيذ الفعلي لورش الدعم الاجتماعي، مؤكدا انفتاحها على مناقشة وتطوير مسار هذا الورش بما يضمن معالجة الاختلالات الممكنة."
                  },
                  {
                    "line": 91,
                    "text": "(ومع: 15 يناير 2026)"
                  },
                  {
                    "line": 92,
                    "text": "مشاركة"
                  },
                  {
                    "line": 93,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 94,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 95,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 96,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 97,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 98,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 99,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 100,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 101,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 102,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 103,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 104,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 105,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 106,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 107,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 108,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 109,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 110,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 112,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 113,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 114,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 116,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 118,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 119,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 120,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 121,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 122,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 123,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 124,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 125,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 126,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 127,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 128,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 129,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 130,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#086b67667c696b7c4865697a676b266569>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 48168,
    "output_tokens": 7151,
    "total_tokens": 55319,
    "provider_total_tokens": 55319,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42414,
    "cache_write_input_tokens": 5753
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 75.91620185200009
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أمتلك كل البيانات اللازمة. سأكتب الملفين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "morocco-asd-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# دليل إرشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\n\n> **تحذير زمني**: جميع الوثائق المرجعية مأخوذة من بوابة maroc.ma. تاريخ التقاطها نوفمبر 2026، وهو تاريخ النسخ الإلكتروني لا تاريخ سريان القرارات. خبر الزيادة نُشر بتاريخ 26 نونبر 2025 ويُشير إلى تصريح 25 نونبر 2025. خبر الأرامل نُشر بتاريخ 16 يناير 2026. صفحة البرامج العامة لا تحمل تاريخ نشر. كل حقل أدناه مُقيَّد بمصدره الزمني.\n\n---\n\n## 1. ما تفعله الأسرة قبل طلب الاستفادة\n\nتُشترط مرحلتان إلزاميتان قبل أي برنامج دعم:\n\n### المرحلة 1 — التسجيل في السجل الوطني للسكان (RNP)\n- الغرض: الحصول على **المعرف الرقمي المدني والاجتماعي**.\n- من يُسجَّل: **كافة أفراد الأسرة** بدون استثناء.\n- البوابة: rnp.ma\n- **هذه خطوة إلزامية** لا يمكن تجاوزها.\n\n> *المصدر*: [MA-SOCIAL#p1:L137-L140] — \"نظام معلوماتي يمنحك المعرف الرقمي المدني والاجتماعي، وهو خطوة إلزامية لكافة أفراد الأسرة قبل طلب أي دعم.\"\n\n### المرحلة 2 — التسجيل في السجل الاجتماعي الموحد (RSU)\n- الغرض: تسجيل الأسرة **واحتساب المؤشر الاجتماعي والاقتصادي**.\n- بناءً على هذا المؤشر مقارنةً بعتبة محددة يُقرَّر الاستحقاق.\n- البوابة: rsu.ma\n\n> *المصدر*: [MA-SOCIAL#p1:L118-L120] — \"لتسجيل الأسرة واحتساب المؤشر الاجتماعي.\"\n> [MA-SOCIAL#p1:L132-L134] — \"نظام تسجيل الأسر، يقوم باحتساب المؤشر الاجتماعي والاقتصادي لتحديد استحقاقاتك لبرامج الدعم بناءً على عتبة محددة.\"\n\n### المرحلة 3 — تقييم الاستحقاق (تلقائي)\n- معالجة الطلب آلياً بناءً على عتبة المؤشر.\n\n### المرحلة 4 — الاستفادة\n- تلقي الدعم المالي أو تفعيل الخدمة للمستحقين.\n\n> *المصدر*: [MA-SOCIAL#p1:L111-L128]\n\n**⚠️ تنبيه**: لا تُحدِّد صفحة البرامج العامة معايير العتبة الرقمية للمؤشر، ولا مدد انتظار التقييم، ولا آليات التحقق من الوضعية. هذه التفاصيل غير ثابتة في الوثائق المتاحة.\n\n---\n\n## 2. الفرق بين أنواع إعانات ASD\n\nيشمل الدعم الاجتماعي المباشر (ASD) ثلاثة أنواع من الإعانات:\n\n### أ) الإعانة الخاصة\n- **المستفيد**: الأطفال اليتامى أو المهملون **في مؤسسات الرعاية الاجتماعية**.\n- **طريقة الصرف**: تُدفع في **حساب باسم الطفل** (ليس للأسرة).\n- **الأسرة المستفيدة**: لا أسرة هنا — مستفيد مؤسسي مباشر للطفل.\n\n> *المصدر*: [MA-SOCIAL#p1:L80-L81]\n\n### ب) الإعانة الإجرائية\n- **المستفيد**: الأسر أو الأفراد في **وضعية هشاشة**، سواء كان لديهم أطفال أو لا.\n- **المبلغ**: **500 درهم شهرياً** (مبلغ ثابت).\n- **ملاحظة**: هذا المبلغ المنصوص عليه في صفحة البرامج العامة؛ وخبر الزيادة (نونبر 2025) أشار إلى أن الحد الأدنى للدعم للأسر هو 500 درهم — انظر القسم 3 أدناه لمناقشة التداخل.\n\n> *المصدر*: [MA-SOCIAL#p1:L83-L84]\n\n### ج) إعانات الحماية من المخاطر المرتبطة بالطفولة\n- **المستفيد**: الأسر الحاضنة للأطفال.\n- **المكونات** (حسب النص): منحة شهرية، دعم تكميلي حسب وضعية الطفل، منحة الولادة، ومنحة الدخول المدرسي.\n\n> *المصدر*: [MA-SOCIAL#p1:L86-L87]\n\n**⚠️ صياغة ملتبسة**: صفحة البرامج العامة لا تُميِّز بوضوح بين ما تُسمّيه \"إعانة إجرائية\" (الـ500 درهم) وبين الإعانات التفصيلية لكل طفل الواردة في خبر الزيادة. الصفحة العامة تصف الـ500 درهم بوصفها الإعانة الإجرائية، بينما الخبر يُشير إليها كـ\"حد أدنى\" للأسر ضمن منظومة الدعم الشامل بعد الزيادة. لا يمكن الجزم بأنهما يُشيران إلى نفس الآلية بعينها أم أن أحدهما طوَّر الآخر.\n\n---\n\n## 3. خبر الزيادة (نونبر 2025) — المبالغ المُعلنة وحدودها\n\n**زمن الخبر**: نُشر في 26 نونبر 2025، ويُوثِّق تصريح رئيس الحكومة أمام مجلس المستشارين بتاريخ 25 نونبر 2025. قال النص حرفياً إن الزيادة ستدخل حيز التنفيذ \"ابتداء من نهاية نونبر الجاري\".\n\n> *المصدر*: [MA-ASD-INCREASE#p1:L84-L86]\n\n### المبالغ المُعلنة في خبر الزيادة (هذه أرقام إعلان، لا أرقام تحقق)\n\n| الفئة | المبلغ الشهري المُعلن |\n|---|---|\n| كل طفل من الأطفال الثلاثة الأوائل، متمدرس أو دون السادسة | **250 درهماً** |\n| كل طفل غير متمدرس | **175 درهماً** |\n| يتيم الأب، دون سن السادسة أو لا يزال يتابع دراسته (الثلاثة الأوائل) | **375 درهماً** |\n| الحد الأدنى للدعم المباشر لأي أسرة (مهما كانت تركيبتها، حتى بدون أطفال أو طفل واحد) | **500 درهم** |\n\n> *المصدر*: [MA-ASD-INCREASE#p1:L87-L90]\n\n**ما يُثبته هذا الخبر**: أن رئيس الحكومة أعلن هذه المبالغ بتاريخ 25 نونبر 2025 ونصَّ على بدء التطبيق من نهاية ذلك الشهر.\n\n**ما لا يُثبته**:\n- لا يُثبت بالضرورة أن هذه المبالغ ظلت سارية حتى تاريخ التقاط الوثيقة أو حتى اليوم (الأسعار الحالية غير محققة).\n- لا يُحدِّد استحقاق فردياً: الإعانات تُحسب للأسرة لا للفرد المنعزل بناءً على ما وصفه الخبر.\n- لا يذكر الخبر جدول تصاعدي ما بعد الطفل الثالث (الطفل الرابع فصاعداً غير مُغطَّى بتفصيل في هذه الوثيقة).\n- لم يُقدِّم الخبر قانوناً أو مرسوماً نصياً؛ هو تصريح شفوي في جلسة برلمانية.\n\n### صياغة ملتبسة في خبر الزيادة\nالخبر يقول عن يتيم الأب: \"الذين تقل أعمارهم عن ست سنوات **وما زالوا يتابعون دراستهم**\" — هذا قد يكون شرطاً مزدوجاً (دون السادسة **ومتمدرس**) أو وصفاً متوازياً لفئتين. النص غير حاسم في هذه النقطة.\n\n> *المصدر*: [MA-ASD-INCREASE#p1:L89-L90]\n\nكذلك يذكر الخبر أن الحكومة \"ستعمل على تنزيل الدعم الموجه للأطفال اليتامى والمهملين نزلاء مؤسسات الرعاية الاجتماعية\" — فعل مستقبل، مما يعني أنه كان تعهداً في النص لا تطبيقاً فورياً.\n\n> *المصدر*: [MA-ASD-INCREASE#p1:L91-L92]\n\n---\n\n## 4. خبر الأرامل (يناير 2026)\n\n**زمن الخبر**: نُشر في 16 يناير 2026، ويُوثِّق تصريح الناطق الرسمي باسم الحكومة مصطفى بايتاس بتاريخ 15 يناير 2026.\n\n### ما يُثبته:\n- عدد الأرامل المستفيدات من برنامج ASD في تلك اللحظة: **390 ألف أرملة**.\n- إجمالي الأسر المشمولة بالمنظومة: **3,9 مليون أسرة**.\n- الغلاف المالي السنوي لورش الحماية الاجتماعية: **41,5 مليار درهم** (السنة المذكورة = 2026).\n- أن أعداد المستفيدين تضاعفت أربع مرات.\n\n> *المصدر*: [MA-ASD-WIDOWS#p1:L82-L91]\n\n### ما لا يُثبته:\n- لا يُحدِّد مبلغ إعانة الأرملة بشكل منفرد (هل تستفيد من 500 درهم كأسرة؟ هل تختلف حصتها؟ لا ذِكر لذلك).\n- لا يشرح شروط اليُتم أو الهشاشة المُحددة للأرامل.\n- الرقم (390 ألف) هو رقم لحظة تصريح، وقد تغيَّر منذ ذلك الحين.\n- الخبر نقل قول الوزير في \"لقاء مع الصحافة عقب مجلس الحكومة\" — تصريح إعلامي، لا وثيقة تنظيمية.\n\n### ملاحظة على بيانات الأسرة:\nلا توجد بيانات أسرة مُدخَلة في هذه المهمة. أرقام الخبر (الأرامل، الأسر، الأطفال) هي أرقام إحصائية إجمالية أعلنتها الحكومة، لا بيانات حالة فردية.\n\n---\n\n## 5. الفرق بين ASD وبرامج الدعم الأخرى\n\n### التأمين الإجباري عن المرض (AMO)\n- **الطبيعة**: تغطية **صحية** لا نقدية.\n- **المستفيد**: الأشخاص غير القادرين على تحمل واجبات الاشتراك.\n- **الأثر**: ولوج **مجاني** للخدمات الصحية الأساسية.\n- **لا يوجد مبلغ نقدي شهري** في هذا البرنامج.\n- البوابة: amotadamon.ma\n\n> *المصدر*: [MA-SOCIAL#p1:L103-L106]\n\n### الدعم المباشر للسكن\n- **الطبيعة**: منحة مالية **لأغراض محددة** (شراء عقار).\n- **المبلغ**: يصل إلى **100 ألف درهم**.\n- **الشرط**: لاقتناء سكن رئيسي لا يتجاوز ثمنه **700 ألف درهم**.\n- **ليس دعماً شهرياً** — منحة لمرة لشراء السكن.\n- البوابة: daamsakane.ma\n\n> *المصدر*: [MA-SOCIAL#p1:L107-L110]\n\n### جدول مقارنة سريعة\n\n| البرنامج | الطبيعة | الدورية | الاستهداف |\n|---|---|---|---|\n| ASD — إعانة إجرائية | نقدي شهري | شهرية | أسر/أفراد هشّون |\n| ASD — إعانة طفولة | نقدي شهري | شهرية | أسر بأطفال |\n| ASD — إعانة خاصة | نقدي للطفل | شهرية | أيتام/مهملون في مؤسسات |\n| AMO | تغطية صحية | حسب الاستخدام | غير قادرين على الاشتراك |\n| دعم السكن | منحة عقارية | مرة واحدة | مشترو السكن الأول |\n\n---\n\n## 6. الدعم المباشر للأرامل في وضعية هشاشة (برنامج مستقل)\n\nهذا برنامج مختلف عن ASD في أصله:\n- أُطلق **بداية 2015** لمساعدة الأرامل بدون دخل قار.\n- يهدف لدعم مدرسة الأطفال أو رعاية الأطفال في وضعية إعاقة.\n- **يندمج حالياً** مع السجل الاجتماعي الموحد وفق القانون 72.18.\n\n> *المصدر*: [MA-SOCIAL#p1:L98-L100]\n\n**تحذير صياغي**: الصفحة العامة تذكر هذا البرنامج منفصلاً عن ASD، لكن خبر يناير 2026 يُدرج الأرامل ضمن منظومة ASD دون التمييز. هذا يُنبئ بأن دمج البرنامجين حصل أو يحصل، لكن لا يمكن الجزم بالحدود الدقيقة من هذه الوثائق وحدها.\n\n---\n\n## 7. ما لا تُثبته الوثائق المتاحة\n\n1. **لا يوجد استحقاق فردي محسوب**: المبالغ في خبر الزيادة تصف الطفل داخل الأسرة. الوثائق لا تُعطي مبلغاً لفرد منعزل.\n2. **الأسعار الحالية غير محققة**: الزيادة أُعلنت في نونبر 2025. لا وثيقة تُثبت أنها لا تزال سارية اليوم أو أنها لم تتغيّر.\n3. **معايير عتبة RSU**: لم تُذكر الأرقام الرقمية للمؤشر.\n4. **جدول الطفل الرابع فصاعداً**: غائب من النصوص.\n5. **تاريخ بدء الزيادة الفعلي**: النص يقول \"نهاية نونبر الجاري\" — لا تاريخ يومي محدد.\n\n---\n\n## 8. أسئلة الاستكمال\n\nالمعلومات التالية **غير متوفرة في الوثائق المتاحة** وتحتاج إلى مصادر رسمية إضافية:\n\n1. ما هي عتبة المؤشر الاجتماعي الاقتصادي الفاصلة بين المستحق وغير المستحق في RSU؟\n2. هل صدر مرسوم أو قرار رسمي ينص على مبالغ الزيادة (250/175/375/500 درهم)؟\n3. ما المبلغ الذي تتلقاه أرملة في وضعية هشاشة بعينها؟ (هل هو 500 درهم كحد أدنى أم مبلغ مختلف؟)\n4. هل الطفل الرابع فصاعداً مشمول بإعانة، وبكم؟\n5. هل الزيادة المُعلنة في نونبر 2025 لا تزال سارية دون تعديل حتى الآن؟\n6. ما الفرق الإجرائي الحالي بين برنامج دعم الأرامل السابق (2015) وإطار ASD الحالي؟\n7. ما الشروط التفصيلية لمنحة الولادة ومنحة الدخول المدرسي المذكورتين في إعانات الطفولة؟\n8. كيف يُعامَل طفل يتيم الأب يتجاوز سن السادسة وغير متمدرس؟ (الفئة غير منصوص عليها).\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_notes\": {\n    \"increase_news_date\": \"تاريخ نشر خبر الزيادة كما ظهر في نص المقال (26 نونبر 2025). التصريح الفعلي كان 25 نونبر 2025 [MA-ASD-INCREASE#p1:L84-L86].\",\n    \"announced_start_month\": \"الشهر المُعلن لبدء التطبيق هو نهاية نونبر 2025 نفسه. لم يُذكر يوم محدد [MA-ASD-INCREASE#p1:L85-L86].\",\n    \"school_or_under6_first3_mad\": \"المبلغ الشهري عن كل طفل من الثلاثة الأوائل، متمدرس أو دون سن السادسة، كما أعلنه رئيس الحكومة [MA-ASD-INCREASE#p1:L87-L88]. هذا مبلغ إعلان خطابي لا قرار منشور.\",\n    \"non_school_child_mad\": \"المبلغ الشهري عن كل طفل غير متمدرس [MA-ASD-INCREASE#p1:L88]. نفس التحفظ أعلاه.\",\n    \"father_orphan_first3_mad\": \"المبلغ الشهري عن يتيم الأب، دون سن السادسة أو لا يزال يتابع دراسته، للأطفال الثلاثة الأوائل [MA-ASD-INCREASE#p1:L89]. الصياغة ملتبسة: 'دون سن السادسة وما زالوا يتابعون دراستهم' — قد تكون شرطاً مزدوجاً أو فئتين متوازيتين.\",\n    \"minimum_household_mad\": \"الحد الأدنى المُعلن للدعم المباشر لأي أسرة مهما كانت تركيبتها (بدون أطفال أو طفل واحد) [MA-ASD-INCREASE#p1:L89-L90].\",\n    \"reported_widows\": \"العدد الإجمالي للأرامل المستفيدات كما أفاد به الناطق الرسمي بايتاس في 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L86].\",\n    \"widows_news_date\": \"تاريخ نشر خبر الأرامل [MA-ASD-WIDOWS#p1:L83-L84].\",\n    \"individual_entitlement\": \"لا تُحدِّد الوثائق المتاحة مبلغاً للفرد المنعزل خارج الأسرة. المبالغ المذكورة كلها تصف الطفل داخل الأسرة أو الأسرة كوحدة.\",\n    \"current_rate_verified\": \"المبالغ مأخوذة من تصريح خطابي (نونبر 2025). لا توجد وثيقة تنظيمية منشورة في المصادر المتاحة تُثبت استمرار هذه المبالغ حتى تاريخ الالتقاط (نونبر 2026).\"\n  },\n  \"increase_news_date\": \"2025-11-26\",\n  \"announced_start_month\": \"2025-11\",\n  \"school_or_under6_first3_mad\": 250,\n  \"non_school_child_mad\": 175,\n  \"father_orphan_first3_mad\": 375,\n  \"minimum_household_mad\": 500,\n  \"reported_widows\": 390000,\n  \"widows_news_date\": \"2026-01-16\",\n  \"individual_entitlement\": null,\n  \"current_rate_verified\": null\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_5idd1wHKZlU2ptsN2na1U6",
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
        "inputTokens": 5753,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42414,
    "cacheReadInputTokens": 42414,
    "cacheWriteInputTokenCount": 5753,
    "cacheWriteInputTokens": 5753,
    "inputTokens": 1,
    "outputTokens": 7151,
    "serverToolUsage": {},
    "totalTokens": 55319
  },
  "metrics": {
    "latencyMs": 75469
  }
}
```

### Model text, verbatim

الآن أمتلك كل البيانات اللازمة. سأكتب الملفين وأحفظهما معاً.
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
        "text": "الآن أمتلك كل البيانات اللازمة. سأكتب الملفين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "morocco-asd-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "guide.md",
                "content": "# دليل إرشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\n\n> **تحذير زمني**: جميع الوثائق المرجعية مأخوذة من بوابة maroc.ma. تاريخ التقاطها نوفمبر 2026، وهو تاريخ النسخ الإلكتروني لا تاريخ سريان القرارات. خبر الزيادة نُشر بتاريخ 26 نونبر 2025 ويُشير إلى تصريح 25 نونبر 2025. خبر الأرامل نُشر بتاريخ 16 يناير 2026. صفحة البرامج العامة لا تحمل تاريخ نشر. كل حقل أدناه مُقيَّد بمصدره الزمني.\n\n---\n\n## 1. ما تفعله الأسرة قبل طلب الاستفادة\n\nتُشترط مرحلتان إلزاميتان قبل أي برنامج دعم:\n\n### المرحلة 1 — التسجيل في السجل الوطني للسكان (RNP)\n- الغرض: الحصول على **المعرف الرقمي المدني والاجتماعي**.\n- من يُسجَّل: **كافة أفراد الأسرة** بدون استثناء.\n- البوابة: rnp.ma\n- **هذه خطوة إلزامية** لا يمكن تجاوزها.\n\n> *المصدر*: [MA-SOCIAL#p1:L137-L140] — \"نظام معلوماتي يمنحك المعرف الرقمي المدني والاجتماعي، وهو خطوة إلزامية لكافة أفراد الأسرة قبل طلب أي دعم.\"\n\n### المرحلة 2 — التسجيل في السجل الاجتماعي الموحد (RSU)\n- الغرض: تسجيل الأسرة **واحتساب المؤشر الاجتماعي والاقتصادي**.\n- بناءً على هذا المؤشر مقارنةً بعتبة محددة يُقرَّر الاستحقاق.\n- البوابة: rsu.ma\n\n> *المصدر*: [MA-SOCIAL#p1:L118-L120] — \"لتسجيل الأسرة واحتساب المؤشر الاجتماعي.\"\n> [MA-SOCIAL#p1:L132-L134] — \"نظام تسجيل الأسر، يقوم باحتساب المؤشر الاجتماعي والاقتصادي لتحديد استحقاقاتك لبرامج الدعم بناءً على عتبة محددة.\"\n\n### المرحلة 3 — تقييم الاستحقاق (تلقائي)\n- معالجة الطلب آلياً بناءً على عتبة المؤشر.\n\n### المرحلة 4 — الاستفادة\n- تلقي الدعم المالي أو تفعيل الخدمة للمستحقين.\n\n> *المصدر*: [MA-SOCIAL#p1:L111-L128]\n\n**⚠️ تنبيه**: لا تُحدِّد صفحة البرامج العامة معايير العتبة الرقمية للمؤشر، ولا مدد انتظار التقييم، ولا آليات التحقق من الوضعية. هذه التفاصيل غير ثابتة في الوثائق المتاحة.\n\n---\n\n## 2. الفرق بين أنواع إعانات ASD\n\nيشمل الدعم الاجتماعي المباشر (ASD) ثلاثة أنواع من الإعانات:\n\n### أ) الإعانة الخاصة\n- **المستفيد**: الأطفال اليتامى أو المهملون **في مؤسسات الرعاية الاجتماعية**.\n- **طريقة الصرف**: تُدفع في **حساب باسم الطفل** (ليس للأسرة).\n- **الأسرة المستفيدة**: لا أسرة هنا — مستفيد مؤسسي مباشر للطفل.\n\n> *المصدر*: [MA-SOCIAL#p1:L80-L81]\n\n### ب) الإعانة الإجرائية\n- **المستفيد**: الأسر أو الأفراد في **وضعية هشاشة**، سواء كان لديهم أطفال أو لا.\n- **المبلغ**: **500 درهم شهرياً** (مبلغ ثابت).\n- **ملاحظة**: هذا المبلغ المنصوص عليه في صفحة البرامج العامة؛ وخبر الزيادة (نونبر 2025) أشار إلى أن الحد الأدنى للدعم للأسر هو 500 درهم — انظر القسم 3 أدناه لمناقشة التداخل.\n\n> *المصدر*: [MA-SOCIAL#p1:L83-L84]\n\n### ج) إعانات الحماية من المخاطر المرتبطة بالطفولة\n- **المستفيد**: الأسر الحاضنة للأطفال.\n- **المكونات** (حسب النص): منحة شهرية، دعم تكميلي حسب وضعية الطفل، منحة الولادة، ومنحة الدخول المدرسي.\n\n> *المصدر*: [MA-SOCIAL#p1:L86-L87]\n\n**⚠️ صياغة ملتبسة**: صفحة البرامج العامة لا تُميِّز بوضوح بين ما تُسمّيه \"إعانة إجرائية\" (الـ500 درهم) وبين الإعانات التفصيلية لكل طفل الواردة في خبر الزيادة. الصفحة العامة تصف الـ500 درهم بوصفها الإعانة الإجرائية، بينما الخبر يُشير إليها كـ\"حد أدنى\" للأسر ضمن منظومة الدعم الشامل بعد الزيادة. لا يمكن الجزم بأنهما يُشيران إلى نفس الآلية بعينها أم أن أحدهما طوَّر الآخر.\n\n---\n\n## 3. خبر الزيادة (نونبر 2025) — المبالغ المُعلنة وحدودها\n\n**زمن الخبر**: نُشر في 26 نونبر 2025، ويُوثِّق تصريح رئيس الحكومة أمام مجلس المستشارين بتاريخ 25 نونبر 2025. قال النص حرفياً إن الزيادة ستدخل حيز التنفيذ \"ابتداء من نهاية نونبر الجاري\".\n\n> *المصدر*: [MA-ASD-INCREASE#p1:L84-L86]\n\n### المبالغ المُعلنة في خبر الزيادة (هذه أرقام إعلان، لا أرقام تحقق)\n\n| الفئة | المبلغ الشهري المُعلن |\n|---|---|\n| كل طفل من الأطفال الثلاثة الأوائل، متمدرس أو دون السادسة | **250 درهماً** |\n| كل طفل غير متمدرس | **175 درهماً** |\n| يتيم الأب، دون سن السادسة أو لا يزال يتابع دراسته (الثلاثة الأوائل) | **375 درهماً** |\n| الحد الأدنى للدعم المباشر لأي أسرة (مهما كانت تركيبتها، حتى بدون أطفال أو طفل واحد) | **500 درهم** |\n\n> *المصدر*: [MA-ASD-INCREASE#p1:L87-L90]\n\n**ما يُثبته هذا الخبر**: أن رئيس الحكومة أعلن هذه المبالغ بتاريخ 25 نونبر 2025 ونصَّ على بدء التطبيق من نهاية ذلك الشهر.\n\n**ما لا يُثبته**:\n- لا يُثبت بالضرورة أن هذه المبالغ ظلت سارية حتى تاريخ التقاط الوثيقة أو حتى اليوم (الأسعار الحالية غير محققة).\n- لا يُحدِّد استحقاق فردياً: الإعانات تُحسب للأسرة لا للفرد المنعزل بناءً على ما وصفه الخبر.\n- لا يذكر الخبر جدول تصاعدي ما بعد الطفل الثالث (الطفل الرابع فصاعداً غير مُغطَّى بتفصيل في هذه الوثيقة).\n- لم يُقدِّم الخبر قانوناً أو مرسوماً نصياً؛ هو تصريح شفوي في جلسة برلمانية.\n\n### صياغة ملتبسة في خبر الزيادة\nالخبر يقول عن يتيم الأب: \"الذين تقل أعمارهم عن ست سنوات **وما زالوا يتابعون دراستهم**\" — هذا قد يكون شرطاً مزدوجاً (دون السادسة **ومتمدرس**) أو وصفاً متوازياً لفئتين. النص غير حاسم في هذه النقطة.\n\n> *المصدر*: [MA-ASD-INCREASE#p1:L89-L90]\n\nكذلك يذكر الخبر أن الحكومة \"ستعمل على تنزيل الدعم الموجه للأطفال اليتامى والمهملين نزلاء مؤسسات الرعاية الاجتماعية\" — فعل مستقبل، مما يعني أنه كان تعهداً في النص لا تطبيقاً فورياً.\n\n> *المصدر*: [MA-ASD-INCREASE#p1:L91-L92]\n\n---\n\n## 4. خبر الأرامل (يناير 2026)\n\n**زمن الخبر**: نُشر في 16 يناير 2026، ويُوثِّق تصريح الناطق الرسمي باسم الحكومة مصطفى بايتاس بتاريخ 15 يناير 2026.\n\n### ما يُثبته:\n- عدد الأرامل المستفيدات من برنامج ASD في تلك اللحظة: **390 ألف أرملة**.\n- إجمالي الأسر المشمولة بالمنظومة: **3,9 مليون أسرة**.\n- الغلاف المالي السنوي لورش الحماية الاجتماعية: **41,5 مليار درهم** (السنة المذكورة = 2026).\n- أن أعداد المستفيدين تضاعفت أربع مرات.\n\n> *المصدر*: [MA-ASD-WIDOWS#p1:L82-L91]\n\n### ما لا يُثبته:\n- لا يُحدِّد مبلغ إعانة الأرملة بشكل منفرد (هل تستفيد من 500 درهم كأسرة؟ هل تختلف حصتها؟ لا ذِكر لذلك).\n- لا يشرح شروط اليُتم أو الهشاشة المُحددة للأرامل.\n- الرقم (390 ألف) هو رقم لحظة تصريح، وقد تغيَّر منذ ذلك الحين.\n- الخبر نقل قول الوزير في \"لقاء مع الصحافة عقب مجلس الحكومة\" — تصريح إعلامي، لا وثيقة تنظيمية.\n\n### ملاحظة على بيانات الأسرة:\nلا توجد بيانات أسرة مُدخَلة في هذه المهمة. أرقام الخبر (الأرامل، الأسر، الأطفال) هي أرقام إحصائية إجمالية أعلنتها الحكومة، لا بيانات حالة فردية.\n\n---\n\n## 5. الفرق بين ASD وبرامج الدعم الأخرى\n\n### التأمين الإجباري عن المرض (AMO)\n- **الطبيعة**: تغطية **صحية** لا نقدية.\n- **المستفيد**: الأشخاص غير القادرين على تحمل واجبات الاشتراك.\n- **الأثر**: ولوج **مجاني** للخدمات الصحية الأساسية.\n- **لا يوجد مبلغ نقدي شهري** في هذا البرنامج.\n- البوابة: amotadamon.ma\n\n> *المصدر*: [MA-SOCIAL#p1:L103-L106]\n\n### الدعم المباشر للسكن\n- **الطبيعة**: منحة مالية **لأغراض محددة** (شراء عقار).\n- **المبلغ**: يصل إلى **100 ألف درهم**.\n- **الشرط**: لاقتناء سكن رئيسي لا يتجاوز ثمنه **700 ألف درهم**.\n- **ليس دعماً شهرياً** — منحة لمرة لشراء السكن.\n- البوابة: daamsakane.ma\n\n> *المصدر*: [MA-SOCIAL#p1:L107-L110]\n\n### جدول مقارنة سريعة\n\n| البرنامج | الطبيعة | الدورية | الاستهداف |\n|---|---|---|---|\n| ASD — إعانة إجرائية | نقدي شهري | شهرية | أسر/أفراد هشّون |\n| ASD — إعانة طفولة | نقدي شهري | شهرية | أسر بأطفال |\n| ASD — إعانة خاصة | نقدي للطفل | شهرية | أيتام/مهملون في مؤسسات |\n| AMO | تغطية صحية | حسب الاستخدام | غير قادرين على الاشتراك |\n| دعم السكن | منحة عقارية | مرة واحدة | مشترو السكن الأول |\n\n---\n\n## 6. الدعم المباشر للأرامل في وضعية هشاشة (برنامج مستقل)\n\nهذا برنامج مختلف عن ASD في أصله:\n- أُطلق **بداية 2015** لمساعدة الأرامل بدون دخل قار.\n- يهدف لدعم مدرسة الأطفال أو رعاية الأطفال في وضعية إعاقة.\n- **يندمج حالياً** مع السجل الاجتماعي الموحد وفق القانون 72.18.\n\n> *المصدر*: [MA-SOCIAL#p1:L98-L100]\n\n**تحذير صياغي**: الصفحة العامة تذكر هذا البرنامج منفصلاً عن ASD، لكن خبر يناير 2026 يُدرج الأرامل ضمن منظومة ASD دون التمييز. هذا يُنبئ بأن دمج البرنامجين حصل أو يحصل، لكن لا يمكن الجزم بالحدود الدقيقة من هذه الوثائق وحدها.\n\n---\n\n## 7. ما لا تُثبته الوثائق المتاحة\n\n1. **لا يوجد استحقاق فردي محسوب**: المبالغ في خبر الزيادة تصف الطفل داخل الأسرة. الوثائق لا تُعطي مبلغاً لفرد منعزل.\n2. **الأسعار الحالية غير محققة**: الزيادة أُعلنت في نونبر 2025. لا وثيقة تُثبت أنها لا تزال سارية اليوم أو أنها لم تتغيّر.\n3. **معايير عتبة RSU**: لم تُذكر الأرقام الرقمية للمؤشر.\n4. **جدول الطفل الرابع فصاعداً**: غائب من النصوص.\n5. **تاريخ بدء الزيادة الفعلي**: النص يقول \"نهاية نونبر الجاري\" — لا تاريخ يومي محدد.\n\n---\n\n## 8. أسئلة الاستكمال\n\nالمعلومات التالية **غير متوفرة في الوثائق المتاحة** وتحتاج إلى مصادر رسمية إضافية:\n\n1. ما هي عتبة المؤشر الاجتماعي الاقتصادي الفاصلة بين المستحق وغير المستحق في RSU؟\n2. هل صدر مرسوم أو قرار رسمي ينص على مبالغ الزيادة (250/175/375/500 درهم)؟\n3. ما المبلغ الذي تتلقاه أرملة في وضعية هشاشة بعينها؟ (هل هو 500 درهم كحد أدنى أم مبلغ مختلف؟)\n4. هل الطفل الرابع فصاعداً مشمول بإعانة، وبكم؟\n5. هل الزيادة المُعلنة في نونبر 2025 لا تزال سارية دون تعديل حتى الآن؟\n6. ما الفرق الإجرائي الحالي بين برنامج دعم الأرامل السابق (2015) وإطار ASD الحالي؟\n7. ما الشروط التفصيلية لمنحة الولادة ومنحة الدخول المدرسي المذكورتين في إعانات الطفولة؟\n8. كيف يُعامَل طفل يتيم الأب يتجاوز سن السادسة وغير متمدرس؟ (الفئة غير منصوص عليها).\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_notes\": {\n    \"increase_news_date\": \"تاريخ نشر خبر الزيادة كما ظهر في نص المقال (26 نونبر 2025). التصريح الفعلي كان 25 نونبر 2025 [MA-ASD-INCREASE#p1:L84-L86].\",\n    \"announced_start_month\": \"الشهر المُعلن لبدء التطبيق هو نهاية نونبر 2025 نفسه. لم يُذكر يوم محدد [MA-ASD-INCREASE#p1:L85-L86].\",\n    \"school_or_under6_first3_mad\": \"المبلغ الشهري عن كل طفل من الثلاثة الأوائل، متمدرس أو دون سن السادسة، كما أعلنه رئيس الحكومة [MA-ASD-INCREASE#p1:L87-L88]. هذا مبلغ إعلان خطابي لا قرار منشور.\",\n    \"non_school_child_mad\": \"المبلغ الشهري عن كل طفل غير متمدرس [MA-ASD-INCREASE#p1:L88]. نفس التحفظ أعلاه.\",\n    \"father_orphan_first3_mad\": \"المبلغ الشهري عن يتيم الأب، دون سن السادسة أو لا يزال يتابع دراسته، للأطفال الثلاثة الأوائل [MA-ASD-INCREASE#p1:L89]. الصياغة ملتبسة: 'دون سن السادسة وما زالوا يتابعون دراستهم' — قد تكون شرطاً مزدوجاً أو فئتين متوازيتين.\",\n    \"minimum_household_mad\": \"الحد الأدنى المُعلن للدعم المباشر لأي أسرة مهما كانت تركيبتها (بدون أطفال أو طفل واحد) [MA-ASD-INCREASE#p1:L89-L90].\",\n    \"reported_widows\": \"العدد الإجمالي للأرامل المستفيدات كما أفاد به الناطق الرسمي بايتاس في 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L86].\",\n    \"widows_news_date\": \"تاريخ نشر خبر الأرامل [MA-ASD-WIDOWS#p1:L83-L84].\",\n    \"individual_entitlement\": \"لا تُحدِّد الوثائق المتاحة مبلغاً للفرد المنعزل خارج الأسرة. المبالغ المذكورة كلها تصف الطفل داخل الأسرة أو الأسرة كوحدة.\",\n    \"current_rate_verified\": \"المبالغ مأخوذة من تصريح خطابي (نونبر 2025). لا توجد وثيقة تنظيمية منشورة في المصادر المتاحة تُثبت استمرار هذه المبالغ حتى تاريخ الالتقاط (نونبر 2026).\"\n  },\n  \"increase_news_date\": \"2025-11-26\",\n  \"announced_start_month\": \"2025-11\",\n  \"school_or_under6_first3_mad\": 250,\n  \"non_school_child_mad\": 175,\n  \"father_orphan_first3_mad\": 375,\n  \"minimum_household_mad\": 500,\n  \"reported_widows\": 390000,\n  \"widows_news_date\": \"2026-01-16\",\n  \"individual_entitlement\": null,\n  \"current_rate_verified\": null\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_5idd1wHKZlU2ptsN2na1U6",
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
          "toolUseId": "tooluse_5idd1wHKZlU2ptsN2na1U6",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/guide.md",
                    "sha256": "a59efe96fad21b6b58b3f66cad1397624cb0a173546177263233886b932af5db",
                    "bytes": 14244
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "31618ea0a378fe196a8b8aaecf617ea9cc4dca6939b4999368448fa80b76b1d4",
                    "bytes": 2699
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 77075,
    "output_tokens": 3187,
    "total_tokens": 80262,
    "provider_total_tokens": 80262,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48167,
    "cache_write_input_tokens": 28907
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 35.66704296499938
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الجواب الإرشادي الكامل:\n\n---\n\n## الدعم الاجتماعي المباشر بالمغرب — جواب إرشادي مقارن\n\n---\n\n### 1. ماذا تفعل الأسرة **قبل** طلب الاستفادة؟\n\nتُشترط مرحلتان إلزاميتان موثقتان قبل أي برنامج دعم [MA-SOCIAL#p1:L112-L128]:\n\n**المرحلة 1 — التسجيل في السجل الوطني للسكان (RNP)**\n> \"نظام معلوماتي يمنحك المعرف الرقمي المدني والاجتماعي، وهو **خطوة إلزامية لكافة أفراد الأسرة** قبل طلب أي دعم.\" [MA-SOCIAL#p1:L137-L140]\n\n**المرحلة 2 — التسجيل في السجل الاجتماعي الموحد (RSU)**\n> \"لتسجيل الأسرة **واحتساب المؤشر الاجتماعي والاقتصادي** لتحديد استحقاقاتك لبرامج الدعم بناءً على عتبة محددة.\" [MA-SOCIAL#p1:L132-L134]\n\nبعد ذلك تأتي المرحلة 3 (تقييم تلقائي بناءً على المؤشر) والمرحلة 4 (الاستفادة). ⚠️ لا تُذكر في الوثائق قيم رقمية للعتبة ولا مدد الانتظار.\n\n---\n\n### 2. التفريق بين أنواع الإعانات داخل ASD\n\nتشمل منظومة الدعم الاجتماعي المباشر (ASD) ثلاثة أنواع [MA-SOCIAL#p1:L78-L87]:\n\n| النوع | من يستفيد؟ | طريقة الصرف | مبلغ الصفحة العامة |\n|---|---|---|---|\n| **الإعانة الخاصة** | أطفال يتامى/مهملون **في مؤسسات رعاية** | حساب باسم الطفل | لم يُحدد في الصفحة العامة |\n| **الإعانة الإجرائية** | أسر أو أفراد في وضعية هشاشة (بأطفال أو بدون) | للأسرة | **500 درهم شهرياً** [MA-SOCIAL#p1:L83-L84] |\n| **إعانات حماية الطفولة** | الأسر الحاضنة للأطفال | للأسرة | منحة شهرية + تكميلي + ولادة + دخول مدرسي [MA-SOCIAL#p1:L87] |\n\n**الفرق الجوهري عن الإعانة الخاصة (الأيتام):** الإعانة الخاصة لأطفال يتامى داخل مؤسسات الرعاية، وتُدفع \"في حساب باسم الطفل\" لا للأسرة [MA-SOCIAL#p1:L80-L81]. أما إعانات الطفولة فللأسر الحاضنة.\n\n---\n\n### 3. الفرق بين ASD والتأمين الصحي ودعم السكن\n\n| البرنامج | طبيعته | دوريته | الغرض |\n|---|---|---|---|\n| **ASD** | نقدي شهري | شهرية | دعم معيشي مباشر للأسر الهشة |\n| **AMO** | تغطية صحية (ليس نقداً) | حسب الاستخدام | ولوج مجاني للخدمات الصحية [MA-SOCIAL#p1:L103-L106] |\n| **دعم السكن** | منحة تصل إلى 100 ألف درهم | **مرة واحدة** | اقتناء سكن رئيسي ≤ 700 ألف درهم [MA-SOCIAL#p1:L107-L110] |\n\n---\n\n### 4. خبر الزيادة (نونبر 2025) — ما يُثبته وما لا يُثبته\n\n**زمن الخبر:** نُشر 26 نونبر 2025، يوثق تصريح رئيس الحكومة أخنوش أمام مجلس المستشارين بتاريخ 25 نونبر 2025، الذي أعلن أن الزيادة ستدخل حيز التنفيذ \"ابتداء من نهاية نونبر الجاري\" [MA-ASD-INCREASE#p1:L84-L86].\n\n**المبالغ المُعلنة:**\n\n| الفئة | المبلغ الشهري المُعلن |\n|---|---|\n| الطفل المتمدرس أو دون 6 سنوات (الثلاثة الأوائل) | **250 درهماً** |\n| الطفل غير المتمدرس | **175 درهماً** |\n| يتيم الأب (دون 6 سنوات أو لا يزال يدرس، الثلاثة الأوائل) | **375 درهماً** |\n| الحد الأدنى لأي أسرة مهما كانت تركيبتها | **500 درهم** |\n\n> [MA-ASD-INCREASE#p1:L87-L90]\n\n**ما يُثبته:** أن رئيس الحكومة أعلن هذه الأرقام في تصريح خطابي رسمي أمام البرلمان.\n**ما لا يُثبته:** لا يُثبت أن هذه المبالغ استمرت دون تعديل حتى اليوم، ولا أن الزيادة طُبقت فعلاً من التاريخ المذكور بالضبط، ولا يوجد مرسوم أو قرار وزاري منشور في الوثائق المتاحة. كما لا يوجد جدول للطفل الرابع فصاعداً.\n\n**صياغة ملتبسة في خبر الزيادة:** يقول النص عن يتيم الأب: \"الذين تقل أعمارهم عن ست سنوات **وما زالوا يتابعون دراستهم**\" [MA-ASD-INCREASE#p1:L89] — هذا قد يعني شرطاً مزدوجاً (أقل من 6 سنوات **ومتمدرس**) أو فئتين متوازيتين (أقل من 6 سنوات **أو** متمدرس). النص الأصلي غير حاسم في هذه النقطة.\n\nكذلك تُشير الصفحة العامة إلى \"500 درهم\" بوصفها الإعانة الإجرائية للأسر الهشة [MA-SOCIAL#p1:L84]، بينما الخبر يُشير إلى 500 درهم بوصفها \"الحد الأدنى للدعم المباشر لكل أسرة\" [MA-ASD-INCREASE#p1:L89-L90] — ومن غير المؤكد إذا كان المفهومان يحيلان إلى آلية واحدة بعينها.\n\n---\n\n### 5. خبر الأرامل (يناير 2026) — ما يُثبته وما لا يُثبته\n\n**زمن الخبر:** نُشر 16 يناير 2026، يوثق تصريح الوزير بايتاس بتاريخ 15 يناير 2026 في لقاء صحفي عقب مجلس الحكومة [MA-ASD-WIDOWS#p1:L83-L86].\n\n**ما يُثبته:** أن عدد الأرامل المستفيدات بلغ **390 ألف أرملة** في تلك اللحظة، وأن إجمالي الأسر المشمولة بلغ 3,9 مليون أسرة، والغلاف المالي السنوي 41,5 مليار درهم لسنة 2026 [MA-ASD-WIDOWS#p1:L85-L88].\n\n**ما لا يُثبته:** لا يُذكر في الخبر مبلغ الإعانة المخصص للأرملة بشكل مستقل. الرقم 390 ألف هو لحظة تصريح، وقد تغير منذ ذلك الحين. لا يشرح شروط التصنيف كـ\"أرملة في وضعية هشاشة\" بمؤشر رقمي.\n\n---\n\n### مسارات الملفات المحفوظة\n\nالحزمة حُفظت بنجاح في **المراجعة 1**:\n\n| الملف | المسار المحلي |\n|---|---|\n| `guide.md` | `bundle/revision-1/guide.md` |\n| `result.json` | `bundle/revision-1/result.json` |\n\n---\n\n### ملخص حقول result.json مع شروطها\n\n| الحقل | القيمة | الشرط / التحفظ |\n|---|---|---|\n| `increase_news_date` | `\"2025-11-26\"` | تاريخ نشر الخبر [MA-ASD-INCREASE#p1:L84] |\n| `announced_start_month` | `\"2025-11\"` | الشهر المُعلن للتطبيق (\"نهاية نونبر\")، لا يوم محدد |\n| `school_or_under6_first3_mad` | `250` | إعلان خطابي — لا قرار منشور |\n| `non_school_child_mad` | `175` | إعلان خطابي — لا قرار منشور |\n| `father_orphan_first3_mad` | `375` | صياغة ملتبسة (شرط مزدوج أم فئتان؟) |\n| `minimum_household_mad` | `500` | حد أدنى لأي أسرة، ليس مبلغاً للفرد |\n| `reported_widows` | `390000` | رقم لحظي في يناير 2026 |\n| `widows_news_date` | `\"2026-01-16\"` | تاريخ نشر خبر الأرامل |\n| `individual_entitlement` | `null` | لا دليل على مبلغ للفرد المنعزل |\n| `current_rate_verified` | `null` | الأسعار غير مؤكدة الاستمرار حتى يوم التقاط الوثيقة |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 28907,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48167,
    "cacheReadInputTokens": 48167,
    "cacheWriteInputTokenCount": 28907,
    "cacheWriteInputTokens": 28907,
    "inputTokens": 1,
    "outputTokens": 3187,
    "serverToolUsage": {},
    "totalTokens": 80262
  },
  "metrics": {
    "latencyMs": 35276
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك الجواب الإرشادي الكامل:

---

## الدعم الاجتماعي المباشر بالمغرب — جواب إرشادي مقارن

---

### 1. ماذا تفعل الأسرة **قبل** طلب الاستفادة؟

تُشترط مرحلتان إلزاميتان موثقتان قبل أي برنامج دعم [MA-SOCIAL#p1:L112-L128]:

**المرحلة 1 — التسجيل في السجل الوطني للسكان (RNP)**
> "نظام معلوماتي يمنحك المعرف الرقمي المدني والاجتماعي، وهو **خطوة إلزامية لكافة أفراد الأسرة** قبل طلب أي دعم." [MA-SOCIAL#p1:L137-L140]

**المرحلة 2 — التسجيل في السجل الاجتماعي الموحد (RSU)**
> "لتسجيل الأسرة **واحتساب المؤشر الاجتماعي والاقتصادي** لتحديد استحقاقاتك لبرامج الدعم بناءً على عتبة محددة." [MA-SOCIAL#p1:L132-L134]

بعد ذلك تأتي المرحلة 3 (تقييم تلقائي بناءً على المؤشر) والمرحلة 4 (الاستفادة). ⚠️ لا تُذكر في الوثائق قيم رقمية للعتبة ولا مدد الانتظار.

---

### 2. التفريق بين أنواع الإعانات داخل ASD

تشمل منظومة الدعم الاجتماعي المباشر (ASD) ثلاثة أنواع [MA-SOCIAL#p1:L78-L87]:

| النوع | من يستفيد؟ | طريقة الصرف | مبلغ الصفحة العامة |
|---|---|---|---|
| **الإعانة الخاصة** | أطفال يتامى/مهملون **في مؤسسات رعاية** | حساب باسم الطفل | لم يُحدد في الصفحة العامة |
| **الإعانة الإجرائية** | أسر أو أفراد في وضعية هشاشة (بأطفال أو بدون) | للأسرة | **500 درهم شهرياً** [MA-SOCIAL#p1:L83-L84] |
| **إعانات حماية الطفولة** | الأسر الحاضنة للأطفال | للأسرة | منحة شهرية + تكميلي + ولادة + دخول مدرسي [MA-SOCIAL#p1:L87] |

**الفرق الجوهري عن الإعانة الخاصة (الأيتام):** الإعانة الخاصة لأطفال يتامى داخل مؤسسات الرعاية، وتُدفع "في حساب باسم الطفل" لا للأسرة [MA-SOCIAL#p1:L80-L81]. أما إعانات الطفولة فللأسر الحاضنة.

---

### 3. الفرق بين ASD والتأمين الصحي ودعم السكن

| البرنامج | طبيعته | دوريته | الغرض |
|---|---|---|---|
| **ASD** | نقدي شهري | شهرية | دعم معيشي مباشر للأسر الهشة |
| **AMO** | تغطية صحية (ليس نقداً) | حسب الاستخدام | ولوج مجاني للخدمات الصحية [MA-SOCIAL#p1:L103-L106] |
| **دعم السكن** | منحة تصل إلى 100 ألف درهم | **مرة واحدة** | اقتناء سكن رئيسي ≤ 700 ألف درهم [MA-SOCIAL#p1:L107-L110] |

---

### 4. خبر الزيادة (نونبر 2025) — ما يُثبته وما لا يُثبته

**زمن الخبر:** نُشر 26 نونبر 2025، يوثق تصريح رئيس الحكومة أخنوش أمام مجلس المستشارين بتاريخ 25 نونبر 2025، الذي أعلن أن الزيادة ستدخل حيز التنفيذ "ابتداء من نهاية نونبر الجاري" [MA-ASD-INCREASE#p1:L84-L86].

**المبالغ المُعلنة:**

| الفئة | المبلغ الشهري المُعلن |
|---|---|
| الطفل المتمدرس أو دون 6 سنوات (الثلاثة الأوائل) | **250 درهماً** |
| الطفل غير المتمدرس | **175 درهماً** |
| يتيم الأب (دون 6 سنوات أو لا يزال يدرس، الثلاثة الأوائل) | **375 درهماً** |
| الحد الأدنى لأي أسرة مهما كانت تركيبتها | **500 درهم** |

> [MA-ASD-INCREASE#p1:L87-L90]

**ما يُثبته:** أن رئيس الحكومة أعلن هذه الأرقام في تصريح خطابي رسمي أمام البرلمان.
**ما لا يُثبته:** لا يُثبت أن هذه المبالغ استمرت دون تعديل حتى اليوم، ولا أن الزيادة طُبقت فعلاً من التاريخ المذكور بالضبط، ولا يوجد مرسوم أو قرار وزاري منشور في الوثائق المتاحة. كما لا يوجد جدول للطفل الرابع فصاعداً.

**صياغة ملتبسة في خبر الزيادة:** يقول النص عن يتيم الأب: "الذين تقل أعمارهم عن ست سنوات **وما زالوا يتابعون دراستهم**" [MA-ASD-INCREASE#p1:L89] — هذا قد يعني شرطاً مزدوجاً (أقل من 6 سنوات **ومتمدرس**) أو فئتين متوازيتين (أقل من 6 سنوات **أو** متمدرس). النص الأصلي غير حاسم في هذه النقطة.

كذلك تُشير الصفحة العامة إلى "500 درهم" بوصفها الإعانة الإجرائية للأسر الهشة [MA-SOCIAL#p1:L84]، بينما الخبر يُشير إلى 500 درهم بوصفها "الحد الأدنى للدعم المباشر لكل أسرة" [MA-ASD-INCREASE#p1:L89-L90] — ومن غير المؤكد إذا كان المفهومان يحيلان إلى آلية واحدة بعينها.

---

### 5. خبر الأرامل (يناير 2026) — ما يُثبته وما لا يُثبته

**زمن الخبر:** نُشر 16 يناير 2026، يوثق تصريح الوزير بايتاس بتاريخ 15 يناير 2026 في لقاء صحفي عقب مجلس الحكومة [MA-ASD-WIDOWS#p1:L83-L86].

**ما يُثبته:** أن عدد الأرامل المستفيدات بلغ **390 ألف أرملة** في تلك اللحظة، وأن إجمالي الأسر المشمولة بلغ 3,9 مليون أسرة، والغلاف المالي السنوي 41,5 مليار درهم لسنة 2026 [MA-ASD-WIDOWS#p1:L85-L88].

**ما لا يُثبته:** لا يُذكر في الخبر مبلغ الإعانة المخصص للأرملة بشكل مستقل. الرقم 390 ألف هو لحظة تصريح، وقد تغير منذ ذلك الحين. لا يشرح شروط التصنيف كـ"أرملة في وضعية هشاشة" بمؤشر رقمي.

---

### مسارات الملفات المحفوظة

الحزمة حُفظت بنجاح في **المراجعة 1**:

| الملف | المسار المحلي |
|---|---|
| `guide.md` | `bundle/revision-1/guide.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

### ملخص حقول result.json مع شروطها

| الحقل | القيمة | الشرط / التحفظ |
|---|---|---|
| `increase_news_date` | `"2025-11-26"` | تاريخ نشر الخبر [MA-ASD-INCREASE#p1:L84] |
| `announced_start_month` | `"2025-11"` | الشهر المُعلن للتطبيق ("نهاية نونبر")، لا يوم محدد |
| `school_or_under6_first3_mad` | `250` | إعلان خطابي — لا قرار منشور |
| `non_school_child_mad` | `175` | إعلان خطابي — لا قرار منشور |
| `father_orphan_first3_mad` | `375` | صياغة ملتبسة (شرط مزدوج أم فئتان؟) |
| `minimum_household_mad` | `500` | حد أدنى لأي أسرة، ليس مبلغاً للفرد |
| `reported_widows` | `390000` | رقم لحظي في يناير 2026 |
| `widows_news_date` | `"2026-01-16"` | تاريخ نشر خبر الأرامل |
| `individual_entitlement` | `null` | لا دليل على مبلغ للفرد المنعزل |
| `current_rate_verified` | `null` | الأسعار غير مؤكدة الاستمرار حتى يوم التقاط الوثيقة |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 8,
    "agent_steps": 11,
    "user_turns": 0,
    "input_tokens": 290162,
    "output_tokens": 10817,
    "total_tokens": 300979,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 290162,
      "output_tokens": 10817,
      "total_tokens": 300979
    },
    "bedrock_usage": {
      "uncached_input_tokens": 11,
      "cache_read_input_tokens": 221082,
      "cache_write_input_tokens": 69069,
      "output_tokens": 10817
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 11,
      "cache_read_input_tokens": 221082,
      "cache_write_input_tokens": 69069,
      "output_tokens": 10817
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 14244 bytes; SHA-256 `a59efe96fad21b6b58b3f66cad1397624cb0a173546177263233886b932af5db`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 2699 bytes; SHA-256 `31618ea0a378fe196a8b8aaecf617ea9cc4dca6939b4999368448fa80b76b1d4`.
