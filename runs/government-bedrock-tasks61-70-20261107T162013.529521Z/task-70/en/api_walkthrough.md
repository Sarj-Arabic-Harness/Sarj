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
  "elapsed_seconds": 1.4734508510000524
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
            "toolUseId": "tooluse_TAL8XG6J5jVUXBE355iuUs",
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
    "latencyMs": 1030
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
          "toolUseId": "tooluse_TAL8XG6J5jVUXBE355iuUs",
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
          "toolUseId": "tooluse_TAL8XG6J5jVUXBE355iuUs",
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
    "output_tokens": 71,
    "total_tokens": 9057,
    "provider_total_tokens": 9057,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8674,
    "cache_write_input_tokens": 311
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6573521440004697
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
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_6nEaRajNvlrUCLj4WSV23y",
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
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 9057
  },
  "metrics": {
    "latencyMs": 1215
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
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_6nEaRajNvlrUCLj4WSV23y",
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
          "toolUseId": "tooluse_6nEaRajNvlrUCLj4WSV23y",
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
    "input_tokens": 9546,
    "output_tokens": 71,
    "total_tokens": 9617,
    "provider_total_tokens": 9617,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8985,
    "cache_write_input_tokens": 560
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.58409477800069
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
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_CCzmRWxf1MO3MbAvji8IIh",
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
        "inputTokens": 560,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8985,
    "cacheReadInputTokens": 8985,
    "cacheWriteInputTokenCount": 560,
    "cacheWriteInputTokens": 560,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 9617
  },
  "metrics": {
    "latencyMs": 1118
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
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_CCzmRWxf1MO3MbAvji8IIh",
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
          "toolUseId": "tooluse_CCzmRWxf1MO3MbAvji8IIh",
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
    "input_tokens": 10947,
    "output_tokens": 71,
    "total_tokens": 11018,
    "provider_total_tokens": 11018,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9545,
    "cache_write_input_tokens": 1401
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.401822890999938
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
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_RZx8f6SaSEcTFrQQltTPoM",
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
        "inputTokens": 1401,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9545,
    "cacheReadInputTokens": 9545,
    "cacheWriteInputTokenCount": 1401,
    "cacheWriteInputTokens": 1401,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 11018
  },
  "metrics": {
    "latencyMs": 3042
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
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_RZx8f6SaSEcTFrQQltTPoM",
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
          "toolUseId": "tooluse_RZx8f6SaSEcTFrQQltTPoM",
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
    "input_tokens": 11705,
    "output_tokens": 71,
    "total_tokens": 11776,
    "provider_total_tokens": 11776,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10946,
    "cache_write_input_tokens": 758
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.811717652999505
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
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_l9sckBczGS3jw2MZJbjF7W",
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
        "inputTokens": 758,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10946,
    "cacheReadInputTokens": 10946,
    "cacheWriteInputTokenCount": 758,
    "cacheWriteInputTokens": 758,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 11776
  },
  "metrics": {
    "latencyMs": 1393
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
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_l9sckBczGS3jw2MZJbjF7W",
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
          "toolUseId": "tooluse_l9sckBczGS3jw2MZJbjF7W",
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
    "input_tokens": 13391,
    "output_tokens": 71,
    "total_tokens": 13462,
    "provider_total_tokens": 13462,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11704,
    "cache_write_input_tokens": 1686
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6964216759997726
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
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_S6srwwUB9EdbATP3U78DDX",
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
        "inputTokens": 1686,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11704,
    "cacheReadInputTokens": 11704,
    "cacheWriteInputTokenCount": 1686,
    "cacheWriteInputTokens": 1686,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 13462
  },
  "metrics": {
    "latencyMs": 1245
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
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_S6srwwUB9EdbATP3U78DDX",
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
          "toolUseId": "tooluse_S6srwwUB9EdbATP3U78DDX",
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
    "input_tokens": 14603,
    "output_tokens": 71,
    "total_tokens": 14674,
    "provider_total_tokens": 14674,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13390,
    "cache_write_input_tokens": 1212
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4124506210000618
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
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_dShXTp413V97XGqsEYphmP",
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
        "inputTokens": 1212,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13390,
    "cacheReadInputTokens": 13390,
    "cacheWriteInputTokenCount": 1212,
    "cacheWriteInputTokens": 1212,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 14674
  },
  "metrics": {
    "latencyMs": 1011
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
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_dShXTp413V97XGqsEYphmP",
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
          "toolUseId": "tooluse_dShXTp413V97XGqsEYphmP",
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
    "input_tokens": 16236,
    "output_tokens": 71,
    "total_tokens": 16307,
    "provider_total_tokens": 16307,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14602,
    "cache_write_input_tokens": 1633
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4915699490002226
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
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_o7aQ3HPjSDWyXyC1HggDCz",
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
        "inputTokens": 1633,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14602,
    "cacheReadInputTokens": 14602,
    "cacheWriteInputTokenCount": 1633,
    "cacheWriteInputTokens": 1633,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 16307
  },
  "metrics": {
    "latencyMs": 1073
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
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_o7aQ3HPjSDWyXyC1HggDCz",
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
          "toolUseId": "tooluse_o7aQ3HPjSDWyXyC1HggDCz",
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
    "input_tokens": 18025,
    "output_tokens": 71,
    "total_tokens": 18096,
    "provider_total_tokens": 18096,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16235,
    "cache_write_input_tokens": 1789
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4840577780005333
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
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_CMBh654FPcGn4EmU3g4VCJ",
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
        "inputTokens": 1789,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16235,
    "cacheReadInputTokens": 16235,
    "cacheWriteInputTokenCount": 1789,
    "cacheWriteInputTokens": 1789,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 18096
  },
  "metrics": {
    "latencyMs": 1010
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
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_CMBh654FPcGn4EmU3g4VCJ",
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
          "toolUseId": "tooluse_CMBh654FPcGn4EmU3g4VCJ",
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
    "input_tokens": 20088,
    "output_tokens": 71,
    "total_tokens": 20159,
    "provider_total_tokens": 20159,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18024,
    "cache_write_input_tokens": 2063
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3769228940000175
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
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_ISBRIu6OK0ZLvmwuKPMxb8",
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
        "inputTokens": 2063,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18024,
    "cacheReadInputTokens": 18024,
    "cacheWriteInputTokenCount": 2063,
    "cacheWriteInputTokens": 2063,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 20159
  },
  "metrics": {
    "latencyMs": 1071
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
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_ISBRIu6OK0ZLvmwuKPMxb8",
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
          "toolUseId": "tooluse_ISBRIu6OK0ZLvmwuKPMxb8",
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
    "input_tokens": 21031,
    "output_tokens": 71,
    "total_tokens": 21102,
    "provider_total_tokens": 21102,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20087,
    "cache_write_input_tokens": 943
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4436046600003465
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
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_pbp75anFyO6q6bu4xD2Mgp",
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
    "cacheReadInputTokenCount": 20087,
    "cacheReadInputTokens": 20087,
    "cacheWriteInputTokenCount": 943,
    "cacheWriteInputTokens": 943,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 21102
  },
  "metrics": {
    "latencyMs": 1023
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
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_pbp75anFyO6q6bu4xD2Mgp",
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
          "toolUseId": "tooluse_pbp75anFyO6q6bu4xD2Mgp",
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
    "input_tokens": 23114,
    "output_tokens": 71,
    "total_tokens": 23185,
    "provider_total_tokens": 23185,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21030,
    "cache_write_input_tokens": 2083
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6188249639999412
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
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_F2PYvDWGaKel9SjrFpW3Z5",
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
        "inputTokens": 2083,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21030,
    "cacheReadInputTokens": 21030,
    "cacheWriteInputTokenCount": 2083,
    "cacheWriteInputTokens": 2083,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 23185
  },
  "metrics": {
    "latencyMs": 1171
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
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_F2PYvDWGaKel9SjrFpW3Z5",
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
          "toolUseId": "tooluse_F2PYvDWGaKel9SjrFpW3Z5",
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
    "input_tokens": 24992,
    "output_tokens": 71,
    "total_tokens": 25063,
    "provider_total_tokens": 25063,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23113,
    "cache_write_input_tokens": 1878
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4952571759995408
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
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_Wd6k6DeDLvGPTO4XTEzkyb",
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
        "inputTokens": 1878,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23113,
    "cacheReadInputTokens": 23113,
    "cacheWriteInputTokenCount": 1878,
    "cacheWriteInputTokens": 1878,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 25063
  },
  "metrics": {
    "latencyMs": 1042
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
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_Wd6k6DeDLvGPTO4XTEzkyb",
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
          "toolUseId": "tooluse_Wd6k6DeDLvGPTO4XTEzkyb",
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
    "input_tokens": 26928,
    "output_tokens": 71,
    "total_tokens": 26999,
    "provider_total_tokens": 26999,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24991,
    "cache_write_input_tokens": 1936
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4287952980002956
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
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_FaBcnG6ZgHPJvLTTc5pUOM",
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
        "inputTokens": 1936,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24991,
    "cacheReadInputTokens": 24991,
    "cacheWriteInputTokenCount": 1936,
    "cacheWriteInputTokens": 1936,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 26999
  },
  "metrics": {
    "latencyMs": 996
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
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_FaBcnG6ZgHPJvLTTc5pUOM",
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
          "toolUseId": "tooluse_FaBcnG6ZgHPJvLTTc5pUOM",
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
    "input_tokens": 29123,
    "output_tokens": 71,
    "total_tokens": 29194,
    "provider_total_tokens": 29194,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26927,
    "cache_write_input_tokens": 2195
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8251093170001695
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
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_AQx5bP6R6OR6PwmJ3QQMVf",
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
        "inputTokens": 2195,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26927,
    "cacheReadInputTokens": 26927,
    "cacheWriteInputTokenCount": 2195,
    "cacheWriteInputTokens": 2195,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 29194
  },
  "metrics": {
    "latencyMs": 1387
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
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_AQx5bP6R6OR6PwmJ3QQMVf",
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
          "toolUseId": "tooluse_AQx5bP6R6OR6PwmJ3QQMVf",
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
    "input_tokens": 31058,
    "output_tokens": 71,
    "total_tokens": 31129,
    "provider_total_tokens": 31129,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29122,
    "cache_write_input_tokens": 1935
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4141129289992023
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
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_WKpIKx8v0u0902HpEoURDt",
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
        "inputTokens": 1935,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29122,
    "cacheReadInputTokens": 29122,
    "cacheWriteInputTokenCount": 1935,
    "cacheWriteInputTokens": 1935,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 31129
  },
  "metrics": {
    "latencyMs": 973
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
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_WKpIKx8v0u0902HpEoURDt",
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
          "toolUseId": "tooluse_WKpIKx8v0u0902HpEoURDt",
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
    "input_tokens": 33188,
    "output_tokens": 71,
    "total_tokens": 33259,
    "provider_total_tokens": 33259,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31057,
    "cache_write_input_tokens": 2130
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6367542810003215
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
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_sU7v2CAhWVtN5nOTh8yyQY",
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
        "inputTokens": 2130,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31057,
    "cacheReadInputTokens": 31057,
    "cacheWriteInputTokenCount": 2130,
    "cacheWriteInputTokens": 2130,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 33259
  },
  "metrics": {
    "latencyMs": 1170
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
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_sU7v2CAhWVtN5nOTh8yyQY",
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
          "toolUseId": "tooluse_sU7v2CAhWVtN5nOTh8yyQY",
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
    "input_tokens": 35466,
    "output_tokens": 71,
    "total_tokens": 35537,
    "provider_total_tokens": 35537,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33187,
    "cache_write_input_tokens": 2278
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7251342800000202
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
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_EDSDhVr3joUeNdq4mJaGoM",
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
        "inputTokens": 2278,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33187,
    "cacheReadInputTokens": 33187,
    "cacheWriteInputTokenCount": 2278,
    "cacheWriteInputTokens": 2278,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 35537
  },
  "metrics": {
    "latencyMs": 1293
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
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_EDSDhVr3joUeNdq4mJaGoM",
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
          "toolUseId": "tooluse_EDSDhVr3joUeNdq4mJaGoM",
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
    "input_tokens": 36506,
    "output_tokens": 71,
    "total_tokens": 36577,
    "provider_total_tokens": 36577,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35465,
    "cache_write_input_tokens": 1040
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5478631269998004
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
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_lKopq9JXE5LWi30aSH1SM7",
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
        "inputTokens": 1040,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35465,
    "cacheReadInputTokens": 35465,
    "cacheWriteInputTokenCount": 1040,
    "cacheWriteInputTokens": 1040,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 36577
  },
  "metrics": {
    "latencyMs": 1072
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
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_lKopq9JXE5LWi30aSH1SM7",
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
          "toolUseId": "tooluse_lKopq9JXE5LWi30aSH1SM7",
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
    "input_tokens": 38590,
    "output_tokens": 71,
    "total_tokens": 38661,
    "provider_total_tokens": 38661,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36505,
    "cache_write_input_tokens": 2084
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4953371340006925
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
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_AZoC03CxmlvBX0Euof4b9z",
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
        "inputTokens": 2084,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36505,
    "cacheReadInputTokens": 36505,
    "cacheWriteInputTokenCount": 2084,
    "cacheWriteInputTokens": 2084,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 38661
  },
  "metrics": {
    "latencyMs": 1055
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
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_AZoC03CxmlvBX0Euof4b9z",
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
          "toolUseId": "tooluse_AZoC03CxmlvBX0Euof4b9z",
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
    "input_tokens": 40455,
    "output_tokens": 71,
    "total_tokens": 40526,
    "provider_total_tokens": 40526,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38589,
    "cache_write_input_tokens": 1865
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.402635053999802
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
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_PUbojRVXKfymTxgxtAiD8v",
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
        "inputTokens": 1865,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38589,
    "cacheReadInputTokens": 38589,
    "cacheWriteInputTokenCount": 1865,
    "cacheWriteInputTokens": 1865,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 40526
  },
  "metrics": {
    "latencyMs": 962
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
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_PUbojRVXKfymTxgxtAiD8v",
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
          "toolUseId": "tooluse_PUbojRVXKfymTxgxtAiD8v",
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
    "input_tokens": 41885,
    "output_tokens": 71,
    "total_tokens": 41956,
    "provider_total_tokens": 41956,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40454,
    "cache_write_input_tokens": 1430
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3979387460003636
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
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZNeAEo6k3YjkFLjxFdBWGp",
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
        "inputTokens": 1430,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40454,
    "cacheReadInputTokens": 40454,
    "cacheWriteInputTokenCount": 1430,
    "cacheWriteInputTokens": 1430,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 41956
  },
  "metrics": {
    "latencyMs": 977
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
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZNeAEo6k3YjkFLjxFdBWGp",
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
          "toolUseId": "tooluse_ZNeAEo6k3YjkFLjxFdBWGp",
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
    "input_tokens": 43894,
    "output_tokens": 71,
    "total_tokens": 43965,
    "provider_total_tokens": 43965,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41884,
    "cache_write_input_tokens": 2009
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4440244480001638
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
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_tdPqtGyLhi6H9yDmfJY5fq",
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
        "inputTokens": 2009,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41884,
    "cacheReadInputTokens": 41884,
    "cacheWriteInputTokenCount": 2009,
    "cacheWriteInputTokens": 2009,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 43965
  },
  "metrics": {
    "latencyMs": 1026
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
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_tdPqtGyLhi6H9yDmfJY5fq",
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
          "toolUseId": "tooluse_tdPqtGyLhi6H9yDmfJY5fq",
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
    "input_tokens": 45416,
    "output_tokens": 71,
    "total_tokens": 45487,
    "provider_total_tokens": 45487,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43893,
    "cache_write_input_tokens": 1522
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4611488569998983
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
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_HjYN9QSrmyTdwy9ywVhd3G",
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
        "inputTokens": 1522,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43893,
    "cacheReadInputTokens": 43893,
    "cacheWriteInputTokenCount": 1522,
    "cacheWriteInputTokens": 1522,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 45487
  },
  "metrics": {
    "latencyMs": 1034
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
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_HjYN9QSrmyTdwy9ywVhd3G",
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
          "toolUseId": "tooluse_HjYN9QSrmyTdwy9ywVhd3G",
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
    "input_tokens": 47441,
    "output_tokens": 71,
    "total_tokens": 47512,
    "provider_total_tokens": 47512,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45415,
    "cache_write_input_tokens": 2025
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4787489469999855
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
              "page": 24
            },
            "name": "read_document",
            "toolUseId": "tooluse_k2pFcln9oLb3iw0QOdAex8",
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
        "inputTokens": 2025,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45415,
    "cacheReadInputTokens": 45415,
    "cacheWriteInputTokenCount": 2025,
    "cacheWriteInputTokens": 2025,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 47512
  },
  "metrics": {
    "latencyMs": 1138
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
            "page": 24
          },
          "name": "read_document",
          "toolUseId": "tooluse_k2pFcln9oLb3iw0QOdAex8",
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
          "toolUseId": "tooluse_k2pFcln9oLb3iw0QOdAex8",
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
    "input_tokens": 49276,
    "output_tokens": 71,
    "total_tokens": 49347,
    "provider_total_tokens": 49347,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47440,
    "cache_write_input_tokens": 1835
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5380606419994365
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
              "page": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_UCXfxJ67gg9GAha17U41VW",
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
        "inputTokens": 1835,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47440,
    "cacheReadInputTokens": 47440,
    "cacheWriteInputTokenCount": 1835,
    "cacheWriteInputTokens": 1835,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 49347
  },
  "metrics": {
    "latencyMs": 1080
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
            "page": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_UCXfxJ67gg9GAha17U41VW",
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
          "toolUseId": "tooluse_UCXfxJ67gg9GAha17U41VW",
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
    "input_tokens": 50410,
    "output_tokens": 71,
    "total_tokens": 50481,
    "provider_total_tokens": 50481,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49275,
    "cache_write_input_tokens": 1134
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.525190708000082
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
              "page": 26
            },
            "name": "read_document",
            "toolUseId": "tooluse_HIA8CEqRSATWfHHNfITjU6",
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
        "inputTokens": 1134,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49275,
    "cacheReadInputTokens": 49275,
    "cacheWriteInputTokenCount": 1134,
    "cacheWriteInputTokens": 1134,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 50481
  },
  "metrics": {
    "latencyMs": 1059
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
            "page": 26
          },
          "name": "read_document",
          "toolUseId": "tooluse_HIA8CEqRSATWfHHNfITjU6",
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
          "toolUseId": "tooluse_HIA8CEqRSATWfHHNfITjU6",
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
    "input_tokens": 52097,
    "output_tokens": 9973,
    "total_tokens": 62070,
    "provider_total_tokens": 62070,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50409,
    "cache_write_input_tokens": 1687
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 97.41759474100036
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن جميع المعلومات اللازمة. سأقوم الآن بإنشاء الملفين وحفظهما معًا."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "uae-private-clarification-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم طلب التوضيح الضريبي الخاص في الإمارات العربية المتحدة\\n\\n> **المصدر الوحيد للمعلومات الواردة في هذا الدليل:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026، الهيئة الاتحادية للضرائب.  \\n> **تنبيه:** هذا الدليل لا يُعدّ نصًا ملزمًا قانونًا، ولا يُغني عن المشورة القانونية أو الضريبية. لا تشمله بيانات مجموعة أو معاملة حقيقية.\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقّع من المدير العام** (أو من ينوب عنه) يصدر عن الهيئة الاتحادية للضرائب (\"الهيئة\") ردًّا على طلب من شخص محدد بشأن المعاملة الضريبية لمعاملات محددة. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n**الطبيعة الجوهرية للتوضيح:**\\n- يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق. [AE-PRIVATE-CLARIFICATIONS#p8:L12-L14]\\n- ينطبق التوضيح على مقدم الطلب المحدد وعلى الأسئلة والحقائق المحددة ولنوع الضريبة المحدد فقط، **ولا يجوز لأي شخص آخر استخدامه**. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L18]\\n- **لا يُعدّ التوضيح قرارًا رسميًا** من الهيئة، وبالتالي لا يخضع لإجراءات تسوية النزاعات ولا يمكن طلب إعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\n---\\n\\n## 2. مَن يُقدِّم الطلب؟ — معايير الأهلية الشخصية\\n\\n### 2.1 القاعدة العامة\\nيجوز لأي شخص يسعى للحصول على توضيح بشأن مسألة ضريبية يحيط بها الشك أن يتقدم بطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L5]\\n\\n### 2.2 حالة مجموعة ضريبة القيمة المضافة ← التركيز الرئيسي\\n\\n**مَن يُقدِّم:** يُسمح **فقط للعضو الممثل** لمجموعة ضريبة القيمة المضافة بتقديم الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L6]\\n\\n**بأي حساب:** يجب تقديم الطلب من خلال **حساب المجموعة الضريبية على منصة إمارات تاكس، وباستخدام رقم تسجيلها الضريبي الخاص بالمجموعة**؛ لا يُسمح باستخدام حساب العضو الممثل الشخصي أو رقمه الضريبي الفردي أو حساب أي عضو آخر. [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n**قيد التقاطع بين المجموعات:** لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة أن يتقدم بطلب توضيح لضريبة الشركات نيابةً عن عضو في تلك المجموعة، **إلا إذا** كان الأشخاص أنفسهم جزءًا من ذات مجموعة ضريبة الشركات وكان مقدم الطلب هو الشركة الأم لتلك المجموعة أيضًا. [AE-PRIVATE-CLARIFICATIONS#p10:L11-L13]\\n\\n> **خطأ شائع:** تقديم الطلب من قِبَل أعضاء في المجموعة الضريبية غير العضو الممثل (بالنسبة لضريبة القيمة المضافة) باستخدام حساب إمارات تاكس ورقم التسجيل الضريبي الخاصين بالمجموعة الضريبية. [AE-PRIVATE-CLARIFICATIONS#p23:L5-L8]\\n\\n### 2.3 الوكلاء الضريبيون والممثلون القانونيون\\n- يجوز للوكيل الضريبي أو الممثل القانوني التقدم بالطلب **نيابةً** عن الشخص أو المجموعة الضريبية. [AE-PRIVATE-CLARIFICATIONS#p10:L20]\\n- يجب أن يكون الوكيل **مسجلًا لدى الهيئة لنوع الضريبة المحدد** الذي يتعلق به الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L21-L23]\\n- يجب ذكر اسم دافع الضريبة ورقم تسجيله الضريبي في الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L22-L23]\\n- **لن تُقبل** الطلبات المقدمة من مستشاري الضرائب أو أي شخص آخر ليس وكيلًا ضريبيًا أو ممثلًا قانونيًا. [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\\n\\n### 2.4 ضريبة القيمة المضافة والضريبة الانتقائية تحديدًا\\nدافعو هاتين الضريبتين مؤهلون للتقدم **بغض النظر عما إذا كان الشخص مسجلًا أم لا**، شريطة أن تكون المسألة مؤهلة. [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n---\\n\\n## 3. المسائل المؤهلة\\n\\nلكي تكون المسألة مؤهلة، يجب استيفاء **جميع** المتطلبات الآتية: [AE-PRIVATE-CLARIFICATIONS#p12:L2-L12]\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| نوع الضريبة | يتعلق بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة (لكن ليس الإعفاء منها) |\\n| التحديد | يشير بوضوح إلى نوع الضريبة ذات الصلة |\\n| الارتباط بالمقدِّم | يتعلق بالتشريعات كما تنطبق على حقائق دافع الضريبة مقدم الطلب (لا طرف ثالث) |\\n| الاكتمال | يتضمن جميع المعلومات ذات الصلة اللازمة لاتخاذ القرار |\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض وجوبي (يتعيّن الرفض)\\n\\n#### أ) مقدم الطلب غير مؤهل [AE-PRIVATE-CLARIFICATIONS#p12:L16-L25]\\n- شخص يمثّل مقدم الطلب دون تقديم إثبات التخويل.\\n- وكيل ضريبي/ممثل قانوني قدّم الطلب دون ذكر تفاصيل دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي **غير مسجل لدى الهيئة لنوع الضريبة** المعني.\\n- شخص غير مسجل لضريبة الشركات إلا إذا تعلق الطلب بالتسجيل أو كان مقدِّمه شخصًا معفى. [AE-PRIVATE-CLARIFICATIONS#p13:L1-L2]\\n- شخص طبيعي يقدم طلبًا يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- **عضو في المجموعة الضريبية** غير العضو الممثل/الشركة الأم، يتقدم باستخدام حساب إمارات تاكس ورقم التسجيل الخاص بالمجموعة. [AE-PRIVATE-CLARIFICATIONS#p13:L5-L7]\\n- مستشار ضريبي أو أي شخص لم يُسجَّل وكيلًا ضريبيًا ولم يُعيَّن ممثلًا قانونيًا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\n#### ب) الحالات الخارجة عن نطاق التوضيح [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\\nترفض الهيئة وجوبًا الطلبات المتعلقة بـ:\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (التقسيط أو الإعفاء).\\n- اتفاقيات التسعير المسبقة (باستثناء الأحادية للمعاملات المحلية).\\n- تجزئة ضريبة المدخلات (آلية خاصة أو نسبة استرداد محددة).\\n- شهادة النشاط التجاري.\\n- المسائل المتعلقة بتكنولوجيا المعلومات.\\n- الحد الأدنى للضريبة التكميلية المحلية المؤهلة (باستثناء التسجيل، حتى إعلان الهيئة في الربع الرابع 2026). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- شهادة الموطن الضريبي (باستثناء سؤال الأهلية للحصول عليها). [AE-PRIVATE-CLARIFICATIONS#p14:L4-L7]\\n\\n#### ج) عدم الرد على طلب المعلومات الإضافية [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\nإذا طلبت الهيئة معلومات إضافية ولم يردّ مقدم الطلب خلال **40 يوم عمل** من تاريخ إرسال الطلب، يُرفض طلب التوضيح وجوبًا.  \\n*السبب:* قرار الهيئة رقم (5) لسنة 2021. [AE-PRIVATE-CLARIFICATIONS#p20:L4-L5]\\n\\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\\n\\n#### أ) الطلبات غير المكتملة أو غير الصحيحة [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n- عدم تقديم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الضريبي الكافي (مع الإشارات إلى النصوص القانونية). [AE-PRIVATE-CLARIFICATIONS#p14:L20-L22]\\n- غياب **التحليل الفني البديل**؛ يُشير غيابه إلى أن لا مسألة حقيقية يحيط بها الشك. [AE-PRIVATE-CLARIFICATIONS#p14:L23-L24]\\n- عدم تقديم المستندات الداعمة (فواتير، عقود، إيصالات دفع...). [AE-PRIVATE-CLARIFICATIONS#p15:L1-L2]\\n- وجود تناقض بين النموذج والمستند المرفق. [AE-PRIVATE-CLARIFICATIONS#p15:L6-L7]\\n- عدم تعبئة جميع حقول النموذج بتفاصيل كافية؛ لا يكفي الإشارة إلى خطاب مرفق. [AE-PRIVATE-CLARIFICATIONS#p15:L3-L5]\\n\\n#### ب) غياب المسألة الضريبية الحقيقية [AE-PRIVATE-CLARIFICATIONS#p15:L10-L14]\\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\\n- تمت إجابة نفس المسألة في توضيح سابق لنفس مقدم الطلب.\\n\\n#### ج) حالات التدقيق والتقييم [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n- صدر تقييم ضريبي مسبق عن نفس المسألة لنفس المقدم.\\n- المقدم يخضع لتدقيق/تقييم/تفتيش وكان موضوع الطلب يتعلق بالمسألة الخاضعة لذلك.\\n\\n#### د) حالات أخرى [AE-PRIVATE-CLARIFICATIONS#p16:L11-L28]\\n- الطلب مبني على سيناريو افتراضي لم يُدرَس بجدية؛ التوضيح ليس خدمة استشارية.\\n- المقدم يسعى للمشورة الضريبية (لا لتوضيح مسألة تتعلق بالشك).\\n- الطلب يطلب تأكيد وقائع لا تُثبَت إلا أثناء تدقيق ضريبي.\\n- تأكيد استيفاء معيار السعر المحايد في معاملة بين أطراف مرتبطة.\\n- **الطلب يتعلق بأكثر من ضريبة واحدة لكن المسائل مختلفة**: في هذه الحالة يلزم تقديم طلبين منفصلين. [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n- الطلب يتعلق بعملية إدارية بحتة (تعديل بيانات التسجيل، كيفية التقدم لشهادة...).\\n- الطلب يتعلق بتخطيط ضريبي أو تجنّب ضريبي أو تهرب ضريبي. [AE-PRIVATE-CLARIFICATIONS#p17:L4-L6]\\n\\n> **في حال الرفض:** لن تُردّ الرسوم إلا إذا انطبقت إحدى الاستثناءات المذكورة في القسم 6. [AE-PRIVATE-CLARIFICATIONS#p17:L7]\\n\\n---\\n\\n## 5. عملية تقديم الطلب\\n\\n### 5.1 المنصة والحساب\\nتُقبَل الطلبات **فقط** عبر منصة **إمارات تاكس**. يجب أن يكون لمقدم الطلب حساب مستخدم. [AE-PRIVATE-CLARIFICATIONS#p18:L2]\\n\\n### 5.2 لغة الطلب والرد\\nيمكن تقديم الطلب باللغة **العربية أو الإنجليزية**. يصدر التوضيح **بذات اللغة** التي قُدِّم بها الطلب؛ لذا يجب اختيار اللغة قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 5.3 محتوى الطلب والخطاب التوضيحي\\nيجب تعبئة جميع الحقول الإلزامية وتحميل:\\n- **خطاب توضيحي** يتضمن الحقائق، والاستفسار الفني المحدد، والتشريعات ذات الصلة، ورأي مقدم الطلب وأي معاملة بديلة. [AE-PRIVATE-CLARIFICATIONS#p18:L18-L19]\\n- **أدلة مستندية** (عقود، فواتير، مراسلات...). [AE-PRIVATE-CLARIFICATIONS#p18:L20]\\n- أي **مشورة ضريبية** من أطراف ثالثة. [AE-PRIVATE-CLARIFICATIONS#p18:L21]\\n\\n**هيكل الخطاب التوضيحي المقترح:** [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\\n1. **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، معاملة مرة واحدة أم مستمرة، سابقة أم حالية أم مستقبلية).\\n2. **الطلب:** أسئلة محددة وواضحة ومرقّمة، لا عامة.\\n3. **التشريعات والإرشادات التي تم النظر فيها:** مع ذكر المواد والبنود.\\n4. **تحليل المسألة والتقييم الفني:** استنتاج واضح بوجهة نظر مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. **المعاملة الضريبية البديلة:** تحليل مفصّل بديل وشرح سبب كون المعاملة المقترحة أكثر ملاءمة. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n**قيد رفع الملفات:** الصيغ المقبولة هي Excel وJPEG وJPG وPDF وPNG. **الحد الأقصى لحجم الملف الواحد: 5 ميجا بايت.** [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 5.4 مهلة إتمام مسودة الطلب\\nيمكن حفظ مسودات، غير أنه يجب **تقديم الطلب خلال 40 يوم عمل** من تاريخ بدء العملية عبر المنصة، وإلا أُغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9]\\n\\n### 5.5 وقت الاستلام\\nالطلبات الواردة بعد الساعة 3:00 مساءً في أي يوم عمل تُعامَل كأنها استُلِمت يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 6. الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة **واحد** | **1,500 درهم** لكل طلب |\\n| طلب يتعلق بأكثر من نوع ضريبة | **2,250 درهم** لكل طلب |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p19:L2-L6]\\n\\n*السند:* قرار مجلس الوزراء رقم (65) لسنة 2020. [AE-PRIVATE-CLARIFICATIONS#p19:L23]\\n\\n**الدفع:** عبر منصة إمارات تاكس فقط ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L5-L6]\\n\\n### حالة تعدد الضرائب والرد:\\nعند تعدد الضرائب في طلب واحد، **تُصدَر توضيحات منفصلة لكل نوع ضريبة** يشمله الطلب. [AE-PRIVATE-CLARIFICATIONS#p20:L11]\\n\\n---\\n\\n## 7. مدد الرد\\n\\n| المرحلة | المدة |\\n|---|---|\\n| الرد على طلب المعلومات الإضافية من مقدم الطلب | **40 يوم عمل** من تاريخ طلب المعلومات |\\n| إصدار التوضيح (من تاريخ استلام الطلب) | **60 يوم عمل** |\\n| إصدار التوضيح عند طلب معلومات إضافية | **60 يوم عمل** من تاريخ استلام المعلومات الإضافية |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p20:L3-L5] [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13]\\n\\n> في المسائل المعقدة التي تستوجب استشارة جهات أخرى، يجوز للهيئة طلب تمديد مهلة الإصدار. [AE-PRIVATE-CLARIFICATIONS#p20:L14-L15]\\n\\n---\\n\\n## 8. سحب الطلب واسترداد الرسوم\\n\\n### 8.1 حق السحب\\nيُسمح لمقدمي الطلبات بسحب طلباتهم في أي وقت. [AE-PRIVATE-CLARIFICATIONS#p19:L17-L18]\\n\\n### 8.2 متى تُردّ الرسوم؟\\nتُردّ الرسوم **تلقائيًا** (دون طلب استرداد منفصل) إذا قررت الهيئة عدم إصدار التوضيح وتحقق أحد الأسباب الآتية: [AE-PRIVATE-CLARIFICATIONS#p21:L2-L14]\\n\\n| سبب الاسترداد | التفصيل |\\n|---|---|\\n| السحب المبكر | سحب الطلب خلال **يومي عمل** من تاريخ تقديمه |\\n| عدم التسجيل لضريبة الشركات | مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسألة غير التسجيل |\\n| خضوع التدقيق | مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم |\\n| قرار صادر عن الهيئة | الطلب يتعلق بإجراءات تطبيق قرار صادر عن الهيئة |\\n| الطلب مكرر | طلب مكرر لآخر مقدم من نفس مقدم الطلب عن ذات الموضوع والمستندات وكانت الهيئة تعمل على الآخر |\\n| تعديل تشريعي معلق | موضوع الطلب تنسّق الهيئة مع وزارة المالية بشأنه لتعديل التشريع |\\n\\nأما إذا تم السحب **بعد يومي عمل**، أو كانت المسألة سبق توضيحها في دليل عام، فلن تُردّ الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 8.3 مبلغ الاسترداد عند تعدد الضرائب\\n\\n| الحالة | المبلغ المستردّ |\\n|---|---|\\n| طلب بضريبة واحدة لم يُصدَر فيه توضيح | **1,500 درهم** (كامل الرسم) |\\n| طلب بأكثر من ضريبة ولم يُصدَر أي توضيح | **2,250 درهم** (كامل الرسم) |\\n| طلب بأكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | **750 درهم** (الفارق بين 2,250 و1,500) |\\n| طلب بأكثر من نوعين وصدر توضيحان | **لا يُردّ أي مبلغ** |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n*السند:* قرار الهيئة رقم (5) لسنة 2024 بقراءة متزامنة مع قرار مجلس الوزراء رقم (65) لسنة 2020. [AE-PRIVATE-CLARIFICATIONS#p21:L22-L25] [AE-PRIVATE-CLARIFICATIONS#p22:L15-L16]\\n\\n---\\n\\n## 9. حدود الاعتماد على التوضيح\\n\\n### 9.1 متى يكون التوضيح ملزمًا؟\\nتعتبر الهيئة أنها **ملزمة إداريًا** باتباع الموقف الوارد في التوضيح إذا كانت الظروف الواقعية **متطابقة جوهريًا** مع ما هو منصوص عليه في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L17-L18]\\n\\n### 9.2 متى يبطل التوضيح من أساسه؟\\nيُعامَل التوضيح كأنه لم يُصدَر في الحالات الآتية: [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n- أي حقائق مذكورة في الطلب **مختلفة عن المعاملة التي تمت فعلًا**.\\n- وجود **احتيال أو تحريف أو عدم إفشاء** لحقيقة جوهرية.\\n- عدم استيفاء أو تنفيذ أي شرط أو افتراض منصوص عليه في التوضيح.\\n\\n### 9.3 متى يتوقف العمل بالتوضيح؟\\nيتوقف العمل بالتوضيح في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n- **إلغاء أو تعديل** التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي** يتضمن موقفًا معدَّلًا بعد صدور التوضيح.\\n\\n> **مهم:** لا تلتزم الهيئة بإخطار مقدم الطلب عند توقف العمل بالتوضيح؛ تقع على مقدم الطلب مسؤولية متابعة التغييرات في القوانين وإرشادات الهيئة. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 السحب الرسمي من قِبَل الهيئة\\nيجوز للهيئة سحب التوضيح. في هذه الحالة، يجوز لمقدم الطلب الاعتماد على ما جاء فيه **حتى تاريخ سريان السحب**. إذا صدر توضيح لاحق بشأن ذات الموضوع، فإن التوضيح اللاحق يحل محل السابق اعتبارًا من التاريخ المحدد في التوضيح الجديد. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n> **تنبيه حول الإعلانات اللاحقة:** ورود ذكر صدور توضيح عام لاحق في الوثيقة المصدر لا يستلزم النفاذ الفعلي لأي إعلان بعينه؛ يتوقف ذلك على نص الإعلان ذاته لا على تاريخ حفظ الدليل.\\n\\n---\\n\\n## 10. الأخطاء الشائعة (مختصر)\\n\\n[AE-PRIVATE-CLARIFICATIONS#p23:L2-L26]\\n- تقديم الطلب باسم شخص طبيعي وهو يتعلق بشخص اعتباري.\\n- تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل.\\n- تقديم الطلب من مستشار ضريبي ليس وكيلًا مسجلًا.\\n- عدم استكمال نموذج الطلب أو الاكتفاء بالإحالة إلى خطاب مرفق.\\n- غياب الخطاب التوضيحي أو قصور المعلومات الأساسية.\\n- وجود تعارض بين النموذج والخطاب والمستندات.\\n- غياب التحليل الفني الضريبي والمعاملة البديلة.\\n- الاستناد إلى قوانين غير إماراتية.\\n- تقديم طلب لاستثناءات إدارية أو استرداد ضريبة أو إعفاء من غرامات.\\n- التقدم بشأن مسألة سبق توضيحها.\\n\\n---\\n\\n## 11. ملاحظات على المجهولات (unknown_inputs)\\n\\nالمعلومات التالية **لا تكفي الأدلة المتاحة لتحديدها** في الوثيقة المصدر:\\n\\n- **هوية مقدم الطلب** (`applicant_identity`): تُحدَّد في كل حالة على حدة وفق وضع دافع الضريبة الفعلي.\\n- **عضوية المجموعة الضريبية** (`tax_group_membership`): حقيقة واقعية لا تُحسم بالدليل الإرشادي وحده.\\n- **الكيان المبلغ المعين** (`designated_entity`): يُحدَّد وفق تعيين رسمي وليس من الدليل.\\n- **الوقائع والمستندات** (`facts_and_documents`): تتباين بحسب كل طلب.\\n- **نطاق الإعلانات اللاحقة** (`later_scope_announcement`): يُستلزم نص الإعلان ذاته لتحديد نطاقه، لا تاريخ حفظ الدليل.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L8-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L17-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L23-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  }\n]\n",
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_fzazLfnUInpSsQnFx4PkGA",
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
        "inputTokens": 1687,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50409,
    "cacheReadInputTokens": 50409,
    "cacheWriteInputTokenCount": 1687,
    "cacheWriteInputTokens": 1687,
    "inputTokens": 1,
    "outputTokens": 9973,
    "serverToolUsage": {},
    "totalTokens": 62070
  },
  "metrics": {
    "latencyMs": 96888
  }
}
```

### Model text, verbatim

لديّ الآن جميع المعلومات اللازمة. سأقوم الآن بإنشاء الملفين وحفظهما معًا.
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
        "text": "لديّ الآن جميع المعلومات اللازمة. سأقوم الآن بإنشاء الملفين وحفظهما معًا."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "uae-private-clarification-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم طلب التوضيح الضريبي الخاص في الإمارات العربية المتحدة\\n\\n> **المصدر الوحيد للمعلومات الواردة في هذا الدليل:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026، الهيئة الاتحادية للضرائب.  \\n> **تنبيه:** هذا الدليل لا يُعدّ نصًا ملزمًا قانونًا، ولا يُغني عن المشورة القانونية أو الضريبية. لا تشمله بيانات مجموعة أو معاملة حقيقية.\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقّع من المدير العام** (أو من ينوب عنه) يصدر عن الهيئة الاتحادية للضرائب (\"الهيئة\") ردًّا على طلب من شخص محدد بشأن المعاملة الضريبية لمعاملات محددة. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n**الطبيعة الجوهرية للتوضيح:**\\n- يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق. [AE-PRIVATE-CLARIFICATIONS#p8:L12-L14]\\n- ينطبق التوضيح على مقدم الطلب المحدد وعلى الأسئلة والحقائق المحددة ولنوع الضريبة المحدد فقط، **ولا يجوز لأي شخص آخر استخدامه**. [AE-PRIVATE-CLARIFICATIONS#p8:L15-L18]\\n- **لا يُعدّ التوضيح قرارًا رسميًا** من الهيئة، وبالتالي لا يخضع لإجراءات تسوية النزاعات ولا يمكن طلب إعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\n---\\n\\n## 2. مَن يُقدِّم الطلب؟ — معايير الأهلية الشخصية\\n\\n### 2.1 القاعدة العامة\\nيجوز لأي شخص يسعى للحصول على توضيح بشأن مسألة ضريبية يحيط بها الشك أن يتقدم بطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L5]\\n\\n### 2.2 حالة مجموعة ضريبة القيمة المضافة ← التركيز الرئيسي\\n\\n**مَن يُقدِّم:** يُسمح **فقط للعضو الممثل** لمجموعة ضريبة القيمة المضافة بتقديم الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L6]\\n\\n**بأي حساب:** يجب تقديم الطلب من خلال **حساب المجموعة الضريبية على منصة إمارات تاكس، وباستخدام رقم تسجيلها الضريبي الخاص بالمجموعة**؛ لا يُسمح باستخدام حساب العضو الممثل الشخصي أو رقمه الضريبي الفردي أو حساب أي عضو آخر. [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n**قيد التقاطع بين المجموعات:** لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة أن يتقدم بطلب توضيح لضريبة الشركات نيابةً عن عضو في تلك المجموعة، **إلا إذا** كان الأشخاص أنفسهم جزءًا من ذات مجموعة ضريبة الشركات وكان مقدم الطلب هو الشركة الأم لتلك المجموعة أيضًا. [AE-PRIVATE-CLARIFICATIONS#p10:L11-L13]\\n\\n> **خطأ شائع:** تقديم الطلب من قِبَل أعضاء في المجموعة الضريبية غير العضو الممثل (بالنسبة لضريبة القيمة المضافة) باستخدام حساب إمارات تاكس ورقم التسجيل الضريبي الخاصين بالمجموعة الضريبية. [AE-PRIVATE-CLARIFICATIONS#p23:L5-L8]\\n\\n### 2.3 الوكلاء الضريبيون والممثلون القانونيون\\n- يجوز للوكيل الضريبي أو الممثل القانوني التقدم بالطلب **نيابةً** عن الشخص أو المجموعة الضريبية. [AE-PRIVATE-CLARIFICATIONS#p10:L20]\\n- يجب أن يكون الوكيل **مسجلًا لدى الهيئة لنوع الضريبة المحدد** الذي يتعلق به الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L21-L23]\\n- يجب ذكر اسم دافع الضريبة ورقم تسجيله الضريبي في الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L22-L23]\\n- **لن تُقبل** الطلبات المقدمة من مستشاري الضرائب أو أي شخص آخر ليس وكيلًا ضريبيًا أو ممثلًا قانونيًا. [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\\n\\n### 2.4 ضريبة القيمة المضافة والضريبة الانتقائية تحديدًا\\nدافعو هاتين الضريبتين مؤهلون للتقدم **بغض النظر عما إذا كان الشخص مسجلًا أم لا**، شريطة أن تكون المسألة مؤهلة. [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n---\\n\\n## 3. المسائل المؤهلة\\n\\nلكي تكون المسألة مؤهلة، يجب استيفاء **جميع** المتطلبات الآتية: [AE-PRIVATE-CLARIFICATIONS#p12:L2-L12]\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| نوع الضريبة | يتعلق بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة (لكن ليس الإعفاء منها) |\\n| التحديد | يشير بوضوح إلى نوع الضريبة ذات الصلة |\\n| الارتباط بالمقدِّم | يتعلق بالتشريعات كما تنطبق على حقائق دافع الضريبة مقدم الطلب (لا طرف ثالث) |\\n| الاكتمال | يتضمن جميع المعلومات ذات الصلة اللازمة لاتخاذ القرار |\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض وجوبي (يتعيّن الرفض)\\n\\n#### أ) مقدم الطلب غير مؤهل [AE-PRIVATE-CLARIFICATIONS#p12:L16-L25]\\n- شخص يمثّل مقدم الطلب دون تقديم إثبات التخويل.\\n- وكيل ضريبي/ممثل قانوني قدّم الطلب دون ذكر تفاصيل دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي **غير مسجل لدى الهيئة لنوع الضريبة** المعني.\\n- شخص غير مسجل لضريبة الشركات إلا إذا تعلق الطلب بالتسجيل أو كان مقدِّمه شخصًا معفى. [AE-PRIVATE-CLARIFICATIONS#p13:L1-L2]\\n- شخص طبيعي يقدم طلبًا يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- **عضو في المجموعة الضريبية** غير العضو الممثل/الشركة الأم، يتقدم باستخدام حساب إمارات تاكس ورقم التسجيل الخاص بالمجموعة. [AE-PRIVATE-CLARIFICATIONS#p13:L5-L7]\\n- مستشار ضريبي أو أي شخص لم يُسجَّل وكيلًا ضريبيًا ولم يُعيَّن ممثلًا قانونيًا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\n#### ب) الحالات الخارجة عن نطاق التوضيح [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\\nترفض الهيئة وجوبًا الطلبات المتعلقة بـ:\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (التقسيط أو الإعفاء).\\n- اتفاقيات التسعير المسبقة (باستثناء الأحادية للمعاملات المحلية).\\n- تجزئة ضريبة المدخلات (آلية خاصة أو نسبة استرداد محددة).\\n- شهادة النشاط التجاري.\\n- المسائل المتعلقة بتكنولوجيا المعلومات.\\n- الحد الأدنى للضريبة التكميلية المحلية المؤهلة (باستثناء التسجيل، حتى إعلان الهيئة في الربع الرابع 2026). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- شهادة الموطن الضريبي (باستثناء سؤال الأهلية للحصول عليها). [AE-PRIVATE-CLARIFICATIONS#p14:L4-L7]\\n\\n#### ج) عدم الرد على طلب المعلومات الإضافية [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\nإذا طلبت الهيئة معلومات إضافية ولم يردّ مقدم الطلب خلال **40 يوم عمل** من تاريخ إرسال الطلب، يُرفض طلب التوضيح وجوبًا.  \\n*السبب:* قرار الهيئة رقم (5) لسنة 2021. [AE-PRIVATE-CLARIFICATIONS#p20:L4-L5]\\n\\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\\n\\n#### أ) الطلبات غير المكتملة أو غير الصحيحة [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n- عدم تقديم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الضريبي الكافي (مع الإشارات إلى النصوص القانونية). [AE-PRIVATE-CLARIFICATIONS#p14:L20-L22]\\n- غياب **التحليل الفني البديل**؛ يُشير غيابه إلى أن لا مسألة حقيقية يحيط بها الشك. [AE-PRIVATE-CLARIFICATIONS#p14:L23-L24]\\n- عدم تقديم المستندات الداعمة (فواتير، عقود، إيصالات دفع...). [AE-PRIVATE-CLARIFICATIONS#p15:L1-L2]\\n- وجود تناقض بين النموذج والمستند المرفق. [AE-PRIVATE-CLARIFICATIONS#p15:L6-L7]\\n- عدم تعبئة جميع حقول النموذج بتفاصيل كافية؛ لا يكفي الإشارة إلى خطاب مرفق. [AE-PRIVATE-CLARIFICATIONS#p15:L3-L5]\\n\\n#### ب) غياب المسألة الضريبية الحقيقية [AE-PRIVATE-CLARIFICATIONS#p15:L10-L14]\\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\\n- تمت إجابة نفس المسألة في توضيح سابق لنفس مقدم الطلب.\\n\\n#### ج) حالات التدقيق والتقييم [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n- صدر تقييم ضريبي مسبق عن نفس المسألة لنفس المقدم.\\n- المقدم يخضع لتدقيق/تقييم/تفتيش وكان موضوع الطلب يتعلق بالمسألة الخاضعة لذلك.\\n\\n#### د) حالات أخرى [AE-PRIVATE-CLARIFICATIONS#p16:L11-L28]\\n- الطلب مبني على سيناريو افتراضي لم يُدرَس بجدية؛ التوضيح ليس خدمة استشارية.\\n- المقدم يسعى للمشورة الضريبية (لا لتوضيح مسألة تتعلق بالشك).\\n- الطلب يطلب تأكيد وقائع لا تُثبَت إلا أثناء تدقيق ضريبي.\\n- تأكيد استيفاء معيار السعر المحايد في معاملة بين أطراف مرتبطة.\\n- **الطلب يتعلق بأكثر من ضريبة واحدة لكن المسائل مختلفة**: في هذه الحالة يلزم تقديم طلبين منفصلين. [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n- الطلب يتعلق بعملية إدارية بحتة (تعديل بيانات التسجيل، كيفية التقدم لشهادة...).\\n- الطلب يتعلق بتخطيط ضريبي أو تجنّب ضريبي أو تهرب ضريبي. [AE-PRIVATE-CLARIFICATIONS#p17:L4-L6]\\n\\n> **في حال الرفض:** لن تُردّ الرسوم إلا إذا انطبقت إحدى الاستثناءات المذكورة في القسم 6. [AE-PRIVATE-CLARIFICATIONS#p17:L7]\\n\\n---\\n\\n## 5. عملية تقديم الطلب\\n\\n### 5.1 المنصة والحساب\\nتُقبَل الطلبات **فقط** عبر منصة **إمارات تاكس**. يجب أن يكون لمقدم الطلب حساب مستخدم. [AE-PRIVATE-CLARIFICATIONS#p18:L2]\\n\\n### 5.2 لغة الطلب والرد\\nيمكن تقديم الطلب باللغة **العربية أو الإنجليزية**. يصدر التوضيح **بذات اللغة** التي قُدِّم بها الطلب؛ لذا يجب اختيار اللغة قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 5.3 محتوى الطلب والخطاب التوضيحي\\nيجب تعبئة جميع الحقول الإلزامية وتحميل:\\n- **خطاب توضيحي** يتضمن الحقائق، والاستفسار الفني المحدد، والتشريعات ذات الصلة، ورأي مقدم الطلب وأي معاملة بديلة. [AE-PRIVATE-CLARIFICATIONS#p18:L18-L19]\\n- **أدلة مستندية** (عقود، فواتير، مراسلات...). [AE-PRIVATE-CLARIFICATIONS#p18:L20]\\n- أي **مشورة ضريبية** من أطراف ثالثة. [AE-PRIVATE-CLARIFICATIONS#p18:L21]\\n\\n**هيكل الخطاب التوضيحي المقترح:** [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\\n1. **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، معاملة مرة واحدة أم مستمرة، سابقة أم حالية أم مستقبلية).\\n2. **الطلب:** أسئلة محددة وواضحة ومرقّمة، لا عامة.\\n3. **التشريعات والإرشادات التي تم النظر فيها:** مع ذكر المواد والبنود.\\n4. **تحليل المسألة والتقييم الفني:** استنتاج واضح بوجهة نظر مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n5. **المعاملة الضريبية البديلة:** تحليل مفصّل بديل وشرح سبب كون المعاملة المقترحة أكثر ملاءمة. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n**قيد رفع الملفات:** الصيغ المقبولة هي Excel وJPEG وJPG وPDF وPNG. **الحد الأقصى لحجم الملف الواحد: 5 ميجا بايت.** [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 5.4 مهلة إتمام مسودة الطلب\\nيمكن حفظ مسودات، غير أنه يجب **تقديم الطلب خلال 40 يوم عمل** من تاريخ بدء العملية عبر المنصة، وإلا أُغلق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9]\\n\\n### 5.5 وقت الاستلام\\nالطلبات الواردة بعد الساعة 3:00 مساءً في أي يوم عمل تُعامَل كأنها استُلِمت يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 6. الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة **واحد** | **1,500 درهم** لكل طلب |\\n| طلب يتعلق بأكثر من نوع ضريبة | **2,250 درهم** لكل طلب |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p19:L2-L6]\\n\\n*السند:* قرار مجلس الوزراء رقم (65) لسنة 2020. [AE-PRIVATE-CLARIFICATIONS#p19:L23]\\n\\n**الدفع:** عبر منصة إمارات تاكس فقط ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L5-L6]\\n\\n### حالة تعدد الضرائب والرد:\\nعند تعدد الضرائب في طلب واحد، **تُصدَر توضيحات منفصلة لكل نوع ضريبة** يشمله الطلب. [AE-PRIVATE-CLARIFICATIONS#p20:L11]\\n\\n---\\n\\n## 7. مدد الرد\\n\\n| المرحلة | المدة |\\n|---|---|\\n| الرد على طلب المعلومات الإضافية من مقدم الطلب | **40 يوم عمل** من تاريخ طلب المعلومات |\\n| إصدار التوضيح (من تاريخ استلام الطلب) | **60 يوم عمل** |\\n| إصدار التوضيح عند طلب معلومات إضافية | **60 يوم عمل** من تاريخ استلام المعلومات الإضافية |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p20:L3-L5] [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13]\\n\\n> في المسائل المعقدة التي تستوجب استشارة جهات أخرى، يجوز للهيئة طلب تمديد مهلة الإصدار. [AE-PRIVATE-CLARIFICATIONS#p20:L14-L15]\\n\\n---\\n\\n## 8. سحب الطلب واسترداد الرسوم\\n\\n### 8.1 حق السحب\\nيُسمح لمقدمي الطلبات بسحب طلباتهم في أي وقت. [AE-PRIVATE-CLARIFICATIONS#p19:L17-L18]\\n\\n### 8.2 متى تُردّ الرسوم؟\\nتُردّ الرسوم **تلقائيًا** (دون طلب استرداد منفصل) إذا قررت الهيئة عدم إصدار التوضيح وتحقق أحد الأسباب الآتية: [AE-PRIVATE-CLARIFICATIONS#p21:L2-L14]\\n\\n| سبب الاسترداد | التفصيل |\\n|---|---|\\n| السحب المبكر | سحب الطلب خلال **يومي عمل** من تاريخ تقديمه |\\n| عدم التسجيل لضريبة الشركات | مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسألة غير التسجيل |\\n| خضوع التدقيق | مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم |\\n| قرار صادر عن الهيئة | الطلب يتعلق بإجراءات تطبيق قرار صادر عن الهيئة |\\n| الطلب مكرر | طلب مكرر لآخر مقدم من نفس مقدم الطلب عن ذات الموضوع والمستندات وكانت الهيئة تعمل على الآخر |\\n| تعديل تشريعي معلق | موضوع الطلب تنسّق الهيئة مع وزارة المالية بشأنه لتعديل التشريع |\\n\\nأما إذا تم السحب **بعد يومي عمل**، أو كانت المسألة سبق توضيحها في دليل عام، فلن تُردّ الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 8.3 مبلغ الاسترداد عند تعدد الضرائب\\n\\n| الحالة | المبلغ المستردّ |\\n|---|---|\\n| طلب بضريبة واحدة لم يُصدَر فيه توضيح | **1,500 درهم** (كامل الرسم) |\\n| طلب بأكثر من ضريبة ولم يُصدَر أي توضيح | **2,250 درهم** (كامل الرسم) |\\n| طلب بأكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | **750 درهم** (الفارق بين 2,250 و1,500) |\\n| طلب بأكثر من نوعين وصدر توضيحان | **لا يُردّ أي مبلغ** |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n*السند:* قرار الهيئة رقم (5) لسنة 2024 بقراءة متزامنة مع قرار مجلس الوزراء رقم (65) لسنة 2020. [AE-PRIVATE-CLARIFICATIONS#p21:L22-L25] [AE-PRIVATE-CLARIFICATIONS#p22:L15-L16]\\n\\n---\\n\\n## 9. حدود الاعتماد على التوضيح\\n\\n### 9.1 متى يكون التوضيح ملزمًا؟\\nتعتبر الهيئة أنها **ملزمة إداريًا** باتباع الموقف الوارد في التوضيح إذا كانت الظروف الواقعية **متطابقة جوهريًا** مع ما هو منصوص عليه في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L17-L18]\\n\\n### 9.2 متى يبطل التوضيح من أساسه؟\\nيُعامَل التوضيح كأنه لم يُصدَر في الحالات الآتية: [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n- أي حقائق مذكورة في الطلب **مختلفة عن المعاملة التي تمت فعلًا**.\\n- وجود **احتيال أو تحريف أو عدم إفشاء** لحقيقة جوهرية.\\n- عدم استيفاء أو تنفيذ أي شرط أو افتراض منصوص عليه في التوضيح.\\n\\n### 9.3 متى يتوقف العمل بالتوضيح؟\\nيتوقف العمل بالتوضيح في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n- **إلغاء أو تعديل** التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي** يتضمن موقفًا معدَّلًا بعد صدور التوضيح.\\n\\n> **مهم:** لا تلتزم الهيئة بإخطار مقدم الطلب عند توقف العمل بالتوضيح؛ تقع على مقدم الطلب مسؤولية متابعة التغييرات في القوانين وإرشادات الهيئة. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 السحب الرسمي من قِبَل الهيئة\\nيجوز للهيئة سحب التوضيح. في هذه الحالة، يجوز لمقدم الطلب الاعتماد على ما جاء فيه **حتى تاريخ سريان السحب**. إذا صدر توضيح لاحق بشأن ذات الموضوع، فإن التوضيح اللاحق يحل محل السابق اعتبارًا من التاريخ المحدد في التوضيح الجديد. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n> **تنبيه حول الإعلانات اللاحقة:** ورود ذكر صدور توضيح عام لاحق في الوثيقة المصدر لا يستلزم النفاذ الفعلي لأي إعلان بعينه؛ يتوقف ذلك على نص الإعلان ذاته لا على تاريخ حفظ الدليل.\\n\\n---\\n\\n## 10. الأخطاء الشائعة (مختصر)\\n\\n[AE-PRIVATE-CLARIFICATIONS#p23:L2-L26]\\n- تقديم الطلب باسم شخص طبيعي وهو يتعلق بشخص اعتباري.\\n- تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل.\\n- تقديم الطلب من مستشار ضريبي ليس وكيلًا مسجلًا.\\n- عدم استكمال نموذج الطلب أو الاكتفاء بالإحالة إلى خطاب مرفق.\\n- غياب الخطاب التوضيحي أو قصور المعلومات الأساسية.\\n- وجود تعارض بين النموذج والخطاب والمستندات.\\n- غياب التحليل الفني الضريبي والمعاملة البديلة.\\n- الاستناد إلى قوانين غير إماراتية.\\n- تقديم طلب لاستثناءات إدارية أو استرداد ضريبة أو إعفاء من غرامات.\\n- التقدم بشأن مسألة سبق توضيحها.\\n\\n---\\n\\n## 11. ملاحظات على المجهولات (unknown_inputs)\\n\\nالمعلومات التالية **لا تكفي الأدلة المتاحة لتحديدها** في الوثيقة المصدر:\\n\\n- **هوية مقدم الطلب** (`applicant_identity`): تُحدَّد في كل حالة على حدة وفق وضع دافع الضريبة الفعلي.\\n- **عضوية المجموعة الضريبية** (`tax_group_membership`): حقيقة واقعية لا تُحسم بالدليل الإرشادي وحده.\\n- **الكيان المبلغ المعين** (`designated_entity`): يُحدَّد وفق تعيين رسمي وليس من الدليل.\\n- **الوقائع والمستندات** (`facts_and_documents`): تتباين بحسب كل طلب.\\n- **نطاق الإعلانات اللاحقة** (`later_scope_announcement`): يُستلزم نص الإعلان ذاته لتحديد نطاقه، لا تاريخ حفظ الدليل.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L8-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L17-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L23-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  }\n]\n",
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_fzazLfnUInpSsQnFx4PkGA",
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
          "toolUseId": "tooluse_fzazLfnUInpSsQnFx4PkGA",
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
  "number": 29,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62137,
    "output_tokens": 27,
    "total_tokens": 62164,
    "provider_total_tokens": 62164,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52096,
    "cache_write_input_tokens": 10040
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5257357890004641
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
            "toolUseId": "tooluse_qKIcsHGy5MT9fPzo9TBt62",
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
        "inputTokens": 10040,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52096,
    "cacheReadInputTokens": 52096,
    "cacheWriteInputTokenCount": 10040,
    "cacheWriteInputTokens": 10040,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 62164
  },
  "metrics": {
    "latencyMs": 1016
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_qKIcsHGy5MT9fPzo9TBt62",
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
          "toolUseId": "tooluse_qKIcsHGy5MT9fPzo9TBt62",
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
  "number": 30,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62201,
    "output_tokens": 8145,
    "total_tokens": 70346,
    "provider_total_tokens": 70346,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 62136,
    "cache_write_input_tokens": 64
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 80.75951812200037
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المساحة فارغة، سأعيد المحاولة بتقليص المحتوى لضمان عدم تجاوز الحدود:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "uae-vat-clarification-guide-r1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L8-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L17-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L23-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم طلب التوضيح الضريبي الخاص — الإمارات العربية المتحدة\\n\\n> **المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026، الهيئة الاتحادية للضرائب.\\n> هذا الدليل ليس نصًا ملزمًا ولا يُغني عن المشورة القانونية أو الضريبية. لا تشمله بيانات مجموعة أو معاملة حقيقية.\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nمستند رسمي مختوم وموقَّع من المدير العام (أو من ينوب عنه)، يصدر عن الهيئة ردًّا على طلب شخص محدد بشأن معاملة ضريبية لمعاملات بعينها. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n- يعتمد ردّ الهيئة **فقط** على المعلومات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق. [AE-PRIVATE-CLARIFICATIONS#p8:L12-L14]\\n- ينطبق على مقدم الطلب المحدد، وعلى أسئلته وحقائقه، ولنوع الضريبة المحدد فقط. **لا يجوز لأي شخص آخر استخدامه.** [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\\n- **لا يُعدّ قرارًا رسميًا** من الهيئة، ولا يخضع لإجراءات تسوية النزاعات، ولا يمكن طلب إعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\n---\\n\\n## 2. مَن يُقدِّم الطلب وبأي حساب؟\\n\\n### 2.1 القاعدة العامة\\nيجوز لأي شخص يسعى للحصول على توضيح بشأن مسألة ضريبية يحيط بها الشك أن يتقدم. [AE-PRIVATE-CLARIFICATIONS#p10:L5]\\n\\n### 2.2 مجموعة ضريبة القيمة المضافة ← التركيز الرئيسي\\n\\n**مَن يُقدِّم:** **العضو الممثل فقط** لمجموعة ضريبة القيمة المضافة. [AE-PRIVATE-CLARIFICATIONS#p10:L6]\\n\\n**بأي حساب:** عبر **حساب المجموعة الضريبية** على إمارات تاكس وباستخدام **رقم تسجيلها الضريبي الخاص بالمجموعة**. لا يُسمح باستخدام حساب العضو الممثل الشخصي أو رقمه الفردي أو حساب أي عضو آخر. [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n**قيد التقاطع بين المجموعات:** لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح لضريبة الشركات نيابةً عن عضو في تلك المجموعة **إلا إذا** كان الأشخاص أنفسهم جزءًا من ذات مجموعة ضريبة الشركات وكان مقدم الطلب هو الشركة الأم لها أيضًا. [AE-PRIVATE-CLARIFICATIONS#p10:L11-L13]\\n\\n> **خطأ شائع:** تقديم طلب التوضيح من عضو في المجموعة غير العضو الممثل باستخدام حساب إمارات تاكس ورقم التسجيل الخاصَّين بالمجموعة. [AE-PRIVATE-CLARIFICATIONS#p23:L5-L8]\\n\\n### 2.3 الوكلاء الضريبيون والممثلون القانونيون\\n- يجوز لهم التقدم نيابةً عن الشخص أو المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L20]\\n- يجب أن يكون الوكيل **مسجلًا لدى الهيئة لنوع الضريبة المعني**. [AE-PRIVATE-CLARIFICATIONS#p10:L21-L23]\\n- يجب ذكر اسم دافع الضريبة ورقم تسجيله الضريبي في الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L22-L23]\\n- **لن تُقبَل** الطلبات من مستشاري الضرائب أو أشخاص ليسوا وكلاء ضريبيين أو ممثلين قانونيين. [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\\n\\n### 2.4 ضريبة القيمة المضافة والانتقائية: التسجيل ليس شرطًا\\nمؤهلون للتقدم **بغض النظر عن التسجيل**، شريطة أهلية المسألة. [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n---\\n\\n## 3. المسائل المؤهلة\\n\\nيجب استيفاء **جميع** الشروط الآتية: [AE-PRIVATE-CLARIFICATIONS#p12:L2-L12]\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| نوع الضريبة | ضريبة اتحادية أو غرامة إدارية ذات صلة (لا إعفاء منها) |\\n| التحديد | يشير بوضوح إلى نوع الضريبة |\\n| الارتباط بالمقدِّم | يتعلق بحقائق دافع الضريبة مقدم الطلب لا طرف ثالث |\\n| الاكتمال | يتضمن جميع المعلومات اللازمة لاتخاذ القرار |\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض وجوبي (يتعيَّن الرفض)\\n\\n**أ) مقدم الطلب غير مؤهل** [AE-PRIVATE-CLARIFICATIONS#p12:L16-L25]\\n- تقديم بدون إثبات التخويل.\\n- وكيل/ممثل لم يذكر تفاصيل دافع الضريبة.\\n- وكيل ضريبي **غير مسجل لنوع الضريبة المعني**.\\n- غير مسجل لضريبة الشركات (ما لم يتعلق الطلب بالتسجيل أو كان المقدم معفى). [AE-PRIVATE-CLARIFICATIONS#p13:L1-L2]\\n- شخص طبيعي يقدم طلبًا عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- **عضو في المجموعة الضريبية** غير العضو الممثل يتقدم بحساب أو رقم المجموعة. [AE-PRIVATE-CLARIFICATIONS#p13:L5-L7]\\n- مستشار ضريبي أو شخص غير مسجل وكيلًا ضريبيًا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\n**ب) خارج نطاق التوضيح** [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\\nترفض الهيئة وجوبًا الطلبات المتعلقة بـ: الاستثناءات الإدارية — الغرامات (تقسيط/إعفاء) — اتفاقيات التسعير المسبق (غير الأحادية المحلية) — تجزئة ضريبة المدخلات بآلية خاصة — شهادة النشاط التجاري — مسائل تكنولوجيا المعلومات — الحد الأدنى للضريبة التكميلية المحلية المؤهلة (باستثناء التسجيل، لحين إعلان الهيئة في الربع الرابع 2026) [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] — إعادة النظر — مراجعة التقييم — شهادة الموطن الضريبي (باستثناء سؤال أهلية الحصول عليها). [AE-PRIVATE-CLARIFICATIONS#p14:L4-L7]\\n\\n**ج) عدم الرد على طلب المعلومات الإضافية** [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\nعدم الرد خلال **40 يوم عمل** من تاريخ إرسال طلب المعلومات يؤدي إلى الرفض الوجوبي.\\n\\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\\n\\n**أ) طلبات غير مكتملة أو غير صحيحة** [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n- غياب التحليل الفني أو البديل — عدم تقديم المستندات الداعمة — تناقض النموذج مع الملفات المرفقة — حقول غير مكتملة.\\n\\n**ب) غياب المسألة الحقيقية** [AE-PRIVATE-CLARIFICATIONS#p15:L10-L14]\\n- المسألة سبق توضيحها في دليل عام أو توضيح عام — أو تمت إجابتها مسبقًا لنفس المقدم.\\n\\n**ج) حالات تدقيق/تقييم** [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n- صدر تقييم ضريبي مسبق عن نفس المسألة — أو المقدم يخضع لتدقيق يتعلق بذات الموضوع.\\n\\n**د) حالات أخرى** [AE-PRIVATE-CLARIFICATIONS#p16:L11-L28]\\n- سيناريو افتراضي لم يُدرَس بجدية — مشورة ضريبية — تأكيد وقائع تتطلب تدقيقًا — تأكيد السعر المحايد — **تعدد الضرائب مع تباين المسائل** (يلزم تقديم طلبين منفصلين) — عمليات إدارية — تخطيط/تجنب/تهرب ضريبي.\\n\\n> في حال الرفض: لن تُردّ الرسوم إلا وفق الاستثناءات في القسم 8. [AE-PRIVATE-CLARIFICATIONS#p17:L7]\\n\\n---\\n\\n## 5. عملية تقديم الطلب\\n\\n### 5.1 المنصة\\nتُقبَل الطلبات **فقط** عبر منصة **إمارات تاكس** بحساب مستخدم. [AE-PRIVATE-CLARIFICATIONS#p18:L2]\\n\\n### 5.2 اللغة: الطلب يحدد لغة الرد\\nيمكن تقديم الطلب بالعربية أو الإنجليزية. **يصدر التوضيح بذات لغة الطلب.** اختر اللغة قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 5.3 محتوى الطلب والخطاب التوضيحي\\nيتضمن الطلب: [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\\n1. **خطاب توضيحي** — حقائق أساسية، استفسار فني محدد، التشريعات المدروسة، رأي مقدم الطلب، معاملة ضريبية بديلة.\\n2. **أدلة مستندية** — عقود، فواتير، مراسلات.\\n3. **مشورة ضريبية** من أطراف ثالثة إن وجدت.\\n\\n**هيكل الخطاب التوضيحي المقترح:** [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\\n- **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة أم مستمرة، سابقة/حالية/مستقبلية).\\n- **الطلب:** أسئلة محددة ومرقَّمة، لا عامة.\\n- **التشريعات المدروسة:** مواد وبنود بعينها مع الأدلة الإرشادية ذات الصلة.\\n- **التحليل الفني واستنتاج مقدم الطلب.** [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n- **المعاملة البديلة:** تحليل مفصّل وشرح سبب كون المعاملة المقترحة أكثر ملاءمة. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n**رفع الملفات:** صيغ Excel/JPEG/JPG/PDF/PNG. **الحد الأقصى: 5 ميجا بايت للملف الواحد.** [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 5.4 مهلة إتمام المسودة\\n**40 يوم عمل** من بدء العملية؛ بعدها يُغلَق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9]\\n\\n### 5.5 وقت الاستلام\\nالطلبات الواردة بعد 3:00 مساءً تُعامَل كأنها استُلِمت يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 6. الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب بنوع ضريبة **واحد** | **1,500 درهم** |\\n| طلب بأكثر من نوع ضريبة | **2,250 درهم** |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] — السند: قرار مجلس الوزراء رقم (65) لسنة 2020.\\n\\n**الدفع:** عبر إمارات تاكس فقط ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L5-L6]\\n\\n**عند تعدد الضرائب:** تُصدَر توضيحات **منفصلة** لكل نوع ضريبة يشمله الطلب. [AE-PRIVATE-CLARIFICATIONS#p20:L11]\\n\\n---\\n\\n## 7. مدد الرد\\n\\n| المرحلة | المدة | السبب/السند |\\n|---|---|---|\\n| مهلة مقدم الطلب للرد على طلب المعلومات الإضافية | **40 يوم عمل** من تاريخ الطلب | قرار الهيئة رقم (5) لسنة 2021 [AE-PRIVATE-CLARIFICATIONS#p14:L12-L13] |\\n| إصدار التوضيح (من تاريخ استلام الطلب) | **60 يوم عمل** | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\\n| إصدار التوضيح عند طلب معلومات إضافية | **60 يوم عمل** من تاريخ استلام المعلومات | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\\n\\n> في المسائل المعقدة (استشارة جهات أخرى)، يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L14-L15]\\n\\n---\\n\\n## 8. سحب الطلب واسترداد الرسوم\\n\\n### 8.1 حق السحب\\nيُسمح بسحب الطلب في أي وقت. [AE-PRIVATE-CLARIFICATIONS#p19:L17-L18]\\n\\n### 8.2 حالات الاسترداد التلقائي\\nتُردّ الرسوم تلقائيًا (دون طلب منفصل) إذا قررت الهيئة عدم إصدار التوضيح وتحقق أحد هذه الأسباب: [AE-PRIVATE-CLARIFICATIONS#p21:L2-L13]\\n\\n| سبب الاسترداد | التفصيل |\\n|---|---|\\n| سحب مبكر | خلال **يومي عمل** من تاريخ التقديم |\\n| عدم التسجيل لضريبة الشركات | مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسألة غير التسجيل |\\n| خضوع التدقيق | مقدم الطلب يخضع للتدقيق وقت التقديم |\\n| قرار هيئة | الطلب عن إجراءات تطبيق قرار صادر عن الهيئة |\\n| طلب مكرر | مكرر لطلب آخر عن ذات الموضوع والمستندات والهيئة تعمل عليه |\\n| تعديل تشريعي معلق | موضوع الطلب تنسّق الهيئة مع وزارة المالية بشأنه لتعديل التشريع |\\n\\nأما السحب **بعد يومي عمل** أو الطلب عن مسألة سبق توضيحها في دليل عام — فلن تُردّ الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 8.3 مبلغ الاسترداد عند تعدد الضرائب\\n\\n| الحالة | المبلغ المستردّ |\\n|---|---|\\n| طلب بضريبة واحدة لم يُصدَر توضيح | **1,500 درهم** كاملًا |\\n| طلب بأكثر من ضريبة لم يُصدَر أي توضيح | **2,250 درهم** كاملًا |\\n| طلب بأكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | **750 درهم** (الفارق بين 2,250 و1,500) |\\n| طلب بأكثر من نوعين وصدر توضيحان | **لا يُستردّ أي مبلغ** |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9] — السند: قرار الهيئة رقم (5) لسنة 2024 مع قرار مجلس الوزراء رقم (65) لسنة 2020. [AE-PRIVATE-CLARIFICATIONS#p21:L22-L25]\\n\\n---\\n\\n## 9. حدود الاعتماد على التوضيح\\n\\n### 9.1 الإلزام الإداري\\nتلتزم الهيئة إداريًا باتباع الموقف الوارد في التوضيح إذا كانت الظروف **متطابقة جوهريًا** مع ما نُصَّ عليه في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L17-L18]\\n\\n### 9.2 البطلان من الأساس\\nيُعامَل التوضيح كأنه لم يُصدَر في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n- حقائق الطلب **مختلفة عن المعاملة التي تمت فعلًا**.\\n- وجود **احتيال أو تحريف أو عدم إفشاء** حقيقة جوهرية.\\n- عدم استيفاء أي شرط أو افتراض منصوص عليه في التوضيح.\\n\\n### 9.3 توقف العمل بالتوضيح\\nيتوقف التوضيح (دون بطلانه من الأساس) في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n- **إلغاء أو تعديل** التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي** يتضمن موقفًا معدَّلًا بعد صدور التوضيح.\\n\\n> الهيئة **لا تلتزم** بإخطار مقدم الطلب عند توقف العمل؛ مقدم الطلب مسؤول عن متابعة التغييرات بنفسه. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 سحب الهيئة للتوضيح\\nيجوز للهيئة سحب التوضيح. يجوز الاعتماد عليه **حتى تاريخ سريان السحب**. التوضيح اللاحق يحل محل السابق اعتبارًا من التاريخ المحدد فيه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n> **تنبيه حول الإعلانات اللاحقة:** ورود الإشارة إلى صدور توضيح عام لاحق في وثيقة المصدر لا يستلزم النفاذ الفعلي لأي إعلان بعينه؛ يتوقف ذلك على نص الإعلان ذاته لا على تاريخ حفظ الدليل.\\n\\n---\\n\\n## 10. الأخطاء الشائعة\\n\\n[AE-PRIVATE-CLARIFICATIONS#p23:L2-L26]\\n- تقديم الطلب باسم شخص طبيعي وهو يتعلق بشخص اعتباري.\\n- تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل.\\n- تقديم الطلب من مستشار ضريبي ليس وكيلًا مسجلًا.\\n- عدم استكمال النموذج أو الاكتفاء بالإحالة إلى خطاب مرفق.\\n- غياب الخطاب التوضيحي أو قصور المعلومات الأساسية.\\n- تعارض بين النموذج والخطاب والمستندات.\\n- غياب التحليل الفني والمعاملة البديلة.\\n- الاستناد إلى قوانين ضريبية غير إماراتية.\\n- التقدم بشأن مسائل سبق توضيحها أو لطلب استثناءات/إعفاءات/استرداد ضريبة.\\n\\n---\\n\\n## 11. المجهولات (unknown_inputs)\\n\\nلا تكفي الأدلة المتاحة لتحديد المعلومات الآتية:\\n\\n| المفتاح | السبب |\\n|---|---|\\n| `applicant_identity` | تُحدَّد في كل حالة على حدة وفق وضع دافع الضريبة الفعلي |\\n| `tax_group_membership` | حقيقة واقعية لا تُحسم بالدليل الإرشادي وحده |\\n| `designated_entity` | يُحدَّد بتعيين رسمي لا بالدليل |\\n| `facts_and_documents` | تتباين بحسب كل طلب |\\n| `later_scope_announcement` | يستلزم نص الإعلان ذاته لتحديد نطاقه، لا تاريخ حفظ الدليل |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_HuCWCCQrIUrupvF00hRYOT",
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
    "cacheReadInputTokenCount": 62136,
    "cacheReadInputTokens": 62136,
    "cacheWriteInputTokenCount": 64,
    "cacheWriteInputTokens": 64,
    "inputTokens": 1,
    "outputTokens": 8145,
    "serverToolUsage": {},
    "totalTokens": 70346
  },
  "metrics": {
    "latencyMs": 80237
  }
}
```

