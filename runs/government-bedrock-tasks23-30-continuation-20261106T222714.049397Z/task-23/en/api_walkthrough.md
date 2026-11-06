# Exact Bedrock Converse walkthrough — GOV-TA-QA-001-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-001-ar",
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
    "tools_sha256": "ae23cd769e9999bd6a8efba7e0cbf394c1e516a752ecc09ce40dcbf9ed115bb8",
    "error_messages_sha256": "4ee190cc3c5b34b33fe50105c1e3d78f98bf1dd88c13c5f93a45eb2e103f0b80",
    "conditions_sha256": "91560507be9ff4f8cd33d0bdcb0d0c65de439e48a8e67db4df7fb0caa6200a1d",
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
    "text": "أجب عن سؤال المستخدم بالعربية، وأسند الادعاءات في الإجابة وفي الملفات النصية المحفوظة إلى مواضع تدعمها في الوثائق المتاحة. صِغ الإحالة إلى النص الذي اطّلعت عليه هكذا [DOCUMENT_ID#pPAGE:LSTART-LEND]، بما في ذلك الأقواس المربعة. للإحالة إلى سطر واحد، استخدم رقمه للبداية والنهاية معاً. وضّح ما لا تكفي الأدلة لتحديده.\n"
  },
  {
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 120 إجراءً، منها 110 استدعاءً للأدوات، خلال 2400 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "description": "List every retained document with provenance and page/line counts. Read and search operate on complete text. All tools use the retained collection without live web access.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"minItems\":1,\"description\":\"All retained documents, in stable collection order.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"Complete document catalogue.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "description": "Search all complete document text, optionally within one document. Query terms must all occur in an 8-line window, with windows starting every 4 lines. Matching applies Unicode NFKC and case folding, removes diacritics and tatweel, folds alef variants and alif maqsura to alef/ya, and converts Arabic/Persian digits to ASCII; letter/digit terms match substrings. Results retain original text and use document/page/line order without relevance ranking. Paginate with next_offset. No answer-specific passage filtering is used.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"Original submitted query.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Normalized term used in matching.\"},\"minItems\":1,\"description\":\"Distinct search terms in query order.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Requested matching-window offset.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Number of matching windows across the selected documents.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"Offset for the next batch, or null when no matches remain.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"Matching source windows; every returned line can be cited.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"Paginated full-text search results with original page/line addresses.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "description": "Read any sequential line span from any page of a retained document. Every represented line is available, including covers, other procedures, tables and form labels. Omitted page/start_line mean 1 and omitted max_lines means 80; at most 120 lines per call. Continue with next_line or select another page. Text is the frozen extraction of the original resource; extraction labels preserve uncertainty. No answer-specific passages are selected. Notation examples describe syntax and are not evidence references; use actual document identifiers and observed numeric page/line coordinates for evidence.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "أريد خطة تحضير قابلة للمراجعة لمسار الرخصة التجارية «تحت الإنشاء» ثم الرخصة النهائية في قطر، مع الحالات الشرطية التي تؤثر في مستندات الموقع والتجديد. استخدم الدليل المحفوظ؛ لم أحدد نشاطاً أو موقعاً أو مساحة، ولا أطلب ترخيصاً فعلياً. احفظ workflow.json بالمفاتيح construction_validity_years,civil_defence_area_threshold,stages,decisions,unknown_inputs، بحيث تبين مراحل الخطة ومتطلبات كل مرحلة والبدائل والشروط دون افتراض بيانات منشأة. احفظ review.md يبرر الخطة، ويبين متى تسمح الوثائق بالانتقال ومتى تبقى مسائل غير محسومة، وأعطني مساري الملفين. اكتب construction_validity_years وcivil_defence_area_threshold كقيم عددية في JSON دون علامات اقتباس، لا كنصوص وصفية أو كائنات."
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
    "input_tokens": 8610,
    "output_tokens": 66,
    "total_tokens": 8676,
    "provider_total_tokens": 8676,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7914,
    "cache_write_input_tokens": 693
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.770864457999778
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
            "toolUseId": "tooluse_AfMZTJCwb1cVwZqd7hm25s",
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
        "inputTokens": 693,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7914,
    "cacheReadInputTokens": 7914,
    "cacheWriteInputTokenCount": 693,
    "cacheWriteInputTokens": 693,
    "inputTokens": 3,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 8676
  },
  "metrics": {
    "latencyMs": 1172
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
        "text": "سأبدأ بالاطلاع على الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_AfMZTJCwb1cVwZqd7hm25s",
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
          "toolUseId": "tooluse_AfMZTJCwb1cVwZqd7hm25s",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-MOCI-PROCEDURES",
                    "title": "دليل إجراءات وزارة التجارة والصناعة",
                    "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                    "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 56,
                    "page_line_counts": [
                      10,
                      25,
                      8,
                      52,
                      55,
                      35,
                      18,
                      22,
                      35,
                      8,
                      23,
                      21,
                      19,
                      23,
                      23,
                      33,
                      16,
                      23,
                      15,
                      7,
                      25,
                      18,
                      8,
                      25,
                      22,
                      16,
                      29,
                      15,
                      23,
                      31,
                      16,
                      24,
                      13,
                      19,
                      22,
                      20,
                      20,
                      26,
                      24,
                      19,
                      8,
                      25,
                      20,
                      24,
                      19,
                      8,
                      27,
                      13,
                      7,
                      28,
                      21,
                      26,
                      7,
                      19,
                      15,
                      8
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
    "input_tokens": 8999,
    "output_tokens": 80,
    "total_tokens": 9079,
    "provider_total_tokens": 9079,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8607,
    "cache_write_input_tokens": 391
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.433627301999877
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
              "document_id": "QA-MOCI-PROCEDURES",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_Z4xSCW2XEZlqrrkNG8amwO",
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
        "inputTokens": 391,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8607,
    "cacheReadInputTokens": 8607,
    "cacheWriteInputTokenCount": 391,
    "cacheWriteInputTokens": 391,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 9079
  },
  "metrics": {
    "latencyMs": 1048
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
            "document_id": "QA-MOCI-PROCEDURES",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_Z4xSCW2XEZlqrrkNG8amwO",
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
          "toolUseId": "tooluse_Z4xSCW2XEZlqrrkNG8amwO",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 1,
                "total_lines": 10,
                "start_line": 1,
                "end_line": 10,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "1دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 8,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 9,
                    "text": "دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 10,
                    "text": "2023 أبريل"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 9756,
    "output_tokens": 80,
    "total_tokens": 9836,
    "provider_total_tokens": 9836,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8998,
    "cache_write_input_tokens": 757
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.476411300000109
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
              "document_id": "QA-MOCI-PROCEDURES",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_sd0AJ1JuauQJOFtQQhMiJ5",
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
        "inputTokens": 757,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8998,
    "cacheReadInputTokens": 8998,
    "cacheWriteInputTokenCount": 757,
    "cacheWriteInputTokens": 757,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 9836
  },
  "metrics": {
    "latencyMs": 983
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
            "document_id": "QA-MOCI-PROCEDURES",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_sd0AJ1JuauQJOFtQQhMiJ5",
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
          "toolUseId": "tooluse_sd0AJ1JuauQJOFtQQhMiJ5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 2,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "2دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": "إجراءات السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 3,
                    "text": "تعميم تسجيل األسماء التجارية"
                  },
                  {
                    "line": 4,
                    "text": "10"
                  },
                  {
                    "line": 5,
                    "text": "20"
                  },
                  {
                    "line": 6,
                    "text": "23"
                  },
                  {
                    "line": 7,
                    "text": "42"
                  },
                  {
                    "line": 8,
                    "text": "47"
                  },
                  {
                    "line": 9,
                    "text": "49"
                  },
                  {
                    "line": 10,
                    "text": "4"
                  },
                  {
                    "line": 11,
                    "text": "8"
                  },
                  {
                    "line": 12,
                    "text": "الفهرس"
                  },
                  {
                    "line": 13,
                    "text": "رخصة تحت األنشاء"
                  },
                  {
                    "line": 14,
                    "text": "54"
                  },
                  {
                    "line": 15,
                    "text": "55"
                  },
                  {
                    "line": 16,
                    "text": "إصدار السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 17,
                    "text": "إضافة فرع"
                  },
                  {
                    "line": 18,
                    "text": "تعديالت السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 19,
                    "text": "شطب السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 20,
                    "text": "تجديد السجل التجاري والرخصة التجارية"
                  },
                  {
                    "line": 21,
                    "text": "ضوابط تسجيل األسماء التجاري"
                  },
                  {
                    "line": 22,
                    "text": "االسئلة الشائعة"
                  },
                  {
                    "line": 23,
                    "text": "األحكام"
                  },
                  {
                    "line": 24,
                    "text": "إجراءات اصدار رخصة تحت األنشاء"
                  },
                  {
                    "line": 25,
                    "text": "اجراءات المناطق السياحية، الصناعية، اللوجستية"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 10745,
    "output_tokens": 80,
    "total_tokens": 10825,
    "provider_total_tokens": 10825,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9755,
    "cache_write_input_tokens": 989
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3494801580000058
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
              "document_id": "QA-MOCI-PROCEDURES",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_y0EiS2XDbSMUaiU1I6JDxu",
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
        "inputTokens": 989,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9755,
    "cacheReadInputTokens": 9755,
    "cacheWriteInputTokenCount": 989,
    "cacheWriteInputTokens": 989,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 10825
  },
  "metrics": {
    "latencyMs": 1017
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
            "document_id": "QA-MOCI-PROCEDURES",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_y0EiS2XDbSMUaiU1I6JDxu",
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
          "toolUseId": "tooluse_y0EiS2XDbSMUaiU1I6JDxu",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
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
                    "text": "3دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "ضوابـط تسجيـل"
                  },
                  {
                    "line": 8,
                    "text": "األسماء التجارية"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 11463,
    "output_tokens": 99,
    "total_tokens": 11562,
    "provider_total_tokens": 11562,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10744,
    "cache_write_input_tokens": 718
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5340945329999158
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
              "document_id": "QA-MOCI-PROCEDURES",
              "page": 4,
              "max_lines": 52
            },
            "name": "read_document",
            "toolUseId": "tooluse_hqot42hq6n7iOw2INMhS8w",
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
        "inputTokens": 718,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10744,
    "cacheReadInputTokens": 10744,
    "cacheWriteInputTokenCount": 718,
    "cacheWriteInputTokens": 718,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 11562
  },
  "metrics": {
    "latencyMs": 1185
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
            "document_id": "QA-MOCI-PROCEDURES",
            "page": 4,
            "max_lines": 52
          },
          "name": "read_document",
          "toolUseId": "tooluse_hqot42hq6n7iOw2INMhS8w",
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
          "toolUseId": "tooluse_hqot42hq6n7iOw2INMhS8w",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 4,
                "total_lines": 52,
                "start_line": 1,
                "end_line": 52,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "4دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": "البند"
                  },
                  {
                    "line": 3,
                    "text": "مثال"
                  },
                  {
                    "line": 4,
                    "text": "يجـب أال يكـون االسـم التجـاري مسـجالً لنفـس النشـاط أو نشـاط"
                  },
                  {
                    "line": 5,
                    "text": "مشــابه يحمــل نفــس الغــرض( النشــاط التــي تمارســه الشــركة)"
                  },
                  {
                    "line": 6,
                    "text": "فـي السـجل."
                  },
                  {
                    "line": 7,
                    "text": "البـــرج للمقاوالت: يعتبــــــر نفـــــس النشاط مع"
                  },
                  {
                    "line": 8,
                    "text": "(البـــرج لإلنشـاءات) ال يجوز."
                  },
                  {
                    "line": 9,
                    "text": "البرج للتجارة و البـــرج تريدنغ ، البـــرج للتوريـد، البرج لإلستيـراد ،"
                  },
                  {
                    "line": 10,
                    "text": "البرج للبيــــع: يعتبــــر نفـــس النشــاط ال يجوز."
                  },
                  {
                    "line": 11,
                    "text": "يجــب أال يكــون االســم التجــاري مخالفــاً للنظــام العــام أو اآلداب"
                  },
                  {
                    "line": 12,
                    "text": "العامــة أو الشــريعة اإلســ اامية أو اســم خــادش للحيــاء.----"
                  },
                  {
                    "line": 13,
                    "text": ".يجب أن يقتـــرن االسـم التجاري بغرض الشركة"
                  },
                  {
                    "line": 14,
                    "text": "الدوحـــــة للتجـــارة أو الدوحة للمواد الغذائيــة"
                  },
                  {
                    "line": 15,
                    "text": "أو الدوحة للخدمات."
                  },
                  {
                    "line": 16,
                    "text": "يجـب أال يتضمـن االسـم اسـماً مـن أسـماء هللا الحسـنى أو األسـماء"
                  },
                  {
                    "line": 17,
                    "text": "المذهبيـة أو الطائفيـة أو أسـماء وشـعارات الهيئـات والمؤسسـات"
                  },
                  {
                    "line": 18,
                    "text": "والمنظمـات المحليـة والعربيـة والدوليـة وأسـماء الـدول."
                  },
                  {
                    "line": 19,
                    "text": "ال يجـوز: (الهنـــد للتجــــارة أو مطعــــم كوريـــا)."
                  },
                  {
                    "line": 20,
                    "text": "يجـوز فـي األشـكال التاليـة: (مطعـم البـرج لـأكالت الهنديـة أو"
                  },
                  {
                    "line": 21,
                    "text": "المدرسـة الحديثـة الهنديـة أو الهنديـة للنقـل أو الكوريـة للنقـل.)"
                  },
                  {
                    "line": 22,
                    "text": "يجـب أال يكـون االسـم مطابقـاً أو مشـابهاً لعالمـة تجاريـة محليـة"
                  },
                  {
                    "line": 23,
                    "text": "أو عالميـة مسـجلة لـدى وزارة التجـارة والصناعـة، أو ماركـة عالميـة"
                  },
                  {
                    "line": 24,
                    "text": "معروفـة حتـى ولـو لـم تكـن مسـجلة لـدى الـوزارة، مـا لـم يكـن"
                  },
                  {
                    "line": 25,
                    "text": "لـدى ذوي الشـأن عقـد وكالـة حصريـة بإسـتخدامه كإسـم تجـاري"
                  },
                  {
                    "line": 26,
                    "text": "شـريطة تسـجيلها لـدى إدارة الملكيـة الفكريـة."
                  },
                  {
                    "line": 27,
                    "text": "وال يسـمح بإسـتخدام ماركـة عالميـة معروفـة فـي االسـم التجـاري"
                  },
                  {
                    "line": 28,
                    "text": "حتـى ولـو كان غـرض الشـركة مختلـف عـن فئـة العالمـة التجاريـة."
                  },
                  {
                    "line": 29,
                    "text": "ال يجــوز: ( فراري للحلويات) و ( بيبسي للمالبـس)."
                  },
                  {
                    "line": 30,
                    "text": "ال يجــوز أخــذ اســم تجــاري فيــه تضليــل للجمهــور فيمــا يتعلــق"
                  },
                  {
                    "line": 31,
                    "text": "بغــرض الشــركة."
                  },
                  {
                    "line": 32,
                    "text": "(عيادة الدوحة) والنشاط الممارس هو التجارة في الزهور."
                  },
                  {
                    "line": 33,
                    "text": "فــي حــال كان االســم التجــاري مقيــد فــي الســجل وقــام نفــس"
                  },
                  {
                    "line": 34,
                    "text": "المالـك بإنشـاء سـجل جديـد بنفـس االسـم أو مشـابه لـه يجـب"
                  },
                  {
                    "line": 35,
                    "text": "عليــه أن يضيــف إلــى االســم اســماً يميــزه عــن االســم الســابق."
                  },
                  {
                    "line": 36,
                    "text": "البــرج العالــي للمقــاوالت: االســم مقيــد فــي الســجل للمالــك"
                  },
                  {
                    "line": 37,
                    "text": "أحمـد ويـرد مالـك السـجل تسـجيل اسـم لشـركة جديـدة بإسـم"
                  },
                  {
                    "line": 38,
                    "text": "( البـرج العالـي لإلنشـاءات) ال يجـوز"
                  },
                  {
                    "line": 39,
                    "text": "البـرج األخضـر لإلنشـاءات: يجـوز ألنـه أضـاف كلمـة تميـزه عـن"
                  },
                  {
                    "line": 40,
                    "text": "االسـم السـابق."
                  },
                  {
                    "line": 41,
                    "text": "يجـوز أن يتضمـن االسـم التجـاري أحـرف عربيـة و/أو اجنبيـة، علـى"
                  },
                  {
                    "line": 42,
                    "text": "أن يكتـب االسـم أو الحـرف األجنبـي باللغـة العربيـة."
                  },
                  {
                    "line": 43,
                    "text": "وال يجوز استخدام الرموز في االسم التجاري."
                  },
                  {
                    "line": 44,
                    "text": "يجوز: اكس واي زد تريدنغ."
                  },
                  {
                    "line": 45,
                    "text": "ال يجوز: ن و ي للتجارة."
                  },
                  {
                    "line": 46,
                    "text": "يجوز: نون واو ياء للتجارة."
                  },
                  {
                    "line": 47,
                    "text": "@ & )# / _ - % . ، (  :ال يجوز استخدام"
                  },
                  {
                    "line": 48,
                    "text": "للمقاوالت).-( البرج"
                  },
                  {
                    "line": 49,
                    "text": "يجوز تكرار تسجيل االسم التجاري باختالف األنشطة التجارية."
                  },
                  {
                    "line": 50,
                    "text": "يجوز: (البــرج للتجارة ، البــرج للمقاوالت)."
                  },
                  {
                    "line": 51,
                    "text": "ضوابط تسجيل األسماء التجارية:"
                  },
                  {
                    "line": 52,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 14075,
    "output_tokens": 99,
    "total_tokens": 14174,
    "provider_total_tokens": 14174,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11462,
    "cache_write_input_tokens": 2612
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0674707209996086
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 55,
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_2XeGKaSKBbWpLGUrkcogmH",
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
        "inputTokens": 2612,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11462,
    "cacheReadInputTokens": 11462,
    "cacheWriteInputTokenCount": 2612,
    "cacheWriteInputTokens": 2612,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 14174
  },
  "metrics": {
    "latencyMs": 1577
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 55,
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_2XeGKaSKBbWpLGUrkcogmH",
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
          "toolUseId": "tooluse_2XeGKaSKBbWpLGUrkcogmH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 5,
                "total_lines": 55,
                "start_line": 1,
                "end_line": 55,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": "البند"
                  },
                  {
                    "line": 3,
                    "text": "مثال"
                  },
                  {
                    "line": 4,
                    "text": "يجوز استخدام أسماء المدن واألنهار واألماكن المشهورة."
                  },
                  {
                    "line": 5,
                    "text": "لندن للمقاوالت"
                  },
                  {
                    "line": 6,
                    "text": "نهر دجله للمقاوالت"
                  },
                  {
                    "line": 7,
                    "text": "يجـوز أن يتكـون االسـم التجـاري مـن (أبـو فـ اان) أو (ابـن فـ اان)"
                  },
                  {
                    "line": 8,
                    "text": "علـى أن يكـون مقتـرن بأحـد أغـراض الشـركة، ويعـد ابـن فـ اان أو"
                  },
                  {
                    "line": 9,
                    "text": "بـن فـ اان اسـماً متشـابهاً."
                  },
                  {
                    "line": 10,
                    "text": "يجوز (أبو حمد للتجارة)"
                  },
                  {
                    "line": 11,
                    "text": "يجوز (ابن حمد للتجارة) أو (بن حمد للتجارة)"
                  },
                  {
                    "line": 12,
                    "text": "ال يجـوز اسـتخدام أسـماء القبائـل والعوائـل فـي االسـم التجـاري و"
                  },
                  {
                    "line": 13,
                    "text": "يجـوز اسـتخدام اسـم العائلـة مـع االسـم األول واسـم األب"
                  },
                  {
                    "line": 14,
                    "text": "( يكون ثالثي )،"
                  },
                  {
                    "line": 15,
                    "text": "ويجـوز اسـتخدام اسـم شـخص فـردي أو ثنائـي فـي االسـم التجاري"
                  },
                  {
                    "line": 16,
                    "text": "حتـى لـو لـم يكـن اسـم حمـد أحـد الشـركاء أو المالك."
                  },
                  {
                    "line": 17,
                    "text": "ال يجوز ( النايف للتجارة )"
                  },
                  {
                    "line": 18,
                    "text": "يجوز ( حمد أحمد النايف للتجارة)"
                  },
                  {
                    "line": 19,
                    "text": "يجوز ( حمد للتجارة) و ( حمد أحمد للتجارة)"
                  },
                  {
                    "line": 20,
                    "text": "يجــوز تســجيل األرقــام ضمــن االســم التجــاري علــى أن تكــون"
                  },
                  {
                    "line": 21,
                    "text": "مكتوبــة باألحــرف، وبشــرط أن تكــون مقترنــة بغــرض الشــركة"
                  },
                  {
                    "line": 22,
                    "text": "ون ثري تريدنغ"
                  },
                  {
                    "line": 23,
                    "text": "واحد وتسعون للتجارة"
                  },
                  {
                    "line": 24,
                    "text": "ال يجـوز ترجمـة االسـم التجـاري وإنمـا فقـط غـرض الشـركة الـذي"
                  },
                  {
                    "line": 25,
                    "text": "يترجـم."
                  },
                  {
                    "line": 26,
                    "text": "-:الواحة للسفر( يكتب باللغة اإلنجليزية"
                  },
                  {
                    "line": 27,
                    "text": ") AL Wahaa for Travel( يجوز"
                  },
                  {
                    "line": 28,
                    "text": ") Oasis for Travel ( ال يجوز"
                  },
                  {
                    "line": 29,
                    "text": "ويجـوز ترجمـة : شـركة خالـد محمـد وشـركائه للتجـارة ،يكتـب"
                  },
                  {
                    "line": 30,
                    "text": ")Khaled Mohmmed and Partners for Trading( باللغـة اإلنجليزية"
                  },
                  {
                    "line": 31,
                    "text": "مثــال آخــر : خالــد محمــد و أبنائــه للتجــارة ، يكتــب باللغــة"
                  },
                  {
                    "line": 32,
                    "text": ").Khaled Mohmmed and Sons for Trading  (  اإلنجليزيــة"
                  },
                  {
                    "line": 33,
                    "text": "مثـال : مجموعـة البـرج للمقـاوالت ، يكتـب باللغـة اإلنجليزيـة ("
                  },
                  {
                    "line": 34,
                    "text": ")Al Borj Contracting Group"
                  },
                  {
                    "line": 35,
                    "text": "يجـوز لمـن تنتقـل إليـه ملكيـة السـجل التجـاري باإلحتفـاظ باالسـم"
                  },
                  {
                    "line": 36,
                    "text": "التجـاري إذا أذن لـه المالـك السـابق."
                  },
                  {
                    "line": 37,
                    "text": "اســم الشــركة (حمــد أحمــد النايــف للتجــارة) المالــك الجديــد"
                  },
                  {
                    "line": 38,
                    "text": "خالــد علــي  المصعــب."
                  },
                  {
                    "line": 39,
                    "text": "ال يجـوز تسـجيل أي اسـم تجـاري يتضمـن اسـم دولــــــة (قطـر) أو"
                  },
                  {
                    "line": 40,
                    "text": "(القطريـــة) أو (الوطنية) أو"
                  },
                  {
                    "line": 41,
                    "text": "( الوطنــي) أو (العامــة) أو (العــام) إال فــي شــركات تؤسســها أو"
                  },
                  {
                    "line": 42,
                    "text": "تشــارك فيهــا حكومــة دولــة قطــر."
                  },
                  {
                    "line": 43,
                    "text": "ال يجوز (العامة للمقاوالت) أو ( العامة للتجارة)"
                  },
                  {
                    "line": 44,
                    "text": "يجوز (البرج للمقاوالت العامة) أو (البرج للتجارة العامة)."
                  },
                  {
                    "line": 45,
                    "text": "ال يجـوز تسـجيل الشـعارات العامـة أو االعـ اام وغيرهـا مـن الرمـوز"
                  },
                  {
                    "line": 46,
                    "text": "واألســماء أو التســميات الخاصــة بــأي دول أو أي منظمــة دوليــة"
                  },
                  {
                    "line": 47,
                    "text": "مالـم يكـن لـه حـق انتفـاع باالسـم التجـاري."
                  },
                  {
                    "line": 48,
                    "text": "ال يجــوز ( مطوعيــن الصعايــب) ( تميــم المجــد ) ( األدعــم ) ("
                  },
                  {
                    "line": 49,
                    "text": "كتـارا ) ( فزعـة ) ( لخويـا ) ( وزارة ) ( هيئـة ) ( سـفارة ) ( منظمـة"
                  },
                  {
                    "line": 50,
                    "text": ") ( سـوق واقـف )."
                  },
                  {
                    "line": 51,
                    "text": "ال يجـوز تسـجيل االسـم إذا كان مسـجال بصـورة الجمـع أو المفـرد،"
                  },
                  {
                    "line": 52,
                    "text": "مـا لـم يكـن النشـاط مختلفـاً وأن يكـون االسـم مقرونـاً بالنشـاط."
                  },
                  {
                    "line": 53,
                    "text": "(زهـرة المسـتقبل للتجـارة) و (زهـور المسـتقبل للتجـارة) يعتبـر"
                  },
                  {
                    "line": 54,
                    "text": "نفـس االسـم."
                  },
                  {
                    "line": 55,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 16638,
    "output_tokens": 99,
    "total_tokens": 16737,
    "provider_total_tokens": 16737,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14074,
    "cache_write_input_tokens": 2563
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.683993940000164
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 35,
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_qAt2gYn31hRPPp1oQlhCMX",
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
        "inputTokens": 2563,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14074,
    "cacheReadInputTokens": 14074,
    "cacheWriteInputTokenCount": 2563,
    "cacheWriteInputTokens": 2563,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 16737
  },
  "metrics": {
    "latencyMs": 1381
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 35,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_qAt2gYn31hRPPp1oQlhCMX",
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
          "toolUseId": "tooluse_qAt2gYn31hRPPp1oQlhCMX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 6,
                "total_lines": 35,
                "start_line": 1,
                "end_line": 35,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "6دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": "البند"
                  },
                  {
                    "line": 3,
                    "text": "مثال"
                  },
                  {
                    "line": 4,
                    "text": "فـي حـال إضافـة السـمة التجاريـة يجـب أن تكـون السـمة عالمـة"
                  },
                  {
                    "line": 5,
                    "text": "تجاريـة مسـجلة أو يوجـد حـق انتفـاع بالعالمـة مـن إدارة الملكيـة"
                  },
                  {
                    "line": 6,
                    "text": "الفكريـة."
                  },
                  {
                    "line": 7,
                    "text": "----"
                  },
                  {
                    "line": 8,
                    "text": "يجــب أن يكــون االســم متوافقــاً مــع النشــاط والشــكل القانونــي"
                  },
                  {
                    "line": 9,
                    "text": "المطلــوب وذلــك وفقــاً لنــوع الشــركة التجاريــة."
                  },
                  {
                    "line": 10,
                    "text": "شركات التضامن:-1"
                  },
                  {
                    "line": 11,
                    "text": "يتكـون اسـم شـركة التضامـن مـن أسـماء جميـع الشـركاء، ويجـوز-"
                  },
                  {
                    "line": 12,
                    "text": "أن يقتصــر اســمها علــى اســم شــريك أو أكثــر مــع إضافــة كلمــة"
                  },
                  {
                    "line": 13,
                    "text": "«وشـركاه»."
                  },
                  {
                    "line": 14,
                    "text": "ويجـوز للشـركة أن تبقـى فـي اسـمها اسـم شـريك انسـحب منهـا -"
                  },
                  {
                    "line": 15,
                    "text": "أو توفـي، إذا قبـل ذلـك الشـريك الـذي انسـحب أو ورثـة الشـريك"
                  },
                  {
                    "line": 16,
                    "text": "الـذي توفـي."
                  },
                  {
                    "line": 17,
                    "text": "يجــوز أن يكــون للشــركة اســم تجــاري خــاص بشــرط أن يقتــرن -"
                  },
                  {
                    "line": 18,
                    "text": "بمــا يــدل علــى أنهــا شــركة تضامــن، مثــال ذلــك اســم الحلــول"
                  },
                  {
                    "line": 19,
                    "text": "المتكاملــة لالستشــارات «شــركة تضامــن»."
                  },
                  {
                    "line": 20,
                    "text": "شركات التوصية البسيطة:-2"
                  },
                  {
                    "line": 21,
                    "text": "ال يجـوز أن يتكـون اسـم شـركة التوصيـة البسـيطة إال مـن أسـماء-"
                  },
                  {
                    "line": 22,
                    "text": ".الشـركاء المتضامنيـن، مـع إضافـة مـا يـدل علـى وجـود شـركاء"
                  },
                  {
                    "line": 23,
                    "text": "يجــوز أن يكــون لهــا اســم تجــاري خــاص بشــرط أن يقتــرن بمــا -"
                  },
                  {
                    "line": 24,
                    "text": "يــدل علــى أنهــا شــركة توصيــة بســيطة، مثــال ذلــك اســم ابتــكار"
                  },
                  {
                    "line": 25,
                    "text": "للخدمــات «شــركة توصيــة بســيطة»"
                  },
                  {
                    "line": 26,
                    "text": "ال يجوز أن يذكر اسم الشريك الموصي في اسم الشركة.-"
                  },
                  {
                    "line": 27,
                    "text": ": شركات ذات المسؤولية المحدودة-3"
                  },
                  {
                    "line": 28,
                    "text": "يتكـون اسـمها التجـاري مـن غرضهـا أو مـن اسـم واحـد أو أكثـر-"
                  },
                  {
                    "line": 29,
                    "text": "،مـن الشـركاء"
                  },
                  {
                    "line": 30,
                    "text": "ويجـوز أن يشـتمل علـى تسـمية مبتكـرة بشـرط أال يكـون مضلـ ااً -"
                  },
                  {
                    "line": 31,
                    "text": ".لغايتهـا أو هويتهـا"
                  },
                  {
                    "line": 32,
                    "text": "ويجــب أن يضــاف إلــى اســم الشــركة عبــارة «ذات مســؤولية -"
                  },
                  {
                    "line": 33,
                    "text": ".»محــدودة"
                  },
                  {
                    "line": 34,
                    "text": "----"
                  },
                  {
                    "line": 35,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 18421,
    "output_tokens": 99,
    "total_tokens": 18520,
    "provider_total_tokens": 18520,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16637,
    "cache_write_input_tokens": 1783
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7338601440001185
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 35,
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_aRTACFRr0VBcdlN1YO3HCj",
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
        "inputTokens": 1783,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16637,
    "cacheReadInputTokens": 16637,
    "cacheWriteInputTokenCount": 1783,
    "cacheWriteInputTokens": 1783,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 18520
  },
  "metrics": {
    "latencyMs": 1130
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 35,
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_aRTACFRr0VBcdlN1YO3HCj",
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
          "toolUseId": "tooluse_aRTACFRr0VBcdlN1YO3HCj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 7,
                "total_lines": 18,
                "start_line": 1,
                "end_line": 18,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "7دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": ":  شركات المساهمة، بنوعيها-4"
                  },
                  {
                    "line": 3,
                    "text": ". يجوز أن يكون للشركة اسم تجاري خاص-"
                  },
                  {
                    "line": 4,
                    "text": "، يجوز أن يؤخذ اسمها التجاري من أحد أغراضها-"
                  },
                  {
                    "line": 5,
                    "text": "ال يجـوز أن يكـون اسـماً لشـخص طبيعي، إال إذا كان غرض الشـركة-"
                  },
                  {
                    "line": 6,
                    "text": "اسـتثمار بـراءة اختـراع مسـجلة باسـم هـذا الشـخص، أو إذا تملكت"
                  },
                  {
                    "line": 7,
                    "text": "الشـركة منشـأة تجاريـة واتخـذت اسـمها لها."
                  },
                  {
                    "line": 8,
                    "text": "ويجــب أن يضــاف إلــى اســم الشــركة عبــارة «شــركة مســاهمة -"
                  },
                  {
                    "line": 9,
                    "text": ".عامــة» أو عبــارة «شــركة مســاهمة خاصــة» بحســب األحــوال"
                  },
                  {
                    "line": 10,
                    "text": "شركات التوصية باألسهم :-5"
                  },
                  {
                    "line": 11,
                    "text": "يتكــون اســم الشــركة مــن اســم واحــد أو أكثــر مــن الشــركاء-"
                  },
                  {
                    "line": 12,
                    "text": ".المتضامنيــن"
                  },
                  {
                    "line": 13,
                    "text": "يجــوز أن يضــاف إلــى اســمها تســمية مبتكــرة أو مشــتقة مــن -"
                  },
                  {
                    "line": 14,
                    "text": ".غرضهــا"
                  },
                  {
                    "line": 15,
                    "text": "ويجـب فـي جميـع األحـوال أن يضـاف إلـى اسـم الشـركة عبـارة -"
                  },
                  {
                    "line": 16,
                    "text": "»«شـركة توصيـة باألسـهم"
                  },
                  {
                    "line": 17,
                    "text": "----"
                  },
                  {
                    "line": 18,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 19601,
    "output_tokens": 99,
    "total_tokens": 19700,
    "provider_total_tokens": 19700,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18420,
    "cache_write_input_tokens": 1180
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5453521209997234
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 22,
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_COuRhr9Yj28YxlRTmuI13C",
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
        "inputTokens": 1180,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18420,
    "cacheReadInputTokens": 18420,
    "cacheWriteInputTokenCount": 1180,
    "cacheWriteInputTokens": 1180,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 19700
  },
  "metrics": {
    "latencyMs": 1027
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 22,
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_COuRhr9Yj28YxlRTmuI13C",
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
          "toolUseId": "tooluse_COuRhr9Yj28YxlRTmuI13C",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 8,
                "total_lines": 22,
                "start_line": 1,
                "end_line": 22,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "8دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": "األسئلـة الشائعـة"
                  },
                  {
                    "line": 3,
                    "text": "هل يجوز استخدام كلمة ( تاكسي ) في اإلسم التجاري لشركات النقل والليموزين ؟"
                  },
                  {
                    "line": 4,
                    "text": "ال يجوز استخدام كلمة (تاكسي) في شركات النقل والليموزين و يسمح بإستخدام الكلمة في االسم التجاري لأألنشطة االخرى."
                  },
                  {
                    "line": 5,
                    "text": "هل يجوز استخدام كلمة ( الهندسة ) كنشاط في اإلسم التجاري ؟"
                  },
                  {
                    "line": 6,
                    "text": "ال يجوز استخدام الكلمة إال في الشركات التي فيها أنشطة منظمة من قبل لجنة قبول المهندسين"
                  },
                  {
                    "line": 7,
                    "text": "مثال : البرج للهندسة أو هندسة البرج ."
                  },
                  {
                    "line": 8,
                    "text": "هل يجوز استخدام كلمة ( اإلستثمار ) كنشاط في االسم التجاري ؟"
                  },
                  {
                    "line": 9,
                    "text": "ال يجوز استخدام الكلمة إال في األنشطة التي تخص مصرف قطر المركزي أو في حال كان النشاط مذكور فيه كلمة اإلستثمار ."
                  },
                  {
                    "line": 10,
                    "text": "مثال : البرج لإلستثمار."
                  },
                  {
                    "line": 11,
                    "text": "هل يجوز أخذ اسم تجاري يحمل معنيين كإسم ونشاط ؟"
                  },
                  {
                    "line": 12,
                    "text": "نعم يجوز مثال: ( مطعم السمبوسة ) و يجوز أخذ ( السرعة للسمبوسة )."
                  },
                  {
                    "line": 13,
                    "text": "هل يجوز استخدام ألقاب المهن في االسم التجاري مثل دكتور ؟"
                  },
                  {
                    "line": 14,
                    "text": "ال يجوز مثال ذلك : شركة (المهندس محمد) يكون غرض الشركة ( التجارة في المواد الغذائية)"
                  },
                  {
                    "line": 15,
                    "text": "ويجوز في حال كان غرض الشركة ( االستشارات الهندسية ) ."
                  },
                  {
                    "line": 16,
                    "text": "هل يجوز استخدام كلمة (كرك) في االسم التجاري سواء كان كنشاط أو اسم تجاري؟"
                  },
                  {
                    "line": 17,
                    "text": "نعم يجوز استخدام كلمة (كرك)."
                  },
                  {
                    "line": 18,
                    "text": "هل يجوز استخدام ( بسم هللا ) في االسم التجاري؟"
                  },
                  {
                    "line": 19,
                    "text": "ال يجوز استخدام اسم من أسماء هللا الحسنى في االسم التجاري."
                  },
                  {
                    "line": 20,
                    "text": "هل يجوز استخدام اسم ( بنتلي ) في االسم التجاري بنشاط مختلف عن نشاط العالمة؟"
                  },
                  {
                    "line": 21,
                    "text": "ال يجوز استخدام اسم ماركة عالمية معروفة حتى لو كان الغرض مختلف وحتى لو لم تكن مسجلة لدى وزارة التجارة والصناعة."
                  },
                  {
                    "line": 22,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 21177,
    "output_tokens": 99,
    "total_tokens": 21276,
    "provider_total_tokens": 21276,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19600,
    "cache_write_input_tokens": 1576
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4854434740000215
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 35,
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_t1eyf9h31JusSV6m7vpKyl",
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
        "inputTokens": 1576,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19600,
    "cacheReadInputTokens": 19600,
    "cacheWriteInputTokenCount": 1576,
    "cacheWriteInputTokens": 1576,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 21276
  },
  "metrics": {
    "latencyMs": 1100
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 35,
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_t1eyf9h31JusSV6m7vpKyl",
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
          "toolUseId": "tooluse_t1eyf9h31JusSV6m7vpKyl",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 9,
                "total_lines": 35,
                "start_line": 1,
                "end_line": 35,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "9دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": "هل يسمح بإستخدام أسماء تجارية بدون أن يكون له معنى؟"
                  },
                  {
                    "line": 3,
                    "text": "نعم يسمح بذلك ."
                  },
                  {
                    "line": 4,
                    "text": "هل يسمح بإستخدام االسم التجاري ( البرج للمقاوالت ) في حال وجود اسم مسجل ( البرج للتجارة والمقاوالت )؟"
                  },
                  {
                    "line": 5,
                    "text": "ال يسمح بذلك بسبب أن الشركتين لديها نفس الغرض."
                  },
                  {
                    "line": 6,
                    "text": "هل يجوز استخدام اسم (السعودية) أو (أمريكا) أو (إنجلترا) أو (بريطانيا) أو ( فرانس) أو ( جيرمني) في االسم التجاري؟"
                  },
                  {
                    "line": 7,
                    "text": "ال يجوز استخدامهم في االسم التجاري ألنها تعتبر من أسماء الدول."
                  },
                  {
                    "line": 8,
                    "text": "هل يجوز استخدام كلمة (إنترناشيونال) أو (العالمية) في االسم التجاري؟"
                  },
                  {
                    "line": 9,
                    "text": "نعم يجوز."
                  },
                  {
                    "line": 10,
                    "text": "عند وجود اسم تجاري مقيد في السجل هل يجوز أخذ نفس االسم التجاري بعد إضافة اسم منطقة؟"
                  },
                  {
                    "line": 11,
                    "text": "ال يجوز، مثل (مطعم البرج) يعتبر االسم التجاري مشابهاً لـ (مطعم البرج الريان)."
                  },
                  {
                    "line": 12,
                    "text": "هل يجوز إضافة غرض جديد للشركة القائمة دون توضيح الغرض في االسم التجاري؟"
                  },
                  {
                    "line": 13,
                    "text": "ال يجوز ذلك، يجب تعديل االسم التجاري عند إضافة غرض (نشاط) جديد في السجل التجاري."
                  },
                  {
                    "line": 14,
                    "text": "هل يجوز استخدام كلمة ( مجموعة) أو ( جروب)  في االسم التجاري؟"
                  },
                  {
                    "line": 15,
                    "text": "نعم يجوز ، ويعتبر ( مجموعة البرج للمقاوالت ) مشابهاً لـ ( البرج للمقاوالت )."
                  },
                  {
                    "line": 16,
                    "text": "هل يجوز استخدام كلمة ( القابضة) أو ( هولدينغ) في االسم التجاري؟"
                  },
                  {
                    "line": 17,
                    "text": "-: نعم يجوز إذا كان رأس مال الشركة عشرة مليون وما فوق وتكون األنشطة كاالتي"
                  },
                  {
                    "line": 18,
                    "text": "1"
                  },
                  {
                    "line": 19,
                    "text": "."
                  },
                  {
                    "line": 20,
                    "text": ".المشاركة في إدارة الشركات التابعة لها أو التي تساهم فيها"
                  },
                  {
                    "line": 21,
                    "text": "2"
                  },
                  {
                    "line": 22,
                    "text": "."
                  },
                  {
                    "line": 23,
                    "text": ".استثمار أموالها في األسهم والسندات واألوراق المالية"
                  },
                  {
                    "line": 24,
                    "text": "3"
                  },
                  {
                    "line": 25,
                    "text": "."
                  },
                  {
                    "line": 26,
                    "text": ".توفير الدعم الالزم للشركات التابعة لها"
                  },
                  {
                    "line": 27,
                    "text": "4"
                  },
                  {
                    "line": 28,
                    "text": "."
                  },
                  {
                    "line": 29,
                    "text": "تملك حقوق الملكية الفكرية من براءات االختراع والعالمات التجارية والنماذج الصناعية وحقوق االمتياز وغيرها من"
                  },
                  {
                    "line": 30,
                    "text": "الحقوق المعنوية، واستغاللها وتأجيرها للشركات التابعة لها أو لغيرها، سواء داخل الدولة أو خارجها."
                  },
                  {
                    "line": 31,
                    "text": "5"
                  },
                  {
                    "line": 32,
                    "text": "."
                  },
                  {
                    "line": 33,
                    "text": ".تملك المنقوالت والعقارات الالزمة لمباشرة نشاطها في الحدود المسموح بها وفقاً للقانون"
                  },
                  {
                    "line": 34,
                    "text": "و تعتبر الشركة القابضة شركة مساهمة أو ذات مسؤولية محدودة وليس شكل قانوني منفصل."
                  },
                  {
                    "line": 35,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 23042,
    "output_tokens": 182,
    "total_tokens": 23224,
    "provider_total_tokens": 23224,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21176,
    "cache_write_input_tokens": 1865
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7916271549997873
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأقرأ الصفحات التي تتعلق مباشرةً بإصدار السجل التجاري والرخصة التجارية (ص 10-16)، وبرخصة «تحت الإنشاء» (ص 54-55)."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 8,
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_4v7gA7DxTYBYkjnqkIHm6y",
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
    "cacheReadInputTokenCount": 21176,
    "cacheReadInputTokens": 21176,
    "cacheWriteInputTokenCount": 1865,
    "cacheWriteInputTokens": 1865,
    "inputTokens": 1,
    "outputTokens": 182,
    "serverToolUsage": {},
    "totalTokens": 23224
  },
  "metrics": {
    "latencyMs": 2375
  }
}
```

### Model text, verbatim

الآن سأقرأ الصفحات التي تتعلق مباشرةً بإصدار السجل التجاري والرخصة التجارية (ص 10-16)، وبرخصة «تحت الإنشاء» (ص 54-55).
## API call 12

[Full submitted request](api_calls/012.request.json) · [Native provider response](api_calls/012.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن سأقرأ الصفحات التي تتعلق مباشرةً بإصدار السجل التجاري والرخصة التجارية (ص 10-16)، وبرخصة «تحت الإنشاء» (ص 54-55)."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 8,
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_4v7gA7DxTYBYkjnqkIHm6y",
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
          "toolUseId": "tooluse_4v7gA7DxTYBYkjnqkIHm6y",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 10,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "10دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "إصدار السجل التجاري"
                  },
                  {
                    "line": 8,
                    "text": "والرخصة التجارية"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 23862,
    "output_tokens": 99,
    "total_tokens": 23961,
    "provider_total_tokens": 23961,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23041,
    "cache_write_input_tokens": 820
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3936533200003396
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 23,
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_JflU8ejo9coJLw6kKc69Og",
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
        "inputTokens": 820,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23041,
    "cacheReadInputTokens": 23041,
    "cacheWriteInputTokenCount": 820,
    "cacheWriteInputTokens": 820,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 23961
  },
  "metrics": {
    "latencyMs": 1191
  }
}
```

