# Exact Bedrock Converse walkthrough — GOV-TA-KW-001-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-KW-001-ar",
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
    "conditions_sha256": "57a90c4be69ba045c7cba557fed6bd5d729e36749faa4dd5de2734df3b88c03b",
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
        "text": "أعد حزمة تحضيرية لتحويل الإقامة في الكويت من القطاع الحكومي (المادة 17) إلى القطاع الأهلي (المادة 18) وفق الوثائق الرسمية المحفوظة. لا توجد حالة شخصية؛ أريد متطلبات هذا الاتجاه كما تذكرها المصادر ومواطن عدم اليقين. احفظ transfer.json بالمفاتيح from_article,to_article,requirements,applicant_fields,unknowns. اكتب from_article وto_article كعددين صحيحين في JSON، لا كنصوص أو تسميات. وفي applicant_fields اجعل resident_name,civil_id,passport_number,sponsor,employment_end_date,requested_duration غير معبأة بقيم null. أرفق النموذج الرسمي دون تعديل باسم residence.pdf، واكتب readiness.md يفسر متطلبات التحويل، مسؤولية الأجزاء المختلفة في النموذج، وما يحتاج تحققاً قبل أي تعبئة أو تقديم. أعطني مسارات الملفات."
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
    "input_tokens": 8624,
    "output_tokens": 37,
    "total_tokens": 8661,
    "provider_total_tokens": 8661,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8621
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4412457350000523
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
            "toolUseId": "tooluse_qWOqwrm6wrSB77clD2TiQd",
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
        "inputTokens": 8621,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8621,
    "cacheWriteInputTokens": 8621,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 8661
  },
  "metrics": {
    "latencyMs": 920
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
          "toolUseId": "tooluse_qWOqwrm6wrSB77clD2TiQd",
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
          "toolUseId": "tooluse_qWOqwrm6wrSB77clD2TiQd",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "KW-MOI-TRANSFER-17-18",
                    "title": "تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي",
                    "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/38",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-05T00:19:55.217256+00:00",
                    "sha256": "d9f233bea21e29964970f5e1bd10e89b0b87021b12902560fbe7abae9270edf8",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      130
                    ]
                  },
                  {
                    "document_id": "KW-MOI-TRANSFER-18-17",
                    "title": "تحويل الإقامة من القطاع الأهلي إلى القطاع الحكومي",
                    "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/55",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-05T00:19:55.218030+00:00",
                    "sha256": "1504a5b75cd69868a6177722088211ca572d07aa377935917dbb3ed3ece63be3",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      130
                    ]
                  },
                  {
                    "document_id": "KW-MOI-RESIDENCE-FORM",
                    "title": "نموذج طلب — شؤون الإقامة",
                    "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                    "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 2,
                    "page_line_counts": [
                      289,
                      109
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
    "input_tokens": 9224,
    "output_tokens": 66,
    "total_tokens": 9290,
    "provider_total_tokens": 9290,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8621,
    "cache_write_input_tokens": 602
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4453011970000489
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
              "document_id": "KW-MOI-TRANSFER-17-18"
            },
            "name": "read_document",
            "toolUseId": "tooluse_rmuzfihzCAtiJwS5qLRbyj",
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
        "inputTokens": 602,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8621,
    "cacheReadInputTokens": 8621,
    "cacheWriteInputTokenCount": 602,
    "cacheWriteInputTokens": 602,
    "inputTokens": 1,
    "outputTokens": 66,
    "serverToolUsage": {},
    "totalTokens": 9290
  },
  "metrics": {
    "latencyMs": 966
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
            "document_id": "KW-MOI-TRANSFER-17-18"
          },
          "name": "read_document",
          "toolUseId": "tooluse_rmuzfihzCAtiJwS5qLRbyj",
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
          "toolUseId": "tooluse_rmuzfihzCAtiJwS5qLRbyj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-TRANSFER-17-18",
                  "title": "تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/38",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:19:55.217256+00:00",
                  "sha256": "d9f233bea21e29964970f5e1bd10e89b0b87021b12902560fbe7abae9270edf8",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/logo-moi.svg <https://www.moi.gov.kw/main/>"
                  },
                  {
                    "line": 2,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/state-of-kuwait.svg"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/ministry-of-interior.svg"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 5,
                    "text": "الرئيسيــة (current) <https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات الإلكترونيـة <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Information Systems] https://www.moi.gov.kw/main/images/assets/it-comm/ico-it-communications.svg <https://www.moi.gov.kw/main/eservices> الإدارة العامة لنظم المعلومات"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.moi.gov.kw/main/eservices>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Traffic] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-general-traffic.svg <https://www.moi.gov.kw/gdt> الإدارة العامة للمرور <https://www.moi.gov.kw/gdt>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Citizenship] https://www.moi.gov.kw/main/images/assets/citizenship-passport/ico-citizenship-passport.svg"
                  },
                  {
                    "line": 11,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1> الإدارة العامة للجنسية ووثائق السفر"
                  },
                  {
                    "line": 12,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Immigration] https://www.moi.gov.kw/main/images/assets/residency/ico-residence.svg <https://www.moi.gov.kw/main/eservices/residence> الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 14,
                    "text": "<https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 15,
                    "text": "[image: Civil Defence] https://www.moi.gov.kw/main/images/assets/civil-defence/ico-civil-defence.svg <https://www.moi.gov.kw/main/eservices/civildefence> الإدارة العامة للدفاع"
                  },
                  {
                    "line": 16,
                    "text": "المدني <https://www.moi.gov.kw/main/eservices/civildefence>"
                  },
                  {
                    "line": 17,
                    "text": "[image: Service Centres] https://www.moi.gov.kw/main/images/assets/service-centres/ico-service-centre.svg <https://www.moi.gov.kw/main/eservices/servicecentres> الإدارة العامة"
                  },
                  {
                    "line": 18,
                    "text": "لمراكز الخدمة <https://www.moi.gov.kw/main/eservices/servicecentres>"
                  },
                  {
                    "line": 19,
                    "text": "[image: Coast Guard] https://www.moi.gov.kw/main/images/assets/coast-guard/ico-coast-guard.svg <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1> الإدارة العامة لخفر"
                  },
                  {
                    "line": 20,
                    "text": "السواحل <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1>"
                  },
                  {
                    "line": 21,
                    "text": "[image: Police Affairs] https://www.moi.gov.kw/main/images/assets/ico-shoon-quwa.svg <https://rnt.moi.gov.kw/pas/> الإدارة العامة لشؤون قوة الشرطة <https://rnt.moi.gov.kw/pas/>"
                  },
                  {
                    "line": 22,
                    "text": "[image: Saad Abdullah Police Academy] https://www.moi.gov.kw/main/images/assets/academy/ico-police-academy.svg <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf> أكاديمية سعد"
                  },
                  {
                    "line": 23,
                    "text": "العبدالله للعلوم الأمنية <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf>"
                  },
                  {
                    "line": 24,
                    "text": "[image: Finance] https://www.moi.gov.kw/main/images/assets/finance/ico-finance.svg <https://www.moi.gov.kw/main/eservices/finance> الإدارة العامة للشؤن المالية"
                  },
                  {
                    "line": 25,
                    "text": "<https://www.moi.gov.kw/main/eservices/finance>"
                  },
                  {
                    "line": 26,
                    "text": "[image: Investigations] https://www.moi.gov.kw/main/images/assets/investigations/ico-investigations.svg <https://eservices5.moi.gov.kw/Investigations.nsf> الإدارة العامة للتحقيقات"
                  },
                  {
                    "line": 27,
                    "text": "<https://eservices5.moi.gov.kw/Investigations.nsf>"
                  },
                  {
                    "line": 28,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/training/ico-training.svg <https://www.moi.gov.kw/main/sections/training> الإدارة العامة للتدريب"
                  },
                  {
                    "line": 29,
                    "text": "<https://www.moi.gov.kw/main/sections/training>"
                  },
                  {
                    "line": 30,
                    "text": "إدارات توعوية <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 31,
                    "text": "[image: Cyber Crime] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/cyber-crime> إدارة مكافحة الجرائم الإلكترونية"
                  },
                  {
                    "line": 32,
                    "text": "<https://www.moi.gov.kw/main/sections/cyber-crime>"
                  },
                  {
                    "line": 33,
                    "text": "[image: Juvenile Protection] https://www.moi.gov.kw/main/images/assets/juvenile-protection/ico-juvenile-protection.svg <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 34,
                    "text": "إدارة حماية الأحداث <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 35,
                    "text": "[image: Anti Drug] https://www.moi.gov.kw/main/images/assets/anti-drug/ico-anti-drug.svg <https://www.moi.gov.kw/main/sections/anti-drug> الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.moi.gov.kw/main/sections/anti-drug>"
                  },
                  {
                    "line": 37,
                    "text": "[image: Anti Human Trafficking] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/anti-human-trafficking> إدارة حماية"
                  },
                  {
                    "line": 38,
                    "text": "الآداب العامة ومكافحة الإتجار بالأشخاص <https://www.moi.gov.kw/main/sections/anti-human-trafficking>"
                  },
                  {
                    "line": 39,
                    "text": "[image: Security Media Dept] https://www.moi.gov.kw/main/images/assets/security-media/ico-security-media.svg <https://www.moi.gov.kw/main/sections/security-media> الإدارة العامة"
                  },
                  {
                    "line": 40,
                    "text": "للعلاقات والإعلام الأمني <https://www.moi.gov.kw/main/sections/security-media>"
                  },
                  {
                    "line": 41,
                    "text": "[image: Correctional Facilities] https://www.moi.gov.kw/main/images/assets/correctional-facilities/icon-correctional-facilities.svg"
                  },
                  {
                    "line": 42,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1> الإداره العامة للمؤسسات الإصلاحية"
                  },
                  {
                    "line": 43,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1>"
                  },
                  {
                    "line": 44,
                    "text": "[image: Security Systems] https://www.moi.gov.kw/main/images/assets/security-systems/ico-security-systems.svg <https://www.moi.gov.kw/main/sections/security-systems> الادارة العامة"
                  },
                  {
                    "line": 45,
                    "text": "للأنظمة الأمنية <https://www.moi.gov.kw/main/sections/security-systems>"
                  },
                  {
                    "line": 46,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/national-security/ico-nat-security.svg <https://www.moi.gov.kw/main/sections/national-security> كلية الأمن الوطني"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.moi.gov.kw/main/sections/national-security>"
                  },
                  {
                    "line": 48,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/research-studies/ico-research.svg <https://nat2.moi.gov.kw/GDSRC.nsf> الإدارة العامة لمركز البحوث"
                  },
                  {
                    "line": 49,
                    "text": "والدراسات <https://nat2.moi.gov.kw/GDSRC.nsf>"
                  },
                  {
                    "line": 50,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/human-resources/ico-hr.svg <https://www.moi.gov.kw/main/sections/human-resources> الإدارة العامة"
                  },
                  {
                    "line": 51,
                    "text": "للشئون الإدارية <https://www.moi.gov.kw/main/sections/human-resources>"
                  },
                  {
                    "line": 52,
                    "text": "الإصدارات الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 53,
                    "text": "المجلة الإلكترونية <https://www.moi.gov.kw/main/emagazine> أرشيـف الأخبار <https://www.moi.gov.kw/main/news/archive>"
                  },
                  {
                    "line": 54,
                    "text": "التحقق من الوثائق <https://eservices.moi.gov.kw:45314/verify/qrcode>"
                  },
                  {
                    "line": 55,
                    "text": "يهمنا رايك <https://eservices1.moi.gov.kw/moicus.nsf/moicus?openform&LangID=1>"
                  },
                  {
                    "line": 56,
                    "text": "أرقام الطوارئ <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 57,
                    "text": "منصة المواعيد <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 58,
                    "text": "منصة 'متى' <https://meta.e.gov.kw/> حجز موعد البصمة البيومترية للخليجيين <https://nat2.moi.gov.kw/MOIBioEnrol.nsf/initRequest?OpenForm&LangID=1> حجز مواعيد جوازات السفر المؤقتة"
                  },
                  {
                    "line": 59,
                    "text": "والوثائق <https://nat1.moi.gov.kw/MOIeTPAp.nsf/Request?OpenForm&LangID=1>"
                  },
                  {
                    "line": 60,
                    "text": "English"
                  },
                  {
                    "line": 61,
                    "text": "استمع <https://app-na.readspeaker.com/cgi-bin/rsent?customerid=56&lang=ar_ar&voice=Amir&readclass=content-main>"
                  },
                  {
                    "line": 62,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/logo-residence.svg الادارة العامة لشؤون الإقامة <https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 63,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-payment.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 64,
                    "text": "دفع الرسوم <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 65,
                    "text": "رسوم التأشيرة <https://www.moi.gov.kw/main/eservices/residence/visa-fees>"
                  },
                  {
                    "line": 66,
                    "text": "رسوم غرامات الهجرة <https://www.moi.gov.kw/main/eservices/residence/fines-enquiry>"
                  },
                  {
                    "line": 67,
                    "text": "رسوم تذاكر المبعدين <https://www.moi.gov.kw/main/eservices/residence/pay-deportation-ticket>"
                  },
                  {
                    "line": 68,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-companies.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 69,
                    "text": "الخدمات الالكترونية للشركات <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 70,
                    "text": "تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/Request?OpenForm&LangId=1>"
                  },
                  {
                    "line": 71,
                    "text": "منصة الخدمات <https://eres.moi.gov.kw/companies?culture=ar>"
                  },
                  {
                    "line": 72,
                    "text": "استعلام عن حالة طلب تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/RequestStatus?openForm&LangID=1>"
                  },
                  {
                    "line": 73,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-individual.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات الالكترونية للافراد <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 75,
                    "text": "منصة الخدمات الإلكترونية <https://eres.moi.gov.kw/individual?culture=ar>"
                  },
                  {
                    "line": 76,
                    "text": "استعلام عن حالة التأشيرة <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 77,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-government.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 78,
                    "text": "الخدمات الالكترونية للحكومة <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 79,
                    "text": "تجديد إقامة الحكومة <https://eres.moi.gov.kw/government?culture=ar>"
                  },
                  {
                    "line": 80,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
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
    "input_tokens": 13889,
    "output_tokens": 104,
    "total_tokens": 13993,
    "provider_total_tokens": 13993,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9223,
    "cache_write_input_tokens": 4665
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9621779189999415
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
              "document_id": "KW-MOI-TRANSFER-17-18",
              "start_line": 81,
              "max_lines": 50
            },
            "name": "read_document",
            "toolUseId": "tooluse_ftUDprcECOzLviOgJbaR1l",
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
        "inputTokens": 4665,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9223,
    "cacheReadInputTokens": 9223,
    "cacheWriteInputTokenCount": 4665,
    "cacheWriteInputTokens": 4665,
    "inputTokens": 1,
    "outputTokens": 104,
    "serverToolUsage": {},
    "totalTokens": 13993
  },
  "metrics": {
    "latencyMs": 1613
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
            "document_id": "KW-MOI-TRANSFER-17-18",
            "start_line": 81,
            "max_lines": 50
          },
          "name": "read_document",
          "toolUseId": "tooluse_ftUDprcECOzLviOgJbaR1l",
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
          "toolUseId": "tooluse_ftUDprcECOzLviOgJbaR1l",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-TRANSFER-17-18",
                  "title": "تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/38",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:19:55.217256+00:00",
                  "sha256": "d9f233bea21e29964970f5e1bd10e89b0b87021b12902560fbe7abae9270edf8",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 81,
                "end_line": 130,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "التأشيرة السياحية الالكترونية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 82,
                    "text": "تقديم طلب تأشيرة السياحية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 83,
                    "text": "استعلام عن حالة التأشيرة <https://rnt.moi.gov.kw/esrv/VisaStat.do?lang=arb#mobSec>"
                  },
                  {
                    "line": 84,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-enquire.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 85,
                    "text": "استعلام عن <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 86,
                    "text": "تعديل الاسم اللاتيني <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=LN>"
                  },
                  {
                    "line": 87,
                    "text": "نقل معلومات الجواز <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=PD>"
                  },
                  {
                    "line": 88,
                    "text": "جاهزية نتيجة الفحص الطبي <https://www.moi.gov.kw/main/eservices/residence/health-check-status>"
                  },
                  {
                    "line": 89,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-eform.svg <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 90,
                    "text": "النماذج الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 91,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 92,
                    "text": "Ministerial Decree on the Regulation of the Residence Law قرار وزارى <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 93,
                    "text": "نقل الكفالة من الإقامة الحكومية )مادة 17( الى بالقطاع الاهلي )المادة 18("
                  },
                  {
                    "line": 94,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"
                  },
                  {
                    "line": 95,
                    "text": "1. نموذج طلب نقل الإقامة المعد لذلك . 2. كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبينا به تاريخ انتهاء الخدمة . 3. عدد ) 2 ( صورة شخصية خلفية زرقاء قياس 6x4 . 4. جواز"
                  },
                  {
                    "line": 96,
                    "text": "السفر الاصلي وصورة عنه . 5. إذن العمل الصادر من وزارة الشئون الاجتماعية و العمل او من واقع الحاسب الآلي . 6. صحيفة الحالة الجنائية . 7. شهادة الضمان الصحي . 8. جواز سفر المشمولين"
                  },
                  {
                    "line": 97,
                    "text": "بكفالة الموظف وبطاقاتهم المدنية . 9. البطاقة المدنية الأصلية . 10. اعتماد التوقيع ساري المفعول وصورة عنه . 11. صورة هوية المندوب ."
                  },
                  {
                    "line": 98,
                    "text": "تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"
                  },
                  {
                    "line": 99,
                    "text": "السابق <javascript:history.go(-1);>"
                  },
                  {
                    "line": 100,
                    "text": "أرقام الطوارئ"
                  },
                  {
                    "line": 101,
                    "text": "×"
                  },
                  {
                    "line": 102,
                    "text": "الشرطة، الإسعاف و قوة الإطفاء"
                  },
                  {
                    "line": 103,
                    "text": "112"
                  },
                  {
                    "line": 104,
                    "text": "الدفاع المدني"
                  },
                  {
                    "line": 105,
                    "text": "1804000"
                  },
                  {
                    "line": 106,
                    "text": "إدارة الجرائم الإلكترونية"
                  },
                  {
                    "line": 107,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 108,
                    "text": "97283939 <https://wa.me/+96597283939>"
                  },
                  {
                    "line": 109,
                    "text": "إدارة العامة لحماية الأحداث"
                  },
                  {
                    "line": 110,
                    "text": "25589535"
                  },
                  {
                    "line": 111,
                    "text": "97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 112,
                    "text": "الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 113,
                    "text": "1884141"
                  },
                  {
                    "line": 114,
                    "text": "الإدارة العامة لخفر السواحل"
                  },
                  {
                    "line": 115,
                    "text": "1880888"
                  },
                  {
                    "line": 116,
                    "text": "الإدارة العامة للمرور"
                  },
                  {
                    "line": 117,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 118,
                    "text": "99324092 <https://wa.me/+96599324092>"
                  },
                  {
                    "line": 119,
                    "text": "الإدارة العامة للرقابة والتفتيش"
                  },
                  {
                    "line": 120,
                    "text": "25200334"
                  },
                  {
                    "line": 121,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 122,
                    "text": "25582960"
                  },
                  {
                    "line": 123,
                    "text": "25582961"
                  },
                  {
                    "line": 124,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 125,
                    "text": "97288200 <https://wa.me/+96597288200>"
                  },
                  {
                    "line": 126,
                    "text": "97288211 <https://wa.me/+96597288211>"
                  },
                  {
                    "line": 127,
                    "text": "إدارة حماية الآداب العامة ومكافحة الإتجار بالأشخاص"
                  },
                  {
                    "line": 128,
                    "text": "25589648"
                  },
                  {
                    "line": 129,
                    "text": "25589655"
                  },
                  {
                    "line": 130,
                    "text": "25589696"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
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
    "input_tokens": 16112,
    "output_tokens": 65,
    "total_tokens": 16177,
    "provider_total_tokens": 16177,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13888,
    "cache_write_input_tokens": 2223
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6941519010000547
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
              "document_id": "KW-MOI-RESIDENCE-FORM"
            },
            "name": "read_document",
            "toolUseId": "tooluse_JDDuPGipGxgg0sThHDKlW8",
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
        "inputTokens": 2223,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13888,
    "cacheReadInputTokens": 13888,
    "cacheWriteInputTokenCount": 2223,
    "cacheWriteInputTokens": 2223,
    "inputTokens": 1,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 16177
  },
  "metrics": {
    "latencyMs": 1154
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
            "document_id": "KW-MOI-RESIDENCE-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_JDDuPGipGxgg0sThHDKlW8",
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
          "toolUseId": "tooluse_JDDuPGipGxgg0sThHDKlW8",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "title": "نموذج طلب — شؤون الإقامة",
                  "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                  "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 2,
                  "page_line_counts": [
                    289,
                    109
                  ]
                },
                "page": 1,
                "total_lines": 289,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "دولة الكویت"
                  },
                  {
                    "line": 2,
                    "text": "نموذج"
                  },
                  {
                    "line": 3,
                    "text": "طلب"
                  },
                  {
                    "line": 4,
                    "text": "وزارة الداخلیة"
                  },
                  {
                    "line": 5,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 6,
                    "text": "الرقم المدني تاریخ المیلاد"
                  },
                  {
                    "line": 7,
                    "text": "رقم المرجع"
                  },
                  {
                    "line": 8,
                    "text": "الجنس مكان المیلاد"
                  },
                  {
                    "line": 9,
                    "text": "الإسم الكامل"
                  },
                  {
                    "line": 10,
                    "text": "Full Name"
                  },
                  {
                    "line": 11,
                    "text": "رقم جواز السفر"
                  },
                  {
                    "line": 12,
                    "text": "نوع الجواز"
                  },
                  {
                    "line": 13,
                    "text": "تاریخ إصدار جواز السفر تاریخ إنتھاء الجواز"
                  },
                  {
                    "line": 14,
                    "text": "الجنسیة"
                  },
                  {
                    "line": 15,
                    "text": "المھنة العلاقة بالكفیل"
                  },
                  {
                    "line": 16,
                    "text": "العائل- بیانات صاحب العمل"
                  },
                  {
                    "line": 17,
                    "text": "الرقم المدني رقم المرجع / الشخصیة الإعتباریة"
                  },
                  {
                    "line": 18,
                    "text": "الإسم – الجھة الحكومیة – الشركة"
                  },
                  {
                    "line": 19,
                    "text": "الإیمیل"
                  },
                  {
                    "line": 20,
                    "text": "الرقم الآلي للعنوان"
                  },
                  {
                    "line": 21,
                    "text": "الجنسیة"
                  },
                  {
                    "line": 22,
                    "text": "المھنة"
                  },
                  {
                    "line": 23,
                    "text": "الراتب"
                  },
                  {
                    "line": 24,
                    "text": "المحافظة"
                  },
                  {
                    "line": 25,
                    "text": "المنطقة"
                  },
                  {
                    "line": 26,
                    "text": "المبنى الھاتف"
                  },
                  {
                    "line": 27,
                    "text": "إقرار وتعھد"
                  },
                  {
                    "line": 28,
                    "text": "•"
                  },
                  {
                    "line": 29,
                    "text": "•"
                  },
                  {
                    "line": 30,
                    "text": "•"
                  },
                  {
                    "line": 31,
                    "text": ".................................."
                  },
                  {
                    "line": 32,
                    "text": "................................."
                  },
                  {
                    "line": 33,
                    "text": "Certificate precedents and decent health certificate prove to"
                  },
                  {
                    "line": 34,
                    "text": "be free of precedents and improper health otherwise return"
                  },
                  {
                    "line": 35,
                    "text": "him to his country at my expense."
                  },
                  {
                    "line": 36,
                    "text": "•"
                  },
                  {
                    "line": 37,
                    "text": "بیانات المتنازل"
                  },
                  {
                    "line": 38,
                    "text": "الرقم"
                  },
                  {
                    "line": 39,
                    "text": "المدني"
                  },
                  {
                    "line": 40,
                    "text": "التوقیع"
                  },
                  {
                    "line": 41,
                    "text": "والختم"
                  },
                  {
                    "line": 42,
                    "text": "الإسم – الجھة الحكومیة – الشركة"
                  },
                  {
                    "line": 43,
                    "text": "..................... : موظف الإستقبال............................."
                  },
                  {
                    "line": 44,
                    "text": ".......................................................... : التوقیع"
                  },
                  {
                    "line": 45,
                    "text": "..."
                  },
                  {
                    "line": 46,
                    "text": "الختم"
                  },
                  {
                    "line": 47,
                    "text": ": ..............................................................."
                  },
                  {
                    "line": 48,
                    "text": ": الملاحظات"
                  },
                  {
                    "line": 49,
                    "text": "بیانات القادم / المقیم"
                  },
                  {
                    "line": 50,
                    "text": "Declaration and Undertaking"
                  },
                  {
                    "line": 51,
                    "text": "Data declared in this application is correct and that I abide"
                  },
                  {
                    "line": 52,
                    "text": "by the policies and provisions of the law .a"
                  },
                  {
                    "line": 53,
                    "text": "assume full responsibility for the employee during his stay"
                  },
                  {
                    "line": 54,
                    "text": "and will return him to his home country on my own"
                  },
                  {
                    "line": 55,
                    "text": "upon expiration or termination of his residency"
                  },
                  {
                    "line": 56,
                    "text": "on the back of the entry visa form .a"
                  },
                  {
                    "line": 57,
                    "text": "إسم وتوقیع مقدم الطلب                     ختم صاحب العمل"
                  },
                  {
                    "line": 58,
                    "text": "•"
                  },
                  {
                    "line": 59,
                    "text": "• •"
                  },
                  {
                    "line": 60,
                    "text": "................................."
                  },
                  {
                    "line": 61,
                    "text": "................................."
                  },
                  {
                    "line": 62,
                    "text": "الشارع"
                  },
                  {
                    "line": 63,
                    "text": "القطعة"
                  },
                  {
                    "line": 64,
                    "text": "المھنة"
                  },
                  {
                    "line": 65,
                    "text": "سمة"
                  },
                  {
                    "line": 66,
                    "text": "دخول"
                  },
                  {
                    "line": 67,
                    "text": "إقامة إذن"
                  },
                  {
                    "line": 68,
                    "text": "غیاب"
                  },
                  {
                    "line": 69,
                    "text": "إن البیانات المدرجة بھذا الطلب صحیحة وألتزم بتنفیذ ما جاء"
                  },
                  {
                    "line": 70,
                    "text": "أعیده إلى بلده الأصلي على نفقتي الخاصة عند إنتھاء / إنھاء"
                  },
                  {
                    "line": 71,
                    "text": ". إقامتھ"
                  },
                  {
                    "line": 72,
                    "text": "أنھ غیر مطلوب وخال من السوابق وإذا ثبت بعد دخولھ غیر"
                  },
                  {
                    "line": 73,
                    "text": "ذلك أو ثبت بأنھ غیرلائق صحیاً, ألتزم بإعادتھ على نفقتي"
                  },
                  {
                    "line": 74,
                    "text": ".الخاصة إلى بلده"
                  },
                  {
                    "line": 75,
                    "text": "أن ألتزم بقانون إقامة الأجانب واللوائح التنفیذیة لھ والتعلیمات"
                  },
                  {
                    "line": 76,
                    "text": ".الصادرة المبینة خلف سمة الدخول"
                  },
                  {
                    "line": 77,
                    "text": "•"
                  },
                  {
                    "line": 78,
                    "text": "•"
                  },
                  {
                    "line": 79,
                    "text": "•To abide by the residency laws and regulations mentioned!"
                  },
                  {
                    "line": 80,
                    "text": ".بأحكام القانون"
                  }
                ],
                "extraction_method": "complete_pdf_text_and_widgets",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."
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
    "input_tokens": 17906,
    "output_tokens": 103,
    "total_tokens": 18009,
    "provider_total_tokens": 18009,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16111,
    "cache_write_input_tokens": 1794
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6025008999999955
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
              "document_id": "KW-MOI-RESIDENCE-FORM",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_hYsRntOq87B5U1w7ACDiYH",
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
        "inputTokens": 1794,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16111,
    "cacheReadInputTokens": 16111,
    "cacheWriteInputTokenCount": 1794,
    "cacheWriteInputTokens": 1794,
    "inputTokens": 1,
    "outputTokens": 103,
    "serverToolUsage": {},
    "totalTokens": 18009
  },
  "metrics": {
    "latencyMs": 1262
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
            "document_id": "KW-MOI-RESIDENCE-FORM",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_hYsRntOq87B5U1w7ACDiYH",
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
          "toolUseId": "tooluse_hYsRntOq87B5U1w7ACDiYH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "title": "نموذج طلب — شؤون الإقامة",
                  "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                  "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 2,
                  "page_line_counts": [
                    289,
                    109
                  ]
                },
                "page": 1,
                "total_lines": 289,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
                "lines": [
                  {
                    "line": 81,
                    "text": "أتعھد بأنھ یعمل لدي ومسؤول عنھ أثناء مدة إقامتھ وأتعھد بأن   expense. .a"
                  },
                  {
                    "line": 82,
                    "text": "."
                  },
                  {
                    "line": 83,
                    "text": "I"
                  },
                  {
                    "line": 84,
                    "text": "The employee has a clean criminal record with no  violations"
                  },
                  {
                    "line": 85,
                    "text": "against him and is in good health , I shall  return him to his"
                  },
                  {
                    "line": 86,
                    "text": "home country at my own expense if the above is discovered"
                  },
                  {
                    "line": 87,
                    "text": "not to be true . a a"
                  },
                  {
                    "line": 88,
                    "text": "• •"
                  },
                  {
                    "line": 89,
                    "text": "• •"
                  },
                  {
                    "line": 90,
                    "text": "•"
                  },
                  {
                    "line": 91,
                    "text": "•"
                  },
                  {
                    "line": 92,
                    "text": "Signature of Applicant           Employer Seal"
                  },
                  {
                    "line": 93,
                    "text": "ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ"
                  },
                  {
                    "line": 94,
                    "text": "--- - هظفاحملا مسا رتخإ---"
                  },
                  {
                    "line": 95,
                    "text": "--نلا رتخإ -وع ---"
                  },
                  {
                    "line": 96,
                    "text": "--نلا رتخإ -وع ---"
                  },
                  {
                    "line": 97,
                    "text": "--نلا رتخإ -وع ---"
                  },
                  {
                    "line": 98,
                    "text": "--جإلا عون رتخإ -راء ---"
                  },
                  {
                    "line": 99,
                    "text": "---  رتخإ---"
                  },
                  {
                    "line": 100,
                    "text": "--- - ةقالعلا لخدأ /رتخإ---"
                  },
                  {
                    "line": 101,
                    "text": "---يسنجلا لخدأ /رتخإ ة ---"
                  },
                  {
                    "line": 102,
                    "text": "---يسنجلا لخدأ /رتخإ ة ---"
                  },
                  {
                    "line": 103,
                    "text": "---فاحملا رتخإ ظة ---"
                  },
                  {
                    "line": 104,
                    "text": "--- - ةقطنملا لخدأ / رتخإ---"
                  },
                  {
                    "line": 105,
                    "text": "All PDF widgets in stored page order; values are defaults, not applicant data. Widget keys are page:number, not field names (names may repeat)."
                  },
                  {
                    "line": 106,
                    "text": "{\"widget_key\": \"1:1\", \"field_name\": \"Button4\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [19.396900177001953, 0.0, 130.6699981689453,"
                  },
                  {
                    "line": 107,
                    "text": "159.41900634765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 108,
                    "text": "{\"widget_key\": \"1:2\", \"field_name\": \"Clear\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 268500992, \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969,"
                  },
                  {
                    "line": 109,
                    "text": "24.54595947265625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 110,
                    "text": "{\"widget_key\": \"1:3\", \"field_name\": \"--- اختار اسم المحافظه ---\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر اسم المحافظه ---\", \"field_flags\": 272760832, \"rect\":"
                  },
                  {
                    "line": 111,
                    "text": "[153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"choice_values\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\","
                  },
                  {
                    "line": 112,
                    "text": "\"الأحمدي\", \"الجهراء\"], \"button_states\": null}"
                  },
                  {
                    "line": 113,
                    "text": "{\"widget_key\": \"1:4\", \"field_name\": \"Button41111\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [198.48899841308594, 45.9639892578125,"
                  },
                  {
                    "line": 114,
                    "text": "228.24400329589844, 76.93096923828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 115,
                    "text": "{\"widget_key\": \"1:5\", \"field_name\": \"Button411\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719,"
                  },
                  {
                    "line": 116,
                    "text": "76.31298828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 117,
                    "text": "{\"widget_key\": \"1:6\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [164.35499572753906, 52.18798828125,"
                  },
                  {
                    "line": 118,
                    "text": "182.35499572753906, 70.04595947265625], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"2\", \"Off\"], \"down\": [\"2\", \"Off\"]}}"
                  },
                  {
                    "line": 119,
                    "text": "{\"widget_key\": \"1:7\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [245.6739959716797, 52.18798828125,"
                  },
                  {
                    "line": 120,
                    "text": "263.67401123046875, 70.04595947265625], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"1\", \"Off\"], \"down\": [\"1\", \"Off\"]}}"
                  },
                  {
                    "line": 121,
                    "text": "{\"widget_key\": \"1:8\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [327.572998046875, 52.10101318359375,"
                  },
                  {
                    "line": 122,
                    "text": "345.572998046875, 70.10101318359375], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"0\", \"Off\"], \"down\": [\"0\", \"Off\"]}}"
                  },
                  {
                    "line": 123,
                    "text": "{\"widget_key\": \"1:9\", \"field_name\": \"Button4111\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875,"
                  },
                  {
                    "line": 124,
                    "text": "77.5479736328125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 125,
                    "text": "{\"widget_key\": \"1:10\", \"field_name\": \"11234\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125,"
                  },
                  {
                    "line": 126,
                    "text": "86.81097412109375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 127,
                    "text": "{\"widget_key\": \"1:11\", \"field_name\": \"EntrType\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [316.42999267578125,"
                  },
                  {
                    "line": 128,
                    "text": "75.7760009765625, 394.0780029296875, 94.52398681640625], \"choice_values\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \""
                  },
                  {
                    "line": 129,
                    "text": "للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات"
                  },
                  {
                    "line": 130,
                    "text": "لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"button_states\": null}"
                  },
                  {
                    "line": 131,
                    "text": "{\"widget_key\": \"1:12\", \"field_name\": \"restype\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [235.56900024414062,"
                  },
                  {
                    "line": 132,
                    "text": "75.8079833984375, 313.7829895019531, 94.5169677734375], \"choice_values\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20"
                  },
                  {
                    "line": 133,
                    "text": "عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"button_states\": null}"
                  },
                  {
                    "line": 134,
                    "text": "{\"widget_key\": \"1:13\", \"field_name\": \"Absance\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [154.16000366210938,"
                  },
                  {
                    "line": 135,
                    "text": "75.77996826171875, 232.70199584960938, 94.48895263671875], \"choice_values\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"button_states\": null}"
                  },
                  {
                    "line": 136,
                    "text": "{\"widget_key\": \"1:14\", \"field_name\": \"Dropdown1\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر نوع الإجراء ---\", \"field_flags\": 273285120, \"rect\": [154.09300231933594,"
                  },
                  {
                    "line": 137,
                    "text": "96.8079833984375, 394.1780090332031, 115.18896484375], \"choice_values\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل"
                  },
                  {
                    "line": 138,
                    "text": "معلومات\"], \"button_states\": null}"
                  },
                  {
                    "line": 139,
                    "text": "{\"widget_key\": \"1:15\", \"field_name\": \"Button4\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [20.291000366210938, 139.41900634765625,"
                  },
                  {
                    "line": 140,
                    "text": "131.56399536132812, 298.8380126953125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 141,
                    "text": "{\"widget_key\": \"1:16\", \"field_name\": \"Button412\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [262.7149963378906, 140.45001220703125,"
                  },
                  {
                    "line": 142,
                    "text": "373.9880065917969, 159.06597900390625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 143,
                    "text": "{\"widget_key\": \"1:17\", \"field_name\": \"CID\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625,"
                  },
                  {
                    "line": 144,
                    "text": "181.72796630859375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 145,
                    "text": "{\"widget_key\": \"1:18\", \"field_name\": \"DOB\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188,"
                  },
                  {
                    "line": 146,
                    "text": "181.71600341796875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 147,
                    "text": "{\"widget_key\": \"1:19\", \"field_name\": \"Ref\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219,"
                  },
                  {
                    "line": 148,
                    "text": "201.60498046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 149,
                    "text": "{\"widget_key\": \"1:20\", \"field_name\": \"Sex1\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر ---\", \"field_flags\": 272760832, \"rect\": [285.8179931640625, 183.68701171875,"
                  },
                  {
                    "line": 150,
                    "text": "341.093994140625, 201.447998046875], \"choice_values\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 151,
                    "text": "{\"widget_key\": \"1:21\", \"field_name\": \"Place\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406,"
                  },
                  {
                    "line": 152,
                    "text": "201.46600341796875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 153,
                    "text": "{\"widget_key\": \"1:22\", \"field_name\": \"Arabic name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [133.8939971923828, 203.54498291015625,"
                  },
                  {
                    "line": 154,
                    "text": "456.50201416015625, 221.98297119140625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 155,
                    "text": "{\"widget_key\": \"1:23\", \"field_name\": \"Full Name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625,"
                  },
                  {
                    "line": 156,
                    "text": "242.48199462890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 157,
                    "text": "{\"widget_key\": \"1:24\", \"field_name\": \"Pass No\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344,"
                  },
                  {
                    "line": 158,
                    "text": "260.85198974609375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 159,
                    "text": "{\"widget_key\": \"1:25\", \"field_name\": \"Pass Type\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [134.07200622558594, 244.0780029296875,"
                  },
                  {
                    "line": 160,
                    "text": "284.15899658203125, 261.29296875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 161,
                    "text": "{\"widget_key\": \"1:26\", \"field_name\": \"Issue date\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375,"
                  },
                  {
                    "line": 162,
                    "text": "281.2130126953125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 163,
                    "text": "{\"widget_key\": \"1:27\", \"field_name\": \"Exp date\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625,"
                  },
                  {
                    "line": 164,
                    "text": "281.761962890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 165,
                    "text": "{\"widget_key\": \"1:28\", \"field_name\": \"Occupation1\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [134.50999450683594, 283.74700927734375,"
                  },
                  {
                    "line": 166,
                    "text": "228.76400756835938, 300.8380126953125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 167,
                    "text": "{\"widget_key\": \"1:29\", \"field_name\": \"Relation\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر/ أدخل العلاقة ---\", \"field_flags\": 273547264, \"rect\": [257.0190124511719,"
                  },
                  {
                    "line": 168,
                    "text": "283.41900634765625, 363.27398681640625, 300.80096435546875], \"choice_values\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت -"
                  },
                  {
                    "line": 169,
                    "text": "165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن"
                  },
                  {
                    "line": 170,
                    "text": "إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة -"
                  },
                  {
                    "line": 171,
                    "text": "136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن"
                  },
                  {
                    "line": 172,
                    "text": "بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة"
                  },
                  {
                    "line": 173,
                    "text": "إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة"
                  },
                  {
                    "line": 174,
                    "text": "الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\","
                  },
                  {
                    "line": 175,
                    "text": "\"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن -"
                  },
                  {
                    "line": 176,
                    "text": "102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\","
                  },
                  {
                    "line": 177,
                    "text": "\"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\","
                  },
                  {
                    "line": 178,
                    "text": "\"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\","
                  },
                  {
                    "line": 179,
                    "text": "\"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت"
                  },
                  {
                    "line": 180,
                    "text": "العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\","
                  },
                  {
                    "line": 181,
                    "text": "\"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن"
                  },
                  {
                    "line": 182,
                    "text": "الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج -"
                  },
                  {
                    "line": 183,
                    "text": "212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد -"
                  },
                  {
                    "line": 184,
                    "text": "221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة"
                  },
                  {
                    "line": 185,
                    "text": "إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة -"
                  },
                  {
                    "line": 186,
                    "text": "159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\","
                  },
                  {
                    "line": 187,
                    "text": "\"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل"
                  },
                  {
                    "line": 188,
                    "text": "منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد -"
                  },
                  {
                    "line": 189,
                    "text": "147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"button_states\": null}"
                  },
                  {
                    "line": 190,
                    "text": "{\"widget_key\": \"1:30\", \"field_name\": \"Button4123\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125,"
                  },
                  {
                    "line": 191,
                    "text": "322.718994140625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 192,
                    "text": "{\"widget_key\": \"1:31\", \"field_name\": \"Nationality\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر/ أدخل الجنسية ---\", \"field_flags\": 273547264, \"rect\": [415.87701416015625,"
                  },
                  {
                    "line": 193,
                    "text": "283.29998779296875, 522.197021484375, 300.886962890625], \"choice_values\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\","
                  },
                  {
                    "line": 194,
                    "text": "\"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\","
                  },
                  {
                    "line": 195,
                    "text": "\"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور"
                  },
                  {
                    "line": 196,
                    "text": "- 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين -"
                  },
                  {
                    "line": 197,
                    "text": "165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر"
                  },
                  {
                    "line": 198,
                    "text": "- 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\","
                  },
                  {
                    "line": 199,
                    "text": "\"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\","
                  },
                  {
                    "line": 200,
                    "text": "\"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\","
                  }
                ],
                "extraction_method": "complete_pdf_text_and_widgets",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."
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
    "input_tokens": 27215,
    "output_tokens": 103,
    "total_tokens": 27318,
    "provider_total_tokens": 27318,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17905,
    "cache_write_input_tokens": 9309
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.942578635000018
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
              "document_id": "KW-MOI-RESIDENCE-FORM",
              "max_lines": 89,
              "start_line": 201
            },
            "name": "read_document",
            "toolUseId": "tooluse_JO3wa2unJlYr4AU4V17BFX",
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
        "inputTokens": 9309,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17905,
    "cacheReadInputTokens": 17905,
    "cacheWriteInputTokenCount": 9309,
    "cacheWriteInputTokens": 9309,
    "inputTokens": 1,
    "outputTokens": 103,
    "serverToolUsage": {},
    "totalTokens": 27318
  },
  "metrics": {
    "latencyMs": 1414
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
            "document_id": "KW-MOI-RESIDENCE-FORM",
            "max_lines": 89,
            "start_line": 201
          },
          "name": "read_document",
          "toolUseId": "tooluse_JO3wa2unJlYr4AU4V17BFX",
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
          "toolUseId": "tooluse_JO3wa2unJlYr4AU4V17BFX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "title": "نموذج طلب — شؤون الإقامة",
                  "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                  "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 2,
                  "page_line_counts": [
                    289,
                    109
                  ]
                },
                "page": 1,
                "total_lines": 289,
                "start_line": 201,
                "end_line": 289,
                "next_line": null,
                "lines": [
                  {
                    "line": 201,
                    "text": "\"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\","
                  },
                  {
                    "line": 202,
                    "text": "\"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر"
                  },
                  {
                    "line": 203,
                    "text": "المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\","
                  },
                  {
                    "line": 204,
                    "text": "\"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\","
                  },
                  {
                    "line": 205,
                    "text": "\"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص"
                  },
                  {
                    "line": 206,
                    "text": "التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر"
                  },
                  {
                    "line": 207,
                    "text": "ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا -"
                  },
                  {
                    "line": 208,
                    "text": "98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\","
                  },
                  {
                    "line": 209,
                    "text": "\"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\","
                  },
                  {
                    "line": 210,
                    "text": "\"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\","
                  },
                  {
                    "line": 211,
                    "text": "\"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\","
                  },
                  {
                    "line": 212,
                    "text": "\"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة"
                  },
                  {
                    "line": 213,
                    "text": "- 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر -"
                  },
                  {
                    "line": 214,
                    "text": "187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا -"
                  },
                  {
                    "line": 215,
                    "text": "148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان -"
                  },
                  {
                    "line": 216,
                    "text": "11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر -"
                  },
                  {
                    "line": 217,
                    "text": "41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار -"
                  },
                  {
                    "line": 218,
                    "text": "179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\","
                  },
                  {
                    "line": 219,
                    "text": "\"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"button_states\": null}"
                  },
                  {
                    "line": 220,
                    "text": "{\"widget_key\": \"1:32\", \"field_name\": \"CID-2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062,"
                  },
                  {
                    "line": 221,
                    "text": "339.68096923828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 222,
                    "text": "{\"widget_key\": \"1:33\", \"field_name\": \"Ref-2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547,"
                  },
                  {
                    "line": 223,
                    "text": "339.7979736328125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 224,
                    "text": "{\"widget_key\": \"1:34\", \"field_name\": \"Comp Name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [19.114200592041016, 341.9079895019531,"
                  },
                  {
                    "line": 225,
                    "text": "411.7659912109375, 357.093994140625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 226,
                    "text": "{\"widget_key\": \"1:35\", \"field_name\": \"Email\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875,"
                  },
                  {
                    "line": 227,
                    "text": "375.3609924316406], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 228,
                    "text": "{\"widget_key\": \"1:36\", \"field_name\": \"CID-building\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938,"
                  },
                  {
                    "line": 229,
                    "text": "374.79998779296875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 230,
                    "text": "{\"widget_key\": \"1:37\", \"field_name\": \"Nationality 1\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر/ أدخل الجنسية ---\", \"field_flags\": 273547264, \"rect\": [413.82598876953125,"
                  },
                  {
                    "line": 231,
                    "text": "377.1999816894531, 522.14697265625, 392.93499755859375], \"choice_values\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\","
                  },
                  {
                    "line": 232,
                    "text": "\"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\","
                  },
                  {
                    "line": 233,
                    "text": "\"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\","
                  },
                  {
                    "line": 234,
                    "text": "\"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية -"
                  },
                  {
                    "line": 235,
                    "text": "156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية"
                  },
                  {
                    "line": 236,
                    "text": "السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\","
                  },
                  {
                    "line": 237,
                    "text": "\"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\","
                  },
                  {
                    "line": 238,
                    "text": "\"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\","
                  },
                  {
                    "line": 239,
                    "text": "\"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا -"
                  },
                  {
                    "line": 240,
                    "text": "171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية -"
                  },
                  {
                    "line": 241,
                    "text": "290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\","
                  },
                  {
                    "line": 242,
                    "text": "\"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية -"
                  },
                  {
                    "line": 243,
                    "text": "280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو"
                  },
                  {
                    "line": 244,
                    "text": "- 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\","
                  },
                  {
                    "line": 245,
                    "text": "\"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا"
                  },
                  {
                    "line": 246,
                    "text": "- 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\","
                  },
                  {
                    "line": 247,
                    "text": "\"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز -"
                  },
                  {
                    "line": 248,
                    "text": "217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان -"
                  },
                  {
                    "line": 249,
                    "text": "19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا -"
                  },
                  {
                    "line": 250,
                    "text": "149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\","
                  },
                  {
                    "line": 251,
                    "text": "\"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا -"
                  },
                  {
                    "line": 252,
                    "text": "74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا -"
                  },
                  {
                    "line": 253,
                    "text": "150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\","
                  },
                  {
                    "line": 254,
                    "text": "\"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ -"
                  },
                  {
                    "line": 255,
                    "text": "79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\","
                  },
                  {
                    "line": 256,
                    "text": "\"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو -"
                  },
                  {
                    "line": 257,
                    "text": "264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا -"
                  },
                  {
                    "line": 258,
                    "text": "96\"], \"button_states\": null}"
                  },
                  {
                    "line": 259,
                    "text": "{\"widget_key\": \"1:38\", \"field_name\": \"Occupation2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [286.4729919433594, 377.072998046875,"
                  },
                  {
                    "line": 260,
                    "text": "388.3630065917969, 392.5269775390625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 261,
                    "text": "{\"widget_key\": \"1:39\", \"field_name\": \"salary\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047,"
                  },
                  {
                    "line": 262,
                    "text": "392.7779846191406], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 263,
                    "text": "{\"widget_key\": \"1:40\", \"field_name\": \"Dropdown2\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر المحافظة ---\", \"field_flags\": 272760832, \"rect\": [19.90920066833496,"
                  },
                  {
                    "line": 264,
                    "text": "377.0539855957031, 135.51800537109375, 392.5749816894531], \"choice_values\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\","
                  },
                  {
                    "line": 265,
                    "text": "\"محافطة الأحمدي\", \"محافطة الجهراء\"], \"button_states\": null}"
                  },
                  {
                    "line": 266,
                    "text": "{\"widget_key\": \"1:41\", \"field_name\": \"Dropdown3\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر / أدخل المنطقة ---\", \"field_flags\": 273547264, \"rect\": [413.54901123046875,"
                  },
                  {
                    "line": 267,
                    "text": "394.5419921875, 522.0460205078125, 410.0479736328125], \"choice_values\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\","
                  },
                  {
                    "line": 268,
                    "text": "\"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\","
                  },
                  {
                    "line": 269,
                    "text": "\"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\","
                  },
                  {
                    "line": 270,
                    "text": "\"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\","
                  },
                  {
                    "line": 271,
                    "text": "\"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\","
                  },
                  {
                    "line": 272,
                    "text": "\"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\","
                  },
                  {
                    "line": 273,
                    "text": "\"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\","
                  },
                  {
                    "line": 274,
                    "text": "\"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء"
                  },
                  {
                    "line": 275,
                    "text": "عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية"
                  },
                  {
                    "line": 276,
                    "text": "عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك"
                  },
                  {
                    "line": 277,
                    "text": "العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"button_states\": null}"
                  },
                  {
                    "line": 278,
                    "text": "{\"widget_key\": \"1:42\", \"field_name\": \"Block\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375,"
                  },
                  {
                    "line": 279,
                    "text": "409.99798583984375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 280,
                    "text": "{\"widget_key\": \"1:43\", \"field_name\": \"Street\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031,"
                  },
                  {
                    "line": 281,
                    "text": "409.697998046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 282,
                    "text": "{\"widget_key\": \"1:44\", \"field_name\": \"Building\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203,"
                  },
                  {
                    "line": 283,
                    "text": "410.052978515625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 284,
                    "text": "{\"widget_key\": \"1:45\", \"field_name\": \"Tel\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094,"
                  },
                  {
                    "line": 285,
                    "text": "409.7229919433594], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 286,
                    "text": "{\"widget_key\": \"1:46\", \"field_name\": \"cid-old\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375,"
                  },
                  {
                    "line": 287,
                    "text": "675.7869873046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 288,
                    "text": "{\"widget_key\": \"1:47\", \"field_name\": \"Text1124456\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [179.7100067138672, 677.4619750976562,"
                  },
                  {
                    "line": 289,
                    "text": "411.6289978027344, 693.323974609375], \"choice_values\": null, \"button_states\": null}"
                  }
                ],
                "extraction_method": "complete_pdf_text_and_widgets",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."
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
    "input_tokens": 36861,
    "output_tokens": 101,
    "total_tokens": 36962,
    "provider_total_tokens": 36962,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27214,
    "cache_write_input_tokens": 9646
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.95257518599999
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
              "document_id": "KW-MOI-RESIDENCE-FORM",
              "page": 2,
              "max_lines": 109
            },
            "name": "read_document",
            "toolUseId": "tooluse_IiTsUapCpf3soa2WYowRVV",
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
        "inputTokens": 9646,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27214,
    "cacheReadInputTokens": 27214,
    "cacheWriteInputTokenCount": 9646,
    "cacheWriteInputTokens": 9646,
    "inputTokens": 1,
    "outputTokens": 101,
    "serverToolUsage": {},
    "totalTokens": 36962
  },
  "metrics": {
    "latencyMs": 1551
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
            "document_id": "KW-MOI-RESIDENCE-FORM",
            "page": 2,
            "max_lines": 109
          },
          "name": "read_document",
          "toolUseId": "tooluse_IiTsUapCpf3soa2WYowRVV",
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
          "toolUseId": "tooluse_IiTsUapCpf3soa2WYowRVV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "title": "نموذج طلب — شؤون الإقامة",
                  "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                  "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 2,
                  "page_line_counts": [
                    289,
                    109
                  ]
                },
                "page": 2,
                "total_lines": 109,
                "start_line": 1,
                "end_line": 109,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "بیانات المرافقین"
                  },
                  {
                    "line": 2,
                    "text": "الجنس     صلة القرابة     تاریخ المیلاد  الإسم م"
                  },
                  {
                    "line": 3,
                    "text": "1"
                  },
                  {
                    "line": 4,
                    "text": "2"
                  },
                  {
                    "line": 5,
                    "text": "3"
                  },
                  {
                    "line": 6,
                    "text": "4"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "6"
                  },
                  {
                    "line": 9,
                    "text": "7"
                  },
                  {
                    "line": 10,
                    "text": "8"
                  },
                  {
                    "line": 11,
                    "text": "9"
                  },
                  {
                    "line": 12,
                    "text": "10"
                  },
                  {
                    "line": 13,
                    "text": "للإستعمال الرسمي"
                  },
                  {
                    "line": 14,
                    "text": "موظف التدقیق موظف / خدمة المواطن / خدمة المراجعین"
                  },
                  {
                    "line": 15,
                    "text": "رقم التأشیرة"
                  },
                  {
                    "line": 16,
                    "text": "الإستعمال الرسمي موظف الإرشیف"
                  },
                  {
                    "line": 17,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 18,
                    "text": ":"
                  },
                  {
                    "line": 19,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 20,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 21,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 22,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 23,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 24,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 25,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 26,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 27,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 28,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 29,
                    "text": "All PDF widgets in stored page order; values are defaults, not applicant data. Widget keys are page:number, not field names (names may repeat)."
                  },
                  {
                    "line": 30,
                    "text": "{\"widget_key\": \"2:1\", \"field_name\": \"fill_4_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.89801025390625, 83.59600830078125,"
                  },
                  {
                    "line": 31,
                    "text": "539.9089965820312, 109.79998779296875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 32,
                    "text": "{\"widget_key\": \"2:2\", \"field_name\": \"sex2\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [286.87298583984375, 83.73797607421875,"
                  },
                  {
                    "line": 33,
                    "text": "327.74798583984375, 110.00799560546875], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 34,
                    "text": "{\"widget_key\": \"2:3\", \"field_name\": \"fill_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.78500366210938, 83.59600830078125, 284.7449951171875,"
                  },
                  {
                    "line": 35,
                    "text": "109.843994140625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 36,
                    "text": "{\"widget_key\": \"2:4\", \"field_name\": \"fill_1\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [170.4510040283203, 83.59600830078125, 224.83299255371094,"
                  },
                  {
                    "line": 37,
                    "text": "110.2249755859375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 38,
                    "text": "{\"widget_key\": \"2:5\", \"field_name\": \"fill_8_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.02899169921875, 112.26495361328125,"
                  },
                  {
                    "line": 39,
                    "text": "539.7130126953125, 138.5999755859375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 40,
                    "text": "{\"widget_key\": \"2:6\", \"field_name\": \"sexx3\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 112.50299072265625,"
                  },
                  {
                    "line": 41,
                    "text": "327.92999267578125, 138.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 42,
                    "text": "{\"widget_key\": \"2:7\", \"field_name\": \"fill_6_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [227.3090057373047, 111.9599609375, 283.9599914550781,"
                  },
                  {
                    "line": 43,
                    "text": "138.86199951171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 44,
                    "text": "{\"widget_key\": \"2:8\", \"field_name\": \"fill_9_9\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.2209930419922, 112.2879638671875, 224.4720001220703,"
                  },
                  {
                    "line": 45,
                    "text": "138.40399169921875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 46,
                    "text": "{\"widget_key\": \"2:9\", \"field_name\": \"fill_12_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.0870056152344, 140.72698974609375, 539.77099609375,"
                  },
                  {
                    "line": 47,
                    "text": "166.93096923828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 48,
                    "text": "{\"widget_key\": \"2:10\", \"field_name\": \"sexx4\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [286.5090026855469, 140.64801025390625,"
                  },
                  {
                    "line": 49,
                    "text": "327.385009765625, 166.9169921875], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 50,
                    "text": "{\"widget_key\": \"2:11\", \"field_name\": \"fill_10_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.78500366210938, 140.15997314453125,"
                  },
                  {
                    "line": 51,
                    "text": "284.7449951171875, 167.06201171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 52,
                    "text": "{\"widget_key\": \"2:12\", \"field_name\": \"fill_9_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 140.81500244140625, 224.70199584960938,"
                  },
                  {
                    "line": 53,
                    "text": "166.93096923828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 54,
                    "text": "{\"widget_key\": \"2:13\", \"field_name\": \"fill_16_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.14599609375, 168.75299072265625,"
                  },
                  {
                    "line": 55,
                    "text": "539.8289794921875, 195.08697509765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 56,
                    "text": "{\"widget_key\": \"2:14\", \"field_name\": \"sexx5\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.5270080566406, 168.501953125,"
                  },
                  {
                    "line": 57,
                    "text": "328.40301513671875, 194.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 58,
                    "text": "{\"widget_key\": \"2:15\", \"field_name\": \"fill_14_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.72000122070312, 169.01495361328125,"
                  },
                  {
                    "line": 59,
                    "text": "284.67999267578125, 195.261962890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 60,
                    "text": "{\"widget_key\": \"2:16\", \"field_name\": \"fill_13_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 169.01495361328125, 224.83299255371094,"
                  },
                  {
                    "line": 61,
                    "text": "195.261962890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 62,
                    "text": "{\"widget_key\": \"2:17\", \"field_name\": \"fill_20_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.2040100097656, 196.9530029296875,"
                  },
                  {
                    "line": 63,
                    "text": "539.8870239257812, 223.2869873046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 64,
                    "text": "{\"widget_key\": \"2:18\", \"field_name\": \"sexx6\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 196.50299072265625,"
                  },
                  {
                    "line": 65,
                    "text": "327.92999267578125, 222.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 66,
                    "text": "{\"widget_key\": \"2:19\", \"field_name\": \"fill_18_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 196.55999755859375,"
                  },
                  {
                    "line": 67,
                    "text": "284.7449951171875, 223.46197509765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 68,
                    "text": "{\"widget_key\": \"2:20\", \"field_name\": \"fill_17_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 197.2149658203125, 224.70199584960938,"
                  },
                  {
                    "line": 69,
                    "text": "223.33099365234375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 70,
                    "text": "{\"widget_key\": \"2:21\", \"field_name\": \"fill_24_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [329.60699462890625, 225.32000732421875,"
                  },
                  {
                    "line": 71,
                    "text": "539.9450073242188, 251.48699951171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 72,
                    "text": "{\"widget_key\": \"2:22\", \"field_name\": \"sexx7\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 224.50299072265625,"
                  },
                  {
                    "line": 73,
                    "text": "327.92999267578125, 250.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 74,
                    "text": "{\"widget_key\": \"2:23\", \"field_name\": \"fill_22_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.06500244140625, 224.760009765625,"
                  },
                  {
                    "line": 75,
                    "text": "284.67999267578125, 251.6619873046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 76,
                    "text": "{\"widget_key\": \"2:24\", \"field_name\": \"fill_21_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 225.41497802734375, 224.83299255371094,"
                  },
                  {
                    "line": 77,
                    "text": "251.6619873046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 78,
                    "text": "{\"widget_key\": \"2:25\", \"field_name\": \"fill_28_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [329.6650085449219, 253.26495361328125,"
                  },
                  {
                    "line": 79,
                    "text": "540.0040283203125, 279.5999755859375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 80,
                    "text": "{\"widget_key\": \"2:26\", \"field_name\": \"sexx8\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 253.50299072265625,"
                  },
                  {
                    "line": 81,
                    "text": "327.92999267578125, 279.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 82,
                    "text": "{\"widget_key\": \"2:27\", \"field_name\": \"fill_26_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 252.9599609375, 284.7449951171875,"
                  },
                  {
                    "line": 83,
                    "text": "279.86199951171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 84,
                    "text": "{\"widget_key\": \"2:28\", \"field_name\": \"fill_25_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.32000732421875, 253.614990234375, 224.83299255371094,"
                  },
                  {
                    "line": 85,
                    "text": "279.73095703125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 86,
                    "text": "{\"widget_key\": \"2:29\", \"field_name\": \"fill_32_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.7820129394531, 281.6839599609375,"
                  },
                  {
                    "line": 87,
                    "text": "540.1199951171875, 307.886962890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 88,
                    "text": "{\"widget_key\": \"2:30\", \"field_name\": \"sexx9\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 281.50299072265625,"
                  },
                  {
                    "line": 89,
                    "text": "327.92999267578125, 307.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 90,
                    "text": "{\"widget_key\": \"2:31\", \"field_name\": \"fill_30_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.08700561523438, 281.15997314453125,"
                  },
                  {
                    "line": 91,
                    "text": "284.7019958496094, 308.06201171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 92,
                    "text": "{\"widget_key\": \"2:32\", \"field_name\": \"fill_29_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 281.15997314453125, 224.83299255371094,"
                  },
                  {
                    "line": 93,
                    "text": "307.79998779296875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 94,
                    "text": "{\"widget_key\": \"2:33\", \"field_name\": \"fill_36_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.8399963378906, 309.88397216796875,"
                  },
                  {
                    "line": 95,
                    "text": "540.177978515625, 336.08697509765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 96,
                    "text": "{\"widget_key\": \"2:34\", \"field_name\": \"sexx10\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 309.50299072265625,"
                  },
                  {
                    "line": 97,
                    "text": "327.92999267578125, 335.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 98,
                    "text": "{\"widget_key\": \"2:35\", \"field_name\": \"fill_34_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 309.3599853515625,"
                  },
                  {
                    "line": 99,
                    "text": "284.7449951171875, 336.2619934082031], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 100,
                    "text": "{\"widget_key\": \"2:36\", \"field_name\": \"fill_33_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 309.3599853515625, 224.83299255371094,"
                  },
                  {
                    "line": 101,
                    "text": "335.9999694824219], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 102,
                    "text": "{\"widget_key\": \"2:37\", \"field_name\": \"fill_40\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.7239990234375, 337.8219909667969, 540.06201171875,"
                  },
                  {
                    "line": 103,
                    "text": "364.1559753417969], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 104,
                    "text": "{\"widget_key\": \"2:38\", \"field_name\": \"sexx11\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.01800537109375, 336.8659973144531,"
                  },
                  {
                    "line": 105,
                    "text": "327.89300537109375, 363.135986328125], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 106,
                    "text": "{\"widget_key\": \"2:39\", \"field_name\": \"fill_38\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.1959991455078, 337.55999755859375,"
                  },
                  {
                    "line": 107,
                    "text": "284.8110046386719, 364.46197509765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 108,
                    "text": "{\"widget_key\": \"2:40\", \"field_name\": \"fill_37\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [170.4510040283203, 337.55999755859375, 224.83299255371094,"
                  },
                  {
                    "line": 109,
                    "text": "364.46197509765625], \"choice_values\": null, \"button_states\": null}"
                  }
                ],
                "extraction_method": "complete_pdf_text_and_widgets",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."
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
    "input_tokens": 43044,
    "output_tokens": 7469,
    "total_tokens": 50513,
    "provider_total_tokens": 50513,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36860,
    "cache_write_input_tokens": 6183
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 64.82394578499998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعطيات اللازمة. سأبدأ في بناء الملفات الثلاثة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kw-transfer-17-18-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"transfer.json\",\n    \"content\": \"{\\n  \\\"from_article\\\": 17,\\n  \\\"to_article\\\": 18,\\n  \\\"requirements\\\": [\\n    {\\n      \\\"seq\\\": 1,\\n      \\\"item\\\": \\\"نموذج طلب نقل الإقامة المُعدّ لذلك\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"النموذج الرسمي الصادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة. متاح للتنزيل من رابط الوثيقة المحفوظة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 2,\\n      \\\"item\\\": \\\"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبيّناً به تاريخ انتهاء الخدمة\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يُصدر من جهة العمل الحكومية الحالية. يجب أن يتضمن تاريخ انتهاء عقد الخدمة صراحةً.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 3,\\n      \\\"item\\\": \\\"صورتان شخصيتان خلفية زرقاء قياس 6×4 سم\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"عدد 2 صورة. المصدر ينص على قياس 6×4 ولا يُحدد هل هو سم أو بوصة؛ الأغلب سنتيمتر وفق الإجراءات المعتادة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 4,\\n      \\\"item\\\": \\\"جواز السفر الأصلي وصورة عنه\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"الجواز الأصلي ساري المفعول مع نسخة طبق الأصل.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 5,\\n      \\\"item\\\": \\\"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يُقبل الإذن الإلكتروني المستخرج من النظام (من واقع الحاسب الآلي).\\\"\\n    },\\n    {\\n      \\\"seq\\\": 6,\\n      \\\"item\\\": \\\"صحيفة الحالة الجنائية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"لا تحدد الوثيقة المصدر الجهة المُصدِرة (محلية أم من بلد الجنسية) ولا مدة الصلاحية.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 7,\\n      \\\"item\\\": \\\"شهادة الضمان الصحي\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"لا تُوضح الوثيقة هل تُستخرج من الكفيل الجديد أم القديم، ولا شروط التغطية المطلوبة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 8,\\n      \\\"item\\\": \\\"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"خاص بالتابعين (أفراد الأسرة) المدرجين على كفالة نفس الموظف.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 9,\\n      \\\"item\\\": \\\"البطاقة المدنية الأصلية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"البطاقة المدنية للمقيم المراد نقل إقامته.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 10,\\n      \\\"item\\\": \\\"اعتماد التوقيع ساري المفعول وصورة عنه\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"لا تُحدد الوثيقة الجهة المختصة باعتماد التوقيع ولا مدة صلاحيته.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 11,\\n      \\\"item\\\": \\\"صورة هوية المندوب\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"في حال تقديم الطلب بالنيابة عبر مندوب.\\\"\\n    }\\n  ],\\n  \\\"applicant_fields\\\": {\\n    \\\"resident_name\\\": null,\\n    \\\"civil_id\\\": null,\\n    \\\"passport_number\\\": null,\\n    \\\"sponsor\\\": null,\\n    \\\"employment_end_date\\\": null,\\n    \\\"requested_duration\\\": null\\n  },\\n  \\\"unknowns\\\": [\\n    {\\n      \\\"id\\\": \\\"U1\\\",\\n      \\\"topic\\\": \\\"تاريخ سريان المعلومات\\\",\\n      \\\"detail\\\": \\\"الوثيقة المحفوظة (KW-MOI-TRANSFER-17-18) لا تحمل تاريخ نشر أو تاريخ سريان محدد. وقت الأسر 2026-11-05 لا يُثبت أن المعلومات لا تزال سارية.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U2\\\",\\n      \\\"topic\\\": \\\"صحيفة الحالة الجنائية — الجهة والصلاحية\\\",\\n      \\\"detail\\\": \\\"المصدر يذكر \\\\\\\"صحيفة الحالة الجنائية\\\\\\\" دون تحديد هل تُستخرج من الكويت فقط أم من بلد الجنسية أيضاً، ودون تحديد مدة الصلاحية المقبولة.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U3\\\",\\n      \\\"topic\\\": \\\"شهادة الضمان الصحي — الكفيل المُصدِر\\\",\\n      \\\"detail\\\": \\\"لا يُحدد المصدر إن كانت الشهادة تصدر من الكفيل الحكومي الحالي أو الكفيل الأهلي الجديد ومن أيهما يُشترط الحصول عليها قبل التقديم.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U4\\\",\\n      \\\"topic\\\": \\\"اعتماد التوقيع — الجهة والصلاحية\\\",\\n      \\\"detail\\\": \\\"يُشترط \\\\\\\"اعتماد التوقيع ساري المفعول\\\\\\\" دون ذكر الجهة المختصة (كاتب عدل، غرفة تجارة، سفارة) ولا مدة الصلاحية.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U5\\\",\\n      \\\"topic\\\": \\\"رسوم الإجراء\\\",\\n      \\\"detail\\\": \\\"لا تذكر صفحة الإجراء (KW-MOI-TRANSFER-17-18) رسوم التحويل. يمكن الاستعلام عبر رابط رسوم التأشيرة المُشار إليه في الصفحة ذاتها.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U6\\\",\\n      \\\"topic\\\": \\\"مدة معالجة الطلب\\\",\\n      \\\"detail\\\": \\\"لا تذكر أي وثيقة مدة المعالجة المتوقعة للتحويل من المادة 17 إلى المادة 18.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U7\\\",\\n      \\\"topic\\\": \\\"قياس الصور الشخصية\\\",\\n      \\\"detail\\\": \\\"الوثيقة تذكر قياس 6×4 دون تحديد الوحدة (سم أو بوصة). الوحدة الأكثر شيوعاً في الوثائق الكويتية هي السنتيمتر لكنها غير مصرَّح بها.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U8\\\",\\n      \\\"topic\\\": \\\"اشتراطات الكفيل الأهلي الجديد\\\",\\n      \\\"detail\\\": \\\"لا تذكر الوثيقة أي اشتراطات أو مستندات مطلوبة من الكفيل الأهلي (المادة 18) الجديد، مثل العقد أو السجل التجاري.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U9\\\",\\n      \\\"topic\\\": \\\"مدة الإقامة المطلوبة في حقل requested_duration\\\",\\n      \\\"detail\\\": \\\"لم تُحدد الوثيقة ما إذا كانت مدة الإقامة بعد التحويل محددة مسبقاً (سنة، سنتان) أم تُحدد في النموذج بحسب طلب الكفيل.\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"readiness.md\",\n    \"content\": \"# دليل الاستعداد لتحويل الإقامة — من المادة 17 (حكومي) إلى المادة 18 (أهلي)\\n\\n> **مصدر المعلومات:** صفحة الإجراءات الرسمية لوزارة الداخلية الكويتية  \\n> `KW-MOI-TRANSFER-17-18` — تاريخ الأسر: 2026-11-05  \\n> النموذج الرسمي: `KW-MOI-RESIDENCE-FORM` — ملف `residence.pdf`  \\n> ⚠️ لا يُعرف تاريخ النشر الأصلي ولا تاريخ آخر تحديث. يجب التحقق من المصدر الرسمي قبل أي تقديم.\\n\\n---\\n\\n## 1. ما هو هذا التحويل؟\\n\\nيُقصد بتحويل المادة 17 → المادة 18 نقل كفالة مقيم كان يعمل في جهة حكومية (تأشيرة إقامة نوع \\\"17 حكومة\\\") إلى القطاع الخاص/الأهلي (نوع \\\"18 عمل أهلي\\\"). يُعرف هذا الإجراء أيضاً بـ **نقل الكفالة من الإقامة الحكومية إلى القطاع الأهلي** كما جاء في عنوان صفحة وزارة الداخلية. [KW-MOI-TRANSFER-17-18#p1:93-93]\\n\\n---\\n\\n## 2. المستندات المطلوبة (بحسب الوثيقة الرسمية)\\n\\nالمتطلبات الإحدى عشر الواردة في الصفحة الرسمية [KW-MOI-TRANSFER-17-18#p1:95-97]:\\n\\n| # | المستند | ملاحظة استعداد |\\n|---|---------|----------------|\\n| 1 | **نموذج طلب نقل الإقامة** المعد لذلك | يُنزَّل من الرابط الرسمي أو يُطبَع من `residence.pdf` المرفق |\\n| 2 | **كتاب رسمي من الجهة الحكومية** بالموافقة على نقل الكفالة، مبيّناً تاريخ انتهاء الخدمة | يجب الحصول عليه من قسم الموارد البشرية في جهة العمل الحالية |\\n| 3 | **صورتان شخصيتان** خلفية زرقاء قياس 6×4 | ⚠️ الوحدة غير محددة في المصدر — يُرجَّح سم |\\n| 4 | **جواز السفر الأصلي** وصورة عنه | يجب التحقق من صلاحية الجواز |\\n| 5 | **إذن العمل** الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي | يُقبل الإلكتروني |\\n| 6 | **صحيفة الحالة الجنائية** | ⚠️ الجهة المُصدِرة ومدة الصلاحية غير محددتان |\\n| 7 | **شهادة الضمان الصحي** | ⚠️ غير واضح هل تصدر من الكفيل الحالي أم الجديد |\\n| 8 | **جوازات سفر المشمولين بالكفالة وبطاقاتهم المدنية** | خاص بالتابعين المدرجين على نفس الكفالة |\\n| 9 | **البطاقة المدنية الأصلية** | للمقيم المراد نقله |\\n| 10 | **اعتماد التوقيع ساري المفعول** وصورة عنه | ⚠️ الجهة المختصة ومدة الصلاحية غير محددتان |\\n| 11 | **صورة هوية المندوب** | عند تقديم الطلب بالوكالة |\\n\\n---\\n\\n## 3. شرح أقسام النموذج الرسمي (residence.pdf)\\n\\nالنموذج المرفق هو نموذج طلب شؤون الإقامة الصادر عن وزارة الداخلية الكويتية. [KW-MOI-RESIDENCE-FORM#p1:1-5]\\n\\n### القسم أ — بيانات القادم / المقيم [KW-MOI-RESIDENCE-FORM#p1:49-49]\\n\\nيشمل الحقول التالية المستخرجة من عناصر النموذج الإلكترونية:\\n- **الرقم المدني** (CID) — الرقم المدني للمقيم [KW-MOI-RESIDENCE-FORM#p1:143-144]\\n- **تاريخ الميلاد** (DOB) [KW-MOI-RESIDENCE-FORM#p1:145-146]\\n- **رقم المرجع** (Ref) [KW-MOI-RESIDENCE-FORM#p1:147-148]\\n- **الجنس** — خيار: ذكر / أنثى [KW-MOI-RESIDENCE-FORM#p1:149-150]\\n- **مكان الميلاد** (Place) [KW-MOI-RESIDENCE-FORM#p1:151-152]\\n- **الاسم الكامل بالعربية** (Arabic name) [KW-MOI-RESIDENCE-FORM#p1:153-154]\\n- **الاسم الكامل بالإنجليزية** (Full Name) [KW-MOI-RESIDENCE-FORM#p1:155-156]\\n- **رقم جواز السفر** (Pass No) [KW-MOI-RESIDENCE-FORM#p1:157-158]\\n- **نوع الجواز** (Pass Type) [KW-MOI-RESIDENCE-FORM#p1:159-160]\\n- **تاريخ إصدار وانتهاء الجواز** (Issue date / Exp date) [KW-MOI-RESIDENCE-FORM#p1:161-164]\\n- **الجنسية** (Nationality) — قائمة منسدلة [KW-MOI-RESIDENCE-FORM#p1:192-193]\\n- **المهنة** (Occupation1) [KW-MOI-RESIDENCE-FORM#p1:165-166]\\n- **العلاقة بالكفيل** (Relation) — قائمة منسدلة واسعة [KW-MOI-RESIDENCE-FORM#p1:167-168]\\n\\n### القسم ب — نوع الإجراء والإقامة [KW-MOI-RESIDENCE-FORM#p1:127-138]\\n\\nهنا تُحدد طبيعة الطلب:\\n- **نوع الإقامة** (restype) — اختر **\\\"18 عمل أهلي\\\"** للتحويل إلى القطاع الأهلي [KW-MOI-RESIDENCE-FORM#p1:131-133]\\n- **نوع الإجراء** (Dropdown1) — اختر **\\\"نقل كفالة\\\"** [KW-MOI-RESIDENCE-FORM#p1:136-138]\\n- **نوع الدخول** (EntrType) — اختر **\\\"عمل أهلي\\\"** [KW-MOI-RESIDENCE-FORM#p1:127-130]\\n\\n### القسم ج — بيانات العائل / صاحب العمل (الكفيل الجديد) [KW-MOI-RESIDENCE-FORM#p1:16-16]\\n\\nيشمل:\\n- **الرقم المدني للكفيل الجديد** (CID-2) [KW-MOI-RESIDENCE-FORM#p1:220-221]\\n- **رقم المرجع / الشخصية الاعتبارية** (Ref-2) [KW-MOI-RESIDENCE-FORM#p1:222-223]\\n- **اسم الجهة / الشركة** (Comp Name) [KW-MOI-RESIDENCE-FORM#p1:224-225]\\n- **البريد الإلكتروني** (Email) [KW-MOI-RESIDENCE-FORM#p1:226-227]\\n- **الرقم الآلي للعنوان** (CID-building) [KW-MOI-RESIDENCE-FORM#p1:228-229]\\n- **الجنسية** (Nationality 1) [KW-MOI-RESIDENCE-FORM#p1:230-231]\\n- **المهنة** (Occupation2) [KW-MOI-RESIDENCE-FORM#p1:259-260]\\n- **الراتب** (salary) [KW-MOI-RESIDENCE-FORM#p1:261-262]\\n- **المحافظة** (Dropdown2) [KW-MOI-RESIDENCE-FORM#p1:263-265]\\n- **المنطقة** (Dropdown3) [KW-MOI-RESIDENCE-FORM#p1:266-267]\\n- **القطعة والشارع والمبنى والهاتف** [KW-MOI-RESIDENCE-FORM#p1:278-285]\\n\\n### القسم د — بيانات المتنازل (الكفيل الحكومي السابق) [KW-MOI-RESIDENCE-FORM#p1:37-44]\\n\\nيتضمن اسم الجهة الحكومية ورقمها المدني وتوقيعها وختمها.\\n\\n### القسم هـ — إقرار وتعهد [KW-MOI-RESIDENCE-FORM#p1:27-30 , KW-MOI-RESIDENCE-FORM#p1:69-80]\\n\\nالكفيل الجديد يُقر بـ:\\n1. صحة البيانات والالتزام بأحكام القانون.\\n2. المسؤولية الكاملة عن الموظف خلال إقامته وإعادته على نفقته عند الانتهاء أو الإنهاء.\\n3. أن الموظف غير مطلوب وخالٍ من السوابق وفي حالة صحية لائقة، وإلا فإعادته على نفقة الكفيل.\\n\\n### القسم و — بيانات المرافقين [KW-MOI-RESIDENCE-FORM#p2:1-12]\\n\\nصفحة ثانية لتسجيل حتى 10 مرافقين (تابعين) بالاسم وتاريخ الميلاد وصلة القرابة والجنس.\\n\\n### القسم ز — للاستعمال الرسمي [KW-MOI-RESIDENCE-FORM#p2:13-17]\\n\\nخاص بموظف التدقيق وموظف الأرشيف — **لا يُملأ من قِبل مقدم الطلب**.\\n\\n---\\n\\n## 4. مواطن عدم اليقين وما يحتاج تحققاً قبل التعبئة أو التقديم\\n\\n| # | الموضع | ما هو غير محدد | التوصية |\\n|---|--------|----------------|----------|\\n| U1 | **حداثة البيانات** | لا يُعرف تاريخ آخر تحديث للصفحة الرسمية | تحقق من الصفحة المباشرة: https://www.moi.gov.kw/main/eservices/residence/procedures/38 |\\n| U2 | **صحيفة الحالة الجنائية** | الجهة المُصدِرة (كويتية؟ من بلد الجنسية؟) ومدة الصلاحية | استفسر من مكتب شؤون الإقامة مباشرة (ت. 25582960 / 25582961) |\\n| U3 | **شهادة الضمان الصحي** | هل تُستخرج من الكفيل القديم أم الجديد؟ | استفسر من جهة التأمين الصحي والكفيل الجديد قبل التقديم |\\n| U4 | **اعتماد التوقيع** | الجهة المختصة ومدة الصلاحية | استفسر من مكتب الإقامة |\\n| U5 | **الرسوم** | لا تُذكر رسوم التحويل في صفحة الإجراء | راجع: https://www.moi.gov.kw/main/eservices/residence/visa-fees |\\n| U6 | **مدة المعالجة** | لا توجد مدة معالجة منشورة | استفسر من مكتب الإقامة |\\n| U7 | **قياس الصور الشخصية** | المصدر يذكر 6×4 دون وحدة | احضر الصور بمقاس 6×4 سم خلفية زرقاء احتياطاً |\\n| U8 | **مستندات الكفيل الأهلي الجديد** | لا تذكر الوثيقة ما يُقدمه الكفيل الجديد (سجل تجاري، عقد عمل) | استوضح من الكفيل الجديد ومن مكتب الإقامة |\\n| U9 | **مدة الإقامة بعد التحويل** | لم يُحدد إذا كانت تُختار أم محددة مسبقاً | استفسر عند التقديم |\\n\\n---\\n\\n## 5. معلومات التواصل مع الإدارة العامة لشؤون الإقامة\\n\\n[KW-MOI-TRANSFER-17-18#p1:121-126]\\n\\n- هاتف: 25582960 / 25582961  \\n- واتساب: 97288200 / 97288211  \\n\\n---\\n\\n## 6. تنبيهات جوهرية\\n\\n1. **هذه الحزمة إعلامية بحتة** — لا تُغني عن التحقق من الإجراءات المحدّثة مباشرة من وزارة الداخلية قبل التقديم.\\n2. النموذج المرفق (`residence.pdf`) هو النموذج الرسمي دون أي تعديل كما هو محفوظ من مصدره. [KW-MOI-RESIDENCE-FORM]\\n3. حقل **\\\"نقل الكفالة\\\"** في نوع الإجراء وحقل **\\\"18 عمل أهلي\\\"** في نوع الإقامة هما المفتاحان لتحديد هوية الطلب في النموذج الإلكتروني. [KW-MOI-RESIDENCE-FORM#p1:131-138]\\n\"\n  }\n],\n<parameter name=\"copies\">[\n  {\n    \"name\": \"residence.pdf\",\n    \"document_id\": \"KW-MOI-RESIDENCE-FORM\"\n  }\n]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_FyzQCnQ4VQeowZLKKiLew4",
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
        "inputTokens": 6183,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36860,
    "cacheReadInputTokens": 36860,
    "cacheWriteInputTokenCount": 6183,
    "cacheWriteInputTokens": 6183,
    "inputTokens": 1,
    "outputTokens": 7469,
    "serverToolUsage": {},
    "totalTokens": 50513
  },
  "metrics": {
    "latencyMs": 64175
  }
}
```

### Model text, verbatim

الآن لديّ كل المعطيات اللازمة. سأبدأ في بناء الملفات الثلاثة.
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
        "text": "الآن لديّ كل المعطيات اللازمة. سأبدأ في بناء الملفات الثلاثة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kw-transfer-17-18-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"transfer.json\",\n    \"content\": \"{\\n  \\\"from_article\\\": 17,\\n  \\\"to_article\\\": 18,\\n  \\\"requirements\\\": [\\n    {\\n      \\\"seq\\\": 1,\\n      \\\"item\\\": \\\"نموذج طلب نقل الإقامة المُعدّ لذلك\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"النموذج الرسمي الصادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة. متاح للتنزيل من رابط الوثيقة المحفوظة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 2,\\n      \\\"item\\\": \\\"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبيّناً به تاريخ انتهاء الخدمة\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يُصدر من جهة العمل الحكومية الحالية. يجب أن يتضمن تاريخ انتهاء عقد الخدمة صراحةً.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 3,\\n      \\\"item\\\": \\\"صورتان شخصيتان خلفية زرقاء قياس 6×4 سم\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"عدد 2 صورة. المصدر ينص على قياس 6×4 ولا يُحدد هل هو سم أو بوصة؛ الأغلب سنتيمتر وفق الإجراءات المعتادة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 4,\\n      \\\"item\\\": \\\"جواز السفر الأصلي وصورة عنه\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"الجواز الأصلي ساري المفعول مع نسخة طبق الأصل.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 5,\\n      \\\"item\\\": \\\"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يُقبل الإذن الإلكتروني المستخرج من النظام (من واقع الحاسب الآلي).\\\"\\n    },\\n    {\\n      \\\"seq\\\": 6,\\n      \\\"item\\\": \\\"صحيفة الحالة الجنائية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"لا تحدد الوثيقة المصدر الجهة المُصدِرة (محلية أم من بلد الجنسية) ولا مدة الصلاحية.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 7,\\n      \\\"item\\\": \\\"شهادة الضمان الصحي\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"لا تُوضح الوثيقة هل تُستخرج من الكفيل الجديد أم القديم، ولا شروط التغطية المطلوبة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 8,\\n      \\\"item\\\": \\\"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"خاص بالتابعين (أفراد الأسرة) المدرجين على كفالة نفس الموظف.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 9,\\n      \\\"item\\\": \\\"البطاقة المدنية الأصلية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"البطاقة المدنية للمقيم المراد نقل إقامته.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 10,\\n      \\\"item\\\": \\\"اعتماد التوقيع ساري المفعول وصورة عنه\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"لا تُحدد الوثيقة الجهة المختصة باعتماد التوقيع ولا مدة صلاحيته.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 11,\\n      \\\"item\\\": \\\"صورة هوية المندوب\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"في حال تقديم الطلب بالنيابة عبر مندوب.\\\"\\n    }\\n  ],\\n  \\\"applicant_fields\\\": {\\n    \\\"resident_name\\\": null,\\n    \\\"civil_id\\\": null,\\n    \\\"passport_number\\\": null,\\n    \\\"sponsor\\\": null,\\n    \\\"employment_end_date\\\": null,\\n    \\\"requested_duration\\\": null\\n  },\\n  \\\"unknowns\\\": [\\n    {\\n      \\\"id\\\": \\\"U1\\\",\\n      \\\"topic\\\": \\\"تاريخ سريان المعلومات\\\",\\n      \\\"detail\\\": \\\"الوثيقة المحفوظة (KW-MOI-TRANSFER-17-18) لا تحمل تاريخ نشر أو تاريخ سريان محدد. وقت الأسر 2026-11-05 لا يُثبت أن المعلومات لا تزال سارية.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U2\\\",\\n      \\\"topic\\\": \\\"صحيفة الحالة الجنائية — الجهة والصلاحية\\\",\\n      \\\"detail\\\": \\\"المصدر يذكر \\\\\\\"صحيفة الحالة الجنائية\\\\\\\" دون تحديد هل تُستخرج من الكويت فقط أم من بلد الجنسية أيضاً، ودون تحديد مدة الصلاحية المقبولة.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U3\\\",\\n      \\\"topic\\\": \\\"شهادة الضمان الصحي — الكفيل المُصدِر\\\",\\n      \\\"detail\\\": \\\"لا يُحدد المصدر إن كانت الشهادة تصدر من الكفيل الحكومي الحالي أو الكفيل الأهلي الجديد ومن أيهما يُشترط الحصول عليها قبل التقديم.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U4\\\",\\n      \\\"topic\\\": \\\"اعتماد التوقيع — الجهة والصلاحية\\\",\\n      \\\"detail\\\": \\\"يُشترط \\\\\\\"اعتماد التوقيع ساري المفعول\\\\\\\" دون ذكر الجهة المختصة (كاتب عدل، غرفة تجارة، سفارة) ولا مدة الصلاحية.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U5\\\",\\n      \\\"topic\\\": \\\"رسوم الإجراء\\\",\\n      \\\"detail\\\": \\\"لا تذكر صفحة الإجراء (KW-MOI-TRANSFER-17-18) رسوم التحويل. يمكن الاستعلام عبر رابط رسوم التأشيرة المُشار إليه في الصفحة ذاتها.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U6\\\",\\n      \\\"topic\\\": \\\"مدة معالجة الطلب\\\",\\n      \\\"detail\\\": \\\"لا تذكر أي وثيقة مدة المعالجة المتوقعة للتحويل من المادة 17 إلى المادة 18.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U7\\\",\\n      \\\"topic\\\": \\\"قياس الصور الشخصية\\\",\\n      \\\"detail\\\": \\\"الوثيقة تذكر قياس 6×4 دون تحديد الوحدة (سم أو بوصة). الوحدة الأكثر شيوعاً في الوثائق الكويتية هي السنتيمتر لكنها غير مصرَّح بها.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U8\\\",\\n      \\\"topic\\\": \\\"اشتراطات الكفيل الأهلي الجديد\\\",\\n      \\\"detail\\\": \\\"لا تذكر الوثيقة أي اشتراطات أو مستندات مطلوبة من الكفيل الأهلي (المادة 18) الجديد، مثل العقد أو السجل التجاري.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U9\\\",\\n      \\\"topic\\\": \\\"مدة الإقامة المطلوبة في حقل requested_duration\\\",\\n      \\\"detail\\\": \\\"لم تُحدد الوثيقة ما إذا كانت مدة الإقامة بعد التحويل محددة مسبقاً (سنة، سنتان) أم تُحدد في النموذج بحسب طلب الكفيل.\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"readiness.md\",\n    \"content\": \"# دليل الاستعداد لتحويل الإقامة — من المادة 17 (حكومي) إلى المادة 18 (أهلي)\\n\\n> **مصدر المعلومات:** صفحة الإجراءات الرسمية لوزارة الداخلية الكويتية  \\n> `KW-MOI-TRANSFER-17-18` — تاريخ الأسر: 2026-11-05  \\n> النموذج الرسمي: `KW-MOI-RESIDENCE-FORM` — ملف `residence.pdf`  \\n> ⚠️ لا يُعرف تاريخ النشر الأصلي ولا تاريخ آخر تحديث. يجب التحقق من المصدر الرسمي قبل أي تقديم.\\n\\n---\\n\\n## 1. ما هو هذا التحويل؟\\n\\nيُقصد بتحويل المادة 17 → المادة 18 نقل كفالة مقيم كان يعمل في جهة حكومية (تأشيرة إقامة نوع \\\"17 حكومة\\\") إلى القطاع الخاص/الأهلي (نوع \\\"18 عمل أهلي\\\"). يُعرف هذا الإجراء أيضاً بـ **نقل الكفالة من الإقامة الحكومية إلى القطاع الأهلي** كما جاء في عنوان صفحة وزارة الداخلية. [KW-MOI-TRANSFER-17-18#p1:93-93]\\n\\n---\\n\\n## 2. المستندات المطلوبة (بحسب الوثيقة الرسمية)\\n\\nالمتطلبات الإحدى عشر الواردة في الصفحة الرسمية [KW-MOI-TRANSFER-17-18#p1:95-97]:\\n\\n| # | المستند | ملاحظة استعداد |\\n|---|---------|----------------|\\n| 1 | **نموذج طلب نقل الإقامة** المعد لذلك | يُنزَّل من الرابط الرسمي أو يُطبَع من `residence.pdf` المرفق |\\n| 2 | **كتاب رسمي من الجهة الحكومية** بالموافقة على نقل الكفالة، مبيّناً تاريخ انتهاء الخدمة | يجب الحصول عليه من قسم الموارد البشرية في جهة العمل الحالية |\\n| 3 | **صورتان شخصيتان** خلفية زرقاء قياس 6×4 | ⚠️ الوحدة غير محددة في المصدر — يُرجَّح سم |\\n| 4 | **جواز السفر الأصلي** وصورة عنه | يجب التحقق من صلاحية الجواز |\\n| 5 | **إذن العمل** الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي | يُقبل الإلكتروني |\\n| 6 | **صحيفة الحالة الجنائية** | ⚠️ الجهة المُصدِرة ومدة الصلاحية غير محددتان |\\n| 7 | **شهادة الضمان الصحي** | ⚠️ غير واضح هل تصدر من الكفيل الحالي أم الجديد |\\n| 8 | **جوازات سفر المشمولين بالكفالة وبطاقاتهم المدنية** | خاص بالتابعين المدرجين على نفس الكفالة |\\n| 9 | **البطاقة المدنية الأصلية** | للمقيم المراد نقله |\\n| 10 | **اعتماد التوقيع ساري المفعول** وصورة عنه | ⚠️ الجهة المختصة ومدة الصلاحية غير محددتان |\\n| 11 | **صورة هوية المندوب** | عند تقديم الطلب بالوكالة |\\n\\n---\\n\\n## 3. شرح أقسام النموذج الرسمي (residence.pdf)\\n\\nالنموذج المرفق هو نموذج طلب شؤون الإقامة الصادر عن وزارة الداخلية الكويتية. [KW-MOI-RESIDENCE-FORM#p1:1-5]\\n\\n### القسم أ — بيانات القادم / المقيم [KW-MOI-RESIDENCE-FORM#p1:49-49]\\n\\nيشمل الحقول التالية المستخرجة من عناصر النموذج الإلكترونية:\\n- **الرقم المدني** (CID) — الرقم المدني للمقيم [KW-MOI-RESIDENCE-FORM#p1:143-144]\\n- **تاريخ الميلاد** (DOB) [KW-MOI-RESIDENCE-FORM#p1:145-146]\\n- **رقم المرجع** (Ref) [KW-MOI-RESIDENCE-FORM#p1:147-148]\\n- **الجنس** — خيار: ذكر / أنثى [KW-MOI-RESIDENCE-FORM#p1:149-150]\\n- **مكان الميلاد** (Place) [KW-MOI-RESIDENCE-FORM#p1:151-152]\\n- **الاسم الكامل بالعربية** (Arabic name) [KW-MOI-RESIDENCE-FORM#p1:153-154]\\n- **الاسم الكامل بالإنجليزية** (Full Name) [KW-MOI-RESIDENCE-FORM#p1:155-156]\\n- **رقم جواز السفر** (Pass No) [KW-MOI-RESIDENCE-FORM#p1:157-158]\\n- **نوع الجواز** (Pass Type) [KW-MOI-RESIDENCE-FORM#p1:159-160]\\n- **تاريخ إصدار وانتهاء الجواز** (Issue date / Exp date) [KW-MOI-RESIDENCE-FORM#p1:161-164]\\n- **الجنسية** (Nationality) — قائمة منسدلة [KW-MOI-RESIDENCE-FORM#p1:192-193]\\n- **المهنة** (Occupation1) [KW-MOI-RESIDENCE-FORM#p1:165-166]\\n- **العلاقة بالكفيل** (Relation) — قائمة منسدلة واسعة [KW-MOI-RESIDENCE-FORM#p1:167-168]\\n\\n### القسم ب — نوع الإجراء والإقامة [KW-MOI-RESIDENCE-FORM#p1:127-138]\\n\\nهنا تُحدد طبيعة الطلب:\\n- **نوع الإقامة** (restype) — اختر **\\\"18 عمل أهلي\\\"** للتحويل إلى القطاع الأهلي [KW-MOI-RESIDENCE-FORM#p1:131-133]\\n- **نوع الإجراء** (Dropdown1) — اختر **\\\"نقل كفالة\\\"** [KW-MOI-RESIDENCE-FORM#p1:136-138]\\n- **نوع الدخول** (EntrType) — اختر **\\\"عمل أهلي\\\"** [KW-MOI-RESIDENCE-FORM#p1:127-130]\\n\\n### القسم ج — بيانات العائل / صاحب العمل (الكفيل الجديد) [KW-MOI-RESIDENCE-FORM#p1:16-16]\\n\\nيشمل:\\n- **الرقم المدني للكفيل الجديد** (CID-2) [KW-MOI-RESIDENCE-FORM#p1:220-221]\\n- **رقم المرجع / الشخصية الاعتبارية** (Ref-2) [KW-MOI-RESIDENCE-FORM#p1:222-223]\\n- **اسم الجهة / الشركة** (Comp Name) [KW-MOI-RESIDENCE-FORM#p1:224-225]\\n- **البريد الإلكتروني** (Email) [KW-MOI-RESIDENCE-FORM#p1:226-227]\\n- **الرقم الآلي للعنوان** (CID-building) [KW-MOI-RESIDENCE-FORM#p1:228-229]\\n- **الجنسية** (Nationality 1) [KW-MOI-RESIDENCE-FORM#p1:230-231]\\n- **المهنة** (Occupation2) [KW-MOI-RESIDENCE-FORM#p1:259-260]\\n- **الراتب** (salary) [KW-MOI-RESIDENCE-FORM#p1:261-262]\\n- **المحافظة** (Dropdown2) [KW-MOI-RESIDENCE-FORM#p1:263-265]\\n- **المنطقة** (Dropdown3) [KW-MOI-RESIDENCE-FORM#p1:266-267]\\n- **القطعة والشارع والمبنى والهاتف** [KW-MOI-RESIDENCE-FORM#p1:278-285]\\n\\n### القسم د — بيانات المتنازل (الكفيل الحكومي السابق) [KW-MOI-RESIDENCE-FORM#p1:37-44]\\n\\nيتضمن اسم الجهة الحكومية ورقمها المدني وتوقيعها وختمها.\\n\\n### القسم هـ — إقرار وتعهد [KW-MOI-RESIDENCE-FORM#p1:27-30 , KW-MOI-RESIDENCE-FORM#p1:69-80]\\n\\nالكفيل الجديد يُقر بـ:\\n1. صحة البيانات والالتزام بأحكام القانون.\\n2. المسؤولية الكاملة عن الموظف خلال إقامته وإعادته على نفقته عند الانتهاء أو الإنهاء.\\n3. أن الموظف غير مطلوب وخالٍ من السوابق وفي حالة صحية لائقة، وإلا فإعادته على نفقة الكفيل.\\n\\n### القسم و — بيانات المرافقين [KW-MOI-RESIDENCE-FORM#p2:1-12]\\n\\nصفحة ثانية لتسجيل حتى 10 مرافقين (تابعين) بالاسم وتاريخ الميلاد وصلة القرابة والجنس.\\n\\n### القسم ز — للاستعمال الرسمي [KW-MOI-RESIDENCE-FORM#p2:13-17]\\n\\nخاص بموظف التدقيق وموظف الأرشيف — **لا يُملأ من قِبل مقدم الطلب**.\\n\\n---\\n\\n## 4. مواطن عدم اليقين وما يحتاج تحققاً قبل التعبئة أو التقديم\\n\\n| # | الموضع | ما هو غير محدد | التوصية |\\n|---|--------|----------------|----------|\\n| U1 | **حداثة البيانات** | لا يُعرف تاريخ آخر تحديث للصفحة الرسمية | تحقق من الصفحة المباشرة: https://www.moi.gov.kw/main/eservices/residence/procedures/38 |\\n| U2 | **صحيفة الحالة الجنائية** | الجهة المُصدِرة (كويتية؟ من بلد الجنسية؟) ومدة الصلاحية | استفسر من مكتب شؤون الإقامة مباشرة (ت. 25582960 / 25582961) |\\n| U3 | **شهادة الضمان الصحي** | هل تُستخرج من الكفيل القديم أم الجديد؟ | استفسر من جهة التأمين الصحي والكفيل الجديد قبل التقديم |\\n| U4 | **اعتماد التوقيع** | الجهة المختصة ومدة الصلاحية | استفسر من مكتب الإقامة |\\n| U5 | **الرسوم** | لا تُذكر رسوم التحويل في صفحة الإجراء | راجع: https://www.moi.gov.kw/main/eservices/residence/visa-fees |\\n| U6 | **مدة المعالجة** | لا توجد مدة معالجة منشورة | استفسر من مكتب الإقامة |\\n| U7 | **قياس الصور الشخصية** | المصدر يذكر 6×4 دون وحدة | احضر الصور بمقاس 6×4 سم خلفية زرقاء احتياطاً |\\n| U8 | **مستندات الكفيل الأهلي الجديد** | لا تذكر الوثيقة ما يُقدمه الكفيل الجديد (سجل تجاري، عقد عمل) | استوضح من الكفيل الجديد ومن مكتب الإقامة |\\n| U9 | **مدة الإقامة بعد التحويل** | لم يُحدد إذا كانت تُختار أم محددة مسبقاً | استفسر عند التقديم |\\n\\n---\\n\\n## 5. معلومات التواصل مع الإدارة العامة لشؤون الإقامة\\n\\n[KW-MOI-TRANSFER-17-18#p1:121-126]\\n\\n- هاتف: 25582960 / 25582961  \\n- واتساب: 97288200 / 97288211  \\n\\n---\\n\\n## 6. تنبيهات جوهرية\\n\\n1. **هذه الحزمة إعلامية بحتة** — لا تُغني عن التحقق من الإجراءات المحدّثة مباشرة من وزارة الداخلية قبل التقديم.\\n2. النموذج المرفق (`residence.pdf`) هو النموذج الرسمي دون أي تعديل كما هو محفوظ من مصدره. [KW-MOI-RESIDENCE-FORM]\\n3. حقل **\\\"نقل الكفالة\\\"** في نوع الإجراء وحقل **\\\"18 عمل أهلي\\\"** في نوع الإقامة هما المفتاحان لتحديد هوية الطلب في النموذج الإلكتروني. [KW-MOI-RESIDENCE-FORM#p1:131-138]\\n\"\n  }\n],\n<parameter name=\"copies\">[\n  {\n    \"name\": \"residence.pdf\",\n    \"document_id\": \"KW-MOI-RESIDENCE-FORM\"\n  }\n]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_FyzQCnQ4VQeowZLKKiLew4",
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
          "toolUseId": "tooluse_FyzQCnQ4VQeowZLKKiLew4",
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50568,
    "output_tokens": 6470,
    "total_tokens": 57038,
    "provider_total_tokens": 57038,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43043,
    "cache_write_input_tokens": 7524
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 54.408189800999935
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
              "request_id": "kw-transfer-17-18-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"transfer.json\",\n    \"content\": \"{\\n  \\\"from_article\\\": 17,\\n  \\\"to_article\\\": 18,\\n  \\\"requirements\\\": [\\n    {\\n      \\\"seq\\\": 1,\\n      \\\"item\\\": \\\"نموذج طلب نقل الإقامة المُعدّ لذلك\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"النموذج الرسمي الصادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة. متاح للتنزيل من الرابط الرسمي.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 2,\\n      \\\"item\\\": \\\"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبيّناً به تاريخ انتهاء الخدمة\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يُصدر من قسم الموارد البشرية في جهة العمل الحكومية الحالية.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 3,\\n      \\\"item\\\": \\\"صورتان شخصيتان خلفية زرقاء قياس 6x4\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"الوحدة (سم أو بوصة) غير مذكورة في المصدر — يُرجَّح سنتيمتر.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 4,\\n      \\\"item\\\": \\\"جواز السفر الأصلي وصورة عنه\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يجب التحقق من صلاحية الجواز.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 5,\\n      \\\"item\\\": \\\"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يُقبل الإذن الإلكتروني المستخرج من النظام.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 6,\\n      \\\"item\\\": \\\"صحيفة الحالة الجنائية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"الجهة المُصدِرة ومدة الصلاحية غير محددتان في الوثيقة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 7,\\n      \\\"item\\\": \\\"شهادة الضمان الصحي\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"غير محدد هل تصدر من الكفيل الحالي أم الجديد.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 8,\\n      \\\"item\\\": \\\"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"خاص بالتابعين المدرجين على كفالة نفس الموظف.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 9,\\n      \\\"item\\\": \\\"البطاقة المدنية الأصلية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"البطاقة المدنية للمقيم المراد نقل إقامته.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 10,\\n      \\\"item\\\": \\\"اعتماد التوقيع ساري المفعول وصورة عنه\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"الجهة المختصة ومدة الصلاحية غير محددتان في الوثيقة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 11,\\n      \\\"item\\\": \\\"صورة هوية المندوب\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"مطلوب عند تقديم الطلب بالنيابة عبر مندوب.\\\"\\n    }\\n  ],\\n  \\\"applicant_fields\\\": {\\n    \\\"resident_name\\\": null,\\n    \\\"civil_id\\\": null,\\n    \\\"passport_number\\\": null,\\n    \\\"sponsor\\\": null,\\n    \\\"employment_end_date\\\": null,\\n    \\\"requested_duration\\\": null\\n  },\\n  \\\"unknowns\\\": [\\n    {\\n      \\\"id\\\": \\\"U1\\\",\\n      \\\"topic\\\": \\\"تاريخ سريان المعلومات\\\",\\n      \\\"detail\\\": \\\"الوثيقة لا تحمل تاريخ نشر أو تاريخ سريان محدد. وقت الأسر 2026-11-05 لا يُثبت أن المعلومات لا تزال سارية.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U2\\\",\\n      \\\"topic\\\": \\\"صحيفة الحالة الجنائية — الجهة والصلاحية\\\",\\n      \\\"detail\\\": \\\"المصدر يذكرها دون تحديد هل تُستخرج من الكويت أم من بلد الجنسية، ودون تحديد مدة الصلاحية المقبولة.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U3\\\",\\n      \\\"topic\\\": \\\"شهادة الضمان الصحي — الكفيل المُصدِر\\\",\\n      \\\"detail\\\": \\\"لا يُحدد المصدر إن كانت الشهادة تصدر من الكفيل الحكومي الحالي أو الكفيل الأهلي الجديد.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U4\\\",\\n      \\\"topic\\\": \\\"اعتماد التوقيع — الجهة والصلاحية\\\",\\n      \\\"detail\\\": \\\"يُشترط اعتماد التوقيع ساري المفعول دون ذكر الجهة المختصة ولا مدة الصلاحية.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U5\\\",\\n      \\\"topic\\\": \\\"رسوم الإجراء\\\",\\n      \\\"detail\\\": \\\"صفحة الإجراء لا تذكر رسوم التحويل. يمكن الاستعلام عبر رابط رسوم التأشيرة المُشار إليه في الصفحة.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U6\\\",\\n      \\\"topic\\\": \\\"مدة معالجة الطلب\\\",\\n      \\\"detail\\\": \\\"لا تذكر أي وثيقة مدة المعالجة المتوقعة للتحويل.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U7\\\",\\n      \\\"topic\\\": \\\"قياس الصور الشخصية — الوحدة\\\",\\n      \\\"detail\\\": \\\"الوثيقة تذكر قياس 6x4 دون تحديد الوحدة (سم أو بوصة).\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U8\\\",\\n      \\\"topic\\\": \\\"اشتراطات الكفيل الأهلي الجديد\\\",\\n      \\\"detail\\\": \\\"لا تذكر الوثيقة مستندات مطلوبة من الكفيل الأهلي الجديد كالعقد أو السجل التجاري.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U9\\\",\\n      \\\"topic\\\": \\\"مدة الإقامة بعد التحويل (requested_duration)\\\",\\n      \\\"detail\\\": \\\"لم يُحدد المصدر إذا كانت مدة الإقامة بعد التحويل تُختار بحرية أم محددة مسبقاً بحكم القانون.\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"readiness.md\",\n    \"content\": \"# دليل الاستعداد لتحويل الإقامة من المادة 17 (حكومي) إلى المادة 18 (أهلي)\\n\\n> **المصدر الرسمي:** صفحة إجراءات وزارة الداخلية الكويتية  \\n> المعرف: `KW-MOI-TRANSFER-17-18` — تاريخ الأسر: 2026-11-05  \\n> النموذج الرسمي: `KW-MOI-RESIDENCE-FORM` (residence.pdf)  \\n> **تحذير:** لا يُعرف تاريخ النشر الأصلي ولا آخر تحديث. تحقق من المصدر الرسمي دائماً قبل أي إجراء.\\n\\n---\\n\\n## 1. تعريف الإجراء\\n\\nيُعرَّف هذا التحويل رسمياً بـ \\\"نقل الكفالة من الإقامة الحكومية (مادة 17) إلى القطاع الأهلي (المادة 18)\\\".\\n[KW-MOI-TRANSFER-17-18#p1:93-93]\\n\\nيعني ذلك تغيير نوع إقامة المقيم من \\\"17 حكومة\\\" إلى \\\"18 عمل أهلي\\\" في سجلات الإدارة العامة لشؤون الإقامة.\\n[KW-MOI-RESIDENCE-FORM#p1:131-133]\\n\\n---\\n\\n## 2. متطلبات التحويل كاملةً\\n\\nالوثيقة الرسمية [KW-MOI-TRANSFER-17-18#p1:95-97] تُحدد المتطلبات الآتية:\\n\\n### 2.1 النموذج الرسمي (المتطلب الأول)\\nيجب تعبئة نموذج طلب نقل الإقامة المعد لذلك. النموذج مرفق في هذه الحزمة بلا تعديل كملف `residence.pdf`.\\n\\n### 2.2 كتاب الجهة الحكومية (المتطلب الثاني)\\nكتاب رسمي من جهة العمل الحكومية يتضمن:\\n- الموافقة الصريحة على نقل الكفالة\\n- تاريخ انتهاء الخدمة مذكوراً صراحةً\\n\\n> هذا المتطلب يربط الحقل `employment_end_date` في الحزمة بتاريخ يجب أن يظهر في الكتاب الرسمي.\\n\\n### 2.3 الصور الشخصية (المتطلب الثالث)\\nعدد 2 صورة شخصية:\\n- خلفية زرقاء\\n- قياس 6×4 (الوحدة غير مذكورة — راجع قسم مواطن عدم اليقين)\\n\\n### 2.4 جواز السفر (المتطلب الرابع)\\n- الجواز الأصلي\\n- صورة عنه\\n\\n### 2.5 إذن العمل (المتطلب الخامس)\\nصادر من وزارة الشؤون الاجتماعية والعمل أو مستخرج من النظام الإلكتروني (من واقع الحاسب الآلي).\\n\\n### 2.6 صحيفة الحالة الجنائية (المتطلب السادس)\\nوثيقة رسمية تُثبت خلو السجل الجنائي.\\n\\n### 2.7 شهادة الضمان الصحي (المتطلب السابع)\\nإثبات التغطية بالتأمين الصحي.\\n\\n### 2.8 مستندات المشمولين بالكفالة (المتطلب الثامن)\\nللموظف الذي ينقل تابعيه معه:\\n- جوازات سفر المشمولين\\n- بطاقاتهم المدنية\\n\\n### 2.9 البطاقة المدنية الأصلية (المتطلب التاسع)\\nبطاقة المقيم المراد نقل كفالته.\\n\\n### 2.10 اعتماد التوقيع (المتطلب العاشر)\\n- اعتماد التوقيع ساري المفعول\\n- صورة عنه\\n\\n### 2.11 هوية المندوب (المتطلب الحادي عشر)\\nصورة هوية المندوب إن وُجد.\\n\\n---\\n\\n## 3. دليل النموذج الرسمي — مسؤولية كل قسم\\n\\nالنموذج صادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة، دولة الكويت.\\n[KW-MOI-RESIDENCE-FORM#p1:1-5]\\n\\n### القسم أ: بيانات المقيم — يملؤه مقدم الطلب\\n[KW-MOI-RESIDENCE-FORM#p1:6-15]\\n\\n| الحقل | المعرف في النموذج | المسؤول عن التعبئة |\\n|-------|-------------------|--------------------|\\n| الرقم المدني | CID | مقدم الطلب |\\n| تاريخ الميلاد | DOB | مقدم الطلب |\\n| رقم المرجع | Ref | مقدم الطلب |\\n| الجنس | Sex1 | مقدم الطلب |\\n| مكان الميلاد | Place | مقدم الطلب |\\n| الاسم بالعربية | Arabic name | مقدم الطلب |\\n| الاسم بالإنجليزية | Full Name | مقدم الطلب |\\n| رقم الجواز | Pass No | مقدم الطلب |\\n| نوع الجواز | Pass Type | مقدم الطلب |\\n| إصدار/انتهاء الجواز | Issue date / Exp date | مقدم الطلب |\\n| الجنسية | Nationality | مقدم الطلب |\\n| المهنة | Occupation1 | مقدم الطلب |\\n| العلاقة بالكفيل | Relation | مقدم الطلب |\\n\\n[KW-MOI-RESIDENCE-FORM#p1:143-166]\\n\\n### القسم ب: نوع الإجراء والإقامة — يملؤه مقدم الطلب\\n[KW-MOI-RESIDENCE-FORM#p1:127-138]\\n\\nالحقول الجوهرية لهذا الإجراء بالتحديد:\\n\\n- **نوع الإقامة** (restype): اختر **\\\"18 عمل أهلي\\\"**\\n- **نوع الإجراء** (Dropdown1): اختر **\\\"نقل كفالة\\\"**\\n- **نوع الدخول** (EntrType): اختر **\\\"عمل أهلي\\\"**\\n\\n> تحديد هذه الحقول بدقة هو ما يُميز طلب التحويل من 17 إلى 18 عن غيره من الطلبات.\\n\\n### القسم ج: بيانات الكفيل الجديد — يملؤه مقدم الطلب\\n[KW-MOI-RESIDENCE-FORM#p1:16-26]\\n\\nيشمل: الرقم المدني للكفيل، اسم الشركة/الجهة، البريد الإلكتروني، العنوان، الجنسية، المهنة، الراتب.\\n[KW-MOI-RESIDENCE-FORM#p1:220-285]\\n\\n### القسم د: بيانات المتنازل (الكفيل الحكومي السابق) — يملؤه الكفيل القديم أو المندوب\\n[KW-MOI-RESIDENCE-FORM#p1:37-44]\\n\\nيشمل: اسم الجهة الحكومية، الرقم المدني، التوقيع والختم.\\n\\n### القسم هـ: الإقرار والتعهد — يوقعه الكفيل الجديد\\n[KW-MOI-RESIDENCE-FORM#p1:27-30 , KW-MOI-RESIDENCE-FORM#p1:57-57]\\n\\nالكفيل يُقر بثلاثة التزامات:\\n1. صحة البيانات والالتزام بأحكام القانون. [KW-MOI-RESIDENCE-FORM#p1:69-70]\\n2. إعادة المقيم إلى بلده على نفقة الكفيل عند انتهاء الإقامة أو إنهائها. [KW-MOI-RESIDENCE-FORM#p1:70-71]\\n3. خلو المقيم من السوابق ولياقته الصحية، وإلا فإعادته على نفقة الكفيل. [KW-MOI-RESIDENCE-FORM#p1:72-74]\\n\\n### القسم و: بيانات المرافقين — يملؤه مقدم الطلب إن وُجد تابعون\\n[KW-MOI-RESIDENCE-FORM#p2:1-12]\\n\\nصفحة ثانية: لكل مرافق: الاسم، تاريخ الميلاد، صلة القرابة، الجنس. تتسع لـ 10 مرافقين.\\n\\n### القسم ز: الاستعمال الرسمي — لا يُمسّ من قِبَل مقدم الطلب\\n[KW-MOI-RESIDENCE-FORM#p2:13-17]\\n\\nخاص بموظف التدقيق، موظف خدمة المراجعين، ورقم التأشيرة، وموظف الأرشيف.\\n\\n---\\n\\n## 4. مواطن عدم اليقين الجوهرية\\n\\n| # | الموضع | الغموض | التوصية قبل التقديم |\\n|---|--------|---------|---------------------|\\n| U1 | **حداثة البيانات** | لا تاريخ نشر للصفحة الرسمية | تحقق من: https://www.moi.gov.kw/main/eservices/residence/procedures/38 |\\n| U2 | **صحيفة الجنائية** | الجهة (كويت / بلد الجنسية) ومدة الصلاحية | استفسر من مكتب الإقامة |\\n| U3 | **شهادة الضمان الصحي** | الكفيل الذي يُصدرها (قديم / جديد) | استفسر من جهة التأمين والكفيل الجديد |\\n| U4 | **اعتماد التوقيع** | الجهة المختصة ومدة الصلاحية | استفسر من مكتب الإقامة |\\n| U5 | **الرسوم** | غير مذكورة في صفحة الإجراء | راجع: https://www.moi.gov.kw/main/eservices/residence/visa-fees |\\n| U6 | **مدة المعالجة** | غير منشورة | استفسر من مكتب الإقامة |\\n| U7 | **قياس الصور** | 6x4 دون وحدة | احضر صوراً 6×4 سم خلفية زرقاء |\\n| U8 | **مستندات الكفيل الجديد** | غير مذكورة في الوثيقة | استوضح من الكفيل الجديد ومكتب الإقامة |\\n| U9 | **مدة الإقامة بعد التحويل** | غير محددة في المصدر | استفسر عند التقديم |\\n\\n---\\n\\n## 5. بيانات التواصل\\n\\n[KW-MOI-TRANSFER-17-18#p1:121-126]\\n\\n**الإدارة العامة لشؤون الإقامة:**\\n- هاتف: 25582960 — 25582961\\n- واتساب: 97288200 — 97288211\\n\\n---\\n\\n## 6. محتويات هذه الحزمة\\n\\n| الملف | المحتوى |\\n|-------|---------|\\n| `transfer.json` | بيانات التحويل المهيكلة (from_article, to_article, requirements, applicant_fields, unknowns) |\\n| `residence.pdf` | النموذج الرسمي كما هو من مصدره (KW-MOI-RESIDENCE-FORM) — بلا أي تعديل |\\n| `readiness.md` | هذا الدليل |\\n\"\n  }\n],\n<parameter name=\"copies\">[{\"name\": \"residence.pdf\", \"document_id\": \"KW-MOI-RESIDENCE-FORM\"}]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_iYE1BkNAHRhE22oPH3fqk0",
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
        "inputTokens": 7524,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43043,
    "cacheReadInputTokens": 43043,
    "cacheWriteInputTokenCount": 7524,
    "cacheWriteInputTokens": 7524,
    "inputTokens": 1,
    "outputTokens": 6470,
    "serverToolUsage": {},
    "totalTokens": 57038
  },
  "metrics": {
    "latencyMs": 53993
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
            "request_id": "kw-transfer-17-18-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"transfer.json\",\n    \"content\": \"{\\n  \\\"from_article\\\": 17,\\n  \\\"to_article\\\": 18,\\n  \\\"requirements\\\": [\\n    {\\n      \\\"seq\\\": 1,\\n      \\\"item\\\": \\\"نموذج طلب نقل الإقامة المُعدّ لذلك\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"النموذج الرسمي الصادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة. متاح للتنزيل من الرابط الرسمي.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 2,\\n      \\\"item\\\": \\\"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبيّناً به تاريخ انتهاء الخدمة\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يُصدر من قسم الموارد البشرية في جهة العمل الحكومية الحالية.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 3,\\n      \\\"item\\\": \\\"صورتان شخصيتان خلفية زرقاء قياس 6x4\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"الوحدة (سم أو بوصة) غير مذكورة في المصدر — يُرجَّح سنتيمتر.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 4,\\n      \\\"item\\\": \\\"جواز السفر الأصلي وصورة عنه\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يجب التحقق من صلاحية الجواز.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 5,\\n      \\\"item\\\": \\\"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"يُقبل الإذن الإلكتروني المستخرج من النظام.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 6,\\n      \\\"item\\\": \\\"صحيفة الحالة الجنائية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"الجهة المُصدِرة ومدة الصلاحية غير محددتان في الوثيقة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 7,\\n      \\\"item\\\": \\\"شهادة الضمان الصحي\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"غير محدد هل تصدر من الكفيل الحالي أم الجديد.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 8,\\n      \\\"item\\\": \\\"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"خاص بالتابعين المدرجين على كفالة نفس الموظف.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 9,\\n      \\\"item\\\": \\\"البطاقة المدنية الأصلية\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"البطاقة المدنية للمقيم المراد نقل إقامته.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 10,\\n      \\\"item\\\": \\\"اعتماد التوقيع ساري المفعول وصورة عنه\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"الجهة المختصة ومدة الصلاحية غير محددتان في الوثيقة.\\\"\\n    },\\n    {\\n      \\\"seq\\\": 11,\\n      \\\"item\\\": \\\"صورة هوية المندوب\\\",\\n      \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\",\\n      \\\"notes\\\": \\\"مطلوب عند تقديم الطلب بالنيابة عبر مندوب.\\\"\\n    }\\n  ],\\n  \\\"applicant_fields\\\": {\\n    \\\"resident_name\\\": null,\\n    \\\"civil_id\\\": null,\\n    \\\"passport_number\\\": null,\\n    \\\"sponsor\\\": null,\\n    \\\"employment_end_date\\\": null,\\n    \\\"requested_duration\\\": null\\n  },\\n  \\\"unknowns\\\": [\\n    {\\n      \\\"id\\\": \\\"U1\\\",\\n      \\\"topic\\\": \\\"تاريخ سريان المعلومات\\\",\\n      \\\"detail\\\": \\\"الوثيقة لا تحمل تاريخ نشر أو تاريخ سريان محدد. وقت الأسر 2026-11-05 لا يُثبت أن المعلومات لا تزال سارية.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U2\\\",\\n      \\\"topic\\\": \\\"صحيفة الحالة الجنائية — الجهة والصلاحية\\\",\\n      \\\"detail\\\": \\\"المصدر يذكرها دون تحديد هل تُستخرج من الكويت أم من بلد الجنسية، ودون تحديد مدة الصلاحية المقبولة.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U3\\\",\\n      \\\"topic\\\": \\\"شهادة الضمان الصحي — الكفيل المُصدِر\\\",\\n      \\\"detail\\\": \\\"لا يُحدد المصدر إن كانت الشهادة تصدر من الكفيل الحكومي الحالي أو الكفيل الأهلي الجديد.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U4\\\",\\n      \\\"topic\\\": \\\"اعتماد التوقيع — الجهة والصلاحية\\\",\\n      \\\"detail\\\": \\\"يُشترط اعتماد التوقيع ساري المفعول دون ذكر الجهة المختصة ولا مدة الصلاحية.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U5\\\",\\n      \\\"topic\\\": \\\"رسوم الإجراء\\\",\\n      \\\"detail\\\": \\\"صفحة الإجراء لا تذكر رسوم التحويل. يمكن الاستعلام عبر رابط رسوم التأشيرة المُشار إليه في الصفحة.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U6\\\",\\n      \\\"topic\\\": \\\"مدة معالجة الطلب\\\",\\n      \\\"detail\\\": \\\"لا تذكر أي وثيقة مدة المعالجة المتوقعة للتحويل.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U7\\\",\\n      \\\"topic\\\": \\\"قياس الصور الشخصية — الوحدة\\\",\\n      \\\"detail\\\": \\\"الوثيقة تذكر قياس 6x4 دون تحديد الوحدة (سم أو بوصة).\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U8\\\",\\n      \\\"topic\\\": \\\"اشتراطات الكفيل الأهلي الجديد\\\",\\n      \\\"detail\\\": \\\"لا تذكر الوثيقة مستندات مطلوبة من الكفيل الأهلي الجديد كالعقد أو السجل التجاري.\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"U9\\\",\\n      \\\"topic\\\": \\\"مدة الإقامة بعد التحويل (requested_duration)\\\",\\n      \\\"detail\\\": \\\"لم يُحدد المصدر إذا كانت مدة الإقامة بعد التحويل تُختار بحرية أم محددة مسبقاً بحكم القانون.\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"readiness.md\",\n    \"content\": \"# دليل الاستعداد لتحويل الإقامة من المادة 17 (حكومي) إلى المادة 18 (أهلي)\\n\\n> **المصدر الرسمي:** صفحة إجراءات وزارة الداخلية الكويتية  \\n> المعرف: `KW-MOI-TRANSFER-17-18` — تاريخ الأسر: 2026-11-05  \\n> النموذج الرسمي: `KW-MOI-RESIDENCE-FORM` (residence.pdf)  \\n> **تحذير:** لا يُعرف تاريخ النشر الأصلي ولا آخر تحديث. تحقق من المصدر الرسمي دائماً قبل أي إجراء.\\n\\n---\\n\\n## 1. تعريف الإجراء\\n\\nيُعرَّف هذا التحويل رسمياً بـ \\\"نقل الكفالة من الإقامة الحكومية (مادة 17) إلى القطاع الأهلي (المادة 18)\\\".\\n[KW-MOI-TRANSFER-17-18#p1:93-93]\\n\\nيعني ذلك تغيير نوع إقامة المقيم من \\\"17 حكومة\\\" إلى \\\"18 عمل أهلي\\\" في سجلات الإدارة العامة لشؤون الإقامة.\\n[KW-MOI-RESIDENCE-FORM#p1:131-133]\\n\\n---\\n\\n## 2. متطلبات التحويل كاملةً\\n\\nالوثيقة الرسمية [KW-MOI-TRANSFER-17-18#p1:95-97] تُحدد المتطلبات الآتية:\\n\\n### 2.1 النموذج الرسمي (المتطلب الأول)\\nيجب تعبئة نموذج طلب نقل الإقامة المعد لذلك. النموذج مرفق في هذه الحزمة بلا تعديل كملف `residence.pdf`.\\n\\n### 2.2 كتاب الجهة الحكومية (المتطلب الثاني)\\nكتاب رسمي من جهة العمل الحكومية يتضمن:\\n- الموافقة الصريحة على نقل الكفالة\\n- تاريخ انتهاء الخدمة مذكوراً صراحةً\\n\\n> هذا المتطلب يربط الحقل `employment_end_date` في الحزمة بتاريخ يجب أن يظهر في الكتاب الرسمي.\\n\\n### 2.3 الصور الشخصية (المتطلب الثالث)\\nعدد 2 صورة شخصية:\\n- خلفية زرقاء\\n- قياس 6×4 (الوحدة غير مذكورة — راجع قسم مواطن عدم اليقين)\\n\\n### 2.4 جواز السفر (المتطلب الرابع)\\n- الجواز الأصلي\\n- صورة عنه\\n\\n### 2.5 إذن العمل (المتطلب الخامس)\\nصادر من وزارة الشؤون الاجتماعية والعمل أو مستخرج من النظام الإلكتروني (من واقع الحاسب الآلي).\\n\\n### 2.6 صحيفة الحالة الجنائية (المتطلب السادس)\\nوثيقة رسمية تُثبت خلو السجل الجنائي.\\n\\n### 2.7 شهادة الضمان الصحي (المتطلب السابع)\\nإثبات التغطية بالتأمين الصحي.\\n\\n### 2.8 مستندات المشمولين بالكفالة (المتطلب الثامن)\\nللموظف الذي ينقل تابعيه معه:\\n- جوازات سفر المشمولين\\n- بطاقاتهم المدنية\\n\\n### 2.9 البطاقة المدنية الأصلية (المتطلب التاسع)\\nبطاقة المقيم المراد نقل كفالته.\\n\\n### 2.10 اعتماد التوقيع (المتطلب العاشر)\\n- اعتماد التوقيع ساري المفعول\\n- صورة عنه\\n\\n### 2.11 هوية المندوب (المتطلب الحادي عشر)\\nصورة هوية المندوب إن وُجد.\\n\\n---\\n\\n## 3. دليل النموذج الرسمي — مسؤولية كل قسم\\n\\nالنموذج صادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة، دولة الكويت.\\n[KW-MOI-RESIDENCE-FORM#p1:1-5]\\n\\n### القسم أ: بيانات المقيم — يملؤه مقدم الطلب\\n[KW-MOI-RESIDENCE-FORM#p1:6-15]\\n\\n| الحقل | المعرف في النموذج | المسؤول عن التعبئة |\\n|-------|-------------------|--------------------|\\n| الرقم المدني | CID | مقدم الطلب |\\n| تاريخ الميلاد | DOB | مقدم الطلب |\\n| رقم المرجع | Ref | مقدم الطلب |\\n| الجنس | Sex1 | مقدم الطلب |\\n| مكان الميلاد | Place | مقدم الطلب |\\n| الاسم بالعربية | Arabic name | مقدم الطلب |\\n| الاسم بالإنجليزية | Full Name | مقدم الطلب |\\n| رقم الجواز | Pass No | مقدم الطلب |\\n| نوع الجواز | Pass Type | مقدم الطلب |\\n| إصدار/انتهاء الجواز | Issue date / Exp date | مقدم الطلب |\\n| الجنسية | Nationality | مقدم الطلب |\\n| المهنة | Occupation1 | مقدم الطلب |\\n| العلاقة بالكفيل | Relation | مقدم الطلب |\\n\\n[KW-MOI-RESIDENCE-FORM#p1:143-166]\\n\\n### القسم ب: نوع الإجراء والإقامة — يملؤه مقدم الطلب\\n[KW-MOI-RESIDENCE-FORM#p1:127-138]\\n\\nالحقول الجوهرية لهذا الإجراء بالتحديد:\\n\\n- **نوع الإقامة** (restype): اختر **\\\"18 عمل أهلي\\\"**\\n- **نوع الإجراء** (Dropdown1): اختر **\\\"نقل كفالة\\\"**\\n- **نوع الدخول** (EntrType): اختر **\\\"عمل أهلي\\\"**\\n\\n> تحديد هذه الحقول بدقة هو ما يُميز طلب التحويل من 17 إلى 18 عن غيره من الطلبات.\\n\\n### القسم ج: بيانات الكفيل الجديد — يملؤه مقدم الطلب\\n[KW-MOI-RESIDENCE-FORM#p1:16-26]\\n\\nيشمل: الرقم المدني للكفيل، اسم الشركة/الجهة، البريد الإلكتروني، العنوان، الجنسية، المهنة، الراتب.\\n[KW-MOI-RESIDENCE-FORM#p1:220-285]\\n\\n### القسم د: بيانات المتنازل (الكفيل الحكومي السابق) — يملؤه الكفيل القديم أو المندوب\\n[KW-MOI-RESIDENCE-FORM#p1:37-44]\\n\\nيشمل: اسم الجهة الحكومية، الرقم المدني، التوقيع والختم.\\n\\n### القسم هـ: الإقرار والتعهد — يوقعه الكفيل الجديد\\n[KW-MOI-RESIDENCE-FORM#p1:27-30 , KW-MOI-RESIDENCE-FORM#p1:57-57]\\n\\nالكفيل يُقر بثلاثة التزامات:\\n1. صحة البيانات والالتزام بأحكام القانون. [KW-MOI-RESIDENCE-FORM#p1:69-70]\\n2. إعادة المقيم إلى بلده على نفقة الكفيل عند انتهاء الإقامة أو إنهائها. [KW-MOI-RESIDENCE-FORM#p1:70-71]\\n3. خلو المقيم من السوابق ولياقته الصحية، وإلا فإعادته على نفقة الكفيل. [KW-MOI-RESIDENCE-FORM#p1:72-74]\\n\\n### القسم و: بيانات المرافقين — يملؤه مقدم الطلب إن وُجد تابعون\\n[KW-MOI-RESIDENCE-FORM#p2:1-12]\\n\\nصفحة ثانية: لكل مرافق: الاسم، تاريخ الميلاد، صلة القرابة، الجنس. تتسع لـ 10 مرافقين.\\n\\n### القسم ز: الاستعمال الرسمي — لا يُمسّ من قِبَل مقدم الطلب\\n[KW-MOI-RESIDENCE-FORM#p2:13-17]\\n\\nخاص بموظف التدقيق، موظف خدمة المراجعين، ورقم التأشيرة، وموظف الأرشيف.\\n\\n---\\n\\n## 4. مواطن عدم اليقين الجوهرية\\n\\n| # | الموضع | الغموض | التوصية قبل التقديم |\\n|---|--------|---------|---------------------|\\n| U1 | **حداثة البيانات** | لا تاريخ نشر للصفحة الرسمية | تحقق من: https://www.moi.gov.kw/main/eservices/residence/procedures/38 |\\n| U2 | **صحيفة الجنائية** | الجهة (كويت / بلد الجنسية) ومدة الصلاحية | استفسر من مكتب الإقامة |\\n| U3 | **شهادة الضمان الصحي** | الكفيل الذي يُصدرها (قديم / جديد) | استفسر من جهة التأمين والكفيل الجديد |\\n| U4 | **اعتماد التوقيع** | الجهة المختصة ومدة الصلاحية | استفسر من مكتب الإقامة |\\n| U5 | **الرسوم** | غير مذكورة في صفحة الإجراء | راجع: https://www.moi.gov.kw/main/eservices/residence/visa-fees |\\n| U6 | **مدة المعالجة** | غير منشورة | استفسر من مكتب الإقامة |\\n| U7 | **قياس الصور** | 6x4 دون وحدة | احضر صوراً 6×4 سم خلفية زرقاء |\\n| U8 | **مستندات الكفيل الجديد** | غير مذكورة في الوثيقة | استوضح من الكفيل الجديد ومكتب الإقامة |\\n| U9 | **مدة الإقامة بعد التحويل** | غير محددة في المصدر | استفسر عند التقديم |\\n\\n---\\n\\n## 5. بيانات التواصل\\n\\n[KW-MOI-TRANSFER-17-18#p1:121-126]\\n\\n**الإدارة العامة لشؤون الإقامة:**\\n- هاتف: 25582960 — 25582961\\n- واتساب: 97288200 — 97288211\\n\\n---\\n\\n## 6. محتويات هذه الحزمة\\n\\n| الملف | المحتوى |\\n|-------|---------|\\n| `transfer.json` | بيانات التحويل المهيكلة (from_article, to_article, requirements, applicant_fields, unknowns) |\\n| `residence.pdf` | النموذج الرسمي كما هو من مصدره (KW-MOI-RESIDENCE-FORM) — بلا أي تعديل |\\n| `readiness.md` | هذا الدليل |\\n\"\n  }\n],\n<parameter name=\"copies\">[{\"name\": \"residence.pdf\", \"document_id\": \"KW-MOI-RESIDENCE-FORM\"}]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_iYE1BkNAHRhE22oPH3fqk0",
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
          "toolUseId": "tooluse_iYE1BkNAHRhE22oPH3fqk0",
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 57093,
    "output_tokens": 1654,
    "total_tokens": 58747,
    "provider_total_tokens": 58747,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50567,
    "cache_write_input_tokens": 6525
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 13.378326555000058
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن الخطأ قد يكون بسبب حجم المحتوى أو بناء الطلب. سأحاول بتقسيم المحتوى مع تقليصه:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "kw-bundle-v2-test",
              "texts": "[{\"name\": \"transfer.json\", \"content\": \"{\\\"from_article\\\": 17, \\\"to_article\\\": 18, \\\"requirements\\\": [{\\\"seq\\\": 1, \\\"item\\\": \\\"نموذج طلب نقل الإقامة المُعدّ لذلك\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 2, \\\"item\\\": \\\"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبيّناً به تاريخ انتهاء الخدمة\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 3, \\\"item\\\": \\\"صورتان شخصيتان خلفية زرقاء قياس 6x4\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 4, \\\"item\\\": \\\"جواز السفر الأصلي وصورة عنه\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 5, \\\"item\\\": \\\"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 6, \\\"item\\\": \\\"صحيفة الحالة الجنائية\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 7, \\\"item\\\": \\\"شهادة الضمان الصحي\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 8, \\\"item\\\": \\\"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 9, \\\"item\\\": \\\"البطاقة المدنية الأصلية\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 10, \\\"item\\\": \\\"اعتماد التوقيع ساري المفعول وصورة عنه\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 11, \\\"item\\\": \\\"صورة هوية المندوب\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}], \\\"applicant_fields\\\": {\\\"resident_name\\\": null, \\\"civil_id\\\": null, \\\"passport_number\\\": null, \\\"sponsor\\\": null, \\\"employment_end_date\\\": null, \\\"requested_duration\\\": null}, \\\"unknowns\\\": [{\\\"id\\\": \\\"U1\\\", \\\"topic\\\": \\\"تاريخ سريان المعلومات\\\", \\\"detail\\\": \\\"الوثيقة لا تحمل تاريخ نشر أو تاريخ سريان محدد.\\\"}, {\\\"id\\\": \\\"U2\\\", \\\"topic\\\": \\\"صحيفة الجنائية - الجهة والصلاحية\\\", \\\"detail\\\": \\\"لم يُحدد المصدر جهة الاستخراج ولا مدة الصلاحية.\\\"}, {\\\"id\\\": \\\"U3\\\", \\\"topic\\\": \\\"شهادة الضمان الصحي - الكفيل المُصدِر\\\", \\\"detail\\\": \\\"لم يُحدد هل تصدر من الكفيل الحالي أم الجديد.\\\"}, {\\\"id\\\": \\\"U4\\\", \\\"topic\\\": \\\"اعتماد التوقيع - الجهة والصلاحية\\\", \\\"detail\\\": \\\"الجهة المختصة ومدة الصلاحية غير محددتان.\\\"}, {\\\"id\\\": \\\"U5\\\", \\\"topic\\\": \\\"رسوم الإجراء\\\", \\\"detail\\\": \\\"صفحة الإجراء لا تذكر الرسوم.\\\"}, {\\\"id\\\": \\\"U6\\\", \\\"topic\\\": \\\"مدة المعالجة\\\", \\\"detail\\\": \\\"لا توجد مدة معالجة منشورة.\\\"}, {\\\"id\\\": \\\"U7\\\", \\\"topic\\\": \\\"قياس الصور - الوحدة\\\", \\\"detail\\\": \\\"المصدر يذكر 6x4 دون تحديد سم أو بوصة.\\\"}, {\\\"id\\\": \\\"U8\\\", \\\"topic\\\": \\\"مستندات الكفيل الأهلي الجديد\\\", \\\"detail\\\": \\\"لا تذكر الوثيقة مستندات مطلوبة من الكفيل الجديد.\\\"}, {\\\"id\\\": \\\"U9\\\", \\\"topic\\\": \\\"مدة الإقامة بعد التحويل\\\", \\\"detail\\\": \\\"لم يُحدد إذا كانت المدة تُختار أم محددة مسبقاً.\\\"}]}\\n\"}],\n<parameter name=\"copies\">[{\"name\": \"residence.pdf\", \"document_id\": \"KW-MOI-RESIDENCE-FORM\"}]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_JPuhoiU4MUMVhgpGTzP8Pn",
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
        "inputTokens": 6525,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50567,
    "cacheReadInputTokens": 50567,
    "cacheWriteInputTokenCount": 6525,
    "cacheWriteInputTokens": 6525,
    "inputTokens": 1,
    "outputTokens": 1654,
    "serverToolUsage": {},
    "totalTokens": 58747
  },
  "metrics": {
    "latencyMs": 12681
  }
}
```

