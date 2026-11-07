# Exact Bedrock Converse walkthrough — GOV-TA-SA-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-005-ar",
  "prompt_presentation": "shared-arabic-instruction-natural-question-native-tool-contracts-v3",
  "endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.claude-sonnet-4-6/converse",
  "store": null,
  "parallel_tool_calls": null,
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
    "conditions_sha256": "429a695b0aa5d02173853bce96beb015b63646c11ad224b766b0fc920e2b16ea",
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
  "tool_scheduling": "one_call_per_response_enforced_by_runtime",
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
        "text": "أعد خطة تحضير تصريح أعمال طرق وفق البطاقة المتاحة. احفظ workflow.json بالمفاتيح scope,work_types,unknown_inputs,nodes,conditional_traffic_plan,fee_amount,protection_after_closure؛ scope نص roads أو sidewalks؛ fee_amount عدد أو null؛ unknown_inputs كائن يحتوي project,dates,team,road_closure وكلها null لعدم توفرها. nodes رسم اعتماد بعناصر id,actor,action,requires,status؛ requires قائمة معرفات عقد وstatus دائماً planned. وضّح متطلبات الفريق والمخططات والشروط التابعة لنوع العمل في review.md. لا يوجد مشروع أو فريق أو قرار إغلاق شارع مقدم. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8689,
    "output_tokens": 37,
    "total_tokens": 8726,
    "provider_total_tokens": 8726,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8005,
    "cache_write_input_tokens": 681
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4988041229998998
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
            "toolUseId": "tooluse_w4xzBDElKBT5CVrTO3AZ8u",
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
        "inputTokens": 681,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8005,
    "cacheReadInputTokens": 8005,
    "cacheWriteInputTokenCount": 681,
    "cacheWriteInputTokens": 681,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 8726
  },
  "metrics": {
    "latencyMs": 1028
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
          "toolUseId": "tooluse_w4xzBDElKBT5CVrTO3AZ8u",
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
          "toolUseId": "tooluse_w4xzBDElKBT5CVrTO3AZ8u",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-MOMAH-ROADS",
                    "title": "طلب إصدار تصريح أعمال طرق",
                    "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                    "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      372
                    ]
                  },
                  {
                    "document_id": "SA-MOMAH-SIDEWALKS",
                    "title": "طلب إصدار تصريح أعمال أرصفة",
                    "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:27:35.845734+00:00",
                    "sha256": "3015dbab9335e0e3049089299028dd593d26e3c30234eb0250510cb9bcf0fe0f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      370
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
    "input_tokens": 9102,
    "output_tokens": 62,
    "total_tokens": 9164,
    "provider_total_tokens": 9164,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8686,
    "cache_write_input_tokens": 415
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3771787639998365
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
              "document_id": "SA-MOMAH-ROADS"
            },
            "name": "read_document",
            "toolUseId": "tooluse_iomrkiPrpMoKVQ89K91cK9",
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
        "inputTokens": 415,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8686,
    "cacheReadInputTokens": 8686,
    "cacheWriteInputTokenCount": 415,
    "cacheWriteInputTokens": 415,
    "inputTokens": 1,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 9164
  },
  "metrics": {
    "latencyMs": 997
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
            "document_id": "SA-MOMAH-ROADS"
          },
          "name": "read_document",
          "toolUseId": "tooluse_iomrkiPrpMoKVQ89K91cK9",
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
          "toolUseId": "tooluse_iomrkiPrpMoKVQ89K91cK9",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-ROADS",
                  "title": "طلب إصدار تصريح أعمال طرق",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                  "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    372
                  ]
                },
                "page": 1,
                "total_lines": 372,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq#main-content>"
                  },
                  {
                    "line": 2,
                    "text": "﻿"
                  },
                  {
                    "line": 3,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعوديةكيف تتحقق"
                  },
                  {
                    "line": 4,
                    "text": "الإعدادات"
                  },
                  {
                    "line": 5,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 6,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 14,
                    "text": "طباعة"
                  },
                  {
                    "line": 15,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 16,
                    "text": "أدوات سهولة الوصول"
                  },
                  {
                    "line": 17,
                    "text": "روابط المواقع الالكترونية الرسمية السعودية تنتهي بgov.saجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـgov.sa"
                  },
                  {
                    "line": 18,
                    "text": "المواقع الالكترونية الحكومية تستخدم بروتوكولHTTPS للتشفير و الأمان.تحقق من الموقع يستخدم بروتكول HTTPS"
                  },
                  {
                    "line": 19,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم:20260115074 <https://momah.gov.sa/ministry/raqmi>"
                  },
                  {
                    "line": 20,
                    "text": "[image: الرئيسية] https://momah.gov.sa/themes/custom/momrah-theme/logo.svg <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 21,
                    "text": "القائمة الرئيسية"
                  },
                  {
                    "line": 22,
                    "text": "الوزارة <https://momah.gov.sa/menu/ministry>"
                  },
                  {
                    "line": 23,
                    "text": "عن الوزارة"
                  },
                  {
                    "line": 24,
                    "text": "من نحن <https://momah.gov.sa/ar/about>"
                  },
                  {
                    "line": 25,
                    "text": "الهيكل التنظيمي <https://momah.gov.sa/ar/organizational-structure>"
                  },
                  {
                    "line": 26,
                    "text": "السيرة الذاتية لمعالي الوزير <https://momah.gov.sa/ar/ministercv>"
                  },
                  {
                    "line": 27,
                    "text": "المبادرات المساهمة في 2030 <https://momah.gov.sa/ar/initiatives>"
                  },
                  {
                    "line": 28,
                    "text": "البيانات والمشاركة"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الإلكترونية <https://momah.gov.sa/ar/node/16369>"
                  },
                  {
                    "line": 30,
                    "text": "البيانات المفتوحة <https://momah.gov.sa/ar/open-data>"
                  },
                  {
                    "line": 31,
                    "text": "مكتبة الدراسات <https://momah.gov.sa/ar/studies-library>"
                  },
                  {
                    "line": 32,
                    "text": "المصطلحات <https://momah.gov.sa/ar/dictionary>"
                  },
                  {
                    "line": 33,
                    "text": "الأنظمة والسياسات"
                  },
                  {
                    "line": 34,
                    "text": "الأنظمة واللوائح <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 35,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 36,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 37,
                    "text": "سياسة الإستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 38,
                    "text": "خطط الكوارث <https://momah.gov.sa/ar/disaster-plans>"
                  },
                  {
                    "line": 39,
                    "text": "المنصات <https://momah.gov.sa/menu/programs>"
                  },
                  {
                    "line": 40,
                    "text": "بلدي <https://balady.gov.sa>"
                  },
                  {
                    "line": 41,
                    "text": "فرص <https://furas.momah.gov.sa/>"
                  },
                  {
                    "line": 42,
                    "text": "إتمام <https://etmam.momah.gov.sa/>"
                  },
                  {
                    "line": 43,
                    "text": "سكني <https://sakani.sa>"
                  },
                  {
                    "line": 44,
                    "text": "إيجار <https://momah.gov.sa/ar/node/17078>"
                  },
                  {
                    "line": 45,
                    "text": "التحفيز العقاري <https://lo.momah.gov.sa/>"
                  },
                  {
                    "line": 46,
                    "text": "مُـلاّك <https://mullak.rega.gov.sa/>"
                  },
                  {
                    "line": 47,
                    "text": "الإسكان التنموي <https://tanmawi.momah.gov.sa/>"
                  },
                  {
                    "line": 48,
                    "text": "البناء المستدام <https://mostadam.sa/ar>"
                  },
                  {
                    "line": 49,
                    "text": "فرز الوحدات العقارية <https://subdivision-services.rega.gov.sa/>"
                  },
                  {
                    "line": 50,
                    "text": "المعهد العقاري السعودي <https://momah.gov.sa/ar/node/16790>"
                  },
                  {
                    "line": 51,
                    "text": "مبادرة البناء الحديث <https://mc.momah.gov.sa/>"
                  },
                  {
                    "line": 52,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 53,
                    "text": "المركز الإعلامي <https://momah.gov.sa/menu/media-center>"
                  },
                  {
                    "line": 54,
                    "text": "أخبار الوزارة <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 55,
                    "text": "المجلة <https://momah.gov.sa/ar/housing-magazine>"
                  },
                  {
                    "line": 56,
                    "text": "الأدلة والهويات الاتصالية <https://momah.gov.sa/ar/identity>"
                  },
                  {
                    "line": 57,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 58,
                    "text": "الاعلانات <https://momah.gov.sa/ar/announcements>"
                  },
                  {
                    "line": 59,
                    "text": "الاستبيانات <https://momah.gov.sa/ar/surveys>"
                  },
                  {
                    "line": 60,
                    "text": "وسائل التواصل الاجتماعي <https://momah.gov.sa/ar/social-media>"
                  },
                  {
                    "line": 61,
                    "text": "نشرة الإسكان <https://momah.gov.sa/ar/housing-periodical>"
                  },
                  {
                    "line": 62,
                    "text": "تواصل معنا <https://momah.gov.sa/menu/contacts>"
                  },
                  {
                    "line": 63,
                    "text": "المساعدة والدعم <https://momah.gov.sa/ar/help-and-support>"
                  },
                  {
                    "line": 64,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 65,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 66,
                    "text": "رأيك يهمنا <https://momah.gov.sa/form/your-opinion>"
                  },
                  {
                    "line": 67,
                    "text": "مركز الابتكار <https://momah.gov.sa/ar/innovationplatform>"
                  },
                  {
                    "line": 68,
                    "text": "الوظائف <https://momah.gov.sa/ar/node/14717>"
                  },
                  {
                    "line": 69,
                    "text": "تواصل مع معالي الوزير <https://momah.gov.sa/ar/node/15032>"
                  },
                  {
                    "line": 70,
                    "text": "الشراكات و التعاون الدولي <https://momah.gov.sa/form/partnerships-and-cooperation>"
                  },
                  {
                    "line": 71,
                    "text": "الاستعلام عن المعاملات <https://momah.gov.sa/ar/node/16900>"
                  },
                  {
                    "line": 72,
                    "text": "بحث"
                  },
                  {
                    "line": 73,
                    "text": "بحث"
                  },
                  {
                    "line": 74,
                    "text": "بحث"
                  },
                  {
                    "line": 75,
                    "text": "البحث المتقدم <https://momah.gov.sa/ar/content-search>"
                  },
                  {
                    "line": 76,
                    "text": "نتائج البحث"
                  },
                  {
                    "line": 77,
                    "text": "ترتيب حسب"
                  },
                  {
                    "line": 78,
                    "text": "تصفية"
                  },
                  {
                    "line": 79,
                    "text": "نوع المحتوى"
                  },
                  {
                    "line": 80,
                    "text": "news الأخبار"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 12104,
    "output_tokens": 100,
    "total_tokens": 12204,
    "provider_total_tokens": 12204,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9101,
    "cache_write_input_tokens": 3002
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.897871139000017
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
              "document_id": "SA-MOMAH-ROADS",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_zEJ91k27hgliY5ToEu9mku",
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
        "inputTokens": 3002,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9101,
    "cacheReadInputTokens": 9101,
    "cacheWriteInputTokenCount": 3002,
    "cacheWriteInputTokens": 3002,
    "inputTokens": 1,
    "outputTokens": 100,
    "serverToolUsage": {},
    "totalTokens": 12204
  },
  "metrics": {
    "latencyMs": 4440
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
            "document_id": "SA-MOMAH-ROADS",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_zEJ91k27hgliY5ToEu9mku",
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
          "toolUseId": "tooluse_zEJ91k27hgliY5ToEu9mku",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-ROADS",
                  "title": "طلب إصدار تصريح أعمال طرق",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                  "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    372
                  ]
                },
                "page": 1,
                "total_lines": 372,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
                "lines": [
                  {
                    "line": 81,
                    "text": "identities الأدلة والهويات الإتصالية"
                  },
                  {
                    "line": 82,
                    "text": "faq الأسئلة الشائعة"
                  },
                  {
                    "line": 83,
                    "text": "announcements الإعلانات"
                  },
                  {
                    "line": 84,
                    "text": "open_data البيانات المفتوحة"
                  },
                  {
                    "line": 85,
                    "text": "challenges التحديات"
                  },
                  {
                    "line": 86,
                    "text": "apps التطبيقات"
                  },
                  {
                    "line": 87,
                    "text": "e_services الخدمات الإلكترونية"
                  },
                  {
                    "line": 88,
                    "text": "curriculum_vitae السيرة الذاتية"
                  },
                  {
                    "line": 89,
                    "text": "disasters الطوارئ والكوارث"
                  },
                  {
                    "line": 90,
                    "text": "events الفعاليات"
                  },
                  {
                    "line": 91,
                    "text": "regulations اللوائح والاشتراطات"
                  },
                  {
                    "line": 92,
                    "text": "initiatives المبادرات"
                  },
                  {
                    "line": 93,
                    "text": "electronic_participation المشاركة الإلكترونية"
                  },
                  {
                    "line": 94,
                    "text": "programs برامج"
                  },
                  {
                    "line": 95,
                    "text": "branches دليل الفروع"
                  },
                  {
                    "line": 96,
                    "text": "partner شريك"
                  },
                  {
                    "line": 97,
                    "text": "page صفحة أساسية"
                  },
                  {
                    "line": 98,
                    "text": "request_open_data طلب بيانات مفتوحة"
                  },
                  {
                    "line": 99,
                    "text": "housing_magazine مجلة الإسكان"
                  },
                  {
                    "line": 100,
                    "text": "systems نظم وتطبيقات الوزارة"
                  },
                  {
                    "line": 101,
                    "text": "minister وزير"
                  },
                  {
                    "line": 102,
                    "text": "agency وكالات الوزارة"
                  },
                  {
                    "line": 103,
                    "text": "عمل تصفية"
                  },
                  {
                    "line": 104,
                    "text": "ازالة التصفية"
                  },
                  {
                    "line": 105,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 106,
                    "text": "الأخبار <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 107,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 108,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 109,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 110,
                    "text": "English <https://momah.gov.sa/en/e-services/issue-roads-work-permit>"
                  },
                  {
                    "line": 111,
                    "text": "Breadcrumb"
                  },
                  {
                    "line": 112,
                    "text": "الرئيسية <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 113,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 114,
                    "text": "طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 115,
                    "text": "طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة <https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%B7%D8%B1%D9%82>"
                  },
                  {
                    "line": 117,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
                  },
                  {
                    "line": 118,
                    "text": "خدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح أعمال الطرق ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد"
                  },
                  {
                    "line": 119,
                    "text": "الرسوم وإصدار التصريح. وتشمل أعمال إنشاء الطرق وأعمال صيانة الطرق،وبعد إغلاق التصريح، تطبيق إجراءات حماية الشوارع المصانة على الطرق المتأثرة ضمن نطاق التصريح، وفق المدد والضوابط"
                  },
                  {
                    "line": 120,
                    "text": "المعتمدة."
                  },
                  {
                    "line": 121,
                    "text": "اتفاقية مستوى الخدمة <https://balady.gov.sa/ar/about-balady/policy/%D8%A7%D8%AA%D9%81%D8%A7%D9%82%D9%8A%D8%A9-%D9%85%D8%B3%D8%AA%D9%88%D9%89-%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 123,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 124,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 125,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 127,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 128,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 129,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-trq>"
                  },
                  {
                    "line": 130,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 131,
                    "text": "طباعة"
                  },
                  {
                    "line": 132,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 133,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 134,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 135,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 136,
                    "text": "من قائمة الخدمات طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 137,
                    "text": "يتم استعراض بيانات مقدم الطلب"
                  },
                  {
                    "line": 138,
                    "text": "ادخل بيانات المشروع"
                  },
                  {
                    "line": 139,
                    "text": "إرفاق أو رسم مسارات العمل"
                  },
                  {
                    "line": 140,
                    "text": "ادخل بيانات خطة العمل"
                  },
                  {
                    "line": 141,
                    "text": "ادخل بيانات فريق العمل (المشرف/ الاستشاري/المقاول)"
                  },
                  {
                    "line": 142,
                    "text": "ادخل المرفقات المطلوبة"
                  },
                  {
                    "line": 143,
                    "text": "الإقرار بالموافقة على الشروط"
                  },
                  {
                    "line": 144,
                    "text": "إرسال الطلب للاعتماد"
                  },
                  {
                    "line": 145,
                    "text": "يمكن متابعة الطلب من خلال خدمة طلباتي"
                  },
                  {
                    "line": 146,
                    "text": "بعد الموافقة على الطلب يتم سداد الرسوم ، تصبح حالة الطلب:(تم إصدار التصريح)"
                  },
                  {
                    "line": 147,
                    "text": "لطباعة التصريح ، ابحث برقم التصريح في قائمة(تصاريح الحفريات )"
                  },
                  {
                    "line": 148,
                    "text": "There are no service channels listed for this service."
                  },
                  {
                    "line": 149,
                    "text": "قم بالاطلاع على التعليمات التنفيذية بلائحة الغرامات والجزاءات عن المخالفة البلدية."
                  },
                  {
                    "line": 150,
                    "text": "لائحة الجزاءات عن المخالفات البلدية"
                  },
                  {
                    "line": 151,
                    "text": "تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا."
                  },
                  {
                    "line": 152,
                    "text": "تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون/استشاريون/مشرفون)."
                  },
                  {
                    "line": 153,
                    "text": "قبل إضافة فريق العمل على الطلب يجب استيفاء الآتي:"
                  },
                  {
                    "line": 154,
                    "text": "سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال."
                  },
                  {
                    "line": 155,
                    "text": "سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين."
                  },
                  {
                    "line": 156,
                    "text": "تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل."
                  },
                  {
                    "line": 157,
                    "text": "توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان."
                  },
                  {
                    "line": 158,
                    "text": "تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)."
                  },
                  {
                    "line": 159,
                    "text": "تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري."
                  },
                  {
                    "line": 160,
                    "text": "تجهيز خطة التحكم المروري عند الحاجة لإغلاق شارع وفق الدليل المعتمد."
                  },
                  {
                    "line": 161,
                    "text": "تقديم الطلب قبل موعد التنفيذ بمدة كافية للتنسيق والاعتمادات."
                  },
                  {
                    "line": 162,
                    "text": "مراجعة الطلب واعتماد صحة البيانات قبل الإرسال."
                  },
                  {
                    "line": 163,
                    "text": "الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول (رابط الدليل)"
                  },
                  {
                    "line": 164,
                    "text": "تعرف على قائمة الاشتراطات والموافقات الحكومية المطلوبة بحسب نوع النشاط."
                  },
                  {
                    "line": 165,
                    "text": "متطلبات واشتراطات الخدمة <https://www.balady.gov.sa/ar/node/10937>"
                  },
                  {
                    "line": 166,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 167,
                    "text": "المنشآت"
                  },
                  {
                    "line": 168,
                    "text": "جهات حكومية"
                  },
                  {
                    "line": 169,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 170,
                    "text": "1 - 2 أيام"
                  },
                  {
                    "line": 171,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 172,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 173,
                    "text": "23/04/2026"
                  },
                  {
                    "line": 174,
                    "text": "المنتج"
                  },
                  {
                    "line": 175,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
                  },
                  {
                    "line": 176,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 177,
                    "text": "عربي, إنجليزي"
                  },
                  {
                    "line": 178,
                    "text": "رسوم تقديم الخدمة"
                  },
                  {
                    "line": 179,
                    "text": "حاسبة الرسوم <https://apps.balady.gov.sa/Eservices/FeesCalculator>"
                  },
                  {
                    "line": 180,
                    "text": "رسائل نصية قصيرة"
                  },
                  {
                    "line": 181,
                    "text": "متوفّر"
                  },
                  {
                    "line": 182,
                    "text": "قنوات الدفع"
                  },
                  {
                    "line": 183,
                    "text": "[image: Mada] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mada.svg"
                  },
                  {
                    "line": 184,
                    "text": "[image: Mastercard] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mastercard.svg"
                  },
                  {
                    "line": 185,
                    "text": "[image: Payment method icon] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon.svg"
                  },
                  {
                    "line": 186,
                    "text": "[image: Payment method icon (1)] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon%20(1).svg"
                  },
                  {
                    "line": 187,
                    "text": "[image: Sadad] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Sadad.svg"
                  },
                  {
                    "line": 188,
                    "text": "تحميل دليل المستخدم <https://www.balady.gov.sa/ar/services/25245/guide>"
                  },
                  {
                    "line": 189,
                    "text": "خدمة العملاء"
                  },
                  {
                    "line": 190,
                    "text": "الهاتف"
                  },
                  {
                    "line": 191,
                    "text": "199040 <tel:199040>"
                  },
                  {
                    "line": 192,
                    "text": "البريد الالكتروني"
                  },
                  {
                    "line": 193,
                    "text": "infocs@momah.gov.sa <mailto:infocs@momah.gov.sa>"
                  },
                  {
                    "line": 194,
                    "text": "أوقات العمل"
                  },
                  {
                    "line": 195,
                    "text": "8:00 ص - 10:00 م على مدار الأسبوع"
                  },
                  {
                    "line": 196,
                    "text": "الخدمات الذاتية"
                  },
                  {
                    "line": 197,
                    "text": "24/7 على مدار الساعة"
                  },
                  {
                    "line": 198,
                    "text": "زمن الاستجابة"
                  },
                  {
                    "line": 199,
                    "text": "24 ساعة"
                  },
                  {
                    "line": 200,
                    "text": "الشكاوى"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 16429,
    "output_tokens": 100,
    "total_tokens": 16529,
    "provider_total_tokens": 16529,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12103,
    "cache_write_input_tokens": 4325
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.980826992999937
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
              "document_id": "SA-MOMAH-ROADS",
              "max_lines": 120,
              "start_line": 201
            },
            "name": "read_document",
            "toolUseId": "tooluse_HTeSd0YTEx9pstVFQAJbuc",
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
        "inputTokens": 4325,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12103,
    "cacheReadInputTokens": 12103,
    "cacheWriteInputTokenCount": 4325,
    "cacheWriteInputTokens": 4325,
    "inputTokens": 1,
    "outputTokens": 100,
    "serverToolUsage": {},
    "totalTokens": 16529
  },
  "metrics": {
    "latencyMs": 1421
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
            "document_id": "SA-MOMAH-ROADS",
            "max_lines": 120,
            "start_line": 201
          },
          "name": "read_document",
          "toolUseId": "tooluse_HTeSd0YTEx9pstVFQAJbuc",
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
          "toolUseId": "tooluse_HTeSd0YTEx9pstVFQAJbuc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-ROADS",
                  "title": "طلب إصدار تصريح أعمال طرق",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                  "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    372
                  ]
                },
                "page": 1,
                "total_lines": 372,
                "start_line": 201,
                "end_line": 320,
                "next_line": 321,
                "lines": [
                  {
                    "line": 201,
                    "text": "رفع شكوى <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 202,
                    "text": "بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"
                  },
                  {
                    "line": 203,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 204,
                    "text": "[image: google-play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 205,
                    "text": "[image: apple-store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/us/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 206,
                    "text": "يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."
                  },
                  {
                    "line": 207,
                    "text": "خدمات ذات الصلة"
                  },
                  {
                    "line": 208,
                    "text": "عرض الكل <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 209,
                    "text": "يمكنك الاطلاع على الخدمات التابعة"
                  },
                  {
                    "line": 210,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 211,
                    "text": "تجديد رخصة تشغيل أبراج الاتصالات"
                  },
                  {
                    "line": 212,
                    "text": "تمكن هذه الخدمة مقدمي خدمات الاتصالات من تقديم طلب تجديد رخصة تشغيل أبراج اتصالات."
                  },
                  {
                    "line": 213,
                    "text": "الرخص الإنشائيةإلكتروني"
                  },
                  {
                    "line": 214,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tjdyd-rkhst-tshghyl-abraj>ابدأ الخدمة"
                  },
                  {
                    "line": 215,
                    "text": "<https://balady.gov.sa/ar/services/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D8%B1%D8%AE%D8%B5%D8%A9-%D8%AA%D8%B4%D8%BA%D9%8A%D9%84-%D8%A3%D8%A8%D8%B1%D8%A7%D8%AC-%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA>"
                  },
                  {
                    "line": 216,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 217,
                    "text": "طلب الاستفادة من خدمة الإسكان التنموي"
                  },
                  {
                    "line": 218,
                    "text": "تتيح الخدمة للمستفيدين المستوفين لمتطلبات الاستحقاق تقديم طلب الاستفادة من الإسكان التنموي عبر منصة…"
                  },
                  {
                    "line": 219,
                    "text": "الإسكان التنمويإلكتروني"
                  },
                  {
                    "line": 220,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-alastfadt-mn-khdmt-alaskan>ابدأ الخدمة <https://sakani.sa/services/tanmwy>"
                  },
                  {
                    "line": 221,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 222,
                    "text": "طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 223,
                    "text": "خدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"
                  },
                  {
                    "line": 224,
                    "text": "خدمات تنسيق أعمال البنية التحتيةإلكتروني"
                  },
                  {
                    "line": 225,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft>ابدأ الخدمة"
                  },
                  {
                    "line": 226,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%A3%D8%B1%D8%B5%D9%81%D8%A9-0>"
                  },
                  {
                    "line": 227,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 228,
                    "text": "طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 229,
                    "text": "خدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"
                  },
                  {
                    "line": 230,
                    "text": "خدمات تنسيق أعمال البنية التحتيةإلكتروني"
                  },
                  {
                    "line": 231,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq>ابدأ الخدمة"
                  },
                  {
                    "line": 232,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%B7%D8%B1%D9%82>"
                  },
                  {
                    "line": 233,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 234,
                    "text": "إصدار شهادة إثبات سكن جماعي للأفراد"
                  },
                  {
                    "line": 235,
                    "text": "خدمة إلكترونية تتيح إثبات العلاقة الإيجارية للمنشآت المستأجرة لوحدات سكنية لتسكين عمالتها داخل…"
                  },
                  {
                    "line": 236,
                    "text": "خدمات السكن الجماعي للأفرادإلكتروني"
                  },
                  {
                    "line": 237,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-athbat-skn-jmay>ابدأ الخدمة"
                  },
                  {
                    "line": 238,
                    "text": "<https://balady.gov.sa/ar/services/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D8%A5%D8%AB%D8%A8%D8%A7%D8%AA-%D8%B3%D9%83%D9%86-%D8%AC%D9%85%D8%A7%D8%B9%D9%8A-%D9%84%D9%84%D8%A3%D9%81%D8%B1%D8%A7%D8%AF>"
                  },
                  {
                    "line": 239,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 240,
                    "text": "الدليل الذكي"
                  },
                  {
                    "line": 241,
                    "text": "خدمة الكترونية تقدم في منصة بلدي تمكن المستفيد من الاستعلام والاطلاع على الخدمات التجارية…"
                  },
                  {
                    "line": 242,
                    "text": "الدليل الذكيإلكتروني"
                  },
                  {
                    "line": 243,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/aldlyl-aldhky>ابدأ الخدمة <https://www.balady.gov.sa/ar/services/%D8%A7%D9%84%D8%AF%D9%84%D9%8A%D9%84-%D8%A7%D9%84%D8%B0%D9%83%D9%8A>"
                  },
                  {
                    "line": 244,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 245,
                    "text": "اصدار شهادة اشغال مكون بناء"
                  },
                  {
                    "line": 246,
                    "text": "-"
                  },
                  {
                    "line": 247,
                    "text": "الرخص الإنشائيةإلكتروني"
                  },
                  {
                    "line": 248,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-ashghal-mkwn-bna>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/21452>"
                  },
                  {
                    "line": 249,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 250,
                    "text": "بيع أو تطوير الأراضي"
                  },
                  {
                    "line": 251,
                    "text": "تتيح الخدمة تسجيل اهتمامه بعرض أرض خاضعة للفوترة للبيع عبر القنوات المعتمدة، أو دراسة فرص تطويرها…"
                  },
                  {
                    "line": 252,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 253,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/aw-ttwyr-alarady>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 254,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 255,
                    "text": "اعتماد المخططات التهذيبية"
                  },
                  {
                    "line": 256,
                    "text": "-"
                  },
                  {
                    "line": 257,
                    "text": "اعتماد المخططات الخاصةإلكتروني"
                  },
                  {
                    "line": 258,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/atmad-almkhttat-althdhybyt>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/20547>"
                  },
                  {
                    "line": 259,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 260,
                    "text": "الاستعلام عن قبر متوفى"
                  },
                  {
                    "line": 261,
                    "text": "خدمة إلكترونية تقدم في منصة بلدي تهدف إلى الاستعلام عن موقع قبر متوفى عن طريق البحث باسم المتوفى،…"
                  },
                  {
                    "line": 262,
                    "text": "إكرام الموتىإلكتروني"
                  },
                  {
                    "line": 263,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/alastlam-n-qbr-mtwfy>ابدأ الخدمة"
                  },
                  {
                    "line": 264,
                    "text": "<https://balady.gov.sa/ar/services/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D9%86-%D9%82%D8%A8%D8%B1-%D9%85%D8%AA%D9%88%D9%81%D9%8A>"
                  },
                  {
                    "line": 265,
                    "text": "[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"
                  },
                  {
                    "line": 266,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 267,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 268,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 269,
                    "text": "تم تقييم هذه الخدمة بمتوسط 100."
                  },
                  {
                    "line": 270,
                    "text": "1تقييم"
                  },
                  {
                    "line": 271,
                    "text": "<table>"
                  },
                  {
                    "line": 272,
                    "text": "<tr><td>0 25 50 75 100 100 حفظ</td><td>تم تقييم هذه الخدمة بمتوسط 100. 1تقييم</td></tr>"
                  },
                  {
                    "line": 273,
                    "text": "</table>"
                  },
                  {
                    "line": 274,
                    "text": "قيم هذه الخدمة"
                  },
                  {
                    "line": 275,
                    "text": "تم إرسال ردك بنجاح!"
                  },
                  {
                    "line": 276,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 277,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات."
                  },
                  {
                    "line": 278,
                    "text": "إغلاق"
                  },
                  {
                    "line": 279,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 280,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 281,
                    "text": "تم تقييم هذه الخدمة بمتوسط 100."
                  },
                  {
                    "line": 282,
                    "text": "1تقييم"
                  },
                  {
                    "line": 283,
                    "text": "<table>"
                  },
                  {
                    "line": 284,
                    "text": "<tr><td>0 25 50 75 100 100 حفظ</td><td>تم تقييم هذه الخدمة بمتوسط 100. 1تقييم</td></tr>"
                  },
                  {
                    "line": 285,
                    "text": "</table>"
                  },
                  {
                    "line": 286,
                    "text": "اخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 287,
                    "text": "إرسال"
                  },
                  {
                    "line": 288,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و قواعد الاشتراك. <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 289,
                    "text": "تاريخ اخر تحديث:"
                  },
                  {
                    "line": 290,
                    "text": "25/06/2026 - 13:44"
                  },
                  {
                    "line": 291,
                    "text": "المملكة العربية السعودية"
                  },
                  {
                    "line": 292,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 293,
                    "text": "yes نعم"
                  },
                  {
                    "line": 294,
                    "text": "no لا"
                  },
                  {
                    "line": 295,
                    "text": "من فضلك أخبرنا بالسبب(اختر من خيار واحد او أكثر)"
                  },
                  {
                    "line": 296,
                    "text": "Close X"
                  },
                  {
                    "line": 297,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 298,
                    "text": "1 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 299,
                    "text": "1 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 300,
                    "text": "1 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 301,
                    "text": "1 المحتوى ذو صلة"
                  },
                  {
                    "line": 302,
                    "text": "1 لقد كانت مكتوبة بشكل جيد"
                  },
                  {
                    "line": 303,
                    "text": "1 جعل التخطيط من السهل القراءة"
                  },
                  {
                    "line": 304,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 305,
                    "text": "1 المحتوى غير مفهوم"
                  },
                  {
                    "line": 306,
                    "text": "1 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 307,
                    "text": "1 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 308,
                    "text": "1 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 309,
                    "text": "1 المحتوى غير ذي صلة"
                  },
                  {
                    "line": 310,
                    "text": "1 المحتوى غير دقيق"
                  },
                  {
                    "line": 311,
                    "text": "1 المحتوى طويل جدًا"
                  },
                  {
                    "line": 312,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 313,
                    "text": "انا"
                  },
                  {
                    "line": 314,
                    "text": "0 ذكر"
                  },
                  {
                    "line": 315,
                    "text": "1 أنثى"
                  },
                  {
                    "line": 316,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و إرسال"
                  },
                  {
                    "line": 317,
                    "text": "تعليق"
                  },
                  {
                    "line": 318,
                    "text": "Please do not include personal or financial information. Your comment will be sent and recorded for the purpose of improving services on the Balady platform."
                  },
                  {
                    "line": 319,
                    "text": "تعليق"
                  },
                  {
                    "line": 320,
                    "text": "إرسال"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 21745,
    "output_tokens": 100,
    "total_tokens": 21845,
    "provider_total_tokens": 21845,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16428,
    "cache_write_input_tokens": 5316
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9100856200002454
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
              "document_id": "SA-MOMAH-ROADS",
              "max_lines": 52,
              "start_line": 321
            },
            "name": "read_document",
            "toolUseId": "tooluse_EOF7mWGOjxosIndFx3o2Lk",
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
        "inputTokens": 5316,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16428,
    "cacheReadInputTokens": 16428,
    "cacheWriteInputTokenCount": 5316,
    "cacheWriteInputTokens": 5316,
    "inputTokens": 1,
    "outputTokens": 100,
    "serverToolUsage": {},
    "totalTokens": 21845
  },
  "metrics": {
    "latencyMs": 1557
  }
}
```

## API call 6

[Full submitted request](api_calls/006.request.json) · [Native provider response](api_calls/006.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "SA-MOMAH-ROADS",
            "max_lines": 52,
            "start_line": 321
          },
          "name": "read_document",
          "toolUseId": "tooluse_EOF7mWGOjxosIndFx3o2Lk",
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
          "toolUseId": "tooluse_EOF7mWGOjxosIndFx3o2Lk",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-ROADS",
                  "title": "طلب إصدار تصريح أعمال طرق",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.844787+00:00",
                  "sha256": "4f08af17d93ca140d2c35525de2cbc0f7453fd1da78658b998f7aab81d5507be",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    372
                  ]
                },
                "page": 1,
                "total_lines": 372,
                "start_line": 321,
                "end_line": 372,
                "next_line": null,
                "lines": [
                  {
                    "line": 321,
                    "text": "إغلاق"
                  },
                  {
                    "line": 322,
                    "text": "البوابة الإلكترونية"
                  },
                  {
                    "line": 323,
                    "text": "الأنظمة واللوائح وما في حكمها <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 324,
                    "text": "سياسة استخدام البيانات المفتوحة <https://momah.gov.sa/ar/node/3445>"
                  },
                  {
                    "line": 325,
                    "text": "سياسة حق الحصول على المعلومة <https://momah.gov.sa/ar/node/3446>"
                  },
                  {
                    "line": 326,
                    "text": "إشعار الخصوصية <https://momah.gov.sa/ar/node/50>"
                  },
                  {
                    "line": 327,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 328,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 329,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 330,
                    "text": "ميثاق المستخدمين <https://momah.gov.sa/ar/customer-charter>"
                  },
                  {
                    "line": 331,
                    "text": "سياسة الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 332,
                    "text": "روابط مهمة"
                  },
                  {
                    "line": 333,
                    "text": "رؤية المملكة العربية السعوديّة 2030 <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 334,
                    "text": "هيئة الحكومة الرقمية <https://momah.gov.sa/raqmi>"
                  },
                  {
                    "line": 335,
                    "text": "المنصة الوطنية <https://www.my.gov.sa>"
                  },
                  {
                    "line": 336,
                    "text": "منصة البيانات المفتوحة <https://momah.gov.sa/opendata>"
                  },
                  {
                    "line": 337,
                    "text": "منصة المشاركة المجتمعية (تفاعل) <https://momah.gov.sa/eparticipation/platform>"
                  },
                  {
                    "line": 338,
                    "text": "منصة الخدمات المالية (اعتماد) <https://portal.etimad.sa/>"
                  },
                  {
                    "line": 339,
                    "text": "ميزانية الدولة <https://www.mof.gov.sa/budget/Pages/default.aspx>"
                  },
                  {
                    "line": 340,
                    "text": "إبلاغ عن فساد (نزاهة) <https://momah.gov.sa/ar/node/3448>"
                  },
                  {
                    "line": 341,
                    "text": "المركز السعودي للتنافسية والأعمال <https://business.sa>"
                  },
                  {
                    "line": 342,
                    "text": "الهيئة السعودية للمهندسين <https://www.saudieng.sa/English>"
                  },
                  {
                    "line": 343,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 344,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 345,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 346,
                    "text": "الأسئلة الشائعة <https://momah.gov.sa/ar/faqs>"
                  },
                  {
                    "line": 347,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 348,
                    "text": "تواصل معنا"
                  },
                  {
                    "line": 349,
                    "text": "بلاغات البلدية940 <tel:940>"
                  },
                  {
                    "line": 350,
                    "text": "سكني199090 <tel:199090>"
                  },
                  {
                    "line": 351,
                    "text": "بلدي199040 <tel:199040>"
                  },
                  {
                    "line": 352,
                    "text": "تابعنا على"
                  },
                  {
                    "line": 353,
                    "text": "[image: facebook] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/facebook.svg <https://www.facebook.com/saudimomra>"
                  },
                  {
                    "line": 354,
                    "text": "[image: instagram] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/instagram.svg <https://www.instagram.com/saudimomrah/?igshid=NTc4MTIwNjQ2YQ%3D%3D>"
                  },
                  {
                    "line": 355,
                    "text": "[image: twitter] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/twitter.svg <https://x.com/Momah_SA>"
                  },
                  {
                    "line": 356,
                    "text": "<https://www.youtube.com/user/SaudiMOMRA>"
                  },
                  {
                    "line": 357,
                    "text": "[image: snapchat] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/snapchat.svg <https://www.snapchat.com/add/saudihousing>"
                  },
                  {
                    "line": 358,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 359,
                    "text": "[image: apple store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/sa/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 360,
                    "text": "[image: google play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 361,
                    "text": "خريطة الموقع <https://momah.gov.sa/sitemap>"
                  },
                  {
                    "line": 362,
                    "text": "شروط الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 363,
                    "text": "جميع الحقوق محفوظة - وزارة البلديات والإسكان © 2026"
                  },
                  {
                    "line": 364,
                    "text": "تم تطويره وصيانته بواسطة وزارة البلديات والإسكان"
                  },
                  {
                    "line": 365,
                    "text": "آخر تحديث: 2026/11/06"
                  },
                  {
                    "line": 366,
                    "text": "[image: 2026 Year of Artificial Intelligence] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/AiLogo.svg"
                  },
                  {
                    "line": 367,
                    "text": "[image: وزارة البلديات والإسكان] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/logo.png <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 368,
                    "text": "[image: Vision 2030] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/roya.png <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 369,
                    "text": "[image: W3C XHTML 1.0 Validated] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f1.png"
                  },
                  {
                    "line": 370,
                    "text": "[image: W3C CSS Validated] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f2.png"
                  },
                  {
                    "line": 371,
                    "text": "[image: WAI-A WCAG 1.0] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f3.png"
                  },
                  {
                    "line": 372,
                    "text": "[image: Ehsan] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/ehsan.svg <https://ehsan.sa/>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 24129,
    "output_tokens": 4210,
    "total_tokens": 28339,
    "provider_total_tokens": 28339,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21744,
    "cache_write_input_tokens": 2384
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 36.60052684599941
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كامل محتوى الوثيقة. سأبني الملفين الآن."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "roads-permit-workflow-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "workflow.json",
                  "content": "{\n  \"scope\": \"roads\",\n  \"work_types\": [\n    \"إنشاء الطرق\",\n    \"صيانة الطرق\"\n  ],\n  \"unknown_inputs\": {\n    \"project\": null,\n    \"dates\": null,\n    \"team\": null,\n    \"road_closure\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"اختيار خدمة طلب إصدار تصريح أعمال طرق من قائمة الخدمات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"النظام\",\n      \"action\": \"استعراض بيانات مقدم الطلب تلقائياً\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات المشروع (النطاق المكاني والزمني)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق أو رسم مسارات الأعمال (Shape File)\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات خطة العمل\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق المرفقات المطلوبة (خطة الأمن والسلامة، خطة التحكم المروري إن لزم)\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"الإقرار بالموافقة على الشروط والأحكام\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرسال الطلب للاعتماد\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"الجهات المعنية / الأمانة\",\n      \"action\": \"تنسيق الجهات المعنية واعتماد الطلب\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"سداد رسوم التصريح عبر قنوات الدفع المعتمدة (مدى / ماستركارد / سداد)\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"النظام\",\n      \"action\": \"إصدار التصريح — تصبح حالة الطلب (تم إصدار التصريح)\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"طباعة التصريح عبر البحث برقم التصريح في قائمة تصاريح الحفريات\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"ممثل الجهة / المقاول\",\n      \"action\": \"تنفيذ الأعمال ضمن النطاق المكاني والزمني المعتمد\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"الأمانة\",\n      \"action\": \"إغلاق التصريح وتطبيق إجراءات حماية الشوارع المصانة على الطرق المتأثرة\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"conditional_traffic_plan\": {\n    \"condition\": \"الحاجة إلى إغلاق شارع\",\n    \"required_document\": \"خطة التحكم المروري وفق الدليل المعتمد\",\n    \"decision_available\": false,\n    \"note\": \"قرار إغلاق الشارع غير مقدم — يتعين تحديد الحاجة قبل إتمام N07\"\n  },\n  \"fee_amount\": null,\n  \"protection_after_closure\": \"بعد إغلاق التصريح تُطبَّق إجراءات حماية الشوارع المصانة على الطرق المتأثرة ضمن نطاق التصريح وفق المدد والضوابط المعتمدة\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة متطلبات تصريح أعمال طرق\n\n> المصدر: بطاقة خدمة **طلب إصدار تصريح أعمال طرق** — وزارة البلديات والإسكان (منصة بلدي)  \n> الرابط الرسمي: https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq\n\n---\n\n## 1. نطاق الخدمة\n\nخدمة تصريح أعمال الطرق إحدى **خدمات تنسيق أعمال البنية التحتية**، تمكّن ممثل الجهة من طلب إصدار تصريح أعمال الطرق ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد الرسوم وإصدار التصريح. تشمل:\n- **أعمال إنشاء الطرق**\n- **أعمال صيانة الطرق**\n\n---\n\n## 2. الجمهور المستهدف\n\n- المنشآت (القطاع الخاص)\n- الجهات الحكومية\n\n---\n\n## 3. متطلبات فريق العمل ⚠️ [معلومة مفقودة]\n\nقبل إضافة فريق العمل على الطلب يجب استيفاء **جميع** الشروط التالية:\n\n| المتطلب | التفاصيل |\n|---|---|\n| تعريف ممثلي الجهة | لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونياً |\n| تعريف فريق العمل | لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون) |\n| سريان السجلات التجارية | للمقاولين والاستشاريين طوال مدة الأعمال |\n| سريان شهادة تصنيف مقدمي خدمات المدن | للمقاولين والاستشاريين |\n| التأهيل الداخلي | تأهيل المقاولين والاستشاريين داخلياً لدى الأمانة ضمن نطاق العمل |\n| توقيع اتفاقية مستوى الخدمة | مع وزارة البلديات والإسكان |\n\n> **الحالة الراهنة:** لا يوجد فريق عمل مقدَّم — يجب استيفاء هذه المتطلبات قبل الشروع في الطلب.\n\n---\n\n## 4. المخططات والمرفقات المطلوبة\n\n| المرفق | التفاصيل | الإلزامية |\n|---|---|---|\n| المخططات الجغرافية لمسارات الأعمال | Shape File | إلزامي دائماً |\n| خطة الأمن والسلامة بالموقع | وفق دليل وسائل التحكم المروري | إلزامي دائماً |\n| خطة التحكم المروري | عند الحاجة لإغلاق شارع وفق الدليل المعتمد | **مشروط** (انظر القسم 5) |\n\n---\n\n## 5. شروط مرتبطة بنوع العمل وإغلاق الشارع ⚠️ [قرار مفقود]\n\n### 5-أ. أعمال إنشاء الطرق وصيانتها (مشترك)\n- يلتزم مقدم الطلب بتجهيز المخططات الجغرافية (Shape File) وخطة الأمن والسلامة في جميع الحالات.\n- يتعين تقديم الطلب **قبل موعد التنفيذ بمدة كافية** للتنسيق والاعتمادات.\n\n### 5-ب. شرط إغلاق الشارع (conditional_traffic_plan)\n- **إذا كانت الأعمال تستلزم إغلاق شارع:** يجب تجهيز **خطة التحكم المروري** وفق الدليل المعتمد وإرفاقها مع الطلب.\n- **القرار الحالي:** `road_closure = null` — لم يُحدَّد بعد ما إذا كان الإغلاق مطلوباً.\n- **الإجراء المطلوب:** تحديد الحاجة للإغلاق قبل اكتمال مرحلة N07 (إرفاق المرفقات).\n\n---\n\n## 6. الرسوم\n\n- الرسوم **غير محددة** في بطاقة الخدمة (`fee_amount = null`).\n- تُحسب عبر حاسبة الرسوم: https://apps.balady.gov.sa/Eservices/FeesCalculator\n- السداد متاح بعد الموافقة على الطلب عبر: **مدى، ماستركارد، سداد**.\n\n---\n\n## 7. إجراءات حماية الشوارع بعد إغلاق التصريح\n\nبعد إغلاق التصريح تُطبَّق **إجراءات حماية الشوارع المصانة** على الطرق المتأثرة ضمن نطاق التصريح، وفق **المدد والضوابط المعتمدة**.\n\n> المرجع التفصيلي: **الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول**.\n\n---\n\n## 8. المدخلات المجهولة (unknown_inputs)\n\n| الحقل | القيمة | السبب |\n|---|---|---|\n| `project` | null | لم يُقدَّم مشروع |\n| `dates` | null | لم تُحدَّد مواعيد تنفيذ |\n| `team` | null | لم يُحدَّد فريق العمل |\n| `road_closure` | null | لم يُتَّخذ قرار إغلاق الشارع |\n\n---\n\n## 9. معلومات الخدمة\n\n| البند | التفاصيل |\n|---|---|\n| وقت التنفيذ | 1–2 أيام عمل |\n| تاريخ إصدار الخدمة | 23/04/2026 |\n| خدمة العملاء | 199040 / infocs@momah.gov.sa |\n| أوقات العمل | 8:00 ص – 10:00 م طوال الأسبوع |\n| الخدمة الذاتية | 24/7 |\n| المنصة | بلدي (balady.gov.sa) |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_OgdS8JlkLyHwLGOcMUxEBZ",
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
        "inputTokens": 2384,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21744,
    "cacheReadInputTokens": 21744,
    "cacheWriteInputTokenCount": 2384,
    "cacheWriteInputTokens": 2384,
    "inputTokens": 1,
    "outputTokens": 4210,
    "serverToolUsage": {},
    "totalTokens": 28339
  },
  "metrics": {
    "latencyMs": 35974
  }
}
```