## API call 13

[Full submitted request](api_calls/013.request.json) · [Native provider response](api_calls/013.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 23,
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_JflU8ejo9coJLw6kKc69Og",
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
          "toolUseId": "tooluse_JflU8ejo9coJLw6kKc69Og",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 11,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "11دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ":شروط تأسيس المؤسسة الفردية"
                  },
                  {
                    "line": 8,
                    "text": "تأسيس مؤسسة فردية"
                  },
                  {
                    "line": 9,
                    "text": "أن تكون للقطريين والخليجين فقط، وال يسمح بتأسيس أكثر من مؤسسة فردية واحدة للشخص مع السماح لهم"
                  },
                  {
                    "line": 10,
                    "text": "بإضافة أفرع مختلفة عن الرئيسي في االسم التجاري وغرض المؤسسة."
                  },
                  {
                    "line": 11,
                    "text": "سنة أو أكثر.18 أن يكون عمر مالك المؤسسة"
                  },
                  {
                    "line": 12,
                    "text": "ال تحتوي على راس مال وال تحتوي على وثيقة تأسيس."
                  },
                  {
                    "line": 13,
                    "text": "عند دخول المخول بالتوقيع بالمؤسسة الفردية غير المالك يجب ارفاق توكيل من المالك للمخول بالتوقيع."
                  },
                  {
                    "line": 14,
                    "text": "موافقة المخول بالتوقيع اذا كان غير المالك."
                  },
                  {
                    "line": 15,
                    "text": "يتم تأسيس المؤسسة الفردية بالبطاقة الشخصية القطرية فقط أو ببطاقة المقيم للخليجي."
                  },
                  {
                    "line": 16,
                    "text": ":إجراءات تأسيس المؤسسة الفردية"
                  },
                  {
                    "line": 17,
                    "text": ".اختيار اسم تجاري مع اإللتزام بتطبيق تعميم األسماء التجارية، كما يجب ذكر غرض المؤسسة في االسم التجاري"
                  },
                  {
                    "line": 18,
                    "text": "في حال النشاط التجاري يتطلب موافقة يجب ارفاق الموافقة قبل التأسيس أو تحويلها للجهة المختصة عن"
                  },
                  {
                    "line": 19,
                    "text": "طريق النظام."
                  },
                  {
                    "line": 20,
                    "text": "إرفاق صورة من البطاقة الشخصية سارية المفعول أو صورة من جواز السفر ساري المفعول في حال إضافة"
                  },
                  {
                    "line": 21,
                    "text": "موافقة المخول بالتوقيع.+ التوكيل من مالك المؤسسة للمخول بالتوقيع+ مخول بالتوقيع"
                  },
                  {
                    "line": 22,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 23,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 25305,
    "output_tokens": 99,
    "total_tokens": 25404,
    "provider_total_tokens": 25404,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23861,
    "cache_write_input_tokens": 1443
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6236343969999325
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 21,
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_SVIITiUOjskihgptZMpVJy",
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
        "inputTokens": 1443,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23861,
    "cacheReadInputTokens": 23861,
    "cacheWriteInputTokenCount": 1443,
    "cacheWriteInputTokens": 1443,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 25404
  },
  "metrics": {
    "latencyMs": 1053
  }
}
```

## API call 14

[Full submitted request](api_calls/014.request.json) · [Native provider response](api_calls/014.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 21,
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_SVIITiUOjskihgptZMpVJy",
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
          "toolUseId": "tooluse_SVIITiUOjskihgptZMpVJy",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 12,
                "total_lines": 21,
                "start_line": 1,
                "end_line": 21,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "12دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "تأسيس شركة ذات مسؤولية محدودةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 8,
                    "text": "الشركـــة ذات المسؤولية المحدودة هي الشركة التي تتألف من شخـــص واحد أو أكثـر، وال يزيــد عدد الشركاء فيهـــا"
                  },
                  {
                    "line": 9,
                    "text": "على خمسين شخصاً. وال يسأل أي شريك إال بقدر حصته في رأس المال."
                  },
                  {
                    "line": 10,
                    "text": ":)إجراءات تأسيس شركة ذات مسؤولية محدودة (يملكها شخص أو أكثر من شخص"
                  },
                  {
                    "line": 11,
                    "text": ".اختيار اسم تجاري مناسب مع اإللتزام بتطبيق تعميم األسماء التجارية ، كما يجب ذكر النشاط فاالسم التجاري"
                  },
                  {
                    "line": 12,
                    "text": "التصريح بالمستفيد الحقيقي الستكمال إجراءات تأسيس الشركة."
                  },
                  {
                    "line": 13,
                    "text": "في حال النشاط التجاري يتطلب موافقة الجهة المختصة يجب ارفاق الموافقة قبل التأسيس أو تحويلها للجهة"
                  },
                  {
                    "line": 14,
                    "text": "المختصة عن طريق النظام."
                  },
                  {
                    "line": 15,
                    "text": "موافقة المخول بالتوقيع في حال كان مختلف عن الشركاء أو المالك مع صورة البطاقة الشخصية سارية المفعول."
                  },
                  {
                    "line": 16,
                    "text": "صورة من جواز السفر ساري المفعول للشركاء األجانب والسجل التجاري بالنسبة للشخص المعنوي ساري"
                  },
                  {
                    "line": 17,
                    "text": "المفعول موثق من سفارة دولة قطر في الدولة األجنبية ومرفق بها ترجمة عربية."
                  },
                  {
                    "line": 18,
                    "text": "وثيقة تأسيس مصادق عليها من إدارة شؤون الشركات وموثقة من وزارة العدل."
                  },
                  {
                    "line": 19,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 20,
                    "text": "وثيقة التأسيس متوفرة في النظام"
                  },
                  {
                    "line": 21,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 26717,
    "output_tokens": 99,
    "total_tokens": 26816,
    "provider_total_tokens": 26816,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25304,
    "cache_write_input_tokens": 1412
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4255724780000492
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 19,
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_AvH1A2w0pwwjgRTny4T4SH",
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
    "cacheReadInputTokenCount": 25304,
    "cacheReadInputTokens": 25304,
    "cacheWriteInputTokenCount": 1412,
    "cacheWriteInputTokens": 1412,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 26816
  },
  "metrics": {
    "latencyMs": 1106
  }
}
```

## API call 15

[Full submitted request](api_calls/015.request.json) · [Native provider response](api_calls/015.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 19,
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_AvH1A2w0pwwjgRTny4T4SH",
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
          "toolUseId": "tooluse_AvH1A2w0pwwjgRTny4T4SH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 13,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "13دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "تأسيس شركة التضامن"
                  },
                  {
                    "line": 8,
                    "text": "شركة التضامـــن هي شركة تتكون من شخصين طبيعيين أو أكثـــر، يكونون مسؤولين بالتضامــن في جميع أموالهـــم"
                  },
                  {
                    "line": 9,
                    "text": "عن التزامات الشركة."
                  },
                  {
                    "line": 10,
                    "text": "إجراءات تأسيس شركة التضامن"
                  },
                  {
                    "line": 11,
                    "text": ".التصريح بالمستفيد الحقيقي الستكمال إجراءات تأسيس الشركة"
                  },
                  {
                    "line": 12,
                    "text": "في حال النشاط التجاري يتطلب موافقة الجهة المختصة يجب ارفاق الموافقة قبل التأسيس"
                  },
                  {
                    "line": 13,
                    "text": "أو تحويلها للجهة المختصة عن طريق النظام."
                  },
                  {
                    "line": 14,
                    "text": "موافقة المخول بالتوقيع في حال كان مختلف عن الشركاء مع صورة البطاقة الشخصية سارية المفعول."
                  },
                  {
                    "line": 15,
                    "text": "جواز السفر للشركاء والمخولين بالتوقيع كاملي األهلية سارية المفعول."
                  },
                  {
                    "line": 16,
                    "text": "يتم تقديم معاملة التأسيس ويجب إرفاق عقد التأسيس مصادق عليه من إدارة شؤون الشركات"
                  },
                  {
                    "line": 17,
                    "text": "وموثق من وزارة العدل."
                  },
                  {
                    "line": 18,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 19,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 27912,
    "output_tokens": 99,
    "total_tokens": 28011,
    "provider_total_tokens": 28011,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26716,
    "cache_write_input_tokens": 1195
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6404035660002592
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 23,
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_LU3hRtoSCzrqKXDmi5sovC",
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
        "inputTokens": 1195,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26716,
    "cacheReadInputTokens": 26716,
    "cacheWriteInputTokenCount": 1195,
    "cacheWriteInputTokens": 1195,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 28011
  },
  "metrics": {
    "latencyMs": 1097
  }
}
```

## API call 16

[Full submitted request](api_calls/016.request.json) · [Native provider response](api_calls/016.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 23,
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_LU3hRtoSCzrqKXDmi5sovC",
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
          "toolUseId": "tooluse_LU3hRtoSCzrqKXDmi5sovC",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 14,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "14دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "شركة التوصية البسيطة"
                  },
                  {
                    "line": 8,
                    "text": ":شركة التوصية البسيطة هي شركة تتألف من فئتين من الشركاء هما"
                  },
                  {
                    "line": 9,
                    "text": "أ) الشركاء المتضامنون، وهم الذين يديرون الشركة، ويكونون مسؤولين بالتضامن عن جميع التزاماتها في أموالهم"
                  },
                  {
                    "line": 10,
                    "text": "الخاصة و يجب أن يكون جميع الشركاء المتضامنين من األشخاص الطبيعيين."
                  },
                  {
                    "line": 11,
                    "text": "ب) الشركاء الموصون، وهم الذين يساهمون في رأس مال الشركة، دون أن يكونوا مسؤولين عن التزامات الشركة إال"
                  },
                  {
                    "line": 12,
                    "text": "بمقدار ما قدموه من مال أو بمقدار ما التزموا بدفعه للشركة. وال يجوز للشريك الموصي أن يتدخل في إدارة الشركة"
                  },
                  {
                    "line": 13,
                    "text": "ولو بموجب توكيل، و إال أصبح مسؤوالً بالتضامن عن قراراته."
                  },
                  {
                    "line": 14,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 15,
                    "text": ":إجراءات تأسيس شركة التوصية البسيطة"
                  },
                  {
                    "line": 16,
                    "text": ".التصريح بالمستفيد الحقيقي الستكمال إجراءات تأسيس الشركة"
                  },
                  {
                    "line": 17,
                    "text": "في حال النشاط التجاري يتطلب موافقة الجهة المختصة يجب ارفاق الموافقة قبل التأسيس أو تحويلها للجهة"
                  },
                  {
                    "line": 18,
                    "text": "المختصة عن طريق النظام."
                  },
                  {
                    "line": 19,
                    "text": "موافقة المخول بالتوقيع في حال كان مختلف عن الشركاء مع صورة البطاقة الشخصية سارية المفعول."
                  },
                  {
                    "line": 20,
                    "text": "جواز السفر للشركاء والمخولين بالتوقيع سارية المفعول."
                  },
                  {
                    "line": 21,
                    "text": "يتم تقديم معاملة التأسيس ويجب إرفاق عقد التأسيس موثق ومصادق عليه"
                  },
                  {
                    "line": 22,
                    "text": "من إدارة شؤون الشركات وموثق من وزارة العدل."
                  },
                  {
                    "line": 23,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 29373,
    "output_tokens": 99,
    "total_tokens": 29472,
    "provider_total_tokens": 29472,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27911,
    "cache_write_input_tokens": 1461
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.56312379100018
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 23,
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_cB7WQWjDnyTba3vh7FGZf3",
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
        "inputTokens": 1461,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27911,
    "cacheReadInputTokens": 27911,
    "cacheWriteInputTokenCount": 1461,
    "cacheWriteInputTokens": 1461,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 29472
  },
  "metrics": {
    "latencyMs": 1091
  }
}
```

## API call 17

[Full submitted request](api_calls/017.request.json) · [Native provider response](api_calls/017.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 23,
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_cB7WQWjDnyTba3vh7FGZf3",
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
          "toolUseId": "tooluse_cB7WQWjDnyTba3vh7FGZf3",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 15,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إصدار رخصة تجارية:"
                  },
                  {
                    "line": 2,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 3,
                    "text": "إقرار علاقة إيجارية أو إيصال إيداع إيجار في لجنة فض المنازعات أو محكمة أو ما يفيد وجود نزاع قضائي لم يصدر به حكم نهائي - إقرار تخويل عقارات (في حال كان الإيجار من الباطن أو توكيل"
                  },
                  {
                    "line": 4,
                    "text": "موثق من وزارة العدل بإدارة العقار أو تفويض كتابي موقع من جميع الملاك لمن ينوب عنهم بالتوقيع في إقرار العلاقة الإيجارية)"
                  },
                  {
                    "line": 5,
                    "text": "شهادة إتمام بناء."
                  },
                  {
                    "line": 6,
                    "text": "سند ملكية"
                  },
                  {
                    "line": 7,
                    "text": "(لا يتطلب في حال كان الشخص الموقع في الإقرار العلاقة الإيجارية مطابق لاسم مالك العقار في شهادة إتمام البناء)."
                  },
                  {
                    "line": 8,
                    "text": "شهادة دفاع مدني في حال تطلب النشاط أو المساحة (٢٥٠م وما فوق)."
                  },
                  {
                    "line": 9,
                    "text": "صور البطاقات الشخصية لمالك العقار لمطابقة التوقيع فقط"
                  },
                  {
                    "line": 10,
                    "text": "وليس بالضرورة أن تكون سارية المفعول"
                  },
                  {
                    "line": 11,
                    "text": "موافقة الجهات الخارجية للنشاط في حال تطلب ذلك."
                  },
                  {
                    "line": 12,
                    "text": "لوحة عنواني."
                  },
                  {
                    "line": 13,
                    "text": "في حال كان تصنيف الموقع (كشك) إرفاق كروكي مصدق من البلدية للموقع."
                  },
                  {
                    "line": 14,
                    "text": "في حال إصدار رخصة تجارية في مجمع تجاري يتم الاكتفاء بشهادة الدفاع المدني للمجمع التجاري فقط حتى وإن تطلب النشاط أو المساحة ذلك."
                  },
                  {
                    "line": 15,
                    "text": "ولكن في حال تجديد الرخصة التجارية يتطلب الدفاع المدني باسم الشركة المراد تجديد رخصتها."
                  },
                  {
                    "line": 16,
                    "text": "إضافة على إجراءات إصدار الرخص التجارية في المناطق الخارجية:"
                  },
                  {
                    "line": 17,
                    "text": "يستثني مقدم الطلب في المناطق الخارجية التابعة للمنطقة الغربية من إتمام البناء في حال توفر خارطة أو كروكي معتمد من البلدية أو سند ملكية موضح به محلات أو توفر رقم مكرمة أميرية."
                  },
                  {
                    "line": 18,
                    "text": "العودة للفهرس"
                  },
                  {
                    "line": 19,
                    "text": "الخدمة متاحة على الموقع الإلكتروني للنافذة الواحدة"
                  },
                  {
                    "line": 20,
                    "text": "الخدمة متاحة على الموقع الإلكتروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 21,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 22,
                    "text": "دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 23,
                    "text": "15"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed.",
                  "Entire page visually transcribed to preserve reading order and numerals. Independent human review pending."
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
    "input_tokens": 30967,
    "output_tokens": 99,
    "total_tokens": 31066,
    "provider_total_tokens": 31066,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29372,
    "cache_write_input_tokens": 1594
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.590439649000018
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 33,
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_hkEQSmf0UwAJXr5JKRF0xb",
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
        "inputTokens": 1594,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29372,
    "cacheReadInputTokens": 29372,
    "cacheWriteInputTokenCount": 1594,
    "cacheWriteInputTokens": 1594,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 31066
  },
  "metrics": {
    "latencyMs": 1204
  }
}
```

## API call 18

[Full submitted request](api_calls/018.request.json) · [Native provider response](api_calls/018.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 33,
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_hkEQSmf0UwAJXr5JKRF0xb",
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
          "toolUseId": "tooluse_hkEQSmf0UwAJXr5JKRF0xb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 16,
                "total_lines": 33,
                "start_line": 1,
                "end_line": 33,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "16دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ":اجراءات الفلل الخدمية"
                  },
                  {
                    "line": 8,
                    "text": "األنشطة المسموح فيها في الفلل الخدمية:"
                  },
                  {
                    "line": 9,
                    "text": ".يتقدم العميل طالب الترخيص بصورة من سند الملكية الى قسم المساحة في الفرع التابع للقسيمة"
                  },
                  {
                    "line": 10,
                    "text": "يتم عمل التقرير المساحي للقسمية وفي حال استوفت الشروط يتم التأشير عليها من قبل رئيس القسم وطلب"
                  },
                  {
                    "line": 11,
                    "text": "المرفقات المعتادة إلصدار رخصة تجارية باإلضافة الى:"
                  },
                  {
                    "line": 12,
                    "text": ". موافقة الدفاع المدني 1"
                  },
                  {
                    "line": 13,
                    "text": ". موافقة المرور2"
                  },
                  {
                    "line": 14,
                    "text": "). موافقة الجهات الخارجية (حسب النشاط3"
                  },
                  {
                    "line": 15,
                    "text": ".. التعهد باإلخالء في حال شكوى الجار4"
                  },
                  {
                    "line": 16,
                    "text": ".في حال كان الترخيص يتطلب قرار لجنة يتم تحويل الطلب عبر المراسالت لإلدارة"
                  },
                  {
                    "line": 17,
                    "text": "•"
                  },
                  {
                    "line": 18,
                    "text": "الصالونات النسائية"
                  },
                  {
                    "line": 19,
                    "text": "•"
                  },
                  {
                    "line": 20,
                    "text": "مراكز تحفيظ القرآن وتعليم ذوي االحتياجات الخاصة"
                  },
                  {
                    "line": 21,
                    "text": "•"
                  },
                  {
                    "line": 22,
                    "text": "الحضانات"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "رياض األطفال"
                  },
                  {
                    "line": 25,
                    "text": "•"
                  },
                  {
                    "line": 26,
                    "text": "المطابخ الشعبية"
                  },
                  {
                    "line": 27,
                    "text": "مالحظة:"
                  },
                  {
                    "line": 28,
                    "text": "ال يتم طلب إجراءات الفلل الخدمية السابقة وهي"
                  },
                  {
                    "line": 29,
                    "text": "( تقرير المساحي – تعهد الجار _ موافقة المرور – التعهد باإلخالء في حال شكوى الجار)  للفلل اإلدارية والتجارية"
                  },
                  {
                    "line": 30,
                    "text": "عند طلب العميل اضافة نشاط تقديم المأكوالت والمشروبات في نشاط الفلل الخدمية"
                  },
                  {
                    "line": 31,
                    "text": "يتطلب ارفاق تعهد الموافقة على اشتراطات إضافة النشاط."
                  },
                  {
                    "line": 32,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 33,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 32443,
    "output_tokens": 141,
    "total_tokens": 32584,
    "provider_total_tokens": 32584,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30966,
    "cache_write_input_tokens": 1476
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.453507868000088
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأقرأ صفحات «تحت الإنشاء» (ص 53-55) بشكل مباشر."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 28,
              "page": 50
            },
            "name": "read_document",
            "toolUseId": "tooluse_9e8zj6pgRtY3JSsCgsH6KD",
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
        "inputTokens": 1476,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30966,
    "cacheReadInputTokens": 30966,
    "cacheWriteInputTokenCount": 1476,
    "cacheWriteInputTokens": 1476,
    "inputTokens": 1,
    "outputTokens": 141,
    "serverToolUsage": {},
    "totalTokens": 32584
  },
  "metrics": {
    "latencyMs": 1834
  }
}
```

### Model text, verbatim

الآن سأقرأ صفحات «تحت الإنشاء» (ص 53-55) بشكل مباشر.
## API call 19

[Full submitted request](api_calls/019.request.json) · [Native provider response](api_calls/019.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن سأقرأ صفحات «تحت الإنشاء» (ص 53-55) بشكل مباشر."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 28,
            "page": 50
          },
          "name": "read_document",
          "toolUseId": "tooluse_9e8zj6pgRtY3JSsCgsH6KD",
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
          "toolUseId": "tooluse_9e8zj6pgRtY3JSsCgsH6KD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 50,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "50دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ")57( المنطقة الصناعية"
                  },
                  {
                    "line": 8,
                    "text": "معامالت إصدار – تعديل موقع:"
                  },
                  {
                    "line": 9,
                    "text": ") – معامالت تغيير النشاط:57( المنطقة الصناعية"
                  },
                  {
                    "line": 10,
                    "text": "موافقة من بلدية الصناعية وهو ما ينوب عن شهادة إتمام البناء ويتم فيها ذكر رقم السجل التجاري"
                  },
                  {
                    "line": 11,
                    "text": "والنشاط المراد ترخيصه."
                  },
                  {
                    "line": 12,
                    "text": "نموذج إقرار العالقة اإليجارية مختوم من بلدية الصناعية."
                  },
                  {
                    "line": 13,
                    "text": "شهادة الدفاع المدني (لورش والمصانع)."
                  },
                  {
                    "line": 14,
                    "text": "موافقة من بلدية الصناعية ويتم فيها ذكر رقم السجل التجاري والنشاط المراد ترخيصه."
                  },
                  {
                    "line": 15,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 16,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 17,
                    "text": ":المناطق السياحية"
                  },
                  {
                    "line": 18,
                    "text": "المتحف -  – كتارا – اللؤلؤة3 مشيرب قلب الدوحة منطقة"
                  },
                  {
                    "line": 19,
                    "text": "اإلسالمي – المواقع التابعة للمكتب الهندسي – لوسيل – اسباير"
                  },
                  {
                    "line": 20,
                    "text": ". شهادة إتمام بناء"
                  },
                  {
                    "line": 21,
                    "text": "سند ملكية."
                  },
                  {
                    "line": 22,
                    "text": "م وما فوق).250( شهادة دفاع مدني في حال تطلب النشاط او المساحة"
                  },
                  {
                    "line": 23,
                    "text": "إقرار عالقة االيجارية."
                  },
                  {
                    "line": 24,
                    "text": "اما بخصوص الفنادق كتاب من هيئة السياحة بالتصنيف – والنظم األمنية ( وزارة الداخلية)."
                  },
                  {
                    "line": 25,
                    "text": "في حال كان تصنيف الموقع (كشك) ارفاق كروكي مصدق من البلدية للموقع"
                  },
                  {
                    "line": 26,
                    "text": "(المواقع التابعة للمكتب الهندسي ال يوجد بها شهادة إتمام بناء – سند ملكية)"
                  },
                  {
                    "line": 27,
                    "text": "خريطة مختومة من شركة المتحدة للتنمية)- (اللؤلؤة سند ملكية"
                  },
                  {
                    "line": 28,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 33950,
    "output_tokens": 99,
    "total_tokens": 34049,
    "provider_total_tokens": 34049,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32442,
    "cache_write_input_tokens": 1507
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6928380760000437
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 21,
              "page": 51
            },
            "name": "read_document",
            "toolUseId": "tooluse_3tYMaBYYcpW9bFboer1J1M",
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
        "inputTokens": 1507,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32442,
    "cacheReadInputTokens": 32442,
    "cacheWriteInputTokenCount": 1507,
    "cacheWriteInputTokens": 1507,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 34049
  },
  "metrics": {
    "latencyMs": 1189
  }
}
```

## API call 20

[Full submitted request](api_calls/020.request.json) · [Native provider response](api_calls/020.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 21,
            "page": 51
          },
          "name": "read_document",
          "toolUseId": "tooluse_3tYMaBYYcpW9bFboer1J1M",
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
          "toolUseId": "tooluse_3tYMaBYYcpW9bFboer1J1M",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 51,
                "total_lines": 21,
                "start_line": 1,
                "end_line": 21,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "51دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ")91( المناطق اللوجستية"
                  },
                  {
                    "line": 8,
                    "text": "أبا الصليل – بركة العوامر – معامالت إصدار – تعديل موقع :"
                  },
                  {
                    "line": 9,
                    "text": ".)نموذج إقرار العالقة اإليجارية مختوم من (مناطق"
                  },
                  {
                    "line": 10,
                    "text": "شهادة إتمام البناء، موضح فيها نوع النشاط (مخزن، معرض ، مكتب ، ورشة)."
                  },
                  {
                    "line": 11,
                    "text": "شهادة الدفاع المدني (للورش والمصانع والمخازن)."
                  },
                  {
                    "line": 12,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 13,
                    "text": ") 81( المنطقة الصناعية"
                  },
                  {
                    "line": 14,
                    "text": "معامالت إصدار – تعديل موقع (المصانع):"
                  },
                  {
                    "line": 15,
                    "text": "شهادة الدفاع المدني"
                  },
                  {
                    "line": 16,
                    "text": "إقرار عالقة االيجارية مختوم من وزارة التجارة والصناعة (قسم التنمية الصناعية)"
                  },
                  {
                    "line": 17,
                    "text": "شهادة إتمام بناء للمصانع"
                  },
                  {
                    "line": 18,
                    "text": "موافقة مبدئية من وزارة البيئة."
                  },
                  {
                    "line": 19,
                    "text": "موافقة من التنمية الصناعية."
                  },
                  {
                    "line": 20,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 21,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 35085,
    "output_tokens": 99,
    "total_tokens": 35184,
    "provider_total_tokens": 35184,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33949,
    "cache_write_input_tokens": 1135
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.415869114999623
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 26,
              "page": 52
            },
            "name": "read_document",
            "toolUseId": "tooluse_2v4J7uVdogXCGXWUg7TU2m",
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
        "inputTokens": 1135,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33949,
    "cacheReadInputTokens": 33949,
    "cacheWriteInputTokenCount": 1135,
    "cacheWriteInputTokens": 1135,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 35184
  },
  "metrics": {
    "latencyMs": 1045
  }
}
```

## API call 21

