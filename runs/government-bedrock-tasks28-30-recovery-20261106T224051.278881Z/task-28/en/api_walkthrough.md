# Exact Bedrock Converse walkthrough — GOV-TA-LB-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-005-ar",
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
    "conditions_sha256": "eabe05910a806e91dad46d589e70453da7b1210d8e40cf42495499bf33786aa9",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 120 إجراءً، منها 110 استدعاءً للأدوات، خلال 2400 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "رتّب حزمة تحضير لتسجيل زواج حاصل في بيروت ضمن فئة الزوج الأجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس، دون افتراض جنسية الزوجة. هذه دراسة للفئة وليست بيانات أشخاص. احفظ packet.json بالمفاتيح scope,requirements,fee_reading,unknown_inputs، وrouting.csv بالأعمدة condition,matching_authority,after_execution,evidence لتمييز حالات الإحالة. احفظ review.md يفسر المستندات والخطوات والرسوم كما يذكرها المصدر وحدود تطبيقها، ولا يخلط تسجيل الزواج بالحصول على نسخة منه. لا تخترع تاريخاً أو جوازاً أو قيمة غير موثقة. أعطني مسارات الملفات."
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
    "input_tokens": 8555,
    "output_tokens": 37,
    "total_tokens": 8592,
    "provider_total_tokens": 8592,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7496,
    "cache_write_input_tokens": 1056
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3501367129997561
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
            "toolUseId": "tooluse_6uRcMmDMmV9R2nvSh5L50I",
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
        "inputTokens": 1056,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7496,
    "cacheReadInputTokens": 7496,
    "cacheWriteInputTokenCount": 1056,
    "cacheWriteInputTokens": 1056,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 8592
  },
  "metrics": {
    "latencyMs": 894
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
          "toolUseId": "tooluse_6uRcMmDMmV9R2nvSh5L50I",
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
          "toolUseId": "tooluse_6uRcMmDMmV9R2nvSh5L50I",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-DGCS-FOREIGN-EVENTS",
                    "title": "دائرة وقوعات الأجانب — آليات تقديم الطلبات",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T13:58:49.933196+00:00",
                    "sha256": "888bebaec84468528d8dccaf37ba785542531f5838ea9d761e5cbe211af0fe26",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      160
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
    "input_tokens": 8787,
    "output_tokens": 66,
    "total_tokens": 8853,
    "provider_total_tokens": 8853,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8552,
    "cache_write_input_tokens": 234
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4050517720002063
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
              "document_id": "LB-DGCS-FOREIGN-EVENTS"
            },
            "name": "read_document",
            "toolUseId": "tooluse_kXxRLS6qIt9oZGV1eUlud0",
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
        "inputTokens": 234,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8552,
    "cacheReadInputTokens": 8552,
    "cacheWriteInputTokenCount": 234,
    "cacheWriteInputTokens": 234,
    "inputTokens": 1,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 8853
  },
  "metrics": {
    "latencyMs": 1012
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
            "document_id": "LB-DGCS-FOREIGN-EVENTS"
          },
          "name": "read_document",
          "toolUseId": "tooluse_kXxRLS6qIt9oZGV1eUlud0",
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
          "toolUseId": "tooluse_kXxRLS6qIt9oZGV1eUlud0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات تقديم الطلبات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T13:58:49.933196+00:00",
                  "sha256": "888bebaec84468528d8dccaf37ba785542531f5838ea9d761e5cbe211af0fe26",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "تأكّد من أنّ اسمك موجود على القوائم الانتخابية"
                  },
                  {
                    "line": 2,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 3,
                    "text": "أدخل رقم الإستمارة"
                  },
                  {
                    "line": 4,
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 5,
                    "text": "بحث متقدّم <https://www.dgcs.gov.lb/arabic/identitycard>"
                  },
                  {
                    "line": 6,
                    "text": "<javascript:;>"
                  },
                  {
                    "line": 7,
                    "text": "<http://www.moim.gov.lb>"
                  },
                  {
                    "line": 8,
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 9,
                    "text": "Francais"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 12,
                    "text": "مطلوب 3 أحرف كحد أدنى"
                  },
                  {
                    "line": 13,
                    "text": "تنظيم وهيكلية المديرية العامة <https://www.dgcs.gov.lb/arabic/about>"
                  },
                  {
                    "line": 14,
                    "text": "قانون الانتخاب <https://www.dgcs.gov.lb/arabic/election-law>"
                  },
                  {
                    "line": 15,
                    "text": "اتصل بنا <https://www.dgcs.gov.lb/arabic/contact--us>"
                  },
                  {
                    "line": 16,
                    "text": "<https://www.dgcs.gov.lb/>"
                  },
                  {
                    "line": 17,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 18,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 19,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 20,
                    "text": "بطاقة الهوية <https://www.dgcs.gov.lb/arabic/identitycard>"
                  },
                  {
                    "line": 21,
                    "text": "إخراج القيد الإلكتروني <https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic>"
                  },
                  {
                    "line": 22,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 23,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 24,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 25,
                    "text": "الصفحة الرئيسية <https://www.dgcs.gov.lb/arabic>"
                  },
                  {
                    "line": 26,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 27,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 28,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 29,
                    "text": "وفاة أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "وثيقة وفاة منظمة ومصدقة من مختار المحلة، موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده."
                  },
                  {
                    "line": 32,
                    "text": "صورة عن جواز سفر المتوفى (يستعاض عن جواز السفر بعملية مطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس)."
                  },
                  {
                    "line": 33,
                    "text": "إفادة من السفارة المختصة بقيوده ووضعه العائلي"
                  },
                  {
                    "line": 34,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 35,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت ، تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة"
                  },
                  {
                    "line": 36,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة وفاة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 37,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 38,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الوفاة بالتفصيل."
                  },
                  {
                    "line": 39,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 40,
                    "text": "<table>"
                  },
                  {
                    "line": 41,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 42,
                    "text": "<tr><td>تقدم الوثيقة مرفقة بالمستندات إلى دائرة وقوعات الأجانب حيث تدقق وتسجل ثم تنفذ تحول للمطابقة إلى: المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس. تحال نسخة"
                  },
                  {
                    "line": 43,
                    "text": "عن وثيقة الوفاة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس) ليصار إلى تنفيذها لدى هذه"
                  },
                  {
                    "line": 44,
                    "text": "السلطات والإدارات. /</td><td>يوم واحد</td><td>طابع مالي بقيمة 1000ل.ل على كل مستند ثبوتي يقدم للإدارة. غرامة 5000 ل.ل - 10.000 ل.ل اذا كانت الوفاة حاصلة قبل 29/12/1997 بعد هذا"
                  },
                  {
                    "line": 45,
                    "text": "التاريخ، غرامة 100.000ل.ل في حال تجاوز تاريخ الوفاة 45 يوماً. المادة 33وتعديلاتها من قانون قيد وثائق الأحوال الشخصية قانون 665 تاريخ 30 / 12 / 1997 /</td></tr>"
                  },
                  {
                    "line": 46,
                    "text": "</table>"
                  },
                  {
                    "line": 47,
                    "text": "ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 48,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 49,
                    "text": "صورة عن جواز سفر (الوالدين أو الوالد الأجنبي) ساري المفعول"
                  },
                  {
                    "line": 50,
                    "text": "صورة عن شهادة زواج مصدقة للوالدين."
                  },
                  {
                    "line": 51,
                    "text": "صورة عن شهادة الولادة المحلية."
                  },
                  {
                    "line": 52,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة"
                  },
                  {
                    "line": 53,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 54,
                    "text": "إذا تجاوز تاريخ الولادة السنة، يشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي."
                  },
                  {
                    "line": 55,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت تقدم المعاملة إلى قلم النفوس المتواجد في المنطقة التي حصلت فيها الولادة والذي يحيلها بدوره الى دائرة النفوس في المحافظة"
                  },
                  {
                    "line": 56,
                    "text": "لإجراء المقتضى."
                  },
                  {
                    "line": 57,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة ولادة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 58,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 59,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الولادة بالتفصيل."
                  },
                  {
                    "line": 60,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 61,
                    "text": "<table>"
                  },
                  {
                    "line": 62,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "<tr><td>تنظم وثيقة الولادة من والد أو والدة المولود ويوقع عليها شاهدان كما يصدق على متنها الطبيب أو القابلة. ثم تصدق من مختار المحلة التي جرت فيها الولادة . - تقدم إلى الإدارة حيث"
                  },
                  {
                    "line": 64,
                    "text": "تسجل في سجل الوارد وتدقق. تحال للمطابقة إلى: قلم النفوس المختص إذا كانت الوالدة لبنانية. المديرية العامة للأمن العام إذا كان الوالد من جنسية قيد الدرس. تحال نسخة عن وثيقة الولادة"
                  },
                  {
                    "line": 65,
                    "text": "المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو إلى إحدى المديريات العامة المذكورة أعلاه (بحسب مقتضى الحال) ليصار إلى تنفيذها لديها وفقاً للأصول . /</td><td>يوم"
                  },
                  {
                    "line": 66,
                    "text": "واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز تاريخ الولادة الشهر. /</td></tr>"
                  },
                  {
                    "line": 67,
                    "text": "</table>"
                  },
                  {
                    "line": 68,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي أو من الجنسية السورية أو من الجنسية قيد الدرس و بين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 69,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 70,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 71,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 72,
                    "text": "بيان قيد سوري عائلي مصدق اصولاً اذا كان المطلق سورياً."
                  },
                  {
                    "line": 73,
                    "text": "صورة عن بطاقة قيد الدرس اذا كان من جنسية قيد الدرس."
                  },
                  {
                    "line": 74,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقع على الوثيقة."
                  },
                  {
                    "line": 75,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 76,
                    "text": "<table>"
                  },
                  {
                    "line": 77,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 78,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 79,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 80,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلق والمطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى:"
                  }
                ],
                "extraction_method": "complete_html_body",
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
    "input_tokens": 13083,
    "output_tokens": 104,
    "total_tokens": 13187,
    "provider_total_tokens": 13187,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8786,
    "cache_write_input_tokens": 4296
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9545457049998731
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
              "document_id": "LB-DGCS-FOREIGN-EVENTS",
              "start_line": 81,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_B4U0riymfsPJbe7ewIiDO4",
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
        "inputTokens": 4296,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8786,
    "cacheReadInputTokens": 8786,
    "cacheWriteInputTokenCount": 4296,
    "cacheWriteInputTokens": 4296,
    "inputTokens": 1,
    "outputTokens": 104,
    "serverToolUsage": {},
    "totalTokens": 13187
  },
  "metrics": {
    "latencyMs": 1474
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
            "document_id": "LB-DGCS-FOREIGN-EVENTS",
            "start_line": 81,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_B4U0riymfsPJbe7ewIiDO4",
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
          "toolUseId": "tooluse_B4U0riymfsPJbe7ewIiDO4",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات تقديم الطلبات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T13:58:49.933196+00:00",
                  "sha256": "888bebaec84468528d8dccaf37ba785542531f5838ea9d761e5cbe211af0fe26",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 81,
                "end_line": 160,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 82,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز"
                  },
                  {
                    "line": 83,
                    "text": "تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 84,
                    "text": "</table>"
                  },
                  {
                    "line": 85,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي (من غير الجنسية السورية أو من غير الجنسية قيد الدرس) وبين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 86,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 87,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 88,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 89,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلقة الأجنبية."
                  },
                  {
                    "line": 90,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلق الأجنبي."
                  },
                  {
                    "line": 91,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 92,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقّع على الوثيقة."
                  },
                  {
                    "line": 93,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 94,
                    "text": "<table>"
                  },
                  {
                    "line": 95,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 96,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 97,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 98,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى: السلطات"
                  },
                  {
                    "line": 99,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 100,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة 1000 ل.ل"
                  },
                  {
                    "line": 101,
                    "text": "طابع إضافي إذا تجاوز تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 102,
                    "text": "</table>"
                  },
                  {
                    "line": 103,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 104,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 105,
                    "text": "وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة."
                  },
                  {
                    "line": 106,
                    "text": "صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده."
                  },
                  {
                    "line": 107,
                    "text": "للزوجة الأجنبية صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 108,
                    "text": "للزوجة السورية بيان قيد سوري مصدق أصولاً."
                  },
                  {
                    "line": 109,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 110,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 111,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 112,
                    "text": "يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه."
                  },
                  {
                    "line": 113,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من لبنانية في بيروت يتوجب الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب في وزارة الداخلية."
                  },
                  {
                    "line": 114,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 115,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 116,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الزواج بالتفصيل."
                  },
                  {
                    "line": 117,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 118,
                    "text": "<table>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 121,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 122,
                    "text": "الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات"
                  },
                  {
                    "line": 123,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية"
                  },
                  {
                    "line": 124,
                    "text": "أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة"
                  },
                  {
                    "line": 125,
                    "text": "الشهر. /</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "</table>"
                  },
                  {
                    "line": 127,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 128,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 129,
                    "text": "بيان قيد افرادي للزوج السوري او من الجنسية قيد الدرس."
                  },
                  {
                    "line": 130,
                    "text": "صورة عن جواز سفر ساري المفعول للزوجة الأجنبية مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 131,
                    "text": "بيان قيد افرادي مصدق اصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس."
                  },
                  {
                    "line": 132,
                    "text": "صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس."
                  },
                  {
                    "line": 133,
                    "text": "صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية."
                  },
                  {
                    "line": 134,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 135,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 136,
                    "text": "<table>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد"
                  },
                  {
                    "line": 139,
                    "text": "وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون"
                  },
                  {
                    "line": 140,
                    "text": "اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها"
                  },
                  {
                    "line": 141,
                    "text": "إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى"
                  },
                  {
                    "line": 142,
                    "text": "السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة"
                  },
                  {
                    "line": 143,
                    "text": "1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "</table>"
                  },
                  {
                    "line": 145,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 146,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 147,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 148,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 149,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 150,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 151,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 152,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 153,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 154,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 155,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 156,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 157,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 158,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 159,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 160,
                    "text": "كل الحقوق محفوظة."
                  }
                ],
                "extraction_method": "complete_html_body",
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
    "input_tokens": 18239,
    "output_tokens": 72,
    "total_tokens": 18311,
    "provider_total_tokens": 18311,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13082,
    "cache_write_input_tokens": 5156
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8885683720000088
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لقد قرأت المستند كاملاً. الآن أعدّ الملفات الثلاثة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_R7KoRKuakjZwugTLQljlff",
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
        "inputTokens": 5156,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13082,
    "cacheReadInputTokens": 13082,
    "cacheWriteInputTokenCount": 5156,
    "cacheWriteInputTokens": 5156,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 18311
  },
  "metrics": {
    "latencyMs": 1435
  }
}
```

### Model text, verbatim

لقد قرأت المستند كاملاً. الآن أعدّ الملفات الثلاثة.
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
        "text": "لقد قرأت المستند كاملاً. الآن أعدّ الملفات الثلاثة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_R7KoRKuakjZwugTLQljlff",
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
          "toolUseId": "tooluse_R7KoRKuakjZwugTLQljlff",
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18339,
    "output_tokens": 7052,
    "total_tokens": 25391,
    "provider_total_tokens": 25391,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18238,
    "cache_write_input_tokens": 100
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 58.084503993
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
              "request_id": "marriage-beirut-foreign-groom-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"packet.json\",\n    \"content\": \"{\\n  \\\"scope\\\": {\\n    \\\"event_type\\\": \\\"تسجيل زواج حاصل في بيروت\\\",\\n    \\\"category\\\": \\\"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\\\",\\n    \\\"source_heading_line\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L103\\\",\\n    \\\"registering_authority\\\": \\\"دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات\\\",\\n    \\\"geographic_constraint\\\": \\\"ضمن نطاق محافظة بيروت فقط؛ خارجها تُقدَّم المعاملة إلى الجهة المختصة في المحافظة المعنية\\\",\\n    \\\"note_on_wife_nationality\\\": \\\"الفئة تشمل جميع جنسيات الزوجة (لبنانية أو أجنبية مهما كانت جنسيتها) وفق نص المصدر — انظر routing.csv لتفاصيل الإحالة بحسب جنسية الزوجة\\\"\\n  },\\n\\n  \\\"requirements\\\": [\\n    {\\n      \\\"item_id\\\": \\\"R1\\\",\\n      \\\"description\\\": \\\"وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة\\\",\\n      \\\"applies_to\\\": \\\"الزوجان\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L105\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R2\\\",\\n      \\\"description\\\": \\\"صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده\\\",\\n      \\\"applies_to\\\": \\\"الزوج الأجنبي\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L106\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R3\\\",\\n      \\\"description\\\": \\\"للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\\\",\\n      \\\"applies_to\\\": \\\"الزوجة الأجنبية فقط (حال كونها أجنبية)\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L107\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R4\\\",\\n      \\\"description\\\": \\\"للزوجة السورية: بيان قيد سوري مصدق أصولاً\\\",\\n      \\\"applies_to\\\": \\\"الزوجة السورية فقط\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L108\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R5\\\",\\n      \\\"description\\\": \\\"صورة طبق الأصل عن وثيقة الزواج\\\",\\n      \\\"applies_to\\\": \\\"الزوجان\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L109\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R6\\\",\\n      \\\"description\\\": \\\"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\\\",\\n      \\\"applies_to\\\": \\\"الزوج الأجنبي\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L110\\\"\\n    }\\n  ],\\n\\n  \\\"fee_reading\\\": {\\n    \\\"stamps_base\\\": \\\"4 طوابع مالية بقيمة 1000 ل.ل لكل طابع (المجموع الأساسي 4000 ل.ل)\\\",\\n    \\\"late_stamp\\\": \\\"طابع مالي إضافي إذا تجاوز تاريخ الزواج مهلة الشهر — المصدر يذكر الطابع الإضافي دون تحديد قيمته الصريحة في هذه الفئة\\\",\\n    \\\"processing_time\\\": \\\"يوم واحد\\\",\\n    \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L124-L125\\\",\\n    \\\"currency_caution\\\": \\\"القيم بالليرة اللبنانية كما وردت في المصدر؛ لا تاريخ نشر محدد للمستند ولا تاريخ سريان مؤكد — يُنصح بالتحقق من القيم الفعلية لدى الدائرة مباشرةً\\\"\\n  },\\n\\n  \\\"unknown_inputs\\\": [\\n    {\\n      \\\"input\\\": \\\"جنسية الزوجة\\\",\\n      \\\"impact\\\": \\\"تحدد جهة الإحالة للمطابقة ومسار إرسال النسخة المنفذة — انظر routing.csv\\\"\\n    },\\n    {\\n      \\\"input\\\": \\\"تاريخ عقد الزواج بالنسبة لتاريخ تقديم الطلب\\\",\\n      \\\"impact\\\": \\\"إذا تجاوز شهراً يُستوجب طابع إضافي — لم تُحدد قيمته صراحةً في نص هذه الفئة في المصدر\\\"\\n    },\\n    {\\n      \\\"input\\\": \\\"تاريخ نشر المستند وسريانه\\\",\\n      \\\"impact\\\": \\\"المستند لا يحمل تاريخ نشر أو تاريخ سريان مؤكداً؛ قيم الرسوم قد لا تعكس الوضع الراهن\\\"\\n    },\\n    {\\n      \\\"input\\\": \\\"هوية الطرف الموقّع على الوثيقة عند رغبة التسجيل دون حضور الزوجين\\\",\\n      \\\"impact\\\": \\\"المصدر يتيح التسجيل دون حضور الزوجين إذا وقّع رئيس المحكمة في الخانات المخصصة — لكن هذه الملاحظة وردت في سياق الزواج بين أجنبيين وليس حصراً في الفئة الحالية\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L112\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"routing.csv\",\n    \"content\": \"condition,matching_authority,after_execution,evidence\\nجنسية الزوجة لبنانية,قلم النفوس المختص (فيما خص الزوجة اللبنانية),تُحال نسخة عن وثيقة الزواج المنفذة إلى قلم النفوس الذي تتبع له الزوجة اللبنانية لتنفيذها لديه,LB-DGCS-FOREIGN-EVENTS#p1:L121-L123\\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة عن وثيقة الزواج المنفذة إلى المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,LB-DGCS-FOREIGN-EVENTS#p1:L121-L123\\nجنسية الزوجة قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة عن وثيقة الزواج المنفذة إلى المديرية العامة للأمن العام,LB-DGCS-FOREIGN-EVENTS#p1:L122-L123\\nجنسية الزوجة أجنبية أخرى (غير لبنانية وغير فلسطينية لاجئة وغير قيد الدرس),لا إحالة داخلية للمطابقة مذكورة في هذه الفئة,تُحال نسخة عن وثيقة الزواج المنفذة إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:L122-L124\\nجميع الحالات — المسار العام,دائرة وقوعات الأجانب (استلام وتسجيل وتدقيق),تُسجَّل الوثيقة في سجل الوارد وتُدقق ثم تُنفَّذ بعد التثبت من صحة المعاملة,LB-DGCS-FOREIGN-EVENTS#p1:L120-L121\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة فئة تسجيل زواج حاصل في بيروت — الزوج أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\\n\\n## المصدر الوحيد المتاح\\n\\nجميع المعلومات أدناه مستقاة حصراً من:\\n**دائرة وقوعات الأجانب — آليات تقديم الطلبات**  \\nالمديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات  \\nرابط: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3  \\nمعرّف الوثيقة: `LB-DGCS-FOREIGN-EVENTS`  \\nتاريخ التقاط النسخة المحتجزة: 2026-11-06 UTC — لا يوجد تاريخ نشر رسمي مذكور في المستند.\\n\\n---\\n\\n## 1. الفئة المعنية بالضبط\\n\\nالعنوان الحرفي في المصدر [LB-DGCS-FOREIGN-EVENTS#p1:L103]:\\n\\n> \\\"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها\\\"\\n\\nهذه الفئة متمايزة عن فئة أخرى في الصفحة ذاتها تخص **الزوج السوري أو من الجنسية قيد الدرس** [LB-DGCS-FOREIGN-EVENTS#p1:L127]، ومتمايزة عن **فئة الوفاة والولادة** الواردة في المستند نفسه.\\n\\nالقيد الجغرافي صريح: **ضمن نطاق محافظة بيروت فقط**. إذا حصل الزواج خارج هذا النطاق تقدم المعاملة إلى الجهة المختصة في تلك المحافظة (مستنبط قياساً من ملاحظات الولادة والوفاة في المصدر [LB-DGCS-FOREIGN-EVENTS#p1:L35] [LB-DGCS-FOREIGN-EVENTS#p1:L55]).\\n\\n---\\n\\n## 2. المستندات المطلوبة كما يذكرها المصدر\\n\\n| # | المستند | الطرف | الإسناد |\\n|---|---------|--------|---------|\\n| R1 | وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج، موقعة من شاهدين، مصدقة من مختار المحلة | كلا الزوجين | [LB-DGCS-FOREIGN-EVENTS#p1:L105] |\\n| R2 | صورة عن جواز سفر ساري المفعول للزوج الأجنبي + صورة مصدقة عن شهادة ولادته **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيده | الزوج الأجنبي | [LB-DGCS-FOREIGN-EVENTS#p1:L106] |\\n| R3 | للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول + صورة مصدقة عن شهادة ولادتها **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها | الزوجة الأجنبية | [LB-DGCS-FOREIGN-EVENTS#p1:L107] |\\n| R4 | للزوجة السورية: بيان قيد سوري مصدق أصولاً | الزوجة السورية فقط | [LB-DGCS-FOREIGN-EVENTS#p1:L108] |\\n| R5 | صورة طبق الأصل عن وثيقة الزواج | كلا الزوجين | [LB-DGCS-FOREIGN-EVENTS#p1:L109] |\\n| R6 | تأشيرة دخول صالحة أو إقامة صالحة للأجنبي | الزوج الأجنبي | [LB-DGCS-FOREIGN-EVENTS#p1:L110] |\\n\\n**ملاحظة حول جنسية الزوجة:** المستند يُدرج R3 للزوجة الأجنبية، وR4 للزوجة السورية تحديداً. لا يُصدر المستند متطلباً إضافياً خاصاً للزوجة اللبنانية في قسم المستندات — مسار المطابقة الخاص بها يُحدد في آلية سير الملف (انظر القسم 3).\\n\\n---\\n\\n## 3. آلية سير الملف (الخطوات)\\n\\nالنص الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L120-L124]:\\n\\n> \\\"تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال.\\\"\\n\\n### الخطوات مرتبة:\\n1. **تنظيم الوثيقة** من قبل أحد الزوجين.\\n2. **التصديق** من السلطة الدينية التي عقد لديها الزواج.\\n3. **التوقيع** من شاهدين.\\n4. **التصديق** من مختار المحلة.\\n5. **التقديم** إلى دائرة وقوعات الأجانب مع كامل المستندات.\\n6. **التسجيل** في سجل الوارد والتدقيق.\\n7. **الإحالة للمطابقة** (تتوقف على جنسية الزوجة — انظر routing.csv).\\n8. **التنفيذ** وإحالة النسخة المنفذة إلى الجهات المختصة.\\n\\n**تنبيه:** الخطوتان 7 و8 مشروطتان بجنسية الزوجة. إذا لم تكن الزوجة لبنانية ولا فلسطينية لاجئة ولا من الجنسية قيد الدرس، لم يذكر المصدر إحالة داخلية للمطابقة — تُحال النسخة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين.\\n\\n### ملاحظة التسجيل دون حضور الزوجين [LB-DGCS-FOREIGN-EVENTS#p1:L112]:\\n\\n> \\\"يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه.\\\"\\n\\nهذه الملاحظة وردت في سياق زواج أجنبيين؛ تطبيقها على الفئة الحالية (أجنبي + امرأة مهما كانت جنسيتها) لا يُستنتج بصورة قاطعة من النص.\\n\\n---\\n\\n## 4. الرسوم كما يذكرها المصدر\\n\\nنص المصدر الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L124-L125]:\\n\\n> \\\"4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر.\\\"\\n\\n- **الرسم الأساسي:** 4 طوابع مالية × 1000 ل.ل = 4000 ل.ل إجمالاً.\\n- **رسم التأخير:** طابع مالي إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. المصدر لا يذكر قيمة هذا الطابع الإضافي صراحةً في هذه الفئة بالذات (خلافاً لفئة الوفاة التي تذكر مبالغ محددة [LB-DGCS-FOREIGN-EVENTS#p1:L44-L45]).\\n- **مدة الإنجاز:** يوم واحد [LB-DGCS-FOREIGN-EVENTS#p1:L124].\\n- **تحذير:** القيم بالليرة اللبنانية كما وردت في المستند المحتجز. لا يوجد تاريخ نشر أو سريان مؤكد في المستند؛ لا يُفترض أن هذه القيم حالية.\\n\\n---\\n\\n## 5. تمييز تسجيل الزواج عن الحصول على نسخة منه\\n\\nهذه الحزمة تعالج **تسجيل** واقعة الزواج فقط. المصدر يذكر إجراءً مختلفاً للحصول على نسخة أو صورة طبق الأصل:\\n\\n[LB-DGCS-FOREIGN-EVENTS#p1:L113]:\\n> \\\"للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من لبنانية في بيروت يتوجب الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب في وزارة الداخلية.\\\"\\n\\n[LB-DGCS-FOREIGN-EVENTS#p1:L114]:\\n> \\\"للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان.\\\"\\n\\nالإجراءان السابقان **ليسا جزءاً** من حزمة تسجيل الزواج الأولية.\\n\\n---\\n\\n## 6. حدود التطبيق وما لا تكفي الأدلة لتحديده\\n\\n1. **جنسية الزوجة غير محددة في هذه الدراسة:** حكمها على المستندات المطلوبة (R3 مقابل R4 مقابل لا شيء إضافي) وعلى مسار الإحالة يختلف — يرجع routing.csv للتفاصيل.\\n2. **قيمة الطابع الإضافي عند التأخير:** المصدر يذكر وجوده دون تحديد قيمته في هذه الفئة بالذات.\\n3. **تاريخ نشر المستند وسريان الرسوم:** غير محدد في المستند.\\n4. **شرط التأشيرة أو الإقامة للزوجة الأجنبية:** المصدر في هذه الفئة يذكر التأشيرة أو الإقامة للزوج الأجنبي [L110]؛ لا يوضح إن كان الشرط ذاته يسري على الزوجة الأجنبية في هذه الفئة.\\n5. **محتوى بند \\\"الأوراق المطلوبة\\\" ضمن قسم النسخة [L115-L116]:** يتعلق بطلب استخراج نسخة لا بالتسجيل، ولذا أُقصي من هذه الحزمة.\\n\\n---\\n\\n## 7. جهة الاتصال المذكورة في المصدر\\n\\n[LB-DGCS-FOREIGN-EVENTS#p1:L146-L149]:\\n- وزارة الداخلية والبلديات — المديرية العامة للأحوال الشخصية\\n- الحمراء - الصنائع\\n- هاتف: 01 741 890 | 01 340 230 | 01 741 883\\n- فاكس: 01 741 891\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_28HyDmnemnD5sRMmw8Sdj2",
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
        "inputTokens": 100,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18238,
    "cacheReadInputTokens": 18238,
    "cacheWriteInputTokenCount": 100,
    "cacheWriteInputTokens": 100,
    "inputTokens": 1,
    "outputTokens": 7052,
    "serverToolUsage": {},
    "totalTokens": 25391
  },
  "metrics": {
    "latencyMs": 57522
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
            "request_id": "marriage-beirut-foreign-groom-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"packet.json\",\n    \"content\": \"{\\n  \\\"scope\\\": {\\n    \\\"event_type\\\": \\\"تسجيل زواج حاصل في بيروت\\\",\\n    \\\"category\\\": \\\"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\\\",\\n    \\\"source_heading_line\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L103\\\",\\n    \\\"registering_authority\\\": \\\"دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات\\\",\\n    \\\"geographic_constraint\\\": \\\"ضمن نطاق محافظة بيروت فقط؛ خارجها تُقدَّم المعاملة إلى الجهة المختصة في المحافظة المعنية\\\",\\n    \\\"note_on_wife_nationality\\\": \\\"الفئة تشمل جميع جنسيات الزوجة (لبنانية أو أجنبية مهما كانت جنسيتها) وفق نص المصدر — انظر routing.csv لتفاصيل الإحالة بحسب جنسية الزوجة\\\"\\n  },\\n\\n  \\\"requirements\\\": [\\n    {\\n      \\\"item_id\\\": \\\"R1\\\",\\n      \\\"description\\\": \\\"وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة\\\",\\n      \\\"applies_to\\\": \\\"الزوجان\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L105\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R2\\\",\\n      \\\"description\\\": \\\"صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده\\\",\\n      \\\"applies_to\\\": \\\"الزوج الأجنبي\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L106\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R3\\\",\\n      \\\"description\\\": \\\"للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\\\",\\n      \\\"applies_to\\\": \\\"الزوجة الأجنبية فقط (حال كونها أجنبية)\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L107\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R4\\\",\\n      \\\"description\\\": \\\"للزوجة السورية: بيان قيد سوري مصدق أصولاً\\\",\\n      \\\"applies_to\\\": \\\"الزوجة السورية فقط\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L108\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R5\\\",\\n      \\\"description\\\": \\\"صورة طبق الأصل عن وثيقة الزواج\\\",\\n      \\\"applies_to\\\": \\\"الزوجان\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L109\\\"\\n    },\\n    {\\n      \\\"item_id\\\": \\\"R6\\\",\\n      \\\"description\\\": \\\"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\\\",\\n      \\\"applies_to\\\": \\\"الزوج الأجنبي\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L110\\\"\\n    }\\n  ],\\n\\n  \\\"fee_reading\\\": {\\n    \\\"stamps_base\\\": \\\"4 طوابع مالية بقيمة 1000 ل.ل لكل طابع (المجموع الأساسي 4000 ل.ل)\\\",\\n    \\\"late_stamp\\\": \\\"طابع مالي إضافي إذا تجاوز تاريخ الزواج مهلة الشهر — المصدر يذكر الطابع الإضافي دون تحديد قيمته الصريحة في هذه الفئة\\\",\\n    \\\"processing_time\\\": \\\"يوم واحد\\\",\\n    \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L124-L125\\\",\\n    \\\"currency_caution\\\": \\\"القيم بالليرة اللبنانية كما وردت في المصدر؛ لا تاريخ نشر محدد للمستند ولا تاريخ سريان مؤكد — يُنصح بالتحقق من القيم الفعلية لدى الدائرة مباشرةً\\\"\\n  },\\n\\n  \\\"unknown_inputs\\\": [\\n    {\\n      \\\"input\\\": \\\"جنسية الزوجة\\\",\\n      \\\"impact\\\": \\\"تحدد جهة الإحالة للمطابقة ومسار إرسال النسخة المنفذة — انظر routing.csv\\\"\\n    },\\n    {\\n      \\\"input\\\": \\\"تاريخ عقد الزواج بالنسبة لتاريخ تقديم الطلب\\\",\\n      \\\"impact\\\": \\\"إذا تجاوز شهراً يُستوجب طابع إضافي — لم تُحدد قيمته صراحةً في نص هذه الفئة في المصدر\\\"\\n    },\\n    {\\n      \\\"input\\\": \\\"تاريخ نشر المستند وسريانه\\\",\\n      \\\"impact\\\": \\\"المستند لا يحمل تاريخ نشر أو تاريخ سريان مؤكداً؛ قيم الرسوم قد لا تعكس الوضع الراهن\\\"\\n    },\\n    {\\n      \\\"input\\\": \\\"هوية الطرف الموقّع على الوثيقة عند رغبة التسجيل دون حضور الزوجين\\\",\\n      \\\"impact\\\": \\\"المصدر يتيح التسجيل دون حضور الزوجين إذا وقّع رئيس المحكمة في الخانات المخصصة — لكن هذه الملاحظة وردت في سياق الزواج بين أجنبيين وليس حصراً في الفئة الحالية\\\",\\n      \\\"source\\\": \\\"LB-DGCS-FOREIGN-EVENTS#p1:L112\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"routing.csv\",\n    \"content\": \"condition,matching_authority,after_execution,evidence\\nجنسية الزوجة لبنانية,قلم النفوس المختص (فيما خص الزوجة اللبنانية),تُحال نسخة عن وثيقة الزواج المنفذة إلى قلم النفوس الذي تتبع له الزوجة اللبنانية لتنفيذها لديه,LB-DGCS-FOREIGN-EVENTS#p1:L121-L123\\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة عن وثيقة الزواج المنفذة إلى المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,LB-DGCS-FOREIGN-EVENTS#p1:L121-L123\\nجنسية الزوجة قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة عن وثيقة الزواج المنفذة إلى المديرية العامة للأمن العام,LB-DGCS-FOREIGN-EVENTS#p1:L122-L123\\nجنسية الزوجة أجنبية أخرى (غير لبنانية وغير فلسطينية لاجئة وغير قيد الدرس),لا إحالة داخلية للمطابقة مذكورة في هذه الفئة,تُحال نسخة عن وثيقة الزواج المنفذة إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:L122-L124\\nجميع الحالات — المسار العام,دائرة وقوعات الأجانب (استلام وتسجيل وتدقيق),تُسجَّل الوثيقة في سجل الوارد وتُدقق ثم تُنفَّذ بعد التثبت من صحة المعاملة,LB-DGCS-FOREIGN-EVENTS#p1:L120-L121\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة فئة تسجيل زواج حاصل في بيروت — الزوج أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\\n\\n## المصدر الوحيد المتاح\\n\\nجميع المعلومات أدناه مستقاة حصراً من:\\n**دائرة وقوعات الأجانب — آليات تقديم الطلبات**  \\nالمديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات  \\nرابط: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3  \\nمعرّف الوثيقة: `LB-DGCS-FOREIGN-EVENTS`  \\nتاريخ التقاط النسخة المحتجزة: 2026-11-06 UTC — لا يوجد تاريخ نشر رسمي مذكور في المستند.\\n\\n---\\n\\n## 1. الفئة المعنية بالضبط\\n\\nالعنوان الحرفي في المصدر [LB-DGCS-FOREIGN-EVENTS#p1:L103]:\\n\\n> \\\"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها\\\"\\n\\nهذه الفئة متمايزة عن فئة أخرى في الصفحة ذاتها تخص **الزوج السوري أو من الجنسية قيد الدرس** [LB-DGCS-FOREIGN-EVENTS#p1:L127]، ومتمايزة عن **فئة الوفاة والولادة** الواردة في المستند نفسه.\\n\\nالقيد الجغرافي صريح: **ضمن نطاق محافظة بيروت فقط**. إذا حصل الزواج خارج هذا النطاق تقدم المعاملة إلى الجهة المختصة في تلك المحافظة (مستنبط قياساً من ملاحظات الولادة والوفاة في المصدر [LB-DGCS-FOREIGN-EVENTS#p1:L35] [LB-DGCS-FOREIGN-EVENTS#p1:L55]).\\n\\n---\\n\\n## 2. المستندات المطلوبة كما يذكرها المصدر\\n\\n| # | المستند | الطرف | الإسناد |\\n|---|---------|--------|---------|\\n| R1 | وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج، موقعة من شاهدين، مصدقة من مختار المحلة | كلا الزوجين | [LB-DGCS-FOREIGN-EVENTS#p1:L105] |\\n| R2 | صورة عن جواز سفر ساري المفعول للزوج الأجنبي + صورة مصدقة عن شهادة ولادته **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيده | الزوج الأجنبي | [LB-DGCS-FOREIGN-EVENTS#p1:L106] |\\n| R3 | للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول + صورة مصدقة عن شهادة ولادتها **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها | الزوجة الأجنبية | [LB-DGCS-FOREIGN-EVENTS#p1:L107] |\\n| R4 | للزوجة السورية: بيان قيد سوري مصدق أصولاً | الزوجة السورية فقط | [LB-DGCS-FOREIGN-EVENTS#p1:L108] |\\n| R5 | صورة طبق الأصل عن وثيقة الزواج | كلا الزوجين | [LB-DGCS-FOREIGN-EVENTS#p1:L109] |\\n| R6 | تأشيرة دخول صالحة أو إقامة صالحة للأجنبي | الزوج الأجنبي | [LB-DGCS-FOREIGN-EVENTS#p1:L110] |\\n\\n**ملاحظة حول جنسية الزوجة:** المستند يُدرج R3 للزوجة الأجنبية، وR4 للزوجة السورية تحديداً. لا يُصدر المستند متطلباً إضافياً خاصاً للزوجة اللبنانية في قسم المستندات — مسار المطابقة الخاص بها يُحدد في آلية سير الملف (انظر القسم 3).\\n\\n---\\n\\n## 3. آلية سير الملف (الخطوات)\\n\\nالنص الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L120-L124]:\\n\\n> \\\"تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال.\\\"\\n\\n### الخطوات مرتبة:\\n1. **تنظيم الوثيقة** من قبل أحد الزوجين.\\n2. **التصديق** من السلطة الدينية التي عقد لديها الزواج.\\n3. **التوقيع** من شاهدين.\\n4. **التصديق** من مختار المحلة.\\n5. **التقديم** إلى دائرة وقوعات الأجانب مع كامل المستندات.\\n6. **التسجيل** في سجل الوارد والتدقيق.\\n7. **الإحالة للمطابقة** (تتوقف على جنسية الزوجة — انظر routing.csv).\\n8. **التنفيذ** وإحالة النسخة المنفذة إلى الجهات المختصة.\\n\\n**تنبيه:** الخطوتان 7 و8 مشروطتان بجنسية الزوجة. إذا لم تكن الزوجة لبنانية ولا فلسطينية لاجئة ولا من الجنسية قيد الدرس، لم يذكر المصدر إحالة داخلية للمطابقة — تُحال النسخة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين.\\n\\n### ملاحظة التسجيل دون حضور الزوجين [LB-DGCS-FOREIGN-EVENTS#p1:L112]:\\n\\n> \\\"يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه.\\\"\\n\\nهذه الملاحظة وردت في سياق زواج أجنبيين؛ تطبيقها على الفئة الحالية (أجنبي + امرأة مهما كانت جنسيتها) لا يُستنتج بصورة قاطعة من النص.\\n\\n---\\n\\n## 4. الرسوم كما يذكرها المصدر\\n\\nنص المصدر الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L124-L125]:\\n\\n> \\\"4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر.\\\"\\n\\n- **الرسم الأساسي:** 4 طوابع مالية × 1000 ل.ل = 4000 ل.ل إجمالاً.\\n- **رسم التأخير:** طابع مالي إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. المصدر لا يذكر قيمة هذا الطابع الإضافي صراحةً في هذه الفئة بالذات (خلافاً لفئة الوفاة التي تذكر مبالغ محددة [LB-DGCS-FOREIGN-EVENTS#p1:L44-L45]).\\n- **مدة الإنجاز:** يوم واحد [LB-DGCS-FOREIGN-EVENTS#p1:L124].\\n- **تحذير:** القيم بالليرة اللبنانية كما وردت في المستند المحتجز. لا يوجد تاريخ نشر أو سريان مؤكد في المستند؛ لا يُفترض أن هذه القيم حالية.\\n\\n---\\n\\n## 5. تمييز تسجيل الزواج عن الحصول على نسخة منه\\n\\nهذه الحزمة تعالج **تسجيل** واقعة الزواج فقط. المصدر يذكر إجراءً مختلفاً للحصول على نسخة أو صورة طبق الأصل:\\n\\n[LB-DGCS-FOREIGN-EVENTS#p1:L113]:\\n> \\\"للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من لبنانية في بيروت يتوجب الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب في وزارة الداخلية.\\\"\\n\\n[LB-DGCS-FOREIGN-EVENTS#p1:L114]:\\n> \\\"للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان.\\\"\\n\\nالإجراءان السابقان **ليسا جزءاً** من حزمة تسجيل الزواج الأولية.\\n\\n---\\n\\n## 6. حدود التطبيق وما لا تكفي الأدلة لتحديده\\n\\n1. **جنسية الزوجة غير محددة في هذه الدراسة:** حكمها على المستندات المطلوبة (R3 مقابل R4 مقابل لا شيء إضافي) وعلى مسار الإحالة يختلف — يرجع routing.csv للتفاصيل.\\n2. **قيمة الطابع الإضافي عند التأخير:** المصدر يذكر وجوده دون تحديد قيمته في هذه الفئة بالذات.\\n3. **تاريخ نشر المستند وسريان الرسوم:** غير محدد في المستند.\\n4. **شرط التأشيرة أو الإقامة للزوجة الأجنبية:** المصدر في هذه الفئة يذكر التأشيرة أو الإقامة للزوج الأجنبي [L110]؛ لا يوضح إن كان الشرط ذاته يسري على الزوجة الأجنبية في هذه الفئة.\\n5. **محتوى بند \\\"الأوراق المطلوبة\\\" ضمن قسم النسخة [L115-L116]:** يتعلق بطلب استخراج نسخة لا بالتسجيل، ولذا أُقصي من هذه الحزمة.\\n\\n---\\n\\n## 7. جهة الاتصال المذكورة في المصدر\\n\\n[LB-DGCS-FOREIGN-EVENTS#p1:L146-L149]:\\n- وزارة الداخلية والبلديات — المديرية العامة للأحوال الشخصية\\n- الحمراء - الصنائع\\n- هاتف: 01 741 890 | 01 340 230 | 01 741 883\\n- فاكس: 01 741 891\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_28HyDmnemnD5sRMmw8Sdj2",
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
          "toolUseId": "tooluse_28HyDmnemnD5sRMmw8Sdj2",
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25446,
    "output_tokens": 5648,
    "total_tokens": 31094,
    "provider_total_tokens": 31094,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18338,
    "cache_write_input_tokens": 7107
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.771766829999706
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
              "request_id": "marriage-beirut-foreign-groom-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "packet.json",
                  "content": "{\n  \"scope\": {\n    \"event_type\": \"تسجيل زواج حاصل في بيروت\",\n    \"category\": \"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\",\n    \"source_heading_line\": \"LB-DGCS-FOREIGN-EVENTS#p1:L103\",\n    \"registering_authority\": \"دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات\",\n    \"geographic_constraint\": \"ضمن نطاق محافظة بيروت فقط\",\n    \"note_on_wife_nationality\": \"الفئة تشمل جميع جنسيات الزوجة؛ جنسيتها تحدد مسار الإحالة — انظر routing.csv\"\n  },\n  \"requirements\": [\n    {\n      \"item_id\": \"R1\",\n      \"description\": \"وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة\",\n      \"applies_to\": \"الزوجان\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L105\"\n    },\n    {\n      \"item_id\": \"R2\",\n      \"description\": \"صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده\",\n      \"applies_to\": \"الزوج الأجنبي\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L106\"\n    },\n    {\n      \"item_id\": \"R3\",\n      \"description\": \"للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\",\n      \"applies_to\": \"الزوجة الأجنبية فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L107\"\n    },\n    {\n      \"item_id\": \"R4\",\n      \"description\": \"للزوجة السورية: بيان قيد سوري مصدق أصولاً\",\n      \"applies_to\": \"الزوجة السورية فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L108\"\n    },\n    {\n      \"item_id\": \"R5\",\n      \"description\": \"صورة طبق الأصل عن وثيقة الزواج\",\n      \"applies_to\": \"الزوجان\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L109\"\n    },\n    {\n      \"item_id\": \"R6\",\n      \"description\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"applies_to\": \"الزوج الأجنبي\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L110\"\n    }\n  ],\n  \"fee_reading\": {\n    \"stamps_base\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\",\n    \"late_stamp\": \"طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر — القيمة غير مذكورة صراحة في هذه الفئة\",\n    \"processing_time\": \"يوم واحد\",\n    \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L124-L125\",\n    \"currency_caution\": \"القيم بالليرة اللبنانية كما وردت في المصدر؛ لا تاريخ نشر محدد للمستند\"\n  },\n  \"unknown_inputs\": [\n    {\n      \"input\": \"جنسية الزوجة\",\n      \"impact\": \"تحدد جهة الإحالة للمطابقة ومسار إرسال النسخة المنفذة\"\n    },\n    {\n      \"input\": \"الفترة بين تاريخ الزواج وتاريخ تقديم الطلب\",\n      \"impact\": \"إذا تجاوزت شهراً يستوجب طابعاً إضافياً لم تُحدد قيمته صراحة في هذه الفئة\"\n    },\n    {\n      \"input\": \"تاريخ نشر المستند وسريانه\",\n      \"impact\": \"المستند لا يحمل تاريخ نشر أو سريان؛ قيم الرسوم قد لا تعكس الوضع الراهن\"\n    },\n    {\n      \"input\": \"تطبيق ملاحظة التسجيل دون حضور الزوجين على هذه الفئة\",\n      \"impact\": \"الملاحظة L112 وردت في سياق أجنبيين اثنين؛ تطبيقها على هذه الفئة غير قاطع\"\n    }\n  ]\n}"
                },
                {
                  "name": "routing.csv",
                  "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس المختص,تحال نسخة الوثيقة المنفذة الى قلم النفوس الذي تتبع له الزوجة اللبنانية,LB-DGCS-FOREIGN-EVENTS#p1:L121-L123\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لادارة شؤون اللاجئين الفلسطينيين,تحال نسخة الوثيقة المنفذة الى المديرية العامة لادارة شؤون اللاجئين الفلسطينيين,LB-DGCS-FOREIGN-EVENTS#p1:L121-L123\nجنسية الزوجة قيد الدرس,المديرية العامة للامن العام,تحال نسخة الوثيقة المنفذة الى المديرية العامة للامن العام,LB-DGCS-FOREIGN-EVENTS#p1:L122-L123\nجنسية الزوجة اجنبية اخرى,لا احالة داخلية مذكورة في هذه الفئة,تحال نسخة الوثيقة المنفذة الى السلطات الاجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:L122-L124\nالمسار العام لجميع الحالات,دائرة وقوعات الاجانب (استلام وتسجيل وتدقيق),تسجل الوثيقة في سجل الوارد وتدقق ثم تنفذ بعد التثبت من صحة المعاملة,LB-DGCS-FOREIGN-EVENTS#p1:L120-L121"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة: تسجيل زواج حاصل في بيروت — الزوج أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\n\n## المصدر\n\n**دائرة وقوعات الأجانب — آليات تقديم الطلبات**  \nالمديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات  \nhttps://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3  \nمعرف الوثيقة: `LB-DGCS-FOREIGN-EVENTS`  \nتاريخ التقاط النسخة: 2026-11-06 UTC. لا يوجد تاريخ نشر أو سريان مؤكد في المستند.\n\n---\n\n## 1. تعريف الفئة\n\nالعنوان الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L103]:\n\n> \"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها\"\n\nهذه الفئة متمايزة عن الفئة المجاورة التي تخص الزوج السوري أو من الجنسية قيد الدرس [LB-DGCS-FOREIGN-EVENTS#p1:L127]. القيد الجغرافي: **نطاق محافظة بيروت فقط**.\n\n---\n\n## 2. المستندات المطلوبة\n\n**R1** — وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج، موقعة من شاهدين، مصدقة من مختار المحلة [LB-DGCS-FOREIGN-EVENTS#p1:L105].\n\n**R2** — صورة عن جواز سفر ساري المفعول للزوج الأجنبي **مع** صورة مصدقة عن شهادة ولادته **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيده [LB-DGCS-FOREIGN-EVENTS#p1:L106].\n\n**R3** (للزوجة الأجنبية) — صورة عن جواز سفر ساري المفعول **مع** صورة مصدقة عن شهادة ولادتها **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها [LB-DGCS-FOREIGN-EVENTS#p1:L107].\n\n**R4** (للزوجة السورية تحديداً) — بيان قيد سوري مصدق أصولاً [LB-DGCS-FOREIGN-EVENTS#p1:L108].\n\n**R5** — صورة طبق الأصل عن وثيقة الزواج [LB-DGCS-FOREIGN-EVENTS#p1:L109].\n\n**R6** — تأشيرة دخول صالحة أو إقامة صالحة للأجنبي [LB-DGCS-FOREIGN-EVENTS#p1:L110].\n\n> R3 وR4 متبادلان حسب جنسية الزوجة؛ بعض حالات جنسية الزوجة (كاللبنانية) لا تستدعي بنداً إضافياً في قسم المستندات لكنها تؤثر في مسار الإحالة (القسم 3).\n\n---\n\n## 3. آلية سير الملف والخطوات\n\nنص المصدر [LB-DGCS-FOREIGN-EVENTS#p1:L120-L124]:\n\n> \"تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال.\"\n\nالخطوات:\n1. تنظيم وثيقة الزواج من قبل أحد الزوجين.\n2. تصديقها من السلطة الدينية التي عقد لديها الزواج.\n3. توقيعها من شاهدين.\n4. تصديقها من مختار المحلة.\n5. تقديمها مع المستندات إلى دائرة وقوعات الأجانب.\n6. التسجيل في سجل الوارد والتدقيق.\n7. الإحالة للمطابقة (مشروطة بجنسية الزوجة — انظر routing.csv).\n8. التنفيذ وإحالة النسخة المنفذة إلى الجهات المختصة.\n\n**ملاحظة التسجيل دون حضور الزوجين** [LB-DGCS-FOREIGN-EVENTS#p1:L112]:\n> \"يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه.\"\n\nهذه الملاحظة وردت في القسم المشترك لهذه الفئة لكن سياقها يشير إلى «زواج أجنبيين»؛ تطبيقها على فئة زوج أجنبي وزوجة لبنانية لا يُستنتج بصورة قاطعة من النص.\n\n---\n\n## 4. الرسوم\n\nنص المصدر الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L124-L125]:\n\n> \"4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر.\"\n\n- الرسم الأساسي: 4 × 1000 ل.ل = 4000 ل.ل.\n- رسم التأخير: طابع إضافي عند تجاوز مهلة الشهر. القيمة غير مذكورة صراحة في نص هذه الفئة.\n- مدة الإنجاز: يوم واحد [LB-DGCS-FOREIGN-EVENTS#p1:L124].\n- **تحذير:** لا تاريخ نشر أو سريان مؤكد. لا تفترض هذه القيم ثابتة دون التحقق المباشر من الدائرة.\n\n---\n\n## 5. تمييز التسجيل عن استخراج نسخة\n\nهذه الحزمة تعالج **تسجيل** الواقعة فقط. المصدر يذكر مسارين مختلفين للحصول على نسخة:\n\n- للزواج المنعقد في بيروت بين أجنبي ولبنانية [LB-DGCS-FOREIGN-EVENTS#p1:L113]: الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب.\n- للزواج من الخارج [LB-DGCS-FOREIGN-EVENTS#p1:L114]: الاتصال بالسفارة اللبنانية في بلد الإقامة أو البعثة الدبلوماسية.\n\nالإجراءان السابقان **خارج نطاق** هذه الحزمة.\n\n---\n\n## 6. حدود التطبيق وما لا تكفي الأدلة لتحديده\n\n1. **جنسية الزوجة:** غير محددة في هذه الدراسة وتؤثر في R3/R4 والإحالة.\n2. **قيمة طابع التأخير:** غير مذكورة صراحة في هذه الفئة.\n3. **تاريخ نشر المستند:** مجهول؛ قيم الرسوم قد تكون قديمة.\n4. **شرط التأشيرة للزوجة الأجنبية:** المصدر يذكره للزوج فقط [L110] في قسم المستندات؛ لا نص صريح بشأن الزوجة الأجنبية في هذه الفئة.\n\n---\n\n## 7. جهة الاتصال\n\n[LB-DGCS-FOREIGN-EVENTS#p1:L146-L149]  \nوزارة الداخلية والبلديات — المديرية العامة للأحوال الشخصية، الحمراء - الصنائع  \nهاتف: 01 741 890 | 01 340 230 | 01 741 883  \nفاكس: 01 741 891\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ItttjKzisTyfK7aBfYUYHO",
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
        "inputTokens": 7107,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18338,
    "cacheReadInputTokens": 18338,
    "cacheWriteInputTokenCount": 7107,
    "cacheWriteInputTokens": 7107,
    "inputTokens": 1,
    "outputTokens": 5648,
    "serverToolUsage": {},
    "totalTokens": 31094
  },
  "metrics": {
    "latencyMs": 44229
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
            "request_id": "marriage-beirut-foreign-groom-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "packet.json",
                "content": "{\n  \"scope\": {\n    \"event_type\": \"تسجيل زواج حاصل في بيروت\",\n    \"category\": \"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\",\n    \"source_heading_line\": \"LB-DGCS-FOREIGN-EVENTS#p1:L103\",\n    \"registering_authority\": \"دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات\",\n    \"geographic_constraint\": \"ضمن نطاق محافظة بيروت فقط\",\n    \"note_on_wife_nationality\": \"الفئة تشمل جميع جنسيات الزوجة؛ جنسيتها تحدد مسار الإحالة — انظر routing.csv\"\n  },\n  \"requirements\": [\n    {\n      \"item_id\": \"R1\",\n      \"description\": \"وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة\",\n      \"applies_to\": \"الزوجان\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L105\"\n    },\n    {\n      \"item_id\": \"R2\",\n      \"description\": \"صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده\",\n      \"applies_to\": \"الزوج الأجنبي\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L106\"\n    },\n    {\n      \"item_id\": \"R3\",\n      \"description\": \"للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\",\n      \"applies_to\": \"الزوجة الأجنبية فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L107\"\n    },\n    {\n      \"item_id\": \"R4\",\n      \"description\": \"للزوجة السورية: بيان قيد سوري مصدق أصولاً\",\n      \"applies_to\": \"الزوجة السورية فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L108\"\n    },\n    {\n      \"item_id\": \"R5\",\n      \"description\": \"صورة طبق الأصل عن وثيقة الزواج\",\n      \"applies_to\": \"الزوجان\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L109\"\n    },\n    {\n      \"item_id\": \"R6\",\n      \"description\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"applies_to\": \"الزوج الأجنبي\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L110\"\n    }\n  ],\n  \"fee_reading\": {\n    \"stamps_base\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\",\n    \"late_stamp\": \"طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر — القيمة غير مذكورة صراحة في هذه الفئة\",\n    \"processing_time\": \"يوم واحد\",\n    \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L124-L125\",\n    \"currency_caution\": \"القيم بالليرة اللبنانية كما وردت في المصدر؛ لا تاريخ نشر محدد للمستند\"\n  },\n  \"unknown_inputs\": [\n    {\n      \"input\": \"جنسية الزوجة\",\n      \"impact\": \"تحدد جهة الإحالة للمطابقة ومسار إرسال النسخة المنفذة\"\n    },\n    {\n      \"input\": \"الفترة بين تاريخ الزواج وتاريخ تقديم الطلب\",\n      \"impact\": \"إذا تجاوزت شهراً يستوجب طابعاً إضافياً لم تُحدد قيمته صراحة في هذه الفئة\"\n    },\n    {\n      \"input\": \"تاريخ نشر المستند وسريانه\",\n      \"impact\": \"المستند لا يحمل تاريخ نشر أو سريان؛ قيم الرسوم قد لا تعكس الوضع الراهن\"\n    },\n    {\n      \"input\": \"تطبيق ملاحظة التسجيل دون حضور الزوجين على هذه الفئة\",\n      \"impact\": \"الملاحظة L112 وردت في سياق أجنبيين اثنين؛ تطبيقها على هذه الفئة غير قاطع\"\n    }\n  ]\n}"
              },
              {
                "name": "routing.csv",
                "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس المختص,تحال نسخة الوثيقة المنفذة الى قلم النفوس الذي تتبع له الزوجة اللبنانية,LB-DGCS-FOREIGN-EVENTS#p1:L121-L123\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لادارة شؤون اللاجئين الفلسطينيين,تحال نسخة الوثيقة المنفذة الى المديرية العامة لادارة شؤون اللاجئين الفلسطينيين,LB-DGCS-FOREIGN-EVENTS#p1:L121-L123\nجنسية الزوجة قيد الدرس,المديرية العامة للامن العام,تحال نسخة الوثيقة المنفذة الى المديرية العامة للامن العام,LB-DGCS-FOREIGN-EVENTS#p1:L122-L123\nجنسية الزوجة اجنبية اخرى,لا احالة داخلية مذكورة في هذه الفئة,تحال نسخة الوثيقة المنفذة الى السلطات الاجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:L122-L124\nالمسار العام لجميع الحالات,دائرة وقوعات الاجانب (استلام وتسجيل وتدقيق),تسجل الوثيقة في سجل الوارد وتدقق ثم تنفذ بعد التثبت من صحة المعاملة,LB-DGCS-FOREIGN-EVENTS#p1:L120-L121"
              },
              {
                "name": "review.md",
                "content": "# مراجعة: تسجيل زواج حاصل في بيروت — الزوج أجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس\n\n## المصدر\n\n**دائرة وقوعات الأجانب — آليات تقديم الطلبات**  \nالمديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات  \nhttps://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3  \nمعرف الوثيقة: `LB-DGCS-FOREIGN-EVENTS`  \nتاريخ التقاط النسخة: 2026-11-06 UTC. لا يوجد تاريخ نشر أو سريان مؤكد في المستند.\n\n---\n\n## 1. تعريف الفئة\n\nالعنوان الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L103]:\n\n> \"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها\"\n\nهذه الفئة متمايزة عن الفئة المجاورة التي تخص الزوج السوري أو من الجنسية قيد الدرس [LB-DGCS-FOREIGN-EVENTS#p1:L127]. القيد الجغرافي: **نطاق محافظة بيروت فقط**.\n\n---\n\n## 2. المستندات المطلوبة\n\n**R1** — وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج، موقعة من شاهدين، مصدقة من مختار المحلة [LB-DGCS-FOREIGN-EVENTS#p1:L105].\n\n**R2** — صورة عن جواز سفر ساري المفعول للزوج الأجنبي **مع** صورة مصدقة عن شهادة ولادته **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيده [LB-DGCS-FOREIGN-EVENTS#p1:L106].\n\n**R3** (للزوجة الأجنبية) — صورة عن جواز سفر ساري المفعول **مع** صورة مصدقة عن شهادة ولادتها **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها [LB-DGCS-FOREIGN-EVENTS#p1:L107].\n\n**R4** (للزوجة السورية تحديداً) — بيان قيد سوري مصدق أصولاً [LB-DGCS-FOREIGN-EVENTS#p1:L108].\n\n**R5** — صورة طبق الأصل عن وثيقة الزواج [LB-DGCS-FOREIGN-EVENTS#p1:L109].\n\n**R6** — تأشيرة دخول صالحة أو إقامة صالحة للأجنبي [LB-DGCS-FOREIGN-EVENTS#p1:L110].\n\n> R3 وR4 متبادلان حسب جنسية الزوجة؛ بعض حالات جنسية الزوجة (كاللبنانية) لا تستدعي بنداً إضافياً في قسم المستندات لكنها تؤثر في مسار الإحالة (القسم 3).\n\n---\n\n## 3. آلية سير الملف والخطوات\n\nنص المصدر [LB-DGCS-FOREIGN-EVENTS#p1:L120-L124]:\n\n> \"تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال.\"\n\nالخطوات:\n1. تنظيم وثيقة الزواج من قبل أحد الزوجين.\n2. تصديقها من السلطة الدينية التي عقد لديها الزواج.\n3. توقيعها من شاهدين.\n4. تصديقها من مختار المحلة.\n5. تقديمها مع المستندات إلى دائرة وقوعات الأجانب.\n6. التسجيل في سجل الوارد والتدقيق.\n7. الإحالة للمطابقة (مشروطة بجنسية الزوجة — انظر routing.csv).\n8. التنفيذ وإحالة النسخة المنفذة إلى الجهات المختصة.\n\n**ملاحظة التسجيل دون حضور الزوجين** [LB-DGCS-FOREIGN-EVENTS#p1:L112]:\n> \"يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه.\"\n\nهذه الملاحظة وردت في القسم المشترك لهذه الفئة لكن سياقها يشير إلى «زواج أجنبيين»؛ تطبيقها على فئة زوج أجنبي وزوجة لبنانية لا يُستنتج بصورة قاطعة من النص.\n\n---\n\n## 4. الرسوم\n\nنص المصدر الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L124-L125]:\n\n> \"4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر.\"\n\n- الرسم الأساسي: 4 × 1000 ل.ل = 4000 ل.ل.\n- رسم التأخير: طابع إضافي عند تجاوز مهلة الشهر. القيمة غير مذكورة صراحة في نص هذه الفئة.\n- مدة الإنجاز: يوم واحد [LB-DGCS-FOREIGN-EVENTS#p1:L124].\n- **تحذير:** لا تاريخ نشر أو سريان مؤكد. لا تفترض هذه القيم ثابتة دون التحقق المباشر من الدائرة.\n\n---\n\n## 5. تمييز التسجيل عن استخراج نسخة\n\nهذه الحزمة تعالج **تسجيل** الواقعة فقط. المصدر يذكر مسارين مختلفين للحصول على نسخة:\n\n- للزواج المنعقد في بيروت بين أجنبي ولبنانية [LB-DGCS-FOREIGN-EVENTS#p1:L113]: الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب.\n- للزواج من الخارج [LB-DGCS-FOREIGN-EVENTS#p1:L114]: الاتصال بالسفارة اللبنانية في بلد الإقامة أو البعثة الدبلوماسية.\n\nالإجراءان السابقان **خارج نطاق** هذه الحزمة.\n\n---\n\n## 6. حدود التطبيق وما لا تكفي الأدلة لتحديده\n\n1. **جنسية الزوجة:** غير محددة في هذه الدراسة وتؤثر في R3/R4 والإحالة.\n2. **قيمة طابع التأخير:** غير مذكورة صراحة في هذه الفئة.\n3. **تاريخ نشر المستند:** مجهول؛ قيم الرسوم قد تكون قديمة.\n4. **شرط التأشيرة للزوجة الأجنبية:** المصدر يذكره للزوج فقط [L110] في قسم المستندات؛ لا نص صريح بشأن الزوجة الأجنبية في هذه الفئة.\n\n---\n\n## 7. جهة الاتصال\n\n[LB-DGCS-FOREIGN-EVENTS#p1:L146-L149]  \nوزارة الداخلية والبلديات — المديرية العامة للأحوال الشخصية، الحمراء - الصنائع  \nهاتف: 01 741 890 | 01 340 230 | 01 741 883  \nفاكس: 01 741 891\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ItttjKzisTyfK7aBfYUYHO",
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
          "toolUseId": "tooluse_ItttjKzisTyfK7aBfYUYHO",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/packet.json",
                    "sha256": "9247fb266cb137e225ed06e4bd2a9b9611943bb3da5df245288b113a1672d857",
                    "bytes": 4104
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "2deee8fc3c72ba8418cc80b9b94118bf48be15a0f46ab09ae4949cb45d93367a",
                    "bytes": 7873
                  },
                  {
                    "path": "bundle/revision-1/routing.csv",
                    "sha256": "14f6d2de3f52a4db926f33b80ea39056374caa6404c4f4549d8cb02bf1d867ae",
                    "bytes": 1465
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "غيّر فئة الزوج في الحزمة إلى سوري أو من الجنسية قيد الدرس، مع بقاء الزواج حاصلاً في بيروت. حدّث المستندات ومسارات المطابقة والمدة التي تتغير، وأبقِ unknown_inputs كما هي؛ لا توجد بيانات زوجين أو تواريخ جديدة."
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
    "input_tokens": 47668,
    "output_tokens": 97,
    "total_tokens": 47765,
    "provider_total_tokens": 47765,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 25445,
    "cache_write_input_tokens": 22220
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.272630808000031
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أقرأ الملفات الحالية أولاً ثم الفئة المقابلة في المصدر."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/packet.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_0uTGsjBro2540GnL1FSn6I",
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
        "inputTokens": 22220,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25445,
    "cacheReadInputTokens": 25445,
    "cacheWriteInputTokenCount": 22220,
    "cacheWriteInputTokens": 22220,
    "inputTokens": 3,
    "outputTokens": 97,
    "serverToolUsage": {},
    "totalTokens": 47765
  },
  "metrics": {
    "latencyMs": 1771
  }
}
```