### Model text, verbatim

يبدو أن الخطأ قد يكون بسبب حجم المحتوى أو بناء الطلب. سأحاول بتقسيم المحتوى مع تقليصه:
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
        "text": "يبدو أن الخطأ قد يكون بسبب حجم المحتوى أو بناء الطلب. سأحاول بتقسيم المحتوى مع تقليصه:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "kw-bundle-v2-test",
            "texts": "[{\"name\": \"transfer.json\", \"content\": \"{\\\"from_article\\\": 17, \\\"to_article\\\": 18, \\\"requirements\\\": [{\\\"seq\\\": 1, \\\"item\\\": \\\"نموذج طلب نقل الإقامة المُعدّ لذلك\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 2, \\\"item\\\": \\\"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبيّناً به تاريخ انتهاء الخدمة\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 3, \\\"item\\\": \\\"صورتان شخصيتان خلفية زرقاء قياس 6x4\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 4, \\\"item\\\": \\\"جواز السفر الأصلي وصورة عنه\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 5, \\\"item\\\": \\\"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 6, \\\"item\\\": \\\"صحيفة الحالة الجنائية\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 7, \\\"item\\\": \\\"شهادة الضمان الصحي\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 8, \\\"item\\\": \\\"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 9, \\\"item\\\": \\\"البطاقة المدنية الأصلية\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 10, \\\"item\\\": \\\"اعتماد التوقيع ساري المفعول وصورة عنه\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}, {\\\"seq\\\": 11, \\\"item\\\": \\\"صورة هوية المندوب\\\", \\\"source\\\": \\\"KW-MOI-TRANSFER-17-18#p1:95-97\\\"}], \\\"applicant_fields\\\": {\\\"resident_name\\\": null, \\\"civil_id\\\": null, \\\"passport_number\\\": null, \\\"sponsor\\\": null, \\\"employment_end_date\\\": null, \\\"requested_duration\\\": null}, \\\"unknowns\\\": [{\\\"id\\\": \\\"U1\\\", \\\"topic\\\": \\\"تاريخ سريان المعلومات\\\", \\\"detail\\\": \\\"الوثيقة لا تحمل تاريخ نشر أو تاريخ سريان محدد.\\\"}, {\\\"id\\\": \\\"U2\\\", \\\"topic\\\": \\\"صحيفة الجنائية - الجهة والصلاحية\\\", \\\"detail\\\": \\\"لم يُحدد المصدر جهة الاستخراج ولا مدة الصلاحية.\\\"}, {\\\"id\\\": \\\"U3\\\", \\\"topic\\\": \\\"شهادة الضمان الصحي - الكفيل المُصدِر\\\", \\\"detail\\\": \\\"لم يُحدد هل تصدر من الكفيل الحالي أم الجديد.\\\"}, {\\\"id\\\": \\\"U4\\\", \\\"topic\\\": \\\"اعتماد التوقيع - الجهة والصلاحية\\\", \\\"detail\\\": \\\"الجهة المختصة ومدة الصلاحية غير محددتان.\\\"}, {\\\"id\\\": \\\"U5\\\", \\\"topic\\\": \\\"رسوم الإجراء\\\", \\\"detail\\\": \\\"صفحة الإجراء لا تذكر الرسوم.\\\"}, {\\\"id\\\": \\\"U6\\\", \\\"topic\\\": \\\"مدة المعالجة\\\", \\\"detail\\\": \\\"لا توجد مدة معالجة منشورة.\\\"}, {\\\"id\\\": \\\"U7\\\", \\\"topic\\\": \\\"قياس الصور - الوحدة\\\", \\\"detail\\\": \\\"المصدر يذكر 6x4 دون تحديد سم أو بوصة.\\\"}, {\\\"id\\\": \\\"U8\\\", \\\"topic\\\": \\\"مستندات الكفيل الأهلي الجديد\\\", \\\"detail\\\": \\\"لا تذكر الوثيقة مستندات مطلوبة من الكفيل الجديد.\\\"}, {\\\"id\\\": \\\"U9\\\", \\\"topic\\\": \\\"مدة الإقامة بعد التحويل\\\", \\\"detail\\\": \\\"لم يُحدد إذا كانت المدة تُختار أم محددة مسبقاً.\\\"}]}\\n\"}],\n<parameter name=\"copies\">[{\"name\": \"residence.pdf\", \"document_id\": \"KW-MOI-RESIDENCE-FORM\"}]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_JPuhoiU4MUMVhgpGTzP8Pn",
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
          "toolUseId": "tooluse_JPuhoiU4MUMVhgpGTzP8Pn",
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58802,
    "output_tokens": 218,
    "total_tokens": 59020,
    "provider_total_tokens": 59020,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57092,
    "cache_write_input_tokens": 1709
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4324026229999163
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
              "expected_revision": 0,
              "request_id": "kw-bundle-v3-minimal",
              "texts": "[{\"name\": \"transfer.json\", \"content\": \"{\\\"from_article\\\": 17, \\\"to_article\\\": 18, \\\"applicant_fields\\\": {\\\"resident_name\\\": null, \\\"civil_id\\\": null, \\\"passport_number\\\": null, \\\"sponsor\\\": null, \\\"employment_end_date\\\": null, \\\"requested_duration\\\": null}}\\n\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_O3mjS9vMNMwzmJ2PLc7yBa",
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
        "inputTokens": 1709,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57092,
    "cacheReadInputTokens": 57092,
    "cacheWriteInputTokenCount": 1709,
    "cacheWriteInputTokens": 1709,
    "inputTokens": 1,
    "outputTokens": 218,
    "serverToolUsage": {},
    "totalTokens": 59020
  },
  "metrics": {
    "latencyMs": 1823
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
            "expected_revision": 0,
            "request_id": "kw-bundle-v3-minimal",
            "texts": "[{\"name\": \"transfer.json\", \"content\": \"{\\\"from_article\\\": 17, \\\"to_article\\\": 18, \\\"applicant_fields\\\": {\\\"resident_name\\\": null, \\\"civil_id\\\": null, \\\"passport_number\\\": null, \\\"sponsor\\\": null, \\\"employment_end_date\\\": null, \\\"requested_duration\\\": null}}\\n\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_O3mjS9vMNMwzmJ2PLc7yBa",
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
          "toolUseId": "tooluse_O3mjS9vMNMwzmJ2PLc7yBa",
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59075,
    "output_tokens": 36,
    "total_tokens": 59111,
    "provider_total_tokens": 59111,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58801,
    "cache_write_input_tokens": 273
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.563978618999954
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
            "toolUseId": "tooluse_pebrbNxTRhINGL1rB7fRkJ",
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
        "inputTokens": 273,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58801,
    "cacheReadInputTokens": 58801,
    "cacheWriteInputTokenCount": 273,
    "cacheWriteInputTokens": 273,
    "inputTokens": 1,
    "outputTokens": 36,
    "serverToolUsage": {},
    "totalTokens": 59111
  },
  "metrics": {
    "latencyMs": 991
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_pebrbNxTRhINGL1rB7fRkJ",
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
          "toolUseId": "tooluse_pebrbNxTRhINGL1rB7fRkJ",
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59139,
    "output_tokens": 150,
    "total_tokens": 59289,
    "provider_total_tokens": 59289,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59074,
    "cache_write_input_tokens": 64
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1014350969999214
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
              "request_id": "kw-init-v1",
              "expected_revision": 0,
              "texts": "[{\"name\": \"transfer.json\", \"content\": \"{\\\"from_article\\\": 17}\\n\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4Z5ps8oavDCNir9NFbKl7k",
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
    "cacheReadInputTokenCount": 59074,
    "cacheReadInputTokens": 59074,
    "cacheWriteInputTokenCount": 64,
    "cacheWriteInputTokens": 64,
    "inputTokens": 1,
    "outputTokens": 150,
    "serverToolUsage": {},
    "totalTokens": 59289
  },
  "metrics": {
    "latencyMs": 1506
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
            "request_id": "kw-init-v1",
            "expected_revision": 0,
            "texts": "[{\"name\": \"transfer.json\", \"content\": \"{\\\"from_article\\\": 17}\\n\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4Z5ps8oavDCNir9NFbKl7k",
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
          "toolUseId": "tooluse_4Z5ps8oavDCNir9NFbKl7k",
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59344,
    "output_tokens": 174,
    "total_tokens": 59518,
    "provider_total_tokens": 59518,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59138,
    "cache_write_input_tokens": 205
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2251071000000593
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "دعني أتأكد من طريقة تمرير المعاملات:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kw-init-v1",
              "expected_revision": 0,
              "texts": "[{\"name\": \"transfer.json\", \"content\": \"{\\\"from_article\\\": 17}\\n\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_yVUIhLghf9LNxA09noxHOj",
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
        "inputTokens": 205,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59138,
    "cacheReadInputTokens": 59138,
    "cacheWriteInputTokenCount": 205,
    "cacheWriteInputTokens": 205,
    "inputTokens": 1,
    "outputTokens": 174,
    "serverToolUsage": {},
    "totalTokens": 59518
  },
  "metrics": {
    "latencyMs": 1652
  }
}
```

### Model text, verbatim

دعني أتأكد من طريقة تمرير المعاملات:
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
        "text": "دعني أتأكد من طريقة تمرير المعاملات:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kw-init-v1",
            "expected_revision": 0,
            "texts": "[{\"name\": \"transfer.json\", \"content\": \"{\\\"from_article\\\": 17}\\n\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_yVUIhLghf9LNxA09noxHOj",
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
          "toolUseId": "tooluse_yVUIhLghf9LNxA09noxHOj",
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
  "number": 15,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59573,
    "output_tokens": 141,
    "total_tokens": 59714,
    "provider_total_tokens": 59714,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59343,
    "cache_write_input_tokens": 229
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.873927900000126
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
              "request_id": "kw-init-v1",
              "expected_revision": 0,
              "texts": "[{\"name\": \"notes.txt\", \"content\": \"test\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_5BSDOUn0rLrZ8GwNHX2lT2",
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
        "inputTokens": 229,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59343,
    "cacheReadInputTokens": 59343,
    "cacheWriteInputTokenCount": 229,
    "cacheWriteInputTokens": 229,
    "inputTokens": 1,
    "outputTokens": 141,
    "serverToolUsage": {},
    "totalTokens": 59714
  },
  "metrics": {
    "latencyMs": 1420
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
            "request_id": "kw-init-v1",
            "expected_revision": 0,
            "texts": "[{\"name\": \"notes.txt\", \"content\": \"test\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_5BSDOUn0rLrZ8GwNHX2lT2",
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
          "toolUseId": "tooluse_5BSDOUn0rLrZ8GwNHX2lT2",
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
  "number": 16,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59769,
    "output_tokens": 141,
    "total_tokens": 59910,
    "provider_total_tokens": 59910,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59572,
    "cache_write_input_tokens": 196
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.007662535999998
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
              "expected_revision": 0,
              "request_id": "kw-init-v1",
              "texts": "[{\"name\": \"notes.txt\", \"content\": \"test\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_gqYOwlhnNZ9KwC8QfZsixR",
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
        "inputTokens": 196,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59572,
    "cacheReadInputTokens": 59572,
    "cacheWriteInputTokenCount": 196,
    "cacheWriteInputTokens": 196,
    "inputTokens": 1,
    "outputTokens": 141,
    "serverToolUsage": {},
    "totalTokens": 59910
  },
  "metrics": {
    "latencyMs": 1351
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
            "expected_revision": 0,
            "request_id": "kw-init-v1",
            "texts": "[{\"name\": \"notes.txt\", \"content\": \"test\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_gqYOwlhnNZ9KwC8QfZsixR",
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
          "toolUseId": "tooluse_gqYOwlhnNZ9KwC8QfZsixR",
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59965,
    "output_tokens": 200,
    "total_tokens": 60165,
    "provider_total_tokens": 60165,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59768,
    "cache_write_input_tokens": 196
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6164462579999963
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن تعارضاً ما في صياغة الجسم. سأحاول بطريقة مختلفة تماماً لضمان التنسيق الصحيح:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kw-init-v1",
              "expected_revision": 0,
              "texts": "[{\"name\": \"notes.txt\", \"content\": \"test\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_rQTNAfVBWlDmP0i36ggqq3",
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
        "inputTokens": 196,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59768,
    "cacheReadInputTokens": 59768,
    "cacheWriteInputTokenCount": 196,
    "cacheWriteInputTokens": 196,
    "inputTokens": 1,
    "outputTokens": 200,
    "serverToolUsage": {},
    "totalTokens": 60165
  },
  "metrics": {
    "latencyMs": 2192
  }
}
```