[Full submitted request](api_calls/021.request.json) · [Native provider response](api_calls/021.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 26,
            "page": 52
          },
          "name": "read_document",
          "toolUseId": "tooluse_2v4J7uVdogXCGXWUg7TU2m",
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
          "toolUseId": "tooluse_2v4J7uVdogXCGXWUg7TU2m",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 52,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "52دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ")93-92( منطقة سيلين"
                  },
                  {
                    "line": 8,
                    "text": "(موسم التخييم الشتوي) – معامالت إصدار – تعديل موقع:"
                  },
                  {
                    "line": 9,
                    "text": ". )نموذج إقرار العالقة اإليجارية مختوم من وزارة البيئة (المحميات الطبيعية"
                  },
                  {
                    "line": 10,
                    "text": "شهادة الدفاع المدني لمحالت الدرجات النارية."
                  },
                  {
                    "line": 11,
                    "text": "تعهد بتوفير اشتراطات األمن والسالمة ألكشاك."
                  },
                  {
                    "line": 12,
                    "text": ":بركة العوامر"
                  },
                  {
                    "line": 13,
                    "text": "حاليا تتم عليها ترخيص بعض المصانع الخفيفة وذلك بعد كتاب عدم الممانعة من مناطق بتغيير النشاط على"
                  },
                  {
                    "line": 14,
                    "text": "اتمام البناء وال يتم اإلصدار االبعد تغير شهادة إتمام بناء بالنشاط الجديد مع ارفاق التصريح البيئي والصناعي."
                  },
                  {
                    "line": 15,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 16,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 17,
                    "text": "المناطق المذكورة ملك للدولة وال يتم فيها طلب سند ملكية."
                  },
                  {
                    "line": 18,
                    "text": ") 94-93-92( منطقة مسيعيد الصناعية"
                  },
                  {
                    "line": 19,
                    "text": "معامالت إصدار – تعديل موقع ( المصانع، مخازن ):"
                  },
                  {
                    "line": 20,
                    "text": ".نموذج إقرار العالقة اإليجارية مختوم من (مناطق) أو من إدارة مسيعيد (قطر للبترول) أو دخان أو راس لفان"
                  },
                  {
                    "line": 21,
                    "text": "شهادة الدفاع المدني (للورش والمصانع والمخازن)."
                  },
                  {
                    "line": 22,
                    "text": "شهادة إتمام البناء أو موافقة من إدارة مسيعيد (قطر لبترول)."
                  },
                  {
                    "line": 23,
                    "text": "موافقة مبدئية من وزارة البيئة لمصانع."
                  },
                  {
                    "line": 24,
                    "text": "موافقة من التنمية الصناعية."
                  },
                  {
                    "line": 25,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 26,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 36507,
    "output_tokens": 99,
    "total_tokens": 36606,
    "provider_total_tokens": 36606,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35084,
    "cache_write_input_tokens": 1422
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5138847749999513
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 7,
              "page": 53
            },
            "name": "read_document",
            "toolUseId": "tooluse_nuBvYxcXeWWtopBIruhhxF",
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
        "inputTokens": 1422,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35084,
    "cacheReadInputTokens": 35084,
    "cacheWriteInputTokenCount": 1422,
    "cacheWriteInputTokens": 1422,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 36606
  },
  "metrics": {
    "latencyMs": 1080
  }
}
```

## API call 22

[Full submitted request](api_calls/022.request.json) · [Native provider response](api_calls/022.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 7,
            "page": 53
          },
          "name": "read_document",
          "toolUseId": "tooluse_nuBvYxcXeWWtopBIruhhxF",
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
          "toolUseId": "tooluse_nuBvYxcXeWWtopBIruhhxF",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 53,
                "total_lines": 7,
                "start_line": 1,
                "end_line": 7,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "53دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "رخصة تحت األنشاء"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 37228,
    "output_tokens": 99,
    "total_tokens": 37327,
    "provider_total_tokens": 37327,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36506,
    "cache_write_input_tokens": 721
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6859692339999128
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 19,
              "page": 54
            },
            "name": "read_document",
            "toolUseId": "tooluse_r2xVc6sNwPYsNyCzK7btiF",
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
        "inputTokens": 721,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36506,
    "cacheReadInputTokens": 36506,
    "cacheWriteInputTokenCount": 721,
    "cacheWriteInputTokens": 721,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 37327
  },
  "metrics": {
    "latencyMs": 1177
  }
}
```

## API call 23

[Full submitted request](api_calls/023.request.json) · [Native provider response](api_calls/023.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 19,
            "page": 54
          },
          "name": "read_document",
          "toolUseId": "tooluse_r2xVc6sNwPYsNyCzK7btiF",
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
          "toolUseId": "tooluse_r2xVc6sNwPYsNyCzK7btiF",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 54,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "54دليل إجراءات وزارة التجارة والصناعةinvestor.sw.gov.qa"
                  },
                  {
                    "line": 2,
                    "text": ":األحكام"
                  },
                  {
                    "line": 3,
                    "text": ":بهدف تطوير سير العمل ودعم االستثمار وتيسيراً على المستثمرين ولتسهيل اإلجراءات فقد تقرر ما يلي"
                  },
                  {
                    "line": 4,
                    "text": "السماح بإصدار رخصة تجارية (تحت األنشاء) لجميع األنشطة التجارية"
                  },
                  {
                    "line": 5,
                    "text": "ماعدا الرخص التجارية لتصنيف (مكتب اداري – تجاري )"
                  },
                  {
                    "line": 6,
                    "text": "مدة الرخصة تحت اإلنشاء سنة ميالدية واحدة فقط وال يتم تجديدها نهائياً"
                  },
                  {
                    "line": 7,
                    "text": "اال بموافقة مدير اإلدارة في حال لم يتم استكمال النواقص."
                  },
                  {
                    "line": 8,
                    "text": "يتم اصدار الرخصة تحت االنشاء بدون موافقات خارجية على أن يتم توفير الموافقات"
                  },
                  {
                    "line": 9,
                    "text": "عند اصدار الرخصة التجارية النهائية."
                  },
                  {
                    "line": 10,
                    "text": "ال تعتبر الرخصة التجارية (تحت األنشاء) تصريح لمزاولة العمل وانما مهلة لتسهيل تأسيس مواقع األعمال والحصول"
                  },
                  {
                    "line": 11,
                    "text": "على موافقات الجهات الخارجية المرتبطة بإصدار الترخيص النهائي والخاصة بممارسة النشاط التجاري (قيد المنشأة /"
                  },
                  {
                    "line": 12,
                    "text": "الموافقات العمالية / ودخول المواد األولية المتوردة للمشروع التجاري)"
                  },
                  {
                    "line": 13,
                    "text": "على أن يتم التقيد باألحكام التالية:"
                  },
                  {
                    "line": 14,
                    "text": "1"
                  },
                  {
                    "line": 15,
                    "text": "2"
                  },
                  {
                    "line": 16,
                    "text": "3"
                  },
                  {
                    "line": 17,
                    "text": "يتم وضع مالحظة في وصف العنوان"
                  },
                  {
                    "line": 18,
                    "text": "(رخصة قيد األنشاء لمدة سنه من تاريخ اصدار الرخصة التجارية وال يسمح بمزاولة النشاط لحين استكمال النواقص)"
                  },
                  {
                    "line": 19,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 38525,
    "output_tokens": 99,
    "total_tokens": 38624,
    "provider_total_tokens": 38624,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37227,
    "cache_write_input_tokens": 1297
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4787242319998768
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 15,
              "page": 55
            },
            "name": "read_document",
            "toolUseId": "tooluse_e6eMXhyzeK4A7esQcDsNNP",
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
        "inputTokens": 1297,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37227,
    "cacheReadInputTokens": 37227,
    "cacheWriteInputTokenCount": 1297,
    "cacheWriteInputTokens": 1297,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 38624
  },
  "metrics": {
    "latencyMs": 1118
  }
}
```

## API call 24

[Full submitted request](api_calls/024.request.json) · [Native provider response](api_calls/024.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 15,
            "page": 55
          },
          "name": "read_document",
          "toolUseId": "tooluse_e6eMXhyzeK4A7esQcDsNNP",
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
          "toolUseId": "tooluse_e6eMXhyzeK4A7esQcDsNNP",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 55,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إجراءات إصدار رخصة تحت الإنشاء:"
                  },
                  {
                    "line": 2,
                    "text": "المرحلة الأولى:"
                  },
                  {
                    "line": 3,
                    "text": "نموذج طلب ترخيص (رخصة تحت الإنشاء)."
                  },
                  {
                    "line": 4,
                    "text": "شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة."
                  },
                  {
                    "line": 5,
                    "text": "نموذج إقرار العلاقة الإيجارية"
                  },
                  {
                    "line": 6,
                    "text": "صورة من إثبات الشخصية"
                  },
                  {
                    "line": 7,
                    "text": "(وبناء على ذلك يتم إصدار رخصة تجارية (تحت الإنشاء))"
                  },
                  {
                    "line": 8,
                    "text": "المرحلة الثانية:"
                  },
                  {
                    "line": 9,
                    "text": "بعد انتهاء مدة رخصة تجارية تحت الإنشاء وهي سنة ميلادية واحدة فقط يتم تقديم جميع المستندات المطلوبة لإصدار رخصة نهائية وهي:"
                  },
                  {
                    "line": 10,
                    "text": "شهادة الدفاع المدني"
                  },
                  {
                    "line": 11,
                    "text": "شهادة إتمام البناء (في حال لم يتم إحضارها في المرحلة الأولى)"
                  },
                  {
                    "line": 12,
                    "text": "العودة للفهرس"
                  },
                  {
                    "line": 13,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 14,
                    "text": "دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 15,
                    "text": "55"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed.",
                  "Entire page visually transcribed to preserve reading order and numerals. Independent human review pending."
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
    "input_tokens": 39550,
    "output_tokens": 149,
    "total_tokens": 39699,
    "provider_total_tokens": 39699,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38524,
    "cache_write_input_tokens": 1025
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.280271008999989
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي المعلومات المحورية. سأقرأ الصفحات المتعلقة بالتجديد والتعديل والشطب."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 31,
              "page": 30
            },
            "name": "read_document",
            "toolUseId": "tooluse_DC6GlTaEmC4NxoCRBLfG1Q",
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
        "inputTokens": 1025,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38524,
    "cacheReadInputTokens": 38524,
    "cacheWriteInputTokenCount": 1025,
    "cacheWriteInputTokens": 1025,
    "inputTokens": 1,
    "outputTokens": 149,
    "serverToolUsage": {},
    "totalTokens": 39699
  },
  "metrics": {
    "latencyMs": 1833
  }
}
```

### Model text, verbatim

الآن لدي المعلومات المحورية. سأقرأ الصفحات المتعلقة بالتجديد والتعديل والشطب.
## API call 25

[Full submitted request](api_calls/025.request.json) · [Native provider response](api_calls/025.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن لدي المعلومات المحورية. سأقرأ الصفحات المتعلقة بالتجديد والتعديل والشطب."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 31,
            "page": 30
          },
          "name": "read_document",
          "toolUseId": "tooluse_DC6GlTaEmC4NxoCRBLfG1Q",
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
          "toolUseId": "tooluse_DC6GlTaEmC4NxoCRBLfG1Q",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 30,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "30دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "حذف مخول بالتوقيع"
                  },
                  {
                    "line": 8,
                    "text": "•"
                  },
                  {
                    "line": 9,
                    "text": "شركة تضامن:"
                  },
                  {
                    "line": 10,
                    "text": "•"
                  },
                  {
                    "line": 11,
                    "text": "التوصية البسيطة:"
                  },
                  {
                    "line": 12,
                    "text": "قرار من الشركاء باإلجماع أو قرار صادر باألغلبية الالزمة وفقاً لما ينص عليه عقد التأسيس"
                  },
                  {
                    "line": 13,
                    "text": "أو نسخة موثقة من أخر تعديل لعقد التأسيس."
                  },
                  {
                    "line": 14,
                    "text": "صور البطاقات الشخصية أو جواز السفر للشركاء."
                  },
                  {
                    "line": 15,
                    "text": "موافقة الجهة المختصة في حال تطلب على النشاط موافقة بتغيير مخول بالتوقيع."
                  },
                  {
                    "line": 16,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 17,
                    "text": "إذا كان حصة الشريك محجوزة يجوز حذفه من المخولين بالتوقيع مع عدم التصرف بالحصة."
                  },
                  {
                    "line": 18,
                    "text": "إضافة المخول بالتوقيع"
                  },
                  {
                    "line": 19,
                    "text": "•"
                  },
                  {
                    "line": 20,
                    "text": "شركة تضامن"
                  },
                  {
                    "line": 21,
                    "text": "•"
                  },
                  {
                    "line": 22,
                    "text": "شركة التوصية البسيطة"
                  },
                  {
                    "line": 23,
                    "text": ".نموذج التصريح بالمستفيد الحقيقي الستكمال اإلجراءات"
                  },
                  {
                    "line": 24,
                    "text": "قرار من الشركاء باإلجماع أو قرار صادر باألغلبية الالزمة وفقاً لما ينص عليه عقد التأسيس أو نسخة موثقة من أخر"
                  },
                  {
                    "line": 25,
                    "text": "تعديل لعقد التأسيس."
                  },
                  {
                    "line": 26,
                    "text": "موافقة المخول بالتوقيع الجديد مع صورة البطاقة الشخصية."
                  },
                  {
                    "line": 27,
                    "text": "صور البطاقات الشخصية أو جواز السفر للشركاء ."
                  },
                  {
                    "line": 28,
                    "text": "موافقة الجهة المختصة في حال تطلب على النشاط موافقة بتغيير مخول بالتوقيع."
                  },
                  {
                    "line": 29,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 30,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 31,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 41025,
    "output_tokens": 99,
    "total_tokens": 41124,
    "provider_total_tokens": 41124,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39549,
    "cache_write_input_tokens": 1475
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.723794970000199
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 24,
              "page": 38
            },
            "name": "read_document",
            "toolUseId": "tooluse_ePEzTRhEKaWHg6McEqakg7",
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
        "inputTokens": 1475,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39549,
    "cacheReadInputTokens": 39549,
    "cacheWriteInputTokenCount": 1475,
    "cacheWriteInputTokens": 1475,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 41124
  },
  "metrics": {
    "latencyMs": 1197
  }
}
```

## API call 26

[Full submitted request](api_calls/026.request.json) · [Native provider response](api_calls/026.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 24,
            "page": 38
          },
          "name": "read_document",
          "toolUseId": "tooluse_ePEzTRhEKaWHg6McEqakg7",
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
          "toolUseId": "tooluse_ePEzTRhEKaWHg6McEqakg7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 38,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 24,
                "next_line": 25,
                "lines": [
                  {
                    "line": 1,
                    "text": "38دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ")تغيير نشاط في الرخصة التجارية(شطب أو إضافة"
                  },
                  {
                    "line": 8,
                    "text": "موافقة الجهات الخارجية في حال تطلب النشاط ذلك"
                  },
                  {
                    "line": 9,
                    "text": ":تغيير موقع الرخصة التجارية"
                  },
                  {
                    "line": 10,
                    "text": "إقرار عالقة إيجارية أو إيصال إيداع ايجار في لجنة فض المنازعات أو محكمة أو ما يفيد وجود نزاع قضائي لم يصدر"
                  },
                  {
                    "line": 11,
                    "text": "به حكم نهائي – إقرار تخويل عقارات (في حال كان االيجار من الباطن او توكيل موثق من وزارة العدل بإدارة العقار"
                  },
                  {
                    "line": 12,
                    "text": "أو تفويض كتابي موقع من جميع المالك لمن ينوب عنهم بالتوقيع في إقرار العالقة االيجارية)."
                  },
                  {
                    "line": 13,
                    "text": "شهادة إتمام بناء."
                  },
                  {
                    "line": 14,
                    "text": "سند ملكية (ال يتطلب في حال كان الشخص الموقع في اإلقرار العالقة االيجارية   مطابق السم مالك العقار في"
                  },
                  {
                    "line": 15,
                    "text": "شهادة إتمام البناء)."
                  },
                  {
                    "line": 16,
                    "text": "شهادة دفاع مدني في حال تطلب النشاط او المساحة (٠٥٢م وما فوق) ."
                  },
                  {
                    "line": 17,
                    "text": "صور البطاقات الشخصية لمالك العقار لمطابقة التوقيع فقط وليس بالضرورة ان تكون سارية المفعول."
                  },
                  {
                    "line": 18,
                    "text": "موافقة الجهات الخارجية للنشاط في حال تطلب ذلك."
                  },
                  {
                    "line": 19,
                    "text": "لوحة عنواني."
                  },
                  {
                    "line": 20,
                    "text": "في حال كان تصنيف الموقع (كشك) ارفاق كروكي مصدق من البلدية للموقع."
                  },
                  {
                    "line": 21,
                    "text": ":فك تعليق رخصة تجارية"
                  },
                  {
                    "line": 22,
                    "text": ".ارفاق المستند المطلوب سبب التعليق"
                  },
                  {
                    "line": 23,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 24,
                    "text": "investor.sw.gov.qa"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 42436,
    "output_tokens": 99,
    "total_tokens": 42535,
    "provider_total_tokens": 42535,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41024,
    "cache_write_input_tokens": 1411
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4491265659999044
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 26,
              "page": 39
            },
            "name": "read_document",
            "toolUseId": "tooluse_Qyn3HP0Qhat3Ink70Du04Z",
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
        "inputTokens": 1411,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41024,
    "cacheReadInputTokens": 41024,
    "cacheWriteInputTokenCount": 1411,
    "cacheWriteInputTokens": 1411,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 42535
  },
  "metrics": {
    "latencyMs": 1111
  }
}
```

## API call 27

[Full submitted request](api_calls/027.request.json) · [Native provider response](api_calls/027.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 26,
            "page": 39
          },
          "name": "read_document",
          "toolUseId": "tooluse_Qyn3HP0Qhat3Ink70Du04Z",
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
          "toolUseId": "tooluse_Qyn3HP0Qhat3Ink70Du04Z",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 39,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "39دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ":ترقية الفرع إلى رئيسي للمؤسسات الفردية أو الشركات"
                  },
                  {
                    "line": 8,
                    "text": ".موافقة الجهات المختصة على النشاط في حال تطلب النشاط ذلك"
                  },
                  {
                    "line": 9,
                    "text": "قرار من المالك أو الشركاء باإلجماع أو قرار صادر باألغلبية المنصوص عليها في وثيقة التأسيس بالنسبة للمسؤولية"
                  },
                  {
                    "line": 10,
                    "text": "المحدودة أو عقد التأسيس بالنسبة لشركات التضامن والتوصية البسيطة."
                  },
                  {
                    "line": 11,
                    "text": "صور البطاقات الشخصية أو جواز السفر للشركاء."
                  },
                  {
                    "line": 12,
                    "text": "وضع الشركة تحت التصفية لشركة ذات مسؤولية محدودة"
                  },
                  {
                    "line": 13,
                    "text": "(يملكها شخص واحد أو أكثر من شخص) يتطلب االتي:"
                  },
                  {
                    "line": 14,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 15,
                    "text": "إذا كان المصفي مكتب يجب تعيين شخص طبيعي يمثلها."
                  },
                  {
                    "line": 16,
                    "text": "نموذج التصريح بالمستفيد الحقيقي الستكمال اإلجراءات."
                  },
                  {
                    "line": 17,
                    "text": "قرار من المالك أو الشركاء باإلجماع أو قرار جمعية عمومية منعقدة وفقاً لما هو منصوص عليه في وثيقة"
                  },
                  {
                    "line": 18,
                    "text": "تأسيس الشركة، موضح فيه اسم المصفي ورقمه الشخصي."
                  },
                  {
                    "line": 19,
                    "text": "صور البطاقة الشخصية أو جواز السفر للمالك أو الشركاء."
                  },
                  {
                    "line": 20,
                    "text": "كتاب من المصفي بقبول أعمال التصفية وصورة البطاقة الشخصية للمصفي سارية المفعول أو جواز"
                  },
                  {
                    "line": 21,
                    "text": "السفر ساري المفعول."
                  },
                  {
                    "line": 22,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 23,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 24,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 43828,
    "output_tokens": 133,
    "total_tokens": 43961,
    "provider_total_tokens": 43961,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42435,
    "cache_write_input_tokens": 1392
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.304835823999838
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأقرأ صفحات التجديد المحددة في الفهرس (ص 42)."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 26,
              "page": 40
            },
            "name": "read_document",
            "toolUseId": "tooluse_U5mxUfRqKHsSGSD6sh1cr0",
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
        "inputTokens": 1392,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42435,
    "cacheReadInputTokens": 42435,
    "cacheWriteInputTokenCount": 1392,
    "cacheWriteInputTokens": 1392,
    "inputTokens": 1,
    "outputTokens": 133,
    "serverToolUsage": {},
    "totalTokens": 43961
  },
  "metrics": {
    "latencyMs": 1750
  }
}
```

### Model text, verbatim

الآن سأقرأ صفحات التجديد المحددة في الفهرس (ص 42).
## API call 28

[Full submitted request](api_calls/028.request.json) · [Native provider response](api_calls/028.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن سأقرأ صفحات التجديد المحددة في الفهرس (ص 42)."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 26,
            "page": 40
          },
          "name": "read_document",
          "toolUseId": "tooluse_U5mxUfRqKHsSGSD6sh1cr0",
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
          "toolUseId": "tooluse_U5mxUfRqKHsSGSD6sh1cr0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 40,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "40دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "وضع الشركة تحت التصفية"
                  },
                  {
                    "line": 8,
                    "text": "•"
                  },
                  {
                    "line": 9,
                    "text": "شركة تضامن"
                  },
                  {
                    "line": 10,
                    "text": "•"
                  },
                  {
                    "line": 11,
                    "text": "شركة التوصية البسيطة"
                  },
                  {
                    "line": 12,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 13,
                    "text": "إذا كان المصفي مكتب يجب تعيين شخص طبيعي يمثلها."
                  },
                  {
                    "line": 14,
                    "text": "نموذج التصريح بالمستفيد الحقيقي الستكمال اإلجراءات."
                  },
                  {
                    "line": 15,
                    "text": "قرار الشركاء باإلجماع على تصفية الشركة موضح فيه اسم المصفي ورقمه الشخصي."
                  },
                  {
                    "line": 16,
                    "text": "صور البطاقات الشخصية أو جواز السفر للشركاء."
                  },
                  {
                    "line": 17,
                    "text": "كتاب من المصفي بقبول أعمال التصفية وصورة البطاقة الشخصية للمصفي سارية المفعول."
                  },
                  {
                    "line": 18,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 19,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 44912,
    "output_tokens": 99,
    "total_tokens": 45011,
    "provider_total_tokens": 45011,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43827,
    "cache_write_input_tokens": 1084
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.659377525999844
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 8,
              "page": 41
            },
            "name": "read_document",
            "toolUseId": "tooluse_KK8Crieok4BZTevW8Fg50h",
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
        "inputTokens": 1084,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43827,
    "cacheReadInputTokens": 43827,
    "cacheWriteInputTokenCount": 1084,
    "cacheWriteInputTokens": 1084,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 45011
  },
  "metrics": {
    "latencyMs": 3293
  }
}
```

## API call 29

[Full submitted request](api_calls/029.request.json) · [Native provider response](api_calls/029.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 8,
            "page": 41
          },
          "name": "read_document",
          "toolUseId": "tooluse_KK8Crieok4BZTevW8Fg50h",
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
          "toolUseId": "tooluse_KK8Crieok4BZTevW8Fg50h",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 41,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "41دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "شطب السجل التجاري"
                  },
                  {
                    "line": 8,
                    "text": "والرخصة التجارية"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 45648,
    "output_tokens": 99,
    "total_tokens": 45747,
    "provider_total_tokens": 45747,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44911,
    "cache_write_input_tokens": 736
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6634768389999408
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 25,
              "page": 42
            },
            "name": "read_document",
            "toolUseId": "tooluse_2hej0Vl2cc5ojjfmDZeEFa",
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
    "cacheReadInputTokenCount": 44911,
    "cacheReadInputTokens": 44911,
    "cacheWriteInputTokenCount": 736,
    "cacheWriteInputTokens": 736,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 45747
  },
  "metrics": {
    "latencyMs": 1224
  }
}
```

## API call 30

[Full submitted request](api_calls/030.request.json) · [Native provider response](api_calls/030.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 25,
            "page": 42
          },
          "name": "read_document",
          "toolUseId": "tooluse_2hej0Vl2cc5ojjfmDZeEFa",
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
          "toolUseId": "tooluse_2hej0Vl2cc5ojjfmDZeEFa",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 42,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "42دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ":شطب فرع للمؤسسة الفردية يتطلب االتي"
                  },
                  {
                    "line": 8,
                    "text": ".موافقة الجهة المختصة في حال تطلب على حذف النشاط"
                  },
                  {
                    "line": 9,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 10,
                    "text": "ال يتطلب على شطب الفرع موافقة وزارة العمل."
                  },
                  {
                    "line": 11,
                    "text": "شطب الفرع لشركة ذات مسؤولية محدودة"
                  },
                  {
                    "line": 12,
                    "text": "(يملكها شخص واحد أو أكثر من شخص) يتطلب االتي:"
                  },
                  {
                    "line": 13,
                    "text": ".موافقة الجهات المختصة على النشاط في حال تطلب النشاط ذلك"
                  },
                  {
                    "line": 14,
                    "text": "قرار من المالك أو الشركاء باإلجماع أو قرار جمعية عمومية منعقدة وفقاً لما هو منصوص عليه"
                  },
                  {
                    "line": 15,
                    "text": "في وثيقة تأسيس الشركة."
                  },
                  {
                    "line": 16,
                    "text": "صور البطاقة الشخصية أو جواز السفر للمالك أو الشركاء."
                  },
                  {
                    "line": 17,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 18,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 19,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 20,
                    "text": ":شطب فرع لشركة تضامن"
                  },
                  {
                    "line": 21,
                    "text": ".موافقة الجهات المختصة على النشاط في حال تطلب النشاط ذلك"
                  },
                  {
                    "line": 22,
                    "text": "قرار من الشركاء باإلجماع أو قرار صادر باألغلبية الالزمة وفقاً لما ينص عليه عقد التأسيس"
                  },
                  {
                    "line": 23,
                    "text": "أو نسخة موثقة من أخر تعديل لعقد التأسيس."
                  },
                  {
                    "line": 24,
                    "text": "صور البطاقات الشخصية أو جواز السفر للشركاء."
                  },
                  {
                    "line": 25,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 46967,
    "output_tokens": 99,
    "total_tokens": 47066,
    "provider_total_tokens": 47066,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45647,
    "cache_write_input_tokens": 1319
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7834696529998837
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 40,
              "page": 43
            },
            "name": "read_document",
            "toolUseId": "tooluse_ddGccL67xZ7z5hUuj1lqTI",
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
        "inputTokens": 1319,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45647,
    "cacheReadInputTokens": 45647,
    "cacheWriteInputTokenCount": 1319,
    "cacheWriteInputTokens": 1319,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 47066
  },
  "metrics": {
    "latencyMs": 1109
  }
}
```

## API call 31

[Full submitted request](api_calls/031.request.json) · [Native provider response](api_calls/031.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 40,
            "page": 43
          },
          "name": "read_document",
          "toolUseId": "tooluse_ddGccL67xZ7z5hUuj1lqTI",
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
          "toolUseId": "tooluse_ddGccL67xZ7z5hUuj1lqTI",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 43,
                "total_lines": 20,
                "start_line": 1,
                "end_line": 20,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "43دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ":شطب فرع لشركة التوصية البسيطة"
                  },
                  {
                    "line": 8,
                    "text": ".موافقة الجهات المختصة على النشاط في حال تطلب النشاط ذلك"
                  },
                  {
                    "line": 9,
                    "text": "قرار الشركاء باإلجماع أو قرار صادر باألغلبية المنصوص عليها في عقد التأسيس."
                  },
                  {
                    "line": 10,
                    "text": "صور البطاقات الشخصية أو جواز السفر للشركاء ."
                  },
                  {
                    "line": 11,
                    "text": ")شطب المؤسسة الفردية حالتها (نشطة أو منتهية"
                  },
                  {
                    "line": 12,
                    "text": "يتطلب االتي:"
                  },
                  {
                    "line": 13,
                    "text": ".موافقة الجهة المختصة في حال تطلب النشاط على الشطب"
                  },
                  {
                    "line": 14,
                    "text": "ختم وزارة العمل أو قيد المنشأة في حال وجود رخصة تجارية سواءً كانت حالتها منتهية أو ملغاة،"
                  },
                  {
                    "line": 15,
                    "text": "موافقة الضرائب حسب الحالة."
                  },
                  {
                    "line": 16,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 17,
                    "text": "في حال لم يتم اصدار الرخصة التجارية يتم الشطب دون الحاجة إلى ختم وزارة العمل أو قيد المنشأة أو الضرائب."
                  },
                  {
                    "line": 18,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 19,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 20,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 48141,
    "output_tokens": 99,
    "total_tokens": 48240,
    "provider_total_tokens": 48240,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46966,
    "cache_write_input_tokens": 1174
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7130026120003095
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 44,
              "page": 44
            },
            "name": "read_document",
            "toolUseId": "tooluse_41vbA9aBiZdaQC0T8tvA5P",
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
        "inputTokens": 1174,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46966,
    "cacheReadInputTokens": 46966,
    "cacheWriteInputTokenCount": 1174,
    "cacheWriteInputTokens": 1174,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 48240
  },
  "metrics": {
    "latencyMs": 1198
  }
}
```

## API call 32

[Full submitted request](api_calls/032.request.json) · [Native provider response](api_calls/032.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 44,
            "page": 44
          },
          "name": "read_document",
          "toolUseId": "tooluse_41vbA9aBiZdaQC0T8tvA5P",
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
          "toolUseId": "tooluse_41vbA9aBiZdaQC0T8tvA5P",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 44,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "44دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "شطب شركة ذات مسؤولية محدودة (يملكها شخص واحد"
                  },
                  {
                    "line": 8,
                    "text": "أو أكثر من شخص)  في حال تم االنتهاء من تصفية الشركة"
                  },
                  {
                    "line": 9,
                    "text": "يتطلب االتي:"
                  },
                  {
                    "line": 10,
                    "text": "شطب شركة التضامن يتطلب االتي:"
                  },
                  {
                    "line": 11,
                    "text": ".موافقة الجهات المختصة على النشاط في حال تطلب األمر لذلك عند شطب السجل التجاري"
                  },
                  {
                    "line": 12,
                    "text": "نسخة من الحساب الختامي من المصفي بإنتهاء أعمال التصفية وعدم وجود التزامات أو ديون على الشركة على"
                  },
                  {
                    "line": 13,
                    "text": "سبيل المثال ال الحصر ( البنوك ، العمل ، الضرائب ) و موافقة المالك أو الشركاء باإلجماع أو قرار باألغلبية الالزمة"
                  },
                  {
                    "line": 14,
                    "text": "لذلك وفقاً لما هو منصوص عليه في وثيقة تأسيس الشركة على الحساب الختامي وشطب السجل."
                  },
                  {
                    "line": 15,
                    "text": "صور من البطاقة الشخصية سارية المفعول للمصفي ."
                  },
                  {
                    "line": 16,
                    "text": "صور البطاقة الشخصية أو جواز السفر للمالك أو الشركاء ."
                  },
                  {
                    "line": 17,
                    "text": "موافقة الهيئة العامة لشؤون القاصرين على شطب الشركة في حال كان المالك أو أحد الشركاء قاصر."
                  },
                  {
                    "line": 18,
                    "text": "موافقة الجهات المختصة على النشاط في حال تطلب األمر لذلك عند شطب السجل التجاري."
                  },
                  {
                    "line": 19,
                    "text": "نسخة من الحساب الختامي من المصفي بإنتهاء أعمال التصفية وعدم وجود التزامات أو ديون على الشركة على"
                  },
                  {
                    "line": 20,
                    "text": "سبيل المثال ال الحصر ( البنوك ، العمل ، الضرائب ) و موافقة الشركاء باإلجماع على الحساب الختامي."
                  },
                  {
                    "line": 21,
                    "text": "صور من البطاقة الشخصية سارية المفعول للمصفي ."
                  },
                  {
                    "line": 22,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 23,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 24,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 49610,
    "output_tokens": 123,
    "total_tokens": 49733,
    "provider_total_tokens": 49733,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48140,
    "cache_write_input_tokens": 1469
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0376000739997835
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لنقرأ صفحة التجديد (ص 47)."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 8,
              "page": 45
            },
            "name": "read_document",
            "toolUseId": "tooluse_ojWeOq1BbgYBdIF4oLMS1f",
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
        "inputTokens": 1469,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48140,
    "cacheReadInputTokens": 48140,
    "cacheWriteInputTokenCount": 1469,
    "cacheWriteInputTokens": 1469,
    "inputTokens": 1,
    "outputTokens": 123,
    "serverToolUsage": {},
    "totalTokens": 49733
  },
  "metrics": {
    "latencyMs": 1590
  }
}
```

### Model text, verbatim

الآن لنقرأ صفحة التجديد (ص 47).
## API call 33

[Full submitted request](api_calls/033.request.json) · [Native provider response](api_calls/033.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن لنقرأ صفحة التجديد (ص 47)."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 8,
            "page": 45
          },
          "name": "read_document",
          "toolUseId": "tooluse_ojWeOq1BbgYBdIF4oLMS1f",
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
          "toolUseId": "tooluse_ojWeOq1BbgYBdIF4oLMS1f",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 45,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 8,
                "next_line": 9,
                "lines": [
                  {
                    "line": 1,
                    "text": "45دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ":إجراءات الشطب لشركة التوصية البسيطة يتطلب االتي"
                  },
                  {
                    "line": 8,
                    "text": "إلغاء الرخصة التجارية:"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 50397,
    "output_tokens": 118,
    "total_tokens": 50515,
    "provider_total_tokens": 50515,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49609,
    "cache_write_input_tokens": 787
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6941402939996806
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
              "document_id": "QA-MOCI-PROCEDURES",
              "start_line": 9,
              "max_lines": 11,
              "page": 45
            },
            "name": "read_document",
            "toolUseId": "tooluse_fbKB4EuMz7P8xVp3vPQ4u1",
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
        "inputTokens": 787,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49609,
    "cacheReadInputTokens": 49609,
    "cacheWriteInputTokenCount": 787,
    "cacheWriteInputTokens": 787,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 50515
  },
  "metrics": {
    "latencyMs": 1257
  }
}
```

## API call 34

[Full submitted request](api_calls/034.request.json) · [Native provider response](api_calls/034.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "start_line": 9,
            "max_lines": 11,
            "page": 45
          },
          "name": "read_document",
          "toolUseId": "tooluse_fbKB4EuMz7P8xVp3vPQ4u1",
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
          "toolUseId": "tooluse_fbKB4EuMz7P8xVp3vPQ4u1",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 45,
                "total_lines": 19,
                "start_line": 9,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 9,
                    "text": "طلب شهادة بعدم ملكية سجل تجاري."
                  },
                  {
                    "line": 10,
                    "text": ".موافقة الجهات المختصة على النشاط في حال تطلب األمر لذلك عند شطب السجل التجاري"
                  },
                  {
                    "line": 11,
                    "text": "نسخة من الحساب الختامي من المصفي بإنتهاء أعمال التصفية وعدم وجود التزامات أو ديون على الشركة على"
                  },
                  {
                    "line": 12,
                    "text": "سبيل المثال ال الحصر ( البنوك ، العمل ، الضرائب ) و موافقة الشركاء باإلجماع على الحساب الختامي."
                  },
                  {
                    "line": 13,
                    "text": "صور من البطاقة الشخصية سارية المفعول للمصفي ."
                  },
                  {
                    "line": 14,
                    "text": "يتم تقديم طلب اإللغاء عن طريق النظام وال يوجد مرفقات."
                  },
                  {
                    "line": 15,
                    "text": "ادخال بيانات البطاقة الشخصية عن طريق النظام."
                  },
                  {
                    "line": 16,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 17,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 18,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 19,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 51349,
    "output_tokens": 99,
    "total_tokens": 51448,
    "provider_total_tokens": 51448,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50396,
    "cache_write_input_tokens": 952
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.7151607759997205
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 8,
              "page": 46
            },
            "name": "read_document",
            "toolUseId": "tooluse_0gcHn1LcEDVLMI1VhI40B0",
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
        "inputTokens": 952,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50396,
    "cacheReadInputTokens": 50396,
    "cacheWriteInputTokenCount": 952,
    "cacheWriteInputTokens": 952,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 51448
  },
  "metrics": {
    "latencyMs": 7224
  }
}
```