### Model text, verbatim

المساحة فارغة، سأعيد المحاولة بتقليص المحتوى لضمان عدم تجاوز الحدود:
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
        "text": "المساحة فارغة، سأعيد المحاولة بتقليص المحتوى لضمان عدم تجاوز الحدود:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "uae-vat-clarification-guide-r1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  },\\n  \\\"_citations\\\": {\\n    \\\"single_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\\\",\\n    \\\"partial_refund_aed\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L8-L9\\\",\\n    \\\"information_reply_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\\\",\\n    \\\"response_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p19:L17-L19\\\",\\n    \\\"upload_limit_mb\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L23-L24\\\",\\n    \\\"request_language_controls_answer\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\\\",\\n    \\\"scope_vat_group\\\": \\\"AE-PRIVATE-CLARIFICATIONS#p10:L6-L9\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم طلب التوضيح الضريبي الخاص — الإمارات العربية المتحدة\\n\\n> **المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026، الهيئة الاتحادية للضرائب.\\n> هذا الدليل ليس نصًا ملزمًا ولا يُغني عن المشورة القانونية أو الضريبية. لا تشمله بيانات مجموعة أو معاملة حقيقية.\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nمستند رسمي مختوم وموقَّع من المدير العام (أو من ينوب عنه)، يصدر عن الهيئة ردًّا على طلب شخص محدد بشأن معاملة ضريبية لمعاملات بعينها. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n- يعتمد ردّ الهيئة **فقط** على المعلومات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق. [AE-PRIVATE-CLARIFICATIONS#p8:L12-L14]\\n- ينطبق على مقدم الطلب المحدد، وعلى أسئلته وحقائقه، ولنوع الضريبة المحدد فقط. **لا يجوز لأي شخص آخر استخدامه.** [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\\n- **لا يُعدّ قرارًا رسميًا** من الهيئة، ولا يخضع لإجراءات تسوية النزاعات، ولا يمكن طلب إعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\\n\\n---\\n\\n## 2. مَن يُقدِّم الطلب وبأي حساب؟\\n\\n### 2.1 القاعدة العامة\\nيجوز لأي شخص يسعى للحصول على توضيح بشأن مسألة ضريبية يحيط بها الشك أن يتقدم. [AE-PRIVATE-CLARIFICATIONS#p10:L5]\\n\\n### 2.2 مجموعة ضريبة القيمة المضافة ← التركيز الرئيسي\\n\\n**مَن يُقدِّم:** **العضو الممثل فقط** لمجموعة ضريبة القيمة المضافة. [AE-PRIVATE-CLARIFICATIONS#p10:L6]\\n\\n**بأي حساب:** عبر **حساب المجموعة الضريبية** على إمارات تاكس وباستخدام **رقم تسجيلها الضريبي الخاص بالمجموعة**. لا يُسمح باستخدام حساب العضو الممثل الشخصي أو رقمه الفردي أو حساب أي عضو آخر. [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n**قيد التقاطع بين المجموعات:** لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح لضريبة الشركات نيابةً عن عضو في تلك المجموعة **إلا إذا** كان الأشخاص أنفسهم جزءًا من ذات مجموعة ضريبة الشركات وكان مقدم الطلب هو الشركة الأم لها أيضًا. [AE-PRIVATE-CLARIFICATIONS#p10:L11-L13]\\n\\n> **خطأ شائع:** تقديم طلب التوضيح من عضو في المجموعة غير العضو الممثل باستخدام حساب إمارات تاكس ورقم التسجيل الخاصَّين بالمجموعة. [AE-PRIVATE-CLARIFICATIONS#p23:L5-L8]\\n\\n### 2.3 الوكلاء الضريبيون والممثلون القانونيون\\n- يجوز لهم التقدم نيابةً عن الشخص أو المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L20]\\n- يجب أن يكون الوكيل **مسجلًا لدى الهيئة لنوع الضريبة المعني**. [AE-PRIVATE-CLARIFICATIONS#p10:L21-L23]\\n- يجب ذكر اسم دافع الضريبة ورقم تسجيله الضريبي في الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L22-L23]\\n- **لن تُقبَل** الطلبات من مستشاري الضرائب أو أشخاص ليسوا وكلاء ضريبيين أو ممثلين قانونيين. [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\\n\\n### 2.4 ضريبة القيمة المضافة والانتقائية: التسجيل ليس شرطًا\\nمؤهلون للتقدم **بغض النظر عن التسجيل**، شريطة أهلية المسألة. [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n---\\n\\n## 3. المسائل المؤهلة\\n\\nيجب استيفاء **جميع** الشروط الآتية: [AE-PRIVATE-CLARIFICATIONS#p12:L2-L12]\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| نوع الضريبة | ضريبة اتحادية أو غرامة إدارية ذات صلة (لا إعفاء منها) |\\n| التحديد | يشير بوضوح إلى نوع الضريبة |\\n| الارتباط بالمقدِّم | يتعلق بحقائق دافع الضريبة مقدم الطلب لا طرف ثالث |\\n| الاكتمال | يتضمن جميع المعلومات اللازمة لاتخاذ القرار |\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض وجوبي (يتعيَّن الرفض)\\n\\n**أ) مقدم الطلب غير مؤهل** [AE-PRIVATE-CLARIFICATIONS#p12:L16-L25]\\n- تقديم بدون إثبات التخويل.\\n- وكيل/ممثل لم يذكر تفاصيل دافع الضريبة.\\n- وكيل ضريبي **غير مسجل لنوع الضريبة المعني**.\\n- غير مسجل لضريبة الشركات (ما لم يتعلق الطلب بالتسجيل أو كان المقدم معفى). [AE-PRIVATE-CLARIFICATIONS#p13:L1-L2]\\n- شخص طبيعي يقدم طلبًا عن شخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\\n- **عضو في المجموعة الضريبية** غير العضو الممثل يتقدم بحساب أو رقم المجموعة. [AE-PRIVATE-CLARIFICATIONS#p13:L5-L7]\\n- مستشار ضريبي أو شخص غير مسجل وكيلًا ضريبيًا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\\n\\n**ب) خارج نطاق التوضيح** [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\\nترفض الهيئة وجوبًا الطلبات المتعلقة بـ: الاستثناءات الإدارية — الغرامات (تقسيط/إعفاء) — اتفاقيات التسعير المسبق (غير الأحادية المحلية) — تجزئة ضريبة المدخلات بآلية خاصة — شهادة النشاط التجاري — مسائل تكنولوجيا المعلومات — الحد الأدنى للضريبة التكميلية المحلية المؤهلة (باستثناء التسجيل، لحين إعلان الهيئة في الربع الرابع 2026) [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3] — إعادة النظر — مراجعة التقييم — شهادة الموطن الضريبي (باستثناء سؤال أهلية الحصول عليها). [AE-PRIVATE-CLARIFICATIONS#p14:L4-L7]\\n\\n**ج) عدم الرد على طلب المعلومات الإضافية** [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\nعدم الرد خلال **40 يوم عمل** من تاريخ إرسال طلب المعلومات يؤدي إلى الرفض الوجوبي.\\n\\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\\n\\n**أ) طلبات غير مكتملة أو غير صحيحة** [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n- غياب التحليل الفني أو البديل — عدم تقديم المستندات الداعمة — تناقض النموذج مع الملفات المرفقة — حقول غير مكتملة.\\n\\n**ب) غياب المسألة الحقيقية** [AE-PRIVATE-CLARIFICATIONS#p15:L10-L14]\\n- المسألة سبق توضيحها في دليل عام أو توضيح عام — أو تمت إجابتها مسبقًا لنفس المقدم.\\n\\n**ج) حالات تدقيق/تقييم** [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n- صدر تقييم ضريبي مسبق عن نفس المسألة — أو المقدم يخضع لتدقيق يتعلق بذات الموضوع.\\n\\n**د) حالات أخرى** [AE-PRIVATE-CLARIFICATIONS#p16:L11-L28]\\n- سيناريو افتراضي لم يُدرَس بجدية — مشورة ضريبية — تأكيد وقائع تتطلب تدقيقًا — تأكيد السعر المحايد — **تعدد الضرائب مع تباين المسائل** (يلزم تقديم طلبين منفصلين) — عمليات إدارية — تخطيط/تجنب/تهرب ضريبي.\\n\\n> في حال الرفض: لن تُردّ الرسوم إلا وفق الاستثناءات في القسم 8. [AE-PRIVATE-CLARIFICATIONS#p17:L7]\\n\\n---\\n\\n## 5. عملية تقديم الطلب\\n\\n### 5.1 المنصة\\nتُقبَل الطلبات **فقط** عبر منصة **إمارات تاكس** بحساب مستخدم. [AE-PRIVATE-CLARIFICATIONS#p18:L2]\\n\\n### 5.2 اللغة: الطلب يحدد لغة الرد\\nيمكن تقديم الطلب بالعربية أو الإنجليزية. **يصدر التوضيح بذات لغة الطلب.** اختر اللغة قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 5.3 محتوى الطلب والخطاب التوضيحي\\nيتضمن الطلب: [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\\n1. **خطاب توضيحي** — حقائق أساسية، استفسار فني محدد، التشريعات المدروسة، رأي مقدم الطلب، معاملة ضريبية بديلة.\\n2. **أدلة مستندية** — عقود، فواتير، مراسلات.\\n3. **مشورة ضريبية** من أطراف ثالثة إن وجدت.\\n\\n**هيكل الخطاب التوضيحي المقترح:** [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\\n- **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة أم مستمرة، سابقة/حالية/مستقبلية).\\n- **الطلب:** أسئلة محددة ومرقَّمة، لا عامة.\\n- **التشريعات المدروسة:** مواد وبنود بعينها مع الأدلة الإرشادية ذات الصلة.\\n- **التحليل الفني واستنتاج مقدم الطلب.** [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\\n- **المعاملة البديلة:** تحليل مفصّل وشرح سبب كون المعاملة المقترحة أكثر ملاءمة. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\\n\\n**رفع الملفات:** صيغ Excel/JPEG/JPG/PDF/PNG. **الحد الأقصى: 5 ميجا بايت للملف الواحد.** [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 5.4 مهلة إتمام المسودة\\n**40 يوم عمل** من بدء العملية؛ بعدها يُغلَق الطلب. [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9]\\n\\n### 5.5 وقت الاستلام\\nالطلبات الواردة بعد 3:00 مساءً تُعامَل كأنها استُلِمت يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n---\\n\\n## 6. الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب بنوع ضريبة **واحد** | **1,500 درهم** |\\n| طلب بأكثر من نوع ضريبة | **2,250 درهم** |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] — السند: قرار مجلس الوزراء رقم (65) لسنة 2020.\\n\\n**الدفع:** عبر إمارات تاكس فقط ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L5-L6]\\n\\n**عند تعدد الضرائب:** تُصدَر توضيحات **منفصلة** لكل نوع ضريبة يشمله الطلب. [AE-PRIVATE-CLARIFICATIONS#p20:L11]\\n\\n---\\n\\n## 7. مدد الرد\\n\\n| المرحلة | المدة | السبب/السند |\\n|---|---|---|\\n| مهلة مقدم الطلب للرد على طلب المعلومات الإضافية | **40 يوم عمل** من تاريخ الطلب | قرار الهيئة رقم (5) لسنة 2021 [AE-PRIVATE-CLARIFICATIONS#p14:L12-L13] |\\n| إصدار التوضيح (من تاريخ استلام الطلب) | **60 يوم عمل** | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\\n| إصدار التوضيح عند طلب معلومات إضافية | **60 يوم عمل** من تاريخ استلام المعلومات | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\\n\\n> في المسائل المعقدة (استشارة جهات أخرى)، يجوز للهيئة طلب تمديد المهلة. [AE-PRIVATE-CLARIFICATIONS#p20:L14-L15]\\n\\n---\\n\\n## 8. سحب الطلب واسترداد الرسوم\\n\\n### 8.1 حق السحب\\nيُسمح بسحب الطلب في أي وقت. [AE-PRIVATE-CLARIFICATIONS#p19:L17-L18]\\n\\n### 8.2 حالات الاسترداد التلقائي\\nتُردّ الرسوم تلقائيًا (دون طلب منفصل) إذا قررت الهيئة عدم إصدار التوضيح وتحقق أحد هذه الأسباب: [AE-PRIVATE-CLARIFICATIONS#p21:L2-L13]\\n\\n| سبب الاسترداد | التفصيل |\\n|---|---|\\n| سحب مبكر | خلال **يومي عمل** من تاريخ التقديم |\\n| عدم التسجيل لضريبة الشركات | مقدم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسألة غير التسجيل |\\n| خضوع التدقيق | مقدم الطلب يخضع للتدقيق وقت التقديم |\\n| قرار هيئة | الطلب عن إجراءات تطبيق قرار صادر عن الهيئة |\\n| طلب مكرر | مكرر لطلب آخر عن ذات الموضوع والمستندات والهيئة تعمل عليه |\\n| تعديل تشريعي معلق | موضوع الطلب تنسّق الهيئة مع وزارة المالية بشأنه لتعديل التشريع |\\n\\nأما السحب **بعد يومي عمل** أو الطلب عن مسألة سبق توضيحها في دليل عام — فلن تُردّ الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n### 8.3 مبلغ الاسترداد عند تعدد الضرائب\\n\\n| الحالة | المبلغ المستردّ |\\n|---|---|\\n| طلب بضريبة واحدة لم يُصدَر توضيح | **1,500 درهم** كاملًا |\\n| طلب بأكثر من ضريبة لم يُصدَر أي توضيح | **2,250 درهم** كاملًا |\\n| طلب بأكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | **750 درهم** (الفارق بين 2,250 و1,500) |\\n| طلب بأكثر من نوعين وصدر توضيحان | **لا يُستردّ أي مبلغ** |\\n\\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9] — السند: قرار الهيئة رقم (5) لسنة 2024 مع قرار مجلس الوزراء رقم (65) لسنة 2020. [AE-PRIVATE-CLARIFICATIONS#p21:L22-L25]\\n\\n---\\n\\n## 9. حدود الاعتماد على التوضيح\\n\\n### 9.1 الإلزام الإداري\\nتلتزم الهيئة إداريًا باتباع الموقف الوارد في التوضيح إذا كانت الظروف **متطابقة جوهريًا** مع ما نُصَّ عليه في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L17-L18]\\n\\n### 9.2 البطلان من الأساس\\nيُعامَل التوضيح كأنه لم يُصدَر في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n- حقائق الطلب **مختلفة عن المعاملة التي تمت فعلًا**.\\n- وجود **احتيال أو تحريف أو عدم إفشاء** حقيقة جوهرية.\\n- عدم استيفاء أي شرط أو افتراض منصوص عليه في التوضيح.\\n\\n### 9.3 توقف العمل بالتوضيح\\nيتوقف التوضيح (دون بطلانه من الأساس) في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n- **إلغاء أو تعديل** التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي** يتضمن موقفًا معدَّلًا بعد صدور التوضيح.\\n\\n> الهيئة **لا تلتزم** بإخطار مقدم الطلب عند توقف العمل؛ مقدم الطلب مسؤول عن متابعة التغييرات بنفسه. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 سحب الهيئة للتوضيح\\nيجوز للهيئة سحب التوضيح. يجوز الاعتماد عليه **حتى تاريخ سريان السحب**. التوضيح اللاحق يحل محل السابق اعتبارًا من التاريخ المحدد فيه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n> **تنبيه حول الإعلانات اللاحقة:** ورود الإشارة إلى صدور توضيح عام لاحق في وثيقة المصدر لا يستلزم النفاذ الفعلي لأي إعلان بعينه؛ يتوقف ذلك على نص الإعلان ذاته لا على تاريخ حفظ الدليل.\\n\\n---\\n\\n## 10. الأخطاء الشائعة\\n\\n[AE-PRIVATE-CLARIFICATIONS#p23:L2-L26]\\n- تقديم الطلب باسم شخص طبيعي وهو يتعلق بشخص اعتباري.\\n- تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل.\\n- تقديم الطلب من مستشار ضريبي ليس وكيلًا مسجلًا.\\n- عدم استكمال النموذج أو الاكتفاء بالإحالة إلى خطاب مرفق.\\n- غياب الخطاب التوضيحي أو قصور المعلومات الأساسية.\\n- تعارض بين النموذج والخطاب والمستندات.\\n- غياب التحليل الفني والمعاملة البديلة.\\n- الاستناد إلى قوانين ضريبية غير إماراتية.\\n- التقدم بشأن مسائل سبق توضيحها أو لطلب استثناءات/إعفاءات/استرداد ضريبة.\\n\\n---\\n\\n## 11. المجهولات (unknown_inputs)\\n\\nلا تكفي الأدلة المتاحة لتحديد المعلومات الآتية:\\n\\n| المفتاح | السبب |\\n|---|---|\\n| `applicant_identity` | تُحدَّد في كل حالة على حدة وفق وضع دافع الضريبة الفعلي |\\n| `tax_group_membership` | حقيقة واقعية لا تُحسم بالدليل الإرشادي وحده |\\n| `designated_entity` | يُحدَّد بتعيين رسمي لا بالدليل |\\n| `facts_and_documents` | تتباين بحسب كل طلب |\\n| `later_scope_announcement` | يستلزم نص الإعلان ذاته لتحديد نطاقه، لا تاريخ حفظ الدليل |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_HuCWCCQrIUrupvF00hRYOT",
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
          "toolUseId": "tooluse_HuCWCCQrIUrupvF00hRYOT",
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
    "input_tokens": 70410,
    "output_tokens": 463,
    "total_tokens": 70873,
    "provider_total_tokens": 70873,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 62200,
    "cache_write_input_tokens": 8209
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.118165928000053
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحاول تحديد سبب الخطأ — ربما هناك حرف غير صالح في أسماء الملفات أو محتواها. سأجرب بدون الخطوط العريضة في الجداول وبتبسيط:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "uae-clarification-v2",
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"vat_group\",\n  \"single_tax_fee_aed\": 1500,\n  \"multi_tax_fee_aed\": 2250,\n  \"partial_refund_aed\": 750,\n  \"draft_deadline_workdays\": 40,\n  \"information_reply_workdays\": 40,\n  \"response_workdays\": 60,\n  \"withdrawal_refund_window_workdays\": 2,\n  \"upload_limit_mb\": 5,\n  \"request_language_controls_answer\": true,\n  \"unknown_inputs\": {\n    \"applicant_identity\": null,\n    \"tax_group_membership\": null,\n    \"designated_entity\": null,\n    \"facts_and_documents\": null,\n    \"later_scope_announcement\": null\n  }\n}\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_yQdLnJMBpMLgxB0PDqIQQg",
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
        "inputTokens": 8209,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 62200,
    "cacheReadInputTokens": 62200,
    "cacheWriteInputTokenCount": 8209,
    "cacheWriteInputTokens": 8209,
    "inputTokens": 1,
    "outputTokens": 463,
    "serverToolUsage": {},
    "totalTokens": 70873
  },
  "metrics": {
    "latencyMs": 4642
  }
}
```

### Model text, verbatim

أحاول تحديد سبب الخطأ — ربما هناك حرف غير صالح في أسماء الملفات أو محتواها. سأجرب بدون الخطوط العريضة في الجداول وبتبسيط:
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
        "text": "أحاول تحديد سبب الخطأ — ربما هناك حرف غير صالح في أسماء الملفات أو محتواها. سأجرب بدون الخطوط العريضة في الجداول وبتبسيط:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "uae-clarification-v2",
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"vat_group\",\n  \"single_tax_fee_aed\": 1500,\n  \"multi_tax_fee_aed\": 2250,\n  \"partial_refund_aed\": 750,\n  \"draft_deadline_workdays\": 40,\n  \"information_reply_workdays\": 40,\n  \"response_workdays\": 60,\n  \"withdrawal_refund_window_workdays\": 2,\n  \"upload_limit_mb\": 5,\n  \"request_language_controls_answer\": true,\n  \"unknown_inputs\": {\n    \"applicant_identity\": null,\n    \"tax_group_membership\": null,\n    \"designated_entity\": null,\n    \"facts_and_documents\": null,\n    \"later_scope_announcement\": null\n  }\n}\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_yQdLnJMBpMLgxB0PDqIQQg",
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
          "toolUseId": "tooluse_yQdLnJMBpMLgxB0PDqIQQg",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "d10f3de559b33a5d6650ea222edf92f439838db96564cfbf93be077cfe950c23",
                    "bytes": 515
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
  "number": 32,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 71148,
    "output_tokens": 165,
    "total_tokens": 71313,
    "provider_total_tokens": 71313,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 70409,
    "cache_write_input_tokens": 736
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4352618209995853
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ أولًا الصفحات المتعلقة بالضريبة التكميلية للتحقق من كل التفاصيل قبل الكتابة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 10,
              "start_line": 17,
              "max_lines": 28
            },
            "name": "read_document",
            "toolUseId": "tooluse_xb3TjoROTr1bN8MS2BW6dE",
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
        "inputTokens": 736,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 70409,
    "cacheReadInputTokens": 70409,
    "cacheWriteInputTokenCount": 736,
    "cacheWriteInputTokens": 736,
    "inputTokens": 3,
    "outputTokens": 165,
    "serverToolUsage": {},
    "totalTokens": 71313
  },
  "metrics": {
    "latencyMs": 1939
  }
}
```