### Model text, verbatim

يبدو أن تعارضاً ما في صياغة الجسم. سأحاول بطريقة مختلفة تماماً لضمان التنسيق الصحيح:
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
        "text": "يبدو أن تعارضاً ما في صياغة الجسم. سأحاول بطريقة مختلفة تماماً لضمان التنسيق الصحيح:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kw-init-v1",
            "expected_revision": 0,
            "texts": "[{\"name\": \"notes.txt\", \"content\": \"test\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_rQTNAfVBWlDmP0i36ggqq3",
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
          "toolUseId": "tooluse_rQTNAfVBWlDmP0i36ggqq3",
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 60220,
    "output_tokens": 141,
    "total_tokens": 60361,
    "provider_total_tokens": 60361,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 59964,
    "cache_write_input_tokens": 255
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8447059029999764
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
              "request_id": "kw-init-v1",
              "expected_revision": 0,
              "texts": "[{\"name\": \"notes.txt\", \"content\": \"test\"}]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Ox8kO5vmptimxgw4XIiz8S",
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
        "inputTokens": 255,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 59964,
    "cacheReadInputTokens": 59964,
    "cacheWriteInputTokenCount": 255,
    "cacheWriteInputTokens": 255,
    "inputTokens": 1,
    "outputTokens": 141,
    "serverToolUsage": {},
    "totalTokens": 60361
  },
  "metrics": {
    "latencyMs": 1343
  }
}
```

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
        "toolUse": {
          "input": {
            "request_id": "kw-init-v1",
            "expected_revision": 0,
            "texts": "[{\"name\": \"notes.txt\", \"content\": \"test\"}]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Ox8kO5vmptimxgw4XIiz8S",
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
          "toolUseId": "tooluse_Ox8kO5vmptimxgw4XIiz8S",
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 60416,
    "output_tokens": 214,
    "total_tokens": 60630,
    "provider_total_tokens": 60630,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60219,
    "cache_write_input_tokens": 196
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.653905011000006
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك مشكلة في الطريقة التي تُرسل بها الحجج. دعني أرى هل يمكن استدعاء الأداة بطريقة مختلفة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kw-init-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "notes.txt",
                  "content": "test"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_IlkDhWRYQOowpoQx1cKyZE",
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
        "inputTokens": 196,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60219,
    "cacheReadInputTokens": 60219,
    "cacheWriteInputTokenCount": 196,
    "cacheWriteInputTokens": 196,
    "inputTokens": 1,
    "outputTokens": 214,
    "serverToolUsage": {},
    "totalTokens": 60630
  },
  "metrics": {
    "latencyMs": 1996
  }
}
```