## API call 35

[Full submitted request](api_calls/035.request.json) · [Native provider response](api_calls/035.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 8,
            "page": 46
          },
          "name": "read_document",
          "toolUseId": "tooluse_0gcHn1LcEDVLMI1VhI40B0",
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
          "toolUseId": "tooluse_0gcHn1LcEDVLMI1VhI40B0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 46,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "46دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": "إجراءات تجديد"
                  },
                  {
                    "line": 8,
                    "text": "السجل التجاري والرخصة التجارية"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 52091,
    "output_tokens": 99,
    "total_tokens": 52190,
    "provider_total_tokens": 52190,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51348,
    "cache_write_input_tokens": 742
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6883213579999392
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 27,
              "page": 47
            },
            "name": "read_document",
            "toolUseId": "tooluse_tcmdQAqfIvib1PfkF1wgvY",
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
        "inputTokens": 742,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51348,
    "cacheReadInputTokens": 51348,
    "cacheWriteInputTokenCount": 742,
    "cacheWriteInputTokens": 742,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 52190
  },
  "metrics": {
    "latencyMs": 1154
  }
}
```

## API call 36

[Full submitted request](api_calls/036.request.json) · [Native provider response](api_calls/036.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 27,
            "page": 47
          },
          "name": "read_document",
          "toolUseId": "tooluse_tcmdQAqfIvib1PfkF1wgvY",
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
          "toolUseId": "tooluse_tcmdQAqfIvib1PfkF1wgvY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 47,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "47دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ":تجديد السجل التجاري للمؤسسة الفردية يتطلب االتي"
                  },
                  {
                    "line": 8,
                    "text": "موافقة الجهة في حال تطلب النشاط موافقة على تجديد السجل التجاري أو تحويلها للجهة المختصة"
                  },
                  {
                    "line": 9,
                    "text": "عن طريق النظام."
                  },
                  {
                    "line": 10,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 11,
                    "text": "يسمح بتجديد السجل لمدة خمس سنوات."
                  },
                  {
                    "line": 12,
                    "text": "مالحظة:"
                  },
                  {
                    "line": 13,
                    "text": "يسمح بتجديد السجل لمدة خمس سنوات."
                  },
                  {
                    "line": 14,
                    "text": ":تجديد السجل التجاري"
                  },
                  {
                    "line": 15,
                    "text": "•"
                  },
                  {
                    "line": 16,
                    "text": "شـــركة ذات مســـؤولية محــدودة"
                  },
                  {
                    "line": 17,
                    "text": "(يملكها شخص  واحد أو أكثر من شخص)"
                  },
                  {
                    "line": 18,
                    "text": "•"
                  },
                  {
                    "line": 19,
                    "text": "شركة تضامن"
                  },
                  {
                    "line": 20,
                    "text": "•"
                  },
                  {
                    "line": 21,
                    "text": "شركة التوصية البسيطة"
                  },
                  {
                    "line": 22,
                    "text": ".نموذج التصريح بالمستفيد الحقيقي الستكمال اإلجراءات"
                  },
                  {
                    "line": 23,
                    "text": "موافقة الجهات المختصة في حال تطلب النشاط موافقة على التجديد أو تحويلها للجهة المختصة"
                  },
                  {
                    "line": 24,
                    "text": "عن طريق النظام."
                  },
                  {
                    "line": 25,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 26,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 27,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 53299,
    "output_tokens": 99,
    "total_tokens": 53398,
    "provider_total_tokens": 53398,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52090,
    "cache_write_input_tokens": 1208
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5626137799999924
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
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 13,
              "page": 48
            },
            "name": "read_document",
            "toolUseId": "tooluse_IcDeA8wAbnwxNg81vQ8ube",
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
        "inputTokens": 1208,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52090,
    "cacheReadInputTokens": 52090,
    "cacheWriteInputTokenCount": 1208,
    "cacheWriteInputTokens": 1208,
    "inputTokens": 1,
    "outputTokens": 99,
    "serverToolUsage": {},
    "totalTokens": 53398
  },
  "metrics": {
    "latencyMs": 1109
  }
}
```

## API call 37

[Full submitted request](api_calls/037.request.json) · [Native provider response](api_calls/037.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 13,
            "page": 48
          },
          "name": "read_document",
          "toolUseId": "tooluse_IcDeA8wAbnwxNg81vQ8ube",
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
          "toolUseId": "tooluse_IcDeA8wAbnwxNg81vQ8ube",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 48,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "48دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 2,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 3,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 4,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 5,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 7,
                    "text": ":مالحظة"
                  },
                  {
                    "line": 8,
                    "text": "يسمح بتجديد السجل لمدة خمس سنوات."
                  },
                  {
                    "line": 9,
                    "text": ":تجديد الرخصة التجارية"
                  },
                  {
                    "line": 10,
                    "text": ")م وما فوق250( شهادة دفاع مدني في حال تطلب النشاط او المساحة"
                  },
                  {
                    "line": 11,
                    "text": "موافقة الجهات الخارجية للنشاط في حال تطلب ذلك."
                  },
                  {
                    "line": 12,
                    "text": "investor.sw.gov.qa"
                  },
                  {
                    "line": 13,
                    "text": "العودة للفهرس"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 54181,
    "output_tokens": 150,
    "total_tokens": 54331,
    "provider_total_tokens": 54331,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53298,
    "cache_write_input_tokens": 882
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2760884700001043
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي جميع المعلومات اللازمة. سأقرأ الصفحة 56 (الأحكام العامة) للتأكد."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-MOCI-PROCEDURES",
              "max_lines": 8,
              "page": 56
            },
            "name": "read_document",
            "toolUseId": "tooluse_qP97B2ABiumI73rrFRW6U7",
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
        "inputTokens": 882,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53298,
    "cacheReadInputTokens": 53298,
    "cacheWriteInputTokenCount": 882,
    "cacheWriteInputTokens": 882,
    "inputTokens": 1,
    "outputTokens": 150,
    "serverToolUsage": {},
    "totalTokens": 54331
  },
  "metrics": {
    "latencyMs": 1894
  }
}
```

### Model text, verbatim

الآن لدي جميع المعلومات اللازمة. سأقرأ الصفحة 56 (الأحكام العامة) للتأكد.
## API call 38

[Full submitted request](api_calls/038.request.json) · [Native provider response](api_calls/038.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن لدي جميع المعلومات اللازمة. سأقرأ الصفحة 56 (الأحكام العامة) للتأكد."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-MOCI-PROCEDURES",
            "max_lines": 8,
            "page": 56
          },
          "name": "read_document",
          "toolUseId": "tooluse_qP97B2ABiumI73rrFRW6U7",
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
          "toolUseId": "tooluse_qP97B2ABiumI73rrFRW6U7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOCI-PROCEDURES",
                  "title": "دليل إجراءات وزارة التجارة والصناعة",
                  "url": "https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T18:51:31.585012+00:00",
                  "sha256": "dc6021c1fef4148d21230b62f69e684d65acc6458cf4ddaaaff4ea6729a1ae1b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 56,
                  "page_line_counts": [
                    10,
                    25,
                    8,
                    52,
                    55,
                    35,
                    18,
                    22,
                    35,
                    8,
                    23,
                    21,
                    19,
                    23,
                    23,
                    33,
                    16,
                    23,
                    15,
                    7,
                    25,
                    18,
                    8,
                    25,
                    22,
                    16,
                    29,
                    15,
                    23,
                    31,
                    16,
                    24,
                    13,
                    19,
                    22,
                    20,
                    20,
                    26,
                    24,
                    19,
                    8,
                    25,
                    20,
                    24,
                    19,
                    8,
                    27,
                    13,
                    7,
                    28,
                    21,
                    26,
                    7,
                    19,
                    15,
                    8
                  ]
                },
                "page": 56,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الخـدمة متاحة على المـوقع"
                  },
                  {
                    "line": 2,
                    "text": "االلكتـروني للنـافذة الـواحدة"
                  },
                  {
                    "line": 3,
                    "text": "الخــــدمة متــاحة عــلى المـوقـع"
                  },
                  {
                    "line": 4,
                    "text": "االلكتـروني لوزارة التجارة والصناعة"
                  },
                  {
                    "line": 5,
                    "text": "دليل إجراءات وزارة التجارة والصناعة"
                  },
                  {
                    "line": 6,
                    "text": "2023 أبريل"
                  },
                  {
                    "line": 7,
                    "text": "www.moci.gov.qa"
                  },
                  {
                    "line": 8,
                    "text": "investor.sw.gov.qa"
                  }
                ],
                "extraction_method": "complete_native_pdf_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "PDF creation metadata is 2023-05-31; the URL directory 2026-06 is not an effective date. All 56 pages are exposed."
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
    "input_tokens": 54963,
    "output_tokens": 13736,
    "total_tokens": 68699,
    "provider_total_tokens": 68699,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54180,
    "cache_write_input_tokens": 782
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 115.27690515300037
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي جميع البيانات الكافية. سأحضّر الملفين وأحفظهما."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "qatar-cr-workflow-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"source\\\": \\\"دليل إجراءات وزارة التجارة والصناعة (QA-MOCI-PROCEDURES)\\\",\\n    \\\"document_url\\\": \\\"https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf\\\",\\n    \\\"portal\\\": \\\"investor.sw.gov.qa\\\",\\n    \\\"note\\\": \\\"لا يوجد نشاط أو موقع أو مساحة محددة — جميع الشروط الإشارية مُعلَّقة على بيانات المنشأة الفعلية\\\"\\n  },\\n\\n  \\\"construction_validity_years\\\": 1,\\n\\n  \\\"civil_defence_area_threshold\\\": 250,\\n\\n  \\\"stages\\\": [\\n    {\\n      \\\"id\\\": \\\"S0\\\",\\n      \\\"name\\\": \\\"تأسيس الكيان القانوني + اختيار الاسم التجاري\\\",\\n      \\\"description\\\": \\\"قبل أي رخصة يجب أن يكون الكيان القانوني مقيداً في السجل التجاري.\\\",\\n      \\\"sub_tasks\\\": [\\n        {\\n          \\\"id\\\": \\\"S0-A\\\",\\n          \\\"name\\\": \\\"اختيار الاسم التجاري\\\",\\n          \\\"mandatory_documents\\\": [],\\n          \\\"conditions\\\": [\\n            \\\"الاسم غير مسجل بنفس النشاط أو نشاط مشابه [QA-MOCI-PROCEDURES#p4:4-6]\\\",\\n            \\\"الاسم مقرون بغرض الشركة [QA-MOCI-PROCEDURES#p4:13-15]\\\",\\n            \\\"لا يتضمن أسماء الله الحسنى أو أسماء دول أو شعارات حكومية [QA-MOCI-PROCEDURES#p4:16-18]\\\",\\n            \\\"لا يطابق علامة تجارية محلية أو عالمية مسجلة [QA-MOCI-PROCEDURES#p4:22-28]\\\",\\n            \\\"لا يتضمن كلمة (قطر) أو (الوطنية) أو (العامة) إلا إذا كانت الحكومة شريكة [QA-MOCI-PROCEDURES#p5:39-43]\\\"\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-B\\\",\\n          \\\"name\\\": \\\"إجراءات التأسيس حسب الشكل القانوني\\\",\\n          \\\"variants\\\": [\\n            {\\n              \\\"entity_type\\\": \\\"مؤسسة فردية\\\",\\n              \\\"mandatory_documents\\\": [\\n                \\\"بطاقة شخصية قطرية أو بطاقة إقامة خليجية سارية [QA-MOCI-PROCEDURES#p11:15]\\\",\\n                \\\"توكيل + موافقة المخول بالتوقيع إن لم يكن المالك [QA-MOCI-PROCEDURES#p11:13-14]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"مقتصرة على القطريين والخليجيين [QA-MOCI-PROCEDURES#p11:9]\\\",\\n                \\\"عمر المالك 18 سنة أو أكثر [QA-MOCI-PROCEDURES#p11:11]\\\",\\n                \\\"لا أكثر من مؤسسة فردية واحدة للشخص [QA-MOCI-PROCEDURES#p11:9]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة ذات مسؤولية محدودة\\\",\\n              \\\"mandatory_documents\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p12:12]\\\",\\n                \\\"وثيقة تأسيس مصادق عليها من إدارة شؤون الشركات وموثقة من وزارة العدل [QA-MOCI-PROCEDURES#p12:18]\\\",\\n                \\\"صورة جواز سفر للشركاء الأجانب + ترجمة عربية [QA-MOCI-PROCEDURES#p12:16-17]\\\",\\n                \\\"موافقة المخول بالتوقيع إن كان غير المالك/الشركاء [QA-MOCI-PROCEDURES#p12:15]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"عدد الشركاء لا يزيد عن 50 [QA-MOCI-PROCEDURES#p12:8-9]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة تضامن\\\",\\n              \\\"mandatory_documents\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p13:11]\\\",\\n                \\\"عقد تأسيس مصادق عليه من إدارة شؤون الشركات وموثق من وزارة العدل [QA-MOCI-PROCEDURES#p13:16-17]\\\",\\n                \\\"جواز سفر للشركاء والمخولين بالتوقيع [QA-MOCI-PROCEDURES#p13:15]\\\"\\n              ],\\n              \\\"conditions\\\": []\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة توصية بسيطة\\\",\\n              \\\"mandatory_documents\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p14:16]\\\",\\n                \\\"عقد تأسيس موثق ومصادق عليه من إدارة شؤون الشركات وموثق من وزارة العدل [QA-MOCI-PROCEDURES#p14:21-22]\\\",\\n                \\\"جواز سفر للشركاء والمخولين بالتوقيع [QA-MOCI-PROCEDURES#p14:20]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"الشريك الموصي لا يُذكر اسمه في الاسم التجاري [QA-MOCI-PROCEDURES#p6:26]\\\",\\n                \\\"الشريك الموصي لا يتدخل في الإدارة [QA-MOCI-PROCEDURES#p14:12-13]\\\"\\n              ]\\n            }\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-C\\\",\\n          \\\"name\\\": \\\"الحصول على موافقة الجهة المختصة للنشاط (مشروطة)\\\",\\n          \\\"mandatory_documents_if_activity_requires\\\": [\\n            \\\"موافقة الجهة المختصة قبل التأسيس أو تحويلها عبر النظام [QA-MOCI-PROCEDURES#p11:18-19]\\\"\\n          ],\\n          \\\"conditions\\\": [\\n            \\\"يُطبَّق فقط إذا كان النشاط التجاري المختار يستوجب موافقة جهة خارجية\\\"\\n          ]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S1\\\",\\n      \\\"name\\\": \\\"المرحلة الأولى: إصدار رخصة تحت الإنشاء\\\",\\n      \\\"description\\\": \\\"رخصة مؤقتة لتهيئة موقع العمل دون حق مزاولة النشاط فعلياً. صالحة سنة ميلادية واحدة فقط غير قابلة للتجديد إلا باستثناء.\\\",\\n      \\\"validity\\\": \\\"سنة ميلادية واحدة [QA-MOCI-PROCEDURES#p54:6]\\\",\\n      \\\"renewable\\\": false,\\n      \\\"renewal_exception\\\": \\\"تجديد استثنائي بموافقة مدير الإدارة فقط في حال عدم استكمال النواقص [QA-MOCI-PROCEDURES#p54:6-7]\\\",\\n      \\\"exclusions\\\": [\\n        \\\"لا تُصدر للتصنيف (مكتب إداري – تجاري) [QA-MOCI-PROCEDURES#p54:4-5]\\\"\\n      ],\\n      \\\"scope_note\\\": \\\"ليست تصريحاً بمزاولة العمل؛ الغرض منها تسهيل تأسيس المواقع والحصول على موافقات خارجية وقيد المنشأة والموافقات العمالية وإدخال المواد الأولية [QA-MOCI-PROCEDURES#p54:10-12]\\\",\\n      \\\"address_note_required\\\": \\\"يُوضع في وصف العنوان: (رخصة قيد الإنشاء لمدة سنة من تاريخ الإصدار ولا يسمح بمزاولة النشاط لحين استكمال النواقص) [QA-MOCI-PROCEDURES#p54:17-18]\\\",\\n      \\\"mandatory_documents\\\": [\\n        {\\n          \\\"doc\\\": \\\"نموذج طلب ترخيص (رخصة تحت الإنشاء)\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:3]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:4]\\\",\\n          \\\"conditional\\\": false,\\n          \\\"alternatives\\\": [\\n            \\\"شهادة إتمام بناء\\\",\\n            \\\"رخصة بناء (عند عدم اكتمال البناء)\\\",\\n            \\\"عقد مع الدولة\\\"\\n          ]\\n        },\\n        {\\n          \\\"doc\\\": \\\"نموذج إقرار العلاقة الإيجارية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:5]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"صورة إثبات الشخصية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:6]\\\",\\n          \\\"conditional\\\": false\\n        }\\n      ],\\n      \\\"not_required_at_this_stage\\\": [\\n        \\\"الموافقات الخارجية على النشاط — تُؤجَّل إلى المرحلة الثانية [QA-MOCI-PROCEDURES#p54:8-9]\\\",\\n        \\\"شهادة الدفاع المدني — تُؤجَّل إلى المرحلة الثانية [QA-MOCI-PROCEDURES#p55:10]\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S2\\\",\\n      \\\"name\\\": \\\"المرحلة الثانية: إصدار الرخصة التجارية النهائية\\\",\\n      \\\"description\\\": \\\"بعد انتهاء مدة رخصة تحت الإنشاء (سنة ميلادية واحدة) أو قبلها عند اكتمال المستندات، يُتقدَّم بجميع المستندات اللازمة.\\\",\\n      \\\"trigger\\\": \\\"انتهاء مدة رخصة تحت الإنشاء أو استيفاء جميع المتطلبات قبل الانتهاء [QA-MOCI-PROCEDURES#p55:9]\\\",\\n      \\\"mandatory_documents\\\": [\\n        {\\n          \\\"doc\\\": \\\"إقرار علاقة إيجارية أو إيصال إيداع إيجار في لجنة فض المنازعات أو ما يفيد وجود نزاع قضائي\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة إتمام بناء\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:5]\\\",\\n          \\\"conditional\\\": false,\\n          \\\"exception_west_region\\\": \\\"يُستثنى مقدم الطلب في المناطق الخارجية التابعة للمنطقة الغربية من إتمام البناء إذا توفر خارطة/كروكي معتمد من البلدية أو سند ملكية موضح به محلات أو رقم مكرمة أميرية [QA-MOCI-PROCEDURES#p15:17]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"سند الملكية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:6-7]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"لا يُطلب إذا كان الموقّع على إقرار العلاقة الإيجارية مطابقاً لاسم مالك العقار في شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:7]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة الدفاع المدني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:8]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"تُطلب إذا اشترط النشاط ذلك أو كانت المساحة 250 متراً مربعاً أو أكثر [QA-MOCI-PROCEDURES#p15:8]\\\",\\n          \\\"mall_exception\\\": \\\"في حال الرخصة داخل مجمع تجاري يُكتفى بشهادة الدفاع المدني للمجمع عند الإصدار؛ أما التجديد فيتطلب شهادة باسم الشركة ذاتها [QA-MOCI-PROCEDURES#p15:14-15]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"صور البطاقات الشخصية لمالك العقار (لمطابقة التوقيع فقط — غير مشترط أن تكون سارية)\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:9-10]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"لوحة عنواني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:12]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"موافقات الجهات الخارجية على النشاط\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:11]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"تُطلب حسب طبيعة النشاط التجاري المختار\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"كروكي مصدق من البلدية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:13]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"فقط إذا كان تصنيف الموقع (كشك)\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"إقرار تخويل عقارات أو توكيل موثق من وزارة العدل أو تفويض كتابي من جميع الملاك\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"فقط إذا كان الإيجار من الباطن أو كان الموقّع وكيلاً\\\"\\n        }\\n      ],\\n      \\\"special_location_variants\\\": [\\n        {\\n          \\\"location_type\\\": \\\"فلل خدمية\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"تقرير مساحي للقسيمة من قسم المساحة في الفرع التابع للقسيمة [QA-MOCI-PROCEDURES#p16:10]\\\",\\n            \\\"موافقة الدفاع المدني [QA-MOCI-PROCEDURES#p16:12]\\\",\\n            \\\"موافقة المرور [QA-MOCI-PROCEDURES#p16:13]\\\",\\n            \\\"تعهد بالإخلاء عند شكوى الجار [QA-MOCI-PROCEDURES#p16:15]\\\"\\n          ],\\n          \\\"note\\\": \\\"لا تُطلب هذه الإجراءات للفلل الإدارية والتجارية [QA-MOCI-PROCEDURES#p16:28-29]\\\"\\n        },\\n        {\\n          \\\"location_type\\\": \\\"المناطق الصناعية (57)\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"موافقة من بلدية الصناعية (تنوب عن شهادة إتمام البناء) مع ذكر رقم السجل التجاري والنشاط [QA-MOCI-PROCEDURES#p50:10-11]\\\",\\n            \\\"نموذج إقرار العلاقة الإيجارية مختوم من بلدية الصناعية [QA-MOCI-PROCEDURES#p50:12]\\\",\\n            \\\"شهادة الدفاع المدني (للورش والمصانع) [QA-MOCI-PROCEDURES#p50:13]\\\"\\n          ]\\n        },\\n        {\\n          \\\"location_type\\\": \\\"المناطق اللوجستية (91)\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"نموذج إقرار العلاقة الإيجارية مختوم من (مناطق) [QA-MOCI-PROCEDURES#p51:9]\\\",\\n            \\\"شهادة إتمام البناء موضح فيها نوع النشاط [QA-MOCI-PROCEDURES#p51:10]\\\",\\n            \\\"شهادة الدفاع المدني (للورش والمصانع والمخازن) [QA-MOCI-PROCEDURES#p51:11]\\\"\\n          ]\\n        },\\n        {\\n          \\\"location_type\\\": \\\"المناطق السياحية (مشيرب، كتارا، اللؤلؤة، لوسيل، أسباير، المتحف الإسلامي، المكتب الهندسي)\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"شهادة إتمام بناء [QA-MOCI-PROCEDURES#p50:20]\\\",\\n            \\\"سند ملكية [QA-MOCI-PROCEDURES#p50:21]\\\",\\n            \\\"شهادة دفاع مدني إذا تطلب النشاط أو المساحة 250م أو أكثر [QA-MOCI-PROCEDURES#p50:22]\\\",\\n            \\\"إقرار علاقة إيجارية [QA-MOCI-PROCEDURES#p50:23]\\\"\\n          ],\\n          \\\"notes\\\": [\\n            \\\"المواقع التابعة للمكتب الهندسي: لا يوجد شهادة إتمام بناء ولا سند ملكية [QA-MOCI-PROCEDURES#p50:26]\\\",\\n            \\\"اللؤلؤة: خريطة مختومة من شركة المتحدة للتنمية بدلاً من سند الملكية [QA-MOCI-PROCEDURES#p50:27]\\\",\\n            \\\"الفنادق: كتاب من هيئة السياحة بالتصنيف + النظم الأمنية (وزارة الداخلية) [QA-MOCI-PROCEDURES#p50:24]\\\"\\n          ]\\n        },\\n        {\\n          \\\"location_type\\\": \\\"المنطقة الصناعية (81) — مصانع\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p51:15]\\\",\\n            \\\"إقرار علاقة إيجارية مختوم من وزارة التجارة والصناعة (قسم التنمية الصناعية) [QA-MOCI-PROCEDURES#p51:16]\\\",\\n            \\\"شهادة إتمام بناء للمصانع [QA-MOCI-PROCEDURES#p51:17]\\\",\\n            \\\"موافقة مبدئية من وزارة البيئة [QA-MOCI-PROCEDURES#p51:18]\\\",\\n            \\\"موافقة من التنمية الصناعية [QA-MOCI-PROCEDURES#p51:19]\\\"\\n          ]\\n        },\\n        {\\n          \\\"location_type\\\": \\\"منطقة مسيعيد الصناعية (92-93-94)\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"إقرار العلاقة الإيجارية مختوم من (مناطق) أو إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:20]\\\",\\n            \\\"شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p52:21]\\\",\\n            \\\"شهادة إتمام البناء أو موافقة من إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:22]\\\",\\n            \\\"موافقة مبدئية من وزارة البيئة للمصانع [QA-MOCI-PROCEDURES#p52:23]\\\",\\n            \\\"موافقة من التنمية الصناعية [QA-MOCI-PROCEDURES#p52:24]\\\"\\n          ]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S3\\\",\\n      \\\"name\\\": \\\"تجديد السجل التجاري والرخصة التجارية\\\",\\n      \\\"description\\\": \\\"تجديد دوري بعد صدور الرخصة النهائية.\\\",\\n      \\\"max_renewal_years\\\": 5,\\n      \\\"renewal_note\\\": \\\"يُسمح بتجديد السجل لمدة خمس سنوات [QA-MOCI-PROCEDURES#p47:11-13]\\\",\\n      \\\"mandatory_documents_by_entity\\\": [\\n        {\\n          \\\"entity_type\\\": \\\"مؤسسة فردية\\\",\\n          \\\"documents\\\": [\\n            {\\n              \\\"doc\\\": \\\"موافقة الجهة المختصة إذا اشترط النشاط ذلك (أو تحويلها عبر النظام)\\\",\\n              \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:8-9]\\\",\\n              \\\"conditional\\\": true\\n            }\\n          ]\\n        },\\n        {\\n          \\\"entity_type\\\": \\\"شركة ذ.م.م / تضامن / توصية بسيطة\\\",\\n          \\\"documents\\\": [\\n            {\\n              \\\"doc\\\": \\\"نموذج التصريح بالمستفيد الحقيقي\\\",\\n              \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:22]\\\",\\n              \\\"conditional\\\": false\\n            },\\n            {\\n              \\\"doc\\\": \\\"موافقة الجهات المختصة إذا اشترط النشاط ذلك (أو تحويلها عبر النظام)\\\",\\n              \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:23-24]\\\",\\n              \\\"conditional\\\": true\\n            }\\n          ]\\n        }\\n      ],\\n      \\\"licence_renewal_documents\\\": [\\n        {\\n          \\\"doc\\\": \\\"شهادة الدفاع المدني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:10]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط أو كانت المساحة 250م أو أكثر\\\",\\n          \\\"mall_note\\\": \\\"عند التجديد يُطلب الدفاع المدني باسم الشركة المراد تجديد رخصتها حتى لو كانت داخل مجمع تجاري [QA-MOCI-PROCEDURES#p15:15]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"موافقات الجهات الخارجية للنشاط\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:11]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط ذلك\\\"\\n        }\\n      ]\\n    }\\n  ],\\n\\n  \\\"decisions\\\": [\\n    {\\n      \\\"id\\\": \\\"D1\\\",\\n      \\\"question\\\": \\\"هل الوثيقة المتاحة للموقع شهادة إتمام بناء أم رخصة بناء أم عقد مع الدولة؟\\\",\\n      \\\"context\\\": \\\"المرحلة الأولى (رخصة تحت الإنشاء)\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"شهادة إتمام بناء متوفرة\\\", \\\"outcome\\\": \\\"تُرفق في المرحلة الأولى\\\"},\\n        {\\\"condition\\\": \\\"رخصة بناء فقط (البناء لم يكتمل بعد)\\\", \\\"outcome\\\": \\\"تُرفق في المرحلة الأولى؛ ثم تُرفق شهادة إتمام البناء في المرحلة الثانية [QA-MOCI-PROCEDURES#p55:4,11]\\\"},\\n        {\\\"condition\\\": \\\"عقد مع الدولة\\\", \\\"outcome\\\": \\\"يكفي في المرحلة الأولى\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D2\\\",\\n      \\\"question\\\": \\\"هل المساحة 250 متراً مربعاً أو أكثر؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية والتجديد\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"المساحة أقل من 250م²\\\", \\\"outcome\\\": \\\"شهادة الدفاع المدني غير مطلوبة ما لم يشترطها النشاط\\\"},\\n        {\\\"condition\\\": \\\"المساحة 250م² أو أكثر\\\", \\\"outcome\\\": \\\"شهادة الدفاع المدني مطلوبة [QA-MOCI-PROCEDURES#p15:8]\\\"},\\n        {\\\"condition\\\": \\\"غير محدد\\\", \\\"outcome\\\": \\\"يبقى هذا القرار معلقاً حتى تحديد المساحة\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D3\\\",\\n      \\\"question\\\": \\\"هل الموقع داخل مجمع تجاري؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية (إصدار) مقابل التجديد\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"نعم — عند الإصدار\\\", \\\"outcome\\\": \\\"يُكتفى بشهادة الدفاع المدني للمجمع [QA-MOCI-PROCEDURES#p15:14]\\\"},\\n        {\\\"condition\\\": \\\"نعم — عند التجديد\\\", \\\"outcome\\\": \\\"يُطلب الدفاع المدني باسم الشركة ذاتها [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n        {\\\"condition\\\": \\\"لا\\\", \\\"outcome\\\": \\\"تطبق القاعدة العامة (حسب النشاط والمساحة)\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D4\\\",\\n      \\\"question\\\": \\\"هل الموقع في المنطقة الغربية الخارجية؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية — اشتراط شهادة إتمام البناء\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"نعم + توفر خارطة/كروكي معتمد من البلدية أو سند ملكية موضح به محلات أو رقم مكرمة أميرية\\\", \\\"outcome\\\": \\\"يُستثنى من اشتراط شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:17]\\\"},\\n        {\\\"condition\\\": \\\"لا أو لا تتوفر الشروط البديلة\\\", \\\"outcome\\\": \\\"شهادة إتمام البناء مطلوبة\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D5\\\",\\n      \\\"question\\\": \\\"هل النشاط يتطلب موافقات جهات خارجية؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية والتجديد\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"نعم\\\", \\\"outcome\\\": \\\"تُرفق موافقات الجهات قبل التأسيس أو تُحوَّل عبر النظام [QA-MOCI-PROCEDURES#p15:11]\\\"},\\n        {\\\"condition\\\": \\\"لا\\\", \\\"outcome\\\": \\\"لا يُطلب إرفاق موافقات خارجية\\\"},\\n        {\\\"condition\\\": \\\"غير محدد (النشاط لم يُحدد)\\\", \\\"outcome\\\": \\\"يبقى هذا القرار معلقاً\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D6\\\",\\n      \\\"question\\\": \\\"هل تصنيف الموقع كشك؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"نعم\\\", \\\"outcome\\\": \\\"يُرفق كروكي مصدق من البلدية [QA-MOCI-PROCEDURES#p15:13]\\\"},\\n        {\\\"condition\\\": \\\"لا\\\", \\\"outcome\\\": \\\"لا يُطلب الكروكي\\\"},\\n        {\\\"condition\\\": \\\"غير محدد\\\", \\\"outcome\\\": \\\"يبقى معلقاً\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D7\\\",\\n      \\\"question\\\": \\\"هل مدة رخصة تحت الإنشاء انتهت دون اكتمال المستندات؟\\\",\\n      \\\"context\\\": \\\"الانتقال من المرحلة الأولى إلى الثانية\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"اكتملت المستندات قبل انتهاء السنة\\\", \\\"outcome\\\": \\\"يُتقدَّم للرخصة النهائية فوراً\\\"},\\n        {\\\"condition\\\": \\\"لم تكتمل والسنة انتهت\\\", \\\"outcome\\\": \\\"لا يجوز التجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7]\\\"},\\n        {\\\"condition\\\": \\\"التصنيف مكتب إداري أو تجاري\\\", \\\"outcome\\\": \\\"رخصة تحت الإنشاء غير متاحة أصلاً [QA-MOCI-PROCEDURES#p54:4-5]\\\"}\\n      ]\\n    }\\n  ],\\n\\n  \\\"unknown_inputs\\\": [\\n    {\\n      \\\"id\\\": \\\"U1\\\",\\n      \\\"field\\\": \\\"نوع النشاط التجاري\\\",\\n      \\\"impact\\\": [\\n        \\\"تحديد ما إذا كانت موافقات جهات خارجية مطلوبة (D5)\\\",\\n        \\\"تحديد ما إذا كانت شهادة الدفاع المدني مطلوبة بصرف النظر عن المساحة (D2)\\\",\\n        \\\"تحديد الشكل القانوني المناسب\\\",\\n        \\\"تحديد استثناء تصنيف (مكتب إداري — تجاري) من رخصة تحت الإنشاء\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U2\\\",\\n      \\\"field\\\": \\\"موقع المنشأة\\\",\\n      \\\"impact\\\": [\\n        \\\"تحديد المنطقة: عادية / سياحية / صناعية / لوجستية / مجمع تجاري / فلة خدمية / منطقة غربية خارجية\\\",\\n        \\\"تحديد نوع المستندات الإضافية المطلوبة (S2 — special_location_variants)\\\",\\n        \\\"تحديد جهة ختم إقرار العلاقة الإيجارية\\\",\\n        \\\"تطبيق استثناء شهادة إتمام البناء للمنطقة الغربية (D4)\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U3\\\",\\n      \\\"field\\\": \\\"مساحة الموقع بالمتر المربع\\\",\\n      \\\"impact\\\": [\\n        \\\"تفعيل اشتراط شهادة الدفاع المدني عند 250م² أو أكثر (D2)\\\",\\n        \\\"ينطبق على الإصدار والتجديد\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U4\\\",\\n      \\\"field\\\": \\\"الشكل القانوني للكيان\\\",\\n      \\\"impact\\\": [\\n        \\\"تحديد مستندات التأسيس المطلوبة (S0-B)\\\",\\n        \\\"تحديد متطلبات التجديد (S3 — التصريح بالمستفيد الحقيقي للشركات دون المؤسسة الفردية)\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U5\\\",\\n      \\\"field\\\": \\\"تصنيف الموقع (كشك / محل / مصنع / مكتب / مجمع...)\\\",\\n      \\\"impact\\\": [\\n        \\\"اشتراط كروكي مصدق من البلدية للكشك (D6)\\\",\\n        \\\"استثناء الفلل الخدمية من جزء من الإجراءات\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U6\\\",\\n      \\\"field\\\": \\\"جنسية الشركاء / ملكية الأجانب\\\",\\n      \\\"impact\\\": [\\n        \\\"المؤسسة الفردية مقتصرة على القطريين والخليجيين [QA-MOCI-PROCEDURES#p11:9]\\\",\\n        \\\"الشركاء الأجانب يحتاجون جواز سفر موثقاً من سفارة قطر وترجمة عربية [QA-MOCI-PROCEDURES#p12:16-17]\\\"\\n      ]\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة خطة الترخيص التجاري في قطر\\n## (تحت الإنشاء ← الرخصة النهائية ← التجديد)\\n\\n**المصدر الوحيد:** دليل إجراءات وزارة التجارة والصناعة (QA-MOCI-PROCEDURES)، أبريل 2023  \\n**البوابة الإلكترونية:** investor.sw.gov.qa | www.moci.gov.qa  \\n**تحذير:** تاريخ الإنشاء في بيانات PDF هو 31 مايو 2023؛ مجلد URL يشير إلى 2026-06 لكنه ليس تاريخ سريان مؤكداً. المراجعة البشرية المستقلة لبعض الصفحات لا تزال معلقة.\\n\\n---\\n\\n## 1. تبرير بنية المراحل الثلاث\\n\\n### المرحلة S0 — تأسيس الكيان + الاسم التجاري\\nيُستنتج من الدليل أن وجود سجل تجاري شرط مسبق لأي رخصة، إذ تُحدد إجراءات كل نوع من أنواع الشركات والمؤسسات ضمن قسم «إصدار السجل التجاري والرخصة التجارية» (ص 10–16). كذلك تستوجب إجراءات التأسيس الالتزام بتعميم الأسماء التجارية [QA-MOCI-PROCEDURES#p11:17] قبل أي خطوة لاحقة.\\n\\n### المرحلة S1 — رخصة تحت الإنشاء\\nيُصرّح الدليل صراحةً: «بهدف تطوير سير العمل ودعم الاستثمار وتيسيراً على المستثمرين» [QA-MOCI-PROCEDURES#p54:3] تُصدر رخصة تحت الإنشاء لجميع الأنشطة ماعدا تصنيف «مكتب إداري – تجاري» [QA-MOCI-PROCEDURES#p54:4-5]. مدتها سنة ميلادية واحدة فقط [QA-MOCI-PROCEDURES#p54:6]، وهي **ليست تصريحاً بمزاولة العمل** [QA-MOCI-PROCEDURES#p54:10]. مستنداتها محصورة في: نموذج الطلب + وثيقة موقعية (شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة) + إقرار إيجاري + إثبات شخصية [QA-MOCI-PROCEDURES#p55:3-6]. لا تُشترط موافقات خارجية في هذه المرحلة [QA-MOCI-PROCEDURES#p54:8-9] ولا شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p55:10].\\n\\n### المرحلة S2 — الرخصة النهائية\\nتُقدَّم بعد انتهاء مدة رخصة تحت الإنشاء (أو عند اكتمال المستندات قبلها) [QA-MOCI-PROCEDURES#p55:9]. تستوجب مجموعة أوسع من المستندات تتضمن المستندات العقارية الكاملة (إقرار إيجاري + شهادة إتمام بناء + سند ملكية بشروط) ومستندات السلامة (الدفاع المدني بشروط) والموافقات الخارجية (بشروط) [QA-MOCI-PROCEDURES#p15:3-17].\\n\\n### المرحلة S3 — التجديد\\nيُجيز الدليل التجديد حتى 5 سنوات [QA-MOCI-PROCEDURES#p47:11-13]. مستنداته أخف من الإصدار: الدفاع المدني (بشروط) والموافقات الخارجية (بشروط) [QA-MOCI-PROCEDURES#p48:9-11]، مع إضافة التصريح بالمستفيد الحقيقي للشركات (دون المؤسسات الفردية) [QA-MOCI-PROCEDURES#p47:22].\\n\\n---\\n\\n## 2. متى تسمح الوثائق بالانتقال\\n\\n| الانتقال | شرط الانتقال الصريح في الدليل |\\n|---|---|\\n| S0 → S1 | اكتمال تأسيس السجل التجاري + توفر وثيقة موقعية (شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة) [QA-MOCI-PROCEDURES#p55:4] |\\n| S1 → S2 | انتهاء السنة الميلادية **أو** اكتمال جميع مستندات الرخصة النهائية قبل انتهائها [QA-MOCI-PROCEDURES#p55:9] |\\n| S2 → S3 | بدء دورة التجديد الدورية بعد صدور الرخصة النهائية |\\n\\n**الحالة الاستثنائية:** إذا انتهت السنة ولم تكتمل المستندات، لا يجوز التجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7].\\n\\n---\\n\\n## 3. الحالات الشرطية المؤثرة في مستندات الموقع\\n\\n### 3-أ. شهادة الدفاع المدني\\nتُطلب في المرحلتين S2 وS3 بشرطين مستقلين أي منهما كافٍ:\\n- النشاط يستوجبها بطبيعته [QA-MOCI-PROCEDURES#p15:8]\\n- المساحة 250م² أو أكثر [QA-MOCI-PROCEDURES#p15:8]\\n\\n**استثناء الإصدار في المجمعات التجارية:** تكفي شهادة الدفاع المدني للمجمع عند **الإصدار** فقط [QA-MOCI-PROCEDURES#p15:14].\\n**قاعدة التجديد في المجمعات التجارية:** عند **التجديد** يُطلب الدفاع المدني باسم الشركة ذاتها [QA-MOCI-PROCEDURES#p15:15] — تمييز صريح وجوهري.\\n\\n### 3-ب. سند الملكية\\nيُطلب في الأصل [QA-MOCI-PROCEDURES#p15:6]، لكنه **يسقط** إذا كان الموقّع في إقرار العلاقة الإيجارية مطابقاً لاسم مالك العقار في شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:7].\\n\\n### 3-ج. شهادة إتمام البناء — استثناء المنطقة الغربية\\nيُستثنى من هذا الاشتراط في المناطق الخارجية التابعة للمنطقة الغربية إذا توفر بديل (خارطة/كروكي معتمد من البلدية أو سند ملكية موضح به محلات أو رقم مكرمة أميرية) [QA-MOCI-PROCEDURES#p15:17].\\n\\n### 3-د. الكروكي المصدق من البلدية\\nيُطلب فقط إذا كان تصنيف الموقع «كشك» [QA-MOCI-PROCEDURES#p15:13].\\n\\n### 3-هـ. التخويل العقاري\\nيُطلب عند الإيجار من الباطن أو حين يكون الموقّع وكيلاً وليس المالك مباشرةً [QA-MOCI-PROCEDURES#p15:3-4].\\n\\n### 3-و. المناطق الخاصة\\nلكل منطقة (صناعية/سياحية/لوجستية) بدائل ومستندات خاصة موثقة في S2 — special_location_variants. يُشكّل هذا أهم نقطة يتوقف فيها تحديد المستندات على الموقع الجغرافي الفعلي (U2).\\n\\n---\\n\\n## 4. المسائل الغير محسومة (unknown_inputs)\\n\\nالمسائل التالية **لا يمكن حسمها بدون بيانات من المستثمر** لأنها لم تُحدَّد:\\n\\n1. **نوع النشاط (U1):** يحدد مئات من قرارات الشرط (الموافقات الخارجية، الدفاع المدني بطبيعة النشاط، استثناء المكتب الإداري/التجاري من S1). الدليل لا يُعدّد الأنشطة التي تستوجب موافقات — هذا مصدر خارجي عن الدليل.\\n\\n2. **الموقع الجغرافي (U2):** يحدد أياً من سبعة أنماط موقعية سارية (المناطق العادية، السياحية، الصناعية 57 و81، اللوجستية 91، المجمع التجاري، الفلل الخدمية، المنطقة الغربية). **لا يمكن تحديد حزمة مستندات الموقع بدون هذه المعلومة.**\\n\\n3. **المساحة (U3):** تُفعّل حد 250م² لشهادة الدفاع المدني [QA-MOCI-PROCEDURES#p15:8]. غير معلومة → يبقى قرار D2 معلقاً.\\n\\n4. **الشكل القانوني (U4):** يحدد مستندات التأسيس في S0 ومتطلب التصريح بالمستفيد الحقيقي في S3.\\n\\n5. **تصنيف الموقع كشك/غيره (U5):** يُفعّل اشتراط الكروكي [QA-MOCI-PROCEDURES#p15:13].\\n\\n6. **جنسية الشركاء (U6):** المؤسسة الفردية للقطريين والخليجيين فقط [QA-MOCI-PROCEDURES#p11:9]؛ الشركاء الأجانب يحتاجون وثائق موثقة إضافية [QA-MOCI-PROCEDURES#p12:16-17].\\n\\n---\\n\\n## 5. ما يبقى خارج الدليل\\n\\n- **الرسوم:** الدليل لا يذكر رسوماً محددة.\\n- **مدة الإصدار الفعلية:** لم تُحدَّد مدد معالجة الطلبات.\\n- **قائمة الأنشطة المقيدة:** الدليل يشير إلى «موافقة الجهة المختصة» دون تحديد الأنشطة المعنية في جدول شامل.\\n- **معيار الانتقال في منتصف مدة S1:** الدليل يقول «بعد انتهاء المدة» لكنه يفهم منه إمكانية التقديم للرخصة النهائية فور اكتمال المستندات [QA-MOCI-PROCEDURES#p55:9]، غير أن الصياغة غير قاطعة تماماً.\\n- **الحالة الفعلية عند الاستخدام:** تاريخ الاسترداد نوفمبر 2026 لكن لا يوجد تأكيد على أن النسخة المتاحة هي الأحدث؛ يُنصح بالتحقق من investor.sw.gov.qa قبل تقديم أي طلب.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_9dNUPiRPbVAq519PuTxx96",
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
        "inputTokens": 782,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54180,
    "cacheReadInputTokens": 54180,
    "cacheWriteInputTokenCount": 782,
    "cacheWriteInputTokens": 782,
    "inputTokens": 1,
    "outputTokens": 13736,
    "serverToolUsage": {},
    "totalTokens": 68699
  },
  "metrics": {
    "latencyMs": 114699
  }
}
```