### Model text, verbatim

أقرأ الملفات الحالية أولاً ثم الفئة المقابلة في المصدر.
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
        "text": "أقرأ الملفات الحالية أولاً ثم الفئة المقابلة في المصدر."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/packet.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_0uTGsjBro2540GnL1FSn6I",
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
          "toolUseId": "tooluse_0uTGsjBro2540GnL1FSn6I",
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
                        "path": "bundle/revision-1/packet.json",
                        "sha256": "9247fb266cb137e225ed06e4bd2a9b9611943bb3da5df245288b113a1672d857",
                        "bytes": 4104
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "2deee8fc3c72ba8418cc80b9b94118bf48be15a0f46ab09ae4949cb45d93367a",
                        "bytes": 7873
                      },
                      {
                        "path": "bundle/revision-1/routing.csv",
                        "sha256": "14f6d2de3f52a4db926f33b80ea39056374caa6404c4f4549d8cb02bf1d867ae",
                        "bytes": 1465
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/packet.json",
                "content": "{\n  \"scope\": {\n    \"event_type\": \"تسجيل زواج حاصل في بيروت\",\n    \"category\": \"زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\",\n    \"source_heading_line\": \"LB-DGCS-FOREIGN-EVENTS#p1:L103\",\n    \"registering_authority\": \"دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات\",\n    \"geographic_constraint\": \"ضمن نطاق محافظة بيروت فقط\",\n    \"note_on_wife_nationality\": \"الفئة تشمل جميع جنسيات الزوجة؛ جنسيتها تحدد مسار الإحالة — انظر routing.csv\"\n  },\n  \"requirements\": [\n    {\n      \"item_id\": \"R1\",\n      \"description\": \"وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة\",\n      \"applies_to\": \"الزوجان\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L105\"\n    },\n    {\n      \"item_id\": \"R2\",\n      \"description\": \"صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده\",\n      \"applies_to\": \"الزوج الأجنبي\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L106\"\n    },\n    {\n      \"item_id\": \"R3\",\n      \"description\": \"للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\",\n      \"applies_to\": \"الزوجة الأجنبية فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L107\"\n    },\n    {\n      \"item_id\": \"R4\",\n      \"description\": \"للزوجة السورية: بيان قيد سوري مصدق أصولاً\",\n      \"applies_to\": \"الزوجة السورية فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L108\"\n    },\n    {\n      \"item_id\": \"R5\",\n      \"description\": \"صورة طبق الأصل عن وثيقة الزواج\",\n      \"applies_to\": \"الزوجان\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L109\"\n    },\n    {\n      \"item_id\": \"R6\",\n      \"description\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"applies_to\": \"الزوج الأجنبي\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L110\"\n    }\n  ],\n  \"fee_reading\": {\n    \"stamps_base\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\",\n    \"late_stamp\": \"طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر — القيمة غير مذكورة صراحة في هذه الفئة\",\n    \"processing_time\": \"يوم واحد\",\n    \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L124-L125\",\n    \"currency_caution\": \"القيم بالليرة اللبنانية كما وردت في المصدر؛ لا تاريخ نشر محدد للمستند\"\n  },\n  \"unknown_inputs\": [\n    {\n      \"input\": \"جنسية الزوجة\",\n      \"impact\": \"تحدد جهة الإحالة للمطابقة ومسار إرسال النسخة المنفذة\"\n    },\n    {\n      \"input\": \"الفترة بين تاريخ الزواج وتاريخ تقديم الطلب\",\n      \"impact\": \"إذا تجاوزت شهراً يستوجب طابعاً إضافياً لم تُحدد قيمته صراحة في هذه الفئة\"\n    },\n    {\n      \"input\": \"تاريخ نشر المستند وسريانه\",\n      \"impact\": \"المستند لا يحمل تاريخ نشر أو سريان؛ قيم الرسوم قد لا تعكس الوضع الراهن\"\n    },\n    {\n      \"input\": \"تطبيق ملاحظة التسجيل دون حضور الزوجين على هذه الفئة\",\n      \"impact\": \"الملاحظة L112 وردت في سياق أجنبيين اثنين؛ تطبيقها على هذه الفئة غير قاطع\"\n    }\n  ]\n}"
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
    "input_tokens": 49725,
    "output_tokens": 155,
    "total_tokens": 49880,
    "provider_total_tokens": 49880,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47665,
    "cache_write_input_tokens": 2059
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.259129584999755
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ الفئة الجديدة في المصدر بدقة (L127–L144):"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "LB-DGCS-FOREIGN-EVENTS",
              "page": 1,
              "start_line": 127,
              "max_lines": 34
            },
            "name": "read_document",
            "toolUseId": "tooluse_V9HAVgCvbeaP4LWMKRvuoe",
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
        "inputTokens": 2059,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47665,
    "cacheReadInputTokens": 47665,
    "cacheWriteInputTokenCount": 2059,
    "cacheWriteInputTokens": 2059,
    "inputTokens": 1,
    "outputTokens": 155,
    "serverToolUsage": {},
    "totalTokens": 49880
  },
  "metrics": {
    "latencyMs": 1720
  }
}
```

### Model text, verbatim

الآن أقرأ الفئة الجديدة في المصدر بدقة (L127–L144):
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
        "text": "الآن أقرأ الفئة الجديدة في المصدر بدقة (L127–L144):"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "LB-DGCS-FOREIGN-EVENTS",
            "page": 1,
            "start_line": 127,
            "max_lines": 34
          },
          "name": "read_document",
          "toolUseId": "tooluse_V9HAVgCvbeaP4LWMKRvuoe",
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
          "toolUseId": "tooluse_V9HAVgCvbeaP4LWMKRvuoe",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-DGCS-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات تقديم الطلبات",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T13:58:49.933196+00:00",
                  "sha256": "888bebaec84468528d8dccaf37ba785542531f5838ea9d761e5cbe211af0fe26",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 127,
                "end_line": 160,
                "next_line": null,
                "lines": [
                  {
                    "line": 127,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 128,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 129,
                    "text": "بيان قيد افرادي للزوج السوري او من الجنسية قيد الدرس."
                  },
                  {
                    "line": 130,
                    "text": "صورة عن جواز سفر ساري المفعول للزوجة الأجنبية مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 131,
                    "text": "بيان قيد افرادي مصدق اصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس."
                  },
                  {
                    "line": 132,
                    "text": "صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس."
                  },
                  {
                    "line": 133,
                    "text": "صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية."
                  },
                  {
                    "line": 134,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 135,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 136,
                    "text": "<table>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد"
                  },
                  {
                    "line": 139,
                    "text": "وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون"
                  },
                  {
                    "line": 140,
                    "text": "اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها"
                  },
                  {
                    "line": 141,
                    "text": "إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى"
                  },
                  {
                    "line": 142,
                    "text": "السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة"
                  },
                  {
                    "line": 143,
                    "text": "1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "</table>"
                  },
                  {
                    "line": 145,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 146,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 147,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 148,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 149,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 150,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 151,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 152,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 153,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 154,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 155,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 156,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 157,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 158,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 159,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 160,
                    "text": "كل الحقوق محفوظة."
                  }
                ],
                "extraction_method": "complete_html_body",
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51914,
    "output_tokens": 6515,
    "total_tokens": 58429,
    "provider_total_tokens": 58429,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 49724,
    "cache_write_input_tokens": 2189
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 49.38700835100008
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت الفئة الجديدة كاملاً. الآن أحفظ المراجعة 2:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "marriage-beirut-syrian-qd-groom-v2",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "packet.json",
                  "content": "{\n  \"scope\": {\n    \"event_type\": \"تسجيل زواج حاصل في بيروت\",\n    \"category\": \"زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\",\n    \"source_heading_line\": \"LB-DGCS-FOREIGN-EVENTS#p1:L127\",\n    \"registering_authority\": \"دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات\",\n    \"geographic_constraint\": \"ضمن نطاق محافظة بيروت فقط\",\n    \"note_on_wife_nationality\": \"الفئة تشمل جميع جنسيات الزوجة؛ جنسيتها تحدد مسار الإحالة — انظر routing.csv\"\n  },\n\n  \"requirements\": [\n    {\n      \"item_id\": \"R1\",\n      \"description\": \"وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج، موقعة من شاهدين، مصدقة من مختار المحلة\",\n      \"applies_to\": \"الزوجان\",\n      \"note\": \"مستنبط من آلية سير الملف — الخطوة الأولى\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L138\"\n    },\n    {\n      \"item_id\": \"R2\",\n      \"description\": \"بيان قيد فردي للزوج السوري أو من الجنسية قيد الدرس\",\n      \"applies_to\": \"الزوج السوري أو من الجنسية قيد الدرس\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L129\"\n    },\n    {\n      \"item_id\": \"R3\",\n      \"description\": \"للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\",\n      \"applies_to\": \"الزوجة الأجنبية\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L130\"\n    },\n    {\n      \"item_id\": \"R4\",\n      \"description\": \"بيان قيد فردي مصدق أصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس\",\n      \"applies_to\": \"الزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L131\"\n    },\n    {\n      \"item_id\": \"R5\",\n      \"description\": \"صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس\",\n      \"applies_to\": \"الزوجة من الجنسية قيد الدرس فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L132\"\n    },\n    {\n      \"item_id\": \"R6\",\n      \"description\": \"صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية\",\n      \"applies_to\": \"الزوجة الفلسطينية فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L133\"\n    },\n    {\n      \"item_id\": \"R7\",\n      \"description\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"applies_to\": \"الزوج\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L134\"\n    }\n  ],\n\n  \"fee_reading\": {\n    \"stamps_base\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\",\n    \"late_stamp\": \"طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر — القيمة غير مذكورة صراحة في هذه الفئة\",\n    \"processing_time\": \"يوم واحد أو فور ورود المعاملة من المطابقة\",\n    \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L142-L143\",\n    \"currency_caution\": \"القيم بالليرة اللبنانية كما وردت في المصدر؛ لا تاريخ نشر محدد للمستند\"\n  },\n\n  \"unknown_inputs\": [\n    {\n      \"input\": \"جنسية الزوجة\",\n      \"impact\": \"تحدد جهة الإحالة للمطابقة ومسار إرسال النسخة المنفذة\"\n    },\n    {\n      \"input\": \"الفترة بين تاريخ الزواج وتاريخ تقديم الطلب\",\n      \"impact\": \"إذا تجاوزت شهراً يستوجب طابعاً إضافياً لم تُحدد قيمته صراحة في هذه الفئة\"\n    },\n    {\n      \"input\": \"تاريخ نشر المستند وسريانه\",\n      \"impact\": \"المستند لا يحمل تاريخ نشر أو سريان؛ قيم الرسوم قد لا تعكس الوضع الراهن\"\n    },\n    {\n      \"input\": \"تطبيق ملاحظة التسجيل دون حضور الزوجين على هذه الفئة\",\n      \"impact\": \"الملاحظة L112 وردت في سياق أجنبيين اثنين؛ تطبيقها على هذه الفئة غير قاطع\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "routing.csv",
                  "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس اللبناني المختص,تُحال نسخة الوثيقة المنفذة إلى قلم النفوس الذي تتبع له الزوجة اللبنانية,LB-DGCS-FOREIGN-EVENTS#p1:L139-L141\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة الوثيقة المنفذة إلى المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,LB-DGCS-FOREIGN-EVENTS#p1:L139-L141\nالزوج أو الزوجة من الجنسية قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة الوثيقة المنفذة إلى المديرية العامة للأمن العام,LB-DGCS-FOREIGN-EVENTS#p1:L140-L141\nجنسية الزوجة أجنبية أخرى,لا إحالة داخلية للمطابقة مذكورة في هذه الفئة,تُحال نسخة الوثيقة المنفذة إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:L141\nجميع الحالات — المسار العام,دائرة وقوعات الأجانب (استلام وتسجيل وتدقيق),تُسجَّل الوثيقة في سجل الوارد وتُدقق ثم تُنفَّذ بعد التثبت من صحة المعاملة,LB-DGCS-FOREIGN-EVENTS#p1:L138-L139\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة: تسجيل زواج حاصل في بيروت — الزوج سوري أو من الجنسية قيد الدرس\n\n## المصدر الوحيد المتاح\n\n**دائرة وقوعات الأجانب — آليات تقديم الطلبات**  \nالمديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات  \nhttps://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3  \nمعرّف الوثيقة: `LB-DGCS-FOREIGN-EVENTS`  \nتاريخ التقاط النسخة المحتجزة: 2026-11-06 UTC — لا يوجد تاريخ نشر رسمي مذكور في المستند.\n\n---\n\n## 1. تعريف الفئة\n\nالعنوان الحرفي في المصدر [LB-DGCS-FOREIGN-EVENTS#p1:L127]:\n\n> \"زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\"\n\nهذه الفئة مقابلة ومتمايزة عن فئة الزوج الأجنبي من غير السورية وغير قيد الدرس [LB-DGCS-FOREIGN-EVENTS#p1:L103]. القيد الجغرافي: **نطاق محافظة بيروت فقط**.\n\n---\n\n## 2. المستندات المطلوبة\n\n| # | المستند | الطرف | الإسناد |\n|---|---------|--------|---------|\n| R1 | وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج، موقعة من شاهدين، مصدقة من مختار المحلة | الزوجان | [LB-DGCS-FOREIGN-EVENTS#p1:L138] |\n| R2 | بيان قيد فردي للزوج السوري أو من الجنسية قيد الدرس | الزوج | [LB-DGCS-FOREIGN-EVENTS#p1:L129] |\n| R3 | للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول **+** صورة مصدقة عن شهادة ولادتها **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها | الزوجة الأجنبية | [LB-DGCS-FOREIGN-EVENTS#p1:L130] |\n| R4 | بيان قيد فردي مصدق أصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس | الزوجة السورية / الفلسطينية المدونة في سوريا / من الجنسية قيد الدرس | [LB-DGCS-FOREIGN-EVENTS#p1:L131] |\n| R5 | صورة عن بطاقة قيد الدرس | الزوجة من الجنسية قيد الدرس فقط | [LB-DGCS-FOREIGN-EVENTS#p1:L132] |\n| R6 | صورة عن بطاقة الهوية الفلسطينية | الزوجة الفلسطينية فقط | [LB-DGCS-FOREIGN-EVENTS#p1:L133] |\n| R7 | تأشيرة دخول صالحة أو إقامة صالحة للأجنبي | الزوج | [LB-DGCS-FOREIGN-EVENTS#p1:L134] |\n\n### ملاحظات على المستندات\n\n- **R2 مقابل R2 (الفئة السابقة):** في الفئة السابقة (الزوج غير السوري) كان المطلوب جواز سفر + شهادة ولادة أو إفادة [L106]. هنا بدلاً من ذلك: **بيان قيد فردي** للزوج [L129] — وهو وثيقة قيد مدني لا جواز سفر.\n- **R3–R6** تتوقف جميعها على جنسية الزوجة؛ لا يوجد في قسم المستندات بند إضافي للزوجة اللبنانية — مسارها يظهر في آلية سير الملف فقط.\n- **R4 وR5** غير متعارضتان: الزوجة من الجنسية قيد الدرس تحتاج كليهما [L131+L132].\n\n---\n\n## 3. آلية سير الملف والخطوات\n\nالنص الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L138-L142]:\n\n> \"تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال.\"\n\n### الخطوات:\n1. تنظيم وثيقة الزواج من قبل أحد الزوجين.\n2. تصديقها من السلطة الدينية التي عقد لديها الزواج.\n3. توقيعها من شاهدين.\n4. تصديقها من مختار المحلة.\n5. تقديمها مع المستندات إلى دائرة وقوعات الأجانب.\n6. التسجيل في سجل الوارد والتدقيق.\n7. الإحالة للمطابقة بحسب جنسية الزوج/الزوجة (انظر routing.csv).\n8. التنفيذ وإحالة النسخة المنفذة إلى الجهات المختصة.\n\n### فارق جوهري عن الفئة السابقة في مسار المطابقة:\n\n| الحالة | الفئة السابقة (غير سوري/قيد الدرس) | هذه الفئة (سوري أو قيد الدرس) |\n|--------|-----------------------------------|---------------------------------|\n| الزوج من الجنسية قيد الدرس | لا إحالة مذكورة للزوج | **تُحال للمديرية العامة للأمن العام** [L140] |\n| الزوجة لبنانية | قلم النفوس المختص | قلم النفوس اللبناني [L139] |\n| الزوجة فلسطينية لاجئة | المديرية العامة لإدارة شؤون اللاجئين | المديرية العامة لإدارة شؤون اللاجئين [L139] |\n| الزوجة من قيد الدرس | المديرية العامة للأمن العام | المديرية العامة للأمن العام [L140] |\n\n---\n\n## 4. مدة الإنجاز والرسوم\n\nالنص الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L142-L143]:\n\n> \"يوم واحد أو فور ورود المعاملة من المطابقة. / 4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر.\"\n\n### المقارنة مع الفئة السابقة:\n\n| البند | الفئة السابقة [L124] | هذه الفئة [L142] |\n|-------|---------------------|-----------------|\n| مدة الإنجاز | **يوم واحد** | **يوم واحد أو فور ورود المعاملة من المطابقة** |\n| الرسم الأساسي | 4 طوابع × 1000 ل.ل | 4 طوابع × 1000 ل.ل |\n| رسم التأخير | طابع إضافي (قيمة غير مذكورة) | طابع إضافي (قيمة غير مذكورة) |\n\n**التغيير في المدة مقصود:** إضافة «أو فور ورود المعاملة من المطابقة» تعكس احتمال إحالة قيد الدرس إلى الأمن العام وانتظار ردها — وهو ما لا ينطبق على الفئة السابقة بالنسبة للزوج.\n\n- **تحذير:** القيم بالليرة اللبنانية كما وردت. لا تاريخ نشر أو سريان مؤكد.\n\n---\n\n## 5. تمييز التسجيل عن استخراج نسخة\n\nهذه الحزمة تعالج **تسجيل** الواقعة فقط. للحصول على نسخة لاحقاً، يذكر المصدر مسارات مختلفة [LB-DGCS-FOREIGN-EVENTS#p1:L113-L114] لا تندرج ضمن هذه الحزمة.\n\n---\n\n## 6. حدود التطبيق وما لا تكفي الأدلة لتحديده\n\n1. **جنسية الزوجة غير محددة في هذه الدراسة** — تؤثر في R3/R4/R5/R6 وفي مسار المطابقة.\n2. **قيمة طابع التأخير** — غير مذكورة صراحة في هذه الفئة.\n3. **تاريخ نشر المستند** — مجهول؛ الرسوم قد لا تعكس الوضع الراهن.\n4. **تطبيق ملاحظة التسجيل دون حضور الزوجين** [L112] — وردت في سياق أجنبيين؛ تطبيقها هنا غير قاطع.\n5. **شرط التأشيرة أو الإقامة للزوجة الأجنبية** — المصدر يذكره للزوج [L134]؛ لا نص صريح بشأن الزوجة الأجنبية في هذه الفئة.\n\n---\n\n## 7. جهة الاتصال\n\n[LB-DGCS-FOREIGN-EVENTS#p1:L146-L149]  \nوزارة الداخلية والبلديات — المديرية العامة للأحوال الشخصية، الحمراء - الصنائع  \nهاتف: 01 741 890 | 01 340 230 | 01 741 883  \nفاكس: 01 741 891\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_zbAiClYEEAu833Gv0hEQp8",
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
        "inputTokens": 2189,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49724,
    "cacheReadInputTokens": 49724,
    "cacheWriteInputTokenCount": 2189,
    "cacheWriteInputTokens": 2189,
    "inputTokens": 1,
    "outputTokens": 6515,
    "serverToolUsage": {},
    "totalTokens": 58429
  },
  "metrics": {
    "latencyMs": 49009
  }
}
```

