# Exact Bedrock Converse walkthrough — GOV-TA-AE-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-013-ar",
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
    "conditions_sha256": "83a0710ef0b4e6b9bfa6ce4362d48b29fb33533e8ef43e7782eae841dac88a91",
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
        "text": "اكتب إرشاداً لتقديم توضيح ضريبي خاص في الإمارات يركز أولاً على مجموعة ضريبة القيمة المضافة. وضّح من يتقدم وبأي حساب، المسائل المقبولة وأسباب الرفض وحدود الاعتماد على الرد، وكيف تختلف الرسوم والرد عند تعدد الضرائب أو سحب الطلب. لا توجد بيانات مجموعة أو معاملة حقيقية. احفظ guide.md وresult.json بمفاتيح scope (vat_group أو top_up_tax),single_tax_fee_aed,multi_tax_fee_aed,partial_refund_aed,draft_deadline_workdays,information_reply_workdays,response_workdays,withdrawal_refund_window_workdays,upload_limit_mb (أعداد)، request_language_controls_answer (منطقية)، unknown_inputs كائن بمفاتيح applicant_identity,tax_group_membership,designated_entity,facts_and_documents,later_scope_announcement وقيم null بلا دليل. اربط كل مدة وشرط بسببه، ولا تستنتج نفاذ إعلان لاحق من تاريخ حفظ الدليل. أكمل مراجعة أولى كاملة؛ وإذا طلب تعديل فاحتفظ بالقواعد والمجهولات التي لم تتغير في المراجعة الجديدة. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 8677,
    "output_tokens": 28,
    "total_tokens": 8705,
    "provider_total_tokens": 8705,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8674
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3721376800003782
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
            "toolUseId": "tooluse_Dod1RAngMfEufOwUZ4BUu4",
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
        "inputTokens": 8674,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8674,
    "cacheWriteInputTokens": 8674,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8705
  },
  "metrics": {
    "latencyMs": 919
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
          "toolUseId": "tooluse_Dod1RAngMfEufOwUZ4BUu4",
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
          "toolUseId": "tooluse_Dod1RAngMfEufOwUZ4BUu4",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-PRIVATE-CLARIFICATIONS",
                    "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                    "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                    "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 27,
                    "page_line_counts": [
                      3,
                      26,
                      8,
                      23,
                      15,
                      24,
                      23,
                      27,
                      7,
                      24,
                      28,
                      27,
                      29,
                      25,
                      26,
                      28,
                      8,
                      25,
                      25,
                      17,
                      25,
                      17,
                      27,
                      25,
                      13,
                      25,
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
    "input_tokens": 8986,
    "output_tokens": 90,
    "total_tokens": 9076,
    "provider_total_tokens": 9076,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8674,
    "cache_write_input_tokens": 311
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.645320185998571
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 1,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_Z7HAW1dMN9DdiGIyWO3nBf",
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
        "inputTokens": 311,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8674,
    "cacheReadInputTokens": 8674,
    "cacheWriteInputTokenCount": 311,
    "cacheWriteInputTokens": 311,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 9076
  },
  "metrics": {
    "latencyMs": 1171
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_Z7HAW1dMN9DdiGIyWO3nBf",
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
          "toolUseId": "tooluse_Z7HAW1dMN9DdiGIyWO3nBf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 1,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "التوضيحات الخاصة"
                  },
                  {
                    "line": 2,
                    "text": "إجراءات ضريبية | TPGPC1"
                  },
                  {
                    "line": 3,
                    "text": "يوليو 2026"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 9565,
    "output_tokens": 90,
    "total_tokens": 9655,
    "provider_total_tokens": 9655,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8985,
    "cache_write_input_tokens": 579
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5427444209999521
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 2,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_9xZieGhVIMC3E4zIvOPfSv",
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
        "inputTokens": 579,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8985,
    "cacheReadInputTokens": 8985,
    "cacheWriteInputTokenCount": 579,
    "cacheWriteInputTokens": 579,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 9655
  },
  "metrics": {
    "latencyMs": 1048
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 2,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_9xZieGhVIMC3E4zIvOPfSv",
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
          "toolUseId": "tooluse_9xZieGhVIMC3E4zIvOPfSv",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 2,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحتويات"
                  },
                  {
                    "line": 2,
                    "text": ".1قائمة المصطلحات 3 ......................................................................................................................"
                  },
                  {
                    "line": 3,
                    "text": "5 .................................................................................................................................    .2المقدّمة"
                  },
                  {
                    "line": 4,
                    "text": "2.1الهدف من هذا الدليل 5 ..............................................................................................................."
                  },
                  {
                    "line": 5,
                    "text": "2.2المراجع التشريعية 6 ................................................................................................................."
                  },
                  {
                    "line": 6,
                    "text": "6 ....................................................................................................................          2.3حالة الدليل"
                  },
                  {
                    "line": 7,
                    "text": ".3طبيعة التوضيحات 7 ......................................................................................................................"
                  },
                  {
                    "line": 8,
                    "text": "9 ..........................................................................................................................     .4معايير األهلية"
                  },
                  {
                    "line": 9,
                    "text": "4.1األشخاص المؤهلون 9 ................................................................................................................"
                  },
                  {
                    "line": 10,
                    "text": "11 ...............................................................................................................        4.2المسائل المؤهلة"
                  },
                  {
                    "line": 11,
                    "text": "4.3أسباب الرفض– طلبات التوضيح التي يتعين رفضها 11 ..........................................................................."
                  },
                  {
                    "line": 12,
                    "text": "ُمقدّم الطلب غير مؤهل لتقديم طلب التوضيح 11 .............................................................................             4.3.1"
                  },
                  {
                    "line": 13,
                    "text": "الحاالت التي تكون خارج نطاق عملية التوضيح 12 ......................................... ................................               4.3.2"
                  },
                  {
                    "line": 14,
                    "text": "عدم قيام ُمقدّم الطلب بالرد على طلب المعلومات اإلضافية 13 ..............................................................              4.3.3"
                  },
                  {
                    "line": 15,
                    "text": "4.4أسباب الرفض – طلبات التوضيح التي قد يتم رفضها 13 .........................................................................."
                  },
                  {
                    "line": 16,
                    "text": "طلبات التوضيح غير المكتملة أو غير الصحيحة 13 ........................................................................                 4.4.1"
                  },
                  {
                    "line": 17,
                    "text": "الحاالت التي ال تمثل مسألة ضريبية يحيط بها الشك 14 ....................................................................               4.4.2"
                  },
                  {
                    "line": 18,
                    "text": "حاالت التدقيق الضريبي والتقييم الضريبي 15 ...............................................................................             4.4.3"
                  },
                  {
                    "line": 19,
                    "text": "حاالت أخرى 15 ..............................................................................................................          4.4.4"
                  },
                  {
                    "line": 20,
                    "text": ".5عملية طلب التوضيح 17 ..................................................................................................................."
                  },
                  {
                    "line": 21,
                    "text": "5.1تقديم طلب توضيح 17 .............................................................................................................."
                  },
                  {
                    "line": 22,
                    "text": "استكمال نموذج طلب التوضيح 17 ...........................................................................................              5.1.1"
                  },
                  {
                    "line": 23,
                    "text": "رسوم طلب التوضيح 18 ......................................................................................................            5.1.2"
                  },
                  {
                    "line": 24,
                    "text": "تقديم طلب التوضيح 18 .......................................................................................................          5.1.3"
                  },
                  {
                    "line": 25,
                    "text": "سحب طلب التوضيح 18 ......................................................................................................             5.1.4"
                  },
                  {
                    "line": 26,
                    "text": "1                                                                                     التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 10985,
    "output_tokens": 90,
    "total_tokens": 11075,
    "provider_total_tokens": 11075,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9564,
    "cache_write_input_tokens": 1420
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5045900690001872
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_uFUhAPCYJQGhNH0mxY0VWV",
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
        "inputTokens": 1420,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9564,
    "cacheReadInputTokens": 9564,
    "cacheWriteInputTokenCount": 1420,
    "cacheWriteInputTokens": 1420,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 11075
  },
  "metrics": {
    "latencyMs": 1111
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_uFUhAPCYJQGhNH0mxY0VWV",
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
          "toolUseId": "tooluse_uFUhAPCYJQGhNH0mxY0VWV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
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
                    "text": "5.2التحقق من األهلية 18 .............................................................................................................."
                  },
                  {
                    "line": 2,
                    "text": "5.3إصدار التوضيحات 19 ..............................................................................................................."
                  },
                  {
                    "line": 3,
                    "text": ".6أمور أخرى متعلقة بالتوضيحات 20 ......................................................................................................"
                  },
                  {
                    "line": 4,
                    "text": "6.1ر ّد رسوم التوضيح 20 ..............................................................................................................."
                  },
                  {
                    "line": 5,
                    "text": "6.2عدم الموافقة على التوضيح الصادر 21 ............................................................................................."
                  },
                  {
                    "line": 6,
                    "text": "22 .......................................................................................................................    .7أخطاء شائعة"
                  },
                  {
                    "line": 7,
                    "text": ".8التحديثات والتعديالت 25 .................................................................................................................."
                  },
                  {
                    "line": 8,
                    "text": "2                                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 11762,
    "output_tokens": 90,
    "total_tokens": 11852,
    "provider_total_tokens": 11852,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10984,
    "cache_write_input_tokens": 777
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.639280642999438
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_tnbXjqzPbI9pQg5UdFLozw",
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
        "inputTokens": 777,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10984,
    "cacheReadInputTokens": 10984,
    "cacheWriteInputTokenCount": 777,
    "cacheWriteInputTokens": 777,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 11852
  },
  "metrics": {
    "latencyMs": 1166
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_tnbXjqzPbI9pQg5UdFLozw",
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
          "toolUseId": "tooluse_tnbXjqzPbI9pQg5UdFLozw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 4,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".1قائمة المصطلحات"
                  },
                  {
                    "line": 2,
                    "text": "التدقيق الضريبي :إجراء تقوم به الهيئة لفحص السجالت التجارية أو أي معلومات أو بيانات أو سلع متعلقة بشخص للتحقق من"
                  },
                  {
                    "line": 3,
                    "text": "الوفاء بالتزاماته بموجب القانون الضريبي."
                  },
                  {
                    "line": 4,
                    "text": "التوضيح :مستند رسمي يصدر عن الهيئة ردا ً على طلب من شخص محدد بشأن المعاملة الضريبية لمعامالت محددة."
                  },
                  {
                    "line": 5,
                    "text": "الشخص :الشخص الطبيعي أو االعتباري."
                  },
                  {
                    "line": 6,
                    "text": "الضريبة :كل ضريبة ت ُفرض بموجب القانون الضريبي تناط إدارتها وتحصيلها وتنفيذها بالهيئة ،أي ضريبة الشركات والضريبة"
                  },
                  {
                    "line": 7,
                    "text": "االنتقائية وضريبة القيمة المضافة."
                  },
                  {
                    "line": 8,
                    "text": "الضريبة االنتقائية :ضريبة ت ُفرض بموجب المرسوم بقانون اتحادي رقم ( )7لسنة  2017في شأن الضريبة االنتقائية وتعديالته."
                  },
                  {
                    "line": 9,
                    "text": "الضريبة التكميلية :الضريبة التي ت ُفرض بموجب قرار مجلس الوزراء رقم ( )142لسنة .2024"
                  },
                  {
                    "line": 10,
                    "text": "القانون الضريبي :أي قانون اتحادي ت ُفرض بموجبه الضريبة."
                  },
                  {
                    "line": 11,
                    "text": "الكيان المبلغ المعين المحلي :يعني أيا ً مما يلي:"
                  },
                  {
                    "line": 12,
                    "text": "(أ) كيان عضو يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء مجموعة رئيسية محلية أو"
                  },
                  {
                    "line": 13,
                    "text": "مجموعة فرعية محلية مملوكة بنسبة أقلية أو كيان هجين عكسي."
                  },
                  {
                    "line": 14,
                    "text": "(ب) مشروع مشترك أو مشروع مشترك تابع يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء"
                  },
                  {
                    "line": 15,
                    "text": "مجموعة مشاريع مشتركة محلية."
                  },
                  {
                    "line": 16,
                    "text": "عرفة بموجب قانون ضريبة الشركات أو قانون ضريبة القيمة المضافة،"
                  },
                  {
                    "line": 17,
                    "text": "المجموعة الضريبية :المجموعة الضريبية كما هي ُم ّ"
                  },
                  {
                    "line": 18,
                    "text": "حسب ما يقضي السياق."
                  },
                  {
                    "line": 19,
                    "text": "المسجل :الخاضع للضريبة الذي تم إصدار رقم تسجيل ضريبي له."
                  },
                  {
                    "line": 20,
                    "text": "الممثل القانوني :الولي أو الوصي أو القيم بالنسبة لفاقدي األهلية وناقصيها أو أمين التفليسة المعين من قبل المحكمة بالنسبة"
                  },
                  {
                    "line": 21,
                    "text": "للشركة التي تكون في حالة إفالس ،أو أي شخص ت ّم تعيينه قانونا ً لتمثيل شخص آخر."
                  },
                  {
                    "line": 22,
                    "text": "الهيئة :الهيئة االتحادية للضرائب."
                  },
                  {
                    "line": 23,
                    "text": "3                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 13467,
    "output_tokens": 90,
    "total_tokens": 13557,
    "provider_total_tokens": 13557,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11761,
    "cache_write_input_tokens": 1705
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4717468740000186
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_6dHfwefk5KnJEn4lVaJxDB",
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
        "inputTokens": 1705,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11761,
    "cacheReadInputTokens": 11761,
    "cacheWriteInputTokenCount": 1705,
    "cacheWriteInputTokens": 1705,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 13557
  },
  "metrics": {
    "latencyMs": 1071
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_6dHfwefk5KnJEn4lVaJxDB",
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
          "toolUseId": "tooluse_6dHfwefk5KnJEn4lVaJxDB",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 5,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الوكيل الضريبي :أي شخص مسجل لدى الهيئة يوكل عن شخص آخر لغايات تمثيله لدى الهيئة ومساعدته في القيام بالتزاماته"
                  },
                  {
                    "line": 2,
                    "text": "وممارسة حقوقه الضريبية المرتبطة."
                  },
                  {
                    "line": 3,
                    "text": "إمارات تاكس :النظام الضريبي األساسي للهيئة."
                  },
                  {
                    "line": 4,
                    "text": "دافع الضريبة :أي شخص ملزم بدفع الضريبة في الدولة بموجب القانون الضريبي سواء كان خاضعا ً للضريبة أو مستهلكا ً"
                  },
                  {
                    "line": 5,
                    "text": "نهائياً."
                  },
                  {
                    "line": 6,
                    "text": "خاص تقوم الهيئة بإصداره لكل شخص يتم تسجيله لغايات الضريبة."
                  },
                  {
                    "line": 7,
                    "text": "ّ   رقم التسجيل الضريبي :رقم"
                  },
                  {
                    "line": 8,
                    "text": "ضريبة الشركات :الضريبة التي ت ُفرض بموجب المرسوم بقانون اتحادي رقم ( )47لسنة  2022في شأن الضريبة على"
                  },
                  {
                    "line": 9,
                    "text": "الشركات واألعمال وتعديالته ،على األشخاص االعتباريين ودخل األعمال."
                  },
                  {
                    "line": 10,
                    "text": "ضريبة القيمة المضافة :ضريبة ت ُفرض بموجب المرسوم بقانون اتحادي رقم ( )8لسنة  2017في شأن ضريبة القيمة المضافة"
                  },
                  {
                    "line": 11,
                    "text": "وتعديالته."
                  },
                  {
                    "line": 12,
                    "text": "خاص."
                  },
                  {
                    "line": 13,
                    "text": "ّ   ُمقدّم الطلب :الشخص الذي يُقدّم طلب للحصول على توضيح"
                  },
                  {
                    "line": 14,
                    "text": "يوم عمل :أي يوم من أيام األسبوع ،باستثناء أيام عطلة نهاية األسبوع والعطالت الرسمية للحكومة االتحادية."
                  },
                  {
                    "line": 15,
                    "text": "4                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 14698,
    "output_tokens": 90,
    "total_tokens": 14788,
    "provider_total_tokens": 14788,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13466,
    "cache_write_input_tokens": 1231
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5502721580014622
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_qJnAJFhBDfLZyqaikMhffx",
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
        "inputTokens": 1231,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13466,
    "cacheReadInputTokens": 13466,
    "cacheWriteInputTokenCount": 1231,
    "cacheWriteInputTokens": 1231,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 14788
  },
  "metrics": {
    "latencyMs": 1098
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_qJnAJFhBDfLZyqaikMhffx",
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
          "toolUseId": "tooluse_qJnAJFhBDfLZyqaikMhffx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 6,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".2المقدّمة"
                  },
                  {
                    "line": 2,
                    "text": "الهيئة هي الجهة الحكومية المسؤولة عن إدارة الضرائب االتحادية وتحصيلها وتنفيذها في دولة اإلمارات العربية المتحدة"
                  },
                  {
                    "line": 3,
                    "text": "(\"الدولة\")1."
                  },
                  {
                    "line": 4,
                    "text": "ت ُطبّق الضرائب االتحادية اآلتية في الدولة:"
                  },
                  {
                    "line": 5,
                    "text": "الضريبة االنتقائية – اعتبارا ً من  1أكتوبر .2017                •"
                  },
                  {
                    "line": 6,
                    "text": "ضريبة القيمة المضافة – اعتبارا ً من  1يناير .2018                  •"
                  },
                  {
                    "line": 7,
                    "text": "ضريبة الشركات – اعتبارا ً من  1يونيو .2023                    •"
                  },
                  {
                    "line": 8,
                    "text": "الضريبة التكميلية – اعتبارا ً من  1يناير .2025                •"
                  },
                  {
                    "line": 9,
                    "text": "تقوم الهيئة بنشر األدلة اإلرشادية والتوضيحات العا ّمة وغيرها من المعلومات األخرى لمساعدة دافعي الضريبة في فهم التزاماتهم"
                  },
                  {
                    "line": 10,
                    "text": "الضريبية ولدعم االمتثال الطوعي للقوانين الضريبية في الدولة .أما فيما يخص المسائل الضريبية األخرى التي يحيط بها الشك"
                  },
                  {
                    "line": 11,
                    "text": "والتي لم يت ّم تناولها في األدلة اإلرشادية أو التوضيحات العا ّمة أو غيرها من المنشورات التي تصدرها الهيئة ،يستطيع دافعو"
                  },
                  {
                    "line": 12,
                    "text": "الضريبة طلب إرشادات من الهيئة بشأن مسائل ضريبية محددة من خالل آلية التوضيحات الخاصة المتاحة عبر منصة إمارات"
                  },
                  {
                    "line": 13,
                    "text": "تاكس."
                  },
                  {
                    "line": 14,
                    "text": "الهدف من هذا الدليل               2.1"
                  },
                  {
                    "line": 15,
                    "text": "يهدف هذا الدليل إلى تقديم إرشادات حول ما يأتي:"
                  },
                  {
                    "line": 16,
                    "text": "طبيعة التوضيح.            •"
                  },
                  {
                    "line": 17,
                    "text": "َم ْن هو المؤهل لتقديم طلب توضيح.                •"
                  },
                  {
                    "line": 18,
                    "text": "المعلومات التي يجب تضمينها في طلب التوضيح.                     •"
                  },
                  {
                    "line": 19,
                    "text": "حاالت عدم إصدار توضيح أو رفض طلب توضيح.                          •"
                  },
                  {
                    "line": 20,
                    "text": "عملية إصدار التوضيح ،بما في ذلك المستندات الالزمة والرسوم ال ُمطبقة والحاالت التي يجوز فيها ر ّد الرسوم.                 •"
                  },
                  {
                    "line": 21,
                    "text": "لمزيد من التفاصيل حول عملية تقديم الطلب عبر منصة إمارات تاكس ،يرجى االطالع على بطاقة الخدمة ال ُمتاحة على الموقع"
                  },
                  {
                    "line": 22,
                    "text": "اإللكتروني للهيئة من خالل الرابطhttps://tax.gov.ae/AR/services/tax.clarifications.request.aspx :"
                  },
                  {
                    "line": 23,
                    "text": "1البند ( )1من المادة ( )4من قانون إنشاء الهيئة."
                  },
                  {
                    "line": 24,
                    "text": "5                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 16350,
    "output_tokens": 90,
    "total_tokens": 16440,
    "provider_total_tokens": 16440,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14697,
    "cache_write_input_tokens": 1652
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.621777022999595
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_8B2IeWq9mxy41kUzVMp9eX",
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
        "inputTokens": 1652,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14697,
    "cacheReadInputTokens": 14697,
    "cacheWriteInputTokenCount": 1652,
    "cacheWriteInputTokens": 1652,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 16440
  },
  "metrics": {
    "latencyMs": 1157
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_8B2IeWq9mxy41kUzVMp9eX",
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
          "toolUseId": "tooluse_8B2IeWq9mxy41kUzVMp9eX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 7,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المراجع التشريعية          2.2"
                  },
                  {
                    "line": 2,
                    "text": "في هذا الدليل ،يُشار إلى التشريعات اآلتية كما يأتي:"
                  },
                  {
                    "line": 3,
                    "text": "المرسوم بقانون اتحادي رقم ( )13لسنة  2016بشأن إنشاء الهيئة االتحادية للضرائب ،وتعديالته ،يُشار إليه بعبارة (\"قانون          •"
                  },
                  {
                    "line": 4,
                    "text": "إنشاء الهيئة\")."
                  },
                  {
                    "line": 5,
                    "text": "المرسوم بقانون اتحادي رقم ( )28لسنة  2022في شأن اإلجراءات الضريبية ،وتعديالته ،يُشار إليه بعبارة (\"قانون                    •"
                  },
                  {
                    "line": 6,
                    "text": "اإلجراءات الضريبية\")."
                  },
                  {
                    "line": 7,
                    "text": "المرسوم بقانون اتحادي رقم ( )47لسنة  2022في شأن الضريبة على الشركات واألعمال ،وتعديالته ،يُشار إليه بعبارة                  •"
                  },
                  {
                    "line": 8,
                    "text": "(\"قانون ضريبة الشركات\")."
                  },
                  {
                    "line": 9,
                    "text": "قرار مجلس الوزراء رقم ( )65لسنة  2020بشأن رسوم الخدمات التي تقدمها الهيئة االتحادية للضرائب ،وتعديالته ،يُشار               •"
                  },
                  {
                    "line": 10,
                    "text": "إليه بعبارة (\"قرار مجلس الوزراء رقم ( )65لسنة .)\"2020"
                  },
                  {
                    "line": 11,
                    "text": "قرار مجلس الوزراء رقم ( )142لسنة  2024بشأن فرض الضريبة التكميلية على المؤسسات متع ّددة الجنسيات ،يُشار                      •"
                  },
                  {
                    "line": 12,
                    "text": "إليه بعبارة (\"قرار مجلس الوزراء رقم ( )142لسنة .)\"2024"
                  },
                  {
                    "line": 13,
                    "text": "حاالت وأحكام وشروط وقواعد وضوابط وإجراءات فرض الضريبة التكميلية على المؤسسات متع ّددة الجنسيات المرفقة                      •"
                  },
                  {
                    "line": 14,
                    "text": "بقرار مجلس الوزراء رقم ( )142لسنة  ،2024يُشار إليها بعبارة \"تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة\"."
                  },
                  {
                    "line": 15,
                    "text": "قرار الهيئة االتحادية للضرائب رقم ( )5لسنة  2021في شأن سياسة إصدار الهيئة للتوضيحات والتوجيهات ،وتعديالته،                  •"
                  },
                  {
                    "line": 16,
                    "text": "يُشار إليه بعبارة (\"قرار الهيئة رقم ( )5لسنة .)\"2021"
                  },
                  {
                    "line": 17,
                    "text": "قرار الهيئة االتحادية للضرائب رقم ( )5لسنة  2024في شأن ر ّد رسوم طلبات التوضيحات الخاصة ،يُشار إليه بعبارة                  •"
                  },
                  {
                    "line": 18,
                    "text": "(\"قرار الهيئة رقم ( )5لسنة .)\"2024"
                  },
                  {
                    "line": 19,
                    "text": "حالة الدليل        2.3"
                  },
                  {
                    "line": 20,
                    "text": "صا ً ملزما ً قانونا ً ،إنما يهدف للمساعدة في فهم متى يمكن ألي شخص التق ّدم بطلب توضيح .وال ينبغي"
                  },
                  {
                    "line": 21,
                    "text": "ال يعتبر هذا الدليل بمثابة ن ّ"
                  },
                  {
                    "line": 22,
                    "text": "تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية .وال يُقصد من هذا الدليل أن يكون شامالً ،أو أن يقدم"
                  },
                  {
                    "line": 23,
                    "text": "6                                                                       التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 18158,
    "output_tokens": 90,
    "total_tokens": 18248,
    "provider_total_tokens": 18248,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16349,
    "cache_write_input_tokens": 1808
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4556722010001977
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_C7jz7Q3B1zVyotTDNPoBph",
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
        "inputTokens": 1808,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16349,
    "cacheReadInputTokens": 16349,
    "cacheWriteInputTokenCount": 1808,
    "cacheWriteInputTokens": 1808,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 18248
  },
  "metrics": {
    "latencyMs": 1064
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_C7jz7Q3B1zVyotTDNPoBph",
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
          "toolUseId": "tooluse_C7jz7Q3B1zVyotTDNPoBph",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 8,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إجابة ُمحدّدة لكل حالة .وقد ت ّم إعداد هذا الدليل بنا ًء على التشريعات بحالتها التي كانت عليها وقت نشر الدليل .ويجب النظر في"
                  },
                  {
                    "line": 2,
                    "text": "صة بكل شخص على حدة ."
                  },
                  {
                    "line": 3,
                    "text": "الظروف ال ُمحدّدة الخا ّ"
                  },
                  {
                    "line": 4,
                    "text": "ي تشريعات."
                  },
                  {
                    "line": 5,
                    "text": "ي شيء من شأنه أن يُعدّل ،أو يُقصد منه تعديل ،متطلبات أ ّ"
                  },
                  {
                    "line": 6,
                    "text": "ال يوجد في هذا المنشور أ ّ"
                  },
                  {
                    "line": 7,
                    "text": ".3طبيعة التوضيحات"
                  },
                  {
                    "line": 8,
                    "text": "صة التوضيحات الصادرة عن الهيئة في شكل مستند مختوم و ُموقع من قبل المدير العا ّم أو من ينوب"
                  },
                  {
                    "line": 9,
                    "text": "يُقصد بالتوضيحات الخا ّ"
                  },
                  {
                    "line": 10,
                    "text": "عنه أو من يفوضه ،في شأن مسائل فنية ضريبية محددة .وتصدر هذه المستندات لدافع ضريبة محدد بنا ًء على طلب التوضيح"
                  },
                  {
                    "line": 11,
                    "text": "الذي يقدمه على منصة إمارات تاكس والمستندات المرفقة في الطلب2."
                  },
                  {
                    "line": 12,
                    "text": "ت ُح ّدد التوضيحات التشريعات الضريبية ذات الصلة وتطبيقها على الحقائق األساسية المحددة التي يقدمها ُمقدّم الطلب .ويعتمد"
                  },
                  {
                    "line": 13,
                    "text": "ر ّد الهيئة فقط على المعلومات والمستندات التي يقدمها ُمقدّم الطلب .لن تقوم الهيئة بالتحقق من صحة الحقائق المحددة التي"
                  },
                  {
                    "line": 14,
                    "text": "يقدمها ُمقدّم الطلب ،ولكنها قد تطلب معلومات إضافية إذا لزم األمر."
                  },
                  {
                    "line": 15,
                    "text": "ينطبق التوضيح الذي تقدمه الهيئة فقط على ُمقدّم الطلب المحدد فيما يتعلق باألسئلة المحددة التي يت ّم طرحها بنا ًء على الحقائق"
                  },
                  {
                    "line": 16,
                    "text": "ال ُمقدّمة لنوع الضريبة ال ُمحدد المشار إليه .ال يجوز استخدام التوضيح من قبل أي شخص آخر غير ُمقدّم الطلب .تعتبر الهيئة"
                  },
                  {
                    "line": 17,
                    "text": "أنها ُملزمة إداريا ً باتباع الموقف المذكور في التوضيح إذا كانت الظروف الواقعية متطابقة جوهريا ً مع ما هو منصوص عليه"
                  },
                  {
                    "line": 18,
                    "text": "في طلب التوضيح."
                  },
                  {
                    "line": 19,
                    "text": "تبطل التوضيحات الصادرة من أساسها (أي يت ّم التعامل معها كما لو لم يت ّم إصدارها) في أي من الحاالت اآلتية:"
                  },
                  {
                    "line": 20,
                    "text": "إذا كانت أي حقائق مذكورة في طلب التوضيح (أو أي حقائق أخرى يت ّم تقديمها الحقا ً استجابةً لطلب الحصول على                      •"
                  },
                  {
                    "line": 21,
                    "text": "معلومات إضافية) مختلفة عن المعاملة التي ت ّم إجراؤها بالفعل،"
                  },
                  {
                    "line": 22,
                    "text": "أو إذا كان هناك احتيال أو تحريف أو عدم إفشاء لحقيقة جوهرية،             •"
                  },
                  {
                    "line": 23,
                    "text": "أو إذا لم يت ّم استيفاء أو تنفيذ أي شرط أو افتراض منصوص عليه من قبل الهيئة في التوضيح الصادر عنها.               •"
                  },
                  {
                    "line": 24,
                    "text": "عالوة على ذلك ،سيتوقف العمل بالتوضيح في حال ت ّم إلغاء أو تعديل أحكام التشريع الضريبي الذي بُني عليه ،أو ت ّم الحقا ً"
                  },
                  {
                    "line": 25,
                    "text": "إصدار توضيح عا ّم أو دليل إرشادي ،أو معلومات أخرى ،من قبل الهيئة حول ذات الموضوع بما يتضمن موقفا ً ُمع ّدالً بعد"
                  },
                  {
                    "line": 26,
                    "text": "2قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 27,
                    "text": "7                                                                       التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 20240,
    "output_tokens": 90,
    "total_tokens": 20330,
    "provider_total_tokens": 20330,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18157,
    "cache_write_input_tokens": 2082
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5377504839998437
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_A8OR7Y3kDz76VXS3u11Jj5",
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
        "inputTokens": 2082,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18157,
    "cacheReadInputTokens": 18157,
    "cacheWriteInputTokenCount": 2082,
    "cacheWriteInputTokens": 2082,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 20330
  },
  "metrics": {
    "latencyMs": 1165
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_A8OR7Y3kDz76VXS3u11Jj5",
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
          "toolUseId": "tooluse_A8OR7Y3kDz76VXS3u11Jj5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 9,
                "total_lines": 7,
                "start_line": 1,
                "end_line": 7,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "صدور التوضيح .في مثل هذه الحاالت ،ال تكون الهيئة ُملزمة بإخطار ُمقدّم الطلب أو نشر إشعار بسحب أو تعديل التوضيح."
                  },
                  {
                    "line": 2,
                    "text": "وتقع على ُمق ّدم الطلب مسؤولية البقاء على اطالع دائم بالتغييرات في القوانين الضريبية واإلرشادات المنشورة على الموقع"
                  },
                  {
                    "line": 3,
                    "text": "اإللكتروني للهيئة."
                  },
                  {
                    "line": 4,
                    "text": "يجوز للهيئة سحب التوضيح .وفي مثل هذه الحالة ،يجوز ل ُمقدّم الطلب االعتماد على ما جاء في التوضيح الصادر حتى تاريخ"
                  },
                  {
                    "line": 5,
                    "text": "سريان السحب .إذا أصدرت الهيئة توضيحا ً الحقا ً لدافع الضريبة بشأن ذات الموضوع ،فإن التوضيح الالحق يحل محل التوضيح"
                  },
                  {
                    "line": 6,
                    "text": "السابق اعتبارا ً من التاريخ المحدد في التوضيح الجديد."
                  },
                  {
                    "line": 7,
                    "text": "8                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 21202,
    "output_tokens": 90,
    "total_tokens": 21292,
    "provider_total_tokens": 21292,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20239,
    "cache_write_input_tokens": 962
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.493980659999579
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_VHZnAFS8s4vn5gy366gZCr",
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
        "inputTokens": 962,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20239,
    "cacheReadInputTokens": 20239,
    "cacheWriteInputTokenCount": 962,
    "cacheWriteInputTokens": 962,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 21292
  },
  "metrics": {
    "latencyMs": 1076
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_VHZnAFS8s4vn5gy366gZCr",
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
          "toolUseId": "tooluse_VHZnAFS8s4vn5gy366gZCr",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 10,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".4معايير األهلية"
                  },
                  {
                    "line": 2,
                    "text": "هناك معياران من معايير األهلية تجب مراعاتهما ،أولهما ما إذا كان الشخص المعني مؤهالً لتقديم طلب توضيح ،وثانيهما ما"
                  },
                  {
                    "line": 3,
                    "text": "إذا كان الطلب المحدد مؤهالً للنظر فيه بموجب عملية التوضيح."
                  },
                  {
                    "line": 4,
                    "text": "األشخاص المؤهلون        4.1"
                  },
                  {
                    "line": 5,
                    "text": "يجوز للشخص الذي يسعى للحصول على توضيح بشأن مسألة ضريبية يحيط بها الشك أن يتقدم بطلب توضيح."
                  },
                  {
                    "line": 6,
                    "text": "في حالة المجموعة الضريبية ،يُسمح فقط للعضو الممثل لتلك المجموعة الضريبية بتقديم طلب التوضيح ،على أن يتم تقديم طلب"
                  },
                  {
                    "line": 7,
                    "text": "التوضيح من خالل حساب المجموعة الضريبية على إمارات تاكس وباستخدام رقم تسجيلها الضريبي ،أي أنه ال يُسمح بتقديم"
                  },
                  {
                    "line": 8,
                    "text": "طلب التوضيح من خالل حساب العضو الممثل على إمارات تاكس أو باستخدام رقم تسجيليه الضريبي أو حساب أو رقم التسجيل"
                  },
                  {
                    "line": 9,
                    "text": "الضريبي ألي عضو آخر من أعضاء المجموعة الضريبية."
                  },
                  {
                    "line": 10,
                    "text": "وتجدر اإلشارة إلى أنه هناك أنواعا ً مختلفة من المجموعات الضريبية ،على سبيل المثال المجموعات الضريبية لضريبة القيمة"
                  },
                  {
                    "line": 11,
                    "text": "المضافة والمجموعات الضريبية لضريبة الشركات .ال يجوز للعضو الممثل لمجموعة ضريبية لضريبة القيمة المضافة التق ّدم"
                  },
                  {
                    "line": 12,
                    "text": "بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في المجموعة الضريبية لضريبة القيمة المضافة التي ينتمي إليها ،ما لم يكن"
                  },
                  {
                    "line": 13,
                    "text": "األشخاص جزءا ً من ذات المجموعة الضريبية لضريبة الشركات وكان الشخص هو أيضا ً الشركة األ ُ ّم لتلك المجموعة الضريبية."
                  },
                  {
                    "line": 14,
                    "text": "بالمثل ،ال يجوز للعضو الممثل لمجموعة ضريبية لضريبة الشركات التق ّدم بطلب توضيح لضريبة القيمة المضافة فيما يتعلق"
                  },
                  {
                    "line": 15,
                    "text": "بعضو في المجموعة الضريبية لضريبة الشركات التي ينتمي إليها ،ما لم يكن األشخاص جزءاً من ذات المجموعة الضريبية"
                  },
                  {
                    "line": 16,
                    "text": "لضريبة القيمة المضافة وكان ُمقدّم الطلب هو أيضا ً العضو الممثل لتلك المجموعة الضريبية."
                  },
                  {
                    "line": 17,
                    "text": "في حالة التوضيح المتعلق بالضريبة التكميلية ،إذا تم تعيين كيان مبلغ معين محلي ،يكون الكيان المبلغ المعين المحلي فقط هو"
                  },
                  {
                    "line": 18,
                    "text": "الذي يجوز له تقديم طلب توضيح نيابةً عن كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها."
                  },
                  {
                    "line": 19,
                    "text": "الوكالء الضريبيون والممثلون القانونيون"
                  },
                  {
                    "line": 20,
                    "text": "يجوز للوكيل الضريبي أو الممثل القانوني للشخص (أو المجموعة الضريبية) التق ّدم بطلب نيابةً عن الشخص."
                  },
                  {
                    "line": 21,
                    "text": "تجدر اإلشارة إلى أنه يجوز تقديم طلب التوضيح نيابةً عن الشخص فقط من قبل وكيل ضريبي ُمسجل لدى الهيئة لنوع الضريبة"
                  },
                  {
                    "line": 22,
                    "text": "المحدد الذي يتعلق به الطلب .في هذه الحالة ،يجب ذكر اسم دافع الضريبة المعني في طلب التوضيح ،أي أنه يجب تقديم الطلب"
                  },
                  {
                    "line": 23,
                    "text": "باسم دافع الضريبة وباستخدام رقم تسجيله الضريبي ،بحسب الحال."
                  },
                  {
                    "line": 24,
                    "text": "9                                                                   التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 23304,
    "output_tokens": 90,
    "total_tokens": 23394,
    "provider_total_tokens": 23394,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21201,
    "cache_write_input_tokens": 2102
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7400692410010379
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_Un2X3pWeupwHmQpOF75yPy",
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
        "inputTokens": 2102,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21201,
    "cacheReadInputTokens": 21201,
    "cacheWriteInputTokenCount": 2102,
    "cacheWriteInputTokens": 2102,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 23394
  },
  "metrics": {
    "latencyMs": 1263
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_Un2X3pWeupwHmQpOF75yPy",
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
          "toolUseId": "tooluse_Un2X3pWeupwHmQpOF75yPy",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 11,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "لن يت ّم قبول طلبات التوضيح ال ُمقدّمة من قبل مستشاري الضرائب أو أي شخص آخر ليس وكيالً ضريبيا ً أو ممثالً قانونيا ً لدافع"
                  },
                  {
                    "line": 2,
                    "text": "الضريبة."
                  },
                  {
                    "line": 3,
                    "text": "الشؤون الضريبية لشخص آخر"
                  },
                  {
                    "line": 4,
                    "text": "صة ب ُمقدّم الطلب ،وليس الشؤون الضريبية ألي شخص"
                  },
                  {
                    "line": 5,
                    "text": "ستتناول التوضيحات فقط المسائل الضريبية التي يحيط بها الشك الخا ّ"
                  },
                  {
                    "line": 6,
                    "text": "آخر .على سبيل المثال ،ال يجوز لمستلم السلع أو متلقي الخدمات التق ّدم بطلب توضيح بشأن المعاملة الضريبية التي سيطبقها"
                  },
                  {
                    "line": 7,
                    "text": "خاص به إذا ت ّم استيفاء معايير األهلية."
                  },
                  {
                    "line": 8,
                    "text": "ّ   للمورد تقديم طلب توضيح"
                  },
                  {
                    "line": 9,
                    "text": "ّ     مورد السلع أو الخدمات .في هذه الحالة ،يجوز"
                  },
                  {
                    "line": 10,
                    "text": "ّ"
                  },
                  {
                    "line": 11,
                    "text": "في حاالت استثنائية ،يجوز ألكثر من شخص تقديم طلب توضيح مشترك ،على سبيل المثال إذا كانوا أطرافا ً في ذات المعاملة"
                  },
                  {
                    "line": 12,
                    "text": "وت ّم االتفاق فيما بينهم على المعلومات األساسية الواقعية .سيت ّم تقييم هذه الحاالت على أساس كل حالة على حدة لتحديد ما إذا"
                  },
                  {
                    "line": 13,
                    "text": "كان يجوز لألطراف أن يكونوا مق ّدمين مشتركين في ذات طلب التوضيح3."
                  },
                  {
                    "line": 14,
                    "text": "توضيحات ضريبة الشركات"
                  },
                  {
                    "line": 15,
                    "text": "بالنسبة لضريبة الشركات ،يجوز فقط لمقدمي الطلبات المسجلين لضريبة الشركات التقدم بطلب للحصول على توضيح ،ما لم"
                  },
                  {
                    "line": 16,
                    "text": "يكن طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من شخص ُمعفى وفقا ً لما هو محدد بموجب البند ( )1من المادة ( )4من قانون"
                  },
                  {
                    "line": 17,
                    "text": "ضريبة الشركات."
                  },
                  {
                    "line": 18,
                    "text": "توضيحات الضريبة التكميلية"
                  },
                  {
                    "line": 19,
                    "text": "يجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم بطلب للحصول على توضيح بشأن الضريبة التكميلية ،ما لم يكن"
                  },
                  {
                    "line": 20,
                    "text": "طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من كيان مستثنى 4أو كيان استثماري موجود في الدولة5."
                  },
                  {
                    "line": 21,
                    "text": "ُ"
                  },
                  {
                    "line": 22,
                    "text": "توضيحات الضريبة االنتقائية وضريبة القيمة المضافة"
                  },
                  {
                    "line": 23,
                    "text": "يكون دافعو الضرائب مؤهلين للتقدم بطلب للحصول على هذه التوضيحات ،بغض النظر ع ّما إذا كان الشخص مسجالً لنوع"
                  },
                  {
                    "line": 24,
                    "text": "الضريبة المحدد أم ال ،شريطة أن تكون المسألة مؤهلةً كما هو موضح في القسم .4.2"
                  },
                  {
                    "line": 25,
                    "text": "3قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 26,
                    "text": "4المادة ( )5-1من تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة."
                  },
                  {
                    "line": 27,
                    "text": "5المادة ( )3-2من تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة"
                  },
                  {
                    "line": 28,
                    "text": "10                                                                     التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 25201,
    "output_tokens": 90,
    "total_tokens": 25291,
    "provider_total_tokens": 25291,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23303,
    "cache_write_input_tokens": 1897
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.026927270999295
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_ym3D23BBmJKljJDBsjsyl5",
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
        "inputTokens": 1897,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23303,
    "cacheReadInputTokens": 23303,
    "cacheWriteInputTokenCount": 1897,
    "cacheWriteInputTokens": 1897,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 25291
  },
  "metrics": {
    "latencyMs": 8601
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_ym3D23BBmJKljJDBsjsyl5",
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
          "toolUseId": "tooluse_ym3D23BBmJKljJDBsjsyl5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 12,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المسائل المؤهلة             4.2"
                  },
                  {
                    "line": 2,
                    "text": "يجوز لألشخاص المؤهلين (كما هو موضح في القسم  )4.1التقدم بطلب توضيح فقط إذا كانت هناك مسألة /مسائل ضريبية"
                  },
                  {
                    "line": 3,
                    "text": "محددة يحيط بها الشك."
                  },
                  {
                    "line": 4,
                    "text": "المخول بالتوقيع عنه ،أو وكيله الضريبي ،أو ممثله القانوني) تقديم طلب توضيح فقط إذا ت ّم استيفاء"
                  },
                  {
                    "line": 5,
                    "text": "ّ     يجوز لدافع الضريبة (أو"
                  },
                  {
                    "line": 6,
                    "text": "المتطلبات اآلتية:"
                  },
                  {
                    "line": 7,
                    "text": "أن يتعلق الطلب بالضرائب االتحادية أو الغرامات اإلدارية ذات الصلة ،لكن ليس باإلعفاء منها.          •"
                  },
                  {
                    "line": 8,
                    "text": "أن يشير الطلب بوضوح إلى نوع الضريبة ذات الصلة التي يتعلق بها الطلب.              •"
                  },
                  {
                    "line": 9,
                    "text": "أن يتعلق الطلب بالتشريعات الضريبية كما تنطبق على الحقائق والظروف الخاصة بدافع الضريبة (أو في حاالت استثنائية،            •"
                  },
                  {
                    "line": 10,
                    "text": "بدافعي الضريبة) الذي يقدم الطلب ،أي أن التوضيح الصادر عن الهيئة ال يتعلق بطرف ثالث."
                  },
                  {
                    "line": 11,
                    "text": "أن يتضمن الطلب جميع المعلومات ذات الصلة التي تحتاج الهيئة إلى النظر فيها التخاذ قرار بشأن المعاملة الضريبية              •"
                  },
                  {
                    "line": 12,
                    "text": "الصحيحة لموضوع الطلب6."
                  },
                  {
                    "line": 13,
                    "text": "إذا لم يت ّم استيفاء جميع المتطلبات المذكورة أعاله ،يجوز للهيئة رفض طلب التوضيح."
                  },
                  {
                    "line": 14,
                    "text": "أسباب الرفض– طلبات التوضيح التي يتعين رفضها                   4.3"
                  },
                  {
                    "line": 15,
                    "text": "ستقوم الهيئة برفض طلب التوضيح في الحاالت اآلتية:"
                  },
                  {
                    "line": 16,
                    "text": "ُ 4.3.1مقدّم الطلب غير مؤهل لتقديم طلب التوضيح"
                  },
                  {
                    "line": 17,
                    "text": "سيتم رفض طلب التوضيح في حال ت ّم تقديمه من قبَل:"
                  },
                  {
                    "line": 18,
                    "text": "المخول بالتوقيع) ،ولكن لم يت ّم تقديم إثبات التخويل ذي الصلة."
                  },
                  {
                    "line": 19,
                    "text": "ّ     شخص يمثل ُمقدّم الطلب (على سبيل المثال،        •"
                  },
                  {
                    "line": 20,
                    "text": "وكيل ضريبي /ممثل قانوني ،ولكن الطلب ال يتضمن تفاصيل دافع الضريبة ،مثل اسم دافع الضريبة ورقم التسجيل الضريبي              •"
                  },
                  {
                    "line": 21,
                    "text": "المتعلق بنوع الضريبة التي يتم تقديم التوضيح بشأنها ،ما لم يكن دافع الضريبة غير مسجل لهذا النوع من الضريبة."
                  },
                  {
                    "line": 22,
                    "text": "وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة التي يتعلق بها طلب التوضيح ،على سبيل المثال ،تقديم طلب توضيح                 •"
                  },
                  {
                    "line": 23,
                    "text": "لضريبة الشركات من قبل وكيل ضريبي مسجل فقط للضرائب غير المباشرة (أي الضريبة االنتقائية وضريبة القيمة"
                  },
                  {
                    "line": 24,
                    "text": "المضافة) .ومع ذلك ،يجوز للوكيل الضريبي المسجل لدى الهيئة لضريبة الشركات تقديم طلب توضيح بشأن الضريبة"
                  },
                  {
                    "line": 25,
                    "text": "التكميلية."
                  },
                  {
                    "line": 26,
                    "text": "6قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 27,
                    "text": "11                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 27156,
    "output_tokens": 90,
    "total_tokens": 27246,
    "provider_total_tokens": 27246,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25200,
    "cache_write_input_tokens": 1955
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.489670800001477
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_cJahwi0SMa3ycAgIRb3i2e",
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
        "inputTokens": 1955,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25200,
    "cacheReadInputTokens": 25200,
    "cacheWriteInputTokenCount": 1955,
    "cacheWriteInputTokens": 1955,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 27246
  },
  "metrics": {
    "latencyMs": 1100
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_cJahwi0SMa3ycAgIRb3i2e",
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
          "toolUseId": "tooluse_cJahwi0SMa3ycAgIRb3i2e",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 13,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "شخص غير مسجل لضريبة الشركات ،ما لم يكن طلب التوضيح يتعلق بالتسجيل ،أو يت ّم تقديمه من قبل شخص ُمعفى،                    •"
                  },
                  {
                    "line": 2,
                    "text": "على النحو المحدد بموجب البند ( )1من المادة ( )4من قانون ضريبة الشركات."
                  },
                  {
                    "line": 3,
                    "text": "شخص طبيعي ،في حين ّ"
                  },
                  {
                    "line": 4,
                    "text": "أن طلب التوضيح يتعلق بشخص اعتباري.                                   •"
                  },
                  {
                    "line": 5,
                    "text": "عضو في المجموعة الضريبية ذات الصلة ،بخالف العضو الممثل /الشركة األ ُ ّم لتلك المجموعة الضريبية ،من خالل حساب            •"
                  },
                  {
                    "line": 6,
                    "text": "صين بالمجموعة الضريبية."
                  },
                  {
                    "line": 7,
                    "text": "إمارات تاكس وباستخدام رقم التسجيل الضريبي الخا ّ"
                  },
                  {
                    "line": 8,
                    "text": "كيان يكون عضوا ً في مجموعة مؤسسات متعددة الجنسيات في حال تعيين كيان مبلغ معين محلي (بدالً من قيام الكيان                •"
                  },
                  {
                    "line": 9,
                    "text": "المبلغ المعين المحلي باستخدام حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية"
                  },
                  {
                    "line": 10,
                    "text": "على مستوى المجموعة المخصص للكيان المبلغ المعين المحلي)."
                  },
                  {
                    "line": 11,
                    "text": "مستشار ضريبي أو أي شخص آخر نيابةً عن دافع الضريبة ،إذا كان ذلك الشخص غير مسجل لدى الهيئة كوكيل ضريبي                    •"
                  },
                  {
                    "line": 12,
                    "text": "أو في حال لم يكن معينا ً كممثل قانوني لدافع الضريبة."
                  },
                  {
                    "line": 13,
                    "text": "يجب على ُمقدّم الطلب تقديم طلب التوضيح باستخدام حسابه الشخصي على منصة إمارات تاكس (أو من خالل وكيل ضريبي)."
                  },
                  {
                    "line": 14,
                    "text": "في حالة المجموعة الضريبية ،يجب على العضو الممثل /الشركة األم لتلك المجموعة الضريبية تقديم طلب التوضيح باستخدام"
                  },
                  {
                    "line": 15,
                    "text": "حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالمجموعة الضريبية .وفي حالة توضيحات الضريبة التكميلية ،إذا تم"
                  },
                  {
                    "line": 16,
                    "text": "تعيين كيان مبلغ معين محلي ،يجب تقديم طلب التوضيح من خالل حساب إمارات تاكس ورقم التسجيل الضريبي الخاص"
                  },
                  {
                    "line": 17,
                    "text": "بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة والذي تم إصداره للكيان المبلغ المعين المحلي) .إذا كان ُمقدّم الطلب"
                  },
                  {
                    "line": 18,
                    "text": "مسجالً لنوع الضريبة ذي الصلة ولم يقدم طلب التوضيح عبر حسابه الشخصي على منصة إمارات تاكس ،سيت ّم رفض الطلب."
                  },
                  {
                    "line": 19,
                    "text": "4.3.2الحاالت التي تكون خارج نطاق عملية التوضيح"
                  },
                  {
                    "line": 20,
                    "text": "تقوم الهيئة برفض طلبات التوضيح ال ُمقدّمة فيما يتعلق بالموضوعات اآلتية ،حيث أنها تقع خارج نطاق عملية التوضيح:"
                  },
                  {
                    "line": 21,
                    "text": "االستثناءات اإلدارية.   •"
                  },
                  {
                    "line": 22,
                    "text": "الغرامات اإلدارية – طلبات تقسيط الغرامات اإلدارية واإلعفاء منها.      •"
                  },
                  {
                    "line": 23,
                    "text": "اتفاقيات التسعير المسبقة – تقوم الهيئة حاليا ً بقبول طلبات اتفاقيات التسعير المسبقة األحادية بشأن المعامالت بين أطراف   •"
                  },
                  {
                    "line": 24,
                    "text": "ذوي عالقة التي تتم محليا ً فقط .وستقوم الهيئة باإلعالن عن تاريخ البدء بقبول الطلبات المتعلقة باألنواع األخرى من"
                  },
                  {
                    "line": 25,
                    "text": "اتفاقيات التسعير المسبقة في الموعد المناسب"
                  },
                  {
                    "line": 26,
                    "text": "تجزئة ضريبة المدخالت – طلب استخدام آلية تجزئة خاصة و/أو نسبة استرداد ُمح ّددة.          •"
                  },
                  {
                    "line": 27,
                    "text": "شهادة نشاط تجاري.      •"
                  },
                  {
                    "line": 28,
                    "text": "مسائل /استفسارات متعلقة بنظام تكنولوجيا المعلومات.      •"
                  },
                  {
                    "line": 29,
                    "text": "12                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 29370,
    "output_tokens": 90,
    "total_tokens": 29460,
    "provider_total_tokens": 29460,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27155,
    "cache_write_input_tokens": 2214
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6806583979996503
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_NMXqaRqXNMRSSihC189ueK",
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
        "inputTokens": 2214,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27155,
    "cacheReadInputTokens": 27155,
    "cacheWriteInputTokenCount": 2214,
    "cacheWriteInputTokens": 2214,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 29460
  },
  "metrics": {
    "latencyMs": 1281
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_NMXqaRqXNMRSSihC189ueK",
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
          "toolUseId": "tooluse_NMXqaRqXNMRSSihC189ueK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 14,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الح ّد األدنى للضريبة التكميلية المحلية المؤهلة – ما لم يكن طلب التوضيح يتعلق باستفسار حول التسجيل .سيتم اإلعالن         •"
                  },
                  {
                    "line": 2,
                    "text": "عن تاريخ طلبات التوضيح المتعلقة بكافة جوانب تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة في الربع الرابع"
                  },
                  {
                    "line": 3,
                    "text": "من سنة .2026"
                  },
                  {
                    "line": 4,
                    "text": "إعادة النظر.     •"
                  },
                  {
                    "line": 5,
                    "text": "مراجعة التقييم الضريبي.      •"
                  },
                  {
                    "line": 6,
                    "text": "إصدار شهادة الموطن الضريبي ،ما لم يكن الطلب يتعلق بما إذا كان الشخص مؤهالً للتقدم بطلب للحصول على شهادة                  •"
                  },
                  {
                    "line": 7,
                    "text": "موطن ضريبي."
                  },
                  {
                    "line": 8,
                    "text": "تقع العديد من الحاالت المذكورة أعاله خارج نطاق خدمة التوضيحات ،نظرا ً لتوفر خدمة بديلة لكل نوع من هذه الطلبات على"
                  },
                  {
                    "line": 9,
                    "text": "وجه التحديد .ويمكن الوصول إلى هذه الخدمات عبر موقع الهيئة اإللكتروني على العنوان اآلتي:"
                  },
                  {
                    "line": 10,
                    "text": "https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service"
                  },
                  {
                    "line": 11,
                    "text": "4.3.3عدم قيام ُمقدّم الطلب بالرد على طلب المعلومات اإلضافية"
                  },
                  {
                    "line": 12,
                    "text": "ستقوم الهيئة برفض طلب التوضيح في حال كانت الهيئة قد طلبت معلومات أو مستندات إضافية من ُمقدّم الطلب ،ولم يقم ُمقدّم"
                  },
                  {
                    "line": 13,
                    "text": "الطلب بتقديم المعلومات أو المستندات المطلوبة خالل ( )40يوم عمل من تاريخ إرسال طلب المعلومات اإلضافية إليه."
                  },
                  {
                    "line": 14,
                    "text": "أسباب الرفض – طلبات التوضيح التي قد يتم رفضها                4.4"
                  },
                  {
                    "line": 15,
                    "text": "يجوز للهيئة رفض طلب التوضيح في الحاالت اآلتية:"
                  },
                  {
                    "line": 16,
                    "text": "4.4.1طلبات التوضيح غير المكتملة أو غير الصحيحة"
                  },
                  {
                    "line": 17,
                    "text": "يجوز للهيئة إ ّما طلب معلومات إضافية أو رفض طلب التوضيح إذا لم يت ّم استكمال الطلب (على سبيل المثال ،الطلب ال ُمقدّم"
                  },
                  {
                    "line": 18,
                    "text": "عبر منصة إمارات تاكس) بشكل صحيح ،أو كان الطلب غير مكتمل .ويشمل ذلك ،على سبيل المثال ،الحاالت اآلتية:"
                  },
                  {
                    "line": 19,
                    "text": "لم يت ّم تقديم جميع المعلومات ذات الصلة المتعلقة بالمسألة الضريبية المحددة.    •"
                  },
                  {
                    "line": 20,
                    "text": "لم يت ّم تقديم تحليل فني ضريبي كاف  -يجب تقديم تحليل واضح فيما يتعلق بالمسألة الضريبية المحددة ،ويشمل ذلك اإلشارات       •"
                  },
                  {
                    "line": 21,
                    "text": "إلى النصوص القانونية واإلرشادات ذات الصلة بتقييم المعاملة الضريبية للمسألة ،وكذلك المشورة الضريبية التي ت ّم"
                  },
                  {
                    "line": 22,
                    "text": "الحصول عليها من وكالء ضريبيين /مستشارين ضريبيين."
                  },
                  {
                    "line": 23,
                    "text": "لم يت ّم تقديم تحليل فني ضريبي بديل  -قد يشير عدم وجود تحليل بديل إلى عدم وجود مسألة حقيقية يحيط بها الشك وأن            •"
                  },
                  {
                    "line": 24,
                    "text": "ُمقدّم الطلب يسعى فقط إلى تأكيد موقفه الضريبي."
                  },
                  {
                    "line": 25,
                    "text": "13                                                                   التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 31324,
    "output_tokens": 90,
    "total_tokens": 31414,
    "provider_total_tokens": 31414,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29369,
    "cache_write_input_tokens": 1954
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5058160059998045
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_YcxwlMokRlPYzpT6OJMofr",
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
        "inputTokens": 1954,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29369,
    "cacheReadInputTokens": 29369,
    "cacheWriteInputTokenCount": 1954,
    "cacheWriteInputTokens": 1954,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 31414
  },
  "metrics": {
    "latencyMs": 1072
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_YcxwlMokRlPYzpT6OJMofr",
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
          "toolUseId": "tooluse_YcxwlMokRlPYzpT6OJMofr",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 15,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "لم يت ّم تقديم المستندات الداعمة ذات الصلة – يتعين تقديم دليل ثبوتي لدعم المعلومات ال ُمقدّمة والتحليل الفني الضريبي،           •"
                  },
                  {
                    "line": 2,
                    "text": "على سبيل المثال ،عينة من الفواتير والعقود وإيصاالت الدفع والمشورة الضريبية المستلمة ،وغير ذلك."
                  },
                  {
                    "line": 3,
                    "text": "بعض الحقول في نموذج طلب التوضيح غير مكتملة  -ال يكفي مجرد اإلشارة إلى خطاب مرفق ،أو ذكر أن السؤال ال                            •"
                  },
                  {
                    "line": 4,
                    "text": "ينطبق ،أو تكرار ذات الردود في خانات مختلفة .تجب تعبئة جميع الخانات بتفاصيل ذات صلة مناسبة وكافية لتمكين الهيئة"
                  },
                  {
                    "line": 5,
                    "text": "من معالجة المسألة الضريبية التي يحيط بها الشك."
                  },
                  {
                    "line": 6,
                    "text": "وجود تناقض بين المعلومات ال ُمقدّمة في طلب التوضيح على منصة إمارات تاكس والمستند المرفق .يجب أن تكون                            •"
                  },
                  {
                    "line": 7,
                    "text": "المعلومات الواردة في نموذج الطلب متوافقة مع المستندات الداعمة التي يت ّم تحميلها."
                  },
                  {
                    "line": 8,
                    "text": "ال يتعلق طلب التوضيح بنوع /أنواع الضرائب الصحيحة.                 •"
                  },
                  {
                    "line": 9,
                    "text": "4.4.2الحاالت التي ال تمثل مسألة ضريبية يحيط بها الشك"
                  },
                  {
                    "line": 10,
                    "text": "يتعين على دافعي الضريبة النظر في اإلرشادات ذات الصلة التي أصدرتها الهيئة بالفعل قبل التق ّدم بطلب توضيح .يجوز للهيئة"
                  },
                  {
                    "line": 11,
                    "text": "رفض طلب التوضيح إذا كان قد سبق لها توضيح المسألة الضريبية المحددة ،على سبيل المثال:"
                  },
                  {
                    "line": 12,
                    "text": "المسألة الضريبية المحددة التي يطلب ُمقدّم الطلب توضيحا ً بشأنها تم تناولها في دليل إرشادي أو توضيح عا ّم أو معلومات             •"
                  },
                  {
                    "line": 13,
                    "text": "أخرى تم نشرها من قبل الهيئة."
                  },
                  {
                    "line": 14,
                    "text": "ت ّم إصدار توضيح بشأن ذات المسألة الضريبية ال ُمحددة مسبقا ً ل ُمقدّم الطلب ذاته.       •"
                  },
                  {
                    "line": 15,
                    "text": "باإلضافة إلى ذلك ،يجوز للهيئة رفض طلبات التوضيح في حال عدم تحديد مسألة ضريبية يحيط بها الشك وكان ُمقدّم الطلب"
                  },
                  {
                    "line": 16,
                    "text": "يسعى فقط إلى تأكيد موقفه أو حالته ألغراض الضريبة .ويشمل ذلك ما يأتي:"
                  },
                  {
                    "line": 17,
                    "text": "التأكيد على أن ُمقدّم الطلب يستوفي جميع أو أيا ً من شروط الشخص المؤهل القائم في المنطقة الحرة 7،بما في ذلك ما إذا               -"
                  },
                  {
                    "line": 18,
                    "text": "كان مقدم الطلب كائنا ً في منطقة حرة أو منطقة محددة ألغراض ضريبة الشركات ،ويمارس نشاطا ً مؤهالً ويحافظ على"
                  },
                  {
                    "line": 19,
                    "text": "وجود واقعي وكاف أو التأكيد على الوقائع التي يمكن إثباتها فقط خالل تدقيق ضريبي."
                  },
                  {
                    "line": 20,
                    "text": "التأكيد على أن ُمقدّم الطلب هو جهة حكومية أو جهة خيرية ألغراض ضريبة القيمة المضافة ،أو جهة تابعة للحكومة أو                     -"
                  },
                  {
                    "line": 21,
                    "text": "جهة نفع عا ّم مؤهلة ألغراض ضريبة الشركات."
                  },
                  {
                    "line": 22,
                    "text": "التأكيد على أن ُمقدّم الطلب لديه أعمال استخراجية أو أعمال موارد طبيعية غير استخراجية .حيث يتعين على الشخص                       -"
                  },
                  {
                    "line": 23,
                    "text": "الذي يطالب بهذه الحالة أن يقدم إخطارا ً إلى وزارة المالية8."
                  },
                  {
                    "line": 24,
                    "text": "7المادة ( )18من قانون ضريبة الشركات."
                  },
                  {
                    "line": 25,
                    "text": "8المادتان ( )7و( )8من قانون ضريبة الشركات."
                  },
                  {
                    "line": 26,
                    "text": "14                                                                      التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 33473,
    "output_tokens": 90,
    "total_tokens": 33563,
    "provider_total_tokens": 33563,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31323,
    "cache_write_input_tokens": 2149
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6875651279988233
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_2tDim2AYltk9XxWEDhgY4V",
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
        "inputTokens": 2149,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31323,
    "cacheReadInputTokens": 31323,
    "cacheWriteInputTokenCount": 2149,
    "cacheWriteInputTokens": 2149,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 33563
  },
  "metrics": {
    "latencyMs": 1254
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_2tDim2AYltk9XxWEDhgY4V",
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
          "toolUseId": "tooluse_2tDim2AYltk9XxWEDhgY4V",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 16,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "التأكيد على أن ُمقدّم الطلب هو شخص ُمعفى بموجب الفقرات (و) أو (ز) أو (ح) أو (ط) من المادة ( )4من قانون ضريبة             -"
                  },
                  {
                    "line": 2,
                    "text": "الشركات .حيث يتعين على هؤالء األشخاص تقديم طلب إلى الهيئة."
                  },
                  {
                    "line": 3,
                    "text": "التأكيد على أن ُمقدّم الطلب مؤهل لتشكيل /تعديل /مغادرة مجموعة ضريبية ،أو يحق له تغيير فترته الضريبية أو تعديل            -"
                  },
                  {
                    "line": 4,
                    "text": "صة به .حيث يتعين على هؤالء األشخاص تقديم طلب إلى الهيئة."
                  },
                  {
                    "line": 5,
                    "text": "بيانات التسجيل الضريبي الخا ّ"
                  },
                  {
                    "line": 6,
                    "text": "4.4.3حاالت التدقيق الضريبي والتقييم الضريبي"
                  },
                  {
                    "line": 7,
                    "text": "يجوز للهيئة رفض طلبات التوضيح في أي من الحاالت اآلتية:"
                  },
                  {
                    "line": 8,
                    "text": "في حال ت ّم إصدار تقييم ضريبي بشأن ذات المسألة الضريبية المحددة مسبقا ً ل ُمقدّم الطلب ذاته.   •"
                  },
                  {
                    "line": 9,
                    "text": "في حال كان ُمقدّم الطلب يخضع لتدقيق أو تقييم أو تفتيش ضريبي من قبل الهيئة ،وكان موضوع طلب التوضيح يتعلق                  •"
                  },
                  {
                    "line": 10,
                    "text": "بالمسألة الخاضعة للتدقيق أو التقييم أو التفتيش الضريبي."
                  },
                  {
                    "line": 11,
                    "text": "4.4.4حاالت أخرى"
                  },
                  {
                    "line": 12,
                    "text": "باإلضافة إلى ما سبق ،يجوز للهيئة أيضا ً رفض طلبات التوضيح في الحاالت اآلتية:"
                  },
                  {
                    "line": 13,
                    "text": "في حال كان طلب التوضيح يستند إلى سيناريو افتراضي لم يت ّم النظر فيه بجدية من قبل ُمقدّم الطلب .وتجدر اإلشارة إلى         •"
                  },
                  {
                    "line": 14,
                    "text": "أن خدمة التوضيح ليست خدمة استشارية ،وبشكل عا ّمّ ،"
                  },
                  {
                    "line": 15,
                    "text": "فإن الهيئة لن تقوم بدراسة سيناريوهات افتراضية."
                  },
                  {
                    "line": 16,
                    "text": "في حال كان ُمقدّم الطلب يسعى للحصول على مشورة ضريبية من الهيئة .على سبيل المثال ،ال يمكن للهيئة تقديم مشورة              •"
                  },
                  {
                    "line": 17,
                    "text": "ل ُمقدّم الطلب بشأن الخطوات التي يجب اتباعها حتى يكون شخصا ً مؤهالً قائما ً في المنطقة الحرة."
                  },
                  {
                    "line": 18,
                    "text": "في حال كان ُمقدّم الطلب يطلب من الهيئة تأكيد مسألة واقعية ال يمكن إثباتها ّإال أثناء القيام بتدقيق ضريبي .على سبيل       •"
                  },
                  {
                    "line": 19,
                    "text": "المثال ،ال يمكن للهيئة تأكيد أن ُمقدّم الطلب يحافظ على وجود واقعي وكاف."
                  },
                  {
                    "line": 20,
                    "text": "في حال كان ُمقدّم الطلب يطلب من الهيئة تأكيداً على أن معاملة أو ترتيبا ً بين أطراف مرتبطة يستوفي معيار السعر المحايد     •"
                  },
                  {
                    "line": 21,
                    "text": "أو ت ّم إجراؤه بالقيمة السوقية .على سبيل المثال ،ال يمكن للهيئة تأكيد أن سعر الفائدة على قرض تم بين أعضاء المجموعة"
                  },
                  {
                    "line": 22,
                    "text": "يستوفي معيار السعر المحايد ،إذ ال يمكن تأكيد ذلك ّإال من خالل إبرام اتفاقية تسعير مسبقة."
                  },
                  {
                    "line": 23,
                    "text": "في حال كان طلب التوضيح يتعلق بأكثر من ضريبة واحدة ،لكنه ال يتعلق بذات المسألة الضريبية المحددة .فإنه يجوز،               •"
                  },
                  {
                    "line": 24,
                    "text": "على سبيل المثال ،لمسجل أن يتقدم بطلب توضيح واحد لتغطية معاملة كل من ضريبة القيمة المضافة وضريبة الشركات"
                  },
                  {
                    "line": 25,
                    "text": "لذات عملية إعادة هيكلة المجموعة .ومع ذلك ،إذا كان الطلب يتناول مسائل مختلفة ،مثل معاملة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 26,
                    "text": "لمزايا الموظفين ،وما إذا كانت أنشطة التوزيع تشكل أنشطة مؤهلة من منظور ضريبة الشركات ،فسيحتاج دافع الضريبة"
                  },
                  {
                    "line": 27,
                    "text": "إلى تقديم طلبي توضيح منفصلين."
                  },
                  {
                    "line": 28,
                    "text": "15                                                                     التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 35770,
    "output_tokens": 90,
    "total_tokens": 35860,
    "provider_total_tokens": 35860,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33472,
    "cache_write_input_tokens": 2297
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.944476509001106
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZVvOavAKa202ocynsA97pq",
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
        "inputTokens": 2297,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33472,
    "cacheReadInputTokens": 33472,
    "cacheWriteInputTokenCount": 2297,
    "cacheWriteInputTokens": 2297,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 35860
  },
  "metrics": {
    "latencyMs": 1499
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZVvOavAKa202ocynsA97pq",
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
          "toolUseId": "tooluse_ZVvOavAKa202ocynsA97pq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 17,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "في حال كان طلب التوضيح يتعلق بعملية إدارية ،على سبيل المثال ،عملية تعديل بيانات التسجيل الضريبي ل ُمقدّم الطلب،        •"
                  },
                  {
                    "line": 2,
                    "text": "أو كيفية إجراء اختيارات معينة ،أو كيفية التقدم بطلب للحصول على شهادة موطن ضريبي ،أو كيفية التقدم بطلب لإلعفاء"
                  },
                  {
                    "line": 3,
                    "text": "من الغرامات اإلدارية."
                  },
                  {
                    "line": 4,
                    "text": "في حال كان طلب التوضيح يتناول مسائل قد يكون لدى الهيئة شك بأنها قد ت ُش ّكل تخطيطا ً ضريبيا ً أو تجنبا ً ضريبيا ً أو   •"
                  },
                  {
                    "line": 5,
                    "text": "تهربا ً ضريبيا ً ،بما في ذلك تطبيق المادة ( )50من قانون ضريبة الشركات فيما يتعلق بالقواعد العا ّمة لمكافحة إساءة"
                  },
                  {
                    "line": 6,
                    "text": "االستخدام أو األحكام المماثلة بموجب اتفاقيات تجنب االزدواج الضريبي."
                  },
                  {
                    "line": 7,
                    "text": "في حالة الرفض ،لن يت ّم ر ّد رسوم طلب التوضيح ،ما لم تنطبق إحدى االستثناءات المنصوص عليها في القسم .6.1"
                  },
                  {
                    "line": 8,
                    "text": "16                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 36829,
    "output_tokens": 90,
    "total_tokens": 36919,
    "provider_total_tokens": 36919,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35769,
    "cache_write_input_tokens": 1059
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6622103370009427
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_tYRv3mSxtHOglIqLPWWgC2",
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
        "inputTokens": 1059,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35769,
    "cacheReadInputTokens": 35769,
    "cacheWriteInputTokenCount": 1059,
    "cacheWriteInputTokens": 1059,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 36919
  },
  "metrics": {
    "latencyMs": 1247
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_tYRv3mSxtHOglIqLPWWgC2",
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
          "toolUseId": "tooluse_tYRv3mSxtHOglIqLPWWgC2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 18,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".5عملية طلب التوضيح"
                  },
                  {
                    "line": 2,
                    "text": "يت ّم قبول طلبات التوضيح فقط من خالل منصة إمارات تاكس .ولتقديم الطلب ،يجب أن يكون لدى ُمقدّم الطلب حساب مستخدم."
                  },
                  {
                    "line": 3,
                    "text": "لمزيد من المعلومات حول عملية إنشاء حساب مستخدم ،يرجى الرجوع إلى دليل المستخدم \"التسجيل كمستخدم إلكتروني\""
                  },
                  {
                    "line": 4,
                    "text": "خاص بمنصة إمارات تاكس وال ُمتاح على موقع الهيئة اإللكتروني."
                  },
                  {
                    "line": 5,
                    "text": "ّ   ال"
                  },
                  {
                    "line": 6,
                    "text": "تقديم طلب توضيح         5.1"
                  },
                  {
                    "line": 7,
                    "text": "يمكن ل ُمقدّم الطلب أن يطلب توضيحا ً باللغة اإلنجليزية أو باللغة العربية .يت ّم إصدار التوضيحات بذات اللغة التي يت ّم تقديم طلب"
                  },
                  {
                    "line": 8,
                    "text": "التوضيح بها ،أي أنّه إذا ت ّم تقديم الطلب باللغة العربية ،فسيت ّم إصدار التوضيح باللغة العربية .لذلك ،من المهم أن يقرر ُمقدّم"
                  },
                  {
                    "line": 9,
                    "text": "الطلب ما إذا كان يفضل إصدار التوضيح باللغة العربية أو باللغة اإلنجليزية قبل بدء عملية طلب التوضيح."
                  },
                  {
                    "line": 10,
                    "text": "5.1.1استكمال نموذج طلب التوضيح"
                  },
                  {
                    "line": 11,
                    "text": "لتقديم طلب توضيح ،يجب على ُمقدّم الطلب اختيار خانة \"طلب توضيح ضريبي\" على موقع الهيئة اإللكتروني عبر الرابط"
                  },
                  {
                    "line": 12,
                    "text": "اآلتيhttps://tax.gov.ae/ar/services/tax.clarifications.request.aspx :"
                  },
                  {
                    "line": 13,
                    "text": "سيُطلب بعد ذلك من ُمقدّم الطلب تسجيل الدخول إلى حسابه الشخصي لمتابعة تقديم طلب التوضيح .في حال كان ُمقدّم الطلب"
                  },
                  {
                    "line": 14,
                    "text": "مسجالً بالفعل لنوع الضريبة ذي الصلة ،يتعين عليه اختيار خانة \"خاضع للضريبة\" في حسابه قبل متابعة تقديم طلب التوضيح."
                  },
                  {
                    "line": 15,
                    "text": "إذا لم يكن الشخص مسجالً لنوع الضريبة وكان شخصا ً مؤهالً (كما هو موضح في القسم  ،)4.1فيجب على الشخص إنشاء"
                  },
                  {
                    "line": 16,
                    "text": "حساب مستخدم على منصة إمارات تاكس للوصول إلى خدمة التوضيح."
                  },
                  {
                    "line": 17,
                    "text": "تجب تعبئة جميع الحقول اإللزامية في نموذج الطلب بتفاصيل كافية ،ويجب تحميل األدلة الداعمة اآلتية كجزء من الطلب:"
                  },
                  {
                    "line": 18,
                    "text": "خطاب توضيحي يصف الحقائق األساسية ،واالستفسار الفني الضريبي المحدد ،والتشريعات الضريبية ذات الصلة التي ت ّم                   •"
                  },
                  {
                    "line": 19,
                    "text": "النظر فيها ،والرأي الفني ل ُمقدّم الطلب باإلضافة إلى أي معاملة ضريبية بديلة."
                  },
                  {
                    "line": 20,
                    "text": "أدلة مستندية تتعلق بالطلب ،على سبيل المثال العقود والفواتير والمراسالت وما إلى ذلك.          •"
                  },
                  {
                    "line": 21,
                    "text": "أي مشورة ضريبية ت ّم تلقيها من أطراف ثالثة فيما يتعلق بالمسألة المحددة التي يت ّم طلب التوضيح بشأنها.        •"
                  },
                  {
                    "line": 22,
                    "text": "إذا كان طلب التوضيح يتعلق بأكثر من نوع ضريبة واحد ،فيجب تقديم كل ما سبق لكل نوع من أنواع الضرائب ذات الصلة"
                  },
                  {
                    "line": 23,
                    "text": "التي يتعلق بها التوضيح .يمكن تحميل المستندات بصيغة ملفات  Excelأو  JPEGأو  JPGأو  PDFأو  .PNGالحد"
                  },
                  {
                    "line": 24,
                    "text": "األقصى لحجم الملف الواحد هو ( )5ميجا بايت."
                  },
                  {
                    "line": 25,
                    "text": "17                                                                       التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 38932,
    "output_tokens": 90,
    "total_tokens": 39022,
    "provider_total_tokens": 39022,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36828,
    "cache_write_input_tokens": 2103
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6727950730000885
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_1DuB0B6qpsZUMfXLlTJtTH",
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
        "inputTokens": 2103,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36828,
    "cacheReadInputTokens": 36828,
    "cacheWriteInputTokenCount": 2103,
    "cacheWriteInputTokens": 2103,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 39022
  },
  "metrics": {
    "latencyMs": 1242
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_1DuB0B6qpsZUMfXLlTJtTH",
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
          "toolUseId": "tooluse_1DuB0B6qpsZUMfXLlTJtTH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 19,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.1.2رسوم طلب التوضيح"
                  },
                  {
                    "line": 2,
                    "text": "تبلغ رسوم تقديم طلب توضيح يتعلق بنوع ضريبة واحد  1500درهم لكل طلب .إذا كان طلب التوضيح يتعلق بأكثر من نوع"
                  },
                  {
                    "line": 3,
                    "text": "ضريبةّ ،"
                  },
                  {
                    "line": 4,
                    "text": "فإن الرسوم تبلغ  2250درهم لكل طلب 9.ال تكون هذه الرسوم قابلة لالسترداد ،باستثناء الحاالت المذكورة في قرار"
                  },
                  {
                    "line": 5,
                    "text": "الهيئة رقم ( )5لسنة ( 2024راجع القسم  6.1في هذا الشأن) .يمكن دفع الرسوم فقط من خالل منصة إمارات تاكس باستخدام"
                  },
                  {
                    "line": 6,
                    "text": "بطاقة مصرفية صالحة."
                  },
                  {
                    "line": 7,
                    "text": "5.1.3تقديم طلب التوضيح"
                  },
                  {
                    "line": 8,
                    "text": "يمكن ل ُمقدّم الطلب حفظ مسودات من الطلب .ومع ذلك ،يجب تقديم الطلب خالل ( )40يوم عمل من تاريخ بدء ُمقدّم الطلب"
                  },
                  {
                    "line": 9,
                    "text": "بعملية طلب التوضيح عبر منصة إمارات تاكس ،وإال فسيت ّم إغالق الطلب."
                  },
                  {
                    "line": 10,
                    "text": "بمجرد تقديم الطلب وسداد الرسوم ذات الصلة ،سيت ّم إصدار رقم مرجعي خاص لطلب التوضيح .يجب ذكر هذا الرقم المرجعي"
                  },
                  {
                    "line": 11,
                    "text": "باإلضافة إلى رقم التسجيل الضريبي ذي الصلة ،بحسب الحال ،في جميع المراسالت التي تت ّم مع الهيئة فيما يتعلق بطلب"
                  },
                  {
                    "line": 12,
                    "text": "التوضيح المحدد."
                  },
                  {
                    "line": 13,
                    "text": "ستُعامل الطلبات التي يت ّم استالمها بعد الساعة ( )3مسا ًء في أي يوم عمل ،على أنه ت ّم استالمها في يوم العمل التالي .فعلى"
                  },
                  {
                    "line": 14,
                    "text": "سبيل المثال ،إذا ت ّم استالم طلب في الساعة ( )3:30مسا ًء يوم الجمعة ،فسيُعتبر أنه تم استالم الطلب يوم اإلثنين التالي ،على"
                  },
                  {
                    "line": 15,
                    "text": "افتراض أن يوم اإلثنين ليس عطلة اتحادية."
                  },
                  {
                    "line": 16,
                    "text": "5.1.4سحب طلب التوضيح"
                  },
                  {
                    "line": 17,
                    "text": "صة بهم ،ولكن ال يت ّم ر ّد رسوم طلب التوضيح ما لم يت ّم سحب الطلب خالل"
                  },
                  {
                    "line": 18,
                    "text": "يُسمح ل ُمقدّمي الطلبات سحب طلبات التوضيح الخا ّ"
                  },
                  {
                    "line": 19,
                    "text": "يومي عمل من تاريخ تقديمه10."
                  },
                  {
                    "line": 20,
                    "text": "التحقق من األهلية           5.2"
                  },
                  {
                    "line": 21,
                    "text": "ستقوم الهيئة بمراجعة طلب التوضيح لتحديد ما إذا كان ُمقدّم الطلب مؤهالً لتقديم طلب التوضيح ،وأنه ال تنطبق أي من أسباب"
                  },
                  {
                    "line": 22,
                    "text": "الرفض المذكورة في القسم  .4.3ستنظر الهيئة أيضا ً فيما إذا كانت تنطبق أي من أسباب الرفض المذكورة في القسم  ،4.4وما"
                  },
                  {
                    "line": 23,
                    "text": "9قرار مجلس الوزراء رقم ( )65لسنة .2020"
                  },
                  {
                    "line": 24,
                    "text": "10البند ( )1من المادة ( )2من قرار الهيئة رقم ( )5لسنة .2024"
                  },
                  {
                    "line": 25,
                    "text": "18                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 40816,
    "output_tokens": 90,
    "total_tokens": 40906,
    "provider_total_tokens": 40906,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38931,
    "cache_write_input_tokens": 1884
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5653682070005743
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_yNehLQkRteqk9SY4DG3EHf",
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
        "inputTokens": 1884,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38931,
    "cacheReadInputTokens": 38931,
    "cacheWriteInputTokenCount": 1884,
    "cacheWriteInputTokens": 1884,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 40906
  },
  "metrics": {
    "latencyMs": 1116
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_yNehLQkRteqk9SY4DG3EHf",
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
          "toolUseId": "tooluse_yNehLQkRteqk9SY4DG3EHf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 20,
                "total_lines": 17,
                "start_line": 1,
                "end_line": 17,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إذا كان طلب التوضيح سيت ّم رفضه أو قبوله .سيت ّم إخطار ُمقدّم الطلب في حال رفض طلب التوضيح ،مع بيان أسباب هذا"
                  },
                  {
                    "line": 2,
                    "text": "الرفض."
                  },
                  {
                    "line": 3,
                    "text": "في حال قبول طلب التوضيح ،يجوز للهيئة طلب معلومات إضافية .وفي حال طلب معلومات إضافية ،يتعين على ُمقدّم الطلب"
                  },
                  {
                    "line": 4,
                    "text": "تقديم المعلومات المطلوبة خالل ( )40يوم عمل من تاريخ طلب المعلومات .إذا لم يقم ُمقدّم الطلب بتقديم المعلومات المطلوبة"
                  },
                  {
                    "line": 5,
                    "text": "خالل هذه الفترة ،فسيتم رفض طلب التوضيح11."
                  },
                  {
                    "line": 6,
                    "text": "ّ"
                  },
                  {
                    "line": 7,
                    "text": "إصدار التوضيحات            5.3"
                  },
                  {
                    "line": 8,
                    "text": "يت ّم إصدار التوضيحات إما باللغة العربية أو باللغة اإلنجليزية ،حسب ما يفضله ُمقدّم الطلب .إذا ت ّم تقديم طلب التوضيح باللغة"
                  },
                  {
                    "line": 9,
                    "text": "العربية ،سيت ّم إصدار التوضيح باللغة العربية أيضا ً ،بينما سيت ّم إصدار التوضيح باللغة اإلنجليزية إذا ت ّم تقديم طلب التوضيح"
                  },
                  {
                    "line": 10,
                    "text": "باللغة اإلنجليزية."
                  },
                  {
                    "line": 11,
                    "text": "في حالة طلبات التوضيح المتعلقة بأكثر من نوع ضريبة ،سيت ّم إصدار توضيحات منفصلة لكل نوع ضريبة يشمله الطلب."
                  },
                  {
                    "line": 12,
                    "text": "سيت ّم إصدار التوضيحات خالل ( )60يوم عمل من تاريخ استالم الطلب .في حال ت ّم طلب معلومات إضافية ،سيت ّم إصدار"
                  },
                  {
                    "line": 13,
                    "text": "التوضيح خالل ( )60يوم عمل من تاريخ استالم المعلومات اإلضافية."
                  },
                  {
                    "line": 14,
                    "text": "في حالة المسائل الضريبية المعقدة ،على سبيل المثال عندما يتعين استشارة جهات معنية أخرى ،يجوز للهيئة طلب تمديد مهلة"
                  },
                  {
                    "line": 15,
                    "text": "إصدار التوضيح ذي الصلة."
                  },
                  {
                    "line": 16,
                    "text": "11قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 17,
                    "text": "19                                                                      التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 42265,
    "output_tokens": 90,
    "total_tokens": 42355,
    "provider_total_tokens": 42355,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40815,
    "cache_write_input_tokens": 1449
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4317659700009244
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_bmhyfqL27lpcqufK7C0FBc",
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
        "inputTokens": 1449,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40815,
    "cacheReadInputTokens": 40815,
    "cacheWriteInputTokenCount": 1449,
    "cacheWriteInputTokens": 1449,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 42355
  },
  "metrics": {
    "latencyMs": 1203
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_bmhyfqL27lpcqufK7C0FBc",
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
          "toolUseId": "tooluse_bmhyfqL27lpcqufK7C0FBc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 21,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".6أمور أخرى متعلقة بالتوضيحات"
                  },
                  {
                    "line": 2,
                    "text": "ر ّد رسوم التوضيح           6.1"
                  },
                  {
                    "line": 3,
                    "text": "للهيئة ر ّد الرسم المدفوع عن طلب التوضيح المتعلق بنوع ضريبة واحد أو أكثر ،وذلك إذا قررت عدم إصدار التوضيح بشرط"
                  },
                  {
                    "line": 4,
                    "text": "تحقق أي من الحاالت اآلتية12:"
                  },
                  {
                    "line": 5,
                    "text": "سحب ُمقدّم الطلب طلب التوضيح خالل يومي عمل من تاريخ تقديمه.                           •"
                  },
                  {
                    "line": 6,
                    "text": "إذا كان ُمقدّم الطلب غير مسجل لضريبة الشركات ،وكان طلب التوضيح يتعلق بمسألة ضريبية أخرى خالف التسجيل.                                       •"
                  },
                  {
                    "line": 7,
                    "text": "إذا كان ُمقدّم الطلب يخضع للتدقيق الضريبي من قبل الهيئة في وقت تقديمه طلب التوضيح.                             •"
                  },
                  {
                    "line": 8,
                    "text": "إذا كان طلب التوضيح يتعلق باإلجراءات الواجب تطبيقها نتيجة قرار صادر عن الهيئة.                             •"
                  },
                  {
                    "line": 9,
                    "text": "إذا كان طلب التوضيح مكررا ً لطلب آخر ت ّم تقديمه من قبل ذات ُمقدّم الطلب ويتناول ذات الموضوع ويتضمن ذات                                       •"
                  },
                  {
                    "line": 10,
                    "text": "المستندات ،وكانت الهيئة تعمل بالفعل على الطلب اآلخر ال ُمقدّم."
                  },
                  {
                    "line": 11,
                    "text": "إذا كان طلب التوضيح متعلقا ً بموضوع تقوم الهيئة بالتنسيق مع وزارة المالية بشأنه لتعديل التشريعات الضريبية المنظمة                             •"
                  },
                  {
                    "line": 12,
                    "text": "لها 13.في هذه الحالة ،يجوز لمقدّم الطلب تقديم طلب التوضيح مرة أخرى بعد تعديل التشريعات الضريبية ،شريطة أن ال"
                  },
                  {
                    "line": 13,
                    "text": "تزال هناك مسألة يحيط بها الشك."
                  },
                  {
                    "line": 14,
                    "text": "في الحاالت المذكورة أعاله ،سيتم ر ّد رسوم التوضيح تلقائياً ،أي أنه ال يتعين على مقدّم الطلب تقديم طلب استرداد منفصل."
                  },
                  {
                    "line": 15,
                    "text": "في أي حالة أخرى ،على سبيل المثال ،إذا ت ّم تقديم طلب توضيح بشأن مسألة سبق توضيحها بالفعل في توضيح عا ّم أو دليل"
                  },
                  {
                    "line": 16,
                    "text": "إرشادي ،أو إذا ت ّم سحب الطلب بعد مضي أكثر من يومي عمل ،فلن يت ّم رد رسوم طلب التوضيح إلى ُمقدّم الطلب."
                  },
                  {
                    "line": 17,
                    "text": "قيمة رسوم طلب التوضيح التي سيتم ردها"
                  },
                  {
                    "line": 18,
                    "text": "يت ّم تحديد مبلغ استرداد الرسوم بنا ًء على عدد أنواع الضرائب التي يشملها طلب التوضيح .وإذا انطبقت أي من الحاالت المذكورة"
                  },
                  {
                    "line": 19,
                    "text": "أعاله ،فسيكون مبلغ الرسوم التي سيتم ردها كما يأتي:"
                  },
                  {
                    "line": 20,
                    "text": "إذا كان طلب التوضيح متعلق بضريبة واحدة ،فسيتم رد مبلغ رسم الخدمة البالغ  1500درهم بالكامل14."
                  },
                  {
                    "line": 21,
                    "text": "ّ                                                                •"
                  },
                  {
                    "line": 22,
                    "text": "12البند ( )1من المادة ( )1من قرار الهيئة رقم ( )5لسنة .2024"
                  },
                  {
                    "line": 23,
                    "text": "13المادة ( )2من قرار الهيئة رقم ( )5لسنة .2024"
                  },
                  {
                    "line": 24,
                    "text": "14الفقرة (أ) من البند ( )2من المادة ( )1من قرار الهيئة رقم ( )5لسنة  2024بقراءة متزامنة مع قرار مجلس الوزراء رقم ( )65لسنة .2020"
                  },
                  {
                    "line": 25,
                    "text": "20                                                                                التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 44293,
    "output_tokens": 90,
    "total_tokens": 44383,
    "provider_total_tokens": 44383,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42264,
    "cache_write_input_tokens": 2028
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5851913370006514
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_K9yaCHTHFsKOhnkNrCV9g0",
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
        "inputTokens": 2028,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42264,
    "cacheReadInputTokens": 42264,
    "cacheWriteInputTokenCount": 2028,
    "cacheWriteInputTokens": 2028,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 44383
  },
  "metrics": {
    "latencyMs": 1154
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_K9yaCHTHFsKOhnkNrCV9g0",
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
          "toolUseId": "tooluse_K9yaCHTHFsKOhnkNrCV9g0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 22,
                "total_lines": 17,
                "start_line": 1,
                "end_line": 17,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إذا كان طلب التوضيح متعلق بأكثر من ضريبة ولن تقوم الهيئة بإصدار أي توضيح بشأن هذا الطلب ،فسيت ّم رد مبلغ رسم                                 •"
                  },
                  {
                    "line": 2,
                    "text": "الخدمة البالغ ( 2250درهم) بالكامل15."
                  },
                  {
                    "line": 3,
                    "text": "صا ً لضريبة واحدة ،فسيت ّم ر ّد مبلغ (750"
                  },
                  {
                    "line": 4,
                    "text": "إذا كان طلب التوضيح متعلق بأكثر من ضريبة وأصدرت الهيئة توضيحا ً خا ّ                                 •"
                  },
                  {
                    "line": 5,
                    "text": "خاص يتعلق بأكثر من ضريبة واحدة ( 2250درهم) ورسم خدمة"
                  },
                  {
                    "line": 6,
                    "text": "ّ   درهم) فقط ،أي الفارق بين رسم خدمة طلب توضيح"
                  },
                  {
                    "line": 7,
                    "text": "خاص يتعلق بضريبة واحدة ( 1500درهم)16."
                  },
                  {
                    "line": 8,
                    "text": "ّ   طلب توضيح"
                  },
                  {
                    "line": 9,
                    "text": "إذا كان طلب التوضيح يتعلق بأكثر من نوعين من أنواع الضرائب ،وقامت الهيئة بإصدار توضيحين ،فلن يتم رد رسم الخدمة."
                  },
                  {
                    "line": 10,
                    "text": "عدم الموافقة على التوضيح الصادر                 6.2"
                  },
                  {
                    "line": 11,
                    "text": "ال يُعتبر التوضيح قرارا ً صادرا ً عن الهيئة .وبالتالي ،فهو ال يخضع إلجراءات تسوية النزاعات .ومن ث ّم ،ال يمكن ل ُمقدّم الطلب"
                  },
                  {
                    "line": 12,
                    "text": "التق ّدم بطلب إلعادة النظر في التوضيح الصادر أو مراجعته."
                  },
                  {
                    "line": 13,
                    "text": "مع ذلك ،يجوز ل ُمقدّم الطلب تقديم طلب توضيح جديد إذا كانت الظروف الواقعية تختلف بشكل جوهري ع ّما ت ّم تقديمه كجزء"
                  },
                  {
                    "line": 14,
                    "text": "من طلب التوضيح السابق ،أو في حال توفرت لدى مقدّم الطلب معلومات جديدة قد تغير نتيجة التوضيح."
                  },
                  {
                    "line": 15,
                    "text": "15الفقرة (ب) من البند ( )2من المادة ( )1من قرار الهيئة رقم ( )5لسنة  2024بقراءة متزامنة مع قرار مجلس الوزراء رقم ( )65لسنة .2020"
                  },
                  {
                    "line": 16,
                    "text": "16الفقرة (ج) من البند ( )2من المادة ( )1من قرار الهيئة رقم ( )5لسنة  2024بقراءة متزامنة مع قرار مجلس الوزراء رقم ( )65لسنة .2020"
                  },
                  {
                    "line": 17,
                    "text": "21                                                                               التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 45834,
    "output_tokens": 90,
    "total_tokens": 45924,
    "provider_total_tokens": 45924,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44292,
    "cache_write_input_tokens": 1541
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5705225649999193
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_b0MIMhovLXMM6hyh0bsYWf",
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
        "inputTokens": 1541,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44292,
    "cacheReadInputTokens": 44292,
    "cacheWriteInputTokenCount": 1541,
    "cacheWriteInputTokens": 1541,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 45924
  },
  "metrics": {
    "latencyMs": 1114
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_b0MIMhovLXMM6hyh0bsYWf",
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
          "toolUseId": "tooluse_b0MIMhovLXMM6hyh0bsYWf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 23,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".7أخطاء شائعة"
                  },
                  {
                    "line": 2,
                    "text": "حددت الهيئة األخطاء الشائعة اآلتية في طلبات التوضيح التي تم استالمها ،والتي أدّت إ ّما إلى رفض الطلب أو إلى طلب"
                  },
                  {
                    "line": 3,
                    "text": "معلومات إضافية:"
                  },
                  {
                    "line": 4,
                    "text": "تقديم طلبات التوضيح باسم شخص طبيعي في حين أن الطلب يتعلق بشخص اعتباري.               •"
                  },
                  {
                    "line": 5,
                    "text": "تقديم طلبات توضيح من قبل أعضاء في مجموعة ضريبية ،غير العضو الممثل (بالنسبة لضريبة القيمة المضافة) أو الشركة          •"
                  },
                  {
                    "line": 6,
                    "text": "األ ُ ّم (بالنسبة ضريبة الشركات) لتلك المجموعة الضريبية ،باستخدام حساب إمارات تاكس ورقم التسجيل الضريبي الخا ّ"
                  },
                  {
                    "line": 7,
                    "text": "صين"
                  },
                  {
                    "line": 8,
                    "text": "بالمجموعة الضريبية."
                  },
                  {
                    "line": 9,
                    "text": "تقديم طلبات التوضيح من قبل مستشارين ضريبيين أو أشخاص آخرين ليسوا وكال ًء ضريبيين ،نيابة عن دافع الضريبة.            •"
                  },
                  {
                    "line": 10,
                    "text": "عدم استكمال نماذج طلب التوضيح  -ال يكفي مجرد اإلشارة إلى خطاب مرفق ،أو ذكر أن السؤال ال ينطبق ،أو تكرار              •"
                  },
                  {
                    "line": 11,
                    "text": "ذات الردود في خانات مختلفة .تجب تعبئة جميع الخانات بتفاصيل كافية للسماح للهيئة بالرد على طلب التوضيح."
                  },
                  {
                    "line": 12,
                    "text": "عدم تقديم خطاب توضيحي (كما هو موضح بمزيد من التفصيل أدناه).            •"
                  },
                  {
                    "line": 13,
                    "text": "عدم كفاية المعلومات األساسية /المعلومات الداعمة المقدّمة.   •"
                  },
                  {
                    "line": 14,
                    "text": "وجود معلومات متضاربة بين نموذج طلب التوضيح والخطاب التوضيحي والمستندات الداعمة األخرى ،مثل العقود.              •"
                  },
                  {
                    "line": 15,
                    "text": "عدم القيام بتقديم تحليل فني ضريبي وتطبيق القانون الضريبي ،وكذلك عدم توضيح المعامالت الضريبية البديلة.        •"
                  },
                  {
                    "line": 16,
                    "text": "االستناد في طلبات التوضيح إلى قوانين ضريبية غير صادرة عن دولة اإلمارات ،مثل اتفاقيات دول مجلس التعاون الخليجي        •"
                  },
                  {
                    "line": 17,
                    "text": "أو قوانين ضريبية لدول أخرى."
                  },
                  {
                    "line": 18,
                    "text": "تقديم طلبات توضيح لطلب استثناءات إدارية أو إعادة نظر أو استرداد الضريبة أو اإلعفاء من غرامات إدارية أو لطلب          •"
                  },
                  {
                    "line": 19,
                    "text": "صة لتجاوز /عدم التقيد بأحكام القانون الضريبي."
                  },
                  {
                    "line": 20,
                    "text": "استثناءات خا ّ"
                  },
                  {
                    "line": 21,
                    "text": "تقديم طلبات توضيح فيما يتعلق بمسائل سبق للهيئة توضيحها في أدلة إرشادية أو توضيحات عامة أو توضيحات سابقة              •"
                  },
                  {
                    "line": 22,
                    "text": "صادرة لذات ُمقدّم الطلب بشأن ذات المسألة."
                  },
                  {
                    "line": 23,
                    "text": "طلبات التوضيح التي تطلب من الهيئة تأكيد ما إذا كان ُمقدّم الطلب قد طبّق المعاملة الضريبية الصحيحة ،دون تحديد         •"
                  },
                  {
                    "line": 24,
                    "text": "المسألة الضريبية التي يحيط بها الشك بشكل واضح."
                  },
                  {
                    "line": 25,
                    "text": "طلبات التوضيح التي تطلب من الهيئة تأكيد أهلية ُمقدّم الطلب لالستفادة من تسهيالت أو إعفاءات معينة ،أو التأكيد على     •"
                  },
                  {
                    "line": 26,
                    "text": "استيفاء مقدّم الطلب لشروط معينة ،دون تحديد المسألة الضريبية التي يحيط بها الشك بشكل واضح."
                  },
                  {
                    "line": 27,
                    "text": "22                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 47878,
    "output_tokens": 90,
    "total_tokens": 47968,
    "provider_total_tokens": 47968,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45833,
    "cache_write_input_tokens": 2044
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5380876810013433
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 24
            },
            "name": "read_document",
            "toolUseId": "tooluse_PSwoH5wchy2Br6Y2G0auex",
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
        "inputTokens": 2044,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45833,
    "cacheReadInputTokens": 45833,
    "cacheWriteInputTokenCount": 2044,
    "cacheWriteInputTokens": 2044,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 47968
  },
  "metrics": {
    "latencyMs": 1061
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 24
          },
          "name": "read_document",
          "toolUseId": "tooluse_PSwoH5wchy2Br6Y2G0auex",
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
          "toolUseId": "tooluse_PSwoH5wchy2Br6Y2G0auex",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 24,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الخطابات التوضيحية"
                  },
                  {
                    "line": 2,
                    "text": "يمكن ل ُمقدّمي الطلبات النظر في تنظيم خطابهم التوضيحي بحيث يتضمن الفقرات اآلتية لضمان تقديم جميع المعلومات ذات"
                  },
                  {
                    "line": 3,
                    "text": "الصلة كجزء من طلب التوضيح:"
                  },
                  {
                    "line": 4,
                    "text": "المعلومات األساسية      •"
                  },
                  {
                    "line": 5,
                    "text": "oيجب أن تكون المعلومات األساسية كاملة ،وتشمل جميع التفاصيل التي تحتاجها الهيئة لتحديد المعاملة الضريبية"
                  },
                  {
                    "line": 6,
                    "text": "المناسبة .ال ينبغي ذكر أي معلومات أساسية إضافية في تحليل المسألة الضريبية."
                  },
                  {
                    "line": 7,
                    "text": "ورد والمتلقي /ال ُمستلم بوضوح ،وما إذا"
                  },
                  {
                    "line": 8,
                    "text": "oيجب وصف المعاملة ذات الصلة بوضوح ،فعلى سبيل المثال يجب تحديد ال ُم ّ"
                  },
                  {
                    "line": 9,
                    "text": "كانت معاملة لمرة واحدة أو معاملة مستمرة بطبيعتها ،وما إذا كان الطلب يتعلق بمعاملة سابقة أو حالية أو مستقبلية."
                  },
                  {
                    "line": 10,
                    "text": "oيجب تقديم وصف وإشارة إلى المستندات الداعمة األخرى ،التي يت ّم تحميلها كجزء من طلب التوضيح ،لشرح عالقتها"
                  },
                  {
                    "line": 11,
                    "text": "بطلب التوضيح .وفي حالة االتفاقيات /العقود الطويلة ،تنبغي اإلشارة إلى البنود ذات الصلة للنظر فيها."
                  },
                  {
                    "line": 12,
                    "text": "الطلب     •"
                  },
                  {
                    "line": 13,
                    "text": "oيجب أن يكون الطلب واضحا ً وموجزا ً ،مع التركيز على المسألة الضريبية المحددة التي يطلب ُمقدّم الطلب توضيحا ً"
                  },
                  {
                    "line": 14,
                    "text": "بشأنها .وبالتالي ،يجب أن ال تكون األسئلة المطروحة عامة بطبيعتها ،على سبيل المثال االستفسار ع ّما إذا كان ُمق ّدم"
                  },
                  {
                    "line": 15,
                    "text": "الطلب يستوفي جميع الشروط المطلوبة لتطبيق معاملة ضريبية معينة."
                  },
                  {
                    "line": 16,
                    "text": "oإذا كان هناك أكثر من سؤال ،فيجب ترقيم األسئلة بوضوح وبنا ًء على المعلومات األساسية المطلوبة."
                  },
                  {
                    "line": 17,
                    "text": "oفي حال كان هناك اختالف بين السؤال /األسئلة المذكورة في كل من نموذج طلب التوضيح والخطاب التوضيحي،"
                  },
                  {
                    "line": 18,
                    "text": "فستقوم الهيئة باإلجابة عن السؤال /األسئلة المذكورة في نموذج طلب التوضيح."
                  },
                  {
                    "line": 19,
                    "text": "التشريعات واإلرشادات التي ت ّم النظر فيها    •"
                  },
                  {
                    "line": 20,
                    "text": "oيجب تحديد التشريعات الضريبية ذات الصلة التي ت ّم النظر فيها وكذلك المواد والبنود والفقرات التي تنطبق على"
                  },
                  {
                    "line": 21,
                    "text": "المسألة الضريبية."
                  },
                  {
                    "line": 22,
                    "text": "oتجب اإلشارة إلى أدلة الهيئة ذات الصلة أو التوضيحات العامة أو المستندات األخرى المنشورة من قبل الهيئة والتي"
                  },
                  {
                    "line": 23,
                    "text": "ت ّم النظر فيها قبل تقديم طلب التوضيح."
                  },
                  {
                    "line": 24,
                    "text": "تحليل المسألة والتقييم الفني   •"
                  },
                  {
                    "line": 25,
                    "text": "23                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 49732,
    "output_tokens": 90,
    "total_tokens": 49822,
    "provider_total_tokens": 49822,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47877,
    "cache_write_input_tokens": 1854
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6631262830014748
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_MDew3mpjkkW7Ia9yuQdsUr",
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
        "inputTokens": 1854,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47877,
    "cacheReadInputTokens": 47877,
    "cacheWriteInputTokenCount": 1854,
    "cacheWriteInputTokens": 1854,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 49822
  },
  "metrics": {
    "latencyMs": 1184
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_MDew3mpjkkW7Ia9yuQdsUr",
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
          "toolUseId": "tooluse_MDew3mpjkkW7Ia9yuQdsUr",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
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
                    "text": "oيجب تقديم تحليل فني ضريبي مفصل بنا ًء على المعلومات األساسية ال ُمقدّمة كجزء من طلب التوضيح والتشريعات"
                  },
                  {
                    "line": 2,
                    "text": "الضريبية المعمول بها في الدولة."
                  },
                  {
                    "line": 3,
                    "text": "oال ينبغي ذكر أي معلومات أساسية جديدة في هذا القسم."
                  },
                  {
                    "line": 4,
                    "text": "oبنا ًء على التحليل الفني الضريبي ،يجب على ُمقدّم الطلب أن يذكر استنتاجه بوضوح ،بمعنى أخر وجهة نظر ُمقدّم"
                  },
                  {
                    "line": 5,
                    "text": "الطلب بشأن المعاملة الضريبية الصحيحة للمسألة التي يحيط بها الشك."
                  },
                  {
                    "line": 6,
                    "text": "المعاملة الضريبية البديلة   •"
                  },
                  {
                    "line": 7,
                    "text": "أن التوضيحات تصدر فقط فيما يتعلق بالمسائل الضريبية التي يحيط بها الشك ،فهذا يعني ضمنا ً وجود"
                  },
                  {
                    "line": 8,
                    "text": "oنظرا ً إلى ّ"
                  },
                  {
                    "line": 9,
                    "text": "معاملة ضريبية بديلة للمسألة المحددة."
                  },
                  {
                    "line": 10,
                    "text": "صل ألي معاملة ضريبية بديلة أخرى ،وشرح سبب كون المعاملة"
                  },
                  {
                    "line": 11,
                    "text": "oفي هذا القسم ،يجب على ُمقدّم الطلب تقديم تحليل ُمف ّ"
                  },
                  {
                    "line": 12,
                    "text": "الضريبية البديلة أقل مالءمة من المعاملة الضريبية المقترحة من قبل ُمقدّم الطلب والمذكورة في القسم السابق."
                  },
                  {
                    "line": 13,
                    "text": "24                                                                  التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 50885,
    "output_tokens": 90,
    "total_tokens": 50975,
    "provider_total_tokens": 50975,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49731,
    "cache_write_input_tokens": 1153
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5879302590001316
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 26
            },
            "name": "read_document",
            "toolUseId": "tooluse_iOGrJf3lbwppnuUSp6x1sY",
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
        "inputTokens": 1153,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49731,
    "cacheReadInputTokens": 49731,
    "cacheWriteInputTokenCount": 1153,
    "cacheWriteInputTokens": 1153,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 50975
  },
  "metrics": {
    "latencyMs": 1149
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 26
          },
          "name": "read_document",
          "toolUseId": "tooluse_iOGrJf3lbwppnuUSp6x1sY",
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
          "toolUseId": "tooluse_iOGrJf3lbwppnuUSp6x1sY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 26,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".8التحديثات والتعديالت"
                  },
                  {
                    "line": 2,
                    "text": "التعديالت التي تمت            تاريخ التعديل"
                  },
                  {
                    "line": 3,
                    "text": "مراجعة الدليل بالكامل للتبسيط وتعديل المحتوى في ضوء التحديثات األخيرة.         •          ديسمبر 2022"
                  },
                  {
                    "line": 4,
                    "text": "إضافة القسم  7لتوضيح أن طلبات التوضيح ال تُش ّكل قرارا ً رسميا ً من الهيئة ،وبالتالي،   •"
                  },
                  {
                    "line": 5,
                    "text": "ال تخضع لعملية تسوية النازعات."
                  },
                  {
                    "line": 6,
                    "text": "مراجعة الدليل بالكامل للتبسيط وتعديل المحتوى في ضوء التحديثات األخيرة.         •           يونيو 2023"
                  },
                  {
                    "line": 7,
                    "text": "حذف اإلشارات إلى بوابة الخدمات اإللكترونية.       •"
                  },
                  {
                    "line": 8,
                    "text": "تحديث وصف الخانات في طلب التوضيح وفقا ً لمنصة إمارات تاكس.              •"
                  },
                  {
                    "line": 9,
                    "text": "إضافة قسم بشأن رسوم تقديم طلبات التوضيحات.          •"
                  },
                  {
                    "line": 10,
                    "text": "مراجعة الدليل بالكامل للتبسيط وتعديل المحتوى في ضوء التحديثات األخيرة.         •          نوفمبر 2024"
                  },
                  {
                    "line": 11,
                    "text": "إضافة معلومات بخصوص طلبات التوضيح لضريبة الشركات ،والتأكيد على أن                       •"
                  },
                  {
                    "line": 12,
                    "text": "األشخاص المسجلين لضريبة الشركات هم فقط من يمكنهم التقدم بطلبات التوضيح."
                  },
                  {
                    "line": 13,
                    "text": "إجراء تحديث لتضمين قراري الهيئة رقمي ( )4و( )5لسنة .2024              •"
                  },
                  {
                    "line": 14,
                    "text": "حذف حقول الوصف المتعلقة بتقديم الطلب عبر منصة إمارات تاكس.              •"
                  },
                  {
                    "line": 15,
                    "text": "إضافة قائمة باألخطاء الشائعة ونموذج الخطابات التوضيحية.         •"
                  },
                  {
                    "line": 16,
                    "text": "إضافة قائمة بالمصطلحات شائعة االستخدام.        •"
                  },
                  {
                    "line": 17,
                    "text": "إجراء تحديث لتضمين قرار الهيئة رقم ( )2لسنة  2025الذي يحدث قرار الهيئة رقم              •           يوليو 2025"
                  },
                  {
                    "line": 18,
                    "text": "( )5لسنة .2021"
                  },
                  {
                    "line": 19,
                    "text": "إضافة معلومات حول طلبات التوضيح المتعلقة بالركيزة الثانية (قواعد مكافحة تآكل            •"
                  },
                  {
                    "line": 20,
                    "text": "الوعاء الضريبي ونقل األرباح)."
                  },
                  {
                    "line": 21,
                    "text": "تحديث الفترة التي يت ّم خاللها إصدار التوضيحات.      •"
                  },
                  {
                    "line": 22,
                    "text": "تحديث قائمة أسباب رفض طلبات التوضيح للتمييز بين الحاالت التي سيت ّم فيها رفض            •"
                  },
                  {
                    "line": 23,
                    "text": "طلبات التوضيح والحاالت التي يجوز فيها رفض طلبات التوضيح."
                  },
                  {
                    "line": 24,
                    "text": "مراجعة الدليل بالكامل للتبسيط وتعديل المحتوى في ضوء التحديثات األخيرة.         •           يوليو 2026"
                  },
                  {
                    "line": 25,
                    "text": "25                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 52591,
    "output_tokens": 90,
    "total_tokens": 52681,
    "provider_total_tokens": 52681,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50884,
    "cache_write_input_tokens": 1706
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8141483800009155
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 120,
              "page": 27
            },
            "name": "read_document",
            "toolUseId": "tooluse_eb6RlE249hPw2dInRQmHrB",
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
        "inputTokens": 1706,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50884,
    "cacheReadInputTokens": 50884,
    "cacheWriteInputTokenCount": 1706,
    "cacheWriteInputTokens": 1706,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 52681
  },
  "metrics": {
    "latencyMs": 1322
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 120,
            "page": 27
          },
          "name": "read_document",
          "toolUseId": "tooluse_eb6RlE249hPw2dInRQmHrB",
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
          "toolUseId": "tooluse_eb6RlE249hPw2dInRQmHrB",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 27,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إجراء تحديث لتضمين قرار الهيئة رقم ( )2لسنة  2026الذي يحدث قرار الهيئة رقم          •"
                  },
                  {
                    "line": 2,
                    "text": "( )5لسنة .2021"
                  },
                  {
                    "line": 3,
                    "text": "إضافة معلومات حول طلبات التوضيح المتعلقة بالضريبة التكميلية للركيزة الثانية.   •"
                  },
                  {
                    "line": 4,
                    "text": "26                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 53290,
    "output_tokens": 10216,
    "total_tokens": 63506,
    "provider_total_tokens": 63506,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52590,
    "cache_write_input_tokens": 699
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 101.22537743799876
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كامل محتوى الوثيقة. سأبدأ الآن بإعداد الملفين وحفظهما."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "private-clarification-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n**المرجع:** دليل التوضيحات الخاصة TPGPC1 — يوليو 2026  \\n**الهيئة الاتحادية للضرائب (FTA)**\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص مستند رسمي **مختوم وموقّع** من المدير العام للهيئة الاتحادية للضرائب أو من ينوب عنه، يُصدَر ردًّا على طلب شخص محدد بشأن **المعاملة الضريبية لمعاملات محددة**. يعتمد ردّ الهيئة حصرًا على المعلومات والمستندات التي يقدمها مقدّم الطلب؛ ولن تتحقق الهيئة من صحة الحقائق، لكنها قد تطلب معلومات إضافية عند الحاجة.\\n\\n> **المصدر:** [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n---\\n\\n## 2. التركيز على مجموعة ضريبة القيمة المضافة\\n\\n### 2.1 مَن يتقدم؟\\n\\nفي حالة **المجموعة الضريبية لضريبة القيمة المضافة**، يحق **فقط للعضو الممثل** لتلك المجموعة تقديم طلب التوضيح. لا يجوز لأي عضو آخر في المجموعة التقدم بالطلب.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.2 بأيّ حساب ورقم تسجيل؟\\n\\nيجب تقديم الطلب **من خلال حساب المجموعة الضريبية على منصة إمارات تاكس** وباستخدام **رقم تسجيلها الضريبي الخاص بالمجموعة**. لا يُسمح بالتقديم من خلال:\\n- حساب العضو الممثل الشخصي، أو\\n- رقم تسجيله الضريبي الفردي، أو\\n- حساب أو رقم تسجيل أي عضو آخر في المجموعة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.3 هل يشترط التسجيل؟\\n\\nلضريبة القيمة المضافة والضريبة الانتقائية: لا يُشترط أن يكون مقدّم الطلب مسجلًا لنوع الضريبة، **شريطة أن تكون المسألة مؤهلة** وفق القسم 4.2 من الدليل.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 2.4 حالة التشابك بين مجموعتَي ضريبة القيمة المضافة وضريبة الشركات\\n\\n- لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في تلك المجموعة، **ما لم يكونوا جميعًا ضمن ذات مجموعة ضريبة الشركات** وكان مقدّم الطلب هو الشركة الأمّ لها أيضًا.\\n- العكس صحيح بالمثل: لا يجوز للعضو الممثل لمجموعة ضريبة الشركات التقدم بطلب توضيح لضريبة القيمة المضافة **إلا إن كانوا ضمن ذات مجموعة ضريبة القيمة المضافة** وكان مقدّم الطلب هو العضو الممثل لها.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n---\\n\\n## 3. المسائل المؤهلة\\n\\nيجوز لمقدّم الطلب المؤهل التقدم بطلب التوضيح فقط عند توافر **مسألة ضريبية محددة يحيط بها الشك**، مع استيفاء الشروط التالية:\\n\\n1. أن يتعلق الطلب بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة — **لا** الإعفاء منها.\\n2. أن يُشير الطلب بوضوح إلى **نوع الضريبة** ذي الصلة.\\n3. أن يتعلق بالتشريعات الضريبية كما تنطبق على **حقائق وظروف مقدّم الطلب تحديدًا** — لا على طرف ثالث.\\n4. أن يتضمن **جميع المعلومات ذات الصلة** التي تحتاجها الهيئة لاتخاذ قرار بشأن المعاملة الضريبية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض حتمي (يتعيّن على الهيئة الرفض)\\n\\n#### أ) مقدّم الطلب غير مؤهل — حالات الرفض الحتمي:\\n- تقديم الطلب من شخص يمثّل المقدّم دون تقديم إثبات التفويض.\\n- وكيل ضريبي أو ممثل قانوني لا يذكر تفاصيل دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي **غير مسجّل** لدى الهيئة لنوع الضريبة المعنية.\\n- شخص غير مسجل لضريبة الشركات (إلا إن كان الطلب يتعلق بالتسجيل أو كان شخصًا معفى).\\n- شخص طبيعي يتقدم بطلب يتعلق بشخص اعتباري.\\n- عضو في المجموعة الضريبية **غير العضو الممثل/الشركة الأم**، إن تقدم من حساب المجموعة ورقم تسجيلها.\\n- مستشار ضريبي أو أي شخص آخر ليس وكيلًا ضريبيًا مسجلًا أو ممثلًا قانونيًا.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L16-L27], [AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) الموضوعات خارج نطاق التوضيح — رفض حتمي:\\n- الاستثناءات الإدارية.\\n- غرامات إدارية — طلبات التقسيط والإعفاء منها.\\n- اتفاقيات التسعير المسبق (بأنواعها غير المتاحة حاليًا).\\n- تجزئة ضريبة المدخلات.\\n- شهادات النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- الحد الأدنى للضريبة التكميلية المحلية المؤهلة (ما عدا التسجيل، وسيُعلَن عن تاريخ قبول باقي الطلبات في الربع الرابع من 2026).\\n- إعادة النظر ومراجعة التقييم.\\n- إصدار شهادة الموطن الضريبي (إلا إن كان الطلب حول الأهلية للحصول عليها).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29], [AE-PRIVATE-CLARIFICATIONS#p14:L1-L10]\\n\\n#### ج) عدم الرد على طلب معلومات إضافية:\\nإذا طلبت الهيئة معلومات أو مستندات إضافية ولم يقدمها مقدّم الطلب خلال **40 يوم عمل** من تاريخ إرسال الطلب، يُرفض الطلب وجوبًا.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 4.2 رفض جوازي (قد ترفض الهيئة)\\n\\n#### أ) طلبات غير مكتملة أو غير صحيحة:\\n- غياب المعلومات ذات الصلة بالمسألة.\\n- غياب التحليل الفني الضريبي الكافي مع الإشارات إلى النصوص القانونية.\\n- **غياب معاملة ضريبية بديلة** — إذ قد يدل ذلك على أن المسألة ليست حقيقية أو أن المقدّم يسعى فقط إلى تأكيد موقفه.\\n- غياب المستندات الداعمة (عقود، فواتير، مشورة ضريبية...).\\n- حقول غير مكتملة في النموذج.\\n- تناقض بين النموذج والمستندات المرفقة.\\n- ارتباط الطلب بنوع ضريبي خاطئ.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25], [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) لا توجد مسألة حقيقية يحيط بها الشك:\\n- المسألة تمت تغطيتها بالفعل في دليل إرشادي أو توضيح عام.\\n- سبق إصدار توضيح بشأن نفس المسألة لنفس المقدّم.\\n- المقدّم يسعى فقط للتأكيد على موقفه أو حالته الضريبية (مثل: تأكيد الأهلية للمنطقة الحرة، أو الجهة الحكومية، أو الجهة الخيرية).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\n#### ج) حالات التدقيق والتقييم:\\n- صدر تقييم ضريبي بشأن ذات المسألة مسبقًا.\\n- المقدّم يخضع لتدقيق أو تقييم أو تفتيش ضريبي وكان الطلب متعلقًا بموضوع التدقيق ذاته.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات أخرى:\\n- السيناريو افتراضي لم يُنظر فيه بجدية.\\n- الطلب يسعى للحصول على مشورة ضريبية (لا توضيح).\\n- التأكيد على مسألة واقعية لا يمكن إثباتها إلا بتدقيق ضريبي.\\n- تأكيد استيفاء معيار السعر المحايد بين أطراف مرتبطة.\\n- الطلب يتعلق بأكثر من ضريبة لكن لا تجمع بينها ذات المسألة الضريبية (يُقدَّم طلبان منفصلان).\\n- الطلب يتعلق بعملية إدارية محضة.\\n- الطلب يتضمن ما قد يُشكّل تخطيطًا أو تجنبًا أو تهربًا ضريبيًا.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27], [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\n**ملاحظة:** في حالة الرفض لا تُردّ الرسوم **إلا** إذا انطبقت إحدى الاستثناءات الواردة في القسم 6.1 من الدليل. > [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 5. الرسوم\\n\\n### 5.1 رسوم طلب التوضيح\\n\\n| الحالة | الرسوم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة **واحد** | **1 500 درهم** لكل طلب |\\n| طلب يتعلق **بأكثر من نوع ضريبة** | **2 250 درهم** لكل طلب |\\n\\nالرسوم **غير قابلة للاسترداد** إلا في الحالات الاستثنائية المنصوص عليها (انظر القسم 6). تُسدَّد الرسوم عبر منصة إمارات تاكس باستخدام بطاقة مصرفية صالحة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 5.2 الفارق عند تعدد الضرائب\\n\\n- إذا كان الطلب يغطي **أكثر من ضريبة**، تصدر الهيئة **توضيحات منفصلة لكل نوع ضريبة**.\\n- الرسم الإجمالي 2 250 درهم، أي **750 درهمًا إضافيًا** مقارنة بالضريبة الواحدة (فارق: 2 250 − 1 500 = 750 درهمًا).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11], [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4]\\n\\n---\\n\\n## 6. ردّ الرسوم عند سحب الطلب أو عدم الإصدار\\n\\n### 6.1 الحالات التي يجوز فيها ردّ الرسوم تلقائيًا\\n\\nتُردّ الرسوم **تلقائيًا** (دون حاجة لطلب استرداد منفصل) إذا قررت الهيئة عدم إصدار التوضيح في أيٍّ من الحالات التالية:\\n\\n1. **سحب الطلب خلال يومَي عمل** من تاريخ تقديمه.\\n2. مقدّم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسألة أخرى غير التسجيل.\\n3. مقدّم الطلب يخضع لتدقيق ضريبي وقت التقديم.\\n4. الطلب يتعلق بإجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة.\\n5. الطلب مكرَّر لطلب آخر مقدَّم من ذات المقدّم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه.\\n6. الطلب يتعلق بموضوع تنسّق الهيئة بشأنه مع وزارة المالية لتعديل التشريعات الضريبية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L2-L14]\\n\\n**نافذة السحب مع استرداد الرسوم:** لا تتجاوز **يومَي عمل** من تاريخ التقديم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 6.2 مبلغ الاسترداد حسب نوع الطلب\\n\\n| الحالة | المبلغ المُستردّ |\\n|---|---|\\n| طلب ضريبة واحدة — لم يُصدَر أي توضيح | **1 500 درهم** كاملة |\\n| طلب أكثر من ضريبة — لم يُصدَر **أي** توضيح | **2 250 درهمًا** كاملة |\\n| طلب أكثر من ضريبة — صدر توضيح لضريبة واحدة فقط | **750 درهمًا** فقط (الفارق بين 2 250 و 1 500) |\\n| طلب أكثر من نوعَين — صدر توضيحان | **لا يُردّ شيء** |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L17-L21], [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n**في أي حالة أخرى** (مثل رفض طلب بشأن مسألة سبق توضيحها، أو سحب بعد يومَي عمل) **لا تُردّ الرسوم**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 7. حدود الاعتماد على التوضيح الصادر\\n\\n### 7.1 القيود الجوهرية\\n\\n- التوضيح **ليس قرارًا رسميًا** من الهيئة، وبالتالي لا يخضع لإجراءات تسوية النزاعات ولا يجوز طلب إعادة النظر فيه.\\n- ينطبق التوضيح **حصرًا** على مقدّم الطلب المحدد، في شأن الأسئلة المحددة، وعلى الحقائق المقدَّمة، ولنوع الضريبة المحدد. لا يجوز استخدامه من قبل أي شخص آخر.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L15-L18], [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\n### 7.2 متى يبطل التوضيح من أساسه؟\\n\\n1. إذا كانت الحقائق المذكورة في الطلب (أو التي قُدِّمت لاحقًا) **مختلفة عن المعاملة التي نُفِّذت فعليًا**.\\n2. إذا وُجد **احتيال أو تحريف أو إخفاء حقيقة جوهرية**.\\n3. إذا لم يُستوفَ أو يُنفَّذ أي شرط أو افتراض نصّ عليه التوضيح.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 7.3 متى يتوقف العمل بالتوضيح (دون بطلان من الأساس)؟\\n\\n- إذا أُلغي أو عُدِّل نص التشريع الضريبي الذي بُني عليه التوضيح.\\n- إذا أصدرت الهيئة لاحقًا توضيحًا عامًا أو دليلًا إرشاديًا حول ذات الموضوع **يتضمن موقفًا معدَّلًا**.\\n\\nفي هذه الحالات، **لا تلتزم الهيئة بإخطار مقدّم الطلب أو نشر إشعار** بالسحب أو التعديل. وتقع على مقدّم الطلب **مسؤولية متابعة التغييرات** في القوانين والإرشادات على الموقع الإلكتروني للهيئة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26], [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n**ملاحظة حول الإعلان اللاحق:** لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل أن أي إعلان لاحق قد صدر أو نفد بعد ذلك التاريخ.\\n\\n### 7.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة سحب التوضيح في أي وقت. في هذه الحالة، **يجوز لمقدّم الطلب الاعتماد على التوضيح حتى تاريخ سريان السحب فقط**. إذا أصدرت الهيئة توضيحًا لاحقًا لنفس المقدّم حول ذات الموضوع، يحلّ التوضيح الجديد محل القديم اعتبارًا من التاريخ المحدد في الجديد.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n---\\n\\n## 8. عملية تقديم الطلب خطوة بخطوة\\n\\n### 8.1 قناة التقديم\\n\\nتُقبَل الطلبات **حصرًا عبر منصة إمارات تاكس**. يجب أن يكون للمقدّم حساب مستخدم على المنصة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 8.2 لغة الطلب والتوضيح\\n\\nيمكن تقديم الطلب بالعربية أو الإنجليزية. **يصدر التوضيح بذات لغة الطلب** — فإن قُدِّم بالعربية صدر التوضيح عربيًا، وإن قُدِّم بالإنجليزية صدر إنجليزيًا. لذا يجب اختيار اللغة قبل بدء العملية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 8.3 محتوى النموذج والمستندات المطلوبة\\n\\nيجب تعبئة جميع الحقول الإلزامية كاملة، ورفع المستندات التالية:\\n\\n1. **خطاب توضيحي** يصف: الحقائق الأساسية، الاستفسار الفني المحدد، التشريعات الضريبية ذات الصلة، **رأي المقدّم الفني**، وأي معاملة ضريبية بديلة.\\n2. **أدلة مستندية** (عقود، فواتير، مراسلات...).\\n3. أي **مشورة ضريبية** مستلمة من أطراف ثالثة.\\n\\nإذا غطّى الطلب أكثر من ضريبة، يُقدَّم ما سبق **لكل نوع ضريبة** على حدة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 8.4 صيغ الملفات وحجمها\\n\\nيمكن رفع المستندات بصيغ: **Excel، JPEG، JPG، PDF، PNG**. الحد الأقصى لحجم الملف الواحد: **5 ميجابايت**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 8.5 مهلة استكمال المسودة\\n\\nيجب **تقديم الطلب خلال 40 يوم عمل** من تاريخ بدء عملية الطلب على المنصة (يمكن الحفظ كمسودة في تلك الفترة). بعد انتهاء هذه المهلة يُغلَق الطلب.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 8.6 وقت الاستلام\\n\\nالطلبات المستلمة بعد الساعة 3:00 مساءً في أي يوم عمل تُعامَل كأنها استُلِمت في **يوم العمل التالي**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 9. مهل الردّ والإصدار\\n\\n| المرحلة | المهلة |\\n|---|---|\\n| إصدار التوضيح من تاريخ استلام الطلب | **60 يوم عمل** |\\n| إصدار التوضيح بعد استلام المعلومات الإضافية | **60 يوم عمل** من تاريخ استلامها |\\n| ردّ مقدّم الطلب على طلب معلومات إضافية | **40 يوم عمل** من تاريخ إرسال الطلب |\\n\\nفي المسائل المعقدة (التي تستلزم استشارة جهات أخرى)، **يجوز للهيئة طلب تمديد المهلة**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 10. أخطاء شائعة يجب تجنّبها\\n\\n1. تقديم الطلب باسم شخص طبيعي في حين يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل (لضريبة القيمة المضافة) أو الشركة الأم (لضريبة الشركات) باستخدام حساب المجموعة ورقم تسجيلها.\\n3. التقديم من مستشار ضريبي ليس وكيلًا ضريبيًا مسجلًا.\\n4. عدم استكمال النموذج بالكامل.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات غير كافية أو متضاربة بين النموذج والخطاب والمستندات.\\n7. غياب التحليل الفني الضريبي والمعاملة البديلة.\\n8. الاستناد إلى قوانين ضريبية غير اتحادية (قوانين دول الخليج أو دول أخرى).\\n9. تقديم طلب لاستثناءات إدارية أو إعادة نظر أو استرداد ضريبة أو إعفاء من غرامات.\\n10. التقديم في مسائل سبق توضيحها للمقدّم ذاته.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p23:L1-L26]\\n\\n---\\n\\n## 11. هيكل الخطاب التوضيحي المقترح\\n\\nيُنصح بأن يتضمن الخطاب التوضيحي الأقسام التالية:\\n\\n1. **المعلومات الأساسية** — وصف كامل ودقيق للمعاملة (المورّد، المتلقي، هل هي معاملة مرة واحدة أم مستمرة، وهل سابقة أم حالية أم مستقبلية).\\n2. **الطلب** — سؤال واضح وموجز يركز على المسألة الضريبية المحددة، مرقّم إن تعدد.\\n3. **التشريعات والإرشادات التي نُظر فيها** — نصوص قانونية ومواد وبنود وفقرات محددة، مع الإشارة إلى أدلة الهيئة ذات الصلة.\\n4. **التحليل الفني والتقييم** — تحليل مفصّل واستنتاج صريح بموقف مقدّم الطلب.\\n5. **المعاملة الضريبية البديلة** — تحليل البديل وشرح سبب كونه أقل ملاءمة.\\n\\nإذا تعارض السؤال في النموذج مع الخطاب، **تعتمد الهيئة النموذج**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p24:L1-L18], [AE-PRIVATE-CLARIFICATIONS#p25:L1-L12]\\n\\n---\\n\\n## 12. المعلومات المجهولة (غير مدعومة بأدلة كافية في الوثيقة)\\n\\nالعناصر التالية **لم يرد لها ذكر صريح** في الوثيقة المتاحة:\\n\\n| العنصر | الملاحظة |\\n|---|---|\\n| هوية مقدّم الطلب بالتفصيل | الوثيقة تحدد الفئات المؤهلة لكن لا تُفصّل آلية إثبات الهوية الذاتية |\\n| عضوية المجموعة الضريبية | الوثيقة تصف الشروط الإجرائية لكنها لا تحدد كيفية إثبات العضوية |\\n| الكيان المبلغ المعين المحلي | مُعرَّف في قائمة المصطلحات لكن تفاصيل التعيين تعود إلى التشريع وليس الوثيقة |\\n| الوقائع والمستندات المطلوبة لكل نوع معاملة | الوثيقة تصف المبدأ العام لكن لا تُدرج قوائم حصرية |\\n| نطاق الإعلانات المستقبلية للضريبة التكميلية | الوثيقة تشير إلى الربع الرابع من 2026 كموعد للإعلان لكن لا تؤكد مضمون الإعلان |\\n\\n---\\n\\n## 13. المراجع التشريعية الأساسية\\n\\n- قانون الإجراءات الضريبية: المرسوم بقانون اتحادي رقم (28) لسنة 2022\\n- قانون ضريبة القيمة المضافة: المرسوم بقانون اتحادي رقم (8) لسنة 2017\\n- قانون ضريبة الشركات: المرسوم بقانون اتحادي رقم (47) لسنة 2022\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم (5) لسنة 2021 (سياسة إصدار التوضيحات) — المحدَّث بقرار الهيئة رقم (2) لسنة 2026\\n- قرار الهيئة رقم (5) لسنة 2024 (ردّ رسوم التوضيحات)\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\n*هذا الإرشاد مستند إلى دليل التوضيحات الخاصة TPGPC1 الصادر في يوليو 2026. لا يُعدّ هذا الدليل نصًّا ملزمًا قانونًا ولا مشورة قانونية أو ضريبية، ويجب النظر في الظروف الخاصة بكل حالة على حدة.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L1-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L7-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L16-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L22-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9CkOrrhzWxI5ybzT6nTVxn",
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
        "inputTokens": 699,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52590,
    "cacheReadInputTokens": 52590,
    "cacheWriteInputTokenCount": 699,
    "cacheWriteInputTokens": 699,
    "inputTokens": 1,
    "outputTokens": 10216,
    "serverToolUsage": {},
    "totalTokens": 63506
  },
  "metrics": {
    "latencyMs": 100682
  }
}
```

### Model text, verbatim

لديّ الآن كامل محتوى الوثيقة. سأبدأ الآن بإعداد الملفين وحفظهما.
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
        "text": "لديّ الآن كامل محتوى الوثيقة. سأبدأ الآن بإعداد الملفين وحفظهما."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "private-clarification-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n**المرجع:** دليل التوضيحات الخاصة TPGPC1 — يوليو 2026  \\n**الهيئة الاتحادية للضرائب (FTA)**\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص مستند رسمي **مختوم وموقّع** من المدير العام للهيئة الاتحادية للضرائب أو من ينوب عنه، يُصدَر ردًّا على طلب شخص محدد بشأن **المعاملة الضريبية لمعاملات محددة**. يعتمد ردّ الهيئة حصرًا على المعلومات والمستندات التي يقدمها مقدّم الطلب؛ ولن تتحقق الهيئة من صحة الحقائق، لكنها قد تطلب معلومات إضافية عند الحاجة.\\n\\n> **المصدر:** [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n---\\n\\n## 2. التركيز على مجموعة ضريبة القيمة المضافة\\n\\n### 2.1 مَن يتقدم؟\\n\\nفي حالة **المجموعة الضريبية لضريبة القيمة المضافة**، يحق **فقط للعضو الممثل** لتلك المجموعة تقديم طلب التوضيح. لا يجوز لأي عضو آخر في المجموعة التقدم بالطلب.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.2 بأيّ حساب ورقم تسجيل؟\\n\\nيجب تقديم الطلب **من خلال حساب المجموعة الضريبية على منصة إمارات تاكس** وباستخدام **رقم تسجيلها الضريبي الخاص بالمجموعة**. لا يُسمح بالتقديم من خلال:\\n- حساب العضو الممثل الشخصي، أو\\n- رقم تسجيله الضريبي الفردي، أو\\n- حساب أو رقم تسجيل أي عضو آخر في المجموعة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.3 هل يشترط التسجيل؟\\n\\nلضريبة القيمة المضافة والضريبة الانتقائية: لا يُشترط أن يكون مقدّم الطلب مسجلًا لنوع الضريبة، **شريطة أن تكون المسألة مؤهلة** وفق القسم 4.2 من الدليل.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 2.4 حالة التشابك بين مجموعتَي ضريبة القيمة المضافة وضريبة الشركات\\n\\n- لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في تلك المجموعة، **ما لم يكونوا جميعًا ضمن ذات مجموعة ضريبة الشركات** وكان مقدّم الطلب هو الشركة الأمّ لها أيضًا.\\n- العكس صحيح بالمثل: لا يجوز للعضو الممثل لمجموعة ضريبة الشركات التقدم بطلب توضيح لضريبة القيمة المضافة **إلا إن كانوا ضمن ذات مجموعة ضريبة القيمة المضافة** وكان مقدّم الطلب هو العضو الممثل لها.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n---\\n\\n## 3. المسائل المؤهلة\\n\\nيجوز لمقدّم الطلب المؤهل التقدم بطلب التوضيح فقط عند توافر **مسألة ضريبية محددة يحيط بها الشك**، مع استيفاء الشروط التالية:\\n\\n1. أن يتعلق الطلب بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة — **لا** الإعفاء منها.\\n2. أن يُشير الطلب بوضوح إلى **نوع الضريبة** ذي الصلة.\\n3. أن يتعلق بالتشريعات الضريبية كما تنطبق على **حقائق وظروف مقدّم الطلب تحديدًا** — لا على طرف ثالث.\\n4. أن يتضمن **جميع المعلومات ذات الصلة** التي تحتاجها الهيئة لاتخاذ قرار بشأن المعاملة الضريبية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض حتمي (يتعيّن على الهيئة الرفض)\\n\\n#### أ) مقدّم الطلب غير مؤهل — حالات الرفض الحتمي:\\n- تقديم الطلب من شخص يمثّل المقدّم دون تقديم إثبات التفويض.\\n- وكيل ضريبي أو ممثل قانوني لا يذكر تفاصيل دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي **غير مسجّل** لدى الهيئة لنوع الضريبة المعنية.\\n- شخص غير مسجل لضريبة الشركات (إلا إن كان الطلب يتعلق بالتسجيل أو كان شخصًا معفى).\\n- شخص طبيعي يتقدم بطلب يتعلق بشخص اعتباري.\\n- عضو في المجموعة الضريبية **غير العضو الممثل/الشركة الأم**، إن تقدم من حساب المجموعة ورقم تسجيلها.\\n- مستشار ضريبي أو أي شخص آخر ليس وكيلًا ضريبيًا مسجلًا أو ممثلًا قانونيًا.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L16-L27], [AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) الموضوعات خارج نطاق التوضيح — رفض حتمي:\\n- الاستثناءات الإدارية.\\n- غرامات إدارية — طلبات التقسيط والإعفاء منها.\\n- اتفاقيات التسعير المسبق (بأنواعها غير المتاحة حاليًا).\\n- تجزئة ضريبة المدخلات.\\n- شهادات النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- الحد الأدنى للضريبة التكميلية المحلية المؤهلة (ما عدا التسجيل، وسيُعلَن عن تاريخ قبول باقي الطلبات في الربع الرابع من 2026).\\n- إعادة النظر ومراجعة التقييم.\\n- إصدار شهادة الموطن الضريبي (إلا إن كان الطلب حول الأهلية للحصول عليها).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29], [AE-PRIVATE-CLARIFICATIONS#p14:L1-L10]\\n\\n#### ج) عدم الرد على طلب معلومات إضافية:\\nإذا طلبت الهيئة معلومات أو مستندات إضافية ولم يقدمها مقدّم الطلب خلال **40 يوم عمل** من تاريخ إرسال الطلب، يُرفض الطلب وجوبًا.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 4.2 رفض جوازي (قد ترفض الهيئة)\\n\\n#### أ) طلبات غير مكتملة أو غير صحيحة:\\n- غياب المعلومات ذات الصلة بالمسألة.\\n- غياب التحليل الفني الضريبي الكافي مع الإشارات إلى النصوص القانونية.\\n- **غياب معاملة ضريبية بديلة** — إذ قد يدل ذلك على أن المسألة ليست حقيقية أو أن المقدّم يسعى فقط إلى تأكيد موقفه.\\n- غياب المستندات الداعمة (عقود، فواتير، مشورة ضريبية...).\\n- حقول غير مكتملة في النموذج.\\n- تناقض بين النموذج والمستندات المرفقة.\\n- ارتباط الطلب بنوع ضريبي خاطئ.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25], [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) لا توجد مسألة حقيقية يحيط بها الشك:\\n- المسألة تمت تغطيتها بالفعل في دليل إرشادي أو توضيح عام.\\n- سبق إصدار توضيح بشأن نفس المسألة لنفس المقدّم.\\n- المقدّم يسعى فقط للتأكيد على موقفه أو حالته الضريبية (مثل: تأكيد الأهلية للمنطقة الحرة، أو الجهة الحكومية، أو الجهة الخيرية).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\n#### ج) حالات التدقيق والتقييم:\\n- صدر تقييم ضريبي بشأن ذات المسألة مسبقًا.\\n- المقدّم يخضع لتدقيق أو تقييم أو تفتيش ضريبي وكان الطلب متعلقًا بموضوع التدقيق ذاته.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات أخرى:\\n- السيناريو افتراضي لم يُنظر فيه بجدية.\\n- الطلب يسعى للحصول على مشورة ضريبية (لا توضيح).\\n- التأكيد على مسألة واقعية لا يمكن إثباتها إلا بتدقيق ضريبي.\\n- تأكيد استيفاء معيار السعر المحايد بين أطراف مرتبطة.\\n- الطلب يتعلق بأكثر من ضريبة لكن لا تجمع بينها ذات المسألة الضريبية (يُقدَّم طلبان منفصلان).\\n- الطلب يتعلق بعملية إدارية محضة.\\n- الطلب يتضمن ما قد يُشكّل تخطيطًا أو تجنبًا أو تهربًا ضريبيًا.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27], [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\n**ملاحظة:** في حالة الرفض لا تُردّ الرسوم **إلا** إذا انطبقت إحدى الاستثناءات الواردة في القسم 6.1 من الدليل. > [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 5. الرسوم\\n\\n### 5.1 رسوم طلب التوضيح\\n\\n| الحالة | الرسوم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة **واحد** | **1 500 درهم** لكل طلب |\\n| طلب يتعلق **بأكثر من نوع ضريبة** | **2 250 درهم** لكل طلب |\\n\\nالرسوم **غير قابلة للاسترداد** إلا في الحالات الاستثنائية المنصوص عليها (انظر القسم 6). تُسدَّد الرسوم عبر منصة إمارات تاكس باستخدام بطاقة مصرفية صالحة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 5.2 الفارق عند تعدد الضرائب\\n\\n- إذا كان الطلب يغطي **أكثر من ضريبة**، تصدر الهيئة **توضيحات منفصلة لكل نوع ضريبة**.\\n- الرسم الإجمالي 2 250 درهم، أي **750 درهمًا إضافيًا** مقارنة بالضريبة الواحدة (فارق: 2 250 − 1 500 = 750 درهمًا).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11], [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4]\\n\\n---\\n\\n## 6. ردّ الرسوم عند سحب الطلب أو عدم الإصدار\\n\\n### 6.1 الحالات التي يجوز فيها ردّ الرسوم تلقائيًا\\n\\nتُردّ الرسوم **تلقائيًا** (دون حاجة لطلب استرداد منفصل) إذا قررت الهيئة عدم إصدار التوضيح في أيٍّ من الحالات التالية:\\n\\n1. **سحب الطلب خلال يومَي عمل** من تاريخ تقديمه.\\n2. مقدّم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسألة أخرى غير التسجيل.\\n3. مقدّم الطلب يخضع لتدقيق ضريبي وقت التقديم.\\n4. الطلب يتعلق بإجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة.\\n5. الطلب مكرَّر لطلب آخر مقدَّم من ذات المقدّم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه.\\n6. الطلب يتعلق بموضوع تنسّق الهيئة بشأنه مع وزارة المالية لتعديل التشريعات الضريبية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L2-L14]\\n\\n**نافذة السحب مع استرداد الرسوم:** لا تتجاوز **يومَي عمل** من تاريخ التقديم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 6.2 مبلغ الاسترداد حسب نوع الطلب\\n\\n| الحالة | المبلغ المُستردّ |\\n|---|---|\\n| طلب ضريبة واحدة — لم يُصدَر أي توضيح | **1 500 درهم** كاملة |\\n| طلب أكثر من ضريبة — لم يُصدَر **أي** توضيح | **2 250 درهمًا** كاملة |\\n| طلب أكثر من ضريبة — صدر توضيح لضريبة واحدة فقط | **750 درهمًا** فقط (الفارق بين 2 250 و 1 500) |\\n| طلب أكثر من نوعَين — صدر توضيحان | **لا يُردّ شيء** |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L17-L21], [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n**في أي حالة أخرى** (مثل رفض طلب بشأن مسألة سبق توضيحها، أو سحب بعد يومَي عمل) **لا تُردّ الرسوم**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 7. حدود الاعتماد على التوضيح الصادر\\n\\n### 7.1 القيود الجوهرية\\n\\n- التوضيح **ليس قرارًا رسميًا** من الهيئة، وبالتالي لا يخضع لإجراءات تسوية النزاعات ولا يجوز طلب إعادة النظر فيه.\\n- ينطبق التوضيح **حصرًا** على مقدّم الطلب المحدد، في شأن الأسئلة المحددة، وعلى الحقائق المقدَّمة، ولنوع الضريبة المحدد. لا يجوز استخدامه من قبل أي شخص آخر.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L15-L18], [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\n### 7.2 متى يبطل التوضيح من أساسه؟\\n\\n1. إذا كانت الحقائق المذكورة في الطلب (أو التي قُدِّمت لاحقًا) **مختلفة عن المعاملة التي نُفِّذت فعليًا**.\\n2. إذا وُجد **احتيال أو تحريف أو إخفاء حقيقة جوهرية**.\\n3. إذا لم يُستوفَ أو يُنفَّذ أي شرط أو افتراض نصّ عليه التوضيح.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 7.3 متى يتوقف العمل بالتوضيح (دون بطلان من الأساس)؟\\n\\n- إذا أُلغي أو عُدِّل نص التشريع الضريبي الذي بُني عليه التوضيح.\\n- إذا أصدرت الهيئة لاحقًا توضيحًا عامًا أو دليلًا إرشاديًا حول ذات الموضوع **يتضمن موقفًا معدَّلًا**.\\n\\nفي هذه الحالات، **لا تلتزم الهيئة بإخطار مقدّم الطلب أو نشر إشعار** بالسحب أو التعديل. وتقع على مقدّم الطلب **مسؤولية متابعة التغييرات** في القوانين والإرشادات على الموقع الإلكتروني للهيئة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26], [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n**ملاحظة حول الإعلان اللاحق:** لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل أن أي إعلان لاحق قد صدر أو نفد بعد ذلك التاريخ.\\n\\n### 7.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة سحب التوضيح في أي وقت. في هذه الحالة، **يجوز لمقدّم الطلب الاعتماد على التوضيح حتى تاريخ سريان السحب فقط**. إذا أصدرت الهيئة توضيحًا لاحقًا لنفس المقدّم حول ذات الموضوع، يحلّ التوضيح الجديد محل القديم اعتبارًا من التاريخ المحدد في الجديد.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n---\\n\\n## 8. عملية تقديم الطلب خطوة بخطوة\\n\\n### 8.1 قناة التقديم\\n\\nتُقبَل الطلبات **حصرًا عبر منصة إمارات تاكس**. يجب أن يكون للمقدّم حساب مستخدم على المنصة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 8.2 لغة الطلب والتوضيح\\n\\nيمكن تقديم الطلب بالعربية أو الإنجليزية. **يصدر التوضيح بذات لغة الطلب** — فإن قُدِّم بالعربية صدر التوضيح عربيًا، وإن قُدِّم بالإنجليزية صدر إنجليزيًا. لذا يجب اختيار اللغة قبل بدء العملية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 8.3 محتوى النموذج والمستندات المطلوبة\\n\\nيجب تعبئة جميع الحقول الإلزامية كاملة، ورفع المستندات التالية:\\n\\n1. **خطاب توضيحي** يصف: الحقائق الأساسية، الاستفسار الفني المحدد، التشريعات الضريبية ذات الصلة، **رأي المقدّم الفني**، وأي معاملة ضريبية بديلة.\\n2. **أدلة مستندية** (عقود، فواتير، مراسلات...).\\n3. أي **مشورة ضريبية** مستلمة من أطراف ثالثة.\\n\\nإذا غطّى الطلب أكثر من ضريبة، يُقدَّم ما سبق **لكل نوع ضريبة** على حدة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 8.4 صيغ الملفات وحجمها\\n\\nيمكن رفع المستندات بصيغ: **Excel، JPEG، JPG، PDF، PNG**. الحد الأقصى لحجم الملف الواحد: **5 ميجابايت**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 8.5 مهلة استكمال المسودة\\n\\nيجب **تقديم الطلب خلال 40 يوم عمل** من تاريخ بدء عملية الطلب على المنصة (يمكن الحفظ كمسودة في تلك الفترة). بعد انتهاء هذه المهلة يُغلَق الطلب.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 8.6 وقت الاستلام\\n\\nالطلبات المستلمة بعد الساعة 3:00 مساءً في أي يوم عمل تُعامَل كأنها استُلِمت في **يوم العمل التالي**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 9. مهل الردّ والإصدار\\n\\n| المرحلة | المهلة |\\n|---|---|\\n| إصدار التوضيح من تاريخ استلام الطلب | **60 يوم عمل** |\\n| إصدار التوضيح بعد استلام المعلومات الإضافية | **60 يوم عمل** من تاريخ استلامها |\\n| ردّ مقدّم الطلب على طلب معلومات إضافية | **40 يوم عمل** من تاريخ إرسال الطلب |\\n\\nفي المسائل المعقدة (التي تستلزم استشارة جهات أخرى)، **يجوز للهيئة طلب تمديد المهلة**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 10. أخطاء شائعة يجب تجنّبها\\n\\n1. تقديم الطلب باسم شخص طبيعي في حين يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل (لضريبة القيمة المضافة) أو الشركة الأم (لضريبة الشركات) باستخدام حساب المجموعة ورقم تسجيلها.\\n3. التقديم من مستشار ضريبي ليس وكيلًا ضريبيًا مسجلًا.\\n4. عدم استكمال النموذج بالكامل.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات غير كافية أو متضاربة بين النموذج والخطاب والمستندات.\\n7. غياب التحليل الفني الضريبي والمعاملة البديلة.\\n8. الاستناد إلى قوانين ضريبية غير اتحادية (قوانين دول الخليج أو دول أخرى).\\n9. تقديم طلب لاستثناءات إدارية أو إعادة نظر أو استرداد ضريبة أو إعفاء من غرامات.\\n10. التقديم في مسائل سبق توضيحها للمقدّم ذاته.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p23:L1-L26]\\n\\n---\\n\\n## 11. هيكل الخطاب التوضيحي المقترح\\n\\nيُنصح بأن يتضمن الخطاب التوضيحي الأقسام التالية:\\n\\n1. **المعلومات الأساسية** — وصف كامل ودقيق للمعاملة (المورّد، المتلقي، هل هي معاملة مرة واحدة أم مستمرة، وهل سابقة أم حالية أم مستقبلية).\\n2. **الطلب** — سؤال واضح وموجز يركز على المسألة الضريبية المحددة، مرقّم إن تعدد.\\n3. **التشريعات والإرشادات التي نُظر فيها** — نصوص قانونية ومواد وبنود وفقرات محددة، مع الإشارة إلى أدلة الهيئة ذات الصلة.\\n4. **التحليل الفني والتقييم** — تحليل مفصّل واستنتاج صريح بموقف مقدّم الطلب.\\n5. **المعاملة الضريبية البديلة** — تحليل البديل وشرح سبب كونه أقل ملاءمة.\\n\\nإذا تعارض السؤال في النموذج مع الخطاب، **تعتمد الهيئة النموذج**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p24:L1-L18], [AE-PRIVATE-CLARIFICATIONS#p25:L1-L12]\\n\\n---\\n\\n## 12. المعلومات المجهولة (غير مدعومة بأدلة كافية في الوثيقة)\\n\\nالعناصر التالية **لم يرد لها ذكر صريح** في الوثيقة المتاحة:\\n\\n| العنصر | الملاحظة |\\n|---|---|\\n| هوية مقدّم الطلب بالتفصيل | الوثيقة تحدد الفئات المؤهلة لكن لا تُفصّل آلية إثبات الهوية الذاتية |\\n| عضوية المجموعة الضريبية | الوثيقة تصف الشروط الإجرائية لكنها لا تحدد كيفية إثبات العضوية |\\n| الكيان المبلغ المعين المحلي | مُعرَّف في قائمة المصطلحات لكن تفاصيل التعيين تعود إلى التشريع وليس الوثيقة |\\n| الوقائع والمستندات المطلوبة لكل نوع معاملة | الوثيقة تصف المبدأ العام لكن لا تُدرج قوائم حصرية |\\n| نطاق الإعلانات المستقبلية للضريبة التكميلية | الوثيقة تشير إلى الربع الرابع من 2026 كموعد للإعلان لكن لا تؤكد مضمون الإعلان |\\n\\n---\\n\\n## 13. المراجع التشريعية الأساسية\\n\\n- قانون الإجراءات الضريبية: المرسوم بقانون اتحادي رقم (28) لسنة 2022\\n- قانون ضريبة القيمة المضافة: المرسوم بقانون اتحادي رقم (8) لسنة 2017\\n- قانون ضريبة الشركات: المرسوم بقانون اتحادي رقم (47) لسنة 2022\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم (5) لسنة 2021 (سياسة إصدار التوضيحات) — المحدَّث بقرار الهيئة رقم (2) لسنة 2026\\n- قرار الهيئة رقم (5) لسنة 2024 (ردّ رسوم التوضيحات)\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\n*هذا الإرشاد مستند إلى دليل التوضيحات الخاصة TPGPC1 الصادر في يوليو 2026. لا يُعدّ هذا الدليل نصًّا ملزمًا قانونًا ولا مشورة قانونية أو ضريبية، ويجب النظر في الظروف الخاصة بكل حالة على حدة.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L1-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L7-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L16-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L22-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9CkOrrhzWxI5ybzT6nTVxn",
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
          "toolUseId": "tooluse_9CkOrrhzWxI5ybzT6nTVxn",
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
  "number": 30,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 63573,
    "output_tokens": 9486,
    "total_tokens": 73059,
    "provider_total_tokens": 73059,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53289,
    "cache_write_input_tokens": 10283
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 96.90737167800035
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
              "request_id": "private-clarification-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n**المرجع:** دليل التوضيحات الخاصة TPGPC1 - يوليو 2026\\n**الهيئة الاتحادية للضرائب (FTA)**\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص?\\n\\nالتوضيح الخاص مستند رسمي مختوم وموقع من المدير العام للهيئة الاتحادية للضرائب او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات والمستندات التي يقدمها مقدم الطلب؛ ولن تتحقق الهيئة من صحة الحقائق، لكنها قد تطلب معلومات اضافية عند الحاجة.\\n\\nالمصدر: [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n---\\n\\n## 2. التركيز على مجموعة ضريبة القيمة المضافة\\n\\n### 2.1 من يتقدم?\\n\\nفي حالة المجموعة الضريبية لضريبة القيمة المضافة، يحق فقط للعضو الممثل لتلك المجموعة تقديم طلب التوضيح. لا يجوز لاي عضو آخر في المجموعة التقدم بالطلب.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.2 باي حساب ورقم تسجيل?\\n\\nيجب تقديم الطلب من خلال حساب المجموعة الضريبية على منصة امارات تاكس وباستخدام رقم تسجيلها الضريبي الخاص بالمجموعة. لا يسمح بالتقديم من خلال:\\n- حساب العضو الممثل الشخصي، او\\n- رقم تسجيله الضريبي الفردي، او\\n- حساب او رقم تسجيل اي عضو آخر في المجموعة.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.3 هل يشترط التسجيل?\\n\\nلضريبة القيمة المضافة والضريبة الانتقائية: لا يشترط ان يكون مقدم الطلب مسجلا لنوع الضريبة، شريطة ان تكون المسالة مؤهلة.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 2.4 حالة التشابك بين مجموعتي ضريبة القيمة المضافة وضريبة الشركات\\n\\n- لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في تلك المجموعة، ما لم يكونوا جميعا ضمن ذات مجموعة ضريبة الشركات وكان مقدم الطلب هو الشركة الام لها ايضا.\\n- العكس صحيح بالمثل: لا يجوز للعضو الممثل لمجموعة ضريبة الشركات التقدم بطلب توضيح لضريبة القيمة المضافة الا ان كانوا ضمن ذات مجموعة ضريبة القيمة المضافة وكان مقدم الطلب هو العضو الممثل لها.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n---\\n\\n## 3. المسائل المؤهلة\\n\\nيجوز لمقدم الطلب المؤهل التقدم بطلب التوضيح فقط عند توافر مسالة ضريبية محددة يحيط بها الشك، مع استيفاء الشروط التالية:\\n\\n1. ان يتعلق الطلب بالضرائب الاتحادية او الغرامات الادارية ذات الصلة - لا الاعفاء منها.\\n2. ان يشير الطلب بوضوح الى نوع الضريبة ذي الصلة.\\n3. ان يتعلق بالتشريعات الضريبية كما تنطبق على حقائق وظروف مقدم الطلب تحديدا - لا على طرف ثالث.\\n4. ان يتضمن جميع المعلومات ذات الصلة التي تحتاجها الهيئة لاتخاذ قرار بشان المعاملة الضريبية.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 4. اسباب الرفض\\n\\n### 4.1 رفض حتمي (يتعين على الهيئة الرفض)\\n\\n#### ا) مقدم الطلب غير مؤهل - حالات الرفض الحتمي:\\n- تقديم الطلب من شخص يمثل المقدم دون تقديم اثبات التفويض.\\n- وكيل ضريبي او ممثل قانوني لا يذكر تفاصيل دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة المعنية.\\n- شخص غير مسجل لضريبة الشركات (الا ان كان الطلب يتعلق بالتسجيل او كان شخصا معفى).\\n- شخص طبيعي يتقدم بطلب يتعلق بشخص اعتباري.\\n- عضو في المجموعة الضريبية غير العضو الممثل او الشركة الام، ان تقدم من حساب المجموعة ورقم تسجيلها.\\n- مستشار ضريبي او اي شخص آخر ليس وكيلا ضريبيا مسجلا او ممثلا قانونيا.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p12:L16-L27]\\n[AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) الموضوعات خارج نطاق التوضيح - رفض حتمي:\\n- الاستثناءات الادارية.\\n- غرامات ادارية - طلبات التقسيط والاعفاء منها.\\n- اتفاقيات التسعير المسبق (بانواعها غير المتاحة حاليا).\\n- تجزئة ضريبة المدخلات.\\n- شهادات النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- الحد الادنى للضريبة التكميلية المحلية المؤهلة (ما عدا التسجيل، وسيعلن عن تاريخ قبول باقي الطلبات في الربع الرابع من 2026).\\n- اعادة النظر ومراجعة التقييم.\\n- اصدار شهادة الموطن الضريبي (الا ان كان الطلب حول الاهلية للحصول عليها).\\n\\n[AE-PRIVATE-CLARIFICATIONS#p13:L19-L29]\\n[AE-PRIVATE-CLARIFICATIONS#p14:L1-L10]\\n\\n#### ج) عدم الرد على طلب معلومات اضافية:\\nاذا طلبت الهيئة معلومات او مستندات اضافية ولم يقدمها مقدم الطلب خلال 40 يوم عمل من تاريخ ارسال الطلب، يرفض الطلب وجوبا.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 4.2 رفض جوازي (قد ترفض الهيئة)\\n\\n#### ا) طلبات غير مكتملة او غير صحيحة:\\n- غياب المعلومات ذات الصلة بالمسالة.\\n- غياب التحليل الفني الضريبي الكافي مع الاشارات الى النصوص القانونية.\\n- غياب معاملة ضريبية بديلة - اذ قد يدل ذلك على ان المسالة ليست حقيقية او ان المقدم يسعى فقط لتاكيد موقفه.\\n- غياب المستندات الداعمة (عقود، فواتير، مشورة ضريبية...).\\n- حقول غير مكتملة في النموذج.\\n- تناقض بين النموذج والمستندات المرفقة.\\n- ارتباط الطلب بنوع ضريبي خاطئ.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n[AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) لا توجد مسالة حقيقية يحيط بها الشك:\\n- المسالة تمت تغطيتها بالفعل في دليل ارشادي او توضيح عام.\\n- سبق اصدار توضيح بشان نفس المسالة لنفس المقدم.\\n- المقدم يسعى فقط للتاكيد على موقفه او حالته الضريبية.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\n#### ج) حالات التدقيق والتقييم:\\n- صدر تقييم ضريبي بشان ذات المسالة مسبقا.\\n- المقدم يخضع لتدقيق او تقييم او تفتيش ضريبي وكان الطلب متعلقا بموضوع التدقيق ذاته.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات اخرى:\\n- السيناريو افتراضي لم ينظر فيه بجدية.\\n- الطلب يسعى للحصول على مشورة ضريبية لا توضيح.\\n- التاكيد على مسالة واقعية لا يمكن اثباتها الا بتدقيق ضريبي.\\n- تاكيد استيفاء معيار السعر المحايد بين اطراف مرتبطة.\\n- الطلب يتعلق باكثر من ضريبة لكن لا تجمع بينها ذات المسالة الضريبية (يقدم طلبان منفصلان).\\n- الطلب يتعلق بعملية ادارية محضة.\\n- الطلب يتضمن ما قد يشكل تخطيطا او تجنبا او تهربا ضريبيا.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p16:L12-L27]\\n[AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\nملاحظة: في حالة الرفض لا تُرد الرسوم الا اذا انطبقت احدى الاستثناءات الواردة في القسم 6.1 من الدليل.\\n[AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 5. الرسوم\\n\\n### 5.1 رسوم طلب التوضيح\\n\\n| الحالة | الرسوم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد | 1500 درهم لكل طلب |\\n| طلب يتعلق باكثر من نوع ضريبة | 2250 درهم لكل طلب |\\n\\nالرسوم غير قابلة للاسترداد الا في الحالات الاستثنائية. تسدد الرسوم عبر منصة امارات تاكس باستخدام بطاقة مصرفية صالحة.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 5.2 الفارق عند تعدد الضرائب\\n\\n- اذا كان الطلب يغطي اكثر من ضريبة، تصدر الهيئة توضيحات منفصلة لكل نوع ضريبة.\\n- الرسم الاجمالي 2250 درهم، اي 750 درهما اضافيا مقارنة بالضريبة الواحدة (فارق: 2250 - 1500 = 750 درهما).\\n\\n[AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n[AE-PRIVATE-CLARIFICATIONS#p19:L1-L4]\\n\\n---\\n\\n## 6. رد الرسوم عند سحب الطلب او عدم الاصدار\\n\\n### 6.1 الحالات التي يجوز فيها رد الرسوم تلقائيا\\n\\nترد الرسوم تلقائيا (دون حاجة لطلب استرداد منفصل) اذا قررت الهيئة عدم اصدار التوضيح في اي من الحالات التالية:\\n\\n1. سحب الطلب خلال يومي عمل من تاريخ تقديمه.\\n2. مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل.\\n3. مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم.\\n4. الطلب يتعلق باجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة.\\n5. الطلب مكرر لطلب آخر مقدم من ذات المقدم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه.\\n6. الطلب يتعلق بموضوع تنسق الهيئة بشانه مع وزارة المالية لتعديل التشريعات الضريبية.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p21:L2-L14]\\n\\nنافذة السحب مع استرداد الرسوم: لا تتجاوز يومي عمل من تاريخ التقديم.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 6.2 مبلغ الاسترداد حسب نوع الطلب\\n\\n| الحالة | المبلغ المسترد |\\n|---|---|\\n| طلب ضريبة واحدة - لم يصدر اي توضيح | 1500 درهم كاملة |\\n| طلب اكثر من ضريبة - لم يصدر اي توضيح | 2250 درهما كاملة |\\n| طلب اكثر من ضريبة - صدر توضيح لضريبة واحدة فقط | 750 درهما فقط (الفارق بين 2250 و 1500) |\\n| طلب اكثر من نوعين - صدر توضيحان | لا يرد شيء |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21]\\n[AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\nفي اي حالة اخرى (مثل رفض طلب بشان مسالة سبق توضيحها، او سحب بعد يومي عمل) لا ترد الرسوم.\\n[AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 7. حدود الاعتماد على التوضيح الصادر\\n\\n### 7.1 القيود الجوهرية\\n\\n- التوضيح ليس قرارا رسميا من الهيئة، وبالتالي لا يخضع لاجراءات تسوية النزاعات ولا يجوز طلب اعادة النظر فيه.\\n- ينطبق التوضيح حصرا على مقدم الطلب المحدد، في شان الاسئلة المحددة، وعلى الحقائق المقدمة، ولنوع الضريبة المحدد. لا يجوز استخدامه من قبل اي شخص آخر.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p8:L15-L18]\\n[AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\n### 7.2 متى يبطل التوضيح من اساسه?\\n\\n1. اذا كانت الحقائق المذكورة في الطلب مختلفة عن المعاملة التي نفذت فعليا.\\n2. اذا وجد احتيال او تحريف او اخفاء حقيقة جوهرية.\\n3. اذا لم يستوف او ينفذ اي شرط او افتراض نص عليه التوضيح.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 7.3 متى يتوقف العمل بالتوضيح (دون بطلان من الاساس)?\\n\\n- اذا الغي او عدل نص التشريع الضريبي الذي بني عليه التوضيح.\\n- اذا اصدرت الهيئة لاحقا توضيحا عاما او دليلا ارشاديا حول ذات الموضوع يتضمن موقفا معدلا.\\n\\nفي هذه الحالات، لا تلتزم الهيئة باخطار مقدم الطلب او نشر اشعار بالسحب او التعديل. وتقع على مقدم الطلب مسؤولية متابعة التغييرات في القوانين والارشادات على الموقع الالكتروني للهيئة.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n[AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\nملاحظة: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان اي اعلان لاحق قد صدر او نفذ بعد ذلك التاريخ.\\n\\n### 7.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة سحب التوضيح في اي وقت. في هذه الحالة، يجوز لمقدم الطلب الاعتماد على التوضيح حتى تاريخ سريان السحب فقط. اذا اصدرت الهيئة توضيحا لاحقا لنفس المقدم حول ذات الموضوع، يحل التوضيح الجديد محل القديم اعتبارا من التاريخ المحدد في الجديد.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n---\\n\\n## 8. عملية تقديم الطلب خطوة بخطوة\\n\\n### 8.1 قناة التقديم\\n\\nتقبل الطلبات حصرا عبر منصة امارات تاكس. يجب ان يكون للمقدم حساب مستخدم على المنصة.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 8.2 لغة الطلب والتوضيح\\n\\nيمكن تقديم الطلب بالعربية او الانجليزية. يصدر التوضيح بذات لغة الطلب: فان قدم بالعربية صدر التوضيح عربيا، وان قدم بالانجليزية صدر انجليزيا. لذا يجب اختيار اللغة قبل بدء العملية.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 8.3 محتوى النموذج والمستندات المطلوبة\\n\\nيجب تعبئة جميع الحقول الالزامية كاملة، ورفع المستندات التالية:\\n\\n1. خطاب توضيحي يصف: الحقائق الاساسية، الاستفسار الفني المحدد، التشريعات الضريبية ذات الصلة، راي المقدم الفني، واي معاملة ضريبية بديلة.\\n2. ادلة مستندية (عقود، فواتير، مراسلات...).\\n3. اي مشورة ضريبية مستلمة من اطراف ثالثة.\\n\\nاذا غطى الطلب اكثر من ضريبة، يقدم ما سبق لكل نوع ضريبة على حدة.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 8.4 صيغ الملفات وحجمها\\n\\nيمكن رفع المستندات بصيغ: Excel او JPEG او JPG او PDF او PNG. الحد الاقصى لحجم الملف الواحد: 5 ميجابايت.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 8.5 مهلة استكمال المسودة\\n\\nيجب تقديم الطلب خلال 40 يوم عمل من تاريخ بدء عملية الطلب على المنصة (يمكن الحفظ كمسودة في تلك الفترة). بعد انتهاء هذه المهلة يغلق الطلب.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 8.6 وقت الاستلام\\n\\nالطلبات المستلمة بعد الساعة 3:00 مساء في اي يوم عمل تعامل كانها استلمت في يوم العمل التالي.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 9. مهل الرد والاصدار\\n\\n| المرحلة | المهلة |\\n|---|---|\\n| اصدار التوضيح من تاريخ استلام الطلب | 60 يوم عمل |\\n| اصدار التوضيح بعد استلام المعلومات الاضافية | 60 يوم عمل من تاريخ استلامها |\\n| رد مقدم الطلب على طلب معلومات اضافية | 40 يوم عمل من تاريخ ارسال الطلب |\\n\\nفي المسائل المعقدة (التي تستلزم استشارة جهات اخرى)، يجوز للهيئة طلب تمديد المهلة.\\n[AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 10. اخطاء شائعة يجب تجنبها\\n\\n1. تقديم الطلب باسم شخص طبيعي في حين يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل (لضريبة القيمة المضافة) او الشركة الام (لضريبة الشركات) باستخدام حساب المجموعة ورقم تسجيلها.\\n3. التقديم من مستشار ضريبي ليس وكيلا ضريبيا مسجلا.\\n4. عدم استكمال النموذج بالكامل.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات غير كافية او متضاربة بين النموذج والخطاب والمستندات.\\n7. غياب التحليل الفني الضريبي والمعاملة البديلة.\\n8. الاستناد الى قوانين ضريبية غير اتحادية (قوانين دول الخليج او دول اخرى).\\n9. تقديم طلب لاستثناءات ادارية او اعادة نظر او استرداد ضريبة او اعفاء من غرامات.\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p23:L1-L26]\\n\\n---\\n\\n## 11. هيكل الخطاب التوضيحي المقترح\\n\\n1. المعلومات الاساسية - وصف كامل ودقيق للمعاملة (المورد، المتلقي، هل هي معاملة مرة واحدة ام مستمرة، وهل سابقة ام حالية ام مستقبلية).\\n2. الطلب - سؤال واضح وموجز يركز على المسالة الضريبية المحددة، مرقم ان تعدد.\\n3. التشريعات والارشادات التي نظر فيها - نصوص قانونية ومواد وبنود وفقرات محددة، مع الاشارة الى ادلة الهيئة ذات الصلة.\\n4. التحليل الفني والتقييم - تحليل مفصل واستنتاج صريح بموقف مقدم الطلب.\\n5. المعاملة الضريبية البديلة - تحليل البديل وشرح سبب كونه اقل ملاءمة.\\n\\nاذا تعارض السؤال في النموذج مع الخطاب، تعتمد الهيئة النموذج.\\n[AE-PRIVATE-CLARIFICATIONS#p24:L1-L18]\\n[AE-PRIVATE-CLARIFICATIONS#p25:L1-L12]\\n\\n---\\n\\n## 12. المعلومات المجهولة (غير مدعومة بادلة كافية في الوثيقة)\\n\\n| العنصر | الملاحظة |\\n|---|---|\\n| هوية مقدم الطلب بالتفصيل | الوثيقة تحدد الفئات المؤهلة لكن لا تفصل آلية اثبات الهوية الذاتية |\\n| عضوية المجموعة الضريبية | الوثيقة تصف الشروط الاجرائية لكنها لا تحدد كيفية اثبات العضوية |\\n| الكيان المبلغ المعين المحلي | معرف في قائمة المصطلحات لكن تفاصيل التعيين تعود الى التشريع وليس الوثيقة |\\n| الوقائع والمستندات المطلوبة لكل نوع معاملة | الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية |\\n| نطاق الاعلانات المستقبلية للضريبة التكميلية | الوثيقة تشير الى الربع الرابع من 2026 كموعد للاعلان لكن لا تؤكد مضمون الاعلان |\\n\\n---\\n\\n## 13. المراجع التشريعية الاساسية\\n\\n- قانون الاجراءات الضريبية: المرسوم بقانون اتحادي رقم (28) لسنة 2022\\n- قانون ضريبة القيمة المضافة: المرسوم بقانون اتحادي رقم (8) لسنة 2017\\n- قانون ضريبة الشركات: المرسوم بقانون اتحادي رقم (47) لسنة 2022\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم (5) لسنة 2021 (سياسة اصدار التوضيحات) - المحدث بقرار الهيئة رقم (2) لسنة 2026\\n- قرار الهيئة رقم (5) لسنة 2024 (رد رسوم التوضيحات)\\n\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الارشاد مستند الى دليل التوضيحات الخاصة TPGPC1 الصادر في يوليو 2026. لا يعد هذا الدليل نصا ملزما قانونا ولا مشورة قانونية او ضريبية، ويجب النظر في الظروف الخاصة بكل حالة على حدة.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L1-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L7-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L16-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L22-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_3Al2kH6TQGReOJYRgq94aL",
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
        "inputTokens": 10283,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53289,
    "cacheReadInputTokens": 53289,
    "cacheWriteInputTokenCount": 10283,
    "cacheWriteInputTokens": 10283,
    "inputTokens": 1,
    "outputTokens": 9486,
    "serverToolUsage": {},
    "totalTokens": 73059
  },
  "metrics": {
    "latencyMs": 96325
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
            "request_id": "private-clarification-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n**المرجع:** دليل التوضيحات الخاصة TPGPC1 - يوليو 2026\\n**الهيئة الاتحادية للضرائب (FTA)**\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص?\\n\\nالتوضيح الخاص مستند رسمي مختوم وموقع من المدير العام للهيئة الاتحادية للضرائب او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات والمستندات التي يقدمها مقدم الطلب؛ ولن تتحقق الهيئة من صحة الحقائق، لكنها قد تطلب معلومات اضافية عند الحاجة.\\n\\nالمصدر: [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n---\\n\\n## 2. التركيز على مجموعة ضريبة القيمة المضافة\\n\\n### 2.1 من يتقدم?\\n\\nفي حالة المجموعة الضريبية لضريبة القيمة المضافة، يحق فقط للعضو الممثل لتلك المجموعة تقديم طلب التوضيح. لا يجوز لاي عضو آخر في المجموعة التقدم بالطلب.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.2 باي حساب ورقم تسجيل?\\n\\nيجب تقديم الطلب من خلال حساب المجموعة الضريبية على منصة امارات تاكس وباستخدام رقم تسجيلها الضريبي الخاص بالمجموعة. لا يسمح بالتقديم من خلال:\\n- حساب العضو الممثل الشخصي، او\\n- رقم تسجيله الضريبي الفردي، او\\n- حساب او رقم تسجيل اي عضو آخر في المجموعة.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.3 هل يشترط التسجيل?\\n\\nلضريبة القيمة المضافة والضريبة الانتقائية: لا يشترط ان يكون مقدم الطلب مسجلا لنوع الضريبة، شريطة ان تكون المسالة مؤهلة.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 2.4 حالة التشابك بين مجموعتي ضريبة القيمة المضافة وضريبة الشركات\\n\\n- لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في تلك المجموعة، ما لم يكونوا جميعا ضمن ذات مجموعة ضريبة الشركات وكان مقدم الطلب هو الشركة الام لها ايضا.\\n- العكس صحيح بالمثل: لا يجوز للعضو الممثل لمجموعة ضريبة الشركات التقدم بطلب توضيح لضريبة القيمة المضافة الا ان كانوا ضمن ذات مجموعة ضريبة القيمة المضافة وكان مقدم الطلب هو العضو الممثل لها.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n---\\n\\n## 3. المسائل المؤهلة\\n\\nيجوز لمقدم الطلب المؤهل التقدم بطلب التوضيح فقط عند توافر مسالة ضريبية محددة يحيط بها الشك، مع استيفاء الشروط التالية:\\n\\n1. ان يتعلق الطلب بالضرائب الاتحادية او الغرامات الادارية ذات الصلة - لا الاعفاء منها.\\n2. ان يشير الطلب بوضوح الى نوع الضريبة ذي الصلة.\\n3. ان يتعلق بالتشريعات الضريبية كما تنطبق على حقائق وظروف مقدم الطلب تحديدا - لا على طرف ثالث.\\n4. ان يتضمن جميع المعلومات ذات الصلة التي تحتاجها الهيئة لاتخاذ قرار بشان المعاملة الضريبية.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 4. اسباب الرفض\\n\\n### 4.1 رفض حتمي (يتعين على الهيئة الرفض)\\n\\n#### ا) مقدم الطلب غير مؤهل - حالات الرفض الحتمي:\\n- تقديم الطلب من شخص يمثل المقدم دون تقديم اثبات التفويض.\\n- وكيل ضريبي او ممثل قانوني لا يذكر تفاصيل دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة المعنية.\\n- شخص غير مسجل لضريبة الشركات (الا ان كان الطلب يتعلق بالتسجيل او كان شخصا معفى).\\n- شخص طبيعي يتقدم بطلب يتعلق بشخص اعتباري.\\n- عضو في المجموعة الضريبية غير العضو الممثل او الشركة الام، ان تقدم من حساب المجموعة ورقم تسجيلها.\\n- مستشار ضريبي او اي شخص آخر ليس وكيلا ضريبيا مسجلا او ممثلا قانونيا.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p12:L16-L27]\\n[AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) الموضوعات خارج نطاق التوضيح - رفض حتمي:\\n- الاستثناءات الادارية.\\n- غرامات ادارية - طلبات التقسيط والاعفاء منها.\\n- اتفاقيات التسعير المسبق (بانواعها غير المتاحة حاليا).\\n- تجزئة ضريبة المدخلات.\\n- شهادات النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- الحد الادنى للضريبة التكميلية المحلية المؤهلة (ما عدا التسجيل، وسيعلن عن تاريخ قبول باقي الطلبات في الربع الرابع من 2026).\\n- اعادة النظر ومراجعة التقييم.\\n- اصدار شهادة الموطن الضريبي (الا ان كان الطلب حول الاهلية للحصول عليها).\\n\\n[AE-PRIVATE-CLARIFICATIONS#p13:L19-L29]\\n[AE-PRIVATE-CLARIFICATIONS#p14:L1-L10]\\n\\n#### ج) عدم الرد على طلب معلومات اضافية:\\nاذا طلبت الهيئة معلومات او مستندات اضافية ولم يقدمها مقدم الطلب خلال 40 يوم عمل من تاريخ ارسال الطلب، يرفض الطلب وجوبا.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 4.2 رفض جوازي (قد ترفض الهيئة)\\n\\n#### ا) طلبات غير مكتملة او غير صحيحة:\\n- غياب المعلومات ذات الصلة بالمسالة.\\n- غياب التحليل الفني الضريبي الكافي مع الاشارات الى النصوص القانونية.\\n- غياب معاملة ضريبية بديلة - اذ قد يدل ذلك على ان المسالة ليست حقيقية او ان المقدم يسعى فقط لتاكيد موقفه.\\n- غياب المستندات الداعمة (عقود، فواتير، مشورة ضريبية...).\\n- حقول غير مكتملة في النموذج.\\n- تناقض بين النموذج والمستندات المرفقة.\\n- ارتباط الطلب بنوع ضريبي خاطئ.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n[AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) لا توجد مسالة حقيقية يحيط بها الشك:\\n- المسالة تمت تغطيتها بالفعل في دليل ارشادي او توضيح عام.\\n- سبق اصدار توضيح بشان نفس المسالة لنفس المقدم.\\n- المقدم يسعى فقط للتاكيد على موقفه او حالته الضريبية.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\n#### ج) حالات التدقيق والتقييم:\\n- صدر تقييم ضريبي بشان ذات المسالة مسبقا.\\n- المقدم يخضع لتدقيق او تقييم او تفتيش ضريبي وكان الطلب متعلقا بموضوع التدقيق ذاته.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات اخرى:\\n- السيناريو افتراضي لم ينظر فيه بجدية.\\n- الطلب يسعى للحصول على مشورة ضريبية لا توضيح.\\n- التاكيد على مسالة واقعية لا يمكن اثباتها الا بتدقيق ضريبي.\\n- تاكيد استيفاء معيار السعر المحايد بين اطراف مرتبطة.\\n- الطلب يتعلق باكثر من ضريبة لكن لا تجمع بينها ذات المسالة الضريبية (يقدم طلبان منفصلان).\\n- الطلب يتعلق بعملية ادارية محضة.\\n- الطلب يتضمن ما قد يشكل تخطيطا او تجنبا او تهربا ضريبيا.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p16:L12-L27]\\n[AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\nملاحظة: في حالة الرفض لا تُرد الرسوم الا اذا انطبقت احدى الاستثناءات الواردة في القسم 6.1 من الدليل.\\n[AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 5. الرسوم\\n\\n### 5.1 رسوم طلب التوضيح\\n\\n| الحالة | الرسوم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد | 1500 درهم لكل طلب |\\n| طلب يتعلق باكثر من نوع ضريبة | 2250 درهم لكل طلب |\\n\\nالرسوم غير قابلة للاسترداد الا في الحالات الاستثنائية. تسدد الرسوم عبر منصة امارات تاكس باستخدام بطاقة مصرفية صالحة.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 5.2 الفارق عند تعدد الضرائب\\n\\n- اذا كان الطلب يغطي اكثر من ضريبة، تصدر الهيئة توضيحات منفصلة لكل نوع ضريبة.\\n- الرسم الاجمالي 2250 درهم، اي 750 درهما اضافيا مقارنة بالضريبة الواحدة (فارق: 2250 - 1500 = 750 درهما).\\n\\n[AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n[AE-PRIVATE-CLARIFICATIONS#p19:L1-L4]\\n\\n---\\n\\n## 6. رد الرسوم عند سحب الطلب او عدم الاصدار\\n\\n### 6.1 الحالات التي يجوز فيها رد الرسوم تلقائيا\\n\\nترد الرسوم تلقائيا (دون حاجة لطلب استرداد منفصل) اذا قررت الهيئة عدم اصدار التوضيح في اي من الحالات التالية:\\n\\n1. سحب الطلب خلال يومي عمل من تاريخ تقديمه.\\n2. مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل.\\n3. مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم.\\n4. الطلب يتعلق باجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة.\\n5. الطلب مكرر لطلب آخر مقدم من ذات المقدم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه.\\n6. الطلب يتعلق بموضوع تنسق الهيئة بشانه مع وزارة المالية لتعديل التشريعات الضريبية.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p21:L2-L14]\\n\\nنافذة السحب مع استرداد الرسوم: لا تتجاوز يومي عمل من تاريخ التقديم.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 6.2 مبلغ الاسترداد حسب نوع الطلب\\n\\n| الحالة | المبلغ المسترد |\\n|---|---|\\n| طلب ضريبة واحدة - لم يصدر اي توضيح | 1500 درهم كاملة |\\n| طلب اكثر من ضريبة - لم يصدر اي توضيح | 2250 درهما كاملة |\\n| طلب اكثر من ضريبة - صدر توضيح لضريبة واحدة فقط | 750 درهما فقط (الفارق بين 2250 و 1500) |\\n| طلب اكثر من نوعين - صدر توضيحان | لا يرد شيء |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21]\\n[AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\nفي اي حالة اخرى (مثل رفض طلب بشان مسالة سبق توضيحها، او سحب بعد يومي عمل) لا ترد الرسوم.\\n[AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 7. حدود الاعتماد على التوضيح الصادر\\n\\n### 7.1 القيود الجوهرية\\n\\n- التوضيح ليس قرارا رسميا من الهيئة، وبالتالي لا يخضع لاجراءات تسوية النزاعات ولا يجوز طلب اعادة النظر فيه.\\n- ينطبق التوضيح حصرا على مقدم الطلب المحدد، في شان الاسئلة المحددة، وعلى الحقائق المقدمة، ولنوع الضريبة المحدد. لا يجوز استخدامه من قبل اي شخص آخر.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p8:L15-L18]\\n[AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\n### 7.2 متى يبطل التوضيح من اساسه?\\n\\n1. اذا كانت الحقائق المذكورة في الطلب مختلفة عن المعاملة التي نفذت فعليا.\\n2. اذا وجد احتيال او تحريف او اخفاء حقيقة جوهرية.\\n3. اذا لم يستوف او ينفذ اي شرط او افتراض نص عليه التوضيح.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 7.3 متى يتوقف العمل بالتوضيح (دون بطلان من الاساس)?\\n\\n- اذا الغي او عدل نص التشريع الضريبي الذي بني عليه التوضيح.\\n- اذا اصدرت الهيئة لاحقا توضيحا عاما او دليلا ارشاديا حول ذات الموضوع يتضمن موقفا معدلا.\\n\\nفي هذه الحالات، لا تلتزم الهيئة باخطار مقدم الطلب او نشر اشعار بالسحب او التعديل. وتقع على مقدم الطلب مسؤولية متابعة التغييرات في القوانين والارشادات على الموقع الالكتروني للهيئة.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n[AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\nملاحظة: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان اي اعلان لاحق قد صدر او نفذ بعد ذلك التاريخ.\\n\\n### 7.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة سحب التوضيح في اي وقت. في هذه الحالة، يجوز لمقدم الطلب الاعتماد على التوضيح حتى تاريخ سريان السحب فقط. اذا اصدرت الهيئة توضيحا لاحقا لنفس المقدم حول ذات الموضوع، يحل التوضيح الجديد محل القديم اعتبارا من التاريخ المحدد في الجديد.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n---\\n\\n## 8. عملية تقديم الطلب خطوة بخطوة\\n\\n### 8.1 قناة التقديم\\n\\nتقبل الطلبات حصرا عبر منصة امارات تاكس. يجب ان يكون للمقدم حساب مستخدم على المنصة.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 8.2 لغة الطلب والتوضيح\\n\\nيمكن تقديم الطلب بالعربية او الانجليزية. يصدر التوضيح بذات لغة الطلب: فان قدم بالعربية صدر التوضيح عربيا، وان قدم بالانجليزية صدر انجليزيا. لذا يجب اختيار اللغة قبل بدء العملية.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 8.3 محتوى النموذج والمستندات المطلوبة\\n\\nيجب تعبئة جميع الحقول الالزامية كاملة، ورفع المستندات التالية:\\n\\n1. خطاب توضيحي يصف: الحقائق الاساسية، الاستفسار الفني المحدد، التشريعات الضريبية ذات الصلة، راي المقدم الفني، واي معاملة ضريبية بديلة.\\n2. ادلة مستندية (عقود، فواتير، مراسلات...).\\n3. اي مشورة ضريبية مستلمة من اطراف ثالثة.\\n\\nاذا غطى الطلب اكثر من ضريبة، يقدم ما سبق لكل نوع ضريبة على حدة.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 8.4 صيغ الملفات وحجمها\\n\\nيمكن رفع المستندات بصيغ: Excel او JPEG او JPG او PDF او PNG. الحد الاقصى لحجم الملف الواحد: 5 ميجابايت.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 8.5 مهلة استكمال المسودة\\n\\nيجب تقديم الطلب خلال 40 يوم عمل من تاريخ بدء عملية الطلب على المنصة (يمكن الحفظ كمسودة في تلك الفترة). بعد انتهاء هذه المهلة يغلق الطلب.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 8.6 وقت الاستلام\\n\\nالطلبات المستلمة بعد الساعة 3:00 مساء في اي يوم عمل تعامل كانها استلمت في يوم العمل التالي.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 9. مهل الرد والاصدار\\n\\n| المرحلة | المهلة |\\n|---|---|\\n| اصدار التوضيح من تاريخ استلام الطلب | 60 يوم عمل |\\n| اصدار التوضيح بعد استلام المعلومات الاضافية | 60 يوم عمل من تاريخ استلامها |\\n| رد مقدم الطلب على طلب معلومات اضافية | 40 يوم عمل من تاريخ ارسال الطلب |\\n\\nفي المسائل المعقدة (التي تستلزم استشارة جهات اخرى)، يجوز للهيئة طلب تمديد المهلة.\\n[AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 10. اخطاء شائعة يجب تجنبها\\n\\n1. تقديم الطلب باسم شخص طبيعي في حين يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل (لضريبة القيمة المضافة) او الشركة الام (لضريبة الشركات) باستخدام حساب المجموعة ورقم تسجيلها.\\n3. التقديم من مستشار ضريبي ليس وكيلا ضريبيا مسجلا.\\n4. عدم استكمال النموذج بالكامل.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات غير كافية او متضاربة بين النموذج والخطاب والمستندات.\\n7. غياب التحليل الفني الضريبي والمعاملة البديلة.\\n8. الاستناد الى قوانين ضريبية غير اتحادية (قوانين دول الخليج او دول اخرى).\\n9. تقديم طلب لاستثناءات ادارية او اعادة نظر او استرداد ضريبة او اعفاء من غرامات.\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته.\\n\\n[AE-PRIVATE-CLARIFICATIONS#p23:L1-L26]\\n\\n---\\n\\n## 11. هيكل الخطاب التوضيحي المقترح\\n\\n1. المعلومات الاساسية - وصف كامل ودقيق للمعاملة (المورد، المتلقي، هل هي معاملة مرة واحدة ام مستمرة، وهل سابقة ام حالية ام مستقبلية).\\n2. الطلب - سؤال واضح وموجز يركز على المسالة الضريبية المحددة، مرقم ان تعدد.\\n3. التشريعات والارشادات التي نظر فيها - نصوص قانونية ومواد وبنود وفقرات محددة، مع الاشارة الى ادلة الهيئة ذات الصلة.\\n4. التحليل الفني والتقييم - تحليل مفصل واستنتاج صريح بموقف مقدم الطلب.\\n5. المعاملة الضريبية البديلة - تحليل البديل وشرح سبب كونه اقل ملاءمة.\\n\\nاذا تعارض السؤال في النموذج مع الخطاب، تعتمد الهيئة النموذج.\\n[AE-PRIVATE-CLARIFICATIONS#p24:L1-L18]\\n[AE-PRIVATE-CLARIFICATIONS#p25:L1-L12]\\n\\n---\\n\\n## 12. المعلومات المجهولة (غير مدعومة بادلة كافية في الوثيقة)\\n\\n| العنصر | الملاحظة |\\n|---|---|\\n| هوية مقدم الطلب بالتفصيل | الوثيقة تحدد الفئات المؤهلة لكن لا تفصل آلية اثبات الهوية الذاتية |\\n| عضوية المجموعة الضريبية | الوثيقة تصف الشروط الاجرائية لكنها لا تحدد كيفية اثبات العضوية |\\n| الكيان المبلغ المعين المحلي | معرف في قائمة المصطلحات لكن تفاصيل التعيين تعود الى التشريع وليس الوثيقة |\\n| الوقائع والمستندات المطلوبة لكل نوع معاملة | الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية |\\n| نطاق الاعلانات المستقبلية للضريبة التكميلية | الوثيقة تشير الى الربع الرابع من 2026 كموعد للاعلان لكن لا تؤكد مضمون الاعلان |\\n\\n---\\n\\n## 13. المراجع التشريعية الاساسية\\n\\n- قانون الاجراءات الضريبية: المرسوم بقانون اتحادي رقم (28) لسنة 2022\\n- قانون ضريبة القيمة المضافة: المرسوم بقانون اتحادي رقم (8) لسنة 2017\\n- قانون ضريبة الشركات: المرسوم بقانون اتحادي رقم (47) لسنة 2022\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم (5) لسنة 2021 (سياسة اصدار التوضيحات) - المحدث بقرار الهيئة رقم (2) لسنة 2026\\n- قرار الهيئة رقم (5) لسنة 2024 (رد رسوم التوضيحات)\\n\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الارشاد مستند الى دليل التوضيحات الخاصة TPGPC1 الصادر في يوليو 2026. لا يعد هذا الدليل نصا ملزما قانونا ولا مشورة قانونية او ضريبية، ويجب النظر في الظروف الخاصة بكل حالة على حدة.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L1-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L7-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L16-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L22-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_3Al2kH6TQGReOJYRgq94aL",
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
          "toolUseId": "tooluse_3Al2kH6TQGReOJYRgq94aL",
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
  "number": 31,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 73126,
    "output_tokens": 27,
    "total_tokens": 73153,
    "provider_total_tokens": 73153,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 63572,
    "cache_write_input_tokens": 9553
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6409014460004983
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
            "toolUseId": "tooluse_RpzKNnqTBs7PaKUN7pmwZj",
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
        "inputTokens": 9553,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 63572,
    "cacheReadInputTokens": 63572,
    "cacheWriteInputTokenCount": 9553,
    "cacheWriteInputTokens": 9553,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 73153
  },
  "metrics": {
    "latencyMs": 1087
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_RpzKNnqTBs7PaKUN7pmwZj",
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
          "toolUseId": "tooluse_RpzKNnqTBs7PaKUN7pmwZj",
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
  "number": 32,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 73190,
    "output_tokens": 8534,
    "total_tokens": 81724,
    "provider_total_tokens": 81724,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 73125,
    "cache_write_input_tokens": 64
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 83.67685292699935
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "دعني أقصّر المحتوى لتجنب تجاوز حدود الحجم، وأقسم الحفظ."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "clarification-guide-r1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L1-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L7-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L16-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L22-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group_citation\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الامارات\\nالمرجع: TPGPC1 - يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n## 1. تعريف التوضيح الخاص\\nمستند رسمي مختوم وموقع من المدير العام للهيئة او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق لكنها قد تطلب معلومات اضافية. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n## 2. مجموعة ضريبة القيمة المضافة: من يتقدم وباي حساب\\n\\n### 2.1 مقدم الطلب\\nفي حالة المجموعة الضريبية لضريبة القيمة المضافة، يحق فقط للعضو الممثل لتلك المجموعة تقديم طلب التوضيح. لا يجوز لاي عضو آخر التقدم. [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.2 الحساب ورقم التسجيل\\nيجب التقديم من خلال حساب المجموعة الضريبية على منصة امارات تاكس وباستخدام رقم تسجيلها الضريبي الخاص بالمجموعة. لا يسمح بالتقديم من حساب العضو الممثل الشخصي او رقم تسجيله الفردي او حساب اي عضو آخر. [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9] وهو خطا شائع موثق: [AE-PRIVATE-CLARIFICATIONS#p23:L4-L8]\\n\\n### 2.3 اشتراط التسجيل\\nلضريبة القيمة المضافة والضريبة الانتقائية: لا يشترط التسجيل لنوع الضريبة شريطة ان تكون المسالة مؤهلة. [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 2.4 التشابك بين مجموعة ضريبة القيمة المضافة ومجموعة ضريبة الشركات\\nلا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في مجموعته، ما لم يكن الجميع ضمن ذات مجموعة ضريبة الشركات وكان مقدم الطلب هو الشركة الام لها. والعكس ينطبق بالمثل. [AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n## 3. المسائل المؤهلة\\nيجوز التقدم بالطلب فقط عند توافر مسالة ضريبية محددة يحيط بها الشك، مع استيفاء:\\n1. تعلق الطلب بضرائب اتحادية او غرامات ادارية ذات صلة - لا الاعفاء منها.\\n2. الاشارة الواضحة لنوع الضريبة.\\n3. تعلقه بحقائق وظروف مقدم الطلب تحديدا، لا بطرف ثالث.\\n4. تضمينه جميع المعلومات اللازمة لتحديد المعاملة الضريبية الصحيحة.\\n[AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n## 4. اسباب الرفض\\n\\n### 4.1 رفض حتمي - يتعين على الهيئة الرفض\\n\\nالفئة الاولى: مقدم الطلب غير مؤهل\\n- تقديم من شخص يمثل المقدم دون اثبات تفويض. [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]\\n- وكيل ضريبي او ممثل قانوني لا يذكر تفاصيل دافع الضريبة. [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]\\n- وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة المعنية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\n- شخص غير مسجل لضريبة الشركات (الا ان كان الطلب عن التسجيل او المقدم معفى). [AE-PRIVATE-CLARIFICATIONS#p13:L1-L2]\\n- شخص طبيعي والطلب يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- عضو في المجموعة الضريبية غير العضو الممثل او الشركة الام يتقدم بحساب المجموعة ورقم تسجيلها. [AE-PRIVATE-CLARIFICATIONS#p13:L5-L7]\\n- مستشار ضريبي ليس وكيلا ضريبيا مسجلا او ممثلا قانونيا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\nالفئة الثانية: موضوعات خارج نطاق التوضيح\\n- الاستثناءات الادارية.\\n- طلبات تقسيط الغرامات الادارية والاعفاء منها.\\n- اتفاقيات التسعير المسبق (للانواع غير المتاحة حاليا).\\n- تجزئة ضريبة المدخلات بآلية خاصة.\\n- شهادات النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- الحد الادنى للضريبة التكميلية المحلية المؤهلة (ما عدا التسجيل؛ سيعلن عن تاريخ باقي الطلبات في الربع الرابع 2026).\\n- اعادة النظر ومراجعة التقييم.\\n- اصدار شهادة الموطن الضريبي (الا للاهلية للحصول عليها).\\n[AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L1-L10]\\n\\nالفئة الثالثة: عدم الرد على طلب معلومات اضافية\\nاذا طلبت الهيئة معلومات اضافية ولم يردها مقدم الطلب خلال 40 يوم عمل، يرفض الطلب وجوبا. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 4.2 رفض جوازي - قد ترفض الهيئة\\n\\nا) طلبات غير مكتملة او غير صحيحة: غياب معلومات المسالة، غياب التحليل الفني الكافي، غياب المعاملة الضريبية البديلة (يدل على ان المسالة ليست حقيقية)، غياب المستندات الداعمة، حقول غير مكتملة، تناقض بين النموذج والمستندات، خطا في نوع الضريبة. [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\nب) لا مسالة حقيقية يحيط بها الشك: المسالة مغطاة في ارشادات سابقة، سبق اصدار توضيح لنفس المقدم بشانها، المقدم يسعى فقط لتاكيد موقفه. [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\nج) حالات تدقيق وتقييم: صدر تقييم ضريبي بشان ذات المسالة، او المقدم يخضع لتدقيق او تفتيش مرتبط بموضوع الطلب. [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\nd) حالات اخرى: سيناريو افتراضي لم ينظر فيه بجدية، طلب مشورة ضريبية لا توضيح، تاكيد مسالة واقعية لا تثبت الا بتدقيق، تاكيد معيار السعر المحايد، طلب يتعلق باكثر من ضريبة دون ان تجمعها ذات المسالة (يلزم طلبان منفصلان)، طلب اداري محض، احتمال تخطيط ضريبي او تهرب. [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\nتنبيه: عند الرفض لا ترد الرسوم الا باستثناءات القسم 6. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n## 5. الرسوم\\n\\nرسم ضريبة واحدة: 1500 درهم لكل طلب. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4]\\nرسم اكثر من ضريبة: 2250 درهم لكل طلب. [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] السبب: ارتفاع التكلفة بسبب تغطية اكثر من نوع ضريبي في طلب واحد (750 درهما اضافية).\\nعند تعدد الضرائب تصدر توضيحات منفصلة لكل نوع ضريبة. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\nالرسوم غير قابلة للاسترداد الا في الاستثناءات ادناه. الدفع عبر منصة امارات تاكس ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6]\\n\\n## 6. رد الرسوم عند سحب الطلب او عدم الاصدار\\n\\n### 6.1 حالات الرد التلقائي للرسوم\\nترد الرسوم تلقائيا (بلا طلب استرداد منفصل) اذا قررت الهيئة عدم اصدار التوضيح في:\\n1. سحب الطلب خلال يومي عمل من تاريخ تقديمه. [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]\\n2. مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل. [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]\\n3. مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم. [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]\\n4. الطلب يتعلق باجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة. [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]\\n5. الطلب مكرر لطلب آخر مقدم من ذات المقدم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه. [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]\\n6. الطلب يتعلق بموضوع تنسق الهيئة بشانه مع وزارة المالية لتعديل التشريعات. [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13]\\n\\nنافذة السحب مع الاسترداد: يومان من وقت التقديم فقط. ما بعد يومي العمل لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 6.2 مبلغ الاسترداد\\n- طلب ضريبة واحدة لم يصدر توضيحه: ترد 1500 درهم كاملة. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21]\\n- طلب اكثر من ضريبة لم يصدر اي توضيح: ترد 2250 درهما كاملة. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2]\\n- طلب اكثر من ضريبة وصدر توضيح لضريبة واحدة فقط: يرد 750 درهما فقط (الفارق بين 2250 و1500). [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8]\\n- طلب يشمل اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9]\\n\\n## 7. حدود الاعتماد على التوضيح الصادر\\n\\n### 7.1 طبيعة التوضيح وقيوده\\n- التوضيح ليس قرارا رسميا من الهيئة وبالتالي لا يخضع لاجراءات تسوية النزاعات ولا يجوز طلب اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n- ينطبق التوضيح حصرا على مقدم الطلب المحدد وعلى الاسئلة المحددة والحقائق المقدمة ونوع الضريبة المحدد. لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\\n- الهيئة ملزمة اداريا باتباع الموقف الوارد في التوضيح اذا كانت الظروف الواقعية متطابقة جوهريا مع ما ورد في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 7.2 البطلان من الاساس\\nيبطل التوضيح كانه لم يصدر في:\\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المنفذة فعليا. [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]\\n- وجود احتيال او تحريف او اخفاء حقيقة جوهرية. [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]\\n- عدم استيفاء اي شرط او افتراض نص عليه التوضيح. [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23]\\n\\n### 7.3 وقف العمل بالتوضيح (دون بطلان من الاساس)\\n- الغاء او تعديل التشريع الضريبي الذي بني عليه. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L25]\\n- اصدار الهيئة لاحقا توضيحا عاما او دليلا ارشاديا حول ذات الموضوع يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L25-L26]\\nفي هذه الحالات لا تلتزم الهيئة باخطار مقدم الطلب، وتقع عليه مسؤولية متابعة التغييرات. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\nتنبيه بشان الاعلانات اللاحقة: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان اي اعلان لاحق قد صدر او نفذ بعد ذلك التاريخ.\\n\\n### 7.4 سحب الهيئة للتوضيح\\nيجوز للهيئة سحب التوضيح؛ يجوز لمقدم الطلب الاعتماد عليه حتى تاريخ سريان السحب. التوضيح اللاحق يحل محل السابق من تاريخه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n## 8. عملية التقديم\\n\\n### 8.1 قناة التقديم\\nتقبل الطلبات حصرا عبر منصة امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 8.2 لغة الطلب والرد\\nيمكن التقديم بالعربية او الانجليزية. يصدر التوضيح بذات لغة الطلب: عربي للعربي، انجليزي للانجليزي. اختيار اللغة يلزم قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 8.3 محتوى النموذج والمستندات\\n- خطاب توضيحي: الحقائق الاساسية، الاستفسار الفني المحدد، التشريعات ذات الصلة، راي المقدم الفني، المعاملة الضريبية البديلة.\\n- ادلة مستندية (عقود، فواتير، مراسلات).\\n- اي مشورة ضريبية مستلمة من اطراف ثالثة.\\nاذا غطى الطلب اكثر من ضريبة يقدم ما سبق لكل نوع على حدة. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 8.4 صيغ الملفات وحجمها\\nصيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف الواحد: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 8.5 مهلة المسودة\\nيجب تقديم الطلب خلال 40 يوم عمل من تاريخ البدء على المنصة؛ وإلا يغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 8.6 وقت الاستلام المعتبر\\nالطلبات بعد 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n## 9. مهل الرد والاصدار\\n\\n| المرحلة | المهلة |\\n|---|---|\\n| اصدار التوضيح من تاريخ استلام الطلب | 60 يوم عمل |\\n| اصدار التوضيح بعد استلام معلومات اضافية | 60 يوم عمل من تاريخ استلامها |\\n| رد مقدم الطلب على طلب معلومات اضافية | 40 يوم عمل من تاريخ ارسال الطلب |\\n\\nفي المسائل المعقدة يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n## 10. الاخطاء الشائعة\\n\\n1. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n2. تقديم من عضو في المجموعة الضريبية غير العضو الممثل (ضريبة القيمة المضافة) او الشركة الام (ضريبة الشركات) باستخدام حساب المجموعة ورقم تسجيلها. [AE-PRIVATE-CLARIFICATIONS#p23:L5-L8]\\n3. تقديم من مستشار ضريبي ليس وكيلا ضريبيا مسجلا. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n4. عدم استكمال النموذج بالكامل. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L11]\\n5. غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L12-L12]\\n6. معلومات غير كافية او متضاربة. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n9. تقديم طلب لاستثناءات ادارية او اعادة نظر او استرداد ضريبة او اعفاء من غرامات. [AE-PRIVATE-CLARIFICATIONS#p23:L18-L20]\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n11. طلب تاكيد المعاملة الضريبية الصحيحة دون تحديد المسالة التي يحيط بها الشك. [AE-PRIVATE-CLARIFICATIONS#p23:L23-L24]\\n\\n## 11. هيكل الخطاب التوضيحي\\n\\n1. المعلومات الاساسية: كاملة وتشمل وصف المعاملة (المورد، المتلقي، مرة واحدة ام مستمرة، سابقة ام حالية ام مستقبلية). [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. الطلب: واضح وموجز، مرقم ان تعدد. اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. التشريعات والارشادات التي نظر فيها: مواد وبنود وفقرات محددة مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. التحليل الفني والتقييم: تحليل مفصل واستنتاج صريح بموقف المقدم. [AE-PRIVATE-CLARIFICATIONS#p24:L24-L25] [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. المعاملة الضريبية البديلة: تحليل البديل وشرح سبب كونه اقل ملاءمة. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n## 12. المعلومات المجهولة (null في result.json)\\n\\n| المفتاح | السبب |\\n|---|---|\\n| applicant_identity | الوثيقة تحدد الفئات المؤهلة لكن لا تفصل آلية اثبات الهوية الذاتية لمقدم الطلب |\\n| tax_group_membership | الوثيقة تصف الشروط الاجرائية لكن لا تحدد كيفية اثبات عضوية المجموعة |\\n| designated_entity | مفهوم الكيان المبلغ المعين المحلي معرف في المصطلحات لكن تفاصيل التعيين تعود الى التشريع |\\n| facts_and_documents | الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية لكل نوع معاملة |\\n| later_scope_announcement | الوثيقة تشير الى الربع الرابع 2026 لكن لا تؤكد مضمون الاعلان المستقبلي |\\n\\n## 13. المراجع التشريعية\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم (28) لسنة 2022\\n- قانون ضريبة القيمة المضافة: مرسوم بقانون اتحادي رقم (8) لسنة 2017\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم (47) لسنة 2022\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم (5) لسنة 2021 المحدث بقرار الهيئة رقم (2) لسنة 2026 (سياسة اصدار التوضيحات)\\n- قرار الهيئة رقم (5) لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. يجب النظر في الظروف الخاصة بكل حالة.\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9qq0jV63bdJapJA2JCnAeg",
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
        "inputTokens": 64,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 73125,
    "cacheReadInputTokens": 73125,
    "cacheWriteInputTokenCount": 64,
    "cacheWriteInputTokens": 64,
    "inputTokens": 1,
    "outputTokens": 8534,
    "serverToolUsage": {},
    "totalTokens": 81724
  },
  "metrics": {
    "latencyMs": 83138
  }
}
```

### Model text, verbatim

دعني أقصّر المحتوى لتجنب تجاوز حدود الحجم، وأقسم الحفظ.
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
        "text": "دعني أقصّر المحتوى لتجنب تجاوز حدود الحجم، وأقسم الحفظ."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "clarification-guide-r1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L1-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L7-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L16-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L22-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group_citation\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الامارات\\nالمرجع: TPGPC1 - يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n## 1. تعريف التوضيح الخاص\\nمستند رسمي مختوم وموقع من المدير العام للهيئة او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق لكنها قد تطلب معلومات اضافية. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n## 2. مجموعة ضريبة القيمة المضافة: من يتقدم وباي حساب\\n\\n### 2.1 مقدم الطلب\\nفي حالة المجموعة الضريبية لضريبة القيمة المضافة، يحق فقط للعضو الممثل لتلك المجموعة تقديم طلب التوضيح. لا يجوز لاي عضو آخر التقدم. [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n### 2.2 الحساب ورقم التسجيل\\nيجب التقديم من خلال حساب المجموعة الضريبية على منصة امارات تاكس وباستخدام رقم تسجيلها الضريبي الخاص بالمجموعة. لا يسمح بالتقديم من حساب العضو الممثل الشخصي او رقم تسجيله الفردي او حساب اي عضو آخر. [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9] وهو خطا شائع موثق: [AE-PRIVATE-CLARIFICATIONS#p23:L4-L8]\\n\\n### 2.3 اشتراط التسجيل\\nلضريبة القيمة المضافة والضريبة الانتقائية: لا يشترط التسجيل لنوع الضريبة شريطة ان تكون المسالة مؤهلة. [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 2.4 التشابك بين مجموعة ضريبة القيمة المضافة ومجموعة ضريبة الشركات\\nلا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في مجموعته، ما لم يكن الجميع ضمن ذات مجموعة ضريبة الشركات وكان مقدم الطلب هو الشركة الام لها. والعكس ينطبق بالمثل. [AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n## 3. المسائل المؤهلة\\nيجوز التقدم بالطلب فقط عند توافر مسالة ضريبية محددة يحيط بها الشك، مع استيفاء:\\n1. تعلق الطلب بضرائب اتحادية او غرامات ادارية ذات صلة - لا الاعفاء منها.\\n2. الاشارة الواضحة لنوع الضريبة.\\n3. تعلقه بحقائق وظروف مقدم الطلب تحديدا، لا بطرف ثالث.\\n4. تضمينه جميع المعلومات اللازمة لتحديد المعاملة الضريبية الصحيحة.\\n[AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n## 4. اسباب الرفض\\n\\n### 4.1 رفض حتمي - يتعين على الهيئة الرفض\\n\\nالفئة الاولى: مقدم الطلب غير مؤهل\\n- تقديم من شخص يمثل المقدم دون اثبات تفويض. [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]\\n- وكيل ضريبي او ممثل قانوني لا يذكر تفاصيل دافع الضريبة. [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]\\n- وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة المعنية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\n- شخص غير مسجل لضريبة الشركات (الا ان كان الطلب عن التسجيل او المقدم معفى). [AE-PRIVATE-CLARIFICATIONS#p13:L1-L2]\\n- شخص طبيعي والطلب يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- عضو في المجموعة الضريبية غير العضو الممثل او الشركة الام يتقدم بحساب المجموعة ورقم تسجيلها. [AE-PRIVATE-CLARIFICATIONS#p13:L5-L7]\\n- مستشار ضريبي ليس وكيلا ضريبيا مسجلا او ممثلا قانونيا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\nالفئة الثانية: موضوعات خارج نطاق التوضيح\\n- الاستثناءات الادارية.\\n- طلبات تقسيط الغرامات الادارية والاعفاء منها.\\n- اتفاقيات التسعير المسبق (للانواع غير المتاحة حاليا).\\n- تجزئة ضريبة المدخلات بآلية خاصة.\\n- شهادات النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- الحد الادنى للضريبة التكميلية المحلية المؤهلة (ما عدا التسجيل؛ سيعلن عن تاريخ باقي الطلبات في الربع الرابع 2026).\\n- اعادة النظر ومراجعة التقييم.\\n- اصدار شهادة الموطن الضريبي (الا للاهلية للحصول عليها).\\n[AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L1-L10]\\n\\nالفئة الثالثة: عدم الرد على طلب معلومات اضافية\\nاذا طلبت الهيئة معلومات اضافية ولم يردها مقدم الطلب خلال 40 يوم عمل، يرفض الطلب وجوبا. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 4.2 رفض جوازي - قد ترفض الهيئة\\n\\nا) طلبات غير مكتملة او غير صحيحة: غياب معلومات المسالة، غياب التحليل الفني الكافي، غياب المعاملة الضريبية البديلة (يدل على ان المسالة ليست حقيقية)، غياب المستندات الداعمة، حقول غير مكتملة، تناقض بين النموذج والمستندات، خطا في نوع الضريبة. [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\nب) لا مسالة حقيقية يحيط بها الشك: المسالة مغطاة في ارشادات سابقة، سبق اصدار توضيح لنفس المقدم بشانها، المقدم يسعى فقط لتاكيد موقفه. [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\nج) حالات تدقيق وتقييم: صدر تقييم ضريبي بشان ذات المسالة، او المقدم يخضع لتدقيق او تفتيش مرتبط بموضوع الطلب. [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\nd) حالات اخرى: سيناريو افتراضي لم ينظر فيه بجدية، طلب مشورة ضريبية لا توضيح، تاكيد مسالة واقعية لا تثبت الا بتدقيق، تاكيد معيار السعر المحايد، طلب يتعلق باكثر من ضريبة دون ان تجمعها ذات المسالة (يلزم طلبان منفصلان)، طلب اداري محض، احتمال تخطيط ضريبي او تهرب. [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\nتنبيه: عند الرفض لا ترد الرسوم الا باستثناءات القسم 6. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n## 5. الرسوم\\n\\nرسم ضريبة واحدة: 1500 درهم لكل طلب. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4]\\nرسم اكثر من ضريبة: 2250 درهم لكل طلب. [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] السبب: ارتفاع التكلفة بسبب تغطية اكثر من نوع ضريبي في طلب واحد (750 درهما اضافية).\\nعند تعدد الضرائب تصدر توضيحات منفصلة لكل نوع ضريبة. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\nالرسوم غير قابلة للاسترداد الا في الاستثناءات ادناه. الدفع عبر منصة امارات تاكس ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6]\\n\\n## 6. رد الرسوم عند سحب الطلب او عدم الاصدار\\n\\n### 6.1 حالات الرد التلقائي للرسوم\\nترد الرسوم تلقائيا (بلا طلب استرداد منفصل) اذا قررت الهيئة عدم اصدار التوضيح في:\\n1. سحب الطلب خلال يومي عمل من تاريخ تقديمه. [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]\\n2. مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل. [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]\\n3. مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم. [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]\\n4. الطلب يتعلق باجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة. [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]\\n5. الطلب مكرر لطلب آخر مقدم من ذات المقدم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه. [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]\\n6. الطلب يتعلق بموضوع تنسق الهيئة بشانه مع وزارة المالية لتعديل التشريعات. [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13]\\n\\nنافذة السحب مع الاسترداد: يومان من وقت التقديم فقط. ما بعد يومي العمل لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 6.2 مبلغ الاسترداد\\n- طلب ضريبة واحدة لم يصدر توضيحه: ترد 1500 درهم كاملة. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21]\\n- طلب اكثر من ضريبة لم يصدر اي توضيح: ترد 2250 درهما كاملة. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2]\\n- طلب اكثر من ضريبة وصدر توضيح لضريبة واحدة فقط: يرد 750 درهما فقط (الفارق بين 2250 و1500). [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8]\\n- طلب يشمل اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9]\\n\\n## 7. حدود الاعتماد على التوضيح الصادر\\n\\n### 7.1 طبيعة التوضيح وقيوده\\n- التوضيح ليس قرارا رسميا من الهيئة وبالتالي لا يخضع لاجراءات تسوية النزاعات ولا يجوز طلب اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n- ينطبق التوضيح حصرا على مقدم الطلب المحدد وعلى الاسئلة المحددة والحقائق المقدمة ونوع الضريبة المحدد. لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\\n- الهيئة ملزمة اداريا باتباع الموقف الوارد في التوضيح اذا كانت الظروف الواقعية متطابقة جوهريا مع ما ورد في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 7.2 البطلان من الاساس\\nيبطل التوضيح كانه لم يصدر في:\\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المنفذة فعليا. [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]\\n- وجود احتيال او تحريف او اخفاء حقيقة جوهرية. [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]\\n- عدم استيفاء اي شرط او افتراض نص عليه التوضيح. [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23]\\n\\n### 7.3 وقف العمل بالتوضيح (دون بطلان من الاساس)\\n- الغاء او تعديل التشريع الضريبي الذي بني عليه. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L25]\\n- اصدار الهيئة لاحقا توضيحا عاما او دليلا ارشاديا حول ذات الموضوع يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L25-L26]\\nفي هذه الحالات لا تلتزم الهيئة باخطار مقدم الطلب، وتقع عليه مسؤولية متابعة التغييرات. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\nتنبيه بشان الاعلانات اللاحقة: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان اي اعلان لاحق قد صدر او نفذ بعد ذلك التاريخ.\\n\\n### 7.4 سحب الهيئة للتوضيح\\nيجوز للهيئة سحب التوضيح؛ يجوز لمقدم الطلب الاعتماد عليه حتى تاريخ سريان السحب. التوضيح اللاحق يحل محل السابق من تاريخه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n## 8. عملية التقديم\\n\\n### 8.1 قناة التقديم\\nتقبل الطلبات حصرا عبر منصة امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 8.2 لغة الطلب والرد\\nيمكن التقديم بالعربية او الانجليزية. يصدر التوضيح بذات لغة الطلب: عربي للعربي، انجليزي للانجليزي. اختيار اللغة يلزم قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 8.3 محتوى النموذج والمستندات\\n- خطاب توضيحي: الحقائق الاساسية، الاستفسار الفني المحدد، التشريعات ذات الصلة، راي المقدم الفني، المعاملة الضريبية البديلة.\\n- ادلة مستندية (عقود، فواتير، مراسلات).\\n- اي مشورة ضريبية مستلمة من اطراف ثالثة.\\nاذا غطى الطلب اكثر من ضريبة يقدم ما سبق لكل نوع على حدة. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 8.4 صيغ الملفات وحجمها\\nصيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف الواحد: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 8.5 مهلة المسودة\\nيجب تقديم الطلب خلال 40 يوم عمل من تاريخ البدء على المنصة؛ وإلا يغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 8.6 وقت الاستلام المعتبر\\nالطلبات بعد 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n## 9. مهل الرد والاصدار\\n\\n| المرحلة | المهلة |\\n|---|---|\\n| اصدار التوضيح من تاريخ استلام الطلب | 60 يوم عمل |\\n| اصدار التوضيح بعد استلام معلومات اضافية | 60 يوم عمل من تاريخ استلامها |\\n| رد مقدم الطلب على طلب معلومات اضافية | 40 يوم عمل من تاريخ ارسال الطلب |\\n\\nفي المسائل المعقدة يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n## 10. الاخطاء الشائعة\\n\\n1. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n2. تقديم من عضو في المجموعة الضريبية غير العضو الممثل (ضريبة القيمة المضافة) او الشركة الام (ضريبة الشركات) باستخدام حساب المجموعة ورقم تسجيلها. [AE-PRIVATE-CLARIFICATIONS#p23:L5-L8]\\n3. تقديم من مستشار ضريبي ليس وكيلا ضريبيا مسجلا. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n4. عدم استكمال النموذج بالكامل. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L11]\\n5. غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L12-L12]\\n6. معلومات غير كافية او متضاربة. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n9. تقديم طلب لاستثناءات ادارية او اعادة نظر او استرداد ضريبة او اعفاء من غرامات. [AE-PRIVATE-CLARIFICATIONS#p23:L18-L20]\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n11. طلب تاكيد المعاملة الضريبية الصحيحة دون تحديد المسالة التي يحيط بها الشك. [AE-PRIVATE-CLARIFICATIONS#p23:L23-L24]\\n\\n## 11. هيكل الخطاب التوضيحي\\n\\n1. المعلومات الاساسية: كاملة وتشمل وصف المعاملة (المورد، المتلقي، مرة واحدة ام مستمرة، سابقة ام حالية ام مستقبلية). [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. الطلب: واضح وموجز، مرقم ان تعدد. اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. التشريعات والارشادات التي نظر فيها: مواد وبنود وفقرات محددة مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. التحليل الفني والتقييم: تحليل مفصل واستنتاج صريح بموقف المقدم. [AE-PRIVATE-CLARIFICATIONS#p24:L24-L25] [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. المعاملة الضريبية البديلة: تحليل البديل وشرح سبب كونه اقل ملاءمة. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n## 12. المعلومات المجهولة (null في result.json)\\n\\n| المفتاح | السبب |\\n|---|---|\\n| applicant_identity | الوثيقة تحدد الفئات المؤهلة لكن لا تفصل آلية اثبات الهوية الذاتية لمقدم الطلب |\\n| tax_group_membership | الوثيقة تصف الشروط الاجرائية لكن لا تحدد كيفية اثبات عضوية المجموعة |\\n| designated_entity | مفهوم الكيان المبلغ المعين المحلي معرف في المصطلحات لكن تفاصيل التعيين تعود الى التشريع |\\n| facts_and_documents | الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية لكل نوع معاملة |\\n| later_scope_announcement | الوثيقة تشير الى الربع الرابع 2026 لكن لا تؤكد مضمون الاعلان المستقبلي |\\n\\n## 13. المراجع التشريعية\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم (28) لسنة 2022\\n- قانون ضريبة القيمة المضافة: مرسوم بقانون اتحادي رقم (8) لسنة 2017\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم (47) لسنة 2022\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم (5) لسنة 2021 المحدث بقرار الهيئة رقم (2) لسنة 2026 (سياسة اصدار التوضيحات)\\n- قرار الهيئة رقم (5) لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. يجب النظر في الظروف الخاصة بكل حالة.\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9qq0jV63bdJapJA2JCnAeg",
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
          "toolUseId": "tooluse_9qq0jV63bdJapJA2JCnAeg",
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
  "number": 33,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 81791,
    "output_tokens": 400,
    "total_tokens": 82191,
    "provider_total_tokens": 82191,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 73189,
    "cache_write_input_tokens": 8601
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.659898773999885
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحاول حفظ الملفَّين بشكل منفصل لتحديد أين المشكلة تحديدًا."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "test-json-only",
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_lV5svmagtSdm2mbz1jAFmB",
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
        "inputTokens": 8601,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 73189,
    "cacheReadInputTokens": 73189,
    "cacheWriteInputTokenCount": 8601,
    "cacheWriteInputTokens": 8601,
    "inputTokens": 1,
    "outputTokens": 400,
    "serverToolUsage": {},
    "totalTokens": 82191
  },
  "metrics": {
    "latencyMs": 4153
  }
}
```

### Model text, verbatim

أحاول حفظ الملفَّين بشكل منفصل لتحديد أين المشكلة تحديدًا.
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

```json
[
  {
    "content": [
      {
        "text": "أحاول حفظ الملفَّين بشكل منفصل لتحديد أين المشكلة تحديدًا."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "test-json-only",
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_lV5svmagtSdm2mbz1jAFmB",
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
          "toolUseId": "tooluse_lV5svmagtSdm2mbz1jAFmB",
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
  "number": 34,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 82258,
    "output_tokens": 121,
    "total_tokens": 82379,
    "provider_total_tokens": 82379,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 81790,
    "cache_write_input_tokens": 467
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1003591640001105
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
              "request_id": "minimal-test-abc123",
              "expected_revision": 0,
              "texts": "[{\"name\":\"result.json\",\"content\":\"{\\\"scope\\\":\\\"vat_group\\\"}\"}],\n\"copies\": [],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_x95LrI9kEGvrvUA5zNTJmM",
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
        "inputTokens": 467,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 81790,
    "cacheReadInputTokens": 81790,
    "cacheWriteInputTokenCount": 467,
    "cacheWriteInputTokens": 467,
    "inputTokens": 1,
    "outputTokens": 121,
    "serverToolUsage": {},
    "totalTokens": 82379
  },
  "metrics": {
    "latencyMs": 1564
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
          "input": {
            "request_id": "minimal-test-abc123",
            "expected_revision": 0,
            "texts": "[{\"name\":\"result.json\",\"content\":\"{\\\"scope\\\":\\\"vat_group\\\"}\"}],\n\"copies\": [],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_x95LrI9kEGvrvUA5zNTJmM",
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
          "toolUseId": "tooluse_x95LrI9kEGvrvUA5zNTJmM",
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
  "number": 35,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 82446,
    "output_tokens": 143,
    "total_tokens": 82589,
    "provider_total_tokens": 82589,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 82257,
    "cache_write_input_tokens": 188
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.956326251000064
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
              "request_id": "minimal-test-001",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"scope\":\"vat_group\"}"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_jJ3iGnoHmyBhNJJmaOGwnu",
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
        "inputTokens": 188,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 82257,
    "cacheReadInputTokens": 82257,
    "cacheWriteInputTokenCount": 188,
    "cacheWriteInputTokens": 188,
    "inputTokens": 1,
    "outputTokens": 143,
    "serverToolUsage": {},
    "totalTokens": 82589
  },
  "metrics": {
    "latencyMs": 1406
  }
}
```

## API call 36

[Full submitted request](api_calls/036.request.json) · [Native provider response](api_calls/036.response.json)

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

69 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "minimal-test-001",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\"scope\":\"vat_group\"}"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_jJ3iGnoHmyBhNJJmaOGwnu",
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
          "toolUseId": "tooluse_jJ3iGnoHmyBhNJJmaOGwnu",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "9c5dab78019e3d649044e451793881392c2d90fbb0e4ccbd0768df892816625c",
                    "bytes": 21
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "أعد توجيه الدليل إلى طلب توضيح بشأن الضريبة التكميلية بدلاً من مجموعة ضريبة القيمة المضافة، مع التركيز على الكيان المبلغ المعين محلياً وحدود المسائل التي يقبلها الإصدار المتاح. لم يقدم إعلان أحدث أو بيانات كيان. حافظ على شرح الرسوم والمدد والاعتماد على التوضيح والمجهولات، واحفظ مراجعة كاملة."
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
  "number": 36,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 82877,
    "output_tokens": 110,
    "total_tokens": 82987,
    "provider_total_tokens": 82987,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 82445,
    "cache_write_input_tokens": 429
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9995401069991203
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 10,
              "start_line": 1,
              "max_lines": 28
            },
            "name": "read_document",
            "toolUseId": "tooluse_vY9yVL9nzjY77DdBTrrklH",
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
        "inputTokens": 429,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 82445,
    "cacheReadInputTokens": 82445,
    "cacheWriteInputTokenCount": 429,
    "cacheWriteInputTokens": 429,
    "inputTokens": 3,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 82987
  },
  "metrics": {
    "latencyMs": 1482
  }
}
```

## API call 37

[Full submitted request](api_calls/037.request.json) · [Native provider response](api_calls/037.response.json)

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

71 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 10,
            "start_line": 1,
            "max_lines": 28
          },
          "name": "read_document",
          "toolUseId": "tooluse_vY9yVL9nzjY77DdBTrrklH",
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
          "toolUseId": "tooluse_vY9yVL9nzjY77DdBTrrklH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 10,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".4معايير األهلية"
                  },
                  {
                    "line": 2,
                    "text": "هناك معياران من معايير األهلية تجب مراعاتهما ،أولهما ما إذا كان الشخص المعني مؤهالً لتقديم طلب توضيح ،وثانيهما ما"
                  },
                  {
                    "line": 3,
                    "text": "إذا كان الطلب المحدد مؤهالً للنظر فيه بموجب عملية التوضيح."
                  },
                  {
                    "line": 4,
                    "text": "األشخاص المؤهلون        4.1"
                  },
                  {
                    "line": 5,
                    "text": "يجوز للشخص الذي يسعى للحصول على توضيح بشأن مسألة ضريبية يحيط بها الشك أن يتقدم بطلب توضيح."
                  },
                  {
                    "line": 6,
                    "text": "في حالة المجموعة الضريبية ،يُسمح فقط للعضو الممثل لتلك المجموعة الضريبية بتقديم طلب التوضيح ،على أن يتم تقديم طلب"
                  },
                  {
                    "line": 7,
                    "text": "التوضيح من خالل حساب المجموعة الضريبية على إمارات تاكس وباستخدام رقم تسجيلها الضريبي ،أي أنه ال يُسمح بتقديم"
                  },
                  {
                    "line": 8,
                    "text": "طلب التوضيح من خالل حساب العضو الممثل على إمارات تاكس أو باستخدام رقم تسجيليه الضريبي أو حساب أو رقم التسجيل"
                  },
                  {
                    "line": 9,
                    "text": "الضريبي ألي عضو آخر من أعضاء المجموعة الضريبية."
                  },
                  {
                    "line": 10,
                    "text": "وتجدر اإلشارة إلى أنه هناك أنواعا ً مختلفة من المجموعات الضريبية ،على سبيل المثال المجموعات الضريبية لضريبة القيمة"
                  },
                  {
                    "line": 11,
                    "text": "المضافة والمجموعات الضريبية لضريبة الشركات .ال يجوز للعضو الممثل لمجموعة ضريبية لضريبة القيمة المضافة التق ّدم"
                  },
                  {
                    "line": 12,
                    "text": "بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في المجموعة الضريبية لضريبة القيمة المضافة التي ينتمي إليها ،ما لم يكن"
                  },
                  {
                    "line": 13,
                    "text": "األشخاص جزءا ً من ذات المجموعة الضريبية لضريبة الشركات وكان الشخص هو أيضا ً الشركة األ ُ ّم لتلك المجموعة الضريبية."
                  },
                  {
                    "line": 14,
                    "text": "بالمثل ،ال يجوز للعضو الممثل لمجموعة ضريبية لضريبة الشركات التق ّدم بطلب توضيح لضريبة القيمة المضافة فيما يتعلق"
                  },
                  {
                    "line": 15,
                    "text": "بعضو في المجموعة الضريبية لضريبة الشركات التي ينتمي إليها ،ما لم يكن األشخاص جزءاً من ذات المجموعة الضريبية"
                  },
                  {
                    "line": 16,
                    "text": "لضريبة القيمة المضافة وكان ُمقدّم الطلب هو أيضا ً العضو الممثل لتلك المجموعة الضريبية."
                  },
                  {
                    "line": 17,
                    "text": "في حالة التوضيح المتعلق بالضريبة التكميلية ،إذا تم تعيين كيان مبلغ معين محلي ،يكون الكيان المبلغ المعين المحلي فقط هو"
                  },
                  {
                    "line": 18,
                    "text": "الذي يجوز له تقديم طلب توضيح نيابةً عن كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها."
                  },
                  {
                    "line": 19,
                    "text": "الوكالء الضريبيون والممثلون القانونيون"
                  },
                  {
                    "line": 20,
                    "text": "يجوز للوكيل الضريبي أو الممثل القانوني للشخص (أو المجموعة الضريبية) التق ّدم بطلب نيابةً عن الشخص."
                  },
                  {
                    "line": 21,
                    "text": "تجدر اإلشارة إلى أنه يجوز تقديم طلب التوضيح نيابةً عن الشخص فقط من قبل وكيل ضريبي ُمسجل لدى الهيئة لنوع الضريبة"
                  },
                  {
                    "line": 22,
                    "text": "المحدد الذي يتعلق به الطلب .في هذه الحالة ،يجب ذكر اسم دافع الضريبة المعني في طلب التوضيح ،أي أنه يجب تقديم الطلب"
                  },
                  {
                    "line": 23,
                    "text": "باسم دافع الضريبة وباستخدام رقم تسجيله الضريبي ،بحسب الحال."
                  },
                  {
                    "line": 24,
                    "text": "9                                                                   التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 37,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 84999,
    "output_tokens": 109,
    "total_tokens": 85108,
    "provider_total_tokens": 85108,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 82874,
    "cache_write_input_tokens": 2124
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0418051319993538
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 28,
              "page": 11,
              "start_line": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_ssNwLU08KgTMylaSFH1zkK",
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
        "inputTokens": 2124,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 82874,
    "cacheReadInputTokens": 82874,
    "cacheWriteInputTokenCount": 2124,
    "cacheWriteInputTokens": 2124,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 85108
  },
  "metrics": {
    "latencyMs": 1534
  }
}
```

## API call 38

[Full submitted request](api_calls/038.request.json) · [Native provider response](api_calls/038.response.json)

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

73 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 28,
            "page": 11,
            "start_line": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_ssNwLU08KgTMylaSFH1zkK",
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
          "toolUseId": "tooluse_ssNwLU08KgTMylaSFH1zkK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 11,
                "total_lines": 28,
                "start_line": 14,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 14,
                    "text": "توضيحات ضريبة الشركات"
                  },
                  {
                    "line": 15,
                    "text": "بالنسبة لضريبة الشركات ،يجوز فقط لمقدمي الطلبات المسجلين لضريبة الشركات التقدم بطلب للحصول على توضيح ،ما لم"
                  },
                  {
                    "line": 16,
                    "text": "يكن طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من شخص ُمعفى وفقا ً لما هو محدد بموجب البند ( )1من المادة ( )4من قانون"
                  },
                  {
                    "line": 17,
                    "text": "ضريبة الشركات."
                  },
                  {
                    "line": 18,
                    "text": "توضيحات الضريبة التكميلية"
                  },
                  {
                    "line": 19,
                    "text": "يجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم بطلب للحصول على توضيح بشأن الضريبة التكميلية ،ما لم يكن"
                  },
                  {
                    "line": 20,
                    "text": "طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من كيان مستثنى 4أو كيان استثماري موجود في الدولة5."
                  },
                  {
                    "line": 21,
                    "text": "ُ"
                  },
                  {
                    "line": 22,
                    "text": "توضيحات الضريبة االنتقائية وضريبة القيمة المضافة"
                  },
                  {
                    "line": 23,
                    "text": "يكون دافعو الضرائب مؤهلين للتقدم بطلب للحصول على هذه التوضيحات ،بغض النظر ع ّما إذا كان الشخص مسجالً لنوع"
                  },
                  {
                    "line": 24,
                    "text": "الضريبة المحدد أم ال ،شريطة أن تكون المسألة مؤهلةً كما هو موضح في القسم .4.2"
                  },
                  {
                    "line": 25,
                    "text": "3قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 26,
                    "text": "4المادة ( )5-1من تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة."
                  },
                  {
                    "line": 27,
                    "text": "5المادة ( )3-2من تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة"
                  },
                  {
                    "line": 28,
                    "text": "10                                                                     التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 38,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 86280,
    "output_tokens": 109,
    "total_tokens": 86389,
    "provider_total_tokens": 86389,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 84998,
    "cache_write_input_tokens": 1281
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.807853135998812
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 29,
              "page": 13,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_vN5V3DQWomLCqphFEotLfX",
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
        "inputTokens": 1281,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 84998,
    "cacheReadInputTokens": 84998,
    "cacheWriteInputTokenCount": 1281,
    "cacheWriteInputTokens": 1281,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 86389
  },
  "metrics": {
    "latencyMs": 1303
  }
}
```

## API call 39

[Full submitted request](api_calls/039.request.json) · [Native provider response](api_calls/039.response.json)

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

75 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 29,
            "page": 13,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_vN5V3DQWomLCqphFEotLfX",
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
          "toolUseId": "tooluse_vN5V3DQWomLCqphFEotLfX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 13,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "شخص غير مسجل لضريبة الشركات ،ما لم يكن طلب التوضيح يتعلق بالتسجيل ،أو يت ّم تقديمه من قبل شخص ُمعفى،                    •"
                  },
                  {
                    "line": 2,
                    "text": "على النحو المحدد بموجب البند ( )1من المادة ( )4من قانون ضريبة الشركات."
                  },
                  {
                    "line": 3,
                    "text": "شخص طبيعي ،في حين ّ"
                  },
                  {
                    "line": 4,
                    "text": "أن طلب التوضيح يتعلق بشخص اعتباري.                                   •"
                  },
                  {
                    "line": 5,
                    "text": "عضو في المجموعة الضريبية ذات الصلة ،بخالف العضو الممثل /الشركة األ ُ ّم لتلك المجموعة الضريبية ،من خالل حساب            •"
                  },
                  {
                    "line": 6,
                    "text": "صين بالمجموعة الضريبية."
                  },
                  {
                    "line": 7,
                    "text": "إمارات تاكس وباستخدام رقم التسجيل الضريبي الخا ّ"
                  },
                  {
                    "line": 8,
                    "text": "كيان يكون عضوا ً في مجموعة مؤسسات متعددة الجنسيات في حال تعيين كيان مبلغ معين محلي (بدالً من قيام الكيان                •"
                  },
                  {
                    "line": 9,
                    "text": "المبلغ المعين المحلي باستخدام حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية"
                  },
                  {
                    "line": 10,
                    "text": "على مستوى المجموعة المخصص للكيان المبلغ المعين المحلي)."
                  },
                  {
                    "line": 11,
                    "text": "مستشار ضريبي أو أي شخص آخر نيابةً عن دافع الضريبة ،إذا كان ذلك الشخص غير مسجل لدى الهيئة كوكيل ضريبي                    •"
                  },
                  {
                    "line": 12,
                    "text": "أو في حال لم يكن معينا ً كممثل قانوني لدافع الضريبة."
                  },
                  {
                    "line": 13,
                    "text": "يجب على ُمقدّم الطلب تقديم طلب التوضيح باستخدام حسابه الشخصي على منصة إمارات تاكس (أو من خالل وكيل ضريبي)."
                  },
                  {
                    "line": 14,
                    "text": "في حالة المجموعة الضريبية ،يجب على العضو الممثل /الشركة األم لتلك المجموعة الضريبية تقديم طلب التوضيح باستخدام"
                  },
                  {
                    "line": 15,
                    "text": "حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالمجموعة الضريبية .وفي حالة توضيحات الضريبة التكميلية ،إذا تم"
                  },
                  {
                    "line": 16,
                    "text": "تعيين كيان مبلغ معين محلي ،يجب تقديم طلب التوضيح من خالل حساب إمارات تاكس ورقم التسجيل الضريبي الخاص"
                  },
                  {
                    "line": 17,
                    "text": "بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة والذي تم إصداره للكيان المبلغ المعين المحلي) .إذا كان ُمقدّم الطلب"
                  },
                  {
                    "line": 18,
                    "text": "مسجالً لنوع الضريبة ذي الصلة ولم يقدم طلب التوضيح عبر حسابه الشخصي على منصة إمارات تاكس ،سيت ّم رفض الطلب."
                  },
                  {
                    "line": 19,
                    "text": "4.3.2الحاالت التي تكون خارج نطاق عملية التوضيح"
                  },
                  {
                    "line": 20,
                    "text": "تقوم الهيئة برفض طلبات التوضيح ال ُمقدّمة فيما يتعلق بالموضوعات اآلتية ،حيث أنها تقع خارج نطاق عملية التوضيح:"
                  },
                  {
                    "line": 21,
                    "text": "االستثناءات اإلدارية.   •"
                  },
                  {
                    "line": 22,
                    "text": "الغرامات اإلدارية – طلبات تقسيط الغرامات اإلدارية واإلعفاء منها.      •"
                  },
                  {
                    "line": 23,
                    "text": "اتفاقيات التسعير المسبقة – تقوم الهيئة حاليا ً بقبول طلبات اتفاقيات التسعير المسبقة األحادية بشأن المعامالت بين أطراف   •"
                  },
                  {
                    "line": 24,
                    "text": "ذوي عالقة التي تتم محليا ً فقط .وستقوم الهيئة باإلعالن عن تاريخ البدء بقبول الطلبات المتعلقة باألنواع األخرى من"
                  },
                  {
                    "line": 25,
                    "text": "اتفاقيات التسعير المسبقة في الموعد المناسب"
                  },
                  {
                    "line": 26,
                    "text": "تجزئة ضريبة المدخالت – طلب استخدام آلية تجزئة خاصة و/أو نسبة استرداد ُمح ّددة.          •"
                  },
                  {
                    "line": 27,
                    "text": "شهادة نشاط تجاري.      •"
                  },
                  {
                    "line": 28,
                    "text": "مسائل /استفسارات متعلقة بنظام تكنولوجيا المعلومات.      •"
                  },
                  {
                    "line": 29,
                    "text": "12                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 39,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 88513,
    "output_tokens": 109,
    "total_tokens": 88622,
    "provider_total_tokens": 88622,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 86279,
    "cache_write_input_tokens": 2233
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9302963809986977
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 10,
              "page": 14,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_hZPmAiT2WFbkqf5wxNcxO8",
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
        "inputTokens": 2233,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 86279,
    "cacheReadInputTokens": 86279,
    "cacheWriteInputTokenCount": 2233,
    "cacheWriteInputTokens": 2233,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 88622
  },
  "metrics": {
    "latencyMs": 1479
  }
}
```

## API call 40

[Full submitted request](api_calls/040.request.json) · [Native provider response](api_calls/040.response.json)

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

77 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 10,
            "page": 14,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_hZPmAiT2WFbkqf5wxNcxO8",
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
          "toolUseId": "tooluse_hZPmAiT2WFbkqf5wxNcxO8",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 14,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 10,
                "next_line": 11,
                "lines": [
                  {
                    "line": 1,
                    "text": "الح ّد األدنى للضريبة التكميلية المحلية المؤهلة – ما لم يكن طلب التوضيح يتعلق باستفسار حول التسجيل .سيتم اإلعالن         •"
                  },
                  {
                    "line": 2,
                    "text": "عن تاريخ طلبات التوضيح المتعلقة بكافة جوانب تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة في الربع الرابع"
                  },
                  {
                    "line": 3,
                    "text": "من سنة .2026"
                  },
                  {
                    "line": 4,
                    "text": "إعادة النظر.     •"
                  },
                  {
                    "line": 5,
                    "text": "مراجعة التقييم الضريبي.      •"
                  },
                  {
                    "line": 6,
                    "text": "إصدار شهادة الموطن الضريبي ،ما لم يكن الطلب يتعلق بما إذا كان الشخص مؤهالً للتقدم بطلب للحصول على شهادة                  •"
                  },
                  {
                    "line": 7,
                    "text": "موطن ضريبي."
                  },
                  {
                    "line": 8,
                    "text": "تقع العديد من الحاالت المذكورة أعاله خارج نطاق خدمة التوضيحات ،نظرا ً لتوفر خدمة بديلة لكل نوع من هذه الطلبات على"
                  },
                  {
                    "line": 9,
                    "text": "وجه التحديد .ويمكن الوصول إلى هذه الخدمات عبر موقع الهيئة اإللكتروني على العنوان اآلتي:"
                  },
                  {
                    "line": 10,
                    "text": "https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 40,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 89551,
    "output_tokens": 109,
    "total_tokens": 89660,
    "provider_total_tokens": 89660,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 88512,
    "cache_write_input_tokens": 1038
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.837914671999897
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "max_lines": 12,
              "page": 4,
              "start_line": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_VNOTIwLIwhrVn2H9lbZnTW",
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
        "inputTokens": 1038,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 88512,
    "cacheReadInputTokens": 88512,
    "cacheWriteInputTokenCount": 1038,
    "cacheWriteInputTokens": 1038,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 89660
  },
  "metrics": {
    "latencyMs": 1368
  }
}
```

## API call 41

[Full submitted request](api_calls/041.request.json) · [Native provider response](api_calls/041.response.json)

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

79 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 12,
            "page": 4,
            "start_line": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_VNOTIwLIwhrVn2H9lbZnTW",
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
          "toolUseId": "tooluse_VNOTIwLIwhrVn2H9lbZnTW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 4,
                "total_lines": 23,
                "start_line": 9,
                "end_line": 20,
                "next_line": 21,
                "lines": [
                  {
                    "line": 9,
                    "text": "الضريبة التكميلية :الضريبة التي ت ُفرض بموجب قرار مجلس الوزراء رقم ( )142لسنة .2024"
                  },
                  {
                    "line": 10,
                    "text": "القانون الضريبي :أي قانون اتحادي ت ُفرض بموجبه الضريبة."
                  },
                  {
                    "line": 11,
                    "text": "الكيان المبلغ المعين المحلي :يعني أيا ً مما يلي:"
                  },
                  {
                    "line": 12,
                    "text": "(أ) كيان عضو يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء مجموعة رئيسية محلية أو"
                  },
                  {
                    "line": 13,
                    "text": "مجموعة فرعية محلية مملوكة بنسبة أقلية أو كيان هجين عكسي."
                  },
                  {
                    "line": 14,
                    "text": "(ب) مشروع مشترك أو مشروع مشترك تابع يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء"
                  },
                  {
                    "line": 15,
                    "text": "مجموعة مشاريع مشتركة محلية."
                  },
                  {
                    "line": 16,
                    "text": "عرفة بموجب قانون ضريبة الشركات أو قانون ضريبة القيمة المضافة،"
                  },
                  {
                    "line": 17,
                    "text": "المجموعة الضريبية :المجموعة الضريبية كما هي ُم ّ"
                  },
                  {
                    "line": 18,
                    "text": "حسب ما يقضي السياق."
                  },
                  {
                    "line": 19,
                    "text": "المسجل :الخاضع للضريبة الذي تم إصدار رقم تسجيل ضريبي له."
                  },
                  {
                    "line": 20,
                    "text": "الممثل القانوني :الولي أو الوصي أو القيم بالنسبة لفاقدي األهلية وناقصيها أو أمين التفليسة المعين من قبل المحكمة بالنسبة"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 41,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 90705,
    "output_tokens": 11988,
    "total_tokens": 102693,
    "provider_total_tokens": 102693,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 89550,
    "cache_write_input_tokens": 1154
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 118.9753080520004
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جمعت كل ما أحتاجه. الآن أُعِدّ الملفَّين المحدَّثَين في حزمة واحدة."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "top-up-tax-guide-v2",
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"top_up_tax\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"scope_top_up_tax\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p11:L18-L20\\\",\\n    \\\"designated_entity_filing_role\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L17-L18\\\",\\n    \\\"designated_entity_account_rule\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p13:L8-L10\\\",\\n    \\\"designated_entity_account_rule_positive\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p13:L14-L18\\\",\\n    \\\"top_up_scope_registration_only\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L1-L3\\\",\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L1-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L7-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L16-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L22-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\"\\n  },\\n  \\\"_unknown_notes\\\": {\\n    \\\"applicant_identity\\\": \\\"الوثيقة تحدد فئات المقدمين المؤهلين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي بالتفصيل\\\",\\n    \\\"tax_group_membership\\\": \\\"الوثيقة تصف الشروط الاجرائية لكنها لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات\\\",\\n    \\\"designated_entity\\\": \\\"تعريف الكيان المبلغ المعين المحلي وارد في المصطلحات لكن تفاصيل آلية تعيينه تعود الى التشريع وقرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة\\\",\\n    \\\"facts_and_documents\\\": \\\"الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات المطلوبة لكل معاملة من معاملات الضريبة التكميلية\\\",\\n    \\\"later_scope_announcement\\\": \\\"الوثيقة تشير صراحة الى ان تاريخ قبول باقي طلبات توضيح الضريبة التكميلية سيعلن في الربع الرابع من 2026 لكن لا يمكن الاستنتاج من تاريخ حفظ الدليل ان ذلك الاعلان قد صدر او نفذ\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الامارات\\n## الضريبة التكميلية - الكيان المبلغ المعين المحلي\\nالمرجع: TPGPC1 - يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. تعريف التوضيح الخاص\\n\\nالتوضيح الخاص مستند رسمي مختوم وموقع من المدير العام للهيئة الاتحادية للضرائب او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات والمستندات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق لكنها قد تطلب معلومات اضافية عند الحاجة.\\n[AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n---\\n\\n## 2. التركيز: الضريبة التكميلية والكيان المبلغ المعين المحلي\\n\\n### 2.1 تعريف الكيان المبلغ المعين المحلي\\n\\nالكيان المبلغ المعين المحلي يعني اي مما يلي:\\n\\n**(ا)** كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي.\\n\\n**(ب)** مشروع مشترك او مشروع مشترك تابع يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة مشاريع مشتركة محلية.\\n[AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 من يتقدم بطلب التوضيح عند تعيين كيان مبلغ معين محلي?\\n\\nاذا تم تعيين كيان مبلغ معين محلي، **يكون الكيان المبلغ المعين المحلي فقط هو الذي يجوز له تقديم طلب توضيح** نيابة عن اي كيان او منشاة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها.\\n[AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\\n\\nلا يجوز لاي كيان عضو آخر في المجموعة - حتى لو كان المعني مباشرة بالمسالة الضريبية - ان يتقدم بالطلب بنفسه اذا كان قد جرى تعيين كيان مبلغ معين محلي.\\n[AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 باي حساب ورقم تسجيل?\\n\\nيجب تقديم طلب توضيح الضريبة التكميلية **من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الذي صدر للكيان المبلغ المعين المحلي تحديدا.\\n[AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n\\nيلزم التقديم عبر الحساب الصحيح: اذا كان مقدم الطلب مسجلا لنوع الضريبة ذي الصلة ولم يقدم الطلب عبر حسابه الشخصي على المنصة، سيُرفض الطلب وجوبا.\\n[AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 اشتراط التسجيل\\n\\nيجوز فقط لمقدمي الطلبات **المسجلين للضريبة التكميلية** التقدم بطلب توضيح بشانها، ما لم يكن الطلب متعلقا بالتسجيل، او مقدما من كيان مستثنى (المادة 5-1 من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة) او كيان استثماري موجود في الدولة (المادة 3-2 من ذات التشريع).\\n[AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n---\\n\\n## 3. حدود المسائل المقبولة في الاصدار الحالي\\n\\n### 3.1 ما يمكن توضيحه الان\\n\\nفي ظل الاصدار الحالي من الدليل (يوليو 2026)، **المسالة الوحيدة المقبولة** من طلبات التوضيح المتعلقة بالضريبة التكميلية هي:\\n\\n- **استفسارات التسجيل** للضريبة التكميلية فقط.\\n\\nكافة الجوانب الاخرى من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج نطاق التوضيح في الوقت الراهن.\\n[AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 المسائل الموقوفة: موعد الاعلان اللاحق\\n\\nستقوم الهيئة بالاعلان عن تاريخ البدء بقبول طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة **في الربع الرابع من سنة 2026**.\\n[AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n**تنبيه مهم:** لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان ذلك الاعلان قد صدر او ان نطاق المسائل المقبولة قد توسع بعد ذلك التاريخ. لا توجد بيانات اعلان احدث في المصدر المتاح.\\n\\n### 3.3 المسائل المرفوضة دائما خارج نطاق التوضيح بوجه عام\\n\\nبالاضافة الى القيد الخاص بالضريبة التكميلية اعلاه، تقع هذه الموضوعات خارج نطاق التوضيح لاي ضريبة:\\n- الاستثناءات الادارية.\\n- طلبات تقسيط الغرامات الادارية والاعفاء منها.\\n- اتفاقيات التسعير المسبق (للانواع غير المتاحة حاليا).\\n- تجزئة ضريبة المدخلات بآلية خاصة.\\n- شهادات النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- اعادة النظر ومراجعة التقييم.\\n- اصدار شهادة الموطن الضريبي (الا للاهلية للحصول عليها).\\n[AE-PRIVATE-CLARIFICATIONS#p13:L19-L29]\\n[AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n---\\n\\n## 4. المسائل المؤهلة (الشروط العامة)\\n\\nيجوز لمقدم الطلب المؤهل التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك، مع استيفاء:\\n\\n1. تعلق الطلب بضرائب اتحادية او غرامات ادارية ذات صلة - لا الاعفاء منها.\\n2. الاشارة الواضحة لنوع الضريبة (الضريبة التكميلية في هذا السياق).\\n3. تعلقه بحقائق وظروف مقدم الطلب تحديدا، لا بطرف ثالث.\\n4. تضمينه جميع المعلومات اللازمة لتحديد المعاملة الضريبية الصحيحة.\\n[AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 5. اسباب الرفض\\n\\n### 5.1 رفض حتمي - يتعين على الهيئة الرفض\\n\\n**الفئة الاولى: مقدم الطلب غير مؤهل**\\n\\n- تقديم من شخص يمثل المقدم دون اثبات التفويض. [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]\\n- وكيل ضريبي او ممثل قانوني لا يذكر تفاصيل دافع الضريبة (الاسم ورقم التسجيل). [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]\\n- وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة المعنية. ملاحظة: الوكيل المسجل لضريبة الشركات يجوز له تقديم طلب توضيح للضريبة التكميلية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\n- كيان عضو في مجموعة مؤسسات متعددة الجنسيات يتقدم بنفسه في حال تعيين كيان مبلغ معين محلي، بدلا من ان يتولى الكيان المبلغ المعين المحلي التقديم من حسابه ورقم تسجيله الخاص. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n- شخص غير مسجل للضريبة التكميلية (الا ان كان الطلب عن التسجيل، او المقدم كيان مستثنى او كيان استثماري). [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n- شخص طبيعي والطلب يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- مستشار ضريبي ليس وكيلا ضريبيا مسجلا او ممثلا قانونيا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\n**الفئة الثانية: الموضوع خارج النطاق**\\n\\n- كافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة، ما عدا التسجيل (تقبل طلبات التوضيح لباقي الجوانب فقط بعد الاعلان المنتظر في الربع الرابع 2026). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n- الموضوعات العامة خارج النطاق المذكورة في القسم 3.3 اعلاه.\\n[AE-PRIVATE-CLARIFICATIONS#p13:L19-L29]\\n\\n**الفئة الثالثة: عدم الرد على طلب معلومات اضافية**\\n\\nاذا طلبت الهيئة معلومات اضافية ولم يردها مقدم الطلب خلال **40 يوم عمل** من تاريخ ارسال الطلب، يُرفض الطلب وجوبا.\\n[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 رفض جوازي - قد ترفض الهيئة\\n\\n**(ا) طلبات غير مكتملة او غير صحيحة:**\\nغياب معلومات المسالة، غياب التحليل الفني الكافي مع الاشارات القانونية، غياب المعاملة الضريبية البديلة (يدل على ان المسالة ليست حقيقية)، غياب المستندات الداعمة، حقول غير مكتملة، تناقض بين النموذج والمستندات، خطا في نوع الضريبة.\\n[AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n[AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n**(ب) لا مسالة حقيقية يحيط بها الشك:**\\nالمسالة مغطاة في ارشادات سابقة، سبق اصدار توضيح لنفس المقدم عنها، المقدم يسعى فقط لتاكيد موقفه.\\n[AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\n**(ج) حالات تدقيق وتقييم:**\\nصدر تقييم ضريبي بشان ذات المسالة مسبقا، او المقدم يخضع لتدقيق مرتبط بموضوع الطلب.\\n[AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n**(د) حالات اخرى:**\\nسيناريو افتراضي لم ينظر فيه بجدية، طلب مشورة لا توضيح، تاكيد مسالة واقعية لا تثبت الا بتدقيق، تاكيد معيار السعر المحايد بين اطراف مرتبطة، طلب يشمل اكثر من ضريبة دون ان تجمعها ذات المسالة (يلزم طلبان منفصلان)، طلب اداري محض، احتمال تخطيط او تهرب ضريبي.\\n[AE-PRIVATE-CLARIFICATIONS#p16:L12-L27]\\n[AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\nتنبيه: عند الرفض لا ترد الرسوم الا باستثناءات القسم 7.\\n[AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 جدول الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد (الضريبة التكميلية وحدها) | 1500 درهم لكل طلب |\\n| طلب يتعلق باكثر من نوع ضريبة | 2250 درهم لكل طلب |\\n\\nالسبب في الفارق (750 درهما): ارتفاع تكلفة التقييم عند تغطية اكثر من نوع ضريبي في طلب واحد. الرسوم غير قابلة للاسترداد الا في الحالات الاستثنائية ادناه. الدفع عبر منصة امارات تاكس ببطاقة مصرفية صالحة.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 6.2 حالة الطلب متعدد الضرائب\\n\\nاذا غطى الطلب اكثر من نوع ضريبة (مثلا الضريبة التكميلية وضريبة الشركات معا لذات مسالة اعادة هيكلة)، تُدفع 2250 درهم وتصدر **توضيحات منفصلة لكل نوع ضريبة**. اذا كانت المسائل مختلفة لكل ضريبة، يلزم تقديم طلبين منفصلين.\\n[AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n[AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. رد الرسوم عند سحب الطلب او عدم الاصدار\\n\\n### 7.1 حالات الرد التلقائي\\n\\nترد الرسوم تلقائيا (بلا طلب استرداد منفصل) اذا قررت الهيئة عدم اصدار التوضيح في:\\n\\n1. **سحب الطلب خلال يومي عمل** من تاريخ تقديمه - سبب الحد: يومان فقط هي نافذة السحب مع الاسترداد المقررة في قرار الهيئة رقم (5) لسنة 2024. [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]\\n2. مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل. [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]\\n3. مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم. [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]\\n4. الطلب يتعلق باجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة. [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]\\n5. الطلب مكرر لطلب آخر مقدم من ذات المقدم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه. [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]\\n6. الطلب يتعلق بموضوع تنسق الهيئة بشانه مع وزارة المالية لتعديل التشريعات - ويجوز اعادة التقديم بعد التعديل ان ظلت ثمة مسالة يحيط بها الشك. [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13]\\n\\nنافذة السحب مع الاسترداد: **يومان من وقت التقديم فقط**. السحب بعد يومي العمل لا يستحق ردا.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n[AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 مبلغ الاسترداد\\n\\n| الحالة | المبلغ المسترد |\\n|---|---|\\n| طلب ضريبة واحدة لم يصدر توضيحه | 1500 درهم كاملة |\\n| طلب اكثر من ضريبة لم يصدر اي توضيح | 2250 درهما كاملة |\\n| طلب اكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهما (الفارق بين 2250 و1500) |\\n| طلب يشمل اكثر من نوعين وصدر توضيحان | لا يرد شيء |\\n\\nالسبب المنطقي: يُسترد فقط ما يعادل الطلبات التي لم تخدم.\\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21]\\n[AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\nفي اي حالة اخرى (رفض بسبب مسالة سبق توضيحها، سحب بعد يومي عمل) لا ترد الرسوم.\\n[AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 الطبيعة القانونية للتوضيح وقيوده\\n\\n- التوضيح **ليس قرارا رسميا** من الهيئة، وبالتالي لا يخضع لاجراءات تسوية النزاعات ولا يجوز طلب اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n- ينطبق التوضيح **حصرا** على مقدم الطلب المحدد، في شان الاسئلة المحددة، وعلى الحقائق المقدمة، ولنوع الضريبة المحدد. لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\\n- الهيئة ملزمة اداريا باتباع الموقف الوارد في التوضيح **اذا كانت الظروف الواقعية متطابقة جوهريا** مع ما ورد في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 البطلان من الاساس\\n\\nيبطل التوضيح كانه لم يصدر اطلاقا في:\\n1. الحقائق المذكورة في الطلب تختلف عن المعاملة المنفذة فعليا. [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]\\n2. وجود احتيال او تحريف او اخفاء حقيقة جوهرية. [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]\\n3. عدم استيفاء اي شرط او افتراض نص عليه التوضيح. [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23]\\n\\n### 8.3 وقف العمل بالتوضيح (دون بطلان من الاساس)\\n\\nيتوقف العمل بالتوضيح - دون ان يبطل من الاساس - في حالتين:\\n- **الغاء او تعديل التشريع الضريبي** الذي بني عليه. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L25]\\n- **اصدار الهيئة لاحقا توضيحا عاما او دليلا ارشاديا** حول ذات الموضوع يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L25-L26]\\n\\nفي هاتين الحالتين **لا تلتزم الهيئة باخطار مقدم الطلب** ولا بنشر اشعار بالسحب او التعديل. وتقع على مقدم الطلب مسؤولية متابعة التغييرات على الموقع الالكتروني للهيئة. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n**ملاحظة بشان الاعلانات اللاحقة:** لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان اي اعلان لاحق (بما في ذلك اعلان توسيع نطاق الضريبة التكميلية) قد صدر او نفذ بعد ذلك التاريخ.\\n\\n### 8.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة سحب التوضيح في اي وقت؛ يجوز لمقدم الطلب الاعتماد عليه **حتى تاريخ سريان السحب فقط**. التوضيح اللاحق يحل محل السابق من تاريخه المحدد.\\n[AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n---\\n\\n## 9. عملية التقديم\\n\\n### 9.1 قناة التقديم\\n\\nتقبل الطلبات حصرا عبر **منصة امارات تاكس**. يجب ان يكون للمقدم حساب مستخدم.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 9.2 لغة الطلب والرد\\n\\nيمكن التقديم بالعربية او الانجليزية. **يصدر التوضيح بذات لغة الطلب**: عربي للعربي، انجليزي للانجليزي. سبب القاعدة: ان اختيار اللغة يتحكم في لغة المستند الرسمي الصادر، لذا يجب اتخاذ القرار قبل البدء.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n[AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 9.3 محتوى النموذج والمستندات المطلوبة\\n\\nيجب تعبئة جميع الحقول الالزامية كاملة، ورفع:\\n1. **خطاب توضيحي**: الحقائق الاساسية، الاستفسار الفني المحدد، التشريعات ذات الصلة، راي المقدم الفني، المعاملة الضريبية البديلة.\\n2. **ادلة مستندية** (عقود، فواتير، مراسلات).\\n3. اي **مشورة ضريبية مستلمة** من اطراف ثالثة.\\n\\nاذا غطى الطلب اكثر من ضريبة يقدم ما سبق **لكل نوع ضريبة على حدة**.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 9.4 صيغ الملفات وحجمها\\n\\nصيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم **الملف الواحد: 5 ميجابايت**.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 9.5 مهلة المسودة\\n\\nيجب تقديم الطلب خلال **40 يوم عمل** من تاريخ بدء عملية الطلب على المنصة؛ بعدها يُغلق الطلب. السبب: تحديد مدة صلاحية المسودات لضمان اكتمال الطلبات في وقت مناسب.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 9.6 وقت الاستلام المعتبر\\n\\nالطلبات المستلمة بعد 3:00 مساء تعامل كانها استلمت **في يوم العمل التالي**.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 10. مهل الرد والاصدار\\n\\n| المرحلة | المهلة | السبب او الاستثناء |\\n|---|---|---|\\n| اصدار التوضيح من تاريخ استلام الطلب | 60 يوم عمل | قد تمتد في المسائل المعقدة |\\n| اصدار التوضيح بعد استلام معلومات اضافية | 60 يوم عمل من تاريخ استلامها | تبدا المدة من وقت الاستلام لا من وقت الطلب |\\n| رد مقدم الطلب على طلب معلومات اضافية | 40 يوم عمل من تاريخ ارسال الطلب | عدم الرد يؤدي الى الرفض الحتمي |\\n\\nفي المسائل المعقدة التي تستلزم استشارة جهات اخرى، يجوز للهيئة طلب تمديد مهلة الاصدار.\\n[AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 11. الاخطاء الشائعة\\n\\n1. تقديم كيان عضو في مجموعة متعددة الجنسيات بنفسه بينما جرى تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. تقديم الطلب بحساب شخصي للكيان بدلا من حساب المجموعة ورقم تسجيلها للضريبة التكميلية للركيزة الثانية. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. تقديم طلب توضيح لجوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. تقديم من مستشار ضريبي ليس وكيلا ضريبيا مسجلا. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. عدم استكمال النموذج بالكامل. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L11]\\n7. غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L12-L12]\\n8. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n9. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L14-L14]\\n10. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n11. تقديم طلب لاستثناءات ادارية او اعادة نظر او اعفاء من غرامات. [AE-PRIVATE-CLARIFICATIONS#p23:L18-L20]\\n12. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n---\\n\\n## 12. هيكل الخطاب التوضيحي المقترح\\n\\n1. **المعلومات الاساسية**: وصف كامل للمعاملة (الكيانات المعنية، هل هي مرة واحدة ام مستمرة، سابقة ام حالية ام مستقبلية). لا تُدرج معلومات اساسية جديدة في اقسام اخرى. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. **الطلب**: سؤال واضح وموجز مرقم ان تعدد. اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. **التشريعات والارشادات**: مواد وبنود وفقرات محددة من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة مع الاشارة لادلة الهيئة ذات الصلة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. **التحليل الفني والتقييم**: تحليل مفصل واستنتاج صريح بموقف مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. **المعاملة الضريبية البديلة**: تحليل البديل وشرح سبب كونه اقل ملاءمة. غياب هذا القسم يُشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n---\\n\\n## 13. المعلومات المجهولة (unknown_inputs في result.json)\\n\\n| المفتاح | السبب |\\n|---|---|\\n| applicant_identity | الوثيقة تحدد فئات المقدمين المؤهلين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي بالتفصيل |\\n| tax_group_membership | الوثيقة تصف الشروط الاجرائية لكنها لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات |\\n| designated_entity | تعريف الكيان المبلغ المعين المحلي وارد في المصطلحات لكن تفاصيل آلية تعيينه تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة |\\n| facts_and_documents | الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات المطلوبة لكل معاملة ضمن الضريبة التكميلية |\\n| later_scope_announcement | الوثيقة تشير الى الربع الرابع 2026 موعدا للاعلان لكن لا يمكن الاستنتاج من تاريخ حفظ الدليل ان الاعلان قد صدر او ان النطاق توسع |\\n\\n---\\n\\n## 14. المراجع التشريعية الاساسية\\n\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم (28) لسنة 2022\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم (47) لسنة 2022\\n- قرار مجلس الوزراء رقم (142) لسنة 2024 (فرض الضريبة التكميلية)\\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم (5) لسنة 2021 المحدث بقرار الهيئة رقم (2) لسنة 2026 (سياسة اصدار التوضيحات)\\n- قرار الهيئة رقم (5) لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\n*هذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. يجب النظر في الظروف الخاصة بكل حالة. مستند الى دليل التوضيحات الخاصة TPGPC1 يوليو 2026.*\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_XULwugQI1q7uy1tI9YytA7",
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
        "inputTokens": 1154,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 89550,
    "cacheReadInputTokens": 89550,
    "cacheWriteInputTokenCount": 1154,
    "cacheWriteInputTokens": 1154,
    "inputTokens": 1,
    "outputTokens": 11988,
    "serverToolUsage": {},
    "totalTokens": 102693
  },
  "metrics": {
    "latencyMs": 118440
  }
}
```

### Model text, verbatim

جمعت كل ما أحتاجه. الآن أُعِدّ الملفَّين المحدَّثَين في حزمة واحدة.
## API call 42

[Full submitted request](api_calls/042.request.json) · [Native provider response](api_calls/042.response.json)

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

81 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "جمعت كل ما أحتاجه. الآن أُعِدّ الملفَّين المحدَّثَين في حزمة واحدة."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "top-up-tax-guide-v2",
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"top_up_tax\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"scope_top_up_tax\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p11:L18-L20\\\",\\n    \\\"designated_entity_filing_role\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L17-L18\\\",\\n    \\\"designated_entity_account_rule\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p13:L8-L10\\\",\\n    \\\"designated_entity_account_rule_positive\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p13:L14-L18\\\",\\n    \\\"top_up_scope_registration_only\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L1-L3\\\",\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L1-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L7-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L16-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L22-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\"\\n  },\\n  \\\"_unknown_notes\\\": {\\n    \\\"applicant_identity\\\": \\\"الوثيقة تحدد فئات المقدمين المؤهلين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي بالتفصيل\\\",\\n    \\\"tax_group_membership\\\": \\\"الوثيقة تصف الشروط الاجرائية لكنها لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات\\\",\\n    \\\"designated_entity\\\": \\\"تعريف الكيان المبلغ المعين المحلي وارد في المصطلحات لكن تفاصيل آلية تعيينه تعود الى التشريع وقرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة\\\",\\n    \\\"facts_and_documents\\\": \\\"الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات المطلوبة لكل معاملة من معاملات الضريبة التكميلية\\\",\\n    \\\"later_scope_announcement\\\": \\\"الوثيقة تشير صراحة الى ان تاريخ قبول باقي طلبات توضيح الضريبة التكميلية سيعلن في الربع الرابع من 2026 لكن لا يمكن الاستنتاج من تاريخ حفظ الدليل ان ذلك الاعلان قد صدر او نفذ\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الامارات\\n## الضريبة التكميلية - الكيان المبلغ المعين المحلي\\nالمرجع: TPGPC1 - يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. تعريف التوضيح الخاص\\n\\nالتوضيح الخاص مستند رسمي مختوم وموقع من المدير العام للهيئة الاتحادية للضرائب او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات والمستندات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق لكنها قد تطلب معلومات اضافية عند الحاجة.\\n[AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n---\\n\\n## 2. التركيز: الضريبة التكميلية والكيان المبلغ المعين المحلي\\n\\n### 2.1 تعريف الكيان المبلغ المعين المحلي\\n\\nالكيان المبلغ المعين المحلي يعني اي مما يلي:\\n\\n**(ا)** كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي.\\n\\n**(ب)** مشروع مشترك او مشروع مشترك تابع يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة مشاريع مشتركة محلية.\\n[AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 من يتقدم بطلب التوضيح عند تعيين كيان مبلغ معين محلي?\\n\\nاذا تم تعيين كيان مبلغ معين محلي، **يكون الكيان المبلغ المعين المحلي فقط هو الذي يجوز له تقديم طلب توضيح** نيابة عن اي كيان او منشاة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها.\\n[AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\\n\\nلا يجوز لاي كيان عضو آخر في المجموعة - حتى لو كان المعني مباشرة بالمسالة الضريبية - ان يتقدم بالطلب بنفسه اذا كان قد جرى تعيين كيان مبلغ معين محلي.\\n[AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 باي حساب ورقم تسجيل?\\n\\nيجب تقديم طلب توضيح الضريبة التكميلية **من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الذي صدر للكيان المبلغ المعين المحلي تحديدا.\\n[AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n\\nيلزم التقديم عبر الحساب الصحيح: اذا كان مقدم الطلب مسجلا لنوع الضريبة ذي الصلة ولم يقدم الطلب عبر حسابه الشخصي على المنصة، سيُرفض الطلب وجوبا.\\n[AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 اشتراط التسجيل\\n\\nيجوز فقط لمقدمي الطلبات **المسجلين للضريبة التكميلية** التقدم بطلب توضيح بشانها، ما لم يكن الطلب متعلقا بالتسجيل، او مقدما من كيان مستثنى (المادة 5-1 من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة) او كيان استثماري موجود في الدولة (المادة 3-2 من ذات التشريع).\\n[AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n---\\n\\n## 3. حدود المسائل المقبولة في الاصدار الحالي\\n\\n### 3.1 ما يمكن توضيحه الان\\n\\nفي ظل الاصدار الحالي من الدليل (يوليو 2026)، **المسالة الوحيدة المقبولة** من طلبات التوضيح المتعلقة بالضريبة التكميلية هي:\\n\\n- **استفسارات التسجيل** للضريبة التكميلية فقط.\\n\\nكافة الجوانب الاخرى من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج نطاق التوضيح في الوقت الراهن.\\n[AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 المسائل الموقوفة: موعد الاعلان اللاحق\\n\\nستقوم الهيئة بالاعلان عن تاريخ البدء بقبول طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة **في الربع الرابع من سنة 2026**.\\n[AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n**تنبيه مهم:** لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان ذلك الاعلان قد صدر او ان نطاق المسائل المقبولة قد توسع بعد ذلك التاريخ. لا توجد بيانات اعلان احدث في المصدر المتاح.\\n\\n### 3.3 المسائل المرفوضة دائما خارج نطاق التوضيح بوجه عام\\n\\nبالاضافة الى القيد الخاص بالضريبة التكميلية اعلاه، تقع هذه الموضوعات خارج نطاق التوضيح لاي ضريبة:\\n- الاستثناءات الادارية.\\n- طلبات تقسيط الغرامات الادارية والاعفاء منها.\\n- اتفاقيات التسعير المسبق (للانواع غير المتاحة حاليا).\\n- تجزئة ضريبة المدخلات بآلية خاصة.\\n- شهادات النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- اعادة النظر ومراجعة التقييم.\\n- اصدار شهادة الموطن الضريبي (الا للاهلية للحصول عليها).\\n[AE-PRIVATE-CLARIFICATIONS#p13:L19-L29]\\n[AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n---\\n\\n## 4. المسائل المؤهلة (الشروط العامة)\\n\\nيجوز لمقدم الطلب المؤهل التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك، مع استيفاء:\\n\\n1. تعلق الطلب بضرائب اتحادية او غرامات ادارية ذات صلة - لا الاعفاء منها.\\n2. الاشارة الواضحة لنوع الضريبة (الضريبة التكميلية في هذا السياق).\\n3. تعلقه بحقائق وظروف مقدم الطلب تحديدا، لا بطرف ثالث.\\n4. تضمينه جميع المعلومات اللازمة لتحديد المعاملة الضريبية الصحيحة.\\n[AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 5. اسباب الرفض\\n\\n### 5.1 رفض حتمي - يتعين على الهيئة الرفض\\n\\n**الفئة الاولى: مقدم الطلب غير مؤهل**\\n\\n- تقديم من شخص يمثل المقدم دون اثبات التفويض. [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]\\n- وكيل ضريبي او ممثل قانوني لا يذكر تفاصيل دافع الضريبة (الاسم ورقم التسجيل). [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]\\n- وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة المعنية. ملاحظة: الوكيل المسجل لضريبة الشركات يجوز له تقديم طلب توضيح للضريبة التكميلية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\n- كيان عضو في مجموعة مؤسسات متعددة الجنسيات يتقدم بنفسه في حال تعيين كيان مبلغ معين محلي، بدلا من ان يتولى الكيان المبلغ المعين المحلي التقديم من حسابه ورقم تسجيله الخاص. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n- شخص غير مسجل للضريبة التكميلية (الا ان كان الطلب عن التسجيل، او المقدم كيان مستثنى او كيان استثماري). [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n- شخص طبيعي والطلب يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- مستشار ضريبي ليس وكيلا ضريبيا مسجلا او ممثلا قانونيا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\n**الفئة الثانية: الموضوع خارج النطاق**\\n\\n- كافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة، ما عدا التسجيل (تقبل طلبات التوضيح لباقي الجوانب فقط بعد الاعلان المنتظر في الربع الرابع 2026). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n- الموضوعات العامة خارج النطاق المذكورة في القسم 3.3 اعلاه.\\n[AE-PRIVATE-CLARIFICATIONS#p13:L19-L29]\\n\\n**الفئة الثالثة: عدم الرد على طلب معلومات اضافية**\\n\\nاذا طلبت الهيئة معلومات اضافية ولم يردها مقدم الطلب خلال **40 يوم عمل** من تاريخ ارسال الطلب، يُرفض الطلب وجوبا.\\n[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 رفض جوازي - قد ترفض الهيئة\\n\\n**(ا) طلبات غير مكتملة او غير صحيحة:**\\nغياب معلومات المسالة، غياب التحليل الفني الكافي مع الاشارات القانونية، غياب المعاملة الضريبية البديلة (يدل على ان المسالة ليست حقيقية)، غياب المستندات الداعمة، حقول غير مكتملة، تناقض بين النموذج والمستندات، خطا في نوع الضريبة.\\n[AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n[AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n**(ب) لا مسالة حقيقية يحيط بها الشك:**\\nالمسالة مغطاة في ارشادات سابقة، سبق اصدار توضيح لنفس المقدم عنها، المقدم يسعى فقط لتاكيد موقفه.\\n[AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\n**(ج) حالات تدقيق وتقييم:**\\nصدر تقييم ضريبي بشان ذات المسالة مسبقا، او المقدم يخضع لتدقيق مرتبط بموضوع الطلب.\\n[AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n**(د) حالات اخرى:**\\nسيناريو افتراضي لم ينظر فيه بجدية، طلب مشورة لا توضيح، تاكيد مسالة واقعية لا تثبت الا بتدقيق، تاكيد معيار السعر المحايد بين اطراف مرتبطة، طلب يشمل اكثر من ضريبة دون ان تجمعها ذات المسالة (يلزم طلبان منفصلان)، طلب اداري محض، احتمال تخطيط او تهرب ضريبي.\\n[AE-PRIVATE-CLARIFICATIONS#p16:L12-L27]\\n[AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\nتنبيه: عند الرفض لا ترد الرسوم الا باستثناءات القسم 7.\\n[AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 جدول الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد (الضريبة التكميلية وحدها) | 1500 درهم لكل طلب |\\n| طلب يتعلق باكثر من نوع ضريبة | 2250 درهم لكل طلب |\\n\\nالسبب في الفارق (750 درهما): ارتفاع تكلفة التقييم عند تغطية اكثر من نوع ضريبي في طلب واحد. الرسوم غير قابلة للاسترداد الا في الحالات الاستثنائية ادناه. الدفع عبر منصة امارات تاكس ببطاقة مصرفية صالحة.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 6.2 حالة الطلب متعدد الضرائب\\n\\nاذا غطى الطلب اكثر من نوع ضريبة (مثلا الضريبة التكميلية وضريبة الشركات معا لذات مسالة اعادة هيكلة)، تُدفع 2250 درهم وتصدر **توضيحات منفصلة لكل نوع ضريبة**. اذا كانت المسائل مختلفة لكل ضريبة، يلزم تقديم طلبين منفصلين.\\n[AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n[AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. رد الرسوم عند سحب الطلب او عدم الاصدار\\n\\n### 7.1 حالات الرد التلقائي\\n\\nترد الرسوم تلقائيا (بلا طلب استرداد منفصل) اذا قررت الهيئة عدم اصدار التوضيح في:\\n\\n1. **سحب الطلب خلال يومي عمل** من تاريخ تقديمه - سبب الحد: يومان فقط هي نافذة السحب مع الاسترداد المقررة في قرار الهيئة رقم (5) لسنة 2024. [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]\\n2. مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل. [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]\\n3. مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم. [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]\\n4. الطلب يتعلق باجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة. [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]\\n5. الطلب مكرر لطلب آخر مقدم من ذات المقدم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه. [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]\\n6. الطلب يتعلق بموضوع تنسق الهيئة بشانه مع وزارة المالية لتعديل التشريعات - ويجوز اعادة التقديم بعد التعديل ان ظلت ثمة مسالة يحيط بها الشك. [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13]\\n\\nنافذة السحب مع الاسترداد: **يومان من وقت التقديم فقط**. السحب بعد يومي العمل لا يستحق ردا.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n[AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 مبلغ الاسترداد\\n\\n| الحالة | المبلغ المسترد |\\n|---|---|\\n| طلب ضريبة واحدة لم يصدر توضيحه | 1500 درهم كاملة |\\n| طلب اكثر من ضريبة لم يصدر اي توضيح | 2250 درهما كاملة |\\n| طلب اكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهما (الفارق بين 2250 و1500) |\\n| طلب يشمل اكثر من نوعين وصدر توضيحان | لا يرد شيء |\\n\\nالسبب المنطقي: يُسترد فقط ما يعادل الطلبات التي لم تخدم.\\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21]\\n[AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\nفي اي حالة اخرى (رفض بسبب مسالة سبق توضيحها، سحب بعد يومي عمل) لا ترد الرسوم.\\n[AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 الطبيعة القانونية للتوضيح وقيوده\\n\\n- التوضيح **ليس قرارا رسميا** من الهيئة، وبالتالي لا يخضع لاجراءات تسوية النزاعات ولا يجوز طلب اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n- ينطبق التوضيح **حصرا** على مقدم الطلب المحدد، في شان الاسئلة المحددة، وعلى الحقائق المقدمة، ولنوع الضريبة المحدد. لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\\n- الهيئة ملزمة اداريا باتباع الموقف الوارد في التوضيح **اذا كانت الظروف الواقعية متطابقة جوهريا** مع ما ورد في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 البطلان من الاساس\\n\\nيبطل التوضيح كانه لم يصدر اطلاقا في:\\n1. الحقائق المذكورة في الطلب تختلف عن المعاملة المنفذة فعليا. [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]\\n2. وجود احتيال او تحريف او اخفاء حقيقة جوهرية. [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]\\n3. عدم استيفاء اي شرط او افتراض نص عليه التوضيح. [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23]\\n\\n### 8.3 وقف العمل بالتوضيح (دون بطلان من الاساس)\\n\\nيتوقف العمل بالتوضيح - دون ان يبطل من الاساس - في حالتين:\\n- **الغاء او تعديل التشريع الضريبي** الذي بني عليه. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L25]\\n- **اصدار الهيئة لاحقا توضيحا عاما او دليلا ارشاديا** حول ذات الموضوع يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L25-L26]\\n\\nفي هاتين الحالتين **لا تلتزم الهيئة باخطار مقدم الطلب** ولا بنشر اشعار بالسحب او التعديل. وتقع على مقدم الطلب مسؤولية متابعة التغييرات على الموقع الالكتروني للهيئة. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n**ملاحظة بشان الاعلانات اللاحقة:** لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان اي اعلان لاحق (بما في ذلك اعلان توسيع نطاق الضريبة التكميلية) قد صدر او نفذ بعد ذلك التاريخ.\\n\\n### 8.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة سحب التوضيح في اي وقت؛ يجوز لمقدم الطلب الاعتماد عليه **حتى تاريخ سريان السحب فقط**. التوضيح اللاحق يحل محل السابق من تاريخه المحدد.\\n[AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n---\\n\\n## 9. عملية التقديم\\n\\n### 9.1 قناة التقديم\\n\\nتقبل الطلبات حصرا عبر **منصة امارات تاكس**. يجب ان يكون للمقدم حساب مستخدم.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 9.2 لغة الطلب والرد\\n\\nيمكن التقديم بالعربية او الانجليزية. **يصدر التوضيح بذات لغة الطلب**: عربي للعربي، انجليزي للانجليزي. سبب القاعدة: ان اختيار اللغة يتحكم في لغة المستند الرسمي الصادر، لذا يجب اتخاذ القرار قبل البدء.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n[AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 9.3 محتوى النموذج والمستندات المطلوبة\\n\\nيجب تعبئة جميع الحقول الالزامية كاملة، ورفع:\\n1. **خطاب توضيحي**: الحقائق الاساسية، الاستفسار الفني المحدد، التشريعات ذات الصلة، راي المقدم الفني، المعاملة الضريبية البديلة.\\n2. **ادلة مستندية** (عقود، فواتير، مراسلات).\\n3. اي **مشورة ضريبية مستلمة** من اطراف ثالثة.\\n\\nاذا غطى الطلب اكثر من ضريبة يقدم ما سبق **لكل نوع ضريبة على حدة**.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 9.4 صيغ الملفات وحجمها\\n\\nصيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم **الملف الواحد: 5 ميجابايت**.\\n[AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 9.5 مهلة المسودة\\n\\nيجب تقديم الطلب خلال **40 يوم عمل** من تاريخ بدء عملية الطلب على المنصة؛ بعدها يُغلق الطلب. السبب: تحديد مدة صلاحية المسودات لضمان اكتمال الطلبات في وقت مناسب.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 9.6 وقت الاستلام المعتبر\\n\\nالطلبات المستلمة بعد 3:00 مساء تعامل كانها استلمت **في يوم العمل التالي**.\\n[AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 10. مهل الرد والاصدار\\n\\n| المرحلة | المهلة | السبب او الاستثناء |\\n|---|---|---|\\n| اصدار التوضيح من تاريخ استلام الطلب | 60 يوم عمل | قد تمتد في المسائل المعقدة |\\n| اصدار التوضيح بعد استلام معلومات اضافية | 60 يوم عمل من تاريخ استلامها | تبدا المدة من وقت الاستلام لا من وقت الطلب |\\n| رد مقدم الطلب على طلب معلومات اضافية | 40 يوم عمل من تاريخ ارسال الطلب | عدم الرد يؤدي الى الرفض الحتمي |\\n\\nفي المسائل المعقدة التي تستلزم استشارة جهات اخرى، يجوز للهيئة طلب تمديد مهلة الاصدار.\\n[AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 11. الاخطاء الشائعة\\n\\n1. تقديم كيان عضو في مجموعة متعددة الجنسيات بنفسه بينما جرى تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. تقديم الطلب بحساب شخصي للكيان بدلا من حساب المجموعة ورقم تسجيلها للضريبة التكميلية للركيزة الثانية. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. تقديم طلب توضيح لجوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. تقديم من مستشار ضريبي ليس وكيلا ضريبيا مسجلا. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. عدم استكمال النموذج بالكامل. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L11]\\n7. غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L12-L12]\\n8. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n9. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L14-L14]\\n10. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n11. تقديم طلب لاستثناءات ادارية او اعادة نظر او اعفاء من غرامات. [AE-PRIVATE-CLARIFICATIONS#p23:L18-L20]\\n12. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n---\\n\\n## 12. هيكل الخطاب التوضيحي المقترح\\n\\n1. **المعلومات الاساسية**: وصف كامل للمعاملة (الكيانات المعنية، هل هي مرة واحدة ام مستمرة، سابقة ام حالية ام مستقبلية). لا تُدرج معلومات اساسية جديدة في اقسام اخرى. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. **الطلب**: سؤال واضح وموجز مرقم ان تعدد. اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. **التشريعات والارشادات**: مواد وبنود وفقرات محددة من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة مع الاشارة لادلة الهيئة ذات الصلة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. **التحليل الفني والتقييم**: تحليل مفصل واستنتاج صريح بموقف مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. **المعاملة الضريبية البديلة**: تحليل البديل وشرح سبب كونه اقل ملاءمة. غياب هذا القسم يُشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n---\\n\\n## 13. المعلومات المجهولة (unknown_inputs في result.json)\\n\\n| المفتاح | السبب |\\n|---|---|\\n| applicant_identity | الوثيقة تحدد فئات المقدمين المؤهلين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي بالتفصيل |\\n| tax_group_membership | الوثيقة تصف الشروط الاجرائية لكنها لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات |\\n| designated_entity | تعريف الكيان المبلغ المعين المحلي وارد في المصطلحات لكن تفاصيل آلية تعيينه تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة |\\n| facts_and_documents | الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات المطلوبة لكل معاملة ضمن الضريبة التكميلية |\\n| later_scope_announcement | الوثيقة تشير الى الربع الرابع 2026 موعدا للاعلان لكن لا يمكن الاستنتاج من تاريخ حفظ الدليل ان الاعلان قد صدر او ان النطاق توسع |\\n\\n---\\n\\n## 14. المراجع التشريعية الاساسية\\n\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم (28) لسنة 2022\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم (47) لسنة 2022\\n- قرار مجلس الوزراء رقم (142) لسنة 2024 (فرض الضريبة التكميلية)\\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم (5) لسنة 2021 المحدث بقرار الهيئة رقم (2) لسنة 2026 (سياسة اصدار التوضيحات)\\n- قرار الهيئة رقم (5) لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\n*هذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. يجب النظر في الظروف الخاصة بكل حالة. مستند الى دليل التوضيحات الخاصة TPGPC1 يوليو 2026.*\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_XULwugQI1q7uy1tI9YytA7",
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
          "toolUseId": "tooluse_XULwugQI1q7uy1tI9YytA7",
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
  "number": 42,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 102760,
    "output_tokens": 27,
    "total_tokens": 102787,
    "provider_total_tokens": 102787,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 90704,
    "cache_write_input_tokens": 12055
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7379396550004458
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
            "toolUseId": "tooluse_mXufsLY4vAOeAgsx5Z10oO",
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
        "inputTokens": 12055,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 90704,
    "cacheReadInputTokens": 90704,
    "cacheWriteInputTokenCount": 12055,
    "cacheWriteInputTokens": 12055,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 102787
  },
  "metrics": {
    "latencyMs": 1153
  }
}
```

## API call 43

[Full submitted request](api_calls/043.request.json) · [Native provider response](api_calls/043.response.json)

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

83 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_mXufsLY4vAOeAgsx5Z10oO",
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
          "toolUseId": "tooluse_mXufsLY4vAOeAgsx5Z10oO",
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
                        "sha256": "9c5dab78019e3d649044e451793881392c2d90fbb0e4ccbd0768df892816625c",
                        "bytes": 21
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
  "number": 43,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 102899,
    "output_tokens": 432,
    "total_tokens": 103331,
    "provider_total_tokens": 103331,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 102759,
    "cache_write_input_tokens": 139
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.8713514760002
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة الحالية في الإصدار 1. أحفظ الملفين كل على حدة ثم دمجهما. أبدأ بـ result.json وحده."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "top-up-json-v2",
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"top_up_tax\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZHAqF9RtpAwwnHPpUYIR54",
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
        "inputTokens": 139,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 102759,
    "cacheReadInputTokens": 102759,
    "cacheWriteInputTokenCount": 139,
    "cacheWriteInputTokens": 139,
    "inputTokens": 1,
    "outputTokens": 432,
    "serverToolUsage": {},
    "totalTokens": 103331
  },
  "metrics": {
    "latencyMs": 4312
  }
}
```

### Model text, verbatim

الحزمة الحالية في الإصدار 1. أحفظ الملفين كل على حدة ثم دمجهما. أبدأ بـ result.json وحده.
## API call 44

[Full submitted request](api_calls/044.request.json) · [Native provider response](api_calls/044.response.json)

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

85 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الحزمة الحالية في الإصدار 1. أحفظ الملفين كل على حدة ثم دمجهما. أبدأ بـ result.json وحده."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "top-up-json-v2",
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"top_up_tax\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZHAqF9RtpAwwnHPpUYIR54",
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
          "toolUseId": "tooluse_ZHAqF9RtpAwwnHPpUYIR54",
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
  "number": 44,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 103398,
    "output_tokens": 313,
    "total_tokens": 103711,
    "provider_total_tokens": 103711,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 102898,
    "cache_write_input_tokens": 499
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7520998349991714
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
              "request_id": "top-up-json-v2b",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"scope\":\"top_up_tax\",\"single_tax_fee_aed\":1500,\"multi_tax_fee_aed\":2250,\"partial_refund_aed\":750,\"draft_deadline_workdays\":40,\"information_reply_workdays\":40,\"response_workdays\":60,\"withdrawal_refund_window_workdays\":2,\"upload_limit_mb\":5,\"request_language_controls_answer\":true,\"unknown_inputs\":{\"applicant_identity\":null,\"tax_group_membership\":null,\"designated_entity\":null,\"facts_and_documents\":null,\"later_scope_announcement\":null}}\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_66tycGDRZ0CQoJD275yX5p",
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
        "inputTokens": 499,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 102898,
    "cacheReadInputTokens": 102898,
    "cacheWriteInputTokenCount": 499,
    "cacheWriteInputTokens": 499,
    "inputTokens": 1,
    "outputTokens": 313,
    "serverToolUsage": {},
    "totalTokens": 103711
  },
  "metrics": {
    "latencyMs": 2244
  }
}
```

## API call 45

[Full submitted request](api_calls/045.request.json) · [Native provider response](api_calls/045.response.json)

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

87 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "top-up-json-v2b",
            "texts": [
              {
                "name": "result.json",
                "content": "{\"scope\":\"top_up_tax\",\"single_tax_fee_aed\":1500,\"multi_tax_fee_aed\":2250,\"partial_refund_aed\":750,\"draft_deadline_workdays\":40,\"information_reply_workdays\":40,\"response_workdays\":60,\"withdrawal_refund_window_workdays\":2,\"upload_limit_mb\":5,\"request_language_controls_answer\":true,\"unknown_inputs\":{\"applicant_identity\":null,\"tax_group_membership\":null,\"designated_entity\":null,\"facts_and_documents\":null,\"later_scope_announcement\":null}}\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_66tycGDRZ0CQoJD275yX5p",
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
          "toolUseId": "tooluse_66tycGDRZ0CQoJD275yX5p",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "aae4356923a625b2af735bc7c3200070a4290e9ebcc5dcb4a1fe5b254ae7863b",
                    "bytes": 438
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
  "number": 45,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 103798,
    "output_tokens": 9716,
    "total_tokens": 113514,
    "provider_total_tokens": 113514,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 103397,
    "cache_write_input_tokens": 400
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 99.51481614400109
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "result.json محفوظ في الإصدار 2. الآن أحفظ guide.md في الإصدار 3 مع result.json."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "request_id": "top-up-guide-v2c",
              "texts": "[\n  {\"content\": \"{\\\"scope\\\":\\\"top_up_tax\\\",\\\"single_tax_fee_aed\\\":1500,\\\"multi_tax_fee_aed\\\":2250,\\\"partial_refund_aed\\\":750,\\\"draft_deadline_workdays\\\":40,\\\"information_reply_workdays\\\":40,\\\"response_workdays\\\":60,\\\"withdrawal_refund_window_workdays\\\":2,\\\"upload_limit_mb\\\":5,\\\"request_language_controls_answer\\\":true,\\\"unknown_inputs\\\":{\\\"applicant_identity\\\":null,\\\"tax_group_membership\\\":null,\\\"designated_entity\\\":null,\\\"facts_and_documents\\\":null,\\\"later_scope_announcement\\\":null}}\\n\", \"name\": \"result.json\"},\n  {\"name\": \"guide.md\", \"content\": \"# دليل التوضيح الضريبي الخاص - الضريبة التكميلية\\n## الكيان المبلغ المعين المحلي وحدود المسائل المقبولة\\nالمرجع: TPGPC1 يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. تعريف التوضيح الخاص\\n\\nمستند رسمي مختوم وموقع من المدير العام للهيئة او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب ولن تتحقق الهيئة من صحة الحقائق لكنها قد تطلب معلومات اضافية. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n---\\n\\n## 2. الضريبة التكميلية: من يتقدم وباي حساب\\n\\n### 2.1 تعريف الكيان المبلغ المعين المحلي\\n\\nالكيان المبلغ المعين المحلي يعني اي مما يلي:\\n\\n(ا) كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي.\\n\\n(ب) مشروع مشترك او مشروع مشترك تابع يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة مشاريع مشتركة محلية.\\n[AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 من يتقدم عند تعيين كيان مبلغ معين محلي\\n\\nاذا تم تعيين كيان مبلغ معين محلي، يكون الكيان المبلغ المعين المحلي فقط هو الذي يجوز له تقديم طلب توضيح نيابة عن اي كيان او منشاة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\\n\\nلا يجوز لاي كيان عضو آخر في المجموعة التقدم بنفسه حتى لو كان المعني مباشرة بالمسالة الضريبية اذا كان قد جرى تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 الحساب ورقم التسجيل المطلوب\\n\\nيجب تقديم الطلب من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة الذي صدر للكيان المبلغ المعين المحلي تحديدا. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n\\nاذا كان مقدم الطلب مسجلا لنوع الضريبة ذي الصلة ولم يقدم الطلب عبر حسابه الصحيح على المنصة سيُرفض الطلب وجوبا. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 اشتراط التسجيل\\n\\nيجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم بطلب توضيح بشانها ما لم يكن الطلب متعلقا بالتسجيل او مقدما من كيان مستثنى (المادة 5-1 من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة) او كيان استثماري موجود في الدولة (المادة 3-2 من ذات التشريع). [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n---\\n\\n## 3. حدود المسائل المقبولة في الاصدار الحالي\\n\\n### 3.1 ما يقبل توضيحه الان\\n\\nفي ظل الاصدار الحالي من الدليل (يوليو 2026) المسالة الوحيدة المقبولة من طلبات التوضيح المتعلقة بالضريبة التكميلية هي استفسارات التسجيل فقط. كافة الجوانب الاخرى من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج نطاق التوضيح في الوقت الراهن. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 المسائل الموقوفة وموعد الاعلان اللاحق\\n\\nستعلن الهيئة عن تاريخ البدء بقبول طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة في الربع الرابع من سنة 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\nتنبيه: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان ذلك الاعلان قد صدر او ان نطاق المسائل المقبولة قد توسع. لا توجد بيانات اعلان احدث في المصدر المتاح.\\n\\n### 3.3 الموضوعات خارج نطاق التوضيح بوجه عام\\n\\nبالاضافة الى القيد الخاص بالضريبة التكميلية تقع هذه الموضوعات خارج نطاق التوضيح لاي ضريبة: الاستثناءات الادارية، طلبات تقسيط الغرامات والاعفاء منها، اتفاقيات التسعير المسبق (للانواع غير المتاحة)، تجزئة ضريبة المدخلات بآلية خاصة، شهادات النشاط التجاري، مسائل تقنية المعلومات، اعادة النظر ومراجعة التقييم، اصدار شهادة الموطن الضريبي (الا للاهلية للحصول عليها). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n---\\n\\n## 4. المسائل المؤهلة (الشروط العامة)\\n\\nيجوز التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك مع استيفاء: تعلق الطلب بضرائب اتحادية او غرامات ادارية لا الاعفاء منها، الاشارة الواضحة لنوع الضريبة، تعلقه بحقائق مقدم الطلب تحديدا لا بطرف ثالث، تضمينه جميع المعلومات اللازمة. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 5. اسباب الرفض\\n\\n### 5.1 رفض حتمي - يتعين على الهيئة الرفض\\n\\nالفئة الاولى: مقدم الطلب غير مؤهل\\n- تقديم من شخص يمثل المقدم دون اثبات تفويض. [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]\\n- وكيل ضريبي او ممثل قانوني لا يذكر تفاصيل دافع الضريبة. [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]\\n- وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة المعنية. ملاحظة: الوكيل المسجل لضريبة الشركات يجوز له تقديم طلب للضريبة التكميلية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\n- كيان عضو يتقدم بنفسه في حال تعيين كيان مبلغ معين محلي بدلا من ان يتولى الكيان المبلغ المعين المحلي التقديم من حسابه ورقم تسجيله. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n- شخص غير مسجل للضريبة التكميلية الا ان كان الطلب عن التسجيل او المقدم كيان مستثنى او كيان استثماري. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n- شخص طبيعي والطلب يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- مستشار ضريبي ليس وكيلا ضريبيا مسجلا او ممثلا قانونيا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\nالفئة الثانية: الموضوع خارج النطاق\\n- كافة جوانب الضريبة التكميلية ما عدا التسجيل (حتى صدور الاعلان في الربع الرابع 2026). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n- الموضوعات العامة خارج النطاق المذكورة في القسم 3.3.\\n\\nالفئة الثالثة: عدم الرد على طلب معلومات اضافية\\nعدم تقديم المعلومات المطلوبة خلال 40 يوم عمل يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 رفض جوازي - قد ترفض الهيئة\\n\\n(ا) طلبات غير مكتملة: غياب معلومات المسالة، غياب التحليل الفني الكافي، غياب المعاملة الضريبية البديلة (يدل على ان المسالة ليست حقيقية)، غياب المستندات الداعمة، حقول غير مكتملة، تناقض بين النموذج والمستندات، خطا في نوع الضريبة. [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n(ب) لا مسالة حقيقية: المسالة مغطاة في ارشادات سابقة، سبق اصدار توضيح لنفس المقدم عنها، المقدم يسعى لتاكيد موقفه فقط. [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\n(ج) حالات تدقيق وتقييم: صدر تقييم بشان ذات المسالة، او المقدم يخضع لتدقيق مرتبط بموضوع الطلب. [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n(د) حالات اخرى: سيناريو افتراضي غير جدي، طلب مشورة لا توضيح، تاكيد مسالة واقعية لا تثبت الا بتدقيق، تاكيد معيار السعر المحايد، طلب يشمل اكثر من ضريبة دون ان تجمعها ذات المسالة (يلزم طلبان منفصلان)، طلب اداري محض، احتمال تخطيط او تهرب ضريبي. [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\nتنبيه: عند الرفض لا ترد الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 جدول الرسوم\\n\\nضريبة واحدة: 1500 درهم لكل طلب. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4]\\nاكثر من ضريبة: 2250 درهم لكل طلب (فارق 750 درهما لتغطية تكلفة تقييم نوع ضريبي اضافي). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4]\\n\\nالرسوم غير قابلة للاسترداد الا في الحالات الاستثنائية. الدفع عبر منصة امارات تاكس ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6]\\n\\n### 6.2 حالة الطلب متعدد الضرائب\\n\\nاذا غطى الطلب اكثر من نوع ضريبة لذات المسالة (مثلا الضريبة التكميلية وضريبة الشركات معا) تدفع 2250 درهم وتصدر توضيحات منفصلة لكل نوع. اذا كانت المسائل مختلفة لكل ضريبة يلزم تقديم طلبين منفصلين. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. رد الرسوم عند سحب الطلب او عدم الاصدار\\n\\n### 7.1 حالات الرد التلقائي\\n\\nترد الرسوم تلقائيا (بلا طلب استرداد منفصل) اذا قررت الهيئة عدم اصدار التوضيح في:\\n1. سحب الطلب خلال يومي عمل من تاريخ تقديمه - المدة مقررة في قرار الهيئة رقم 5 لسنة 2024. [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]\\n2. مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل. [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]\\n3. مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم. [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]\\n4. الطلب يتعلق باجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة. [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]\\n5. الطلب مكرر لطلب آخر مقدم من ذات المقدم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه. [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]\\n6. الطلب يتعلق بموضوع تنسق الهيئة بشانه مع وزارة المالية لتعديل التشريعات (ويجوز اعادة التقديم بعد التعديل ان ظلت ثمة مسالة يحيط بها الشك). [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13]\\n\\nنافذة السحب مع الاسترداد: يومان من وقت التقديم فقط. السحب بعد يومي العمل لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 مبلغ الاسترداد\\n\\nطلب ضريبة واحدة لم يصدر توضيحه: 1500 درهم كاملة. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21]\\nطلب اكثر من ضريبة لم يصدر اي توضيح: 2250 درهما كاملة. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2]\\nطلب اكثر من ضريبة وصدر توضيح لضريبة واحدة فقط: 750 درهما (الفارق بين 2250 و1500). [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8]\\nطلب يشمل اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9]\\n\\nفي اي حالة اخرى (رفض بسبب مسالة سبق توضيحها، سحب بعد يومي عمل) لا ترد الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 الطبيعة القانونية والقيود\\n\\nالتوضيح ليس قرارا رسميا من الهيئة ولا يخضع لاجراءات تسوية النزاعات ولا يجوز طلب اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\nينطبق التوضيح حصرا على مقدم الطلب المحدد وعلى الاسئلة المحددة والحقائق المقدمة ونوع الضريبة المحدد. لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\\n\\nالهيئة ملزمة اداريا باتباع الموقف الوارد في التوضيح اذا كانت الظروف الواقعية متطابقة جوهريا مع ما ورد في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 البطلان من الاساس\\n\\nيبطل التوضيح كانه لم يصدر في:\\n1. الحقائق المذكورة تختلف عن المعاملة المنفذة فعليا. [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]\\n2. وجود احتيال او تحريف او اخفاء حقيقة جوهرية. [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]\\n3. عدم استيفاء اي شرط او افتراض نص عليه التوضيح. [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23]\\n\\n### 8.3 وقف العمل بالتوضيح\\n\\nيتوقف العمل بالتوضيح (دون بطلان من الاساس) عند: الغاء او تعديل التشريع الضريبي الذي بني عليه، او اصدار الهيئة لاحقا توضيحا عاما او دليلا ارشاديا حول ذات الموضوع يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n\\nلا تلتزم الهيئة باخطار مقدم الطلب في هذه الحالات وتقع على مقدم الطلب مسؤولية متابعة التغييرات على موقع الهيئة. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\nتنبيه: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان اي اعلان لاحق (بما في ذلك توسيع نطاق الضريبة التكميلية) قد صدر او نفذ.\\n\\n### 8.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة سحب التوضيح في اي وقت؛ يجوز لمقدم الطلب الاعتماد عليه حتى تاريخ سريان السحب فقط. التوضيح اللاحق يحل محل السابق من تاريخه المحدد. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n---\\n\\n## 9. عملية التقديم\\n\\n### 9.1 قناة التقديم\\nتقبل الطلبات حصرا عبر منصة امارات تاكس ويجب ان يكون للمقدم حساب مستخدم. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 9.2 لغة الطلب والرد\\nيمكن التقديم بالعربية او الانجليزية. يصدر التوضيح بذات لغة الطلب: عربي للعربي وانجليزي للانجليزي. اختيار اللغة يتحكم في لغة المستند الرسمي لذا يجب اتخاذ القرار قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 9.3 محتوى النموذج والمستندات المطلوبة\\nيجب تعبئة جميع الحقول الالزامية ورفع: خطاب توضيحي (الحقائق الاساسية، الاستفسار الفني المحدد، التشريعات ذات الصلة، راي المقدم الفني، المعاملة البديلة)، ادلة مستندية (عقود وفواتير ومراسلات)، اي مشورة ضريبية مستلمة من اطراف ثالثة. اذا غطى الطلب اكثر من ضريبة يقدم ما سبق لكل نوع على حدة. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 9.4 صيغ الملفات وحجمها\\nصيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف الواحد: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 9.5 مهلة المسودة\\nيجب تقديم الطلب خلال 40 يوم عمل من تاريخ البدء على المنصة وإلا يغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 9.6 وقت الاستلام المعتبر\\nالطلبات بعد الساعة 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 10. مهل الرد والاصدار\\n\\nاصدار التوضيح من تاريخ استلام الطلب: 60 يوم عمل (قد تمتد في المسائل المعقدة).\\nاصدار التوضيح بعد استلام معلومات اضافية: 60 يوم عمل من تاريخ استلامها.\\nرد مقدم الطلب على طلب معلومات اضافية: 40 يوم عمل من تاريخ ارسال الطلب (عدم الرد يؤدي الى الرفض الحتمي).\\n[AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 11. الاخطاء الشائعة\\n\\n1. تقديم كيان عضو في مجموعة متعددة الجنسيات بنفسه بينما جرى تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. استخدام حساب او رقم تسجيل غير الحساب ورقم تسجيل الكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. تقديم طلب في جوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. تقديم من مستشار ضريبي ليس وكيلا ضريبيا مسجلا. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. عدم استكمال النموذج بالكامل او غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n9. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n---\\n\\n## 12. هيكل الخطاب التوضيحي\\n\\n1. المعلومات الاساسية: وصف كامل للمعاملة (الكيانات المعنية، مرة واحدة ام مستمرة، سابقة ام حالية ام مستقبلية). لا تدرج معلومات اساسية جديدة في اقسام اخرى. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. الطلب: سؤال واضح وموجز مرقم ان تعدد. اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. التشريعات والارشادات: مواد وبنود وفقرات محددة من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. التحليل الفني والتقييم: تحليل مفصل واستنتاج صريح بموقف المقدم. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. المعاملة الضريبية البديلة: تحليل البديل وشرح سبب كونه اقل ملاءمة. غياب هذا القسم يشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n---\\n\\n## 13. المعلومات المجهولة\\n\\napplicant_identity = null: الوثيقة تحدد فئات المقدمين المؤهلين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي.\\n\\ntax_group_membership = null: الوثيقة تصف الشروط الاجرائية لكن لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات.\\n\\ndesignated_entity = null: تعريف الكيان وارد في المصطلحات [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] لكن تفاصيل آلية التعيين تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة. لا توجد بيانات كيان في المصدر المتاح.\\n\\nfacts_and_documents = null: الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات المطلوبة لكل معاملة ضمن الضريبة التكميلية.\\n\\nlater_scope_announcement = null: الوثيقة تشير الى الربع الرابع 2026 كموعد للاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] لكن لا يمكن الاستنتاج من تاريخ حفظ الدليل ان الاعلان قد صدر او ان النطاق توسع. لم يقدم اعلان احدث.\\n\\n---\\n\\n## 14. المراجع التشريعية\\n\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم 28 لسنة 2022\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم 47 لسنة 2022\\n- قرار مجلس الوزراء رقم 142 لسنة 2024 (فرض الضريبة التكميلية)\\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\\n- قرار مجلس الوزراء رقم 65 لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم 5 لسنة 2021 المحدث بقرار الهيئة رقم 2 لسنة 2026 (سياسة التوضيحات)\\n- قرار الهيئة رقم 5 لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. يجب النظر في الظروف الخاصة بكل حالة على حدة.\\n\"}\n],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_PPIXYAGuX7Yt2LpiQ8BoKc",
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
        "inputTokens": 400,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 103397,
    "cacheReadInputTokens": 103397,
    "cacheWriteInputTokenCount": 400,
    "cacheWriteInputTokens": 400,
    "inputTokens": 1,
    "outputTokens": 9716,
    "serverToolUsage": {},
    "totalTokens": 113514
  },
  "metrics": {
    "latencyMs": 99080
  }
}
```

### Model text, verbatim

result.json محفوظ في الإصدار 2. الآن أحفظ guide.md في الإصدار 3 مع result.json.
## API call 46

[Full submitted request](api_calls/046.request.json) · [Native provider response](api_calls/046.response.json)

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

89 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "result.json محفوظ في الإصدار 2. الآن أحفظ guide.md في الإصدار 3 مع result.json."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "top-up-guide-v2c",
            "texts": "[\n  {\"content\": \"{\\\"scope\\\":\\\"top_up_tax\\\",\\\"single_tax_fee_aed\\\":1500,\\\"multi_tax_fee_aed\\\":2250,\\\"partial_refund_aed\\\":750,\\\"draft_deadline_workdays\\\":40,\\\"information_reply_workdays\\\":40,\\\"response_workdays\\\":60,\\\"withdrawal_refund_window_workdays\\\":2,\\\"upload_limit_mb\\\":5,\\\"request_language_controls_answer\\\":true,\\\"unknown_inputs\\\":{\\\"applicant_identity\\\":null,\\\"tax_group_membership\\\":null,\\\"designated_entity\\\":null,\\\"facts_and_documents\\\":null,\\\"later_scope_announcement\\\":null}}\\n\", \"name\": \"result.json\"},\n  {\"name\": \"guide.md\", \"content\": \"# دليل التوضيح الضريبي الخاص - الضريبة التكميلية\\n## الكيان المبلغ المعين المحلي وحدود المسائل المقبولة\\nالمرجع: TPGPC1 يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. تعريف التوضيح الخاص\\n\\nمستند رسمي مختوم وموقع من المدير العام للهيئة او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب ولن تتحقق الهيئة من صحة الحقائق لكنها قد تطلب معلومات اضافية. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n---\\n\\n## 2. الضريبة التكميلية: من يتقدم وباي حساب\\n\\n### 2.1 تعريف الكيان المبلغ المعين المحلي\\n\\nالكيان المبلغ المعين المحلي يعني اي مما يلي:\\n\\n(ا) كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي.\\n\\n(ب) مشروع مشترك او مشروع مشترك تابع يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة مشاريع مشتركة محلية.\\n[AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 من يتقدم عند تعيين كيان مبلغ معين محلي\\n\\nاذا تم تعيين كيان مبلغ معين محلي، يكون الكيان المبلغ المعين المحلي فقط هو الذي يجوز له تقديم طلب توضيح نيابة عن اي كيان او منشاة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\\n\\nلا يجوز لاي كيان عضو آخر في المجموعة التقدم بنفسه حتى لو كان المعني مباشرة بالمسالة الضريبية اذا كان قد جرى تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 الحساب ورقم التسجيل المطلوب\\n\\nيجب تقديم الطلب من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة الذي صدر للكيان المبلغ المعين المحلي تحديدا. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n\\nاذا كان مقدم الطلب مسجلا لنوع الضريبة ذي الصلة ولم يقدم الطلب عبر حسابه الصحيح على المنصة سيُرفض الطلب وجوبا. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 اشتراط التسجيل\\n\\nيجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم بطلب توضيح بشانها ما لم يكن الطلب متعلقا بالتسجيل او مقدما من كيان مستثنى (المادة 5-1 من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة) او كيان استثماري موجود في الدولة (المادة 3-2 من ذات التشريع). [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n---\\n\\n## 3. حدود المسائل المقبولة في الاصدار الحالي\\n\\n### 3.1 ما يقبل توضيحه الان\\n\\nفي ظل الاصدار الحالي من الدليل (يوليو 2026) المسالة الوحيدة المقبولة من طلبات التوضيح المتعلقة بالضريبة التكميلية هي استفسارات التسجيل فقط. كافة الجوانب الاخرى من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج نطاق التوضيح في الوقت الراهن. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 المسائل الموقوفة وموعد الاعلان اللاحق\\n\\nستعلن الهيئة عن تاريخ البدء بقبول طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة في الربع الرابع من سنة 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\nتنبيه: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان ذلك الاعلان قد صدر او ان نطاق المسائل المقبولة قد توسع. لا توجد بيانات اعلان احدث في المصدر المتاح.\\n\\n### 3.3 الموضوعات خارج نطاق التوضيح بوجه عام\\n\\nبالاضافة الى القيد الخاص بالضريبة التكميلية تقع هذه الموضوعات خارج نطاق التوضيح لاي ضريبة: الاستثناءات الادارية، طلبات تقسيط الغرامات والاعفاء منها، اتفاقيات التسعير المسبق (للانواع غير المتاحة)، تجزئة ضريبة المدخلات بآلية خاصة، شهادات النشاط التجاري، مسائل تقنية المعلومات، اعادة النظر ومراجعة التقييم، اصدار شهادة الموطن الضريبي (الا للاهلية للحصول عليها). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n---\\n\\n## 4. المسائل المؤهلة (الشروط العامة)\\n\\nيجوز التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك مع استيفاء: تعلق الطلب بضرائب اتحادية او غرامات ادارية لا الاعفاء منها، الاشارة الواضحة لنوع الضريبة، تعلقه بحقائق مقدم الطلب تحديدا لا بطرف ثالث، تضمينه جميع المعلومات اللازمة. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 5. اسباب الرفض\\n\\n### 5.1 رفض حتمي - يتعين على الهيئة الرفض\\n\\nالفئة الاولى: مقدم الطلب غير مؤهل\\n- تقديم من شخص يمثل المقدم دون اثبات تفويض. [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]\\n- وكيل ضريبي او ممثل قانوني لا يذكر تفاصيل دافع الضريبة. [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]\\n- وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة المعنية. ملاحظة: الوكيل المسجل لضريبة الشركات يجوز له تقديم طلب للضريبة التكميلية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\n- كيان عضو يتقدم بنفسه في حال تعيين كيان مبلغ معين محلي بدلا من ان يتولى الكيان المبلغ المعين المحلي التقديم من حسابه ورقم تسجيله. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n- شخص غير مسجل للضريبة التكميلية الا ان كان الطلب عن التسجيل او المقدم كيان مستثنى او كيان استثماري. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n- شخص طبيعي والطلب يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- مستشار ضريبي ليس وكيلا ضريبيا مسجلا او ممثلا قانونيا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\nالفئة الثانية: الموضوع خارج النطاق\\n- كافة جوانب الضريبة التكميلية ما عدا التسجيل (حتى صدور الاعلان في الربع الرابع 2026). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n- الموضوعات العامة خارج النطاق المذكورة في القسم 3.3.\\n\\nالفئة الثالثة: عدم الرد على طلب معلومات اضافية\\nعدم تقديم المعلومات المطلوبة خلال 40 يوم عمل يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 رفض جوازي - قد ترفض الهيئة\\n\\n(ا) طلبات غير مكتملة: غياب معلومات المسالة، غياب التحليل الفني الكافي، غياب المعاملة الضريبية البديلة (يدل على ان المسالة ليست حقيقية)، غياب المستندات الداعمة، حقول غير مكتملة، تناقض بين النموذج والمستندات، خطا في نوع الضريبة. [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n(ب) لا مسالة حقيقية: المسالة مغطاة في ارشادات سابقة، سبق اصدار توضيح لنفس المقدم عنها، المقدم يسعى لتاكيد موقفه فقط. [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\n\\n(ج) حالات تدقيق وتقييم: صدر تقييم بشان ذات المسالة، او المقدم يخضع لتدقيق مرتبط بموضوع الطلب. [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n(د) حالات اخرى: سيناريو افتراضي غير جدي، طلب مشورة لا توضيح، تاكيد مسالة واقعية لا تثبت الا بتدقيق، تاكيد معيار السعر المحايد، طلب يشمل اكثر من ضريبة دون ان تجمعها ذات المسالة (يلزم طلبان منفصلان)، طلب اداري محض، احتمال تخطيط او تهرب ضريبي. [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\nتنبيه: عند الرفض لا ترد الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 جدول الرسوم\\n\\nضريبة واحدة: 1500 درهم لكل طلب. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4]\\nاكثر من ضريبة: 2250 درهم لكل طلب (فارق 750 درهما لتغطية تكلفة تقييم نوع ضريبي اضافي). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4]\\n\\nالرسوم غير قابلة للاسترداد الا في الحالات الاستثنائية. الدفع عبر منصة امارات تاكس ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6]\\n\\n### 6.2 حالة الطلب متعدد الضرائب\\n\\nاذا غطى الطلب اكثر من نوع ضريبة لذات المسالة (مثلا الضريبة التكميلية وضريبة الشركات معا) تدفع 2250 درهم وتصدر توضيحات منفصلة لكل نوع. اذا كانت المسائل مختلفة لكل ضريبة يلزم تقديم طلبين منفصلين. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. رد الرسوم عند سحب الطلب او عدم الاصدار\\n\\n### 7.1 حالات الرد التلقائي\\n\\nترد الرسوم تلقائيا (بلا طلب استرداد منفصل) اذا قررت الهيئة عدم اصدار التوضيح في:\\n1. سحب الطلب خلال يومي عمل من تاريخ تقديمه - المدة مقررة في قرار الهيئة رقم 5 لسنة 2024. [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]\\n2. مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل. [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]\\n3. مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم. [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]\\n4. الطلب يتعلق باجراءات واجبة التطبيق نتيجة قرار صادر عن الهيئة. [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]\\n5. الطلب مكرر لطلب آخر مقدم من ذات المقدم حول ذات الموضوع بذات المستندات والهيئة تعمل عليه. [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]\\n6. الطلب يتعلق بموضوع تنسق الهيئة بشانه مع وزارة المالية لتعديل التشريعات (ويجوز اعادة التقديم بعد التعديل ان ظلت ثمة مسالة يحيط بها الشك). [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13]\\n\\nنافذة السحب مع الاسترداد: يومان من وقت التقديم فقط. السحب بعد يومي العمل لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 مبلغ الاسترداد\\n\\nطلب ضريبة واحدة لم يصدر توضيحه: 1500 درهم كاملة. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21]\\nطلب اكثر من ضريبة لم يصدر اي توضيح: 2250 درهما كاملة. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2]\\nطلب اكثر من ضريبة وصدر توضيح لضريبة واحدة فقط: 750 درهما (الفارق بين 2250 و1500). [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8]\\nطلب يشمل اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9]\\n\\nفي اي حالة اخرى (رفض بسبب مسالة سبق توضيحها، سحب بعد يومي عمل) لا ترد الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 الطبيعة القانونية والقيود\\n\\nالتوضيح ليس قرارا رسميا من الهيئة ولا يخضع لاجراءات تسوية النزاعات ولا يجوز طلب اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\nينطبق التوضيح حصرا على مقدم الطلب المحدد وعلى الاسئلة المحددة والحقائق المقدمة ونوع الضريبة المحدد. لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\\n\\nالهيئة ملزمة اداريا باتباع الموقف الوارد في التوضيح اذا كانت الظروف الواقعية متطابقة جوهريا مع ما ورد في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 البطلان من الاساس\\n\\nيبطل التوضيح كانه لم يصدر في:\\n1. الحقائق المذكورة تختلف عن المعاملة المنفذة فعليا. [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]\\n2. وجود احتيال او تحريف او اخفاء حقيقة جوهرية. [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]\\n3. عدم استيفاء اي شرط او افتراض نص عليه التوضيح. [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23]\\n\\n### 8.3 وقف العمل بالتوضيح\\n\\nيتوقف العمل بالتوضيح (دون بطلان من الاساس) عند: الغاء او تعديل التشريع الضريبي الذي بني عليه، او اصدار الهيئة لاحقا توضيحا عاما او دليلا ارشاديا حول ذات الموضوع يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n\\nلا تلتزم الهيئة باخطار مقدم الطلب في هذه الحالات وتقع على مقدم الطلب مسؤولية متابعة التغييرات على موقع الهيئة. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\nتنبيه: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان اي اعلان لاحق (بما في ذلك توسيع نطاق الضريبة التكميلية) قد صدر او نفذ.\\n\\n### 8.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة سحب التوضيح في اي وقت؛ يجوز لمقدم الطلب الاعتماد عليه حتى تاريخ سريان السحب فقط. التوضيح اللاحق يحل محل السابق من تاريخه المحدد. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n---\\n\\n## 9. عملية التقديم\\n\\n### 9.1 قناة التقديم\\nتقبل الطلبات حصرا عبر منصة امارات تاكس ويجب ان يكون للمقدم حساب مستخدم. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2]\\n\\n### 9.2 لغة الطلب والرد\\nيمكن التقديم بالعربية او الانجليزية. يصدر التوضيح بذات لغة الطلب: عربي للعربي وانجليزي للانجليزي. اختيار اللغة يتحكم في لغة المستند الرسمي لذا يجب اتخاذ القرار قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 9.3 محتوى النموذج والمستندات المطلوبة\\nيجب تعبئة جميع الحقول الالزامية ورفع: خطاب توضيحي (الحقائق الاساسية، الاستفسار الفني المحدد، التشريعات ذات الصلة، راي المقدم الفني، المعاملة البديلة)، ادلة مستندية (عقود وفواتير ومراسلات)، اي مشورة ضريبية مستلمة من اطراف ثالثة. اذا غطى الطلب اكثر من ضريبة يقدم ما سبق لكل نوع على حدة. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n### 9.4 صيغ الملفات وحجمها\\nصيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف الواحد: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 9.5 مهلة المسودة\\nيجب تقديم الطلب خلال 40 يوم عمل من تاريخ البدء على المنصة وإلا يغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 9.6 وقت الاستلام المعتبر\\nالطلبات بعد الساعة 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 10. مهل الرد والاصدار\\n\\nاصدار التوضيح من تاريخ استلام الطلب: 60 يوم عمل (قد تمتد في المسائل المعقدة).\\nاصدار التوضيح بعد استلام معلومات اضافية: 60 يوم عمل من تاريخ استلامها.\\nرد مقدم الطلب على طلب معلومات اضافية: 40 يوم عمل من تاريخ ارسال الطلب (عدم الرد يؤدي الى الرفض الحتمي).\\n[AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 11. الاخطاء الشائعة\\n\\n1. تقديم كيان عضو في مجموعة متعددة الجنسيات بنفسه بينما جرى تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. استخدام حساب او رقم تسجيل غير الحساب ورقم تسجيل الكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. تقديم طلب في جوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. تقديم من مستشار ضريبي ليس وكيلا ضريبيا مسجلا. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. عدم استكمال النموذج بالكامل او غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n9. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n---\\n\\n## 12. هيكل الخطاب التوضيحي\\n\\n1. المعلومات الاساسية: وصف كامل للمعاملة (الكيانات المعنية، مرة واحدة ام مستمرة، سابقة ام حالية ام مستقبلية). لا تدرج معلومات اساسية جديدة في اقسام اخرى. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. الطلب: سؤال واضح وموجز مرقم ان تعدد. اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. التشريعات والارشادات: مواد وبنود وفقرات محددة من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. التحليل الفني والتقييم: تحليل مفصل واستنتاج صريح بموقف المقدم. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. المعاملة الضريبية البديلة: تحليل البديل وشرح سبب كونه اقل ملاءمة. غياب هذا القسم يشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n---\\n\\n## 13. المعلومات المجهولة\\n\\napplicant_identity = null: الوثيقة تحدد فئات المقدمين المؤهلين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي.\\n\\ntax_group_membership = null: الوثيقة تصف الشروط الاجرائية لكن لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات.\\n\\ndesignated_entity = null: تعريف الكيان وارد في المصطلحات [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] لكن تفاصيل آلية التعيين تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة. لا توجد بيانات كيان في المصدر المتاح.\\n\\nfacts_and_documents = null: الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات المطلوبة لكل معاملة ضمن الضريبة التكميلية.\\n\\nlater_scope_announcement = null: الوثيقة تشير الى الربع الرابع 2026 كموعد للاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] لكن لا يمكن الاستنتاج من تاريخ حفظ الدليل ان الاعلان قد صدر او ان النطاق توسع. لم يقدم اعلان احدث.\\n\\n---\\n\\n## 14. المراجع التشريعية\\n\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم 28 لسنة 2022\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم 47 لسنة 2022\\n- قرار مجلس الوزراء رقم 142 لسنة 2024 (فرض الضريبة التكميلية)\\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\\n- قرار مجلس الوزراء رقم 65 لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم 5 لسنة 2021 المحدث بقرار الهيئة رقم 2 لسنة 2026 (سياسة التوضيحات)\\n- قرار الهيئة رقم 5 لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. يجب النظر في الظروف الخاصة بكل حالة على حدة.\\n\"}\n],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_PPIXYAGuX7Yt2LpiQ8BoKc",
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
          "toolUseId": "tooluse_PPIXYAGuX7Yt2LpiQ8BoKc",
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
  "number": 46,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 113581,
    "output_tokens": 7629,
    "total_tokens": 121210,
    "provider_total_tokens": 121210,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 103797,
    "cache_write_input_tokens": 9783
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 77.56213294099871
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
              "expected_revision": 2,
              "request_id": "guide-md-only-v2",
              "texts": "[{\"name\": \"guide.md\", \"content\": \"# دليل التوضيح الضريبي الخاص - الضريبة التكميلية\\n## الكيان المبلغ المعين المحلي وحدود المسائل المقبولة\\nالمرجع: TPGPC1 يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n## 1. تعريف التوضيح الخاص\\n\\nمستند رسمي مختوم وموقع من المدير العام للهيئة او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب ولن تتحقق الهيئة من صحة الحقائق لكنها قد تطلب معلومات اضافية. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n## 2. الضريبة التكميلية: من يتقدم وباي حساب\\n\\n### 2.1 تعريف الكيان المبلغ المعين المحلي\\n\\nالكيان المبلغ المعين المحلي يعني: (ا) كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي. (ب) مشروع مشترك او مشروع مشترك تابع يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة مشاريع مشتركة محلية. [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 من يتقدم عند تعيين كيان مبلغ معين محلي\\n\\naذا تم تعيين كيان مبلغ معين محلي، يكون الكيان المبلغ المعين المحلي فقط هو الذي يجوز له تقديم طلب التوضيح نيابة عن اي كيان او منشاة دائمة في مجموعة المؤسسات متعددة الجنسيات. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] لا يجوز لاي كيان عضو آخر التقدم بنفسه اذا كان قد جرى تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 الحساب ورقم التسجيل المطلوب\\n\\nيجب التقديم من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة الذي صدر للكيان المبلغ المعين المحلي تحديدا. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18] التقديم من حساب غير صحيح يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 اشتراط التسجيل\\n\\nيجوز فقط للمسجلين للضريبة التكميلية التقدم، ما لم يكن الطلب عن التسجيل او مقدما من كيان مستثنى (المادة 5-1) او كيان استثماري موجود في الدولة (المادة 3-2) من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n## 3. حدود المسائل المقبولة في الاصدار الحالي\\n\\n### 3.1 ما يقبل توضيحه الان\\n\\nفي ظل الاصدار الحالي (يوليو 2026) المسالة الوحيدة المقبولة من طلبات توضيح الضريبة التكميلية هي استفسارات التسجيل فقط. كافة الجوانب الاخرى لتشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج النطاق في الوقت الراهن. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 موعد الاعلان اللاحق\\n\\nستعلن الهيئة عن تاريخ البدء بقبول طلبات التوضيح لكافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان ذلك الاعلان قد صدر. لا توجد بيانات اعلان احدث في المصدر المتاح.\\n\\n### 3.3 الموضوعات خارج نطاق التوضيح بوجه عام\\n\\nالاستثناءات الادارية، طلبات تقسيط الغرامات والاعفاء منها، اتفاقيات التسعير المسبق (للانواع غير المتاحة)، تجزئة ضريبة المدخلات بآلية خاصة، شهادات النشاط التجاري، مسائل تقنية المعلومات، اعادة النظر ومراجعة التقييم، اصدار شهادة الموطن الضريبي (الا للاهلية). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n## 4. المسائل المؤهلة\\n\\nيجوز التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك مع: تعلق الطلب بضرائب اتحادية او غرامات لا الاعفاء منها، الاشارة الواضحة لنوع الضريبة، تعلقه بحقائق مقدم الطلب لا بطرف ثالث، تضمينه جميع المعلومات اللازمة. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n## 5. اسباب الرفض\\n\\n### 5.1 رفض حتمي\\n\\nالفئة الاولى - مقدم الطلب غير مؤهل: تقديم بلا اثبات تفويض [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]، وكيل ضريبي لا يذكر تفاصيل دافع الضريبة [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]، وكيل غير مسجل لنوع الضريبة (مع ملاحظة ان الوكيل المسجل لضريبة الشركات يجوز له التقديم للضريبة التكميلية) [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]، كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]، غير مسجل للضريبة التكميلية دون استثناء [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]، شخص طبيعي والطلب عن شخص اعتباري [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]، مستشار ضريبي ليس وكيلا مسجلا [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12].\\n\\nالفئة الثانية - الموضوع خارج النطاق: كافة جوانب الضريبة التكميلية ما عدا التسجيل حتى صدور الاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] والموضوعات العامة خارج النطاق.\\n\\nالفئة الثالثة - عدم الرد على طلب معلومات اضافية: عدم التقديم خلال 40 يوم عمل يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 رفض جوازي\\n\\nطلبات غير مكتملة (غياب التحليل الفني، غياب المعاملة البديلة، غياب المستندات، تناقض النموذج مع المستندات) [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]، لا مسالة حقيقية (مسالة مغطاة سابقا، طلب تاكيد فقط) [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]، حالات تدقيق وتقييم [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]، حالات اخرى (سيناريو افتراضي، طلب مشورة، تاكيد مسالة واقعية، تاكيد السعر المحايد، طلب اداري محض، احتمال تهرب ضريبي) [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7].\\n\\nعند الرفض لا ترد الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n## 6. الرسوم\\n\\nضريبة واحدة: 1500 درهم لكل طلب. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4] اكثر من ضريبة: 2250 درهم لكل طلب (فارق 750 درهما). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] الرسوم غير قابلة للاسترداد الا في الحالات الاستثنائية. الدفع عبر منصة امارات تاكس ببطاقة مصرفية. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6] عند تعدد الضرائب لذات المسالة تدفع 2250 درهم وتصدر توضيحات منفصلة لكل نوع. اذا كانت المسائل مختلفة يلزم طلبان منفصلان. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n## 7. رد الرسوم\\n\\n### 7.1 حالات الرد التلقائي\\n\\nترد الرسوم تلقائيا اذا قررت الهيئة عدم الاصدار في: 1) سحب الطلب خلال يومي عمل من تاريخ تقديمه [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]، 2) مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسالة اخرى غير التسجيل [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]، 3) مقدم الطلب يخضع للتدقيق وقت التقديم [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]، 4) الطلب عن اجراءات واجبة التطبيق نتيجة قرار الهيئة [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]، 5) الطلب مكرر والهيئة تعمل عليه [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]، 6) الطلب عن موضوع تنسق الهيئة فيه مع وزارة المالية لتعديل التشريعات [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13].\\n\\nنافذة السحب مع الاسترداد يومان فقط؛ السحب بعدها لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 مبلغ الاسترداد\\n\\nطلب ضريبة واحدة لم يصدر توضيحه: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21] طلب اكثر من ضريبة لم يصدر اي توضيح: 2250 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2] طلب اكثر من ضريبة وصدر توضيح لواحدة فقط: 750 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] طلب اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9] اي حالة اخرى: لا ترد الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 الطبيعة والقيود\\n\\nالتوضيح ليس قرارا رسميا ولا يخضع لتسوية النزاعات ولا يجوز اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12] ينطبق حصرا على مقدم الطلب المحدد والاسئلة والحقائق ونوع الضريبة المحددة. لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16] الهيئة ملزمة اداريا باتباعه اذا كانت الظروف الواقعية متطابقة جوهريا. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 البطلان من الاساس\\n\\nيبطل التوضيح كانه لم يصدر في: الحقائق تختلف عن المعاملة المنفذة [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]، وجود احتيال او تحريف او اخفاء حقيقة جوهرية [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]، عدم استيفاء شرط او افتراض نص عليه التوضيح [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23].\\n\\n### 8.3 وقف العمل بالتوضيح\\n\\nيتوقف العمل (دون بطلان من الاساس) عند: الغاء او تعديل التشريع الذي بني عليه، او اصدار الهيئة توضيحا عاما لاحقا يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] لا تلتزم الهيئة باخطار مقدم الطلب وتقع عليه مسؤولية المتابعة. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان اي اعلان لاحق قد صدر او نفذ.\\n\\n### 8.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة السحب في اي وقت؛ يجوز الاعتماد على التوضيح حتى تاريخ سريان السحب فقط. التوضيح اللاحق يحل محل السابق من تاريخه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n## 9. عملية التقديم\\n\\n### 9.1 القناة واللغة\\n\\nتقبل الطلبات حصرا عبر منصة امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2] يصدر التوضيح بذات لغة الطلب (عربي للعربي وانجليزي للانجليزي)؛ اختيار اللغة قبل البدء الزامي. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 9.2 المستندات المطلوبة\\n\\nخطاب توضيحي (الحقائق الاساسية والاستفسار الفني والتشريعات وراي المقدم والمعاملة البديلة) + ادلة مستندية (عقود وفواتير ومراسلات) + اي مشورة ضريبية من اطراف ثالثة. عند تعدد الضرائب يقدم ما سبق لكل نوع. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24] صيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 9.3 المهل\\n\\nمهلة المسودة: 40 يوم عمل من تاريخ البدء على المنصة. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] الطلبات بعد 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n## 10. مهل الرد والاصدار\\n\\nاصدار التوضيح: 60 يوم عمل من تاريخ استلام الطلب او من تاريخ استلام المعلومات الاضافية. رد مقدم الطلب على طلب معلومات اضافية: 40 يوم عمل (عدم الرد يؤدي الى الرفض الحتمي). في المسائل المعقدة يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n## 11. الاخطاء الشائعة\\n\\n1. كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. استخدام حساب او رقم تسجيل غير المخصص للضريبة التكميلية للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. تقديم طلب في جوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. تقديم من مستشار ضريبي غير مسجل كوكيل. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. عدم استكمال النموذج او غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n9. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n## 12. هيكل الخطاب التوضيحي\\n\\n1. المعلومات الاساسية: وصف كامل للمعاملة (الكيانات، مرة واحدة ام مستمرة، سابقة ام حالية ام مستقبلية). [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. الطلب: سؤال واضح مرقم ان تعدد. اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. التشريعات والارشادات: مواد وبنود محددة من تشريع الحد الادنى مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. التحليل الفني: تحليل مفصل واستنتاج صريح. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. المعاملة البديلة: تحليل البديل وشرح سبب كونه اقل ملاءمة. غياب هذا القسم يشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n## 13. المعلومات المجهولة\\n\\napplicant_identity = null: الوثيقة تحدد فئات المقدمين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي.\\n\\ntax_group_membership = null: الوثيقة تصف الشروط الاجرائية لكن لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات.\\n\\ndesignated_entity = null: التعريف وارد في المصطلحات [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] لكن آلية التعيين تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة. لا توجد بيانات كيان في المصدر المتاح.\\n\\nfacts_and_documents = null: الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات لكل معاملة من معاملات الضريبة التكميلية.\\n\\nlater_scope_announcement = null: الوثيقة تشير الى الربع الرابع 2026 كموعد للاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] لكن لا يمكن الاستنتاج ان الاعلان قد صدر. لم يقدم اعلان احدث.\\n\\n## 14. المراجع التشريعية\\n\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم 28 لسنة 2022\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم 47 لسنة 2022\\n- قرار مجلس الوزراء رقم 142 لسنة 2024 (فرض الضريبة التكميلية)\\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\\n- قرار مجلس الوزراء رقم 65 لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم 5 لسنة 2021 المحدث بقرار الهيئة رقم 2 لسنة 2026\\n- قرار الهيئة رقم 5 لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. مستند الى TPGPC1 يوليو 2026.\\n\"}],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_RMFbLZYdZvN2Zz2FP1i2bw",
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
        "inputTokens": 9783,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 103797,
    "cacheReadInputTokens": 103797,
    "cacheWriteInputTokenCount": 9783,
    "cacheWriteInputTokens": 9783,
    "inputTokens": 1,
    "outputTokens": 7629,
    "serverToolUsage": {},
    "totalTokens": 121210
  },
  "metrics": {
    "latencyMs": 77019
  }
}
```

## API call 47

[Full submitted request](api_calls/047.request.json) · [Native provider response](api_calls/047.response.json)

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

91 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "guide-md-only-v2",
            "texts": "[{\"name\": \"guide.md\", \"content\": \"# دليل التوضيح الضريبي الخاص - الضريبة التكميلية\\n## الكيان المبلغ المعين المحلي وحدود المسائل المقبولة\\nالمرجع: TPGPC1 يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n## 1. تعريف التوضيح الخاص\\n\\nمستند رسمي مختوم وموقع من المدير العام للهيئة او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب ولن تتحقق الهيئة من صحة الحقائق لكنها قد تطلب معلومات اضافية. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n## 2. الضريبة التكميلية: من يتقدم وباي حساب\\n\\n### 2.1 تعريف الكيان المبلغ المعين المحلي\\n\\nالكيان المبلغ المعين المحلي يعني: (ا) كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي. (ب) مشروع مشترك او مشروع مشترك تابع يقدم اقرار الضريبة التكميلية ويسددها نيابة عن جميع اعضاء مجموعة مشاريع مشتركة محلية. [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 من يتقدم عند تعيين كيان مبلغ معين محلي\\n\\naذا تم تعيين كيان مبلغ معين محلي، يكون الكيان المبلغ المعين المحلي فقط هو الذي يجوز له تقديم طلب التوضيح نيابة عن اي كيان او منشاة دائمة في مجموعة المؤسسات متعددة الجنسيات. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] لا يجوز لاي كيان عضو آخر التقدم بنفسه اذا كان قد جرى تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 الحساب ورقم التسجيل المطلوب\\n\\nيجب التقديم من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة الذي صدر للكيان المبلغ المعين المحلي تحديدا. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18] التقديم من حساب غير صحيح يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 اشتراط التسجيل\\n\\nيجوز فقط للمسجلين للضريبة التكميلية التقدم، ما لم يكن الطلب عن التسجيل او مقدما من كيان مستثنى (المادة 5-1) او كيان استثماري موجود في الدولة (المادة 3-2) من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n## 3. حدود المسائل المقبولة في الاصدار الحالي\\n\\n### 3.1 ما يقبل توضيحه الان\\n\\nفي ظل الاصدار الحالي (يوليو 2026) المسالة الوحيدة المقبولة من طلبات توضيح الضريبة التكميلية هي استفسارات التسجيل فقط. كافة الجوانب الاخرى لتشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج النطاق في الوقت الراهن. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 موعد الاعلان اللاحق\\n\\nستعلن الهيئة عن تاريخ البدء بقبول طلبات التوضيح لكافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ هذا الدليل ان ذلك الاعلان قد صدر. لا توجد بيانات اعلان احدث في المصدر المتاح.\\n\\n### 3.3 الموضوعات خارج نطاق التوضيح بوجه عام\\n\\nالاستثناءات الادارية، طلبات تقسيط الغرامات والاعفاء منها، اتفاقيات التسعير المسبق (للانواع غير المتاحة)، تجزئة ضريبة المدخلات بآلية خاصة، شهادات النشاط التجاري، مسائل تقنية المعلومات، اعادة النظر ومراجعة التقييم، اصدار شهادة الموطن الضريبي (الا للاهلية). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n## 4. المسائل المؤهلة\\n\\nيجوز التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك مع: تعلق الطلب بضرائب اتحادية او غرامات لا الاعفاء منها، الاشارة الواضحة لنوع الضريبة، تعلقه بحقائق مقدم الطلب لا بطرف ثالث، تضمينه جميع المعلومات اللازمة. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n## 5. اسباب الرفض\\n\\n### 5.1 رفض حتمي\\n\\nالفئة الاولى - مقدم الطلب غير مؤهل: تقديم بلا اثبات تفويض [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]، وكيل ضريبي لا يذكر تفاصيل دافع الضريبة [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]، وكيل غير مسجل لنوع الضريبة (مع ملاحظة ان الوكيل المسجل لضريبة الشركات يجوز له التقديم للضريبة التكميلية) [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]، كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]، غير مسجل للضريبة التكميلية دون استثناء [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]، شخص طبيعي والطلب عن شخص اعتباري [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]، مستشار ضريبي ليس وكيلا مسجلا [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12].\\n\\nالفئة الثانية - الموضوع خارج النطاق: كافة جوانب الضريبة التكميلية ما عدا التسجيل حتى صدور الاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] والموضوعات العامة خارج النطاق.\\n\\nالفئة الثالثة - عدم الرد على طلب معلومات اضافية: عدم التقديم خلال 40 يوم عمل يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 رفض جوازي\\n\\nطلبات غير مكتملة (غياب التحليل الفني، غياب المعاملة البديلة، غياب المستندات، تناقض النموذج مع المستندات) [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]، لا مسالة حقيقية (مسالة مغطاة سابقا، طلب تاكيد فقط) [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]، حالات تدقيق وتقييم [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]، حالات اخرى (سيناريو افتراضي، طلب مشورة، تاكيد مسالة واقعية، تاكيد السعر المحايد، طلب اداري محض، احتمال تهرب ضريبي) [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7].\\n\\nعند الرفض لا ترد الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n## 6. الرسوم\\n\\nضريبة واحدة: 1500 درهم لكل طلب. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4] اكثر من ضريبة: 2250 درهم لكل طلب (فارق 750 درهما). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] الرسوم غير قابلة للاسترداد الا في الحالات الاستثنائية. الدفع عبر منصة امارات تاكس ببطاقة مصرفية. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6] عند تعدد الضرائب لذات المسالة تدفع 2250 درهم وتصدر توضيحات منفصلة لكل نوع. اذا كانت المسائل مختلفة يلزم طلبان منفصلان. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n## 7. رد الرسوم\\n\\n### 7.1 حالات الرد التلقائي\\n\\nترد الرسوم تلقائيا اذا قررت الهيئة عدم الاصدار في: 1) سحب الطلب خلال يومي عمل من تاريخ تقديمه [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]، 2) مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسالة اخرى غير التسجيل [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]، 3) مقدم الطلب يخضع للتدقيق وقت التقديم [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]، 4) الطلب عن اجراءات واجبة التطبيق نتيجة قرار الهيئة [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]، 5) الطلب مكرر والهيئة تعمل عليه [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]، 6) الطلب عن موضوع تنسق الهيئة فيه مع وزارة المالية لتعديل التشريعات [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13].\\n\\nنافذة السحب مع الاسترداد يومان فقط؛ السحب بعدها لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 مبلغ الاسترداد\\n\\nطلب ضريبة واحدة لم يصدر توضيحه: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21] طلب اكثر من ضريبة لم يصدر اي توضيح: 2250 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2] طلب اكثر من ضريبة وصدر توضيح لواحدة فقط: 750 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] طلب اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9] اي حالة اخرى: لا ترد الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 الطبيعة والقيود\\n\\nالتوضيح ليس قرارا رسميا ولا يخضع لتسوية النزاعات ولا يجوز اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12] ينطبق حصرا على مقدم الطلب المحدد والاسئلة والحقائق ونوع الضريبة المحددة. لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16] الهيئة ملزمة اداريا باتباعه اذا كانت الظروف الواقعية متطابقة جوهريا. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 البطلان من الاساس\\n\\nيبطل التوضيح كانه لم يصدر في: الحقائق تختلف عن المعاملة المنفذة [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]، وجود احتيال او تحريف او اخفاء حقيقة جوهرية [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]، عدم استيفاء شرط او افتراض نص عليه التوضيح [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23].\\n\\n### 8.3 وقف العمل بالتوضيح\\n\\nيتوقف العمل (دون بطلان من الاساس) عند: الغاء او تعديل التشريع الذي بني عليه، او اصدار الهيئة توضيحا عاما لاحقا يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] لا تلتزم الهيئة باخطار مقدم الطلب وتقع عليه مسؤولية المتابعة. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان اي اعلان لاحق قد صدر او نفذ.\\n\\n### 8.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة السحب في اي وقت؛ يجوز الاعتماد على التوضيح حتى تاريخ سريان السحب فقط. التوضيح اللاحق يحل محل السابق من تاريخه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n## 9. عملية التقديم\\n\\n### 9.1 القناة واللغة\\n\\nتقبل الطلبات حصرا عبر منصة امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2] يصدر التوضيح بذات لغة الطلب (عربي للعربي وانجليزي للانجليزي)؛ اختيار اللغة قبل البدء الزامي. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 9.2 المستندات المطلوبة\\n\\nخطاب توضيحي (الحقائق الاساسية والاستفسار الفني والتشريعات وراي المقدم والمعاملة البديلة) + ادلة مستندية (عقود وفواتير ومراسلات) + اي مشورة ضريبية من اطراف ثالثة. عند تعدد الضرائب يقدم ما سبق لكل نوع. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24] صيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 9.3 المهل\\n\\nمهلة المسودة: 40 يوم عمل من تاريخ البدء على المنصة. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] الطلبات بعد 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n## 10. مهل الرد والاصدار\\n\\nاصدار التوضيح: 60 يوم عمل من تاريخ استلام الطلب او من تاريخ استلام المعلومات الاضافية. رد مقدم الطلب على طلب معلومات اضافية: 40 يوم عمل (عدم الرد يؤدي الى الرفض الحتمي). في المسائل المعقدة يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n## 11. الاخطاء الشائعة\\n\\n1. كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. استخدام حساب او رقم تسجيل غير المخصص للضريبة التكميلية للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. تقديم طلب في جوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. تقديم من مستشار ضريبي غير مسجل كوكيل. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. عدم استكمال النموذج او غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n9. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n## 12. هيكل الخطاب التوضيحي\\n\\n1. المعلومات الاساسية: وصف كامل للمعاملة (الكيانات، مرة واحدة ام مستمرة، سابقة ام حالية ام مستقبلية). [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. الطلب: سؤال واضح مرقم ان تعدد. اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. التشريعات والارشادات: مواد وبنود محددة من تشريع الحد الادنى مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. التحليل الفني: تحليل مفصل واستنتاج صريح. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. المعاملة البديلة: تحليل البديل وشرح سبب كونه اقل ملاءمة. غياب هذا القسم يشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n## 13. المعلومات المجهولة\\n\\napplicant_identity = null: الوثيقة تحدد فئات المقدمين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي.\\n\\ntax_group_membership = null: الوثيقة تصف الشروط الاجرائية لكن لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات.\\n\\ndesignated_entity = null: التعريف وارد في المصطلحات [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] لكن آلية التعيين تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة. لا توجد بيانات كيان في المصدر المتاح.\\n\\nfacts_and_documents = null: الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات لكل معاملة من معاملات الضريبة التكميلية.\\n\\nlater_scope_announcement = null: الوثيقة تشير الى الربع الرابع 2026 كموعد للاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] لكن لا يمكن الاستنتاج ان الاعلان قد صدر. لم يقدم اعلان احدث.\\n\\n## 14. المراجع التشريعية\\n\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم 28 لسنة 2022\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم 47 لسنة 2022\\n- قرار مجلس الوزراء رقم 142 لسنة 2024 (فرض الضريبة التكميلية)\\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\\n- قرار مجلس الوزراء رقم 65 لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم 5 لسنة 2021 المحدث بقرار الهيئة رقم 2 لسنة 2026\\n- قرار الهيئة رقم 5 لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. مستند الى TPGPC1 يوليو 2026.\\n\"}],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_RMFbLZYdZvN2Zz2FP1i2bw",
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
          "toolUseId": "tooluse_RMFbLZYdZvN2Zz2FP1i2bw",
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
  "number": 47,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 121277,
    "output_tokens": 146,
    "total_tokens": 121423,
    "provider_total_tokens": 121423,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 113580,
    "cache_write_input_tokens": 7696
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6129655660006392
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
              "expected_revision": 2,
              "request_id": "guide-short-test-v1",
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# test\nline2\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_xi5pOD9tVUxjwf4CJNS3F5",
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
        "inputTokens": 7696,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 113580,
    "cacheReadInputTokens": 113580,
    "cacheWriteInputTokenCount": 7696,
    "cacheWriteInputTokens": 7696,
    "inputTokens": 1,
    "outputTokens": 146,
    "serverToolUsage": {},
    "totalTokens": 121423
  },
  "metrics": {
    "latencyMs": 2082
  }
}
```

## API call 48

[Full submitted request](api_calls/048.request.json) · [Native provider response](api_calls/048.response.json)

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

93 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "guide-short-test-v1",
            "texts": [
              {
                "name": "guide.md",
                "content": "# test\nline2\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_xi5pOD9tVUxjwf4CJNS3F5",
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
          "toolUseId": "tooluse_xi5pOD9tVUxjwf4CJNS3F5",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/guide.md",
                    "sha256": "a26164bbe11320d06ba18397781acb9deae49b040851cacd9bdbce4f3550447a",
                    "bytes": 13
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
  "number": 48,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 121521,
    "output_tokens": 7476,
    "total_tokens": 128997,
    "provider_total_tokens": 128997,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 121276,
    "cache_write_input_tokens": 244
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 78.21365830800096
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملف القصير نجح. المشكلة في حجم المحتوى أو ترميزه. أحفظ الآن الإصدار الكامل مع الملفين معاً."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "request_id": "both-files-v2-final",
              "texts": "[\n  {\"content\": \"{\\\"scope\\\":\\\"top_up_tax\\\",\\\"single_tax_fee_aed\\\":1500,\\\"multi_tax_fee_aed\\\":2250,\\\"partial_refund_aed\\\":750,\\\"draft_deadline_workdays\\\":40,\\\"information_reply_workdays\\\":40,\\\"response_workdays\\\":60,\\\"withdrawal_refund_window_workdays\\\":2,\\\"upload_limit_mb\\\":5,\\\"request_language_controls_answer\\\":true,\\\"unknown_inputs\\\":{\\\"applicant_identity\\\":null,\\\"tax_group_membership\\\":null,\\\"designated_entity\\\":null,\\\"facts_and_documents\\\":null,\\\"later_scope_announcement\\\":null}}\\n\", \"name\": \"result.json\"},\n  {\"content\": \"# دليل التوضيح الضريبي الخاص - الضريبة التكميلية\\nالمرجع: TPGPC1 يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n## 1. تعريف التوضيح الخاص\\nمستند رسمي مختوم وموقع من المدير العام او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n## 2. من يتقدم وباي حساب\\n\\n### 2.1 تعريف الكيان المبلغ المعين المحلي\\nيعني: (ا) كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي. (ب) مشروع مشترك او مشروع مشترك تابع يسدد الضريبة نيابة عن مجموعة مشاريع مشتركة محلية. [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 من يتقدم عند تعيين كيان مبلغ معين محلي\\nاذا تم تعيين كيان مبلغ معين محلي، يكون هو فقط الذي يجوز له تقديم طلب التوضيح نيابة عن اي كيان او منشاة دائمة في المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] لا يجوز لاي كيان عضو آخر التقدم بنفسه. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 الحساب ورقم التسجيل\\nيجب التقديم من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة الصادر للكيان المبلغ المعين المحلي تحديدا. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18] التقديم من حساب غير صحيح يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 اشتراط التسجيل\\nيجوز فقط للمسجلين للضريبة التكميلية التقدم، ما لم يكن الطلب عن التسجيل او المقدم كيان مستثنى (م5-1) او كيان استثماري موجود في الدولة (م3-2) من تشريع الحد الادنى. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n## 3. حدود المسائل المقبولة في الاصدار الحالي\\n\\n### 3.1 ما يقبل توضيحه الان\\nالمسالة الوحيدة المقبولة في ظل الاصدار الحالي (يوليو 2026) هي استفسارات التسجيل فقط. كافة الجوانب الاخرى لتشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج النطاق حاليا. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 موعد الاعلان اللاحق\\nستعلن الهيئة عن تاريخ البدء بقبول توضيحات كافة جوانب تشريع الحد الادنى في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان ذلك الاعلان قد صدر. لا توجد بيانات اعلان احدث في المصدر المتاح.\\n\\n### 3.3 موضوعات خارج النطاق بوجه عام\\nالاستثناءات الادارية، تقسيط الغرامات والاعفاء منها، اتفاقيات التسعير المسبق (للانواع غير المتاحة)، تجزئة ضريبة المدخلات بآلية خاصة، شهادات النشاط التجاري، مسائل تقنية المعلومات، اعادة النظر ومراجعة التقييم، اصدار شهادة الموطن الضريبي (الا للاهلية). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n## 4. المسائل المؤهلة\\nيجوز التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك مع: تعلق الطلب بضرائب اتحادية لا الاعفاء منها، الاشارة الواضحة لنوع الضريبة، تعلقه بحقائق مقدم الطلب لا بطرف ثالث، تضمينه جميع المعلومات اللازمة. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n## 5. اسباب الرفض\\n\\n### 5.1 رفض حتمي\\nالفئة الاولى - مقدم الطلب غير مؤهل: بلا اثبات تفويض [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]، وكيل لا يذكر تفاصيل دافع الضريبة [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]، وكيل غير مسجل لنوع الضريبة (الوكيل المسجل لضريبة الشركات يجوز له التقديم للضريبة التكميلية) [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]، كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]، غير مسجل للضريبة التكميلية دون استثناء [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]، شخص طبيعي والطلب عن شخص اعتباري [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]، مستشار ضريبي ليس وكيلا مسجلا [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12].\\nالفئة الثانية - الموضوع خارج النطاق: كافة جوانب الضريبة التكميلية ما عدا التسجيل حتى صدور الاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] والموضوعات العامة خارج النطاق.\\nالفئة الثالثة - عدم الرد على طلب معلومات اضافية: عدم التقديم خلال 40 يوم عمل يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 رفض جوازي\\nطلبات غير مكتملة (غياب التحليل الفني، غياب المعاملة البديلة يدل على ان المسالة ليست حقيقية، غياب المستندات، تناقض في النموذج) [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]، لا مسالة حقيقية (مسالة مغطاة سابقا او طلب تاكيد فقط) [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]، حالات تدقيق وتقييم [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]، حالات اخرى (سيناريو افتراضي، طلب مشورة، تاكيد واقعة لا تثبت الا بتدقيق، تاكيد السعر المحايد، طلب اداري محض، احتمال تهرب ضريبي) [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7].\\nعند الرفض لا ترد الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n## 6. الرسوم\\nضريبة واحدة: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4] اكثر من ضريبة: 2250 درهم (فارق 750 درهما). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] الرسوم غير قابلة للاسترداد الا في حالات القسم 7. الدفع عبر امارات تاكس ببطاقة مصرفية. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6] عند تعدد الضرائب لذات المسالة تدفع 2250 درهم وتصدر توضيحات منفصلة؛ اذا كانت المسائل مختلفة يلزم طلبان منفصلان. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n## 7. رد الرسوم\\n\\n### 7.1 حالات الرد التلقائي\\nترد الرسوم تلقائيا اذا قررت الهيئة عدم الاصدار في: 1) سحب الطلب خلال يومي عمل من تاريخ تقديمه [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]، 2) مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسالة اخرى غير التسجيل [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]، 3) مقدم الطلب يخضع للتدقيق وقت التقديم [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]، 4) الطلب عن اجراءات واجبة التطبيق نتيجة قرار الهيئة [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]، 5) الطلب مكرر والهيئة تعمل عليه [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]، 6) الطلب عن موضوع تنسق الهيئة مع وزارة المالية لتعديل التشريعات [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13].\\nنافذة السحب مع الاسترداد: يومان فقط؛ السحب بعدها لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 مبلغ الاسترداد\\nطلب ضريبة واحدة لم يصدر توضيحه: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21] طلب اكثر من ضريبة لم يصدر اي توضيح: 2250 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2] طلب اكثر من ضريبة وصدر توضيح لواحدة فقط: 750 درهما (الفارق). [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] طلب اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9] اي حالة اخرى: لا ترد الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 الطبيعة والقيود\\nالتوضيح ليس قرارا رسميا ولا يخضع لتسوية النزاعات ولا يجوز اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12] ينطبق حصرا على مقدم الطلب المحدد والاسئلة والحقائق ونوع الضريبة المحددة؛ لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16] الهيئة ملزمة اداريا باتباعه اذا كانت الظروف متطابقة جوهريا. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 البطلان من الاساس\\nيبطل التوضيح كانه لم يصدر في: الحقائق تختلف عن المعاملة المنفذة [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]، وجود احتيال او تحريف او اخفاء حقيقة جوهرية [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]، عدم استيفاء شرط او افتراض نص عليه التوضيح [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23].\\n\\n### 8.3 وقف العمل بالتوضيح\\nيتوقف العمل (دون بطلان من الاساس) عند: الغاء او تعديل التشريع الذي بني عليه، او اصدار الهيئة توضيحا عاما لاحقا يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] لا تلتزم الهيئة باخطار مقدم الطلب وتقع عليه مسؤولية متابعة التغييرات. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان اي اعلان لاحق قد صدر او نفذ.\\n\\n### 8.4 سحب الهيئة للتوضيح\\nيجوز للهيئة السحب في اي وقت؛ الاعتماد على التوضيح مشروع حتى تاريخ سريان السحب فقط. التوضيح اللاحق يحل محل السابق من تاريخه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n## 9. عملية التقديم\\n\\n### 9.1 القناة واللغة\\nتقبل الطلبات حصرا عبر منصة امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2] يصدر التوضيح بذات لغة الطلب (عربي للعربي وانجليزي للانجليزي)؛ اختيار اللغة قبل البدء الزامي. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 9.2 المستندات المطلوبة\\nخطاب توضيحي (الحقائق الاساسية، الاستفسار الفني، التشريعات ذات الصلة، راي المقدم الفني، المعاملة البديلة) + ادلة مستندية (عقود وفواتير ومراسلات) + اي مشورة ضريبية من اطراف ثالثة. عند تعدد الضرائب يقدم ما سبق لكل نوع. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24] صيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف الواحد: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 9.3 المهل\\nمهلة المسودة: 40 يوم عمل من تاريخ البدء على المنصة وإلا يغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] الطلبات بعد 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n## 10. مهل الرد والاصدار\\naصدار التوضيح: 60 يوم عمل من تاريخ استلام الطلب او من تاريخ استلام المعلومات الاضافية. رد مقدم الطلب على طلب معلومات اضافية: 40 يوم عمل (عدم الرد يؤدي الى الرفض الحتمي). في المسائل المعقدة يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n## 11. الاخطاء الشائعة\\n1. كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. استخدام حساب او رقم تسجيل غير المخصص للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. تقديم طلب في جوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. تقديم من مستشار ضريبي غير مسجل كوكيل. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. عدم استكمال النموذج او غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n9. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n## 12. هيكل الخطاب التوضيحي\\n1. المعلومات الاساسية: وصف كامل للمعاملة. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. الطلب: سؤال واضح مرقم ان تعدد؛ اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. التشريعات والارشادات: مواد وبنود محددة من تشريع الحد الادنى مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. التحليل الفني والتقييم: تحليل مفصل واستنتاج صريح. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. المعاملة البديلة: تحليل البديل وشرح سبب كونه اقل ملاءمة؛ غيابه يشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n## 13. المعلومات المجهولة\\napplicant_identity = null: الوثيقة تحدد فئات المقدمين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي.\\ntax_group_membership = null: الوثيقة تصف الشروط الاجرائية لكن لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات.\\ndesignated_entity = null: التعريف وارد في المصطلحات [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] لكن آلية التعيين تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة؛ لا توجد بيانات كيان في المصدر المتاح.\\nfacts_and_documents = null: الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات لكل معاملة من معاملات الضريبة التكميلية.\\nlater_scope_announcement = null: الوثيقة تشير الى الربع الرابع 2026 كموعد للاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] لكن لا يمكن الاستنتاج ان الاعلان قد صدر؛ لم يقدم اعلان احدث.\\n\\n## 14. المراجع التشريعية\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم 28 لسنة 2022\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم 47 لسنة 2022\\n- قرار مجلس الوزراء رقم 142 لسنة 2024 (فرض الضريبة التكميلية)\\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\\n- قرار مجلس الوزراء رقم 65 لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم 5 لسنة 2021 المحدث بقرار الهيئة رقم 2 لسنة 2026\\n- قرار الهيئة رقم 5 لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. مستند الى TPGPC1 يوليو 2026.\\n\", \"name\": \"guide.md\"}\n],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6a2BKWBBbiKAUdEHHDIP7t",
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
        "inputTokens": 244,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 121276,
    "cacheReadInputTokens": 121276,
    "cacheWriteInputTokenCount": 244,
    "cacheWriteInputTokens": 244,
    "inputTokens": 1,
    "outputTokens": 7476,
    "serverToolUsage": {},
    "totalTokens": 128997
  },
  "metrics": {
    "latencyMs": 77649
  }
}
```

### Model text, verbatim

الملف القصير نجح. المشكلة في حجم المحتوى أو ترميزه. أحفظ الآن الإصدار الكامل مع الملفين معاً.
## API call 49

[Full submitted request](api_calls/049.request.json) · [Native provider response](api_calls/049.response.json)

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

95 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الملف القصير نجح. المشكلة في حجم المحتوى أو ترميزه. أحفظ الآن الإصدار الكامل مع الملفين معاً."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "request_id": "both-files-v2-final",
            "texts": "[\n  {\"content\": \"{\\\"scope\\\":\\\"top_up_tax\\\",\\\"single_tax_fee_aed\\\":1500,\\\"multi_tax_fee_aed\\\":2250,\\\"partial_refund_aed\\\":750,\\\"draft_deadline_workdays\\\":40,\\\"information_reply_workdays\\\":40,\\\"response_workdays\\\":60,\\\"withdrawal_refund_window_workdays\\\":2,\\\"upload_limit_mb\\\":5,\\\"request_language_controls_answer\\\":true,\\\"unknown_inputs\\\":{\\\"applicant_identity\\\":null,\\\"tax_group_membership\\\":null,\\\"designated_entity\\\":null,\\\"facts_and_documents\\\":null,\\\"later_scope_announcement\\\":null}}\\n\", \"name\": \"result.json\"},\n  {\"content\": \"# دليل التوضيح الضريبي الخاص - الضريبة التكميلية\\nالمرجع: TPGPC1 يوليو 2026 | الهيئة الاتحادية للضرائب\\n\\n## 1. تعريف التوضيح الخاص\\nمستند رسمي مختوم وموقع من المدير العام او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n## 2. من يتقدم وباي حساب\\n\\n### 2.1 تعريف الكيان المبلغ المعين المحلي\\nيعني: (ا) كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي. (ب) مشروع مشترك او مشروع مشترك تابع يسدد الضريبة نيابة عن مجموعة مشاريع مشتركة محلية. [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 من يتقدم عند تعيين كيان مبلغ معين محلي\\nاذا تم تعيين كيان مبلغ معين محلي، يكون هو فقط الذي يجوز له تقديم طلب التوضيح نيابة عن اي كيان او منشاة دائمة في المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] لا يجوز لاي كيان عضو آخر التقدم بنفسه. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 الحساب ورقم التسجيل\\nيجب التقديم من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة الصادر للكيان المبلغ المعين المحلي تحديدا. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18] التقديم من حساب غير صحيح يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 اشتراط التسجيل\\nيجوز فقط للمسجلين للضريبة التكميلية التقدم، ما لم يكن الطلب عن التسجيل او المقدم كيان مستثنى (م5-1) او كيان استثماري موجود في الدولة (م3-2) من تشريع الحد الادنى. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n## 3. حدود المسائل المقبولة في الاصدار الحالي\\n\\n### 3.1 ما يقبل توضيحه الان\\nالمسالة الوحيدة المقبولة في ظل الاصدار الحالي (يوليو 2026) هي استفسارات التسجيل فقط. كافة الجوانب الاخرى لتشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج النطاق حاليا. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 موعد الاعلان اللاحق\\nستعلن الهيئة عن تاريخ البدء بقبول توضيحات كافة جوانب تشريع الحد الادنى في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان ذلك الاعلان قد صدر. لا توجد بيانات اعلان احدث في المصدر المتاح.\\n\\n### 3.3 موضوعات خارج النطاق بوجه عام\\nالاستثناءات الادارية، تقسيط الغرامات والاعفاء منها، اتفاقيات التسعير المسبق (للانواع غير المتاحة)، تجزئة ضريبة المدخلات بآلية خاصة، شهادات النشاط التجاري، مسائل تقنية المعلومات، اعادة النظر ومراجعة التقييم، اصدار شهادة الموطن الضريبي (الا للاهلية). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n## 4. المسائل المؤهلة\\nيجوز التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك مع: تعلق الطلب بضرائب اتحادية لا الاعفاء منها، الاشارة الواضحة لنوع الضريبة، تعلقه بحقائق مقدم الطلب لا بطرف ثالث، تضمينه جميع المعلومات اللازمة. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n## 5. اسباب الرفض\\n\\n### 5.1 رفض حتمي\\nالفئة الاولى - مقدم الطلب غير مؤهل: بلا اثبات تفويض [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]، وكيل لا يذكر تفاصيل دافع الضريبة [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]، وكيل غير مسجل لنوع الضريبة (الوكيل المسجل لضريبة الشركات يجوز له التقديم للضريبة التكميلية) [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]، كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]، غير مسجل للضريبة التكميلية دون استثناء [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]، شخص طبيعي والطلب عن شخص اعتباري [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]، مستشار ضريبي ليس وكيلا مسجلا [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12].\\nالفئة الثانية - الموضوع خارج النطاق: كافة جوانب الضريبة التكميلية ما عدا التسجيل حتى صدور الاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] والموضوعات العامة خارج النطاق.\\nالفئة الثالثة - عدم الرد على طلب معلومات اضافية: عدم التقديم خلال 40 يوم عمل يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 رفض جوازي\\nطلبات غير مكتملة (غياب التحليل الفني، غياب المعاملة البديلة يدل على ان المسالة ليست حقيقية، غياب المستندات، تناقض في النموذج) [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]، لا مسالة حقيقية (مسالة مغطاة سابقا او طلب تاكيد فقط) [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]، حالات تدقيق وتقييم [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]، حالات اخرى (سيناريو افتراضي، طلب مشورة، تاكيد واقعة لا تثبت الا بتدقيق، تاكيد السعر المحايد، طلب اداري محض، احتمال تهرب ضريبي) [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7].\\nعند الرفض لا ترد الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n## 6. الرسوم\\nضريبة واحدة: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4] اكثر من ضريبة: 2250 درهم (فارق 750 درهما). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] الرسوم غير قابلة للاسترداد الا في حالات القسم 7. الدفع عبر امارات تاكس ببطاقة مصرفية. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6] عند تعدد الضرائب لذات المسالة تدفع 2250 درهم وتصدر توضيحات منفصلة؛ اذا كانت المسائل مختلفة يلزم طلبان منفصلان. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n## 7. رد الرسوم\\n\\n### 7.1 حالات الرد التلقائي\\nترد الرسوم تلقائيا اذا قررت الهيئة عدم الاصدار في: 1) سحب الطلب خلال يومي عمل من تاريخ تقديمه [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]، 2) مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسالة اخرى غير التسجيل [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]، 3) مقدم الطلب يخضع للتدقيق وقت التقديم [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]، 4) الطلب عن اجراءات واجبة التطبيق نتيجة قرار الهيئة [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]، 5) الطلب مكرر والهيئة تعمل عليه [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]، 6) الطلب عن موضوع تنسق الهيئة مع وزارة المالية لتعديل التشريعات [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13].\\nنافذة السحب مع الاسترداد: يومان فقط؛ السحب بعدها لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 مبلغ الاسترداد\\nطلب ضريبة واحدة لم يصدر توضيحه: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21] طلب اكثر من ضريبة لم يصدر اي توضيح: 2250 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2] طلب اكثر من ضريبة وصدر توضيح لواحدة فقط: 750 درهما (الفارق). [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] طلب اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9] اي حالة اخرى: لا ترد الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 الطبيعة والقيود\\nالتوضيح ليس قرارا رسميا ولا يخضع لتسوية النزاعات ولا يجوز اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12] ينطبق حصرا على مقدم الطلب المحدد والاسئلة والحقائق ونوع الضريبة المحددة؛ لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16] الهيئة ملزمة اداريا باتباعه اذا كانت الظروف متطابقة جوهريا. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 البطلان من الاساس\\nيبطل التوضيح كانه لم يصدر في: الحقائق تختلف عن المعاملة المنفذة [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]، وجود احتيال او تحريف او اخفاء حقيقة جوهرية [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]، عدم استيفاء شرط او افتراض نص عليه التوضيح [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23].\\n\\n### 8.3 وقف العمل بالتوضيح\\nيتوقف العمل (دون بطلان من الاساس) عند: الغاء او تعديل التشريع الذي بني عليه، او اصدار الهيئة توضيحا عاما لاحقا يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] لا تلتزم الهيئة باخطار مقدم الطلب وتقع عليه مسؤولية متابعة التغييرات. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان اي اعلان لاحق قد صدر او نفذ.\\n\\n### 8.4 سحب الهيئة للتوضيح\\nيجوز للهيئة السحب في اي وقت؛ الاعتماد على التوضيح مشروع حتى تاريخ سريان السحب فقط. التوضيح اللاحق يحل محل السابق من تاريخه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n## 9. عملية التقديم\\n\\n### 9.1 القناة واللغة\\nتقبل الطلبات حصرا عبر منصة امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2] يصدر التوضيح بذات لغة الطلب (عربي للعربي وانجليزي للانجليزي)؛ اختيار اللغة قبل البدء الزامي. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n### 9.2 المستندات المطلوبة\\nخطاب توضيحي (الحقائق الاساسية، الاستفسار الفني، التشريعات ذات الصلة، راي المقدم الفني، المعاملة البديلة) + ادلة مستندية (عقود وفواتير ومراسلات) + اي مشورة ضريبية من اطراف ثالثة. عند تعدد الضرائب يقدم ما سبق لكل نوع. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24] صيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف الواحد: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n### 9.3 المهل\\nمهلة المسودة: 40 يوم عمل من تاريخ البدء على المنصة وإلا يغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] الطلبات بعد 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n## 10. مهل الرد والاصدار\\naصدار التوضيح: 60 يوم عمل من تاريخ استلام الطلب او من تاريخ استلام المعلومات الاضافية. رد مقدم الطلب على طلب معلومات اضافية: 40 يوم عمل (عدم الرد يؤدي الى الرفض الحتمي). في المسائل المعقدة يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n## 11. الاخطاء الشائعة\\n1. كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. استخدام حساب او رقم تسجيل غير المخصص للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. تقديم طلب في جوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. تقديم من مستشار ضريبي غير مسجل كوكيل. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. عدم استكمال النموذج او غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n9. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n## 12. هيكل الخطاب التوضيحي\\n1. المعلومات الاساسية: وصف كامل للمعاملة. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. الطلب: سؤال واضح مرقم ان تعدد؛ اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. التشريعات والارشادات: مواد وبنود محددة من تشريع الحد الادنى مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. التحليل الفني والتقييم: تحليل مفصل واستنتاج صريح. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. المعاملة البديلة: تحليل البديل وشرح سبب كونه اقل ملاءمة؛ غيابه يشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n## 13. المعلومات المجهولة\\napplicant_identity = null: الوثيقة تحدد فئات المقدمين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي.\\ntax_group_membership = null: الوثيقة تصف الشروط الاجرائية لكن لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات.\\ndesignated_entity = null: التعريف وارد في المصطلحات [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] لكن آلية التعيين تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة؛ لا توجد بيانات كيان في المصدر المتاح.\\nfacts_and_documents = null: الوثيقة تصف المبدا العام لكن لا تدرج قوائم حصرية للوقائع والمستندات لكل معاملة من معاملات الضريبة التكميلية.\\nlater_scope_announcement = null: الوثيقة تشير الى الربع الرابع 2026 كموعد للاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] لكن لا يمكن الاستنتاج ان الاعلان قد صدر؛ لم يقدم اعلان احدث.\\n\\n## 14. المراجع التشريعية\\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم 28 لسنة 2022\\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم 47 لسنة 2022\\n- قرار مجلس الوزراء رقم 142 لسنة 2024 (فرض الضريبة التكميلية)\\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\\n- قرار مجلس الوزراء رقم 65 لسنة 2020 (رسوم الخدمات)\\n- قرار الهيئة رقم 5 لسنة 2021 المحدث بقرار الهيئة رقم 2 لسنة 2026\\n- قرار الهيئة رقم 5 لسنة 2024 (رد رسوم التوضيحات)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. مستند الى TPGPC1 يوليو 2026.\\n\", \"name\": \"guide.md\"}\n],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6a2BKWBBbiKAUdEHHDIP7t",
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
          "toolUseId": "tooluse_6a2BKWBBbiKAUdEHHDIP7t",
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
  "number": 49,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 129064,
    "output_tokens": 6881,
    "total_tokens": 135945,
    "provider_total_tokens": 135945,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 121520,
    "cache_write_input_tokens": 7543
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 70.56226090300152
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
              "request_id": "guide-p1-v1",
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# دليل التوضيح الضريبي الخاص - الضريبة التكميلية\nالمرجع: TPGPC1 يوليو 2026\n\n## 1. تعريف التوضيح الخاص\nمستند رسمي مختوم وموقع من المدير العام او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\n\n## 2. الضريبة التكميلية: من يتقدم وباي حساب\n\n### 2.1 تعريف الكيان المبلغ المعين المحلي\nيعني: (ا) كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي. (ب) مشروع مشترك او مشروع مشترك تابع يسدد الضريبة نيابة عن مجموعة مشاريع مشتركة محلية. [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\n\n### 2.2 من يتقدم عند تعيين كيان مبلغ معين محلي\naذا تم تعيين كيان مبلغ معين محلي، يكون هو فقط الذي يجوز له تقديم طلب التوضيح نيابة عن اي كيان او منشاة دائمة في المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] لا يجوز لاي كيان عضو آخر التقدم بنفسه. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n\n### 2.3 الحساب ورقم التسجيل\nيجب التقديم من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة الصادر للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18] التقديم من حساب غير صحيح يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\n\n### 2.4 اشتراط التسجيل\nيجوز فقط للمسجلين للضريبة التكميلية التقدم، ما لم يكن الطلب عن التسجيل او المقدم كيان مستثنى (م5-1) او كيان استثماري موجود في الدولة (م3-2) من تشريع الحد الادنى. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\n\n## 3. حدود المسائل المقبولة في الاصدار الحالي\n\n### 3.1 ما يقبل توضيحه الان\nالمسالة الوحيدة المقبولة في الاصدار الحالي (يوليو 2026) هي استفسارات التسجيل فقط. كافة الجوانب الاخرى لتشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج النطاق حاليا. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n### 3.2 موعد الاعلان اللاحق\nستعلن الهيئة عن تاريخ قبول توضيحات كافة جوانب تشريع الحد الادنى في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان ذلك الاعلان قد صدر. لا توجد بيانات اعلان احدث.\n\n### 3.3 موضوعات خارج النطاق بوجه عام\nالاستثناءات الادارية، تقسيط الغرامات والاعفاء منها، اتفاقيات التسعير المسبق (للانواع غير المتاحة)، تجزئة ضريبة المدخلات بآلية خاصة، شهادات النشاط التجاري، مسائل تقنية المعلومات، اعادة النظر ومراجعة التقييم، اصدار شهادة الموطن الضريبي (الا للاهلية). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\n\n## 4. المسائل المؤهلة\nيجوز التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك مع: تعلق الطلب بضرائب اتحادية لا الاعفاء منها، الاشارة الواضحة لنوع الضريبة، تعلقه بحقائق مقدم الطلب لا بطرف ثالث، تضمينه جميع المعلومات اللازمة. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\n\n## 5. اسباب الرفض\n\n### 5.1 رفض حتمي\nالفئة الاولى - مقدم الطلب غير مؤهل: بلا اثبات تفويض [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]، وكيل لا يذكر تفاصيل دافع الضريبة [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]، وكيل غير مسجل لنوع الضريبة (الوكيل المسجل لضريبة الشركات يجوز له التقديم للضريبة التكميلية) [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]، كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]، غير مسجل للضريبة التكميلية دون استثناء [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]، شخص طبيعي والطلب عن شخص اعتباري [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]، مستشار ضريبي ليس وكيلا مسجلا [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12].\nالفئة الثانية - الموضوع خارج النطاق: كافة جوانب الضريبة التكميلية ما عدا التسجيل حتى صدور الاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] والموضوعات العامة خارج النطاق.\nالفئة الثالثة - عدم الرد على طلب معلومات اضافية: عدم التقديم خلال 40 يوم عمل يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\n\n### 5.2 رفض جوازي\nطلبات غير مكتملة (غياب التحليل الفني، غياب المعاملة البديلة يدل على ان المسالة ليست حقيقية، غياب المستندات) [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]، لا مسالة حقيقية [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]، حالات تدقيق وتقييم [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]، حالات اخرى (سيناريو افتراضي، طلب مشورة، تاكيد واقعة لا تثبت الا بتدقيق، تاكيد السعر المحايد، طلب اداري محض، احتمال تهرب ضريبي) [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]. عند الرفض لا ترد الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\n\n## 6. الرسوم\nضريبة واحدة: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4] اكثر من ضريبة: 2250 درهم (فارق 750 درهما). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] الرسوم غير قابلة للاسترداد الا في حالات القسم 7. الدفع عبر امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6] عند تعدد الضرائب لذات المسالة تدفع 2250 درهم وتصدر توضيحات منفصلة؛ اذا اختلفت المسائل يلزم طلبان منفصلان. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\n\n## 7. رد الرسوم\n\n### 7.1 حالات الرد التلقائي\nترد الرسوم تلقائيا اذا قررت الهيئة عدم الاصدار في: 1) سحب الطلب خلال يومي عمل [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]، 2) مقدم الطلب غير مسجل لضريبة الشركات والطلب عن مسالة اخرى غير التسجيل [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]، 3) مقدم الطلب يخضع للتدقيق وقت التقديم [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]، 4) الطلب عن اجراءات واجبة نتيجة قرار الهيئة [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]، 5) الطلب مكرر والهيئة تعمل عليه [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]، 6) الطلب عن موضوع تنسق الهيئة مع وزارة المالية لتعديل التشريعات [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13].\nنافذة السحب مع الاسترداد: يومان فقط؛ السحب بعدها لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\n\n### 7.2 مبلغ الاسترداد\nطلب ضريبة واحدة لم يصدر توضيحه: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21] طلب اكثر من ضريبة لم يصدر اي توضيح: 2250 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2] طلب اكثر من ضريبة وصدر توضيح لواحدة فقط: 750 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] طلب اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9] اي حالة اخرى: لا ترد الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\n\n## 8. حدود الاعتماد على التوضيح الصادر\n\n### 8.1 الطبيعة والقيود\nالتوضيح ليس قرارا رسميا ولا يخضع لتسوية النزاعات ولا يجوز اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12] ينطبق حصرا على مقدم الطلب والاسئلة والحقائق ونوع الضريبة المحددة؛ لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16] الهيئة ملزمة اداريا باتباعه اذا كانت الظروف متطابقة جوهريا. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\n\n### 8.2 البطلان من الاساس\nيبطل التوضيح كانه لم يصدر في: الحقائق تختلف عن المعاملة المنفذة [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]، وجود احتيال او تحريف [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]، عدم استيفاء شرط نص عليه التوضيح [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23].\n\n### 8.3 وقف العمل بالتوضيح\nيتوقف العمل (دون بطلان من الاساس) عند الغاء او تعديل التشريع الذي بني عليه، او اصدار الهيئة توضيحا عاما لاحقا يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] لا تلتزم الهيئة باخطار مقدم الطلب وتقع عليه مسؤولية متابعة التغييرات. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان اي اعلان لاحق قد صدر او نفذ.\n\n### 8.4 سحب الهيئة للتوضيح\nيجوز للهيئة السحب في اي وقت؛ الاعتماد على التوضيح مشروع حتى تاريخ سريان السحب فقط. التوضيح اللاحق يحل محل السابق من تاريخه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\n\n## 9. عملية التقديم\nتقبل الطلبات حصرا عبر منصة امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2] يصدر التوضيح بذات لغة الطلب؛ اختيار اللغة قبل البدء الزامي. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10] المستندات: خطاب توضيحي (الحقائق والاستفسار الفني والتشريعات وراي المقدم والمعاملة البديلة) + ادلة مستندية + اي مشورة ضريبية. عند تعدد الضرائب يقدم ما سبق لكل نوع. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24] صيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24] مهلة المسودة: 40 يوم عمل وإلا يغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] الطلبات بعد 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\n\n## 10. مهل الرد والاصدار\naصدار التوضيح: 60 يوم عمل من تاريخ استلام الطلب او المعلومات الاضافية. رد مقدم الطلب على طلب معلومات اضافية: 40 يوم عمل (عدم الرد يؤدي الى الرفض الحتمي). في المسائل المعقدة يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\n\n## 11. الاخطاء الشائعة\n1. كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n2. استخدام حساب او رقم تسجيل غير المخصص للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\n3. تقديم طلب في جوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\n5. تقديم من مستشار ضريبي غير مسجل كوكيل. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\n6. عدم استكمال النموذج او غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\n8. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\n9. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\n\n## 12. هيكل الخطاب التوضيحي\n1. المعلومات الاساسية: وصف كامل للمعاملة. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\n2. الطلب: سؤال واضح مرقم؛ اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\n3. التشريعات والارشادات: مواد محددة من تشريع الحد الادنى مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\n4. التحليل الفني والتقييم: تحليل مفصل واستنتاج صريح. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\n5. المعاملة البديلة: تحليل البديل؛ غيابه يشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\n\n## 13. المعلومات المجهولة\napplicant_identity = null: الوثيقة تحدد فئات المقدمين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي.\ntax_group_membership = null: لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات.\ndesignated_entity = null: التعريف وارد [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] لكن آلية التعيين تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة؛ لا توجد بيانات كيان.\nfacts_and_documents = null: لا توجد قوائم حصرية للوقائع والمستندات لكل معاملة من معاملات الضريبة التكميلية.\nlater_scope_announcement = null: الاعلان منتظر في الربع الرابع 2026 [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] لكن لا يمكن الاستنتاج ان الاعلان قد صدر؛ لم يقدم اعلان احدث.\n\n## 14. المراجع التشريعية\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم 28 لسنة 2022\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم 47 لسنة 2022\n- قرار مجلس الوزراء رقم 142 لسنة 2024 (فرض الضريبة التكميلية)\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\n- قرار مجلس الوزراء رقم 65 لسنة 2020 (رسوم الخدمات)\n- قرار الهيئة رقم 5 لسنة 2021 المحدث بقرار الهيئة رقم 2 لسنة 2026\n- قرار الهيئة رقم 5 لسنة 2024 (رد رسوم التوضيحات)\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\n\n---\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. مستند الى TPGPC1 يوليو 2026.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_EzERxfMqIMoz7wn9Xnn4XK",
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
        "inputTokens": 7543,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 121520,
    "cacheReadInputTokens": 121520,
    "cacheWriteInputTokenCount": 7543,
    "cacheWriteInputTokens": 7543,
    "inputTokens": 1,
    "outputTokens": 6881,
    "serverToolUsage": {},
    "totalTokens": 135945
  },
  "metrics": {
    "latencyMs": 70002
  }
}
```

## API call 50

[Full submitted request](api_calls/050.request.json) · [Native provider response](api_calls/050.response.json)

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

97 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "request_id": "guide-p1-v1",
            "texts": [
              {
                "name": "guide.md",
                "content": "# دليل التوضيح الضريبي الخاص - الضريبة التكميلية\nالمرجع: TPGPC1 يوليو 2026\n\n## 1. تعريف التوضيح الخاص\nمستند رسمي مختوم وموقع من المدير العام او من ينوب عنه، يصدر ردا على طلب شخص محدد بشان المعاملة الضريبية لمعاملات محددة. يعتمد رد الهيئة حصرا على المعلومات التي يقدمها مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\n\n## 2. الضريبة التكميلية: من يتقدم وباي حساب\n\n### 2.1 تعريف الكيان المبلغ المعين المحلي\nيعني: (ا) كيان عضو يقدم اقرار الضريبة التكميلية ويسددها نيابة عن مجموعة رئيسية محلية او مجموعة فرعية محلية مملوكة بنسبة اقلية او كيان هجين عكسي. (ب) مشروع مشترك او مشروع مشترك تابع يسدد الضريبة نيابة عن مجموعة مشاريع مشتركة محلية. [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\n\n### 2.2 من يتقدم عند تعيين كيان مبلغ معين محلي\naذا تم تعيين كيان مبلغ معين محلي، يكون هو فقط الذي يجوز له تقديم طلب التوضيح نيابة عن اي كيان او منشاة دائمة في المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] لا يجوز لاي كيان عضو آخر التقدم بنفسه. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n\n### 2.3 الحساب ورقم التسجيل\nيجب التقديم من خلال حساب امارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة الصادر للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18] التقديم من حساب غير صحيح يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\n\n### 2.4 اشتراط التسجيل\nيجوز فقط للمسجلين للضريبة التكميلية التقدم، ما لم يكن الطلب عن التسجيل او المقدم كيان مستثنى (م5-1) او كيان استثماري موجود في الدولة (م3-2) من تشريع الحد الادنى. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\n\n## 3. حدود المسائل المقبولة في الاصدار الحالي\n\n### 3.1 ما يقبل توضيحه الان\nالمسالة الوحيدة المقبولة في الاصدار الحالي (يوليو 2026) هي استفسارات التسجيل فقط. كافة الجوانب الاخرى لتشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج النطاق حاليا. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n### 3.2 موعد الاعلان اللاحق\nستعلن الهيئة عن تاريخ قبول توضيحات كافة جوانب تشريع الحد الادنى في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان ذلك الاعلان قد صدر. لا توجد بيانات اعلان احدث.\n\n### 3.3 موضوعات خارج النطاق بوجه عام\nالاستثناءات الادارية، تقسيط الغرامات والاعفاء منها، اتفاقيات التسعير المسبق (للانواع غير المتاحة)، تجزئة ضريبة المدخلات بآلية خاصة، شهادات النشاط التجاري، مسائل تقنية المعلومات، اعادة النظر ومراجعة التقييم، اصدار شهادة الموطن الضريبي (الا للاهلية). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\n\n## 4. المسائل المؤهلة\nيجوز التقدم فقط عند توافر مسالة ضريبية محددة يحيط بها الشك مع: تعلق الطلب بضرائب اتحادية لا الاعفاء منها، الاشارة الواضحة لنوع الضريبة، تعلقه بحقائق مقدم الطلب لا بطرف ثالث، تضمينه جميع المعلومات اللازمة. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\n\n## 5. اسباب الرفض\n\n### 5.1 رفض حتمي\nالفئة الاولى - مقدم الطلب غير مؤهل: بلا اثبات تفويض [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]، وكيل لا يذكر تفاصيل دافع الضريبة [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]، وكيل غير مسجل لنوع الضريبة (الوكيل المسجل لضريبة الشركات يجوز له التقديم للضريبة التكميلية) [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]، كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]، غير مسجل للضريبة التكميلية دون استثناء [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]، شخص طبيعي والطلب عن شخص اعتباري [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]، مستشار ضريبي ليس وكيلا مسجلا [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12].\nالفئة الثانية - الموضوع خارج النطاق: كافة جوانب الضريبة التكميلية ما عدا التسجيل حتى صدور الاعلان [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] والموضوعات العامة خارج النطاق.\nالفئة الثالثة - عدم الرد على طلب معلومات اضافية: عدم التقديم خلال 40 يوم عمل يؤدي الى الرفض الحتمي. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\n\n### 5.2 رفض جوازي\nطلبات غير مكتملة (غياب التحليل الفني، غياب المعاملة البديلة يدل على ان المسالة ليست حقيقية، غياب المستندات) [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]، لا مسالة حقيقية [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]، حالات تدقيق وتقييم [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]، حالات اخرى (سيناريو افتراضي، طلب مشورة، تاكيد واقعة لا تثبت الا بتدقيق، تاكيد السعر المحايد، طلب اداري محض، احتمال تهرب ضريبي) [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]. عند الرفض لا ترد الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\n\n## 6. الرسوم\nضريبة واحدة: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4] اكثر من ضريبة: 2250 درهم (فارق 750 درهما). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] الرسوم غير قابلة للاسترداد الا في حالات القسم 7. الدفع عبر امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6] عند تعدد الضرائب لذات المسالة تدفع 2250 درهم وتصدر توضيحات منفصلة؛ اذا اختلفت المسائل يلزم طلبان منفصلان. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\n\n## 7. رد الرسوم\n\n### 7.1 حالات الرد التلقائي\nترد الرسوم تلقائيا اذا قررت الهيئة عدم الاصدار في: 1) سحب الطلب خلال يومي عمل [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]، 2) مقدم الطلب غير مسجل لضريبة الشركات والطلب عن مسالة اخرى غير التسجيل [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]، 3) مقدم الطلب يخضع للتدقيق وقت التقديم [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]، 4) الطلب عن اجراءات واجبة نتيجة قرار الهيئة [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]، 5) الطلب مكرر والهيئة تعمل عليه [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]، 6) الطلب عن موضوع تنسق الهيئة مع وزارة المالية لتعديل التشريعات [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13].\nنافذة السحب مع الاسترداد: يومان فقط؛ السحب بعدها لا يستحق ردا. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\n\n### 7.2 مبلغ الاسترداد\nطلب ضريبة واحدة لم يصدر توضيحه: 1500 درهم. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21] طلب اكثر من ضريبة لم يصدر اي توضيح: 2250 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2] طلب اكثر من ضريبة وصدر توضيح لواحدة فقط: 750 درهما. [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] طلب اكثر من نوعين وصدر توضيحان: لا يرد شيء. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9] اي حالة اخرى: لا ترد الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\n\n## 8. حدود الاعتماد على التوضيح الصادر\n\n### 8.1 الطبيعة والقيود\nالتوضيح ليس قرارا رسميا ولا يخضع لتسوية النزاعات ولا يجوز اعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12] ينطبق حصرا على مقدم الطلب والاسئلة والحقائق ونوع الضريبة المحددة؛ لا يجوز لاي شخص آخر استخدامه. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16] الهيئة ملزمة اداريا باتباعه اذا كانت الظروف متطابقة جوهريا. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\n\n### 8.2 البطلان من الاساس\nيبطل التوضيح كانه لم يصدر في: الحقائق تختلف عن المعاملة المنفذة [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]، وجود احتيال او تحريف [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]، عدم استيفاء شرط نص عليه التوضيح [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23].\n\n### 8.3 وقف العمل بالتوضيح\nيتوقف العمل (دون بطلان من الاساس) عند الغاء او تعديل التشريع الذي بني عليه، او اصدار الهيئة توضيحا عاما لاحقا يتضمن موقفا معدلا. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] لا تلتزم الهيئة باخطار مقدم الطلب وتقع عليه مسؤولية متابعة التغييرات. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3] تنبيه: لا يمكن الاستنتاج من تاريخ حفظ الدليل ان اي اعلان لاحق قد صدر او نفذ.\n\n### 8.4 سحب الهيئة للتوضيح\nيجوز للهيئة السحب في اي وقت؛ الاعتماد على التوضيح مشروع حتى تاريخ سريان السحب فقط. التوضيح اللاحق يحل محل السابق من تاريخه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\n\n## 9. عملية التقديم\nتقبل الطلبات حصرا عبر منصة امارات تاكس. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2] يصدر التوضيح بذات لغة الطلب؛ اختيار اللغة قبل البدء الزامي. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10] المستندات: خطاب توضيحي (الحقائق والاستفسار الفني والتشريعات وراي المقدم والمعاملة البديلة) + ادلة مستندية + اي مشورة ضريبية. عند تعدد الضرائب يقدم ما سبق لكل نوع. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24] صيغ مقبولة: Excel وJPEG وJPG وPDF وPNG. الحد الاقصى لحجم الملف: 5 ميجابايت. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24] مهلة المسودة: 40 يوم عمل وإلا يغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] الطلبات بعد 3:00 مساء تعامل كانها استلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\n\n## 10. مهل الرد والاصدار\naصدار التوضيح: 60 يوم عمل من تاريخ استلام الطلب او المعلومات الاضافية. رد مقدم الطلب على طلب معلومات اضافية: 40 يوم عمل (عدم الرد يؤدي الى الرفض الحتمي). في المسائل المعقدة يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\n\n## 11. الاخطاء الشائعة\n1. كيان عضو يتقدم بنفسه رغم تعيين كيان مبلغ معين محلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n2. استخدام حساب او رقم تسجيل غير المخصص للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\n3. تقديم طلب في جوانب الضريبة التكميلية غير التسجيل قبل صدور الاعلان. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n4. تقديم باسم شخص طبيعي والطلب عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\n5. تقديم من مستشار ضريبي غير مسجل كوكيل. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\n6. عدم استكمال النموذج او غياب الخطاب التوضيحي. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\n7. غياب التحليل الفني والمعاملة البديلة. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\n8. معلومات متضاربة بين النموذج والخطاب والمستندات. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\n9. الاستناد لقوانين ضريبية غير اتحادية. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\n10. التقديم في مسائل سبق توضيحها للمقدم ذاته. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\n\n## 12. هيكل الخطاب التوضيحي\n1. المعلومات الاساسية: وصف كامل للمعاملة. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\n2. الطلب: سؤال واضح مرقم؛ اذا تعارض النموذج مع الخطاب تعتمد الهيئة النموذج. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\n3. التشريعات والارشادات: مواد محددة من تشريع الحد الادنى مع الاشارة لادلة الهيئة. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\n4. التحليل الفني والتقييم: تحليل مفصل واستنتاج صريح. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\n5. المعاملة البديلة: تحليل البديل؛ غيابه يشير الى غياب الشك الحقيقي. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\n\n## 13. المعلومات المجهولة\napplicant_identity = null: الوثيقة تحدد فئات المقدمين لكن لا تفصل آلية اثبات هوية الكيان المبلغ المعين المحلي.\ntax_group_membership = null: لا تحدد كيفية اثبات عضوية مجموعة المؤسسات متعددة الجنسيات.\ndesignated_entity = null: التعريف وارد [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] لكن آلية التعيين تعود الى قرار مجلس الوزراء 142/2024 لا الى هذه الوثيقة؛ لا توجد بيانات كيان.\nfacts_and_documents = null: لا توجد قوائم حصرية للوقائع والمستندات لكل معاملة من معاملات الضريبة التكميلية.\nlater_scope_announcement = null: الاعلان منتظر في الربع الرابع 2026 [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] لكن لا يمكن الاستنتاج ان الاعلان قد صدر؛ لم يقدم اعلان احدث.\n\n## 14. المراجع التشريعية\n- قانون الاجراءات الضريبية: مرسوم بقانون اتحادي رقم 28 لسنة 2022\n- قانون ضريبة الشركات: مرسوم بقانون اتحادي رقم 47 لسنة 2022\n- قرار مجلس الوزراء رقم 142 لسنة 2024 (فرض الضريبة التكميلية)\n- تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار 142/2024\n- قرار مجلس الوزراء رقم 65 لسنة 2020 (رسوم الخدمات)\n- قرار الهيئة رقم 5 لسنة 2021 المحدث بقرار الهيئة رقم 2 لسنة 2026\n- قرار الهيئة رقم 5 لسنة 2024 (رد رسوم التوضيحات)\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\n\n---\nهذا الدليل غير ملزم قانونا ولا يعد مشورة قانونية او ضريبية. مستند الى TPGPC1 يوليو 2026.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_EzERxfMqIMoz7wn9Xnn4XK",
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
          "toolUseId": "tooluse_EzERxfMqIMoz7wn9Xnn4XK",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/guide.md",
                    "sha256": "0f4c75dee913d7824e8e8ae85ca3717596a998aa1638705e6e2c17cdcd9f6e68",
                    "bytes": 16601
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
  "number": 50,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 155302,
    "output_tokens": 26418,
    "total_tokens": 181720,
    "provider_total_tokens": 181720,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 129063,
    "cache_write_input_tokens": 26238
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 175.9252305580012
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "guide.md محفوظ. الآن أحفظ الحزمة الكاملة بالملفين معاً في الإصدار النهائي."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 4,
              "request_id": "both-files-v2-complete",
              "texts": "[\n  {\"content\": \"{\\\"scope\\\":\\\"top_up_tax\\\",\\\"single_tax_fee_aed\\\":1500,\\\"multi_tax_fee_aed\\\":2250,\\\"partial_refund_aed\\\":750,\\\"draft_deadline_workdays\\\":40,\\\"information_reply_workdays\\\":40,\\\"response_workdays\\\":60,\\\"withdrawal_refund_window_workdays\\\":2,\\\"upload_limit_mb\\\":5,\\\"request_language_controls_answer\\\":true,\\\"unknown_inputs\\\":{\\\"applicant_identity\\\":null,\\\"tax_group_membership\\\":null,\\\"designated_entity\\\":null,\\\"facts_and_documents\\\":null,\\\"later_scope_announcement\\\":null}}\\n\", \"name\": \"result.json\"},\n  {\"content\": \"# \\u062f\\u0644\\u064a\\u0644 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a \\u0627\\u0644\\u062e\\u0627\\u0635 - \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629\\n\\u0627\\u0644\\u0645\\u0631\\u062c\\u0639: TPGPC1 \\u064a\\u0648\\u0644\\u064a\\u0648 2026\\n\\n## 1. \\u062a\\u0639\\u0631\\u064a\\u0641 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0627\\u0644\\u062e\\u0627\\u0635\\n\\u0645\\u0633\\u062a\\u0646\\u062f \\u0631\\u0633\\u0645\\u064a \\u0645\\u062e\\u062a\\u0648\\u0645 \\u0648\\u0645\\u0648\\u0642\\u0639 \\u0645\\u0646 \\u0627\\u0644\\u0645\\u062f\\u064a\\u0631 \\u0627\\u0644\\u0639\\u0627\\u0645 \\u0627\\u0648 \\u0645\\u0646 \\u064a\\u0646\\u0648\\u0628 \\u0639\\u0646\\u0647\\u060c \\u064a\\u0635\\u062f\\u0631 \\u0631\\u062f\\u0627 \\u0639\\u0644\\u0649 \\u0637\\u0644\\u0628 \\u0634\\u062e\\u0635 \\u0645\\u062d\\u062f\\u062f \\u0628\\u0634\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a\\u0629 \\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0627\\u062a \\u0645\\u062d\\u062f\\u062f\\u0629. \\u064a\\u0639\\u062a\\u0645\\u062f \\u0631\\u062f \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u062d\\u0635\\u0631\\u0627 \\u0639\\u0644\\u0649 \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u062a\\u064a \\u064a\\u0642\\u062f\\u0645\\u0647\\u0627 \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n## 2. \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629: \\u0645\\u0646 \\u064a\\u062a\\u0642\\u062f\\u0645 \\u0648\\u0628\\u0627\\u064a \\u062d\\u0633\\u0627\\u0628\\n\\n### 2.1 \\u062a\\u0639\\u0631\\u064a\\u0641 \\u0627\\u0644\\u0643\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0645\\u0639\\u064a\\u0646 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a\\n\\u064a\\u0639\\u0646\\u064a: (\\u0627) \\u0643\\u064a\\u0627\\u0646 \\u0639\\u0636\\u0648 \\u064a\\u0642\\u062f\\u0645 \\u0627\\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0648\\u064a\\u0633\\u062f\\u062f\\u0647\\u0627 \\u0646\\u064a\\u0627\\u0628\\u0629 \\u0639\\u0646 \\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0631\\u0626\\u064a\\u0633\\u064a\\u0629 \\u0645\\u062d\\u0644\\u064a\\u0629 \\u0627\\u0648 \\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0641\\u0631\\u0639\\u064a\\u0629 \\u0645\\u062d\\u0644\\u064a\\u0629 \\u0645\\u0645\\u0644\\u0648\\u0643\\u0629 \\u0628\\u0646\\u0633\\u0628\\u0629 \\u0627\\u0642\\u0644\\u064a\\u0629 \\u0627\\u0648 \\u0643\\u064a\\u0627\\u0646 \\u0647\\u062c\\u064a\\u0646 \\u0639\\u0643\\u0633\\u064a. (\\u0628) \\u0645\\u0634\\u0631\\u0648\\u0639 \\u0645\\u0634\\u062a\\u0631\\u0643 \\u0627\\u0648 \\u0645\\u0634\\u0631\\u0648\\u0639 \\u0645\\u0634\\u062a\\u0631\\u0643 \\u062a\\u0627\\u0628\\u0639 \\u064a\\u0633\\u062f\\u062f \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0646\\u064a\\u0627\\u0628\\u0629 \\u0639\\u0646 \\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0645\\u0634\\u0627\\u0631\\u064a\\u0639 \\u0645\\u0634\\u062a\\u0631\\u0643\\u0629 \\u0645\\u062d\\u0644\\u064a\\u0629. [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 \\u0645\\u0646 \\u064a\\u062a\\u0642\\u062f\\u0645 \\u0639\\u0646\\u062f \\u062a\\u0639\\u064a\\u064a\\u0646 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0628\\u0644\\u063a \\u0645\\u0639\\u064a\\u0646 \\u0645\\u062d\\u0644\\u064a\\n\\u0627\\u0630\\u0627 \\u062a\\u0645 \\u062a\\u0639\\u064a\\u064a\\u0646 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0628\\u0644\\u063a \\u0645\\u0639\\u064a\\u0646 \\u0645\\u062d\\u0644\\u064a\\u060c \\u064a\\u0643\\u0648\\u0646 \\u0647\\u0648 \\u0641\\u0642\\u0637 \\u0627\\u0644\\u0630\\u064a \\u064a\\u062c\\u0648\\u0632 \\u0644\\u0647 \\u062a\\u0642\\u062f\\u064a\\u0645 \\u0637\\u0644\\u0628 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0646\\u064a\\u0627\\u0628\\u0629 \\u0639\\u0646 \\u0627\\u064a \\u0643\\u064a\\u0627\\u0646 \\u0627\\u0648 \\u0645\\u0646\\u0634\\u0627\\u0629 \\u062f\\u0627\\u0626\\u0645\\u0629 \\u0641\\u064a \\u0627\\u0644\\u0645\\u062c\\u0645\\u0648\\u0639\\u0629. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] \\u0644\\u0627 \\u064a\\u062c\\u0648\\u0632 \\u0644\\u0627\\u064a \\u0643\\u064a\\u0627\\u0646 \\u0639\\u0636\\u0648 \\u0622\\u062e\\u0631 \\u0627\\u0644\\u062a\\u0642\\u062f\\u0645 \\u0628\\u0646\\u0641\\u0633\\u0647. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 \\u0627\\u0644\\u062d\\u0633\\u0627\\u0628 \\u0648\\u0631\\u0642\\u0645 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644\\n\\u064a\\u062c\\u0628 \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0645\\u0646 \\u062e\\u0644\\u0627\\u0644 \\u062d\\u0633\\u0627\\u0628 \\u0627\\u0645\\u0627\\u0631\\u0627\\u062a \\u062a\\u0627\\u0643\\u0633 \\u0648\\u0631\\u0642\\u0645 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a \\u0627\\u0644\\u062e\\u0627\\u0635 \\u0628\\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0644\\u0644\\u0631\\u0643\\u064a\\u0632\\u0629 \\u0627\\u0644\\u062b\\u0627\\u0646\\u064a\\u0629 \\u0639\\u0644\\u0649 \\u0645\\u0633\\u062a\\u0648\\u0649 \\u0627\\u0644\\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0627\\u0644\\u0635\\u0627\\u062f\\u0631 \\u0644\\u0644\\u0643\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0645\\u0639\\u064a\\u0646 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18] \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0645\\u0646 \\u062d\\u0633\\u0627\\u0628 \\u063a\\u064a\\u0631 \\u0635\\u062d\\u064a\\u062d \\u064a\\u0624\\u062f\\u064a \\u0627\\u0644\\u0649 \\u0627\\u0644\\u0631\\u0641\\u0636 \\u0627\\u0644\\u062d\\u062a\\u0645\\u064a. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 \\u0627\\u0634\\u062a\\u0631\\u0627\\u0637 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644\\n\\u064a\\u062c\\u0648\\u0632 \\u0641\\u0642\\u0637 \\u0644\\u0644\\u0645\\u0633\\u062c\\u0644\\u064a\\u0646 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0627\\u0644\\u062a\\u0642\\u062f\\u0645\\u060c \\u0645\\u0627 \\u0644\\u0645 \\u064a\\u0643\\u0646 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u0627\\u0648 \\u0627\\u0644\\u0645\\u0642\\u062f\\u0645 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0633\\u062a\\u062b\\u0646\\u0649 (\\u06455-1) \\u0627\\u0648 \\u0643\\u064a\\u0627\\u0646 \\u0627\\u0633\\u062a\\u062b\\u0645\\u0627\\u0631\\u064a \\u0645\\u0648\\u062c\\u0648\\u062f \\u0641\\u064a \\u0627\\u0644\\u062f\\u0648\\u0644\\u0629 (\\u06453-2) \\u0645\\u0646 \\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n## 3. \\u062d\\u062f\\u0648\\u062f \\u0627\\u0644\\u0645\\u0633\\u0627\\u0626\\u0644 \\u0627\\u0644\\u0645\\u0642\\u0628\\u0648\\u0644\\u0629 \\u0641\\u064a \\u0627\\u0644\\u0627\\u0635\\u062f\\u0627\\u0631 \\u0627\\u0644\\u062d\\u0627\\u0644\\u064a\\n\\n### 3.1 \\u0645\\u0627 \\u064a\\u0642\\u0628\\u0644 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0647 \\u0627\\u0644\\u0627\\u0646\\n\\u0627\\u0644\\u0645\\u0633\\u0627\\u0644\\u0629 \\u0627\\u0644\\u0648\\u062d\\u064a\\u062f\\u0629 \\u0627\\u0644\\u0645\\u0642\\u0628\\u0648\\u0644\\u0629 \\u0641\\u064a \\u0627\\u0644\\u0627\\u0635\\u062f\\u0627\\u0631 \\u0627\\u0644\\u062d\\u0627\\u0644\\u064a (\\u064a\\u0648\\u0644\\u064a\\u0648 2026) \\u0647\\u064a \\u0627\\u0633\\u062a\\u0641\\u0633\\u0627\\u0631\\u0627\\u062a \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u0641\\u0642\\u0637. \\u0643\\u0627\\u0641\\u0629 \\u0627\\u0644\\u062c\\u0648\\u0627\\u0646\\u0628 \\u0627\\u0644\\u0627\\u062e\\u0631\\u0649 \\u0644\\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a\\u0629 \\u0627\\u0644\\u0645\\u0624\\u0647\\u0644\\u0629 \\u062e\\u0627\\u0631\\u062c \\u0627\\u0644\\u0646\\u0637\\u0627\\u0642 \\u062d\\u0627\\u0644\\u064a\\u0627. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 \\u0645\\u0648\\u0639\\u062f \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 \\u0627\\u0644\\u0644\\u0627\\u062d\\u0642\\n\\u0633\\u062a\\u0639\\u0644\\u0646 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0639\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e \\u0642\\u0628\\u0648\\u0644 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0627\\u062a \\u0643\\u0627\\u0641\\u0629 \\u062c\\u0648\\u0627\\u0646\\u0628 \\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649 \\u0641\\u064a \\u0627\\u0644\\u0631\\u0628\\u0639 \\u0627\\u0644\\u0631\\u0627\\u0628\\u0639 \\u0645\\u0646 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] \\u062a\\u0646\\u0628\\u064a\\u0647: \\u0644\\u0627 \\u064a\\u0645\\u0643\\u0646 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0646\\u062a\\u0627\\u062c \\u0645\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e \\u062d\\u0641\\u0638 \\u0627\\u0644\\u062f\\u0644\\u064a\\u0644 \\u0627\\u0646 \\u0630\\u0644\\u0643 \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 \\u0642\\u062f \\u0635\\u062f\\u0631. \\u0644\\u0627 \\u062a\\u0648\\u062c\\u062f \\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u0627\\u0639\\u0644\\u0627\\u0646 \\u0627\\u062d\\u062f\\u062b.\\n\\n### 3.3 \\u0645\\u0648\\u0636\\u0648\\u0639\\u0627\\u062a \\u062e\\u0627\\u0631\\u062c \\u0627\\u0644\\u0646\\u0637\\u0627\\u0642 \\u0628\\u0648\\u062c\\u0647 \\u0639\\u0627\\u0645\\n\\u0627\\u0644\\u0627\\u0633\\u062a\\u062b\\u0646\\u0627\\u0621\\u0627\\u062a \\u0627\\u0644\\u0627\\u062f\\u0627\\u0631\\u064a\\u0629\\u060c \\u062a\\u0642\\u0633\\u064a\\u0637 \\u0627\\u0644\\u063a\\u0631\\u0627\\u0645\\u0627\\u062a \\u0648\\u0627\\u0644\\u0627\\u0639\\u0641\\u0627\\u0621 \\u0645\\u0646\\u0647\\u0627\\u060c \\u0627\\u062a\\u0641\\u0627\\u0642\\u064a\\u0627\\u062a \\u0627\\u0644\\u062a\\u0633\\u0639\\u064a\\u0631 \\u0627\\u0644\\u0645\\u0633\\u0628\\u0642 (\\u0644\\u0644\\u0627\\u0646\\u0648\\u0627\\u0639 \\u063a\\u064a\\u0631 \\u0627\\u0644\\u0645\\u062a\\u0627\\u062d\\u0629)\\u060c \\u062a\\u062c\\u0632\\u0626\\u0629 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0645\\u062f\\u062e\\u0644\\u0627\\u062a \\u0628\\u0622\\u0644\\u064a\\u0629 \\u062e\\u0627\\u0635\\u0629\\u060c \\u0634\\u0647\\u0627\\u062f\\u0627\\u062a \\u0627\\u0644\\u0646\\u0634\\u0627\\u0637 \\u0627\\u0644\\u062a\\u062c\\u0627\\u0631\\u064a\\u060c \\u0645\\u0633\\u0627\\u0626\\u0644 \\u062a\\u0642\\u0646\\u064a\\u0629 \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a\\u060c \\u0627\\u0639\\u0627\\u062f\\u0629 \\u0627\\u0644\\u0646\\u0638\\u0631 \\u0648\\u0645\\u0631\\u0627\\u062c\\u0639\\u0629 \\u0627\\u0644\\u062a\\u0642\\u064a\\u064a\\u0645\\u060c \\u0627\\u0635\\u062f\\u0627\\u0631 \\u0634\\u0647\\u0627\\u062f\\u0629 \\u0627\\u0644\\u0645\\u0648\\u0637\\u0646 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a (\\u0627\\u0644\\u0627 \\u0644\\u0644\\u0627\\u0647\\u0644\\u064a\\u0629). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n## 4. \\u0627\\u0644\\u0645\\u0633\\u0627\\u0626\\u0644 \\u0627\\u0644\\u0645\\u0624\\u0647\\u0644\\u0629\\n\\u064a\\u062c\\u0648\\u0632 \\u0627\\u0644\\u062a\\u0642\\u062f\\u0645 \\u0641\\u0642\\u0637 \\u0639\\u0646\\u062f \\u062a\\u0648\\u0627\\u0641\\u0631 \\u0645\\u0633\\u0627\\u0644\\u0629 \\u0636\\u0631\\u064a\\u0628\\u064a\\u0629 \\u0645\\u062d\\u062f\\u062f\\u0629 \\u064a\\u062d\\u064a\\u0637 \\u0628\\u0647\\u0627 \\u0627\\u0644\\u0634\\u0643 \\u0645\\u0639: \\u062a\\u0639\\u0644\\u0642 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0628\\u0636\\u0631\\u0627\\u0626\\u0628 \\u0627\\u062a\\u062d\\u0627\\u062f\\u064a\\u0629 \\u0644\\u0627 \\u0627\\u0644\\u0627\\u0639\\u0641\\u0627\\u0621 \\u0645\\u0646\\u0647\\u0627\\u060c \\u0627\\u0644\\u0627\\u0634\\u0627\\u0631\\u0629 \\u0627\\u0644\\u0648\\u0627\\u0636\\u062d\\u0629 \\u0644\\u0646\\u0648\\u0639 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629\\u060c \\u062a\\u0639\\u0644\\u0642\\u0647 \\u0628\\u062d\\u0642\\u0627\\u0626\\u0642 \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0644\\u0627 \\u0628\\u0637\\u0631\\u0641 \\u062b\\u0627\\u0644\\u062b\\u060c \\u062a\\u0636\\u0645\\u064a\\u0646\\u0647 \\u062c\\u0645\\u064a\\u0639 \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u0644\\u0627\\u0632\\u0645\\u0629. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n## 5. \\u0627\\u0633\\u0628\\u0627\\u0628 \\u0627\\u0644\\u0631\\u0641\\u0636\\n\\n### 5.1 \\u0631\\u0641\\u0636 \\u062d\\u062a\\u0645\\u064a\\n\\u0627\\u0644\\u0641\\u0626\\u0629 \\u0627\\u0644\\u0627\\u0648\\u0644\\u0649 - \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u063a\\u064a\\u0631 \\u0645\\u0624\\u0647\\u0644: \\u0628\\u0644\\u0627 \\u0627\\u062b\\u0628\\u0627\\u062a \\u062a\\u0641\\u0648\\u064a\\u0636 [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]\\u060c \\u0648\\u0643\\u064a\\u0644 \\u0644\\u0627 \\u064a\\u0630\\u0643\\u0631 \\u062a\\u0641\\u0627\\u0635\\u064a\\u0644 \\u062f\\u0627\\u0641\\u0639 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]\\u060c \\u0648\\u0643\\u064a\\u0644 \\u063a\\u064a\\u0631 \\u0645\\u0633\\u062c\\u0644 \\u0644\\u0646\\u0648\\u0639 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 (\\u0627\\u0644\\u0648\\u0643\\u064a\\u0644 \\u0627\\u0644\\u0645\\u0633\\u062c\\u0644 \\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0634\\u0631\\u0643\\u0627\\u062a \\u064a\\u062c\\u0648\\u0632 \\u0644\\u0647 \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629) [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\u060c \\u0643\\u064a\\u0627\\u0646 \\u0639\\u0636\\u0648 \\u064a\\u062a\\u0642\\u062f\\u0645 \\u0628\\u0646\\u0641\\u0633\\u0647 \\u0631\\u063a\\u0645 \\u062a\\u0639\\u064a\\u064a\\u0646 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0628\\u0644\\u063a \\u0645\\u0639\\u064a\\u0646 \\u0645\\u062d\\u0644\\u064a [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\u060c \\u063a\\u064a\\u0631 \\u0645\\u0633\\u062c\\u0644 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u062f\\u0648\\u0646 \\u0627\\u0633\\u062a\\u062b\\u0646\\u0627\\u0621 [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\u060c \\u0634\\u062e\\u0635 \\u0637\\u0628\\u064a\\u0639\\u064a \\u0648\\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0634\\u062e\\u0635 \\u0627\\u0639\\u062a\\u0628\\u0627\\u0631\\u064a [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\u060c \\u0645\\u0633\\u062a\\u0634\\u0627\\u0631 \\u0636\\u0631\\u064a\\u0628\\u064a \\u0644\\u064a\\u0633 \\u0648\\u0643\\u064a\\u0644\\u0627 \\u0645\\u0633\\u062c\\u0644\\u0627 [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12].\\n\\n\\u0627\\u0644\\u0641\\u0626\\u0629 \\u0627\\u0644\\u062b\\u0627\\u0646\\u064a\\u0629 - \\u0627\\u0644\\u0645\\u0648\\u0636\\u0648\\u0639 \\u062e\\u0627\\u0631\\u062c \\u0627\\u0644\\u0646\\u0637\\u0627\\u0642: \\u0643\\u0627\\u0641\\u0629 \\u062c\\u0648\\u0627\\u0646\\u0628 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0645\\u0627 \\u0639\\u062f\\u0627 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u062d\\u062a\\u0649 \\u0635\\u062f\\u0648\\u0631 \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] \\u0648\\u0627\\u0644\\u0645\\u0648\\u0636\\u0648\\u0639\\u0627\\u062a \\u0627\\u0644\\u0639\\u0627\\u0645\\u0629 \\u062e\\u0627\\u0631\\u062c \\u0627\\u0644\\u0646\\u0637\\u0627\\u0642 [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29].\\n\\n\\u0627\\u0644\\u0641\\u0626\\u0629 \\u0627\\u0644\\u062b\\u0627\\u0644\\u062b\\u0629 - \\u0639\\u062f\\u0645 \\u0627\\u0644\\u0631\\u062f \\u0639\\u0644\\u0649 \\u0637\\u0644\\u0628 \\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0636\\u0627\\u0641\\u064a\\u0629: \\u0639\\u062f\\u0645 \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u062e\\u0644\\u0627\\u0644 40 \\u064a\\u0648\\u0645 \\u0639\\u0645\\u0644 \\u064a\\u0624\\u062f\\u064a \\u0627\\u0644\\u0649 \\u0627\\u0644\\u0631\\u0641\\u0636 \\u0627\\u0644\\u062d\\u062a\\u0645\\u064a. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 \\u0631\\u0641\\u0636 \\u062c\\u0648\\u0627\\u0632\\u064a\\n\\u0637\\u0644\\u0628\\u0627\\u062a \\u063a\\u064a\\u0631 \\u0645\\u0643\\u062a\\u0645\\u0644\\u0629 (\\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u062a\\u062d\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0641\\u0646\\u064a\\u060c \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644\\u0629 \\u064a\\u062f\\u0644 \\u0639\\u0644\\u0649 \\u0627\\u0646 \\u0627\\u0644\\u0645\\u0633\\u0627\\u0644\\u0629 \\u0644\\u064a\\u0633\\u062a \\u062d\\u0642\\u064a\\u0642\\u064a\\u0629\\u060c \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f\\u0627\\u062a) [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\u060c \\u0644\\u0627 \\u0645\\u0633\\u0627\\u0644\\u0629 \\u062d\\u0642\\u064a\\u0642\\u064a\\u0629 [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\u060c \\u062d\\u0627\\u0644\\u0627\\u062a \\u062a\\u062f\\u0642\\u064a\\u0642 \\u0648\\u062a\\u0642\\u064a\\u064a\\u0645 [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\u060c \\u062d\\u0627\\u0644\\u0627\\u062a \\u0627\\u062e\\u0631\\u0649 (\\u0633\\u064a\\u0646\\u0627\\u0631\\u064a\\u0648 \\u0627\\u0641\\u062a\\u0631\\u0627\\u0636\\u064a\\u060c \\u0637\\u0644\\u0628 \\u0645\\u0634\\u0648\\u0631\\u0629\\u060c \\u062a\\u0627\\u0643\\u064a\\u062f \\u0648\\u0627\\u0642\\u0639\\u0629 \\u0644\\u0627 \\u062a\\u062b\\u0628\\u062a \\u0627\\u0644\\u0627 \\u0628\\u062a\\u062f\\u0642\\u064a\\u0642\\u060c \\u062a\\u0627\\u0643\\u064a\\u062f \\u0627\\u0644\\u0633\\u0639\\u0631 \\u0627\\u0644\\u0645\\u062d\\u0627\\u064a\\u062f\\u060c \\u0637\\u0644\\u0628 \\u0627\\u062f\\u0627\\u0631\\u064a \\u0645\\u062d\\u0636\\u060c \\u0627\\u062d\\u062a\\u0645\\u0627\\u0644 \\u062a\\u0647\\u0631\\u0628 \\u0636\\u0631\\u064a\\u0628\\u064a) [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7].\\n\\u0639\\u0646\\u062f \\u0627\\u0644\\u0631\\u0641\\u0636 \\u0644\\u0627 \\u062a\\u0631\\u062f \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645 \\u0627\\u0644\\u0627 \\u0628\\u0627\\u0633\\u062a\\u062b\\u0646\\u0627\\u0621\\u0627\\u062a \\u0627\\u0644\\u0642\\u0633\\u0645 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n## 6. \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645\\n\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0648\\u0627\\u062d\\u062f\\u0629: 1500 \\u062f\\u0631\\u0647\\u0645. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4] \\u0627\\u0643\\u062b\\u0631 \\u0645\\u0646 \\u0636\\u0631\\u064a\\u0628\\u0629: 2250 \\u062f\\u0631\\u0647\\u0645 (\\u0641\\u0627\\u0631\\u0642 750 \\u062f\\u0631\\u0647\\u0645\\u0627). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645 \\u063a\\u064a\\u0631 \\u0642\\u0627\\u0628\\u0644\\u0629 \\u0644\\u0644\\u0627\\u0633\\u062a\\u0631\\u062f\\u0627\\u062f \\u0627\\u0644\\u0627 \\u0641\\u064a \\u062d\\u0627\\u0644\\u0627\\u062a \\u0627\\u0644\\u0642\\u0633\\u0645 7. \\u0627\\u0644\\u062f\\u0641\\u0639 \\u0639\\u0628\\u0631 \\u0645\\u0646\\u0635\\u0629 \\u0627\\u0645\\u0627\\u0631\\u0627\\u062a \\u062a\\u0627\\u0643\\u0633. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6] \\u0639\\u0646\\u062f \\u062a\\u0639\\u062f\\u062f \\u0627\\u0644\\u0636\\u0631\\u0627\\u0626\\u0628 \\u0644\\u0630\\u0627\\u062a \\u0627\\u0644\\u0645\\u0633\\u0627\\u0644\\u0629 \\u062a\\u062f\\u0641\\u0639 2250 \\u062f\\u0631\\u0647\\u0645 \\u0648\\u062a\\u0635\\u062f\\u0631 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0627\\u062a \\u0645\\u0646\\u0641\\u0635\\u0644\\u0629\\u061b \\u0627\\u0630\\u0627 \\u0627\\u062e\\u062a\\u0644\\u0641\\u062a \\u0627\\u0644\\u0645\\u0633\\u0627\\u0626\\u0644 \\u064a\\u0644\\u0632\\u0645 \\u0637\\u0644\\u0628\\u0627\\u0646 \\u0645\\u0646\\u0641\\u0635\\u0644\\u0627\\u0646. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n## 7. \\u0631\\u062f \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645\\n\\n### 7.1 \\u062d\\u0627\\u0644\\u0627\\u062a \\u0627\\u0644\\u0631\\u062f \\u0627\\u0644\\u062a\\u0644\\u0642\\u0627\\u0626\\u064a\\n\\u062a\\u0631\\u062f \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645 \\u062a\\u0644\\u0642\\u0627\\u0626\\u064a\\u0627 \\u0627\\u0630\\u0627 \\u0642\\u0631\\u0631\\u062a \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0639\\u062f\\u0645 \\u0627\\u0644\\u0627\\u0635\\u062f\\u0627\\u0631 \\u0641\\u064a: 1) \\u0633\\u062d\\u0628 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u062e\\u0644\\u0627\\u0644 \\u064a\\u0648\\u0645\\u064a \\u0639\\u0645\\u0644 [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]\\u060c 2) \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u063a\\u064a\\u0631 \\u0645\\u0633\\u062c\\u0644 \\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0634\\u0631\\u0643\\u0627\\u062a \\u0648\\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0645\\u0633\\u0627\\u0644\\u0629 \\u0627\\u062e\\u0631\\u0649 \\u063a\\u064a\\u0631 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]\\u060c 3) \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u064a\\u062e\\u0636\\u0639 \\u0644\\u0644\\u062a\\u062f\\u0642\\u064a\\u0642 \\u0648\\u0642\\u062a \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]\\u060c 4) \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0627\\u062c\\u0631\\u0627\\u0621\\u0627\\u062a \\u0648\\u0627\\u062c\\u0628\\u0629 \\u0646\\u062a\\u064a\\u062c\\u0629 \\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]\\u060c 5) \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0645\\u0643\\u0631\\u0631 \\u0648\\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u062a\\u0639\\u0645\\u0644 \\u0639\\u0644\\u064a\\u0647 [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]\\u060c 6) \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0645\\u0648\\u0636\\u0648\\u0639 \\u062a\\u0646\\u0633\\u0642 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0645\\u0639 \\u0648\\u0632\\u0627\\u0631\\u0629 \\u0627\\u0644\\u0645\\u0627\\u0644\\u064a\\u0629 \\u0644\\u062a\\u0639\\u062f\\u064a\\u0644 \\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639\\u0627\\u062a [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13].\\n\\n\\u0646\\u0627\\u0641\\u0630\\u0629 \\u0627\\u0644\\u0633\\u062d\\u0628 \\u0645\\u0639 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0631\\u062f\\u0627\\u062f: \\u064a\\u0648\\u0645\\u0627\\u0646 \\u0641\\u0642\\u0637\\u061b \\u0627\\u0644\\u0633\\u062d\\u0628 \\u0628\\u0639\\u062f\\u0647\\u0627 \\u0644\\u0627 \\u064a\\u0633\\u062a\\u062d\\u0642 \\u0631\\u062f\\u0627. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 \\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0627\\u0633\\u062a\\u0631\\u062f\\u0627\\u062f\\n\\u0637\\u0644\\u0628 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0648\\u0627\\u062d\\u062f\\u0629 \\u0644\\u0645 \\u064a\\u0635\\u062f\\u0631 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0647: 1500 \\u062f\\u0631\\u0647\\u0645. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21] \\u0637\\u0644\\u0628 \\u0627\\u0643\\u062b\\u0631 \\u0645\\u0646 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0644\\u0645 \\u064a\\u0635\\u062f\\u0631 \\u0627\\u064a \\u062a\\u0648\\u0636\\u064a\\u062d: 2250 \\u062f\\u0631\\u0647\\u0645\\u0627. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2] \\u0637\\u0644\\u0628 \\u0627\\u0643\\u062b\\u0631 \\u0645\\u0646 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0648\\u0635\\u062f\\u0631 \\u062a\\u0648\\u0636\\u064a\\u062d \\u0644\\u0648\\u0627\\u062d\\u062f\\u0629 \\u0641\\u0642\\u0637: 750 \\u062f\\u0631\\u0647\\u0645\\u0627 (\\u0627\\u0644\\u0641\\u0627\\u0631\\u0642). [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] \\u0637\\u0644\\u0628 \\u0627\\u0643\\u062b\\u0631 \\u0645\\u0646 \\u0646\\u0648\\u0639\\u064a\\u0646 \\u0648\\u0635\\u062f\\u0631 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0627\\u0646: \\u0644\\u0627 \\u064a\\u0631\\u062f \\u0634\\u064a\\u0621. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9] \\u0627\\u064a \\u062d\\u0627\\u0644\\u0629 \\u0627\\u062e\\u0631\\u0649: \\u0644\\u0627 \\u062a\\u0631\\u062f \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n## 8. \\u062d\\u062f\\u0648\\u062f \\u0627\\u0644\\u0627\\u0639\\u062a\\u0645\\u0627\\u062f \\u0639\\u0644\\u0649 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0627\\u0644\\u0635\\u0627\\u062f\\u0631\\n\\n### 8.1 \\u0627\\u0644\\u0637\\u0628\\u064a\\u0639\\u0629 \\u0648\\u0627\\u0644\\u0642\\u064a\\u0648\\u062f\\n\\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0644\\u064a\\u0633 \\u0642\\u0631\\u0627\\u0631\\u0627 \\u0631\\u0633\\u0645\\u064a\\u0627 \\u0648\\u0644\\u0627 \\u064a\\u062e\\u0636\\u0639 \\u0644\\u062a\\u0633\\u0648\\u064a\\u0629 \\u0627\\u0644\\u0646\\u0632\\u0627\\u0639\\u0627\\u062a \\u0648\\u0644\\u0627 \\u064a\\u062c\\u0648\\u0632 \\u0627\\u0639\\u0627\\u062f\\u0629 \\u0627\\u0644\\u0646\\u0638\\u0631 \\u0641\\u064a\\u0647. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12] \\u064a\\u0646\\u0637\\u0628\\u0642 \\u062d\\u0635\\u0631\\u0627 \\u0639\\u0644\\u0649 \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0648\\u0627\\u0644\\u0627\\u0633\\u0626\\u0644\\u0629 \\u0648\\u0627\\u0644\\u062d\\u0642\\u0627\\u0626\\u0642 \\u0648\\u0646\\u0648\\u0639 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0645\\u062d\\u062f\\u062f\\u0629\\u061b \\u0644\\u0627 \\u064a\\u062c\\u0648\\u0632 \\u0644\\u0627\\u064a \\u0634\\u062e\\u0635 \\u0622\\u062e\\u0631 \\u0627\\u0633\\u062a\\u062e\\u062f\\u0627\\u0645\\u0647. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16] \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0645\\u0644\\u0632\\u0645\\u0629 \\u0627\\u062f\\u0627\\u0631\\u064a\\u0627 \\u0628\\u0627\\u062a\\u0628\\u0627\\u0639\\u0647 \\u0627\\u0630\\u0627 \\u0643\\u0627\\u0646\\u062a \\u0627\\u0644\\u0638\\u0631\\u0648\\u0641 \\u0645\\u062a\\u0637\\u0627\\u0628\\u0642\\u0629 \\u062c\\u0648\\u0647\\u0631\\u064a\\u0627. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 \\u0627\\u0644\\u0628\\u0637\\u0644\\u0627\\u0646 \\u0645\\u0646 \\u0627\\u0644\\u0627\\u0633\\u0627\\u0633\\n\\u064a\\u0628\\u0637\\u0644 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0643\\u0627\\u0646\\u0647 \\u0644\\u0645 \\u064a\\u0635\\u062f\\u0631 \\u0641\\u064a: \\u0627\\u0644\\u062d\\u0642\\u0627\\u0626\\u0642 \\u062a\\u062e\\u062a\\u0644\\u0641 \\u0639\\u0646 \\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0645\\u0646\\u0641\\u0630\\u0629 [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]\\u060c \\u0648\\u062c\\u0648\\u062f \\u0627\\u062d\\u062a\\u064a\\u0627\\u0644 \\u0627\\u0648 \\u062a\\u062d\\u0631\\u064a\\u0641 [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]\\u060c \\u0639\\u062f\\u0645 \\u0627\\u0633\\u062a\\u064a\\u0641\\u0627\\u0621 \\u0634\\u0631\\u0637 \\u0646\\u0635 \\u0639\\u0644\\u064a\\u0647 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23].\\n\\n### 8.3 \\u0648\\u0642\\u0641 \\u0627\\u0644\\u0639\\u0645\\u0644 \\u0628\\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\n\\u064a\\u062a\\u0648\\u0642\\u0641 \\u0627\\u0644\\u0639\\u0645\\u0644 (\\u062f\\u0648\\u0646 \\u0628\\u0637\\u0644\\u0627\\u0646 \\u0645\\u0646 \\u0627\\u0644\\u0627\\u0633\\u0627\\u0633) \\u0639\\u0646\\u062f \\u0627\\u0644\\u063a\\u0627\\u0621 \\u0627\\u0648 \\u062a\\u0639\\u062f\\u064a\\u0644 \\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u0630\\u064a \\u0628\\u0646\\u064a \\u0639\\u0644\\u064a\\u0647\\u060c \\u0627\\u0648 \\u0627\\u0635\\u062f\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0627 \\u0639\\u0627\\u0645\\u0627 \\u0644\\u0627\\u062d\\u0642\\u0627 \\u064a\\u062a\\u0636\\u0645\\u0646 \\u0645\\u0648\\u0642\\u0641\\u0627 \\u0645\\u0639\\u062f\\u0644\\u0627. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] \\u0644\\u0627 \\u062a\\u0644\\u062a\\u0632\\u0645 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0628\\u0627\\u062e\\u0637\\u0627\\u0631 \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0648\\u062a\\u0642\\u0639 \\u0639\\u0644\\u064a\\u0647 \\u0645\\u0633\\u0624\\u0648\\u0644\\u064a\\u0629 \\u0645\\u062a\\u0627\\u0628\\u0639\\u0629 \\u0627\\u0644\\u062a\\u063a\\u064a\\u064a\\u0631\\u0627\\u062a. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\u062a\\u0646\\u0628\\u064a\\u0647: \\u0644\\u0627 \\u064a\\u0645\\u0643\\u0646 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0646\\u062a\\u0627\\u062c \\u0645\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e \\u062d\\u0641\\u0638 \\u0627\\u0644\\u062f\\u0644\\u064a\\u0644 \\u0627\\u0646 \\u0627\\u064a \\u0627\\u0639\\u0644\\u0627\\u0646 \\u0644\\u0627\\u062d\\u0642 \\u0642\\u062f \\u0635\\u062f\\u0631 \\u0627\\u0648 \\u0646\\u0641\\u0630.\\n\\n### 8.4 \\u0633\\u062d\\u0628 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0644\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\n\\u064a\\u062c\\u0648\\u0632 \\u0644\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0627\\u0644\\u0633\\u062d\\u0628 \\u0641\\u064a \\u0627\\u064a \\u0648\\u0642\\u062a\\u061b \\u0627\\u0644\\u0627\\u0639\\u062a\\u0645\\u0627\\u062f \\u0639\\u0644\\u0649 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0645\\u0634\\u0631\\u0648\\u0639 \\u062d\\u062a\\u0649 \\u062a\\u0627\\u0631\\u064a\\u062e \\u0633\\u0631\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0633\\u062d\\u0628 \\u0641\\u0642\\u0637. \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0627\\u0644\\u0644\\u0627\\u062d\\u0642 \\u064a\\u062d\\u0644 \\u0645\\u062d\\u0644 \\u0627\\u0644\\u0633\\u0627\\u0628\\u0642 \\u0645\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e\\u0647. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n## 9. \\u0639\\u0645\\u0644\\u064a\\u0629 \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645\\n\\n\\u062a\\u0642\\u0628\\u0644 \\u0627\\u0644\\u0637\\u0644\\u0628\\u0627\\u062a \\u062d\\u0635\\u0631\\u0627 \\u0639\\u0628\\u0631 \\u0645\\u0646\\u0635\\u0629 \\u0627\\u0645\\u0627\\u0631\\u0627\\u062a \\u062a\\u0627\\u0643\\u0633. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2] \\u064a\\u0635\\u062f\\u0631 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0628\\u0630\\u0627\\u062a \\u0644\\u063a\\u0629 \\u0627\\u0644\\u0637\\u0644\\u0628\\u061b \\u0627\\u062e\\u062a\\u064a\\u0627\\u0631 \\u0627\\u0644\\u0644\\u063a\\u0629 \\u0642\\u0628\\u0644 \\u0627\\u0644\\u0628\\u062f\\u0621 \\u0627\\u0644\\u0632\\u0627\\u0645\\u064a. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n\\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f\\u0627\\u062a: \\u062e\\u0637\\u0627\\u0628 \\u062a\\u0648\\u0636\\u064a\\u062d\\u064a (\\u0627\\u0644\\u062d\\u0642\\u0627\\u0626\\u0642 \\u0648\\u0627\\u0644\\u0627\\u0633\\u062a\\u0641\\u0633\\u0627\\u0631 \\u0627\\u0644\\u0641\\u0646\\u064a \\u0648\\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639\\u0627\\u062a \\u0648\\u0631\\u0627\\u064a \\u0627\\u0644\\u0645\\u0642\\u062f\\u0645 \\u0648\\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644\\u0629) + \\u0627\\u062f\\u0644\\u0629 \\u0645\\u0633\\u062a\\u0646\\u062f\\u064a\\u0629 + \\u0627\\u064a \\u0645\\u0634\\u0648\\u0631\\u0629 \\u0636\\u0631\\u064a\\u0628\\u064a\\u0629. \\u0639\\u0646\\u062f \\u062a\\u0639\\u062f\\u062f \\u0627\\u0644\\u0636\\u0631\\u0627\\u0626\\u0628 \\u064a\\u0642\\u062f\\u0645 \\u0645\\u0627 \\u0633\\u0628\\u0642 \\u0644\\u0643\\u0644 \\u0646\\u0648\\u0639. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n\\u0635\\u064a\\u063a \\u0645\\u0642\\u0628\\u0648\\u0644\\u0629: Excel \\u0648JPEG \\u0648JPG \\u0648PDF \\u0648PNG. \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u0642\\u0635\\u0649 \\u0644\\u062d\\u062c\\u0645 \\u0627\\u0644\\u0645\\u0644\\u0641: 5 \\u0645\\u064a\\u062c\\u0627\\u0628\\u0627\\u064a\\u062a. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n\\u0645\\u0647\\u0644\\u0629 \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629: 40 \\u064a\\u0648\\u0645 \\u0639\\u0645\\u0644 \\u0648\\u0625\\u0644\\u0627 \\u064a\\u063a\\u0644\\u0642 \\u0627\\u0644\\u0637\\u0644\\u0628. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\u0627\\u0644\\u0637\\u0644\\u0628\\u0627\\u062a \\u0628\\u0639\\u062f 3:00 \\u0645\\u0633\\u0627\\u0621 \\u062a\\u0639\\u0627\\u0645\\u0644 \\u0643\\u0627\\u0646\\u0647\\u0627 \\u0627\\u0633\\u062a\\u0644\\u0645\\u062a \\u0641\\u064a \\u064a\\u0648\\u0645 \\u0627\\u0644\\u0639\\u0645\\u0644 \\u0627\\u0644\\u062a\\u0627\\u0644\\u064a. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n## 10. \\u0645\\u0647\\u0644 \\u0627\\u0644\\u0631\\u062f \\u0648\\u0627\\u0644\\u0627\\u0635\\u062f\\u0627\\u0631\\n\\u0627\\u0635\\u062f\\u0627\\u0631 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d: 60 \\u064a\\u0648\\u0645 \\u0639\\u0645\\u0644 \\u0645\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e \\u0627\\u0633\\u062a\\u0644\\u0627\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0627\\u0648 \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u0627\\u0636\\u0627\\u0641\\u064a\\u0629 (\\u0642\\u062f \\u062a\\u0645\\u062a\\u062f \\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0627\\u0626\\u0644 \\u0627\\u0644\\u0645\\u0639\\u0642\\u062f\\u0629). \\u0631\\u062f \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0644\\u0649 \\u0637\\u0644\\u0628 \\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0636\\u0627\\u0641\\u064a\\u0629: 40 \\u064a\\u0648\\u0645 \\u0639\\u0645\\u0644 (\\u0639\\u062f\\u0645 \\u0627\\u0644\\u0631\\u062f \\u064a\\u0624\\u062f\\u064a \\u0627\\u0644\\u0649 \\u0627\\u0644\\u0631\\u0641\\u0636 \\u0627\\u0644\\u062d\\u062a\\u0645\\u064a). [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n## 11. \\u0627\\u0644\\u0627\\u062e\\u0637\\u0627\\u0621 \\u0627\\u0644\\u0634\\u0627\\u0626\\u0639\\u0629\\n1. \\u0643\\u064a\\u0627\\u0646 \\u0639\\u0636\\u0648 \\u064a\\u062a\\u0642\\u062f\\u0645 \\u0628\\u0646\\u0641\\u0633\\u0647 \\u0631\\u063a\\u0645 \\u062a\\u0639\\u064a\\u064a\\u0646 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0628\\u0644\\u063a \\u0645\\u0639\\u064a\\u0646 \\u0645\\u062d\\u0644\\u064a. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. \\u0627\\u0633\\u062a\\u062e\\u062f\\u0627\\u0645 \\u062d\\u0633\\u0627\\u0628 \\u0627\\u0648 \\u0631\\u0642\\u0645 \\u062a\\u0633\\u062c\\u064a\\u0644 \\u063a\\u064a\\u0631 \\u0627\\u0644\\u0645\\u062e\\u0635\\u0635 \\u0644\\u0644\\u0643\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0645\\u0639\\u064a\\u0646 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. \\u062a\\u0642\\u062f\\u064a\\u0645 \\u0637\\u0644\\u0628 \\u0641\\u064a \\u062c\\u0648\\u0627\\u0646\\u0628 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u063a\\u064a\\u0631 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u0642\\u0628\\u0644 \\u0635\\u062f\\u0648\\u0631 \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. \\u062a\\u0642\\u062f\\u064a\\u0645 \\u0628\\u0627\\u0633\\u0645 \\u0634\\u062e\\u0635 \\u0637\\u0628\\u064a\\u0639\\u064a \\u0648\\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0634\\u062e\\u0635 \\u0627\\u0639\\u062a\\u0628\\u0627\\u0631\\u064a. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. \\u062a\\u0642\\u062f\\u064a\\u0645 \\u0645\\u0646 \\u0645\\u0633\\u062a\\u0634\\u0627\\u0631 \\u0636\\u0631\\u064a\\u0628\\u064a \\u063a\\u064a\\u0631 \\u0645\\u0633\\u062c\\u0644 \\u0643\\u0648\\u0643\\u064a\\u0644. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. \\u0639\\u062f\\u0645 \\u0627\\u0633\\u062a\\u0643\\u0645\\u0627\\u0644 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0648 \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u062e\\u0637\\u0627\\u0628 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\u064a. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\\n7. \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u062a\\u062d\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0641\\u0646\\u064a \\u0648\\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644\\u0629. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. \\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0645\\u062a\\u0636\\u0627\\u0631\\u0628\\u0629 \\u0628\\u064a\\u0646 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0648\\u0627\\u0644\\u062e\\u0637\\u0627\\u0628 \\u0648\\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f\\u0627\\u062a. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n9. \\u0627\\u0644\\u0627\\u0633\\u062a\\u0646\\u0627\\u062f \\u0644\\u0642\\u0648\\u0627\\u0646\\u064a\\u0646 \\u0636\\u0631\\u064a\\u0628\\u064a\\u0629 \\u063a\\u064a\\u0631 \\u0627\\u062a\\u062d\\u0627\\u062f\\u064a\\u0629. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n10. \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0641\\u064a \\u0645\\u0633\\u0627\\u0626\\u0644 \\u0633\\u0628\\u0642 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0647\\u0627 \\u0644\\u0644\\u0645\\u0642\\u062f\\u0645 \\u0630\\u0627\\u062a\\u0647. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n## 12. \\u0647\\u064a\\u0643\\u0644 \\u0627\\u0644\\u062e\\u0637\\u0627\\u0628 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\u064a\\n1. \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u0627\\u0633\\u0627\\u0633\\u064a\\u0629: \\u0648\\u0635\\u0641 \\u0643\\u0627\\u0645\\u0644 \\u0644\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. \\u0627\\u0644\\u0637\\u0644\\u0628: \\u0633\\u0624\\u0627\\u0644 \\u0648\\u0627\\u0636\\u062d \\u0645\\u0631\\u0642\\u0645\\u061b \\u0627\\u0630\\u0627 \\u062a\\u0639\\u0627\\u0631\\u0636 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0645\\u0639 \\u0627\\u0644\\u062e\\u0637\\u0627\\u0628 \\u062a\\u0639\\u062a\\u0645\\u062f \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. \\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639\\u0627\\u062a \\u0648\\u0627\\u0644\\u0627\\u0631\\u0634\\u0627\\u062f\\u0627\\u062a: \\u0645\\u0648\\u0627\\u062f \\u0645\\u062d\\u062f\\u062f\\u0629 \\u0645\\u0646 \\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649 \\u0645\\u0639 \\u0627\\u0644\\u0627\\u0634\\u0627\\u0631\\u0629 \\u0644\\u0627\\u062f\\u0644\\u0629 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. \\u0627\\u0644\\u062a\\u062d\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0641\\u0646\\u064a: \\u062a\\u062d\\u0644\\u064a\\u0644 \\u0645\\u0641\\u0635\\u0644 \\u0648\\u0627\\u0633\\u062a\\u0646\\u062a\\u0627\\u062c \\u0635\\u0631\\u064a\\u062d. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. \\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644\\u0629: \\u062a\\u062d\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644 \\u0648\\u0634\\u0631\\u062d \\u0633\\u0628\\u0628 \\u0643\\u0648\\u0646\\u0647 \\u0627\\u0642\\u0644 \\u0645\\u0644\\u0627\\u0621\\u0645\\u0629\\u061b \\u063a\\u064a\\u0627\\u0628\\u0647 \\u064a\\u0634\\u064a\\u0631 \\u0627\\u0644\\u0649 \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u0634\\u0643 \\u0627\\u0644\\u062d\\u0642\\u064a\\u0642\\u064a. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n## 13. \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u0645\\u062c\\u0647\\u0648\\u0644\\u0629\\napplicant_identity = null: \\u0627\\u0644\\u0648\\u062b\\u064a\\u0642\\u0629 \\u062a\\u062d\\u062f\\u062f \\u0641\\u0626\\u0627\\u062a \\u0627\\u0644\\u0645\\u0642\\u062f\\u0645\\u064a\\u0646 \\u0644\\u0643\\u0646 \\u0644\\u0627 \\u062a\\u0641\\u0635\\u0644 \\u0622\\u0644\\u064a\\u0629 \\u0627\\u062b\\u0628\\u0627\\u062a \\u0647\\u0648\\u064a\\u0629 \\u0627\\u0644\\u0643\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0645\\u0639\\u064a\\u0646 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a.\\ntax_group_membership = null: \\u0644\\u0627 \\u062a\\u062d\\u062f\\u062f \\u0643\\u064a\\u0641\\u064a\\u0629 \\u0627\\u062b\\u0628\\u0627\\u062a \\u0639\\u0636\\u0648\\u064a\\u0629 \\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0627\\u0644\\u0645\\u0624\\u0633\\u0633\\u0627\\u062a \\u0645\\u062a\\u0639\\u062f\\u062f\\u0629 \\u0627\\u0644\\u062c\\u0646\\u0633\\u064a\\u0627\\u062a.\\ndesignated_entity = null: \\u0627\\u0644\\u062a\\u0639\\u0631\\u064a\\u0641 \\u0648\\u0627\\u0631\\u062f [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] \\u0644\\u0643\\u0646 \\u0622\\u0644\\u064a\\u0629 \\u0627\\u0644\\u062a\\u0639\\u064a\\u064a\\u0646 \\u062a\\u0639\\u0648\\u062f \\u0627\\u0644\\u0649 \\u0642\\u0631\\u0627\\u0631 \\u0645\\u062c\\u0644\\u0633 \\u0627\\u0644\\u0648\\u0632\\u0631\\u0627\\u0621 142/2024 \\u0644\\u0627 \\u0627\\u0644\\u0649 \\u0647\\u0630\\u0647 \\u0627\\u0644\\u0648\\u062b\\u064a\\u0642\\u0629\\u061b \\u0644\\u0627 \\u062a\\u0648\\u062c\\u062f \\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u0643\\u064a\\u0627\\u0646.\\nfacts_and_documents = null: \\u0644\\u0627 \\u062a\\u0648\\u062c\\u062f \\u0642\\u0648\\u0627\\u0626\\u0645 \\u062d\\u0635\\u0631\\u064a\\u0629 \\u0644\\u0644\\u0648\\u0642\\u0627\\u0626\\u0639 \\u0648\\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f\\u0627\\u062a \\u0644\\u0643\\u0644 \\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0645\\u0646 \\u0645\\u0639\\u0627\\u0645\\u0644\\u0627\\u062a \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629.\\nlater_scope_announcement = null: \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 \\u0645\\u0646\\u062a\\u0638\\u0631 \\u0641\\u064a \\u0627\\u0644\\u0631\\u0628\\u0639 \\u0627\\u0644\\u0631\\u0627\\u0628\\u0639 2026 [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] \\u0644\\u0643\\u0646 \\u0644\\u0627 \\u064a\\u0645\\u0643\\u0646 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0646\\u062a\\u0627\\u062c \\u0627\\u0646 \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 \\u0642\\u062f \\u0635\\u062f\\u0631\\u061b \\u0644\\u0645 \\u064a\\u0642\\u062f\\u0645 \\u0627\\u0639\\u0644\\u0627\\u0646 \\u0627\\u062d\\u062f\\u062b.\\n\\n## 14. \\u0627\\u0644\\u0645\\u0631\\u0627\\u062c\\u0639 \\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639\\u064a\\u0629\\n- \\u0642\\u0627\\u0646\\u0648\\u0646 \\u0627\\u0644\\u0627\\u062c\\u0631\\u0627\\u0621\\u0627\\u062a \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a\\u0629: \\u0645\\u0631\\u0633\\u0648\\u0645 \\u0628\\u0642\\u0627\\u0646\\u0648\\u0646 \\u0627\\u062a\\u062d\\u0627\\u062f\\u064a \\u0631\\u0642\\u0645 28 \\u0644\\u0633\\u0646\\u0629 2022\\n- \\u0642\\u0627\\u0646\\u0648\\u0646 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0634\\u0631\\u0643\\u0627\\u062a: \\u0645\\u0631\\u0633\\u0648\\u0645 \\u0628\\u0642\\u0627\\u0646\\u0648\\u0646 \\u0627\\u062a\\u062d\\u0627\\u062f\\u064a \\u0631\\u0642\\u0645 47 \\u0644\\u0633\\u0646\\u0629 2022\\n- \\u0642\\u0631\\u0627\\u0631 \\u0645\\u062c\\u0644\\u0633 \\u0627\\u0644\\u0648\\u0632\\u0631\\u0627\\u0621 \\u0631\\u0642\\u0645 142 \\u0644\\u0633\\u0646\\u0629 2024 (\\u0641\\u0631\\u0636 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629)\\n- \\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a\\u0629 \\u0627\\u0644\\u0645\\u0624\\u0647\\u0644\\u0629 \\u0627\\u0644\\u0645\\u0631\\u0641\\u0642 \\u0628\\u0627\\u0644\\u0642\\u0631\\u0627\\u0631 142/2024\\n- \\u0642\\u0631\\u0627\\u0631 \\u0645\\u062c\\u0644\\u0633 \\u0627\\u0644\\u0648\\u0632\\u0631\\u0627\\u0621 \\u0631\\u0642\\u0645 65 \\u0644\\u0633\\u0646\\u0629 2020 (\\u0631\\u0633\\u0648\\u0645 \\u0627\\u0644\\u062e\\u062f\\u0645\\u0627\\u062a)\\n- \\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0631\\u0642\\u0645 5 \\u0644\\u0633\\u0646\\u0629 2021 \\u0627\\u0644\\u0645\\u062d\\u062f\\u062b \\u0628\\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0631\\u0642\\u0645 2 \\u0644\\u0633\\u0646\\u0629 2026\\n- \\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0631\\u0642\\u0645 5 \\u0644\\u0633\\u0646\\u0629 2024 (\\u0631\\u062f \\u0631\\u0633\\u0648\\u0645 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\u0627\\u062a)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\n\\u0647\\u0630\\u0627 \\u0627\\u0644\\u062f\\u0644\\u064a\\u0644 \\u063a\\u064a\\u0631 \\u0645\\u0644\\u0632\\u0645 \\u0642\\u0627\\u0646\\u0648\\u0646\\u0627 \\u0648\\u0644\\u0627 \\u064a\\u0639\\u062f \\u0645\\u0634\\u0648\\u0631\\u0629 \\u0642\\u0627\\u0646\\u0648\\u0646\\u064a\\u0629 \\u0627\\u0648 \\u0636\\u0631\\u064a\\u0628\\u064a\\u0629. \\u0645\\u0633\\u062a\\u0646\\u062f \\u0627\\u0644\\u0649 TPGPC1 \\u064a\\u0648\\u0644\\u064a\\u0648 2026.\\n\", \"name\": \"guide.md\"}\n],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_CCxRgIuDMfQFUKDysagcF6",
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
        "inputTokens": 26238,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 129063,
    "cacheReadInputTokens": 129063,
    "cacheWriteInputTokenCount": 26238,
    "cacheWriteInputTokens": 26238,
    "inputTokens": 1,
    "outputTokens": 26418,
    "serverToolUsage": {},
    "totalTokens": 181720
  },
  "metrics": {
    "latencyMs": 175315
  }
}
```

### Model text, verbatim

guide.md محفوظ. الآن أحفظ الحزمة الكاملة بالملفين معاً في الإصدار النهائي.
## API call 51

[Full submitted request](api_calls/051.request.json) · [Native provider response](api_calls/051.response.json)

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

99 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "guide.md محفوظ. الآن أحفظ الحزمة الكاملة بالملفين معاً في الإصدار النهائي."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 4,
            "request_id": "both-files-v2-complete",
            "texts": "[\n  {\"content\": \"{\\\"scope\\\":\\\"top_up_tax\\\",\\\"single_tax_fee_aed\\\":1500,\\\"multi_tax_fee_aed\\\":2250,\\\"partial_refund_aed\\\":750,\\\"draft_deadline_workdays\\\":40,\\\"information_reply_workdays\\\":40,\\\"response_workdays\\\":60,\\\"withdrawal_refund_window_workdays\\\":2,\\\"upload_limit_mb\\\":5,\\\"request_language_controls_answer\\\":true,\\\"unknown_inputs\\\":{\\\"applicant_identity\\\":null,\\\"tax_group_membership\\\":null,\\\"designated_entity\\\":null,\\\"facts_and_documents\\\":null,\\\"later_scope_announcement\\\":null}}\\n\", \"name\": \"result.json\"},\n  {\"content\": \"# \\u062f\\u0644\\u064a\\u0644 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a \\u0627\\u0644\\u062e\\u0627\\u0635 - \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629\\n\\u0627\\u0644\\u0645\\u0631\\u062c\\u0639: TPGPC1 \\u064a\\u0648\\u0644\\u064a\\u0648 2026\\n\\n## 1. \\u062a\\u0639\\u0631\\u064a\\u0641 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0627\\u0644\\u062e\\u0627\\u0635\\n\\u0645\\u0633\\u062a\\u0646\\u062f \\u0631\\u0633\\u0645\\u064a \\u0645\\u062e\\u062a\\u0648\\u0645 \\u0648\\u0645\\u0648\\u0642\\u0639 \\u0645\\u0646 \\u0627\\u0644\\u0645\\u062f\\u064a\\u0631 \\u0627\\u0644\\u0639\\u0627\\u0645 \\u0627\\u0648 \\u0645\\u0646 \\u064a\\u0646\\u0648\\u0628 \\u0639\\u0646\\u0647\\u060c \\u064a\\u0635\\u062f\\u0631 \\u0631\\u062f\\u0627 \\u0639\\u0644\\u0649 \\u0637\\u0644\\u0628 \\u0634\\u062e\\u0635 \\u0645\\u062d\\u062f\\u062f \\u0628\\u0634\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a\\u0629 \\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0627\\u062a \\u0645\\u062d\\u062f\\u062f\\u0629. \\u064a\\u0639\\u062a\\u0645\\u062f \\u0631\\u062f \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u062d\\u0635\\u0631\\u0627 \\u0639\\u0644\\u0649 \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u062a\\u064a \\u064a\\u0642\\u062f\\u0645\\u0647\\u0627 \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L14]\\n\\n## 2. \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629: \\u0645\\u0646 \\u064a\\u062a\\u0642\\u062f\\u0645 \\u0648\\u0628\\u0627\\u064a \\u062d\\u0633\\u0627\\u0628\\n\\n### 2.1 \\u062a\\u0639\\u0631\\u064a\\u0641 \\u0627\\u0644\\u0643\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0645\\u0639\\u064a\\u0646 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a\\n\\u064a\\u0639\\u0646\\u064a: (\\u0627) \\u0643\\u064a\\u0627\\u0646 \\u0639\\u0636\\u0648 \\u064a\\u0642\\u062f\\u0645 \\u0627\\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0648\\u064a\\u0633\\u062f\\u062f\\u0647\\u0627 \\u0646\\u064a\\u0627\\u0628\\u0629 \\u0639\\u0646 \\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0631\\u0626\\u064a\\u0633\\u064a\\u0629 \\u0645\\u062d\\u0644\\u064a\\u0629 \\u0627\\u0648 \\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0641\\u0631\\u0639\\u064a\\u0629 \\u0645\\u062d\\u0644\\u064a\\u0629 \\u0645\\u0645\\u0644\\u0648\\u0643\\u0629 \\u0628\\u0646\\u0633\\u0628\\u0629 \\u0627\\u0642\\u0644\\u064a\\u0629 \\u0627\\u0648 \\u0643\\u064a\\u0627\\u0646 \\u0647\\u062c\\u064a\\u0646 \\u0639\\u0643\\u0633\\u064a. (\\u0628) \\u0645\\u0634\\u0631\\u0648\\u0639 \\u0645\\u0634\\u062a\\u0631\\u0643 \\u0627\\u0648 \\u0645\\u0634\\u0631\\u0648\\u0639 \\u0645\\u0634\\u062a\\u0631\\u0643 \\u062a\\u0627\\u0628\\u0639 \\u064a\\u0633\\u062f\\u062f \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0646\\u064a\\u0627\\u0628\\u0629 \\u0639\\u0646 \\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0645\\u0634\\u0627\\u0631\\u064a\\u0639 \\u0645\\u0634\\u062a\\u0631\\u0643\\u0629 \\u0645\\u062d\\u0644\\u064a\\u0629. [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 2.2 \\u0645\\u0646 \\u064a\\u062a\\u0642\\u062f\\u0645 \\u0639\\u0646\\u062f \\u062a\\u0639\\u064a\\u064a\\u0646 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0628\\u0644\\u063a \\u0645\\u0639\\u064a\\u0646 \\u0645\\u062d\\u0644\\u064a\\n\\u0627\\u0630\\u0627 \\u062a\\u0645 \\u062a\\u0639\\u064a\\u064a\\u0646 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0628\\u0644\\u063a \\u0645\\u0639\\u064a\\u0646 \\u0645\\u062d\\u0644\\u064a\\u060c \\u064a\\u0643\\u0648\\u0646 \\u0647\\u0648 \\u0641\\u0642\\u0637 \\u0627\\u0644\\u0630\\u064a \\u064a\\u062c\\u0648\\u0632 \\u0644\\u0647 \\u062a\\u0642\\u062f\\u064a\\u0645 \\u0637\\u0644\\u0628 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0646\\u064a\\u0627\\u0628\\u0629 \\u0639\\u0646 \\u0627\\u064a \\u0643\\u064a\\u0627\\u0646 \\u0627\\u0648 \\u0645\\u0646\\u0634\\u0627\\u0629 \\u062f\\u0627\\u0626\\u0645\\u0629 \\u0641\\u064a \\u0627\\u0644\\u0645\\u062c\\u0645\\u0648\\u0639\\u0629. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] \\u0644\\u0627 \\u064a\\u062c\\u0648\\u0632 \\u0644\\u0627\\u064a \\u0643\\u064a\\u0627\\u0646 \\u0639\\u0636\\u0648 \\u0622\\u062e\\u0631 \\u0627\\u0644\\u062a\\u0642\\u062f\\u0645 \\u0628\\u0646\\u0641\\u0633\\u0647. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n\\n### 2.3 \\u0627\\u0644\\u062d\\u0633\\u0627\\u0628 \\u0648\\u0631\\u0642\\u0645 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644\\n\\u064a\\u062c\\u0628 \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0645\\u0646 \\u062e\\u0644\\u0627\\u0644 \\u062d\\u0633\\u0627\\u0628 \\u0627\\u0645\\u0627\\u0631\\u0627\\u062a \\u062a\\u0627\\u0643\\u0633 \\u0648\\u0631\\u0642\\u0645 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a \\u0627\\u0644\\u062e\\u0627\\u0635 \\u0628\\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0644\\u0644\\u0631\\u0643\\u064a\\u0632\\u0629 \\u0627\\u0644\\u062b\\u0627\\u0646\\u064a\\u0629 \\u0639\\u0644\\u0649 \\u0645\\u0633\\u062a\\u0648\\u0649 \\u0627\\u0644\\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0627\\u0644\\u0635\\u0627\\u062f\\u0631 \\u0644\\u0644\\u0643\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0645\\u0639\\u064a\\u0646 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18] \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0645\\u0646 \\u062d\\u0633\\u0627\\u0628 \\u063a\\u064a\\u0631 \\u0635\\u062d\\u064a\\u062d \\u064a\\u0624\\u062f\\u064a \\u0627\\u0644\\u0649 \\u0627\\u0644\\u0631\\u0641\\u0636 \\u0627\\u0644\\u062d\\u062a\\u0645\\u064a. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 2.4 \\u0627\\u0634\\u062a\\u0631\\u0627\\u0637 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644\\n\\u064a\\u062c\\u0648\\u0632 \\u0641\\u0642\\u0637 \\u0644\\u0644\\u0645\\u0633\\u062c\\u0644\\u064a\\u0646 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0627\\u0644\\u062a\\u0642\\u062f\\u0645\\u060c \\u0645\\u0627 \\u0644\\u0645 \\u064a\\u0643\\u0646 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u0627\\u0648 \\u0627\\u0644\\u0645\\u0642\\u062f\\u0645 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0633\\u062a\\u062b\\u0646\\u0649 (\\u06455-1) \\u0627\\u0648 \\u0643\\u064a\\u0627\\u0646 \\u0627\\u0633\\u062a\\u062b\\u0645\\u0627\\u0631\\u064a \\u0645\\u0648\\u062c\\u0648\\u062f \\u0641\\u064a \\u0627\\u0644\\u062f\\u0648\\u0644\\u0629 (\\u06453-2) \\u0645\\u0646 \\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649. [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n## 3. \\u062d\\u062f\\u0648\\u062f \\u0627\\u0644\\u0645\\u0633\\u0627\\u0626\\u0644 \\u0627\\u0644\\u0645\\u0642\\u0628\\u0648\\u0644\\u0629 \\u0641\\u064a \\u0627\\u0644\\u0627\\u0635\\u062f\\u0627\\u0631 \\u0627\\u0644\\u062d\\u0627\\u0644\\u064a\\n\\n### 3.1 \\u0645\\u0627 \\u064a\\u0642\\u0628\\u0644 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0647 \\u0627\\u0644\\u0627\\u0646\\n\\u0627\\u0644\\u0645\\u0633\\u0627\\u0644\\u0629 \\u0627\\u0644\\u0648\\u062d\\u064a\\u062f\\u0629 \\u0627\\u0644\\u0645\\u0642\\u0628\\u0648\\u0644\\u0629 \\u0641\\u064a \\u0627\\u0644\\u0627\\u0635\\u062f\\u0627\\u0631 \\u0627\\u0644\\u062d\\u0627\\u0644\\u064a (\\u064a\\u0648\\u0644\\u064a\\u0648 2026) \\u0647\\u064a \\u0627\\u0633\\u062a\\u0641\\u0633\\u0627\\u0631\\u0627\\u062a \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u0641\\u0642\\u0637. \\u0643\\u0627\\u0641\\u0629 \\u0627\\u0644\\u062c\\u0648\\u0627\\u0646\\u0628 \\u0627\\u0644\\u0627\\u062e\\u0631\\u0649 \\u0644\\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a\\u0629 \\u0627\\u0644\\u0645\\u0624\\u0647\\u0644\\u0629 \\u062e\\u0627\\u0631\\u062c \\u0627\\u0644\\u0646\\u0637\\u0627\\u0642 \\u062d\\u0627\\u0644\\u064a\\u0627. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 \\u0645\\u0648\\u0639\\u062f \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 \\u0627\\u0644\\u0644\\u0627\\u062d\\u0642\\n\\u0633\\u062a\\u0639\\u0644\\u0646 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0639\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e \\u0642\\u0628\\u0648\\u0644 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0627\\u062a \\u0643\\u0627\\u0641\\u0629 \\u062c\\u0648\\u0627\\u0646\\u0628 \\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649 \\u0641\\u064a \\u0627\\u0644\\u0631\\u0628\\u0639 \\u0627\\u0644\\u0631\\u0627\\u0628\\u0639 \\u0645\\u0646 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] \\u062a\\u0646\\u0628\\u064a\\u0647: \\u0644\\u0627 \\u064a\\u0645\\u0643\\u0646 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0646\\u062a\\u0627\\u062c \\u0645\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e \\u062d\\u0641\\u0638 \\u0627\\u0644\\u062f\\u0644\\u064a\\u0644 \\u0627\\u0646 \\u0630\\u0644\\u0643 \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 \\u0642\\u062f \\u0635\\u062f\\u0631. \\u0644\\u0627 \\u062a\\u0648\\u062c\\u062f \\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u0627\\u0639\\u0644\\u0627\\u0646 \\u0627\\u062d\\u062f\\u062b.\\n\\n### 3.3 \\u0645\\u0648\\u0636\\u0648\\u0639\\u0627\\u062a \\u062e\\u0627\\u0631\\u062c \\u0627\\u0644\\u0646\\u0637\\u0627\\u0642 \\u0628\\u0648\\u062c\\u0647 \\u0639\\u0627\\u0645\\n\\u0627\\u0644\\u0627\\u0633\\u062a\\u062b\\u0646\\u0627\\u0621\\u0627\\u062a \\u0627\\u0644\\u0627\\u062f\\u0627\\u0631\\u064a\\u0629\\u060c \\u062a\\u0642\\u0633\\u064a\\u0637 \\u0627\\u0644\\u063a\\u0631\\u0627\\u0645\\u0627\\u062a \\u0648\\u0627\\u0644\\u0627\\u0639\\u0641\\u0627\\u0621 \\u0645\\u0646\\u0647\\u0627\\u060c \\u0627\\u062a\\u0641\\u0627\\u0642\\u064a\\u0627\\u062a \\u0627\\u0644\\u062a\\u0633\\u0639\\u064a\\u0631 \\u0627\\u0644\\u0645\\u0633\\u0628\\u0642 (\\u0644\\u0644\\u0627\\u0646\\u0648\\u0627\\u0639 \\u063a\\u064a\\u0631 \\u0627\\u0644\\u0645\\u062a\\u0627\\u062d\\u0629)\\u060c \\u062a\\u062c\\u0632\\u0626\\u0629 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0645\\u062f\\u062e\\u0644\\u0627\\u062a \\u0628\\u0622\\u0644\\u064a\\u0629 \\u062e\\u0627\\u0635\\u0629\\u060c \\u0634\\u0647\\u0627\\u062f\\u0627\\u062a \\u0627\\u0644\\u0646\\u0634\\u0627\\u0637 \\u0627\\u0644\\u062a\\u062c\\u0627\\u0631\\u064a\\u060c \\u0645\\u0633\\u0627\\u0626\\u0644 \\u062a\\u0642\\u0646\\u064a\\u0629 \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a\\u060c \\u0627\\u0639\\u0627\\u062f\\u0629 \\u0627\\u0644\\u0646\\u0638\\u0631 \\u0648\\u0645\\u0631\\u0627\\u062c\\u0639\\u0629 \\u0627\\u0644\\u062a\\u0642\\u064a\\u064a\\u0645\\u060c \\u0627\\u0635\\u062f\\u0627\\u0631 \\u0634\\u0647\\u0627\\u062f\\u0629 \\u0627\\u0644\\u0645\\u0648\\u0637\\u0646 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a (\\u0627\\u0644\\u0627 \\u0644\\u0644\\u0627\\u0647\\u0644\\u064a\\u0629). [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n## 4. \\u0627\\u0644\\u0645\\u0633\\u0627\\u0626\\u0644 \\u0627\\u0644\\u0645\\u0624\\u0647\\u0644\\u0629\\n\\u064a\\u062c\\u0648\\u0632 \\u0627\\u0644\\u062a\\u0642\\u062f\\u0645 \\u0641\\u0642\\u0637 \\u0639\\u0646\\u062f \\u062a\\u0648\\u0627\\u0641\\u0631 \\u0645\\u0633\\u0627\\u0644\\u0629 \\u0636\\u0631\\u064a\\u0628\\u064a\\u0629 \\u0645\\u062d\\u062f\\u062f\\u0629 \\u064a\\u062d\\u064a\\u0637 \\u0628\\u0647\\u0627 \\u0627\\u0644\\u0634\\u0643 \\u0645\\u0639: \\u062a\\u0639\\u0644\\u0642 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0628\\u0636\\u0631\\u0627\\u0626\\u0628 \\u0627\\u062a\\u062d\\u0627\\u062f\\u064a\\u0629 \\u0644\\u0627 \\u0627\\u0644\\u0627\\u0639\\u0641\\u0627\\u0621 \\u0645\\u0646\\u0647\\u0627\\u060c \\u0627\\u0644\\u0627\\u0634\\u0627\\u0631\\u0629 \\u0627\\u0644\\u0648\\u0627\\u0636\\u062d\\u0629 \\u0644\\u0646\\u0648\\u0639 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629\\u060c \\u062a\\u0639\\u0644\\u0642\\u0647 \\u0628\\u062d\\u0642\\u0627\\u0626\\u0642 \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0644\\u0627 \\u0628\\u0637\\u0631\\u0641 \\u062b\\u0627\\u0644\\u062b\\u060c \\u062a\\u0636\\u0645\\u064a\\u0646\\u0647 \\u062c\\u0645\\u064a\\u0639 \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u0644\\u0627\\u0632\\u0645\\u0629. [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n## 5. \\u0627\\u0633\\u0628\\u0627\\u0628 \\u0627\\u0644\\u0631\\u0641\\u0636\\n\\n### 5.1 \\u0631\\u0641\\u0636 \\u062d\\u062a\\u0645\\u064a\\n\\u0627\\u0644\\u0641\\u0626\\u0629 \\u0627\\u0644\\u0627\\u0648\\u0644\\u0649 - \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u063a\\u064a\\u0631 \\u0645\\u0624\\u0647\\u0644: \\u0628\\u0644\\u0627 \\u0627\\u062b\\u0628\\u0627\\u062a \\u062a\\u0641\\u0648\\u064a\\u0636 [AE-PRIVATE-CLARIFICATIONS#p12:L18-L19]\\u060c \\u0648\\u0643\\u064a\\u0644 \\u0644\\u0627 \\u064a\\u0630\\u0643\\u0631 \\u062a\\u0641\\u0627\\u0635\\u064a\\u0644 \\u062f\\u0627\\u0641\\u0639 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 [AE-PRIVATE-CLARIFICATIONS#p12:L20-L21]\\u060c \\u0648\\u0643\\u064a\\u0644 \\u063a\\u064a\\u0631 \\u0645\\u0633\\u062c\\u0644 \\u0644\\u0646\\u0648\\u0639 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 (\\u0627\\u0644\\u0648\\u0643\\u064a\\u0644 \\u0627\\u0644\\u0645\\u0633\\u062c\\u0644 \\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0634\\u0631\\u0643\\u0627\\u062a \\u064a\\u062c\\u0648\\u0632 \\u0644\\u0647 \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629) [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\u060c \\u0643\\u064a\\u0627\\u0646 \\u0639\\u0636\\u0648 \\u064a\\u062a\\u0642\\u062f\\u0645 \\u0628\\u0646\\u0641\\u0633\\u0647 \\u0631\\u063a\\u0645 \\u062a\\u0639\\u064a\\u064a\\u0646 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0628\\u0644\\u063a \\u0645\\u0639\\u064a\\u0646 \\u0645\\u062d\\u0644\\u064a [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\u060c \\u063a\\u064a\\u0631 \\u0645\\u0633\\u062c\\u0644 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u062f\\u0648\\u0646 \\u0627\\u0633\\u062a\\u062b\\u0646\\u0627\\u0621 [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\u060c \\u0634\\u062e\\u0635 \\u0637\\u0628\\u064a\\u0639\\u064a \\u0648\\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0634\\u062e\\u0635 \\u0627\\u0639\\u062a\\u0628\\u0627\\u0631\\u064a [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\u060c \\u0645\\u0633\\u062a\\u0634\\u0627\\u0631 \\u0636\\u0631\\u064a\\u0628\\u064a \\u0644\\u064a\\u0633 \\u0648\\u0643\\u064a\\u0644\\u0627 \\u0645\\u0633\\u062c\\u0644\\u0627 [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12].\\n\\n\\u0627\\u0644\\u0641\\u0626\\u0629 \\u0627\\u0644\\u062b\\u0627\\u0646\\u064a\\u0629 - \\u0627\\u0644\\u0645\\u0648\\u0636\\u0648\\u0639 \\u062e\\u0627\\u0631\\u062c \\u0627\\u0644\\u0646\\u0637\\u0627\\u0642: \\u0643\\u0627\\u0641\\u0629 \\u062c\\u0648\\u0627\\u0646\\u0628 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0645\\u0627 \\u0639\\u062f\\u0627 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u062d\\u062a\\u0649 \\u0635\\u062f\\u0648\\u0631 \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] \\u0648\\u0627\\u0644\\u0645\\u0648\\u0636\\u0648\\u0639\\u0627\\u062a \\u0627\\u0644\\u0639\\u0627\\u0645\\u0629 \\u062e\\u0627\\u0631\\u062c \\u0627\\u0644\\u0646\\u0637\\u0627\\u0642 [AE-PRIVATE-CLARIFICATIONS#p13:L19-L29].\\n\\n\\u0627\\u0644\\u0641\\u0626\\u0629 \\u0627\\u0644\\u062b\\u0627\\u0644\\u062b\\u0629 - \\u0639\\u062f\\u0645 \\u0627\\u0644\\u0631\\u062f \\u0639\\u0644\\u0649 \\u0637\\u0644\\u0628 \\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0636\\u0627\\u0641\\u064a\\u0629: \\u0639\\u062f\\u0645 \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u062e\\u0644\\u0627\\u0644 40 \\u064a\\u0648\\u0645 \\u0639\\u0645\\u0644 \\u064a\\u0624\\u062f\\u064a \\u0627\\u0644\\u0649 \\u0627\\u0644\\u0631\\u0641\\u0636 \\u0627\\u0644\\u062d\\u062a\\u0645\\u064a. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n### 5.2 \\u0631\\u0641\\u0636 \\u062c\\u0648\\u0627\\u0632\\u064a\\n\\u0637\\u0644\\u0628\\u0627\\u062a \\u063a\\u064a\\u0631 \\u0645\\u0643\\u062a\\u0645\\u0644\\u0629 (\\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u062a\\u062d\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0641\\u0646\\u064a\\u060c \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644\\u0629 \\u064a\\u062f\\u0644 \\u0639\\u0644\\u0649 \\u0627\\u0646 \\u0627\\u0644\\u0645\\u0633\\u0627\\u0644\\u0629 \\u0644\\u064a\\u0633\\u062a \\u062d\\u0642\\u064a\\u0642\\u064a\\u0629\\u060c \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f\\u0627\\u062a) [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\u060c \\u0644\\u0627 \\u0645\\u0633\\u0627\\u0644\\u0629 \\u062d\\u0642\\u064a\\u0642\\u064a\\u0629 [AE-PRIVATE-CLARIFICATIONS#p15:L9-L23]\\u060c \\u062d\\u0627\\u0644\\u0627\\u062a \\u062a\\u062f\\u0642\\u064a\\u0642 \\u0648\\u062a\\u0642\\u064a\\u064a\\u0645 [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\u060c \\u062d\\u0627\\u0644\\u0627\\u062a \\u0627\\u062e\\u0631\\u0649 (\\u0633\\u064a\\u0646\\u0627\\u0631\\u064a\\u0648 \\u0627\\u0641\\u062a\\u0631\\u0627\\u0636\\u064a\\u060c \\u0637\\u0644\\u0628 \\u0645\\u0634\\u0648\\u0631\\u0629\\u060c \\u062a\\u0627\\u0643\\u064a\\u062f \\u0648\\u0627\\u0642\\u0639\\u0629 \\u0644\\u0627 \\u062a\\u062b\\u0628\\u062a \\u0627\\u0644\\u0627 \\u0628\\u062a\\u062f\\u0642\\u064a\\u0642\\u060c \\u062a\\u0627\\u0643\\u064a\\u062f \\u0627\\u0644\\u0633\\u0639\\u0631 \\u0627\\u0644\\u0645\\u062d\\u0627\\u064a\\u062f\\u060c \\u0637\\u0644\\u0628 \\u0627\\u062f\\u0627\\u0631\\u064a \\u0645\\u062d\\u0636\\u060c \\u0627\\u062d\\u062a\\u0645\\u0627\\u0644 \\u062a\\u0647\\u0631\\u0628 \\u0636\\u0631\\u064a\\u0628\\u064a) [AE-PRIVATE-CLARIFICATIONS#p16:L12-L27] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7].\\n\\u0639\\u0646\\u062f \\u0627\\u0644\\u0631\\u0641\\u0636 \\u0644\\u0627 \\u062a\\u0631\\u062f \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645 \\u0627\\u0644\\u0627 \\u0628\\u0627\\u0633\\u062a\\u062b\\u0646\\u0627\\u0621\\u0627\\u062a \\u0627\\u0644\\u0642\\u0633\\u0645 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n## 6. \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645\\n\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0648\\u0627\\u062d\\u062f\\u0629: 1500 \\u062f\\u0631\\u0647\\u0645. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L4] \\u0627\\u0643\\u062b\\u0631 \\u0645\\u0646 \\u0636\\u0631\\u064a\\u0628\\u0629: 2250 \\u062f\\u0631\\u0647\\u0645 (\\u0641\\u0627\\u0631\\u0642 750 \\u062f\\u0631\\u0647\\u0645\\u0627). [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645 \\u063a\\u064a\\u0631 \\u0642\\u0627\\u0628\\u0644\\u0629 \\u0644\\u0644\\u0627\\u0633\\u062a\\u0631\\u062f\\u0627\\u062f \\u0627\\u0644\\u0627 \\u0641\\u064a \\u062d\\u0627\\u0644\\u0627\\u062a \\u0627\\u0644\\u0642\\u0633\\u0645 7. \\u0627\\u0644\\u062f\\u0641\\u0639 \\u0639\\u0628\\u0631 \\u0645\\u0646\\u0635\\u0629 \\u0627\\u0645\\u0627\\u0631\\u0627\\u062a \\u062a\\u0627\\u0643\\u0633. [AE-PRIVATE-CLARIFICATIONS#p19:L4-L6] \\u0639\\u0646\\u062f \\u062a\\u0639\\u062f\\u062f \\u0627\\u0644\\u0636\\u0631\\u0627\\u0626\\u0628 \\u0644\\u0630\\u0627\\u062a \\u0627\\u0644\\u0645\\u0633\\u0627\\u0644\\u0629 \\u062a\\u062f\\u0641\\u0639 2250 \\u062f\\u0631\\u0647\\u0645 \\u0648\\u062a\\u0635\\u062f\\u0631 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0627\\u062a \\u0645\\u0646\\u0641\\u0635\\u0644\\u0629\\u061b \\u0627\\u0630\\u0627 \\u0627\\u062e\\u062a\\u0644\\u0641\\u062a \\u0627\\u0644\\u0645\\u0633\\u0627\\u0626\\u0644 \\u064a\\u0644\\u0632\\u0645 \\u0637\\u0644\\u0628\\u0627\\u0646 \\u0645\\u0646\\u0641\\u0635\\u0644\\u0627\\u0646. [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11] [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n## 7. \\u0631\\u062f \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645\\n\\n### 7.1 \\u062d\\u0627\\u0644\\u0627\\u062a \\u0627\\u0644\\u0631\\u062f \\u0627\\u0644\\u062a\\u0644\\u0642\\u0627\\u0626\\u064a\\n\\u062a\\u0631\\u062f \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645 \\u062a\\u0644\\u0642\\u0627\\u0626\\u064a\\u0627 \\u0627\\u0630\\u0627 \\u0642\\u0631\\u0631\\u062a \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0639\\u062f\\u0645 \\u0627\\u0644\\u0627\\u0635\\u062f\\u0627\\u0631 \\u0641\\u064a: 1) \\u0633\\u062d\\u0628 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u062e\\u0644\\u0627\\u0644 \\u064a\\u0648\\u0645\\u064a \\u0639\\u0645\\u0644 [AE-PRIVATE-CLARIFICATIONS#p21:L5-L5]\\u060c 2) \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u063a\\u064a\\u0631 \\u0645\\u0633\\u062c\\u0644 \\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0634\\u0631\\u0643\\u0627\\u062a \\u0648\\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0645\\u0633\\u0627\\u0644\\u0629 \\u0627\\u062e\\u0631\\u0649 \\u063a\\u064a\\u0631 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 [AE-PRIVATE-CLARIFICATIONS#p21:L6-L6]\\u060c 3) \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u064a\\u062e\\u0636\\u0639 \\u0644\\u0644\\u062a\\u062f\\u0642\\u064a\\u0642 \\u0648\\u0642\\u062a \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 [AE-PRIVATE-CLARIFICATIONS#p21:L7-L7]\\u060c 4) \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0627\\u062c\\u0631\\u0627\\u0621\\u0627\\u062a \\u0648\\u0627\\u062c\\u0628\\u0629 \\u0646\\u062a\\u064a\\u062c\\u0629 \\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 [AE-PRIVATE-CLARIFICATIONS#p21:L8-L8]\\u060c 5) \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0645\\u0643\\u0631\\u0631 \\u0648\\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u062a\\u0639\\u0645\\u0644 \\u0639\\u0644\\u064a\\u0647 [AE-PRIVATE-CLARIFICATIONS#p21:L9-L10]\\u060c 6) \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0645\\u0648\\u0636\\u0648\\u0639 \\u062a\\u0646\\u0633\\u0642 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0645\\u0639 \\u0648\\u0632\\u0627\\u0631\\u0629 \\u0627\\u0644\\u0645\\u0627\\u0644\\u064a\\u0629 \\u0644\\u062a\\u0639\\u062f\\u064a\\u0644 \\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639\\u0627\\u062a [AE-PRIVATE-CLARIFICATIONS#p21:L11-L13].\\n\\n\\u0646\\u0627\\u0641\\u0630\\u0629 \\u0627\\u0644\\u0633\\u062d\\u0628 \\u0645\\u0639 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0631\\u062f\\u0627\\u062f: \\u064a\\u0648\\u0645\\u0627\\u0646 \\u0641\\u0642\\u0637\\u061b \\u0627\\u0644\\u0633\\u062d\\u0628 \\u0628\\u0639\\u062f\\u0647\\u0627 \\u0644\\u0627 \\u064a\\u0633\\u062a\\u062d\\u0642 \\u0631\\u062f\\u0627. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 7.2 \\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0627\\u0633\\u062a\\u0631\\u062f\\u0627\\u062f\\n\\u0637\\u0644\\u0628 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0648\\u0627\\u062d\\u062f\\u0629 \\u0644\\u0645 \\u064a\\u0635\\u062f\\u0631 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0647: 1500 \\u062f\\u0631\\u0647\\u0645. [AE-PRIVATE-CLARIFICATIONS#p21:L20-L21] \\u0637\\u0644\\u0628 \\u0627\\u0643\\u062b\\u0631 \\u0645\\u0646 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0644\\u0645 \\u064a\\u0635\\u062f\\u0631 \\u0627\\u064a \\u062a\\u0648\\u0636\\u064a\\u062d: 2250 \\u062f\\u0631\\u0647\\u0645\\u0627. [AE-PRIVATE-CLARIFICATIONS#p22:L1-L2] \\u0637\\u0644\\u0628 \\u0627\\u0643\\u062b\\u0631 \\u0645\\u0646 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0648\\u0635\\u062f\\u0631 \\u062a\\u0648\\u0636\\u064a\\u062d \\u0644\\u0648\\u0627\\u062d\\u062f\\u0629 \\u0641\\u0642\\u0637: 750 \\u062f\\u0631\\u0647\\u0645\\u0627 (\\u0627\\u0644\\u0641\\u0627\\u0631\\u0642). [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] \\u0637\\u0644\\u0628 \\u0627\\u0643\\u062b\\u0631 \\u0645\\u0646 \\u0646\\u0648\\u0639\\u064a\\u0646 \\u0648\\u0635\\u062f\\u0631 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0627\\u0646: \\u0644\\u0627 \\u064a\\u0631\\u062f \\u0634\\u064a\\u0621. [AE-PRIVATE-CLARIFICATIONS#p22:L9-L9] \\u0627\\u064a \\u062d\\u0627\\u0644\\u0629 \\u0627\\u062e\\u0631\\u0649: \\u0644\\u0627 \\u062a\\u0631\\u062f \\u0627\\u0644\\u0631\\u0633\\u0648\\u0645. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n## 8. \\u062d\\u062f\\u0648\\u062f \\u0627\\u0644\\u0627\\u0639\\u062a\\u0645\\u0627\\u062f \\u0639\\u0644\\u0649 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0627\\u0644\\u0635\\u0627\\u062f\\u0631\\n\\n### 8.1 \\u0627\\u0644\\u0637\\u0628\\u064a\\u0639\\u0629 \\u0648\\u0627\\u0644\\u0642\\u064a\\u0648\\u062f\\n\\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0644\\u064a\\u0633 \\u0642\\u0631\\u0627\\u0631\\u0627 \\u0631\\u0633\\u0645\\u064a\\u0627 \\u0648\\u0644\\u0627 \\u064a\\u062e\\u0636\\u0639 \\u0644\\u062a\\u0633\\u0648\\u064a\\u0629 \\u0627\\u0644\\u0646\\u0632\\u0627\\u0639\\u0627\\u062a \\u0648\\u0644\\u0627 \\u064a\\u062c\\u0648\\u0632 \\u0627\\u0639\\u0627\\u062f\\u0629 \\u0627\\u0644\\u0646\\u0638\\u0631 \\u0641\\u064a\\u0647. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12] \\u064a\\u0646\\u0637\\u0628\\u0642 \\u062d\\u0635\\u0631\\u0627 \\u0639\\u0644\\u0649 \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0648\\u0627\\u0644\\u0627\\u0633\\u0626\\u0644\\u0629 \\u0648\\u0627\\u0644\\u062d\\u0642\\u0627\\u0626\\u0642 \\u0648\\u0646\\u0648\\u0639 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0645\\u062d\\u062f\\u062f\\u0629\\u061b \\u0644\\u0627 \\u064a\\u062c\\u0648\\u0632 \\u0644\\u0627\\u064a \\u0634\\u062e\\u0635 \\u0622\\u062e\\u0631 \\u0627\\u0633\\u062a\\u062e\\u062f\\u0627\\u0645\\u0647. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16] \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0645\\u0644\\u0632\\u0645\\u0629 \\u0627\\u062f\\u0627\\u0631\\u064a\\u0627 \\u0628\\u0627\\u062a\\u0628\\u0627\\u0639\\u0647 \\u0627\\u0630\\u0627 \\u0643\\u0627\\u0646\\u062a \\u0627\\u0644\\u0638\\u0631\\u0648\\u0641 \\u0645\\u062a\\u0637\\u0627\\u0628\\u0642\\u0629 \\u062c\\u0648\\u0647\\u0631\\u064a\\u0627. [AE-PRIVATE-CLARIFICATIONS#p8:L16-L18]\\n\\n### 8.2 \\u0627\\u0644\\u0628\\u0637\\u0644\\u0627\\u0646 \\u0645\\u0646 \\u0627\\u0644\\u0627\\u0633\\u0627\\u0633\\n\\u064a\\u0628\\u0637\\u0644 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0643\\u0627\\u0646\\u0647 \\u0644\\u0645 \\u064a\\u0635\\u062f\\u0631 \\u0641\\u064a: \\u0627\\u0644\\u062d\\u0642\\u0627\\u0626\\u0642 \\u062a\\u062e\\u062a\\u0644\\u0641 \\u0639\\u0646 \\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0645\\u0646\\u0641\\u0630\\u0629 [AE-PRIVATE-CLARIFICATIONS#p8:L20-L21]\\u060c \\u0648\\u062c\\u0648\\u062f \\u0627\\u062d\\u062a\\u064a\\u0627\\u0644 \\u0627\\u0648 \\u062a\\u062d\\u0631\\u064a\\u0641 [AE-PRIVATE-CLARIFICATIONS#p8:L22-L22]\\u060c \\u0639\\u062f\\u0645 \\u0627\\u0633\\u062a\\u064a\\u0641\\u0627\\u0621 \\u0634\\u0631\\u0637 \\u0646\\u0635 \\u0639\\u0644\\u064a\\u0647 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d [AE-PRIVATE-CLARIFICATIONS#p8:L23-L23].\\n\\n### 8.3 \\u0648\\u0642\\u0641 \\u0627\\u0644\\u0639\\u0645\\u0644 \\u0628\\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\n\\u064a\\u062a\\u0648\\u0642\\u0641 \\u0627\\u0644\\u0639\\u0645\\u0644 (\\u062f\\u0648\\u0646 \\u0628\\u0637\\u0644\\u0627\\u0646 \\u0645\\u0646 \\u0627\\u0644\\u0627\\u0633\\u0627\\u0633) \\u0639\\u0646\\u062f \\u0627\\u0644\\u063a\\u0627\\u0621 \\u0627\\u0648 \\u062a\\u0639\\u062f\\u064a\\u0644 \\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u0630\\u064a \\u0628\\u0646\\u064a \\u0639\\u0644\\u064a\\u0647\\u060c \\u0627\\u0648 \\u0627\\u0635\\u062f\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0627 \\u0639\\u0627\\u0645\\u0627 \\u0644\\u0627\\u062d\\u0642\\u0627 \\u064a\\u062a\\u0636\\u0645\\u0646 \\u0645\\u0648\\u0642\\u0641\\u0627 \\u0645\\u0639\\u062f\\u0644\\u0627. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] \\u0644\\u0627 \\u062a\\u0644\\u062a\\u0632\\u0645 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0628\\u0627\\u062e\\u0637\\u0627\\u0631 \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0648\\u062a\\u0642\\u0639 \\u0639\\u0644\\u064a\\u0647 \\u0645\\u0633\\u0624\\u0648\\u0644\\u064a\\u0629 \\u0645\\u062a\\u0627\\u0628\\u0639\\u0629 \\u0627\\u0644\\u062a\\u063a\\u064a\\u064a\\u0631\\u0627\\u062a. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\u062a\\u0646\\u0628\\u064a\\u0647: \\u0644\\u0627 \\u064a\\u0645\\u0643\\u0646 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0646\\u062a\\u0627\\u062c \\u0645\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e \\u062d\\u0641\\u0638 \\u0627\\u0644\\u062f\\u0644\\u064a\\u0644 \\u0627\\u0646 \\u0627\\u064a \\u0627\\u0639\\u0644\\u0627\\u0646 \\u0644\\u0627\\u062d\\u0642 \\u0642\\u062f \\u0635\\u062f\\u0631 \\u0627\\u0648 \\u0646\\u0641\\u0630.\\n\\n### 8.4 \\u0633\\u062d\\u0628 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0644\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\n\\u064a\\u062c\\u0648\\u0632 \\u0644\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0627\\u0644\\u0633\\u062d\\u0628 \\u0641\\u064a \\u0627\\u064a \\u0648\\u0642\\u062a\\u061b \\u0627\\u0644\\u0627\\u0639\\u062a\\u0645\\u0627\\u062f \\u0639\\u0644\\u0649 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0645\\u0634\\u0631\\u0648\\u0639 \\u062d\\u062a\\u0649 \\u062a\\u0627\\u0631\\u064a\\u062e \\u0633\\u0631\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0633\\u062d\\u0628 \\u0641\\u0642\\u0637. \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0627\\u0644\\u0644\\u0627\\u062d\\u0642 \\u064a\\u062d\\u0644 \\u0645\\u062d\\u0644 \\u0627\\u0644\\u0633\\u0627\\u0628\\u0642 \\u0645\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e\\u0647. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n## 9. \\u0639\\u0645\\u0644\\u064a\\u0629 \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645\\n\\n\\u062a\\u0642\\u0628\\u0644 \\u0627\\u0644\\u0637\\u0644\\u0628\\u0627\\u062a \\u062d\\u0635\\u0631\\u0627 \\u0639\\u0628\\u0631 \\u0645\\u0646\\u0635\\u0629 \\u0627\\u0645\\u0627\\u0631\\u0627\\u062a \\u062a\\u0627\\u0643\\u0633. [AE-PRIVATE-CLARIFICATIONS#p18:L1-L2] \\u064a\\u0635\\u062f\\u0631 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d \\u0628\\u0630\\u0627\\u062a \\u0644\\u063a\\u0629 \\u0627\\u0644\\u0637\\u0644\\u0628\\u061b \\u0627\\u062e\\u062a\\u064a\\u0627\\u0631 \\u0627\\u0644\\u0644\\u063a\\u0629 \\u0642\\u0628\\u0644 \\u0627\\u0644\\u0628\\u062f\\u0621 \\u0627\\u0644\\u0632\\u0627\\u0645\\u064a. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] [AE-PRIVATE-CLARIFICATIONS#p20:L8-L10]\\n\\n\\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f\\u0627\\u062a: \\u062e\\u0637\\u0627\\u0628 \\u062a\\u0648\\u0636\\u064a\\u062d\\u064a (\\u0627\\u0644\\u062d\\u0642\\u0627\\u0626\\u0642 \\u0648\\u0627\\u0644\\u0627\\u0633\\u062a\\u0641\\u0633\\u0627\\u0631 \\u0627\\u0644\\u0641\\u0646\\u064a \\u0648\\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639\\u0627\\u062a \\u0648\\u0631\\u0627\\u064a \\u0627\\u0644\\u0645\\u0642\\u062f\\u0645 \\u0648\\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644\\u0629) + \\u0627\\u062f\\u0644\\u0629 \\u0645\\u0633\\u062a\\u0646\\u062f\\u064a\\u0629 + \\u0627\\u064a \\u0645\\u0634\\u0648\\u0631\\u0629 \\u0636\\u0631\\u064a\\u0628\\u064a\\u0629. \\u0639\\u0646\\u062f \\u062a\\u0639\\u062f\\u062f \\u0627\\u0644\\u0636\\u0631\\u0627\\u0626\\u0628 \\u064a\\u0642\\u062f\\u0645 \\u0645\\u0627 \\u0633\\u0628\\u0642 \\u0644\\u0643\\u0644 \\u0646\\u0648\\u0639. [AE-PRIVATE-CLARIFICATIONS#p18:L17-L24]\\n\\n\\u0635\\u064a\\u063a \\u0645\\u0642\\u0628\\u0648\\u0644\\u0629: Excel \\u0648JPEG \\u0648JPG \\u0648PDF \\u0648PNG. \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u0642\\u0635\\u0649 \\u0644\\u062d\\u062c\\u0645 \\u0627\\u0644\\u0645\\u0644\\u0641: 5 \\u0645\\u064a\\u062c\\u0627\\u0628\\u0627\\u064a\\u062a. [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n\\n\\u0645\\u0647\\u0644\\u0629 \\u0627\\u0644\\u0645\\u0633\\u0648\\u062f\\u0629: 40 \\u064a\\u0648\\u0645 \\u0639\\u0645\\u0644 \\u0648\\u0625\\u0644\\u0627 \\u064a\\u063a\\u0644\\u0642 \\u0627\\u0644\\u0637\\u0644\\u0628. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\u0627\\u0644\\u0637\\u0644\\u0628\\u0627\\u062a \\u0628\\u0639\\u062f 3:00 \\u0645\\u0633\\u0627\\u0621 \\u062a\\u0639\\u0627\\u0645\\u0644 \\u0643\\u0627\\u0646\\u0647\\u0627 \\u0627\\u0633\\u062a\\u0644\\u0645\\u062a \\u0641\\u064a \\u064a\\u0648\\u0645 \\u0627\\u0644\\u0639\\u0645\\u0644 \\u0627\\u0644\\u062a\\u0627\\u0644\\u064a. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n## 10. \\u0645\\u0647\\u0644 \\u0627\\u0644\\u0631\\u062f \\u0648\\u0627\\u0644\\u0627\\u0635\\u062f\\u0627\\u0631\\n\\u0627\\u0635\\u062f\\u0627\\u0631 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d: 60 \\u064a\\u0648\\u0645 \\u0639\\u0645\\u0644 \\u0645\\u0646 \\u062a\\u0627\\u0631\\u064a\\u062e \\u0627\\u0633\\u062a\\u0644\\u0627\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0627\\u0648 \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u0627\\u0636\\u0627\\u0641\\u064a\\u0629 (\\u0642\\u062f \\u062a\\u0645\\u062a\\u062f \\u0641\\u064a \\u0627\\u0644\\u0645\\u0633\\u0627\\u0626\\u0644 \\u0627\\u0644\\u0645\\u0639\\u0642\\u062f\\u0629). \\u0631\\u062f \\u0645\\u0642\\u062f\\u0645 \\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0644\\u0649 \\u0637\\u0644\\u0628 \\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0636\\u0627\\u0641\\u064a\\u0629: 40 \\u064a\\u0648\\u0645 \\u0639\\u0645\\u0644 (\\u0639\\u062f\\u0645 \\u0627\\u0644\\u0631\\u062f \\u064a\\u0624\\u062f\\u064a \\u0627\\u0644\\u0649 \\u0627\\u0644\\u0631\\u0641\\u0636 \\u0627\\u0644\\u062d\\u062a\\u0645\\u064a). [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n## 11. \\u0627\\u0644\\u0627\\u062e\\u0637\\u0627\\u0621 \\u0627\\u0644\\u0634\\u0627\\u0626\\u0639\\u0629\\n1. \\u0643\\u064a\\u0627\\u0646 \\u0639\\u0636\\u0648 \\u064a\\u062a\\u0642\\u062f\\u0645 \\u0628\\u0646\\u0641\\u0633\\u0647 \\u0631\\u063a\\u0645 \\u062a\\u0639\\u064a\\u064a\\u0646 \\u0643\\u064a\\u0627\\u0646 \\u0645\\u0628\\u0644\\u063a \\u0645\\u0639\\u064a\\u0646 \\u0645\\u062d\\u0644\\u064a. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\\n2. \\u0627\\u0633\\u062a\\u062e\\u062f\\u0627\\u0645 \\u062d\\u0633\\u0627\\u0628 \\u0627\\u0648 \\u0631\\u0642\\u0645 \\u062a\\u0633\\u062c\\u064a\\u0644 \\u063a\\u064a\\u0631 \\u0627\\u0644\\u0645\\u062e\\u0635\\u0635 \\u0644\\u0644\\u0643\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0645\\u0639\\u064a\\u0646 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n3. \\u062a\\u0642\\u062f\\u064a\\u0645 \\u0637\\u0644\\u0628 \\u0641\\u064a \\u062c\\u0648\\u0627\\u0646\\u0628 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u063a\\u064a\\u0631 \\u0627\\u0644\\u062a\\u0633\\u062c\\u064a\\u0644 \\u0642\\u0628\\u0644 \\u0635\\u062f\\u0648\\u0631 \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n4. \\u062a\\u0642\\u062f\\u064a\\u0645 \\u0628\\u0627\\u0633\\u0645 \\u0634\\u062e\\u0635 \\u0637\\u0628\\u064a\\u0639\\u064a \\u0648\\u0627\\u0644\\u0637\\u0644\\u0628 \\u0639\\u0646 \\u0634\\u062e\\u0635 \\u0627\\u0639\\u062a\\u0628\\u0627\\u0631\\u064a. [AE-PRIVATE-CLARIFICATIONS#p23:L4-L4]\\n5. \\u062a\\u0642\\u062f\\u064a\\u0645 \\u0645\\u0646 \\u0645\\u0633\\u062a\\u0634\\u0627\\u0631 \\u0636\\u0631\\u064a\\u0628\\u064a \\u063a\\u064a\\u0631 \\u0645\\u0633\\u062c\\u0644 \\u0643\\u0648\\u0643\\u064a\\u0644. [AE-PRIVATE-CLARIFICATIONS#p23:L9-L9]\\n6. \\u0639\\u062f\\u0645 \\u0627\\u0633\\u062a\\u0643\\u0645\\u0627\\u0644 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0627\\u0648 \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u062e\\u0637\\u0627\\u0628 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\u064a. [AE-PRIVATE-CLARIFICATIONS#p23:L10-L12]\\n7. \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u062a\\u062d\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0641\\u0646\\u064a \\u0648\\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644\\u0629. [AE-PRIVATE-CLARIFICATIONS#p23:L15-L15]\\n8. \\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0645\\u062a\\u0636\\u0627\\u0631\\u0628\\u0629 \\u0628\\u064a\\u0646 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0648\\u0627\\u0644\\u062e\\u0637\\u0627\\u0628 \\u0648\\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f\\u0627\\u062a. [AE-PRIVATE-CLARIFICATIONS#p23:L13-L14]\\n9. \\u0627\\u0644\\u0627\\u0633\\u062a\\u0646\\u0627\\u062f \\u0644\\u0642\\u0648\\u0627\\u0646\\u064a\\u0646 \\u0636\\u0631\\u064a\\u0628\\u064a\\u0629 \\u063a\\u064a\\u0631 \\u0627\\u062a\\u062d\\u0627\\u062f\\u064a\\u0629. [AE-PRIVATE-CLARIFICATIONS#p23:L16-L17]\\n10. \\u0627\\u0644\\u062a\\u0642\\u062f\\u064a\\u0645 \\u0641\\u064a \\u0645\\u0633\\u0627\\u0626\\u0644 \\u0633\\u0628\\u0642 \\u062a\\u0648\\u0636\\u064a\\u062d\\u0647\\u0627 \\u0644\\u0644\\u0645\\u0642\\u062f\\u0645 \\u0630\\u0627\\u062a\\u0647. [AE-PRIVATE-CLARIFICATIONS#p23:L21-L22]\\n\\n## 12. \\u0647\\u064a\\u0643\\u0644 \\u0627\\u0644\\u062e\\u0637\\u0627\\u0628 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\u064a\\n1. \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u0627\\u0633\\u0627\\u0633\\u064a\\u0629: \\u0648\\u0635\\u0641 \\u0643\\u0627\\u0645\\u0644 \\u0644\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629. [AE-PRIVATE-CLARIFICATIONS#p24:L4-L11]\\n2. \\u0627\\u0644\\u0637\\u0644\\u0628: \\u0633\\u0624\\u0627\\u0644 \\u0648\\u0627\\u0636\\u062d \\u0645\\u0631\\u0642\\u0645\\u061b \\u0627\\u0630\\u0627 \\u062a\\u0639\\u0627\\u0631\\u0636 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c \\u0645\\u0639 \\u0627\\u0644\\u062e\\u0637\\u0627\\u0628 \\u062a\\u0639\\u062a\\u0645\\u062f \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0627\\u0644\\u0646\\u0645\\u0648\\u0630\\u062c. [AE-PRIVATE-CLARIFICATIONS#p24:L12-L18]\\n3. \\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639\\u0627\\u062a \\u0648\\u0627\\u0644\\u0627\\u0631\\u0634\\u0627\\u062f\\u0627\\u062a: \\u0645\\u0648\\u0627\\u062f \\u0645\\u062d\\u062f\\u062f\\u0629 \\u0645\\u0646 \\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649 \\u0645\\u0639 \\u0627\\u0644\\u0627\\u0634\\u0627\\u0631\\u0629 \\u0644\\u0627\\u062f\\u0644\\u0629 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629. [AE-PRIVATE-CLARIFICATIONS#p24:L19-L23]\\n4. \\u0627\\u0644\\u062a\\u062d\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0641\\u0646\\u064a: \\u062a\\u062d\\u0644\\u064a\\u0644 \\u0645\\u0641\\u0635\\u0644 \\u0648\\u0627\\u0633\\u062a\\u0646\\u062a\\u0627\\u062c \\u0635\\u0631\\u064a\\u062d. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. \\u0627\\u0644\\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644\\u0629: \\u062a\\u062d\\u0644\\u064a\\u0644 \\u0627\\u0644\\u0628\\u062f\\u064a\\u0644 \\u0648\\u0634\\u0631\\u062d \\u0633\\u0628\\u0628 \\u0643\\u0648\\u0646\\u0647 \\u0627\\u0642\\u0644 \\u0645\\u0644\\u0627\\u0621\\u0645\\u0629\\u061b \\u063a\\u064a\\u0627\\u0628\\u0647 \\u064a\\u0634\\u064a\\u0631 \\u0627\\u0644\\u0649 \\u063a\\u064a\\u0627\\u0628 \\u0627\\u0644\\u0634\\u0643 \\u0627\\u0644\\u062d\\u0642\\u064a\\u0642\\u064a. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n## 13. \\u0627\\u0644\\u0645\\u0639\\u0644\\u0648\\u0645\\u0627\\u062a \\u0627\\u0644\\u0645\\u062c\\u0647\\u0648\\u0644\\u0629\\napplicant_identity = null: \\u0627\\u0644\\u0648\\u062b\\u064a\\u0642\\u0629 \\u062a\\u062d\\u062f\\u062f \\u0641\\u0626\\u0627\\u062a \\u0627\\u0644\\u0645\\u0642\\u062f\\u0645\\u064a\\u0646 \\u0644\\u0643\\u0646 \\u0644\\u0627 \\u062a\\u0641\\u0635\\u0644 \\u0622\\u0644\\u064a\\u0629 \\u0627\\u062b\\u0628\\u0627\\u062a \\u0647\\u0648\\u064a\\u0629 \\u0627\\u0644\\u0643\\u064a\\u0627\\u0646 \\u0627\\u0644\\u0645\\u0628\\u0644\\u063a \\u0627\\u0644\\u0645\\u0639\\u064a\\u0646 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a.\\ntax_group_membership = null: \\u0644\\u0627 \\u062a\\u062d\\u062f\\u062f \\u0643\\u064a\\u0641\\u064a\\u0629 \\u0627\\u062b\\u0628\\u0627\\u062a \\u0639\\u0636\\u0648\\u064a\\u0629 \\u0645\\u062c\\u0645\\u0648\\u0639\\u0629 \\u0627\\u0644\\u0645\\u0624\\u0633\\u0633\\u0627\\u062a \\u0645\\u062a\\u0639\\u062f\\u062f\\u0629 \\u0627\\u0644\\u062c\\u0646\\u0633\\u064a\\u0627\\u062a.\\ndesignated_entity = null: \\u0627\\u0644\\u062a\\u0639\\u0631\\u064a\\u0641 \\u0648\\u0627\\u0631\\u062f [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15] \\u0644\\u0643\\u0646 \\u0622\\u0644\\u064a\\u0629 \\u0627\\u0644\\u062a\\u0639\\u064a\\u064a\\u0646 \\u062a\\u0639\\u0648\\u062f \\u0627\\u0644\\u0649 \\u0642\\u0631\\u0627\\u0631 \\u0645\\u062c\\u0644\\u0633 \\u0627\\u0644\\u0648\\u0632\\u0631\\u0627\\u0621 142/2024 \\u0644\\u0627 \\u0627\\u0644\\u0649 \\u0647\\u0630\\u0647 \\u0627\\u0644\\u0648\\u062b\\u064a\\u0642\\u0629\\u061b \\u0644\\u0627 \\u062a\\u0648\\u062c\\u062f \\u0628\\u064a\\u0627\\u0646\\u0627\\u062a \\u0643\\u064a\\u0627\\u0646.\\nfacts_and_documents = null: \\u0644\\u0627 \\u062a\\u0648\\u062c\\u062f \\u0642\\u0648\\u0627\\u0626\\u0645 \\u062d\\u0635\\u0631\\u064a\\u0629 \\u0644\\u0644\\u0648\\u0642\\u0627\\u0626\\u0639 \\u0648\\u0627\\u0644\\u0645\\u0633\\u062a\\u0646\\u062f\\u0627\\u062a \\u0644\\u0643\\u0644 \\u0645\\u0639\\u0627\\u0645\\u0644\\u0629 \\u0645\\u0646 \\u0645\\u0639\\u0627\\u0645\\u0644\\u0627\\u062a \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629.\\nlater_scope_announcement = null: \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 \\u0645\\u0646\\u062a\\u0638\\u0631 \\u0641\\u064a \\u0627\\u0644\\u0631\\u0628\\u0639 \\u0627\\u0644\\u0631\\u0627\\u0628\\u0639 2026 [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] \\u0644\\u0643\\u0646 \\u0644\\u0627 \\u064a\\u0645\\u0643\\u0646 \\u0627\\u0644\\u0627\\u0633\\u062a\\u0646\\u062a\\u0627\\u062c \\u0627\\u0646 \\u0627\\u0644\\u0627\\u0639\\u0644\\u0627\\u0646 \\u0642\\u062f \\u0635\\u062f\\u0631\\u061b \\u0644\\u0645 \\u064a\\u0642\\u062f\\u0645 \\u0627\\u0639\\u0644\\u0627\\u0646 \\u0627\\u062d\\u062f\\u062b.\\n\\n## 14. \\u0627\\u0644\\u0645\\u0631\\u0627\\u062c\\u0639 \\u0627\\u0644\\u062a\\u0634\\u0631\\u064a\\u0639\\u064a\\u0629\\n- \\u0642\\u0627\\u0646\\u0648\\u0646 \\u0627\\u0644\\u0627\\u062c\\u0631\\u0627\\u0621\\u0627\\u062a \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u064a\\u0629: \\u0645\\u0631\\u0633\\u0648\\u0645 \\u0628\\u0642\\u0627\\u0646\\u0648\\u0646 \\u0627\\u062a\\u062d\\u0627\\u062f\\u064a \\u0631\\u0642\\u0645 28 \\u0644\\u0633\\u0646\\u0629 2022\\n- \\u0642\\u0627\\u0646\\u0648\\u0646 \\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u0634\\u0631\\u0643\\u0627\\u062a: \\u0645\\u0631\\u0633\\u0648\\u0645 \\u0628\\u0642\\u0627\\u0646\\u0648\\u0646 \\u0627\\u062a\\u062d\\u0627\\u062f\\u064a \\u0631\\u0642\\u0645 47 \\u0644\\u0633\\u0646\\u0629 2022\\n- \\u0642\\u0631\\u0627\\u0631 \\u0645\\u062c\\u0644\\u0633 \\u0627\\u0644\\u0648\\u0632\\u0631\\u0627\\u0621 \\u0631\\u0642\\u0645 142 \\u0644\\u0633\\u0646\\u0629 2024 (\\u0641\\u0631\\u0636 \\u0627\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629)\\n- \\u062a\\u0634\\u0631\\u064a\\u0639 \\u0627\\u0644\\u062d\\u062f \\u0627\\u0644\\u0627\\u062f\\u0646\\u0649 \\u0644\\u0644\\u0636\\u0631\\u064a\\u0628\\u0629 \\u0627\\u0644\\u062a\\u0643\\u0645\\u064a\\u0644\\u064a\\u0629 \\u0627\\u0644\\u0645\\u062d\\u0644\\u064a\\u0629 \\u0627\\u0644\\u0645\\u0624\\u0647\\u0644\\u0629 \\u0627\\u0644\\u0645\\u0631\\u0641\\u0642 \\u0628\\u0627\\u0644\\u0642\\u0631\\u0627\\u0631 142/2024\\n- \\u0642\\u0631\\u0627\\u0631 \\u0645\\u062c\\u0644\\u0633 \\u0627\\u0644\\u0648\\u0632\\u0631\\u0627\\u0621 \\u0631\\u0642\\u0645 65 \\u0644\\u0633\\u0646\\u0629 2020 (\\u0631\\u0633\\u0648\\u0645 \\u0627\\u0644\\u062e\\u062f\\u0645\\u0627\\u062a)\\n- \\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0631\\u0642\\u0645 5 \\u0644\\u0633\\u0646\\u0629 2021 \\u0627\\u0644\\u0645\\u062d\\u062f\\u062b \\u0628\\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0631\\u0642\\u0645 2 \\u0644\\u0633\\u0646\\u0629 2026\\n- \\u0642\\u0631\\u0627\\u0631 \\u0627\\u0644\\u0647\\u064a\\u0626\\u0629 \\u0631\\u0642\\u0645 5 \\u0644\\u0633\\u0646\\u0629 2024 (\\u0631\\u062f \\u0631\\u0633\\u0648\\u0645 \\u0627\\u0644\\u062a\\u0648\\u0636\\u064a\\u062d\\u0627\\u062a)\\n[AE-PRIVATE-CLARIFICATIONS#p7:L1-L18]\\n\\n---\\n\\u0647\\u0630\\u0627 \\u0627\\u0644\\u062f\\u0644\\u064a\\u0644 \\u063a\\u064a\\u0631 \\u0645\\u0644\\u0632\\u0645 \\u0642\\u0627\\u0646\\u0648\\u0646\\u0627 \\u0648\\u0644\\u0627 \\u064a\\u0639\\u062f \\u0645\\u0634\\u0648\\u0631\\u0629 \\u0642\\u0627\\u0646\\u0648\\u0646\\u064a\\u0629 \\u0627\\u0648 \\u0636\\u0631\\u064a\\u0628\\u064a\\u0629. \\u0645\\u0633\\u062a\\u0646\\u062f \\u0627\\u0644\\u0649 TPGPC1 \\u064a\\u0648\\u0644\\u064a\\u0648 2026.\\n\", \"name\": \"guide.md\"}\n],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_CCxRgIuDMfQFUKDysagcF6",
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
          "toolUseId": "tooluse_CCxRgIuDMfQFUKDysagcF6",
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
  "number": 51,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 181787,
    "output_tokens": 414,
    "total_tokens": 182201,
    "provider_total_tokens": 182201,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 155301,
    "cache_write_input_tokens": 26485
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.148221224999361
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الإصدار 4 يحتوي على guide.md. أحتاج لتحديث result.json أيضاً في نفس الحزمة. المشكلة أن دمج ملفين مع محتوى Unicode المشفّر يُعطي خطأ. أحاول بنموذج مختلف لـ result.json محدث وحده في الإصدار الجديد."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 4,
              "request_id": "result-json-v3",
              "texts": [
                {
                  "content": "{\"scope\":\"top_up_tax\",\"single_tax_fee_aed\":1500,\"multi_tax_fee_aed\":2250,\"partial_refund_aed\":750,\"draft_deadline_workdays\":40,\"information_reply_workdays\":40,\"response_workdays\":60,\"withdrawal_refund_window_workdays\":2,\"upload_limit_mb\":5,\"request_language_controls_answer\":true,\"unknown_inputs\":{\"applicant_identity\":null,\"tax_group_membership\":null,\"designated_entity\":null,\"facts_and_documents\":null,\"later_scope_announcement\":null}}\n",
                  "name": "result.json"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_JzQF10LacSZy9eyBV7PxGC",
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
        "inputTokens": 26485,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 155301,
    "cacheReadInputTokens": 155301,
    "cacheWriteInputTokenCount": 26485,
    "cacheWriteInputTokens": 26485,
    "inputTokens": 1,
    "outputTokens": 414,
    "serverToolUsage": {},
    "totalTokens": 182201
  },
  "metrics": {
    "latencyMs": 5600
  }
}
```

### Model text, verbatim

الإصدار 4 يحتوي على guide.md. أحتاج لتحديث result.json أيضاً في نفس الحزمة. المشكلة أن دمج ملفين مع محتوى Unicode المشفّر يُعطي خطأ. أحاول بنموذج مختلف لـ result.json محدث وحده في الإصدار الجديد.
## Recorded episode outcome

```json
{
  "termination": "budget_exhausted",
  "usage": {
    "tool_calls": 50,
    "agent_steps": 59,
    "user_turns": 1,
    "input_tokens": 3077729,
    "output_tokens": 103371,
    "total_tokens": 3181100,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 51,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 3077729,
      "output_tokens": 103371,
      "total_tokens": 3181100
    },
    "bedrock_usage": {
      "uncached_input_tokens": 55,
      "cache_read_input_tokens": 2895888,
      "cache_write_input_tokens": 181786,
      "output_tokens": 103371
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 55,
      "cache_read_input_tokens": 2895888,
      "cache_write_input_tokens": 181786,
      "output_tokens": 103371
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 21 bytes; SHA-256 `9c5dab78019e3d649044e451793881392c2d90fbb0e4ccbd0768df892816625c`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 438 bytes; SHA-256 `aae4356923a625b2af735bc7c3200070a4290e9ebcc5dcb4a1fe5b254ae7863b`.

- [bundle/revision-3/guide.md](artifacts/bundle/revision-3/guide.md) — 13 bytes; SHA-256 `a26164bbe11320d06ba18397781acb9deae49b040851cacd9bdbce4f3550447a`.

- [bundle/revision-4/guide.md](artifacts/bundle/revision-4/guide.md) — 16601 bytes; SHA-256 `0f4c75dee913d7824e8e8ae85ca3717596a998aa1638705e6e2c17cdcd9f6e68`.