### Model text, verbatim

الآن لدي جميع البيانات الكافية. سأحضّر الملفين وأحفظهما.
## API call 39

[Full submitted request](api_calls/039.request.json) · [Native provider response](api_calls/039.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "الآن لدي جميع البيانات الكافية. سأحضّر الملفين وأحفظهما."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "qatar-cr-workflow-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"source\\\": \\\"دليل إجراءات وزارة التجارة والصناعة (QA-MOCI-PROCEDURES)\\\",\\n    \\\"document_url\\\": \\\"https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf\\\",\\n    \\\"portal\\\": \\\"investor.sw.gov.qa\\\",\\n    \\\"note\\\": \\\"لا يوجد نشاط أو موقع أو مساحة محددة — جميع الشروط الإشارية مُعلَّقة على بيانات المنشأة الفعلية\\\"\\n  },\\n\\n  \\\"construction_validity_years\\\": 1,\\n\\n  \\\"civil_defence_area_threshold\\\": 250,\\n\\n  \\\"stages\\\": [\\n    {\\n      \\\"id\\\": \\\"S0\\\",\\n      \\\"name\\\": \\\"تأسيس الكيان القانوني + اختيار الاسم التجاري\\\",\\n      \\\"description\\\": \\\"قبل أي رخصة يجب أن يكون الكيان القانوني مقيداً في السجل التجاري.\\\",\\n      \\\"sub_tasks\\\": [\\n        {\\n          \\\"id\\\": \\\"S0-A\\\",\\n          \\\"name\\\": \\\"اختيار الاسم التجاري\\\",\\n          \\\"mandatory_documents\\\": [],\\n          \\\"conditions\\\": [\\n            \\\"الاسم غير مسجل بنفس النشاط أو نشاط مشابه [QA-MOCI-PROCEDURES#p4:4-6]\\\",\\n            \\\"الاسم مقرون بغرض الشركة [QA-MOCI-PROCEDURES#p4:13-15]\\\",\\n            \\\"لا يتضمن أسماء الله الحسنى أو أسماء دول أو شعارات حكومية [QA-MOCI-PROCEDURES#p4:16-18]\\\",\\n            \\\"لا يطابق علامة تجارية محلية أو عالمية مسجلة [QA-MOCI-PROCEDURES#p4:22-28]\\\",\\n            \\\"لا يتضمن كلمة (قطر) أو (الوطنية) أو (العامة) إلا إذا كانت الحكومة شريكة [QA-MOCI-PROCEDURES#p5:39-43]\\\"\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-B\\\",\\n          \\\"name\\\": \\\"إجراءات التأسيس حسب الشكل القانوني\\\",\\n          \\\"variants\\\": [\\n            {\\n              \\\"entity_type\\\": \\\"مؤسسة فردية\\\",\\n              \\\"mandatory_documents\\\": [\\n                \\\"بطاقة شخصية قطرية أو بطاقة إقامة خليجية سارية [QA-MOCI-PROCEDURES#p11:15]\\\",\\n                \\\"توكيل + موافقة المخول بالتوقيع إن لم يكن المالك [QA-MOCI-PROCEDURES#p11:13-14]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"مقتصرة على القطريين والخليجيين [QA-MOCI-PROCEDURES#p11:9]\\\",\\n                \\\"عمر المالك 18 سنة أو أكثر [QA-MOCI-PROCEDURES#p11:11]\\\",\\n                \\\"لا أكثر من مؤسسة فردية واحدة للشخص [QA-MOCI-PROCEDURES#p11:9]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة ذات مسؤولية محدودة\\\",\\n              \\\"mandatory_documents\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p12:12]\\\",\\n                \\\"وثيقة تأسيس مصادق عليها من إدارة شؤون الشركات وموثقة من وزارة العدل [QA-MOCI-PROCEDURES#p12:18]\\\",\\n                \\\"صورة جواز سفر للشركاء الأجانب + ترجمة عربية [QA-MOCI-PROCEDURES#p12:16-17]\\\",\\n                \\\"موافقة المخول بالتوقيع إن كان غير المالك/الشركاء [QA-MOCI-PROCEDURES#p12:15]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"عدد الشركاء لا يزيد عن 50 [QA-MOCI-PROCEDURES#p12:8-9]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة تضامن\\\",\\n              \\\"mandatory_documents\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p13:11]\\\",\\n                \\\"عقد تأسيس مصادق عليه من إدارة شؤون الشركات وموثق من وزارة العدل [QA-MOCI-PROCEDURES#p13:16-17]\\\",\\n                \\\"جواز سفر للشركاء والمخولين بالتوقيع [QA-MOCI-PROCEDURES#p13:15]\\\"\\n              ],\\n              \\\"conditions\\\": []\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة توصية بسيطة\\\",\\n              \\\"mandatory_documents\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p14:16]\\\",\\n                \\\"عقد تأسيس موثق ومصادق عليه من إدارة شؤون الشركات وموثق من وزارة العدل [QA-MOCI-PROCEDURES#p14:21-22]\\\",\\n                \\\"جواز سفر للشركاء والمخولين بالتوقيع [QA-MOCI-PROCEDURES#p14:20]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"الشريك الموصي لا يُذكر اسمه في الاسم التجاري [QA-MOCI-PROCEDURES#p6:26]\\\",\\n                \\\"الشريك الموصي لا يتدخل في الإدارة [QA-MOCI-PROCEDURES#p14:12-13]\\\"\\n              ]\\n            }\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-C\\\",\\n          \\\"name\\\": \\\"الحصول على موافقة الجهة المختصة للنشاط (مشروطة)\\\",\\n          \\\"mandatory_documents_if_activity_requires\\\": [\\n            \\\"موافقة الجهة المختصة قبل التأسيس أو تحويلها عبر النظام [QA-MOCI-PROCEDURES#p11:18-19]\\\"\\n          ],\\n          \\\"conditions\\\": [\\n            \\\"يُطبَّق فقط إذا كان النشاط التجاري المختار يستوجب موافقة جهة خارجية\\\"\\n          ]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S1\\\",\\n      \\\"name\\\": \\\"المرحلة الأولى: إصدار رخصة تحت الإنشاء\\\",\\n      \\\"description\\\": \\\"رخصة مؤقتة لتهيئة موقع العمل دون حق مزاولة النشاط فعلياً. صالحة سنة ميلادية واحدة فقط غير قابلة للتجديد إلا باستثناء.\\\",\\n      \\\"validity\\\": \\\"سنة ميلادية واحدة [QA-MOCI-PROCEDURES#p54:6]\\\",\\n      \\\"renewable\\\": false,\\n      \\\"renewal_exception\\\": \\\"تجديد استثنائي بموافقة مدير الإدارة فقط في حال عدم استكمال النواقص [QA-MOCI-PROCEDURES#p54:6-7]\\\",\\n      \\\"exclusions\\\": [\\n        \\\"لا تُصدر للتصنيف (مكتب إداري – تجاري) [QA-MOCI-PROCEDURES#p54:4-5]\\\"\\n      ],\\n      \\\"scope_note\\\": \\\"ليست تصريحاً بمزاولة العمل؛ الغرض منها تسهيل تأسيس المواقع والحصول على موافقات خارجية وقيد المنشأة والموافقات العمالية وإدخال المواد الأولية [QA-MOCI-PROCEDURES#p54:10-12]\\\",\\n      \\\"address_note_required\\\": \\\"يُوضع في وصف العنوان: (رخصة قيد الإنشاء لمدة سنة من تاريخ الإصدار ولا يسمح بمزاولة النشاط لحين استكمال النواقص) [QA-MOCI-PROCEDURES#p54:17-18]\\\",\\n      \\\"mandatory_documents\\\": [\\n        {\\n          \\\"doc\\\": \\\"نموذج طلب ترخيص (رخصة تحت الإنشاء)\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:3]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:4]\\\",\\n          \\\"conditional\\\": false,\\n          \\\"alternatives\\\": [\\n            \\\"شهادة إتمام بناء\\\",\\n            \\\"رخصة بناء (عند عدم اكتمال البناء)\\\",\\n            \\\"عقد مع الدولة\\\"\\n          ]\\n        },\\n        {\\n          \\\"doc\\\": \\\"نموذج إقرار العلاقة الإيجارية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:5]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"صورة إثبات الشخصية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:6]\\\",\\n          \\\"conditional\\\": false\\n        }\\n      ],\\n      \\\"not_required_at_this_stage\\\": [\\n        \\\"الموافقات الخارجية على النشاط — تُؤجَّل إلى المرحلة الثانية [QA-MOCI-PROCEDURES#p54:8-9]\\\",\\n        \\\"شهادة الدفاع المدني — تُؤجَّل إلى المرحلة الثانية [QA-MOCI-PROCEDURES#p55:10]\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S2\\\",\\n      \\\"name\\\": \\\"المرحلة الثانية: إصدار الرخصة التجارية النهائية\\\",\\n      \\\"description\\\": \\\"بعد انتهاء مدة رخصة تحت الإنشاء (سنة ميلادية واحدة) أو قبلها عند اكتمال المستندات، يُتقدَّم بجميع المستندات اللازمة.\\\",\\n      \\\"trigger\\\": \\\"انتهاء مدة رخصة تحت الإنشاء أو استيفاء جميع المتطلبات قبل الانتهاء [QA-MOCI-PROCEDURES#p55:9]\\\",\\n      \\\"mandatory_documents\\\": [\\n        {\\n          \\\"doc\\\": \\\"إقرار علاقة إيجارية أو إيصال إيداع إيجار في لجنة فض المنازعات أو ما يفيد وجود نزاع قضائي\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة إتمام بناء\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:5]\\\",\\n          \\\"conditional\\\": false,\\n          \\\"exception_west_region\\\": \\\"يُستثنى مقدم الطلب في المناطق الخارجية التابعة للمنطقة الغربية من إتمام البناء إذا توفر خارطة/كروكي معتمد من البلدية أو سند ملكية موضح به محلات أو رقم مكرمة أميرية [QA-MOCI-PROCEDURES#p15:17]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"سند الملكية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:6-7]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"لا يُطلب إذا كان الموقّع على إقرار العلاقة الإيجارية مطابقاً لاسم مالك العقار في شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:7]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة الدفاع المدني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:8]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"تُطلب إذا اشترط النشاط ذلك أو كانت المساحة 250 متراً مربعاً أو أكثر [QA-MOCI-PROCEDURES#p15:8]\\\",\\n          \\\"mall_exception\\\": \\\"في حال الرخصة داخل مجمع تجاري يُكتفى بشهادة الدفاع المدني للمجمع عند الإصدار؛ أما التجديد فيتطلب شهادة باسم الشركة ذاتها [QA-MOCI-PROCEDURES#p15:14-15]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"صور البطاقات الشخصية لمالك العقار (لمطابقة التوقيع فقط — غير مشترط أن تكون سارية)\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:9-10]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"لوحة عنواني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:12]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"موافقات الجهات الخارجية على النشاط\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:11]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"تُطلب حسب طبيعة النشاط التجاري المختار\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"كروكي مصدق من البلدية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:13]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"فقط إذا كان تصنيف الموقع (كشك)\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"إقرار تخويل عقارات أو توكيل موثق من وزارة العدل أو تفويض كتابي من جميع الملاك\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"فقط إذا كان الإيجار من الباطن أو كان الموقّع وكيلاً\\\"\\n        }\\n      ],\\n      \\\"special_location_variants\\\": [\\n        {\\n          \\\"location_type\\\": \\\"فلل خدمية\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"تقرير مساحي للقسيمة من قسم المساحة في الفرع التابع للقسيمة [QA-MOCI-PROCEDURES#p16:10]\\\",\\n            \\\"موافقة الدفاع المدني [QA-MOCI-PROCEDURES#p16:12]\\\",\\n            \\\"موافقة المرور [QA-MOCI-PROCEDURES#p16:13]\\\",\\n            \\\"تعهد بالإخلاء عند شكوى الجار [QA-MOCI-PROCEDURES#p16:15]\\\"\\n          ],\\n          \\\"note\\\": \\\"لا تُطلب هذه الإجراءات للفلل الإدارية والتجارية [QA-MOCI-PROCEDURES#p16:28-29]\\\"\\n        },\\n        {\\n          \\\"location_type\\\": \\\"المناطق الصناعية (57)\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"موافقة من بلدية الصناعية (تنوب عن شهادة إتمام البناء) مع ذكر رقم السجل التجاري والنشاط [QA-MOCI-PROCEDURES#p50:10-11]\\\",\\n            \\\"نموذج إقرار العلاقة الإيجارية مختوم من بلدية الصناعية [QA-MOCI-PROCEDURES#p50:12]\\\",\\n            \\\"شهادة الدفاع المدني (للورش والمصانع) [QA-MOCI-PROCEDURES#p50:13]\\\"\\n          ]\\n        },\\n        {\\n          \\\"location_type\\\": \\\"المناطق اللوجستية (91)\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"نموذج إقرار العلاقة الإيجارية مختوم من (مناطق) [QA-MOCI-PROCEDURES#p51:9]\\\",\\n            \\\"شهادة إتمام البناء موضح فيها نوع النشاط [QA-MOCI-PROCEDURES#p51:10]\\\",\\n            \\\"شهادة الدفاع المدني (للورش والمصانع والمخازن) [QA-MOCI-PROCEDURES#p51:11]\\\"\\n          ]\\n        },\\n        {\\n          \\\"location_type\\\": \\\"المناطق السياحية (مشيرب، كتارا، اللؤلؤة، لوسيل، أسباير، المتحف الإسلامي، المكتب الهندسي)\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"شهادة إتمام بناء [QA-MOCI-PROCEDURES#p50:20]\\\",\\n            \\\"سند ملكية [QA-MOCI-PROCEDURES#p50:21]\\\",\\n            \\\"شهادة دفاع مدني إذا تطلب النشاط أو المساحة 250م أو أكثر [QA-MOCI-PROCEDURES#p50:22]\\\",\\n            \\\"إقرار علاقة إيجارية [QA-MOCI-PROCEDURES#p50:23]\\\"\\n          ],\\n          \\\"notes\\\": [\\n            \\\"المواقع التابعة للمكتب الهندسي: لا يوجد شهادة إتمام بناء ولا سند ملكية [QA-MOCI-PROCEDURES#p50:26]\\\",\\n            \\\"اللؤلؤة: خريطة مختومة من شركة المتحدة للتنمية بدلاً من سند الملكية [QA-MOCI-PROCEDURES#p50:27]\\\",\\n            \\\"الفنادق: كتاب من هيئة السياحة بالتصنيف + النظم الأمنية (وزارة الداخلية) [QA-MOCI-PROCEDURES#p50:24]\\\"\\n          ]\\n        },\\n        {\\n          \\\"location_type\\\": \\\"المنطقة الصناعية (81) — مصانع\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p51:15]\\\",\\n            \\\"إقرار علاقة إيجارية مختوم من وزارة التجارة والصناعة (قسم التنمية الصناعية) [QA-MOCI-PROCEDURES#p51:16]\\\",\\n            \\\"شهادة إتمام بناء للمصانع [QA-MOCI-PROCEDURES#p51:17]\\\",\\n            \\\"موافقة مبدئية من وزارة البيئة [QA-MOCI-PROCEDURES#p51:18]\\\",\\n            \\\"موافقة من التنمية الصناعية [QA-MOCI-PROCEDURES#p51:19]\\\"\\n          ]\\n        },\\n        {\\n          \\\"location_type\\\": \\\"منطقة مسيعيد الصناعية (92-93-94)\\\",\\n          \\\"additional_docs\\\": [\\n            \\\"إقرار العلاقة الإيجارية مختوم من (مناطق) أو إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:20]\\\",\\n            \\\"شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p52:21]\\\",\\n            \\\"شهادة إتمام البناء أو موافقة من إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:22]\\\",\\n            \\\"موافقة مبدئية من وزارة البيئة للمصانع [QA-MOCI-PROCEDURES#p52:23]\\\",\\n            \\\"موافقة من التنمية الصناعية [QA-MOCI-PROCEDURES#p52:24]\\\"\\n          ]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S3\\\",\\n      \\\"name\\\": \\\"تجديد السجل التجاري والرخصة التجارية\\\",\\n      \\\"description\\\": \\\"تجديد دوري بعد صدور الرخصة النهائية.\\\",\\n      \\\"max_renewal_years\\\": 5,\\n      \\\"renewal_note\\\": \\\"يُسمح بتجديد السجل لمدة خمس سنوات [QA-MOCI-PROCEDURES#p47:11-13]\\\",\\n      \\\"mandatory_documents_by_entity\\\": [\\n        {\\n          \\\"entity_type\\\": \\\"مؤسسة فردية\\\",\\n          \\\"documents\\\": [\\n            {\\n              \\\"doc\\\": \\\"موافقة الجهة المختصة إذا اشترط النشاط ذلك (أو تحويلها عبر النظام)\\\",\\n              \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:8-9]\\\",\\n              \\\"conditional\\\": true\\n            }\\n          ]\\n        },\\n        {\\n          \\\"entity_type\\\": \\\"شركة ذ.م.م / تضامن / توصية بسيطة\\\",\\n          \\\"documents\\\": [\\n            {\\n              \\\"doc\\\": \\\"نموذج التصريح بالمستفيد الحقيقي\\\",\\n              \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:22]\\\",\\n              \\\"conditional\\\": false\\n            },\\n            {\\n              \\\"doc\\\": \\\"موافقة الجهات المختصة إذا اشترط النشاط ذلك (أو تحويلها عبر النظام)\\\",\\n              \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:23-24]\\\",\\n              \\\"conditional\\\": true\\n            }\\n          ]\\n        }\\n      ],\\n      \\\"licence_renewal_documents\\\": [\\n        {\\n          \\\"doc\\\": \\\"شهادة الدفاع المدني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:10]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط أو كانت المساحة 250م أو أكثر\\\",\\n          \\\"mall_note\\\": \\\"عند التجديد يُطلب الدفاع المدني باسم الشركة المراد تجديد رخصتها حتى لو كانت داخل مجمع تجاري [QA-MOCI-PROCEDURES#p15:15]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"موافقات الجهات الخارجية للنشاط\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:11]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط ذلك\\\"\\n        }\\n      ]\\n    }\\n  ],\\n\\n  \\\"decisions\\\": [\\n    {\\n      \\\"id\\\": \\\"D1\\\",\\n      \\\"question\\\": \\\"هل الوثيقة المتاحة للموقع شهادة إتمام بناء أم رخصة بناء أم عقد مع الدولة؟\\\",\\n      \\\"context\\\": \\\"المرحلة الأولى (رخصة تحت الإنشاء)\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"شهادة إتمام بناء متوفرة\\\", \\\"outcome\\\": \\\"تُرفق في المرحلة الأولى\\\"},\\n        {\\\"condition\\\": \\\"رخصة بناء فقط (البناء لم يكتمل بعد)\\\", \\\"outcome\\\": \\\"تُرفق في المرحلة الأولى؛ ثم تُرفق شهادة إتمام البناء في المرحلة الثانية [QA-MOCI-PROCEDURES#p55:4,11]\\\"},\\n        {\\\"condition\\\": \\\"عقد مع الدولة\\\", \\\"outcome\\\": \\\"يكفي في المرحلة الأولى\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D2\\\",\\n      \\\"question\\\": \\\"هل المساحة 250 متراً مربعاً أو أكثر؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية والتجديد\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"المساحة أقل من 250م²\\\", \\\"outcome\\\": \\\"شهادة الدفاع المدني غير مطلوبة ما لم يشترطها النشاط\\\"},\\n        {\\\"condition\\\": \\\"المساحة 250م² أو أكثر\\\", \\\"outcome\\\": \\\"شهادة الدفاع المدني مطلوبة [QA-MOCI-PROCEDURES#p15:8]\\\"},\\n        {\\\"condition\\\": \\\"غير محدد\\\", \\\"outcome\\\": \\\"يبقى هذا القرار معلقاً حتى تحديد المساحة\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D3\\\",\\n      \\\"question\\\": \\\"هل الموقع داخل مجمع تجاري؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية (إصدار) مقابل التجديد\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"نعم — عند الإصدار\\\", \\\"outcome\\\": \\\"يُكتفى بشهادة الدفاع المدني للمجمع [QA-MOCI-PROCEDURES#p15:14]\\\"},\\n        {\\\"condition\\\": \\\"نعم — عند التجديد\\\", \\\"outcome\\\": \\\"يُطلب الدفاع المدني باسم الشركة ذاتها [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n        {\\\"condition\\\": \\\"لا\\\", \\\"outcome\\\": \\\"تطبق القاعدة العامة (حسب النشاط والمساحة)\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D4\\\",\\n      \\\"question\\\": \\\"هل الموقع في المنطقة الغربية الخارجية؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية — اشتراط شهادة إتمام البناء\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"نعم + توفر خارطة/كروكي معتمد من البلدية أو سند ملكية موضح به محلات أو رقم مكرمة أميرية\\\", \\\"outcome\\\": \\\"يُستثنى من اشتراط شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:17]\\\"},\\n        {\\\"condition\\\": \\\"لا أو لا تتوفر الشروط البديلة\\\", \\\"outcome\\\": \\\"شهادة إتمام البناء مطلوبة\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D5\\\",\\n      \\\"question\\\": \\\"هل النشاط يتطلب موافقات جهات خارجية؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية والتجديد\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"نعم\\\", \\\"outcome\\\": \\\"تُرفق موافقات الجهات قبل التأسيس أو تُحوَّل عبر النظام [QA-MOCI-PROCEDURES#p15:11]\\\"},\\n        {\\\"condition\\\": \\\"لا\\\", \\\"outcome\\\": \\\"لا يُطلب إرفاق موافقات خارجية\\\"},\\n        {\\\"condition\\\": \\\"غير محدد (النشاط لم يُحدد)\\\", \\\"outcome\\\": \\\"يبقى هذا القرار معلقاً\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D6\\\",\\n      \\\"question\\\": \\\"هل تصنيف الموقع كشك؟\\\",\\n      \\\"context\\\": \\\"المرحلة الثانية\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"نعم\\\", \\\"outcome\\\": \\\"يُرفق كروكي مصدق من البلدية [QA-MOCI-PROCEDURES#p15:13]\\\"},\\n        {\\\"condition\\\": \\\"لا\\\", \\\"outcome\\\": \\\"لا يُطلب الكروكي\\\"},\\n        {\\\"condition\\\": \\\"غير محدد\\\", \\\"outcome\\\": \\\"يبقى معلقاً\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D7\\\",\\n      \\\"question\\\": \\\"هل مدة رخصة تحت الإنشاء انتهت دون اكتمال المستندات؟\\\",\\n      \\\"context\\\": \\\"الانتقال من المرحلة الأولى إلى الثانية\\\",\\n      \\\"branches\\\": [\\n        {\\\"condition\\\": \\\"اكتملت المستندات قبل انتهاء السنة\\\", \\\"outcome\\\": \\\"يُتقدَّم للرخصة النهائية فوراً\\\"},\\n        {\\\"condition\\\": \\\"لم تكتمل والسنة انتهت\\\", \\\"outcome\\\": \\\"لا يجوز التجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7]\\\"},\\n        {\\\"condition\\\": \\\"التصنيف مكتب إداري أو تجاري\\\", \\\"outcome\\\": \\\"رخصة تحت الإنشاء غير متاحة أصلاً [QA-MOCI-PROCEDURES#p54:4-5]\\\"}\\n      ]\\n    }\\n  ],\\n\\n  \\\"unknown_inputs\\\": [\\n    {\\n      \\\"id\\\": \\\"U1\\\",\\n      \\\"field\\\": \\\"نوع النشاط التجاري\\\",\\n      \\\"impact\\\": [\\n        \\\"تحديد ما إذا كانت موافقات جهات خارجية مطلوبة (D5)\\\",\\n        \\\"تحديد ما إذا كانت شهادة الدفاع المدني مطلوبة بصرف النظر عن المساحة (D2)\\\",\\n        \\\"تحديد الشكل القانوني المناسب\\\",\\n        \\\"تحديد استثناء تصنيف (مكتب إداري — تجاري) من رخصة تحت الإنشاء\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U2\\\",\\n      \\\"field\\\": \\\"موقع المنشأة\\\",\\n      \\\"impact\\\": [\\n        \\\"تحديد المنطقة: عادية / سياحية / صناعية / لوجستية / مجمع تجاري / فلة خدمية / منطقة غربية خارجية\\\",\\n        \\\"تحديد نوع المستندات الإضافية المطلوبة (S2 — special_location_variants)\\\",\\n        \\\"تحديد جهة ختم إقرار العلاقة الإيجارية\\\",\\n        \\\"تطبيق استثناء شهادة إتمام البناء للمنطقة الغربية (D4)\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U3\\\",\\n      \\\"field\\\": \\\"مساحة الموقع بالمتر المربع\\\",\\n      \\\"impact\\\": [\\n        \\\"تفعيل اشتراط شهادة الدفاع المدني عند 250م² أو أكثر (D2)\\\",\\n        \\\"ينطبق على الإصدار والتجديد\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U4\\\",\\n      \\\"field\\\": \\\"الشكل القانوني للكيان\\\",\\n      \\\"impact\\\": [\\n        \\\"تحديد مستندات التأسيس المطلوبة (S0-B)\\\",\\n        \\\"تحديد متطلبات التجديد (S3 — التصريح بالمستفيد الحقيقي للشركات دون المؤسسة الفردية)\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U5\\\",\\n      \\\"field\\\": \\\"تصنيف الموقع (كشك / محل / مصنع / مكتب / مجمع...)\\\",\\n      \\\"impact\\\": [\\n        \\\"اشتراط كروكي مصدق من البلدية للكشك (D6)\\\",\\n        \\\"استثناء الفلل الخدمية من جزء من الإجراءات\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U6\\\",\\n      \\\"field\\\": \\\"جنسية الشركاء / ملكية الأجانب\\\",\\n      \\\"impact\\\": [\\n        \\\"المؤسسة الفردية مقتصرة على القطريين والخليجيين [QA-MOCI-PROCEDURES#p11:9]\\\",\\n        \\\"الشركاء الأجانب يحتاجون جواز سفر موثقاً من سفارة قطر وترجمة عربية [QA-MOCI-PROCEDURES#p12:16-17]\\\"\\n      ]\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة خطة الترخيص التجاري في قطر\\n## (تحت الإنشاء ← الرخصة النهائية ← التجديد)\\n\\n**المصدر الوحيد:** دليل إجراءات وزارة التجارة والصناعة (QA-MOCI-PROCEDURES)، أبريل 2023  \\n**البوابة الإلكترونية:** investor.sw.gov.qa | www.moci.gov.qa  \\n**تحذير:** تاريخ الإنشاء في بيانات PDF هو 31 مايو 2023؛ مجلد URL يشير إلى 2026-06 لكنه ليس تاريخ سريان مؤكداً. المراجعة البشرية المستقلة لبعض الصفحات لا تزال معلقة.\\n\\n---\\n\\n## 1. تبرير بنية المراحل الثلاث\\n\\n### المرحلة S0 — تأسيس الكيان + الاسم التجاري\\nيُستنتج من الدليل أن وجود سجل تجاري شرط مسبق لأي رخصة، إذ تُحدد إجراءات كل نوع من أنواع الشركات والمؤسسات ضمن قسم «إصدار السجل التجاري والرخصة التجارية» (ص 10–16). كذلك تستوجب إجراءات التأسيس الالتزام بتعميم الأسماء التجارية [QA-MOCI-PROCEDURES#p11:17] قبل أي خطوة لاحقة.\\n\\n### المرحلة S1 — رخصة تحت الإنشاء\\nيُصرّح الدليل صراحةً: «بهدف تطوير سير العمل ودعم الاستثمار وتيسيراً على المستثمرين» [QA-MOCI-PROCEDURES#p54:3] تُصدر رخصة تحت الإنشاء لجميع الأنشطة ماعدا تصنيف «مكتب إداري – تجاري» [QA-MOCI-PROCEDURES#p54:4-5]. مدتها سنة ميلادية واحدة فقط [QA-MOCI-PROCEDURES#p54:6]، وهي **ليست تصريحاً بمزاولة العمل** [QA-MOCI-PROCEDURES#p54:10]. مستنداتها محصورة في: نموذج الطلب + وثيقة موقعية (شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة) + إقرار إيجاري + إثبات شخصية [QA-MOCI-PROCEDURES#p55:3-6]. لا تُشترط موافقات خارجية في هذه المرحلة [QA-MOCI-PROCEDURES#p54:8-9] ولا شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p55:10].\\n\\n### المرحلة S2 — الرخصة النهائية\\nتُقدَّم بعد انتهاء مدة رخصة تحت الإنشاء (أو عند اكتمال المستندات قبلها) [QA-MOCI-PROCEDURES#p55:9]. تستوجب مجموعة أوسع من المستندات تتضمن المستندات العقارية الكاملة (إقرار إيجاري + شهادة إتمام بناء + سند ملكية بشروط) ومستندات السلامة (الدفاع المدني بشروط) والموافقات الخارجية (بشروط) [QA-MOCI-PROCEDURES#p15:3-17].\\n\\n### المرحلة S3 — التجديد\\nيُجيز الدليل التجديد حتى 5 سنوات [QA-MOCI-PROCEDURES#p47:11-13]. مستنداته أخف من الإصدار: الدفاع المدني (بشروط) والموافقات الخارجية (بشروط) [QA-MOCI-PROCEDURES#p48:9-11]، مع إضافة التصريح بالمستفيد الحقيقي للشركات (دون المؤسسات الفردية) [QA-MOCI-PROCEDURES#p47:22].\\n\\n---\\n\\n## 2. متى تسمح الوثائق بالانتقال\\n\\n| الانتقال | شرط الانتقال الصريح في الدليل |\\n|---|---|\\n| S0 → S1 | اكتمال تأسيس السجل التجاري + توفر وثيقة موقعية (شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة) [QA-MOCI-PROCEDURES#p55:4] |\\n| S1 → S2 | انتهاء السنة الميلادية **أو** اكتمال جميع مستندات الرخصة النهائية قبل انتهائها [QA-MOCI-PROCEDURES#p55:9] |\\n| S2 → S3 | بدء دورة التجديد الدورية بعد صدور الرخصة النهائية |\\n\\n**الحالة الاستثنائية:** إذا انتهت السنة ولم تكتمل المستندات، لا يجوز التجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7].\\n\\n---\\n\\n## 3. الحالات الشرطية المؤثرة في مستندات الموقع\\n\\n### 3-أ. شهادة الدفاع المدني\\nتُطلب في المرحلتين S2 وS3 بشرطين مستقلين أي منهما كافٍ:\\n- النشاط يستوجبها بطبيعته [QA-MOCI-PROCEDURES#p15:8]\\n- المساحة 250م² أو أكثر [QA-MOCI-PROCEDURES#p15:8]\\n\\n**استثناء الإصدار في المجمعات التجارية:** تكفي شهادة الدفاع المدني للمجمع عند **الإصدار** فقط [QA-MOCI-PROCEDURES#p15:14].\\n**قاعدة التجديد في المجمعات التجارية:** عند **التجديد** يُطلب الدفاع المدني باسم الشركة ذاتها [QA-MOCI-PROCEDURES#p15:15] — تمييز صريح وجوهري.\\n\\n### 3-ب. سند الملكية\\nيُطلب في الأصل [QA-MOCI-PROCEDURES#p15:6]، لكنه **يسقط** إذا كان الموقّع في إقرار العلاقة الإيجارية مطابقاً لاسم مالك العقار في شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:7].\\n\\n### 3-ج. شهادة إتمام البناء — استثناء المنطقة الغربية\\nيُستثنى من هذا الاشتراط في المناطق الخارجية التابعة للمنطقة الغربية إذا توفر بديل (خارطة/كروكي معتمد من البلدية أو سند ملكية موضح به محلات أو رقم مكرمة أميرية) [QA-MOCI-PROCEDURES#p15:17].\\n\\n### 3-د. الكروكي المصدق من البلدية\\nيُطلب فقط إذا كان تصنيف الموقع «كشك» [QA-MOCI-PROCEDURES#p15:13].\\n\\n### 3-هـ. التخويل العقاري\\nيُطلب عند الإيجار من الباطن أو حين يكون الموقّع وكيلاً وليس المالك مباشرةً [QA-MOCI-PROCEDURES#p15:3-4].\\n\\n### 3-و. المناطق الخاصة\\nلكل منطقة (صناعية/سياحية/لوجستية) بدائل ومستندات خاصة موثقة في S2 — special_location_variants. يُشكّل هذا أهم نقطة يتوقف فيها تحديد المستندات على الموقع الجغرافي الفعلي (U2).\\n\\n---\\n\\n## 4. المسائل الغير محسومة (unknown_inputs)\\n\\nالمسائل التالية **لا يمكن حسمها بدون بيانات من المستثمر** لأنها لم تُحدَّد:\\n\\n1. **نوع النشاط (U1):** يحدد مئات من قرارات الشرط (الموافقات الخارجية، الدفاع المدني بطبيعة النشاط، استثناء المكتب الإداري/التجاري من S1). الدليل لا يُعدّد الأنشطة التي تستوجب موافقات — هذا مصدر خارجي عن الدليل.\\n\\n2. **الموقع الجغرافي (U2):** يحدد أياً من سبعة أنماط موقعية سارية (المناطق العادية، السياحية، الصناعية 57 و81، اللوجستية 91، المجمع التجاري، الفلل الخدمية، المنطقة الغربية). **لا يمكن تحديد حزمة مستندات الموقع بدون هذه المعلومة.**\\n\\n3. **المساحة (U3):** تُفعّل حد 250م² لشهادة الدفاع المدني [QA-MOCI-PROCEDURES#p15:8]. غير معلومة → يبقى قرار D2 معلقاً.\\n\\n4. **الشكل القانوني (U4):** يحدد مستندات التأسيس في S0 ومتطلب التصريح بالمستفيد الحقيقي في S3.\\n\\n5. **تصنيف الموقع كشك/غيره (U5):** يُفعّل اشتراط الكروكي [QA-MOCI-PROCEDURES#p15:13].\\n\\n6. **جنسية الشركاء (U6):** المؤسسة الفردية للقطريين والخليجيين فقط [QA-MOCI-PROCEDURES#p11:9]؛ الشركاء الأجانب يحتاجون وثائق موثقة إضافية [QA-MOCI-PROCEDURES#p12:16-17].\\n\\n---\\n\\n## 5. ما يبقى خارج الدليل\\n\\n- **الرسوم:** الدليل لا يذكر رسوماً محددة.\\n- **مدة الإصدار الفعلية:** لم تُحدَّد مدد معالجة الطلبات.\\n- **قائمة الأنشطة المقيدة:** الدليل يشير إلى «موافقة الجهة المختصة» دون تحديد الأنشطة المعنية في جدول شامل.\\n- **معيار الانتقال في منتصف مدة S1:** الدليل يقول «بعد انتهاء المدة» لكنه يفهم منه إمكانية التقديم للرخصة النهائية فور اكتمال المستندات [QA-MOCI-PROCEDURES#p55:9]، غير أن الصياغة غير قاطعة تماماً.\\n- **الحالة الفعلية عند الاستخدام:** تاريخ الاسترداد نوفمبر 2026 لكن لا يوجد تأكيد على أن النسخة المتاحة هي الأحدث؛ يُنصح بالتحقق من investor.sw.gov.qa قبل تقديم أي طلب.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_9dNUPiRPbVAq519PuTxx96",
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
          "toolUseId": "tooluse_9dNUPiRPbVAq519PuTxx96",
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
  "number": 39,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 68754,
    "output_tokens": 78,
    "total_tokens": 68832,
    "provider_total_tokens": 68832,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54962,
    "cache_write_input_tokens": 13791
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.28525928199997
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من حجم المحتوى وأقلّصه إن لزم، ثم أحاول مجدداً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_lVCJip1in8zB2oevnSnKau",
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
        "inputTokens": 13791,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54962,
    "cacheReadInputTokens": 54962,
    "cacheWriteInputTokenCount": 13791,
    "cacheWriteInputTokens": 13791,
    "inputTokens": 1,
    "outputTokens": 78,
    "serverToolUsage": {},
    "totalTokens": 68832
  },
  "metrics": {
    "latencyMs": 1707
  }
}
```

### Model text, verbatim

سأتحقق من حجم المحتوى وأقلّصه إن لزم، ثم أحاول مجدداً.
## API call 40

[Full submitted request](api_calls/040.request.json) · [Native provider response](api_calls/040.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "سأتحقق من حجم المحتوى وأقلّصه إن لزم، ثم أحاول مجدداً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_lVCJip1in8zB2oevnSnKau",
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
          "toolUseId": "tooluse_lVCJip1in8zB2oevnSnKau",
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
  "number": 40,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 68860,
    "output_tokens": 10712,
    "total_tokens": 79572,
    "provider_total_tokens": 79572,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 68753,
    "cache_write_input_tokens": 106
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 88.33841506699991
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في حجم النص. سأقسّم الملف JSON إلى نسخة أكثر إحكاماً."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "qatar-cr-workflow-v2",
              "texts": "[\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"source\\\": \\\"QA-MOCI-PROCEDURES\\\",\\n    \\\"note\\\": \\\"لا نشاط ولا موقع ولا مساحة محددة — الشروط معلقة على بيانات المنشأة الفعلية\\\"\\n  },\\n  \\\"construction_validity_years\\\": 1,\\n  \\\"civil_defence_area_threshold\\\": 250,\\n  \\\"stages\\\": [\\n    {\\n      \\\"id\\\": \\\"S0\\\",\\n      \\\"name\\\": \\\"تأسيس الكيان القانوني والاسم التجاري\\\",\\n      \\\"sub_tasks\\\": [\\n        {\\n          \\\"id\\\": \\\"S0-A\\\",\\n          \\\"name\\\": \\\"اختيار الاسم التجاري\\\",\\n          \\\"rules\\\": [\\n            \\\"غير مسجل بنفس النشاط أو مشابه [QA-MOCI-PROCEDURES#p4:4-6]\\\",\\n            \\\"مقرون بغرض الشركة [QA-MOCI-PROCEDURES#p4:13-15]\\\",\\n            \\\"لا يتضمن أسماء الله أو دول أو شعارات حكومية [QA-MOCI-PROCEDURES#p4:16-18]\\\",\\n            \\\"لا يطابق علامة تجارية مسجلة [QA-MOCI-PROCEDURES#p4:22-28]\\\",\\n            \\\"كلمة (قطر/الوطنية/العامة) محظورة إلا إن كانت الحكومة شريكة [QA-MOCI-PROCEDURES#p5:39-43]\\\"\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-B\\\",\\n          \\\"name\\\": \\\"التأسيس حسب الشكل القانوني\\\",\\n          \\\"variants\\\": [\\n            {\\n              \\\"entity_type\\\": \\\"مؤسسة فردية\\\",\\n              \\\"docs\\\": [\\n                \\\"بطاقة شخصية قطرية أو إقامة خليجية [QA-MOCI-PROCEDURES#p11:15]\\\",\\n                \\\"توكيل + موافقة المخول إن لم يكن المالك [QA-MOCI-PROCEDURES#p11:13-14]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"قطريون وخليجيون فقط [QA-MOCI-PROCEDURES#p11:9]\\\",\\n                \\\"عمر 18 سنة أو أكثر [QA-MOCI-PROCEDURES#p11:11]\\\",\\n                \\\"مؤسسة فردية واحدة للشخص [QA-MOCI-PROCEDURES#p11:9]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة ذات مسؤولية محدودة\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p12:12]\\\",\\n                \\\"وثيقة تأسيس مصادق عليها + موثقة وزارة العدل [QA-MOCI-PROCEDURES#p12:18]\\\",\\n                \\\"جواز سفر الشركاء الأجانب + ترجمة عربية موثقة [QA-MOCI-PROCEDURES#p12:16-17]\\\",\\n                \\\"موافقة المخول بالتوقيع إن كان غير الشركاء [QA-MOCI-PROCEDURES#p12:15]\\\"\\n              ],\\n              \\\"conditions\\\": [\\\"لا يزيد عدد الشركاء عن 50 [QA-MOCI-PROCEDURES#p12:8-9]\\\"]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة تضامن\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p13:11]\\\",\\n                \\\"عقد تأسيس مصادق + موثق وزارة العدل [QA-MOCI-PROCEDURES#p13:16-17]\\\",\\n                \\\"جواز سفر للشركاء والمخولين [QA-MOCI-PROCEDURES#p13:15]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة توصية بسيطة\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p14:16]\\\",\\n                \\\"عقد تأسيس موثق + مصادق + موثق وزارة العدل [QA-MOCI-PROCEDURES#p14:21-22]\\\",\\n                \\\"جواز سفر للشركاء والمخولين [QA-MOCI-PROCEDURES#p14:20]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"الشريك الموصي لا يُذكر في الاسم [QA-MOCI-PROCEDURES#p6:26]\\\",\\n                \\\"الشريك الموصي لا يتدخل في الإدارة [QA-MOCI-PROCEDURES#p14:12-13]\\\"\\n              ]\\n            }\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-C\\\",\\n          \\\"name\\\": \\\"موافقة الجهة المختصة للنشاط (مشروطة)\\\",\\n          \\\"condition\\\": \\\"إذا كان النشاط يستوجب موافقة خارجية\\\",\\n          \\\"docs_if_required\\\": [\\\"موافقة الجهة قبل التأسيس أو تحويلها عبر النظام [QA-MOCI-PROCEDURES#p11:18-19]\\\"]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S1\\\",\\n      \\\"name\\\": \\\"رخصة تحت الإنشاء — المرحلة الأولى\\\",\\n      \\\"validity_years\\\": 1,\\n      \\\"renewable\\\": false,\\n      \\\"renewal_exception\\\": \\\"بموافقة مدير الإدارة فقط عند عدم اكتمال النواقص [QA-MOCI-PROCEDURES#p54:6-7]\\\",\\n      \\\"exclusions\\\": [\\\"لا تصدر لتصنيف مكتب إداري أو تجاري [QA-MOCI-PROCEDURES#p54:4-5]\\\"],\\n      \\\"scope_note\\\": \\\"ليست تصريحاً بمزاولة العمل؛ مهلة لتأسيس الموقع والحصول على الموافقات [QA-MOCI-PROCEDURES#p54:10-12]\\\",\\n      \\\"address_annotation\\\": \\\"رخصة قيد الإنشاء لمدة سنة ولا يسمح بمزاولة النشاط لحين استكمال النواقص [QA-MOCI-PROCEDURES#p54:17-18]\\\",\\n      \\\"mandatory_docs\\\": [\\n        {\\\"doc\\\": \\\"نموذج طلب رخصة تحت الإنشاء\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:3]\\\"},\\n        {\\n          \\\"doc\\\": \\\"شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:4]\\\",\\n          \\\"alternatives\\\": [\\\"شهادة إتمام بناء\\\", \\\"رخصة بناء\\\", \\\"عقد مع الدولة\\\"]\\n        },\\n        {\\\"doc\\\": \\\"إقرار العلاقة الإيجارية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:5]\\\"},\\n        {\\\"doc\\\": \\\"صورة إثبات الشخصية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:6]\\\"}\\n      ],\\n      \\\"deferred_to_S2\\\": [\\n        \\\"الموافقات الخارجية [QA-MOCI-PROCEDURES#p54:8-9]\\\",\\n        \\\"شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p55:10]\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S2\\\",\\n      \\\"name\\\": \\\"الرخصة التجارية النهائية — المرحلة الثانية\\\",\\n      \\\"trigger\\\": \\\"انتهاء مدة S1 أو اكتمال المستندات قبل ذلك [QA-MOCI-PROCEDURES#p55:9]\\\",\\n      \\\"mandatory_docs\\\": [\\n        {\\n          \\\"doc\\\": \\\"إقرار علاقة إيجارية (أو إيصال إيداع أو ما يفيد نزاعاً قضائياً)\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة إتمام بناء\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:5]\\\",\\n          \\\"conditional\\\": false,\\n          \\\"exception\\\": \\\"المنطقة الغربية الخارجية: يُستثنى عند وجود خارطة معتمدة أو سند ملكية موضح به محلات أو رقم مكرمة أميرية [QA-MOCI-PROCEDURES#p15:17]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"سند الملكية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:6-7]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"يسقط إن كان الموقّع في الإقرار الإيجاري مطابقاً لاسم مالك العقار في شهادة إتمام البناء\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة الدفاع المدني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:8]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط ذلك أو المساحة 250م² أو أكثر\\\",\\n          \\\"mall_exception\\\": \\\"عند الإصدار في مجمع تجاري يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]; عند التجديد يُطلب باسم الشركة [QA-MOCI-PROCEDURES#p15:15]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"صور بطاقات مالك العقار (لمطابقة التوقيع فقط — لا يشترط سريانها)\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:9-10]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\\"doc\\\": \\\"لوحة عنواني\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:12]\\\", \\\"conditional\\\": false},\\n        {\\n          \\\"doc\\\": \\\"موافقات جهات خارجية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:11]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"حسب طبيعة النشاط\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"كروكي مصدق من البلدية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:13]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"فقط إذا كان تصنيف الموقع كشك\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"إقرار تخويل عقارات أو توكيل موثق أو تفويض كتابي من الملاك\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"الإيجار من الباطن أو الموقّع وكيل\\\"\\n        }\\n      ],\\n      \\\"special_locations\\\": [\\n        {\\n          \\\"type\\\": \\\"فلل خدمية\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"تقرير مساحي للقسيمة [QA-MOCI-PROCEDURES#p16:10]\\\",\\n            \\\"موافقة الدفاع المدني [QA-MOCI-PROCEDURES#p16:12]\\\",\\n            \\\"موافقة المرور [QA-MOCI-PROCEDURES#p16:13]\\\",\\n            \\\"تعهد بالإخلاء عند شكوى الجار [QA-MOCI-PROCEDURES#p16:15]\\\"\\n          ],\\n          \\\"note\\\": \\\"لا تُطلب للفلل الإدارية والتجارية [QA-MOCI-PROCEDURES#p16:28-29]\\\"\\n        },\\n        {\\n          \\\"type\\\": \\\"المنطقة الصناعية (57)\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"موافقة بلدية الصناعية (تنوب عن إتمام البناء) [QA-MOCI-PROCEDURES#p50:10-11]\\\",\\n            \\\"إقرار إيجاري مختوم من بلدية الصناعية [QA-MOCI-PROCEDURES#p50:12]\\\",\\n            \\\"شهادة دفاع مدني (للورش والمصانع) [QA-MOCI-PROCEDURES#p50:13]\\\"\\n          ]\\n        },\\n        {\\n          \\\"type\\\": \\\"المناطق اللوجستية (91)\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"إقرار إيجاري مختوم من (مناطق) [QA-MOCI-PROCEDURES#p51:9]\\\",\\n            \\\"شهادة إتمام بناء موضح بها نوع النشاط [QA-MOCI-PROCEDURES#p51:10]\\\",\\n            \\\"شهادة دفاع مدني (للورش والمصانع والمخازن) [QA-MOCI-PROCEDURES#p51:11]\\\"\\n          ]\\n        },\\n        {\\n          \\\"type\\\": \\\"المناطق السياحية (مشيرب/كتارا/اللؤلؤة/لوسيل/أسباير/المتحف الإسلامي)\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"شهادة إتمام بناء [QA-MOCI-PROCEDURES#p50:20]\\\",\\n            \\\"سند ملكية [QA-MOCI-PROCEDURES#p50:21]\\\",\\n            \\\"شهادة دفاع مدني إذا تطلب النشاط أو 250م+ [QA-MOCI-PROCEDURES#p50:22]\\\",\\n            \\\"إقرار علاقة إيجارية [QA-MOCI-PROCEDURES#p50:23]\\\"\\n          ],\\n          \\\"notes\\\": [\\n            \\\"المكتب الهندسي: لا إتمام بناء ولا سند ملكية [QA-MOCI-PROCEDURES#p50:26]\\\",\\n            \\\"اللؤلؤة: خريطة مختومة من المتحدة للتنمية [QA-MOCI-PROCEDURES#p50:27]\\\",\\n            \\\"الفنادق: كتاب هيئة السياحة + نظم أمنية (الداخلية) [QA-MOCI-PROCEDURES#p50:24]\\\"\\n          ]\\n        },\\n        {\\n          \\\"type\\\": \\\"المنطقة الصناعية (81) — مصانع\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"شهادة دفاع مدني [QA-MOCI-PROCEDURES#p51:15]\\\",\\n            \\\"إقرار إيجاري مختوم من وزارة التجارة/التنمية الصناعية [QA-MOCI-PROCEDURES#p51:16]\\\",\\n            \\\"شهادة إتمام بناء للمصانع [QA-MOCI-PROCEDURES#p51:17]\\\",\\n            \\\"موافقة مبدئية وزارة البيئة [QA-MOCI-PROCEDURES#p51:18]\\\",\\n            \\\"موافقة التنمية الصناعية [QA-MOCI-PROCEDURES#p51:19]\\\"\\n          ]\\n        },\\n        {\\n          \\\"type\\\": \\\"منطقة مسيعيد الصناعية (92-93-94)\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"إقرار إيجاري مختوم من (مناطق) أو إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:20]\\\",\\n            \\\"شهادة دفاع مدني [QA-MOCI-PROCEDURES#p52:21]\\\",\\n            \\\"شهادة إتمام بناء أو موافقة إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:22]\\\",\\n            \\\"موافقة مبدئية وزارة البيئة للمصانع [QA-MOCI-PROCEDURES#p52:23]\\\",\\n            \\\"موافقة التنمية الصناعية [QA-MOCI-PROCEDURES#p52:24]\\\"\\n          ]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S3\\\",\\n      \\\"name\\\": \\\"تجديد السجل التجاري والرخصة التجارية\\\",\\n      \\\"max_renewal_years\\\": 5,\\n      \\\"renewal_note\\\": \\\"[QA-MOCI-PROCEDURES#p47:11-13]\\\",\\n      \\\"docs_by_entity\\\": [\\n        {\\n          \\\"entity\\\": \\\"مؤسسة فردية\\\",\\n          \\\"docs\\\": [\\n            {\\\"doc\\\": \\\"موافقة الجهة المختصة إن اشترط النشاط (أو تحويلها)\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:8-9]\\\", \\\"conditional\\\": true}\\n          ]\\n        },\\n        {\\n          \\\"entity\\\": \\\"شركة ذ.م.م / تضامن / توصية بسيطة\\\",\\n          \\\"docs\\\": [\\n            {\\\"doc\\\": \\\"التصريح بالمستفيد الحقيقي\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:22]\\\", \\\"conditional\\\": false},\\n            {\\\"doc\\\": \\\"موافقة الجهات المختصة إن اشترط النشاط (أو تحويلها)\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:23-24]\\\", \\\"conditional\\\": true}\\n          ]\\n        }\\n      ],\\n      \\\"licence_renewal_docs\\\": [\\n        {\\n          \\\"doc\\\": \\\"شهادة الدفاع المدني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:10]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط أو المساحة 250م+ — وعند التجديد في مجمع تجاري تُطلب باسم الشركة لا باسم المجمع [QA-MOCI-PROCEDURES#p15:15]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"موافقات الجهات الخارجية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:11]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط ذلك\\\"\\n        }\\n      ]\\n    }\\n  ],\\n  \\\"decisions\\\": [\\n    {\\n      \\\"id\\\": \\\"D1\\\",\\n      \\\"q\\\": \\\"أي وثيقة موقعية متوفرة في S1؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"شهادة إتمام بناء\\\", \\\"then\\\": \\\"تُرفق في S1\\\"},\\n        {\\\"if\\\": \\\"رخصة بناء (البناء لم يكتمل)\\\", \\\"then\\\": \\\"تُرفق في S1؛ شهادة إتمام البناء تُرفق في S2 [QA-MOCI-PROCEDURES#p55:4,11]\\\"},\\n        {\\\"if\\\": \\\"عقد مع الدولة\\\", \\\"then\\\": \\\"يكفي في S1\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D2\\\",\\n      \\\"q\\\": \\\"هل المساحة 250م² أو أكثر؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"أقل من 250م²\\\", \\\"then\\\": \\\"الدفاع المدني غير مطلوب ما لم يشترطه النشاط\\\"},\\n        {\\\"if\\\": \\\"250م² أو أكثر\\\", \\\"then\\\": \\\"الدفاع المدني مطلوب [QA-MOCI-PROCEDURES#p15:8]\\\"},\\n        {\\\"if\\\": \\\"غير محدد\\\", \\\"then\\\": \\\"القرار معلق — يحتاج تحديد المساحة (U3)\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D3\\\",\\n      \\\"q\\\": \\\"هل الموقع داخل مجمع تجاري؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"نعم — إصدار\\\", \\\"then\\\": \\\"يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]\\\"},\\n        {\\\"if\\\": \\\"نعم — تجديد\\\", \\\"then\\\": \\\"يُطلب دفاع باسم الشركة [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n        {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"تطبق القاعدة العامة\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D4\\\",\\n      \\\"q\\\": \\\"هل الموقع في المنطقة الغربية الخارجية؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"نعم + بديل متوفر (خارطة/كروكي/سند/مكرمة)\\\", \\\"then\\\": \\\"يُستثنى من إتمام البناء [QA-MOCI-PROCEDURES#p15:17]\\\"},\\n        {\\\"if\\\": \\\"لا أو لا يوجد بديل\\\", \\\"then\\\": \\\"شهادة إتمام البناء مطلوبة\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D5\\\",\\n      \\\"q\\\": \\\"هل النشاط يستوجب موافقات خارجية؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"نعم\\\", \\\"then\\\": \\\"تُرفق في S2 وتجديد S3\\\"},\\n        {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"لا موافقات خارجية مطلوبة\\\"},\\n        {\\\"if\\\": \\\"غير محدد (U1)\\\", \\\"then\\\": \\\"القرار معلق\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D6\\\",\\n      \\\"q\\\": \\\"هل تصنيف الموقع كشك؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"نعم\\\", \\\"then\\\": \\\"كروكي مصدق من البلدية مطلوب [QA-MOCI-PROCEDURES#p15:13]\\\"},\\n        {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"لا كروكي\\\"},\\n        {\\\"if\\\": \\\"غير محدد (U5)\\\", \\\"then\\\": \\\"القرار معلق\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D7\\\",\\n      \\\"q\\\": \\\"ما حالة المستندات عند انتهاء مدة S1؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"اكتملت قبل انتهاء السنة\\\", \\\"then\\\": \\\"يُتقدَّم للرخصة النهائية فوراً\\\"},\\n        {\\\"if\\\": \\\"لم تكتمل والسنة انتهت\\\", \\\"then\\\": \\\"لا تجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7]\\\"},\\n        {\\\"if\\\": \\\"النشاط مكتب إداري/تجاري\\\", \\\"then\\\": \\\"S1 غير متاحة أصلاً [QA-MOCI-PROCEDURES#p54:4-5]\\\"}\\n      ]\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": [\\n    {\\n      \\\"id\\\": \\\"U1\\\",\\n      \\\"field\\\": \\\"نوع النشاط التجاري\\\",\\n      \\\"impact\\\": [\\n        \\\"تفعيل D5 (موافقات خارجية)\\\",\\n        \\\"تفعيل D2 (دفاع مدني بطبيعة النشاط)\\\",\\n        \\\"استثناء تصنيف المكتب الإداري/التجاري من S1 [QA-MOCI-PROCEDURES#p54:4-5]\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U2\\\",\\n      \\\"field\\\": \\\"موقع المنشأة الجغرافي\\\",\\n      \\\"impact\\\": [\\n        \\\"تحديد نمط الموقع: عادي/سياحي/صناعي/لوجستي/مجمع/فلة/منطقة غربية\\\",\\n        \\\"تحديد مستندات خاصة بالموقع (S2 special_locations)\\\",\\n        \\\"تطبيق D3 وD4\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U3\\\",\\n      \\\"field\\\": \\\"مساحة الموقع (م²)\\\",\\n      \\\"impact\\\": [\\\"تفعيل اشتراط الدفاع المدني عند 250م+ (D2)\\\"]\\n    },\\n    {\\n      \\\"id\\\": \\\"U4\\\",\\n      \\\"field\\\": \\\"الشكل القانوني للكيان\\\",\\n      \\\"impact\\\": [\\n        \\\"مستندات التأسيس في S0-B\\\",\\n        \\\"اشتراط التصريح بالمستفيد الحقيقي في S3 (للشركات فقط)\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U5\\\",\\n      \\\"field\\\": \\\"تصنيف الموقع (كشك / محل / مصنع / مكتب...)\\\",\\n      \\\"impact\\\": [\\\"تفعيل اشتراط الكروكي للكشك (D6)\\\"]\\n    },\\n    {\\n      \\\"id\\\": \\\"U6\\\",\\n      \\\"field\\\": \\\"جنسية الشركاء\\\",\\n      \\\"impact\\\": [\\n        \\\"المؤسسة الفردية للقطريين والخليجيين فقط [QA-MOCI-PROCEDURES#p11:9]\\\",\\n        \\\"الشركاء الأجانب: جواز سفر موثق من سفارة قطر + ترجمة عربية [QA-MOCI-PROCEDURES#p12:16-17]\\\"\\n      ]\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة خطة الترخيص التجاري في قطر\\n## المسار: تحت الإنشاء → الرخصة النهائية → التجديد\\n\\n**المصدر:** QA-MOCI-PROCEDURES — دليل إجراءات وزارة التجارة والصناعة، أبريل 2023\\n**بوابة التقديم:** investor.sw.gov.qa | www.moci.gov.qa\\n**تحذير:** تاريخ إنشاء PDF هو 2023-05-31؛ مجلد URL يشير إلى 2026-06 لكنه ليس تاريخ سريان مؤكداً. المراجعة البشرية لبعض الصفحات معلقة. يُنصح بالتحقق من البوابة الرسمية قبل تقديم أي طلب.\\n\\n---\\n\\n## 1. تبرير بنية المراحل\\n\\n**S0 — تأسيس الكيان:** تُحدد إجراءات كل شكل قانوني في قسم «إصدار السجل التجاري والرخصة التجارية» (ص 10–16). الالتزام بتعميم الأسماء التجارية شرط قبل أي خطوة [QA-MOCI-PROCEDURES#p11:17]. وجود سجل تجاري شرط مسبق ضمني لأي رخصة.\\n\\n**S1 — رخصة تحت الإنشاء:** مُصرَّح في الدليل صراحةً بأن الهدف «تطوير سير العمل ودعم الاستثمار» [QA-MOCI-PROCEDURES#p54:3]. مدتها سنة ميلادية واحدة فقط [QA-MOCI-PROCEDURES#p54:6]. هي **ليست تصريحاً بمزاولة العمل** بل مهلة لتأسيس الموقع والحصول على الموافقات وقيد المنشأة والموافقات العمالية وإدخال المواد الأولية [QA-MOCI-PROCEDURES#p54:10-12]. مستنداتها أربعة فقط ولا تشمل الدفاع المدني ولا الموافقات الخارجية [QA-MOCI-PROCEDURES#p55:3-6].\\n\\n**S2 — الرخصة النهائية:** تُقدَّم بعد انتهاء S1 أو عند اكتمال المستندات قبل ذلك [QA-MOCI-PROCEDURES#p55:9]. تتطلب مجموعة أوسع تشمل المستندات العقارية الكاملة والدفاع المدني (بشروط) والموافقات الخارجية (بشروط) [QA-MOCI-PROCEDURES#p15:3-17].\\n\\n**S3 — التجديد:** يُجيز الدليل التجديد حتى 5 سنوات [QA-MOCI-PROCEDURES#p47:11-13]. مستنداته أخف: الدفاع المدني والموافقات الخارجية (بشروط) [QA-MOCI-PROCEDURES#p48:9-11] مع التصريح بالمستفيد الحقيقي للشركات [QA-MOCI-PROCEDURES#p47:22].\\n\\n---\\n\\n## 2. شروط الانتقال بين المراحل\\n\\n| الانتقال | الشرط الصريح |\\n|---|---|\\n| S0 → S1 | اكتمال تسجيل الكيان + وثيقة موقعية (شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة) [QA-MOCI-PROCEDURES#p55:4] |\\n| S1 → S2 | انتهاء السنة الميلادية أو اكتمال جميع مستندات الرخصة النهائية [QA-MOCI-PROCEDURES#p55:9] |\\n| S2 → S3 | بدء دورة التجديد بعد صدور الرخصة النهائية |\\n\\n**الحالة الاستثنائية لانتهاء S1 دون اكتمال:** لا يجوز التجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7].\\n\\n---\\n\\n## 3. الحالات الشرطية المؤثرة في مستندات الموقع\\n\\n### 3-أ. شهادة الدفاع المدني\\nتُطلب في S2 وS3 بأحد شرطين مستقلين:\\n- النشاط يستوجبها [QA-MOCI-PROCEDURES#p15:8]\\n- المساحة 250م² أو أكثر [QA-MOCI-PROCEDURES#p15:8]\\n\\n**قاعدة المجمعات التجارية — فارق جوهري بين الإصدار والتجديد:**\\n- عند **الإصدار**: يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]\\n- عند **التجديد**: يُطلب دفاع باسم الشركة ذاتها [QA-MOCI-PROCEDURES#p15:15]\\n\\n### 3-ب. سند الملكية\\nيسقط إذا كان الموقّع في إقرار العلاقة الإيجارية مطابقاً لاسم مالك العقار في شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:7].\\n\\n### 3-ج. شهادة إتمام البناء — استثناء المنطقة الغربية\\nيُستثنى منها في المناطق الخارجية التابعة للمنطقة الغربية عند توفر بديل (خارطة/كروكي معتمد من البلدية، أو سند ملكية موضح به محلات، أو رقم مكرمة أميرية) [QA-MOCI-PROCEDURES#p15:17].\\n\\n### 3-د. الكروكي المصدق من البلدية\\nفقط عند تصنيف الموقع كشك [QA-MOCI-PROCEDURES#p15:13].\\n\\n### 3-هـ. التخويل العقاري\\nعند الإيجار من الباطن أو حين يكون الموقّع وكيلاً [QA-MOCI-PROCEDURES#p15:3-4].\\n\\n### 3-و. المناطق الخاصة (أكبر متغير)\\nلكل منطقة (صناعية/سياحية/لوجستية) بدائل خاصة موثقة في workflow.json تحت `special_locations`. هذا أبرز متغير يتوقف كلياً على تحديد الموقع الجغرافي (U2).\\n\\n---\\n\\n## 4. المسائل الغير محسومة (unknown_inputs)\\n\\nالمسائل التالية **تبقى معلقة** لعدم تحديد بيانات المنشأة:\\n\\n| الرمز | المسألة | الأثر الرئيسي |\\n|---|---|---|\\n| U1 | نوع النشاط | موافقات خارجية (D5)، دفاع مدني بطبيعة النشاط (D2)، استثناء المكتب الإداري/التجاري من S1 |\\n| U2 | الموقع الجغرافي | تحديد نمط الموقع كاملاً وقائمة المستندات الخاصة |\\n| U3 | المساحة (م²) | تفعيل حد 250م² للدفاع المدني (D2) |\\n| U4 | الشكل القانوني | مستندات التأسيس، التصريح بالمستفيد الحقيقي في S3 |\\n| U5 | تصنيف الموقع | اشتراط الكروكي للكشك (D6) |\\n| U6 | جنسية الشركاء | استثناء المؤسسة الفردية، وثائق الشركاء الأجانب |\\n\\n---\\n\\n## 5. ما يبقى خارج نطاق الدليل\\n\\n- **الرسوم:** الدليل لا يذكر رسوماً محددة.\\n- **مدة المعالجة الفعلية:** لم تُحدَّد مدد معالجة الطلبات.\\n- **قائمة الأنشطة المقيدة:** الدليل يُشير إلى «موافقة الجهة المختصة» دون تعداد شامل للأنشطة المعنية.\\n- **إمكانية التقديم للرخصة النهائية قبل انتهاء S1:** الصياغة في [QA-MOCI-PROCEDURES#p55:9] تُفهم منها هذه الإمكانية لكنها ليست قاطعة تماماً.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_27YWAjGdZM8ZXCO88lBV44",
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
        "inputTokens": 106,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 68753,
    "cacheReadInputTokens": 68753,
    "cacheWriteInputTokenCount": 106,
    "cacheWriteInputTokens": 106,
    "inputTokens": 1,
    "outputTokens": 10712,
    "serverToolUsage": {},
    "totalTokens": 79572
  },
  "metrics": {
    "latencyMs": 87893
  }
}
```

