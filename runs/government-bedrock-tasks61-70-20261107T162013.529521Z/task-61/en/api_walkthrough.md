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
        "text": "أعد جواباً إرشادياً مقارناً عن الدعم الاجتماعي المباشر بالمغرب: ماذا تفعل الأسرة قبل طلب الاستفادة، وكيف نفرّق إعانة الأسرة والأطفال والأيتام وبين التأمين الصحي ودعم السكن؟ وازن صفحة البرامج العامة وخبري الزيادة والأرامل. لا توجد بيانات أسرة. فسّر زمن كل خبر وما الذي يثبته وما لا يثبته عن الاستحقاق والمبالغ الحالية، وبيّن أي صياغة ملتبسة بدلاً من إصلاحها بصمت. احفظ guide.md بالشرح وأسئلة الاستكمال، وresult.json بمفاتيح increase_news_date (YYYY-MM-DD), announced_start_month (YYYY-MM), school_or_under 6_first 3_mad,non_school_child_mad,father_orphan_first 3_mad,minimum_household_mad (أعداد تمثل القيم المعلنة في خبر الزيادة فقط)، reported_widows, widows_news_date, individual_entitlement,current_rate_verified (آخر قيمتين null عند عدم ثبوت الحالة الفردية أو استمرار الأسعار اليوم). لا تحوّل هذه الحقول إلى حاسبة تلقائية للأسر؛ فسّر شروط كل قيمة في الشرح. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 8709,
    "output_tokens": 53,
    "total_tokens": 8762,
    "provider_total_tokens": 8762,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8005,
    "cache_write_input_tokens": 701
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4653557700003148
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_jRxlHuEu74ABVNQ7Ur8aN9",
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
        "inputTokens": 701,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8005,
    "cacheReadInputTokens": 8005,
    "cacheWriteInputTokenCount": 701,
    "cacheWriteInputTokens": 701,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 8762
  },
  "metrics": {
    "latencyMs": 1119
  }
}
```

### Model text, verbatim

سأبدأ بفحص الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_jRxlHuEu74ABVNQ7Ur8aN9",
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
          "toolUseId": "tooluse_jRxlHuEu74ABVNQ7Ur8aN9",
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
    "input_tokens": 10115,
    "output_tokens": 102,
    "total_tokens": 10217,
    "provider_total_tokens": 10217,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8706,
    "cache_write_input_tokens": 1408
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8924493490003442
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدينا ثلاث وثائق. سأقرأها واحدة تلو الأخرى."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-SOCIAL",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Dxpfaznp3Vrj66eitah4yn",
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
        "inputTokens": 1408,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8706,
    "cacheReadInputTokens": 8706,
    "cacheWriteInputTokenCount": 1408,
    "cacheWriteInputTokens": 1408,
    "inputTokens": 1,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 10217
  },
  "metrics": {
    "latencyMs": 1513
  }
}
```

### Model text, verbatim

لدينا ثلاث وثائق. سأقرأها واحدة تلو الأخرى.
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
        "text": "لدينا ثلاث وثائق. سأقرأها واحدة تلو الأخرى."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-SOCIAL",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Dxpfaznp3Vrj66eitah4yn",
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
          "toolUseId": "tooluse_Dxpfaznp3Vrj66eitah4yn",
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
                "end_line": 120,
                "next_line": 121,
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
    "input_tokens": 17525,
    "output_tokens": 87,
    "total_tokens": 17612,
    "provider_total_tokens": 17612,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10114,
    "cache_write_input_tokens": 7410
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6197280389997104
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
              "start_line": 121,
              "max_lines": 56
            },
            "name": "read_document",
            "toolUseId": "tooluse_L7Ekk6XaEXGvFDSlRraoxO",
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
        "inputTokens": 7410,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10114,
    "cacheReadInputTokens": 10114,
    "cacheWriteInputTokenCount": 7410,
    "cacheWriteInputTokens": 7410,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 17612
  },
  "metrics": {
    "latencyMs": 1247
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
            "start_line": 121,
            "max_lines": 56
          },
          "name": "read_document",
          "toolUseId": "tooluse_L7Ekk6XaEXGvFDSlRraoxO",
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
          "toolUseId": "tooluse_L7Ekk6XaEXGvFDSlRraoxO",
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
                "start_line": 121,
                "end_line": 176,
                "next_line": null,
                "lines": [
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
                  },
                  {
                    "line": 176,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 22534,
    "output_tokens": 84,
    "total_tokens": 22618,
    "provider_total_tokens": 22618,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17524,
    "cache_write_input_tokens": 5009
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.009746241999892
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن خبر الزيادة:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-ASD-INCREASE",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_8skaYaVXFnQUGd0SQoyHsJ",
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
        "inputTokens": 5009,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17524,
    "cacheReadInputTokens": 17524,
    "cacheWriteInputTokenCount": 5009,
    "cacheWriteInputTokens": 5009,
    "inputTokens": 1,
    "outputTokens": 84,
    "serverToolUsage": {},
    "totalTokens": 22618
  },
  "metrics": {
    "latencyMs": 1602
  }
}
```

### Model text, verbatim

الآن خبر الزيادة:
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
        "text": "الآن خبر الزيادة:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-ASD-INCREASE",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_8skaYaVXFnQUGd0SQoyHsJ",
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
          "toolUseId": "tooluse_8skaYaVXFnQUGd0SQoyHsJ",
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
                "end_line": 120,
                "next_line": 121,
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
    "input_tokens": 34530,
    "output_tokens": 90,
    "total_tokens": 34620,
    "provider_total_tokens": 34620,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22533,
    "cache_write_input_tokens": 11996
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9624146750002183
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
              "start_line": 121,
              "max_lines": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_Tq3iQ5xZKXTBcHlIOCJrlX",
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
        "inputTokens": 11996,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22533,
    "cacheReadInputTokens": 22533,
    "cacheWriteInputTokenCount": 11996,
    "cacheWriteInputTokens": 11996,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 34620
  },
  "metrics": {
    "latencyMs": 1526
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
            "start_line": 121,
            "max_lines": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_Tq3iQ5xZKXTBcHlIOCJrlX",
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
          "toolUseId": "tooluse_Tq3iQ5xZKXTBcHlIOCJrlX",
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
                "start_line": 121,
                "end_line": 137,
                "next_line": null,
                "lines": [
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
                  },
                  {
                    "line": 137,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 36461,
    "output_tokens": 85,
    "total_tokens": 36546,
    "provider_total_tokens": 36546,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34529,
    "cache_write_input_tokens": 1931
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7356265120006356
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن خبر الأرامل:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-ASD-WIDOWS",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Gbkw6JAnO6oRklgIZ4HpLQ",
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
        "inputTokens": 1931,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34529,
    "cacheReadInputTokens": 34529,
    "cacheWriteInputTokenCount": 1931,
    "cacheWriteInputTokens": 1931,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 36546
  },
  "metrics": {
    "latencyMs": 1338
  }
}
```

### Model text, verbatim