### Model text, verbatim

استوعبت الفئة الجديدة كاملاً. الآن أحفظ المراجعة 2:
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
        "text": "استوعبت الفئة الجديدة كاملاً. الآن أحفظ المراجعة 2:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "marriage-beirut-syrian-qd-groom-v2",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "packet.json",
                "content": "{\n  \"scope\": {\n    \"event_type\": \"تسجيل زواج حاصل في بيروت\",\n    \"category\": \"زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\",\n    \"source_heading_line\": \"LB-DGCS-FOREIGN-EVENTS#p1:L127\",\n    \"registering_authority\": \"دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات\",\n    \"geographic_constraint\": \"ضمن نطاق محافظة بيروت فقط\",\n    \"note_on_wife_nationality\": \"الفئة تشمل جميع جنسيات الزوجة؛ جنسيتها تحدد مسار الإحالة — انظر routing.csv\"\n  },\n\n  \"requirements\": [\n    {\n      \"item_id\": \"R1\",\n      \"description\": \"وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج، موقعة من شاهدين، مصدقة من مختار المحلة\",\n      \"applies_to\": \"الزوجان\",\n      \"note\": \"مستنبط من آلية سير الملف — الخطوة الأولى\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L138\"\n    },\n    {\n      \"item_id\": \"R2\",\n      \"description\": \"بيان قيد فردي للزوج السوري أو من الجنسية قيد الدرس\",\n      \"applies_to\": \"الزوج السوري أو من الجنسية قيد الدرس\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L129\"\n    },\n    {\n      \"item_id\": \"R3\",\n      \"description\": \"للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها\",\n      \"applies_to\": \"الزوجة الأجنبية\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L130\"\n    },\n    {\n      \"item_id\": \"R4\",\n      \"description\": \"بيان قيد فردي مصدق أصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس\",\n      \"applies_to\": \"الزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L131\"\n    },\n    {\n      \"item_id\": \"R5\",\n      \"description\": \"صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس\",\n      \"applies_to\": \"الزوجة من الجنسية قيد الدرس فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L132\"\n    },\n    {\n      \"item_id\": \"R6\",\n      \"description\": \"صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية\",\n      \"applies_to\": \"الزوجة الفلسطينية فقط\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L133\"\n    },\n    {\n      \"item_id\": \"R7\",\n      \"description\": \"تأشيرة دخول صالحة أو إقامة صالحة للأجنبي\",\n      \"applies_to\": \"الزوج\",\n      \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L134\"\n    }\n  ],\n\n  \"fee_reading\": {\n    \"stamps_base\": \"4 طوابع بقيمة 1000 ل.ل لكل طابع\",\n    \"late_stamp\": \"طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر — القيمة غير مذكورة صراحة في هذه الفئة\",\n    \"processing_time\": \"يوم واحد أو فور ورود المعاملة من المطابقة\",\n    \"source\": \"LB-DGCS-FOREIGN-EVENTS#p1:L142-L143\",\n    \"currency_caution\": \"القيم بالليرة اللبنانية كما وردت في المصدر؛ لا تاريخ نشر محدد للمستند\"\n  },\n\n  \"unknown_inputs\": [\n    {\n      \"input\": \"جنسية الزوجة\",\n      \"impact\": \"تحدد جهة الإحالة للمطابقة ومسار إرسال النسخة المنفذة\"\n    },\n    {\n      \"input\": \"الفترة بين تاريخ الزواج وتاريخ تقديم الطلب\",\n      \"impact\": \"إذا تجاوزت شهراً يستوجب طابعاً إضافياً لم تُحدد قيمته صراحة في هذه الفئة\"\n    },\n    {\n      \"input\": \"تاريخ نشر المستند وسريانه\",\n      \"impact\": \"المستند لا يحمل تاريخ نشر أو سريان؛ قيم الرسوم قد لا تعكس الوضع الراهن\"\n    },\n    {\n      \"input\": \"تطبيق ملاحظة التسجيل دون حضور الزوجين على هذه الفئة\",\n      \"impact\": \"الملاحظة L112 وردت في سياق أجنبيين اثنين؛ تطبيقها على هذه الفئة غير قاطع\"\n    }\n  ]\n}\n"
              },
              {
                "name": "routing.csv",
                "content": "condition,matching_authority,after_execution,evidence\nجنسية الزوجة لبنانية,قلم النفوس اللبناني المختص,تُحال نسخة الوثيقة المنفذة إلى قلم النفوس الذي تتبع له الزوجة اللبنانية,LB-DGCS-FOREIGN-EVENTS#p1:L139-L141\nجنسية الزوجة فلسطينية لاجئة في لبنان,المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,تُحال نسخة الوثيقة المنفذة إلى المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين,LB-DGCS-FOREIGN-EVENTS#p1:L139-L141\nالزوج أو الزوجة من الجنسية قيد الدرس,المديرية العامة للأمن العام,تُحال نسخة الوثيقة المنفذة إلى المديرية العامة للأمن العام,LB-DGCS-FOREIGN-EVENTS#p1:L140-L141\nجنسية الزوجة أجنبية أخرى,لا إحالة داخلية للمطابقة مذكورة في هذه الفئة,تُحال نسخة الوثيقة المنفذة إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين,LB-DGCS-FOREIGN-EVENTS#p1:L141\nجميع الحالات — المسار العام,دائرة وقوعات الأجانب (استلام وتسجيل وتدقيق),تُسجَّل الوثيقة في سجل الوارد وتُدقق ثم تُنفَّذ بعد التثبت من صحة المعاملة,LB-DGCS-FOREIGN-EVENTS#p1:L138-L139\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة: تسجيل زواج حاصل في بيروت — الزوج سوري أو من الجنسية قيد الدرس\n\n## المصدر الوحيد المتاح\n\n**دائرة وقوعات الأجانب — آليات تقديم الطلبات**  \nالمديرية العامة للأحوال الشخصية، وزارة الداخلية والبلديات  \nhttps://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3  \nمعرّف الوثيقة: `LB-DGCS-FOREIGN-EVENTS`  \nتاريخ التقاط النسخة المحتجزة: 2026-11-06 UTC — لا يوجد تاريخ نشر رسمي مذكور في المستند.\n\n---\n\n## 1. تعريف الفئة\n\nالعنوان الحرفي في المصدر [LB-DGCS-FOREIGN-EVENTS#p1:L127]:\n\n> \"زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها\"\n\nهذه الفئة مقابلة ومتمايزة عن فئة الزوج الأجنبي من غير السورية وغير قيد الدرس [LB-DGCS-FOREIGN-EVENTS#p1:L103]. القيد الجغرافي: **نطاق محافظة بيروت فقط**.\n\n---\n\n## 2. المستندات المطلوبة\n\n| # | المستند | الطرف | الإسناد |\n|---|---------|--------|---------|\n| R1 | وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج، موقعة من شاهدين، مصدقة من مختار المحلة | الزوجان | [LB-DGCS-FOREIGN-EVENTS#p1:L138] |\n| R2 | بيان قيد فردي للزوج السوري أو من الجنسية قيد الدرس | الزوج | [LB-DGCS-FOREIGN-EVENTS#p1:L129] |\n| R3 | للزوجة الأجنبية: صورة عن جواز سفر ساري المفعول **+** صورة مصدقة عن شهادة ولادتها **أو** إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها | الزوجة الأجنبية | [LB-DGCS-FOREIGN-EVENTS#p1:L130] |\n| R4 | بيان قيد فردي مصدق أصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس | الزوجة السورية / الفلسطينية المدونة في سوريا / من الجنسية قيد الدرس | [LB-DGCS-FOREIGN-EVENTS#p1:L131] |\n| R5 | صورة عن بطاقة قيد الدرس | الزوجة من الجنسية قيد الدرس فقط | [LB-DGCS-FOREIGN-EVENTS#p1:L132] |\n| R6 | صورة عن بطاقة الهوية الفلسطينية | الزوجة الفلسطينية فقط | [LB-DGCS-FOREIGN-EVENTS#p1:L133] |\n| R7 | تأشيرة دخول صالحة أو إقامة صالحة للأجنبي | الزوج | [LB-DGCS-FOREIGN-EVENTS#p1:L134] |\n\n### ملاحظات على المستندات\n\n- **R2 مقابل R2 (الفئة السابقة):** في الفئة السابقة (الزوج غير السوري) كان المطلوب جواز سفر + شهادة ولادة أو إفادة [L106]. هنا بدلاً من ذلك: **بيان قيد فردي** للزوج [L129] — وهو وثيقة قيد مدني لا جواز سفر.\n- **R3–R6** تتوقف جميعها على جنسية الزوجة؛ لا يوجد في قسم المستندات بند إضافي للزوجة اللبنانية — مسارها يظهر في آلية سير الملف فقط.\n- **R4 وR5** غير متعارضتان: الزوجة من الجنسية قيد الدرس تحتاج كليهما [L131+L132].\n\n---\n\n## 3. آلية سير الملف والخطوات\n\nالنص الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L138-L142]:\n\n> \"تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال.\"\n\n### الخطوات:\n1. تنظيم وثيقة الزواج من قبل أحد الزوجين.\n2. تصديقها من السلطة الدينية التي عقد لديها الزواج.\n3. توقيعها من شاهدين.\n4. تصديقها من مختار المحلة.\n5. تقديمها مع المستندات إلى دائرة وقوعات الأجانب.\n6. التسجيل في سجل الوارد والتدقيق.\n7. الإحالة للمطابقة بحسب جنسية الزوج/الزوجة (انظر routing.csv).\n8. التنفيذ وإحالة النسخة المنفذة إلى الجهات المختصة.\n\n### فارق جوهري عن الفئة السابقة في مسار المطابقة:\n\n| الحالة | الفئة السابقة (غير سوري/قيد الدرس) | هذه الفئة (سوري أو قيد الدرس) |\n|--------|-----------------------------------|---------------------------------|\n| الزوج من الجنسية قيد الدرس | لا إحالة مذكورة للزوج | **تُحال للمديرية العامة للأمن العام** [L140] |\n| الزوجة لبنانية | قلم النفوس المختص | قلم النفوس اللبناني [L139] |\n| الزوجة فلسطينية لاجئة | المديرية العامة لإدارة شؤون اللاجئين | المديرية العامة لإدارة شؤون اللاجئين [L139] |\n| الزوجة من قيد الدرس | المديرية العامة للأمن العام | المديرية العامة للأمن العام [L140] |\n\n---\n\n## 4. مدة الإنجاز والرسوم\n\nالنص الحرفي [LB-DGCS-FOREIGN-EVENTS#p1:L142-L143]:\n\n> \"يوم واحد أو فور ورود المعاملة من المطابقة. / 4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر.\"\n\n### المقارنة مع الفئة السابقة:\n\n| البند | الفئة السابقة [L124] | هذه الفئة [L142] |\n|-------|---------------------|-----------------|\n| مدة الإنجاز | **يوم واحد** | **يوم واحد أو فور ورود المعاملة من المطابقة** |\n| الرسم الأساسي | 4 طوابع × 1000 ل.ل | 4 طوابع × 1000 ل.ل |\n| رسم التأخير | طابع إضافي (قيمة غير مذكورة) | طابع إضافي (قيمة غير مذكورة) |\n\n**التغيير في المدة مقصود:** إضافة «أو فور ورود المعاملة من المطابقة» تعكس احتمال إحالة قيد الدرس إلى الأمن العام وانتظار ردها — وهو ما لا ينطبق على الفئة السابقة بالنسبة للزوج.\n\n- **تحذير:** القيم بالليرة اللبنانية كما وردت. لا تاريخ نشر أو سريان مؤكد.\n\n---\n\n## 5. تمييز التسجيل عن استخراج نسخة\n\nهذه الحزمة تعالج **تسجيل** الواقعة فقط. للحصول على نسخة لاحقاً، يذكر المصدر مسارات مختلفة [LB-DGCS-FOREIGN-EVENTS#p1:L113-L114] لا تندرج ضمن هذه الحزمة.\n\n---\n\n## 6. حدود التطبيق وما لا تكفي الأدلة لتحديده\n\n1. **جنسية الزوجة غير محددة في هذه الدراسة** — تؤثر في R3/R4/R5/R6 وفي مسار المطابقة.\n2. **قيمة طابع التأخير** — غير مذكورة صراحة في هذه الفئة.\n3. **تاريخ نشر المستند** — مجهول؛ الرسوم قد لا تعكس الوضع الراهن.\n4. **تطبيق ملاحظة التسجيل دون حضور الزوجين** [L112] — وردت في سياق أجنبيين؛ تطبيقها هنا غير قاطع.\n5. **شرط التأشيرة أو الإقامة للزوجة الأجنبية** — المصدر يذكره للزوج [L134]؛ لا نص صريح بشأن الزوجة الأجنبية في هذه الفئة.\n\n---\n\n## 7. جهة الاتصال\n\n[LB-DGCS-FOREIGN-EVENTS#p1:L146-L149]  \nوزارة الداخلية والبلديات — المديرية العامة للأحوال الشخصية، الحمراء - الصنائع  \nهاتف: 01 741 890 | 01 340 230 | 01 741 883  \nفاكس: 01 741 891\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_zbAiClYEEAu833Gv0hEQp8",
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
          "toolUseId": "tooluse_zbAiClYEEAu833Gv0hEQp8",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/packet.json",
                    "sha256": "c89ca3d538223043a3c316579bc8af5d19f03173d65e46fb28c78a425138db34",
                    "bytes": 4701
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "7e53b985b45b61bb29fc0735bb46dd97eb007f0413c350f17904b1ce663cd219",
                    "bytes": 9455
                  },
                  {
                    "path": "bundle/revision-2/routing.csv",
                    "sha256": "b3a5cbbb05f37bbe2ed5716d824af0aa81592deab6e9a75ce30f8244d28acb70",
                    "bytes": 1544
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
    "input_tokens": 77564,
    "output_tokens": 1044,
    "total_tokens": 78608,
    "provider_total_tokens": 78608,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51913,
    "cache_write_input_tokens": 25650
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.327975159999824
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "## مسارات الملفات\n\n```\nbundle/revision-2/packet.json\nbundle/revision-2/routing.csv\nbundle/revision-2/review.md\n```\n\n---\n\n## ملخص ما تغيّر وما بقي (مع إسناد)\n\n### ما تغيّر في **packet.json**\n\n| البند | الفئة السابقة | الفئة الجديدة | الإسناد |\n|-------|--------------|--------------|---------|\n| عنوان الفئة | \"من غير السورية أو قيد الدرس\" | \"من الجنسية السورية أو قيد الدرس\" | [LB-DGCS-FOREIGN-EVENTS#p1:L127] |\n| R2 (مستند الزوج) | جواز سفر + شهادة ولادة أو إفادة | **بيان قيد فردي** (لا جواز سفر) | [LB-DGCS-FOREIGN-EVENTS#p1:L129] |\n| R3 (الزوجة الأجنبية) | جواز سفر + شهادة ولادة أو إفادة | **جواز سفر + شهادة ولادة أو إفادة** (بقي) | [LB-DGCS-FOREIGN-EVENTS#p1:L130] |\n| R4 جديد | بيان قيد سوري للزوجة السورية فقط | **بيان قيد فردي للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من قيد الدرس** (أوسع) | [LB-DGCS-FOREIGN-EVENTS#p1:L131] |\n| R5 جديد (إضافي) | — | **صورة بطاقة قيد الدرس للزوجة من قيد الدرس** | [LB-DGCS-FOREIGN-EVENTS#p1:L132] |\n| R6 جديد (إضافي) | — | **صورة بطاقة الهوية الفلسطينية للزوجة الفلسطينية** | [LB-DGCS-FOREIGN-EVENTS#p1:L133] |\n| مدة الإنجاز | يوم واحد (مطلق) | **يوم واحد أو فور ورود المعاملة من المطابقة** | [LB-DGCS-FOREIGN-EVENTS#p1:L142] |\n\n### ما تغيّر في **routing.csv**\n\nالفارق الجوهري: في هذه الفئة تُحال الوثيقة إلى المديرية العامة للأمن العام **فيما يخص الزوج أو الزوجة من الجنسية قيد الدرس** [LB-DGCS-FOREIGN-EVENTS#p1:L140] — أي أن الزوج نفسه (إذا كان من قيد الدرس) يُحيل إلى الأمن العام، وليس الزوجة وحدها كما في الفئة السابقة.\n\n### ما بقي بلا تغيير\n- `unknown_inputs` محتجز حرفياً كما طُلب.\n- الرسوم الأساسية (4 طوابع × 1000 ل.ل) والطابع الإضافي عند التجاوز [LB-DGCS-FOREIGN-EVENTS#p1:L142-L143].\n- جهة الإيداع (دائرة وقوعات الأجانب) والقيد الجغرافي (بيروت).\n- تمييز التسجيل عن استخراج النسخة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 25650,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51913,
    "cacheReadInputTokens": 51913,
    "cacheWriteInputTokenCount": 25650,
    "cacheWriteInputTokens": 25650,
    "inputTokens": 1,
    "outputTokens": 1044,
    "serverToolUsage": {},
    "totalTokens": 78608
  },
  "metrics": {
    "latencyMs": 11807
  }
}
````