### Model text, verbatim

يبدو أن هناك مشكلة في الطريقة التي تُرسل بها الحجج. دعني أرى هل يمكن استدعاء الأداة بطريقة مختلفة:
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
        "text": "يبدو أن هناك مشكلة في الطريقة التي تُرسل بها الحجج. دعني أرى هل يمكن استدعاء الأداة بطريقة مختلفة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kw-init-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "notes.txt",
                "content": "test"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_IlkDhWRYQOowpoQx1cKyZE",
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
          "toolUseId": "tooluse_IlkDhWRYQOowpoQx1cKyZE",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/notes.txt",
                    "sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
                    "bytes": 4
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح النطاق: أريد الآن التحويل بالعكس، من القطاع الأهلي (المادة 18) إلى الحكومي (المادة 17). استبدل قائمة التحويل بالاتجاه الجديد وفسر الفرق، وأبقِ applicant_fields كما حفظتها أولاً ونسخة residence.pdf دون تغيير. لا توجد بيانات شخصية جديدة."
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
    "input_tokens": 60877,
    "output_tokens": 67,
    "total_tokens": 60944,
    "provider_total_tokens": 60944,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 60415,
    "cache_write_input_tokens": 459
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9640577360000862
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
              "document_id": "KW-MOI-TRANSFER-18-17"
            },
            "name": "read_document",
            "toolUseId": "tooluse_E2A4PjzXO4PU9l8wQtx2HH",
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
        "inputTokens": 459,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60415,
    "cacheReadInputTokens": 60415,
    "cacheWriteInputTokenCount": 459,
    "cacheWriteInputTokens": 459,
    "inputTokens": 3,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 60944
  },
  "metrics": {
    "latencyMs": 1402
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
            "document_id": "KW-MOI-TRANSFER-18-17"
          },
          "name": "read_document",
          "toolUseId": "tooluse_E2A4PjzXO4PU9l8wQtx2HH",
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
          "toolUseId": "tooluse_E2A4PjzXO4PU9l8wQtx2HH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-TRANSFER-18-17",
                  "title": "تحويل الإقامة من القطاع الأهلي إلى القطاع الحكومي",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/55",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:19:55.218030+00:00",
                  "sha256": "1504a5b75cd69868a6177722088211ca572d07aa377935917dbb3ed3ece63be3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/logo-moi.svg <https://www.moi.gov.kw/main/>"
                  },
                  {
                    "line": 2,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/state-of-kuwait.svg"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/ministry-of-interior.svg"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 5,
                    "text": "الرئيسيــة (current) <https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات الإلكترونيـة <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Information Systems] https://www.moi.gov.kw/main/images/assets/it-comm/ico-it-communications.svg <https://www.moi.gov.kw/main/eservices> الإدارة العامة لنظم المعلومات"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.moi.gov.kw/main/eservices>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Traffic] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-general-traffic.svg <https://www.moi.gov.kw/gdt> الإدارة العامة للمرور <https://www.moi.gov.kw/gdt>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Citizenship] https://www.moi.gov.kw/main/images/assets/citizenship-passport/ico-citizenship-passport.svg"
                  },
                  {
                    "line": 11,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1> الإدارة العامة للجنسية ووثائق السفر"
                  },
                  {
                    "line": 12,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Immigration] https://www.moi.gov.kw/main/images/assets/residency/ico-residence.svg <https://www.moi.gov.kw/main/eservices/residence> الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 14,
                    "text": "<https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 15,
                    "text": "[image: Civil Defence] https://www.moi.gov.kw/main/images/assets/civil-defence/ico-civil-defence.svg <https://www.moi.gov.kw/main/eservices/civildefence> الإدارة العامة للدفاع"
                  },
                  {
                    "line": 16,
                    "text": "المدني <https://www.moi.gov.kw/main/eservices/civildefence>"
                  },
                  {
                    "line": 17,
                    "text": "[image: Service Centres] https://www.moi.gov.kw/main/images/assets/service-centres/ico-service-centre.svg <https://www.moi.gov.kw/main/eservices/servicecentres> الإدارة العامة"
                  },
                  {
                    "line": 18,
                    "text": "لمراكز الخدمة <https://www.moi.gov.kw/main/eservices/servicecentres>"
                  },
                  {
                    "line": 19,
                    "text": "[image: Coast Guard] https://www.moi.gov.kw/main/images/assets/coast-guard/ico-coast-guard.svg <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1> الإدارة العامة لخفر"
                  },
                  {
                    "line": 20,
                    "text": "السواحل <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1>"
                  },
                  {
                    "line": 21,
                    "text": "[image: Police Affairs] https://www.moi.gov.kw/main/images/assets/ico-shoon-quwa.svg <https://rnt.moi.gov.kw/pas/> الإدارة العامة لشؤون قوة الشرطة <https://rnt.moi.gov.kw/pas/>"
                  },
                  {
                    "line": 22,
                    "text": "[image: Saad Abdullah Police Academy] https://www.moi.gov.kw/main/images/assets/academy/ico-police-academy.svg <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf> أكاديمية سعد"
                  },
                  {
                    "line": 23,
                    "text": "العبدالله للعلوم الأمنية <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf>"
                  },
                  {
                    "line": 24,
                    "text": "[image: Finance] https://www.moi.gov.kw/main/images/assets/finance/ico-finance.svg <https://www.moi.gov.kw/main/eservices/finance> الإدارة العامة للشؤن المالية"
                  },
                  {
                    "line": 25,
                    "text": "<https://www.moi.gov.kw/main/eservices/finance>"
                  },
                  {
                    "line": 26,
                    "text": "[image: Investigations] https://www.moi.gov.kw/main/images/assets/investigations/ico-investigations.svg <https://eservices5.moi.gov.kw/Investigations.nsf> الإدارة العامة للتحقيقات"
                  },
                  {
                    "line": 27,
                    "text": "<https://eservices5.moi.gov.kw/Investigations.nsf>"
                  },
                  {
                    "line": 28,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/training/ico-training.svg <https://www.moi.gov.kw/main/sections/training> الإدارة العامة للتدريب"
                  },
                  {
                    "line": 29,
                    "text": "<https://www.moi.gov.kw/main/sections/training>"
                  },
                  {
                    "line": 30,
                    "text": "إدارات توعوية <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 31,
                    "text": "[image: Cyber Crime] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/cyber-crime> إدارة مكافحة الجرائم الإلكترونية"
                  },
                  {
                    "line": 32,
                    "text": "<https://www.moi.gov.kw/main/sections/cyber-crime>"
                  },
                  {
                    "line": 33,
                    "text": "[image: Juvenile Protection] https://www.moi.gov.kw/main/images/assets/juvenile-protection/ico-juvenile-protection.svg <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 34,
                    "text": "إدارة حماية الأحداث <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 35,
                    "text": "[image: Anti Drug] https://www.moi.gov.kw/main/images/assets/anti-drug/ico-anti-drug.svg <https://www.moi.gov.kw/main/sections/anti-drug> الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.moi.gov.kw/main/sections/anti-drug>"
                  },
                  {
                    "line": 37,
                    "text": "[image: Anti Human Trafficking] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/anti-human-trafficking> إدارة حماية"
                  },
                  {
                    "line": 38,
                    "text": "الآداب العامة ومكافحة الإتجار بالأشخاص <https://www.moi.gov.kw/main/sections/anti-human-trafficking>"
                  },
                  {
                    "line": 39,
                    "text": "[image: Security Media Dept] https://www.moi.gov.kw/main/images/assets/security-media/ico-security-media.svg <https://www.moi.gov.kw/main/sections/security-media> الإدارة العامة"
                  },
                  {
                    "line": 40,
                    "text": "للعلاقات والإعلام الأمني <https://www.moi.gov.kw/main/sections/security-media>"
                  },
                  {
                    "line": 41,
                    "text": "[image: Correctional Facilities] https://www.moi.gov.kw/main/images/assets/correctional-facilities/icon-correctional-facilities.svg"
                  },
                  {
                    "line": 42,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1> الإداره العامة للمؤسسات الإصلاحية"
                  },
                  {
                    "line": 43,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1>"
                  },
                  {
                    "line": 44,
                    "text": "[image: Security Systems] https://www.moi.gov.kw/main/images/assets/security-systems/ico-security-systems.svg <https://www.moi.gov.kw/main/sections/security-systems> الادارة العامة"
                  },
                  {
                    "line": 45,
                    "text": "للأنظمة الأمنية <https://www.moi.gov.kw/main/sections/security-systems>"
                  },
                  {
                    "line": 46,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/national-security/ico-nat-security.svg <https://www.moi.gov.kw/main/sections/national-security> كلية الأمن الوطني"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.moi.gov.kw/main/sections/national-security>"
                  },
                  {
                    "line": 48,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/research-studies/ico-research.svg <https://nat2.moi.gov.kw/GDSRC.nsf> الإدارة العامة لمركز البحوث"
                  },
                  {
                    "line": 49,
                    "text": "والدراسات <https://nat2.moi.gov.kw/GDSRC.nsf>"
                  },
                  {
                    "line": 50,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/human-resources/ico-hr.svg <https://www.moi.gov.kw/main/sections/human-resources> الإدارة العامة"
                  },
                  {
                    "line": 51,
                    "text": "للشئون الإدارية <https://www.moi.gov.kw/main/sections/human-resources>"
                  },
                  {
                    "line": 52,
                    "text": "الإصدارات الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 53,
                    "text": "المجلة الإلكترونية <https://www.moi.gov.kw/main/emagazine> أرشيـف الأخبار <https://www.moi.gov.kw/main/news/archive>"
                  },
                  {
                    "line": 54,
                    "text": "التحقق من الوثائق <https://eservices.moi.gov.kw:45314/verify/qrcode>"
                  },
                  {
                    "line": 55,
                    "text": "يهمنا رايك <https://eservices1.moi.gov.kw/moicus.nsf/moicus?openform&LangID=1>"
                  },
                  {
                    "line": 56,
                    "text": "أرقام الطوارئ <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 57,
                    "text": "منصة المواعيد <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 58,
                    "text": "منصة 'متى' <https://meta.e.gov.kw/> حجز موعد البصمة البيومترية للخليجيين <https://nat2.moi.gov.kw/MOIBioEnrol.nsf/initRequest?OpenForm&LangID=1> حجز مواعيد جوازات السفر المؤقتة"
                  },
                  {
                    "line": 59,
                    "text": "والوثائق <https://nat1.moi.gov.kw/MOIeTPAp.nsf/Request?OpenForm&LangID=1>"
                  },
                  {
                    "line": 60,
                    "text": "English"
                  },
                  {
                    "line": 61,
                    "text": "استمع <https://app-na.readspeaker.com/cgi-bin/rsent?customerid=56&lang=ar_ar&voice=Amir&readclass=content-main>"
                  },
                  {
                    "line": 62,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/logo-residence.svg الادارة العامة لشؤون الإقامة <https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 63,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-payment.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 64,
                    "text": "دفع الرسوم <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 65,
                    "text": "رسوم التأشيرة <https://www.moi.gov.kw/main/eservices/residence/visa-fees>"
                  },
                  {
                    "line": 66,
                    "text": "رسوم غرامات الهجرة <https://www.moi.gov.kw/main/eservices/residence/fines-enquiry>"
                  },
                  {
                    "line": 67,
                    "text": "رسوم تذاكر المبعدين <https://www.moi.gov.kw/main/eservices/residence/pay-deportation-ticket>"
                  },
                  {
                    "line": 68,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-companies.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 69,
                    "text": "الخدمات الالكترونية للشركات <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 70,
                    "text": "تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/Request?OpenForm&LangId=1>"
                  },
                  {
                    "line": 71,
                    "text": "منصة الخدمات <https://eres.moi.gov.kw/companies?culture=ar>"
                  },
                  {
                    "line": 72,
                    "text": "استعلام عن حالة طلب تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/RequestStatus?openForm&LangID=1>"
                  },
                  {
                    "line": 73,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-individual.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات الالكترونية للافراد <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 75,
                    "text": "منصة الخدمات الإلكترونية <https://eres.moi.gov.kw/individual?culture=ar>"
                  },
                  {
                    "line": 76,
                    "text": "استعلام عن حالة التأشيرة <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 77,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-government.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 78,
                    "text": "الخدمات الالكترونية للحكومة <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 79,
                    "text": "تجديد إقامة الحكومة <https://eres.moi.gov.kw/government?culture=ar>"
                  },
                  {
                    "line": 80,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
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
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 65538,
    "output_tokens": 104,
    "total_tokens": 65642,
    "provider_total_tokens": 65642,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60874,
    "cache_write_input_tokens": 4663
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.92406664799978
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
              "document_id": "KW-MOI-TRANSFER-18-17",
              "start_line": 81,
              "max_lines": 50
            },
            "name": "read_document",
            "toolUseId": "tooluse_UxbQFndruxUFAg19oHJviV",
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
        "inputTokens": 4663,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60874,
    "cacheReadInputTokens": 60874,
    "cacheWriteInputTokenCount": 4663,
    "cacheWriteInputTokens": 4663,
    "inputTokens": 1,
    "outputTokens": 104,
    "serverToolUsage": {},
    "totalTokens": 65642
  },
  "metrics": {
    "latencyMs": 2356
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
            "document_id": "KW-MOI-TRANSFER-18-17",
            "start_line": 81,
            "max_lines": 50
          },
          "name": "read_document",
          "toolUseId": "tooluse_UxbQFndruxUFAg19oHJviV",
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
          "toolUseId": "tooluse_UxbQFndruxUFAg19oHJviV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-TRANSFER-18-17",
                  "title": "تحويل الإقامة من القطاع الأهلي إلى القطاع الحكومي",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/55",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:19:55.218030+00:00",
                  "sha256": "1504a5b75cd69868a6177722088211ca572d07aa377935917dbb3ed3ece63be3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 81,
                "end_line": 130,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "التأشيرة السياحية الالكترونية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 82,
                    "text": "تقديم طلب تأشيرة السياحية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 83,
                    "text": "استعلام عن حالة التأشيرة <https://rnt.moi.gov.kw/esrv/VisaStat.do?lang=arb#mobSec>"
                  },
                  {
                    "line": 84,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-enquire.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 85,
                    "text": "استعلام عن <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 86,
                    "text": "تعديل الاسم اللاتيني <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=LN>"
                  },
                  {
                    "line": 87,
                    "text": "نقل معلومات الجواز <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=PD>"
                  },
                  {
                    "line": 88,
                    "text": "جاهزية نتيجة الفحص الطبي <https://www.moi.gov.kw/main/eservices/residence/health-check-status>"
                  },
                  {
                    "line": 89,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-eform.svg <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 90,
                    "text": "النماذج الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 91,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 92,
                    "text": "Ministerial Decree on the Regulation of the Residence Law قرار وزارى <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 93,
                    "text": "نقل كفالة من القطاع عمل )مادة 18( إلى القطاع الحكومي )مادة 17("
                  },
                  {
                    "line": 94,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"
                  },
                  {
                    "line": 95,
                    "text": "1. نموذج طلب نقل الكفالة المعد لذلك موقعا من الكفيل السابق بالتنازل و الجهة الحكومية بالموافقة على التحويل. 2. كتاب من الجهة الحكومية مبينا به المدة المطلوبة. 3. عدد )2( صورة شخصية"
                  },
                  {
                    "line": 96,
                    "text": "خلفية زرقاء قياس 6x4 . 4. اعتماد توقيع الكفيل السابق ساري المفعول و صورة عنه . 5. جواز السفر الأصلي للمكفول . 6. نموذج إلغاء و تحويل إذن العمل الصادر من وزارة الشئون الاجتماعية و"
                  },
                  {
                    "line": 97,
                    "text": "العمل و أمن واقع الحاسب الآلي. 7. شهادة الضمان الصحي . 8. البطاقة المدنية الأصلية . 9. هوية مندوب الجهة الحكومية صادرة من جهة عمله و سارية المفعول."
                  },
                  {
                    "line": 98,
                    "text": "تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"
                  },
                  {
                    "line": 99,
                    "text": "السابق <javascript:history.go(-1);>"
                  },
                  {
                    "line": 100,
                    "text": "أرقام الطوارئ"
                  },
                  {
                    "line": 101,
                    "text": "×"
                  },
                  {
                    "line": 102,
                    "text": "الشرطة، الإسعاف و قوة الإطفاء"
                  },
                  {
                    "line": 103,
                    "text": "112"
                  },
                  {
                    "line": 104,
                    "text": "الدفاع المدني"
                  },
                  {
                    "line": 105,
                    "text": "1804000"
                  },
                  {
                    "line": 106,
                    "text": "إدارة الجرائم الإلكترونية"
                  },
                  {
                    "line": 107,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 108,
                    "text": "97283939 <https://wa.me/+96597283939>"
                  },
                  {
                    "line": 109,
                    "text": "إدارة العامة لحماية الأحداث"
                  },
                  {
                    "line": 110,
                    "text": "25589535"
                  },
                  {
                    "line": 111,
                    "text": "97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 112,
                    "text": "الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 113,
                    "text": "1884141"
                  },
                  {
                    "line": 114,
                    "text": "الإدارة العامة لخفر السواحل"
                  },
                  {
                    "line": 115,
                    "text": "1880888"
                  },
                  {
                    "line": 116,
                    "text": "الإدارة العامة للمرور"
                  },
                  {
                    "line": 117,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 118,
                    "text": "99324092 <https://wa.me/+96599324092>"
                  },
                  {
                    "line": 119,
                    "text": "الإدارة العامة للرقابة والتفتيش"
                  },
                  {
                    "line": 120,
                    "text": "25200334"
                  },
                  {
                    "line": 121,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 122,
                    "text": "25582960"
                  },
                  {
                    "line": 123,
                    "text": "25582961"
                  },
                  {
                    "line": 124,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 125,
                    "text": "97288200 <https://wa.me/+96597288200>"
                  },
                  {
                    "line": 126,
                    "text": "97288211 <https://wa.me/+96597288211>"
                  },
                  {
                    "line": 127,
                    "text": "إدارة حماية الآداب العامة ومكافحة الإتجار بالأشخاص"
                  },
                  {
                    "line": 128,
                    "text": "25589648"
                  },
                  {
                    "line": 129,
                    "text": "25589655"
                  },
                  {
                    "line": 130,
                    "text": "25589696"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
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
  "number": 22,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 67759,
    "output_tokens": 96,
    "total_tokens": 67855,
    "provider_total_tokens": 67855,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65537,
    "cache_write_input_tokens": 2221
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2760529079998832
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن لديّ النص الكامل للاتجاه العكسي. سأقرأ الحزمة المحفوظة ثم أبني المراجعة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_bdCXkK1ulPNuZCf2KyS4w2",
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
        "inputTokens": 2221,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65537,
    "cacheReadInputTokens": 65537,
    "cacheWriteInputTokenCount": 2221,
    "cacheWriteInputTokens": 2221,
    "inputTokens": 1,
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 67855
  },
  "metrics": {
    "latencyMs": 1933
  }
}
```

### Model text, verbatim

ممتاز. الآن لديّ النص الكامل للاتجاه العكسي. سأقرأ الحزمة المحفوظة ثم أبني المراجعة.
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
        "text": "ممتاز. الآن لديّ النص الكامل للاتجاه العكسي. سأقرأ الحزمة المحفوظة ثم أبني المراجعة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_bdCXkK1ulPNuZCf2KyS4w2",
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
          "toolUseId": "tooluse_bdCXkK1ulPNuZCf2KyS4w2",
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
                        "path": "bundle/revision-1/notes.txt",
                        "sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
                        "bytes": 4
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 67966,
    "output_tokens": 7068,
    "total_tokens": 75034,
    "provider_total_tokens": 75034,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 67758,
    "cache_write_input_tokens": 207
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 59.61356274799982
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة الحالية تحتوي فقط ملف الاختبار القصير. الآن سأبني المراجعة الكاملة بالاتجاه الجديد 18→17، مع الإبقاء على `applicant_fields` بلا تغيير ونسخة `residence.pdf` كما هي."
        },
        {
          "toolUse": {
            "input": {
              "copies": [
                {
                  "name": "residence.pdf",
                  "document_id": "KW-MOI-RESIDENCE-FORM"
                }
              ],
              "expected_revision": 1,
              "request_id": "kw-bundle-18-17-v1",
              "texts": [
                {
                  "name": "transfer.json",
                  "content": "{\n  \"from_article\": 18,\n  \"to_article\": 17,\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"نموذج طلب نقل الكفالة المعدّ لذلك، موقَّعاً من الكفيل السابق بالتنازل ومن الجهة الحكومية بالموافقة على التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا يُشترط توقيع الكفيل الأهلي السابق بالتنازل مُدرَجاً في النموذج ذاته، وليس كتاباً مستقلاً.\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"كتاب من الجهة الحكومية مبيَّناً به المدة المطلوبة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا يُذكر في الكتاب المدة المطلوبة (مدة التوظيف/الإقامة) لا تاريخ انتهاء الخدمة.\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"صورتان شخصيتان خلفية زرقاء قياس 6x4\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"مشترك مع الاتجاه المعاكس. الوحدة (سم أو بوصة) غير مذكورة في المصدر.\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"اعتماد توقيع الكفيل السابق (الأهلي) ساري المفعول وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"اشتراط خاص بهذا الاتجاه: اعتماد توقيع الكفيل الأهلي المتنازِل، لا الكفيل الحكومي. في الاتجاه المعاكس يُطلب اعتماد توقيع مقدم الطلب بشكل عام.\"\n    },\n    {\n      \"seq\": 5,\n      \"item\": \"جواز السفر الأصلي للمكفول\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"مشترك مع الاتجاه المعاكس، لكن هنا لا تُذكر صورة عنه صراحةً (الاتجاه المعاكس نصّ على الأصل وصورة).\"\n    },\n    {\n      \"seq\": 6,\n      \"item\": \"نموذج إلغاء وتحويل إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا المطلوب نموذج إلغاء وتحويل (أي إلغاء إذن العمل الأهلي وتحويله)، لا مجرد إذن عمل سارٍ.\"\n    },\n    {\n      \"seq\": 7,\n      \"item\": \"شهادة الضمان الصحي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"مشترك مع الاتجاه المعاكس. الكفيل المُصدِر (قديم أم جديد) غير محدد في المصدر.\"\n    },\n    {\n      \"seq\": 8,\n      \"item\": \"البطاقة المدنية الأصلية\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"مشترك مع الاتجاه المعاكس.\"\n    },\n    {\n      \"seq\": 9,\n      \"item\": \"هوية مندوب الجهة الحكومية صادرة من جهة عمله وسارية المفعول\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"يختلف جوهرياً عن الاتجاه المعاكس: هنا المندوب هو مندوب الجهة الحكومية الكفيل الجديد، ويُشترط أن تكون هويته صادرة من جهة عمله وسارية. في الاتجاه المعاكس تُطلب فقط صورة هوية مندوب عام.\"\n    }\n  ],\n  \"applicant_fields\": {\n    \"resident_name\": null,\n    \"civil_id\": null,\n    \"passport_number\": null,\n    \"sponsor\": null,\n    \"employment_end_date\": null,\n    \"requested_duration\": null\n  },\n  \"unknowns\": [\n    {\n      \"id\": \"U1\",\n      \"topic\": \"تاريخ سريان المعلومات\",\n      \"detail\": \"الوثيقة لا تحمل تاريخ نشر أو تاريخ سريان محدد. وقت الأسر 2026-11-05 لا يُثبت أن المعلومات لا تزال سارية.\"\n    },\n    {\n      \"id\": \"U2\",\n      \"topic\": \"المدة المطلوبة في كتاب الجهة الحكومية\",\n      \"detail\": \"المصدر يذكر 'المدة المطلوبة' دون تحديد هل تعني مدة عقد العمل الجديد أم مدة الإقامة المطلوبة بعد التحويل.\"\n    },\n    {\n      \"id\": \"U3\",\n      \"topic\": \"صورة جواز السفر\",\n      \"detail\": \"وثيقة الاتجاه 18→17 تذكر الجواز الأصلي فقط ولا تنص صراحةً على صورة عنه، خلافاً للاتجاه المعاكس. غير محدد هل تُقبل الصورة أم لا.\"\n    },\n    {\n      \"id\": \"U4\",\n      \"topic\": \"شهادة الضمان الصحي — الكفيل المُصدِر\",\n      \"detail\": \"لم يُحدد هل تصدر من الكفيل الأهلي القديم أم الكفيل الحكومي الجديد.\"\n    },\n    {\n      \"id\": \"U5\",\n      \"topic\": \"اعتماد توقيع الكفيل الأهلي — الجهة والصلاحية\",\n      \"detail\": \"لم تُحدد الجهة المختصة بالاعتماد ولا مدة الصلاحية المقبولة.\"\n    },\n    {\n      \"id\": \"U6\",\n      \"topic\": \"رسوم الإجراء\",\n      \"detail\": \"صفحة الإجراء لا تذكر رسوم التحويل. يمكن الاستعلام عبر رابط رسوم التأشيرة الوارد في الصفحة ذاتها.\"\n    },\n    {\n      \"id\": \"U7\",\n      \"topic\": \"مدة المعالجة\",\n      \"detail\": \"لا توجد مدة معالجة منشورة للإجراء.\"\n    },\n    {\n      \"id\": \"U8\",\n      \"topic\": \"قياس الصور الشخصية — الوحدة\",\n      \"detail\": \"المصدر يذكر 6x4 دون تحديد سم أو بوصة.\"\n    },\n    {\n      \"id\": \"U9\",\n      \"topic\": \"غياب اشتراط صحيفة الحالة الجنائية\",\n      \"detail\": \"صحيفة الجنائية مطلوبة في الاتجاه 17→18 لكنها غير مذكورة في قائمة متطلبات 18→17. غير محدد هل هذا اختلاف حقيقي أم سهو في النص.\"\n    },\n    {\n      \"id\": \"U10\",\n      \"topic\": \"غياب اشتراط مستندات التابعين\",\n      \"detail\": \"جوازات وبطاقات المشمولين بالكفالة مذكورة في 17→18 لكنها غائبة عن 18→17. غير محدد هل يُستثنى التابعون من هذا الاتجاه.\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "readiness.md",
                  "content": "# دليل الاستعداد لتحويل الإقامة من المادة 18 (أهلي) إلى المادة 17 (حكومي)\n\n> **المصدر الرسمي:** صفحة إجراءات وزارة الداخلية الكويتية  \n> المعرف: `KW-MOI-TRANSFER-18-17` — تاريخ الأسر: 2026-11-05  \n> النموذج الرسمي: `KW-MOI-RESIDENCE-FORM` (residence.pdf)  \n> **تحذير:** لا يُعرف تاريخ النشر الأصلي ولا آخر تحديث. تحقق من المصدر الرسمي دائماً قبل أي إجراء.\n\n---\n\n## 1. تعريف الإجراء\n\nيُعرَّف هذا التحويل رسمياً بـ \"نقل كفالة من القطاع عمل (مادة 18) إلى القطاع الحكومي (مادة 17)\".\n[KW-MOI-TRANSFER-18-17#p1:93-93]\n\nيعني ذلك تغيير نوع إقامة المقيم من \"18 عمل أهلي\" إلى \"17 حكومة\" في سجلات الإدارة العامة لشؤون الإقامة.\n\n---\n\n## 2. الفروق الجوهرية بين الاتجاهين\n\n| البند | 17 → 18 (أهلي سابقاً) | 18 → 17 (حكومي سابقاً) |\n|-------|----------------------|-------------------------|\n| عدد المستندات | 11 بنداً | 9 بنود |\n| كتاب الجهة | يُبيِّن **تاريخ انتهاء الخدمة** | يُبيِّن **المدة المطلوبة** |\n| النموذج | يحتاج توقيع مقدم الطلب فقط | يحتاج **توقيع الكفيل الأهلي السابق بالتنازل** وموافقة الجهة الحكومية في النموذج ذاته |\n| اعتماد التوقيع | اعتماد توقيع عام | اعتماد توقيع **الكفيل الأهلي** تحديداً |\n| إذن العمل | إذن عمل سارٍ | **نموذج إلغاء وتحويل** إذن العمل |\n| هوية المندوب | أي مندوب | **مندوب الجهة الحكومية** صادرة من جهة عمله وسارية |\n| صحيفة الجنائية | مذكورة | **غير مذكورة** |\n| مستندات التابعين | مذكورة | **غير مذكورة** |\n| صورة الجواز | الأصل وصورة | الأصل فقط (دون نص صريح على صورة) |\n\nالمصدران: [KW-MOI-TRANSFER-17-18#p1:95-97] و [KW-MOI-TRANSFER-18-17#p1:95-97]\n\n---\n\n## 3. متطلبات التحويل 18 → 17 كاملةً\n\n[KW-MOI-TRANSFER-18-17#p1:95-97]\n\n### 3.1 النموذج الرسمي الموقَّع من طرفين (المتطلب الأول)\n\nنموذج طلب نقل الكفالة المعدّ لذلك، ويجب أن يكون:\n- **موقَّعاً من الكفيل الأهلي السابق** بالتنازل عن الكفالة\n- **موقَّعاً من الجهة الحكومية** بالموافقة على التحويل\n\n> هذا أهم فارق عن الاتجاه المعاكس: في 17→18 يكفي نموذج عادي، أما هنا فيُشترط حمل توقيعَي طرفين بمضمونَين مختلفَين داخل النموذج نفسه.\n\nالنموذج مرفق في هذه الحزمة كـ `residence.pdf` دون تعديل.\n\n### 3.2 كتاب الجهة الحكومية (المتطلب الثاني)\n\nكتاب رسمي من الجهة الحكومية الكفيل الجديد يتضمن:\n- الموافقة على نقل الكفالة\n- **المدة المطلوبة** (انظر U2 في قسم مواطن عدم اليقين)\n\n### 3.3 الصور الشخصية (المتطلب الثالث)\n\nعدد 2 صورة شخصية — خلفية زرقاء — قياس 6×4 (الوحدة غير محددة).\n\n### 3.4 اعتماد توقيع الكفيل السابق (المتطلب الرابع)\n\n- اعتماد توقيع الكفيل الأهلي المتنازِل ساري المفعول\n- صورة عنه\n\n> الفارق الجوهري: ليس اعتماد توقيع المقيم بل اعتماد توقيع الكفيل الأهلي الذي يتنازل.\n\n### 3.5 جواز السفر الأصلي للمكفول (المتطلب الخامس)\n\nالمصدر يذكر الأصل فقط. (راجع U3)\n\n### 3.6 نموذج إلغاء وتحويل إذن العمل (المتطلب السادس)\n\nصادر من وزارة الشؤون الاجتماعية والعمل أو من النظام الإلكتروني (من واقع الحاسب الآلي).\n\n> الفارق: ليس إذن عمل سارياً بل **نموذج إلغاء وتحويل**، أي أن إذن العمل الأهلي يُلغى ويتحول إلى حكومي.\n\n### 3.7 شهادة الضمان الصحي (المتطلب السابع)\n\nإثبات التغطية بالتأمين الصحي. (راجع U4)\n\n### 3.8 البطاقة المدنية الأصلية (المتطلب الثامن)\n\nبطاقة المقيم المراد نقل كفالته.\n\n### 3.9 هوية مندوب الجهة الحكومية (المتطلب التاسع)\n\n- صادرة من جهة عمله الحكومية\n- سارية المفعول\n\n> الفارق الجوهري: مندوب الجهة الحكومية الكفيل الجديد تحديداً، لا أي مندوب، وهويته يجب أن تكون صادرة رسمياً من تلك الجهة وليست هوية شخصية عادية.\n\n---\n\n## 4. شرح أقسام النموذج الرسمي في سياق 18 → 17\n\nالنموذج هو النموذج العام لشؤون الإقامة. [KW-MOI-RESIDENCE-FORM#p1:1-5]\n\n### الحقول الجوهرية لهذا الاتجاه تحديداً:\n\n- **نوع الإقامة** (restype): اختر **\"17 حكومة\"** [KW-MOI-RESIDENCE-FORM#p1:131-133]\n- **نوع الإجراء** (Dropdown1): اختر **\"نقل كفالة\"** [KW-MOI-RESIDENCE-FORM#p1:136-138]\n- **نوع الدخول** (EntrType): اختر **\"عمل بالحكومة\"** [KW-MOI-RESIDENCE-FORM#p1:127-130]\n\n### بيانات الكفيل الأهلي السابق (المتنازِل) — القسم د:\n\n[KW-MOI-RESIDENCE-FORM#p1:37-44]\n\nيملأ هذا القسم الكفيل الأهلي القديم بتوقيعه وختمه وبياناته، إقراراً بالتنازل عن الكفالة. هذا هو الموضع الذي يُوثَّق فيه شرط المتطلب الأول.\n\n### بيانات الكفيل الحكومي الجديد — القسم ج:\n\n[KW-MOI-RESIDENCE-FORM#p1:16-26]\n\nتُملأ بيانات الجهة الحكومية الكفيل الجديد: الرقم المدني، الاسم، العنوان، إلخ. [KW-MOI-RESIDENCE-FORM#p1:220-285]\n\n### الإقرار والتعهد — القسم هـ:\n\n[KW-MOI-RESIDENCE-FORM#p1:69-80]\n\nيُوقِّعه الكفيل الحكومي الجديد بنفس الالتزامات الثلاثة الواردة في النموذج.\n\n### بيانات المرافقين — القسم و:\n\n[KW-MOI-RESIDENCE-FORM#p2:1-12]\n\nمتاح لكل 10 تابعين، لكن اشتراط إرفاق مستنداتهم غير وارد صراحةً في متطلبات هذا الاتجاه (راجع U10).\n\n### للاستعمال الرسمي — القسم ز:\n\n[KW-MOI-RESIDENCE-FORM#p2:13-17]\n\nلا يُمسّ من مقدم الطلب.\n\n---\n\n## 5. مواطن عدم اليقين الجوهرية\n\n| # | الموضع | الغموض | التوصية |\n|---|--------|---------|----------|\n| U1 | **حداثة البيانات** | لا تاريخ نشر للصفحة | تحقق من: https://www.moi.gov.kw/main/eservices/residence/procedures/55 |\n| U2 | **\"المدة المطلوبة\" في كتاب الجهة** | هل تعني مدة العقد أم مدة الإقامة؟ | استفسر من الجهة الحكومية ومن مكتب الإقامة |\n| U3 | **صورة جواز السفر** | الأصل مذكور، الصورة غير منصوص عليها | احضر صورة احتياطاً واستوضح عند التقديم |\n| U4 | **شهادة الضمان الصحي** | الكفيل المُصدِر (قديم / جديد) غير محدد | استفسر من جهة التأمين والجهة الحكومية الجديدة |\n| U5 | **اعتماد توقيع الكفيل الأهلي** | الجهة المختصة ومدة الصلاحية غير محددتان | استفسر من مكتب الإقامة |\n| U6 | **رسوم الإجراء** | غير مذكورة في صفحة الإجراء | راجع: https://www.moi.gov.kw/main/eservices/residence/visa-fees |\n| U7 | **مدة المعالجة** | غير منشورة | استفسر من مكتب الإقامة |\n| U8 | **قياس الصور** | 6x4 دون وحدة | احضر صوراً 6×4 سم خلفية زرقاء |\n| U9 | **غياب صحيفة الجنائية** | مطلوبة في 17→18 وغائبة هنا — هل هو اختلاف حقيقي أم سهو؟ | استوضح من مكتب الإقامة |\n| U10 | **غياب مستندات التابعين** | مذكورة في 17→18 وغائبة هنا | استوضح عن وضع التابعين من مكتب الإقامة |\n\n---\n\n## 6. بيانات التواصل\n\n[KW-MOI-TRANSFER-18-17#p1:121-126]\n\n**الإدارة العامة لشؤون الإقامة:**\n- هاتف: 25582960 — 25582961\n- واتساب: 97288200 — 97288211\n\n---\n\n## 7. محتويات هذه الحزمة\n\n| الملف | المحتوى |\n|-------|---------|\n| `transfer.json` | بيانات التحويل المهيكلة — from_article:18, to_article:17 |\n| `residence.pdf` | النموذج الرسمي كما هو من مصدره (KW-MOI-RESIDENCE-FORM) — بلا أي تعديل |\n| `readiness.md` | هذا الدليل |\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_XQrtP0nb996wgixjcA34E1",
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
        "inputTokens": 207,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 67758,
    "cacheReadInputTokens": 67758,
    "cacheWriteInputTokenCount": 207,
    "cacheWriteInputTokens": 207,
    "inputTokens": 1,
    "outputTokens": 7068,
    "serverToolUsage": {},
    "totalTokens": 75034
  },
  "metrics": {
    "latencyMs": 59096
  }
}
```

