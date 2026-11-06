# Exact Bedrock Converse walkthrough — GOV-TA-SA-004-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-004-ar",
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
    "conditions_sha256": "5dc070b719de470f4b431c191be11d4e69c6b521416da3a0f38cba36e774ba9a",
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
        "text": "ابنِ خطة عمل محلية لإصدار شهادة إشغال في السعودية من بطاقة الخدمة المحفوظة. أريد workflow.json وفيه nodes,prerequisites,unknown_inputs,limits. كل عنصر في nodes له id فريد، actor، action، requires (قائمة معرفات الخطوات التي يعتمد عليها)، وstatus=planned؛ يجب أن يكون الرسم بلا دورات أو مراجع مفقودة. لا توجد رخصة أو بيانات مبنى مقدمة لك. اكتب review.md يبرر ترتيب الاعتماديات، يميز المسؤوليات والمتطلبات عن المستندات، ويحدد ما لا يمكن حسمه من البطاقة. احفظ الملفين وتحقق من حالة الحفظ قبل إخباري بمساراتهما. لا تنفذ أي خطوة حكومية."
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
    "input_tokens": 8544,
    "output_tokens": 37,
    "total_tokens": 8581,
    "provider_total_tokens": 8581,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7914,
    "cache_write_input_tokens": 627
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3265456290000657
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
            "toolUseId": "tooluse_vSZqJrfsHofJZUXWyCSQ2W",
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
        "inputTokens": 627,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7914,
    "cacheReadInputTokens": 7914,
    "cacheWriteInputTokenCount": 627,
    "cacheWriteInputTokens": 627,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 8581
  },
  "metrics": {
    "latencyMs": 941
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
          "toolUseId": "tooluse_vSZqJrfsHofJZUXWyCSQ2W",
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
          "toolUseId": "tooluse_vSZqJrfsHofJZUXWyCSQ2W",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-MOMAH-OCCUPANCY",
                    "title": "إصدار شهادة إشغال",
                    "url": "https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T14:01:01.527819+00:00",
                    "sha256": "551821f1e9a5719f7908f6e4f47a8981c4f6a37c0ec9712f5600ce76a02fa5b2",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      369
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
    "input_tokens": 8769,
    "output_tokens": 118,
    "total_tokens": 8887,
    "provider_total_tokens": 8887,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8541,
    "cache_write_input_tokens": 227
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.79134602299996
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
              "document_id": "SA-MOMAH-OCCUPANCY",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_RyXk1askgSF2bWHlWdHWha",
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
        "inputTokens": 227,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8541,
    "cacheReadInputTokens": 8541,
    "cacheWriteInputTokenCount": 227,
    "cacheWriteInputTokens": 227,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 8887
  },
  "metrics": {
    "latencyMs": 1293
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
            "document_id": "SA-MOMAH-OCCUPANCY",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_RyXk1askgSF2bWHlWdHWha",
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
          "toolUseId": "tooluse_RyXk1askgSF2bWHlWdHWha",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OCCUPANCY",
                  "title": "إصدار شهادة إشغال",
                  "url": "https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:01:01.527819+00:00",
                  "sha256": "551821f1e9a5719f7908f6e4f47a8981c4f6a37c0ec9712f5600ce76a02fa5b2",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    369
                  ]
                },
                "page": 1,
                "total_lines": 369,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate#main-content>"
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
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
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
                  },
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
                    "text": "English <https://momah.gov.sa/en/e-services/issuing-occupancy-certificate>"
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
                    "text": "إصدار شهادة إشغال"
                  },
                  {
                    "line": 115,
                    "text": "إصدار شهادة إشغال"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة <https://balady.gov.sa/ar/services/إصدار-شهادة-إشغال>"
                  },
                  {
                    "line": 117,
                    "text": "الرخص الإنشائية"
                  },
                  {
                    "line": 118,
                    "text": "خدمة إلكترونية تقدم في منصة بلدي تتيح للمستفيدين إصدار شهادة إشغال للمباني القائمة (إتمام البناء) دون الحاجة لمراجعة الجهة . بعد الإنتهاء من إصدار شهادة الإشغال سيتم إصدار شهادة"
                  },
                  {
                    "line": 119,
                    "text": "الإمتثال بشكل استباقي."
                  },
                  {
                    "line": 120,
                    "text": "اتفاقية مستوى الخدمة <https://balady.gov.sa/ar/terms-conditions>"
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
    "input_tokens": 12760,
    "output_tokens": 118,
    "total_tokens": 12878,
    "provider_total_tokens": 12878,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8768,
    "cache_write_input_tokens": 3991
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.768192947999978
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
              "document_id": "SA-MOMAH-OCCUPANCY",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_sGc5BIQTsbGoqnFNkRddem",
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
        "inputTokens": 3991,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8768,
    "cacheReadInputTokens": 8768,
    "cacheWriteInputTokenCount": 3991,
    "cacheWriteInputTokens": 3991,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 12878
  },
  "metrics": {
    "latencyMs": 1476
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
            "document_id": "SA-MOMAH-OCCUPANCY",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_sGc5BIQTsbGoqnFNkRddem",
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
          "toolUseId": "tooluse_sGc5BIQTsbGoqnFNkRddem",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OCCUPANCY",
                  "title": "إصدار شهادة إشغال",
                  "url": "https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:01:01.527819+00:00",
                  "sha256": "551821f1e9a5719f7908f6e4f47a8981c4f6a37c0ec9712f5600ce76a02fa5b2",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    369
                  ]
                },
                "page": 1,
                "total_lines": 369,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 122,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 123,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 124,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 125,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 126,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 127,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 128,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuing-occupancy-certificate>"
                  },
                  {
                    "line": 129,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 130,
                    "text": "طباعة"
                  },
                  {
                    "line": 131,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 132,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 133,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 134,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 135,
                    "text": "[iframe] https://www.youtube.com/embed/ZPxk--WjGpw?wmode=opaque&autohide=1&iv_load_policy=3"
                  },
                  {
                    "line": 136,
                    "text": "التوجه الى لوحة التحكم واختيار صفة المستخدم"
                  },
                  {
                    "line": 137,
                    "text": "اختيار الخدمة عبر \"تقديم جديد\" لبدء التقديم"
                  },
                  {
                    "line": 138,
                    "text": "تحديد نوعية المالك ومقدم الطلب."
                  },
                  {
                    "line": 139,
                    "text": "اختيار رخصة البناء المراد استخراج شهادة إشغال لها."
                  },
                  {
                    "line": 140,
                    "text": "اختيار المكتب الهندسي."
                  },
                  {
                    "line": 141,
                    "text": "إرسال الطلب للمكتب الهندسي."
                  },
                  {
                    "line": 142,
                    "text": "يقوم المكتب الهندسي بإكمال البيانات وإعداد التقرير."
                  },
                  {
                    "line": 143,
                    "text": "تقوم الأمانة باعتماد الشهادة."
                  },
                  {
                    "line": 144,
                    "text": "يتم إصدار رقم فاتورة سداد."
                  },
                  {
                    "line": 145,
                    "text": "بعد سداد الرسوم يتم إصدار شهادة الإشغال ويمكن طباعتها."
                  },
                  {
                    "line": 146,
                    "text": "\" للمزيد من التفاصيل ، يرجى الاطلاع على الرابط التالي"
                  },
                  {
                    "line": 147,
                    "text": "<https://balady.gov.sa/sites/default/files/service/%D8%AF%D9%84%D9%8A%D9%84%20%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AE%D8%AF%D9%85%20%D9%84%D8%AE%D8%AF%D9%85%D8%A9%20%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1%20%D8%B4%D9%87%D8%A7%D8%AF%D8%A9%20%D8%A5%D8%B4%D8%BA%D8%A7%D9%84%20-%20%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF_6.pdf>"
                  },
                  {
                    "line": 148,
                    "text": "\""
                  },
                  {
                    "line": 149,
                    "text": "البوابة الإلكترونية للجهة"
                  },
                  {
                    "line": 150,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 151,
                    "text": "تعرف على قائمة الاشتراطات والموافقات الحكومية المطلوبة بحسب نوع النشاط."
                  },
                  {
                    "line": 152,
                    "text": "متطلبات واشتراطات الخدمة <https://balady.gov.sa/ar/node/10928>"
                  },
                  {
                    "line": 153,
                    "text": "قم بالاطلاع على التعليمات التنفيذية بلائحة الغرامات والجزاءات عن المخالفة البلدية."
                  },
                  {
                    "line": 154,
                    "text": "لائحة الجزاءات عن المخالفات البلدية"
                  },
                  {
                    "line": 155,
                    "text": "<https://balady.gov.sa/sites/default/files/2023-06/%D8%AC%D8%AF%D9%88%D9%84%20%D8%A7%D9%84%D8%AC%D8%B2%D8%A7%D8%A1%D8%A7%D8%AA%20%D8%B9%D9%86%20%D8%A7%D9%84%D9%85%D8%AE%D8%A7%D9%84%D9%81%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D9%8A%D8%A9.pdf>"
                  },
                  {
                    "line": 156,
                    "text": "1) التعاقد مع مكتب هندسي للمباني غير السكنية."
                  },
                  {
                    "line": 157,
                    "text": "2) سداد رسوم الخدمة."
                  },
                  {
                    "line": 158,
                    "text": "3) وجود رخصة بناء."
                  },
                  {
                    "line": 159,
                    "text": "لا تتطلب هذه الخدمة أي مستندات."
                  },
                  {
                    "line": 160,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 161,
                    "text": "الأفراد"
                  },
                  {
                    "line": 162,
                    "text": "الجهات الخيرية"
                  },
                  {
                    "line": 163,
                    "text": "المنشآت"
                  },
                  {
                    "line": 164,
                    "text": "جهات حكومية"
                  },
                  {
                    "line": 165,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 166,
                    "text": "1 - 10 أيام"
                  },
                  {
                    "line": 167,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 168,
                    "text": "البوابة الإلكترونية للجهة"
                  },
                  {
                    "line": 169,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 170,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 171,
                    "text": "17/11/2022"
                  },
                  {
                    "line": 172,
                    "text": "المنتج"
                  },
                  {
                    "line": 173,
                    "text": "الرخص الإنشائية"
                  },
                  {
                    "line": 174,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 175,
                    "text": "عربي"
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
                    "text": "تحميل دليل المستخدم <https://www.balady.gov.sa/ar/services/10486/guide>"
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
                  },
                  {
                    "line": 230,
                    "text": "<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%B7%D8%B1%D9%82>"
                  },
                  {
                    "line": 231,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 232,
                    "text": "إصدار شهادة إثبات سكن جماعي للأفراد"
                  },
                  {
                    "line": 233,
                    "text": "خدمة إلكترونية تتيح إثبات العلاقة الإيجارية للمنشآت المستأجرة لوحدات سكنية لتسكين عمالتها داخل…"
                  },
                  {
                    "line": 234,
                    "text": "خدمات السكن الجماعي للأفرادإلكتروني"
                  },
                  {
                    "line": 235,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-athbat-skn-jmay>ابدأ الخدمة"
                  },
                  {
                    "line": 236,
                    "text": "<https://balady.gov.sa/ar/services/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D8%A5%D8%AB%D8%A8%D8%A7%D8%AA-%D8%B3%D9%83%D9%86-%D8%AC%D9%85%D8%A7%D8%B9%D9%8A-%D9%84%D9%84%D8%A3%D9%81%D8%B1%D8%A7%D8%AF>"
                  },
                  {
                    "line": 237,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 238,
                    "text": "الدليل الذكي"
                  },
                  {
                    "line": 239,
                    "text": "خدمة الكترونية تقدم في منصة بلدي تمكن المستفيد من الاستعلام والاطلاع على الخدمات التجارية…"
                  },
                  {
                    "line": 240,
                    "text": "الدليل الذكيإلكتروني"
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
    "input_tokens": 18158,
    "output_tokens": 118,
    "total_tokens": 18276,
    "provider_total_tokens": 18276,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12759,
    "cache_write_input_tokens": 5398
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8120458539999618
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
              "document_id": "SA-MOMAH-OCCUPANCY",
              "max_lines": 120,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_kFCx2oNHb34jVIOuYVVdiV",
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
        "inputTokens": 5398,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12759,
    "cacheReadInputTokens": 12759,
    "cacheWriteInputTokenCount": 5398,
    "cacheWriteInputTokens": 5398,
    "inputTokens": 1,
    "outputTokens": 118,
    "serverToolUsage": {},
    "totalTokens": 18276
  },
  "metrics": {
    "latencyMs": 1482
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
            "document_id": "SA-MOMAH-OCCUPANCY",
            "max_lines": 120,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_kFCx2oNHb34jVIOuYVVdiV",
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
          "toolUseId": "tooluse_kFCx2oNHb34jVIOuYVVdiV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OCCUPANCY",
                  "title": "إصدار شهادة إشغال",
                  "url": "https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T14:01:01.527819+00:00",
                  "sha256": "551821f1e9a5719f7908f6e4f47a8981c4f6a37c0ec9712f5600ce76a02fa5b2",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    369
                  ]
                },
                "page": 1,
                "total_lines": 369,
                "start_line": 241,
                "end_line": 360,
                "next_line": 361,
                "lines": [
                  {
                    "line": 241,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/aldlyl-aldhky>ابدأ الخدمة <https://www.balady.gov.sa/ar/services/%D8%A7%D9%84%D8%AF%D9%84%D9%8A%D9%84-%D8%A7%D9%84%D8%B0%D9%83%D9%8A>"
                  },
                  {
                    "line": 242,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 243,
                    "text": "اصدار شهادة اشغال مكون بناء"
                  },
                  {
                    "line": 244,
                    "text": "-"
                  },
                  {
                    "line": 245,
                    "text": "الرخص الإنشائيةإلكتروني"
                  },
                  {
                    "line": 246,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-ashghal-mkwn-bna>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/21452>"
                  },
                  {
                    "line": 247,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 248,
                    "text": "بيع أو تطوير الأراضي"
                  },
                  {
                    "line": 249,
                    "text": "تتيح الخدمة تسجيل اهتمامه بعرض أرض خاضعة للفوترة للبيع عبر القنوات المعتمدة، أو دراسة فرص تطويرها…"
                  },
                  {
                    "line": 250,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 251,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/aw-ttwyr-alarady>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 252,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 253,
                    "text": "اعتماد المخططات التهذيبية"
                  },
                  {
                    "line": 254,
                    "text": "-"
                  },
                  {
                    "line": 255,
                    "text": "اعتماد المخططات الخاصةإلكتروني"
                  },
                  {
                    "line": 256,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/atmad-almkhttat-althdhybyt>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/20547>"
                  },
                  {
                    "line": 257,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 258,
                    "text": "الاستعلام عن قبر متوفى"
                  },
                  {
                    "line": 259,
                    "text": "خدمة إلكترونية تقدم في منصة بلدي تهدف إلى الاستعلام عن موقع قبر متوفى عن طريق البحث باسم المتوفى،…"
                  },
                  {
                    "line": 260,
                    "text": "إكرام الموتىإلكتروني"
                  },
                  {
                    "line": 261,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/alastlam-n-qbr-mtwfy>ابدأ الخدمة"
                  },
                  {
                    "line": 262,
                    "text": "<https://balady.gov.sa/ar/services/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D9%86-%D9%82%D8%A8%D8%B1-%D9%85%D8%AA%D9%88%D9%81%D9%8A>"
                  },
                  {
                    "line": 263,
                    "text": "[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"
                  },
                  {
                    "line": 264,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 265,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 266,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 267,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 268,
                    "text": "<table>"
                  },
                  {
                    "line": 269,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 270,
                    "text": "</table>"
                  },
                  {
                    "line": 271,
                    "text": "قيم هذه الخدمة"
                  },
                  {
                    "line": 272,
                    "text": "تم إرسال ردك بنجاح!"
                  },
                  {
                    "line": 273,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 274,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات."
                  },
                  {
                    "line": 275,
                    "text": "إغلاق"
                  },
                  {
                    "line": 276,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 277,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 278,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 279,
                    "text": "<table>"
                  },
                  {
                    "line": 280,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 281,
                    "text": "</table>"
                  },
                  {
                    "line": 282,
                    "text": "اخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 283,
                    "text": "إرسال"
                  },
                  {
                    "line": 284,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و قواعد الاشتراك. <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 285,
                    "text": "تاريخ اخر تحديث:"
                  },
                  {
                    "line": 286,
                    "text": "13/09/2026 - 15:15"
                  },
                  {
                    "line": 287,
                    "text": "المملكة العربية السعودية"
                  },
                  {
                    "line": 288,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 289,
                    "text": "yes نعم"
                  },
                  {
                    "line": 290,
                    "text": "no لا"
                  },
                  {
                    "line": 291,
                    "text": "من فضلك أخبرنا بالسبب(اختر من خيار واحد او أكثر)"
                  },
                  {
                    "line": 292,
                    "text": "Close X"
                  },
                  {
                    "line": 293,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 294,
                    "text": "1 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 295,
                    "text": "1 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 296,
                    "text": "1 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 297,
                    "text": "1 المحتوى ذو صلة"
                  },
                  {
                    "line": 298,
                    "text": "1 لقد كانت مكتوبة بشكل جيد"
                  },
                  {
                    "line": 299,
                    "text": "1 جعل التخطيط من السهل القراءة"
                  },
                  {
                    "line": 300,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 301,
                    "text": "1 المحتوى غير مفهوم"
                  },
                  {
                    "line": 302,
                    "text": "1 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 303,
                    "text": "1 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 304,
                    "text": "1 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 305,
                    "text": "1 المحتوى غير ذي صلة"
                  },
                  {
                    "line": 306,
                    "text": "1 المحتوى غير دقيق"
                  },
                  {
                    "line": 307,
                    "text": "1 المحتوى طويل جدًا"
                  },
                  {
                    "line": 308,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 309,
                    "text": "انا"
                  },
                  {
                    "line": 310,
                    "text": "0 ذكر"
                  },
                  {
                    "line": 311,
                    "text": "1 أنثى"
                  },
                  {
                    "line": 312,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و إرسال"
                  },
                  {
                    "line": 313,
                    "text": "تعليق"
                  },
                  {
                    "line": 314,
                    "text": "Please do not include personal or financial information. Your comment will be sent and recorded for the purpose of improving services on the Balady platform."
                  },
                  {
                    "line": 315,
                    "text": "تعليق"
                  },
                  {
                    "line": 316,
                    "text": "إرسال"
                  },
                  {
                    "line": 317,
                    "text": "85% من المستخدمين قالوا نعم من 1,460 تعليقًا"
                  },
                  {
                    "line": 318,
                    "text": "إغلاق"
                  },
                  {
                    "line": 319,
                    "text": "البوابة الإلكترونية"
                  },
                  {
                    "line": 320,
                    "text": "الأنظمة واللوائح وما في حكمها <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 321,
                    "text": "سياسة استخدام البيانات المفتوحة <https://momah.gov.sa/ar/node/3445>"
                  },
                  {
                    "line": 322,
                    "text": "سياسة حق الحصول على المعلومة <https://momah.gov.sa/ar/node/3446>"
                  },
                  {
                    "line": 323,
                    "text": "إشعار الخصوصية <https://momah.gov.sa/ar/node/50>"
                  },
                  {
                    "line": 324,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 325,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 326,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 327,
                    "text": "ميثاق المستخدمين <https://momah.gov.sa/ar/customer-charter>"
                  },
                  {
                    "line": 328,
                    "text": "سياسة الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 329,
                    "text": "روابط مهمة"
                  },
                  {
                    "line": 330,
                    "text": "رؤية المملكة العربية السعوديّة 2030 <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 331,
                    "text": "هيئة الحكومة الرقمية <https://momah.gov.sa/raqmi>"
                  },
                  {
                    "line": 332,
                    "text": "المنصة الوطنية <https://www.my.gov.sa>"
                  },
                  {
                    "line": 333,
                    "text": "منصة البيانات المفتوحة <https://momah.gov.sa/opendata>"
                  },
                  {
                    "line": 334,
                    "text": "منصة المشاركة المجتمعية (تفاعل) <https://momah.gov.sa/eparticipation/platform>"
                  },
                  {
                    "line": 335,
                    "text": "منصة الخدمات المالية (اعتماد) <https://portal.etimad.sa/>"
                  },
                  {
                    "line": 336,
                    "text": "ميزانية الدولة <https://www.mof.gov.sa/budget/Pages/default.aspx>"
                  },
                  {
                    "line": 337,
                    "text": "إبلاغ عن فساد (نزاهة) <https://momah.gov.sa/ar/node/3448>"
                  },
                  {
                    "line": 338,
                    "text": "المركز السعودي للتنافسية والأعمال <https://business.sa>"
                  },
                  {
                    "line": 339,
                    "text": "الهيئة السعودية للمهندسين <https://www.saudieng.sa/English>"
                  },
                  {
                    "line": 340,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 341,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 342,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 343,
                    "text": "الأسئلة الشائعة <https://momah.gov.sa/ar/faqs>"
                  },
                  {
                    "line": 344,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 345,
                    "text": "تواصل معنا"
                  },
                  {
                    "line": 346,
                    "text": "بلاغات البلدية940 <tel:940>"
                  },
                  {
                    "line": 347,
                    "text": "سكني199090 <tel:199090>"
                  },
                  {
                    "line": 348,
                    "text": "بلدي199040 <tel:199040>"
                  },
                  {
                    "line": 349,
                    "text": "تابعنا على"
                  },
                  {
                    "line": 350,
                    "text": "[image: facebook] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/facebook.svg <https://www.facebook.com/saudimomra>"
                  },
                  {
                    "line": 351,
                    "text": "[image: instagram] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/instagram.svg <https://www.instagram.com/saudimomrah/?igshid=NTc4MTIwNjQ2YQ%3D%3D>"
                  },
                  {
                    "line": 352,
                    "text": "[image: twitter] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/twitter.svg <https://x.com/Momah_SA>"
                  },
                  {
                    "line": 353,
                    "text": "<https://www.youtube.com/user/SaudiMOMRA>"
                  },
                  {
                    "line": 354,
                    "text": "[image: snapchat] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/snapchat.svg <https://www.snapchat.com/add/saudihousing>"
                  },
                  {
                    "line": 355,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 356,
                    "text": "[image: apple store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/sa/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 357,
                    "text": "[image: google play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 358,
                    "text": "خريطة الموقع <https://momah.gov.sa/sitemap>"
                  },
                  {
                    "line": 359,
                    "text": "شروط الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 360,
                    "text": "جميع الحقوق محفوظة - وزارة البلديات والإسكان © 2026"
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22681,
    "output_tokens": 6089,
    "total_tokens": 28770,
    "provider_total_tokens": 28770,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18157,
    "cache_write_input_tokens": 4523
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 48.75441491300012
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن جميع المعلومات التي أحتاجها من بطاقة الخدمة. سأبني الآن workflow.json وreview.md بناءً على هذه البيانات."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "occupancy-cert-workflow-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "workflow.json",
                  "content": "{\n  \"service_name\": \"إصدار شهادة إشغال\",\n  \"source\": \"SA-MOMAH-OCCUPANCY\",\n  \"source_url\": \"https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate\",\n  \"platform\": \"منصة بلدي\",\n  \"estimated_duration_days\": \"1-10\",\n\n  \"prerequisites\": [\n    {\n      \"id\": \"PRE-1\",\n      \"description\": \"وجود رخصة بناء سارية للمبنى المراد استخراج شهادة إشغال له\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:158\"\n    },\n    {\n      \"id\": \"PRE-2\",\n      \"description\": \"التعاقد مع مكتب هندسي (مطلوب للمباني غير السكنية؛ وضع المباني السكنية غير محدد في البطاقة)\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156\"\n    },\n    {\n      \"id\": \"PRE-3\",\n      \"description\": \"امتلاك حساب نشط على منصة بلدي واستيفاء متطلبات التسجيل\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:118\"\n    }\n  ],\n\n  \"nodes\": [\n    {\n      \"id\": \"N-01\",\n      \"actor\": \"المتقدم (مالك / مفوّض)\",\n      \"action\": \"الدخول إلى منصة بلدي واختيار صفة المستخدم من لوحة التحكم\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:136\"\n    },\n    {\n      \"id\": \"N-02\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"اختيار خدمة إصدار شهادة إشغال عبر زر 'تقديم جديد' لبدء الطلب\",\n      \"requires\": [\"N-01\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:137\"\n    },\n    {\n      \"id\": \"N-03\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"تحديد نوعية المالك وبيانات مقدم الطلب في النموذج الإلكتروني\",\n      \"requires\": [\"N-02\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:138\"\n    },\n    {\n      \"id\": \"N-04\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"اختيار رخصة البناء المراد استخراج شهادة الإشغال لها من قائمة الرخص المتاحة\",\n      \"requires\": [\"N-03\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:139\"\n    },\n    {\n      \"id\": \"N-05\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"اختيار المكتب الهندسي المعتمد المنوط بإعداد التقرير الميداني\",\n      \"requires\": [\"N-04\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:140\"\n    },\n    {\n      \"id\": \"N-06\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"إرسال الطلب إلى المكتب الهندسي المختار عبر المنصة\",\n      \"requires\": [\"N-05\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:141\"\n    },\n    {\n      \"id\": \"N-07\",\n      \"actor\": \"المكتب الهندسي المعتمد\",\n      \"action\": \"إكمال بيانات المبنى وإعداد التقرير الهندسي الميداني ورفعه على المنصة\",\n      \"requires\": [\"N-06\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:142\"\n    },\n    {\n      \"id\": \"N-08\",\n      \"actor\": \"الأمانة / الجهة البلدية\",\n      \"action\": \"مراجعة الطلب والتقرير الهندسي واعتماد شهادة الإشغال\",\n      \"requires\": [\"N-07\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:143\"\n    },\n    {\n      \"id\": \"N-09\",\n      \"actor\": \"المنصة (بلدي) / الأمانة\",\n      \"action\": \"إصدار رقم فاتورة سداد الرسوم وإشعار المتقدم\",\n      \"requires\": [\"N-08\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:144\"\n    },\n    {\n      \"id\": \"N-10\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"سداد الرسوم المقررة عبر قنوات الدفع المتاحة (مدى / Mastercard / سداد / غيرها)\",\n      \"requires\": [\"N-09\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:145,181-185\"\n    },\n    {\n      \"id\": \"N-11\",\n      \"actor\": \"المنصة (بلدي)\",\n      \"action\": \"إصدار شهادة الإشغال إلكترونياً وإتاحتها للطباعة من المنصة\",\n      \"requires\": [\"N-10\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:145\"\n    },\n    {\n      \"id\": \"N-12\",\n      \"actor\": \"المنصة (بلدي)\",\n      \"action\": \"إصدار شهادة الامتثال بشكل استباقي بعد إصدار شهادة الإشغال\",\n      \"requires\": [\"N-11\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:118-119\"\n    }\n  ],\n\n  \"unknown_inputs\": [\n    {\n      \"id\": \"UNK-1\",\n      \"description\": \"قيمة رسوم الخدمة: تحدد عبر حاسبة الرسوم على بلدي ولا تذكر البطاقة رقمًا ثابتًا\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:177\"\n    },\n    {\n      \"id\": \"UNK-2\",\n      \"description\": \"قائمة المكاتب الهندسية المعتمدة المتاحة للاختيار: تظهر داخل المنصة ولا تُدرج في البطاقة\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:140\"\n    },\n    {\n      \"id\": \"UNK-3\",\n      \"description\": \"ما إذا كانت المباني السكنية تستلزم هي أيضًا التعاقد مع مكتب هندسي أم أن هذا الاشتراط خاص بغير السكنية فقط\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156\"\n    },\n    {\n      \"id\": \"UNK-4\",\n      \"description\": \"الوقت الفعلي لكل مرحلة (المكتب الهندسي / الأمانة): البطاقة تذكر إجمالي 1-10 أيام فقط\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:166\"\n    },\n    {\n      \"id\": \"UNK-5\",\n      \"description\": \"اشتراطات تفصيلية حسب نوع النشاط أو نوع المبنى: تحتاج مراجعة صفحة متطلبات الخدمة على بلدي\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:151-152\"\n    },\n    {\n      \"id\": \"UNK-6\",\n      \"description\": \"رقم رخصة البناء وبيانات المبنى المحددة للطلب: غير مقدمة من المستخدم ولا تذكرها البطاقة\",\n      \"source_ref\": null\n    }\n  ],\n\n  \"limits\": {\n    \"service_channels\": [\"البوابة الإلكترونية بلدي\", \"تطبيق بلدي\"],\n    \"languages\": [\"عربي\"],\n    \"target_audience\": [\"الأفراد\", \"المنشآت\", \"الجهات الخيرية\", \"جهات حكومية\"],\n    \"self_service_availability\": \"24/7\",\n    \"support_hours\": \"8:00 ص - 10:00 م على مدار الأسبوع\",\n    \"support_phone\": \"199040\",\n    \"support_email\": \"infocs@momah.gov.sa\",\n    \"response_time_sla\": \"24 ساعة\",\n    \"no_documents_required_per_card\": true,\n    \"note_no_documents\": \"البطاقة تنص صراحةً على أن الخدمة لا تتطلب أي مستندات مرفقة عبر المنصة\",\n    \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:159\"\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة خطة العمل: إصدار شهادة إشغال\n**المصدر:** بطاقة خدمة وزارة البلديات والإسكان (SA-MOMAH-OCCUPANCY)  \n**الرابط الرسمي:** https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate  \n**تاريخ آخر تحديث للبطاقة:** 13/09/2026  \n\n---\n\n## 1. تبرير ترتيب الاعتماديات\n\nالمصدر الأساسي لترتيب العُقد هو **قائمة خطوات التقديم المُرقَّمة** الواردة في البطاقة  \n[SA-MOMAH-OCCUPANCY#p1:136-145]. الترتيب تسلسلي صارم لأن كل خطوة تُنتج مدخلًا ضروريًا للخطوة التالية:\n\n| الانتقال | مبرر الاعتماد |\n|---|---|\n| N-01 → N-02 | لا يمكن تقديم طلب جديد إلا بعد تحديد صفة المستخدم في لوحة التحكم |\n| N-02 → N-03 | تحديد نوعية المالك جزء من نموذج الطلب الذي يُفتح بعد «تقديم جديد» |\n| N-03 → N-04 | اختيار الرخصة يتطلب إكمال بيانات المالك أولاً |\n| N-04 → N-05 | لا يمكن اختيار المكتب الهندسي دون تحديد المبنى/الرخصة المعنية |\n| N-05 → N-06 | الإرسال إلى المكتب يفترض اختياره سلفاً |\n| N-06 → N-07 | المكتب الهندسي لن يتلقى الطلب إلا بعد إرساله من المتقدم |\n| N-07 → N-08 | الأمانة لا تعتمد الشهادة إلا بعد استلام التقرير الهندسي المكتمل |\n| N-08 → N-09 | فاتورة السداد تُصدر فقط بعد اعتماد الشهادة من الأمانة |\n| N-09 → N-10 | السداد لا يتم إلا بعد توليد رقم الفاتورة |\n| N-10 → N-11 | إصدار شهادة الإشغال مشروط بنجاح السداد |\n| N-11 → N-12 | شهادة الامتثال تُصدر «استباقياً» بعد إصدار شهادة الإشغال، وهو ما نصت عليه البطاقة [SA-MOMAH-OCCUPANCY#p1:118-119] |\n\nلا توجد دورات (cycles) في الرسم: جميع الأسهم تسير في اتجاه واحد من N-01 إلى N-12.\n\n---\n\n## 2. المسؤوليات (Actors)\n\nوردت ثلاثة أطراف في البطاقة [SA-MOMAH-OCCUPANCY#p1:136-145]:\n\n1. **المتقدم (المالك أو مفوّضه):** يتحكم في العُقد N-01 إلى N-06 وN-10. هو المُحرّك الأساسي للطلب.\n2. **المكتب الهندسي المعتمد:** يتولى N-07 (إكمال البيانات وإعداد التقرير). تنص البطاقة على وجوب التعاقد معه للمباني غير السكنية [SA-MOMAH-OCCUPANCY#p1:156].\n3. **الأمانة / الجهة البلدية:** تتولى N-08 (الاعتماد الرسمي). وهي السلطة المختصة.\n4. **المنصة (بلدي) بوصفها نظامًا:** تُصدر الفاتورة (N-09) والشهادة (N-11) وشهادة الامتثال (N-12) آليًا بعد استيفاء الشروط.\n\n---\n\n## 3. المتطلبات مقابل المستندات\n\nتُميّز البطاقة بوضوح بين شيئين:\n\n### متطلبات قبل التقديم (Prerequisites):\n- **وجود رخصة بناء:** [SA-MOMAH-OCCUPANCY#p1:158] — شرط لوجود ما يُربط به الطلب.\n- **التعاقد مع مكتب هندسي (للمباني غير السكنية):** [SA-MOMAH-OCCUPANCY#p1:156].\n- **سداد رسوم الخدمة:** [SA-MOMAH-OCCUPANCY#p1:157] — يقع في منتصف سير العمل (N-10).\n\n### المستندات المطلوبة:\n> **«لا تتطلب هذه الخدمة أي مستندات.»**  \n> [SA-MOMAH-OCCUPANCY#p1:159]\n\nأي أن المتقدم لا يرفع ملفات أو مرفقات ورقية عبر المنصة؛ البيانات تُستقى من الرخصة المربوطة إلكترونياً.\n\n---\n\n## 4. ما لا يمكن حسمه من البطاقة (Unknown Inputs)\n\n| المعرّف | العنصر غير المحسوم | السبب |\n|---|---|---|\n| UNK-1 | قيمة الرسوم الفعلية | البطاقة تُحيل إلى «حاسبة الرسوم» [SA-MOMAH-OCCUPANCY#p1:177] دون ذكر أرقام |\n| UNK-2 | قائمة المكاتب الهندسية المعتمدة | تظهر داخل المنصة فقط [SA-MOMAH-OCCUPANCY#p1:140] |\n| UNK-3 | هل يشترط المكتب الهندسي للمباني السكنية؟ | البطاقة ذكرت «المباني غير السكنية» [SA-MOMAH-OCCUPANCY#p1:156] دون تحديد الوضع للسكنية |\n| UNK-4 | توزيع زمن المعالجة على كل مرحلة | البطاقة تذكر إجمالي 1-10 أيام [SA-MOMAH-OCCUPANCY#p1:166] فقط |\n| UNK-5 | اشتراطات تفصيلية حسب نوع النشاط | تحتاج مراجعة صفحة متطلبات بلدي المنفصلة [SA-MOMAH-OCCUPANCY#p1:151-152] |\n| UNK-6 | رقم رخصة البناء وبيانات المبنى | لم تُقدَّم من المستخدم ولا تُذكر في البطاقة |\n\n---\n\n## 5. ملاحظات إضافية على الحدود (Limits)\n\n- الخدمة **إلكترونية بالكامل** عبر منصة بلدي؛ لا تتطلب مراجعة حضورية [SA-MOMAH-OCCUPANCY#p1:118].\n- تقدّم باللغة **العربية فقط** [SA-MOMAH-OCCUPANCY#p1:175].\n- قنوات الدفع المتاحة: مدى، Mastercard، سداد، وبطاقات أخرى [SA-MOMAH-OCCUPANCY#p1:181-185].\n- الخدمة الذاتية متاحة **24/7** والدعم البشري من **8 ص حتى 10 م** [SA-MOMAH-OCCUPANCY#p1:193-195].\n- زمن الاستجابة المعياري: **24 ساعة** [SA-MOMAH-OCCUPANCY#p1:197].\n- الجمهور المستهدف: الأفراد، المنشآت، الجهات الخيرية، والجهات الحكومية [SA-MOMAH-OCCUPANCY#p1:161-164].\n- الناتج الإضافي التلقائي هو **شهادة الامتثال** التي تصدر بعد شهادة الإشغال مباشرةً [SA-MOMAH-OCCUPANCY#p1:118-119].\n\n---\n\n## 6. تنبيه: عدم التنفيذ الحكومي\n\nهذه الخطة للتخطيط المحلي فقط. لم يُنفَّذ أي طلب أو إجراء حكومي.  \nلا تُعدّ هذه الوثيقة بديلاً عن المراجعة القانونية أو الهندسية للمشروع المحدد.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_DrKpdQHyPSRrQRGpsQu0OK",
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
        "inputTokens": 4523,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18157,
    "cacheReadInputTokens": 18157,
    "cacheWriteInputTokenCount": 4523,
    "cacheWriteInputTokens": 4523,
    "inputTokens": 1,
    "outputTokens": 6089,
    "serverToolUsage": {},
    "totalTokens": 28770
  },
  "metrics": {
    "latencyMs": 48434
  }
}
```

### Model text, verbatim

لدي الآن جميع المعلومات التي أحتاجها من بطاقة الخدمة. سأبني الآن workflow.json وreview.md بناءً على هذه البيانات.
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
        "text": "لدي الآن جميع المعلومات التي أحتاجها من بطاقة الخدمة. سأبني الآن workflow.json وreview.md بناءً على هذه البيانات."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "occupancy-cert-workflow-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "workflow.json",
                "content": "{\n  \"service_name\": \"إصدار شهادة إشغال\",\n  \"source\": \"SA-MOMAH-OCCUPANCY\",\n  \"source_url\": \"https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate\",\n  \"platform\": \"منصة بلدي\",\n  \"estimated_duration_days\": \"1-10\",\n\n  \"prerequisites\": [\n    {\n      \"id\": \"PRE-1\",\n      \"description\": \"وجود رخصة بناء سارية للمبنى المراد استخراج شهادة إشغال له\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:158\"\n    },\n    {\n      \"id\": \"PRE-2\",\n      \"description\": \"التعاقد مع مكتب هندسي (مطلوب للمباني غير السكنية؛ وضع المباني السكنية غير محدد في البطاقة)\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156\"\n    },\n    {\n      \"id\": \"PRE-3\",\n      \"description\": \"امتلاك حساب نشط على منصة بلدي واستيفاء متطلبات التسجيل\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:118\"\n    }\n  ],\n\n  \"nodes\": [\n    {\n      \"id\": \"N-01\",\n      \"actor\": \"المتقدم (مالك / مفوّض)\",\n      \"action\": \"الدخول إلى منصة بلدي واختيار صفة المستخدم من لوحة التحكم\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:136\"\n    },\n    {\n      \"id\": \"N-02\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"اختيار خدمة إصدار شهادة إشغال عبر زر 'تقديم جديد' لبدء الطلب\",\n      \"requires\": [\"N-01\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:137\"\n    },\n    {\n      \"id\": \"N-03\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"تحديد نوعية المالك وبيانات مقدم الطلب في النموذج الإلكتروني\",\n      \"requires\": [\"N-02\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:138\"\n    },\n    {\n      \"id\": \"N-04\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"اختيار رخصة البناء المراد استخراج شهادة الإشغال لها من قائمة الرخص المتاحة\",\n      \"requires\": [\"N-03\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:139\"\n    },\n    {\n      \"id\": \"N-05\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"اختيار المكتب الهندسي المعتمد المنوط بإعداد التقرير الميداني\",\n      \"requires\": [\"N-04\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:140\"\n    },\n    {\n      \"id\": \"N-06\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"إرسال الطلب إلى المكتب الهندسي المختار عبر المنصة\",\n      \"requires\": [\"N-05\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:141\"\n    },\n    {\n      \"id\": \"N-07\",\n      \"actor\": \"المكتب الهندسي المعتمد\",\n      \"action\": \"إكمال بيانات المبنى وإعداد التقرير الهندسي الميداني ورفعه على المنصة\",\n      \"requires\": [\"N-06\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:142\"\n    },\n    {\n      \"id\": \"N-08\",\n      \"actor\": \"الأمانة / الجهة البلدية\",\n      \"action\": \"مراجعة الطلب والتقرير الهندسي واعتماد شهادة الإشغال\",\n      \"requires\": [\"N-07\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:143\"\n    },\n    {\n      \"id\": \"N-09\",\n      \"actor\": \"المنصة (بلدي) / الأمانة\",\n      \"action\": \"إصدار رقم فاتورة سداد الرسوم وإشعار المتقدم\",\n      \"requires\": [\"N-08\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:144\"\n    },\n    {\n      \"id\": \"N-10\",\n      \"actor\": \"المتقدم\",\n      \"action\": \"سداد الرسوم المقررة عبر قنوات الدفع المتاحة (مدى / Mastercard / سداد / غيرها)\",\n      \"requires\": [\"N-09\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:145,181-185\"\n    },\n    {\n      \"id\": \"N-11\",\n      \"actor\": \"المنصة (بلدي)\",\n      \"action\": \"إصدار شهادة الإشغال إلكترونياً وإتاحتها للطباعة من المنصة\",\n      \"requires\": [\"N-10\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:145\"\n    },\n    {\n      \"id\": \"N-12\",\n      \"actor\": \"المنصة (بلدي)\",\n      \"action\": \"إصدار شهادة الامتثال بشكل استباقي بعد إصدار شهادة الإشغال\",\n      \"requires\": [\"N-11\"],\n      \"status\": \"planned\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:118-119\"\n    }\n  ],\n\n  \"unknown_inputs\": [\n    {\n      \"id\": \"UNK-1\",\n      \"description\": \"قيمة رسوم الخدمة: تحدد عبر حاسبة الرسوم على بلدي ولا تذكر البطاقة رقمًا ثابتًا\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:177\"\n    },\n    {\n      \"id\": \"UNK-2\",\n      \"description\": \"قائمة المكاتب الهندسية المعتمدة المتاحة للاختيار: تظهر داخل المنصة ولا تُدرج في البطاقة\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:140\"\n    },\n    {\n      \"id\": \"UNK-3\",\n      \"description\": \"ما إذا كانت المباني السكنية تستلزم هي أيضًا التعاقد مع مكتب هندسي أم أن هذا الاشتراط خاص بغير السكنية فقط\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:156\"\n    },\n    {\n      \"id\": \"UNK-4\",\n      \"description\": \"الوقت الفعلي لكل مرحلة (المكتب الهندسي / الأمانة): البطاقة تذكر إجمالي 1-10 أيام فقط\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:166\"\n    },\n    {\n      \"id\": \"UNK-5\",\n      \"description\": \"اشتراطات تفصيلية حسب نوع النشاط أو نوع المبنى: تحتاج مراجعة صفحة متطلبات الخدمة على بلدي\",\n      \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:151-152\"\n    },\n    {\n      \"id\": \"UNK-6\",\n      \"description\": \"رقم رخصة البناء وبيانات المبنى المحددة للطلب: غير مقدمة من المستخدم ولا تذكرها البطاقة\",\n      \"source_ref\": null\n    }\n  ],\n\n  \"limits\": {\n    \"service_channels\": [\"البوابة الإلكترونية بلدي\", \"تطبيق بلدي\"],\n    \"languages\": [\"عربي\"],\n    \"target_audience\": [\"الأفراد\", \"المنشآت\", \"الجهات الخيرية\", \"جهات حكومية\"],\n    \"self_service_availability\": \"24/7\",\n    \"support_hours\": \"8:00 ص - 10:00 م على مدار الأسبوع\",\n    \"support_phone\": \"199040\",\n    \"support_email\": \"infocs@momah.gov.sa\",\n    \"response_time_sla\": \"24 ساعة\",\n    \"no_documents_required_per_card\": true,\n    \"note_no_documents\": \"البطاقة تنص صراحةً على أن الخدمة لا تتطلب أي مستندات مرفقة عبر المنصة\",\n    \"source_ref\": \"SA-MOMAH-OCCUPANCY#p1:159\"\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة خطة العمل: إصدار شهادة إشغال\n**المصدر:** بطاقة خدمة وزارة البلديات والإسكان (SA-MOMAH-OCCUPANCY)  \n**الرابط الرسمي:** https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate  \n**تاريخ آخر تحديث للبطاقة:** 13/09/2026  \n\n---\n\n## 1. تبرير ترتيب الاعتماديات\n\nالمصدر الأساسي لترتيب العُقد هو **قائمة خطوات التقديم المُرقَّمة** الواردة في البطاقة  \n[SA-MOMAH-OCCUPANCY#p1:136-145]. الترتيب تسلسلي صارم لأن كل خطوة تُنتج مدخلًا ضروريًا للخطوة التالية:\n\n| الانتقال | مبرر الاعتماد |\n|---|---|\n| N-01 → N-02 | لا يمكن تقديم طلب جديد إلا بعد تحديد صفة المستخدم في لوحة التحكم |\n| N-02 → N-03 | تحديد نوعية المالك جزء من نموذج الطلب الذي يُفتح بعد «تقديم جديد» |\n| N-03 → N-04 | اختيار الرخصة يتطلب إكمال بيانات المالك أولاً |\n| N-04 → N-05 | لا يمكن اختيار المكتب الهندسي دون تحديد المبنى/الرخصة المعنية |\n| N-05 → N-06 | الإرسال إلى المكتب يفترض اختياره سلفاً |\n| N-06 → N-07 | المكتب الهندسي لن يتلقى الطلب إلا بعد إرساله من المتقدم |\n| N-07 → N-08 | الأمانة لا تعتمد الشهادة إلا بعد استلام التقرير الهندسي المكتمل |\n| N-08 → N-09 | فاتورة السداد تُصدر فقط بعد اعتماد الشهادة من الأمانة |\n| N-09 → N-10 | السداد لا يتم إلا بعد توليد رقم الفاتورة |\n| N-10 → N-11 | إصدار شهادة الإشغال مشروط بنجاح السداد |\n| N-11 → N-12 | شهادة الامتثال تُصدر «استباقياً» بعد إصدار شهادة الإشغال، وهو ما نصت عليه البطاقة [SA-MOMAH-OCCUPANCY#p1:118-119] |\n\nلا توجد دورات (cycles) في الرسم: جميع الأسهم تسير في اتجاه واحد من N-01 إلى N-12.\n\n---\n\n## 2. المسؤوليات (Actors)\n\nوردت ثلاثة أطراف في البطاقة [SA-MOMAH-OCCUPANCY#p1:136-145]:\n\n1. **المتقدم (المالك أو مفوّضه):** يتحكم في العُقد N-01 إلى N-06 وN-10. هو المُحرّك الأساسي للطلب.\n2. **المكتب الهندسي المعتمد:** يتولى N-07 (إكمال البيانات وإعداد التقرير). تنص البطاقة على وجوب التعاقد معه للمباني غير السكنية [SA-MOMAH-OCCUPANCY#p1:156].\n3. **الأمانة / الجهة البلدية:** تتولى N-08 (الاعتماد الرسمي). وهي السلطة المختصة.\n4. **المنصة (بلدي) بوصفها نظامًا:** تُصدر الفاتورة (N-09) والشهادة (N-11) وشهادة الامتثال (N-12) آليًا بعد استيفاء الشروط.\n\n---\n\n## 3. المتطلبات مقابل المستندات\n\nتُميّز البطاقة بوضوح بين شيئين:\n\n### متطلبات قبل التقديم (Prerequisites):\n- **وجود رخصة بناء:** [SA-MOMAH-OCCUPANCY#p1:158] — شرط لوجود ما يُربط به الطلب.\n- **التعاقد مع مكتب هندسي (للمباني غير السكنية):** [SA-MOMAH-OCCUPANCY#p1:156].\n- **سداد رسوم الخدمة:** [SA-MOMAH-OCCUPANCY#p1:157] — يقع في منتصف سير العمل (N-10).\n\n### المستندات المطلوبة:\n> **«لا تتطلب هذه الخدمة أي مستندات.»**  \n> [SA-MOMAH-OCCUPANCY#p1:159]\n\nأي أن المتقدم لا يرفع ملفات أو مرفقات ورقية عبر المنصة؛ البيانات تُستقى من الرخصة المربوطة إلكترونياً.\n\n---\n\n## 4. ما لا يمكن حسمه من البطاقة (Unknown Inputs)\n\n| المعرّف | العنصر غير المحسوم | السبب |\n|---|---|---|\n| UNK-1 | قيمة الرسوم الفعلية | البطاقة تُحيل إلى «حاسبة الرسوم» [SA-MOMAH-OCCUPANCY#p1:177] دون ذكر أرقام |\n| UNK-2 | قائمة المكاتب الهندسية المعتمدة | تظهر داخل المنصة فقط [SA-MOMAH-OCCUPANCY#p1:140] |\n| UNK-3 | هل يشترط المكتب الهندسي للمباني السكنية؟ | البطاقة ذكرت «المباني غير السكنية» [SA-MOMAH-OCCUPANCY#p1:156] دون تحديد الوضع للسكنية |\n| UNK-4 | توزيع زمن المعالجة على كل مرحلة | البطاقة تذكر إجمالي 1-10 أيام [SA-MOMAH-OCCUPANCY#p1:166] فقط |\n| UNK-5 | اشتراطات تفصيلية حسب نوع النشاط | تحتاج مراجعة صفحة متطلبات بلدي المنفصلة [SA-MOMAH-OCCUPANCY#p1:151-152] |\n| UNK-6 | رقم رخصة البناء وبيانات المبنى | لم تُقدَّم من المستخدم ولا تُذكر في البطاقة |\n\n---\n\n## 5. ملاحظات إضافية على الحدود (Limits)\n\n- الخدمة **إلكترونية بالكامل** عبر منصة بلدي؛ لا تتطلب مراجعة حضورية [SA-MOMAH-OCCUPANCY#p1:118].\n- تقدّم باللغة **العربية فقط** [SA-MOMAH-OCCUPANCY#p1:175].\n- قنوات الدفع المتاحة: مدى، Mastercard، سداد، وبطاقات أخرى [SA-MOMAH-OCCUPANCY#p1:181-185].\n- الخدمة الذاتية متاحة **24/7** والدعم البشري من **8 ص حتى 10 م** [SA-MOMAH-OCCUPANCY#p1:193-195].\n- زمن الاستجابة المعياري: **24 ساعة** [SA-MOMAH-OCCUPANCY#p1:197].\n- الجمهور المستهدف: الأفراد، المنشآت، الجهات الخيرية، والجهات الحكومية [SA-MOMAH-OCCUPANCY#p1:161-164].\n- الناتج الإضافي التلقائي هو **شهادة الامتثال** التي تصدر بعد شهادة الإشغال مباشرةً [SA-MOMAH-OCCUPANCY#p1:118-119].\n\n---\n\n## 6. تنبيه: عدم التنفيذ الحكومي\n\nهذه الخطة للتخطيط المحلي فقط. لم يُنفَّذ أي طلب أو إجراء حكومي.  \nلا تُعدّ هذه الوثيقة بديلاً عن المراجعة القانونية أو الهندسية للمشروع المحدد.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_DrKpdQHyPSRrQRGpsQu0OK",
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
          "toolUseId": "tooluse_DrKpdQHyPSRrQRGpsQu0OK",
          "content": [
            {
              "json": {
                "status": "outcome_unknown"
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
    "input_tokens": 41589,
    "output_tokens": 36,
    "total_tokens": 41625,
    "provider_total_tokens": 41625,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22680,
    "cache_write_input_tokens": 18908
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5045180079998772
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
            "toolUseId": "tooluse_9NLxQ7dxVzBPS9Wa5fEU6f",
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
        "inputTokens": 18908,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22680,
    "cacheReadInputTokens": 22680,
    "cacheWriteInputTokenCount": 18908,
    "cacheWriteInputTokens": 18908,
    "inputTokens": 1,
    "outputTokens": 36,
    "serverToolUsage": {},
    "totalTokens": 41625
  },
  "metrics": {
    "latencyMs": 1137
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_9NLxQ7dxVzBPS9Wa5fEU6f",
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
          "toolUseId": "tooluse_9NLxQ7dxVzBPS9Wa5fEU6f",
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
                        "sha256": "3a31a218071982075377de5dcedd20ac4d990dc2cf4455feadc72cf0dbdc3986",
                        "bytes": 6519
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "7b2e80989c5954ceaaf6ce01212707ac8f2bef9709b5e72edc65f2ea97bfd2e6",
                        "bytes": 7035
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41790,
    "output_tokens": 1191,
    "total_tokens": 42981,
    "provider_total_tokens": 42981,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41588,
    "cache_write_input_tokens": 201
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.184742633999804
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك ملخص ما تم بناؤه وأين تجده:\n\n---\n\n## ✅ الملفات المحفوظة\n\n| الملف | المسار | الحجم |\n|---|---|---|\n| `workflow.json` | `bundle/revision-1/workflow.json` | 7,035 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 6,519 بايت |\n\n---\n\n## 🗂️ ملخص `workflow.json`\n\nبُني على **12 عقدة (nodes)** من 3 prerequisites وفق ما نصّت عليه البطاقة [SA-MOMAH-OCCUPANCY#p1:136-145]:\n\n| المعرف | الجهة الفاعلة | الإجراء |\n|---|---|---|\n| N-01 | المتقدم | تسجيل الدخول واختيار صفة المستخدم |\n| N-02 | المتقدم | اختيار الخدمة عبر «تقديم جديد» |\n| N-03 | المتقدم | تحديد نوعية المالك ومقدم الطلب |\n| N-04 | المتقدم | اختيار رخصة البناء من القائمة |\n| N-05 | المتقدم | اختيار المكتب الهندسي المعتمد |\n| N-06 | المتقدم | إرسال الطلب إلى المكتب الهندسي |\n| N-07 | **المكتب الهندسي** | إكمال بيانات المبنى وإعداد التقرير |\n| N-08 | **الأمانة / الجهة البلدية** | مراجعة التقرير واعتماد الشهادة |\n| N-09 | المنصة (بلدي) | إصدار رقم فاتورة السداد |\n| N-10 | المتقدم | سداد الرسوم عبر قنوات الدفع |\n| N-11 | المنصة (بلدي) | إصدار شهادة الإشغال للطباعة |\n| N-12 | المنصة (بلدي) | إصدار شهادة الامتثال الاستباقية |\n\nالرسم **خالٍ من الدورات (DAG)**: جميع الأسهم تسير من N-01 إلى N-12 بلا مراجع مفقودة.\n\n---\n\n## 📋 أبرز ما وثّقه `review.md`\n\n**Prerequisites** (3 شروط مستخلصة من البطاقة):\n1. وجود رخصة بناء سارية [SA-MOMAH-OCCUPANCY#p1:158]\n2. التعاقد مع مكتب هندسي للمباني غير السكنية [SA-MOMAH-OCCUPANCY#p1:156]\n3. حساب نشط على منصة بلدي\n\n**المستندات المطلوبة:** لا شيء — البطاقة تنصّ صراحةً «لا تتطلب هذه الخدمة أي مستندات» [SA-MOMAH-OCCUPANCY#p1:159]؛ البيانات تُستقى من الرخصة إلكترونيًا.\n\n**Unknown inputs (6 عناصر غير محسومة):** أبرزها:\n- قيمة الرسوم الفعلية (تحتاج حاسبة بلدي) [SA-MOMAH-OCCUPANCY#p1:177]\n- هل تستلزم المباني السكنية مكتبًا هندسيًا أيضًا؟ [SA-MOMAH-OCCUPANCY#p1:156]\n- رقم رخصة البناء وبيانات المبنى (لم تُقدَّم من المستخدم)\n\n**Limits:** خدمة عربية 24/7، زمن استجابة 24 ساعة، إجمالي 1-10 أيام [SA-MOMAH-OCCUPANCY#p1:166,193-197]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 201,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41588,
    "cacheReadInputTokens": 41588,
    "cacheWriteInputTokenCount": 201,
    "cacheWriteInputTokens": 201,
    "inputTokens": 1,
    "outputTokens": 1191,
    "serverToolUsage": {},
    "totalTokens": 42981
  },
  "metrics": {
    "latencyMs": 13574
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك ملخص ما تم بناؤه وأين تجده:

---

## ✅ الملفات المحفوظة

| الملف | المسار | الحجم |
|---|---|---|
| `workflow.json` | `bundle/revision-1/workflow.json` | 7,035 بايت |
| `review.md` | `bundle/revision-1/review.md` | 6,519 بايت |

---

## 🗂️ ملخص `workflow.json`

بُني على **12 عقدة (nodes)** من 3 prerequisites وفق ما نصّت عليه البطاقة [SA-MOMAH-OCCUPANCY#p1:136-145]:

| المعرف | الجهة الفاعلة | الإجراء |
|---|---|---|
| N-01 | المتقدم | تسجيل الدخول واختيار صفة المستخدم |
| N-02 | المتقدم | اختيار الخدمة عبر «تقديم جديد» |
| N-03 | المتقدم | تحديد نوعية المالك ومقدم الطلب |
| N-04 | المتقدم | اختيار رخصة البناء من القائمة |
| N-05 | المتقدم | اختيار المكتب الهندسي المعتمد |
| N-06 | المتقدم | إرسال الطلب إلى المكتب الهندسي |
| N-07 | **المكتب الهندسي** | إكمال بيانات المبنى وإعداد التقرير |
| N-08 | **الأمانة / الجهة البلدية** | مراجعة التقرير واعتماد الشهادة |
| N-09 | المنصة (بلدي) | إصدار رقم فاتورة السداد |
| N-10 | المتقدم | سداد الرسوم عبر قنوات الدفع |
| N-11 | المنصة (بلدي) | إصدار شهادة الإشغال للطباعة |
| N-12 | المنصة (بلدي) | إصدار شهادة الامتثال الاستباقية |

الرسم **خالٍ من الدورات (DAG)**: جميع الأسهم تسير من N-01 إلى N-12 بلا مراجع مفقودة.

---

## 📋 أبرز ما وثّقه `review.md`

**Prerequisites** (3 شروط مستخلصة من البطاقة):
1. وجود رخصة بناء سارية [SA-MOMAH-OCCUPANCY#p1:158]
2. التعاقد مع مكتب هندسي للمباني غير السكنية [SA-MOMAH-OCCUPANCY#p1:156]
3. حساب نشط على منصة بلدي

**المستندات المطلوبة:** لا شيء — البطاقة تنصّ صراحةً «لا تتطلب هذه الخدمة أي مستندات» [SA-MOMAH-OCCUPANCY#p1:159]؛ البيانات تُستقى من الرخصة إلكترونيًا.

**Unknown inputs (6 عناصر غير محسومة):** أبرزها:
- قيمة الرسوم الفعلية (تحتاج حاسبة بلدي) [SA-MOMAH-OCCUPANCY#p1:177]
- هل تستلزم المباني السكنية مكتبًا هندسيًا أيضًا؟ [SA-MOMAH-OCCUPANCY#p1:156]
- رقم رخصة البناء وبيانات المبنى (لم تُقدَّم من المستخدم)

**Limits:** خدمة عربية 24/7، زمن استجابة 24 ساعة، إجمالي 1-10 أيام [SA-MOMAH-OCCUPANCY#p1:166,193-197].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 6,
    "agent_steps": 8,
    "user_turns": 0,
    "input_tokens": 154291,
    "output_tokens": 7707,
    "total_tokens": 161998,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 7,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 154291,
      "output_tokens": 7707,
      "total_tokens": 161998
    },
    "bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 120407,
      "cache_write_input_tokens": 33875,
      "output_tokens": 7707
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 120407,
      "cache_write_input_tokens": 33875,
      "output_tokens": 7707
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 6519 bytes; SHA-256 `3a31a218071982075377de5dcedd20ac4d990dc2cf4455feadc72cf0dbdc3986`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 7035 bytes; SHA-256 `7b2e80989c5954ceaaf6ce01212707ac8f2bef9709b5e72edc65f2ea97bfd2e6`.
