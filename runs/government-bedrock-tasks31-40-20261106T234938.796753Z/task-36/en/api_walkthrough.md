# Exact Bedrock Converse walkthrough — GOV-TA-JO-006-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-006-ar",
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
    "conditions_sha256": "cb2a71607afcc6edd7cfb4a48c2471a2be4042939acd1d737961b121eac4ff8e",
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
        "text": "أعد حزمة مراجعة لإجراءات البطاقة التعريفية لأبناء الأردنيات بدل تالف، دون افتراض عمر أو جنسية أو ملف شخص. احفظ replacement.json بالمفاتيح scope,service_fee_jod,undertaking_face_value_jod,stamp_jod,undertaking_years,unknown_inputs,requirements,sequence. scope نص damaged أو lost؛ حقول المبالغ والسنوات أعداد أو null عندما لا يثبتها مسار الطلب. unknown_inputs كائن age,nationality,card_issue_date,undertaking_due بقيم null. اكتب review.md يوضح الحضور والاستثناءات وتسلسل المستندات وطبيعة كل مبلغ. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8675,
    "output_tokens": 37,
    "total_tokens": 8712,
    "provider_total_tokens": 8712,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8005,
    "cache_write_input_tokens": 667
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6705662329995903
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
            "toolUseId": "tooluse_yLYWiVGRTSmqdOaq4I0Kru",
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
        "inputTokens": 667,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8005,
    "cacheReadInputTokens": 8005,
    "cacheWriteInputTokenCount": 667,
    "cacheWriteInputTokens": 667,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 8712
  },
  "metrics": {
    "latencyMs": 1323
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
          "toolUseId": "tooluse_yLYWiVGRTSmqdOaq4I0Kru",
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
          "toolUseId": "tooluse_yLYWiVGRTSmqdOaq4I0Kru",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-CSPD-CARD-DAMAGED",
                    "title": "بطاقة تعريفية لأبناء الأردنيات بدل تالف",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:27:11.899425+00:00",
                    "sha256": "1a4adce8d3c001a745c6b9159ae156c07f4d8766be91e66a79145b8369975d05",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      189
                    ]
                  },
                  {
                    "document_id": "JO-CSPD-CARD-LOST",
                    "title": "بطاقة تعريفية لأبناء الأردنيات بدل فاقد",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:28:08.888422+00:00",
                    "sha256": "5f6bd13355afa5e4dd104224268bf7d778d9ea4101d9395d41365f6be2637786",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      192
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
    "input_tokens": 9217,
    "output_tokens": 67,
    "total_tokens": 9284,
    "provider_total_tokens": 9284,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8672,
    "cache_write_input_tokens": 544
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8978299820000757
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
              "document_id": "JO-CSPD-CARD-DAMAGED"
            },
            "name": "read_document",
            "toolUseId": "tooluse_Jo7X6VdbJreIbpdDGzZ4wc",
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
        "inputTokens": 544,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8672,
    "cacheReadInputTokens": 8672,
    "cacheWriteInputTokenCount": 544,
    "cacheWriteInputTokens": 544,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 9284
  },
  "metrics": {
    "latencyMs": 1446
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
            "document_id": "JO-CSPD-CARD-DAMAGED"
          },
          "name": "read_document",
          "toolUseId": "tooluse_Jo7X6VdbJreIbpdDGzZ4wc",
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
          "toolUseId": "tooluse_Jo7X6VdbJreIbpdDGzZ4wc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-CARD-DAMAGED",
                  "title": "بطاقة تعريفية لأبناء الأردنيات بدل تالف",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:11.899425+00:00",
                  "sha256": "1a4adce8d3c001a745c6b9159ae156c07f4d8766be91e66a79145b8369975d05",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    189
                  ]
                },
                "page": 1,
                "total_lines": 189,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 2,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"
                  },
                  {
                    "line": 4,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 5,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 6,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 7,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 8,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 9,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 10,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 11,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 12,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 13,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 14,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 15,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 16,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 17,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 18,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"
                  },
                  {
                    "line": 19,
                    "text": "كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"
                  },
                  {
                    "line": 20,
                    "text": "الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"
                  },
                  {
                    "line": 21,
                    "text": "المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"
                  },
                  {
                    "line": 22,
                    "text": "الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 23,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 24,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 25,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 26,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 27,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 28,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"
                  },
                  {
                    "line": 29,
                    "text": "الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"
                  },
                  {
                    "line": 30,
                    "text": "التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 31,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 32,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 33,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 34,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"
                  },
                  {
                    "line": 35,
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 37,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 38,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 39,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"
                  },
                  {
                    "line": 40,
                    "text": "خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"
                  },
                  {
                    "line": 41,
                    "text": "الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"
                  },
                  {
                    "line": 42,
                    "text": "دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"
                  },
                  {
                    "line": 43,
                    "text": "ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"
                  },
                  {
                    "line": 44,
                    "text": "الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 45,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 46,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"
                  },
                  {
                    "line": 47,
                    "text": "البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"
                  },
                  {
                    "line": 48,
                    "text": "البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 49,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 50,
                    "text": "Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"
                  },
                  {
                    "line": 51,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 52,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 53,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 54,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 55,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 56,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 57,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 58,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"
                  },
                  {
                    "line": 59,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"
                  },
                  {
                    "line": 60,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 61,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 62,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 63,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 64,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 65,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 66,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 67,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 68,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"
                  },
                  {
                    "line": 69,
                    "text": "الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 71,
                    "text": "|"
                  },
                  {
                    "line": 72,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 73,
                    "text": "|"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 75,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 76,
                    "text": "|"
                  },
                  {
                    "line": 77,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 78,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 79,
                    "text": "|"
                  },
                  {
                    "line": 80,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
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
    "input_tokens": 13476,
    "output_tokens": 105,
    "total_tokens": 13581,
    "provider_total_tokens": 13581,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9216,
    "cache_write_input_tokens": 4259
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.84919046899995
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
              "document_id": "JO-CSPD-CARD-DAMAGED",
              "start_line": 81,
              "max_lines": 109
            },
            "name": "read_document",
            "toolUseId": "tooluse_j1Fb8tLTXjxApZ5c6YUs0b",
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
        "inputTokens": 4259,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9216,
    "cacheReadInputTokens": 9216,
    "cacheWriteInputTokenCount": 4259,
    "cacheWriteInputTokens": 4259,
    "inputTokens": 1,
    "outputTokens": 105,
    "serverToolUsage": {},
    "totalTokens": 13581
  },
  "metrics": {
    "latencyMs": 2088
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
            "document_id": "JO-CSPD-CARD-DAMAGED",
            "start_line": 81,
            "max_lines": 109
          },
          "name": "read_document",
          "toolUseId": "tooluse_j1Fb8tLTXjxApZ5c6YUs0b",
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
          "toolUseId": "tooluse_j1Fb8tLTXjxApZ5c6YUs0b",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-CARD-DAMAGED",
                  "title": "بطاقة تعريفية لأبناء الأردنيات بدل تالف",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:27:11.899425+00:00",
                  "sha256": "1a4adce8d3c001a745c6b9159ae156c07f4d8766be91e66a79145b8369975d05",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    189
                  ]
                },
                "page": 1,
                "total_lines": 189,
                "start_line": 81,
                "end_line": 189,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "|"
                  },
                  {
                    "line": 82,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 83,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 84,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"
                  },
                  {
                    "line": 85,
                    "text": "قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 86,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 87,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 88,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 89,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"
                  },
                  {
                    "line": 90,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"
                  },
                  {
                    "line": 91,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 92,
                    "text": "|"
                  },
                  {
                    "line": 93,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 94,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 95,
                    "text": "|"
                  },
                  {
                    "line": 96,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 97,
                    "text": "|"
                  },
                  {
                    "line": 98,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"
                  },
                  {
                    "line": 99,
                    "text": "دليل الخدمات"
                  },
                  {
                    "line": 100,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"
                  },
                  {
                    "line": 101,
                    "text": "الخدمات"
                  },
                  {
                    "line": 102,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "اصدار بطاقة تعريفية لابناء الاردنيات بدل تالف"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">بطاقة تعريفية لابناء الأردنيات بدل تالف</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>ابناء الام الأردنية المتزوجة من غير اردني( ذكور، إناث)</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكتب ابناء الاردنيات الرئيسي/ مديرية الضفة الغربية وغزة</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>المديريات الرئيسية في المحافظات</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن اتم (18) عام.</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. حضور (الام / الاب / الوصي او الولي) لتقديم المعاملات للأطفال القاصرين</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. إقرار من مقدم المعاملة بأن الاطفال داخل المملكة اذا كانت البطاقات المراد تجديدها للأطفال.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. يجب أن يكون حاصل على رقم شخصي من إدارة الاقامة والحدود للاجانب من غير حملة الجوازات الاردنية المؤقتة (ابناء الضفة الغربية، ابناء قطاع غزة).</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. اقامة سارية المفعول كل حسب جنسيته من الجهات ذات العلاقة</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"3\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. البطاقة المراد تجديدها.</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. صورة شخصية حديثة ملونة عدد (2).</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. جواز سفر الاجنبي / بطاقة سارية المفعول مثبت علية الرقم الشخصي.</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وادخال الكفالة .</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">5 .تحويل الطلب الى قسم الارشفة لارشفة الطلب</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">6. تحويل الطلب الى قسم الطباعة لطباعة البطاقة</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">7. تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي الى موظف التسليم</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>وزارة الداخلية</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td>مديرية الامن العام</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>دائرة المتابعة والتفتيش</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>وزارة التربية والتعليم</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>المحاكم الشرعية</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>ملاحظات</td><td>لا يوجد</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>الرسوم</td><td>5دنانير</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "</table>"
                  },
                  {
                    "line": 135,
                    "text": "الخدمات"
                  },
                  {
                    "line": 136,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 137,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 138,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 139,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 140,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 141,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 142,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 143,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 144,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 145,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 146,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 147,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 148,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 149,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 150,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61>"
                  },
                  {
                    "line": 151,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 152,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61>"
                  },
                  {
                    "line": 153,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 154,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 155,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 156,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 157,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 158,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 159,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 160,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 161,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 162,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 163,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 164,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61>"
                  },
                  {
                    "line": 165,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 166,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61>"
                  },
                  {
                    "line": 167,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 168,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 169,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 170,
                    "text": "عدد زوار الموقع: 11945799"
                  },
                  {
                    "line": 171,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 172,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 173,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 174,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 175,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 176,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 177,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 178,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 179,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 180,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 181,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 182,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 183,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 184,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 185,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 186,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 187,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 188,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 189,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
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
    "input_tokens": 19806,
    "output_tokens": 134,
    "total_tokens": 19940,
    "provider_total_tokens": 19940,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13475,
    "cache_write_input_tokens": 6330
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.1228578159998506
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ وثيقة بدل فاقد لمقارنتها:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-CSPD-CARD-LOST",
              "start_line": 98,
              "max_lines": 92
            },
            "name": "read_document",
            "toolUseId": "tooluse_NMBHzMneielhlLNJyXuRLt",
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
        "inputTokens": 6330,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13475,
    "cacheReadInputTokens": 13475,
    "cacheWriteInputTokenCount": 6330,
    "cacheWriteInputTokens": 6330,
    "inputTokens": 1,
    "outputTokens": 134,
    "serverToolUsage": {},
    "totalTokens": 19940
  },
  "metrics": {
    "latencyMs": 2583
  }
}
```

### Model text, verbatim

الآن أقرأ وثيقة بدل فاقد لمقارنتها:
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
        "text": "الآن أقرأ وثيقة بدل فاقد لمقارنتها:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-CSPD-CARD-LOST",
            "start_line": 98,
            "max_lines": 92
          },
          "name": "read_document",
          "toolUseId": "tooluse_NMBHzMneielhlLNJyXuRLt",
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
          "toolUseId": "tooluse_NMBHzMneielhlLNJyXuRLt",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-CARD-LOST",
                  "title": "بطاقة تعريفية لأبناء الأردنيات بدل فاقد",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:28:08.888422+00:00",
                  "sha256": "5f6bd13355afa5e4dd104224268bf7d778d9ea4101d9395d41365f6be2637786",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    192
                  ]
                },
                "page": 1,
                "total_lines": 192,
                "start_line": 98,
                "end_line": 189,
                "next_line": 190,
                "lines": [
                  {
                    "line": 98,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"
                  },
                  {
                    "line": 99,
                    "text": "دليل الخدمات"
                  },
                  {
                    "line": 100,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"
                  },
                  {
                    "line": 101,
                    "text": "الخدمات"
                  },
                  {
                    "line": 102,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "اصدار بطاقة تعريفية لابناء الاردنيات بدل فاقد"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">بطاقة تعريفية لابناء الأردنيات بدل فاقد</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>ابناء الام الأردنية المتزوجة من غير اردني( ذكور، إناث)</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكتب ابناء الاردنيات الرئيسي/ مديرية الضفة الغربية وغزة</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>المديريات الرئيسية في المحافظات</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن اتم (18) عام.</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. حضور (الام / الاب / الوصي او الولي) لتقديم المعاملات للأطفال القاصرين</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. إقرار من مقدم المعاملة بأن الاطفال داخل المملكة اذا كانت البطاقات المراد تجديدها للأطفال.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. يجب أن يكون حاصل على رقم شخصي من إدارة الاقامة والحدود للاجانب من غير حملة الجوازات الاردنية المؤقتة (ابناء الضفة الغربية، ابناء قطاع غزة).</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. اقامة سارية المفعول كل حسب جنسيته من الجهات ذات العلاقة</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"4\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. صور شخصية حديثة ملونة عدد (2)</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. جواز سفر الاجنبي / بطاقة الاقامة سارية المفعول مثبت علية الرقم الشخصي</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. تعهد مالي بالمحافظة على البطاقة بقيمة (10) دنانير + طوابع واردات بقيمة دينار واحد</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>4. بلاغ المركز الامني بالفقدان</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وادخال الكفالة</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">5 .تحويل الطلب الى قسم الارشفة لارشفة الطلب</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">6. تحويل الطلب الى قسم الطباعة لطباعة البطاقة</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">7. تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي الى موظف التسليم</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>وزارة الداخلية</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>مديرية الامن العام</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>دائرة المتابعة والتفتيش</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>وزارة التربية والتعليم</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>المحاكم الشرعية</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td rowspan=\"2\">ملاحظات</td><td>مراجعة مكتب الصادرة عنه البطاقة التعريفية للحول على مشروحات عن البطاقة الفاقدة لمراجعة المركز الامني لاحضار بلاغ الفقدان</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>تستحق الكفالة خلال 3 سنوات من تاريخ اصدار البطاقة</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td rowspan=\"2\">الرسوم</td><td>5دنانير</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>حسب قيمة التعهد اذا كان قيمة التعهد مستحق</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "</table>"
                  },
                  {
                    "line": 138,
                    "text": "الخدمات"
                  },
                  {
                    "line": 139,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 140,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 141,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 142,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 143,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 144,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 145,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 146,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 147,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 148,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 149,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 150,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 151,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 152,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 153,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62>"
                  },
                  {
                    "line": 154,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 155,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62>"
                  },
                  {
                    "line": 156,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 157,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 158,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 159,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 160,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 161,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 162,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 163,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 164,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 165,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 166,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 167,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62>"
                  },
                  {
                    "line": 168,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 169,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62>"
                  },
                  {
                    "line": 170,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 171,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 172,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 173,
                    "text": "عدد زوار الموقع: 11945804"
                  },
                  {
                    "line": 174,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 175,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 176,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 177,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 178,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 179,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 180,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 181,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 182,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 183,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 184,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 185,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 186,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 187,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 188,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 189,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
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
    "input_tokens": 25192,
    "output_tokens": 74,
    "total_tokens": 25266,
    "provider_total_tokens": 25266,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19805,
    "cache_write_input_tokens": 5386
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.971321865000391
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كامل المحتوى. الآن أحضّر الملفين وأحفظهما معاً:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_YjDMV6K0ReG983gNE7kZWC",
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
        "inputTokens": 5386,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19805,
    "cacheReadInputTokens": 19805,
    "cacheWriteInputTokenCount": 5386,
    "cacheWriteInputTokens": 5386,
    "inputTokens": 1,
    "outputTokens": 74,
    "serverToolUsage": {},
    "totalTokens": 25266
  },
  "metrics": {
    "latencyMs": 2267
  }
}
```

