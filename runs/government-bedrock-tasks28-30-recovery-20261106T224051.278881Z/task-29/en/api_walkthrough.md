# Exact Bedrock Converse walkthrough — GOV-TA-AE-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-005-ar",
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
    "conditions_sha256": "9147a84d15bdf6a187a6d4d0ca46f1da64ba41f69543f45971a0e08d4361104e",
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
        "text": "أعد مقارنة قابلة للتدقيق لفئات إصدار تصريح الإقامة في الإمارات: أسرة أجنبي مقيم، ومتقاعد، ومالك عقار. احفظ rules.json بالمفاتيح family,retiree,property_owner,unknown_inputs، مع شروط ووثائق كل فئة والبدائل وعلاقات «أو/و» والآجال ونقطة بدء كل أجل. سجّل القيم الرقمية بالحقول الوصفية التالية حين تنطبق: passport_validity_months,son_age_upper_exclusive,income_with_employer_housing,income_without_employer_housing,completion_days_from_entry,minimum_age_years,minimum_service_years,minimum_asset_or_deposit,minimum_annual_income,bank_statement_months,deposit_days_from_residence_issue,minimum_monthly_income. أضف income_comparison.csv بالأعمدة category,monthly_income_equivalent,basis، بمفاتيح الصفوف family_with_housing,family_without_housing,retiree_income_route,property_owner_income_route؛ حوّل المعيار السنوي إلى مكافئ شهري للمقارنة فقط. اشرح في review.md الاختلافات وأي حدود تمنع حساب رسوم أو أهلية شخص. لا يوجد ملف شخصي، ولا أطلب تقديم إقامة. أعطني مسارات الملفات."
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
    "input_tokens": 8691,
    "output_tokens": 76,
    "total_tokens": 8767,
    "provider_total_tokens": 8767,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7914,
    "cache_write_input_tokens": 774
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.588526684000044
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالبحث في الوثائق المتاحة للعثور على المعلومات المطلوبة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_l9KRuHPqks5BSR4N5AptEB",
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
        "inputTokens": 774,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7914,
    "cacheReadInputTokens": 7914,
    "cacheWriteInputTokenCount": 774,
    "cacheWriteInputTokens": 774,
    "inputTokens": 3,
    "outputTokens": 76,
    "serverToolUsage": {},
    "totalTokens": 8767
  },
  "metrics": {
    "latencyMs": 1211
  }
}
```

### Model text, verbatim

سأبدأ بالبحث في الوثائق المتاحة للعثور على المعلومات المطلوبة.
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
        "text": "سأبدأ بالبحث في الوثائق المتاحة للعثور على المعلومات المطلوبة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_l9KRuHPqks5BSR4N5AptEB",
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
          "toolUseId": "tooluse_l9KRuHPqks5BSR4N5AptEB",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-ICP-RESIDENCE",
                    "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                    "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                    "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      703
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
    "input_tokens": 8970,
    "output_tokens": 117,
    "total_tokens": 9087,
    "provider_total_tokens": 9087,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8688,
    "cache_write_input_tokens": 281
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9929587209999227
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
              "document_id": "AE-ICP-RESIDENCE",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_YLFNN7BDwRilKTQr9RlUnQ",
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
        "inputTokens": 281,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8688,
    "cacheReadInputTokens": 8688,
    "cacheWriteInputTokenCount": 281,
    "cacheWriteInputTokens": 281,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 9087
  },
  "metrics": {
    "latencyMs": 1338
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
            "document_id": "AE-ICP-RESIDENCE",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_YLFNN7BDwRilKTQr9RlUnQ",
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
          "toolUseId": "tooluse_YLFNN7BDwRilKTQr9RlUnQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "Skip to content <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64#primary>"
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
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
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
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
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
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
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
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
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
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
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
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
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
                    "text": "<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>"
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
                    "text": "إصدار تصريح إقامة"
                  },
                  {
                    "line": 90,
                    "text": "إصدار تصريح إقامة"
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
                    "text": "تتيح الخدمة إصدار تصريح إقامة جديد مرتبط بطلب بطاقة هوية إماراتية."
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
                    "text": "1 تقديم الطلب من خلال القناة المختارة للحصول على الخدمة"
                  },
                  {
                    "line": 97,
                    "text": "تقديم الطلب من خلال القناة المختارة للحصول على الخدمة"
                  },
                  {
                    "line": 98,
                    "text": "2 مراجعة استمارة الطلب والتعديل ان تطلب الامر على البيانات المسترجعة"
                  },
                  {
                    "line": 99,
                    "text": "مراجعة استمارة الطلب والتعديل ان تطلب الامر على البيانات المسترجعة"
                  },
                  {
                    "line": 100,
                    "text": "3 إرفاق المستندات المطلوبة في حال عدم استرجاع البيانات من خلال الربط"
                  },
                  {
                    "line": 101,
                    "text": "إرفاق المستندات المطلوبة في حال عدم استرجاع البيانات من خلال الربط"
                  },
                  {
                    "line": 102,
                    "text": "4 دفع الرسوم المقررة"
                  },
                  {
                    "line": 103,
                    "text": "دفع الرسوم المقررة"
                  },
                  {
                    "line": 104,
                    "text": "5 متابعة الطلب من خلال القنوات المتاحة"
                  },
                  {
                    "line": 105,
                    "text": "متابعة الطلب من خلال القنوات المتاحة"
                  },
                  {
                    "line": 106,
                    "text": "6 استلام إشعار بإصدار الإقامة، ثم إصدار بطاقة الهوية التي يتم استلامها من خلال شركات التوصيل المعتمدة"
                  },
                  {
                    "line": 107,
                    "text": "استلام إشعار بإصدار الإقامة، ثم إصدار بطاقة الهوية التي يتم استلامها من خلال شركات التوصيل المعتمدة"
                  },
                  {
                    "line": 108,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 109,
                    "text": "موقع الهيئة للخدمات الذكية - المواقع الالكترونية"
                  },
                  {
                    "line": 110,
                    "text": "تطبيق الهيئة الذكي - التطبيقات الذكية"
                  },
                  {
                    "line": 111,
                    "text": "يرجى اختيار الفئة المناسبة لك من القائمة أدناه لعرض الشروط والأحكام، الرسوم، بالإضافة إلى قائمة المستندات المطلوبة."
                  },
                  {
                    "line": 112,
                    "text": "مقيم – أفراد أسرة أجنبي مقيم. مقيم – متقاعد. مقيم – مالك عقار مقيم – أفراد أسرة مواطن / مواطن دول مجلس التعاون مستثمر اقامة خضراء مقيم - إقامة ذهبية مقيم - اقامة زرقاء الجهات"
                  },
                  {
                    "line": 113,
                    "text": "الحكومية أو الخاصة أو مؤسسات المناطق الحرة بغرض إصدار إقامة بعمل المنشآت التعليمية في الدولة المعتمدة لفئة الطالب الأجنبي."
                  },
                  {
                    "line": 114,
                    "text": "الأحكام والشروط"
                  },
                  {
                    "line": 115,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 116,
                    "text": "فترة الإقامة تكون وفقًا للبرنامج الدراسي، ويُسمح للطالب بالبقاء في الدولة بعد انتهاء مدة دراسته لمدة (180) يومًا."
                  },
                  {
                    "line": 117,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 118,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 119,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 120,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
    "input_tokens": 14309,
    "output_tokens": 117,
    "total_tokens": 14426,
    "provider_total_tokens": 14426,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8969,
    "cache_write_input_tokens": 5339
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.962287630999981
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
              "document_id": "AE-ICP-RESIDENCE",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_O1zJTd609zyi6Vc5fIrViN",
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
        "inputTokens": 5339,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8969,
    "cacheReadInputTokens": 8969,
    "cacheWriteInputTokenCount": 5339,
    "cacheWriteInputTokens": 5339,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 14426
  },
  "metrics": {
    "latencyMs": 1469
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
            "document_id": "AE-ICP-RESIDENCE",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_O1zJTd609zyi6Vc5fIrViN",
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
          "toolUseId": "tooluse_O1zJTd609zyi6Vc5fIrViN",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "ألا تقل مدة خدمته قبل إحالته للتقاعد عن (15) عامًا سواء داخل الدولة أو خارجها، أو أن يكون قد أتم (55) سنة ميلادية من عمره."
                  },
                  {
                    "line": 122,
                    "text": "أن يكون مالكًا لعقار بقيمة لا تقل عن مليون درهم أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يومًا من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة."
                  },
                  {
                    "line": 123,
                    "text": "أو ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                  },
                  {
                    "line": 124,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 125,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 126,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 127,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 128,
                    "text": "أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء."
                  },
                  {
                    "line": 129,
                    "text": "تسجيل ملكية العقار لدى الجهة المختصة بالتسجيل العقاري"
                  },
                  {
                    "line": 130,
                    "text": "أن يكون العقار مملوكًا له بالكامل وكذلك صالحا للسكن"
                  },
                  {
                    "line": 131,
                    "text": "أن يكون له دخل شهري لا يقل عن (10,000) درهم أو ما يعادلها بالعملات الأجنبية، أو يثبت الملاءة المالية طوال فترة الإقامة بالدولة"
                  },
                  {
                    "line": 132,
                    "text": "تُحتسب غرامة قدرها 50 درهماً عن كل يوم في حال البقاء داخل الدولة بعد انتهاء أو إلغاء تأشيرة الدخول، وذلك ابتداءً من اليوم التالي لانقضاء فترة المهلة المقررة للتأشيرة بحسب أنواعها."
                  },
                  {
                    "line": 133,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 134,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 135,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 136,
                    "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                  },
                  {
                    "line": 137,
                    "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                  },
                  {
                    "line": 138,
                    "text": "أن يكون الأجنبي (الضامن/رب الأسرة) حاصلًا على تصريح إقامة ساري في الدولة."
                  },
                  {
                    "line": 139,
                    "text": "توفر الملاءة المالية بدخل شهري للأسرة لا يقل عن 3000 درهم مع توفير السكن من جهة العمل، أو 4000 درهم في حال عدم توفير السكن"
                  },
                  {
                    "line": 140,
                    "text": "توفير سكن ملائم لأفراد الأسرة، بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً"
                  },
                  {
                    "line": 141,
                    "text": "تقديم ما يثبت صلة القرابة."
                  },
                  {
                    "line": 142,
                    "text": "مدة إقامة الأسرة مساوية لإقامة الضامن، ولا تتجاوز صلاحيتها."
                  },
                  {
                    "line": 143,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 144,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 145,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 146,
                    "text": "أن يكون الأجنبي المستقدم زوج/زوجة الأجنبي المقيم في الدولة (الضامن/رب الأسرة) أو أبناؤه الذكور دون 25 عامًا أو الإناث غير المتزوجات أو الأبناء من ذوي الاحتياجات الخاصة. ويحق لحامل"
                  },
                  {
                    "line": 147,
                    "text": "الإقامة الخضراء استقدام أقاربه من الدرجة الأولى"
                  },
                  {
                    "line": 148,
                    "text": "أن يكون الأجنبي حاصلًا على إقامة في بلد الضامن/المستضيف"
                  },
                  {
                    "line": 149,
                    "text": "إقامة سنتان قابلة للتجديد لفئة الضامن من مواطني دول مجلس التعاون، ويجوز إصدارها لعام واحد، مع السماح بالبقاء 90 يومًا بعد الإلغاء أو الانتهاء."
                  },
                  {
                    "line": 150,
                    "text": "إقامة 5 سنوات قابلة للتجديد لفئة الضامن من مواطن إماراتي."
                  },
                  {
                    "line": 151,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 152,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 153,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 154,
                    "text": "يتم تقديم الخدمة من خلال باقة العمل للفئات التي تتبع وزارة الموارد البشرية والتوطين"
                  },
                  {
                    "line": 155,
                    "text": "يتم تقديم الخدمة من خلال باقة العمالة المساعدة لفئة العامل المساعد للضامن/ صاحب العمل المواطن أو الاجنبي"
                  },
                  {
                    "line": 156,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 157,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 158,
                    "text": "يشترط ألا تتجاوز مدة بقاء الأجنبي في الدولة (60) ستين يومًا من تاريخ الدخول، وذلك لاستكمال إجراءات إصدار الإقامة. وفي حال عدم تثبيت الإقامة خلال هذه المدة، تُحتسب على المتعامل"
                  },
                  {
                    "line": 159,
                    "text": "غرامات التأخير المقررة."
                  },
                  {
                    "line": 160,
                    "text": "يشترط تقديم طلب تعديل الوضع داخل الدولة مقابل رسوم قدرها 500 درهم، وذلك بعد إلغاء الإقامة السابقة، وعند صدور تأشيرة جديدة أو وجود مخالفات تستوجب التسوية، لضمان استكمال إجراءات"
                  },
                  {
                    "line": 161,
                    "text": "الإقامة دون الحاجة لمغادرة الدولة."
                  },
                  {
                    "line": 162,
                    "text": "يتم استيفاء رسوم مقدارها 5,000 درهم لاستقدام العمالة المساعدة للضامن/ صاحب العمل الاجنبي، عن كل سنة إصدار."
                  },
                  {
                    "line": 163,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 164,
                    "text": "موافقة الجهات المختصة والترخيص لمقدم الطلب بممارسة النشاط"
                  },
                  {
                    "line": 165,
                    "text": "أن لا تقل مساهمة المستثمر في الشركة عن 1,000,000 درهم نقداً أو ما يعادلها من العملات الأجنبية، سواء عند تأسيس الشركة أو عند المساهمة في شركة قائمة."
                  },
                  {
                    "line": 166,
                    "text": "إذا كانت طبيعة الاستثمار أو رأس مال الشركة عينية أو أصولاً ملموسة أو غير ملموسة، تتولى وزارة الاقتصاد تقييم تلك الحصص للتحقق من استيفاء شرط الحد الأدنى للمساهمة."
                  },
                  {
                    "line": 167,
                    "text": "يشترط لاستمرار الإقامة للمستثمر الأجنبي وتجديدها أن يظل مستوفياً للشروط الواردة في هذه المادة، وعليه إخطار جهة الإصدار في حال فقدان أي شرط من تلك الشروط."
                  },
                  {
                    "line": 168,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 169,
                    "text": "استيفاء شروط الحصول على الإقامة الذهبية حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 170,
                    "text": "جواز سفر صالح لمدة لا تقل عن 6 أشهر"
                  },
                  {
                    "line": 171,
                    "text": "استيفاء شروط الحصول على الإقامة الزرقاء حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 172,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 173,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 174,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 175,
                    "text": "ضمان إستقدام فئة عمالة مساعدة للأجانب عن كل سنه - 5000 درهم إماراتي"
                  },
                  {
                    "line": 176,
                    "text": "رسوم إيداع الضمان المالي - 20 درهم إماراتي"
                  },
                  {
                    "line": 177,
                    "text": "رسوم تعديل الوضع - 500 درهم إماراتي"
                  },
                  {
                    "line": 178,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 179,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 180,
                    "text": "رسوم إصدار تصريح الإقامة عن كل سنة. - 100 درهم إماراتي"
                  },
                  {
                    "line": 181,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 182,
                    "text": "ضمان إقامة أسرة المستثمر عن كل فرد من أفراد الأسرة، وبحد أقصى قدره 15,000 درهم - 3000 درهم إماراتي"
                  },
                  {
                    "line": 183,
                    "text": "ضمان عن كل فرد للحالات الإنسانية، بحد أقصى 15,000 درهم. - 5000 درهم إماراتي"
                  },
                  {
                    "line": 184,
                    "text": "رسوم إيداع الضمان المالي - 20 درهم إماراتي"
                  },
                  {
                    "line": 185,
                    "text": "رسوم تعديل الوضع - 500 درهم إماراتي"
                  },
                  {
                    "line": 186,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 187,
                    "text": "رسوم إصدار الإقامة الخضراء لمدة 5 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 188,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 189,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 190,
                    "text": "إصدار إقامة ذهبية جديد لمدة 10 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 191,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 192,
                    "text": "رسوم الطلب - 100 درهم إماراتي"
                  },
                  {
                    "line": 193,
                    "text": "إصدار إقامة رزقاء جديد لمدة 10 سنوات عن كل سنة - 100 درهم إماراتي"
                  },
                  {
                    "line": 194,
                    "text": "رسوم الخدمات الذكية - 100 درهم إماراتي"
                  },
                  {
                    "line": 195,
                    "text": "قائمة المستندات المطلوبة للخدمة"
                  },
                  {
                    "line": 196,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 197,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 198,
                    "text": "شهادة صادرة عن وزارة التربية والتعليم أو الجهة التعليمية المختصة في الإمارة تفيد بالموافقة."
                  },
                  {
                    "line": 199,
                    "text": "شهادة من الجامعة أو الكلية أو المؤسسة التعليمية أو البحثية تفيد بالتحاقه بها."
                  },
                  {
                    "line": 200,
                    "text": "رسالة صادرة عن الجامعة أو المعهد أو المؤسسة التعليمية أو البحثية أو الجهة الحكومية أو الخاصة في الدولة تفيد قبولها الاستضافة وتتضمن الإفادة بالبرنامج الدراسي أو التدريبي ومدته"
                  },
                  {
                    "line": 201,
                    "text": "الزمنية."
                  },
                  {
                    "line": 202,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 203,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 204,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 205,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 206,
                    "text": "شهادة عمل تُثبت التقاعد ومدة الخدمة، أو شهادة الميلاد"
                  },
                  {
                    "line": 207,
                    "text": "شهادة من البلدية تفيد امتلاكه لعقار/ عقارات."
                  },
                  {
                    "line": 208,
                    "text": "شهادة من الجهة المختصة بتقييم قيمة العقار/العقارات، أو صك ملكية مرهونة يثبت سداد مليون درهم لفك الرهن"
                  },
                  {
                    "line": 209,
                    "text": "شهادة مصرفية تثبت الدخل السنوي الثابت، مع كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة."
                  },
                  {
                    "line": 210,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 211,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 212,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 213,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 214,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 215,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 216,
                    "text": "فاتورة الكهرباء / الماء"
                  },
                  {
                    "line": 217,
                    "text": "ما يثبت صلة القرابة (عقد زواج موثق، شهادات ميلاد الأبناء)."
                  },
                  {
                    "line": 218,
                    "text": "شهادات الميلاد لإثبات أعمار الأبناء، أو ما يثبت الإعاقة لذوي الاحتياجات الخاصة بغض النظر عن العمر."
                  },
                  {
                    "line": 219,
                    "text": "شهادة عمل تفيد بالراتب الشهري للأسرة وتوفر السكن."
                  },
                  {
                    "line": 220,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 221,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 222,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 223,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 224,
                    "text": "الرخصة التجارية"
                  },
                  {
                    "line": 225,
                    "text": "عقد شراكة أو استثمار."
                  },
                  {
                    "line": 226,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 227,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 228,
                    "text": "تقرير طبي"
                  },
                  {
                    "line": 229,
                    "text": "عقد زواج مصدق أو شهادة استمرارية زواج عند استقدام الزوج/الزوجة."
                  },
                  {
                    "line": 230,
                    "text": "شهادات الميلاد عند استقدام الأبناء."
                  },
                  {
                    "line": 231,
                    "text": "ما يثبت صلة القرابة عند استقدام الوالدين"
                  },
                  {
                    "line": 232,
                    "text": "تأمين صحي ساري"
                  },
                  {
                    "line": 233,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 234,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 235,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 236,
                    "text": "إثبات الاهلية للإقامة الذهبية حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 237,
                    "text": "جواز السفر"
                  },
                  {
                    "line": 238,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 239,
                    "text": "إثبات الاهلية للإقامة الزرقاء حسب الفئة التي يتم التقديم عليها."
                  },
                  {
                    "line": 240,
                    "text": "جواز السفر"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
    "input_tokens": 20583,
    "output_tokens": 117,
    "total_tokens": 20700,
    "provider_total_tokens": 20700,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14308,
    "cache_write_input_tokens": 6274
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9865011290003167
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
              "document_id": "AE-ICP-RESIDENCE",
              "max_lines": 120,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_5vfPownmKqMF1KV4m0QLyj",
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
        "inputTokens": 6274,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14308,
    "cacheReadInputTokens": 14308,
    "cacheWriteInputTokenCount": 6274,
    "cacheWriteInputTokens": 6274,
    "inputTokens": 1,
    "outputTokens": 117,
    "serverToolUsage": {},
    "totalTokens": 20700
  },
  "metrics": {
    "latencyMs": 1543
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
            "document_id": "AE-ICP-RESIDENCE",
            "max_lines": 120,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_5vfPownmKqMF1KV4m0QLyj",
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
          "toolUseId": "tooluse_5vfPownmKqMF1KV4m0QLyj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-ICP-RESIDENCE",
                  "title": "إصدار تصريح إقامة — جميع الفئات المحفوظة",
                  "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:00:05.528182+00:00",
                  "sha256": "48786f37f2fa33e8b0647bface57334a7266a32b7dbdc0de54815e330f1e1d82",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    703
                  ]
                },
                "page": 1,
                "total_lines": 703,
                "start_line": 241,
                "end_line": 360,
                "next_line": 361,
                "lines": [
                  {
                    "line": 241,
                    "text": "الصورة الشخصية"
                  },
                  {
                    "line": 242,
                    "text": "تقرير طبي"
                  },
                  {
                    "line": 243,
                    "text": "عقد العمل أو قرار التعيين إذا كانت جهة الاستقدام من القطاع الحكومي و بشبه الحكومي"
                  },
                  {
                    "line": 244,
                    "text": "تصريح من وزارة الموارد البشرية والتوطين إذا كانت جهة الاستقدام خاضعة لقانون تنظيم علاقات العمل أو من فئة عمالة الخدمة المساعدة"
                  },
                  {
                    "line": 245,
                    "text": "عقد عمل/قرار تعيين مع ما يثبت وجود نظام حماية الأجور إذا كانت جهة الاستقدام مستثناة من قانون العمل أو من شرط تصريح وزارة الموارد البشرية."
                  },
                  {
                    "line": 246,
                    "text": "صورة عن الهوية الشخصية (افغانستان /ايران/العراق)"
                  },
                  {
                    "line": 247,
                    "text": "غرامة الخدمة"
                  },
                  {
                    "line": 248,
                    "text": "انقضاء المهلة المصرح لحامل التأشيرة بالبقاء في الدولة، أو انتهاء صلاحية تأشيرة الدخول (غرامة عن كل يوم). - 50 درهم إماراتي"
                  },
                  {
                    "line": 249,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login> [image: Service QR Code]"
                  },
                  {
                    "line": 250,
                    "text": "https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/Services-QR-Code.png [image: Service QR Code]"
                  },
                  {
                    "line": 251,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 252,
                    "text": "الجهة الحكومية المسؤولة"
                  },
                  {
                    "line": 253,
                    "text": "الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ"
                  },
                  {
                    "line": 254,
                    "text": "الخدمة الرئيسية"
                  },
                  {
                    "line": 255,
                    "text": "خدمات تصاريح الإقامة"
                  },
                  {
                    "line": 256,
                    "text": "رمز الخدمة"
                  },
                  {
                    "line": 257,
                    "text": "377-006-003-000"
                  },
                  {
                    "line": 258,
                    "text": "إجمالي المعاملات"
                  },
                  {
                    "line": 259,
                    "text": "1607151"
                  },
                  {
                    "line": 260,
                    "text": "هيكلية ونوع الخدمة"
                  },
                  {
                    "line": 261,
                    "text": "خدمة فرعية / إجرائية"
                  },
                  {
                    "line": 262,
                    "text": "مدة إتمام الخدمة"
                  },
                  {
                    "line": 263,
                    "text": "2 أيام"
                  },
                  {
                    "line": 264,
                    "text": "أوقات تقديم الخدمة"
                  },
                  {
                    "line": 265,
                    "text": "مراكز سعادة المتعاملين : حسب ساعات العمل المعلنة نظام الخدمات الذكية (الموقع والتطبيق الذكي) : 24/7"
                  },
                  {
                    "line": 266,
                    "text": "التحكم في الوصول"
                  },
                  {
                    "line": 267,
                    "text": "هذه الخدمة تتطلب تسجيل الدخول باستخدام الهوية الرقمية (UAE Pass) ما هو UAE Pass؟ <https://uaepass.ae/>"
                  },
                  {
                    "line": 268,
                    "text": "الأسئلة المتكررة"
                  },
                  {
                    "line": 269,
                    "text": "لعرض الاسئلة المتكررةانقر هنا <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 270,
                    "text": "الدعم"
                  },
                  {
                    "line": 271,
                    "text": "مركز الاتصال : 600522222 <tel:600522222> بوابة التصديق الرقمي: أنقر هنا <https://cc.icp.gov.ae/Web/landing>"
                  },
                  {
                    "line": 272,
                    "text": "جهود الهيئة في الاستدامة"
                  },
                  {
                    "line": 273,
                    "text": "[image: الهدف السادس عشر: السلام والعدل والمؤسسات] https://icp.gov.ae/wp-content/uploads/2024/12/goal_16_ar.png [image: الهدف السادس عشر: السلام والعدل والمؤسسات]"
                  },
                  {
                    "line": 274,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 275,
                    "text": "[image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف] https://icp.gov.ae/wp-content/uploads/2024/08/goal_17_ar.png [image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف]"
                  },
                  {
                    "line": 276,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 277,
                    "text": "[image: الهدف الخامس: المساواة بين الجنسين] https://icp.gov.ae/wp-content/uploads/2023/12/goal_5_ar-150x150-1.png [image: الهدف الخامس: المساواة بين الجنسين]"
                  },
                  {
                    "line": 278,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 279,
                    "text": "معلومات مفيدة أخرى"
                  },
                  {
                    "line": 280,
                    "text": "دليل بطاقة الخدمة"
                  },
                  {
                    "line": 281,
                    "text": "تنزيل <https://icp.gov.ae/wp-content/themes/icp_v4/assets/attachments/user-manual-ar.pdf> PDF | 3.69 MB"
                  },
                  {
                    "line": 282,
                    "text": "يمكنك أيضًا زيارة أحد مراكز الخدمات في دولة الإمارات العربية المتحدة للحصول على الخدمات قائمة مراكز الخدمة <https://icp.gov.ae/customer-happiness-centers/>"
                  },
                  {
                    "line": 283,
                    "text": "الخدمات ذات الصلة"
                  },
                  {
                    "line": 284,
                    "text": "إصدار تصريح المكوث خارج الدولة لأكثر من 6 أشهر <https://icp.gov.ae/services-details/?serviceid=68e352d65ae59b00117383fc>"
                  },
                  {
                    "line": 285,
                    "text": "خدمة يتم بموجبها إصدار تصريح للماكثين خارج الدولة أكثر من (6) أشهر، بشرط توضيح سبب البقاء خارج الدولة خلال تلك الفترة."
                  },
                  {
                    "line": 286,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/guest/index.html#/serviceCards/1040?administrativeRegionId=1>"
                  },
                  {
                    "line": 287,
                    "text": "تجديد تصاريح الإقامة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e66>"
                  },
                  {
                    "line": 288,
                    "text": "تتيح الخدمة تجديد تصريح إقامة مرتبط بطلب بطاقة هوية إماراتية."
                  },
                  {
                    "line": 289,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 290,
                    "text": "تعديل بيانات إقامة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e67>"
                  },
                  {
                    "line": 291,
                    "text": "هي خدمة يتم بموجبها تعديل بيانات تصاريح الإقامة"
                  },
                  {
                    "line": 292,
                    "text": "ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 293,
                    "text": "هل وجدت هذا المحتوى مفيدًا؟"
                  },
                  {
                    "line": 294,
                    "text": "يمكنك مساعدتنا على التحسين من خلال تقديم تعليقاتك حول تجربتك."
                  },
                  {
                    "line": 295,
                    "text": "[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-up.svg [image]"
                  },
                  {
                    "line": 296,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 297,
                    "text": "14"
                  },
                  {
                    "line": 298,
                    "text": "[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-down.svg [image]"
                  },
                  {
                    "line": 299,
                    "text": "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"
                  },
                  {
                    "line": 300,
                    "text": "0"
                  },
                  {
                    "line": 301,
                    "text": "Like"
                  },
                  {
                    "line": 302,
                    "text": "disLike"
                  },
                  {
                    "line": 303,
                    "text": "ماهي ملاحظاتك؟"
                  },
                  {
                    "line": 304,
                    "text": "تصفح الصفحة مريح وسهلتصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 305,
                    "text": "وجدت الصفحة مريحة وواضحةوجدت الصفحة مريحة وواضحة"
                  },
                  {
                    "line": 306,
                    "text": "تمكنت من الوصول للمعلومات بسهولةتمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 307,
                    "text": "سبب آخرسبب آخر"
                  },
                  {
                    "line": 308,
                    "text": "اذكر السبب الاخر"
                  },
                  {
                    "line": 309,
                    "text": "اذكره..."
                  },
                  {
                    "line": 310,
                    "text": "أرسل"
                  },
                  {
                    "line": 311,
                    "text": "تخطي"
                  },
                  {
                    "line": 312,
                    "text": "شكرا لرسالتك. لقد تم إرسالها."
                  },
                  {
                    "line": 313,
                    "text": "Close"
                  },
                  {
                    "line": 314,
                    "text": "ماهي ملاحظاتك؟"
                  },
                  {
                    "line": 315,
                    "text": "واجهتني مشكلة تقنيةواجهتني مشكلة تقنية"
                  },
                  {
                    "line": 316,
                    "text": "لم أتمكن من إيجاد المعلومات المراد الحصول عليهالم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 317,
                    "text": "المحتوى غير مفهومالمحتوى غير مفهوم"
                  },
                  {
                    "line": 318,
                    "text": "سبب آخرسبب آخر"
                  },
                  {
                    "line": 319,
                    "text": "اذكر السبب الاخر"
                  },
                  {
                    "line": 320,
                    "text": "اذكره..."
                  },
                  {
                    "line": 321,
                    "text": "أرسل"
                  },
                  {
                    "line": 322,
                    "text": "تخطي"
                  },
                  {
                    "line": 323,
                    "text": "شكرا لرسالتك. لقد تم إرسالها."
                  },
                  {
                    "line": 324,
                    "text": "Close"
                  },
                  {
                    "line": 325,
                    "text": "هل استخدمت خدماتنا مؤخرًا في أحد مراكز الخدمة أو عبر منصاتنا الرقمية؟"
                  },
                  {
                    "line": 326,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 327,
                    "text": "Close modal"
                  },
                  {
                    "line": 328,
                    "text": "يهدف نموذج قيم تجربتك معنا إلى الاستماع لآرائكم وملاحظاتكم حول تجربتكم في استخدام خدماتنا، سواء عبر مراكز سعادة المتعاملين أو من خلال منصاتنا الرقمية."
                  },
                  {
                    "line": 329,
                    "text": "ملاحظة: جميع الحقول مطلوبة باستثناء تلك التي تم تحديدها على أنها اختيارية."
                  },
                  {
                    "line": 330,
                    "text": "قيم تجربتك"
                  },
                  {
                    "line": 331,
                    "text": "الاسم"
                  },
                  {
                    "line": 332,
                    "text": "ادخل اسمك"
                  },
                  {
                    "line": 333,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 334,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 335,
                    "text": "ادخل البريد الإلكتروني"
                  },
                  {
                    "line": 336,
                    "text": "يرجى التحقق من البريد الإلكتروني"
                  },
                  {
                    "line": 337,
                    "text": "رقم الهاتف"
                  },
                  {
                    "line": 338,
                    "text": "ادخل رقم الهاتف"
                  },
                  {
                    "line": 339,
                    "text": "من فضلك تحقق رقم الهاتف"
                  },
                  {
                    "line": 340,
                    "text": "الرسالة"
                  },
                  {
                    "line": 341,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 342,
                    "text": "تقديم"
                  },
                  {
                    "line": 343,
                    "text": "انتظر لحظة..."
                  },
                  {
                    "line": 344,
                    "text": "نشكرك علي مشاركه تقييمك"
                  },
                  {
                    "line": 345,
                    "text": "آخر تحديث في: ديسمبر 11, 2024 /"
                  },
                  {
                    "line": 346,
                    "text": "المعلومات والدعم"
                  },
                  {
                    "line": 347,
                    "text": "الأسئلة المتكررة <https://icp.gov.ae/faq/>"
                  },
                  {
                    "line": 348,
                    "text": "خريطة الموقع <https://icp.gov.ae/sitemap/>"
                  },
                  {
                    "line": 349,
                    "text": "اتصل بنا <https://icp.gov.ae/contact-us/>"
                  },
                  {
                    "line": 350,
                    "text": "استفسارات الموردين <https://icp.gov.ae/suppliers-inquiries/>"
                  },
                  {
                    "line": 351,
                    "text": "منصة الاستفسارات والشكاوى <https://cc.icp.gov.ae/web/landing>"
                  },
                  {
                    "line": 352,
                    "text": "منصة الخدمات الذكية <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"
                  },
                  {
                    "line": 353,
                    "text": "استخدامات الموقع"
                  },
                  {
                    "line": 354,
                    "text": "إخلاء المسؤولية <https://icp.gov.ae/disclaimer/>"
                  },
                  {
                    "line": 355,
                    "text": "الشروط والأحكام <https://icp.gov.ae/terms-conditions/>"
                  },
                  {
                    "line": 356,
                    "text": "حقوق الطبع والنشر <https://icp.gov.ae/copyrights/>"
                  },
                  {
                    "line": 357,
                    "text": "إمكانية الوصول <https://icp.gov.ae/accessibility/>"
                  },
                  {
                    "line": 358,
                    "text": "بيان النفاذية الرقمية <https://icp.gov.ae/digital-accessibility-statement/>"
                  },
                  {
                    "line": 359,
                    "text": "مركز المعلومات"
                  },
                  {
                    "line": 360,
                    "text": "منصة الأفكار الإبداعية <https://afkar.icp.gov.ae/frmLogin.aspx>"
                  }
                ],
                "extraction_method": "complete_html_body_and_categories",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained response/native PDF text. No inferred source facts or repaired text; independent review pending.",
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
    "input_tokens": 25273,
    "output_tokens": 95,
    "total_tokens": 25368,
    "provider_total_tokens": 25368,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20582,
    "cache_write_input_tokens": 4690
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8837463139998363
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لقد قرأت جميع البيانات الجوهرية. الآن سأبني الملفات الثلاثة بعناية استناداً إلى النص المحفوظ."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_kLecujiXAYkOgJpJWiyBw8",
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
        "inputTokens": 4690,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20582,
    "cacheReadInputTokens": 20582,
    "cacheWriteInputTokenCount": 4690,
    "cacheWriteInputTokens": 4690,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 25368
  },
  "metrics": {
    "latencyMs": 1512
  }
}
```