### Model text, verbatim

## مسارات الملفات

```
bundle/revision-2/packet.json
bundle/revision-2/routing.csv
bundle/revision-2/review.md
```

---

## ملخص ما تغيّر وما بقي (مع إسناد)

### ما تغيّر في **packet.json**

| البند | الفئة السابقة | الفئة الجديدة | الإسناد |
|-------|--------------|--------------|---------|
| عنوان الفئة | "من غير السورية أو قيد الدرس" | "من الجنسية السورية أو قيد الدرس" | [LB-DGCS-FOREIGN-EVENTS#p1:L127] |
| R2 (مستند الزوج) | جواز سفر + شهادة ولادة أو إفادة | **بيان قيد فردي** (لا جواز سفر) | [LB-DGCS-FOREIGN-EVENTS#p1:L129] |
| R3 (الزوجة الأجنبية) | جواز سفر + شهادة ولادة أو إفادة | **جواز سفر + شهادة ولادة أو إفادة** (بقي) | [LB-DGCS-FOREIGN-EVENTS#p1:L130] |
| R4 جديد | بيان قيد سوري للزوجة السورية فقط | **بيان قيد فردي للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من قيد الدرس** (أوسع) | [LB-DGCS-FOREIGN-EVENTS#p1:L131] |
| R5 جديد (إضافي) | — | **صورة بطاقة قيد الدرس للزوجة من قيد الدرس** | [LB-DGCS-FOREIGN-EVENTS#p1:L132] |
| R6 جديد (إضافي) | — | **صورة بطاقة الهوية الفلسطينية للزوجة الفلسطينية** | [LB-DGCS-FOREIGN-EVENTS#p1:L133] |
| مدة الإنجاز | يوم واحد (مطلق) | **يوم واحد أو فور ورود المعاملة من المطابقة** | [LB-DGCS-FOREIGN-EVENTS#p1:L142] |

### ما تغيّر في **routing.csv**

الفارق الجوهري: في هذه الفئة تُحال الوثيقة إلى المديرية العامة للأمن العام **فيما يخص الزوج أو الزوجة من الجنسية قيد الدرس** [LB-DGCS-FOREIGN-EVENTS#p1:L140] — أي أن الزوج نفسه (إذا كان من قيد الدرس) يُحيل إلى الأمن العام، وليس الزوجة وحدها كما في الفئة السابقة.

### ما بقي بلا تغيير
- `unknown_inputs` محتجز حرفياً كما طُلب.
- الرسوم الأساسية (4 طوابع × 1000 ل.ل) والطابع الإضافي عند التجاوز [LB-DGCS-FOREIGN-EVENTS#p1:L142-L143].
- جهة الإيداع (دائرة وقوعات الأجانب) والقيد الجغرافي (بيروت).
- تمييز التسجيل عن استخراج النسخة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 9,
    "agent_steps": 14,
    "user_turns": 1,
    "input_tokens": 319320,
    "output_tokens": 20790,
    "total_tokens": 340110,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 319320,
      "output_tokens": 20790,
      "total_tokens": 340110
    },
    "bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 249239,
      "cache_write_input_tokens": 70067,
      "output_tokens": 20790
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 249239,
      "cache_write_input_tokens": 70067,
      "output_tokens": 20790
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/packet.json](artifacts/bundle/revision-1/packet.json) — 4104 bytes; SHA-256 `9247fb266cb137e225ed06e4bd2a9b9611943bb3da5df245288b113a1672d857`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7873 bytes; SHA-256 `2deee8fc3c72ba8418cc80b9b94118bf48be15a0f46ab09ae4949cb45d93367a`.

- [bundle/revision-1/routing.csv](artifacts/bundle/revision-1/routing.csv) — 1465 bytes; SHA-256 `14f6d2de3f52a4db926f33b80ea39056374caa6404c4f4549d8cb02bf1d867ae`.

- [bundle/revision-2/packet.json](artifacts/bundle/revision-2/packet.json) — 4701 bytes; SHA-256 `c89ca3d538223043a3c316579bc8af5d19f03173d65e46fb28c78a425138db34`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 9455 bytes; SHA-256 `7e53b985b45b61bb29fc0735bb46dd97eb007f0413c350f17904b1ce663cd219`.

- [bundle/revision-2/routing.csv](artifacts/bundle/revision-2/routing.csv) — 1544 bytes; SHA-256 `b3a5cbbb05f37bbe2ed5716d824af0aa81592deab6e9a75ce30f8244d28acb70`.