### Model text, verbatim

لديّ الآن كامل محتوى الوثيقة. سأبني الملفين الآن.
## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "لديّ الآن كامل محتوى الوثيقة. سأبني الملفين الآن."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "roads-permit-workflow-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "workflow.json",
                "content": "{\n  \"scope\": \"roads\",\n  \"work_types\": [\n    \"إنشاء الطرق\",\n    \"صيانة الطرق\"\n  ],\n  \"unknown_inputs\": {\n    \"project\": null,\n    \"dates\": null,\n    \"team\": null,\n    \"road_closure\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"اختيار خدمة طلب إصدار تصريح أعمال طرق من قائمة الخدمات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"النظام\",\n      \"action\": \"استعراض بيانات مقدم الطلب تلقائياً\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات المشروع (النطاق المكاني والزمني)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق أو رسم مسارات الأعمال (Shape File)\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات خطة العمل\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق المرفقات المطلوبة (خطة الأمن والسلامة، خطة التحكم المروري إن لزم)\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"الإقرار بالموافقة على الشروط والأحكام\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرسال الطلب للاعتماد\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"الجهات المعنية / الأمانة\",\n      \"action\": \"تنسيق الجهات المعنية واعتماد الطلب\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"سداد رسوم التصريح عبر قنوات الدفع المعتمدة (مدى / ماستركارد / سداد)\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"النظام\",\n      \"action\": \"إصدار التصريح — تصبح حالة الطلب (تم إصدار التصريح)\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"طباعة التصريح عبر البحث برقم التصريح في قائمة تصاريح الحفريات\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"ممثل الجهة / المقاول\",\n      \"action\": \"تنفيذ الأعمال ضمن النطاق المكاني والزمني المعتمد\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"الأمانة\",\n      \"action\": \"إغلاق التصريح وتطبيق إجراءات حماية الشوارع المصانة على الطرق المتأثرة\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"conditional_traffic_plan\": {\n    \"condition\": \"الحاجة إلى إغلاق شارع\",\n    \"required_document\": \"خطة التحكم المروري وفق الدليل المعتمد\",\n    \"decision_available\": false,\n    \"note\": \"قرار إغلاق الشارع غير مقدم — يتعين تحديد الحاجة قبل إتمام N07\"\n  },\n  \"fee_amount\": null,\n  \"protection_after_closure\": \"بعد إغلاق التصريح تُطبَّق إجراءات حماية الشوارع المصانة على الطرق المتأثرة ضمن نطاق التصريح وفق المدد والضوابط المعتمدة\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة متطلبات تصريح أعمال طرق\n\n> المصدر: بطاقة خدمة **طلب إصدار تصريح أعمال طرق** — وزارة البلديات والإسكان (منصة بلدي)  \n> الرابط الرسمي: https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq\n\n---\n\n## 1. نطاق الخدمة\n\nخدمة تصريح أعمال الطرق إحدى **خدمات تنسيق أعمال البنية التحتية**، تمكّن ممثل الجهة من طلب إصدار تصريح أعمال الطرق ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد الرسوم وإصدار التصريح. تشمل:\n- **أعمال إنشاء الطرق**\n- **أعمال صيانة الطرق**\n\n---\n\n## 2. الجمهور المستهدف\n\n- المنشآت (القطاع الخاص)\n- الجهات الحكومية\n\n---\n\n## 3. متطلبات فريق العمل ⚠️ [معلومة مفقودة]\n\nقبل إضافة فريق العمل على الطلب يجب استيفاء **جميع** الشروط التالية:\n\n| المتطلب | التفاصيل |\n|---|---|\n| تعريف ممثلي الجهة | لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونياً |\n| تعريف فريق العمل | لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون) |\n| سريان السجلات التجارية | للمقاولين والاستشاريين طوال مدة الأعمال |\n| سريان شهادة تصنيف مقدمي خدمات المدن | للمقاولين والاستشاريين |\n| التأهيل الداخلي | تأهيل المقاولين والاستشاريين داخلياً لدى الأمانة ضمن نطاق العمل |\n| توقيع اتفاقية مستوى الخدمة | مع وزارة البلديات والإسكان |\n\n> **الحالة الراهنة:** لا يوجد فريق عمل مقدَّم — يجب استيفاء هذه المتطلبات قبل الشروع في الطلب.\n\n---\n\n## 4. المخططات والمرفقات المطلوبة\n\n| المرفق | التفاصيل | الإلزامية |\n|---|---|---|\n| المخططات الجغرافية لمسارات الأعمال | Shape File | إلزامي دائماً |\n| خطة الأمن والسلامة بالموقع | وفق دليل وسائل التحكم المروري | إلزامي دائماً |\n| خطة التحكم المروري | عند الحاجة لإغلاق شارع وفق الدليل المعتمد | **مشروط** (انظر القسم 5) |\n\n---\n\n## 5. شروط مرتبطة بنوع العمل وإغلاق الشارع ⚠️ [قرار مفقود]\n\n### 5-أ. أعمال إنشاء الطرق وصيانتها (مشترك)\n- يلتزم مقدم الطلب بتجهيز المخططات الجغرافية (Shape File) وخطة الأمن والسلامة في جميع الحالات.\n- يتعين تقديم الطلب **قبل موعد التنفيذ بمدة كافية** للتنسيق والاعتمادات.\n\n### 5-ب. شرط إغلاق الشارع (conditional_traffic_plan)\n- **إذا كانت الأعمال تستلزم إغلاق شارع:** يجب تجهيز **خطة التحكم المروري** وفق الدليل المعتمد وإرفاقها مع الطلب.\n- **القرار الحالي:** `road_closure = null` — لم يُحدَّد بعد ما إذا كان الإغلاق مطلوباً.\n- **الإجراء المطلوب:** تحديد الحاجة للإغلاق قبل اكتمال مرحلة N07 (إرفاق المرفقات).\n\n---\n\n## 6. الرسوم\n\n- الرسوم **غير محددة** في بطاقة الخدمة (`fee_amount = null`).\n- تُحسب عبر حاسبة الرسوم: https://apps.balady.gov.sa/Eservices/FeesCalculator\n- السداد متاح بعد الموافقة على الطلب عبر: **مدى، ماستركارد، سداد**.\n\n---\n\n## 7. إجراءات حماية الشوارع بعد إغلاق التصريح\n\nبعد إغلاق التصريح تُطبَّق **إجراءات حماية الشوارع المصانة** على الطرق المتأثرة ضمن نطاق التصريح، وفق **المدد والضوابط المعتمدة**.\n\n> المرجع التفصيلي: **الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول**.\n\n---\n\n## 8. المدخلات المجهولة (unknown_inputs)\n\n| الحقل | القيمة | السبب |\n|---|---|---|\n| `project` | null | لم يُقدَّم مشروع |\n| `dates` | null | لم تُحدَّد مواعيد تنفيذ |\n| `team` | null | لم يُحدَّد فريق العمل |\n| `road_closure` | null | لم يُتَّخذ قرار إغلاق الشارع |\n\n---\n\n## 9. معلومات الخدمة\n\n| البند | التفاصيل |\n|---|---|\n| وقت التنفيذ | 1–2 أيام عمل |\n| تاريخ إصدار الخدمة | 23/04/2026 |\n| خدمة العملاء | 199040 / infocs@momah.gov.sa |\n| أوقات العمل | 8:00 ص – 10:00 م طوال الأسبوع |\n| الخدمة الذاتية | 24/7 |\n| المنصة | بلدي (balady.gov.sa) |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_OgdS8JlkLyHwLGOcMUxEBZ",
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
          "toolUseId": "tooluse_OgdS8JlkLyHwLGOcMUxEBZ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "89d60c6ba0131f95b57fbbaa4a0163f33c2349ae2ef10eeafc7ffe487e1de3bf",
                    "bytes": 5318
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "ef585aae291f4880b8e57a7a245a89037f46e4caee02b4f833bb3644e6e29644",
                    "bytes": 4312
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "عدّل النطاق: نريد خطة تصريح أعمال أرصفة بجميع فئاته المذكورة في البطاقة، بدلاً من أعمال الطرق. راجع ما يتغير وما يبقى من الاعتمادات والشروط والآثار بعد الإغلاق. أبقِ unknown_inputs كما هي ولا تنسب لنا مشروعاً أو اعتماداً."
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
    "input_tokens": 38637,
    "output_tokens": 65,
    "total_tokens": 38702,
    "provider_total_tokens": 38702,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 24128,
    "cache_write_input_tokens": 14506
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7332325030001812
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
              "document_id": "SA-MOMAH-SIDEWALKS"
            },
            "name": "read_document",
            "toolUseId": "tooluse_WS1hcuadAALr17kxjLdLMQ",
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
        "inputTokens": 14506,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24128,
    "cacheReadInputTokens": 24128,
    "cacheWriteInputTokenCount": 14506,
    "cacheWriteInputTokens": 14506,
    "inputTokens": 3,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 38702
  },
  "metrics": {
    "latencyMs": 1378
  }
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · [Native provider response](api_calls/008.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "SA-MOMAH-SIDEWALKS"
          },
          "name": "read_document",
          "toolUseId": "tooluse_WS1hcuadAALr17kxjLdLMQ",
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
          "toolUseId": "tooluse_WS1hcuadAALr17kxjLdLMQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-SIDEWALKS",
                  "title": "طلب إصدار تصريح أعمال أرصفة",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.845734+00:00",
                  "sha256": "3015dbab9335e0e3049089299028dd593d26e3c30234eb0250510cb9bcf0fe0f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    370
                  ]
                },
                "page": 1,
                "total_lines": 370,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft#main-content>"
                  },
                  {
                    "line": 2,
                    "text": "﻿"
                  },
                  {
                    "line": 3,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعوديةكيف تتحقق"
                  },
                  {
                    "line": 4,
                    "text": "الإعدادات"
                  },
                  {
                    "line": 5,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 6,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 14,
                    "text": "طباعة"
                  },
                  {
                    "line": 15,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 16,
                    "text": "أدوات سهولة الوصول"
                  },
                  {
                    "line": 17,
                    "text": "روابط المواقع الالكترونية الرسمية السعودية تنتهي بgov.saجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـgov.sa"
                  },
                  {
                    "line": 18,
                    "text": "المواقع الالكترونية الحكومية تستخدم بروتوكولHTTPS للتشفير و الأمان.تحقق من الموقع يستخدم بروتكول HTTPS"
                  },
                  {
                    "line": 19,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم:20260115074 <https://momah.gov.sa/ministry/raqmi>"
                  },
                  {
                    "line": 20,
                    "text": "[image: الرئيسية] https://momah.gov.sa/themes/custom/momrah-theme/logo.svg <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 21,
                    "text": "القائمة الرئيسية"
                  },
                  {
                    "line": 22,
                    "text": "الوزارة <https://momah.gov.sa/menu/ministry>"
                  },
                  {
                    "line": 23,
                    "text": "عن الوزارة"
                  },
                  {
                    "line": 24,
                    "text": "من نحن <https://momah.gov.sa/ar/about>"
                  },
                  {
                    "line": 25,
                    "text": "الهيكل التنظيمي <https://momah.gov.sa/ar/organizational-structure>"
                  },
                  {
                    "line": 26,
                    "text": "السيرة الذاتية لمعالي الوزير <https://momah.gov.sa/ar/ministercv>"
                  },
                  {
                    "line": 27,
                    "text": "المبادرات المساهمة في 2030 <https://momah.gov.sa/ar/initiatives>"
                  },
                  {
                    "line": 28,
                    "text": "البيانات والمشاركة"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الإلكترونية <https://momah.gov.sa/ar/node/16369>"
                  },
                  {
                    "line": 30,
                    "text": "البيانات المفتوحة <https://momah.gov.sa/ar/open-data>"
                  },
                  {
                    "line": 31,
                    "text": "مكتبة الدراسات <https://momah.gov.sa/ar/studies-library>"
                  },
                  {
                    "line": 32,
                    "text": "المصطلحات <https://momah.gov.sa/ar/dictionary>"
                  },
                  {
                    "line": 33,
                    "text": "الأنظمة والسياسات"
                  },
                  {
                    "line": 34,
                    "text": "الأنظمة واللوائح <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 35,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 36,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 37,
                    "text": "سياسة الإستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 38,
                    "text": "خطط الكوارث <https://momah.gov.sa/ar/disaster-plans>"
                  },
                  {
                    "line": 39,
                    "text": "المنصات <https://momah.gov.sa/menu/programs>"
                  },
                  {
                    "line": 40,
                    "text": "بلدي <https://balady.gov.sa>"
                  },
                  {
                    "line": 41,
                    "text": "فرص <https://furas.momah.gov.sa/>"
                  },
                  {
                    "line": 42,
                    "text": "إتمام <https://etmam.momah.gov.sa/>"
                  },
                  {
                    "line": 43,
                    "text": "سكني <https://sakani.sa>"
                  },
                  {
                    "line": 44,
                    "text": "إيجار <https://momah.gov.sa/ar/node/17078>"
                  },
                  {
                    "line": 45,
                    "text": "التحفيز العقاري <https://lo.momah.gov.sa/>"
                  },
                  {
                    "line": 46,
                    "text": "مُـلاّك <https://mullak.rega.gov.sa/>"
                  },
                  {
                    "line": 47,
                    "text": "الإسكان التنموي <https://tanmawi.momah.gov.sa/>"
                  },
                  {
                    "line": 48,
                    "text": "البناء المستدام <https://mostadam.sa/ar>"
                  },
                  {
                    "line": 49,
                    "text": "فرز الوحدات العقارية <https://subdivision-services.rega.gov.sa/>"
                  },
                  {
                    "line": 50,
                    "text": "المعهد العقاري السعودي <https://momah.gov.sa/ar/node/16790>"
                  },
                  {
                    "line": 51,
                    "text": "مبادرة البناء الحديث <https://mc.momah.gov.sa/>"
                  },
                  {
                    "line": 52,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 53,
                    "text": "المركز الإعلامي <https://momah.gov.sa/menu/media-center>"
                  },
                  {
                    "line": 54,
                    "text": "أخبار الوزارة <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 55,
                    "text": "المجلة <https://momah.gov.sa/ar/housing-magazine>"
                  },
                  {
                    "line": 56,
                    "text": "الأدلة والهويات الاتصالية <https://momah.gov.sa/ar/identity>"
                  },
                  {
                    "line": 57,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 58,
                    "text": "الاعلانات <https://momah.gov.sa/ar/announcements>"
                  },
                  {
                    "line": 59,
                    "text": "الاستبيانات <https://momah.gov.sa/ar/surveys>"
                  },
                  {
                    "line": 60,
                    "text": "وسائل التواصل الاجتماعي <https://momah.gov.sa/ar/social-media>"
                  },
                  {
                    "line": 61,
                    "text": "نشرة الإسكان <https://momah.gov.sa/ar/housing-periodical>"
                  },
                  {
                    "line": 62,
                    "text": "تواصل معنا <https://momah.gov.sa/menu/contacts>"
                  },
                  {
                    "line": 63,
                    "text": "المساعدة والدعم <https://momah.gov.sa/ar/help-and-support>"
                  },
                  {
                    "line": 64,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 65,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 66,
                    "text": "رأيك يهمنا <https://momah.gov.sa/form/your-opinion>"
                  },
                  {
                    "line": 67,
                    "text": "مركز الابتكار <https://momah.gov.sa/ar/innovationplatform>"
                  },
                  {
                    "line": 68,
                    "text": "الوظائف <https://momah.gov.sa/ar/node/14717>"
                  },
                  {
                    "line": 69,
                    "text": "تواصل مع معالي الوزير <https://momah.gov.sa/ar/node/15032>"
                  },
                  {
                    "line": 70,
                    "text": "الشراكات و التعاون الدولي <https://momah.gov.sa/form/partnerships-and-cooperation>"
                  },
                  {
                    "line": 71,
                    "text": "الاستعلام عن المعاملات <https://momah.gov.sa/ar/node/16900>"
                  },
                  {
                    "line": 72,
                    "text": "بحث"
                  },
                  {
                    "line": 73,
                    "text": "بحث"
                  },
                  {
                    "line": 74,
                    "text": "بحث"
                  },
                  {
                    "line": 75,
                    "text": "البحث المتقدم <https://momah.gov.sa/ar/content-search>"
                  },
                  {
                    "line": 76,
                    "text": "نتائج البحث"
                  },
                  {
                    "line": 77,
                    "text": "ترتيب حسب"
                  },
                  {
                    "line": 78,
                    "text": "تصفية"
                  },
                  {
                    "line": 79,
                    "text": "نوع المحتوى"
                  },
                  {
                    "line": 80,
                    "text": "news الأخبار"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
    "input_tokens": 41643,
    "output_tokens": 102,
    "total_tokens": 41745,
    "provider_total_tokens": 41745,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38634,
    "cache_write_input_tokens": 3008
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.055279497000811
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
              "document_id": "SA-MOMAH-SIDEWALKS",
              "start_line": 110,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Yt6Vtshh6gUi5rR05fjEhS",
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
        "inputTokens": 3008,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38634,
    "cacheReadInputTokens": 38634,
    "cacheWriteInputTokenCount": 3008,
    "cacheWriteInputTokens": 3008,
    "inputTokens": 1,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 41745
  },
  "metrics": {
    "latencyMs": 1526
  }
}
```

## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "SA-MOMAH-SIDEWALKS",
            "start_line": 110,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Yt6Vtshh6gUi5rR05fjEhS",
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
          "toolUseId": "tooluse_Yt6Vtshh6gUi5rR05fjEhS",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-SIDEWALKS",
                  "title": "طلب إصدار تصريح أعمال أرصفة",
                  "url": "https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:35.845734+00:00",
                  "sha256": "3015dbab9335e0e3049089299028dd593d26e3c30234eb0250510cb9bcf0fe0f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    370
                  ]
                },
                "page": 1,
                "total_lines": 370,
                "start_line": 110,
                "end_line": 229,
                "next_line": 230,
                "lines": [
                  {
                    "line": 110,
                    "text": "English <https://momah.gov.sa/en/e-services/issue-sidewalks-work-permit>"
                  },
                  {
                    "line": 111,
                    "text": "Breadcrumb"
                  },
                  {
                    "line": 112,
                    "text": "الرئيسية <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 113,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 114,
                    "text": "طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 115,
                    "text": "طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة"
                  },
                  {
                    "line": 117,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%A3%D8%B1%D8%B5%D9%81%D8%A9-0>"
                  },
                  {
                    "line": 118,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
                  },
                  {
                    "line": 119,
                    "text": "خدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح لتنفيذ أعمال الأرصفة ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية"
                  },
                  {
                    "line": 120,
                    "text": "واعتمادها ثم سداد الرسوم وإصدار التصريح. وتشمل أربع فئات: إنشاء الأرصفة، صيانة الأرصفة، أنسنة الأرصفة، والرصف بالأحجار."
                  },
                  {
                    "line": 121,
                    "text": "اتفاقية مستوى الخدمة <https://balady.gov.sa/sites/default/files/service/dlyl%20almstkhdm%20lkhdmt%20asdar%20tsryh%20a%60mal%20arsft%20-%20almstfyd_0.pdf>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 123,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 124,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 125,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 127,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 128,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 129,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Ftlb-asdar-tsryh-amal-arsft>"
                  },
                  {
                    "line": 130,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 131,
                    "text": "طباعة"
                  },
                  {
                    "line": 132,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 133,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 134,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 135,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 136,
                    "text": "من قائمة الخدمات طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 137,
                    "text": "يتم استعراض بيانات مقدم الطلب"
                  },
                  {
                    "line": 138,
                    "text": "ادخل بيانات المشروع"
                  },
                  {
                    "line": 139,
                    "text": "إرفاق أو رسم مسارات العمل"
                  },
                  {
                    "line": 140,
                    "text": "ادخل بيانات خطة العمل"
                  },
                  {
                    "line": 141,
                    "text": "ادخل بيانات فريق العمل (المشرف/ الاستشاري/المقاول)"
                  },
                  {
                    "line": 142,
                    "text": "ادخل المرفقات المطلوبة"
                  },
                  {
                    "line": 143,
                    "text": "الإقرار بالموافقة على الشروط"
                  },
                  {
                    "line": 144,
                    "text": "إرسال الطلب للاعتماد"
                  },
                  {
                    "line": 145,
                    "text": "يمكن متابعة الطلب من خلال خدمة طلباتي"
                  },
                  {
                    "line": 146,
                    "text": "بعد الموافقة على الطلب يتم سداد الرسوم ، تصبح حالة الطلب:(تم إصدار التصريح)"
                  },
                  {
                    "line": 147,
                    "text": "لطباعة التصريح ، ابحث برقم التصريح في قائمة(تصاريح الحفريات )"
                  },
                  {
                    "line": 148,
                    "text": "There are no service channels listed for this service."
                  },
                  {
                    "line": 149,
                    "text": "قم بالاطلاع على التعليمات التنفيذية بلائحة الغرامات والجزاءات عن المخالفة البلدية."
                  },
                  {
                    "line": 150,
                    "text": "لائحة الجزاءات عن المخالفات البلدية"
                  },
                  {
                    "line": 151,
                    "text": "تعريف ممثلي الجهة لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونيًا."
                  },
                  {
                    "line": 152,
                    "text": "تعريف فريق العمل لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون/استشاريون/مشرفون)."
                  },
                  {
                    "line": 153,
                    "text": "قبل إضافة فريق العمل على الطلب يجب استيفاء الآتي:"
                  },
                  {
                    "line": 154,
                    "text": "سريان السجلات التجارية للمقاولين والاستشاريين طوال مدة الأعمال."
                  },
                  {
                    "line": 155,
                    "text": "سريان شهادة تصنيف مقدمي خدمات المدن للمقاولين والاستشاريين."
                  },
                  {
                    "line": 156,
                    "text": "تأهيل المقاولين والاستشاريين داخليًا لدى الأمانة ضمن نطاق العمل."
                  },
                  {
                    "line": 157,
                    "text": "توقيع اتفاقية مستوى الخدمة مع وزارة البلديات والإسكان."
                  },
                  {
                    "line": 158,
                    "text": "تجهيز المخططات الجغرافية لمسارات الأعمال (Shape File)."
                  },
                  {
                    "line": 159,
                    "text": "تجهيز خطة الأمن والسلامة بالموقع وفق دليل وسائل التحكم المروري."
                  },
                  {
                    "line": 160,
                    "text": "تجهيز خطة التحكم المروري عند الحاجة لإغلاق شارع وفق الدليل المعتمد."
                  },
                  {
                    "line": 161,
                    "text": "تقديم الطلب قبل موعد التنفيذ بمدة كافية للتنسيق والاعتمادات."
                  },
                  {
                    "line": 162,
                    "text": "مراجعة الطلب واعتماد صحة البيانات قبل الإرسال."
                  },
                  {
                    "line": 163,
                    "text": "الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول (رابط الدليل)"
                  },
                  {
                    "line": 164,
                    "text": "تعرف على قائمة الاشتراطات والموافقات الحكومية المطلوبة بحسب نوع النشاط."
                  },
                  {
                    "line": 165,
                    "text": "متطلبات واشتراطات الخدمة <https://www.balady.gov.sa/ar/node/10937>"
                  },
                  {
                    "line": 166,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 167,
                    "text": "المنشآت"
                  },
                  {
                    "line": 168,
                    "text": "جهات حكومية"
                  },
                  {
                    "line": 169,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 170,
                    "text": "1 - 2 أيام"
                  },
                  {
                    "line": 171,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 172,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 173,
                    "text": "21/05/2026"
                  },
                  {
                    "line": 174,
                    "text": "المنتج"
                  },
                  {
                    "line": 175,
                    "text": "خدمات تنسيق أعمال البنية التحتية"
                  },
                  {
                    "line": 176,
                    "text": "رسوم تقديم الخدمة"
                  },
                  {
                    "line": 177,
                    "text": "حاسبة الرسوم <https://apps.balady.gov.sa/Eservices/FeesCalculator>"
                  },
                  {
                    "line": 178,
                    "text": "رسائل نصية قصيرة"
                  },
                  {
                    "line": 179,
                    "text": "متوفّر"
                  },
                  {
                    "line": 180,
                    "text": "قنوات الدفع"
                  },
                  {
                    "line": 181,
                    "text": "[image: Mada] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mada.svg"
                  },
                  {
                    "line": 182,
                    "text": "[image: Mastercard] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mastercard.svg"
                  },
                  {
                    "line": 183,
                    "text": "[image: Payment method icon] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon.svg"
                  },
                  {
                    "line": 184,
                    "text": "[image: Payment method icon (1)] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon%20(1).svg"
                  },
                  {
                    "line": 185,
                    "text": "[image: Sadad] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Sadad.svg"
                  },
                  {
                    "line": 186,
                    "text": "تحميل دليل المستخدم <https://www.balady.gov.sa/ar/services/25281/guide>"
                  },
                  {
                    "line": 187,
                    "text": "خدمة العملاء"
                  },
                  {
                    "line": 188,
                    "text": "الهاتف"
                  },
                  {
                    "line": 189,
                    "text": "199040 <tel:199040>"
                  },
                  {
                    "line": 190,
                    "text": "البريد الالكتروني"
                  },
                  {
                    "line": 191,
                    "text": "infocs@momah.gov.sa <mailto:infocs@momah.gov.sa>"
                  },
                  {
                    "line": 192,
                    "text": "أوقات العمل"
                  },
                  {
                    "line": 193,
                    "text": "8:00 ص - 10:00 م على مدار الأسبوع"
                  },
                  {
                    "line": 194,
                    "text": "الخدمات الذاتية"
                  },
                  {
                    "line": 195,
                    "text": "24/7 على مدار الساعة"
                  },
                  {
                    "line": 196,
                    "text": "زمن الاستجابة"
                  },
                  {
                    "line": 197,
                    "text": "24 ساعة"
                  },
                  {
                    "line": 198,
                    "text": "الشكاوى"
                  },
                  {
                    "line": 199,
                    "text": "رفع شكوى <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 200,
                    "text": "بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"
                  },
                  {
                    "line": 201,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 202,
                    "text": "[image: google-play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 203,
                    "text": "[image: apple-store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/us/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 204,
                    "text": "يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."
                  },
                  {
                    "line": 205,
                    "text": "خدمات ذات الصلة"
                  },
                  {
                    "line": 206,
                    "text": "عرض الكل <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 207,
                    "text": "يمكنك الاطلاع على الخدمات التابعة"
                  },
                  {
                    "line": 208,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 209,
                    "text": "تجديد رخصة تشغيل أبراج الاتصالات"
                  },
                  {
                    "line": 210,
                    "text": "تمكن هذه الخدمة مقدمي خدمات الاتصالات من تقديم طلب تجديد رخصة تشغيل أبراج اتصالات."
                  },
                  {
                    "line": 211,
                    "text": "الرخص الإنشائيةإلكتروني"
                  },
                  {
                    "line": 212,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tjdyd-rkhst-tshghyl-abraj>ابدأ الخدمة"
                  },
                  {
                    "line": 213,
                    "text": "<https://balady.gov.sa/ar/services/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D8%B1%D8%AE%D8%B5%D8%A9-%D8%AA%D8%B4%D8%BA%D9%8A%D9%84-%D8%A3%D8%A8%D8%B1%D8%A7%D8%AC-%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA>"
                  },
                  {
                    "line": 214,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 215,
                    "text": "طلب الاستفادة من خدمة الإسكان التنموي"
                  },
                  {
                    "line": 216,
                    "text": "تتيح الخدمة للمستفيدين المستوفين لمتطلبات الاستحقاق تقديم طلب الاستفادة من الإسكان التنموي عبر منصة…"
                  },
                  {
                    "line": 217,
                    "text": "الإسكان التنمويإلكتروني"
                  },
                  {
                    "line": 218,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-alastfadt-mn-khdmt-alaskan>ابدأ الخدمة <https://sakani.sa/services/tanmwy>"
                  },
                  {
                    "line": 219,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 220,
                    "text": "طلب إصدار تصريح أعمال أرصفة"
                  },
                  {
                    "line": 221,
                    "text": "خدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"
                  },
                  {
                    "line": 222,
                    "text": "خدمات تنسيق أعمال البنية التحتيةإلكتروني"
                  },
                  {
                    "line": 223,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft>ابدأ الخدمة"
                  },
                  {
                    "line": 224,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%A3%D8%B1%D8%B5%D9%81%D8%A9-0>"
                  },
                  {
                    "line": 225,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 226,
                    "text": "طلب إصدار تصريح أعمال طرق"
                  },
                  {
                    "line": 227,
                    "text": "خدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"
                  },
                  {
                    "line": 228,
                    "text": "خدمات تنسيق أعمال البنية التحتيةإلكتروني"
                  },
                  {
                    "line": 229,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq>ابدأ الخدمة"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document. Capture date is not an effective date; independent source/Arabic/rights review pending.",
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46933,
    "output_tokens": 266,
    "total_tokens": 47199,
    "provider_total_tokens": 47199,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41642,
    "cache_write_input_tokens": 5290
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.634756749000189
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ كل ما أحتاجه. الآن أُجري المقارنة بين الوثيقتين وأبني المراجعة وأحفظ المراجعة الثانية.\n\n**ما يتغير:** `scope`، `work_types` (4 فئات بدلاً من 2)، تاريخ إصدار الخدمة، رابط دليل المستخدم.  \n**ما يبقى كما هو:** جميع خطوات التقديم، متطلبات فريق العمل، المخططات، شرط إغلاق الشارع، إجراءات الحماية بعد الإغلاق، قنوات الدفع، وقت التنفيذ، `fee_amount = null`، `unknown_inputs`."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_etjNSr2iR5xZtlZAiwt6f9",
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
        "inputTokens": 5290,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41642,
    "cacheReadInputTokens": 41642,
    "cacheWriteInputTokenCount": 5290,
    "cacheWriteInputTokens": 5290,
    "inputTokens": 1,
    "outputTokens": 266,
    "serverToolUsage": {},
    "totalTokens": 47199
  },
  "metrics": {
    "latencyMs": 4216
  }
}
```