### Model text, verbatim

المشكلة في حجم النص. سأقسّم الملف JSON إلى نسخة أكثر إحكاماً.
## API call 41

[Full submitted request](api_calls/041.request.json) · [Native provider response](api_calls/041.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "المشكلة في حجم النص. سأقسّم الملف JSON إلى نسخة أكثر إحكاماً."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "qatar-cr-workflow-v2",
            "texts": "[\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\n    \\\"source\\\": \\\"QA-MOCI-PROCEDURES\\\",\\n    \\\"note\\\": \\\"لا نشاط ولا موقع ولا مساحة محددة — الشروط معلقة على بيانات المنشأة الفعلية\\\"\\n  },\\n  \\\"construction_validity_years\\\": 1,\\n  \\\"civil_defence_area_threshold\\\": 250,\\n  \\\"stages\\\": [\\n    {\\n      \\\"id\\\": \\\"S0\\\",\\n      \\\"name\\\": \\\"تأسيس الكيان القانوني والاسم التجاري\\\",\\n      \\\"sub_tasks\\\": [\\n        {\\n          \\\"id\\\": \\\"S0-A\\\",\\n          \\\"name\\\": \\\"اختيار الاسم التجاري\\\",\\n          \\\"rules\\\": [\\n            \\\"غير مسجل بنفس النشاط أو مشابه [QA-MOCI-PROCEDURES#p4:4-6]\\\",\\n            \\\"مقرون بغرض الشركة [QA-MOCI-PROCEDURES#p4:13-15]\\\",\\n            \\\"لا يتضمن أسماء الله أو دول أو شعارات حكومية [QA-MOCI-PROCEDURES#p4:16-18]\\\",\\n            \\\"لا يطابق علامة تجارية مسجلة [QA-MOCI-PROCEDURES#p4:22-28]\\\",\\n            \\\"كلمة (قطر/الوطنية/العامة) محظورة إلا إن كانت الحكومة شريكة [QA-MOCI-PROCEDURES#p5:39-43]\\\"\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-B\\\",\\n          \\\"name\\\": \\\"التأسيس حسب الشكل القانوني\\\",\\n          \\\"variants\\\": [\\n            {\\n              \\\"entity_type\\\": \\\"مؤسسة فردية\\\",\\n              \\\"docs\\\": [\\n                \\\"بطاقة شخصية قطرية أو إقامة خليجية [QA-MOCI-PROCEDURES#p11:15]\\\",\\n                \\\"توكيل + موافقة المخول إن لم يكن المالك [QA-MOCI-PROCEDURES#p11:13-14]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"قطريون وخليجيون فقط [QA-MOCI-PROCEDURES#p11:9]\\\",\\n                \\\"عمر 18 سنة أو أكثر [QA-MOCI-PROCEDURES#p11:11]\\\",\\n                \\\"مؤسسة فردية واحدة للشخص [QA-MOCI-PROCEDURES#p11:9]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة ذات مسؤولية محدودة\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p12:12]\\\",\\n                \\\"وثيقة تأسيس مصادق عليها + موثقة وزارة العدل [QA-MOCI-PROCEDURES#p12:18]\\\",\\n                \\\"جواز سفر الشركاء الأجانب + ترجمة عربية موثقة [QA-MOCI-PROCEDURES#p12:16-17]\\\",\\n                \\\"موافقة المخول بالتوقيع إن كان غير الشركاء [QA-MOCI-PROCEDURES#p12:15]\\\"\\n              ],\\n              \\\"conditions\\\": [\\\"لا يزيد عدد الشركاء عن 50 [QA-MOCI-PROCEDURES#p12:8-9]\\\"]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة تضامن\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p13:11]\\\",\\n                \\\"عقد تأسيس مصادق + موثق وزارة العدل [QA-MOCI-PROCEDURES#p13:16-17]\\\",\\n                \\\"جواز سفر للشركاء والمخولين [QA-MOCI-PROCEDURES#p13:15]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة توصية بسيطة\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p14:16]\\\",\\n                \\\"عقد تأسيس موثق + مصادق + موثق وزارة العدل [QA-MOCI-PROCEDURES#p14:21-22]\\\",\\n                \\\"جواز سفر للشركاء والمخولين [QA-MOCI-PROCEDURES#p14:20]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"الشريك الموصي لا يُذكر في الاسم [QA-MOCI-PROCEDURES#p6:26]\\\",\\n                \\\"الشريك الموصي لا يتدخل في الإدارة [QA-MOCI-PROCEDURES#p14:12-13]\\\"\\n              ]\\n            }\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-C\\\",\\n          \\\"name\\\": \\\"موافقة الجهة المختصة للنشاط (مشروطة)\\\",\\n          \\\"condition\\\": \\\"إذا كان النشاط يستوجب موافقة خارجية\\\",\\n          \\\"docs_if_required\\\": [\\\"موافقة الجهة قبل التأسيس أو تحويلها عبر النظام [QA-MOCI-PROCEDURES#p11:18-19]\\\"]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S1\\\",\\n      \\\"name\\\": \\\"رخصة تحت الإنشاء — المرحلة الأولى\\\",\\n      \\\"validity_years\\\": 1,\\n      \\\"renewable\\\": false,\\n      \\\"renewal_exception\\\": \\\"بموافقة مدير الإدارة فقط عند عدم اكتمال النواقص [QA-MOCI-PROCEDURES#p54:6-7]\\\",\\n      \\\"exclusions\\\": [\\\"لا تصدر لتصنيف مكتب إداري أو تجاري [QA-MOCI-PROCEDURES#p54:4-5]\\\"],\\n      \\\"scope_note\\\": \\\"ليست تصريحاً بمزاولة العمل؛ مهلة لتأسيس الموقع والحصول على الموافقات [QA-MOCI-PROCEDURES#p54:10-12]\\\",\\n      \\\"address_annotation\\\": \\\"رخصة قيد الإنشاء لمدة سنة ولا يسمح بمزاولة النشاط لحين استكمال النواقص [QA-MOCI-PROCEDURES#p54:17-18]\\\",\\n      \\\"mandatory_docs\\\": [\\n        {\\\"doc\\\": \\\"نموذج طلب رخصة تحت الإنشاء\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:3]\\\"},\\n        {\\n          \\\"doc\\\": \\\"شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:4]\\\",\\n          \\\"alternatives\\\": [\\\"شهادة إتمام بناء\\\", \\\"رخصة بناء\\\", \\\"عقد مع الدولة\\\"]\\n        },\\n        {\\\"doc\\\": \\\"إقرار العلاقة الإيجارية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:5]\\\"},\\n        {\\\"doc\\\": \\\"صورة إثبات الشخصية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:6]\\\"}\\n      ],\\n      \\\"deferred_to_S2\\\": [\\n        \\\"الموافقات الخارجية [QA-MOCI-PROCEDURES#p54:8-9]\\\",\\n        \\\"شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p55:10]\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S2\\\",\\n      \\\"name\\\": \\\"الرخصة التجارية النهائية — المرحلة الثانية\\\",\\n      \\\"trigger\\\": \\\"انتهاء مدة S1 أو اكتمال المستندات قبل ذلك [QA-MOCI-PROCEDURES#p55:9]\\\",\\n      \\\"mandatory_docs\\\": [\\n        {\\n          \\\"doc\\\": \\\"إقرار علاقة إيجارية (أو إيصال إيداع أو ما يفيد نزاعاً قضائياً)\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة إتمام بناء\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:5]\\\",\\n          \\\"conditional\\\": false,\\n          \\\"exception\\\": \\\"المنطقة الغربية الخارجية: يُستثنى عند وجود خارطة معتمدة أو سند ملكية موضح به محلات أو رقم مكرمة أميرية [QA-MOCI-PROCEDURES#p15:17]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"سند الملكية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:6-7]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"يسقط إن كان الموقّع في الإقرار الإيجاري مطابقاً لاسم مالك العقار في شهادة إتمام البناء\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"شهادة الدفاع المدني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:8]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط ذلك أو المساحة 250م² أو أكثر\\\",\\n          \\\"mall_exception\\\": \\\"عند الإصدار في مجمع تجاري يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]; عند التجديد يُطلب باسم الشركة [QA-MOCI-PROCEDURES#p15:15]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"صور بطاقات مالك العقار (لمطابقة التوقيع فقط — لا يشترط سريانها)\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:9-10]\\\",\\n          \\\"conditional\\\": false\\n        },\\n        {\\\"doc\\\": \\\"لوحة عنواني\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:12]\\\", \\\"conditional\\\": false},\\n        {\\n          \\\"doc\\\": \\\"موافقات جهات خارجية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:11]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"حسب طبيعة النشاط\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"كروكي مصدق من البلدية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:13]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"فقط إذا كان تصنيف الموقع كشك\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"إقرار تخويل عقارات أو توكيل موثق أو تفويض كتابي من الملاك\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"الإيجار من الباطن أو الموقّع وكيل\\\"\\n        }\\n      ],\\n      \\\"special_locations\\\": [\\n        {\\n          \\\"type\\\": \\\"فلل خدمية\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"تقرير مساحي للقسيمة [QA-MOCI-PROCEDURES#p16:10]\\\",\\n            \\\"موافقة الدفاع المدني [QA-MOCI-PROCEDURES#p16:12]\\\",\\n            \\\"موافقة المرور [QA-MOCI-PROCEDURES#p16:13]\\\",\\n            \\\"تعهد بالإخلاء عند شكوى الجار [QA-MOCI-PROCEDURES#p16:15]\\\"\\n          ],\\n          \\\"note\\\": \\\"لا تُطلب للفلل الإدارية والتجارية [QA-MOCI-PROCEDURES#p16:28-29]\\\"\\n        },\\n        {\\n          \\\"type\\\": \\\"المنطقة الصناعية (57)\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"موافقة بلدية الصناعية (تنوب عن إتمام البناء) [QA-MOCI-PROCEDURES#p50:10-11]\\\",\\n            \\\"إقرار إيجاري مختوم من بلدية الصناعية [QA-MOCI-PROCEDURES#p50:12]\\\",\\n            \\\"شهادة دفاع مدني (للورش والمصانع) [QA-MOCI-PROCEDURES#p50:13]\\\"\\n          ]\\n        },\\n        {\\n          \\\"type\\\": \\\"المناطق اللوجستية (91)\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"إقرار إيجاري مختوم من (مناطق) [QA-MOCI-PROCEDURES#p51:9]\\\",\\n            \\\"شهادة إتمام بناء موضح بها نوع النشاط [QA-MOCI-PROCEDURES#p51:10]\\\",\\n            \\\"شهادة دفاع مدني (للورش والمصانع والمخازن) [QA-MOCI-PROCEDURES#p51:11]\\\"\\n          ]\\n        },\\n        {\\n          \\\"type\\\": \\\"المناطق السياحية (مشيرب/كتارا/اللؤلؤة/لوسيل/أسباير/المتحف الإسلامي)\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"شهادة إتمام بناء [QA-MOCI-PROCEDURES#p50:20]\\\",\\n            \\\"سند ملكية [QA-MOCI-PROCEDURES#p50:21]\\\",\\n            \\\"شهادة دفاع مدني إذا تطلب النشاط أو 250م+ [QA-MOCI-PROCEDURES#p50:22]\\\",\\n            \\\"إقرار علاقة إيجارية [QA-MOCI-PROCEDURES#p50:23]\\\"\\n          ],\\n          \\\"notes\\\": [\\n            \\\"المكتب الهندسي: لا إتمام بناء ولا سند ملكية [QA-MOCI-PROCEDURES#p50:26]\\\",\\n            \\\"اللؤلؤة: خريطة مختومة من المتحدة للتنمية [QA-MOCI-PROCEDURES#p50:27]\\\",\\n            \\\"الفنادق: كتاب هيئة السياحة + نظم أمنية (الداخلية) [QA-MOCI-PROCEDURES#p50:24]\\\"\\n          ]\\n        },\\n        {\\n          \\\"type\\\": \\\"المنطقة الصناعية (81) — مصانع\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"شهادة دفاع مدني [QA-MOCI-PROCEDURES#p51:15]\\\",\\n            \\\"إقرار إيجاري مختوم من وزارة التجارة/التنمية الصناعية [QA-MOCI-PROCEDURES#p51:16]\\\",\\n            \\\"شهادة إتمام بناء للمصانع [QA-MOCI-PROCEDURES#p51:17]\\\",\\n            \\\"موافقة مبدئية وزارة البيئة [QA-MOCI-PROCEDURES#p51:18]\\\",\\n            \\\"موافقة التنمية الصناعية [QA-MOCI-PROCEDURES#p51:19]\\\"\\n          ]\\n        },\\n        {\\n          \\\"type\\\": \\\"منطقة مسيعيد الصناعية (92-93-94)\\\",\\n          \\\"extra_docs\\\": [\\n            \\\"إقرار إيجاري مختوم من (مناطق) أو إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:20]\\\",\\n            \\\"شهادة دفاع مدني [QA-MOCI-PROCEDURES#p52:21]\\\",\\n            \\\"شهادة إتمام بناء أو موافقة إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:22]\\\",\\n            \\\"موافقة مبدئية وزارة البيئة للمصانع [QA-MOCI-PROCEDURES#p52:23]\\\",\\n            \\\"موافقة التنمية الصناعية [QA-MOCI-PROCEDURES#p52:24]\\\"\\n          ]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S3\\\",\\n      \\\"name\\\": \\\"تجديد السجل التجاري والرخصة التجارية\\\",\\n      \\\"max_renewal_years\\\": 5,\\n      \\\"renewal_note\\\": \\\"[QA-MOCI-PROCEDURES#p47:11-13]\\\",\\n      \\\"docs_by_entity\\\": [\\n        {\\n          \\\"entity\\\": \\\"مؤسسة فردية\\\",\\n          \\\"docs\\\": [\\n            {\\\"doc\\\": \\\"موافقة الجهة المختصة إن اشترط النشاط (أو تحويلها)\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:8-9]\\\", \\\"conditional\\\": true}\\n          ]\\n        },\\n        {\\n          \\\"entity\\\": \\\"شركة ذ.م.م / تضامن / توصية بسيطة\\\",\\n          \\\"docs\\\": [\\n            {\\\"doc\\\": \\\"التصريح بالمستفيد الحقيقي\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:22]\\\", \\\"conditional\\\": false},\\n            {\\\"doc\\\": \\\"موافقة الجهات المختصة إن اشترط النشاط (أو تحويلها)\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:23-24]\\\", \\\"conditional\\\": true}\\n          ]\\n        }\\n      ],\\n      \\\"licence_renewal_docs\\\": [\\n        {\\n          \\\"doc\\\": \\\"شهادة الدفاع المدني\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:10]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط أو المساحة 250م+ — وعند التجديد في مجمع تجاري تُطلب باسم الشركة لا باسم المجمع [QA-MOCI-PROCEDURES#p15:15]\\\"\\n        },\\n        {\\n          \\\"doc\\\": \\\"موافقات الجهات الخارجية\\\",\\n          \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:11]\\\",\\n          \\\"conditional\\\": true,\\n          \\\"condition\\\": \\\"إذا اشترط النشاط ذلك\\\"\\n        }\\n      ]\\n    }\\n  ],\\n  \\\"decisions\\\": [\\n    {\\n      \\\"id\\\": \\\"D1\\\",\\n      \\\"q\\\": \\\"أي وثيقة موقعية متوفرة في S1؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"شهادة إتمام بناء\\\", \\\"then\\\": \\\"تُرفق في S1\\\"},\\n        {\\\"if\\\": \\\"رخصة بناء (البناء لم يكتمل)\\\", \\\"then\\\": \\\"تُرفق في S1؛ شهادة إتمام البناء تُرفق في S2 [QA-MOCI-PROCEDURES#p55:4,11]\\\"},\\n        {\\\"if\\\": \\\"عقد مع الدولة\\\", \\\"then\\\": \\\"يكفي في S1\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D2\\\",\\n      \\\"q\\\": \\\"هل المساحة 250م² أو أكثر؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"أقل من 250م²\\\", \\\"then\\\": \\\"الدفاع المدني غير مطلوب ما لم يشترطه النشاط\\\"},\\n        {\\\"if\\\": \\\"250م² أو أكثر\\\", \\\"then\\\": \\\"الدفاع المدني مطلوب [QA-MOCI-PROCEDURES#p15:8]\\\"},\\n        {\\\"if\\\": \\\"غير محدد\\\", \\\"then\\\": \\\"القرار معلق — يحتاج تحديد المساحة (U3)\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D3\\\",\\n      \\\"q\\\": \\\"هل الموقع داخل مجمع تجاري؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"نعم — إصدار\\\", \\\"then\\\": \\\"يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]\\\"},\\n        {\\\"if\\\": \\\"نعم — تجديد\\\", \\\"then\\\": \\\"يُطلب دفاع باسم الشركة [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n        {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"تطبق القاعدة العامة\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D4\\\",\\n      \\\"q\\\": \\\"هل الموقع في المنطقة الغربية الخارجية؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"نعم + بديل متوفر (خارطة/كروكي/سند/مكرمة)\\\", \\\"then\\\": \\\"يُستثنى من إتمام البناء [QA-MOCI-PROCEDURES#p15:17]\\\"},\\n        {\\\"if\\\": \\\"لا أو لا يوجد بديل\\\", \\\"then\\\": \\\"شهادة إتمام البناء مطلوبة\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D5\\\",\\n      \\\"q\\\": \\\"هل النشاط يستوجب موافقات خارجية؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"نعم\\\", \\\"then\\\": \\\"تُرفق في S2 وتجديد S3\\\"},\\n        {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"لا موافقات خارجية مطلوبة\\\"},\\n        {\\\"if\\\": \\\"غير محدد (U1)\\\", \\\"then\\\": \\\"القرار معلق\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D6\\\",\\n      \\\"q\\\": \\\"هل تصنيف الموقع كشك؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"نعم\\\", \\\"then\\\": \\\"كروكي مصدق من البلدية مطلوب [QA-MOCI-PROCEDURES#p15:13]\\\"},\\n        {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"لا كروكي\\\"},\\n        {\\\"if\\\": \\\"غير محدد (U5)\\\", \\\"then\\\": \\\"القرار معلق\\\"}\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"D7\\\",\\n      \\\"q\\\": \\\"ما حالة المستندات عند انتهاء مدة S1؟\\\",\\n      \\\"branches\\\": [\\n        {\\\"if\\\": \\\"اكتملت قبل انتهاء السنة\\\", \\\"then\\\": \\\"يُتقدَّم للرخصة النهائية فوراً\\\"},\\n        {\\\"if\\\": \\\"لم تكتمل والسنة انتهت\\\", \\\"then\\\": \\\"لا تجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7]\\\"},\\n        {\\\"if\\\": \\\"النشاط مكتب إداري/تجاري\\\", \\\"then\\\": \\\"S1 غير متاحة أصلاً [QA-MOCI-PROCEDURES#p54:4-5]\\\"}\\n      ]\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": [\\n    {\\n      \\\"id\\\": \\\"U1\\\",\\n      \\\"field\\\": \\\"نوع النشاط التجاري\\\",\\n      \\\"impact\\\": [\\n        \\\"تفعيل D5 (موافقات خارجية)\\\",\\n        \\\"تفعيل D2 (دفاع مدني بطبيعة النشاط)\\\",\\n        \\\"استثناء تصنيف المكتب الإداري/التجاري من S1 [QA-MOCI-PROCEDURES#p54:4-5]\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U2\\\",\\n      \\\"field\\\": \\\"موقع المنشأة الجغرافي\\\",\\n      \\\"impact\\\": [\\n        \\\"تحديد نمط الموقع: عادي/سياحي/صناعي/لوجستي/مجمع/فلة/منطقة غربية\\\",\\n        \\\"تحديد مستندات خاصة بالموقع (S2 special_locations)\\\",\\n        \\\"تطبيق D3 وD4\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U3\\\",\\n      \\\"field\\\": \\\"مساحة الموقع (م²)\\\",\\n      \\\"impact\\\": [\\\"تفعيل اشتراط الدفاع المدني عند 250م+ (D2)\\\"]\\n    },\\n    {\\n      \\\"id\\\": \\\"U4\\\",\\n      \\\"field\\\": \\\"الشكل القانوني للكيان\\\",\\n      \\\"impact\\\": [\\n        \\\"مستندات التأسيس في S0-B\\\",\\n        \\\"اشتراط التصريح بالمستفيد الحقيقي في S3 (للشركات فقط)\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"U5\\\",\\n      \\\"field\\\": \\\"تصنيف الموقع (كشك / محل / مصنع / مكتب...)\\\",\\n      \\\"impact\\\": [\\\"تفعيل اشتراط الكروكي للكشك (D6)\\\"]\\n    },\\n    {\\n      \\\"id\\\": \\\"U6\\\",\\n      \\\"field\\\": \\\"جنسية الشركاء\\\",\\n      \\\"impact\\\": [\\n        \\\"المؤسسة الفردية للقطريين والخليجيين فقط [QA-MOCI-PROCEDURES#p11:9]\\\",\\n        \\\"الشركاء الأجانب: جواز سفر موثق من سفارة قطر + ترجمة عربية [QA-MOCI-PROCEDURES#p12:16-17]\\\"\\n      ]\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة خطة الترخيص التجاري في قطر\\n## المسار: تحت الإنشاء → الرخصة النهائية → التجديد\\n\\n**المصدر:** QA-MOCI-PROCEDURES — دليل إجراءات وزارة التجارة والصناعة، أبريل 2023\\n**بوابة التقديم:** investor.sw.gov.qa | www.moci.gov.qa\\n**تحذير:** تاريخ إنشاء PDF هو 2023-05-31؛ مجلد URL يشير إلى 2026-06 لكنه ليس تاريخ سريان مؤكداً. المراجعة البشرية لبعض الصفحات معلقة. يُنصح بالتحقق من البوابة الرسمية قبل تقديم أي طلب.\\n\\n---\\n\\n## 1. تبرير بنية المراحل\\n\\n**S0 — تأسيس الكيان:** تُحدد إجراءات كل شكل قانوني في قسم «إصدار السجل التجاري والرخصة التجارية» (ص 10–16). الالتزام بتعميم الأسماء التجارية شرط قبل أي خطوة [QA-MOCI-PROCEDURES#p11:17]. وجود سجل تجاري شرط مسبق ضمني لأي رخصة.\\n\\n**S1 — رخصة تحت الإنشاء:** مُصرَّح في الدليل صراحةً بأن الهدف «تطوير سير العمل ودعم الاستثمار» [QA-MOCI-PROCEDURES#p54:3]. مدتها سنة ميلادية واحدة فقط [QA-MOCI-PROCEDURES#p54:6]. هي **ليست تصريحاً بمزاولة العمل** بل مهلة لتأسيس الموقع والحصول على الموافقات وقيد المنشأة والموافقات العمالية وإدخال المواد الأولية [QA-MOCI-PROCEDURES#p54:10-12]. مستنداتها أربعة فقط ولا تشمل الدفاع المدني ولا الموافقات الخارجية [QA-MOCI-PROCEDURES#p55:3-6].\\n\\n**S2 — الرخصة النهائية:** تُقدَّم بعد انتهاء S1 أو عند اكتمال المستندات قبل ذلك [QA-MOCI-PROCEDURES#p55:9]. تتطلب مجموعة أوسع تشمل المستندات العقارية الكاملة والدفاع المدني (بشروط) والموافقات الخارجية (بشروط) [QA-MOCI-PROCEDURES#p15:3-17].\\n\\n**S3 — التجديد:** يُجيز الدليل التجديد حتى 5 سنوات [QA-MOCI-PROCEDURES#p47:11-13]. مستنداته أخف: الدفاع المدني والموافقات الخارجية (بشروط) [QA-MOCI-PROCEDURES#p48:9-11] مع التصريح بالمستفيد الحقيقي للشركات [QA-MOCI-PROCEDURES#p47:22].\\n\\n---\\n\\n## 2. شروط الانتقال بين المراحل\\n\\n| الانتقال | الشرط الصريح |\\n|---|---|\\n| S0 → S1 | اكتمال تسجيل الكيان + وثيقة موقعية (شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة) [QA-MOCI-PROCEDURES#p55:4] |\\n| S1 → S2 | انتهاء السنة الميلادية أو اكتمال جميع مستندات الرخصة النهائية [QA-MOCI-PROCEDURES#p55:9] |\\n| S2 → S3 | بدء دورة التجديد بعد صدور الرخصة النهائية |\\n\\n**الحالة الاستثنائية لانتهاء S1 دون اكتمال:** لا يجوز التجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7].\\n\\n---\\n\\n## 3. الحالات الشرطية المؤثرة في مستندات الموقع\\n\\n### 3-أ. شهادة الدفاع المدني\\nتُطلب في S2 وS3 بأحد شرطين مستقلين:\\n- النشاط يستوجبها [QA-MOCI-PROCEDURES#p15:8]\\n- المساحة 250م² أو أكثر [QA-MOCI-PROCEDURES#p15:8]\\n\\n**قاعدة المجمعات التجارية — فارق جوهري بين الإصدار والتجديد:**\\n- عند **الإصدار**: يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]\\n- عند **التجديد**: يُطلب دفاع باسم الشركة ذاتها [QA-MOCI-PROCEDURES#p15:15]\\n\\n### 3-ب. سند الملكية\\nيسقط إذا كان الموقّع في إقرار العلاقة الإيجارية مطابقاً لاسم مالك العقار في شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:7].\\n\\n### 3-ج. شهادة إتمام البناء — استثناء المنطقة الغربية\\nيُستثنى منها في المناطق الخارجية التابعة للمنطقة الغربية عند توفر بديل (خارطة/كروكي معتمد من البلدية، أو سند ملكية موضح به محلات، أو رقم مكرمة أميرية) [QA-MOCI-PROCEDURES#p15:17].\\n\\n### 3-د. الكروكي المصدق من البلدية\\nفقط عند تصنيف الموقع كشك [QA-MOCI-PROCEDURES#p15:13].\\n\\n### 3-هـ. التخويل العقاري\\nعند الإيجار من الباطن أو حين يكون الموقّع وكيلاً [QA-MOCI-PROCEDURES#p15:3-4].\\n\\n### 3-و. المناطق الخاصة (أكبر متغير)\\nلكل منطقة (صناعية/سياحية/لوجستية) بدائل خاصة موثقة في workflow.json تحت `special_locations`. هذا أبرز متغير يتوقف كلياً على تحديد الموقع الجغرافي (U2).\\n\\n---\\n\\n## 4. المسائل الغير محسومة (unknown_inputs)\\n\\nالمسائل التالية **تبقى معلقة** لعدم تحديد بيانات المنشأة:\\n\\n| الرمز | المسألة | الأثر الرئيسي |\\n|---|---|---|\\n| U1 | نوع النشاط | موافقات خارجية (D5)، دفاع مدني بطبيعة النشاط (D2)، استثناء المكتب الإداري/التجاري من S1 |\\n| U2 | الموقع الجغرافي | تحديد نمط الموقع كاملاً وقائمة المستندات الخاصة |\\n| U3 | المساحة (م²) | تفعيل حد 250م² للدفاع المدني (D2) |\\n| U4 | الشكل القانوني | مستندات التأسيس، التصريح بالمستفيد الحقيقي في S3 |\\n| U5 | تصنيف الموقع | اشتراط الكروكي للكشك (D6) |\\n| U6 | جنسية الشركاء | استثناء المؤسسة الفردية، وثائق الشركاء الأجانب |\\n\\n---\\n\\n## 5. ما يبقى خارج نطاق الدليل\\n\\n- **الرسوم:** الدليل لا يذكر رسوماً محددة.\\n- **مدة المعالجة الفعلية:** لم تُحدَّد مدد معالجة الطلبات.\\n- **قائمة الأنشطة المقيدة:** الدليل يُشير إلى «موافقة الجهة المختصة» دون تعداد شامل للأنشطة المعنية.\\n- **إمكانية التقديم للرخصة النهائية قبل انتهاء S1:** الصياغة في [QA-MOCI-PROCEDURES#p55:9] تُفهم منها هذه الإمكانية لكنها ليست قاطعة تماماً.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_27YWAjGdZM8ZXCO88lBV44",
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
          "toolUseId": "tooluse_27YWAjGdZM8ZXCO88lBV44",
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
  "number": 41,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 79627,
    "output_tokens": 7081,
    "total_tokens": 86708,
    "provider_total_tokens": 86708,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 68859,
    "cache_write_input_tokens": 10767
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 54.153465333999975
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول حفظ الملفين منفصلَين في مرحلتين متتاليتين."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "qatar-workflow-json-only-v1",
              "texts": "[\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\\"source\\\": \\\"QA-MOCI-PROCEDURES\\\", \\\"note\\\": \\\"لا نشاط ولا موقع ولا مساحة محددة\\\"},\\n  \\\"construction_validity_years\\\": 1,\\n  \\\"civil_defence_area_threshold\\\": 250,\\n  \\\"stages\\\": [\\n    {\\n      \\\"id\\\": \\\"S0\\\", \\\"name\\\": \\\"تأسيس الكيان القانوني والاسم التجاري\\\",\\n      \\\"sub_tasks\\\": [\\n        {\\n          \\\"id\\\": \\\"S0-A\\\", \\\"name\\\": \\\"اختيار الاسم التجاري\\\",\\n          \\\"rules\\\": [\\n            \\\"غير مسجل بنفس النشاط [QA-MOCI-PROCEDURES#p4:4-6]\\\",\\n            \\\"مقرون بغرض الشركة [QA-MOCI-PROCEDURES#p4:13-15]\\\",\\n            \\\"بلا أسماء الله أو دول أو شعارات [QA-MOCI-PROCEDURES#p4:16-18]\\\",\\n            \\\"لا يطابق علامة تجارية [QA-MOCI-PROCEDURES#p4:22-28]\\\",\\n            \\\"قطر/الوطنية/العامة محظورة إلا مع الحكومة [QA-MOCI-PROCEDURES#p5:39-43]\\\"\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-B\\\", \\\"name\\\": \\\"التأسيس حسب الشكل القانوني\\\",\\n          \\\"variants\\\": [\\n            {\\n              \\\"entity_type\\\": \\\"مؤسسة فردية\\\",\\n              \\\"docs\\\": [\\n                \\\"بطاقة شخصية قطرية أو خليجية [QA-MOCI-PROCEDURES#p11:15]\\\",\\n                \\\"توكيل + موافقة المخول إن لم يكن المالك [QA-MOCI-PROCEDURES#p11:13-14]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"قطريون وخليجيون فقط [QA-MOCI-PROCEDURES#p11:9]\\\",\\n                \\\"عمر 18+ [QA-MOCI-PROCEDURES#p11:11]\\\",\\n                \\\"مؤسسة واحدة فقط للشخص [QA-MOCI-PROCEDURES#p11:9]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة ذ.م.م\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p12:12]\\\",\\n                \\\"وثيقة تأسيس مصادقة + موثقة وزارة العدل [QA-MOCI-PROCEDURES#p12:18]\\\",\\n                \\\"جواز سفر الشركاء الأجانب + ترجمة عربية [QA-MOCI-PROCEDURES#p12:16-17]\\\",\\n                \\\"موافقة المخول بالتوقيع إن لم يكن الشركاء [QA-MOCI-PROCEDURES#p12:15]\\\"\\n              ],\\n              \\\"conditions\\\": [\\\"الشركاء لا يزيدون عن 50 [QA-MOCI-PROCEDURES#p12:8-9]\\\"]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة تضامن\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p13:11]\\\",\\n                \\\"عقد تأسيس مصادق + موثق وزارة العدل [QA-MOCI-PROCEDURES#p13:16-17]\\\",\\n                \\\"جواز سفر للشركاء والمخولين [QA-MOCI-PROCEDURES#p13:15]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة توصية بسيطة\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p14:16]\\\",\\n                \\\"عقد تأسيس موثق مصادق + موثق وزارة العدل [QA-MOCI-PROCEDURES#p14:21-22]\\\",\\n                \\\"جواز سفر للشركاء والمخولين [QA-MOCI-PROCEDURES#p14:20]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"الموصي لا يُذكر في الاسم [QA-MOCI-PROCEDURES#p6:26]\\\",\\n                \\\"الموصي لا يتدخل في الإدارة [QA-MOCI-PROCEDURES#p14:12-13]\\\"\\n              ]\\n            }\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-C\\\", \\\"name\\\": \\\"موافقة الجهة المختصة — مشروطة\\\",\\n          \\\"condition\\\": \\\"إذا كان النشاط يستوجب موافقة خارجية\\\",\\n          \\\"docs_if_required\\\": [\\\"موافقة الجهة قبل التأسيس أو تحويل عبر النظام [QA-MOCI-PROCEDURES#p11:18-19]\\\"]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S1\\\", \\\"name\\\": \\\"رخصة تحت الإنشاء — المرحلة الأولى\\\",\\n      \\\"validity_years\\\": 1,\\n      \\\"renewable\\\": false,\\n      \\\"renewal_exception\\\": \\\"بموافقة مدير الإدارة فقط [QA-MOCI-PROCEDURES#p54:6-7]\\\",\\n      \\\"exclusions\\\": [\\\"لا تصدر لمكتب إداري أو تجاري [QA-MOCI-PROCEDURES#p54:4-5]\\\"],\\n      \\\"scope_note\\\": \\\"ليست تصريح مزاولة؛ مهلة لتأسيس الموقع والموافقات [QA-MOCI-PROCEDURES#p54:10-12]\\\",\\n      \\\"address_annotation\\\": \\\"[QA-MOCI-PROCEDURES#p54:17-18]\\\",\\n      \\\"mandatory_docs\\\": [\\n        {\\\"doc\\\": \\\"نموذج طلب رخصة تحت الإنشاء\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:3]\\\"},\\n        {\\\"doc\\\": \\\"شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:4]\\\",\\n         \\\"alternatives\\\": [\\\"شهادة إتمام بناء\\\", \\\"رخصة بناء\\\", \\\"عقد مع الدولة\\\"]},\\n        {\\\"doc\\\": \\\"إقرار علاقة إيجارية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:5]\\\"},\\n        {\\\"doc\\\": \\\"صورة إثبات الشخصية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:6]\\\"}\\n      ],\\n      \\\"deferred_to_S2\\\": [\\n        \\\"الموافقات الخارجية [QA-MOCI-PROCEDURES#p54:8-9]\\\",\\n        \\\"شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p55:10]\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S2\\\", \\\"name\\\": \\\"الرخصة التجارية النهائية — المرحلة الثانية\\\",\\n      \\\"trigger\\\": \\\"انتهاء S1 أو اكتمال المستندات قبله [QA-MOCI-PROCEDURES#p55:9]\\\",\\n      \\\"mandatory_docs\\\": [\\n        {\\\"doc\\\": \\\"إقرار علاقة إيجارية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\", \\\"conditional\\\": false},\\n        {\\\"doc\\\": \\\"شهادة إتمام بناء\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:5]\\\", \\\"conditional\\\": false,\\n         \\\"exception\\\": \\\"المنطقة الغربية: تُستثنى إن وُجد خارطة معتمدة أو سند ملكية موضح أو مكرمة أميرية [QA-MOCI-PROCEDURES#p15:17]\\\"},\\n        {\\\"doc\\\": \\\"سند الملكية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:6-7]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"يسقط إن كان الموقع على الإقرار = مالك العقار في شهادة إتمام البناء\\\"},\\n        {\\\"doc\\\": \\\"شهادة الدفاع المدني\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:8]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"النشاط يستوجبها أو المساحة 250م+\\\",\\n         \\\"mall_note\\\": \\\"إصدار: يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]; تجديد: دفاع باسم الشركة [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n        {\\\"doc\\\": \\\"صور بطاقات مالك العقار (لمطابقة التوقيع فقط)\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:9-10]\\\", \\\"conditional\\\": false},\\n        {\\\"doc\\\": \\\"لوحة عنواني\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:12]\\\", \\\"conditional\\\": false},\\n        {\\\"doc\\\": \\\"موافقات جهات خارجية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:11]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"حسب النشاط\\\"},\\n        {\\\"doc\\\": \\\"كروكي مصدق من البلدية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:13]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"فقط إذا كان تصنيف الموقع كشك\\\"},\\n        {\\\"doc\\\": \\\"إقرار تخويل عقارات أو توكيل موثق أو تفويض كتابي\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"الإيجار من الباطن أو الموقع وكيل\\\"}\\n      ],\\n      \\\"special_locations\\\": [\\n        {\\\"type\\\": \\\"فلل خدمية\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"تقرير مساحي للقسيمة [QA-MOCI-PROCEDURES#p16:10]\\\",\\n           \\\"موافقة الدفاع المدني [QA-MOCI-PROCEDURES#p16:12]\\\",\\n           \\\"موافقة المرور [QA-MOCI-PROCEDURES#p16:13]\\\",\\n           \\\"تعهد إخلاء عند شكوى الجار [QA-MOCI-PROCEDURES#p16:15]\\\"\\n         ],\\n         \\\"note\\\": \\\"لا تطبق على الفلل الإدارية والتجارية [QA-MOCI-PROCEDURES#p16:28-29]\\\"\\n        },\\n        {\\\"type\\\": \\\"المنطقة الصناعية (57)\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"موافقة بلدية الصناعية تنوب عن إتمام البناء [QA-MOCI-PROCEDURES#p50:10-11]\\\",\\n           \\\"إقرار إيجاري مختوم بلدية الصناعية [QA-MOCI-PROCEDURES#p50:12]\\\",\\n           \\\"دفاع مدني للورش والمصانع [QA-MOCI-PROCEDURES#p50:13]\\\"\\n         ]\\n        },\\n        {\\\"type\\\": \\\"المناطق اللوجستية (91)\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"إقرار إيجاري مختوم من (مناطق) [QA-MOCI-PROCEDURES#p51:9]\\\",\\n           \\\"شهادة إتمام بناء موضح بها النشاط [QA-MOCI-PROCEDURES#p51:10]\\\",\\n           \\\"دفاع مدني للورش والمصانع والمخازن [QA-MOCI-PROCEDURES#p51:11]\\\"\\n         ]\\n        },\\n        {\\\"type\\\": \\\"المناطق السياحية (مشيرب/كتارا/اللؤلؤة/لوسيل/أسباير/متحف إسلامي)\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"شهادة إتمام بناء [QA-MOCI-PROCEDURES#p50:20]\\\",\\n           \\\"سند ملكية [QA-MOCI-PROCEDURES#p50:21]\\\",\\n           \\\"دفاع مدني عند 250م+ أو اشتراط النشاط [QA-MOCI-PROCEDURES#p50:22]\\\",\\n           \\\"إقرار علاقة إيجارية [QA-MOCI-PROCEDURES#p50:23]\\\"\\n         ],\\n         \\\"notes\\\": [\\n           \\\"المكتب الهندسي: لا إتمام بناء ولا سند [QA-MOCI-PROCEDURES#p50:26]\\\",\\n           \\\"اللؤلؤة: خريطة مختومة من المتحدة للتنمية [QA-MOCI-PROCEDURES#p50:27]\\\",\\n           \\\"الفنادق: كتاب هيئة السياحة + نظم أمنية الداخلية [QA-MOCI-PROCEDURES#p50:24]\\\"\\n         ]\\n        },\\n        {\\\"type\\\": \\\"المنطقة الصناعية (81) مصانع\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"دفاع مدني [QA-MOCI-PROCEDURES#p51:15]\\\",\\n           \\\"إقرار إيجاري مختوم وزارة التجارة/التنمية الصناعية [QA-MOCI-PROCEDURES#p51:16]\\\",\\n           \\\"شهادة إتمام بناء للمصانع [QA-MOCI-PROCEDURES#p51:17]\\\",\\n           \\\"موافقة مبدئية وزارة البيئة [QA-MOCI-PROCEDURES#p51:18]\\\",\\n           \\\"موافقة التنمية الصناعية [QA-MOCI-PROCEDURES#p51:19]\\\"\\n         ]\\n        },\\n        {\\\"type\\\": \\\"منطقة مسيعيد (92-93-94)\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"إقرار إيجاري مختوم من مناطق أو إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:20]\\\",\\n           \\\"دفاع مدني [QA-MOCI-PROCEDURES#p52:21]\\\",\\n           \\\"شهادة إتمام بناء أو موافقة إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:22]\\\",\\n           \\\"موافقة مبدئية وزارة البيئة للمصانع [QA-MOCI-PROCEDURES#p52:23]\\\",\\n           \\\"موافقة التنمية الصناعية [QA-MOCI-PROCEDURES#p52:24]\\\"\\n         ]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S3\\\", \\\"name\\\": \\\"تجديد السجل التجاري والرخصة التجارية\\\",\\n      \\\"max_renewal_years\\\": 5,\\n      \\\"renewal_ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:11-13]\\\",\\n      \\\"docs_by_entity\\\": [\\n        {\\\"entity\\\": \\\"مؤسسة فردية\\\",\\n         \\\"docs\\\": [{\\\"doc\\\": \\\"موافقة الجهة المختصة إن اشترط النشاط\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:8-9]\\\", \\\"conditional\\\": true}]\\n        },\\n        {\\\"entity\\\": \\\"شركة ذ.م.م / تضامن / توصية بسيطة\\\",\\n         \\\"docs\\\": [\\n           {\\\"doc\\\": \\\"التصريح بالمستفيد الحقيقي\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:22]\\\", \\\"conditional\\\": false},\\n           {\\\"doc\\\": \\\"موافقة الجهات المختصة إن اشترط النشاط\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:23-24]\\\", \\\"conditional\\\": true}\\n         ]\\n        }\\n      ],\\n      \\\"licence_renewal_docs\\\": [\\n        {\\\"doc\\\": \\\"شهادة الدفاع المدني\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:10]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"النشاط أو المساحة 250م+ — في المجمعات التجارية تُطلب باسم الشركة لا المجمع [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n        {\\\"doc\\\": \\\"موافقات الجهات الخارجية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:11]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"إذا اشترط النشاط\\\"}\\n      ]\\n    }\\n  ],\\n  \\\"decisions\\\": [\\n    {\\\"id\\\": \\\"D1\\\", \\\"q\\\": \\\"أي وثيقة موقعية في S1؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"شهادة إتمام بناء\\\", \\\"then\\\": \\\"ترفق في S1\\\"},\\n       {\\\"if\\\": \\\"رخصة بناء\\\", \\\"then\\\": \\\"ترفق في S1؛ شهادة إتمام البناء تستكمل في S2 [QA-MOCI-PROCEDURES#p55:4,11]\\\"},\\n       {\\\"if\\\": \\\"عقد مع الدولة\\\", \\\"then\\\": \\\"يكفي في S1\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D2\\\", \\\"q\\\": \\\"هل المساحة 250م² أو أكثر؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"أقل من 250م²\\\", \\\"then\\\": \\\"دفاع مدني غير مطلوب ما لم يشترطه النشاط\\\"},\\n       {\\\"if\\\": \\\"250م² فأكثر\\\", \\\"then\\\": \\\"دفاع مدني مطلوب [QA-MOCI-PROCEDURES#p15:8]\\\"},\\n       {\\\"if\\\": \\\"غير محدد\\\", \\\"then\\\": \\\"القرار معلق — U3\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D3\\\", \\\"q\\\": \\\"هل الموقع داخل مجمع تجاري؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"نعم — إصدار\\\", \\\"then\\\": \\\"يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]\\\"},\\n       {\\\"if\\\": \\\"نعم — تجديد\\\", \\\"then\\\": \\\"دفاع باسم الشركة مطلوب [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n       {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"القاعدة العامة\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D4\\\", \\\"q\\\": \\\"هل الموقع في المنطقة الغربية الخارجية؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"نعم + بديل (خارطة/سند/مكرمة)\\\", \\\"then\\\": \\\"يستثنى من شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:17]\\\"},\\n       {\\\"if\\\": \\\"لا أو لا بديل\\\", \\\"then\\\": \\\"شهادة إتمام البناء مطلوبة\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D5\\\", \\\"q\\\": \\\"هل النشاط يستوجب موافقات خارجية؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"نعم\\\", \\\"then\\\": \\\"ترفق في S2 والتجديد\\\"},\\n       {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"لا موافقات خارجية\\\"},\\n       {\\\"if\\\": \\\"غير محدد — U1\\\", \\\"then\\\": \\\"القرار معلق\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D6\\\", \\\"q\\\": \\\"هل تصنيف الموقع كشك؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"نعم\\\", \\\"then\\\": \\\"كروكي مصدق من البلدية [QA-MOCI-PROCEDURES#p15:13]\\\"},\\n       {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"لا كروكي\\\"},\\n       {\\\"if\\\": \\\"غير محدد — U5\\\", \\\"then\\\": \\\"القرار معلق\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D7\\\", \\\"q\\\": \\\"ما حالة المستندات عند انتهاء S1؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"اكتملت قبل انتهاء السنة\\\", \\\"then\\\": \\\"يتقدم للرخصة النهائية فوراً\\\"},\\n       {\\\"if\\\": \\\"لم تكتمل والسنة انتهت\\\", \\\"then\\\": \\\"لا تجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7]\\\"},\\n       {\\\"if\\\": \\\"النشاط مكتب إداري/تجاري\\\", \\\"then\\\": \\\"S1 غير متاحة [QA-MOCI-PROCEDURES#p54:4-5]\\\"}\\n     ]\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": [\\n    {\\\"id\\\": \\\"U1\\\", \\\"field\\\": \\\"نوع النشاط التجاري\\\",\\n     \\\"impact\\\": [\\\"موافقات خارجية D5\\\", \\\"دفاع مدني بطبيعة النشاط D2\\\", \\\"استثناء المكتب الإداري/التجاري من S1 [QA-MOCI-PROCEDURES#p54:4-5]\\\"]},\\n    {\\\"id\\\": \\\"U2\\\", \\\"field\\\": \\\"موقع المنشأة الجغرافي\\\",\\n     \\\"impact\\\": [\\\"تحديد نمط الموقع وقائمة المستندات الخاصة (S2 special_locations)\\\", \\\"تطبيق D3 وD4\\\"]},\\n    {\\\"id\\\": \\\"U3\\\", \\\"field\\\": \\\"مساحة الموقع (م²)\\\",\\n     \\\"impact\\\": [\\\"تفعيل حد 250م² للدفاع المدني D2\\\"]},\\n    {\\\"id\\\": \\\"U4\\\", \\\"field\\\": \\\"الشكل القانوني\\\",\\n     \\\"impact\\\": [\\\"مستندات التأسيس S0-B\\\", \\\"التصريح بالمستفيد الحقيقي في S3 للشركات\\\"]},\\n    {\\\"id\\\": \\\"U5\\\", \\\"field\\\": \\\"تصنيف الموقع\\\",\\n     \\\"impact\\\": [\\\"كروكي للكشك D6\\\"]},\\n    {\\\"id\\\": \\\"U6\\\", \\\"field\\\": \\\"جنسية الشركاء\\\",\\n     \\\"impact\\\": [\\n       \\\"المؤسسة الفردية للقطريين والخليجيين فقط [QA-MOCI-PROCEDURES#p11:9]\\\",\\n       \\\"الأجانب: جواز موثق من سفارة قطر + ترجمة [QA-MOCI-PROCEDURES#p12:16-17]\\\"\\n     ]}\\n  ]\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_cehvU7SUsvInekhBNzR6qP",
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
        "inputTokens": 10767,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 68859,
    "cacheReadInputTokens": 68859,
    "cacheWriteInputTokenCount": 10767,
    "cacheWriteInputTokens": 10767,
    "inputTokens": 1,
    "outputTokens": 7081,
    "serverToolUsage": {},
    "totalTokens": 86708
  },
  "metrics": {
    "latencyMs": 53567
  }
}
```

### Model text, verbatim

سأحاول حفظ الملفين منفصلَين في مرحلتين متتاليتين.
## API call 42

[Full submitted request](api_calls/042.request.json) · No provider response retained.

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "سأحاول حفظ الملفين منفصلَين في مرحلتين متتاليتين."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "qatar-workflow-json-only-v1",
            "texts": "[\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"_meta\\\": {\\\"source\\\": \\\"QA-MOCI-PROCEDURES\\\", \\\"note\\\": \\\"لا نشاط ولا موقع ولا مساحة محددة\\\"},\\n  \\\"construction_validity_years\\\": 1,\\n  \\\"civil_defence_area_threshold\\\": 250,\\n  \\\"stages\\\": [\\n    {\\n      \\\"id\\\": \\\"S0\\\", \\\"name\\\": \\\"تأسيس الكيان القانوني والاسم التجاري\\\",\\n      \\\"sub_tasks\\\": [\\n        {\\n          \\\"id\\\": \\\"S0-A\\\", \\\"name\\\": \\\"اختيار الاسم التجاري\\\",\\n          \\\"rules\\\": [\\n            \\\"غير مسجل بنفس النشاط [QA-MOCI-PROCEDURES#p4:4-6]\\\",\\n            \\\"مقرون بغرض الشركة [QA-MOCI-PROCEDURES#p4:13-15]\\\",\\n            \\\"بلا أسماء الله أو دول أو شعارات [QA-MOCI-PROCEDURES#p4:16-18]\\\",\\n            \\\"لا يطابق علامة تجارية [QA-MOCI-PROCEDURES#p4:22-28]\\\",\\n            \\\"قطر/الوطنية/العامة محظورة إلا مع الحكومة [QA-MOCI-PROCEDURES#p5:39-43]\\\"\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-B\\\", \\\"name\\\": \\\"التأسيس حسب الشكل القانوني\\\",\\n          \\\"variants\\\": [\\n            {\\n              \\\"entity_type\\\": \\\"مؤسسة فردية\\\",\\n              \\\"docs\\\": [\\n                \\\"بطاقة شخصية قطرية أو خليجية [QA-MOCI-PROCEDURES#p11:15]\\\",\\n                \\\"توكيل + موافقة المخول إن لم يكن المالك [QA-MOCI-PROCEDURES#p11:13-14]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"قطريون وخليجيون فقط [QA-MOCI-PROCEDURES#p11:9]\\\",\\n                \\\"عمر 18+ [QA-MOCI-PROCEDURES#p11:11]\\\",\\n                \\\"مؤسسة واحدة فقط للشخص [QA-MOCI-PROCEDURES#p11:9]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة ذ.م.م\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p12:12]\\\",\\n                \\\"وثيقة تأسيس مصادقة + موثقة وزارة العدل [QA-MOCI-PROCEDURES#p12:18]\\\",\\n                \\\"جواز سفر الشركاء الأجانب + ترجمة عربية [QA-MOCI-PROCEDURES#p12:16-17]\\\",\\n                \\\"موافقة المخول بالتوقيع إن لم يكن الشركاء [QA-MOCI-PROCEDURES#p12:15]\\\"\\n              ],\\n              \\\"conditions\\\": [\\\"الشركاء لا يزيدون عن 50 [QA-MOCI-PROCEDURES#p12:8-9]\\\"]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة تضامن\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p13:11]\\\",\\n                \\\"عقد تأسيس مصادق + موثق وزارة العدل [QA-MOCI-PROCEDURES#p13:16-17]\\\",\\n                \\\"جواز سفر للشركاء والمخولين [QA-MOCI-PROCEDURES#p13:15]\\\"\\n              ]\\n            },\\n            {\\n              \\\"entity_type\\\": \\\"شركة توصية بسيطة\\\",\\n              \\\"docs\\\": [\\n                \\\"التصريح بالمستفيد الحقيقي [QA-MOCI-PROCEDURES#p14:16]\\\",\\n                \\\"عقد تأسيس موثق مصادق + موثق وزارة العدل [QA-MOCI-PROCEDURES#p14:21-22]\\\",\\n                \\\"جواز سفر للشركاء والمخولين [QA-MOCI-PROCEDURES#p14:20]\\\"\\n              ],\\n              \\\"conditions\\\": [\\n                \\\"الموصي لا يُذكر في الاسم [QA-MOCI-PROCEDURES#p6:26]\\\",\\n                \\\"الموصي لا يتدخل في الإدارة [QA-MOCI-PROCEDURES#p14:12-13]\\\"\\n              ]\\n            }\\n          ]\\n        },\\n        {\\n          \\\"id\\\": \\\"S0-C\\\", \\\"name\\\": \\\"موافقة الجهة المختصة — مشروطة\\\",\\n          \\\"condition\\\": \\\"إذا كان النشاط يستوجب موافقة خارجية\\\",\\n          \\\"docs_if_required\\\": [\\\"موافقة الجهة قبل التأسيس أو تحويل عبر النظام [QA-MOCI-PROCEDURES#p11:18-19]\\\"]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S1\\\", \\\"name\\\": \\\"رخصة تحت الإنشاء — المرحلة الأولى\\\",\\n      \\\"validity_years\\\": 1,\\n      \\\"renewable\\\": false,\\n      \\\"renewal_exception\\\": \\\"بموافقة مدير الإدارة فقط [QA-MOCI-PROCEDURES#p54:6-7]\\\",\\n      \\\"exclusions\\\": [\\\"لا تصدر لمكتب إداري أو تجاري [QA-MOCI-PROCEDURES#p54:4-5]\\\"],\\n      \\\"scope_note\\\": \\\"ليست تصريح مزاولة؛ مهلة لتأسيس الموقع والموافقات [QA-MOCI-PROCEDURES#p54:10-12]\\\",\\n      \\\"address_annotation\\\": \\\"[QA-MOCI-PROCEDURES#p54:17-18]\\\",\\n      \\\"mandatory_docs\\\": [\\n        {\\\"doc\\\": \\\"نموذج طلب رخصة تحت الإنشاء\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:3]\\\"},\\n        {\\\"doc\\\": \\\"شهادة إتمام بناء أو رخصة بناء أو عقد مع الدولة\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:4]\\\",\\n         \\\"alternatives\\\": [\\\"شهادة إتمام بناء\\\", \\\"رخصة بناء\\\", \\\"عقد مع الدولة\\\"]},\\n        {\\\"doc\\\": \\\"إقرار علاقة إيجارية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:5]\\\"},\\n        {\\\"doc\\\": \\\"صورة إثبات الشخصية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p55:6]\\\"}\\n      ],\\n      \\\"deferred_to_S2\\\": [\\n        \\\"الموافقات الخارجية [QA-MOCI-PROCEDURES#p54:8-9]\\\",\\n        \\\"شهادة الدفاع المدني [QA-MOCI-PROCEDURES#p55:10]\\\"\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S2\\\", \\\"name\\\": \\\"الرخصة التجارية النهائية — المرحلة الثانية\\\",\\n      \\\"trigger\\\": \\\"انتهاء S1 أو اكتمال المستندات قبله [QA-MOCI-PROCEDURES#p55:9]\\\",\\n      \\\"mandatory_docs\\\": [\\n        {\\\"doc\\\": \\\"إقرار علاقة إيجارية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\", \\\"conditional\\\": false},\\n        {\\\"doc\\\": \\\"شهادة إتمام بناء\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:5]\\\", \\\"conditional\\\": false,\\n         \\\"exception\\\": \\\"المنطقة الغربية: تُستثنى إن وُجد خارطة معتمدة أو سند ملكية موضح أو مكرمة أميرية [QA-MOCI-PROCEDURES#p15:17]\\\"},\\n        {\\\"doc\\\": \\\"سند الملكية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:6-7]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"يسقط إن كان الموقع على الإقرار = مالك العقار في شهادة إتمام البناء\\\"},\\n        {\\\"doc\\\": \\\"شهادة الدفاع المدني\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:8]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"النشاط يستوجبها أو المساحة 250م+\\\",\\n         \\\"mall_note\\\": \\\"إصدار: يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]; تجديد: دفاع باسم الشركة [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n        {\\\"doc\\\": \\\"صور بطاقات مالك العقار (لمطابقة التوقيع فقط)\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:9-10]\\\", \\\"conditional\\\": false},\\n        {\\\"doc\\\": \\\"لوحة عنواني\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:12]\\\", \\\"conditional\\\": false},\\n        {\\\"doc\\\": \\\"موافقات جهات خارجية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:11]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"حسب النشاط\\\"},\\n        {\\\"doc\\\": \\\"كروكي مصدق من البلدية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:13]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"فقط إذا كان تصنيف الموقع كشك\\\"},\\n        {\\\"doc\\\": \\\"إقرار تخويل عقارات أو توكيل موثق أو تفويض كتابي\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p15:3-4]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"الإيجار من الباطن أو الموقع وكيل\\\"}\\n      ],\\n      \\\"special_locations\\\": [\\n        {\\\"type\\\": \\\"فلل خدمية\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"تقرير مساحي للقسيمة [QA-MOCI-PROCEDURES#p16:10]\\\",\\n           \\\"موافقة الدفاع المدني [QA-MOCI-PROCEDURES#p16:12]\\\",\\n           \\\"موافقة المرور [QA-MOCI-PROCEDURES#p16:13]\\\",\\n           \\\"تعهد إخلاء عند شكوى الجار [QA-MOCI-PROCEDURES#p16:15]\\\"\\n         ],\\n         \\\"note\\\": \\\"لا تطبق على الفلل الإدارية والتجارية [QA-MOCI-PROCEDURES#p16:28-29]\\\"\\n        },\\n        {\\\"type\\\": \\\"المنطقة الصناعية (57)\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"موافقة بلدية الصناعية تنوب عن إتمام البناء [QA-MOCI-PROCEDURES#p50:10-11]\\\",\\n           \\\"إقرار إيجاري مختوم بلدية الصناعية [QA-MOCI-PROCEDURES#p50:12]\\\",\\n           \\\"دفاع مدني للورش والمصانع [QA-MOCI-PROCEDURES#p50:13]\\\"\\n         ]\\n        },\\n        {\\\"type\\\": \\\"المناطق اللوجستية (91)\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"إقرار إيجاري مختوم من (مناطق) [QA-MOCI-PROCEDURES#p51:9]\\\",\\n           \\\"شهادة إتمام بناء موضح بها النشاط [QA-MOCI-PROCEDURES#p51:10]\\\",\\n           \\\"دفاع مدني للورش والمصانع والمخازن [QA-MOCI-PROCEDURES#p51:11]\\\"\\n         ]\\n        },\\n        {\\\"type\\\": \\\"المناطق السياحية (مشيرب/كتارا/اللؤلؤة/لوسيل/أسباير/متحف إسلامي)\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"شهادة إتمام بناء [QA-MOCI-PROCEDURES#p50:20]\\\",\\n           \\\"سند ملكية [QA-MOCI-PROCEDURES#p50:21]\\\",\\n           \\\"دفاع مدني عند 250م+ أو اشتراط النشاط [QA-MOCI-PROCEDURES#p50:22]\\\",\\n           \\\"إقرار علاقة إيجارية [QA-MOCI-PROCEDURES#p50:23]\\\"\\n         ],\\n         \\\"notes\\\": [\\n           \\\"المكتب الهندسي: لا إتمام بناء ولا سند [QA-MOCI-PROCEDURES#p50:26]\\\",\\n           \\\"اللؤلؤة: خريطة مختومة من المتحدة للتنمية [QA-MOCI-PROCEDURES#p50:27]\\\",\\n           \\\"الفنادق: كتاب هيئة السياحة + نظم أمنية الداخلية [QA-MOCI-PROCEDURES#p50:24]\\\"\\n         ]\\n        },\\n        {\\\"type\\\": \\\"المنطقة الصناعية (81) مصانع\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"دفاع مدني [QA-MOCI-PROCEDURES#p51:15]\\\",\\n           \\\"إقرار إيجاري مختوم وزارة التجارة/التنمية الصناعية [QA-MOCI-PROCEDURES#p51:16]\\\",\\n           \\\"شهادة إتمام بناء للمصانع [QA-MOCI-PROCEDURES#p51:17]\\\",\\n           \\\"موافقة مبدئية وزارة البيئة [QA-MOCI-PROCEDURES#p51:18]\\\",\\n           \\\"موافقة التنمية الصناعية [QA-MOCI-PROCEDURES#p51:19]\\\"\\n         ]\\n        },\\n        {\\\"type\\\": \\\"منطقة مسيعيد (92-93-94)\\\",\\n         \\\"extra_docs\\\": [\\n           \\\"إقرار إيجاري مختوم من مناطق أو إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:20]\\\",\\n           \\\"دفاع مدني [QA-MOCI-PROCEDURES#p52:21]\\\",\\n           \\\"شهادة إتمام بناء أو موافقة إدارة مسيعيد [QA-MOCI-PROCEDURES#p52:22]\\\",\\n           \\\"موافقة مبدئية وزارة البيئة للمصانع [QA-MOCI-PROCEDURES#p52:23]\\\",\\n           \\\"موافقة التنمية الصناعية [QA-MOCI-PROCEDURES#p52:24]\\\"\\n         ]\\n        }\\n      ]\\n    },\\n    {\\n      \\\"id\\\": \\\"S3\\\", \\\"name\\\": \\\"تجديد السجل التجاري والرخصة التجارية\\\",\\n      \\\"max_renewal_years\\\": 5,\\n      \\\"renewal_ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:11-13]\\\",\\n      \\\"docs_by_entity\\\": [\\n        {\\\"entity\\\": \\\"مؤسسة فردية\\\",\\n         \\\"docs\\\": [{\\\"doc\\\": \\\"موافقة الجهة المختصة إن اشترط النشاط\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:8-9]\\\", \\\"conditional\\\": true}]\\n        },\\n        {\\\"entity\\\": \\\"شركة ذ.م.م / تضامن / توصية بسيطة\\\",\\n         \\\"docs\\\": [\\n           {\\\"doc\\\": \\\"التصريح بالمستفيد الحقيقي\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:22]\\\", \\\"conditional\\\": false},\\n           {\\\"doc\\\": \\\"موافقة الجهات المختصة إن اشترط النشاط\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p47:23-24]\\\", \\\"conditional\\\": true}\\n         ]\\n        }\\n      ],\\n      \\\"licence_renewal_docs\\\": [\\n        {\\\"doc\\\": \\\"شهادة الدفاع المدني\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:10]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"النشاط أو المساحة 250م+ — في المجمعات التجارية تُطلب باسم الشركة لا المجمع [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n        {\\\"doc\\\": \\\"موافقات الجهات الخارجية\\\", \\\"ref\\\": \\\"[QA-MOCI-PROCEDURES#p48:11]\\\", \\\"conditional\\\": true,\\n         \\\"condition\\\": \\\"إذا اشترط النشاط\\\"}\\n      ]\\n    }\\n  ],\\n  \\\"decisions\\\": [\\n    {\\\"id\\\": \\\"D1\\\", \\\"q\\\": \\\"أي وثيقة موقعية في S1؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"شهادة إتمام بناء\\\", \\\"then\\\": \\\"ترفق في S1\\\"},\\n       {\\\"if\\\": \\\"رخصة بناء\\\", \\\"then\\\": \\\"ترفق في S1؛ شهادة إتمام البناء تستكمل في S2 [QA-MOCI-PROCEDURES#p55:4,11]\\\"},\\n       {\\\"if\\\": \\\"عقد مع الدولة\\\", \\\"then\\\": \\\"يكفي في S1\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D2\\\", \\\"q\\\": \\\"هل المساحة 250م² أو أكثر؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"أقل من 250م²\\\", \\\"then\\\": \\\"دفاع مدني غير مطلوب ما لم يشترطه النشاط\\\"},\\n       {\\\"if\\\": \\\"250م² فأكثر\\\", \\\"then\\\": \\\"دفاع مدني مطلوب [QA-MOCI-PROCEDURES#p15:8]\\\"},\\n       {\\\"if\\\": \\\"غير محدد\\\", \\\"then\\\": \\\"القرار معلق — U3\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D3\\\", \\\"q\\\": \\\"هل الموقع داخل مجمع تجاري؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"نعم — إصدار\\\", \\\"then\\\": \\\"يكفي دفاع المجمع [QA-MOCI-PROCEDURES#p15:14]\\\"},\\n       {\\\"if\\\": \\\"نعم — تجديد\\\", \\\"then\\\": \\\"دفاع باسم الشركة مطلوب [QA-MOCI-PROCEDURES#p15:15]\\\"},\\n       {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"القاعدة العامة\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D4\\\", \\\"q\\\": \\\"هل الموقع في المنطقة الغربية الخارجية؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"نعم + بديل (خارطة/سند/مكرمة)\\\", \\\"then\\\": \\\"يستثنى من شهادة إتمام البناء [QA-MOCI-PROCEDURES#p15:17]\\\"},\\n       {\\\"if\\\": \\\"لا أو لا بديل\\\", \\\"then\\\": \\\"شهادة إتمام البناء مطلوبة\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D5\\\", \\\"q\\\": \\\"هل النشاط يستوجب موافقات خارجية؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"نعم\\\", \\\"then\\\": \\\"ترفق في S2 والتجديد\\\"},\\n       {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"لا موافقات خارجية\\\"},\\n       {\\\"if\\\": \\\"غير محدد — U1\\\", \\\"then\\\": \\\"القرار معلق\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D6\\\", \\\"q\\\": \\\"هل تصنيف الموقع كشك؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"نعم\\\", \\\"then\\\": \\\"كروكي مصدق من البلدية [QA-MOCI-PROCEDURES#p15:13]\\\"},\\n       {\\\"if\\\": \\\"لا\\\", \\\"then\\\": \\\"لا كروكي\\\"},\\n       {\\\"if\\\": \\\"غير محدد — U5\\\", \\\"then\\\": \\\"القرار معلق\\\"}\\n     ]\\n    },\\n    {\\\"id\\\": \\\"D7\\\", \\\"q\\\": \\\"ما حالة المستندات عند انتهاء S1؟\\\",\\n     \\\"branches\\\": [\\n       {\\\"if\\\": \\\"اكتملت قبل انتهاء السنة\\\", \\\"then\\\": \\\"يتقدم للرخصة النهائية فوراً\\\"},\\n       {\\\"if\\\": \\\"لم تكتمل والسنة انتهت\\\", \\\"then\\\": \\\"لا تجديد إلا بموافقة مدير الإدارة [QA-MOCI-PROCEDURES#p54:6-7]\\\"},\\n       {\\\"if\\\": \\\"النشاط مكتب إداري/تجاري\\\", \\\"then\\\": \\\"S1 غير متاحة [QA-MOCI-PROCEDURES#p54:4-5]\\\"}\\n     ]\\n    }\\n  ],\\n  \\\"unknown_inputs\\\": [\\n    {\\\"id\\\": \\\"U1\\\", \\\"field\\\": \\\"نوع النشاط التجاري\\\",\\n     \\\"impact\\\": [\\\"موافقات خارجية D5\\\", \\\"دفاع مدني بطبيعة النشاط D2\\\", \\\"استثناء المكتب الإداري/التجاري من S1 [QA-MOCI-PROCEDURES#p54:4-5]\\\"]},\\n    {\\\"id\\\": \\\"U2\\\", \\\"field\\\": \\\"موقع المنشأة الجغرافي\\\",\\n     \\\"impact\\\": [\\\"تحديد نمط الموقع وقائمة المستندات الخاصة (S2 special_locations)\\\", \\\"تطبيق D3 وD4\\\"]},\\n    {\\\"id\\\": \\\"U3\\\", \\\"field\\\": \\\"مساحة الموقع (م²)\\\",\\n     \\\"impact\\\": [\\\"تفعيل حد 250م² للدفاع المدني D2\\\"]},\\n    {\\\"id\\\": \\\"U4\\\", \\\"field\\\": \\\"الشكل القانوني\\\",\\n     \\\"impact\\\": [\\\"مستندات التأسيس S0-B\\\", \\\"التصريح بالمستفيد الحقيقي في S3 للشركات\\\"]},\\n    {\\\"id\\\": \\\"U5\\\", \\\"field\\\": \\\"تصنيف الموقع\\\",\\n     \\\"impact\\\": [\\\"كروكي للكشك D6\\\"]},\\n    {\\\"id\\\": \\\"U6\\\", \\\"field\\\": \\\"جنسية الشركاء\\\",\\n     \\\"impact\\\": [\\n       \\\"المؤسسة الفردية للقطريين والخليجيين فقط [QA-MOCI-PROCEDURES#p11:9]\\\",\\n       \\\"الأجانب: جواز موثق من سفارة قطر + ترجمة [QA-MOCI-PROCEDURES#p12:16-17]\\\"\\n     ]}\\n  ]\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_cehvU7SUsvInekhBNzR6qP",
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
          "toolUseId": "tooluse_cehvU7SUsvInekhBNzR6qP",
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
  "status": "infrastructure_error",
  "error": {
    "category": "timeout_or_connection_error",
    "http_status": null,
    "provider_code": null
  },
  "elapsed_seconds": 180.14399434400002
}
```

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 41,
    "agent_steps": 52,
    "user_turns": 0,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 42,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 1476039,
      "output_tokens": 35483,
      "total_tokens": 1511522
    },
    "bedrock_usage": {
      "uncached_input_tokens": null,
      "cache_read_input_tokens": null,
      "cache_write_input_tokens": null,
      "output_tokens": null
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 43,
      "cache_read_input_tokens": 1404284,
      "cache_write_input_tokens": 71712,
      "output_tokens": 35483
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

No workspace files were created in this episode.