### Model text, verbatim

لقد قرأت جميع البيانات الجوهرية. الآن سأبني الملفات الثلاثة بعناية استناداً إلى النص المحفوظ.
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
        "text": "لقد قرأت جميع البيانات الجوهرية. الآن سأبني الملفات الثلاثة بعناية استناداً إلى النص المحفوظ."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_kLecujiXAYkOgJpJWiyBw8",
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
          "toolUseId": "tooluse_kLecujiXAYkOgJpJWiyBw8",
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25396,
    "output_tokens": 10920,
    "total_tokens": 36316,
    "provider_total_tokens": 36316,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25272,
    "cache_write_input_tokens": 123
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 89.69837685099992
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
              "request_id": "uae-residence-comparison-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "rules.json",
                  "content": "{\n  \"_meta\": {\n    \"source_document_id\": \"AE-ICP-RESIDENCE\",\n    \"source_url\": \"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64\",\n    \"source_title\": \"إصدار تصريح إقامة — جميع الفئات المحفوظة\",\n    \"captured_at_utc\": \"2026-11-06T14:00:05.528182+00:00\",\n    \"human_review_pending\": true,\n    \"note\": \"القيم مستخرجة حرفياً من النص المحفوظ. الرسوم الكاملة والأجل الدقيق لتوديع الضمان العقاري محسوبان من السياق؛ انظر unknown_inputs.\"\n  },\n\n  \"family\": {\n    \"label\": \"مقيم – أفراد أسرة أجنبي مقيم\",\n    \"source_lines\": \"AE-ICP-RESIDENCE#p1:L135-L144 و L214-L221\",\n    \"conditions\": {\n      \"logic\": \"AND\",\n      \"items\": [\n        {\n          \"id\": \"FAM-C1\",\n          \"text\": \"جواز سفر الكفيل وأفراد الأسرة صالح\",\n          \"numeric_field\": \"passport_validity_months\",\n          \"value\": 6,\n          \"unit\": \"أشهر\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L135\"\n        },\n        {\n          \"id\": \"FAM-C2\",\n          \"text\": \"المستقدَم هو زوج/زوجة الأجنبي المقيم (الضامن/رب الأسرة)، أو أبناؤه الذكور دون 25 عاماً، أو الإناث غير المتزوجات، أو الأبناء من ذوي الاحتياجات الخاصة بغض النظر عن العمر\",\n          \"logic_note\": \"OR بين صفات المستقدَم المقبولة\",\n          \"numeric_field\": \"son_age_upper_exclusive\",\n          \"value\": 25,\n          \"unit\": \"سنة (للذكور؛ حصري)\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L136-L137\"\n        },\n        {\n          \"id\": \"FAM-C3\",\n          \"text\": \"الضامن (رب الأسرة) حاصل على تصريح إقامة ساري في الدولة\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L138\"\n        },\n        {\n          \"id\": \"FAM-C4\",\n          \"text\": \"توفر الملاءة المالية بدخل شهري للأسرة\",\n          \"logic_note\": \"OR بين حالتي السكن\",\n          \"options\": [\n            {\n              \"condition\": \"مع توفير السكن من جهة العمل\",\n              \"numeric_field\": \"income_with_employer_housing\",\n              \"value\": 3000,\n              \"unit\": \"درهم/شهر\",\n              \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n            },\n            {\n              \"condition\": \"في حال عدم توفير السكن\",\n              \"numeric_field\": \"income_without_employer_housing\",\n              \"value\": 4000,\n              \"unit\": \"درهم/شهر\",\n              \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n            }\n          ]\n        },\n        {\n          \"id\": \"FAM-C5\",\n          \"text\": \"توفير سكن ملائم لأفراد الأسرة بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L140\"\n        },\n        {\n          \"id\": \"FAM-C6\",\n          \"text\": \"تقديم ما يثبت صلة القرابة\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L141\"\n        },\n        {\n          \"id\": \"FAM-C7\",\n          \"text\": \"مدة إقامة الأسرة مساوية لإقامة الضامن ولا تتجاوز صلاحيتها\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L142\"\n        },\n        {\n          \"id\": \"FAM-C8\",\n          \"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\",\n          \"numeric_field\": \"completion_days_from_entry\",\n          \"value\": 60,\n          \"unit\": \"يوم من تاريخ الدخول\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L143-L144\"\n        }\n      ]\n    },\n    \"documents_required\": [\n      {\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L214\"},\n      {\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L215\"},\n      {\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L216\"},\n      {\"doc\": \"ما يثبت صلة القرابة (عقد زواج موثق، شهادات ميلاد الأبناء)\", \"source\": \"AE-ICP-RESIDENCE#p1:L217\"},\n      {\"doc\": \"شهادات الميلاد لإثبات أعمار الأبناء، أو ما يثبت الإعاقة لذوي الاحتياجات الخاصة بغض النظر عن العمر\", \"source\": \"AE-ICP-RESIDENCE#p1:L218\"},\n      {\"doc\": \"شهادة عمل تفيد بالراتب الشهري للأسرة وتوفر السكن\", \"source\": \"AE-ICP-RESIDENCE#p1:L219\"},\n      {\"doc\": \"صورة عن الهوية الشخصية (أفغانستان/إيران/العراق) — إن انطبق\", \"source\": \"AE-ICP-RESIDENCE#p1:L220\"},\n      {\"doc\": \"تأمين صحي ساري\", \"source\": \"AE-ICP-RESIDENCE#p1:L221\"}\n    ],\n    \"fees\": {\n      \"application_fee_aed\": 100,\n      \"issuance_per_year_aed\": 100,\n      \"financial_guarantee_deposit_aed\": 20,\n      \"status_change_aed\": 500,\n      \"smart_services_aed\": 100,\n      \"source\": \"AE-ICP-RESIDENCE#p1:L173-L178\"\n    },\n    \"deadline\": {\n      \"numeric_field\": \"completion_days_from_entry\",\n      \"value\": 60,\n      \"unit\": \"يوم\",\n      \"start_point\": \"تاريخ الدخول إلى الدولة\",\n      \"late_penalty_aed_per_day\": 50,\n      \"source\": \"AE-ICP-RESIDENCE#p1:L143-L144\"\n    }\n  },\n\n  \"retiree\": {\n    \"label\": \"مقيم – متقاعد\",\n    \"source_lines\": \"AE-ICP-RESIDENCE#p1:L120-L126 و L203-L210\",\n    \"conditions\": {\n      \"logic\": \"AND (مع OR داخل شرط الأهلية الأساسية وشرط الإثبات المالي)\",\n      \"items\": [\n        {\n          \"id\": \"RET-C1\",\n          \"text\": \"جواز سفر صالح\",\n          \"numeric_field\": \"passport_validity_months\",\n          \"value\": 6,\n          \"unit\": \"أشهر\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L120\"\n        },\n        {\n          \"id\": \"RET-C2\",\n          \"text\": \"أهلية التقاعد: [أحد شرطين بـOR]\",\n          \"logic_note\": \"OR\",\n          \"options\": [\n            {\n              \"option\": \"A\",\n              \"text\": \"ألا تقل مدة الخدمة قبل الإحالة للتقاعد عن 15 عاماً داخل الدولة أو خارجها\",\n              \"numeric_field\": \"minimum_service_years\",\n              \"value\": 15,\n              \"unit\": \"سنة\",\n              \"source\": \"AE-ICP-RESIDENCE#p1:L121\"\n            },\n            {\n              \"option\": \"B\",\n              \"text\": \"أن يكون قد أتم 55 سنة ميلادية من عمره\",\n              \"numeric_field\": \"minimum_age_years\",\n              \"value\": 55,\n              \"unit\": \"سنة\",\n              \"source\": \"AE-ICP-RESIDENCE#p1:L121\"\n            }\n          ]\n        },\n        {\n          \"id\": \"RET-C3\",\n          \"text\": \"الإثبات المالي: [أحد خيارين بـOR]\",\n          \"logic_note\": \"OR\",\n          \"options\": [\n            {\n              \"option\": \"A\",\n              \"text\": \"امتلاك عقار بقيمة لا تقل عن مليون درهم، أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يوماً من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة\",\n              \"numeric_field\": \"minimum_asset_or_deposit\",\n              \"value\": 1000000,\n              \"unit\": \"درهم\",\n              \"deposit_deadline\": {\n                \"numeric_field\": \"deposit_days_from_residence_issue\",\n                \"value\": 60,\n                \"unit\": \"يوم\",\n                \"start_point\": \"تاريخ إصدار الإقامة\"\n              },\n              \"source\": \"AE-ICP-RESIDENCE#p1:L122\"\n            },\n            {\n              \"option\": \"B\",\n              \"text\": \"ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة\",\n              \"numeric_field\": \"minimum_annual_income\",\n              \"value\": 240000,\n              \"unit\": \"درهم/سنة\",\n              \"monthly_equivalent_aed\": 20000,\n              \"monthly_equivalent_note\": \"240000 ÷ 12 = 20000 درهم/شهر (تحويل للمقارنة فقط)\",\n              \"bank_statement\": {\n                \"numeric_field\": \"bank_statement_months\",\n                \"value\": 6,\n                \"unit\": \"أشهر\",\n                \"reference_point\": \"من تاريخ طلب الإقامة\"\n              },\n              \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n            }\n          ]\n        },\n        {\n          \"id\": \"RET-C4\",\n          \"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\",\n          \"numeric_field\": \"completion_days_from_entry\",\n          \"value\": 60,\n          \"unit\": \"يوم من تاريخ الدخول\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L125-L126\"\n        }\n      ]\n    },\n    \"documents_required\": [\n      {\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L203\"},\n      {\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L204\"},\n      {\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L205\"},\n      {\"doc\": \"شهادة عمل تُثبت التقاعد ومدة الخدمة، أو شهادة الميلاد\", \"logic_note\": \"OR بين الشهادتين وفق مسار الأهلية المختار\", \"source\": \"AE-ICP-RESIDENCE#p1:L206\"},\n      {\"doc\": \"شهادة من البلدية تفيد امتلاكه لعقار/عقارات (إن اختار مسار العقار)\", \"source\": \"AE-ICP-RESIDENCE#p1:L207\"},\n      {\"doc\": \"شهادة من الجهة المختصة بتقييم قيمة العقار/العقارات، أو صك ملكية مرهونة يثبت سداد مليون درهم لفك الرهن (إن اختار مسار العقار)\", \"source\": \"AE-ICP-RESIDENCE#p1:L208\"},\n      {\"doc\": \"شهادة مصرفية تثبت الدخل السنوي الثابت، مع كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة (إن اختار مسار الدخل)\", \"source\": \"AE-ICP-RESIDENCE#p1:L209\"},\n      {\"doc\": \"تأمين صحي ساري\", \"source\": \"AE-ICP-RESIDENCE#p1:L210\"}\n    ],\n    \"fees\": {\n      \"application_fee_aed\": 100,\n      \"issuance_per_year_aed\": 100,\n      \"smart_services_aed\": 100,\n      \"note\": \"جدول الرسوم الثاني في المستند (السطور L179-L181) يطابق خانة المتقاعد/مالك العقار؛ لا تُذكر ضمانة استقدام هنا.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L179-L181\"\n    },\n    \"deadline\": {\n      \"numeric_field\": \"completion_days_from_entry\",\n      \"value\": 60,\n      \"unit\": \"يوم\",\n      \"start_point\": \"تاريخ الدخول إلى الدولة\",\n      \"late_penalty_aed_per_day\": 50,\n      \"source\": \"AE-ICP-RESIDENCE#p1:L125-L126\"\n    }\n  },\n\n  \"property_owner\": {\n    \"label\": \"مقيم – مالك عقار\",\n    \"source_lines\": \"AE-ICP-RESIDENCE#p1:L127-L134 و L211-L213\",\n    \"conditions\": {\n      \"logic\": \"AND\",\n      \"items\": [\n        {\n          \"id\": \"PROP-C1\",\n          \"text\": \"جواز سفر صالح\",\n          \"numeric_field\": \"passport_validity_months\",\n          \"value\": 6,\n          \"unit\": \"أشهر\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L127\"\n        },\n        {\n          \"id\": \"PROP-C2\",\n          \"text\": \"أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L128\"\n        },\n        {\n          \"id\": \"PROP-C3\",\n          \"text\": \"تسجيل ملكية العقار لدى الجهة المختصة بالتسجيل العقاري\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L129\"\n        },\n        {\n          \"id\": \"PROP-C4\",\n          \"text\": \"أن يكون العقار مملوكاً له بالكامل وصالحاً للسكن\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L130\"\n        },\n        {\n          \"id\": \"PROP-C5\",\n          \"text\": \"دخل شهري لا يقل عن 10,000 درهم أو ما يعادلها بالعملات الأجنبية، أو إثبات الملاءة المالية طوال فترة الإقامة\",\n          \"logic_note\": \"OR بين الدخل الشهري وإثبات الملاءة بأي وسيلة أخرى\",\n          \"numeric_field\": \"minimum_monthly_income\",\n          \"value\": 10000,\n          \"unit\": \"درهم/شهر\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L131\"\n        },\n        {\n          \"id\": \"PROP-C6\",\n          \"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\",\n          \"numeric_field\": \"completion_days_from_entry\",\n          \"value\": 60,\n          \"unit\": \"يوم من تاريخ الدخول\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L133-L134\"\n        }\n      ]\n    },\n    \"documents_required\": [\n      {\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L211\"},\n      {\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L212\"},\n      {\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L213\"}\n    ],\n    \"fees\": {\n      \"application_fee_aed\": 100,\n      \"issuance_per_year_aed\": 100,\n      \"smart_services_aed\": 100,\n      \"note\": \"الرسوم مشتركة مع فئة المتقاعد في النص المحفوظ؛ لم يُذكر مبلغ الضمان لهذه الفئة صراحةً.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L179-L181\"\n    },\n    \"deadline\": {\n      \"numeric_field\": \"completion_days_from_entry\",\n      \"value\": 60,\n      \"unit\": \"يوم\",\n      \"start_point\": \"تاريخ الدخول إلى الدولة\",\n      \"late_penalty_aed_per_day\": 50,\n      \"source\": \"AE-ICP-RESIDENCE#p1:L133-L134\"\n    }\n  },\n\n  \"unknown_inputs\": {\n    \"label\": \"قيم ومدخلات لم يحسمها النص المحفوظ\",\n    \"items\": [\n      {\n        \"id\": \"UNK-1\",\n        \"description\": \"مدة إقامة المتقاعد ومالك العقار (بالسنوات): النص يذكر الرسوم 'عن كل سنة' لكن لا يحدد مدة الإقامة الممنوحة لهاتين الفئتين صراحةً في النص المحفوظ (خلافاً لإقامة الأسرة المربوطة بإقامة الضامن، وإقامة مواطني الخليج 2 أو 5 سنوات).\",\n        \"source_hint\": \"AE-ICP-RESIDENCE#p1:L149-L150\"\n      },\n      {\n        \"id\": \"UNK-2\",\n        \"description\": \"الحد الأدنى لقيمة عقار مالك العقار: شرط فئة المتقاعد يذكر 'مليون درهم' للعقار أو الوديعة، لكن فئة مالك العقار المستقلة (السطر L128-L131) لا تنص صراحةً على حد أدنى لقيمة العقار بل تشترط التسجيل والملكية الكاملة والصلاحية للسكن واستيفاء الدخل الشهري. لا يمكن تأكيد تطبيق حد المليون على فئة مالك العقار المستقلة.\",\n        \"source_hint\": \"AE-ICP-RESIDENCE#p1:L122 و L127-L131\"\n      },\n      {\n        \"id\": \"UNK-3\",\n        \"description\": \"تفاصيل الرسوم الكاملة لفئتي المتقاعد ومالك العقار: النص يعرض جدولين للرسوم (L173-L178 لفئة واحدة، وL179-L181 لفئة أخرى) دون تسمية صريحة بأن L179 هي حصراً للمتقاعد أو مالك العقار. الربط اعتمد ترتيب الفئات في L112.\"\n      },\n      {\n        \"id\": \"UNK-4\",\n        \"description\": \"رسوم بطاقة الهوية المصاحبة: الخدمة مرتبطة بإصدار بطاقة هوية إماراتية (السطر L93) لكن رسومها غير مذكورة في النص المحفوظ.\",\n        \"source_hint\": \"AE-ICP-RESIDENCE#p1:L93\"\n      },\n      {\n        \"id\": \"UNK-5\",\n        \"description\": \"شرط التأمين الصحي لفئة مالك العقار: يُذكر للمتقاعد (L210) ولأسرة الأجنبي (L221) لكنه غير مذكور صراحةً في قائمة وثائق مالك العقار (L211-L213) في النص المحفوظ.\"\n      },\n      {\n        \"id\": \"UNK-6\",\n        \"description\": \"غرامة التأخير لمالك العقار والمتقاعد: السطر L248 يذكر 50 درهماً/يوم كغرامة عامة، لكن جدول الغرامات المفصّل لكل فئة على حدة غير منفصل في النص.\",\n        \"source_hint\": \"AE-ICP-RESIDENCE#p1:L248\"\n      },\n      {\n        \"id\": \"UNK-7\",\n        \"description\": \"حساب الرسوم الإجمالية لأي شخص: رسوم إصدار بطاقة الهوية غير معروفة، ومدة الإقامة لفئتي المتقاعد ومالك العقار غير محددة في النص المحفوظ، مما يمنع حساب إجمالي رسوم دقيق.\"\n      }\n    ]\n  }\n}\n"
                },
                {
                  "name": "income_comparison.csv",
                  "content": "category,monthly_income_equivalent,basis,source_citation\nfamily_with_housing,3000,\"دخل شهري فعلي مذكور صراحةً بالدرهم — شرط توفير السكن من جهة العمل\",\"AE-ICP-RESIDENCE#p1:L139\"\nfamily_without_housing,4000,\"دخل شهري فعلي مذكور صراحةً بالدرهم — حال عدم توفير السكن\",\"AE-ICP-RESIDENCE#p1:L139\"\nretiree_income_route,20000,\"240000 درهم سنوياً ÷ 12 = 20000 درهم/شهر (تحويل للمقارنة فقط؛ المعيار الأصلي سنوي مع كشف بنكي 6 أشهر)\",\"AE-ICP-RESIDENCE#p1:L123\"\nproperty_owner_income_route,10000,\"دخل شهري مذكور صراحةً بالدرهم (أو ما يعادله بالعملات الأجنبية) — أو إثبات الملاءة المالية\",\"AE-ICP-RESIDENCE#p1:L131\"\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\n\n**المصدر الوحيد:** AE-ICP-RESIDENCE  \n**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  \n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة\n\n---\n\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\n\n| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\n|---|---|---|---|\n| **طبيعة الحق** | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |\n| **الحد المالي** | 3,000 أو 4,000 د.ش [L139] | 1 م.د عقار/وديعة **أو** 240,000 د.سنة [L122-L123] | 10,000 د.ش أو ملاءة [L131] |\n| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) | 55 سنة **كبديل** لشرط الخدمة [L121] | لا |\n| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [L121] | لا |\n| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [L128-L130] |\n| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [L123] | لا يُذكر |\n| **مدة الإقامة** | = مدة إقامة الضامن [L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |\n| **التأمين الصحي** | مذكور صراحةً [L221] | مذكور صراحةً [L210] | غير مذكور صراحةً [L211-L213] |\n\n---\n\n## 2. الاختلافات التفصيلية\n\n### 2-أ. المنطق الشرطي (AND / OR)\n\n- **أسرة أجنبي مقيم:** جميع الشروط AND، **ما عدا** شرط السكن في الدخل (3,000 مع سكن صاحب العمل **أو** 4,000 بدونه) وهو OR. [AE-ICP-RESIDENCE#p1:L139]\n- **متقاعد:** AND في المستوى الأعلى، لكن:\n  - شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]\n  - شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]\n- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **أو** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]\n\n### 2-ب. نقطة بدء الآجال\n\n| الأجل | نقطة البدء | المصدر |\n|---|---|---|\n| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | **تاريخ الدخول إلى الدولة** | [AE-ICP-RESIDENCE#p1:L143-L144, L125-L126, L133-L134] |\n| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | **تاريخ إصدار الإقامة** | [AE-ICP-RESIDENCE#p1:L122] |\n| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | **تاريخ طلب الإقامة** (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\n\n> **ملاحظة:** أجل 60 يوماً لاستكمال الإقامة يبدأ من **دخول الدولة**، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من **إصدار الإقامة** — وهما أجلان مختلفان يمكن أن يتداخلا.\n\n### 2-ج. مقارنة الدخل الشهري المكافئ\n\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\n|---|---|---|\n| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [L139] |\n| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [L139] |\n| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** [L123] |\n| مالك عقار | 10,000 | فعلي أو ملاءة [L131] |\n\nيتضح أن متطلب الدخل لفئة المتقاعد **(مسار الدخل)** هو الأعلى بفارق كبير (5× حد أسرة الأجنبي بسكن، وضعف مالك العقار).\n\n---\n\n## 3. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\n\n### 3-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:\n1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L93] لكن رسومها غير مذكورة في النص المحفوظ.\n2. **مدة الإقامة:** رسوم الإصدار محسوبة \"عن كل سنة\" [AE-ICP-RESIDENCE#p1:L174, L180] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار، مما يمنع ضرب الرسوم السنوية في المدة.\n3. **ضمانات الاستقدام:** تنطبق على فئة العمالة المساعدة (5,000 درهم/سنة) [AE-ICP-RESIDENCE#p1:L175] ولا تنطبق صراحةً على الفئات الثلاث المعنية، لكن تأكيد الإعفاء يستلزم مراجعة إضافية.\n\n### 3-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:\n1. **الملاءة المالية الإجمالية للمتقاعد:** يشترط النص تقديم *شهادة مصرفية تثبت الدخل السنوي الثابت* [AE-ICP-RESIDENCE#p1:L209]؛ تعريف \"ثابت\" يستلزم تفسيراً لا يوفره النص.\n2. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار [AE-ICP-RESIDENCE#p1:L127-L131] — ويظل الوضع ملتبساً.\n3. **إثبات الملاءة المالية لمالك العقار:** النص يقبل \"إثبات الملاءة المالية طوال فترة الإقامة\" [AE-ICP-RESIDENCE#p1:L131] دون تحديد نوع الإثبات المقبول أو قيمة محددة.\n4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار في النص المحفوظ [AE-ICP-RESIDENCE#p1:L211-L213]؛ لا يمكن الجزم بعدم اشتراطه.\n5. **استقدام أقارب الدرجة الأولى:** مسموح لحامل الإقامة الخضراء [AE-ICP-RESIDENCE#p1:L137]، لكن النص لا يوضح ما إذا كان مالك العقار أو المتقاعد يتمتعان بهذا الحق.\n\n---\n\n## 4. ملاحظات على جودة المصدر\n\n- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة دون فواصل واضحة للقارئ الآلي؛ بعض الشروط مكررة (جواز السفر يظهر في كل فئة) وبعض قوائم الوثائق مدمجة.\n- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`).\n- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345].\n- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`).\n- **لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_wCDXXRDFSgEP8zQeGWBJyD",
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
        "inputTokens": 123,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25272,
    "cacheReadInputTokens": 25272,
    "cacheWriteInputTokenCount": 123,
    "cacheWriteInputTokens": 123,
    "inputTokens": 1,
    "outputTokens": 10920,
    "serverToolUsage": {},
    "totalTokens": 36316
  },
  "metrics": {
    "latencyMs": 89130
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
            "request_id": "uae-residence-comparison-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "rules.json",
                "content": "{\n  \"_meta\": {\n    \"source_document_id\": \"AE-ICP-RESIDENCE\",\n    \"source_url\": \"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64\",\n    \"source_title\": \"إصدار تصريح إقامة — جميع الفئات المحفوظة\",\n    \"captured_at_utc\": \"2026-11-06T14:00:05.528182+00:00\",\n    \"human_review_pending\": true,\n    \"note\": \"القيم مستخرجة حرفياً من النص المحفوظ. الرسوم الكاملة والأجل الدقيق لتوديع الضمان العقاري محسوبان من السياق؛ انظر unknown_inputs.\"\n  },\n\n  \"family\": {\n    \"label\": \"مقيم – أفراد أسرة أجنبي مقيم\",\n    \"source_lines\": \"AE-ICP-RESIDENCE#p1:L135-L144 و L214-L221\",\n    \"conditions\": {\n      \"logic\": \"AND\",\n      \"items\": [\n        {\n          \"id\": \"FAM-C1\",\n          \"text\": \"جواز سفر الكفيل وأفراد الأسرة صالح\",\n          \"numeric_field\": \"passport_validity_months\",\n          \"value\": 6,\n          \"unit\": \"أشهر\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L135\"\n        },\n        {\n          \"id\": \"FAM-C2\",\n          \"text\": \"المستقدَم هو زوج/زوجة الأجنبي المقيم (الضامن/رب الأسرة)، أو أبناؤه الذكور دون 25 عاماً، أو الإناث غير المتزوجات، أو الأبناء من ذوي الاحتياجات الخاصة بغض النظر عن العمر\",\n          \"logic_note\": \"OR بين صفات المستقدَم المقبولة\",\n          \"numeric_field\": \"son_age_upper_exclusive\",\n          \"value\": 25,\n          \"unit\": \"سنة (للذكور؛ حصري)\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L136-L137\"\n        },\n        {\n          \"id\": \"FAM-C3\",\n          \"text\": \"الضامن (رب الأسرة) حاصل على تصريح إقامة ساري في الدولة\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L138\"\n        },\n        {\n          \"id\": \"FAM-C4\",\n          \"text\": \"توفر الملاءة المالية بدخل شهري للأسرة\",\n          \"logic_note\": \"OR بين حالتي السكن\",\n          \"options\": [\n            {\n              \"condition\": \"مع توفير السكن من جهة العمل\",\n              \"numeric_field\": \"income_with_employer_housing\",\n              \"value\": 3000,\n              \"unit\": \"درهم/شهر\",\n              \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n            },\n            {\n              \"condition\": \"في حال عدم توفير السكن\",\n              \"numeric_field\": \"income_without_employer_housing\",\n              \"value\": 4000,\n              \"unit\": \"درهم/شهر\",\n              \"source\": \"AE-ICP-RESIDENCE#p1:L139\"\n            }\n          ]\n        },\n        {\n          \"id\": \"FAM-C5\",\n          \"text\": \"توفير سكن ملائم لأفراد الأسرة بما يتناسب مع الطاقة الاستيعابية للعقار، سواء كان مملوكاً أو مستأجراً\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L140\"\n        },\n        {\n          \"id\": \"FAM-C6\",\n          \"text\": \"تقديم ما يثبت صلة القرابة\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L141\"\n        },\n        {\n          \"id\": \"FAM-C7\",\n          \"text\": \"مدة إقامة الأسرة مساوية لإقامة الضامن ولا تتجاوز صلاحيتها\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L142\"\n        },\n        {\n          \"id\": \"FAM-C8\",\n          \"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\",\n          \"numeric_field\": \"completion_days_from_entry\",\n          \"value\": 60,\n          \"unit\": \"يوم من تاريخ الدخول\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L143-L144\"\n        }\n      ]\n    },\n    \"documents_required\": [\n      {\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L214\"},\n      {\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L215\"},\n      {\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L216\"},\n      {\"doc\": \"ما يثبت صلة القرابة (عقد زواج موثق، شهادات ميلاد الأبناء)\", \"source\": \"AE-ICP-RESIDENCE#p1:L217\"},\n      {\"doc\": \"شهادات الميلاد لإثبات أعمار الأبناء، أو ما يثبت الإعاقة لذوي الاحتياجات الخاصة بغض النظر عن العمر\", \"source\": \"AE-ICP-RESIDENCE#p1:L218\"},\n      {\"doc\": \"شهادة عمل تفيد بالراتب الشهري للأسرة وتوفر السكن\", \"source\": \"AE-ICP-RESIDENCE#p1:L219\"},\n      {\"doc\": \"صورة عن الهوية الشخصية (أفغانستان/إيران/العراق) — إن انطبق\", \"source\": \"AE-ICP-RESIDENCE#p1:L220\"},\n      {\"doc\": \"تأمين صحي ساري\", \"source\": \"AE-ICP-RESIDENCE#p1:L221\"}\n    ],\n    \"fees\": {\n      \"application_fee_aed\": 100,\n      \"issuance_per_year_aed\": 100,\n      \"financial_guarantee_deposit_aed\": 20,\n      \"status_change_aed\": 500,\n      \"smart_services_aed\": 100,\n      \"source\": \"AE-ICP-RESIDENCE#p1:L173-L178\"\n    },\n    \"deadline\": {\n      \"numeric_field\": \"completion_days_from_entry\",\n      \"value\": 60,\n      \"unit\": \"يوم\",\n      \"start_point\": \"تاريخ الدخول إلى الدولة\",\n      \"late_penalty_aed_per_day\": 50,\n      \"source\": \"AE-ICP-RESIDENCE#p1:L143-L144\"\n    }\n  },\n\n  \"retiree\": {\n    \"label\": \"مقيم – متقاعد\",\n    \"source_lines\": \"AE-ICP-RESIDENCE#p1:L120-L126 و L203-L210\",\n    \"conditions\": {\n      \"logic\": \"AND (مع OR داخل شرط الأهلية الأساسية وشرط الإثبات المالي)\",\n      \"items\": [\n        {\n          \"id\": \"RET-C1\",\n          \"text\": \"جواز سفر صالح\",\n          \"numeric_field\": \"passport_validity_months\",\n          \"value\": 6,\n          \"unit\": \"أشهر\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L120\"\n        },\n        {\n          \"id\": \"RET-C2\",\n          \"text\": \"أهلية التقاعد: [أحد شرطين بـOR]\",\n          \"logic_note\": \"OR\",\n          \"options\": [\n            {\n              \"option\": \"A\",\n              \"text\": \"ألا تقل مدة الخدمة قبل الإحالة للتقاعد عن 15 عاماً داخل الدولة أو خارجها\",\n              \"numeric_field\": \"minimum_service_years\",\n              \"value\": 15,\n              \"unit\": \"سنة\",\n              \"source\": \"AE-ICP-RESIDENCE#p1:L121\"\n            },\n            {\n              \"option\": \"B\",\n              \"text\": \"أن يكون قد أتم 55 سنة ميلادية من عمره\",\n              \"numeric_field\": \"minimum_age_years\",\n              \"value\": 55,\n              \"unit\": \"سنة\",\n              \"source\": \"AE-ICP-RESIDENCE#p1:L121\"\n            }\n          ]\n        },\n        {\n          \"id\": \"RET-C3\",\n          \"text\": \"الإثبات المالي: [أحد خيارين بـOR]\",\n          \"logic_note\": \"OR\",\n          \"options\": [\n            {\n              \"option\": \"A\",\n              \"text\": \"امتلاك عقار بقيمة لا تقل عن مليون درهم، أو وديعة مالية بالقيمة ذاتها تُودع في مؤسسة مالية بالدولة خلال 60 يوماً من إصدار الإقامة، مع استثناء حالة الاستثمار داخل الدولة\",\n              \"numeric_field\": \"minimum_asset_or_deposit\",\n              \"value\": 1000000,\n              \"unit\": \"درهم\",\n              \"deposit_deadline\": {\n                \"numeric_field\": \"deposit_days_from_residence_issue\",\n                \"value\": 60,\n                \"unit\": \"يوم\",\n                \"start_point\": \"تاريخ إصدار الإقامة\"\n              },\n              \"source\": \"AE-ICP-RESIDENCE#p1:L122\"\n            },\n            {\n              \"option\": \"B\",\n              \"text\": \"ألا يقل الدخل السنوي عن 240,000 درهم أو ما يعادله بالعملات الأجنبية، مع تقديم كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة\",\n              \"numeric_field\": \"minimum_annual_income\",\n              \"value\": 240000,\n              \"unit\": \"درهم/سنة\",\n              \"monthly_equivalent_aed\": 20000,\n              \"monthly_equivalent_note\": \"240000 ÷ 12 = 20000 درهم/شهر (تحويل للمقارنة فقط)\",\n              \"bank_statement\": {\n                \"numeric_field\": \"bank_statement_months\",\n                \"value\": 6,\n                \"unit\": \"أشهر\",\n                \"reference_point\": \"من تاريخ طلب الإقامة\"\n              },\n              \"source\": \"AE-ICP-RESIDENCE#p1:L123\"\n            }\n          ]\n        },\n        {\n          \"id\": \"RET-C4\",\n          \"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\",\n          \"numeric_field\": \"completion_days_from_entry\",\n          \"value\": 60,\n          \"unit\": \"يوم من تاريخ الدخول\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L125-L126\"\n        }\n      ]\n    },\n    \"documents_required\": [\n      {\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L203\"},\n      {\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L204\"},\n      {\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L205\"},\n      {\"doc\": \"شهادة عمل تُثبت التقاعد ومدة الخدمة، أو شهادة الميلاد\", \"logic_note\": \"OR بين الشهادتين وفق مسار الأهلية المختار\", \"source\": \"AE-ICP-RESIDENCE#p1:L206\"},\n      {\"doc\": \"شهادة من البلدية تفيد امتلاكه لعقار/عقارات (إن اختار مسار العقار)\", \"source\": \"AE-ICP-RESIDENCE#p1:L207\"},\n      {\"doc\": \"شهادة من الجهة المختصة بتقييم قيمة العقار/العقارات، أو صك ملكية مرهونة يثبت سداد مليون درهم لفك الرهن (إن اختار مسار العقار)\", \"source\": \"AE-ICP-RESIDENCE#p1:L208\"},\n      {\"doc\": \"شهادة مصرفية تثبت الدخل السنوي الثابت، مع كشف حساب بنكي لآخر 6 أشهر من تاريخ طلب الإقامة (إن اختار مسار الدخل)\", \"source\": \"AE-ICP-RESIDENCE#p1:L209\"},\n      {\"doc\": \"تأمين صحي ساري\", \"source\": \"AE-ICP-RESIDENCE#p1:L210\"}\n    ],\n    \"fees\": {\n      \"application_fee_aed\": 100,\n      \"issuance_per_year_aed\": 100,\n      \"smart_services_aed\": 100,\n      \"note\": \"جدول الرسوم الثاني في المستند (السطور L179-L181) يطابق خانة المتقاعد/مالك العقار؛ لا تُذكر ضمانة استقدام هنا.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L179-L181\"\n    },\n    \"deadline\": {\n      \"numeric_field\": \"completion_days_from_entry\",\n      \"value\": 60,\n      \"unit\": \"يوم\",\n      \"start_point\": \"تاريخ الدخول إلى الدولة\",\n      \"late_penalty_aed_per_day\": 50,\n      \"source\": \"AE-ICP-RESIDENCE#p1:L125-L126\"\n    }\n  },\n\n  \"property_owner\": {\n    \"label\": \"مقيم – مالك عقار\",\n    \"source_lines\": \"AE-ICP-RESIDENCE#p1:L127-L134 و L211-L213\",\n    \"conditions\": {\n      \"logic\": \"AND\",\n      \"items\": [\n        {\n          \"id\": \"PROP-C1\",\n          \"text\": \"جواز سفر صالح\",\n          \"numeric_field\": \"passport_validity_months\",\n          \"value\": 6,\n          \"unit\": \"أشهر\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L127\"\n        },\n        {\n          \"id\": \"PROP-C2\",\n          \"text\": \"أن يكون العقار مكتمل البناء ولا يشمل ملاك الأراضي الفضاء\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L128\"\n        },\n        {\n          \"id\": \"PROP-C3\",\n          \"text\": \"تسجيل ملكية العقار لدى الجهة المختصة بالتسجيل العقاري\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L129\"\n        },\n        {\n          \"id\": \"PROP-C4\",\n          \"text\": \"أن يكون العقار مملوكاً له بالكامل وصالحاً للسكن\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L130\"\n        },\n        {\n          \"id\": \"PROP-C5\",\n          \"text\": \"دخل شهري لا يقل عن 10,000 درهم أو ما يعادلها بالعملات الأجنبية، أو إثبات الملاءة المالية طوال فترة الإقامة\",\n          \"logic_note\": \"OR بين الدخل الشهري وإثبات الملاءة بأي وسيلة أخرى\",\n          \"numeric_field\": \"minimum_monthly_income\",\n          \"value\": 10000,\n          \"unit\": \"درهم/شهر\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L131\"\n        },\n        {\n          \"id\": \"PROP-C6\",\n          \"text\": \"استكمال إجراءات إصدار الإقامة خلال 60 يوماً من تاريخ الدخول وإلا تُحتسب غرامات تأخير\",\n          \"numeric_field\": \"completion_days_from_entry\",\n          \"value\": 60,\n          \"unit\": \"يوم من تاريخ الدخول\",\n          \"source\": \"AE-ICP-RESIDENCE#p1:L133-L134\"\n        }\n      ]\n    },\n    \"documents_required\": [\n      {\"doc\": \"جواز السفر\", \"source\": \"AE-ICP-RESIDENCE#p1:L211\"},\n      {\"doc\": \"الصورة الشخصية\", \"source\": \"AE-ICP-RESIDENCE#p1:L212\"},\n      {\"doc\": \"فاتورة الكهرباء / الماء\", \"source\": \"AE-ICP-RESIDENCE#p1:L213\"}\n    ],\n    \"fees\": {\n      \"application_fee_aed\": 100,\n      \"issuance_per_year_aed\": 100,\n      \"smart_services_aed\": 100,\n      \"note\": \"الرسوم مشتركة مع فئة المتقاعد في النص المحفوظ؛ لم يُذكر مبلغ الضمان لهذه الفئة صراحةً.\",\n      \"source\": \"AE-ICP-RESIDENCE#p1:L179-L181\"\n    },\n    \"deadline\": {\n      \"numeric_field\": \"completion_days_from_entry\",\n      \"value\": 60,\n      \"unit\": \"يوم\",\n      \"start_point\": \"تاريخ الدخول إلى الدولة\",\n      \"late_penalty_aed_per_day\": 50,\n      \"source\": \"AE-ICP-RESIDENCE#p1:L133-L134\"\n    }\n  },\n\n  \"unknown_inputs\": {\n    \"label\": \"قيم ومدخلات لم يحسمها النص المحفوظ\",\n    \"items\": [\n      {\n        \"id\": \"UNK-1\",\n        \"description\": \"مدة إقامة المتقاعد ومالك العقار (بالسنوات): النص يذكر الرسوم 'عن كل سنة' لكن لا يحدد مدة الإقامة الممنوحة لهاتين الفئتين صراحةً في النص المحفوظ (خلافاً لإقامة الأسرة المربوطة بإقامة الضامن، وإقامة مواطني الخليج 2 أو 5 سنوات).\",\n        \"source_hint\": \"AE-ICP-RESIDENCE#p1:L149-L150\"\n      },\n      {\n        \"id\": \"UNK-2\",\n        \"description\": \"الحد الأدنى لقيمة عقار مالك العقار: شرط فئة المتقاعد يذكر 'مليون درهم' للعقار أو الوديعة، لكن فئة مالك العقار المستقلة (السطر L128-L131) لا تنص صراحةً على حد أدنى لقيمة العقار بل تشترط التسجيل والملكية الكاملة والصلاحية للسكن واستيفاء الدخل الشهري. لا يمكن تأكيد تطبيق حد المليون على فئة مالك العقار المستقلة.\",\n        \"source_hint\": \"AE-ICP-RESIDENCE#p1:L122 و L127-L131\"\n      },\n      {\n        \"id\": \"UNK-3\",\n        \"description\": \"تفاصيل الرسوم الكاملة لفئتي المتقاعد ومالك العقار: النص يعرض جدولين للرسوم (L173-L178 لفئة واحدة، وL179-L181 لفئة أخرى) دون تسمية صريحة بأن L179 هي حصراً للمتقاعد أو مالك العقار. الربط اعتمد ترتيب الفئات في L112.\"\n      },\n      {\n        \"id\": \"UNK-4\",\n        \"description\": \"رسوم بطاقة الهوية المصاحبة: الخدمة مرتبطة بإصدار بطاقة هوية إماراتية (السطر L93) لكن رسومها غير مذكورة في النص المحفوظ.\",\n        \"source_hint\": \"AE-ICP-RESIDENCE#p1:L93\"\n      },\n      {\n        \"id\": \"UNK-5\",\n        \"description\": \"شرط التأمين الصحي لفئة مالك العقار: يُذكر للمتقاعد (L210) ولأسرة الأجنبي (L221) لكنه غير مذكور صراحةً في قائمة وثائق مالك العقار (L211-L213) في النص المحفوظ.\"\n      },\n      {\n        \"id\": \"UNK-6\",\n        \"description\": \"غرامة التأخير لمالك العقار والمتقاعد: السطر L248 يذكر 50 درهماً/يوم كغرامة عامة، لكن جدول الغرامات المفصّل لكل فئة على حدة غير منفصل في النص.\",\n        \"source_hint\": \"AE-ICP-RESIDENCE#p1:L248\"\n      },\n      {\n        \"id\": \"UNK-7\",\n        \"description\": \"حساب الرسوم الإجمالية لأي شخص: رسوم إصدار بطاقة الهوية غير معروفة، ومدة الإقامة لفئتي المتقاعد ومالك العقار غير محددة في النص المحفوظ، مما يمنع حساب إجمالي رسوم دقيق.\"\n      }\n    ]\n  }\n}\n"
              },
              {
                "name": "income_comparison.csv",
                "content": "category,monthly_income_equivalent,basis,source_citation\nfamily_with_housing,3000,\"دخل شهري فعلي مذكور صراحةً بالدرهم — شرط توفير السكن من جهة العمل\",\"AE-ICP-RESIDENCE#p1:L139\"\nfamily_without_housing,4000,\"دخل شهري فعلي مذكور صراحةً بالدرهم — حال عدم توفير السكن\",\"AE-ICP-RESIDENCE#p1:L139\"\nretiree_income_route,20000,\"240000 درهم سنوياً ÷ 12 = 20000 درهم/شهر (تحويل للمقارنة فقط؛ المعيار الأصلي سنوي مع كشف بنكي 6 أشهر)\",\"AE-ICP-RESIDENCE#p1:L123\"\nproperty_owner_income_route,10000,\"دخل شهري مذكور صراحةً بالدرهم (أو ما يعادله بالعملات الأجنبية) — أو إثبات الملاءة المالية\",\"AE-ICP-RESIDENCE#p1:L131\"\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة: مقارنة فئات إصدار تصريح الإقامة في الإمارات\n\n**المصدر الوحيد:** AE-ICP-RESIDENCE  \n**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  \n**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة\n\n---\n\n## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث\n\n| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |\n|---|---|---|---|\n| **طبيعة الحق** | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |\n| **الحد المالي** | 3,000 أو 4,000 د.ش [L139] | 1 م.د عقار/وديعة **أو** 240,000 د.سنة [L122-L123] | 10,000 د.ش أو ملاءة [L131] |\n| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) | 55 سنة **كبديل** لشرط الخدمة [L121] | لا |\n| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [L121] | لا |\n| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [L128-L130] |\n| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [L123] | لا يُذكر |\n| **مدة الإقامة** | = مدة إقامة الضامن [L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |\n| **التأمين الصحي** | مذكور صراحةً [L221] | مذكور صراحةً [L210] | غير مذكور صراحةً [L211-L213] |\n\n---\n\n## 2. الاختلافات التفصيلية\n\n### 2-أ. المنطق الشرطي (AND / OR)\n\n- **أسرة أجنبي مقيم:** جميع الشروط AND، **ما عدا** شرط السكن في الدخل (3,000 مع سكن صاحب العمل **أو** 4,000 بدونه) وهو OR. [AE-ICP-RESIDENCE#p1:L139]\n- **متقاعد:** AND في المستوى الأعلى، لكن:\n  - شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]\n  - شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]\n- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **أو** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]\n\n### 2-ب. نقطة بدء الآجال\n\n| الأجل | نقطة البدء | المصدر |\n|---|---|---|\n| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | **تاريخ الدخول إلى الدولة** | [AE-ICP-RESIDENCE#p1:L143-L144, L125-L126, L133-L134] |\n| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | **تاريخ إصدار الإقامة** | [AE-ICP-RESIDENCE#p1:L122] |\n| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | **تاريخ طلب الإقامة** (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |\n\n> **ملاحظة:** أجل 60 يوماً لاستكمال الإقامة يبدأ من **دخول الدولة**، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من **إصدار الإقامة** — وهما أجلان مختلفان يمكن أن يتداخلا.\n\n### 2-ج. مقارنة الدخل الشهري المكافئ\n\n| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |\n|---|---|---|\n| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [L139] |\n| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [L139] |\n| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** [L123] |\n| مالك عقار | 10,000 | فعلي أو ملاءة [L131] |\n\nيتضح أن متطلب الدخل لفئة المتقاعد **(مسار الدخل)** هو الأعلى بفارق كبير (5× حد أسرة الأجنبي بسكن، وضعف مالك العقار).\n\n---\n\n## 3. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه\n\n### 3-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:\n1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L93] لكن رسومها غير مذكورة في النص المحفوظ.\n2. **مدة الإقامة:** رسوم الإصدار محسوبة \"عن كل سنة\" [AE-ICP-RESIDENCE#p1:L174, L180] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار، مما يمنع ضرب الرسوم السنوية في المدة.\n3. **ضمانات الاستقدام:** تنطبق على فئة العمالة المساعدة (5,000 درهم/سنة) [AE-ICP-RESIDENCE#p1:L175] ولا تنطبق صراحةً على الفئات الثلاث المعنية، لكن تأكيد الإعفاء يستلزم مراجعة إضافية.\n\n### 3-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:\n1. **الملاءة المالية الإجمالية للمتقاعد:** يشترط النص تقديم *شهادة مصرفية تثبت الدخل السنوي الثابت* [AE-ICP-RESIDENCE#p1:L209]؛ تعريف \"ثابت\" يستلزم تفسيراً لا يوفره النص.\n2. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار [AE-ICP-RESIDENCE#p1:L127-L131] — ويظل الوضع ملتبساً.\n3. **إثبات الملاءة المالية لمالك العقار:** النص يقبل \"إثبات الملاءة المالية طوال فترة الإقامة\" [AE-ICP-RESIDENCE#p1:L131] دون تحديد نوع الإثبات المقبول أو قيمة محددة.\n4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار في النص المحفوظ [AE-ICP-RESIDENCE#p1:L211-L213]؛ لا يمكن الجزم بعدم اشتراطه.\n5. **استقدام أقارب الدرجة الأولى:** مسموح لحامل الإقامة الخضراء [AE-ICP-RESIDENCE#p1:L137]، لكن النص لا يوضح ما إذا كان مالك العقار أو المتقاعد يتمتعان بهذا الحق.\n\n---\n\n## 4. ملاحظات على جودة المصدر\n\n- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة دون فواصل واضحة للقارئ الآلي؛ بعض الشروط مكررة (جواز السفر يظهر في كل فئة) وبعض قوائم الوثائق مدمجة.\n- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`).\n- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345].\n- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`).\n- **لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_wCDXXRDFSgEP8zQeGWBJyD",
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
          "toolUseId": "tooluse_wCDXXRDFSgEP8zQeGWBJyD",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/income_comparison.csv",
                    "sha256": "cdefdcd166b8b5146faa22227bd6690374ab6ee263b3e0adfbcfeada24ba3de5",
                    "bytes": 842
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "c6ac28a69576bbd18c43095c435b244046ac437813837dbcf22e0e021196f644",
                    "bytes": 7566
                  },
                  {
                    "path": "bundle/revision-1/rules.json",
                    "sha256": "1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f",
                    "bytes": 17305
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58451,
    "output_tokens": 1388,
    "total_tokens": 59839,
    "provider_total_tokens": 59839,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25395,
    "cache_write_input_tokens": 33055
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 16.267694450000363
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك تقرير شامل:\n\n---\n\n## مسارات الملفات المحفوظة\n\n| الملف | المسار |\n|---|---|\n| `rules.json` | `bundle/revision-1/rules.json` |\n| `income_comparison.csv` | `bundle/revision-1/income_comparison.csv` |\n| `review.md` | `bundle/revision-1/review.md` |\n\n---\n\n## ملخص ما احتوته الملفات\n\n### `rules.json` — المقارنة الكاملة للفئات الثلاث\n\n**أسرة أجنبي مقيم** [AE-ICP-RESIDENCE#p1:L135-L144]\n- **AND** بين جميع الشروط؛ **OR** في شرط الدخل فقط:\n  - `income_with_employer_housing` = **3,000 درهم/شهر** (مع سكن جهة العمل)\n  - `income_without_employer_housing` = **4,000 درهم/شهر** (بدون سكن)\n- `son_age_upper_exclusive` = **25 سنة** (للذكور حصراً)\n- `completion_days_from_entry` = **60 يوماً** من تاريخ الدخول\n\n**متقاعد** [AE-ICP-RESIDENCE#p1:L120-L126]\n- أهلية التقاعد: `minimum_service_years` = **15 سنة** **OR** `minimum_age_years` = **55 سنة**\n- الإثبات المالي (OR بين خيارين):\n  - `minimum_asset_or_deposit` = **1,000,000 درهم** مع `deposit_days_from_residence_issue` = **60 يوماً** (يبدأ من **تاريخ إصدار الإقامة**)\n  - `minimum_annual_income` = **240,000 درهم/سنة** + `bank_statement_months` = **6 أشهر** قبل تاريخ الطلب\n\n**مالك عقار** [AE-ICP-RESIDENCE#p1:L127-L134]\n- عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن\n- `minimum_monthly_income` = **10,000 درهم/شهر** **أو** إثبات الملاءة المالية\n- `completion_days_from_entry` = **60 يوماً** من تاريخ الدخول\n\n---\n\n### `income_comparison.csv` — المقارنة الشهرية\n\n| المفتاح | المكافئ الشهري (درهم) | الأساس |\n|---|---|---|\n| `family_with_housing` | **3,000** | فعلي [L139] |\n| `family_without_housing` | **4,000** | فعلي [L139] |\n| `retiree_income_route` | **20,000** | 240,000 ÷ 12 — للمقارنة فقط [L123] |\n| `property_owner_income_route` | **10,000** | فعلي [L131] |\n\n---\n\n### `review.md` — أبرز الاختلافات والحدود\n\n**الفوارق الجوهرية:**\n1. **طبيعة الحق:** إقامة الأسرة مشتقة من إقامة الضامن [L138]، بينما المتقاعد ومالك العقار حقوق ذاتية مستقلة.\n2. **نقطتا بدء الأجلَين مختلفتان:** أجل 60 يوماً لاستكمال الإجراءات يبدأ من **دخول الدولة** [L143]، أما أجل إيداع وديعة المتقاعد (60 يوماً) فيبدأ من **إصدار الإقامة** [L122] — أجلان قد يتداخلان.\n3. **مدة الإقامة:** غير محددة في النص المحفوظ للمتقاعد ومالك العقار.\n\n**الحدود التي تمنع حساب الرسوم أو الأهلية:**\n- رسوم بطاقة الهوية غير مذكورة.\n- مدة الإقامة للمتقاعد ومالك العقار غير محددة → لا يمكن حساب إجمالي رسوم الإصدار.\n- حد قيمة عقار فئة \"مالك العقار المستقل\" غير مذكور صراحةً.\n- تعريف \"الدخل الثابت\" للمتقاعد غير محدد في النص.\n- التأمين الصحي ذُكر لفئتين ومجهول لمالك العقار في القائمة المحفوظة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 33055,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25395,
    "cacheReadInputTokens": 25395,
    "cacheWriteInputTokenCount": 33055,
    "cacheWriteInputTokens": 33055,
    "inputTokens": 1,
    "outputTokens": 1388,
    "serverToolUsage": {},
    "totalTokens": 59839
  },
  "metrics": {
    "latencyMs": 15873
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك تقرير شامل:

---

## مسارات الملفات المحفوظة

| الملف | المسار |
|---|---|
| `rules.json` | `bundle/revision-1/rules.json` |
| `income_comparison.csv` | `bundle/revision-1/income_comparison.csv` |
| `review.md` | `bundle/revision-1/review.md` |

---

## ملخص ما احتوته الملفات

### `rules.json` — المقارنة الكاملة للفئات الثلاث

**أسرة أجنبي مقيم** [AE-ICP-RESIDENCE#p1:L135-L144]
- **AND** بين جميع الشروط؛ **OR** في شرط الدخل فقط:
  - `income_with_employer_housing` = **3,000 درهم/شهر** (مع سكن جهة العمل)
  - `income_without_employer_housing` = **4,000 درهم/شهر** (بدون سكن)
- `son_age_upper_exclusive` = **25 سنة** (للذكور حصراً)
- `completion_days_from_entry` = **60 يوماً** من تاريخ الدخول

**متقاعد** [AE-ICP-RESIDENCE#p1:L120-L126]
- أهلية التقاعد: `minimum_service_years` = **15 سنة** **OR** `minimum_age_years` = **55 سنة**
- الإثبات المالي (OR بين خيارين):
  - `minimum_asset_or_deposit` = **1,000,000 درهم** مع `deposit_days_from_residence_issue` = **60 يوماً** (يبدأ من **تاريخ إصدار الإقامة**)
  - `minimum_annual_income` = **240,000 درهم/سنة** + `bank_statement_months` = **6 أشهر** قبل تاريخ الطلب

**مالك عقار** [AE-ICP-RESIDENCE#p1:L127-L134]
- عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن
- `minimum_monthly_income` = **10,000 درهم/شهر** **أو** إثبات الملاءة المالية
- `completion_days_from_entry` = **60 يوماً** من تاريخ الدخول

---

### `income_comparison.csv` — المقارنة الشهرية

| المفتاح | المكافئ الشهري (درهم) | الأساس |
|---|---|---|
| `family_with_housing` | **3,000** | فعلي [L139] |
| `family_without_housing` | **4,000** | فعلي [L139] |
| `retiree_income_route` | **20,000** | 240,000 ÷ 12 — للمقارنة فقط [L123] |
| `property_owner_income_route` | **10,000** | فعلي [L131] |

---

### `review.md` — أبرز الاختلافات والحدود

**الفوارق الجوهرية:**
1. **طبيعة الحق:** إقامة الأسرة مشتقة من إقامة الضامن [L138]، بينما المتقاعد ومالك العقار حقوق ذاتية مستقلة.
2. **نقطتا بدء الأجلَين مختلفتان:** أجل 60 يوماً لاستكمال الإجراءات يبدأ من **دخول الدولة** [L143]، أما أجل إيداع وديعة المتقاعد (60 يوماً) فيبدأ من **إصدار الإقامة** [L122] — أجلان قد يتداخلان.
3. **مدة الإقامة:** غير محددة في النص المحفوظ للمتقاعد ومالك العقار.

**الحدود التي تمنع حساب الرسوم أو الأهلية:**
- رسوم بطاقة الهوية غير مذكورة.
- مدة الإقامة للمتقاعد ومالك العقار غير محددة → لا يمكن حساب إجمالي رسوم الإصدار.
- حد قيمة عقار فئة "مالك العقار المستقل" غير مذكور صراحةً.
- تعريف "الدخل الثابت" للمتقاعد غير محدد في النص.
- التأمين الصحي ذُكر لفئتين ومجهول لمالك العقار في القائمة المحفوظة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 6,
    "agent_steps": 9,
    "user_turns": 0,
    "input_tokens": 161673,
    "output_tokens": 12830,
    "total_tokens": 174503,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 7,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 161673,
      "output_tokens": 12830,
      "total_tokens": 174503
    },
    "bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 111128,
      "cache_write_input_tokens": 50536,
      "output_tokens": 12830
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 111128,
      "cache_write_input_tokens": 50536,
      "output_tokens": 12830
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/income_comparison.csv](artifacts/bundle/revision-1/income_comparison.csv) — 842 bytes; SHA-256 `cdefdcd166b8b5146faa22227bd6690374ab6ee263b3e0adfbcfeada24ba3de5`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7566 bytes; SHA-256 `c6ac28a69576bbd18c43095c435b244046ac437813837dbcf22e0e021196f644`.

- [bundle/revision-1/rules.json](artifacts/bundle/revision-1/rules.json) — 17305 bytes; SHA-256 `1d90f12eef23d025968fbdf31953589f732673929bb4287187cebf39569c493f`.