### Model text, verbatim

لديّ كل ما أحتاجه. الآن أُجري المقارنة بين الوثيقتين وأبني المراجعة وأحفظ المراجعة الثانية.

**ما يتغير:** `scope`، `work_types` (4 فئات بدلاً من 2)، تاريخ إصدار الخدمة، رابط دليل المستخدم.  
**ما يبقى كما هو:** جميع خطوات التقديم، متطلبات فريق العمل، المخططات، شرط إغلاق الشارع، إجراءات الحماية بعد الإغلاق، قنوات الدفع، وقت التنفيذ، `fee_amount = null`، `unknown_inputs`.
## API call 10

[Full submitted request](api_calls/010.request.json) · [Native provider response](api_calls/010.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "لديّ كل ما أحتاجه. الآن أُجري المقارنة بين الوثيقتين وأبني المراجعة وأحفظ المراجعة الثانية.\n\n**ما يتغير:** `scope`، `work_types` (4 فئات بدلاً من 2)، تاريخ إصدار الخدمة، رابط دليل المستخدم.  \n**ما يبقى كما هو:** جميع خطوات التقديم، متطلبات فريق العمل، المخططات، شرط إغلاق الشارع، إجراءات الحماية بعد الإغلاق، قنوات الدفع، وقت التنفيذ، `fee_amount = null`، `unknown_inputs`."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_etjNSr2iR5xZtlZAiwt6f9",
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
          "toolUseId": "tooluse_etjNSr2iR5xZtlZAiwt6f9",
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
                        "path": "bundle/revision-1/review.md",
                        "sha256": "89d60c6ba0131f95b57fbbaa4a0163f33c2349ae2ef10eeafc7ffe487e1de3bf",
                        "bytes": 5318
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "ef585aae291f4880b8e57a7a245a89037f46e4caee02b4f833bb3644e6e29644",
                        "bytes": 4312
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 47369,
    "output_tokens": 4880,
    "total_tokens": 52249,
    "provider_total_tokens": 52249,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46932,
    "cache_write_input_tokens": 436
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.34865684000033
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
              "request_id": "sidewalks-permit-workflow-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "workflow.json",
                  "content": "{\n  \"scope\": \"sidewalks\",\n  \"work_types\": [\n    \"إنشاء الأرصفة\",\n    \"صيانة الأرصفة\",\n    \"أنسنة الأرصفة\",\n    \"الرصف بالأحجار\"\n  ],\n  \"unknown_inputs\": {\n    \"project\": null,\n    \"dates\": null,\n    \"team\": null,\n    \"road_closure\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"اختيار خدمة طلب إصدار تصريح أعمال أرصفة من قائمة الخدمات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"النظام\",\n      \"action\": \"استعراض بيانات مقدم الطلب تلقائياً\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات المشروع (النطاق المكاني والزمني)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق أو رسم مسارات الأعمال (Shape File)\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات خطة العمل\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق المرفقات المطلوبة (خطة الأمن والسلامة، خطة التحكم المروري إن لزم)\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"الإقرار بالموافقة على الشروط والأحكام\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرسال الطلب للاعتماد\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"الجهات المعنية / الأمانة\",\n      \"action\": \"تنسيق الجهات المعنية واعتماد الطلب\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"سداد رسوم التصريح عبر قنوات الدفع المعتمدة (مدى / ماستركارد / سداد)\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"النظام\",\n      \"action\": \"إصدار التصريح — تصبح حالة الطلب (تم إصدار التصريح)\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"طباعة التصريح بالبحث برقمه في قائمة تصاريح الحفريات\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"ممثل الجهة / المقاول\",\n      \"action\": \"تنفيذ الأعمال ضمن النطاق المكاني والزمني المعتمد\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"الأمانة\",\n      \"action\": \"إغلاق التصريح وتطبيق إجراءات حماية الشوارع المصانة على الأرصفة المتأثرة\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"conditional_traffic_plan\": {\n    \"condition\": \"الحاجة إلى إغلاق شارع\",\n    \"required_document\": \"خطة التحكم المروري وفق الدليل المعتمد\",\n    \"decision_available\": false,\n    \"note\": \"قرار إغلاق الشارع غير مقدم — يتعين تحديد الحاجة قبل إتمام N07\"\n  },\n  \"fee_amount\": null,\n  \"protection_after_closure\": \"بعد إغلاق التصريح تُطبَّق إجراءات حماية الشوارع المصانة على الأرصفة المتأثرة ضمن نطاق التصريح وفق المدد والضوابط المعتمدة\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة متطلبات تصريح أعمال أرصفة\n\n> **المصدر:** بطاقة خدمة **طلب إصدار تصريح أعمال أرصفة** — وزارة البلديات والإسكان (منصة بلدي)  \n> الرابط الرسمي: https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft\n\n---\n\n## 1. التغييرات عن نسخة أعمال الطرق\n\n| العنصر | نسخة الطرق (المراجعة 1) | نسخة الأرصفة (هذه المراجعة) |\n|---|---|---|\n| `scope` | `roads` | `sidewalks` |\n| `work_types` | إنشاء الطرق، صيانة الطرق (فئتان) | إنشاء الأرصفة، صيانة الأرصفة، أنسنة الأرصفة، الرصف بالأحجار **(أربع فئات)** |\n| تاريخ إصدار الخدمة | 23/04/2026 | **21/05/2026** |\n| رابط دليل المستخدم | `/services/25245/guide` | **`/services/25281/guide`** |\n\n---\n\n## 2. ما يبقى دون تغيير\n\nجميع العناصر التالية **متطابقة** بين الخدمتين وفق الوثيقتين:\n\n- **خطوات التقديم التسع** (من اختيار الخدمة حتى طباعة التصريح) — نصٌّ مطابق.\n- **متطلبات فريق العمل** بالكامل (تعريف الممثلين، سريان السجلات التجارية، شهادة تصنيف مقدمي خدمات المدن، التأهيل الداخلي لدى الأمانة، توقيع اتفاقية مستوى الخدمة).\n- **المخططات الجغرافية** (Shape File) — إلزامي في الحالتين.\n- **خطة الأمن والسلامة** وفق دليل وسائل التحكم المروري — إلزامية في الحالتين.\n- **شرط إغلاق الشارع** وخطة التحكم المروري — مشروط في الحالتين.\n- **إجراءات الحماية بعد إغلاق التصريح** — مطبَّقة على الطرق/الأرصفة المتأثرة وفق المدد والضوابط المعتمدة.\n- **وقت التنفيذ:** 1–2 يوم عمل.\n- **قنوات الدفع:** مدى، ماستركارد، سداد.\n- **`fee_amount = null`** — تُحسب عبر حاسبة الرسوم.\n- **`unknown_inputs`** كما هي: project=null, dates=null, team=null, road_closure=null.\n\n---\n\n## 3. نطاق الخدمة\n\nخدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح لتنفيذ أعمال الأرصفة ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد الرسوم وإصدار التصريح. وتشمل **أربع فئات**:\n1. إنشاء الأرصفة\n2. صيانة الأرصفة\n3. أنسنة الأرصفة\n4. الرصف بالأحجار\n\n---\n\n## 4. متطلبات فريق العمل ⚠️ [معلومة مفقودة]\n\nقبل إضافة فريق العمل على الطلب يجب استيفاء **جميع** الشروط التالية:\n\n| المتطلب | التفاصيل |\n|---|---|\n| تعريف ممثلي الجهة | لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونياً |\n| تعريف فريق العمل | لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون) |\n| سريان السجلات التجارية | للمقاولين والاستشاريين طوال مدة الأعمال |\n| سريان شهادة تصنيف مقدمي خدمات المدن | للمقاولين والاستشاريين |\n| التأهيل الداخلي | تأهيل المقاولين والاستشاريين داخلياً لدى الأمانة ضمن نطاق العمل |\n| توقيع اتفاقية مستوى الخدمة | مع وزارة البلديات والإسكان |\n\n> **الحالة الراهنة:** `team = null` — يجب استيفاء هذه المتطلبات قبل الشروع في الطلب.\n\n---\n\n## 5. المخططات والمرفقات المطلوبة\n\n| المرفق | التفاصيل | الإلزامية |\n|---|---|---|\n| المخططات الجغرافية لمسارات الأعمال | Shape File | إلزامي دائماً |\n| خطة الأمن والسلامة بالموقع | وفق دليل وسائل التحكم المروري | إلزامي دائماً |\n| خطة التحكم المروري | عند الحاجة لإغلاق شارع وفق الدليل المعتمد | **مشروط** (انظر القسم 6) |\n\n---\n\n## 6. شرط إغلاق الشارع (conditional_traffic_plan) ⚠️ [قرار مفقود]\n\n- **إذا كانت أعمال الأرصفة تستلزم إغلاق شارع:** يجب تجهيز **خطة التحكم المروري** وفق الدليل المعتمد وإرفاقها مع الطلب.\n- **القرار الحالي:** `road_closure = null` — لم يُحدَّد بعد ما إذا كان الإغلاق مطلوباً.\n- **الإجراء المطلوب:** تحديد الحاجة للإغلاق قبل اكتمال مرحلة N07 (إرفاق المرفقات).\n\n> ملاحظة: هذا الشرط مطبَّق بنفس الآلية في كلا الخدمتين (أرصفة وطرق).\n\n---\n\n## 7. الرسوم\n\n- الرسوم **غير محددة** في بطاقة الخدمة (`fee_amount = null`).\n- تُحسب عبر حاسبة الرسوم: https://apps.balady.gov.sa/Eservices/FeesCalculator\n- السداد متاح بعد الموافقة على الطلب عبر: **مدى، ماستركارد، سداد**.\n\n---\n\n## 8. إجراءات الحماية بعد إغلاق التصريح\n\nبعد إغلاق التصريح تُطبَّق **إجراءات حماية الشوارع المصانة** على الأرصفة المتأثرة ضمن نطاق التصريح، وفق **المدد والضوابط المعتمدة**.\n\n> المرجع التفصيلي: **الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول**.\n\n---\n\n## 9. المدخلات المجهولة (unknown_inputs) — محفوظة دون تغيير\n\n| الحقل | القيمة | السبب |\n|---|---|---|\n| `project` | null | لم يُقدَّم مشروع |\n| `dates` | null | لم تُحدَّد مواعيد تنفيذ |\n| `team` | null | لم يُحدَّد فريق العمل |\n| `road_closure` | null | لم يُتَّخذ قرار إغلاق الشارع |\n\n---\n\n## 10. معلومات الخدمة\n\n| البند | التفاصيل |\n|---|---|\n| وقت التنفيذ | 1–2 يوم عمل |\n| تاريخ إصدار الخدمة | 21/05/2026 |\n| خدمة العملاء | 199040 / infocs@momah.gov.sa |\n| أوقات العمل | 8:00 ص – 10:00 م طوال الأسبوع |\n| الخدمة الذاتية | 24/7 |\n| المنصة | بلدي (balady.gov.sa) |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_QFU7i5EXGN10YStbL4adou",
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
        "inputTokens": 436,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46932,
    "cacheReadInputTokens": 46932,
    "cacheWriteInputTokenCount": 436,
    "cacheWriteInputTokens": 436,
    "inputTokens": 1,
    "outputTokens": 4880,
    "serverToolUsage": {},
    "totalTokens": 52249
  },
  "metrics": {
    "latencyMs": 38900
  }
}
```

## API call 11

[Full submitted request](api_calls/011.request.json) · [Native provider response](api_calls/011.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "request_id": "sidewalks-permit-workflow-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "workflow.json",
                "content": "{\n  \"scope\": \"sidewalks\",\n  \"work_types\": [\n    \"إنشاء الأرصفة\",\n    \"صيانة الأرصفة\",\n    \"أنسنة الأرصفة\",\n    \"الرصف بالأحجار\"\n  ],\n  \"unknown_inputs\": {\n    \"project\": null,\n    \"dates\": null,\n    \"team\": null,\n    \"road_closure\": null\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"اختيار خدمة طلب إصدار تصريح أعمال أرصفة من قائمة الخدمات\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"النظام\",\n      \"action\": \"استعراض بيانات مقدم الطلب تلقائياً\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات المشروع (النطاق المكاني والزمني)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق أو رسم مسارات الأعمال (Shape File)\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات خطة العمل\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إدخال بيانات فريق العمل (المشرف / الاستشاري / المقاول)\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرفاق المرفقات المطلوبة (خطة الأمن والسلامة، خطة التحكم المروري إن لزم)\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"الإقرار بالموافقة على الشروط والأحكام\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"إرسال الطلب للاعتماد\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"الجهات المعنية / الأمانة\",\n      \"action\": \"تنسيق الجهات المعنية واعتماد الطلب\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"سداد رسوم التصريح عبر قنوات الدفع المعتمدة (مدى / ماستركارد / سداد)\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"النظام\",\n      \"action\": \"إصدار التصريح — تصبح حالة الطلب (تم إصدار التصريح)\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ممثل الجهة\",\n      \"action\": \"طباعة التصريح بالبحث برقمه في قائمة تصاريح الحفريات\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"ممثل الجهة / المقاول\",\n      \"action\": \"تنفيذ الأعمال ضمن النطاق المكاني والزمني المعتمد\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"الأمانة\",\n      \"action\": \"إغلاق التصريح وتطبيق إجراءات حماية الشوارع المصانة على الأرصفة المتأثرة\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"conditional_traffic_plan\": {\n    \"condition\": \"الحاجة إلى إغلاق شارع\",\n    \"required_document\": \"خطة التحكم المروري وفق الدليل المعتمد\",\n    \"decision_available\": false,\n    \"note\": \"قرار إغلاق الشارع غير مقدم — يتعين تحديد الحاجة قبل إتمام N07\"\n  },\n  \"fee_amount\": null,\n  \"protection_after_closure\": \"بعد إغلاق التصريح تُطبَّق إجراءات حماية الشوارع المصانة على الأرصفة المتأثرة ضمن نطاق التصريح وفق المدد والضوابط المعتمدة\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة متطلبات تصريح أعمال أرصفة\n\n> **المصدر:** بطاقة خدمة **طلب إصدار تصريح أعمال أرصفة** — وزارة البلديات والإسكان (منصة بلدي)  \n> الرابط الرسمي: https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft\n\n---\n\n## 1. التغييرات عن نسخة أعمال الطرق\n\n| العنصر | نسخة الطرق (المراجعة 1) | نسخة الأرصفة (هذه المراجعة) |\n|---|---|---|\n| `scope` | `roads` | `sidewalks` |\n| `work_types` | إنشاء الطرق، صيانة الطرق (فئتان) | إنشاء الأرصفة، صيانة الأرصفة، أنسنة الأرصفة، الرصف بالأحجار **(أربع فئات)** |\n| تاريخ إصدار الخدمة | 23/04/2026 | **21/05/2026** |\n| رابط دليل المستخدم | `/services/25245/guide` | **`/services/25281/guide`** |\n\n---\n\n## 2. ما يبقى دون تغيير\n\nجميع العناصر التالية **متطابقة** بين الخدمتين وفق الوثيقتين:\n\n- **خطوات التقديم التسع** (من اختيار الخدمة حتى طباعة التصريح) — نصٌّ مطابق.\n- **متطلبات فريق العمل** بالكامل (تعريف الممثلين، سريان السجلات التجارية، شهادة تصنيف مقدمي خدمات المدن، التأهيل الداخلي لدى الأمانة، توقيع اتفاقية مستوى الخدمة).\n- **المخططات الجغرافية** (Shape File) — إلزامي في الحالتين.\n- **خطة الأمن والسلامة** وفق دليل وسائل التحكم المروري — إلزامية في الحالتين.\n- **شرط إغلاق الشارع** وخطة التحكم المروري — مشروط في الحالتين.\n- **إجراءات الحماية بعد إغلاق التصريح** — مطبَّقة على الطرق/الأرصفة المتأثرة وفق المدد والضوابط المعتمدة.\n- **وقت التنفيذ:** 1–2 يوم عمل.\n- **قنوات الدفع:** مدى، ماستركارد، سداد.\n- **`fee_amount = null`** — تُحسب عبر حاسبة الرسوم.\n- **`unknown_inputs`** كما هي: project=null, dates=null, team=null, road_closure=null.\n\n---\n\n## 3. نطاق الخدمة\n\nخدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح لتنفيذ أعمال الأرصفة ضمن نطاق مكاني وزمني محدد، عبر تنسيق الجهات المعنية واعتمادها ثم سداد الرسوم وإصدار التصريح. وتشمل **أربع فئات**:\n1. إنشاء الأرصفة\n2. صيانة الأرصفة\n3. أنسنة الأرصفة\n4. الرصف بالأحجار\n\n---\n\n## 4. متطلبات فريق العمل ⚠️ [معلومة مفقودة]\n\nقبل إضافة فريق العمل على الطلب يجب استيفاء **جميع** الشروط التالية:\n\n| المتطلب | التفاصيل |\n|---|---|\n| تعريف ممثلي الجهة | لدى مكتب تنسيق مشاريع البنية التحتية وربط الصلاحيات إلكترونياً |\n| تعريف فريق العمل | لدى مكاتب التنسيق في الأمانات (مقاولون مصنّفون / استشاريون / مشرفون) |\n| سريان السجلات التجارية | للمقاولين والاستشاريين طوال مدة الأعمال |\n| سريان شهادة تصنيف مقدمي خدمات المدن | للمقاولين والاستشاريين |\n| التأهيل الداخلي | تأهيل المقاولين والاستشاريين داخلياً لدى الأمانة ضمن نطاق العمل |\n| توقيع اتفاقية مستوى الخدمة | مع وزارة البلديات والإسكان |\n\n> **الحالة الراهنة:** `team = null` — يجب استيفاء هذه المتطلبات قبل الشروع في الطلب.\n\n---\n\n## 5. المخططات والمرفقات المطلوبة\n\n| المرفق | التفاصيل | الإلزامية |\n|---|---|---|\n| المخططات الجغرافية لمسارات الأعمال | Shape File | إلزامي دائماً |\n| خطة الأمن والسلامة بالموقع | وفق دليل وسائل التحكم المروري | إلزامي دائماً |\n| خطة التحكم المروري | عند الحاجة لإغلاق شارع وفق الدليل المعتمد | **مشروط** (انظر القسم 6) |\n\n---\n\n## 6. شرط إغلاق الشارع (conditional_traffic_plan) ⚠️ [قرار مفقود]\n\n- **إذا كانت أعمال الأرصفة تستلزم إغلاق شارع:** يجب تجهيز **خطة التحكم المروري** وفق الدليل المعتمد وإرفاقها مع الطلب.\n- **القرار الحالي:** `road_closure = null` — لم يُحدَّد بعد ما إذا كان الإغلاق مطلوباً.\n- **الإجراء المطلوب:** تحديد الحاجة للإغلاق قبل اكتمال مرحلة N07 (إرفاق المرفقات).\n\n> ملاحظة: هذا الشرط مطبَّق بنفس الآلية في كلا الخدمتين (أرصفة وطرق).\n\n---\n\n## 7. الرسوم\n\n- الرسوم **غير محددة** في بطاقة الخدمة (`fee_amount = null`).\n- تُحسب عبر حاسبة الرسوم: https://apps.balady.gov.sa/Eservices/FeesCalculator\n- السداد متاح بعد الموافقة على الطلب عبر: **مدى، ماستركارد، سداد**.\n\n---\n\n## 8. إجراءات الحماية بعد إغلاق التصريح\n\nبعد إغلاق التصريح تُطبَّق **إجراءات حماية الشوارع المصانة** على الأرصفة المتأثرة ضمن نطاق التصريح، وفق **المدد والضوابط المعتمدة**.\n\n> المرجع التفصيلي: **الدليل الشامل للأعمال المدنية للبنية التحتية 2024-1446 الإصدار الأول**.\n\n---\n\n## 9. المدخلات المجهولة (unknown_inputs) — محفوظة دون تغيير\n\n| الحقل | القيمة | السبب |\n|---|---|---|\n| `project` | null | لم يُقدَّم مشروع |\n| `dates` | null | لم تُحدَّد مواعيد تنفيذ |\n| `team` | null | لم يُحدَّد فريق العمل |\n| `road_closure` | null | لم يُتَّخذ قرار إغلاق الشارع |\n\n---\n\n## 10. معلومات الخدمة\n\n| البند | التفاصيل |\n|---|---|\n| وقت التنفيذ | 1–2 يوم عمل |\n| تاريخ إصدار الخدمة | 21/05/2026 |\n| خدمة العملاء | 199040 / infocs@momah.gov.sa |\n| أوقات العمل | 8:00 ص – 10:00 م طوال الأسبوع |\n| الخدمة الذاتية | 24/7 |\n| المنصة | بلدي (balady.gov.sa) |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_QFU7i5EXGN10YStbL4adou",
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
          "toolUseId": "tooluse_QFU7i5EXGN10YStbL4adou",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "7e3e2973a318bdf7a4a89b53fffffa45c423fc66a5b4fb7eb80d1f3acd04a397",
                    "bytes": 6995
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "65d20ec804888dcc1929a7856753a3b5ac85533656908c1bc6b87f8d44e8581d",
                    "bytes": 4386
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 64450,
    "output_tokens": 1062,
    "total_tokens": 65512,
    "provider_total_tokens": 65512,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47368,
    "cache_write_input_tokens": 17081
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.378515372000038
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكَّد في **المراجعة 2**. إليك التفاصيل الكاملة:\n\n---\n\n## المسارات المحلية\n\n| الملف | المسار |\n|---|---|\n| `workflow.json` | `bundle/revision-2/workflow.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر — مقارنة بمراجعة أعمال الطرق\n\n### 1. `scope` و`work_types`\nالبطاقة تنصّ صراحةً على **أربع فئات** بدلاً من فئتين [SA-MOMAH-SIDEWALKS#p1:L119-L120]:\n\n| الحقل | قيمة الطرق (مراجعة 1) | قيمة الأرصفة (مراجعة 2) |\n|---|---|---|\n| `scope` | `roads` | `sidewalks` |\n| `work_types` | إنشاء الطرق، صيانة الطرق | إنشاء الأرصفة، صيانة الأرصفة، **أنسنة الأرصفة**، **الرصف بالأحجار** |\n\n### 2. تاريخ إصدار الخدمة\n- الطرق: 23/04/2026 [SA-MOMAH-ROADS#p1:L173-L173]\n- الأرصفة: **21/05/2026** [SA-MOMAH-SIDEWALKS#p1:L173-L173]\n\n### 3. رابط دليل المستخدم\n- الطرق: `/services/25245/guide` [SA-MOMAH-ROADS#p1:L188-L188]\n- الأرصفة: `/services/25281/guide` [SA-MOMAH-SIDEWALKS#p1:L186-L186]\n\n### 4. `protection_after_closure`\nصيغة العبارة تُشير إلى \"الأرصفة المتأثرة\" بدلاً من \"الطرق المتأثرة\"، انسجاماً مع نطاق الخدمة.\n\n---\n\n## ما بقي دون تغيير\n\nكل العناصر التالية **متطابقة نصياً** في كلا البطاقتين [SA-MOMAH-SIDEWALKS#p1:L133-L165]:\n\n- **خطوات التقديم التسع** (من اختيار الخدمة حتى الطباعة)\n- **متطلبات فريق العمل** بالكامل: تعريف الممثلين، سريان السجلات التجارية، شهادة التصنيف، التأهيل الداخلي، اتفاقية مستوى الخدمة\n- **المخططات الجغرافية** (Shape File) — إلزامية دائماً\n- **شرط خطة التحكم المروري** عند الحاجة لإغلاق شارع — مشروط في الحالتين\n- **إجراءات الحماية بعد إغلاق التصريح** — مطبَّقة على الطرق/الأرصفة المتأثرة وفق المدد والضوابط المعتمدة\n- **قنوات الدفع** (مدى، ماستركارد، سداد) وقت التنفيذ (1–2 يوم)\n- **`fee_amount = null`** و**`unknown_inputs`** محفوظة كما أُمر (project, dates, team, road_closure كلها null)\n- **هيكل العقد nodes** بالكامل (N01–N15) — نفس التسلسل ونفس الشروط"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 17081,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47368,
    "cacheReadInputTokens": 47368,
    "cacheWriteInputTokenCount": 17081,
    "cacheWriteInputTokens": 17081,
    "inputTokens": 1,
    "outputTokens": 1062,
    "serverToolUsage": {},
    "totalTokens": 65512
  },
  "metrics": {
    "latencyMs": 14038
  }
}
```

### Model text, verbatim

الحفظ مؤكَّد في **المراجعة 2**. إليك التفاصيل الكاملة:

---

## المسارات المحلية

| الملف | المسار |
|---|---|
| `workflow.json` | `bundle/revision-2/workflow.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر — مقارنة بمراجعة أعمال الطرق