### Model text, verbatim

استوعبت كامل المحتوى. الآن أحضّر الملفين وأحفظهما معاً:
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
        "text": "استوعبت كامل المحتوى. الآن أحضّر الملفين وأحفظهما معاً:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_YjDMV6K0ReG983gNE7kZWC",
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
          "toolUseId": "tooluse_YjDMV6K0ReG983gNE7kZWC",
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
    "input_tokens": 25294,
    "output_tokens": 3791,
    "total_tokens": 29085,
    "provider_total_tokens": 29085,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25191,
    "cache_write_input_tokens": 102
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 37.36343348599985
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
              "request_id": "jordanian-mothers-card-damaged-review-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "replacement.json",
                  "content": "{\n  \"scope\": \"damaged\",\n  \"service_fee_jod\": 5,\n  \"undertaking_face_value_jod\": null,\n  \"stamp_jod\": null,\n  \"undertaking_years\": null,\n  \"unknown_inputs\": {\n    \"age\": null,\n    \"nationality\": null,\n    \"card_issue_date\": null,\n    \"undertaking_due\": null\n  },\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"id\": \"damaged_card\",\n      \"label_ar\": \"البطاقة المراد تجديدها\",\n      \"mandatory\": true,\n      \"note\": \"تُسلَّم البطاقة التالفة الأصلية عند التقديم\"\n    },\n    {\n      \"seq\": 2,\n      \"id\": \"photos\",\n      \"label_ar\": \"صورة شخصية حديثة ملونة عدد (2)\",\n      \"mandatory\": true,\n      \"note\": null\n    },\n    {\n      \"seq\": 3,\n      \"id\": \"foreign_passport_or_id\",\n      \"label_ar\": \"جواز سفر الأجنبي / بطاقة سارية المفعول مثبت عليه الرقم الشخصي\",\n      \"mandatory\": true,\n      \"note\": \"مطلوب لمن لا يحمل جواز سفر أردنياً مؤقتاً؛ يجب أن يتضمن الرقم الشخصي الصادر عن إدارة الإقامة والحدود\"\n    }\n  ],\n  \"sequence\": [\n    {\n      \"step\": 1,\n      \"action_ar\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور\"\n    },\n    {\n      \"step\": 2,\n      \"action_ar\": \"مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وإدخال الكفالة\"\n    },\n    {\n      \"step\": 3,\n      \"action_ar\": \"مراجعة أمين المكتب أو مساعده لإجازة الطلب\"\n    },\n    {\n      \"step\": 4,\n      \"action_ar\": \"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية (5 دنانير)\"\n    },\n    {\n      \"step\": 5,\n      \"action_ar\": \"تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب\"\n    },\n    {\n      \"step\": 6,\n      \"action_ar\": \"تحويل الطلب إلى قسم الطباعة لطباعة البطاقة\"\n    },\n    {\n      \"step\": 7,\n      \"action_ar\": \"تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة إجراءات بطاقة تعريفية لأبناء الأردنيات — بدل تالف\n\n**المصدر الأول:** JO-CSPD-CARD-DAMAGED — صفحة دائرة الأحوال المدنية والجوازات  \n**المصدر المقارن:** JO-CSPD-CARD-LOST — صفحة بدل فاقد (للتحقق من الفوارق)\n\n---\n\n## 1. النطاق (scope)\n\nالملف يغطي مسار **بدل تالف** حصراً (`\"scope\": \"damaged\"`)، وهو مختلف عن مسار بدل فاقد في عدد الوثائق المطلوبة وبنود الرسوم.\n\n---\n\n## 2. الفئة المستفيدة والحضور\n\n- **الفئة:** أبناء الأم الأردنية المتزوجة من غير أردني (ذكور وإناث).\n  [JO-CSPD-CARD-DAMAGED#p1:L107-L107]\n- **الحضور الشخصي** مشترط لـ**من أتم 18 عاماً**.\n  [JO-CSPD-CARD-DAMAGED#p1:L110-L110]\n- لمن لم يتم 18 عاماً يحضر **الأم أو الأب أو الوصي أو الولي**.\n  [JO-CSPD-CARD-DAMAGED#p1:L111-L111]\n\n> **ملاحظة unknown_inputs → age:** عتبة السن 18 عاماً واردة في الشروط، لكن الوثيقة لا تحدد عمر مقدم الطلب ولا تُصنّف الإجراءات بحسبه؛ لذا بقيت `age` مجهولة في الملف.\n\n---\n\n## 3. الوثائق المطلوبة وتسلسلها\n\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | البطاقة التالفة المراد تجديدها | تسلَّم عند التقديم |\n| 2 | صورتان شخصيتان حديثتان ملونتان | |\n| 3 | جواز سفر الأجنبي / بطاقة إقامة سارية مثبت عليها الرقم الشخصي | |\n\n[JO-CSPD-CARD-DAMAGED#p1:L115-L117]\n\n> لا تشترط هذه الصفحة تعهداً مالياً ولا طوابع إيرادات في مسار التالف — هذه البنود واردة في مسار الفاقد فقط.\n\n---\n\n## 4. الرسوم وطبيعة كل مبلغ\n\n### مسار بدل تالف (هذا الملف)\n\n| الحقل | القيمة | المصدر |\n|-------|--------|--------|\n| `service_fee_jod` | **5 دنانير** | رسوم الخدمة المباشرة [JO-CSPD-CARD-DAMAGED#p1:L133-L133] |\n| `undertaking_face_value_jod` | **null** | لا تعهد مالي في مسار التالف |\n| `stamp_jod` | **null** | لا طوابع إيرادات مذكورة في مسار التالف |\n| `undertaking_years` | **null** | لا كفالة زمنية في مسار التالف |\n\n### مسار بدل فاقد (مقارنة — خارج نطاق هذا الملف)\n\nفي الوثيقة المقارنة JO-CSPD-CARD-LOST يظهر:\n- تعهد مالي بقيمة **10 دنانير** + طوابع إيرادات بقيمة **دينار واحد**\n  [JO-CSPD-CARD-LOST#p1:L117-L117]\n- الكفالة تستحق خلال **3 سنوات** من تاريخ إصدار البطاقة\n  [JO-CSPD-CARD-LOST#p1:L134-L134]\n- رسوم الخدمة أيضاً **5 دنانير** + «حسب قيمة التعهد إذا كان مستحقاً»\n  [JO-CSPD-CARD-LOST#p1:L135-L136]\n\n---\n\n## 5. تسلسل الإجراءات (7 خطوات)\n\n1. **مكتب خدمة الجمهور:** تعبئة النموذج + الحصول على رقم الدور.\n2. **موظف قبول المعاملات:** مطابقة المعلومات + إدخال الكفالة.\n3. **أمين المكتب / مساعده:** إجازة الطلب.\n4. **أمين الصندوق:** استيفاء الرسوم القانونية (5 دنانير).\n5. **قسم الأرشفة:** أرشفة الطلب.\n6. **قسم الطباعة:** طباعة البطاقة.\n7. **موظف التسليم:** استلام الوصل المالي وتسليم البطاقة.\n\n[JO-CSPD-CARD-DAMAGED#p1:L119-L125]\n\nالزمن المستغرق الإجمالي: **45 دقيقة**.\n[JO-CSPD-CARD-DAMAGED#p1:L126-L126]\n\n---\n\n## 6. أماكن تقديم الخدمة\n\n- مكتب أبناء الأردنيات الرئيسي / مديرية الضفة الغربية وغزة.\n- المديريات الرئيسية في المحافظات.\n\n[JO-CSPD-CARD-DAMAGED#p1:L108-L109]\n\n---\n\n## 7. المدخلات المجهولة (unknown_inputs)\n\n| الحقل | السبب |\n|-------|-------|\n| `age` | الوثيقة تشترط بلوغ 18 لتحديد من يحضر، لكنها لا تُفصح عن عمر مقدم الطلب الفعلي |\n| `nationality` | الفئة المستفيدة تُعرَّف بوصف الأم لا بجنسية الابن؛ يشمل ذكوراً وإناثاً من جنسيات مختلفة |\n| `card_issue_date` | لا تاريخ إصدار للبطاقة التالفة مذكور في الوثيقة (يختلف عن الفاقد حيث الكفالة مقيدة بـ3 سنوات) |\n| `undertaking_due` | لا يوجد تعهد في مسار التالف أصلاً؛ الحقل null بطبيعة المسار |\n\n---\n\n## 8. الاستثناءات والملاحظات\n\n- **رقم شخصي إلزامي** لغير حاملي الجوازات الأردنية المؤقتة (أبناء الضفة الغربية، أبناء قطاع غزة) من إدارة الإقامة والحدود.\n  [JO-CSPD-CARD-DAMAGED#p1:L113-L113]\n- **إقرار بالحضور داخل المملكة** مطلوب إذا كانت المعاملة للأطفال.\n  [JO-CSPD-CARD-DAMAGED#p1:L112-L112]\n- **إقامة سارية** مطلوبة كل حسب جنسيته.\n  [JO-CSPD-CARD-DAMAGED#p1:L114-L114]\n- ملاحظات الخدمة في صفحة التالف: **لا يوجد** (صريحة).\n  [JO-CSPD-CARD-DAMAGED#p1:L132-L132]\n\n---\n\n## 9. تحذير المراجعة\n\nالوثيقة المحتجزة ملتقطة بتاريخ **06/11/2026**؛ تاريخ آخر تعديل في الصفحة **02/11/2026**.\nلم تُجرَ مراجعة بشرية مستقلة بعد (`human_review_pending: true`).\nالمبالغ والإجراءات تعكس ما هو ظاهر في النص المحتجز وقد تكون تغيّرت لاحقاً.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_CUKO7WJTz3UESNkLl0MWsd",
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
        "inputTokens": 102,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25191,
    "cacheReadInputTokens": 25191,
    "cacheWriteInputTokenCount": 102,
    "cacheWriteInputTokens": 102,
    "inputTokens": 1,
    "outputTokens": 3791,
    "serverToolUsage": {},
    "totalTokens": 29085
  },
  "metrics": {
    "latencyMs": 36662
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
            "request_id": "jordanian-mothers-card-damaged-review-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "replacement.json",
                "content": "{\n  \"scope\": \"damaged\",\n  \"service_fee_jod\": 5,\n  \"undertaking_face_value_jod\": null,\n  \"stamp_jod\": null,\n  \"undertaking_years\": null,\n  \"unknown_inputs\": {\n    \"age\": null,\n    \"nationality\": null,\n    \"card_issue_date\": null,\n    \"undertaking_due\": null\n  },\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"id\": \"damaged_card\",\n      \"label_ar\": \"البطاقة المراد تجديدها\",\n      \"mandatory\": true,\n      \"note\": \"تُسلَّم البطاقة التالفة الأصلية عند التقديم\"\n    },\n    {\n      \"seq\": 2,\n      \"id\": \"photos\",\n      \"label_ar\": \"صورة شخصية حديثة ملونة عدد (2)\",\n      \"mandatory\": true,\n      \"note\": null\n    },\n    {\n      \"seq\": 3,\n      \"id\": \"foreign_passport_or_id\",\n      \"label_ar\": \"جواز سفر الأجنبي / بطاقة سارية المفعول مثبت عليه الرقم الشخصي\",\n      \"mandatory\": true,\n      \"note\": \"مطلوب لمن لا يحمل جواز سفر أردنياً مؤقتاً؛ يجب أن يتضمن الرقم الشخصي الصادر عن إدارة الإقامة والحدود\"\n    }\n  ],\n  \"sequence\": [\n    {\n      \"step\": 1,\n      \"action_ar\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور\"\n    },\n    {\n      \"step\": 2,\n      \"action_ar\": \"مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وإدخال الكفالة\"\n    },\n    {\n      \"step\": 3,\n      \"action_ar\": \"مراجعة أمين المكتب أو مساعده لإجازة الطلب\"\n    },\n    {\n      \"step\": 4,\n      \"action_ar\": \"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية (5 دنانير)\"\n    },\n    {\n      \"step\": 5,\n      \"action_ar\": \"تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب\"\n    },\n    {\n      \"step\": 6,\n      \"action_ar\": \"تحويل الطلب إلى قسم الطباعة لطباعة البطاقة\"\n    },\n    {\n      \"step\": 7,\n      \"action_ar\": \"تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة إجراءات بطاقة تعريفية لأبناء الأردنيات — بدل تالف\n\n**المصدر الأول:** JO-CSPD-CARD-DAMAGED — صفحة دائرة الأحوال المدنية والجوازات  \n**المصدر المقارن:** JO-CSPD-CARD-LOST — صفحة بدل فاقد (للتحقق من الفوارق)\n\n---\n\n## 1. النطاق (scope)\n\nالملف يغطي مسار **بدل تالف** حصراً (`\"scope\": \"damaged\"`)، وهو مختلف عن مسار بدل فاقد في عدد الوثائق المطلوبة وبنود الرسوم.\n\n---\n\n## 2. الفئة المستفيدة والحضور\n\n- **الفئة:** أبناء الأم الأردنية المتزوجة من غير أردني (ذكور وإناث).\n  [JO-CSPD-CARD-DAMAGED#p1:L107-L107]\n- **الحضور الشخصي** مشترط لـ**من أتم 18 عاماً**.\n  [JO-CSPD-CARD-DAMAGED#p1:L110-L110]\n- لمن لم يتم 18 عاماً يحضر **الأم أو الأب أو الوصي أو الولي**.\n  [JO-CSPD-CARD-DAMAGED#p1:L111-L111]\n\n> **ملاحظة unknown_inputs → age:** عتبة السن 18 عاماً واردة في الشروط، لكن الوثيقة لا تحدد عمر مقدم الطلب ولا تُصنّف الإجراءات بحسبه؛ لذا بقيت `age` مجهولة في الملف.\n\n---\n\n## 3. الوثائق المطلوبة وتسلسلها\n\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | البطاقة التالفة المراد تجديدها | تسلَّم عند التقديم |\n| 2 | صورتان شخصيتان حديثتان ملونتان | |\n| 3 | جواز سفر الأجنبي / بطاقة إقامة سارية مثبت عليها الرقم الشخصي | |\n\n[JO-CSPD-CARD-DAMAGED#p1:L115-L117]\n\n> لا تشترط هذه الصفحة تعهداً مالياً ولا طوابع إيرادات في مسار التالف — هذه البنود واردة في مسار الفاقد فقط.\n\n---\n\n## 4. الرسوم وطبيعة كل مبلغ\n\n### مسار بدل تالف (هذا الملف)\n\n| الحقل | القيمة | المصدر |\n|-------|--------|--------|\n| `service_fee_jod` | **5 دنانير** | رسوم الخدمة المباشرة [JO-CSPD-CARD-DAMAGED#p1:L133-L133] |\n| `undertaking_face_value_jod` | **null** | لا تعهد مالي في مسار التالف |\n| `stamp_jod` | **null** | لا طوابع إيرادات مذكورة في مسار التالف |\n| `undertaking_years` | **null** | لا كفالة زمنية في مسار التالف |\n\n### مسار بدل فاقد (مقارنة — خارج نطاق هذا الملف)\n\nفي الوثيقة المقارنة JO-CSPD-CARD-LOST يظهر:\n- تعهد مالي بقيمة **10 دنانير** + طوابع إيرادات بقيمة **دينار واحد**\n  [JO-CSPD-CARD-LOST#p1:L117-L117]\n- الكفالة تستحق خلال **3 سنوات** من تاريخ إصدار البطاقة\n  [JO-CSPD-CARD-LOST#p1:L134-L134]\n- رسوم الخدمة أيضاً **5 دنانير** + «حسب قيمة التعهد إذا كان مستحقاً»\n  [JO-CSPD-CARD-LOST#p1:L135-L136]\n\n---\n\n## 5. تسلسل الإجراءات (7 خطوات)\n\n1. **مكتب خدمة الجمهور:** تعبئة النموذج + الحصول على رقم الدور.\n2. **موظف قبول المعاملات:** مطابقة المعلومات + إدخال الكفالة.\n3. **أمين المكتب / مساعده:** إجازة الطلب.\n4. **أمين الصندوق:** استيفاء الرسوم القانونية (5 دنانير).\n5. **قسم الأرشفة:** أرشفة الطلب.\n6. **قسم الطباعة:** طباعة البطاقة.\n7. **موظف التسليم:** استلام الوصل المالي وتسليم البطاقة.\n\n[JO-CSPD-CARD-DAMAGED#p1:L119-L125]\n\nالزمن المستغرق الإجمالي: **45 دقيقة**.\n[JO-CSPD-CARD-DAMAGED#p1:L126-L126]\n\n---\n\n## 6. أماكن تقديم الخدمة\n\n- مكتب أبناء الأردنيات الرئيسي / مديرية الضفة الغربية وغزة.\n- المديريات الرئيسية في المحافظات.\n\n[JO-CSPD-CARD-DAMAGED#p1:L108-L109]\n\n---\n\n## 7. المدخلات المجهولة (unknown_inputs)\n\n| الحقل | السبب |\n|-------|-------|\n| `age` | الوثيقة تشترط بلوغ 18 لتحديد من يحضر، لكنها لا تُفصح عن عمر مقدم الطلب الفعلي |\n| `nationality` | الفئة المستفيدة تُعرَّف بوصف الأم لا بجنسية الابن؛ يشمل ذكوراً وإناثاً من جنسيات مختلفة |\n| `card_issue_date` | لا تاريخ إصدار للبطاقة التالفة مذكور في الوثيقة (يختلف عن الفاقد حيث الكفالة مقيدة بـ3 سنوات) |\n| `undertaking_due` | لا يوجد تعهد في مسار التالف أصلاً؛ الحقل null بطبيعة المسار |\n\n---\n\n## 8. الاستثناءات والملاحظات\n\n- **رقم شخصي إلزامي** لغير حاملي الجوازات الأردنية المؤقتة (أبناء الضفة الغربية، أبناء قطاع غزة) من إدارة الإقامة والحدود.\n  [JO-CSPD-CARD-DAMAGED#p1:L113-L113]\n- **إقرار بالحضور داخل المملكة** مطلوب إذا كانت المعاملة للأطفال.\n  [JO-CSPD-CARD-DAMAGED#p1:L112-L112]\n- **إقامة سارية** مطلوبة كل حسب جنسيته.\n  [JO-CSPD-CARD-DAMAGED#p1:L114-L114]\n- ملاحظات الخدمة في صفحة التالف: **لا يوجد** (صريحة).\n  [JO-CSPD-CARD-DAMAGED#p1:L132-L132]\n\n---\n\n## 9. تحذير المراجعة\n\nالوثيقة المحتجزة ملتقطة بتاريخ **06/11/2026**؛ تاريخ آخر تعديل في الصفحة **02/11/2026**.\nلم تُجرَ مراجعة بشرية مستقلة بعد (`human_review_pending: true`).\nالمبالغ والإجراءات تعكس ما هو ظاهر في النص المحتجز وقد تكون تغيّرت لاحقاً.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_CUKO7WJTz3UESNkLl0MWsd",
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
          "toolUseId": "tooluse_CUKO7WJTz3UESNkLl0MWsd",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/replacement.json",
                    "sha256": "a81f84caed4210ce9514e96a1cef8dadc4ad5edaad250c8b6d7fed3eba56463f",
                    "bytes": 2252
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "4f1914fad335fbea8083e5e2d1d8e1e897fcf93624685026e38da065b384947a",
                    "bytes": 6058
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح لنطاق العمل: المطلوب بدل فاقد، لا بدل تالف. حدّث مسار المستندات والمبالغ والشروط الخاصة بالفقدان. أبقِ unknown_inputs كما هي؛ لم أقدم عمر شخص أو جنسيته أو تاريخ إصدار بطاقته أو واقعة استحقاق التعهد."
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
    "input_tokens": 38167,
    "output_tokens": 37,
    "total_tokens": 38204,
    "provider_total_tokens": 38204,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 25293,
    "cache_write_input_tokens": 12871
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9750020379997295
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
            "toolUseId": "tooluse_RAqyd8ZTGLUVPV1fGBQPO4",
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
        "inputTokens": 12871,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25293,
    "cacheReadInputTokens": 25293,
    "cacheWriteInputTokenCount": 12871,
    "cacheWriteInputTokens": 12871,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 38204
  },
  "metrics": {
    "latencyMs": 1397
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_RAqyd8ZTGLUVPV1fGBQPO4",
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
          "toolUseId": "tooluse_RAqyd8ZTGLUVPV1fGBQPO4",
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
                        "path": "bundle/revision-1/replacement.json",
                        "sha256": "a81f84caed4210ce9514e96a1cef8dadc4ad5edaad250c8b6d7fed3eba56463f",
                        "bytes": 2252
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "4f1914fad335fbea8083e5e2d1d8e1e897fcf93624685026e38da065b384947a",
                        "bytes": 6058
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38372,
    "output_tokens": 4236,
    "total_tokens": 42608,
    "provider_total_tokens": 42608,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38164,
    "cache_write_input_tokens": 207
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.33629666999968
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "بيانات وثيقة بدل فاقد محمّلة بالفعل من استدعاء سابق. أبني الحزمة المحدَّثة مباشرةً:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "jordanian-mothers-card-lost-review-v1",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "replacement.json",
                  "content": "{\n  \"scope\": \"lost\",\n  \"service_fee_jod\": 5,\n  \"undertaking_face_value_jod\": 10,\n  \"stamp_jod\": 1,\n  \"undertaking_years\": 3,\n  \"unknown_inputs\": {\n    \"age\": null,\n    \"nationality\": null,\n    \"card_issue_date\": null,\n    \"undertaking_due\": null\n  },\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"id\": \"photos\",\n      \"label_ar\": \"صور شخصية حديثة ملونة عدد (2)\",\n      \"mandatory\": true,\n      \"note\": null\n    },\n    {\n      \"seq\": 2,\n      \"id\": \"foreign_passport_or_residency\",\n      \"label_ar\": \"جواز سفر الأجنبي / بطاقة الإقامة سارية المفعول مثبت عليه الرقم الشخصي\",\n      \"mandatory\": true,\n      \"note\": \"مطلوب لمن لا يحمل جواز سفر أردنياً مؤقتاً؛ يجب أن يتضمن الرقم الشخصي الصادر عن إدارة الإقامة والحدود\"\n    },\n    {\n      \"seq\": 3,\n      \"id\": \"financial_undertaking\",\n      \"label_ar\": \"تعهد مالي بالمحافظة على البطاقة بقيمة (10) دنانير + طوابع إيرادات بقيمة دينار واحد\",\n      \"mandatory\": true,\n      \"note\": \"الكفالة تستحق خلال 3 سنوات من تاريخ إصدار البطاقة؛ الاستحقاق الفعلي يتوقف على card_issue_date وهو مجهول\"\n    },\n    {\n      \"seq\": 4,\n      \"id\": \"loss_report\",\n      \"label_ar\": \"بلاغ المركز الأمني بالفقدان\",\n      \"mandatory\": true,\n      \"note\": \"يُستحصل من مكتب الصادرة عنه البطاقة ثم المركز الأمني\"\n    }\n  ],\n  \"sequence\": [\n    {\n      \"step\": 1,\n      \"action_ar\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور\"\n    },\n    {\n      \"step\": 2,\n      \"action_ar\": \"مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وإدخال الكفالة\"\n    },\n    {\n      \"step\": 3,\n      \"action_ar\": \"مراجعة أمين المكتب أو مساعده لإجازة الطلب\"\n    },\n    {\n      \"step\": 4,\n      \"action_ar\": \"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية (5 دنانير + قيمة التعهد إن كان مستحقاً)\"\n    },\n    {\n      \"step\": 5,\n      \"action_ar\": \"تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب\"\n    },\n    {\n      \"step\": 6,\n      \"action_ar\": \"تحويل الطلب إلى قسم الطباعة لطباعة البطاقة\"\n    },\n    {\n      \"step\": 7,\n      \"action_ar\": \"تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة إجراءات بطاقة تعريفية لأبناء الأردنيات — بدل فاقد\n\n**المصدر الأول:** JO-CSPD-CARD-LOST — صفحة دائرة الأحوال المدنية والجوازات  \n**المصدر المقارن:** JO-CSPD-CARD-DAMAGED — صفحة بدل تالف (للتحقق من الفوارق)\n\n---\n\n## 1. النطاق (scope)\n\nالملف يغطي مسار **بدل فاقد** حصراً (`\"scope\": \"lost\"`)، وهو يختلف عن مسار بدل تالف في عدد الوثائق المطلوبة وبنود الرسوم.\n\n---\n\n## 2. الفئة المستفيدة والحضور\n\n- **الفئة:** أبناء الأم الأردنية المتزوجة من غير أردني (ذكور وإناث).  \n  [JO-CSPD-CARD-LOST#p1:L107-L107]\n- **الحضور الشخصي** مشترط لـ**من أتم 18 عاماً**.  \n  [JO-CSPD-CARD-LOST#p1:L110-L110]\n- لمن لم يتم 18 عاماً يحضر **الأم / الأب / الوصي أو الولي**.  \n  [JO-CSPD-CARD-LOST#p1:L111-L111]\n\n> **ملاحظة unknown_inputs → age:** عتبة السن 18 واردة في الشروط، لكن الوثيقة لا تُفصح عن عمر مقدم الطلب الفعلي ولا تُصنّف الإجراءات بحسبه؛ لذا بقي `age` مجهولاً.\n\n---\n\n## 3. الوثائق المطلوبة وتسلسلها\n\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | صورتان شخصيتان حديثتان ملونتان | |\n| 2 | جواز سفر الأجنبي / بطاقة الإقامة سارية مثبت عليها الرقم الشخصي | |\n| 3 | تعهد مالي 10 دنانير + طوابع إيرادات 1 دينار | راجع القسم 4 |\n| 4 | بلاغ المركز الأمني بالفقدان | يُستحصل أولاً من مكتب الصادرة عنه البطاقة |\n\n[JO-CSPD-CARD-LOST#p1:L115-L118]\n\n> **فارق جوهري عن مسار التالف:** مسار التالف يشترط تقديم البطاقة التالفة الأصلية ولا يتضمن تعهداً مالياً ولا بلاغ فقدان.  \n> [JO-CSPD-CARD-DAMAGED#p1:L115-L117]\n\n---\n\n## 4. الرسوم وطبيعة كل مبلغ\n\n| الحقل | القيمة | الطبيعة | المصدر |\n|-------|--------|---------|--------|\n| `service_fee_jod` | **5 دنانير** | رسم خدمة مباشر غير مشروط | [JO-CSPD-CARD-LOST#p1:L135-L135] |\n| `undertaking_face_value_jod` | **10 دنانير** | قيمة التعهد المالي (كفالة) للمحافظة على البطاقة | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| `stamp_jod` | **1 دينار** | طوابع إيرادات مرفقة بالتعهد | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| `undertaking_years` | **3 سنوات** | أجل استحقاق الكفالة من تاريخ إصدار البطاقة | [JO-CSPD-CARD-LOST#p1:L134-L134] |\n\n**تحذير استحقاق الكفالة:** الوثيقة تنص على أن الكفالة تُستحق «خلال 3 سنوات من تاريخ إصدار البطاقة»، والرسوم عند الطلب تُحتسب «حسب قيمة التعهد إذا كان مستحقاً» [JO-CSPD-CARD-LOST#p1:L134-L136]. وبما أن `card_issue_date` و`undertaking_due` مجهولان، لا يمكن الحكم آلياً على ما إذا كانت الكفالة مستحقة الدفع أم لا.\n\n---\n\n## 5. تسلسل الإجراءات (7 خطوات)\n\n1. **مكتب خدمة الجمهور:** تعبئة النموذج + الحصول على رقم الدور.\n2. **موظف قبول المعاملات:** مطابقة المعلومات + إدخال الكفالة.\n3. **أمين المكتب / مساعده:** إجازة الطلب.\n4. **أمين الصندوق:** استيفاء الرسوم القانونية (5 دنانير + التعهد إن استحق).\n5. **قسم الأرشفة:** أرشفة الطلب.\n6. **قسم الطباعة:** طباعة البطاقة.\n7. **موظف التسليم:** استلام الوصل المالي وتسليم البطاقة.\n\n[JO-CSPD-CARD-LOST#p1:L120-L126]\n\nالزمن المستغرق الإجمالي: **45 دقيقة**.  \n[JO-CSPD-CARD-LOST#p1:L127-L127]\n\n---\n\n## 6. أماكن تقديم الخدمة\n\n- مكتب أبناء الأردنيات الرئيسي / مديرية الضفة الغربية وغزة.\n- المديريات الرئيسية في المحافظات.\n\n[JO-CSPD-CARD-LOST#p1:L108-L109]\n\n---\n\n## 7. استثناءات وشروط خاصة\n\n- **الرقم الشخصي إلزامي** لغير حاملي الجوازات الأردنية المؤقتة (أبناء الضفة الغربية وأبناء قطاع غزة) من إدارة الإقامة والحدود.  \n  [JO-CSPD-CARD-LOST#p1:L113-L113]\n- **إقرار بحضور الأطفال داخل المملكة** مطلوب إذا كانت المعاملة للأطفال.  \n  [JO-CSPD-CARD-LOST#p1:L112-L112]\n- **إقامة سارية** مطلوبة كل حسب جنسيته.  \n  [JO-CSPD-CARD-LOST#p1:L114-L114]\n- **مراجعة مكتب الصادرة عنه البطاقة** أولاً للحصول على مشروحات عن البطاقة الفاقدة، ثم مراجعة المركز الأمني لإحضار بلاغ الفقدان.  \n  [JO-CSPD-CARD-LOST#p1:L133-L133]\n\n---\n\n## 8. المدخلات المجهولة (unknown_inputs)\n\n| الحقل | السبب |\n|-------|-------|\n| `age` | الوثيقة تشترط بلوغ 18 لتحديد من يحضر، لكنها لا تُفصح عن عمر مقدم الطلب الفعلي |\n| `nationality` | الفئة المستفيدة تُعرَّف بوصف الأم لا بجنسية الابن؛ يشمل جنسيات مختلفة |\n| `card_issue_date` | لا تاريخ إصدار للبطاقة الفاقدة مذكور في الوثيقة؛ ضروري لحساب استحقاق الكفالة |\n| `undertaking_due` | مشتق من card_issue_date المجهول؛ لا يمكن تحديده بدونه |\n\n---\n\n## 9. تحذير المراجعة\n\nالوثيقة المحتجزة ملتقطة بتاريخ **06/11/2026**؛ آخر تعديل في الصفحة **02/11/2026**.  \nلم تُجرَ مراجعة بشرية مستقلة بعد (`human_review_pending: true`).  \nالمبالغ والإجراءات تعكس ما هو ظاهر في النص المحتجز وقد تكون تغيّرت لاحقاً.\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_mjhb77eI3G651XmnltYUAQ",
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
    "cacheReadInputTokenCount": 38164,
    "cacheReadInputTokens": 38164,
    "cacheWriteInputTokenCount": 207,
    "cacheWriteInputTokens": 207,
    "inputTokens": 1,
    "outputTokens": 4236,
    "serverToolUsage": {},
    "totalTokens": 42608
  },
  "metrics": {
    "latencyMs": 37979
  }
}
```

### Model text, verbatim

بيانات وثيقة بدل فاقد محمّلة بالفعل من استدعاء سابق. أبني الحزمة المحدَّثة مباشرةً:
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
        "text": "بيانات وثيقة بدل فاقد محمّلة بالفعل من استدعاء سابق. أبني الحزمة المحدَّثة مباشرةً:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "jordanian-mothers-card-lost-review-v1",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "replacement.json",
                "content": "{\n  \"scope\": \"lost\",\n  \"service_fee_jod\": 5,\n  \"undertaking_face_value_jod\": 10,\n  \"stamp_jod\": 1,\n  \"undertaking_years\": 3,\n  \"unknown_inputs\": {\n    \"age\": null,\n    \"nationality\": null,\n    \"card_issue_date\": null,\n    \"undertaking_due\": null\n  },\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"id\": \"photos\",\n      \"label_ar\": \"صور شخصية حديثة ملونة عدد (2)\",\n      \"mandatory\": true,\n      \"note\": null\n    },\n    {\n      \"seq\": 2,\n      \"id\": \"foreign_passport_or_residency\",\n      \"label_ar\": \"جواز سفر الأجنبي / بطاقة الإقامة سارية المفعول مثبت عليه الرقم الشخصي\",\n      \"mandatory\": true,\n      \"note\": \"مطلوب لمن لا يحمل جواز سفر أردنياً مؤقتاً؛ يجب أن يتضمن الرقم الشخصي الصادر عن إدارة الإقامة والحدود\"\n    },\n    {\n      \"seq\": 3,\n      \"id\": \"financial_undertaking\",\n      \"label_ar\": \"تعهد مالي بالمحافظة على البطاقة بقيمة (10) دنانير + طوابع إيرادات بقيمة دينار واحد\",\n      \"mandatory\": true,\n      \"note\": \"الكفالة تستحق خلال 3 سنوات من تاريخ إصدار البطاقة؛ الاستحقاق الفعلي يتوقف على card_issue_date وهو مجهول\"\n    },\n    {\n      \"seq\": 4,\n      \"id\": \"loss_report\",\n      \"label_ar\": \"بلاغ المركز الأمني بالفقدان\",\n      \"mandatory\": true,\n      \"note\": \"يُستحصل من مكتب الصادرة عنه البطاقة ثم المركز الأمني\"\n    }\n  ],\n  \"sequence\": [\n    {\n      \"step\": 1,\n      \"action_ar\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج طلب الحصول على الخدمة والحصول على رقم الدور\"\n    },\n    {\n      \"step\": 2,\n      \"action_ar\": \"مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وإدخال الكفالة\"\n    },\n    {\n      \"step\": 3,\n      \"action_ar\": \"مراجعة أمين المكتب أو مساعده لإجازة الطلب\"\n    },\n    {\n      \"step\": 4,\n      \"action_ar\": \"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية (5 دنانير + قيمة التعهد إن كان مستحقاً)\"\n    },\n    {\n      \"step\": 5,\n      \"action_ar\": \"تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب\"\n    },\n    {\n      \"step\": 6,\n      \"action_ar\": \"تحويل الطلب إلى قسم الطباعة لطباعة البطاقة\"\n    },\n    {\n      \"step\": 7,\n      \"action_ar\": \"تسليم البطاقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة إجراءات بطاقة تعريفية لأبناء الأردنيات — بدل فاقد\n\n**المصدر الأول:** JO-CSPD-CARD-LOST — صفحة دائرة الأحوال المدنية والجوازات  \n**المصدر المقارن:** JO-CSPD-CARD-DAMAGED — صفحة بدل تالف (للتحقق من الفوارق)\n\n---\n\n## 1. النطاق (scope)\n\nالملف يغطي مسار **بدل فاقد** حصراً (`\"scope\": \"lost\"`)، وهو يختلف عن مسار بدل تالف في عدد الوثائق المطلوبة وبنود الرسوم.\n\n---\n\n## 2. الفئة المستفيدة والحضور\n\n- **الفئة:** أبناء الأم الأردنية المتزوجة من غير أردني (ذكور وإناث).  \n  [JO-CSPD-CARD-LOST#p1:L107-L107]\n- **الحضور الشخصي** مشترط لـ**من أتم 18 عاماً**.  \n  [JO-CSPD-CARD-LOST#p1:L110-L110]\n- لمن لم يتم 18 عاماً يحضر **الأم / الأب / الوصي أو الولي**.  \n  [JO-CSPD-CARD-LOST#p1:L111-L111]\n\n> **ملاحظة unknown_inputs → age:** عتبة السن 18 واردة في الشروط، لكن الوثيقة لا تُفصح عن عمر مقدم الطلب الفعلي ولا تُصنّف الإجراءات بحسبه؛ لذا بقي `age` مجهولاً.\n\n---\n\n## 3. الوثائق المطلوبة وتسلسلها\n\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | صورتان شخصيتان حديثتان ملونتان | |\n| 2 | جواز سفر الأجنبي / بطاقة الإقامة سارية مثبت عليها الرقم الشخصي | |\n| 3 | تعهد مالي 10 دنانير + طوابع إيرادات 1 دينار | راجع القسم 4 |\n| 4 | بلاغ المركز الأمني بالفقدان | يُستحصل أولاً من مكتب الصادرة عنه البطاقة |\n\n[JO-CSPD-CARD-LOST#p1:L115-L118]\n\n> **فارق جوهري عن مسار التالف:** مسار التالف يشترط تقديم البطاقة التالفة الأصلية ولا يتضمن تعهداً مالياً ولا بلاغ فقدان.  \n> [JO-CSPD-CARD-DAMAGED#p1:L115-L117]\n\n---\n\n## 4. الرسوم وطبيعة كل مبلغ\n\n| الحقل | القيمة | الطبيعة | المصدر |\n|-------|--------|---------|--------|\n| `service_fee_jod` | **5 دنانير** | رسم خدمة مباشر غير مشروط | [JO-CSPD-CARD-LOST#p1:L135-L135] |\n| `undertaking_face_value_jod` | **10 دنانير** | قيمة التعهد المالي (كفالة) للمحافظة على البطاقة | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| `stamp_jod` | **1 دينار** | طوابع إيرادات مرفقة بالتعهد | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| `undertaking_years` | **3 سنوات** | أجل استحقاق الكفالة من تاريخ إصدار البطاقة | [JO-CSPD-CARD-LOST#p1:L134-L134] |\n\n**تحذير استحقاق الكفالة:** الوثيقة تنص على أن الكفالة تُستحق «خلال 3 سنوات من تاريخ إصدار البطاقة»، والرسوم عند الطلب تُحتسب «حسب قيمة التعهد إذا كان مستحقاً» [JO-CSPD-CARD-LOST#p1:L134-L136]. وبما أن `card_issue_date` و`undertaking_due` مجهولان، لا يمكن الحكم آلياً على ما إذا كانت الكفالة مستحقة الدفع أم لا.\n\n---\n\n## 5. تسلسل الإجراءات (7 خطوات)\n\n1. **مكتب خدمة الجمهور:** تعبئة النموذج + الحصول على رقم الدور.\n2. **موظف قبول المعاملات:** مطابقة المعلومات + إدخال الكفالة.\n3. **أمين المكتب / مساعده:** إجازة الطلب.\n4. **أمين الصندوق:** استيفاء الرسوم القانونية (5 دنانير + التعهد إن استحق).\n5. **قسم الأرشفة:** أرشفة الطلب.\n6. **قسم الطباعة:** طباعة البطاقة.\n7. **موظف التسليم:** استلام الوصل المالي وتسليم البطاقة.\n\n[JO-CSPD-CARD-LOST#p1:L120-L126]\n\nالزمن المستغرق الإجمالي: **45 دقيقة**.  \n[JO-CSPD-CARD-LOST#p1:L127-L127]\n\n---\n\n## 6. أماكن تقديم الخدمة\n\n- مكتب أبناء الأردنيات الرئيسي / مديرية الضفة الغربية وغزة.\n- المديريات الرئيسية في المحافظات.\n\n[JO-CSPD-CARD-LOST#p1:L108-L109]\n\n---\n\n## 7. استثناءات وشروط خاصة\n\n- **الرقم الشخصي إلزامي** لغير حاملي الجوازات الأردنية المؤقتة (أبناء الضفة الغربية وأبناء قطاع غزة) من إدارة الإقامة والحدود.  \n  [JO-CSPD-CARD-LOST#p1:L113-L113]\n- **إقرار بحضور الأطفال داخل المملكة** مطلوب إذا كانت المعاملة للأطفال.  \n  [JO-CSPD-CARD-LOST#p1:L112-L112]\n- **إقامة سارية** مطلوبة كل حسب جنسيته.  \n  [JO-CSPD-CARD-LOST#p1:L114-L114]\n- **مراجعة مكتب الصادرة عنه البطاقة** أولاً للحصول على مشروحات عن البطاقة الفاقدة، ثم مراجعة المركز الأمني لإحضار بلاغ الفقدان.  \n  [JO-CSPD-CARD-LOST#p1:L133-L133]\n\n---\n\n## 8. المدخلات المجهولة (unknown_inputs)\n\n| الحقل | السبب |\n|-------|-------|\n| `age` | الوثيقة تشترط بلوغ 18 لتحديد من يحضر، لكنها لا تُفصح عن عمر مقدم الطلب الفعلي |\n| `nationality` | الفئة المستفيدة تُعرَّف بوصف الأم لا بجنسية الابن؛ يشمل جنسيات مختلفة |\n| `card_issue_date` | لا تاريخ إصدار للبطاقة الفاقدة مذكور في الوثيقة؛ ضروري لحساب استحقاق الكفالة |\n| `undertaking_due` | مشتق من card_issue_date المجهول؛ لا يمكن تحديده بدونه |\n\n---\n\n## 9. تحذير المراجعة\n\nالوثيقة المحتجزة ملتقطة بتاريخ **06/11/2026**؛ آخر تعديل في الصفحة **02/11/2026**.  \nلم تُجرَ مراجعة بشرية مستقلة بعد (`human_review_pending: true`).  \nالمبالغ والإجراءات تعكس ما هو ظاهر في النص المحتجز وقد تكون تغيّرت لاحقاً.\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_mjhb77eI3G651XmnltYUAQ",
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
          "toolUseId": "tooluse_mjhb77eI3G651XmnltYUAQ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/replacement.json",
                    "sha256": "11add50e7e1dedf58f3a4b1e7a287b87b06d36014cae6309fc39f1061cf4b426",
                    "bytes": 2786
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "641d835aca147c2b031973c7a399058f954dbd4f9f3231c7a3fcdbb3ba79660a",
                    "bytes": 6408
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52575,
    "output_tokens": 928,
    "total_tokens": 53503,
    "provider_total_tokens": 53503,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38371,
    "cache_write_input_tokens": 14203
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.803016741999272
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة بنجاح في **revision-2**. فيما يلي ملخص ما تغيّر وما يحتوي عليه كل ملف:\n\n---\n\n## المسارات المحلية\n\n| الملف | المسار |\n|-------|--------|\n| `replacement.json` | `bundle/revision-2/replacement.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر من revision-1 إلى revision-2\n\n### في `replacement.json`\n\n| الحقل | revision-1 (تالف) | revision-2 (فاقد) | المصدر |\n|-------|------|------|--------|\n| `scope` | `\"damaged\"` | `\"lost\"` | — |\n| `service_fee_jod` | 5 | 5 | [JO-CSPD-CARD-LOST#p1:L135-L135] |\n| `undertaking_face_value_jod` | `null` | **10** | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| `stamp_jod` | `null` | **1** | [JO-CSPD-CARD-LOST#p1:L117-L117] |\n| `undertaking_years` | `null` | **3** | [JO-CSPD-CARD-LOST#p1:L134-L134] |\n| الوثائق المطلوبة | 3 بنود (تشمل البطاقة التالفة) | **4 بنود** (حُذفت البطاقة التالفة، أُضيف التعهد المالي وبلاغ الفقدان) | [JO-CSPD-CARD-LOST#p1:L115-L118] |\n\n### الثوابت التي لم تتغيّر\n- **`unknown_inputs`** كما هي: `age`, `nationality`, `card_issue_date`, `undertaking_due` جميعها `null` — لأن الوثيقة لا تُفصح عن قيمها ولم تُقدَّم من المستخدم.\n- **تسلسل الإجراءات:** 7 خطوات متطابقة في الترتيب [JO-CSPD-CARD-LOST#p1:L120-L126].\n- **الزمن:** 45 دقيقة [JO-CSPD-CARD-LOST#p1:L127-L127].\n\n### نقطة جوهرية على `undertaking_due`\nالكفالة تستحق خلال 3 سنوات من تاريخ إصدار البطاقة **الفاقدة** [JO-CSPD-CARD-LOST#p1:L134-L134]، لكن `card_issue_date` مجهول، فيبقى `undertaking_due` مجهولاً بالتبعية، والرسوم عند الطلب تُحتسب «حسب قيمة التعهد إذا كان مستحقاً» [JO-CSPD-CARD-LOST#p1:L136-L136] — أي أن دفع الـ 10 دنانير مشروط بحالة الاستحقاق غير المعروفة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 14203,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38371,
    "cacheReadInputTokens": 38371,
    "cacheWriteInputTokenCount": 14203,
    "cacheWriteInputTokens": 14203,
    "inputTokens": 1,
    "outputTokens": 928,
    "serverToolUsage": {},
    "totalTokens": 53503
  },
  "metrics": {
    "latencyMs": 10244
  }
}
```

### Model text, verbatim

الحزمة محفوظة بنجاح في **revision-2**. فيما يلي ملخص ما تغيّر وما يحتوي عليه كل ملف:

---

## المسارات المحلية

| الملف | المسار |
|-------|--------|
| `replacement.json` | `bundle/revision-2/replacement.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر من revision-1 إلى revision-2