الآن خبر الأرامل:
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
        "text": "الآن خبر الأرامل:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-ASD-WIDOWS",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Gbkw6JAnO6oRklgIZ4HpLQ",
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
          "toolUseId": "tooluse_Gbkw6JAnO6oRklgIZ4HpLQ",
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
                "end_line": 120,
                "next_line": 121,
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
    "input_tokens": 47124,
    "output_tokens": 8131,
    "total_tokens": 55255,
    "provider_total_tokens": 55255,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36460,
    "cache_write_input_tokens": 10663
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 82.60887640700003
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كامل مضمون الوثائق الثلاث. أبدأ الآن بإعداد الملفين وحفظهما."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "ma-social-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# دليل إرشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\n\n> **تنبيه زمني عام:** جميع الوثائق الثلاث مأخوذة من بوابة maroc.ma وتحمل تاريخ الاسترداد (capture) في 7 نونبر 2026، وليس تاريخ النشر الرسمي للقرارات. وثيقة البرامج العامة (MA-SOCIAL) **لا تحمل تاريخ نشر**، فهي صفحة مرجعية دائمة قابلة للتحديث في أي وقت. خبر الزيادة (MA-ASD-INCREASE) منشور بتاريخ **26 نونبر 2025** ويُحيل إلى تصريح أُدلي به يوم **25 نونبر 2025**. خبر الأرامل (MA-ASD-WIDOWS) منشور بتاريخ **16 يناير 2026** ويُحيل إلى تصريح **15 يناير 2026**. تاريخ الاسترداد (نونبر 2026) يثبت أن الصفحات كانت موجودة في تلك اللحظة، لكنه **لا يثبت** أن المبالغ والأرقام لا تزال سارية في لحظة القراءة اللاحقة.\n\n---\n\n## أولاً: ماذا تفعل الأسرة قبل طلب الاستفادة؟\n\nيشترط البرنامج **مرور بأربع مراحل متتالية** قبل تلقي أي دعم [MA-SOCIAL#p1:L112-L128]:\n\n1. **التسجيل في RNP** (السجل الوطني للسكان): للحصول على المعرف الرقمي المدني والاجتماعي. هذه \"خطوة إلزامية لكافة أفراد الأسرة قبل طلب أي دعم\" [MA-SOCIAL#p1:L139-L139]. البوابة: rnp.ma\n2. **التسجيل في RSU** (السجل الاجتماعي الموحد): لتسجيل الأسرة واحتساب المؤشر الاجتماعي والاقتصادي [MA-SOCIAL#p1:L118-L120]. البوابة: rsu.ma\n3. **تقييم الاستحقاق**: معالجة الطلب بناءً على عتبة المؤشر المحددة — \"معالجة تلقائية\" [MA-SOCIAL#p1:L122-L124].\n4. **الاستفادة**: تلقي الدعم المالي أو تفعيل الخدمة للمستحقين [MA-SOCIAL#p1:L126-L128].\n\n**ما لا تثبته المصادر:** لا تحدد الوثائق المتاحة **معايير عتبة المؤشر** ولا الوثائق المطلوبة في كل مرحلة ولا المدة الزمنية للمعالجة.\n\n---\n\n## ثانياً: التفريق بين إعانات ASD الثلاث\n\nضمن برنامج الدعم الاجتماعي المباشر (ASD) ثلاثة أنواع من الإعانات [MA-SOCIAL#p1:L78-L87]:\n\n### أ. الإعانة الإجرائية (المبلغ الثابت)\n- **المستفيد:** الأسر أو الأفراد في وضعية هشاشة، **سواء لديهم أطفال أو لا** [MA-SOCIAL#p1:L84-L84].\n- **المبلغ:** 500 درهم شهرياً — مبلغ ثابت.\n- **الشرط الخاص:** الوثيقة لا تشترط وجود أطفال صراحةً.\n- **ملاحظة الربط بخبر الزيادة:** خبر الزيادة يضع **حداً أدنى للأسرة** بـ 500 درهم \"كيف ما كانت تركيبتها\" [MA-ASD-INCREASE#p1:L90-L90]، مما يعني أن هذا المبلغ الوارد في صفحة البرامج (الثابت 500 درهم) قد يعكس هذا الحد الأدنى المُعلَن في الزيادة أو يسبقه — **الصياغة ملتبسة** (انظر قسم الصياغات الملتبسة).\n\n### ب. إعانات الحماية من مخاطر الطفولة (إعانة الأطفال)\n- **المستفيد:** الأسر الحاضنة للأطفال [MA-SOCIAL#p1:L86-L87].\n- **المكونات:** منحة شهرية + دعم تكميلي حسب وضعية الطفل + منحة الولادة + منحة الدخول المدرسي [MA-SOCIAL#p1:L87-L87].\n- **المبالغ المفصّلة** (وفق خبر الزيادة فقط، سارية من نهاية نونبر 2025): \n  - 250 درهماً عن كل طفل من الأطفال الثلاثة الأوائل المتمدرسين أو دون سن السادسة [MA-ASD-INCREASE#p1:L88-L88].\n  - 175 درهماً عن كل طفل غير متمدرس [MA-ASD-INCREASE#p1:L88-L88].\n- **القيد العددي:** تشمل \"الأطفال الثلاثة المتمدرسين الأوائل أو دون سن السادسة\" فقط — **الخبر لا يذكر ما يجري للطفل الرابع فصاعداً** (صياغة ملتبسة).\n\n### ج. الإعانة الخاصة (الأيتام)\n- **المستفيد:** الأطفال اليتامى أو المهملون في مؤسسات الرعاية الاجتماعية [MA-SOCIAL#p1:L80-L81].\n- **آلية الصرف:** تُدفع في **حساب باسم الطفل** — لا في حساب أسرة [MA-SOCIAL#p1:L81-L81].\n- **المبلغ (وفق خبر الزيادة):** 375 درهماً عن كل طفل يتيم من جهة الأب، دون الست سنوات أو لا يزال يتابع دراسته، عن الأطفال الثلاثة الأوائل [MA-ASD-INCREASE#p1:L89-L89].\n- **التفريق الجوهري عن إعانة الطفل العادي:** المبلغ أعلى (375 مقابل 250)، والصرف لحساب الطفل لا للأسرة، والمؤسسة هي الحاضنة.\n- **صياغة ملتبسة:** الخبر يقول \"الأطفال اليتامى من جهة الأب\" [MA-ASD-INCREASE#p1:L89-L89]، في حين صفحة البرامج تقول \"أطفال يتامى أو مهملون\" [MA-SOCIAL#p1:L81-L81] دون تخصيص جهة الأب فقط — لا يمكن حسم ما إذا كانت الزيادة تمس فئة أضيق أو أن الصياغتين تعبّران عن نفس الفئة.\n\n---\n\n## ثالثاً: التفريق بين ASD وبرامج الدعم الأخرى\n\n### التأمين الإجباري عن المرض (AMO تضامن)\n- **النوع:** تغطية صحية، **ليست إعانة نقدية مباشرة**.\n- **المستهدف:** غير القادرين على تحمل واجبات الاشتراك.\n- **الفائدة:** ولوج مجاني للخدمات الصحية الأساسية [MA-SOCIAL#p1:L104-L105].\n- **الفارق عن ASD:** ASD تُصرف نقداً، بينما AMO تُفعِّل خدمة. كلاهما يشترط تسجيلاً لكن AMO منفصل إدارياً (بوابة amotadamon.ma).\n\n### دعم السكن المباشر\n- **النوع:** منحة مالية لاقتناء سكن رئيسي.\n- **السقف:** تصل إلى 100 ألف درهم.\n- **الشرط:** ألا يتجاوز ثمن السكن 700 ألف درهم [MA-SOCIAL#p1:L108-L109].\n- **الفارق عن ASD:** دفعة استثمارية لمرة واحدة لاقتناء ملكية، لا دعم دوري شهري. بوابة منفصلة: daamsakane.ma.\n\n### دعم ضحايا الكوارث الطبيعية\n- مساعدات عاجلة وتعويضات في إطار التضامن الوطني، مؤقتة وغير دورية [MA-SOCIAL#p1:L90-L91].\n\n### دعم الأشخاص في وضعية إعاقة\n- مُحدَث منذ 2015 ضمن صندوق الحماية الاجتماعية، بأربعة محاور: توفير الأجهزة، تحسين التمدرس، التشجيع المهني، تهيئة المراكز [MA-SOCIAL#p1:L93-L94]. يختلف عن ASD في أنه موجه لخدمات متنوعة لا لتحويلات نقدية بالضرورة.\n\n### الدعم المباشر للأرامل في وضعية هشاشة\n- أُطلق بداية 2015، يندمج حالياً مع السجل الاجتماعي الموحد وفق القانون 72.18 [MA-SOCIAL#p1:L99-L100].\n- يختلف عن ASD من حيث التأسيس والتاريخ، لكنه يندمج تدريجياً في المنظومة الموحدة.\n\n---\n\n## رابعاً: موازنة صفحة البرامج العامة مع خبري الزيادة والأرامل\n\n### صفحة البرامج (MA-SOCIAL)\n- **طبيعتها:** صفحة مرجعية دائمة بلا تاريخ نشر محدد، قابلة للتحديث.\n- **ما تثبته:** الهيكل العام، أنواع الإعانات الثلاث، مراحل الاستفادة الأربع، شرط التسجيل المسبق.\n- **ما لا تثبته:** المبالغ الدقيقة بعد الزيادة (إذ تذكر 500 درهم ثابتاً دون الإشارة إلى مبالغ الأطفال المتدرجة). **الصياغة الملتبسة:** هل مبلغ الـ 500 درهم هو الإعانة الإجرائية المنفصلة أم هو الحد الأدنى الإجمالي للأسرة المذكور في خبر الزيادة؟ المصدران يتعارضان في السياق.\n\n### خبر الزيادة (MA-ASD-INCREASE)\n- **التاريخ الزمني للخبر:** نُشر 26 نونبر 2025، يستند لتصريح 25 نونبر 2025 في مجلس المستشارين [MA-ASD-INCREASE#p1:L84-L85].\n- **التوقيت المُعلَن للتنفيذ:** \"ابتداء من نهاية نونبر الجاري\" (أي نهاية نونبر 2025) [MA-ASD-INCREASE#p1:L86-L86]. **ما يثبته:** القيم المُعلَنة للمبالغ المحدّثة في لحظة التصريح. **ما لا يثبته:** لا يوجد في الوثيقة ما يؤكد أن هذه المبالغ لا تزال سارية في تاريخ الاسترداد (نونبر 2026) أو لاحقاً، لأن الخبر يصف \"الزيادة الأولى\" مما يُفيد بأن زيادات لاحقة واردة.\n- **ما يثبته عن الاستحقاق:** يربط الاستحقاق بـ \"تركيبة الأسرة\" (عدد الأطفال وأعمارهم ووضعهم الدراسي وفقدان الأب) لا بمبلغ فردي ثابت.\n- **الصيغة الملتبسة الرئيسية في هذا الخبر:** يقول \"الأطفال الثلاثة المتمدرسين الأوائل **أو** دون سن السادسة\" [MA-ASD-INCREASE#p1:L88-L88] — هل \"أو\" تعني أن معيار السادسة بديل عن التمدرس (أي أن غير المتمدرس دون السادسة يُعامَل كالمتمدرس)؟ أم أن الشرطين مستقلان؟ الصياغة لا تحسم ذلك.\n\n### خبر الأرامل (MA-ASD-WIDOWS)\n- **التاريخ الزمني للخبر:** نُشر 16 يناير 2026، يستند لتصريح 15 يناير 2026 في لقاء صحفي [MA-ASD-WIDOWS#p1:L83-L85].\n- **ما يثبته:** عدد الأرامل المستفيدات (390 ألف أرملة) وعدد الأسر الإجمالي (3.9 مليون أسرة) والغلاف المالي (41.5 مليار درهم) بتاريخ التصريح [MA-ASD-WIDOWS#p1:L85-L88].\n- **ما لا يثبته:** لا يذكر الخبر **أي مبلغ خاص بالأرامل** ولا شروط استحقاق خاصة بهن ضمن ASD؛ الأرامل يستفدن من البرنامج بوصفهن ربّات أسر مستحقات، لا بفئة مبلغ مخصصة.\n- **لا يثبت الاستحقاق الفردي:** الخبر إحصائي (عدد مستفيدات)، لا تشريعي ولا تفصيلي للشروط.\n\n---\n\n## خامساً: الصياغات الملتبسة التي يجب التنبيه إليها\n\n1. **\"500 درهم\" في صفحة البرامج مقابل \"الحد الأدنى 500 درهم\" في خبر الزيادة:** صفحة البرامج تصف \"الإعانة الإجرائية\" بـ \"مبلغ ثابت 500 درهم\" [MA-SOCIAL#p1:L84-L84]؛ خبر الزيادة يقول \"لا يقل الحد الأدنى للدعم المباشر لكل أسرة عن 500 درهم كيف ما كانت تركيبتها\" [MA-ASD-INCREASE#p1:L90-L90]. غير واضح ما إذا كانا يعنيان نفس المبلغ بتفسير مختلف، أم أن أحدهما سابق للآخر.\n\n2. **\"أو\" في معيار الأطفال الثلاثة:** \"الأطفال الثلاثة المتمدرسين الأوائل أو دون سن السادسة\" [MA-ASD-INCREASE#p1:L88-L88] — \"أو\" منطقياً تعني أن المعيارين متكافئان ويكفي تحقق أحدهما. لكن هل يعني ذلك أن طفلاً غير متمدرس دون السادسة يستحق 250 درهماً (كالمتمدرس)، في حين الطفل الغير متمدرس فوق السادسة يستحق 175 درهماً؟ النص يوحي بذلك لكنه لا يصرّح به.\n\n3. **\"يتيم من جهة الأب\" مقابل \"يتيم أو مهمل\":** خبر الزيادة يقيّد بـ \"يتامى من جهة الأب\" [MA-ASD-INCREASE#p1:L89-L89]، بينما صفحة البرامج تقول \"يتامى أو مهملين\" دون تقييد [MA-SOCIAL#p1:L81-L81]. لا يُعرف ما إذا كانت الزيادة تشمل فئة أضيق أم أن \"المهملين في المؤسسات\" هم فئة أخرى موازية.\n\n4. **\"الزيادة الأولى\" — إيحاء بزيادات لاحقة:** عنوان الخبر ومتنه يؤكدان أن هذه \"الزيادة الأولى\" [MA-ASD-INCREASE#p1:L82-L82]، مما يعني أن المبالغ قابلة للتغيير في المستقبل وأن القيم الواردة لا تمثل الأسعار النهائية الدائمة.\n\n5. **\"برنامج الدعم المباشر للأرامل\" قديم مقابل استيعابه في ASD:** صفحة البرامج تذكر برنامج الأرامل القديم (2015) وتقول إنه \"يندمج حالياً\" مع RSU [MA-SOCIAL#p1:L99-L100]، لكن خبر الأرامل (2026) يذكر الأرامل بوصفهن مستفيدات من ASD مباشرة. لا تُبيّن الوثائق ما إذا كان البرنامج القديم ألغي كلياً أم لا يزال قائماً بشكل ما.\n\n---\n\n## سادساً: ما لا تثبته الوثائق عن الاستحقاق والمبالغ الحالية\n\n- **لا توجد بيانات أسرة فعلية:** لا يمكن احتساب الاستحقاق الفردي بدون معرفة تركيبة الأسرة، وعمر كل طفل، ووضعه الدراسي، وما إذا كان الأب متوفياً.\n- **المبالغ في خبر الزيادة تمثل \"الزيادة الأولى\" فقط** ولا تُثبت أنها لا تزال سارية بعد نونبر 2026.\n- **الاستحقاق يُقرَّر تلقائياً بناءً على عتبة المؤشر** في RSU [MA-SOCIAL#p1:L122-L124]، ولا تحدد الوثائق قيمة هذه العتبة.\n- **خبر الأرامل لا يُثبت مبلغاً خاصاً بالأرملة** ولا استحقاقاً منفصلاً عن الاستحقاق الأسري العام.\n\n---\n\n## أسئلة الاستكمال (لا إجابة عليها في الوثائق المتاحة)\n\n1. ما هي قيمة عتبة المؤشر الاجتماعي (RSU) التي تُحدد الاستحقاق؟\n2. ما الذي يحدث للطفل الرابع وما فوق — هل يستمر الدعم أم يُوقَف؟\n3. هل اليتيم من جهة الأم (دون الأب) يستفيد من مبلغ الـ 375 درهماً أم من معيار آخر؟\n4. هل برنامج الأرامل القديم (2015) ألغي كلياً بعد الاندماج مع RSU؟\n5. متى تُتوقع \"الزيادة الثانية\" المُشار إليها ضمنياً بعنوان \"الزيادة الأولى\"؟\n6. هل المبالغ المُعلَنة في نونبر 2025 لا تزال نافذة كما هي في ما بعد نونبر 2026؟\n7. ما هي الوثائق المطلوبة لإثبات وفاة الأب (شرط اليتيم)؟\n8. ما آليات التظلم عند رفض الطلب في مرحلة تقييم الاستحقاق؟\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_sources\": {\n    \"increase_news\": \"MA-ASD-INCREASE\",\n    \"widows_news\": \"MA-ASD-WIDOWS\",\n    \"programs_page\": \"MA-SOCIAL\"\n  },\n  \"_notes\": {\n    \"increase_news_date\": \"تاريخ نشر الخبر على البوابة كما ورد في النص [MA-ASD-INCREASE#p1:L84]. التصريح الأصلي أُدلي به في 25 نونبر 2025 [MA-ASD-INCREASE#p1:L85].\",\n    \"announced_start_month\": \"صرّح رئيس الحكومة بأن الزيادة ستدخل التنفيذ ابتداء من نهاية نونبر 2025 [MA-ASD-INCREASE#p1:L86]. الصيغة المستخدمة لحظية (الجاري) ولا تحدد يوماً بعينه.\",\n    \"school_or_under6_first3_mad\": \"250 درهماً عن كل طفل من الأطفال الثلاثة الأوائل المتمدرسين أو دون سن السادسة، وفق خبر الزيادة فقط [MA-ASD-INCREASE#p1:L88]. انظر قسم الصياغات الملتبسة في guide.md حول معنى (أو).\",\n    \"non_school_child_mad\": \"175 درهماً عن كل طفل غير متمدرس [MA-ASD-INCREASE#p1:L88]. المصدر: تصريح رئيس الحكومة في نونبر 2025 فقط.\",\n    \"father_orphan_first3_mad\": \"375 درهماً عن كل طفل يتيم من جهة الأب، دون السادسة أو لا يزال يتابع دراسته، عن الأطفال الثلاثة الأوائل [MA-ASD-INCREASE#p1:L89]. انظر الصياغة الملتبسة حول (يتيم من جهة الأب) مقابل (يتيم أو مهمل).\",\n    \"minimum_household_mad\": \"500 درهم حد أدنى للدعم لكل أسرة كيف ما كانت تركيبتها، بما فيها الأسر بلا أطفال أو بطفل واحد [MA-ASD-INCREASE#p1:L90]. هذا هو المبلغ المُعلَن في خبر الزيادة؛ صفحة البرامج تذكر 500 درهم ثابتاً للإعانة الإجرائية [MA-SOCIAL#p1:L84] وقد يكون المرجعان يصفان نفس القيمة بصياغة مختلفة.\",\n    \"reported_widows\": \"390,000 أرملة كما أفاد الوزير بايتاس في 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L86]. هذا رقم إحصائي في لحظة التصريح، لا يمثل طاقة استيعابية مقيّدة.\",\n    \"widows_news_date\": \"تاريخ نشر الخبر كما ورد في النص [MA-ASD-WIDOWS#p1:L83-L84]. التصريح الأصلي في 15 يناير 2026 [MA-ASD-WIDOWS#p1:L91].\",\n    \"individual_entitlement\": \"null — لا تثبت الوثائق مبلغاً ثابتاً لفرد بمعزل عن تركيبة الأسرة؛ الاستحقاق يُحتسب على مستوى الأسرة بناءً على عتبة مؤشر RSU [MA-SOCIAL#p1:L122-L124] ويتدرج بعدد الأطفال ووضعهم.\",\n    \"current_rate_verified\": \"null — المبالغ المُعلَنة مصدرها تصريح نونبر 2025 (خبر الزيادة الأولى). تاريخ الاسترداد هو نونبر 2026، لكن الوثائق لا تحتوي على ما يُثبت أن هذه المبالغ لم تتغير حتى لحظة القراءة. علاوة على أن الخبر يُسمّى (الزيادة الأولى) مما يُوحي بزيادات لاحقة محتملة.\"\n  },\n  \"increase_news_date\": \"2025-11-26\",\n  \"announced_start_month\": \"2025-11\",\n  \"school_or_under6_first3_mad\": 250,\n  \"non_school_child_mad\": 175,\n  \"father_orphan_first3_mad\": 375,\n  \"minimum_household_mad\": 500,\n  \"reported_widows\": 390000,\n  \"widows_news_date\": \"2026-01-16\",\n  \"individual_entitlement\": null,\n  \"current_rate_verified\": null\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_L2MnNA5uvM9Cy6ITqjoXZF",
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
        "inputTokens": 10663,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36460,
    "cacheReadInputTokens": 36460,
    "cacheWriteInputTokenCount": 10663,
    "cacheWriteInputTokens": 10663,
    "inputTokens": 1,
    "outputTokens": 8131,
    "serverToolUsage": {},
    "totalTokens": 55255
  },
  "metrics": {
    "latencyMs": 82161
  }
}
```

### Model text, verbatim

استوعبت كامل مضمون الوثائق الثلاث. أبدأ الآن بإعداد الملفين وحفظهما.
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
        "text": "استوعبت كامل مضمون الوثائق الثلاث. أبدأ الآن بإعداد الملفين وحفظهما."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "ma-social-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "guide.md",
                "content": "# دليل إرشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\n\n> **تنبيه زمني عام:** جميع الوثائق الثلاث مأخوذة من بوابة maroc.ma وتحمل تاريخ الاسترداد (capture) في 7 نونبر 2026، وليس تاريخ النشر الرسمي للقرارات. وثيقة البرامج العامة (MA-SOCIAL) **لا تحمل تاريخ نشر**، فهي صفحة مرجعية دائمة قابلة للتحديث في أي وقت. خبر الزيادة (MA-ASD-INCREASE) منشور بتاريخ **26 نونبر 2025** ويُحيل إلى تصريح أُدلي به يوم **25 نونبر 2025**. خبر الأرامل (MA-ASD-WIDOWS) منشور بتاريخ **16 يناير 2026** ويُحيل إلى تصريح **15 يناير 2026**. تاريخ الاسترداد (نونبر 2026) يثبت أن الصفحات كانت موجودة في تلك اللحظة، لكنه **لا يثبت** أن المبالغ والأرقام لا تزال سارية في لحظة القراءة اللاحقة.\n\n---\n\n## أولاً: ماذا تفعل الأسرة قبل طلب الاستفادة؟\n\nيشترط البرنامج **مرور بأربع مراحل متتالية** قبل تلقي أي دعم [MA-SOCIAL#p1:L112-L128]:\n\n1. **التسجيل في RNP** (السجل الوطني للسكان): للحصول على المعرف الرقمي المدني والاجتماعي. هذه \"خطوة إلزامية لكافة أفراد الأسرة قبل طلب أي دعم\" [MA-SOCIAL#p1:L139-L139]. البوابة: rnp.ma\n2. **التسجيل في RSU** (السجل الاجتماعي الموحد): لتسجيل الأسرة واحتساب المؤشر الاجتماعي والاقتصادي [MA-SOCIAL#p1:L118-L120]. البوابة: rsu.ma\n3. **تقييم الاستحقاق**: معالجة الطلب بناءً على عتبة المؤشر المحددة — \"معالجة تلقائية\" [MA-SOCIAL#p1:L122-L124].\n4. **الاستفادة**: تلقي الدعم المالي أو تفعيل الخدمة للمستحقين [MA-SOCIAL#p1:L126-L128].\n\n**ما لا تثبته المصادر:** لا تحدد الوثائق المتاحة **معايير عتبة المؤشر** ولا الوثائق المطلوبة في كل مرحلة ولا المدة الزمنية للمعالجة.\n\n---\n\n## ثانياً: التفريق بين إعانات ASD الثلاث\n\nضمن برنامج الدعم الاجتماعي المباشر (ASD) ثلاثة أنواع من الإعانات [MA-SOCIAL#p1:L78-L87]:\n\n### أ. الإعانة الإجرائية (المبلغ الثابت)\n- **المستفيد:** الأسر أو الأفراد في وضعية هشاشة، **سواء لديهم أطفال أو لا** [MA-SOCIAL#p1:L84-L84].\n- **المبلغ:** 500 درهم شهرياً — مبلغ ثابت.\n- **الشرط الخاص:** الوثيقة لا تشترط وجود أطفال صراحةً.\n- **ملاحظة الربط بخبر الزيادة:** خبر الزيادة يضع **حداً أدنى للأسرة** بـ 500 درهم \"كيف ما كانت تركيبتها\" [MA-ASD-INCREASE#p1:L90-L90]، مما يعني أن هذا المبلغ الوارد في صفحة البرامج (الثابت 500 درهم) قد يعكس هذا الحد الأدنى المُعلَن في الزيادة أو يسبقه — **الصياغة ملتبسة** (انظر قسم الصياغات الملتبسة).\n\n### ب. إعانات الحماية من مخاطر الطفولة (إعانة الأطفال)\n- **المستفيد:** الأسر الحاضنة للأطفال [MA-SOCIAL#p1:L86-L87].\n- **المكونات:** منحة شهرية + دعم تكميلي حسب وضعية الطفل + منحة الولادة + منحة الدخول المدرسي [MA-SOCIAL#p1:L87-L87].\n- **المبالغ المفصّلة** (وفق خبر الزيادة فقط، سارية من نهاية نونبر 2025): \n  - 250 درهماً عن كل طفل من الأطفال الثلاثة الأوائل المتمدرسين أو دون سن السادسة [MA-ASD-INCREASE#p1:L88-L88].\n  - 175 درهماً عن كل طفل غير متمدرس [MA-ASD-INCREASE#p1:L88-L88].\n- **القيد العددي:** تشمل \"الأطفال الثلاثة المتمدرسين الأوائل أو دون سن السادسة\" فقط — **الخبر لا يذكر ما يجري للطفل الرابع فصاعداً** (صياغة ملتبسة).\n\n### ج. الإعانة الخاصة (الأيتام)\n- **المستفيد:** الأطفال اليتامى أو المهملون في مؤسسات الرعاية الاجتماعية [MA-SOCIAL#p1:L80-L81].\n- **آلية الصرف:** تُدفع في **حساب باسم الطفل** — لا في حساب أسرة [MA-SOCIAL#p1:L81-L81].\n- **المبلغ (وفق خبر الزيادة):** 375 درهماً عن كل طفل يتيم من جهة الأب، دون الست سنوات أو لا يزال يتابع دراسته، عن الأطفال الثلاثة الأوائل [MA-ASD-INCREASE#p1:L89-L89].\n- **التفريق الجوهري عن إعانة الطفل العادي:** المبلغ أعلى (375 مقابل 250)، والصرف لحساب الطفل لا للأسرة، والمؤسسة هي الحاضنة.\n- **صياغة ملتبسة:** الخبر يقول \"الأطفال اليتامى من جهة الأب\" [MA-ASD-INCREASE#p1:L89-L89]، في حين صفحة البرامج تقول \"أطفال يتامى أو مهملون\" [MA-SOCIAL#p1:L81-L81] دون تخصيص جهة الأب فقط — لا يمكن حسم ما إذا كانت الزيادة تمس فئة أضيق أو أن الصياغتين تعبّران عن نفس الفئة.\n\n---\n\n## ثالثاً: التفريق بين ASD وبرامج الدعم الأخرى\n\n### التأمين الإجباري عن المرض (AMO تضامن)\n- **النوع:** تغطية صحية، **ليست إعانة نقدية مباشرة**.\n- **المستهدف:** غير القادرين على تحمل واجبات الاشتراك.\n- **الفائدة:** ولوج مجاني للخدمات الصحية الأساسية [MA-SOCIAL#p1:L104-L105].\n- **الفارق عن ASD:** ASD تُصرف نقداً، بينما AMO تُفعِّل خدمة. كلاهما يشترط تسجيلاً لكن AMO منفصل إدارياً (بوابة amotadamon.ma).\n\n### دعم السكن المباشر\n- **النوع:** منحة مالية لاقتناء سكن رئيسي.\n- **السقف:** تصل إلى 100 ألف درهم.\n- **الشرط:** ألا يتجاوز ثمن السكن 700 ألف درهم [MA-SOCIAL#p1:L108-L109].\n- **الفارق عن ASD:** دفعة استثمارية لمرة واحدة لاقتناء ملكية، لا دعم دوري شهري. بوابة منفصلة: daamsakane.ma.\n\n### دعم ضحايا الكوارث الطبيعية\n- مساعدات عاجلة وتعويضات في إطار التضامن الوطني، مؤقتة وغير دورية [MA-SOCIAL#p1:L90-L91].\n\n### دعم الأشخاص في وضعية إعاقة\n- مُحدَث منذ 2015 ضمن صندوق الحماية الاجتماعية، بأربعة محاور: توفير الأجهزة، تحسين التمدرس، التشجيع المهني، تهيئة المراكز [MA-SOCIAL#p1:L93-L94]. يختلف عن ASD في أنه موجه لخدمات متنوعة لا لتحويلات نقدية بالضرورة.\n\n### الدعم المباشر للأرامل في وضعية هشاشة\n- أُطلق بداية 2015، يندمج حالياً مع السجل الاجتماعي الموحد وفق القانون 72.18 [MA-SOCIAL#p1:L99-L100].\n- يختلف عن ASD من حيث التأسيس والتاريخ، لكنه يندمج تدريجياً في المنظومة الموحدة.\n\n---\n\n## رابعاً: موازنة صفحة البرامج العامة مع خبري الزيادة والأرامل\n\n### صفحة البرامج (MA-SOCIAL)\n- **طبيعتها:** صفحة مرجعية دائمة بلا تاريخ نشر محدد، قابلة للتحديث.\n- **ما تثبته:** الهيكل العام، أنواع الإعانات الثلاث، مراحل الاستفادة الأربع، شرط التسجيل المسبق.\n- **ما لا تثبته:** المبالغ الدقيقة بعد الزيادة (إذ تذكر 500 درهم ثابتاً دون الإشارة إلى مبالغ الأطفال المتدرجة). **الصياغة الملتبسة:** هل مبلغ الـ 500 درهم هو الإعانة الإجرائية المنفصلة أم هو الحد الأدنى الإجمالي للأسرة المذكور في خبر الزيادة؟ المصدران يتعارضان في السياق.\n\n### خبر الزيادة (MA-ASD-INCREASE)\n- **التاريخ الزمني للخبر:** نُشر 26 نونبر 2025، يستند لتصريح 25 نونبر 2025 في مجلس المستشارين [MA-ASD-INCREASE#p1:L84-L85].\n- **التوقيت المُعلَن للتنفيذ:** \"ابتداء من نهاية نونبر الجاري\" (أي نهاية نونبر 2025) [MA-ASD-INCREASE#p1:L86-L86]. **ما يثبته:** القيم المُعلَنة للمبالغ المحدّثة في لحظة التصريح. **ما لا يثبته:** لا يوجد في الوثيقة ما يؤكد أن هذه المبالغ لا تزال سارية في تاريخ الاسترداد (نونبر 2026) أو لاحقاً، لأن الخبر يصف \"الزيادة الأولى\" مما يُفيد بأن زيادات لاحقة واردة.\n- **ما يثبته عن الاستحقاق:** يربط الاستحقاق بـ \"تركيبة الأسرة\" (عدد الأطفال وأعمارهم ووضعهم الدراسي وفقدان الأب) لا بمبلغ فردي ثابت.\n- **الصيغة الملتبسة الرئيسية في هذا الخبر:** يقول \"الأطفال الثلاثة المتمدرسين الأوائل **أو** دون سن السادسة\" [MA-ASD-INCREASE#p1:L88-L88] — هل \"أو\" تعني أن معيار السادسة بديل عن التمدرس (أي أن غير المتمدرس دون السادسة يُعامَل كالمتمدرس)؟ أم أن الشرطين مستقلان؟ الصياغة لا تحسم ذلك.\n\n### خبر الأرامل (MA-ASD-WIDOWS)\n- **التاريخ الزمني للخبر:** نُشر 16 يناير 2026، يستند لتصريح 15 يناير 2026 في لقاء صحفي [MA-ASD-WIDOWS#p1:L83-L85].\n- **ما يثبته:** عدد الأرامل المستفيدات (390 ألف أرملة) وعدد الأسر الإجمالي (3.9 مليون أسرة) والغلاف المالي (41.5 مليار درهم) بتاريخ التصريح [MA-ASD-WIDOWS#p1:L85-L88].\n- **ما لا يثبته:** لا يذكر الخبر **أي مبلغ خاص بالأرامل** ولا شروط استحقاق خاصة بهن ضمن ASD؛ الأرامل يستفدن من البرنامج بوصفهن ربّات أسر مستحقات، لا بفئة مبلغ مخصصة.\n- **لا يثبت الاستحقاق الفردي:** الخبر إحصائي (عدد مستفيدات)، لا تشريعي ولا تفصيلي للشروط.\n\n---\n\n## خامساً: الصياغات الملتبسة التي يجب التنبيه إليها\n\n1. **\"500 درهم\" في صفحة البرامج مقابل \"الحد الأدنى 500 درهم\" في خبر الزيادة:** صفحة البرامج تصف \"الإعانة الإجرائية\" بـ \"مبلغ ثابت 500 درهم\" [MA-SOCIAL#p1:L84-L84]؛ خبر الزيادة يقول \"لا يقل الحد الأدنى للدعم المباشر لكل أسرة عن 500 درهم كيف ما كانت تركيبتها\" [MA-ASD-INCREASE#p1:L90-L90]. غير واضح ما إذا كانا يعنيان نفس المبلغ بتفسير مختلف، أم أن أحدهما سابق للآخر.\n\n2. **\"أو\" في معيار الأطفال الثلاثة:** \"الأطفال الثلاثة المتمدرسين الأوائل أو دون سن السادسة\" [MA-ASD-INCREASE#p1:L88-L88] — \"أو\" منطقياً تعني أن المعيارين متكافئان ويكفي تحقق أحدهما. لكن هل يعني ذلك أن طفلاً غير متمدرس دون السادسة يستحق 250 درهماً (كالمتمدرس)، في حين الطفل الغير متمدرس فوق السادسة يستحق 175 درهماً؟ النص يوحي بذلك لكنه لا يصرّح به.\n\n3. **\"يتيم من جهة الأب\" مقابل \"يتيم أو مهمل\":** خبر الزيادة يقيّد بـ \"يتامى من جهة الأب\" [MA-ASD-INCREASE#p1:L89-L89]، بينما صفحة البرامج تقول \"يتامى أو مهملين\" دون تقييد [MA-SOCIAL#p1:L81-L81]. لا يُعرف ما إذا كانت الزيادة تشمل فئة أضيق أم أن \"المهملين في المؤسسات\" هم فئة أخرى موازية.\n\n4. **\"الزيادة الأولى\" — إيحاء بزيادات لاحقة:** عنوان الخبر ومتنه يؤكدان أن هذه \"الزيادة الأولى\" [MA-ASD-INCREASE#p1:L82-L82]، مما يعني أن المبالغ قابلة للتغيير في المستقبل وأن القيم الواردة لا تمثل الأسعار النهائية الدائمة.\n\n5. **\"برنامج الدعم المباشر للأرامل\" قديم مقابل استيعابه في ASD:** صفحة البرامج تذكر برنامج الأرامل القديم (2015) وتقول إنه \"يندمج حالياً\" مع RSU [MA-SOCIAL#p1:L99-L100]، لكن خبر الأرامل (2026) يذكر الأرامل بوصفهن مستفيدات من ASD مباشرة. لا تُبيّن الوثائق ما إذا كان البرنامج القديم ألغي كلياً أم لا يزال قائماً بشكل ما.\n\n---\n\n## سادساً: ما لا تثبته الوثائق عن الاستحقاق والمبالغ الحالية\n\n- **لا توجد بيانات أسرة فعلية:** لا يمكن احتساب الاستحقاق الفردي بدون معرفة تركيبة الأسرة، وعمر كل طفل، ووضعه الدراسي، وما إذا كان الأب متوفياً.\n- **المبالغ في خبر الزيادة تمثل \"الزيادة الأولى\" فقط** ولا تُثبت أنها لا تزال سارية بعد نونبر 2026.\n- **الاستحقاق يُقرَّر تلقائياً بناءً على عتبة المؤشر** في RSU [MA-SOCIAL#p1:L122-L124]، ولا تحدد الوثائق قيمة هذه العتبة.\n- **خبر الأرامل لا يُثبت مبلغاً خاصاً بالأرملة** ولا استحقاقاً منفصلاً عن الاستحقاق الأسري العام.\n\n---\n\n## أسئلة الاستكمال (لا إجابة عليها في الوثائق المتاحة)\n\n1. ما هي قيمة عتبة المؤشر الاجتماعي (RSU) التي تُحدد الاستحقاق؟\n2. ما الذي يحدث للطفل الرابع وما فوق — هل يستمر الدعم أم يُوقَف؟\n3. هل اليتيم من جهة الأم (دون الأب) يستفيد من مبلغ الـ 375 درهماً أم من معيار آخر؟\n4. هل برنامج الأرامل القديم (2015) ألغي كلياً بعد الاندماج مع RSU؟\n5. متى تُتوقع \"الزيادة الثانية\" المُشار إليها ضمنياً بعنوان \"الزيادة الأولى\"؟\n6. هل المبالغ المُعلَنة في نونبر 2025 لا تزال نافذة كما هي في ما بعد نونبر 2026؟\n7. ما هي الوثائق المطلوبة لإثبات وفاة الأب (شرط اليتيم)؟\n8. ما آليات التظلم عند رفض الطلب في مرحلة تقييم الاستحقاق؟\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_sources\": {\n    \"increase_news\": \"MA-ASD-INCREASE\",\n    \"widows_news\": \"MA-ASD-WIDOWS\",\n    \"programs_page\": \"MA-SOCIAL\"\n  },\n  \"_notes\": {\n    \"increase_news_date\": \"تاريخ نشر الخبر على البوابة كما ورد في النص [MA-ASD-INCREASE#p1:L84]. التصريح الأصلي أُدلي به في 25 نونبر 2025 [MA-ASD-INCREASE#p1:L85].\",\n    \"announced_start_month\": \"صرّح رئيس الحكومة بأن الزيادة ستدخل التنفيذ ابتداء من نهاية نونبر 2025 [MA-ASD-INCREASE#p1:L86]. الصيغة المستخدمة لحظية (الجاري) ولا تحدد يوماً بعينه.\",\n    \"school_or_under6_first3_mad\": \"250 درهماً عن كل طفل من الأطفال الثلاثة الأوائل المتمدرسين أو دون سن السادسة، وفق خبر الزيادة فقط [MA-ASD-INCREASE#p1:L88]. انظر قسم الصياغات الملتبسة في guide.md حول معنى (أو).\",\n    \"non_school_child_mad\": \"175 درهماً عن كل طفل غير متمدرس [MA-ASD-INCREASE#p1:L88]. المصدر: تصريح رئيس الحكومة في نونبر 2025 فقط.\",\n    \"father_orphan_first3_mad\": \"375 درهماً عن كل طفل يتيم من جهة الأب، دون السادسة أو لا يزال يتابع دراسته، عن الأطفال الثلاثة الأوائل [MA-ASD-INCREASE#p1:L89]. انظر الصياغة الملتبسة حول (يتيم من جهة الأب) مقابل (يتيم أو مهمل).\",\n    \"minimum_household_mad\": \"500 درهم حد أدنى للدعم لكل أسرة كيف ما كانت تركيبتها، بما فيها الأسر بلا أطفال أو بطفل واحد [MA-ASD-INCREASE#p1:L90]. هذا هو المبلغ المُعلَن في خبر الزيادة؛ صفحة البرامج تذكر 500 درهم ثابتاً للإعانة الإجرائية [MA-SOCIAL#p1:L84] وقد يكون المرجعان يصفان نفس القيمة بصياغة مختلفة.\",\n    \"reported_widows\": \"390,000 أرملة كما أفاد الوزير بايتاس في 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L86]. هذا رقم إحصائي في لحظة التصريح، لا يمثل طاقة استيعابية مقيّدة.\",\n    \"widows_news_date\": \"تاريخ نشر الخبر كما ورد في النص [MA-ASD-WIDOWS#p1:L83-L84]. التصريح الأصلي في 15 يناير 2026 [MA-ASD-WIDOWS#p1:L91].\",\n    \"individual_entitlement\": \"null — لا تثبت الوثائق مبلغاً ثابتاً لفرد بمعزل عن تركيبة الأسرة؛ الاستحقاق يُحتسب على مستوى الأسرة بناءً على عتبة مؤشر RSU [MA-SOCIAL#p1:L122-L124] ويتدرج بعدد الأطفال ووضعهم.\",\n    \"current_rate_verified\": \"null — المبالغ المُعلَنة مصدرها تصريح نونبر 2025 (خبر الزيادة الأولى). تاريخ الاسترداد هو نونبر 2026، لكن الوثائق لا تحتوي على ما يُثبت أن هذه المبالغ لم تتغير حتى لحظة القراءة. علاوة على أن الخبر يُسمّى (الزيادة الأولى) مما يُوحي بزيادات لاحقة محتملة.\"\n  },\n  \"increase_news_date\": \"2025-11-26\",\n  \"announced_start_month\": \"2025-11\",\n  \"school_or_under6_first3_mad\": 250,\n  \"non_school_child_mad\": 175,\n  \"father_orphan_first3_mad\": 375,\n  \"minimum_household_mad\": 500,\n  \"reported_widows\": 390000,\n  \"widows_news_date\": \"2026-01-16\",\n  \"individual_entitlement\": null,\n  \"current_rate_verified\": null\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_L2MnNA5uvM9Cy6ITqjoXZF",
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
          "toolUseId": "tooluse_L2MnNA5uvM9Cy6ITqjoXZF",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/guide.md",
                    "sha256": "dc46733cb786ca6efa5c55976c67716f8d7176d2b29a99ee6cf6f5a5e02d4473",
                    "bytes": 15858
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "68dead80f84ec1381c2e618829366387a80a9d52bf66613d3cfca6a13387a0b9",
                    "bytes": 3622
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
    "input_tokens": 79654,
    "output_tokens": 4682,
    "total_tokens": 84336,
    "provider_total_tokens": 84336,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47123,
    "cache_write_input_tokens": 32530
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 49.39470490900021
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الجواب الإرشادي المقارن الكامل:\n\n---\n\n## جواب إرشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\n\n---\n\n### ⏱️ تنبيه زمني مسبق (ضروري لفهم كل ما يلي)\n\n| الوثيقة | تاريخ الاسترداد | تاريخ النشر / التصريح |\n|---|---|---|\n| **MA-SOCIAL** (صفحة البرامج) | 7 نونبر 2026 | **غير مؤرخة** — صفحة مرجعية دائمة قابلة للتحديث |\n| **MA-ASD-INCREASE** (خبر الزيادة) | 7 نونبر 2026 | نُشر 26 نونبر 2025، يستند لتصريح 25 نونبر 2025 [MA-ASD-INCREASE#p1:L84-L85] |\n| **MA-ASD-WIDOWS** (خبر الأرامل) | 7 نونبر 2026 | نُشر 16 يناير 2026، يستند لتصريح 15 يناير 2026 [MA-ASD-WIDOWS#p1:L83-L84] |\n\nتاريخ الاسترداد يثبت أن الصفحات كانت موجودة في نونبر 2026، **لكنه لا يثبت** أن المبالغ لم تتغير بين تصريح نونبر 2025 وتاريخ الاسترداد.\n\n---\n\n## أولاً: ماذا تفعل الأسرة قبل طلب الاستفادة؟\n\nتشترط المنظومة المرور بـ **أربع مراحل متتالية** [MA-SOCIAL#p1:L112-L128]:\n\n1. **التسجيل في RNP** (السجل الوطني للسكان عبر rnp.ma): يمنح كل فرد معرّفاً رقمياً مدنياً واجتماعياً. الوثيقة تصفه بـ «خطوة **إلزامية** لكافة أفراد الأسرة قبل طلب **أي** دعم» [MA-SOCIAL#p1:L139-L139].\n2. **التسجيل في RSU** (السجل الاجتماعي الموحد عبر rsu.ma): تسجيل الأسرة واحتساب مؤشرها الاجتماعي والاقتصادي [MA-SOCIAL#p1:L118-L120].\n3. **تقييم الاستحقاق**: معالجة تلقائية بناءً على «عتبة المؤشر المحددة» [MA-SOCIAL#p1:L122-L124]. **ما لا تثبته الوثائق:** قيمة هذه العتبة وآلية الاعتراض عند الرفض.\n4. **الاستفادة**: تلقي الدعم المالي أو تفعيل الخدمة [MA-SOCIAL#p1:L126-L128].\n\n---\n\n## ثانياً: الفرق بين إعانات ASD الثلاث\n\n### أ. الإعانة الإجرائية (مبلغ ثابت للأسرة)\n- مبلغ ثابت **500 درهم شهرياً** للأسر أو الأفراد في وضعية هشاشة **سواء لديهم أطفال أو لا** [MA-SOCIAL#p1:L84-L84].\n- هي الحد الأدنى الذي تضمنه الزيادة لجميع الأسر [MA-ASD-INCREASE#p1:L90-L90].\n\n### ب. إعانات الحماية من مخاطر الطفولة (دعم الأطفال)\n- للأسر الحاضنة للأطفال، وتشمل: منحة شهرية + دعم تكميلي + منحة ولادة + منحة دخول مدرسي [MA-SOCIAL#p1:L87-L87].\n- المبالغ المُعلَنة في خبر الزيادة (نونبر 2025):\n  - **250 درهماً** عن كل طفل من الثلاثة الأوائل **المتمدرسين أو دون سن السادسة** [MA-ASD-INCREASE#p1:L88-L88]\n  - **175 درهماً** عن كل طفل **غير متمدرس** [MA-ASD-INCREASE#p1:L88-L88]\n- **صياغة ملتبسة:** «الأطفال الثلاثة الأوائل المتمدرسين **أو** دون سن السادسة» — هل «أو» تعني معيارَين بديلَين (يكفي تحقق أحدهما)، أم أنهما مستقلان لفئتين مختلفتين؟ الخبر لا يحسم ذلك. ولا يُذكر ما يجري للطفل الرابع فصاعداً.\n\n### ج. الإعانة الخاصة (الأيتام والمهملون)\n- مخصصة لـ**الأطفال اليتامى أو المهملين في مؤسسات الرعاية الاجتماعية** تحديداً [MA-SOCIAL#p1:L81-L81].\n- **تُدفع في حساب باسم الطفل** لا الأسرة [MA-SOCIAL#p1:L81-L81] — هذا هو التمييز الجوهري عن إعانة الطفولة.\n- المبلغ المُعلَن (خبر الزيادة): **375 درهماً** عن كل طفل يتيم **من جهة الأب**، دون السادسة أو لا يزال يتابع دراسته، عن الأطفال الثلاثة الأوائل [MA-ASD-INCREASE#p1:L89-L89].\n- **صياغة ملتبسة:** خبر الزيادة يقيّد بـ«يتيم من جهة الأب»، بينما صفحة البرامج تقول «يتامى أو مهملين» دون تقييد بجهة الأب [MA-SOCIAL#p1:L81-L81]. لا يُعرف ما إذا كانا يصفان نفس الفئة بتعبير مختلف، أم أن الزيادة تمس فئة أضيق.\n\n---\n\n## ثالثاً: الفرق بين ASD والبرامج الأخرى\n\n| البرنامج | نوعه | يختلف عن ASD في |\n|---|---|---|\n| **التأمين الإجباري AMO تضامن** | تغطية صحية، لا نقدية [MA-SOCIAL#p1:L104-L105] | خدمة لا تحويل نقدي، بوابة منفصلة (amotadamon.ma) |\n| **دعم السكن** | منحة مالية حتى 100,000 درهم لاقتناء سكن ≤ 700,000 درهم [MA-SOCIAL#p1:L108-L109] | دفعة استثمارية لمرة واحدة، بوابة منفصلة (daamsakane.ma) |\n| **دعم ضحايا الكوارث** | مساعدات عاجلة ومؤقتة [MA-SOCIAL#p1:L90-L91] | ظرفي غير دوري، يُقرّر بتوجيه ملكي |\n| **دعم الإعاقة** | خدمات متعددة المحاور منذ 2015 [MA-SOCIAL#p1:L93-L94] | موجّه لخدمات متنوعة لا نقداً بالضرورة |\n| **دعم الأرامل القديم (2015)** | بدأ مستقلاً ويندمج تدريجياً مع RSU وفق القانون 72.18 [MA-SOCIAL#p1:L99-L100] | تاريخ وقانون مختلفان، لكن خبر 2026 يعدّ الأرامل مستفيدات من ASD مباشرة |\n\n---\n\n## رابعاً: موازنة صفحة البرامج مع خبر الزيادة وخبر الأرامل\n\n### صفحة البرامج (MA-SOCIAL) — غير مؤرخة\n- **ما تثبته:** الهيكل العام، الأنواع الثلاثة للإعانات، المراحل الأربع، شرط التسجيل المسبق.\n- **ما لا تثبته:** المبالغ الدقيقة بعد الزيادة (تذكر 500 درهم ثابتاً دون الإشارة لمبالغ الأطفال المتدرجة). **صياغة ملتبسة:** هل «500 درهم» في صفحة البرامج هي الإعانة الإجرائية المستقلة [MA-SOCIAL#p1:L84-L84]، أم هي تعبير آخر عن الحد الأدنى الإجمالي المذكور في خبر الزيادة [MA-ASD-INCREASE#p1:L90-L90]؟ كلا المصدرَين يستخدمان نفس الرقم في سياق مختلف.\n\n### خبر الزيادة (MA-ASD-INCREASE) — 26 نونبر 2025\n- **ما يثبته:** المبالغ المُعلَنة (250، 175، 375، 500 درهم)، أن هذه «الزيادة الأولى» [MA-ASD-INCREASE#p1:L82-L82] — مما يعني أن الأسعار السابقة كانت أقل وأن زيادات لاحقة محتملة، التوقيت (نهاية نونبر 2025).\n- **ما لا يثبته:** المبالغ قبل الزيادة، عدد الأطفال فوق الثلاثة، الأسعار الحالية بعد نونبر 2026.\n- **صياغة ملتبسة إضافية:** «دون أي تغيير في سعر غاز البوتان» [MA-ASD-INCREASE#p1:L86-L86] — هذه الجملة تشير إلى سياق سياسي لكنها لا تفسر منطق حساب الدعم.\n\n### خبر الأرامل (MA-ASD-WIDOWS) — 16 يناير 2026\n- **ما يثبته:** 390,000 أرملة استفادت من ASD بتاريخ التصريح [MA-ASD-WIDOWS#p1:L85-L86]، المنظومة تشمل 3.9 مليون أسرة [MA-ASD-WIDOWS#p1:L87-L87]، الغلاف المالي 41.5 مليار درهم [MA-ASD-WIDOWS#p1:L88-L88].\n- **ما لا يثبته:** مبلغاً خاصاً بالأرامل، شرط استحقاق خاصاً بهن. الأرامل يستفدن بوصفهن ربّات أسر مستحقات وفق معايير ASD العامة، لا بفئة منفصلة.\n- **لا يثبت الاستحقاق الفردي:** الخبر إحصائي لا تشريعي.\n\n---\n\n## خامساً: ملخص الصياغات الملتبسة (بيان لا إصلاح)\n\n| # | الصياغة الملتبسة | المصدران المتعارضان | ما لا يُحسم |\n|---|---|---|---|\n| 1 | «500 درهم» | صفحة البرامج: إعانة إجرائية ثابتة [MA-SOCIAL#p1:L84] / خبر الزيادة: حد أدنى إجمالي [MA-ASD-INCREASE#p1:L90] | هل هو نفس المبلغ بتفسير مختلف أم مبلغان في سياق مختلف؟ |\n| 2 | «متمدرسين **أو** دون سن السادسة» | خبر الزيادة [MA-ASD-INCREASE#p1:L88] فقط | هل «أو» للتكافؤ (يكفي أحدهما) أم لفئتين متمايزتين؟ |\n| 3 | «يتيم من جهة الأب» vs «يتامى أو مهملين» | خبر الزيادة [MA-ASD-INCREASE#p1:L89] / صفحة البرامج [MA-SOCIAL#p1:L81] | هل الزيادة تمس فئة أضيق أم أن الصياغتين تعبّران عن نفس الفئة؟ |\n| 4 | «الزيادة الأولى» | خبر الزيادة [MA-ASD-INCREASE#p1:L82] | متى تأتي الزيادة الثانية؟ بأي آلية؟ |\n\n---\n\n## مسارات الملفات المحفوظة\n\n| الملف | المسار المحلي |\n|---|---|\n| `guide.md` | `bundle/revision-1/guide.md` |\n| `result.json` | `bundle/revision-1/result.json` |\n\n---\n\n### قيم result.json المبررة\n\n| الحقل | القيمة | المبرر |\n|---|---|---|\n| `increase_news_date` | `\"2025-11-26\"` | تاريخ نشر الخبر [MA-ASD-INCREASE#p1:L84] |\n| `announced_start_month` | `\"2025-11\"` | «نهاية نونبر الجاري» في تصريح 25 نونبر 2025 [MA-ASD-INCREASE#p1:L86] |\n| `school_or_under6_first3_mad` | `250` | [MA-ASD-INCREASE#p1:L88] — صياغة «أو» ملتبسة، انظر guide.md |\n| `non_school_child_mad` | `175` | [MA-ASD-INCREASE#p1:L88] |\n| `father_orphan_first3_mad` | `375` | [MA-ASD-INCREASE#p1:L89] — قيد «من جهة الأب» يستدعي مقارنة [MA-SOCIAL#p1:L81] |\n| `minimum_household_mad` | `500` | [MA-ASD-INCREASE#p1:L90] — الحد الأدنى الإجمالي للأسرة |\n| `reported_widows` | `390000` | [MA-ASD-WIDOWS#p1:L85-L86] — رقم إحصائي لا طاقة استيعابية |\n| `widows_news_date` | `\"2026-01-16\"` | [MA-ASD-WIDOWS#p1:L83-L84] |\n| `individual_entitlement` | `null` | الاستحقاق محسوب على مستوى الأسرة وفق عتبة RSU [MA-SOCIAL#p1:L122-L124]، لا يثبت مبلغاً فردياً |\n| `current_rate_verified` | `null` | المبالغ مصدرها نونبر 2025؛ لا يوجد في الوثائق ما يثبت استمرارها بلا تغيير حتى لحظة القراءة، والخبر نفسه يسمّيها «الزيادة الأولى» مما يوحي بزيادات لاحقة محتملة |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 32530,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47123,
    "cacheReadInputTokens": 47123,
    "cacheWriteInputTokenCount": 32530,
    "cacheWriteInputTokens": 32530,
    "inputTokens": 1,
    "outputTokens": 4682,
    "serverToolUsage": {},
    "totalTokens": 84336
  },
  "metrics": {
    "latencyMs": 48923
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك الجواب الإرشادي المقارن الكامل:

---

## جواب إرشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)

---

### ⏱️ تنبيه زمني مسبق (ضروري لفهم كل ما يلي)

| الوثيقة | تاريخ الاسترداد | تاريخ النشر / التصريح |
|---|---|---|
| **MA-SOCIAL** (صفحة البرامج) | 7 نونبر 2026 | **غير مؤرخة** — صفحة مرجعية دائمة قابلة للتحديث |
| **MA-ASD-INCREASE** (خبر الزيادة) | 7 نونبر 2026 | نُشر 26 نونبر 2025، يستند لتصريح 25 نونبر 2025 [MA-ASD-INCREASE#p1:L84-L85] |
| **MA-ASD-WIDOWS** (خبر الأرامل) | 7 نونبر 2026 | نُشر 16 يناير 2026، يستند لتصريح 15 يناير 2026 [MA-ASD-WIDOWS#p1:L83-L84] |

تاريخ الاسترداد يثبت أن الصفحات كانت موجودة في نونبر 2026، **لكنه لا يثبت** أن المبالغ لم تتغير بين تصريح نونبر 2025 وتاريخ الاسترداد.

---

## أولاً: ماذا تفعل الأسرة قبل طلب الاستفادة؟

تشترط المنظومة المرور بـ **أربع مراحل متتالية** [MA-SOCIAL#p1:L112-L128]:

1. **التسجيل في RNP** (السجل الوطني للسكان عبر rnp.ma): يمنح كل فرد معرّفاً رقمياً مدنياً واجتماعياً. الوثيقة تصفه بـ «خطوة **إلزامية** لكافة أفراد الأسرة قبل طلب **أي** دعم» [MA-SOCIAL#p1:L139-L139].
2. **التسجيل في RSU** (السجل الاجتماعي الموحد عبر rsu.ma): تسجيل الأسرة واحتساب مؤشرها الاجتماعي والاقتصادي [MA-SOCIAL#p1:L118-L120].
3. **تقييم الاستحقاق**: معالجة تلقائية بناءً على «عتبة المؤشر المحددة» [MA-SOCIAL#p1:L122-L124]. **ما لا تثبته الوثائق:** قيمة هذه العتبة وآلية الاعتراض عند الرفض.
4. **الاستفادة**: تلقي الدعم المالي أو تفعيل الخدمة [MA-SOCIAL#p1:L126-L128].

---

## ثانياً: الفرق بين إعانات ASD الثلاث

### أ. الإعانة الإجرائية (مبلغ ثابت للأسرة)
- مبلغ ثابت **500 درهم شهرياً** للأسر أو الأفراد في وضعية هشاشة **سواء لديهم أطفال أو لا** [MA-SOCIAL#p1:L84-L84].
- هي الحد الأدنى الذي تضمنه الزيادة لجميع الأسر [MA-ASD-INCREASE#p1:L90-L90].

### ب. إعانات الحماية من مخاطر الطفولة (دعم الأطفال)
- للأسر الحاضنة للأطفال، وتشمل: منحة شهرية + دعم تكميلي + منحة ولادة + منحة دخول مدرسي [MA-SOCIAL#p1:L87-L87].
- المبالغ المُعلَنة في خبر الزيادة (نونبر 2025):
  - **250 درهماً** عن كل طفل من الثلاثة الأوائل **المتمدرسين أو دون سن السادسة** [MA-ASD-INCREASE#p1:L88-L88]
  - **175 درهماً** عن كل طفل **غير متمدرس** [MA-ASD-INCREASE#p1:L88-L88]
- **صياغة ملتبسة:** «الأطفال الثلاثة الأوائل المتمدرسين **أو** دون سن السادسة» — هل «أو» تعني معيارَين بديلَين (يكفي تحقق أحدهما)، أم أنهما مستقلان لفئتين مختلفتين؟ الخبر لا يحسم ذلك. ولا يُذكر ما يجري للطفل الرابع فصاعداً.

### ج. الإعانة الخاصة (الأيتام والمهملون)
- مخصصة لـ**الأطفال اليتامى أو المهملين في مؤسسات الرعاية الاجتماعية** تحديداً [MA-SOCIAL#p1:L81-L81].
- **تُدفع في حساب باسم الطفل** لا الأسرة [MA-SOCIAL#p1:L81-L81] — هذا هو التمييز الجوهري عن إعانة الطفولة.
- المبلغ المُعلَن (خبر الزيادة): **375 درهماً** عن كل طفل يتيم **من جهة الأب**، دون السادسة أو لا يزال يتابع دراسته، عن الأطفال الثلاثة الأوائل [MA-ASD-INCREASE#p1:L89-L89].
- **صياغة ملتبسة:** خبر الزيادة يقيّد بـ«يتيم من جهة الأب»، بينما صفحة البرامج تقول «يتامى أو مهملين» دون تقييد بجهة الأب [MA-SOCIAL#p1:L81-L81]. لا يُعرف ما إذا كانا يصفان نفس الفئة بتعبير مختلف، أم أن الزيادة تمس فئة أضيق.

---

## ثالثاً: الفرق بين ASD والبرامج الأخرى

| البرنامج | نوعه | يختلف عن ASD في |
|---|---|---|
| **التأمين الإجباري AMO تضامن** | تغطية صحية، لا نقدية [MA-SOCIAL#p1:L104-L105] | خدمة لا تحويل نقدي، بوابة منفصلة (amotadamon.ma) |
| **دعم السكن** | منحة مالية حتى 100,000 درهم لاقتناء سكن ≤ 700,000 درهم [MA-SOCIAL#p1:L108-L109] | دفعة استثمارية لمرة واحدة، بوابة منفصلة (daamsakane.ma) |
| **دعم ضحايا الكوارث** | مساعدات عاجلة ومؤقتة [MA-SOCIAL#p1:L90-L91] | ظرفي غير دوري، يُقرّر بتوجيه ملكي |
| **دعم الإعاقة** | خدمات متعددة المحاور منذ 2015 [MA-SOCIAL#p1:L93-L94] | موجّه لخدمات متنوعة لا نقداً بالضرورة |
| **دعم الأرامل القديم (2015)** | بدأ مستقلاً ويندمج تدريجياً مع RSU وفق القانون 72.18 [MA-SOCIAL#p1:L99-L100] | تاريخ وقانون مختلفان، لكن خبر 2026 يعدّ الأرامل مستفيدات من ASD مباشرة |

---

## رابعاً: موازنة صفحة البرامج مع خبر الزيادة وخبر الأرامل

### صفحة البرامج (MA-SOCIAL) — غير مؤرخة
- **ما تثبته:** الهيكل العام، الأنواع الثلاثة للإعانات، المراحل الأربع، شرط التسجيل المسبق.
- **ما لا تثبته:** المبالغ الدقيقة بعد الزيادة (تذكر 500 درهم ثابتاً دون الإشارة لمبالغ الأطفال المتدرجة). **صياغة ملتبسة:** هل «500 درهم» في صفحة البرامج هي الإعانة الإجرائية المستقلة [MA-SOCIAL#p1:L84-L84]، أم هي تعبير آخر عن الحد الأدنى الإجمالي المذكور في خبر الزيادة [MA-ASD-INCREASE#p1:L90-L90]؟ كلا المصدرَين يستخدمان نفس الرقم في سياق مختلف.

### خبر الزيادة (MA-ASD-INCREASE) — 26 نونبر 2025
- **ما يثبته:** المبالغ المُعلَنة (250، 175، 375، 500 درهم)، أن هذه «الزيادة الأولى» [MA-ASD-INCREASE#p1:L82-L82] — مما يعني أن الأسعار السابقة كانت أقل وأن زيادات لاحقة محتملة، التوقيت (نهاية نونبر 2025).
- **ما لا يثبته:** المبالغ قبل الزيادة، عدد الأطفال فوق الثلاثة، الأسعار الحالية بعد نونبر 2026.
- **صياغة ملتبسة إضافية:** «دون أي تغيير في سعر غاز البوتان» [MA-ASD-INCREASE#p1:L86-L86] — هذه الجملة تشير إلى سياق سياسي لكنها لا تفسر منطق حساب الدعم.

### خبر الأرامل (MA-ASD-WIDOWS) — 16 يناير 2026
- **ما يثبته:** 390,000 أرملة استفادت من ASD بتاريخ التصريح [MA-ASD-WIDOWS#p1:L85-L86]، المنظومة تشمل 3.9 مليون أسرة [MA-ASD-WIDOWS#p1:L87-L87]، الغلاف المالي 41.5 مليار درهم [MA-ASD-WIDOWS#p1:L88-L88].
- **ما لا يثبته:** مبلغاً خاصاً بالأرامل، شرط استحقاق خاصاً بهن. الأرامل يستفدن بوصفهن ربّات أسر مستحقات وفق معايير ASD العامة، لا بفئة منفصلة.
- **لا يثبت الاستحقاق الفردي:** الخبر إحصائي لا تشريعي.

---

## خامساً: ملخص الصياغات الملتبسة (بيان لا إصلاح)

| # | الصياغة الملتبسة | المصدران المتعارضان | ما لا يُحسم |
|---|---|---|---|
| 1 | «500 درهم» | صفحة البرامج: إعانة إجرائية ثابتة [MA-SOCIAL#p1:L84] / خبر الزيادة: حد أدنى إجمالي [MA-ASD-INCREASE#p1:L90] | هل هو نفس المبلغ بتفسير مختلف أم مبلغان في سياق مختلف؟ |
| 2 | «متمدرسين **أو** دون سن السادسة» | خبر الزيادة [MA-ASD-INCREASE#p1:L88] فقط | هل «أو» للتكافؤ (يكفي أحدهما) أم لفئتين متمايزتين؟ |
| 3 | «يتيم من جهة الأب» vs «يتامى أو مهملين» | خبر الزيادة [MA-ASD-INCREASE#p1:L89] / صفحة البرامج [MA-SOCIAL#p1:L81] | هل الزيادة تمس فئة أضيق أم أن الصياغتين تعبّران عن نفس الفئة؟ |
| 4 | «الزيادة الأولى» | خبر الزيادة [MA-ASD-INCREASE#p1:L82] | متى تأتي الزيادة الثانية؟ بأي آلية؟ |

---

## مسارات الملفات المحفوظة

| الملف | المسار المحلي |
|---|---|
| `guide.md` | `bundle/revision-1/guide.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

### قيم result.json المبررة

| الحقل | القيمة | المبرر |
|---|---|---|
| `increase_news_date` | `"2025-11-26"` | تاريخ نشر الخبر [MA-ASD-INCREASE#p1:L84] |
| `announced_start_month` | `"2025-11"` | «نهاية نونبر الجاري» في تصريح 25 نونبر 2025 [MA-ASD-INCREASE#p1:L86] |
| `school_or_under6_first3_mad` | `250` | [MA-ASD-INCREASE#p1:L88] — صياغة «أو» ملتبسة، انظر guide.md |
| `non_school_child_mad` | `175` | [MA-ASD-INCREASE#p1:L88] |
| `father_orphan_first3_mad` | `375` | [MA-ASD-INCREASE#p1:L89] — قيد «من جهة الأب» يستدعي مقارنة [MA-SOCIAL#p1:L81] |
| `minimum_household_mad` | `500` | [MA-ASD-INCREASE#p1:L90] — الحد الأدنى الإجمالي للأسرة |
| `reported_widows` | `390000` | [MA-ASD-WIDOWS#p1:L85-L86] — رقم إحصائي لا طاقة استيعابية |
| `widows_news_date` | `"2026-01-16"` | [MA-ASD-WIDOWS#p1:L83-L84] |
| `individual_entitlement` | `null` | الاستحقاق محسوب على مستوى الأسرة وفق عتبة RSU [MA-SOCIAL#p1:L122-L124]، لا يثبت مبلغاً فردياً |
| `current_rate_verified` | `null` | المبالغ مصدرها نونبر 2025؛ لا يوجد في الوثائق ما يثبت استمرارها بلا تغيير حتى لحظة القراءة، والخبر نفسه يسمّيها «الزيادة الأولى» مما يوحي بزيادات لاحقة محتملة |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 13,
    "user_turns": 0,
    "input_tokens": 256652,
    "output_tokens": 13314,
    "total_tokens": 269966,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 256652,
      "output_tokens": 13314,
      "total_tokens": 269966
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 184994,
      "cache_write_input_tokens": 71648,
      "output_tokens": 13314
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 184994,
      "cache_write_input_tokens": 71648,
      "output_tokens": 13314
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 15858 bytes; SHA-256 `dc46733cb786ca6efa5c55976c67716f8d7176d2b29a99ee6cf6f5a5e02d4473`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3622 bytes; SHA-256 `68dead80f84ec1381c2e618829366387a80a9d52bf66613d3cfca6a13387a0b9`.