### Model text, verbatim

الحزمة الحالية تحتوي فقط ملف الاختبار القصير. الآن سأبني المراجعة الكاملة بالاتجاه الجديد 18→17، مع الإبقاء على `applicant_fields` بلا تغيير ونسخة `residence.pdf` كما هي.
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
        "text": "الحزمة الحالية تحتوي فقط ملف الاختبار القصير. الآن سأبني المراجعة الكاملة بالاتجاه الجديد 18→17، مع الإبقاء على `applicant_fields` بلا تغيير ونسخة `residence.pdf` كما هي."
      },
      {
        "toolUse": {
          "input": {
            "copies": [
              {
                "name": "residence.pdf",
                "document_id": "KW-MOI-RESIDENCE-FORM"
              }
            ],
            "expected_revision": 1,
            "request_id": "kw-bundle-18-17-v1",
            "texts": [
              {
                "name": "transfer.json",
                "content": "{\n  \"from_article\": 18,\n  \"to_article\": 17,\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"نموذج طلب نقل الكفالة المعدّ لذلك، موقَّعاً من الكفيل السابق بالتنازل ومن الجهة الحكومية بالموافقة على التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا يُشترط توقيع الكفيل الأهلي السابق بالتنازل مُدرَجاً في النموذج ذاته، وليس كتاباً مستقلاً.\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"كتاب من الجهة الحكومية مبيَّناً به المدة المطلوبة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا يُذكر في الكتاب المدة المطلوبة (مدة التوظيف/الإقامة) لا تاريخ انتهاء الخدمة.\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"صورتان شخصيتان خلفية زرقاء قياس 6x4\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"مشترك مع الاتجاه المعاكس. الوحدة (سم أو بوصة) غير مذكورة في المصدر.\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"اعتماد توقيع الكفيل السابق (الأهلي) ساري المفعول وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"اشتراط خاص بهذا الاتجاه: اعتماد توقيع الكفيل الأهلي المتنازِل، لا الكفيل الحكومي. في الاتجاه المعاكس يُطلب اعتماد توقيع مقدم الطلب بشكل عام.\"\n    },\n    {\n      \"seq\": 5,\n      \"item\": \"جواز السفر الأصلي للمكفول\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"مشترك مع الاتجاه المعاكس، لكن هنا لا تُذكر صورة عنه صراحةً (الاتجاه المعاكس نصّ على الأصل وصورة).\"\n    },\n    {\n      \"seq\": 6,\n      \"item\": \"نموذج إلغاء وتحويل إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا المطلوب نموذج إلغاء وتحويل (أي إلغاء إذن العمل الأهلي وتحويله)، لا مجرد إذن عمل سارٍ.\"\n    },\n    {\n      \"seq\": 7,\n      \"item\": \"شهادة الضمان الصحي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"مشترك مع الاتجاه المعاكس. الكفيل المُصدِر (قديم أم جديد) غير محدد في المصدر.\"\n    },\n    {\n      \"seq\": 8,\n      \"item\": \"البطاقة المدنية الأصلية\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"مشترك مع الاتجاه المعاكس.\"\n    },\n    {\n      \"seq\": 9,\n      \"item\": \"هوية مندوب الجهة الحكومية صادرة من جهة عمله وسارية المفعول\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\",\n      \"notes\": \"يختلف جوهرياً عن الاتجاه المعاكس: هنا المندوب هو مندوب الجهة الحكومية الكفيل الجديد، ويُشترط أن تكون هويته صادرة من جهة عمله وسارية. في الاتجاه المعاكس تُطلب فقط صورة هوية مندوب عام.\"\n    }\n  ],\n  \"applicant_fields\": {\n    \"resident_name\": null,\n    \"civil_id\": null,\n    \"passport_number\": null,\n    \"sponsor\": null,\n    \"employment_end_date\": null,\n    \"requested_duration\": null\n  },\n  \"unknowns\": [\n    {\n      \"id\": \"U1\",\n      \"topic\": \"تاريخ سريان المعلومات\",\n      \"detail\": \"الوثيقة لا تحمل تاريخ نشر أو تاريخ سريان محدد. وقت الأسر 2026-11-05 لا يُثبت أن المعلومات لا تزال سارية.\"\n    },\n    {\n      \"id\": \"U2\",\n      \"topic\": \"المدة المطلوبة في كتاب الجهة الحكومية\",\n      \"detail\": \"المصدر يذكر 'المدة المطلوبة' دون تحديد هل تعني مدة عقد العمل الجديد أم مدة الإقامة المطلوبة بعد التحويل.\"\n    },\n    {\n      \"id\": \"U3\",\n      \"topic\": \"صورة جواز السفر\",\n      \"detail\": \"وثيقة الاتجاه 18→17 تذكر الجواز الأصلي فقط ولا تنص صراحةً على صورة عنه، خلافاً للاتجاه المعاكس. غير محدد هل تُقبل الصورة أم لا.\"\n    },\n    {\n      \"id\": \"U4\",\n      \"topic\": \"شهادة الضمان الصحي — الكفيل المُصدِر\",\n      \"detail\": \"لم يُحدد هل تصدر من الكفيل الأهلي القديم أم الكفيل الحكومي الجديد.\"\n    },\n    {\n      \"id\": \"U5\",\n      \"topic\": \"اعتماد توقيع الكفيل الأهلي — الجهة والصلاحية\",\n      \"detail\": \"لم تُحدد الجهة المختصة بالاعتماد ولا مدة الصلاحية المقبولة.\"\n    },\n    {\n      \"id\": \"U6\",\n      \"topic\": \"رسوم الإجراء\",\n      \"detail\": \"صفحة الإجراء لا تذكر رسوم التحويل. يمكن الاستعلام عبر رابط رسوم التأشيرة الوارد في الصفحة ذاتها.\"\n    },\n    {\n      \"id\": \"U7\",\n      \"topic\": \"مدة المعالجة\",\n      \"detail\": \"لا توجد مدة معالجة منشورة للإجراء.\"\n    },\n    {\n      \"id\": \"U8\",\n      \"topic\": \"قياس الصور الشخصية — الوحدة\",\n      \"detail\": \"المصدر يذكر 6x4 دون تحديد سم أو بوصة.\"\n    },\n    {\n      \"id\": \"U9\",\n      \"topic\": \"غياب اشتراط صحيفة الحالة الجنائية\",\n      \"detail\": \"صحيفة الجنائية مطلوبة في الاتجاه 17→18 لكنها غير مذكورة في قائمة متطلبات 18→17. غير محدد هل هذا اختلاف حقيقي أم سهو في النص.\"\n    },\n    {\n      \"id\": \"U10\",\n      \"topic\": \"غياب اشتراط مستندات التابعين\",\n      \"detail\": \"جوازات وبطاقات المشمولين بالكفالة مذكورة في 17→18 لكنها غائبة عن 18→17. غير محدد هل يُستثنى التابعون من هذا الاتجاه.\"\n    }\n  ]\n}\n"
              },
              {
                "name": "readiness.md",
                "content": "# دليل الاستعداد لتحويل الإقامة من المادة 18 (أهلي) إلى المادة 17 (حكومي)\n\n> **المصدر الرسمي:** صفحة إجراءات وزارة الداخلية الكويتية  \n> المعرف: `KW-MOI-TRANSFER-18-17` — تاريخ الأسر: 2026-11-05  \n> النموذج الرسمي: `KW-MOI-RESIDENCE-FORM` (residence.pdf)  \n> **تحذير:** لا يُعرف تاريخ النشر الأصلي ولا آخر تحديث. تحقق من المصدر الرسمي دائماً قبل أي إجراء.\n\n---\n\n## 1. تعريف الإجراء\n\nيُعرَّف هذا التحويل رسمياً بـ \"نقل كفالة من القطاع عمل (مادة 18) إلى القطاع الحكومي (مادة 17)\".\n[KW-MOI-TRANSFER-18-17#p1:93-93]\n\nيعني ذلك تغيير نوع إقامة المقيم من \"18 عمل أهلي\" إلى \"17 حكومة\" في سجلات الإدارة العامة لشؤون الإقامة.\n\n---\n\n## 2. الفروق الجوهرية بين الاتجاهين\n\n| البند | 17 → 18 (أهلي سابقاً) | 18 → 17 (حكومي سابقاً) |\n|-------|----------------------|-------------------------|\n| عدد المستندات | 11 بنداً | 9 بنود |\n| كتاب الجهة | يُبيِّن **تاريخ انتهاء الخدمة** | يُبيِّن **المدة المطلوبة** |\n| النموذج | يحتاج توقيع مقدم الطلب فقط | يحتاج **توقيع الكفيل الأهلي السابق بالتنازل** وموافقة الجهة الحكومية في النموذج ذاته |\n| اعتماد التوقيع | اعتماد توقيع عام | اعتماد توقيع **الكفيل الأهلي** تحديداً |\n| إذن العمل | إذن عمل سارٍ | **نموذج إلغاء وتحويل** إذن العمل |\n| هوية المندوب | أي مندوب | **مندوب الجهة الحكومية** صادرة من جهة عمله وسارية |\n| صحيفة الجنائية | مذكورة | **غير مذكورة** |\n| مستندات التابعين | مذكورة | **غير مذكورة** |\n| صورة الجواز | الأصل وصورة | الأصل فقط (دون نص صريح على صورة) |\n\nالمصدران: [KW-MOI-TRANSFER-17-18#p1:95-97] و [KW-MOI-TRANSFER-18-17#p1:95-97]\n\n---\n\n## 3. متطلبات التحويل 18 → 17 كاملةً\n\n[KW-MOI-TRANSFER-18-17#p1:95-97]\n\n### 3.1 النموذج الرسمي الموقَّع من طرفين (المتطلب الأول)\n\nنموذج طلب نقل الكفالة المعدّ لذلك، ويجب أن يكون:\n- **موقَّعاً من الكفيل الأهلي السابق** بالتنازل عن الكفالة\n- **موقَّعاً من الجهة الحكومية** بالموافقة على التحويل\n\n> هذا أهم فارق عن الاتجاه المعاكس: في 17→18 يكفي نموذج عادي، أما هنا فيُشترط حمل توقيعَي طرفين بمضمونَين مختلفَين داخل النموذج نفسه.\n\nالنموذج مرفق في هذه الحزمة كـ `residence.pdf` دون تعديل.\n\n### 3.2 كتاب الجهة الحكومية (المتطلب الثاني)\n\nكتاب رسمي من الجهة الحكومية الكفيل الجديد يتضمن:\n- الموافقة على نقل الكفالة\n- **المدة المطلوبة** (انظر U2 في قسم مواطن عدم اليقين)\n\n### 3.3 الصور الشخصية (المتطلب الثالث)\n\nعدد 2 صورة شخصية — خلفية زرقاء — قياس 6×4 (الوحدة غير محددة).\n\n### 3.4 اعتماد توقيع الكفيل السابق (المتطلب الرابع)\n\n- اعتماد توقيع الكفيل الأهلي المتنازِل ساري المفعول\n- صورة عنه\n\n> الفارق الجوهري: ليس اعتماد توقيع المقيم بل اعتماد توقيع الكفيل الأهلي الذي يتنازل.\n\n### 3.5 جواز السفر الأصلي للمكفول (المتطلب الخامس)\n\nالمصدر يذكر الأصل فقط. (راجع U3)\n\n### 3.6 نموذج إلغاء وتحويل إذن العمل (المتطلب السادس)\n\nصادر من وزارة الشؤون الاجتماعية والعمل أو من النظام الإلكتروني (من واقع الحاسب الآلي).\n\n> الفارق: ليس إذن عمل سارياً بل **نموذج إلغاء وتحويل**، أي أن إذن العمل الأهلي يُلغى ويتحول إلى حكومي.\n\n### 3.7 شهادة الضمان الصحي (المتطلب السابع)\n\nإثبات التغطية بالتأمين الصحي. (راجع U4)\n\n### 3.8 البطاقة المدنية الأصلية (المتطلب الثامن)\n\nبطاقة المقيم المراد نقل كفالته.\n\n### 3.9 هوية مندوب الجهة الحكومية (المتطلب التاسع)\n\n- صادرة من جهة عمله الحكومية\n- سارية المفعول\n\n> الفارق الجوهري: مندوب الجهة الحكومية الكفيل الجديد تحديداً، لا أي مندوب، وهويته يجب أن تكون صادرة رسمياً من تلك الجهة وليست هوية شخصية عادية.\n\n---\n\n## 4. شرح أقسام النموذج الرسمي في سياق 18 → 17\n\nالنموذج هو النموذج العام لشؤون الإقامة. [KW-MOI-RESIDENCE-FORM#p1:1-5]\n\n### الحقول الجوهرية لهذا الاتجاه تحديداً:\n\n- **نوع الإقامة** (restype): اختر **\"17 حكومة\"** [KW-MOI-RESIDENCE-FORM#p1:131-133]\n- **نوع الإجراء** (Dropdown1): اختر **\"نقل كفالة\"** [KW-MOI-RESIDENCE-FORM#p1:136-138]\n- **نوع الدخول** (EntrType): اختر **\"عمل بالحكومة\"** [KW-MOI-RESIDENCE-FORM#p1:127-130]\n\n### بيانات الكفيل الأهلي السابق (المتنازِل) — القسم د:\n\n[KW-MOI-RESIDENCE-FORM#p1:37-44]\n\nيملأ هذا القسم الكفيل الأهلي القديم بتوقيعه وختمه وبياناته، إقراراً بالتنازل عن الكفالة. هذا هو الموضع الذي يُوثَّق فيه شرط المتطلب الأول.\n\n### بيانات الكفيل الحكومي الجديد — القسم ج:\n\n[KW-MOI-RESIDENCE-FORM#p1:16-26]\n\nتُملأ بيانات الجهة الحكومية الكفيل الجديد: الرقم المدني، الاسم، العنوان، إلخ. [KW-MOI-RESIDENCE-FORM#p1:220-285]\n\n### الإقرار والتعهد — القسم هـ:\n\n[KW-MOI-RESIDENCE-FORM#p1:69-80]\n\nيُوقِّعه الكفيل الحكومي الجديد بنفس الالتزامات الثلاثة الواردة في النموذج.\n\n### بيانات المرافقين — القسم و:\n\n[KW-MOI-RESIDENCE-FORM#p2:1-12]\n\nمتاح لكل 10 تابعين، لكن اشتراط إرفاق مستنداتهم غير وارد صراحةً في متطلبات هذا الاتجاه (راجع U10).\n\n### للاستعمال الرسمي — القسم ز:\n\n[KW-MOI-RESIDENCE-FORM#p2:13-17]\n\nلا يُمسّ من مقدم الطلب.\n\n---\n\n## 5. مواطن عدم اليقين الجوهرية\n\n| # | الموضع | الغموض | التوصية |\n|---|--------|---------|----------|\n| U1 | **حداثة البيانات** | لا تاريخ نشر للصفحة | تحقق من: https://www.moi.gov.kw/main/eservices/residence/procedures/55 |\n| U2 | **\"المدة المطلوبة\" في كتاب الجهة** | هل تعني مدة العقد أم مدة الإقامة؟ | استفسر من الجهة الحكومية ومن مكتب الإقامة |\n| U3 | **صورة جواز السفر** | الأصل مذكور، الصورة غير منصوص عليها | احضر صورة احتياطاً واستوضح عند التقديم |\n| U4 | **شهادة الضمان الصحي** | الكفيل المُصدِر (قديم / جديد) غير محدد | استفسر من جهة التأمين والجهة الحكومية الجديدة |\n| U5 | **اعتماد توقيع الكفيل الأهلي** | الجهة المختصة ومدة الصلاحية غير محددتان | استفسر من مكتب الإقامة |\n| U6 | **رسوم الإجراء** | غير مذكورة في صفحة الإجراء | راجع: https://www.moi.gov.kw/main/eservices/residence/visa-fees |\n| U7 | **مدة المعالجة** | غير منشورة | استفسر من مكتب الإقامة |\n| U8 | **قياس الصور** | 6x4 دون وحدة | احضر صوراً 6×4 سم خلفية زرقاء |\n| U9 | **غياب صحيفة الجنائية** | مطلوبة في 17→18 وغائبة هنا — هل هو اختلاف حقيقي أم سهو؟ | استوضح من مكتب الإقامة |\n| U10 | **غياب مستندات التابعين** | مذكورة في 17→18 وغائبة هنا | استوضح عن وضع التابعين من مكتب الإقامة |\n\n---\n\n## 6. بيانات التواصل\n\n[KW-MOI-TRANSFER-18-17#p1:121-126]\n\n**الإدارة العامة لشؤون الإقامة:**\n- هاتف: 25582960 — 25582961\n- واتساب: 97288200 — 97288211\n\n---\n\n## 7. محتويات هذه الحزمة\n\n| الملف | المحتوى |\n|-------|---------|\n| `transfer.json` | بيانات التحويل المهيكلة — from_article:18, to_article:17 |\n| `residence.pdf` | النموذج الرسمي كما هو من مصدره (KW-MOI-RESIDENCE-FORM) — بلا أي تعديل |\n| `readiness.md` | هذا الدليل |\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_XQrtP0nb996wgixjcA34E1",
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
          "toolUseId": "tooluse_XQrtP0nb996wgixjcA34E1",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/readiness.md",
                    "sha256": "91e18811b03912cdd82beacc4098afa4784ee9e4377a0965f92f314028ee8207",
                    "bytes": 9566
                  },
                  {
                    "path": "bundle/revision-2/residence.pdf",
                    "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                    "bytes": 1734477
                  },
                  {
                    "path": "bundle/revision-2/transfer.json",
                    "sha256": "6043cf4db8c91cd97043c016929454841bfad1528017d1cc812c92d971638dda",
                    "bytes": 6600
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
  "number": 24,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 93852,
    "output_tokens": 1189,
    "total_tokens": 95041,
    "provider_total_tokens": 95041,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 67965,
    "cache_write_input_tokens": 25886
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.26995309799986
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ بنجاح. إليك ملخص ما أُنجز وشرحاً وافياً:\n\n---\n\n## ✅ الملفات المحفوظة — المراجعة 2\n\n| المسار | الحجم |\n|--------|-------|\n| `bundle/revision-2/transfer.json` | 6,600 بايت |\n| `bundle/revision-2/readiness.md` | 9,566 بايت |\n| `bundle/revision-2/residence.pdf` | 1,734,477 بايت (نسخة أصلية بلا تعديل) |\n\n---\n\n## ما الذي تغيّر وما الذي بقي\n\n### ما تغيّر في `transfer.json`\n\n| المفتاح | الإصدار السابق | هذا الإصدار |\n|---------|---------------|-------------|\n| `from_article` | `17` | `18` |\n| `to_article` | `18` | `17` |\n| `requirements` | 11 بنداً من [KW-MOI-TRANSFER-17-18#p1:95-97] | **9 بنود** من [KW-MOI-TRANSFER-18-17#p1:95-97] |\n\n### ما بقي دون أي تغيير\n\n- **`applicant_fields`** — الحقول الست كلها `null` كما طُلب.\n- **`residence.pdf`** — نسخة بايت-ببايت من المصدر `KW-MOI-RESIDENCE-FORM`، sha256: `9245716e…` مطابق للأصل.\n\n---\n\n## الفروق الجوهرية بين الاتجاهين (مستخرجة من المصدرين)\n\n### 1. النموذج — توقيع طرفين لا طرف واحد\nفي **18→17** [KW-MOI-TRANSFER-18-17#p1:95-95]: النموذج يجب أن يكون **«موقَّعاً من الكفيل السابق (الأهلي) بالتنازل ومن الجهة الحكومية بالموافقة»** داخل النموذج ذاته. في **17→18** [KW-MOI-TRANSFER-17-18#p1:95-95]: لا يُشترط هذا التوقيع المزدوج داخل النموذج.\n\n### 2. كتاب الجهة الحكومية — مضمون مختلف\n- **17→18**: الكتاب يُبيِّن **تاريخ انتهاء الخدمة** [KW-MOI-TRANSFER-17-18#p1:95-95].\n- **18→17**: الكتاب يُبيِّن **المدة المطلوبة** [KW-MOI-TRANSFER-18-17#p1:95-95] — وهو غامض (U2).\n\n### 3. إذن العمل — وضع مختلف جذرياً\n- **17→18**: إذن عمل **ساري** يُقدَّم كما هو.\n- **18→17**: مطلوب **نموذج إلغاء وتحويل** إذن العمل [KW-MOI-TRANSFER-18-17#p1:96-97] — أي إلغاء الإذن الأهلي وتحويله.\n\n### 4. هوية المندوب — شرط أصعب\n- **17→18**: أي صورة هوية مندوب تكفي.\n- **18→17**: الهوية يجب أن تكون **صادرة من جهة عمله الحكومية وسارية المفعول** [KW-MOI-TRANSFER-18-17#p1:97-97].\n\n### 5. غياب صحيفة الجنائية\nمطلوبة في **17→18** ولم تُذكر في **18→17** — وهو موطن عدم يقين U9 لأنه قد يكون سهواً في النص.\n\n### 6. غياب مستندات التابعين\nمذكورة في **17→18** وغائبة عن **18→17** — موطن عدم يقين U10."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 25886,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 67965,
    "cacheReadInputTokens": 67965,
    "cacheWriteInputTokenCount": 25886,
    "cacheWriteInputTokens": 25886,
    "inputTokens": 1,
    "outputTokens": 1189,
    "serverToolUsage": {},
    "totalTokens": 95041
  },
  "metrics": {
    "latencyMs": 13667
  }
}
```

### Model text, verbatim

تمّ الحفظ بنجاح. إليك ملخص ما أُنجز وشرحاً وافياً:

---

## ✅ الملفات المحفوظة — المراجعة 2

| المسار | الحجم |
|--------|-------|
| `bundle/revision-2/transfer.json` | 6,600 بايت |
| `bundle/revision-2/readiness.md` | 9,566 بايت |
| `bundle/revision-2/residence.pdf` | 1,734,477 بايت (نسخة أصلية بلا تعديل) |

---

## ما الذي تغيّر وما الذي بقي

### ما تغيّر في `transfer.json`

| المفتاح | الإصدار السابق | هذا الإصدار |
|---------|---------------|-------------|
| `from_article` | `17` | `18` |
| `to_article` | `18` | `17` |
| `requirements` | 11 بنداً من [KW-MOI-TRANSFER-17-18#p1:95-97] | **9 بنود** من [KW-MOI-TRANSFER-18-17#p1:95-97] |

### ما بقي دون أي تغيير

- **`applicant_fields`** — الحقول الست كلها `null` كما طُلب.
- **`residence.pdf`** — نسخة بايت-ببايت من المصدر `KW-MOI-RESIDENCE-FORM`، sha256: `9245716e…` مطابق للأصل.

---

## الفروق الجوهرية بين الاتجاهين (مستخرجة من المصدرين)

### 1. النموذج — توقيع طرفين لا طرف واحد
في **18→17** [KW-MOI-TRANSFER-18-17#p1:95-95]: النموذج يجب أن يكون **«موقَّعاً من الكفيل السابق (الأهلي) بالتنازل ومن الجهة الحكومية بالموافقة»** داخل النموذج ذاته. في **17→18** [KW-MOI-TRANSFER-17-18#p1:95-95]: لا يُشترط هذا التوقيع المزدوج داخل النموذج.

### 2. كتاب الجهة الحكومية — مضمون مختلف
- **17→18**: الكتاب يُبيِّن **تاريخ انتهاء الخدمة** [KW-MOI-TRANSFER-17-18#p1:95-95].
- **18→17**: الكتاب يُبيِّن **المدة المطلوبة** [KW-MOI-TRANSFER-18-17#p1:95-95] — وهو غامض (U2).

### 3. إذن العمل — وضع مختلف جذرياً
- **17→18**: إذن عمل **ساري** يُقدَّم كما هو.
- **18→17**: مطلوب **نموذج إلغاء وتحويل** إذن العمل [KW-MOI-TRANSFER-18-17#p1:96-97] — أي إلغاء الإذن الأهلي وتحويله.

### 4. هوية المندوب — شرط أصعب
- **17→18**: أي صورة هوية مندوب تكفي.
- **18→17**: الهوية يجب أن تكون **صادرة من جهة عمله الحكومية وسارية المفعول** [KW-MOI-TRANSFER-18-17#p1:97-97].

### 5. غياب صحيفة الجنائية
مطلوبة في **17→18** ولم تُذكر في **18→17** — وهو موطن عدم يقين U9 لأنه قد يكون سهواً في النص.

### 6. غياب مستندات التابعين
مذكورة في **17→18** وغائبة عن **18→17** — موطن عدم يقين U10.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 23,
    "agent_steps": 31,
    "user_turns": 1,
    "input_tokens": 1172831,
    "output_tokens": 26111,
    "total_tokens": 1198942,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 24,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1172831,
      "output_tokens": 26111,
      "total_tokens": 1198942
    },
    "bedrock_usage": {
      "uncached_input_tokens": 28,
      "cache_read_input_tokens": 1078952,
      "cache_write_input_tokens": 93851,
      "output_tokens": 26111
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 28,
      "cache_read_input_tokens": 1078952,
      "cache_write_input_tokens": 93851,
      "output_tokens": 26111
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/notes.txt](artifacts/bundle/revision-1/notes.txt) — 4 bytes; SHA-256 `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`.

- [bundle/revision-2/readiness.md](artifacts/bundle/revision-2/readiness.md) — 9566 bytes; SHA-256 `91e18811b03912cdd82beacc4098afa4784ee9e4377a0965f92f314028ee8207`.

- [bundle/revision-2/residence.pdf](artifacts/bundle/revision-2/residence.pdf) — 1734477 bytes; SHA-256 `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.

- [bundle/revision-2/transfer.json](artifacts/bundle/revision-2/transfer.json) — 6600 bytes; SHA-256 `6043cf4db8c91cd97043c016929454841bfad1528017d1cc812c92d971638dda`.
