# Exact Bedrock Converse walkthrough — GOV-TA-MA-001-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-001-ar",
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
    "conditions_sha256": "1352ef05c4b79cadce47e96563cf76ceba635c1c27bcd856774f2df4c4998098",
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
        "text": "رقمن نموذج وصل إيداع طلبات الحصول على القرارات الإدارية في الدورية المغربية D-2794 المؤرخة 21 أبريل 2021، للاحتفاظ بمخطط تحضيري تاريخي قابل للتدقيق. لا يوجد ملف طلب أو شخص أو قرار إداري محدد. احفظ receipt_draft.json بالمفاتيح header,document_rows,administrative,issued؛ مثّل حقول رأس الوصل والحقول الإدارية الحقيقية بقيم null، واجعل document_rows فارغة وissued=false. وانقل أمثلة جدول الوثائق المطبوعة في printed_examples.csv، منفصلة عن المسودة، بالأعمدة row,document_label,deposited,external_with_permission,missing_from_applicant؛ رقم الصفوف بدءاً من 1، وانقل X والفراغات كما وردت. احفظ review.md يشرح معاني الخانات والحواشي وتبعيات استكمال الملف والجهات والآجال دون اختلاق بيانات أو افتراض أن كل حكم ما زال سارياً. أرفق الدورية الأصلية كاملة باسم circular.pdf وأعطني مسارات الملفات."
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
    "input_tokens": 8664,
    "output_tokens": 66,
    "total_tokens": 8730,
    "provider_total_tokens": 8730,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8661
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7039962009998817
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
            "toolUseId": "tooluse_mDmSJacytBHMeX97Li69KL",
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
        "inputTokens": 8661,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8661,
    "cacheWriteInputTokens": 8661,
    "inputTokens": 3,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 8730
  },
  "metrics": {
    "latencyMs": 1183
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
          "toolUseId": "tooluse_mDmSJacytBHMeX97Li69KL",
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
          "toolUseId": "tooluse_mDmSJacytBHMeX97Li69KL",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-SRC-CIRCULAR-D2794",
                    "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                    "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                    "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                    "publication_date": "2021-04-21",
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 14,
                    "page_line_counts": [
                      27,
                      27,
                      28,
                      27,
                      19,
                      24,
                      34,
                      27,
                      31,
                      23,
                      28,
                      24,
                      24,
                      33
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
    "input_tokens": 9110,
    "output_tokens": 101,
    "total_tokens": 9211,
    "provider_total_tokens": 9211,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8661,
    "cache_write_input_tokens": 448
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.799959060999754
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_klayqkIKkKEjEH3XwQXOZ3",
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
        "inputTokens": 448,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8661,
    "cacheReadInputTokens": 8661,
    "cacheWriteInputTokenCount": 448,
    "cacheWriteInputTokens": 448,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 9211
  },
  "metrics": {
    "latencyMs": 1265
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_klayqkIKkKEjEH3XwQXOZ3",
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
          "toolUseId": "tooluse_klayqkIKkKEjEH3XwQXOZ3",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 1,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المملكة المغربية"
                  },
                  {
                    "line": 2,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 3,
                    "text": "المديرية العامة للجماعات الترابية"
                  },
                  {
                    "line": 4,
                    "text": "مديرية تنمية الكفاءات والتحول الرقمي"
                  },
                  {
                    "line": 5,
                    "text": "رقم: D-2794"
                  },
                  {
                    "line": 6,
                    "text": "تاريخ: 21 أبريل 2021"
                  },
                  {
                    "line": 7,
                    "text": "وزير الداخلية"
                  },
                  {
                    "line": 8,
                    "text": "إلى السيدات والسادة"
                  },
                  {
                    "line": 9,
                    "text": "- ولاة الجهات وعمال عمالات وعمالات المقاطعات وأقاليم المملكة"
                  },
                  {
                    "line": 10,
                    "text": "- رئيسات ورؤساء مجالس الجماعات الترابية"
                  },
                  {
                    "line": 11,
                    "text": "الموضوع: تطبيق مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية من طرف الجماعات الترابية ومجموعاتها وهيئاتها."
                  },
                  {
                    "line": 12,
                    "text": "سلام تام بوجود مولانا الإمام"
                  },
                  {
                    "line": 13,
                    "text": "وبعد، تنفيذا للتوجيهات الملكية السامية لصاحب الجلالة الملك محمد السادس نصره الله وأيده الرامية إلى تمكين المرتفق، مواطنا كان أو مقاولة، من قضاء مصالحه في أحسن الظروف والآجال، مع"
                  },
                  {
                    "line": 14,
                    "text": "الحرص على تبسيط المساطر وشفافيتها وتقريب المرافق والخدمات الأساسية منه، تم بتاريخ 19 مارس 2020 إصدار الظهير الشريف رقم 1.20.06 بتنفيذ القانون رقم 55.19 المتعلق بتبسيط المساطر"
                  },
                  {
                    "line": 15,
                    "text": "والإجراءات الإدارية وبعض النصوص التنظيمية المتعلقة به."
                  },
                  {
                    "line": 16,
                    "text": "وتجب الإشارة إلى أن القانون رقم 55.19 قد جاء بمجموعة من المبادئ والقواعد الجديدة التي تنظم المساطر والإجراءات الإدارية المتعلقة بالقرارات الإدارية، التي يطلبها المرتفقون من كل شخص"
                  },
                  {
                    "line": 17,
                    "text": "اعتباري خاضع للقانون العام، بما فيها الجماعات الترابية ومجموعاتها وهيئاتها."
                  },
                  {
                    "line": 18,
                    "text": "1. أهم مستجدات القانون رقم 55.19"
                  },
                  {
                    "line": 19,
                    "text": "يلزم القانون رقم 55.19 الإدارات بمطالبة المرتفقين حصريا، بالقرارات الإدارية والوثائق والمستندات التي تنص عليها النصوص التشريعية أو التنظيمية الجاري بها العمل والتي تم نشرها"
                  },
                  {
                    "line": 20,
                    "text": "بالبوابة الوطنية للمساطر والإجراءات الإدارية. كما يمنع مطالبة المرتفق بأكثر من نسخة واحدة من ملف الطلب المتعلق بالقرار الإداري والوثائق المكونة له أو بتصحيح الإمضاء على الوثائق"
                  },
                  {
                    "line": 21,
                    "text": "والمستندات المكونة للملف، هذا فضلا عن عدم المطالبة بنسخ مطابقة لأصل الوثائق والمستندات المكونة لملف الطلب."
                  },
                  {
                    "line": 22,
                    "text": "وقد تم تحديد الأجل الأقصى لتسليم كل قرار إداري، إذ يجب أن لا يتعدى هذا الأجل في جميع الحالات 30 يوما، فيما يتعلق بالقرارات الإدارية المتعلقة بإنجاز مشاريع الاستثمار و60 يوما فيما"
                  },
                  {
                    "line": 23,
                    "text": "يخص باقي القرارات الإدارية، مع إمكانية تمديد هذا الأجل مرة واحدة فقط عندما تقتضي معالجة طلب المرتفق إنجاز خبرة تقنية أو بحث عمومي، وفق ضوابط يحددها القانون."
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "1"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "الرقم مكتوب بخط اليد؛ التاريخ ظاهر في ختم أزرق. علامات القلم غير اللفظية محفوظة في الصورة ولم تُحوّل إلى كلمات.",
                  "عبارة «19 مارس 2020» منسوخة كما تظهر في متن الدورية؛ لم تُصحّح اعتمادا على مصادر أخرى."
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
    "input_tokens": 11358,
    "output_tokens": 101,
    "total_tokens": 11459,
    "provider_total_tokens": 11459,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9109,
    "cache_write_input_tokens": 2248
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7176321789997928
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "page": 2,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_uwG7GS320W9K7BHfPNcvws",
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
        "inputTokens": 2248,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9109,
    "cacheReadInputTokens": 9109,
    "cacheWriteInputTokenCount": 2248,
    "cacheWriteInputTokens": 2248,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 11459
  },
  "metrics": {
    "latencyMs": 1249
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "page": 2,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_uwG7GS320W9K7BHfPNcvws",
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
          "toolUseId": "tooluse_uwG7GS320W9K7BHfPNcvws",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 2,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "وتجدر الإشارة أيضا، إلى أن هذا القانون يلزم الإدارة بتسليم المرتفقين وصلا عند إيداعهم لطلباتهم المتعلقة بالقرارات الإدارية التي لا يتم تسليمها على الفور، حيث يعتد بالتاريخ المضمن"
                  },
                  {
                    "line": 2,
                    "text": "في هذا الوصل لتحديد مدى احترام آجال تسليم القرار وعند الاقتضاء لتطبيق مبدأ اعتبار سكوت الإدارة بمثابة موافقة أو لتقديم الطعون الإدارية (الملحق رقم 4)."
                  },
                  {
                    "line": 3,
                    "text": "وفي هذا الإطار، سيتم تحديد القرارات الإدارية التي يمكن أن يعتبر فيها سكوت الإدارة، بعد انصرام الآجال المحددة، بمثابة موافقة، بنص تنظيمي ينشر لاحقا."
                  },
                  {
                    "line": 4,
                    "text": "كما أنه تم تأطير هذه العملية، بما يكفل للمرتفق ضمان الاستفادة من هذا الحق، حيث يمكن لهذا الأخير، عند انقضاء الآجال المحددة لتسليم القرار الإداري المعني (فيما يتعلق بالقرارات"
                  },
                  {
                    "line": 5,
                    "text": "الإدارية المسلمة من طرف الجماعات الترابية أو مجموعاتها أو هيئاتها)، أن يتقدم بطلب لرئيس الجماعة الترابية أو المجموعة أو الهيئة المعني، الذي يتوجب عليه، داخل أجل 7 أيام من تقديم"
                  },
                  {
                    "line": 6,
                    "text": "الطلب، تسليم المرتفق قرارا إداريا يفيد أن سكوت الإدارة هو بمثابة موافقة."
                  },
                  {
                    "line": 7,
                    "text": "وفي حالة عدم تسلمه لهذا القرار بعد انقضاء أجل 7 أيام المشار إليه أعلاه، يلجأ المرتفق إلى والي الجهة أو عامل العمالة أو الإقليم، حسب الحالة، قصد طلب الإشهاد بالسكوت المعتبر بمثابة"
                  },
                  {
                    "line": 8,
                    "text": "موافقة. ويسلم الوالي أو العامل المعني الإشهاد المطلوب، بعد مراسلة الرئيس المعني قصد الإدلاء بتوضيحات كتابية حول أسباب امتناعه عن تسليم القرار الإداري، وذلك داخل أجل لا يتعدى 10"
                  },
                  {
                    "line": 9,
                    "text": "أيام ابتداء من تاريخ التوصل بطلب المرتفق."
                  },
                  {
                    "line": 10,
                    "text": "أما فيما يخص القرارات التي لا يمكن أن يعتبر فيها سكوت الإدارة بمثابة موافقة، فقد أجاز القانون رقم 55.19 للمرتفق، في حالتي سكوت الإدارة أو ردها السلبي، داخل أجل لا يتعدى 30 يوما"
                  },
                  {
                    "line": 11,
                    "text": "ابتداء من تاريخ انقضاء الآجال المحددة لتسليم القرار أو من تاريخ تلقي الرد السلبي، إمكانية تقديمه لطعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو هيئة الجماعة الترابية"
                  },
                  {
                    "line": 12,
                    "text": "المكلفة بتسليم القرار الإداري موضوع الطلب. وفي حالة عدم رد هذا الأخير داخل أجل أقصاه 15 يوما، يجوز للمرتفق إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم، الذي يقوم بمراسلة"
                  },
                  {
                    "line": 13,
                    "text": "الرئيس المعني بغرض دعوته للبت في موضوع الطعن المقدم داخل أجل لا يتعدى 10 أيام ابتداء من تاريخ التوصل بطلب الطعن."
                  },
                  {
                    "line": 14,
                    "text": "انطلاقا مما سلف، تتطلب أجرأة القانون رقم 55.19 من جهة، تظافر جهود وانخراط كل المتدخلين على المستوى المركزي والترابي والمجالس المنتخبة، ومن جهة أخرى اعتماد البوابة الوطنية للمساطر"
                  },
                  {
                    "line": 15,
                    "text": "والإجراءات الإدارية لما لها من دور محوري في تنزيل هذا الورش الوطني."
                  },
                  {
                    "line": 16,
                    "text": "2. أجرأة مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية"
                  },
                  {
                    "line": 17,
                    "text": "2.1 - على مستوى المديرية العامة للجماعات الترابية:"
                  },
                  {
                    "line": 18,
                    "text": "نظرا للأهمية التي يكتسيها هذا القانون، عبأت وزارة الداخلية، من خلال المديرية العامة للجماعات الترابية، جميع الطاقات والإمكانيات اللازمة لبلوغ الغايات المرجوة منه، داخل الآجال"
                  },
                  {
                    "line": 19,
                    "text": "المحددة."
                  },
                  {
                    "line": 20,
                    "text": "وأخذا بعين الاعتبار المبادئ والقواعد والضوابط التي جاء بها القانون رقم 55.19 ونصوصه التطبيقية، مكنت هذه المقاربة من جرد وتصنيف وتوثيق وتدوين ما مجموعه 146 قرارا إداريا يخص مجالات"
                  },
                  {
                    "line": 21,
                    "text": "تدخل الجماعات الترابية ومجموعاتها وهيئاتها (الملحق رقم 1). حيث همت هذه القرارات مجالات التعمير والربط بالشبكات العمومية والوقاية وحفظ الصحة والحالة المدنية والجبايات المحلية"
                  },
                  {
                    "line": 22,
                    "text": "واحتلال الملك العمومي الجماعي والأنشطة الاقتصادية والحرفية والصناعية والنقل. وتطبيقا لمقتضيات المادة 26 من نفس القانون، فقد تم نشر جميع هذه القرارات بالبوابة الوطنية للمساطر"
                  },
                  {
                    "line": 23,
                    "text": "والإجراءات الإدارية: www.idarati.ma."
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "2"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 14266,
    "output_tokens": 101,
    "total_tokens": 14367,
    "provider_total_tokens": 14367,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11357,
    "cache_write_input_tokens": 2908
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.159219267000026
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_8czqtq9a5zNLkEXD8ns4mO",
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
        "inputTokens": 2908,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11357,
    "cacheReadInputTokens": 11357,
    "cacheWriteInputTokenCount": 2908,
    "cacheWriteInputTokens": 2908,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 14367
  },
  "metrics": {
    "latencyMs": 1634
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_8czqtq9a5zNLkEXD8ns4mO",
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
          "toolUseId": "tooluse_8czqtq9a5zNLkEXD8ns4mO",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 3,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "كما وجب التأكيد، على أن القرارات الإدارية التي كانت تسلم سابقا من طرف مصالح الجماعات على الخصوص، والتي تبين على أنها لا تتوفر على سند قانوني ولكونها فقط قرارات متعلقة بإثبات حالة"
                  },
                  {
                    "line": 2,
                    "text": "أو واقع (الملحق رقم 02) لم يتم نشرها، وذلك انسجاما مع جوهر القانون رقم 55.19. وفي هذا الإطار، من المنتظر أن يتم تعويض هذه القرارات بتصاريح للشرف من طرف القطاعات الوزارية والمؤسسات"
                  },
                  {
                    "line": 3,
                    "text": "المعنية بلائحة هذه القرارات التي تشكل وثائق يتم طلبها في بعض الحالات من مرتفقيها أو مرتفقي المصالح التابعة لها أو الخاضعة لمراقبتها."
                  },
                  {
                    "line": 4,
                    "text": "ونظرا للدور الأساسي الذي تلعبه الرقمنة في تفعيل ورش تبسيط المساطر والإجراءات الإدارية، بادرت وزارة الداخلية، في إطار مقاربة استباقية، إلى رقمنة مجموعة من المساطر والإجراءات"
                  },
                  {
                    "line": 5,
                    "text": "الإدارية المتعلقة بالقرارات الإدارية المسلمة من طرف الجماعات الترابية، وذلك عبر إحداث منصات خاصة أو تطوير خدمات إلكترونية (الملحق رقم 3). كما عملت المديرية العامة للجماعات الترابية"
                  },
                  {
                    "line": 6,
                    "text": "ابتداء من شهر مارس 2021 على إعداد وتنظيم برنامج تحسيسي قصد التعريف بمضامين القانون 55-19 وفهم مشترك لمقتضياته لفائدة ممثلي أقسام الجماعات الترابية بالعمالات والأقاليم وكذا"
                  },
                  {
                    "line": 7,
                    "text": "المسؤولين عن هذا الورش على مستوى الجماعات الترابية."
                  },
                  {
                    "line": 8,
                    "text": "2.2 - على مستوى الإدارة الترابية:"
                  },
                  {
                    "line": 9,
                    "text": "اعتبارا للأهمية البالغة لهذا الورش، يضطلع السيدة والسادة ولاة الجهات وعمال عمالات وعمالات المقاطعات وأقاليم المملكة بأدوار أساسية لبلوغ الغايات المرجوة منه، وذلك من خلال:"
                  },
                  {
                    "line": 10,
                    "text": "• عقد لقاءات تواصلية مع السيدات والسادة رؤساء مجالس الجماعات الترابية ومجالس المقاطعات والغرف والهيئات المهنية ومسؤولي المصالح الإدارية وشركات التنمية المحلية ووكالات توزيع الماء"
                  },
                  {
                    "line": 11,
                    "text": "والكهرباء وشركات التدبير المفوض، بالإضافة إلى الفعاليات الاقتصادية والجمعوية ووسائل الإعلام المحلية والوطنية، مع مراعاة التدابير الاحترازية والوقائية المرتبطة بمحاصرة فيروس كورونا"
                  },
                  {
                    "line": 12,
                    "text": "أو تنظيم هذه اللقاءات عبر تقنية المناظرة المرئية، للتعريف بالقانون رقم 55.19 والبوابة الوطنية للمساطر والإجراءات الإدارية. وستتم موافاتكم عبر البريد الإلكتروني \"admin\" بعرض حول أهم"
                  },
                  {
                    "line": 13,
                    "text": "مستجدات القانون رقم 55.19 قصد الاستعانة به في هذه اللقاءات، عند الحاجة؛"
                  },
                  {
                    "line": 14,
                    "text": "• السهر على تعميم المنصات الإلكترونية المتاحة (طبقا للمواد 13 و25 من القانون رقم 55.19) على جميع الجماعات الترابية، مع الحرص على ضمان انخراطها في جميع أوراش الرقمنة التي تباشرها"
                  },
                  {
                    "line": 15,
                    "text": "الوزارة حاليا؛"
                  },
                  {
                    "line": 16,
                    "text": "• تتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية التي توفرها المنصات الإلكترونية خاصة المؤشرات المتعلقة بالآجال، والحرص على أن يتم اتخاذ الإجراءات الإدارية والتأديبية"
                  },
                  {
                    "line": 17,
                    "text": "الجاري بها العمل في حق المخالفين الذين لا يحترمون هذه الآجال؛"
                  },
                  {
                    "line": 18,
                    "text": "• السهر على التطبيق السليم لمسطرة اعتبار سكوت الإدارة بمثابة موافقة ومسطرة الطعن الإداري (مباشرة بعد صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد"
                  },
                  {
                    "line": 19,
                    "text": "القرارات المعنية بهذا الإجراء)؛"
                  },
                  {
                    "line": 20,
                    "text": "• السهر على أن تقوم الجماعات الترابية ومجموعاتها وهيئاتها بتعليل جميع قراراتها الإدارية السلبية وفق التشريع الجاري به العمل."
                  },
                  {
                    "line": 21,
                    "text": "2.3 - على مستوى الجماعات الترابية ومجموعاتها وهيئاتها:"
                  },
                  {
                    "line": 22,
                    "text": "يضطلع السيدات والسادة رؤساء مجالس الجماعات الترابية ومجموعاتها وهيئاتها ومجالس المقاطعات بالمهام التالية:"
                  },
                  {
                    "line": 23,
                    "text": "• تمكين كل الموظفين العاملين بالجماعات الترابية ومجموعاتها وهيئاتها من الاستفادة من دورات التحسيس والتكوين بالتنسيق مع السيدة والسادة ولاة الجهات وعمال العمالات وعمالات المقاطعات"
                  },
                  {
                    "line": 24,
                    "text": "والأقاليم، خصوصا فيما يتعلق باقتراح الموظفين المستهدفين من هذه الدورات؛"
                  },
                  {
                    "line": 25,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 26,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 28,
                    "text": "3"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 17100,
    "output_tokens": 101,
    "total_tokens": 17201,
    "provider_total_tokens": 17201,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14265,
    "cache_write_input_tokens": 2834
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0114839829998346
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_oY9ept1bNA3peFXYuSaYUx",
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
        "inputTokens": 2834,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14265,
    "cacheReadInputTokens": 14265,
    "cacheWriteInputTokenCount": 2834,
    "cacheWriteInputTokens": 2834,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 17201
  },
  "metrics": {
    "latencyMs": 1470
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_oY9ept1bNA3peFXYuSaYUx",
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
          "toolUseId": "tooluse_oY9ept1bNA3peFXYuSaYUx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 4,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "• الانخراط في حملات التواصل الخارجي، وذلك من خلال تعليق الملصقات واللافتات بمقرات الجماعات الترابية ومجموعاتها وهيئاتها والانفتاح على جمعيات المجتمع المدني المهتمة؛"
                  },
                  {
                    "line": 2,
                    "text": "• حث جميع الموظفين وإلزامهم بعدم مطالبة المرتفقين إلا بالمساطر والإجراءات والوثائق المنشورة ببوابة \"إدارتي\"، مع ضرورة احترام الآجال المنصوص عليها وتسليم وصل للمرتفقين، وفق النموذج"
                  },
                  {
                    "line": 3,
                    "text": "المحدد (الملحق رقم 4)، بالنسبة للقرارات الإدارية التي لا تسلم على الفور، والحرص على اتخاذ الإجراءات الإدارية والتأديبية اللازمة الجاري بها العمل في حق كل من خالف ذلك؛"
                  },
                  {
                    "line": 4,
                    "text": "• تعليل جميع القرارات الإدارية السلبية وفق التشريع الجاري به العمل؛"
                  },
                  {
                    "line": 5,
                    "text": "• التطبيق السليم لمسطرة اعتبار سكوت الإدارة بمثابة موافقة ومسطرة الطعن الإداري (مباشرة بعد صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد القرارات"
                  },
                  {
                    "line": 6,
                    "text": "المعنية بهذا الإجراء)؛"
                  },
                  {
                    "line": 7,
                    "text": "• تتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية التي ستوفرها المنصات الإلكترونية خاصة المؤشرات المتعلقة بالآجال؛"
                  },
                  {
                    "line": 8,
                    "text": "• الانخراط الكلي في المنصات الإلكترونية المتاحة (طبقا للمواد 13 و25 من القانون رقم 55.19) وفي جميع أوراش الرقمنة التي تباشرها وزارة الداخلية حاليا."
                  },
                  {
                    "line": 9,
                    "text": "3. البوابة الوطنية للمساطر والإجراءات الإدارية: http://idarati.ma"
                  },
                  {
                    "line": 10,
                    "text": "في إطار تفعيل مقتضيات المادة 26 من القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، تم العمل على إحداث البوابة الوطنية للمساطر والإجراءات الإدارية، التي تشكل منصة"
                  },
                  {
                    "line": 11,
                    "text": "رقمية مشتركة وموحدة لجميع القرارات الإدارية التي تصدرها الإدارة بمختلف أصنافها والتي توفر فضاء إخباريا باللغة العربية، يمكن المرتفقين من الإطلاع على جميع المعلومات الخاصة بالمساطر"
                  },
                  {
                    "line": 12,
                    "text": "والإجراءات الإدارية، كما توفر فضاء خاصا بالإدارات، يمكن هذه الأخيرة من وضع مشاريع مصنفات القرارات الإدارية واقتراح تحيينها عند الاقتضاء، بطريقة إلكترونية وفق ضوابط وآليات سيتم"
                  },
                  {
                    "line": 13,
                    "text": "تحديدها لاحقا."
                  },
                  {
                    "line": 14,
                    "text": "كما سيتم مواصلة الاشتغال خلال الأشهر المقبلة لتوفير الخدمات التالية:"
                  },
                  {
                    "line": 15,
                    "text": "• إحداث فضاء تفاعلي لفائدة المرتفق خاص بكل ما يتعلق بإيداع طلبات القرارات الإدارية وتسليم وصل الإيداع وتتبع الطلبات. بالإضافة إلى توفير الخدمات الرقمية المتعلقة باعتبار سكوت"
                  },
                  {
                    "line": 16,
                    "text": "الإدارة بمثابة موافقة، بعد انصرام الأجل المحدد، مع تمكين المرتفق من إيداع وتتبع الطعون الإدارية؛"
                  },
                  {
                    "line": 17,
                    "text": "• ربط المنصات المتاحة حاليا (\"النظام المعلوماتي لتحديث الحالة المدنية\" \"رخص\" و\"وثيقة\" و\"شكاية\" و\"مكتب الضبط الرقمي\") التي تقدم خدمات للمرتفقين بطريقة تفاعلية ومباشرة مع البوابة"
                  },
                  {
                    "line": 18,
                    "text": "الوطنية للمساطر والإجراءات الإدارية؛"
                  },
                  {
                    "line": 19,
                    "text": "• نشر وتتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية؛"
                  },
                  {
                    "line": 20,
                    "text": "• توفير لغات أخرى بالمنصة."
                  },
                  {
                    "line": 21,
                    "text": "كما سيتم في مرحلة ثالثة بعد تعميم عمليات الرقمنة الشاملة، والتي حددها القانون في خمس سنوات، خلق فضاء خاص بالتبادل الرقمي للمستندات والوثائق والبيانات الضرورية فيما بين المصالح"
                  },
                  {
                    "line": 22,
                    "text": "المعنية، والذي سيمكن من معالجة طلبات القرارات الإدارية بشكل تلقائي بين الإدارات دون مطالبة المرتفق بها."
                  },
                  {
                    "line": 23,
                    "text": "******"
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "4"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 19671,
    "output_tokens": 101,
    "total_tokens": 19772,
    "provider_total_tokens": 19772,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17099,
    "cache_write_input_tokens": 2571
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0407577570003923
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_Df3QGbGnf4kUYiF4eh2YY7",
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
        "inputTokens": 2571,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17099,
    "cacheReadInputTokens": 17099,
    "cacheWriteInputTokenCount": 2571,
    "cacheWriteInputTokens": 2571,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 19772
  },
  "metrics": {
    "latencyMs": 1524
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_Df3QGbGnf4kUYiF4eh2YY7",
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
          "toolUseId": "tooluse_Df3QGbGnf4kUYiF4eh2YY7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 5,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "وإذ أدعوكم إلى تعميم هذه الدورية على جميع مصالحكم وشرح مضمونها والسهر على تطبيقها من طرف الموارد البشرية للجماعات الترابية ومجموعاتها وهيئاتها، تبقى مصالح هذه الوزارة رهن إشارتكم"
                  },
                  {
                    "line": 2,
                    "text": "لتوفير كل الشروط والإمكانيات من أجل ضمان التطبيق الأمثل لمضمونها، مع إمكانية الإدلاء بكل ملاحظة أو اقتراح بخصوص القرارات الإدارية الخاصة بالجماعات الترابية ومجموعاتها وهيئاتها"
                  },
                  {
                    "line": 3,
                    "text": "والتي تم نشرها بالبوابة الوطنية للمساطر والإجراءات الإدارية، على أن لا تتعارض هذه الملاحظات أو المقترحات مع القواعد والمبادئ المشار إليها سلفا والمضمنة في القانون رقم 55.19."
                  },
                  {
                    "line": 4,
                    "text": "كما يجب عند تقديم هذه الملاحظات أو الاقتراحات، استحضار ضرورة توحيد المساطر الإدارية المتعلقة بالجماعات الترابية على الصعيد الوطني، بغية تيسير عملية تبسيطها ورقمنتها. وقد تم وضع"
                  },
                  {
                    "line": 5,
                    "text": "بريد إلكتروني للتواصل معكم في هذا الشأن: CT.procedures@interieur.gov.ma."
                  },
                  {
                    "line": 6,
                    "text": "وفي الختام، أهيب بالسيدة والسادة الولاة والعمال وكذلك السيدات والسادة رؤساء مجالس الجماعات الترابية بذل كل الجهود من أجل إنجاح هذا الورش الوطني الهام، والذي سيشكل لا محالة منعطفا"
                  },
                  {
                    "line": 7,
                    "text": "هاما في تحديث وتقريب خدمات الإدارة بالنجاعة اللازمة، فضلا عن التأسيس لعلاقة جديدة مبنية على الثقة والشفافية والحكامة الجيدة."
                  },
                  {
                    "line": 8,
                    "text": "والسلام."
                  },
                  {
                    "line": 9,
                    "text": "وزير الداخلية"
                  },
                  {
                    "line": 10,
                    "text": "عبد الوافي لفتيت"
                  },
                  {
                    "line": 11,
                    "text": "المرفقات:"
                  },
                  {
                    "line": 12,
                    "text": "1) لائحة القرارات الإدارية المتعلقة بالجماعات الترابية ومجموعاتها وهيئاتها، حسب المجالات، والتي تم نشرها بالبوابة الوطنية للإجراءات والمساطر الإدارية"
                  },
                  {
                    "line": 13,
                    "text": "2) لائحة القرارات التي تم حذفها"
                  },
                  {
                    "line": 14,
                    "text": "3) لائحة المنصات والخدمات الرقمية المتاحة."
                  },
                  {
                    "line": 15,
                    "text": "4) نموذج وصل إيداع طلبات الحصول على القرارات الإدارية."
                  },
                  {
                    "line": 16,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 17,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 18,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 19,
                    "text": "5"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "ختم اسم وزير الداخلية وتوقيع ظاهرين؛ الاسم المقروء نُسخ، ورسم التوقيع وعلامة القلم غير اللفظية محفوظان في الصورة."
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
    "input_tokens": 21471,
    "output_tokens": 101,
    "total_tokens": 21572,
    "provider_total_tokens": 21572,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19670,
    "cache_write_input_tokens": 1800
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5245898499997566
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_CF6v0uO0x4UpfujpwK5cCR",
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
        "inputTokens": 1800,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19670,
    "cacheReadInputTokens": 19670,
    "cacheWriteInputTokenCount": 1800,
    "cacheWriteInputTokens": 1800,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 21572
  },
  "metrics": {
    "latencyMs": 1116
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_CF6v0uO0x4UpfujpwK5cCR",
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
          "toolUseId": "tooluse_CF6v0uO0x4UpfujpwK5cCR",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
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
                    "text": "الملحق رقم 1: لائحة القرارات الإدارية الخاصة بالجماعات الترابية ومجموعاتها وهيئاتها"
                  },
                  {
                    "line": 2,
                    "text": "المجال | اسم القرار"
                  },
                  {
                    "line": 3,
                    "text": "الأنشطة الاقتصادية، الحرفية والصناعية"
                  },
                  {
                    "line": 4,
                    "text": "1 | قرار الترخيص باستغلال مؤسسة مصنفة من الدرجة الثانية"
                  },
                  {
                    "line": 5,
                    "text": "2 | التصريح باستغلال مؤسسة مصنفة من الدرجة الثالثة"
                  },
                  {
                    "line": 6,
                    "text": "3 | التصريح بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم - اللائحة 1-"
                  },
                  {
                    "line": 7,
                    "text": "4 | قرار الإذن بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم خاضع لدفتر التحملات - اللائحة 2-"
                  },
                  {
                    "line": 8,
                    "text": "5 | قرار الإذن بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم خاضع لبحث المنافع والمضار أو بحث المنافع والمضار ودفتر التحملات - اللائحة 3-"
                  },
                  {
                    "line": 9,
                    "text": "6 | قرار الإذن بالفتح المبكر أو الإغلاق المتأخر"
                  },
                  {
                    "line": 10,
                    "text": "7 | قرار إلغاء رخصة أو تصريح"
                  },
                  {
                    "line": 11,
                    "text": "8 | قرار تحويل رخصة، إذن أو تصريح في اسم آخر"
                  },
                  {
                    "line": 12,
                    "text": "الشبكات العمومية"
                  },
                  {
                    "line": 13,
                    "text": "09 | الاشتراك في شبكة الماء الصالح للشرب والكهرباء من التوتر المنخفض"
                  },
                  {
                    "line": 14,
                    "text": "10 | الاشتراك في شبكة الكهرباء من التوتر المتوسط"
                  },
                  {
                    "line": 15,
                    "text": "11 | فسخ عقد الاشتراك المتعلق بالماء الصالح للشرب و/أو الكهرباء"
                  },
                  {
                    "line": 16,
                    "text": "12 | تجهيز التجزئات والمجموعات العقارية بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء"
                  },
                  {
                    "line": 17,
                    "text": "13 | الربط بشبكة الماء الصالح للشرب والتطهير السائل للوحدات الصناعية"
                  },
                  {
                    "line": 18,
                    "text": "14 | الربط الفردي بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء من التوتر المنخفض"
                  },
                  {
                    "line": 19,
                    "text": "15 | الربط بشبكة الكهرباء من التوتر المتوسط"
                  },
                  {
                    "line": 20,
                    "text": "16 | الربط الاجتماعي بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء بالنسبة للموزعين المانحين لهذه الخدمة"
                  },
                  {
                    "line": 21,
                    "text": "17 | الربط الفردي بشبكة الماء الصالح للشرب والكهرباء بالنسبة للعدادات المشتركة الخاصة بالاستعمالات المنزلية، والموجودة بالمدن العتيقة أو بالأحياء غير المهيكلة أو تلك التي توجد في"
                  },
                  {
                    "line": 22,
                    "text": "طور الهيكلة"
                  },
                  {
                    "line": 23,
                    "text": "18 | الاستفادة من نظام فوترة العدادات المشتركة للماء والكهرباء بالمدن العتيقة والأحياء غير المهيكلة"
                  },
                  {
                    "line": 24,
                    "text": "1"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "الجدول ذو ثلاثة أعمدة: عمود الترقيم بلا عنوان، ثم المجال، ثم اسم القرار. قيم المجال خلايا مدمجة تشمل الصفوف 1–8 والصفوف 09–18؛ مُثلت كترويسة قبل صفوفها دون تغيير ترتيب الصفوف.",
                  "علامة قلم غير لفظية أعلى الصفحة محفوظة في الصورة."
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
    "input_tokens": 23407,
    "output_tokens": 101,
    "total_tokens": 23508,
    "provider_total_tokens": 23508,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21470,
    "cache_write_input_tokens": 1936
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.4091377810004815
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_jHvEpqEBKEUugcIodTxIDy",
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
    "cacheReadInputTokenCount": 21470,
    "cacheReadInputTokens": 21470,
    "cacheWriteInputTokenCount": 1936,
    "cacheWriteInputTokens": 1936,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 23508
  },
  "metrics": {
    "latencyMs": 2850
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_jHvEpqEBKEUugcIodTxIDy",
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
          "toolUseId": "tooluse_jHvEpqEBKEUugcIodTxIDy",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 7,
                "total_lines": 34,
                "start_line": 1,
                "end_line": 34,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الوقاية وحفظ الصحة"
                  },
                  {
                    "line": 2,
                    "text": "19 | شهادة معاينة الوفاة"
                  },
                  {
                    "line": 3,
                    "text": "20 | رخصة دفن جثة متوفاة داخل المنزل أو بإحدى المؤسسات الصحية"
                  },
                  {
                    "line": 4,
                    "text": "21 | رخصة دفن جثة منقولة من خارج الوطن"
                  },
                  {
                    "line": 5,
                    "text": "22 | رخصة نقل الجثة من جماعة إلى أخرى داخل نفس العمالة أو الإقليم"
                  },
                  {
                    "line": 6,
                    "text": "23 | رخصة نقل الجثة من عمالة أو إقليم إلى آخر"
                  },
                  {
                    "line": 7,
                    "text": "24 | رخصة نقل الجثة خارج التراب الوطني (من المغرب إلى بلد آخر)"
                  },
                  {
                    "line": 8,
                    "text": "25 | قرار استخراج الجثة / الرفات من القبر"
                  },
                  {
                    "line": 9,
                    "text": "26 | شهادة إتلاف المواد غير الصالحة للاستهلاك"
                  },
                  {
                    "line": 10,
                    "text": "27 | شهادة المطابقة للمعايير الصحية للمؤسسات السياحية قصد استكمال ملف طلب رخصة بيع الكحول"
                  },
                  {
                    "line": 11,
                    "text": "28 | شهادة المطابقة للمعايير الصحية"
                  },
                  {
                    "line": 12,
                    "text": "29 | البطاقة الصحية لمستخدمي المؤسسات والمقاولات في القطاع الغذائي"
                  },
                  {
                    "line": 13,
                    "text": "30 | شهادة معاينة الضرر الصحي"
                  },
                  {
                    "line": 14,
                    "text": "31 | شهادة صحية لوسائل النقل (باستثناء وسائل نقل المواد السريعة التلف ونقل الحيوانات الحية)"
                  },
                  {
                    "line": 15,
                    "text": "32 | شهادة التعقيم أو محاربة الحشرات أو القوارض"
                  },
                  {
                    "line": 16,
                    "text": "الحالة المدنية"
                  },
                  {
                    "line": 17,
                    "text": "33 | الحصول على الدفتر العائلي"
                  },
                  {
                    "line": 18,
                    "text": "34 | استبدال كناش التعريف والحالة المدنية بالدفتر العائلي في حالة ضياعه أو تلاشيه"
                  },
                  {
                    "line": 19,
                    "text": "35 | التصريح بولادة الطفل المتخلى عنه بعد الوضع"
                  },
                  {
                    "line": 20,
                    "text": "36 | تحيين الوضعية المدنية أو العائلية بالدفتر العائلي وفق ما هو مضمن بالسجلات"
                  },
                  {
                    "line": 21,
                    "text": "37 | طلب الحصول على نسخة من الدفتر العائلي في حالة ضياعه أو تلاشيه"
                  },
                  {
                    "line": 22,
                    "text": "38 | التصريح بالولادة في الحالات العادية"
                  },
                  {
                    "line": 23,
                    "text": "39 | التصريح بولادة الطفل مجهول الأب"
                  },
                  {
                    "line": 24,
                    "text": "40 | إدخال أو إصلاح الأسماء الشخصية والعائلية بالأحرف اللاتينية والبيانات الأخرى"
                  },
                  {
                    "line": 25,
                    "text": "41 | طلب تغيير الإسم الشخصي ذي الطابع الأجنبي الذي يحمله مغربي"
                  },
                  {
                    "line": 26,
                    "text": "42 | طلب تغيير الإسم العائلي"
                  },
                  {
                    "line": 27,
                    "text": "43 | الحصول على نسخة من رسم الولادة (إما كاملة أو موجزة)"
                  },
                  {
                    "line": 28,
                    "text": "44 | الحصول على البطاقة الشخصية للحالة المدنية"
                  },
                  {
                    "line": 29,
                    "text": "45 | نقل ولادة المغاربة المولودين بالخارج والمسجلين بسجلات الحالة المدنية الأجنبي"
                  },
                  {
                    "line": 30,
                    "text": "46 | نقل ولادة الأشخاص المسندة لهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم والمسجلين بسجلات الحالة المدنية الأجنبية"
                  },
                  {
                    "line": 31,
                    "text": "47 | نقل تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (الأشخاص المسجلون بسجلات الحالة المدنية المغربية للأجانب بمقتضى ظهير 4 شتنبر 1915)"
                  },
                  {
                    "line": 32,
                    "text": "48 | نقل تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (الأشخاص المسجلون بسجلات الحالة المدنية المغربية المحدثة بمقتضى القانون رقم 37.99 المتعلق"
                  },
                  {
                    "line": 33,
                    "text": "بالحالة المدنية)"
                  },
                  {
                    "line": 34,
                    "text": "2"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "استمرار جدول الملحق 1 بلا تكرار ترويسة الأعمدة. قيم المجال خلايا مدمجة تشمل الصفوف 19–32 والصفوف 33–48؛ مُثلت كترويسة قبل صفوفها.",
                  "الصف 45 ينتهي في الأصل بلفظة «الأجنبي» كما نُسخت، دون تصحيح تحريري."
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
    "input_tokens": 25682,
    "output_tokens": 101,
    "total_tokens": 25783,
    "provider_total_tokens": 25783,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23406,
    "cache_write_input_tokens": 2275
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.379732495999633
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_b0xdqFtVsqWTBjkqCzJJQC",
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
        "inputTokens": 2275,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23406,
    "cacheReadInputTokens": 23406,
    "cacheWriteInputTokenCount": 2275,
    "cacheWriteInputTokens": 2275,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 25783
  },
  "metrics": {
    "latencyMs": 1811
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_b0xdqFtVsqWTBjkqCzJJQC",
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
          "toolUseId": "tooluse_b0xdqFtVsqWTBjkqCzJJQC",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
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
                    "text": "الحالة المدنية"
                  },
                  {
                    "line": 2,
                    "text": "49 | تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (جميع الولادات الحديثة الواقعة بالمغرب وخارجه)"
                  },
                  {
                    "line": 3,
                    "text": "50 | شهادة الخطوبة"
                  },
                  {
                    "line": 4,
                    "text": "51 | طلب الحصول على شهادة المطابقة (Attestation de concordance) من طرف المغاربة القاطنين بفرنسا في حالة عدم مطابقة البيانات التي تحملها الوثائق المدلى بها لدى السلطات الفرنسية قبل"
                  },
                  {
                    "line": 5,
                    "text": "التسجيل في الحالة المدنية"
                  },
                  {
                    "line": 6,
                    "text": "52 | التصريح بالوفاة"
                  },
                  {
                    "line": 7,
                    "text": "53 | التصريح بالوفاة غير العادية (كالجريمة أو الحادثة...)"
                  },
                  {
                    "line": 8,
                    "text": "54 | التصريح بالوفاة في حالة العثور على جثمان"
                  },
                  {
                    "line": 9,
                    "text": "55 | التصريح بالوفاة الواقعة بالمستشفيات أو المؤسسات الصحية المدنية أو العسكرية أو المؤسسات السجنية أو الإصلاحيات أو غيرها من المؤسسات"
                  },
                  {
                    "line": 10,
                    "text": "56 | التصريح بوفاة الجنود المستشهدين في عمليات الدفاع عن المملكة"
                  },
                  {
                    "line": 11,
                    "text": "57 | التصريح بوفاة المفقود"
                  },
                  {
                    "line": 12,
                    "text": "58 | الحصول على نسخة من رسم الوفاة (إما كاملة أو موجزة)"
                  },
                  {
                    "line": 13,
                    "text": "59 | الحصول على شهادة إدارية للوفاة"
                  },
                  {
                    "line": 14,
                    "text": "60 | تنقيح بيانات الرسوم باللغة العربية: الأخطاء المادية (إذن وكيل الملك أو حكم في حالة الرفض)"
                  },
                  {
                    "line": 15,
                    "text": "61 | تنقيح بيانات الرسوم باللغة العربية: الأخطاء الجوهرية حكم صادر عن المحكمة المختصة"
                  },
                  {
                    "line": 16,
                    "text": "62 | تنقيح بيانات رسوم وفاة الجنود الهالكين أثناء الدفاع عن المملكة (إدارة الدفاع الوطني)"
                  },
                  {
                    "line": 17,
                    "text": "63 | إلغاء رسوم وفيات الجنود إن تبين أنهم لازالوا اعلى قيد الحياة (إدارة الدفاع الوطني)"
                  },
                  {
                    "line": 18,
                    "text": "الجبايات المحلية"
                  },
                  {
                    "line": 19,
                    "text": "64 | تسلم الإقرار بالأراضي المتعلق بالرسم على الأراضي الحضرية غير المبنية"
                  },
                  {
                    "line": 20,
                    "text": "65 | تسلم الإقرار بتغيير المالك أو بتخصيص الأراضي المتعلق بالرسم على الأراضي الحضرية غير المبنية"
                  },
                  {
                    "line": 21,
                    "text": "66 | تسلم الإقرار بالتكلفة التقديرية لإنجاز الأشغال المتعلق بالرسم على عمليات تجزئة الأراضي"
                  },
                  {
                    "line": 22,
                    "text": "67 | تسلم الإقرار بالتكلفة الحقيقية لإنجاز الأشغال المتعلق بالرسم على عمليات تجزئة الأراضي"
                  },
                  {
                    "line": 23,
                    "text": "68 | تسلم التصريح بتأسيس المؤسسة المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 24,
                    "text": "69 | تسلم الإقرار بمداخيل السنة المنصرمة المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 25,
                    "text": "70 | تسلم الإقرار بتفويت النشاط أو توقيفه أو نقله أو تغيير الشكل القانوني للمؤسسة المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 26,
                    "text": "71 | تسلم الإقرار بالعطالة الكلية أو الجزئية المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 27,
                    "text": "3"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 8 bears printed annex page number 3. Merged category cells are transcribed once before their associated rows; the table continues from the preceding page. Row 63 retains the printed typo «اعلى» without correction."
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
    "input_tokens": 27725,
    "output_tokens": 101,
    "total_tokens": 27826,
    "provider_total_tokens": 27826,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25681,
    "cache_write_input_tokens": 2043
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5899808390004182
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_pZLDE5OyfkUukWXdMyicNh",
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
    "cacheReadInputTokenCount": 25681,
    "cacheReadInputTokens": 25681,
    "cacheWriteInputTokenCount": 2043,
    "cacheWriteInputTokens": 2043,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 27826
  },
  "metrics": {
    "latencyMs": 1144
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_pZLDE5OyfkUukWXdMyicNh",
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
          "toolUseId": "tooluse_pZLDE5OyfkUukWXdMyicNh",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 9,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "72 | تسلم الإقرار بعدد الزبناء وعدد الليالي المتعلق بالرسم على الإقامة بالمؤسسات السياحية وأشكال الإيواء السياحي الأخرى"
                  },
                  {
                    "line": 2,
                    "text": "73 | تسلم الإقرار بتفويت النشاط أو توقيفه أو نقله أو تغيير الشكل القانوني للمؤسسة المتعلق بالرسم على الإقامة بالمؤسسات السياحية وأشكال الإيواء السياحي الأخرى"
                  },
                  {
                    "line": 3,
                    "text": "74 | تسلم الإقرار المتعلق بالرسم على المياه المعدنية ومياه المائدة"
                  },
                  {
                    "line": 4,
                    "text": "75 | تسلم التصريح بالتأسيس المتعلق بالرسم على النقل العمومي للمسافرين"
                  },
                  {
                    "line": 5,
                    "text": "76 | تسلم الإقرار بتوقف النشاط أو تغيير طبيعة النشاط أو تغيير الشكل القانوني للمؤسسة المتعلق بالرسم على النقل العمومي للمسافرين"
                  },
                  {
                    "line": 6,
                    "text": "77 | تسلم الإقرار المتعلق بالرسم على استخراج مواد المقالع"
                  },
                  {
                    "line": 7,
                    "text": "78 | تسلم الإقرار المتعلق بالرسم على المركبات الخاضعة للمراقبة التقنية"
                  },
                  {
                    "line": 8,
                    "text": "79 | تسلم الإقرار المتعلق بالرسم على استغلال المناجم"
                  },
                  {
                    "line": 9,
                    "text": "80 | تسلم الإقرار المتعلق بالرسم على الخدمات المقدمة بالموانئ"
                  },
                  {
                    "line": 10,
                    "text": "81 | تسلم الأداء التلقائي المتعلق بالرسم على الأراضي الحضرية غير المبنية"
                  },
                  {
                    "line": 11,
                    "text": "82 | تسلم الأداء التلقائي المتعلق بالرسم على عمليات البناء"
                  },
                  {
                    "line": 12,
                    "text": "83 | تسلم الأداء التلقائي المتعلق بالرسم على عمليات تجزئة الأراضي"
                  },
                  {
                    "line": 13,
                    "text": "84 | تسلم الأداء التلقائي المتعلق بالرسم على محال بيع المشروبات"
                  },
                  {
                    "line": 14,
                    "text": "85 | تسلم الأداء التلقائي المتعلق بالرسم على الإقامة بالمؤسسات السياحية وأشكال الإيواء السياحي الأخرى"
                  },
                  {
                    "line": 15,
                    "text": "86 | تسلم الأداء التلقائي المتعلق بالرسم على المياه المعدنية ومياه المائدة"
                  },
                  {
                    "line": 16,
                    "text": "87 | تسلم الأداء التلقائي المتعلق بالرسم على النقل العمومي للمسافرين"
                  },
                  {
                    "line": 17,
                    "text": "88 | تسلم الأداء التلقائي المتعلق بالرسم على استخراج مواد المقالع"
                  },
                  {
                    "line": 18,
                    "text": "89 | تسلم الأداء التلقائي المتعلق بالرسم على رخصة السياقة"
                  },
                  {
                    "line": 19,
                    "text": "90 | تسلم الأداء التلقائي المتعلق بالرسم على المركبات الخاضعة للمراقبة التقنية"
                  },
                  {
                    "line": 20,
                    "text": "91 | تسلم الأداء التلقائي المتعلق بالرسم على الحاصلات الغابوية"
                  },
                  {
                    "line": 21,
                    "text": "92 | تسلم الأداء التلقائي المتعلق بالرسم على رخصة الصيد البري"
                  },
                  {
                    "line": 22,
                    "text": "93 | تسلم الأداء التلقائي المتعلق بالرسم على استغلال المناجم"
                  },
                  {
                    "line": 23,
                    "text": "94 | تسلم الأداء التلقائي المتعلق بالرسم على الخدمات المقدمة بالموانئ"
                  },
                  {
                    "line": 24,
                    "text": "95 | تسلم الأداء المتعلق بالرسم المترتب على إتلاف الطرق"
                  },
                  {
                    "line": 25,
                    "text": "96 | وضع الطابع الخاص لإثبات أداء رسم تصديق الإمضاء أو الإشهاد بالتطابق"
                  },
                  {
                    "line": 26,
                    "text": "97 | تسلم الأداء المتعلق بالرسوم المفروضة على الذبح في المجازر"
                  },
                  {
                    "line": 27,
                    "text": "98 | تسلم الأداء المتعلق بالرسم الإضافي المفروض على الذبح في المجازر"
                  },
                  {
                    "line": 28,
                    "text": "99 | تسلم الأداء المتعلق بالرسوم المقبوضة في الأسواق وأماكن البيع العامة"
                  },
                  {
                    "line": 29,
                    "text": "100 | تسلم الأداء المتعلق برسم المحجز"
                  },
                  {
                    "line": 30,
                    "text": "101 | تسلم الأداء المتعلق بالرسم المفروض على وقوف العربات المعدة للنقل العام للمسافرين"
                  },
                  {
                    "line": 31,
                    "text": "4"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 9 bears printed annex page number 4. The blue category cell continues from the preceding page and contains no repeated category text."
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
    "input_tokens": 29952,
    "output_tokens": 101,
    "total_tokens": 30053,
    "provider_total_tokens": 30053,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27724,
    "cache_write_input_tokens": 2227
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9110304919995542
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_o82NNUEcxcveNXlUBTwFS5",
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
        "inputTokens": 2227,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27724,
    "cacheReadInputTokens": 27724,
    "cacheWriteInputTokenCount": 2227,
    "cacheWriteInputTokens": 2227,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 30053
  },
  "metrics": {
    "latencyMs": 1252
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_o82NNUEcxcveNXlUBTwFS5",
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
          "toolUseId": "tooluse_o82NNUEcxcveNXlUBTwFS5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 10,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "102 | وضع الطابع الخاص لإثبات أداء رسوم الحالة المدنية"
                  },
                  {
                    "line": 2,
                    "text": "103 | تسلم الأداء المتعلق بمساهمة أرباب العقارات المجاورة للطرق العامة في نفقات تجهيزها وتهيئتها"
                  },
                  {
                    "line": 3,
                    "text": "104 | تسلم الأداء المتعلق بالرسم المفروض على البيع في أسواق البيع بالجملة (الفواكه والخضروات) وأسواق السمك"
                  },
                  {
                    "line": 4,
                    "text": "105 | تسلم الأداء المتعلق بالرسم المفروض على شغل الأملاك الجماعية مؤقتا لأغراض البناء"
                  },
                  {
                    "line": 5,
                    "text": "106 | تسلم الأداء المتعلق بالرسم المفروض على شغل الأملاك الجماعية العامة مؤقتا لأغراض تتعلق بمزاولة نشاط تجاري أو صناعي أو مهني"
                  },
                  {
                    "line": 6,
                    "text": "107 | تسلم الأداء المتعلق بالرسم المفروض على شغل الأملاك الجماعية العامة مؤقتا بمنقولات وعقارات ترتبط بممارسة أعمال تجارية أو صناعية أو مهنية"
                  },
                  {
                    "line": 7,
                    "text": "108 | الإسقاط الكلي أو الجزئي للرسوم المحلية التي تقوم بتدبيرها الجماعات الترابية"
                  },
                  {
                    "line": 8,
                    "text": "109 | شهادة الوضعية الجبائية بالنسبة للرسوم المحلية التي تقوم بتدبيرها الجماعات الترابية"
                  },
                  {
                    "line": 9,
                    "text": "الممتلكات العمومية الجماعية"
                  },
                  {
                    "line": 10,
                    "text": "110 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: الإشهار المتنقل (الإشهار التجاري أو الإشهار المرتبط بالنشاط)"
                  },
                  {
                    "line": 11,
                    "text": "111 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: العلامة الإشهارية الملصقة بواجهة المحل"
                  },
                  {
                    "line": 12,
                    "text": "112 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: اللوحة الإشهارية التوجيهية"
                  },
                  {
                    "line": 13,
                    "text": "113 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: لوحة إشهارية \"طوطيم\""
                  },
                  {
                    "line": 14,
                    "text": "114 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: استغلال لوحة إشهارية بالواجهة الحائطية"
                  },
                  {
                    "line": 15,
                    "text": "115 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: لوحة إشهارية جدارية متحركة"
                  },
                  {
                    "line": 16,
                    "text": "116 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: استغلال اللافتات"
                  },
                  {
                    "line": 17,
                    "text": "117 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: استغلال شاشات إشهارية مرتبطة بالنشاط التجاري"
                  },
                  {
                    "line": 18,
                    "text": "118 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: استغلال شاشات إشهارية ذات طابع تجاري ترويجي"
                  },
                  {
                    "line": 19,
                    "text": "119 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: لوحة إشهارية خاصة بالتجزئات العقارية"
                  },
                  {
                    "line": 20,
                    "text": "120 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: لوحة إشهارية بحواجز الأوراش"
                  },
                  {
                    "line": 21,
                    "text": "121 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة واقيات شمسية"
                  },
                  {
                    "line": 22,
                    "text": "122 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: السطحية"
                  },
                  {
                    "line": 23,
                    "text": "5"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 10 bears printed annex page number 5. The category cell for rows102–109 continues from the preceding page without repeated text. The newly printed merged category for rows110 onward is retained once before those rows."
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
    "input_tokens": 32300,
    "output_tokens": 101,
    "total_tokens": 32401,
    "provider_total_tokens": 32401,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29951,
    "cache_write_input_tokens": 2348
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.984641166000074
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_t3p3dwzFobqLTwJCybUUWt",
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
        "inputTokens": 2348,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29951,
    "cacheReadInputTokens": 29951,
    "cacheWriteInputTokenCount": 2348,
    "cacheWriteInputTokens": 2348,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 32401
  },
  "metrics": {
    "latencyMs": 1450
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_t3p3dwzFobqLTwJCybUUWt",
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
          "toolUseId": "tooluse_t3p3dwzFobqLTwJCybUUWt",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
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
                    "text": "الممتلكات العمومية الجماعية"
                  },
                  {
                    "line": 2,
                    "text": "123 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة تظاهرات (فنية، ثقافية، رياضية، تجارية ترويجية)"
                  },
                  {
                    "line": 3,
                    "text": "124 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: السيرك"
                  },
                  {
                    "line": 4,
                    "text": "125 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة فضاء للألعاب"
                  },
                  {
                    "line": 5,
                    "text": "126 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: التصوير"
                  },
                  {
                    "line": 6,
                    "text": "127 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة كشك"
                  },
                  {
                    "line": 7,
                    "text": "128 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية - تغيير مكان إقامة كشك"
                  },
                  {
                    "line": 8,
                    "text": "129 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي مؤقتا لإقامة أجهزة المراقبة والمعاينة الآلية لمخالفات قانون السير (RADARS)"
                  },
                  {
                    "line": 9,
                    "text": "130 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لفائدة متعهدي الشبكة العامة للمواصلات لتمرير خطوط الاتصالات والمنشآت المرتبطة بها"
                  },
                  {
                    "line": 10,
                    "text": "131 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لفائدة متعهدي الشبكة العامة للمواصلات لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 11,
                    "text": "132 | قرار تغيير مكان الاحتلال المؤقت للملك العام الجماعي لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 12,
                    "text": "133 | قرار إلغاء جزئي أو كلي للاحتلال المؤقت للملك العام الجماعي لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 13,
                    "text": "134 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لأغراض البناء"
                  },
                  {
                    "line": 14,
                    "text": "135 | قرار تمديد الترخيص (بالنسبة لجميع أنواع الرخص)"
                  },
                  {
                    "line": 15,
                    "text": "136 | قرار إلغاء الترخيص بالاحتلال المؤقت للملك العام الجماعي بناء على طلب المستفيد (بالنسبة لجميع أنواع الرخص)."
                  },
                  {
                    "line": 16,
                    "text": "التعمير"
                  },
                  {
                    "line": 17,
                    "text": "137 | رخصة البناء"
                  },
                  {
                    "line": 18,
                    "text": "138 | الإذن بإحداث تجزئة عقارية"
                  },
                  {
                    "line": 19,
                    "text": "139 | الإذن بإحداث مجموعة سكنية"
                  },
                  {
                    "line": 20,
                    "text": "140 | الإذن بالتقسيم"
                  },
                  {
                    "line": 21,
                    "text": "141 | رخصة تسوية البنايات غير القانونية"
                  },
                  {
                    "line": 22,
                    "text": "142 | رخصة الهدم"
                  },
                  {
                    "line": 23,
                    "text": "143 | رخصة الإصلاح"
                  },
                  {
                    "line": 24,
                    "text": "144 | رخصة السكن وشهادة المطابقة"
                  },
                  {
                    "line": 25,
                    "text": "145 | محضر التسلم المؤقت لأشغال التجزئة - شهادة التسلم النهائي"
                  },
                  {
                    "line": 26,
                    "text": "النقل"
                  },
                  {
                    "line": 27,
                    "text": "146 | سحب مركبة من المحجز"
                  },
                  {
                    "line": 28,
                    "text": "6"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 11 bears printed annex page number 6. Merged category cells are transcribed once before their associated rows. Source repetition «بالاحتلال المؤقت ... مؤقتا» in row129 is retained."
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
    "input_tokens": 34418,
    "output_tokens": 101,
    "total_tokens": 34519,
    "provider_total_tokens": 34519,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32299,
    "cache_write_input_tokens": 2118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0752690029994483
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_Zmpwe9NOTrHMLT7aeiUDF6",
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
        "inputTokens": 2118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32299,
    "cacheReadInputTokens": 32299,
    "cacheWriteInputTokenCount": 2118,
    "cacheWriteInputTokens": 2118,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 34519
  },
  "metrics": {
    "latencyMs": 1449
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_Zmpwe9NOTrHMLT7aeiUDF6",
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
          "toolUseId": "tooluse_Zmpwe9NOTrHMLT7aeiUDF6",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 12,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 2 : لائحة الشواهد الإدارية التي تم حذفها"
                  },
                  {
                    "line": 2,
                    "text": "شواهد إدارية | Attestations Administratives"
                  },
                  {
                    "line": 3,
                    "text": "شهادة العزوبة | Attestation de célibat;"
                  },
                  {
                    "line": 4,
                    "text": "شهادة الزواج | Attestation de mariage;"
                  },
                  {
                    "line": 5,
                    "text": "شهادة الحياة الفردية | Certificat d’individualité de vie"
                  },
                  {
                    "line": 6,
                    "text": "شهادة الحياة الجماعية | Certificat de vie collective;"
                  },
                  {
                    "line": 7,
                    "text": "شهادة التحمل العائلي | Certificat de prise en charge familiale"
                  },
                  {
                    "line": 8,
                    "text": "شهادة تأكيد الزواج | Attestation de confirmation de mariage"
                  },
                  {
                    "line": 9,
                    "text": "شهادة القرابة العائلية | Attestation de parenté familiale"
                  },
                  {
                    "line": 10,
                    "text": "شهادة الزواج الوحيد | Attestation de monogamie"
                  },
                  {
                    "line": 11,
                    "text": "شهادة تعدد الزوجات | Attestation de bigamie"
                  },
                  {
                    "line": 12,
                    "text": "شهادة المطابقة لإثبات الهوية الموحدة | Attestation de concordance délivrée pour les non MRE."
                  },
                  {
                    "line": 13,
                    "text": "شهادة تعدد الزوجات | Attestation de polygamie;"
                  },
                  {
                    "line": 14,
                    "text": "شهادة عدم الطلاق | Attestation de non divorce;"
                  },
                  {
                    "line": 15,
                    "text": "شهادة استمرارية الحياة الزوجية | Attestation de continuité de vie conjugale;"
                  },
                  {
                    "line": 16,
                    "text": "شهادة الترمل | Attestation de veuvage;"
                  },
                  {
                    "line": 17,
                    "text": "شهادة العرف | Certificat de coutume;"
                  },
                  {
                    "line": 18,
                    "text": "شهادة اختيار الاسم العائلي | Attestation du choix du nom de famille;"
                  },
                  {
                    "line": 19,
                    "text": "شهادة اختيار الأسماء الشخصية لأبوي الأطفال المتخلى عنهم أو الأطفال مجهولي الأب | Attestation du choix des prénoms des parents pour les enfants abandonnés ou de parents inconnus;"
                  },
                  {
                    "line": 20,
                    "text": "شهادة اختيار الاسم الشخصي لأب الطفل مجهول الأب | Attestation du choix du prénom du père pour les enfants de père inconnu;"
                  },
                  {
                    "line": 21,
                    "text": "شهادة إثبات الخطأ المادي أو الجوهري | Attestation d’erreur matérielle ou substantielle;"
                  },
                  {
                    "line": 22,
                    "text": "شهادة الإراثة | Attestation d’hérédité;"
                  },
                  {
                    "line": 23,
                    "text": "شهادة الزوجة الوحيدة | Attestation de l’épouse unique;"
                  },
                  {
                    "line": 24,
                    "text": "شهادة مطابقة الهوية للمتوفى | Attestation de concordance de nom pour le défunt;"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "The table's Arabic and French columns are retained row by row without translating or reconciling their wording. A blue handwritten initial/flourish beside the heading has no reliably readable lexical text; it is not guessed. No printed page numeral is visible."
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
    "input_tokens": 35931,
    "output_tokens": 101,
    "total_tokens": 36032,
    "provider_total_tokens": 36032,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34417,
    "cache_write_input_tokens": 1513
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.947496970999964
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_08aCp0UVLyziJTmtHqPqFq",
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
        "inputTokens": 1513,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34417,
    "cacheReadInputTokens": 34417,
    "cacheWriteInputTokenCount": 1513,
    "cacheWriteInputTokens": 1513,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 36032
  },
  "metrics": {
    "latencyMs": 1301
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_08aCp0UVLyziJTmtHqPqFq",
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
          "toolUseId": "tooluse_08aCp0UVLyziJTmtHqPqFq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 13,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 3 : لائحة المنصات والخدمات الرقمية المتاحة"
                  },
                  {
                    "line": 2,
                    "text": "المنصة | الخدمات المتاحة | مستوى التعميم | مؤشرات التتبع و القيادة"
                  },
                  {
                    "line": 3,
                    "text": "العلاقة مع المواطن و المقاولة"
                  },
                  {
                    "line": 4,
                    "text": "مكتب الضبط الرقمي BOD | وضع الطلبات والوثائق رقميا وتتبعها | • أكثر من 300 جماعة ترابية؛ • التعميم على جميع الجماعات قبل نهاية سنة 2021 |"
                  },
                  {
                    "line": 5,
                    "text": "شكاية Chikaya.ma | وضع الشكايات والملاحظات و المقترحات و تتبعها | جميع الجماعات الترابية | متوفرة بـ Chikaya TDB"
                  },
                  {
                    "line": 6,
                    "text": "شفافية Chafafiya.ma | تقديم وتتبع طلبات الحصول على المعلومات | في طور التعميم (قبل نهاية سنة 2021) | متوفرة بـ Chafafya TDB"
                  },
                  {
                    "line": 7,
                    "text": "الحالة المدنية"
                  },
                  {
                    "line": 8,
                    "text": "نظام تدبير الحالة المدنية Alhalaalmadania.ma | نظام معلوماتي لتدبير الحالة المدنية. | • أكثر من 200 جماعة في جهتين؛ • التعميم على جميع الجماعات قبل نهاية سنة 2022 | متوفرة بـ SGEC"
                  },
                  {
                    "line": 9,
                    "text": "TDB"
                  },
                  {
                    "line": 10,
                    "text": "وثيقة Watiqa.ma | تقديم طلبات وثائق الأحوال المدنية (التسليم بالبريد). | التعميم على جميع الجماعات قبل نهاية يونيو 2021 | متوفرة بـ Watiqa TDB"
                  },
                  {
                    "line": 11,
                    "text": "الرخص"
                  },
                  {
                    "line": 12,
                    "text": "رخص التعمير Rokhas.ma | الشباك الرقمي لرخص التعمير | أكثر من 1100 جماعة | متوفرة بـ Rokhas Index"
                  },
                  {
                    "line": 13,
                    "text": "الرخص الاقتصادية Rokhas.ma | الشباك الرقمي للرخص الاقتصادية | أكثر من 300 جماعة | متوفرة بـ Rokhas Index"
                  },
                  {
                    "line": 14,
                    "text": "تدبير أعمال المجالس"
                  },
                  {
                    "line": 15,
                    "text": "مجالس Majaliss.ma | رقمنة أعمال مجالس الجماعات الترابية (جدول الأعمال، الدعوات، المقررات، تدبير العرائض) | • أربع جماعات ترابية في طور التجريب؛ • التعميم: ✓ قبل نهاية سنة 2021:"
                  },
                  {
                    "line": 16,
                    "text": "مجالس الجهات و العمالات و الأقاليم؛ ✓ قبل نهاية يونيو 2022: مجالس الجماعات | متوفرة بـ Majaliss TDB"
                  },
                  {
                    "line": 17,
                    "text": "التدبير المالي (منصات الخزينة العامة للمملكة)"
                  },
                  {
                    "line": 18,
                    "text": "التدبير المندمج للنفقات GID (التدبير الخاص بالآمر بالصرف) | • تحضير وبرمجة الميزانية؛ • تدبير الترخيصات في البرامج؛ • تتبع المشاريع و البرامج: Connecteur GID | جميع الجماعات"
                  },
                  {
                    "line": 19,
                    "text": "الترابية | متوفرة بـ GID reporting"
                  },
                  {
                    "line": 20,
                    "text": "التدبير المندمج للموارد GIR | • شساعة المداخيل؛ • إيصالات الأداء؛ • الأوامر بالتحصيل؛ أسواق الجملة و المجازر | • جميع الجماعات الترابية؛ • أسواق الجملة: 45 سوق من أصل 174؛ •"
                  },
                  {
                    "line": 21,
                    "text": "المجازر: 20 مجزرة من أصل 28 | متوفرة بـ GIR reporting"
                  },
                  {
                    "line": 22,
                    "text": "أجور / إندماج @ujour /Indim@j | تدبير الموارد البشرية: الأجور، المسار المهني للموظفين | • أكثر من 800 جماعة ترابية؛ • التعميم على جميع الجماعات قبل نهاية سنة 2021 |"
                  },
                  {
                    "line": 23,
                    "text": "نظم المعلومات الجغرافية"
                  },
                  {
                    "line": 24,
                    "text": "نظام المعلومات الجغرافية SIG - PRDTS | برمجة و تحديد الأولويات لمشاريع برنامج تقليص الفوارق المجالية والاجتماعية بالوسط القروي | جميع الجماعات الترابية |"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "Merged category cells are transcribed as separate headings; each following line preserves the four printed column associations. Empty final cells remain empty after the last separator rather than being inferred. Source spellings Chafafiya.ma and Chafafya TDB differ and are retained. A blue handwritten flourish by the title has no reliably readable lexical text. No printed page numeral is visible."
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
    "input_tokens": 38146,
    "output_tokens": 101,
    "total_tokens": 38247,
    "provider_total_tokens": 38247,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35930,
    "cache_write_input_tokens": 2215
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.208091682000486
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_xBzzOrT8QmGwl9he6gpnoT",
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
        "inputTokens": 2215,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35930,
    "cacheReadInputTokens": 35930,
    "cacheWriteInputTokenCount": 2215,
    "cacheWriteInputTokens": 2215,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 38247
  },
  "metrics": {
    "latencyMs": 1604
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_xBzzOrT8QmGwl9he6gpnoT",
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
          "toolUseId": "tooluse_xBzzOrT8QmGwl9he6gpnoT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 14,
                "total_lines": 33,
                "start_line": 1,
                "end_line": 33,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 4 : نموذج وصل إيداع طلبات الحصول على القرارات الإدارية"
                  },
                  {
                    "line": 2,
                    "text": "المملكة المغربية"
                  },
                  {
                    "line": 3,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 4,
                    "text": "ولاية جهة"
                  },
                  {
                    "line": 5,
                    "text": "عمالة أو إقليم.........."
                  },
                  {
                    "line": 6,
                    "text": "الجماعة الترابية.........."
                  },
                  {
                    "line": 7,
                    "text": "وصل إيداع**"
                  },
                  {
                    "line": 8,
                    "text": "رمز تعريف وتوثيق وصل الإيداع :"
                  },
                  {
                    "line": 9,
                    "text": "إن (اسم الجماعة الترابية المعنية) ........................................................، قد توصلت بملف طلب الحصول على (**اسم القرار الإداري)"
                  },
                  {
                    "line": 10,
                    "text": "............................................، رمز القرار الإداري ............................ المودع من طرف (الاسم الشخصي والعائلي للمرتفق/ اسم المقاولة أو المؤسسة)"
                  },
                  {
                    "line": 11,
                    "text": "..................................، رقم التعريف¹ ............................ بتاريخ ........................................................................،"
                  },
                  {
                    "line": 12,
                    "text": "وقد تم تسجيل الملف تحت رقم ........................................"
                  },
                  {
                    "line": 13,
                    "text": "**لائحة الوثائق والمستندات | وثيقة أو مستند مودع | ***وثيقة أو مستند غير مودع، يمكن الحصول عليه لدى الإدارات الأخرى بترخيص من المرتفق | وثيقة أو مستند غير مودع يتعين على المرتفق"
                  },
                  {
                    "line": 14,
                    "text": "الإدلاء به لاستكمال ملفه داخل أجل لا يتعدى 30 يوم"
                  },
                  {
                    "line": 15,
                    "text": "الوثيقة أو المستند 1 | X | |"
                  },
                  {
                    "line": 16,
                    "text": "الوثيقة أو المستند 2 | | X |"
                  },
                  {
                    "line": 17,
                    "text": "............................ | | | X"
                  },
                  {
                    "line": 18,
                    "text": "□ ملف مودع | □ ملف في طور الإيداع"
                  },
                  {
                    "line": 19,
                    "text": "أجل رد الإدارة² ..........................................، تاريخ تسليم القرار الإداري² ................................................................................"
                  },
                  {
                    "line": 20,
                    "text": "الإدارة المكلفة بتسليم القرار الإداري . جماعة أو مجلس مقاطعة....العنوان ................................................................................"
                  },
                  {
                    "line": 21,
                    "text": "- القرار الإداري مشمول بمبدأ سكوت الإدارة بمثابة موافقة:"
                  },
                  {
                    "line": 22,
                    "text": "□ نعم | □ لا"
                  },
                  {
                    "line": 23,
                    "text": "- الإدارة المكلفة بتسليم القرار الإداري أو إشهاد بالسكوت في حالة اعتبار سكوت الإدارة بمثابة موافقة³ : رئيس مجلس الجماعة الترابية أو المجموعة أو هيأة الجماعة الترابية"
                  },
                  {
                    "line": 24,
                    "text": "- تحديد السلطة الحكومية أو المسؤول الإداري التي أو الذي يمكن اللجوء إليها أو إليه في حالة الامتناع عن تسليم القرار الإداري أو الإشهاد بالسكوت³ :....................والي الجهة أو"
                  },
                  {
                    "line": 25,
                    "text": "عامل العمالة أو الإقليم........................................................................"
                  },
                  {
                    "line": 26,
                    "text": "- تحديد السلطة الحكومية أو المسؤول الإداري التي أو الذي يمكن اللجوء إليها أو إليه في حالة سكوت الإدارة بعد انقضاء الآجال المحددة⁴ أو في حالة ردها السلبي:....................رئيس"
                  },
                  {
                    "line": 27,
                    "text": "مجلس الجماعة الترابية أو المجموعة أو هيأة الجماعة الترابية"
                  },
                  {
                    "line": 28,
                    "text": "** يجب التقيد بالمعلومات الخاصة بالقرار كما تم نشرها ببوابة \"إدارتي\"، من حيث الرمز والآجال والوثائق المطلوبة..."
                  },
                  {
                    "line": 29,
                    "text": "*** يشرع في ملء هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19"
                  },
                  {
                    "line": 30,
                    "text": "1 حسب الحالات: رقم بطاقة التعريف الوطني، جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة، ........"
                  },
                  {
                    "line": 31,
                    "text": "2 بعد استكمال إيداع الملف"
                  },
                  {
                    "line": 32,
                    "text": "3 تعبأ الخانة بالنسبة للقرارات الإدارية التي يعتبر فيها سكوت الإدارة بمثابة موافقة"
                  },
                  {
                    "line": 33,
                    "text": "4 بالنسبة للقرارات الإدارية التي لا يعتبر فيها سكوت الإدارة بمثابة موافقة"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "The unfilled official template is transcribed as printed, including its illustrative X marks; these are template content, not an actual applicant or completed filing. Blank dotted fields are represented by dots without attempting to preserve the exact count. Empty table cells are retained between separators, unchecked boxes as □, and printed superscript references as ¹/²/³/⁴. Red/black/blue styling is not encoded. A blue handwritten initial/flourish beside the annex heading has no reliably readable lexical text. The national coat-of-arms graphic is retained in the original image; no confidently legible words within that tiny raster emblem are inferred. No printed page numeral is visible."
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
    "input_tokens": 40462,
    "output_tokens": 5976,
    "total_tokens": 46438,
    "provider_total_tokens": 46438,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38145,
    "cache_write_input_tokens": 2316
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 51.101984218000325
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لديّ الآن كامل محتوى الدورية. سأبني الآن ملفات المخطط الثلاثة المطلوبة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "d2794-digitisation-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "receipt_draft.json",
                  "content": "{\n  \"_meta\": {\n    \"source_document\": \"MA-SRC-CIRCULAR-D2794\",\n    \"circular_reference\": \"D-2794\",\n    \"circular_date\": \"2021-04-21\",\n    \"annex_reference\": \"الملحق رقم 4\",\n    \"note\": \"نموذج مفرغ لأغراض الأرشفة التاريخية. لا يوجد طلب أو مرتفق أو قرار إداري محدد. جميع حقول رأس الوصل والحقول الإدارية null وفق التعليمات.\",\n    \"human_review_pending\": true\n  },\n  \"header\": {\n    \"kingdom\": null,\n    \"ministry\": null,\n    \"regional_governorate\": null,\n    \"province_or_prefecture\": null,\n    \"territorial_community\": null,\n    \"receipt_title\": null,\n    \"receipt_id_code\": null\n  },\n  \"document_rows\": [],\n  \"administrative\": {\n    \"community_name\": null,\n    \"administrative_decision_name\": null,\n    \"administrative_decision_code\": null,\n    \"applicant_full_name_or_entity\": null,\n    \"identification_number\": null,\n    \"deposit_date\": null,\n    \"file_registration_number\": null,\n    \"file_status\": null,\n    \"administration_response_deadline\": null,\n    \"administrative_decision_delivery_date\": null,\n    \"delivering_administration\": null,\n    \"delivering_administration_address\": null,\n    \"silence_equals_approval\": null,\n    \"authority_for_silence_certificate\": null,\n    \"authority_for_refusal_or_silence_recourse\": null\n  },\n  \"issued\": false\n}\n"
                },
                {
                  "name": "printed_examples.csv",
                  "content": "row,document_label,deposited,external_with_permission,missing_from_applicant\n1,الوثيقة أو المستند 1,X,,\n2,الوثيقة أو المستند 2,,X,\n3,...........................,,,X\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة نموذج وصل الإيداع — الملحق رقم 4 من الدورية D-2794\n\n> **تحذير أرشيفي:** هذا المستند شرح تاريخي مستخلص من الدورية المؤرخة 21 أبريل 2021. لا يُؤكد أن جميع الأحكام لا تزال سارية المفعول، ولا يُمثّل ملف طلب حقيقياً أو قراراً إدارياً فعلياً.\n\n---\n\n## 1. السياق التشريعي\n\nأُصدر نموذج وصل الإيداع كـ**الملحق رقم 4** للدورية رقم D-2794 الصادرة بتاريخ 21 أبريل 2021 عن وزير الداخلية عبد الوافي لفتيت، في إطار تطبيق **القانون رقم 55.19** المتعلق بتبسيط المساطر والإجراءات الإدارية (الظهير الشريف رقم 1.20.06 بتاريخ 19 مارس 2020).\n\nالمرجع النصي للوصل في الدورية: يلزم القانون 55.19 الإدارة بـ«تسليم المرتفقين وصلاً عند إيداعهم لطلباتهم المتعلقة بالقرارات الإدارية التي لا يتم تسليمها على الفور» [MA-SRC-CIRCULAR-D2794#p2:1-2].\n\n---\n\n## 2. معنى حقول رأس الوصل (`header`)\n\n| الحقل | الوصف المستخلص من النموذج |\n|---|---|\n| `kingdom` | «المملكة المغربية» — مطبوع ثابت [MA-SRC-CIRCULAR-D2794#p14:2] |\n| `ministry` | «وزارة الداخلية» — مطبوع ثابت [MA-SRC-CIRCULAR-D2794#p14:3] |\n| `regional_governorate` | «ولاية جهة» — يُملأ باسم الجهة المعنية [MA-SRC-CIRCULAR-D2794#p14:4] |\n| `province_or_prefecture` | «عمالة أو إقليم» — يُملأ باسم العمالة أو الإقليم [MA-SRC-CIRCULAR-D2794#p14:5] |\n| `territorial_community` | «الجماعة الترابية» — يُملأ باسم الجماعة [MA-SRC-CIRCULAR-D2794#p14:6] |\n| `receipt_title` | «وصل إيداع»  — علامة (**) تشير إلى حاشية الاسم والرمز [MA-SRC-CIRCULAR-D2794#p14:7] |\n| `receipt_id_code` | «رمز تعريف وتوثيق وصل الإيداع» — رمز يُولَّد آلياً أو يدوياً [MA-SRC-CIRCULAR-D2794#p14:8] |\n\n---\n\n## 3. معنى الحقول الإدارية (`administrative`)\n\n| الحقل | الوصف |\n|---|---|\n| `community_name` | اسم الجماعة الترابية المعنية التي تستلم الملف [MA-SRC-CIRCULAR-D2794#p14:9] |\n| `administrative_decision_name` | اسم القرار الإداري المطلوب — يجب أن يطابق ما نُشر ببوابة «إدارتي» [MA-SRC-CIRCULAR-D2794#p14:9,28] |\n| `administrative_decision_code` | رمز القرار الإداري كما نُشر بالبوابة [MA-SRC-CIRCULAR-D2794#p14:10] |\n| `applicant_full_name_or_entity` | الاسم الشخصي والعائلي للمرتفق أو اسم المقاولة/المؤسسة [MA-SRC-CIRCULAR-D2794#p14:10] |\n| `identification_number` | رقم التعريف: بطاقة التعريف الوطني أو جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة [MA-SRC-CIRCULAR-D2794#p14:11,30] |\n| `deposit_date` | تاريخ إيداع الملف — يُعتَدّ به لاحتساب الآجال [MA-SRC-CIRCULAR-D2794#p14:11; p2:1-2] |\n| `file_registration_number` | رقم تسجيل الملف لدى الجماعة [MA-SRC-CIRCULAR-D2794#p14:12] |\n| `file_status` | إما «ملف مودع» أو «ملف في طور الإيداع» [MA-SRC-CIRCULAR-D2794#p14:18] |\n| `administration_response_deadline` | أجل رد الإدارة — يُحتسب بعد استكمال إيداع الملف [MA-SRC-CIRCULAR-D2794#p14:19,31] |\n| `administrative_decision_delivery_date` | التاريخ المتوقع لتسليم القرار الإداري — بعد استكمال الإيداع [MA-SRC-CIRCULAR-D2794#p14:19,31] |\n| `delivering_administration` | الجماعة أو مجلس المقاطعة المكلفة بتسليم القرار [MA-SRC-CIRCULAR-D2794#p14:20] |\n| `delivering_administration_address` | عنوان الإدارة المسلِّمة [MA-SRC-CIRCULAR-D2794#p14:20] |\n| `silence_equals_approval` | هل القرار مشمول بمبدأ سكوت الإدارة بمثابة موافقة؟ (نعم/لا) [MA-SRC-CIRCULAR-D2794#p14:21-22] |\n| `authority_for_silence_certificate` | السلطة المكلفة بتسليم القرار أو الإشهاد بالسكوت إن اعتُبر موافقة: رئيس مجلس الجماعة الترابية أو المجموعة أو هيأتها [MA-SRC-CIRCULAR-D2794#p14:23] |\n| `authority_for_refusal_or_silence_recourse` | السلطة التي يُلجأ إليها عند الامتناع أو السكوت أو الرد السلبي [MA-SRC-CIRCULAR-D2794#p14:24-27] |\n\n---\n\n## 4. معنى أعمدة جدول الوثائق المطلوبة\n\nيضم النموذج جدولاً بأعمدة أربعة [MA-SRC-CIRCULAR-D2794#p14:13-17]:\n\n| العمود | المفتاح في CSV | المعنى |\n|---|---|---|\n| لائحة الوثائق والمستندات | `document_label` | اسم كل وثيقة أو مستند كما نُشر ببوابة «إدارتي» |\n| وثيقة أو مستند مودع | `deposited` | X إذا قدّم المرتفق الوثيقة فعلاً |\n| وثيقة أو مستند غير مودع يمكن الحصول عليه لدى الإدارات الأخرى بترخيص من المرتفق (***) | `external_with_permission` | X إذا كانت الوثيقة تُستحصل من إدارة أخرى بتفويض المرتفق — **لا تُملأ إلا بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون 55.19** [MA-SRC-CIRCULAR-D2794#p14:29] |\n| وثيقة أو مستند غير مودع يتعين على المرتفق الإدلاء به لاستكمال ملفه داخل أجل لا يتعدى 30 يوم | `missing_from_applicant` | X إذا كانت الوثيقة لا تزال مطلوبة من المرتفق في أجل 30 يوماً |\n\n**ملاحظة الحاشيتين:**\n- علامة (**) على «وصل الإيداع» وعلى «اسم القرار الإداري»: «يجب التقيد بالمعلومات الخاصة بالقرار كما تم نشرها ببوابة إدارتي، من حيث الرمز والآجال والوثائق المطلوبة» [MA-SRC-CIRCULAR-D2794#p14:28].\n- علامة (***) على عمود الوثائق الخارجية: «يشرع في ملء هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19» [MA-SRC-CIRCULAR-D2794#p14:29].\n\n---\n\n## 5. الحواشي المرقّمة في النموذج\n\n| رقم الحاشية | نص الحاشية المطبوع |\n|---|---|\n| ¹ | «حسب الحالات: رقم بطاقة التعريف الوطني، جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة، ........» [MA-SRC-CIRCULAR-D2794#p14:30] |\n| ² | «بعد استكمال إيداع الملف» [MA-SRC-CIRCULAR-D2794#p14:31] |\n| ³ | «تعبأ الخانة بالنسبة للقرارات الإدارية التي يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p14:32] |\n| ⁴ | «بالنسبة للقرارات الإدارية التي لا يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p14:33] |\n\n---\n\n## 6. تبعيات استكمال الملف\n\n1. **البوابة الوطنية:** يجب أن تكون المعلومات المُدخلة (اسم القرار، رمزه، الوثائق المطلوبة، الآجال) مطابقة لما نُشر ببوابة «إدارتي» www.idarati.ma [MA-SRC-CIRCULAR-D2794#p14:28; p4:9-11].\n2. **عمود الخانة الثالثة (***) معلّق:** لا يُملأ إلا بعد صدور النص التنظيمي المنصوص عليه في المادة 23 من القانون 55.19 [MA-SRC-CIRCULAR-D2794#p14:29]. لم يُشَر في الدورية إلى صدور هذا النص وقت نشرها.\n3. **مبدأ سكوت الإدارة بمثابة موافقة:** يُحدَّد بنص تنظيمي لاحق (المادة 19 من القانون 55.19) [MA-SRC-CIRCULAR-D2794#p2:3; p4:5-6]. لم يصدر هذا النص حين إصدار الدورية.\n4. **خانة رمز التعريف وتوثيق الوصل:** لم يُحدد النموذج طريقة توليده؛ يستدعي ذلك مرجعاً تقنياً إضافياً من الإدارة المعنية.\n5. **رقم تعريف المرتفق:** يختلف نوعه حسب طبيعة مقدّم الطلب [MA-SRC-CIRCULAR-D2794#p14:30].\n\n---\n\n## 7. الجهات المعنية بتطبيق النموذج\n\n| الجهة | الدور |\n|---|---|\n| **الجماعات الترابية ومجموعاتها وهيئاتها** | تسليم الوصل عند الإيداع، ملء جميع حقوله [MA-SRC-CIRCULAR-D2794#p4:2-3] |\n| **المرتفق (مواطن أو مقاولة)** | يتلقى الوصل ويستند إليه لتتبع الآجال [MA-SRC-CIRCULAR-D2794#p2:1-2] |\n| **رئيس مجلس الجماعة الترابية أو المجموعة أو الهيأة** | الجهة الأولى للطعن في حالة الامتناع أو سكوت الإدارة [MA-SRC-CIRCULAR-D2794#p14:23,27] |\n| **والي الجهة أو عامل العمالة أو الإقليم** | الجهة الثانية للطعن (الإشهاد بالسكوت، داخل أجل 10 أيام من التوصل) [MA-SRC-CIRCULAR-D2794#p14:24-25; p2:8-9] |\n| **المديرية العامة للجماعات الترابية** | الجهة المُصدِرة للنموذج ومتابعة التطبيق [MA-SRC-CIRCULAR-D2794#p1:3-4; p2:17-19] |\n\n---\n\n## 8. الآجال الواردة في السياق القانوني للوصل\n\n| الأجل | التطبيق | المرجع |\n|---|---|---|\n| **30 يوماً** | الحد الأقصى لتسليم قرارات الاستثمار | [MA-SRC-CIRCULAR-D2794#p1:22] |\n| **60 يوماً** | الحد الأقصى لباقي القرارات الإدارية | [MA-SRC-CIRCULAR-D2794#p1:22-23] |\n| **تمديد مرة واحدة** | عند الحاجة لخبرة تقنية أو بحث عمومي | [MA-SRC-CIRCULAR-D2794#p1:22-23] |\n| **30 يوماً** | أجل تقديم الوثائق الناقصة من المرتفق | [MA-SRC-CIRCULAR-D2794#p14:14] |\n| **30 يوماً** | أجل الطعن الإداري بعد انقضاء أجل تسليم القرار أو الرد السلبي | [MA-SRC-CIRCULAR-D2794#p2:10-11] |\n| **7 أيام** | أجل رئيس الجماعة لتسليم قرار السكوت-موافقة | [MA-SRC-CIRCULAR-D2794#p2:5-6] |\n| **10 أيام** | أجل الوالي/العامل لتسليم الإشهاد بالسكوت | [MA-SRC-CIRCULAR-D2794#p2:8-9] |\n| **15 يوماً** | أجل رئيس الجماعة للرد على الطعن قبل إحالته للوالي/العامل | [MA-SRC-CIRCULAR-D2794#p2:12-13] |\n| **10 أيام** | أجل الوالي/العامل لمراسلة الرئيس بشأن موضوع الطعن | [MA-SRC-CIRCULAR-D2794#p2:13] |\n\n---\n\n## 9. تحفظات أرشيفية\n\n- الدورية مؤرخة 21 أبريل 2021؛ تاريخ الالتقاط الرقمي: 25 أكتوبر 2026. لا يُقال إن جميع أحكامها لا تزال سارية المفعول دون التحقق من النصوص اللاحقة.\n- النص التنظيمي المحدد للقرارات المشمولة بمبدأ «سكوت الإدارة = موافقة» (المادة 19) لم يصدر وقت الدورية؛ وضعه الراهن يستلزم بحثاً مستقلاً.\n- النص التنظيمي المتعلق بالمادة 23 (الحصول على الوثائق من الإدارات الأخرى) لم يصدر وقت الدورية كذلك.\n- النسخة المحفوظة تشير إلى وجود علامة قلم بخط اليد ورسم توقيع محفوظين في الصورة الأصلية غير مُحوَّلَين إلى نص [ملاحظات الاستخراج — الصفحة 14].\n"
                }
              ],
              "copies": [
                {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "name": "circular.pdf"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_1sk21yS0G4HyxOAD3KjS9t",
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
        "inputTokens": 2316,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38145,
    "cacheReadInputTokens": 38145,
    "cacheWriteInputTokenCount": 2316,
    "cacheWriteInputTokens": 2316,
    "inputTokens": 1,
    "outputTokens": 5976,
    "serverToolUsage": {},
    "totalTokens": 46438
  },
  "metrics": {
    "latencyMs": 50393
  }
}
```

### Model text, verbatim

ممتاز، لديّ الآن كامل محتوى الدورية. سأبني الآن ملفات المخطط الثلاثة المطلوبة.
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
        "text": "ممتاز، لديّ الآن كامل محتوى الدورية. سأبني الآن ملفات المخطط الثلاثة المطلوبة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "d2794-digitisation-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "receipt_draft.json",
                "content": "{\n  \"_meta\": {\n    \"source_document\": \"MA-SRC-CIRCULAR-D2794\",\n    \"circular_reference\": \"D-2794\",\n    \"circular_date\": \"2021-04-21\",\n    \"annex_reference\": \"الملحق رقم 4\",\n    \"note\": \"نموذج مفرغ لأغراض الأرشفة التاريخية. لا يوجد طلب أو مرتفق أو قرار إداري محدد. جميع حقول رأس الوصل والحقول الإدارية null وفق التعليمات.\",\n    \"human_review_pending\": true\n  },\n  \"header\": {\n    \"kingdom\": null,\n    \"ministry\": null,\n    \"regional_governorate\": null,\n    \"province_or_prefecture\": null,\n    \"territorial_community\": null,\n    \"receipt_title\": null,\n    \"receipt_id_code\": null\n  },\n  \"document_rows\": [],\n  \"administrative\": {\n    \"community_name\": null,\n    \"administrative_decision_name\": null,\n    \"administrative_decision_code\": null,\n    \"applicant_full_name_or_entity\": null,\n    \"identification_number\": null,\n    \"deposit_date\": null,\n    \"file_registration_number\": null,\n    \"file_status\": null,\n    \"administration_response_deadline\": null,\n    \"administrative_decision_delivery_date\": null,\n    \"delivering_administration\": null,\n    \"delivering_administration_address\": null,\n    \"silence_equals_approval\": null,\n    \"authority_for_silence_certificate\": null,\n    \"authority_for_refusal_or_silence_recourse\": null\n  },\n  \"issued\": false\n}\n"
              },
              {
                "name": "printed_examples.csv",
                "content": "row,document_label,deposited,external_with_permission,missing_from_applicant\n1,الوثيقة أو المستند 1,X,,\n2,الوثيقة أو المستند 2,,X,\n3,...........................,,,X\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة نموذج وصل الإيداع — الملحق رقم 4 من الدورية D-2794\n\n> **تحذير أرشيفي:** هذا المستند شرح تاريخي مستخلص من الدورية المؤرخة 21 أبريل 2021. لا يُؤكد أن جميع الأحكام لا تزال سارية المفعول، ولا يُمثّل ملف طلب حقيقياً أو قراراً إدارياً فعلياً.\n\n---\n\n## 1. السياق التشريعي\n\nأُصدر نموذج وصل الإيداع كـ**الملحق رقم 4** للدورية رقم D-2794 الصادرة بتاريخ 21 أبريل 2021 عن وزير الداخلية عبد الوافي لفتيت، في إطار تطبيق **القانون رقم 55.19** المتعلق بتبسيط المساطر والإجراءات الإدارية (الظهير الشريف رقم 1.20.06 بتاريخ 19 مارس 2020).\n\nالمرجع النصي للوصل في الدورية: يلزم القانون 55.19 الإدارة بـ«تسليم المرتفقين وصلاً عند إيداعهم لطلباتهم المتعلقة بالقرارات الإدارية التي لا يتم تسليمها على الفور» [MA-SRC-CIRCULAR-D2794#p2:1-2].\n\n---\n\n## 2. معنى حقول رأس الوصل (`header`)\n\n| الحقل | الوصف المستخلص من النموذج |\n|---|---|\n| `kingdom` | «المملكة المغربية» — مطبوع ثابت [MA-SRC-CIRCULAR-D2794#p14:2] |\n| `ministry` | «وزارة الداخلية» — مطبوع ثابت [MA-SRC-CIRCULAR-D2794#p14:3] |\n| `regional_governorate` | «ولاية جهة» — يُملأ باسم الجهة المعنية [MA-SRC-CIRCULAR-D2794#p14:4] |\n| `province_or_prefecture` | «عمالة أو إقليم» — يُملأ باسم العمالة أو الإقليم [MA-SRC-CIRCULAR-D2794#p14:5] |\n| `territorial_community` | «الجماعة الترابية» — يُملأ باسم الجماعة [MA-SRC-CIRCULAR-D2794#p14:6] |\n| `receipt_title` | «وصل إيداع»  — علامة (**) تشير إلى حاشية الاسم والرمز [MA-SRC-CIRCULAR-D2794#p14:7] |\n| `receipt_id_code` | «رمز تعريف وتوثيق وصل الإيداع» — رمز يُولَّد آلياً أو يدوياً [MA-SRC-CIRCULAR-D2794#p14:8] |\n\n---\n\n## 3. معنى الحقول الإدارية (`administrative`)\n\n| الحقل | الوصف |\n|---|---|\n| `community_name` | اسم الجماعة الترابية المعنية التي تستلم الملف [MA-SRC-CIRCULAR-D2794#p14:9] |\n| `administrative_decision_name` | اسم القرار الإداري المطلوب — يجب أن يطابق ما نُشر ببوابة «إدارتي» [MA-SRC-CIRCULAR-D2794#p14:9,28] |\n| `administrative_decision_code` | رمز القرار الإداري كما نُشر بالبوابة [MA-SRC-CIRCULAR-D2794#p14:10] |\n| `applicant_full_name_or_entity` | الاسم الشخصي والعائلي للمرتفق أو اسم المقاولة/المؤسسة [MA-SRC-CIRCULAR-D2794#p14:10] |\n| `identification_number` | رقم التعريف: بطاقة التعريف الوطني أو جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة [MA-SRC-CIRCULAR-D2794#p14:11,30] |\n| `deposit_date` | تاريخ إيداع الملف — يُعتَدّ به لاحتساب الآجال [MA-SRC-CIRCULAR-D2794#p14:11; p2:1-2] |\n| `file_registration_number` | رقم تسجيل الملف لدى الجماعة [MA-SRC-CIRCULAR-D2794#p14:12] |\n| `file_status` | إما «ملف مودع» أو «ملف في طور الإيداع» [MA-SRC-CIRCULAR-D2794#p14:18] |\n| `administration_response_deadline` | أجل رد الإدارة — يُحتسب بعد استكمال إيداع الملف [MA-SRC-CIRCULAR-D2794#p14:19,31] |\n| `administrative_decision_delivery_date` | التاريخ المتوقع لتسليم القرار الإداري — بعد استكمال الإيداع [MA-SRC-CIRCULAR-D2794#p14:19,31] |\n| `delivering_administration` | الجماعة أو مجلس المقاطعة المكلفة بتسليم القرار [MA-SRC-CIRCULAR-D2794#p14:20] |\n| `delivering_administration_address` | عنوان الإدارة المسلِّمة [MA-SRC-CIRCULAR-D2794#p14:20] |\n| `silence_equals_approval` | هل القرار مشمول بمبدأ سكوت الإدارة بمثابة موافقة؟ (نعم/لا) [MA-SRC-CIRCULAR-D2794#p14:21-22] |\n| `authority_for_silence_certificate` | السلطة المكلفة بتسليم القرار أو الإشهاد بالسكوت إن اعتُبر موافقة: رئيس مجلس الجماعة الترابية أو المجموعة أو هيأتها [MA-SRC-CIRCULAR-D2794#p14:23] |\n| `authority_for_refusal_or_silence_recourse` | السلطة التي يُلجأ إليها عند الامتناع أو السكوت أو الرد السلبي [MA-SRC-CIRCULAR-D2794#p14:24-27] |\n\n---\n\n## 4. معنى أعمدة جدول الوثائق المطلوبة\n\nيضم النموذج جدولاً بأعمدة أربعة [MA-SRC-CIRCULAR-D2794#p14:13-17]:\n\n| العمود | المفتاح في CSV | المعنى |\n|---|---|---|\n| لائحة الوثائق والمستندات | `document_label` | اسم كل وثيقة أو مستند كما نُشر ببوابة «إدارتي» |\n| وثيقة أو مستند مودع | `deposited` | X إذا قدّم المرتفق الوثيقة فعلاً |\n| وثيقة أو مستند غير مودع يمكن الحصول عليه لدى الإدارات الأخرى بترخيص من المرتفق (***) | `external_with_permission` | X إذا كانت الوثيقة تُستحصل من إدارة أخرى بتفويض المرتفق — **لا تُملأ إلا بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون 55.19** [MA-SRC-CIRCULAR-D2794#p14:29] |\n| وثيقة أو مستند غير مودع يتعين على المرتفق الإدلاء به لاستكمال ملفه داخل أجل لا يتعدى 30 يوم | `missing_from_applicant` | X إذا كانت الوثيقة لا تزال مطلوبة من المرتفق في أجل 30 يوماً |\n\n**ملاحظة الحاشيتين:**\n- علامة (**) على «وصل الإيداع» وعلى «اسم القرار الإداري»: «يجب التقيد بالمعلومات الخاصة بالقرار كما تم نشرها ببوابة إدارتي، من حيث الرمز والآجال والوثائق المطلوبة» [MA-SRC-CIRCULAR-D2794#p14:28].\n- علامة (***) على عمود الوثائق الخارجية: «يشرع في ملء هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19» [MA-SRC-CIRCULAR-D2794#p14:29].\n\n---\n\n## 5. الحواشي المرقّمة في النموذج\n\n| رقم الحاشية | نص الحاشية المطبوع |\n|---|---|\n| ¹ | «حسب الحالات: رقم بطاقة التعريف الوطني، جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة، ........» [MA-SRC-CIRCULAR-D2794#p14:30] |\n| ² | «بعد استكمال إيداع الملف» [MA-SRC-CIRCULAR-D2794#p14:31] |\n| ³ | «تعبأ الخانة بالنسبة للقرارات الإدارية التي يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p14:32] |\n| ⁴ | «بالنسبة للقرارات الإدارية التي لا يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p14:33] |\n\n---\n\n## 6. تبعيات استكمال الملف\n\n1. **البوابة الوطنية:** يجب أن تكون المعلومات المُدخلة (اسم القرار، رمزه، الوثائق المطلوبة، الآجال) مطابقة لما نُشر ببوابة «إدارتي» www.idarati.ma [MA-SRC-CIRCULAR-D2794#p14:28; p4:9-11].\n2. **عمود الخانة الثالثة (***) معلّق:** لا يُملأ إلا بعد صدور النص التنظيمي المنصوص عليه في المادة 23 من القانون 55.19 [MA-SRC-CIRCULAR-D2794#p14:29]. لم يُشَر في الدورية إلى صدور هذا النص وقت نشرها.\n3. **مبدأ سكوت الإدارة بمثابة موافقة:** يُحدَّد بنص تنظيمي لاحق (المادة 19 من القانون 55.19) [MA-SRC-CIRCULAR-D2794#p2:3; p4:5-6]. لم يصدر هذا النص حين إصدار الدورية.\n4. **خانة رمز التعريف وتوثيق الوصل:** لم يُحدد النموذج طريقة توليده؛ يستدعي ذلك مرجعاً تقنياً إضافياً من الإدارة المعنية.\n5. **رقم تعريف المرتفق:** يختلف نوعه حسب طبيعة مقدّم الطلب [MA-SRC-CIRCULAR-D2794#p14:30].\n\n---\n\n## 7. الجهات المعنية بتطبيق النموذج\n\n| الجهة | الدور |\n|---|---|\n| **الجماعات الترابية ومجموعاتها وهيئاتها** | تسليم الوصل عند الإيداع، ملء جميع حقوله [MA-SRC-CIRCULAR-D2794#p4:2-3] |\n| **المرتفق (مواطن أو مقاولة)** | يتلقى الوصل ويستند إليه لتتبع الآجال [MA-SRC-CIRCULAR-D2794#p2:1-2] |\n| **رئيس مجلس الجماعة الترابية أو المجموعة أو الهيأة** | الجهة الأولى للطعن في حالة الامتناع أو سكوت الإدارة [MA-SRC-CIRCULAR-D2794#p14:23,27] |\n| **والي الجهة أو عامل العمالة أو الإقليم** | الجهة الثانية للطعن (الإشهاد بالسكوت، داخل أجل 10 أيام من التوصل) [MA-SRC-CIRCULAR-D2794#p14:24-25; p2:8-9] |\n| **المديرية العامة للجماعات الترابية** | الجهة المُصدِرة للنموذج ومتابعة التطبيق [MA-SRC-CIRCULAR-D2794#p1:3-4; p2:17-19] |\n\n---\n\n## 8. الآجال الواردة في السياق القانوني للوصل\n\n| الأجل | التطبيق | المرجع |\n|---|---|---|\n| **30 يوماً** | الحد الأقصى لتسليم قرارات الاستثمار | [MA-SRC-CIRCULAR-D2794#p1:22] |\n| **60 يوماً** | الحد الأقصى لباقي القرارات الإدارية | [MA-SRC-CIRCULAR-D2794#p1:22-23] |\n| **تمديد مرة واحدة** | عند الحاجة لخبرة تقنية أو بحث عمومي | [MA-SRC-CIRCULAR-D2794#p1:22-23] |\n| **30 يوماً** | أجل تقديم الوثائق الناقصة من المرتفق | [MA-SRC-CIRCULAR-D2794#p14:14] |\n| **30 يوماً** | أجل الطعن الإداري بعد انقضاء أجل تسليم القرار أو الرد السلبي | [MA-SRC-CIRCULAR-D2794#p2:10-11] |\n| **7 أيام** | أجل رئيس الجماعة لتسليم قرار السكوت-موافقة | [MA-SRC-CIRCULAR-D2794#p2:5-6] |\n| **10 أيام** | أجل الوالي/العامل لتسليم الإشهاد بالسكوت | [MA-SRC-CIRCULAR-D2794#p2:8-9] |\n| **15 يوماً** | أجل رئيس الجماعة للرد على الطعن قبل إحالته للوالي/العامل | [MA-SRC-CIRCULAR-D2794#p2:12-13] |\n| **10 أيام** | أجل الوالي/العامل لمراسلة الرئيس بشأن موضوع الطعن | [MA-SRC-CIRCULAR-D2794#p2:13] |\n\n---\n\n## 9. تحفظات أرشيفية\n\n- الدورية مؤرخة 21 أبريل 2021؛ تاريخ الالتقاط الرقمي: 25 أكتوبر 2026. لا يُقال إن جميع أحكامها لا تزال سارية المفعول دون التحقق من النصوص اللاحقة.\n- النص التنظيمي المحدد للقرارات المشمولة بمبدأ «سكوت الإدارة = موافقة» (المادة 19) لم يصدر وقت الدورية؛ وضعه الراهن يستلزم بحثاً مستقلاً.\n- النص التنظيمي المتعلق بالمادة 23 (الحصول على الوثائق من الإدارات الأخرى) لم يصدر وقت الدورية كذلك.\n- النسخة المحفوظة تشير إلى وجود علامة قلم بخط اليد ورسم توقيع محفوظين في الصورة الأصلية غير مُحوَّلَين إلى نص [ملاحظات الاستخراج — الصفحة 14].\n"
              }
            ],
            "copies": [
              {
                "document_id": "MA-SRC-CIRCULAR-D2794",
                "name": "circular.pdf"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_1sk21yS0G4HyxOAD3KjS9t",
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
          "toolUseId": "tooluse_1sk21yS0G4HyxOAD3KjS9t",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/circular.pdf",
                    "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                    "bytes": 5569226
                  },
                  {
                    "path": "bundle/revision-1/printed_examples.csv",
                    "sha256": "d4c09387002ad969159e76296e6bfb9d93d8b0784b96dc55684bb5bc7eee0660",
                    "bytes": 197
                  },
                  {
                    "path": "bundle/revision-1/receipt_draft.json",
                    "sha256": "e1b8f1b008d376b0d93f4b1bbff71b63c54eb6be412715ebeece5221291e4a0e",
                    "bytes": 1367
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "220ed545096f64ac5f637067f6e7785db91c368ef96810ffee4604b966193c67",
                    "bytes": 12438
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 61350,
    "output_tokens": 1292,
    "total_tokens": 62642,
    "provider_total_tokens": 62642,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40461,
    "cache_write_input_tokens": 20888
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 16.496789883999554
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الملخص الكامل مع مسارات الملفات والتوثيق:\n\n---\n\n## ✅ تم الحفظ — المسارات والمحتوى\n\n| الملف | المسار | الحجم |\n|---|---|---|\n| `receipt_draft.json` | `bundle/revision-1/receipt_draft.json` | 1 367 بايت |\n| `printed_examples.csv` | `bundle/revision-1/printed_examples.csv` | 197 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 12 438 بايت |\n| `circular.pdf` | `bundle/revision-1/circular.pdf` | 5 569 226 بايت |\n\n---\n\n## شرح ما أُنجز وما استُند إليه\n\n### 1. `receipt_draft.json` — مسودة وصل الإيداع\n\nالنموذج أصله **الملحق رقم 4** من الدورية [MA-SRC-CIRCULAR-D2794#p14:1]. الهيكل:\n\n- **`header`**: حقول رأس الوصل المطبوعة (المملكة، الوزارة، الولاية، العمالة، الجماعة، عنوان الوصل، رمز التوثيق) [MA-SRC-CIRCULAR-D2794#p14:2-8] — كلها `null` لأنه لا يوجد ملف حقيقي.\n- **`document_rows`**: مصفوفة فارغة `[]` — لا يوجد مرتفق ولا وثائق فعلية.\n- **`administrative`**: جميع الحقول الإدارية (اسم الجماعة، اسم القرار، الرمز، بيانات المرتفق، التاريخ، رقم التسجيل، الحالة، الآجال، صلاحيات الطعن، السكوت/الموافقة) [MA-SRC-CIRCULAR-D2794#p14:9-27] — كلها `null`.\n- **`issued`: `false`** — لم يُسلَّم وصل لأحد.\n\n### 2. `printed_examples.csv` — أمثلة جدول الوثائق المطبوعة\n\nنُقلت الصفوف الثلاثة المطبوعة في النموذج كما وردت [MA-SRC-CIRCULAR-D2794#p14:15-17]:\n\n| row | document_label | deposited | external_with_permission | missing_from_applicant |\n|---|---|---|---|---|\n| 1 | الوثيقة أو المستند 1 | X | | |\n| 2 | الوثيقة أو المستند 2 | | X | |\n| 3 | ............................ | | | X |\n\n- عمود `deposited`: X إذا قدّم المرتفق الوثيقة فعلاً.\n- عمود `external_with_permission` (***): وثيقة تُستحصل من إدارة أخرى بتفويض المرتفق — **لا تُملأ إلا بعد صدور النص التنظيمي للمادة 23** [MA-SRC-CIRCULAR-D2794#p14:29].\n- عمود `missing_from_applicant`: وثيقة لا تزال مطلوبة من المرتفق في أجل لا يتعدى 30 يوماً [MA-SRC-CIRCULAR-D2794#p14:13-14].\n\n### 3. `review.md` — دليل الاستخدام\n\nيتضمن: معاني الحقول كاملة مع الإحالات، شرح الحواشي الأربع، الجهات المعنية (الجماعة الترابية، رئيسها، الوالي/العامل، المديرية العامة)، جدول الآجال التسعة، وتحذيرات أرشيفية تُنبّه إلى أن نصين تنظيميين (المادة 19 والمادة 23) لم يكونا قد صدرا وقت نشر الدورية [MA-SRC-CIRCULAR-D2794#p2:3; p4:5-6; p14:29].\n\n### 4. `circular.pdf`\n\nنسخة طبق الأصل من الوثيقة الأصلية (SHA-256: `8a913a3...`) بجميع ملاحقها الأربعة الـ 14 صفحة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 20888,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40461,
    "cacheReadInputTokens": 40461,
    "cacheWriteInputTokenCount": 20888,
    "cacheWriteInputTokens": 20888,
    "inputTokens": 1,
    "outputTokens": 1292,
    "serverToolUsage": {},
    "totalTokens": 62642
  },
  "metrics": {
    "latencyMs": 16079
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك الملخص الكامل مع مسارات الملفات والتوثيق:

---

## ✅ تم الحفظ — المسارات والمحتوى

| الملف | المسار | الحجم |
|---|---|---|
| `receipt_draft.json` | `bundle/revision-1/receipt_draft.json` | 1 367 بايت |
| `printed_examples.csv` | `bundle/revision-1/printed_examples.csv` | 197 بايت |
| `review.md` | `bundle/revision-1/review.md` | 12 438 بايت |
| `circular.pdf` | `bundle/revision-1/circular.pdf` | 5 569 226 بايت |

---

## شرح ما أُنجز وما استُند إليه

### 1. `receipt_draft.json` — مسودة وصل الإيداع

النموذج أصله **الملحق رقم 4** من الدورية [MA-SRC-CIRCULAR-D2794#p14:1]. الهيكل:

- **`header`**: حقول رأس الوصل المطبوعة (المملكة، الوزارة، الولاية، العمالة، الجماعة، عنوان الوصل، رمز التوثيق) [MA-SRC-CIRCULAR-D2794#p14:2-8] — كلها `null` لأنه لا يوجد ملف حقيقي.
- **`document_rows`**: مصفوفة فارغة `[]` — لا يوجد مرتفق ولا وثائق فعلية.
- **`administrative`**: جميع الحقول الإدارية (اسم الجماعة، اسم القرار، الرمز، بيانات المرتفق، التاريخ، رقم التسجيل، الحالة، الآجال، صلاحيات الطعن، السكوت/الموافقة) [MA-SRC-CIRCULAR-D2794#p14:9-27] — كلها `null`.
- **`issued`: `false`** — لم يُسلَّم وصل لأحد.

### 2. `printed_examples.csv` — أمثلة جدول الوثائق المطبوعة

نُقلت الصفوف الثلاثة المطبوعة في النموذج كما وردت [MA-SRC-CIRCULAR-D2794#p14:15-17]:

| row | document_label | deposited | external_with_permission | missing_from_applicant |
|---|---|---|---|---|
| 1 | الوثيقة أو المستند 1 | X | | |
| 2 | الوثيقة أو المستند 2 | | X | |
| 3 | ............................ | | | X |

- عمود `deposited`: X إذا قدّم المرتفق الوثيقة فعلاً.
- عمود `external_with_permission` (***): وثيقة تُستحصل من إدارة أخرى بتفويض المرتفق — **لا تُملأ إلا بعد صدور النص التنظيمي للمادة 23** [MA-SRC-CIRCULAR-D2794#p14:29].
- عمود `missing_from_applicant`: وثيقة لا تزال مطلوبة من المرتفق في أجل لا يتعدى 30 يوماً [MA-SRC-CIRCULAR-D2794#p14:13-14].

### 3. `review.md` — دليل الاستخدام

يتضمن: معاني الحقول كاملة مع الإحالات، شرح الحواشي الأربع، الجهات المعنية (الجماعة الترابية، رئيسها، الوالي/العامل، المديرية العامة)، جدول الآجال التسعة، وتحذيرات أرشيفية تُنبّه إلى أن نصين تنظيميين (المادة 19 والمادة 23) لم يكونا قد صدرا وقت نشر الدورية [MA-SRC-CIRCULAR-D2794#p2:3; p4:5-6; p14:29].

### 4. `circular.pdf`

نسخة طبق الأصل من الوثيقة الأصلية (SHA-256: `8a913a3...`) بجميع ملاحقها الأربعة الـ 14 صفحة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 16,
    "agent_steps": 19,
    "user_turns": 0,
    "input_tokens": 451013,
    "output_tokens": 8748,
    "total_tokens": 459761,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 17,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 451013,
      "output_tokens": 8748,
      "total_tokens": 459761
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 389645,
      "cache_write_input_tokens": 61349,
      "output_tokens": 8748
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 389645,
      "cache_write_input_tokens": 61349,
      "output_tokens": 8748
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/circular.pdf](artifacts/bundle/revision-1/circular.pdf) — 5569226 bytes; SHA-256 `8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94`.

- [bundle/revision-1/printed_examples.csv](artifacts/bundle/revision-1/printed_examples.csv) — 197 bytes; SHA-256 `d4c09387002ad969159e76296e6bfb9d93d8b0784b96dc55684bb5bc7eee0660`.

- [bundle/revision-1/receipt_draft.json](artifacts/bundle/revision-1/receipt_draft.json) — 1367 bytes; SHA-256 `e1b8f1b008d376b0d93f4b1bbff71b63c54eb6be412715ebeece5221291e4a0e`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 12438 bytes; SHA-256 `220ed545096f64ac5f637067f6e7785db91c368ef96810ffee4604b966193c67`.