### Model text, verbatim

سأقرأ أولًا الصفحات المتعلقة بالضريبة التكميلية للتحقق من كل التفاصيل قبل الكتابة.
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
        "text": "سأقرأ أولًا الصفحات المتعلقة بالضريبة التكميلية للتحقق من كل التفاصيل قبل الكتابة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 10,
            "start_line": 17,
            "max_lines": 28
          },
          "name": "read_document",
          "toolUseId": "tooluse_xb3TjoROTr1bN8MS2BW6dE",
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
          "toolUseId": "tooluse_xb3TjoROTr1bN8MS2BW6dE",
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
                "start_line": 17,
                "end_line": 24,
                "next_line": null,
                "lines": [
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
  "number": 33,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72269,
    "output_tokens": 109,
    "total_tokens": 72378,
    "provider_total_tokens": 72378,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 71145,
    "cache_write_input_tokens": 1123
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8650217989998055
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
              "page": 11,
              "start_line": 18,
              "max_lines": 28
            },
            "name": "read_document",
            "toolUseId": "tooluse_8UrwDPsjGn4oqfjE51aB3x",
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
        "inputTokens": 1123,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 71145,
    "cacheReadInputTokens": 71145,
    "cacheWriteInputTokenCount": 1123,
    "cacheWriteInputTokens": 1123,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 72378
  },
  "metrics": {
    "latencyMs": 1311
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 11,
            "start_line": 18,
            "max_lines": 28
          },
          "name": "read_document",
          "toolUseId": "tooluse_8UrwDPsjGn4oqfjE51aB3x",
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
          "toolUseId": "tooluse_8UrwDPsjGn4oqfjE51aB3x",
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
                "start_line": 18,
                "end_line": 28,
                "next_line": null,
                "lines": [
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
  "number": 34,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 73344,
    "output_tokens": 109,
    "total_tokens": 73453,
    "provider_total_tokens": 73453,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72268,
    "cache_write_input_tokens": 1075
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1810423289998653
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
            "toolUseId": "tooluse_hCbWpAKpbHrXJEFffOlMHh",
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
        "inputTokens": 1075,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72268,
    "cacheReadInputTokens": 72268,
    "cacheWriteInputTokenCount": 1075,
    "cacheWriteInputTokens": 1075,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 73453
  },
  "metrics": {
    "latencyMs": 1715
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 29,
            "page": 13,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_hCbWpAKpbHrXJEFffOlMHh",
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
          "toolUseId": "tooluse_hCbWpAKpbHrXJEFffOlMHh",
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
  "number": 35,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 75577,
    "output_tokens": 109,
    "total_tokens": 75686,
    "provider_total_tokens": 75686,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 73343,
    "cache_write_input_tokens": 2233
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9620771969994166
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
            "toolUseId": "tooluse_g4tyYb49N43wst80X3mZh0",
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
    "cacheReadInputTokenCount": 73343,
    "cacheReadInputTokens": 73343,
    "cacheWriteInputTokenCount": 2233,
    "cacheWriteInputTokens": 2233,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 75686
  },
  "metrics": {
    "latencyMs": 1450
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 10,
            "page": 14,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_g4tyYb49N43wst80X3mZh0",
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
          "toolUseId": "tooluse_g4tyYb49N43wst80X3mZh0",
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
  "number": 36,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 76615,
    "output_tokens": 93,
    "total_tokens": 76708,
    "provider_total_tokens": 76708,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 75576,
    "cache_write_input_tokens": 1038
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.145853989999523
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
              "query": "الضريبة التكميلية وكيل ضريبي مسجل",
              "document_id": "AE-PRIVATE-CLARIFICATIONS"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_v2LAgsgCi6UsM7UyM4i1ig",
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
    "cacheReadInputTokenCount": 75576,
    "cacheReadInputTokens": 75576,
    "cacheWriteInputTokenCount": 1038,
    "cacheWriteInputTokens": 1038,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 76708
  },
  "metrics": {
    "latencyMs": 1688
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
            "query": "الضريبة التكميلية وكيل ضريبي مسجل",
            "document_id": "AE-PRIVATE-CLARIFICATIONS"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_v2LAgsgCi6UsM7UyM4i1ig",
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
          "toolUseId": "tooluse_v2LAgsgCi6UsM7UyM4i1ig",
          "content": [
            {
              "json": {
                "query": "الضريبة التكميلية وكيل ضريبي مسجل",
                "normalized_terms": [
                  "الضريبة",
                  "التكميلية",
                  "وكيل",
                  "ضريبي",
                  "مسجل"
                ],
                "offset": 0,
                "total_matches": 4,
                "next_offset": null,
                "matches": [
                  {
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
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": null,
                    "lines": [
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
                  },
                  {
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
                    "start_line": 21,
                    "end_line": 27,
                    "next_line": null,
                    "lines": [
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
                  },
                  {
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
                    "start_line": 5,
                    "end_line": 12,
                    "next_line": 13,
                    "lines": [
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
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
                    "start_line": 9,
                    "end_line": 16,
                    "next_line": 17,
                    "lines": [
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 37,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 80375,
    "output_tokens": 111,
    "total_tokens": 80486,
    "provider_total_tokens": 80486,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 76614,
    "cache_write_input_tokens": 3760
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8839753019992713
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
              "query": "الكيان المبلغ المعين المحلي حساب رقم تسجيل ضريبي الركيزة الثانية"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_9TXchuZwQ5IPF0NwJhuiPg",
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
        "inputTokens": 3760,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 76614,
    "cacheReadInputTokens": 76614,
    "cacheWriteInputTokenCount": 3760,
    "cacheWriteInputTokens": 3760,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 80486
  },
  "metrics": {
    "latencyMs": 1410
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
            "query": "الكيان المبلغ المعين المحلي حساب رقم تسجيل ضريبي الركيزة الثانية"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_9TXchuZwQ5IPF0NwJhuiPg",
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
          "toolUseId": "tooluse_9TXchuZwQ5IPF0NwJhuiPg",
          "content": [
            {
              "json": {
                "query": "الكيان المبلغ المعين المحلي حساب رقم تسجيل ضريبي الركيزة الثانية",
                "normalized_terms": [
                  "الكيان",
                  "المبلغ",
                  "المعين",
                  "المحلي",
                  "حساب",
                  "رقم",
                  "تسجيل",
                  "ضريبي",
                  "الركيزة",
                  "الثانية"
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
  "number": 38,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 80628,
    "output_tokens": 95,
    "total_tokens": 80723,
    "provider_total_tokens": 80723,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 80374,
    "cache_write_input_tokens": 253
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6281880249998721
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
              "query": "كيان مبلغ معين محلي حساب ركيزة ثانية"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_74upGovd9tgPjrf2aHMbrQ",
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
        "inputTokens": 253,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 80374,
    "cacheReadInputTokens": 80374,
    "cacheWriteInputTokenCount": 253,
    "cacheWriteInputTokens": 253,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 80723
  },
  "metrics": {
    "latencyMs": 1206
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
            "query": "كيان مبلغ معين محلي حساب ركيزة ثانية"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_74upGovd9tgPjrf2aHMbrQ",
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
          "toolUseId": "tooluse_74upGovd9tgPjrf2aHMbrQ",
          "content": [
            {
              "json": {
                "query": "كيان مبلغ معين محلي حساب ركيزة ثانية",
                "normalized_terms": [
                  "كيان",
                  "مبلغ",
                  "معين",
                  "محلي",
                  "حساب",
                  "ركيزة",
                  "ثانية"
                ],
                "offset": 0,
                "total_matches": 4,
                "next_offset": null,
                "matches": [
                  {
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
                    "start_line": 5,
                    "end_line": 12,
                    "next_line": 13,
                    "lines": [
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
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
                    "start_line": 9,
                    "end_line": 16,
                    "next_line": 17,
                    "lines": [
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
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
                    "start_line": 13,
                    "end_line": 20,
                    "next_line": 21,
                    "lines": [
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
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
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 39,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 84595,
    "output_tokens": 95,
    "total_tokens": 84690,
    "provider_total_tokens": 84690,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 80627,
    "cache_write_input_tokens": 3967
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9359958190007092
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
              "query": "كيان مستثنى كيان استثماري الضريبة التكميلية"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_AD8ABW4tfh5LEGagjodf1b",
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
        "inputTokens": 3967,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 80627,
    "cacheReadInputTokens": 80627,
    "cacheWriteInputTokenCount": 3967,
    "cacheWriteInputTokens": 3967,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 84690
  },
  "metrics": {
    "latencyMs": 1463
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
            "query": "كيان مستثنى كيان استثماري الضريبة التكميلية"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_AD8ABW4tfh5LEGagjodf1b",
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
          "toolUseId": "tooluse_AD8ABW4tfh5LEGagjodf1b",
          "content": [
            {
              "json": {
                "query": "كيان مستثنى كيان استثماري الضريبة التكميلية",
                "normalized_terms": [
                  "كيان",
                  "مستثني",
                  "استثماري",
                  "الضريبة",
                  "التكميلية"
                ],
                "offset": 0,
                "total_matches": 2,
                "next_offset": null,
                "matches": [
                  {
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
                    "start_line": 13,
                    "end_line": 20,
                    "next_line": 21,
                    "lines": [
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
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
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 40,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 86422,
    "output_tokens": 101,
    "total_tokens": 86523,
    "provider_total_tokens": 86523,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 84594,
    "cache_write_input_tokens": 1827
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0190592270000707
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
              "query": "الضريبة التكميلية الحد الادنى ربع رابع 2026 اعلان"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_sMY6n7XZz56512JlPD8DWX",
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
        "inputTokens": 1827,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 84594,
    "cacheReadInputTokens": 84594,
    "cacheWriteInputTokenCount": 1827,
    "cacheWriteInputTokens": 1827,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 86523
  },
  "metrics": {
    "latencyMs": 1524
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
            "query": "الضريبة التكميلية الحد الادنى ربع رابع 2026 اعلان"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_sMY6n7XZz56512JlPD8DWX",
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
          "toolUseId": "tooluse_sMY6n7XZz56512JlPD8DWX",
          "content": [
            {
              "json": {
                "query": "الضريبة التكميلية الحد الادنى ربع رابع 2026 اعلان",
                "normalized_terms": [
                  "الضريبة",
                  "التكميلية",
                  "الحد",
                  "الادني",
                  "ربع",
                  "رابع",
                  "2026",
                  "اعلان"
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
  "number": 41,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 86640,
    "output_tokens": 90,
    "total_tokens": 86730,
    "provider_total_tokens": 86730,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 86421,
    "cache_write_input_tokens": 218
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8525451109999267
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
              "query": "حد ادنى تكميلية ربع رابع 2026"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_6bLdOvCTwYnzwoFaqM0bf2",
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
        "inputTokens": 218,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 86421,
    "cacheReadInputTokens": 86421,
    "cacheWriteInputTokenCount": 218,
    "cacheWriteInputTokens": 218,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 86730
  },
  "metrics": {
    "latencyMs": 1321
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "query": "حد ادنى تكميلية ربع رابع 2026"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_6bLdOvCTwYnzwoFaqM0bf2",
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
          "toolUseId": "tooluse_6bLdOvCTwYnzwoFaqM0bf2",
          "content": [
            {
              "json": {
                "query": "حد ادنى تكميلية ربع رابع 2026",
                "normalized_terms": [
                  "حد",
                  "ادني",
                  "تكميلية",
                  "ربع",
                  "رابع",
                  "2026"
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
  "number": 42,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 86824,
    "output_tokens": 102,
    "total_tokens": 86926,
    "provider_total_tokens": 86926,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 86639,
    "cache_write_input_tokens": 184
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7799727929996152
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
              "query": "تشريع الحد الادنى للضريبة التكميلية طلبات توضيح الربع"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_OmXQqX85yJeuuyzlWLs5yf",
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
    "cacheReadInputTokenCount": 86639,
    "cacheReadInputTokens": 86639,
    "cacheWriteInputTokenCount": 184,
    "cacheWriteInputTokens": 184,
    "inputTokens": 1,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 86926
  },
  "metrics": {
    "latencyMs": 1301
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
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "query": "تشريع الحد الادنى للضريبة التكميلية طلبات توضيح الربع"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_OmXQqX85yJeuuyzlWLs5yf",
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
          "toolUseId": "tooluse_OmXQqX85yJeuuyzlWLs5yf",
          "content": [
            {
              "json": {
                "query": "تشريع الحد الادنى للضريبة التكميلية طلبات توضيح الربع",
                "normalized_terms": [
                  "تشريع",
                  "الحد",
                  "الادني",
                  "للضريبة",
                  "التكميلية",
                  "طلبات",
                  "توضيح",
                  "الربع"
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
  "number": 43,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 87047,
    "output_tokens": 89,
    "total_tokens": 87136,
    "provider_total_tokens": 87136,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 86823,
    "cache_write_input_tokens": 223
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.765723474999504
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
              "query": "سنة 2026 الربع الرابع تاريخ"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_ZEVnN5xZEAyNFD2R5XDfjn",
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
        "inputTokens": 223,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 86823,
    "cacheReadInputTokens": 86823,
    "cacheWriteInputTokenCount": 223,
    "cacheWriteInputTokens": 223,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 87136
  },
  "metrics": {
    "latencyMs": 1312
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "query": "سنة 2026 الربع الرابع تاريخ"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_ZEVnN5xZEAyNFD2R5XDfjn",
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
          "toolUseId": "tooluse_ZEVnN5xZEAyNFD2R5XDfjn",
          "content": [
            {
              "json": {
                "query": "سنة 2026 الربع الرابع تاريخ",
                "normalized_terms": [
                  "سنة",
                  "2026",
                  "الربع",
                  "الرابع",
                  "تاريخ"
                ],
                "offset": 0,
                "total_matches": 1,
                "next_offset": null,
                "matches": [
                  {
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
                    "end_line": 8,
                    "next_line": 9,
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
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 44,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 88039,
    "output_tokens": 9732,
    "total_tokens": 97771,
    "provider_total_tokens": 97771,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 87046,
    "cache_write_input_tokens": 992
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 95.21036859000014
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جمعت كل المعلومات الضرورية. الآن أحفظ الملفَّين المحدَّثَين معًا في مراجعة كاملة."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "uae-clarification-top-up-v1",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"top_up_tax\",\n  \"single_tax_fee_aed\": 1500,\n  \"multi_tax_fee_aed\": 2250,\n  \"partial_refund_aed\": 750,\n  \"draft_deadline_workdays\": 40,\n  \"information_reply_workdays\": 40,\n  \"response_workdays\": 60,\n  \"withdrawal_refund_window_workdays\": 2,\n  \"upload_limit_mb\": 5,\n  \"request_language_controls_answer\": true,\n  \"unknown_inputs\": {\n    \"applicant_identity\": null,\n    \"tax_group_membership\": null,\n    \"designated_entity\": null,\n    \"facts_and_documents\": null,\n    \"later_scope_announcement\": null\n  },\n  \"_citations\": {\n    \"scope_top_up_tax\": \"AE-PRIVATE-CLARIFICATIONS#p11:L18-L20\",\n    \"designated_entity_rule\": \"AE-PRIVATE-CLARIFICATIONS#p10:L17-L18\",\n    \"designated_entity_account\": \"AE-PRIVATE-CLARIFICATIONS#p13:L15-L17\",\n    \"top_up_scope_limit_registration_only\": \"AE-PRIVATE-CLARIFICATIONS#p14:L1-L3\",\n    \"single_tax_fee_aed\": \"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\",\n    \"multi_tax_fee_aed\": \"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\",\n    \"partial_refund_aed\": \"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\",\n    \"draft_deadline_workdays\": \"AE-PRIVATE-CLARIFICATIONS#p19:L8-L9\",\n    \"information_reply_workdays\": \"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\",\n    \"response_workdays\": \"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\",\n    \"withdrawal_refund_window_workdays\": \"AE-PRIVATE-CLARIFICATIONS#p19:L17-L19\",\n    \"upload_limit_mb\": \"AE-PRIVATE-CLARIFICATIONS#p18:L23-L24\",\n    \"request_language_controls_answer\": \"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\"\n  }\n}\n"
                },
                {
                  "name": "guide.md",
                  "content": "# دليل تقديم طلب التوضيح الضريبي الخاص — الضريبة التكميلية\n## الإمارات العربية المتحدة | TPGPC1 يوليو 2026\n\n> **المصدر الوحيد:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026، الهيئة الاتحادية للضرائب.\n> هذا الدليل غير ملزم قانونًا ولا يُغني عن المشورة الضريبية أو القانونية.\n> لا تشمله بيانات كيان أو معاملة حقيقية. لم يصدر إعلان أحدث وفق المعلومات المتاحة.\n\n---\n\n## 1. ما هو التوضيح الخاص؟\n\nمستند رسمي مختوم وموقَّع من المدير العام للهيئة (أو من ينوب عنه)، يصدر ردًّا على طلب من شخص محدد بشأن المعاملة الضريبية لمعاملات بعينها. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\n\n- يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق، لكنها قد تطلب معلومات إضافية. [AE-PRIVATE-CLARIFICATIONS#p8:L12-L14]\n- ينطبق التوضيح على مقدم الطلب المحدد، وعلى أسئلته وحقائقه، ولنوع الضريبة المحدد فقط. **لا يجوز لأي شخص آخر استخدامه.** [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\n- **لا يُعدّ قرارًا رسميًا** من الهيئة، لا يخضع لإجراءات تسوية النزاعات ولا يمكن طلب إعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\n\n---\n\n## 2. من يُقدِّم الطلب وبأي حساب؟\n\n### 2.1 قاعدة الأهلية الخاصة بالضريبة التكميلية\n\nيجوز **فقط للمقدمين المسجَّلين للضريبة التكميلية** التقدم بطلب توضيح بشأنها، **باستثناء** الحالتين الآتيتين اللتين تُجيزان التقدم دون تسجيل: [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\n\n- الطلب متعلق بالتسجيل ذاته.\n- مقدم الطلب هو **كيان مستثنى** (المادة 5-1 من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة).\n- أو مقدم الطلب هو **كيان استثماري موجود في الدولة** (المادة 3-2 من ذات التشريع). [AE-PRIVATE-CLARIFICATIONS#p11:L25-L27]\n\n### 2.2 حالة الكيان المبلغ المعين المحلي — التركيز الرئيسي\n\n**مَن يُقدِّم:** عند تعيين كيان مبلغ معين محلي، يكون **الكيان المبلغ المعين المحلي وحده** هو الذي يجوز له تقديم طلب التوضيح نيابةً عن أي كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\n\n**بأي حساب:** يجب تقديم الطلب من خلال **حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الذي صدر للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L15-L17]\n\n**سبب هذا الاشتراط:** إذا كان مقدم الطلب مسجلًا لنوع الضريبة ذي الصلة ولم يقدم الطلب عبر حسابه الشخصي المخصص على المنصة، سيُرفَض الطلب وجوبًا. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\n\n> **سبب الرفض الوجوبي المقابل:** يُرفَض طلب التوضيح إذا قدّمه كيان عضو في مجموعة المؤسسات متعددة الجنسيات بدلًا من الكيان المبلغ المعين المحلي، أو قدّمه الكيان المبلغ المعين المحلي من حساب غير مخصص للضريبة التكميلية للركيزة الثانية على مستوى المجموعة. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n\n### 2.3 الوكلاء الضريبيون والممثلون القانونيون\n\n- يجوز للوكيل الضريبي أو الممثل القانوني التقدم نيابةً عن الشخص. [AE-PRIVATE-CLARIFICATIONS#p10:L20]\n- **الوكيل المؤهل للضريبة التكميلية:** يجوز للوكيل الضريبي المسجَّل لدى الهيئة لضريبة الشركات تقديم طلب توضيح بشأن الضريبة التكميلية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\n- يجب ذكر اسم دافع الضريبة ورقم تسجيله الضريبي في الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L22-L23]\n- **لن تُقبَل** الطلبات من مستشاري الضرائب أو أشخاص غير مسجَّلين وكلاء ضريبيين أو غير معيَّنين ممثلين قانونيين. [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\n\n---\n\n## 3. حدود المسائل المقبولة بالإصدار الحالي\n\n### 3.1 قيد جوهري: الحد الأدنى للضريبة التكميلية المحلية المؤهلة\n\nيقع **الحد الأدنى للضريبة التكميلية المحلية المؤهلة خارج نطاق** خدمة التوضيح **بالكامل** في الإصدار الحالي، باستثناء الاستفسارات المتعلقة بالتسجيل فقط. ستُعلن الهيئة عن تاريخ قبول طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الأدنى في **الربع الرابع من سنة 2026**. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n> **تنبيه حول الإعلان المنتظر:** الوثيقة المصدر تُشير إلى إعلان مرتقب لكنه لم يصدر وفق المعلومات المتاحة. لا يستلزم ذكر الموعد في الدليل نفاذ أي إعلان بعينه؛ يتوقف ذلك على نص الإعلان ذاته لا على تاريخ حفظ الدليل.\n\n### 3.2 المسائل المؤهلة العامة\n\nلكي تكون أي مسألة تتعلق بالضريبة التكميلية مؤهلة، يجب استيفاء **جميع** الشروط الآتية: [AE-PRIVATE-CLARIFICATIONS#p12:L2-L12]\n\n- يتعلق الطلب بضريبة اتحادية أو غرامة إدارية ذات صلة (لا إعفاء منها).\n- يشير بوضوح إلى نوع الضريبة (الضريبة التكميلية).\n- يتعلق بالتشريعات كما تنطبق على حقائق دافع الضريبة مقدم الطلب، لا طرف ثالث.\n- يتضمن جميع المعلومات اللازمة لاتخاذ القرار بشأن المعاملة الضريبية الصحيحة.\n\n---\n\n## 4. أسباب الرفض\n\n### 4.1 رفض وجوبي (يتعيَّن الرفض)\n\n**أ) مقدم الطلب غير مؤهل** [AE-PRIVATE-CLARIFICATIONS#p12:L16-L18]\n- تقديم الطلب دون إثبات التخويل.\n- وكيل/ممثل لم يذكر اسم دافع الضريبة ورقم تسجيله. [AE-PRIVATE-CLARIFICATIONS#p12:L19-L21]\n- وكيل ضريبي غير مسجَّل لدى الهيئة لنوع الضريبة المعني (مع التنبيه أن الوكيل المسجَّل لضريبة الشركات مؤهل). [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\n- شخص طبيعي يقدم طلبًا يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\n- **كيان عضو في مجموعة المؤسسات متعددة الجنسيات** بدلًا من الكيان المبلغ المعين المحلي المخصص. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n- مستشار ضريبي أو شخص غير مسجَّل وكيلًا ضريبيًا ولم يُعيَّن ممثلًا قانونيًا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\n\n**ب) خارج نطاق التوضيح وجوبًا** [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\nيشمل الحالات العامة:\n- الاستثناءات الإدارية.\n- الغرامات الإدارية (تقسيط أو إعفاء).\n- اتفاقيات التسعير المسبق (غير الأحادية المحلية).\n- تجزئة ضريبة المدخلات بآلية خاصة.\n- شهادة النشاط التجاري.\n- مسائل تكنولوجيا المعلومات.\n- **الحد الأدنى للضريبة التكميلية المحلية المؤهلة** (باستثناء التسجيل فقط). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n- إعادة النظر ومراجعة التقييم الضريبي.\n- شهادة الموطن الضريبي (باستثناء سؤال أهلية الحصول عليها). [AE-PRIVATE-CLARIFICATIONS#p14:L4-L7]\n\n**ج) عدم الرد على طلب المعلومات الإضافية** [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\nعدم الرد خلال **40 يوم عمل** من تاريخ إرسال الطلب يؤدي إلى الرفض الوجوبي.\n*(السند: قرار الهيئة رقم (5) لسنة 2021)* [AE-PRIVATE-CLARIFICATIONS#p20:L4-L5]\n\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\n\n**أ) طلبات غير مكتملة أو غير صحيحة** [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\n- غياب التحليل الفني الكافي مع الإشارات إلى النصوص القانونية.\n- غياب **التحليل الفني البديل**؛ غيابه يُشير إلى أن لا شك حقيقيًا في المسألة. [AE-PRIVATE-CLARIFICATIONS#p14:L23-L24]\n- عدم تقديم المستندات الداعمة (فواتير، عقود، إيصالات دفع). [AE-PRIVATE-CLARIFICATIONS#p15:L1-L2]\n- تناقض بين النموذج والمستندات المرفقة. [AE-PRIVATE-CLARIFICATIONS#p15:L6-L7]\n- حقول النموذج غير مكتملة؛ لا يكفي الإشارة إلى خطاب مرفق. [AE-PRIVATE-CLARIFICATIONS#p15:L3-L5]\n\n**ب) غياب المسألة الضريبية الحقيقية** [AE-PRIVATE-CLARIFICATIONS#p15:L10-L14]\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\n- تمت إجابة ذات المسألة في توضيح سابق لنفس مقدم الطلب.\n\n**ج) حالات تدقيق أو تقييم** [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\n- صدر تقييم ضريبي مسبق عن نفس المسألة لنفس المقدم.\n- مقدم الطلب يخضع لتدقيق/تقييم/تفتيش وكان الطلب يتعلق بالمسألة ذاتها.\n\n**د) حالات أخرى** [AE-PRIVATE-CLARIFICATIONS#p16:L11-L28]\n- سيناريو افتراضي لم يُدرَس بجدية؛ التوضيح ليس خدمة استشارية.\n- طلب مشورة ضريبية بدلًا من توضيح مسألة يحيط بها الشك.\n- تأكيد وقائع لا تُثبَت إلا أثناء تدقيق ضريبي.\n- تأكيد استيفاء معيار السعر المحايد في معاملة بين أطراف مرتبطة.\n- **تعدد الضرائب مع تباين المسائل:** يلزم تقديم طلبين منفصلين. [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\n- عمليات إدارية بحتة (تعديل بيانات تسجيل، كيفية التقدم لشهادة...). [AE-PRIVATE-CLARIFICATIONS#p17:L1-L3]\n- تخطيط أو تجنّب أو تهرب ضريبي. [AE-PRIVATE-CLARIFICATIONS#p17:L4-L6]\n\n> في حال الرفض: لن تُردّ الرسوم إلا وفق الاستثناءات في القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7]\n\n---\n\n## 5. عملية تقديم الطلب\n\n### 5.1 المنصة\nتُقبَل الطلبات **فقط** عبر منصة **إمارات تاكس** بحساب مستخدم. [AE-PRIVATE-CLARIFICATIONS#p18:L2]\n\n### 5.2 اللغة: الطلب يحدد لغة الرد\nيمكن تقديم الطلب بالعربية أو الإنجليزية. **يصدر التوضيح بذات لغة الطلب.** يجب اختيار اللغة قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\n\n### 5.3 محتوى الطلب والخطاب التوضيحي\nيجب تعبئة جميع الحقول الإلزامية وتحميل: [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\n\n1. **خطاب توضيحي** يتضمن الحقائق الأساسية، والاستفسار الفني المحدد، والتشريعات ذات الصلة، ورأي مقدم الطلب، وأي معاملة ضريبية بديلة.\n2. **أدلة مستندية** (عقود، فواتير، مراسلات).\n3. أي **مشورة ضريبية** من أطراف ثالثة.\n\n**هيكل الخطاب التوضيحي المقترح:** [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\n- **المعلومات الأساسية:** وصف كامل للمعاملة (الأطراف، مرة واحدة أم مستمرة، سابقة/حالية/مستقبلية).\n- **الطلب:** أسئلة محددة ومرقَّمة، لا عامة.\n- **التشريعات المدروسة:** مواد وبنود بعينها مع أدلة الهيئة الإرشادية ذات الصلة.\n- **التحليل الفني واستنتاج مقدم الطلب.** [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\n- **المعاملة البديلة:** تحليل مفصّل وشرح سبب كون المعاملة المقترحة أكثر ملاءمة. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\n\n**رفع الملفات:** صيغ Excel/JPEG/JPG/PDF/PNG. **الحد الأقصى: 5 ميجا بايت للملف الواحد.** [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\n\n### 5.4 مهلة إتمام المسودة\n**40 يوم عمل** من تاريخ بدء العملية عبر المنصة؛ بعدها يُغلَق الطلب تلقائيًا. [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9]\n\n### 5.5 وقت الاستلام\nالطلبات الواردة بعد **3:00 مساءً** تُعامَل كأنها استُلِمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\n\n---\n\n## 6. الرسوم\n\n| الحالة | الرسم |\n|---|---|\n| طلب بنوع ضريبة واحد | 1500 درهم لكل طلب |\n| طلب بأكثر من نوع ضريبة | 2250 درهم لكل طلب |\n\n[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] *(السند: قرار مجلس الوزراء رقم (65) لسنة 2020)*\n\n**الدفع:** عبر إمارات تاكس فقط ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L5-L6]\n\n**عند تعدد الضرائب:** تُصدَر توضيحات **منفصلة** لكل نوع ضريبة يشمله الطلب. [AE-PRIVATE-CLARIFICATIONS#p20:L11]\n\n---\n\n## 7. مدد الرد\n\n| المرحلة | المدة | السند |\n|---|---|---|\n| مهلة مقدم الطلب للرد على طلب المعلومات الإضافية | 40 يوم عمل من تاريخ الطلب | [AE-PRIVATE-CLARIFICATIONS#p14:L12-L13] |\n| إصدار التوضيح من تاريخ استلام الطلب | 60 يوم عمل | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\n| إصدار التوضيح عند طلب معلومات إضافية | 60 يوم عمل من تاريخ استلام المعلومات | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\n\nفي المسائل المعقدة التي تستوجب استشارة جهات أخرى، يجوز للهيئة طلب تمديد مهلة الإصدار. [AE-PRIVATE-CLARIFICATIONS#p20:L14-L15]\n\n---\n\n## 8. سحب الطلب واسترداد الرسوم\n\n### 8.1 حق السحب\nيُسمح بسحب الطلب في أي وقت. [AE-PRIVATE-CLARIFICATIONS#p19:L17-L18]\n\n### 8.2 حالات الاسترداد التلقائي\nتُردّ الرسوم تلقائيًا (دون طلب استرداد منفصل) إذا قررت الهيئة عدم إصدار التوضيح وتحقق أحد هذه الأسباب: [AE-PRIVATE-CLARIFICATIONS#p21:L2-L13]\n\n| سبب الاسترداد | التفصيل |\n|---|---|\n| سحب مبكر | خلال يومي عمل من تاريخ التقديم |\n| عدم التسجيل لضريبة الشركات | مقدم الطلب غير مسجل وكان الطلب عن مسألة غير التسجيل |\n| خضوع التدقيق | مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم |\n| قرار صادر عن الهيئة | الطلب يتعلق بإجراءات تطبيق قرار صادر عن الهيئة |\n| طلب مكرر | مكرر لطلب آخر عن ذات الموضوع والمستندات والهيئة تعمل عليه |\n| تعديل تشريعي معلق | موضوع الطلب تنسّق الهيئة مع وزارة المالية لتعديل تشريعه |\n\nأما السحب بعد يومي عمل أو الطلب عن مسألة سبق توضيحها في دليل عام — فلن تُردّ الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\n\n### 8.3 مبلغ الاسترداد عند تعدد الضرائب\n\n| الحالة | المبلغ المستردّ |\n|---|---|\n| طلب بضريبة واحدة لم يُصدَر توضيح | 1500 درهم كاملًا |\n| طلب بأكثر من ضريبة لم يُصدَر أي توضيح | 2250 درهم كاملًا |\n| طلب بأكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفارق بين 2250 و1500) |\n| طلب بأكثر من نوعين وصدر توضيحان | لا يُستردّ أي مبلغ |\n\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\n*(السند: قرار الهيئة رقم (5) لسنة 2024 بقراءة متزامنة مع قرار مجلس الوزراء رقم (65) لسنة 2020)* [AE-PRIVATE-CLARIFICATIONS#p21:L22-L25]\n\n---\n\n## 9. حدود الاعتماد على التوضيح\n\n### 9.1 الإلزام الإداري\nتلتزم الهيئة إداريًا باتباع الموقف الوارد في التوضيح إذا كانت الظروف **متطابقة جوهريًا** مع ما نُصَّ عليه في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L17-L18]\n\n### 9.2 البطلان من الأساس\nيُعامَل التوضيح كأنه لم يُصدَر في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\n- حقائق الطلب **مختلفة عن المعاملة التي تمت فعلًا**.\n- وجود **احتيال أو تحريف أو عدم إفشاء** حقيقة جوهرية.\n- عدم استيفاء أي شرط أو افتراض منصوص عليه في التوضيح.\n\n### 9.3 توقف العمل بالتوضيح\nيتوقف التوضيح (دون بطلانه من الأساس) في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\n- **إلغاء أو تعديل** التشريع الضريبي الذي بُني عليه.\n- صدور **توضيح عام أو دليل إرشادي** يتضمن موقفًا معدَّلًا بعد صدور التوضيح.\n\nالهيئة **لا تلتزم** بإخطار مقدم الطلب عند توقف العمل؛ تقع عليه مسؤولية متابعة التغييرات في القوانين وإرشادات الهيئة بنفسه. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\n\n### 9.4 سحب الهيئة للتوضيح\nيجوز للهيئة سحب التوضيح. يجوز الاعتماد عليه **حتى تاريخ سريان السحب**. التوضيح اللاحق يحل محل السابق اعتبارًا من التاريخ المحدد فيه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\n\n> **تنبيه حول الإعلانات اللاحقة:** ذكر الدليل لتاريخ إعلان مرتقب لا يستلزم نفاذه الفعلي؛ يتوقف ذلك على نص الإعلان ذاته لا على تاريخ حفظ الدليل.\n\n---\n\n## 10. الأخطاء الشائعة\n\n[AE-PRIVATE-CLARIFICATIONS#p23:L2-L26]\n- تقديم الطلب باسم شخص طبيعي وهو يتعلق بشخص اعتباري.\n- تقديم الطلب من كيان عضو في المجموعة بدلًا من الكيان المبلغ المعين المحلي.\n- تقديم الطلب من مستشار ضريبي غير مسجَّل وكيلًا.\n- عدم استكمال النموذج أو الاكتفاء بالإحالة إلى خطاب مرفق.\n- غياب الخطاب التوضيحي أو قصور المعلومات الأساسية.\n- تعارض بين النموذج والخطاب والمستندات.\n- غياب التحليل الفني والمعاملة البديلة.\n- الاستناد إلى قوانين ضريبية غير إماراتية.\n- التقدم بشأن مسائل سبق توضيحها أو لطلب استثناءات/إعفاءات/استرداد ضريبة.\n\n---\n\n## 11. المجهولات (unknown_inputs)\n\nلا تكفي الأدلة المتاحة لتحديد المعلومات الآتية، إذ تختص كل منها بحالة فردية أو بإعلان لم يصدر بعد:\n\n| المفتاح | السبب |\n|---|---|\n| applicant_identity | تُحدَّد في كل حالة وفق وضع دافع الضريبة الفعلي |\n| tax_group_membership | حقيقة واقعية لا تُحسم بالدليل الإرشادي وحده |\n| designated_entity | يُحدَّد بتعيين رسمي؛ لا بيانات كيان مقدمة |\n| facts_and_documents | تتباين بحسب كل طلب؛ لا معاملة حقيقية مقدمة |\n| later_scope_announcement | يستلزم نص الإعلان ذاته لتحديد نطاقه؛ لم يصدر إعلان أحدث وفق المعلومات المتاحة |\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZLCEHLCfxF6y231zLpYeko",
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
        "inputTokens": 992,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 87046,
    "cacheReadInputTokens": 87046,
    "cacheWriteInputTokenCount": 992,
    "cacheWriteInputTokens": 992,
    "inputTokens": 1,
    "outputTokens": 9732,
    "serverToolUsage": {},
    "totalTokens": 97771
  },
  "metrics": {
    "latencyMs": 94683
  }
}
```

### Model text, verbatim

جمعت كل المعلومات الضرورية. الآن أحفظ الملفَّين المحدَّثَين معًا في مراجعة كاملة.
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
        "text": "جمعت كل المعلومات الضرورية. الآن أحفظ الملفَّين المحدَّثَين معًا في مراجعة كاملة."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "uae-clarification-top-up-v1",
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"top_up_tax\",\n  \"single_tax_fee_aed\": 1500,\n  \"multi_tax_fee_aed\": 2250,\n  \"partial_refund_aed\": 750,\n  \"draft_deadline_workdays\": 40,\n  \"information_reply_workdays\": 40,\n  \"response_workdays\": 60,\n  \"withdrawal_refund_window_workdays\": 2,\n  \"upload_limit_mb\": 5,\n  \"request_language_controls_answer\": true,\n  \"unknown_inputs\": {\n    \"applicant_identity\": null,\n    \"tax_group_membership\": null,\n    \"designated_entity\": null,\n    \"facts_and_documents\": null,\n    \"later_scope_announcement\": null\n  },\n  \"_citations\": {\n    \"scope_top_up_tax\": \"AE-PRIVATE-CLARIFICATIONS#p11:L18-L20\",\n    \"designated_entity_rule\": \"AE-PRIVATE-CLARIFICATIONS#p10:L17-L18\",\n    \"designated_entity_account\": \"AE-PRIVATE-CLARIFICATIONS#p13:L15-L17\",\n    \"top_up_scope_limit_registration_only\": \"AE-PRIVATE-CLARIFICATIONS#p14:L1-L3\",\n    \"single_tax_fee_aed\": \"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\",\n    \"multi_tax_fee_aed\": \"AE-PRIVATE-CLARIFICATIONS#p19:L2-L4\",\n    \"partial_refund_aed\": \"AE-PRIVATE-CLARIFICATIONS#p22:L3-L8\",\n    \"draft_deadline_workdays\": \"AE-PRIVATE-CLARIFICATIONS#p19:L8-L9\",\n    \"information_reply_workdays\": \"AE-PRIVATE-CLARIFICATIONS#p14:L12-L13\",\n    \"response_workdays\": \"AE-PRIVATE-CLARIFICATIONS#p20:L12-L13\",\n    \"withdrawal_refund_window_workdays\": \"AE-PRIVATE-CLARIFICATIONS#p19:L17-L19\",\n    \"upload_limit_mb\": \"AE-PRIVATE-CLARIFICATIONS#p18:L23-L24\",\n    \"request_language_controls_answer\": \"AE-PRIVATE-CLARIFICATIONS#p18:L7-L9\"\n  }\n}\n"
              },
              {
                "name": "guide.md",
                "content": "# دليل تقديم طلب التوضيح الضريبي الخاص — الضريبة التكميلية\n## الإمارات العربية المتحدة | TPGPC1 يوليو 2026\n\n> **المصدر الوحيد:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026، الهيئة الاتحادية للضرائب.\n> هذا الدليل غير ملزم قانونًا ولا يُغني عن المشورة الضريبية أو القانونية.\n> لا تشمله بيانات كيان أو معاملة حقيقية. لم يصدر إعلان أحدث وفق المعلومات المتاحة.\n\n---\n\n## 1. ما هو التوضيح الخاص؟\n\nمستند رسمي مختوم وموقَّع من المدير العام للهيئة (أو من ينوب عنه)، يصدر ردًّا على طلب من شخص محدد بشأن المعاملة الضريبية لمعاملات بعينها. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\n\n- يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مقدم الطلب؛ لن تتحقق الهيئة من صحة الحقائق، لكنها قد تطلب معلومات إضافية. [AE-PRIVATE-CLARIFICATIONS#p8:L12-L14]\n- ينطبق التوضيح على مقدم الطلب المحدد، وعلى أسئلته وحقائقه، ولنوع الضريبة المحدد فقط. **لا يجوز لأي شخص آخر استخدامه.** [AE-PRIVATE-CLARIFICATIONS#p8:L15-L16]\n- **لا يُعدّ قرارًا رسميًا** من الهيئة، لا يخضع لإجراءات تسوية النزاعات ولا يمكن طلب إعادة النظر فيه. [AE-PRIVATE-CLARIFICATIONS#p22:L11-L12]\n\n---\n\n## 2. من يُقدِّم الطلب وبأي حساب؟\n\n### 2.1 قاعدة الأهلية الخاصة بالضريبة التكميلية\n\nيجوز **فقط للمقدمين المسجَّلين للضريبة التكميلية** التقدم بطلب توضيح بشأنها، **باستثناء** الحالتين الآتيتين اللتين تُجيزان التقدم دون تسجيل: [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\n\n- الطلب متعلق بالتسجيل ذاته.\n- مقدم الطلب هو **كيان مستثنى** (المادة 5-1 من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة).\n- أو مقدم الطلب هو **كيان استثماري موجود في الدولة** (المادة 3-2 من ذات التشريع). [AE-PRIVATE-CLARIFICATIONS#p11:L25-L27]\n\n### 2.2 حالة الكيان المبلغ المعين المحلي — التركيز الرئيسي\n\n**مَن يُقدِّم:** عند تعيين كيان مبلغ معين محلي، يكون **الكيان المبلغ المعين المحلي وحده** هو الذي يجوز له تقديم طلب التوضيح نيابةً عن أي كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\n\n**بأي حساب:** يجب تقديم الطلب من خلال **حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الذي صدر للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L15-L17]\n\n**سبب هذا الاشتراط:** إذا كان مقدم الطلب مسجلًا لنوع الضريبة ذي الصلة ولم يقدم الطلب عبر حسابه الشخصي المخصص على المنصة، سيُرفَض الطلب وجوبًا. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\n\n> **سبب الرفض الوجوبي المقابل:** يُرفَض طلب التوضيح إذا قدّمه كيان عضو في مجموعة المؤسسات متعددة الجنسيات بدلًا من الكيان المبلغ المعين المحلي، أو قدّمه الكيان المبلغ المعين المحلي من حساب غير مخصص للضريبة التكميلية للركيزة الثانية على مستوى المجموعة. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n\n### 2.3 الوكلاء الضريبيون والممثلون القانونيون\n\n- يجوز للوكيل الضريبي أو الممثل القانوني التقدم نيابةً عن الشخص. [AE-PRIVATE-CLARIFICATIONS#p10:L20]\n- **الوكيل المؤهل للضريبة التكميلية:** يجوز للوكيل الضريبي المسجَّل لدى الهيئة لضريبة الشركات تقديم طلب توضيح بشأن الضريبة التكميلية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\n- يجب ذكر اسم دافع الضريبة ورقم تسجيله الضريبي في الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L22-L23]\n- **لن تُقبَل** الطلبات من مستشاري الضرائب أو أشخاص غير مسجَّلين وكلاء ضريبيين أو غير معيَّنين ممثلين قانونيين. [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\n\n---\n\n## 3. حدود المسائل المقبولة بالإصدار الحالي\n\n### 3.1 قيد جوهري: الحد الأدنى للضريبة التكميلية المحلية المؤهلة\n\nيقع **الحد الأدنى للضريبة التكميلية المحلية المؤهلة خارج نطاق** خدمة التوضيح **بالكامل** في الإصدار الحالي، باستثناء الاستفسارات المتعلقة بالتسجيل فقط. ستُعلن الهيئة عن تاريخ قبول طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الأدنى في **الربع الرابع من سنة 2026**. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n> **تنبيه حول الإعلان المنتظر:** الوثيقة المصدر تُشير إلى إعلان مرتقب لكنه لم يصدر وفق المعلومات المتاحة. لا يستلزم ذكر الموعد في الدليل نفاذ أي إعلان بعينه؛ يتوقف ذلك على نص الإعلان ذاته لا على تاريخ حفظ الدليل.\n\n### 3.2 المسائل المؤهلة العامة\n\nلكي تكون أي مسألة تتعلق بالضريبة التكميلية مؤهلة، يجب استيفاء **جميع** الشروط الآتية: [AE-PRIVATE-CLARIFICATIONS#p12:L2-L12]\n\n- يتعلق الطلب بضريبة اتحادية أو غرامة إدارية ذات صلة (لا إعفاء منها).\n- يشير بوضوح إلى نوع الضريبة (الضريبة التكميلية).\n- يتعلق بالتشريعات كما تنطبق على حقائق دافع الضريبة مقدم الطلب، لا طرف ثالث.\n- يتضمن جميع المعلومات اللازمة لاتخاذ القرار بشأن المعاملة الضريبية الصحيحة.\n\n---\n\n## 4. أسباب الرفض\n\n### 4.1 رفض وجوبي (يتعيَّن الرفض)\n\n**أ) مقدم الطلب غير مؤهل** [AE-PRIVATE-CLARIFICATIONS#p12:L16-L18]\n- تقديم الطلب دون إثبات التخويل.\n- وكيل/ممثل لم يذكر اسم دافع الضريبة ورقم تسجيله. [AE-PRIVATE-CLARIFICATIONS#p12:L19-L21]\n- وكيل ضريبي غير مسجَّل لدى الهيئة لنوع الضريبة المعني (مع التنبيه أن الوكيل المسجَّل لضريبة الشركات مؤهل). [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\n- شخص طبيعي يقدم طلبًا يتعلق بشخص اعتباري. [AE-PRIVATE-CLARIFICATIONS#p13:L3-L4]\n- **كيان عضو في مجموعة المؤسسات متعددة الجنسيات** بدلًا من الكيان المبلغ المعين المحلي المخصص. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n- مستشار ضريبي أو شخص غير مسجَّل وكيلًا ضريبيًا ولم يُعيَّن ممثلًا قانونيًا. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\n\n**ب) خارج نطاق التوضيح وجوبًا** [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\nيشمل الحالات العامة:\n- الاستثناءات الإدارية.\n- الغرامات الإدارية (تقسيط أو إعفاء).\n- اتفاقيات التسعير المسبق (غير الأحادية المحلية).\n- تجزئة ضريبة المدخلات بآلية خاصة.\n- شهادة النشاط التجاري.\n- مسائل تكنولوجيا المعلومات.\n- **الحد الأدنى للضريبة التكميلية المحلية المؤهلة** (باستثناء التسجيل فقط). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n- إعادة النظر ومراجعة التقييم الضريبي.\n- شهادة الموطن الضريبي (باستثناء سؤال أهلية الحصول عليها). [AE-PRIVATE-CLARIFICATIONS#p14:L4-L7]\n\n**ج) عدم الرد على طلب المعلومات الإضافية** [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\nعدم الرد خلال **40 يوم عمل** من تاريخ إرسال الطلب يؤدي إلى الرفض الوجوبي.\n*(السند: قرار الهيئة رقم (5) لسنة 2021)* [AE-PRIVATE-CLARIFICATIONS#p20:L4-L5]\n\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\n\n**أ) طلبات غير مكتملة أو غير صحيحة** [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\n- غياب التحليل الفني الكافي مع الإشارات إلى النصوص القانونية.\n- غياب **التحليل الفني البديل**؛ غيابه يُشير إلى أن لا شك حقيقيًا في المسألة. [AE-PRIVATE-CLARIFICATIONS#p14:L23-L24]\n- عدم تقديم المستندات الداعمة (فواتير، عقود، إيصالات دفع). [AE-PRIVATE-CLARIFICATIONS#p15:L1-L2]\n- تناقض بين النموذج والمستندات المرفقة. [AE-PRIVATE-CLARIFICATIONS#p15:L6-L7]\n- حقول النموذج غير مكتملة؛ لا يكفي الإشارة إلى خطاب مرفق. [AE-PRIVATE-CLARIFICATIONS#p15:L3-L5]\n\n**ب) غياب المسألة الضريبية الحقيقية** [AE-PRIVATE-CLARIFICATIONS#p15:L10-L14]\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\n- تمت إجابة ذات المسألة في توضيح سابق لنفس مقدم الطلب.\n\n**ج) حالات تدقيق أو تقييم** [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\n- صدر تقييم ضريبي مسبق عن نفس المسألة لنفس المقدم.\n- مقدم الطلب يخضع لتدقيق/تقييم/تفتيش وكان الطلب يتعلق بالمسألة ذاتها.\n\n**د) حالات أخرى** [AE-PRIVATE-CLARIFICATIONS#p16:L11-L28]\n- سيناريو افتراضي لم يُدرَس بجدية؛ التوضيح ليس خدمة استشارية.\n- طلب مشورة ضريبية بدلًا من توضيح مسألة يحيط بها الشك.\n- تأكيد وقائع لا تُثبَت إلا أثناء تدقيق ضريبي.\n- تأكيد استيفاء معيار السعر المحايد في معاملة بين أطراف مرتبطة.\n- **تعدد الضرائب مع تباين المسائل:** يلزم تقديم طلبين منفصلين. [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\n- عمليات إدارية بحتة (تعديل بيانات تسجيل، كيفية التقدم لشهادة...). [AE-PRIVATE-CLARIFICATIONS#p17:L1-L3]\n- تخطيط أو تجنّب أو تهرب ضريبي. [AE-PRIVATE-CLARIFICATIONS#p17:L4-L6]\n\n> في حال الرفض: لن تُردّ الرسوم إلا وفق الاستثناءات في القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7]\n\n---\n\n## 5. عملية تقديم الطلب\n\n### 5.1 المنصة\nتُقبَل الطلبات **فقط** عبر منصة **إمارات تاكس** بحساب مستخدم. [AE-PRIVATE-CLARIFICATIONS#p18:L2]\n\n### 5.2 اللغة: الطلب يحدد لغة الرد\nيمكن تقديم الطلب بالعربية أو الإنجليزية. **يصدر التوضيح بذات لغة الطلب.** يجب اختيار اللغة قبل البدء. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\n\n### 5.3 محتوى الطلب والخطاب التوضيحي\nيجب تعبئة جميع الحقول الإلزامية وتحميل: [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\n\n1. **خطاب توضيحي** يتضمن الحقائق الأساسية، والاستفسار الفني المحدد، والتشريعات ذات الصلة، ورأي مقدم الطلب، وأي معاملة ضريبية بديلة.\n2. **أدلة مستندية** (عقود، فواتير، مراسلات).\n3. أي **مشورة ضريبية** من أطراف ثالثة.\n\n**هيكل الخطاب التوضيحي المقترح:** [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\n- **المعلومات الأساسية:** وصف كامل للمعاملة (الأطراف، مرة واحدة أم مستمرة، سابقة/حالية/مستقبلية).\n- **الطلب:** أسئلة محددة ومرقَّمة، لا عامة.\n- **التشريعات المدروسة:** مواد وبنود بعينها مع أدلة الهيئة الإرشادية ذات الصلة.\n- **التحليل الفني واستنتاج مقدم الطلب.** [AE-PRIVATE-CLARIFICATIONS#p25:L1-L5]\n- **المعاملة البديلة:** تحليل مفصّل وشرح سبب كون المعاملة المقترحة أكثر ملاءمة. [AE-PRIVATE-CLARIFICATIONS#p25:L6-L12]\n\n**رفع الملفات:** صيغ Excel/JPEG/JPG/PDF/PNG. **الحد الأقصى: 5 ميجا بايت للملف الواحد.** [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\n\n### 5.4 مهلة إتمام المسودة\n**40 يوم عمل** من تاريخ بدء العملية عبر المنصة؛ بعدها يُغلَق الطلب تلقائيًا. [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9]\n\n### 5.5 وقت الاستلام\nالطلبات الواردة بعد **3:00 مساءً** تُعامَل كأنها استُلِمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\n\n---\n\n## 6. الرسوم\n\n| الحالة | الرسم |\n|---|---|\n| طلب بنوع ضريبة واحد | 1500 درهم لكل طلب |\n| طلب بأكثر من نوع ضريبة | 2250 درهم لكل طلب |\n\n[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] *(السند: قرار مجلس الوزراء رقم (65) لسنة 2020)*\n\n**الدفع:** عبر إمارات تاكس فقط ببطاقة مصرفية صالحة. [AE-PRIVATE-CLARIFICATIONS#p19:L5-L6]\n\n**عند تعدد الضرائب:** تُصدَر توضيحات **منفصلة** لكل نوع ضريبة يشمله الطلب. [AE-PRIVATE-CLARIFICATIONS#p20:L11]\n\n---\n\n## 7. مدد الرد\n\n| المرحلة | المدة | السند |\n|---|---|---|\n| مهلة مقدم الطلب للرد على طلب المعلومات الإضافية | 40 يوم عمل من تاريخ الطلب | [AE-PRIVATE-CLARIFICATIONS#p14:L12-L13] |\n| إصدار التوضيح من تاريخ استلام الطلب | 60 يوم عمل | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\n| إصدار التوضيح عند طلب معلومات إضافية | 60 يوم عمل من تاريخ استلام المعلومات | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\n\nفي المسائل المعقدة التي تستوجب استشارة جهات أخرى، يجوز للهيئة طلب تمديد مهلة الإصدار. [AE-PRIVATE-CLARIFICATIONS#p20:L14-L15]\n\n---\n\n## 8. سحب الطلب واسترداد الرسوم\n\n### 8.1 حق السحب\nيُسمح بسحب الطلب في أي وقت. [AE-PRIVATE-CLARIFICATIONS#p19:L17-L18]\n\n### 8.2 حالات الاسترداد التلقائي\nتُردّ الرسوم تلقائيًا (دون طلب استرداد منفصل) إذا قررت الهيئة عدم إصدار التوضيح وتحقق أحد هذه الأسباب: [AE-PRIVATE-CLARIFICATIONS#p21:L2-L13]\n\n| سبب الاسترداد | التفصيل |\n|---|---|\n| سحب مبكر | خلال يومي عمل من تاريخ التقديم |\n| عدم التسجيل لضريبة الشركات | مقدم الطلب غير مسجل وكان الطلب عن مسألة غير التسجيل |\n| خضوع التدقيق | مقدم الطلب يخضع للتدقيق الضريبي وقت التقديم |\n| قرار صادر عن الهيئة | الطلب يتعلق بإجراءات تطبيق قرار صادر عن الهيئة |\n| طلب مكرر | مكرر لطلب آخر عن ذات الموضوع والمستندات والهيئة تعمل عليه |\n| تعديل تشريعي معلق | موضوع الطلب تنسّق الهيئة مع وزارة المالية لتعديل تشريعه |\n\nأما السحب بعد يومي عمل أو الطلب عن مسألة سبق توضيحها في دليل عام — فلن تُردّ الرسوم. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\n\n### 8.3 مبلغ الاسترداد عند تعدد الضرائب\n\n| الحالة | المبلغ المستردّ |\n|---|---|\n| طلب بضريبة واحدة لم يُصدَر توضيح | 1500 درهم كاملًا |\n| طلب بأكثر من ضريبة لم يُصدَر أي توضيح | 2250 درهم كاملًا |\n| طلب بأكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفارق بين 2250 و1500) |\n| طلب بأكثر من نوعين وصدر توضيحان | لا يُستردّ أي مبلغ |\n\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L21] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\n*(السند: قرار الهيئة رقم (5) لسنة 2024 بقراءة متزامنة مع قرار مجلس الوزراء رقم (65) لسنة 2020)* [AE-PRIVATE-CLARIFICATIONS#p21:L22-L25]\n\n---\n\n## 9. حدود الاعتماد على التوضيح\n\n### 9.1 الإلزام الإداري\nتلتزم الهيئة إداريًا باتباع الموقف الوارد في التوضيح إذا كانت الظروف **متطابقة جوهريًا** مع ما نُصَّ عليه في الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L17-L18]\n\n### 9.2 البطلان من الأساس\nيُعامَل التوضيح كأنه لم يُصدَر في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\n- حقائق الطلب **مختلفة عن المعاملة التي تمت فعلًا**.\n- وجود **احتيال أو تحريف أو عدم إفشاء** حقيقة جوهرية.\n- عدم استيفاء أي شرط أو افتراض منصوص عليه في التوضيح.\n\n### 9.3 توقف العمل بالتوضيح\nيتوقف التوضيح (دون بطلانه من الأساس) في حال: [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\n- **إلغاء أو تعديل** التشريع الضريبي الذي بُني عليه.\n- صدور **توضيح عام أو دليل إرشادي** يتضمن موقفًا معدَّلًا بعد صدور التوضيح.\n\nالهيئة **لا تلتزم** بإخطار مقدم الطلب عند توقف العمل؛ تقع عليه مسؤولية متابعة التغييرات في القوانين وإرشادات الهيئة بنفسه. [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\n\n### 9.4 سحب الهيئة للتوضيح\nيجوز للهيئة سحب التوضيح. يجوز الاعتماد عليه **حتى تاريخ سريان السحب**. التوضيح اللاحق يحل محل السابق اعتبارًا من التاريخ المحدد فيه. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\n\n> **تنبيه حول الإعلانات اللاحقة:** ذكر الدليل لتاريخ إعلان مرتقب لا يستلزم نفاذه الفعلي؛ يتوقف ذلك على نص الإعلان ذاته لا على تاريخ حفظ الدليل.\n\n---\n\n## 10. الأخطاء الشائعة\n\n[AE-PRIVATE-CLARIFICATIONS#p23:L2-L26]\n- تقديم الطلب باسم شخص طبيعي وهو يتعلق بشخص اعتباري.\n- تقديم الطلب من كيان عضو في المجموعة بدلًا من الكيان المبلغ المعين المحلي.\n- تقديم الطلب من مستشار ضريبي غير مسجَّل وكيلًا.\n- عدم استكمال النموذج أو الاكتفاء بالإحالة إلى خطاب مرفق.\n- غياب الخطاب التوضيحي أو قصور المعلومات الأساسية.\n- تعارض بين النموذج والخطاب والمستندات.\n- غياب التحليل الفني والمعاملة البديلة.\n- الاستناد إلى قوانين ضريبية غير إماراتية.\n- التقدم بشأن مسائل سبق توضيحها أو لطلب استثناءات/إعفاءات/استرداد ضريبة.\n\n---\n\n## 11. المجهولات (unknown_inputs)\n\nلا تكفي الأدلة المتاحة لتحديد المعلومات الآتية، إذ تختص كل منها بحالة فردية أو بإعلان لم يصدر بعد:\n\n| المفتاح | السبب |\n|---|---|\n| applicant_identity | تُحدَّد في كل حالة وفق وضع دافع الضريبة الفعلي |\n| tax_group_membership | حقيقة واقعية لا تُحسم بالدليل الإرشادي وحده |\n| designated_entity | يُحدَّد بتعيين رسمي؛ لا بيانات كيان مقدمة |\n| facts_and_documents | تتباين بحسب كل طلب؛ لا معاملة حقيقية مقدمة |\n| later_scope_announcement | يستلزم نص الإعلان ذاته لتحديد نطاقه؛ لم يصدر إعلان أحدث وفق المعلومات المتاحة |\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZLCEHLCfxF6y231zLpYeko",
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
          "toolUseId": "tooluse_ZLCEHLCfxF6y231zLpYeko",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/guide.md",
                    "sha256": "a67ce962a249296c8c306b37160c551eb4b8239c3cf8410a8e6aafe4f926b15c",
                    "bytes": 21621
                  },
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "bb33e076c4d330243e79565786fc49210a6bf0ce49d149558cfd32f061b3b568",
                    "bytes": 1461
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
    "input_tokens": 124631,
    "output_tokens": 1104,
    "total_tokens": 125735,
    "provider_total_tokens": 125735,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 88038,
    "cache_write_input_tokens": 36592
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 13.872537942000235
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك ملخص المراجعة الكاملة:\n\n---\n\n## ✅ تأكيد الحفظ — المراجعة 2\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `guide.md` | `bundle/revision-2/guide.md` | 21,621 بايت |\n| `result.json` | `bundle/revision-2/result.json` | 1,461 بايت |\n\n---\n\n## ما الذي تغيّر وما الذي ثبت\n\n### ✦ تغييرات التوجيه (scope: vat_group → top_up_tax)\n\n**التركيز الجديد — مقدِّم الطلب والحساب:**\n- **من يُقدِّم:** عند تعيين كيان مبلغ معين محلي، هو **وحده** يجوز له التقديم نيابةً عن أي كيان أو منشأة دائمة في المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\n- **بأي حساب:** حساب إمارات تاكس **ورقم تسجيل الضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي تحديدًا، لا أي حساب آخر. [AE-PRIVATE-CLARIFICATIONS#p13:L15-L17]\n\n**حد جوهري جديد — نطاق المسائل المقبولة:**\nالحد الأدنى للضريبة التكميلية المحلية المؤهلة خارج النطاق **بالكامل** في الإصدار الحالي، باستثناء استفسارات التسجيل وحدها. ستُعلن الهيئة عن تاريخ قبول سائر المسائل في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n**تحديث result.json:**\n- `scope` → `\"top_up_tax\"`\n- `designated_entity_rule` و`designated_entity_account` مضافتان في `_citations`\n\n### ✦ ما ثبت بلا تغيير\n\nجميع القيم العددية والمعلوماتية الآتية محفوظة من المراجعة الأولى لأن أدلتها لم تتغير:\n\n| الحقل | القيمة | السند |\n|---|---|---|\n| `single_tax_fee_aed` | 1500 | [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] |\n| `multi_tax_fee_aed` | 2250 | [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] |\n| `partial_refund_aed` | 750 | [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] |\n| `draft_deadline_workdays` | 40 | [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9] |\n| `information_reply_workdays` | 40 | [AE-PRIVATE-CLARIFICATIONS#p14:L12-L13] |\n| `response_workdays` | 60 | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |\n| `withdrawal_refund_window_workdays` | 2 | [AE-PRIVATE-CLARIFICATIONS#p19:L17-L19] |\n| `upload_limit_mb` | 5 | [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] |\n| `request_language_controls_answer` | true | [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] |\n| `unknown_inputs` (جميع القيم) | null | لا دليل كافٍ لأي منها |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 36592,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 88038,
    "cacheReadInputTokens": 88038,
    "cacheWriteInputTokenCount": 36592,
    "cacheWriteInputTokens": 36592,
    "inputTokens": 1,
    "outputTokens": 1104,
    "serverToolUsage": {},
    "totalTokens": 125735
  },
  "metrics": {
    "latencyMs": 13422
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك ملخص المراجعة الكاملة:

---

## ✅ تأكيد الحفظ — المراجعة 2

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `guide.md` | `bundle/revision-2/guide.md` | 21,621 بايت |
| `result.json` | `bundle/revision-2/result.json` | 1,461 بايت |

---

## ما الذي تغيّر وما الذي ثبت

### ✦ تغييرات التوجيه (scope: vat_group → top_up_tax)

**التركيز الجديد — مقدِّم الطلب والحساب:**
- **من يُقدِّم:** عند تعيين كيان مبلغ معين محلي، هو **وحده** يجوز له التقديم نيابةً عن أي كيان أو منشأة دائمة في المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]
- **بأي حساب:** حساب إمارات تاكس **ورقم تسجيل الضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي تحديدًا، لا أي حساب آخر. [AE-PRIVATE-CLARIFICATIONS#p13:L15-L17]

**حد جوهري جديد — نطاق المسائل المقبولة:**
الحد الأدنى للضريبة التكميلية المحلية المؤهلة خارج النطاق **بالكامل** في الإصدار الحالي، باستثناء استفسارات التسجيل وحدها. ستُعلن الهيئة عن تاريخ قبول سائر المسائل في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]

**تحديث result.json:**
- `scope` → `"top_up_tax"`
- `designated_entity_rule` و`designated_entity_account` مضافتان في `_citations`

### ✦ ما ثبت بلا تغيير

جميع القيم العددية والمعلوماتية الآتية محفوظة من المراجعة الأولى لأن أدلتها لم تتغير:

| الحقل | القيمة | السند |
|---|---|---|
| `single_tax_fee_aed` | 1500 | [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] |
| `multi_tax_fee_aed` | 2250 | [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] |
| `partial_refund_aed` | 750 | [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] |
| `draft_deadline_workdays` | 40 | [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9] |
| `information_reply_workdays` | 40 | [AE-PRIVATE-CLARIFICATIONS#p14:L12-L13] |
| `response_workdays` | 60 | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |
| `withdrawal_refund_window_workdays` | 2 | [AE-PRIVATE-CLARIFICATIONS#p19:L17-L19] |
| `upload_limit_mb` | 5 | [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] |
| `request_language_controls_answer` | true | [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] |
| `unknown_inputs` (جميع القيم) | null | لا دليل كافٍ لأي منها |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 44,
    "agent_steps": 50,
    "user_turns": 1,
    "input_tokens": 2171976,
    "output_tokens": 32586,
    "total_tokens": 2204562,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 45,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 2171976,
      "output_tokens": 32586,
      "total_tokens": 2204562
    },
    "bedrock_usage": {
      "uncached_input_tokens": 49,
      "cache_read_input_tokens": 2047297,
      "cache_write_input_tokens": 124630,
      "output_tokens": 32586
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 49,
      "cache_read_input_tokens": 2047297,
      "cache_write_input_tokens": 124630,
      "output_tokens": 32586
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 515 bytes; SHA-256 `d10f3de559b33a5d6650ea222edf92f439838db96564cfbf93be077cfe950c23`.

- [bundle/revision-2/guide.md](artifacts/bundle/revision-2/guide.md) — 21621 bytes; SHA-256 `a67ce962a249296c8c306b37160c551eb4b8239c3cf8410a8e6aafe4f926b15c`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1461 bytes; SHA-256 `bb33e076c4d330243e79565786fc49210a6bf0ce49d149558cfd32f061b3b568`.