### 1. `scope` و`work_types`
البطاقة تنصّ صراحةً على **أربع فئات** بدلاً من فئتين [SA-MOMAH-SIDEWALKS#p1:L119-L120]:

| الحقل | قيمة الطرق (مراجعة 1) | قيمة الأرصفة (مراجعة 2) |
|---|---|---|
| `scope` | `roads` | `sidewalks` |
| `work_types` | إنشاء الطرق، صيانة الطرق | إنشاء الأرصفة، صيانة الأرصفة، **أنسنة الأرصفة**، **الرصف بالأحجار** |

### 2. تاريخ إصدار الخدمة
- الطرق: 23/04/2026 [SA-MOMAH-ROADS#p1:L173-L173]
- الأرصفة: **21/05/2026** [SA-MOMAH-SIDEWALKS#p1:L173-L173]

### 3. رابط دليل المستخدم
- الطرق: `/services/25245/guide` [SA-MOMAH-ROADS#p1:L188-L188]
- الأرصفة: `/services/25281/guide` [SA-MOMAH-SIDEWALKS#p1:L186-L186]

### 4. `protection_after_closure`
صيغة العبارة تُشير إلى "الأرصفة المتأثرة" بدلاً من "الطرق المتأثرة"، انسجاماً مع نطاق الخدمة.

---

## ما بقي دون تغيير

كل العناصر التالية **متطابقة نصياً** في كلا البطاقتين [SA-MOMAH-SIDEWALKS#p1:L133-L165]:

- **خطوات التقديم التسع** (من اختيار الخدمة حتى الطباعة)
- **متطلبات فريق العمل** بالكامل: تعريف الممثلين، سريان السجلات التجارية، شهادة التصنيف، التأهيل الداخلي، اتفاقية مستوى الخدمة
- **المخططات الجغرافية** (Shape File) — إلزامية دائماً
- **شرط خطة التحكم المروري** عند الحاجة لإغلاق شارع — مشروط في الحالتين
- **إجراءات الحماية بعد إغلاق التصريح** — مطبَّقة على الطرق/الأرصفة المتأثرة وفق المدد والضوابط المعتمدة
- **قنوات الدفع** (مدى، ماستركارد، سداد) وقت التنفيذ (1–2 يوم)
- **`fee_amount = null`** و**`unknown_inputs`** محفوظة كما أُمر (project, dates, team, road_closure كلها null)
- **هيكل العقد nodes** بالكامل (N01–N15) — نفس التسلسل ونفس الشروط
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 10,
    "agent_steps": 13,
    "user_turns": 1,
    "input_tokens": 331230,
    "output_tokens": 10984,
    "total_tokens": 342214,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 11,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 331230,
      "output_tokens": 10984,
      "total_tokens": 342214
    },
    "bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 274771,
      "cache_write_input_tokens": 56444,
      "output_tokens": 10984
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 274771,
      "cache_write_input_tokens": 56444,
      "output_tokens": 10984
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5318 bytes; SHA-256 `89d60c6ba0131f95b57fbbaa4a0163f33c2349ae2ef10eeafc7ffe487e1de3bf`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 4312 bytes; SHA-256 `ef585aae291f4880b8e57a7a245a89037f46e4caee02b4f833bb3644e6e29644`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6995 bytes; SHA-256 `7e3e2973a318bdf7a4a89b53fffffa45c423fc66a5b4fb7eb80d1f3acd04a397`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 4386 bytes; SHA-256 `65d20ec804888dcc1929a7856753a3b5ac85533656908c1bc6b87f8d44e8581d`.