### في `replacement.json`

| الحقل | revision-1 (تالف) | revision-2 (فاقد) | المصدر |
|-------|------|------|--------|
| `scope` | `"damaged"` | `"lost"` | — |
| `service_fee_jod` | 5 | 5 | [JO-CSPD-CARD-LOST#p1:L135-L135] |
| `undertaking_face_value_jod` | `null` | **10** | [JO-CSPD-CARD-LOST#p1:L117-L117] |
| `stamp_jod` | `null` | **1** | [JO-CSPD-CARD-LOST#p1:L117-L117] |
| `undertaking_years` | `null` | **3** | [JO-CSPD-CARD-LOST#p1:L134-L134] |
| الوثائق المطلوبة | 3 بنود (تشمل البطاقة التالفة) | **4 بنود** (حُذفت البطاقة التالفة، أُضيف التعهد المالي وبلاغ الفقدان) | [JO-CSPD-CARD-LOST#p1:L115-L118] |

### الثوابت التي لم تتغيّر
- **`unknown_inputs`** كما هي: `age`, `nationality`, `card_issue_date`, `undertaking_due` جميعها `null` — لأن الوثيقة لا تُفصح عن قيمها ولم تُقدَّم من المستخدم.
- **تسلسل الإجراءات:** 7 خطوات متطابقة في الترتيب [JO-CSPD-CARD-LOST#p1:L120-L126].
- **الزمن:** 45 دقيقة [JO-CSPD-CARD-LOST#p1:L127-L127].

### نقطة جوهرية على `undertaking_due`
الكفالة تستحق خلال 3 سنوات من تاريخ إصدار البطاقة **الفاقدة** [JO-CSPD-CARD-LOST#p1:L134-L134]، لكن `card_issue_date` مجهول، فيبقى `undertaking_due` مجهولاً بالتبعية، والرسوم عند الطلب تُحتسب «حسب قيمة التعهد إذا كان مستحقاً» [JO-CSPD-CARD-LOST#p1:L136-L136] — أي أن دفع الـ 10 دنانير مشروط بحالة الاستحقاق غير المعروفة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 8,
    "agent_steps": 12,
    "user_turns": 1,
    "input_tokens": 230774,
    "output_tokens": 9409,
    "total_tokens": 240183,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 230774,
      "output_tokens": 9409,
      "total_tokens": 240183
    },
    "bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 186192,
      "cache_write_input_tokens": 44569,
      "output_tokens": 9409
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 13,
      "cache_read_input_tokens": 186192,
      "cache_write_input_tokens": 44569,
      "output_tokens": 9409
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/replacement.json](artifacts/bundle/revision-1/replacement.json) — 2252 bytes; SHA-256 `a81f84caed4210ce9514e96a1cef8dadc4ad5edaad250c8b6d7fed3eba56463f`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 6058 bytes; SHA-256 `4f1914fad335fbea8083e5e2d1d8e1e897fcf93624685026e38da065b384947a`.

- [bundle/revision-2/replacement.json](artifacts/bundle/revision-2/replacement.json) — 2786 bytes; SHA-256 `11add50e7e1dedf58f3a4b1e7a287b87b06d36014cae6309fc39f1061cf4b426`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6408 bytes; SHA-256 `641d835aca147c2b031973c7a399058f954dbd4f9f3231c7a3fcdbb3ba79660a`.
