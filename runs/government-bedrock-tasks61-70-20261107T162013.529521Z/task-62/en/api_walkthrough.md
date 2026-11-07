# Exact Bedrock Converse walkthrough — GOV-TA-JO-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-009-ar",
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
    "conditions_sha256": "88cf3c6b976975150a3829e5d572c3ed01c53c53ef876164618cff4a50b5a631",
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
        "text": "راجع مدى صلاحية النموذج الرسمي «طلب صرف دفتر عائلة» للاستخدام مع خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً» بالأردن. قارن الخيارات والحقول ومسؤولية مقدم الطلب وحقول الموظفين بالبطاقة، وميّز المستندات العامة والشرطية ونواقص الملفات. لا توجد بيانات مواطن ولا تملأ النموذج. احفظ نسخة أصلية غير معدلة باسم official_form.pdf، وتقرير review.md يشرح التوافق والتعارض وما يحتاج إحالة للدائرة؛ وresult.json بمفاتيح form_code (نص),form_has_first_issue_option (منطقية),form_option_count,official_signature_columns,base_fee_jod,late_penalty_jod,marriage_deadline_days,advertised_minutes,summed_stage_minutes (أعداد),foreign_spouse_personal_number_source (شرح عربي),validity_conflict (شرح عربي),applicant_eligibility (null دون ملف). فسّر حدود الزمن المعلن والاستثناءات القانونية دون افتراض أن المدد تشمل كل تحقيق خارجي. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 8636,
    "output_tokens": 28,
    "total_tokens": 8664,
    "provider_total_tokens": 8664,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8633
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5201631720001387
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
            "toolUseId": "tooluse_ueWsMaL073vdBL2x1emG28",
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
        "inputTokens": 8633,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8633,
    "cacheWriteInputTokens": 8633,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8664
  },
  "metrics": {
    "latencyMs": 1050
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
          "toolUseId": "tooluse_ueWsMaL073vdBL2x1emG28",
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
          "toolUseId": "tooluse_ueWsMaL073vdBL2x1emG28",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-FAMILY-FIRST",
                    "title": "دفتر عائلة لأول مرة للمسجلين مدنياً",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:54:19.925720+00:00",
                    "sha256": "e87e43e10b2b232721883c8bd888dfdde1ff11491dc536f15ded15b162d0be88",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      192
                    ]
                  },
                  {
                    "document_id": "JO-FAMILY-FORM",
                    "title": "طلب صرف دفتر عائلة Civile-FX-10",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%B5%D8%B1%D9%81_%D8%AF%D9%81%D8%AA%D8%B1_%D8%B9%D8%A7%D8%A6%D9%84%D8%A9.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T15:54:19.926524+00:00",
                    "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      22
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
    "input_tokens": 9195,
    "output_tokens": 53,
    "total_tokens": 9248,
    "provider_total_tokens": 9248,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8633,
    "cache_write_input_tokens": 561
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3577705670004434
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
              "document_id": "JO-FAMILY-FIRST"
            },
            "name": "read_document",
            "toolUseId": "tooluse_kwnbLrFq1VOUZsU2QnAF1F",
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
        "inputTokens": 561,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8633,
    "cacheReadInputTokens": 8633,
    "cacheWriteInputTokenCount": 561,
    "cacheWriteInputTokens": 561,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 9248
  },
  "metrics": {
    "latencyMs": 958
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
            "document_id": "JO-FAMILY-FIRST"
          },
          "name": "read_document",
          "toolUseId": "tooluse_kwnbLrFq1VOUZsU2QnAF1F",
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
          "toolUseId": "tooluse_kwnbLrFq1VOUZsU2QnAF1F",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FAMILY-FIRST",
                  "title": "دفتر عائلة لأول مرة للمسجلين مدنياً",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:54:19.925720+00:00",
                  "sha256": "e87e43e10b2b232721883c8bd888dfdde1ff11491dc536f15ded15b162d0be88",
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
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 13452,
    "output_tokens": 91,
    "total_tokens": 13543,
    "provider_total_tokens": 13543,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9194,
    "cache_write_input_tokens": 4257
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8565452289994937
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
              "document_id": "JO-FAMILY-FIRST",
              "start_line": 81,
              "max_lines": 112
            },
            "name": "read_document",
            "toolUseId": "tooluse_hxIhol0GymvksbF9ZlMK1U",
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
        "inputTokens": 4257,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9194,
    "cacheReadInputTokens": 9194,
    "cacheWriteInputTokenCount": 4257,
    "cacheWriteInputTokens": 4257,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 13543
  },
  "metrics": {
    "latencyMs": 1453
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
            "document_id": "JO-FAMILY-FIRST",
            "start_line": 81,
            "max_lines": 112
          },
          "name": "read_document",
          "toolUseId": "tooluse_hxIhol0GymvksbF9ZlMK1U",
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
          "toolUseId": "tooluse_hxIhol0GymvksbF9ZlMK1U",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FAMILY-FIRST",
                  "title": "دفتر عائلة لأول مرة للمسجلين مدنياً",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:54:19.925720+00:00",
                  "sha256": "e87e43e10b2b232721883c8bd888dfdde1ff11491dc536f15ded15b162d0be88",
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
                "start_line": 81,
                "end_line": 192,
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
                    "text": "دفتر عائلة لأول مرة للمسجلين مدنياً"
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
                    "text": "<tr><td colspan=\"2\">هوية الخدمة</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>*رمز الخدمة</td><td></td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td>اسم الخدمة</td><td>(دفتر عائلة لأول مرة للمسجلين مدنياً)</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>هيكلية الخدمة</td><td> خدمة رئيسية  خدمة فرعية</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td>التشريع الناظم للخدمة</td><td>قانون الاحوال المدنية رقم (9) لسنة 2001 وتعديلاته</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>شروط تقديم الخدمة</td><td>ان يكون الزوجين حاصلين على بطاقة ذكية ان يقدم الطلب من قبل أحد الزوجين أو بموجب وكالة رسمية مصدقة من الجهات المختصة لأحد أفراد الأسرة. ان يقدم"
                  },
                  {
                    "line": 112,
                    "text": "الطلب إلى المكتب الذي تقيم الأسرة في منطقته حسب الإقامة المثبتة على البطاقة الشخصية للزوج مرفقاً بدفتري العائلة المسجل فيه كلا من الزوج/ الزوجة وذلك خلال (90) يوماً من تاريخ عقد"
                  },
                  {
                    "line": 113,
                    "text": "الزواج. إذا كانت إقامة الأسرة خلافا للإقامة المثبتة على البطاقة الشخصية للزوج عليه تقديم إثباتات بالإقامة الجديدة وتعبئة نموذج العنوان ومكان الإقامة الجديد.</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>الوثائق المطلوبة للحصول على الخدمة</td><td>الوثيقة / الدائرة / شكل الوثيقة نموذج فتح قيد مدني جديد / دائرة الاحوال المدنية والجوازات / نموذج نموذج العنوان المصرح به / دائرة"
                  },
                  {
                    "line": 115,
                    "text": "الاحوال المدنية والجوازات / نموذج نموذج القيد الشخصي اذا كان احد طرفي الزواج اجنبي / دائرة الاحوال المدنية والجوازات / نموذج نموذج تسجيل واقعة الزواج في حالة المتزوجين - نموذج"
                  },
                  {
                    "line": 116,
                    "text": "واقعة الطلاق / دائرة الاحوال المدنية والجوازات / نموذج شهادة الزواج - عقد الزواج وصورة عنه ليتم استبداله بشهادة زواج بعد تعبئة / المحاكم الشرعية / عقد زواج شهادة الطلاق للمطلقة"
                  },
                  {
                    "line": 117,
                    "text": "التي ترغب بفتح سجل منفصل عن دفتر عائلة والدها / دائرة الاحوال المدنية والجوازات / شهادة طلاق البطاقات الشخصية للزوج والزوجة / دائرة الاحوال المدنية والجوازات / بطاقة شخصية الصور"
                  },
                  {
                    "line": 118,
                    "text": "الشخصية لرب الأسرة وزوجته عدد(1)./ صور بطاقة إحصاءات الجسور الصفراء أو مشروحات المتابعة والتفتيش لمن يلزم ذلك. / المتابعة والتفتيش / بطاقات جسور او مشروحات صورة عن جواز السفر"
                  },
                  {
                    "line": 119,
                    "text": "الاجنبي اذا كان احد طرفي عقد الزواج غير اردني/ دولة المقيم / جواز سفر</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>فئة متلقي الخدمة</td><td>Å المواطنون الاردنيون.</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">مراحل تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td>المدة الزمنية المعيارية للإجراءات الرئيسية (مرتبطة بعدد الاماكن والموظفين)</td><td>إجراءات رئيسية تقديم الخدمة / معدل المدة الزمنية المستغرقة لكل إجراء مراجعة مكتب خدمة"
                  },
                  {
                    "line": 123,
                    "text": "الجمهور وإبراز الوثائق المطلوبة لتدقيقها واعتمادها والحصول على رقم الدور / 10 دقائق مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول."
                  },
                  {
                    "line": 124,
                    "text": "وتحويلها للدائرة القانونية للحالات التي يلزمها ذلك مثل (زواج في دول النزاع/ القيود الامنية) / 20 دقيقة مراجعة أمين المكتب أو مساعده لإجازة الطلب. / 5 دقائق مراجعة أمين الصندوق"
                  },
                  {
                    "line": 125,
                    "text": "لاستيفاء الرسوم القانونية. / 5 دقائق تحويل الطلب الى قسم الأدخال / 20 دقيقة تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب. / 10 دقائق تحويل الطلب إلى قسم التدقيق و الطباعة لطباعة دفتر"
                  },
                  {
                    "line": 126,
                    "text": "العائلة. / 20 دقيقة ختم الوثيقة / 5 دقائق تسليم الوثيقة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم. / 5 دقائق</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>الزمن المعياري المستغرق لتقديم الخدمة</td><td>ساعة و40 دقيقة</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td>قيمة الرسوم</td><td>2 دينار 2 دينار + غرامة 10 دنانير في حال مرور 90 يوم من تاريخ عقد الزواج</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>الية الدفع</td><td>Å نقداً  دفع الكتروني</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>مخرج الخدمة</td><td>- شكل مخرج الخدمة دفتر عائلة - مدة صلاحية الوثيقة 10سنوات/ غير محددة المدة</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td colspan=\"2\">الوصول للخدمة</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>مكان تقديم الخدمة</td><td>مركزي Å لا مركزي</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>الفروع المقدمة للخدمة</td><td>مكاتب دائرة الاحوال المدنية والجوازات السفارات الاردنية والقنصليات بالخارج</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>قنوات تقديم الخدمة</td><td>Å مكتب خدمة الجمهور</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td>معلومات الاتصال والتواصل</td><td>رقم هاتف: 5636666 <tel:5636666> فاكس: 5636657 بريد إلكتروني: cspd@cspd.gov .jo <tel:cspd@cspd.gov .jo></td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>اوقات تقديم الخدمة</td><td>أيام الدوام الرسمي + وقت الدوام ( من 8 إلى 3.30 )</td></tr>"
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
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47>"
                  },
                  {
                    "line": 154,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 155,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47>"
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
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47>"
                  },
                  {
                    "line": 168,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 169,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47>"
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
                    "text": "عدد زوار الموقع: 11950071"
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
                  },
                  {
                    "line": 190,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 191,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 192,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 20846,
    "output_tokens": 53,
    "total_tokens": 20899,
    "provider_total_tokens": 20899,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13451,
    "cache_write_input_tokens": 7394
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7936061640002663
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
              "document_id": "JO-FAMILY-FORM"
            },
            "name": "read_document",
            "toolUseId": "tooluse_YzycQbWQMXugRM539QWVem",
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
        "inputTokens": 7394,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13451,
    "cacheReadInputTokens": 13451,
    "cacheWriteInputTokenCount": 7394,
    "cacheWriteInputTokens": 7394,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 20899
  },
  "metrics": {
    "latencyMs": 1326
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
            "document_id": "JO-FAMILY-FORM"
          },
          "name": "read_document",
          "toolUseId": "tooluse_YzycQbWQMXugRM539QWVem",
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
          "toolUseId": "tooluse_YzycQbWQMXugRM539QWVem",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-FAMILY-FORM",
                  "title": "طلب صرف دفتر عائلة Civile-FX-10",
                  "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%B5%D8%B1%D9%81_%D8%AF%D9%81%D8%AA%D8%B1_%D8%B9%D8%A7%D8%A6%D9%84%D8%A9.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:19.926524+00:00",
                  "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    22
                  ]
                },
                "page": 1,
                "total_lines": 22,
                "start_line": 1,
                "end_line": 22,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المملكة األردنية الهاشمية"
                  },
                  {
                    "line": 2,
                    "text": "Civile-FX-10"
                  },
                  {
                    "line": 3,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 4,
                    "text": "دائرة األحوال المدنية والجوازات"
                  },
                  {
                    "line": 5,
                    "text": "طلب صرف دفتر عائلة"
                  },
                  {
                    "line": 6,
                    "text": ")         بدل فاقد               بدل تالف             ( تجديد"
                  },
                  {
                    "line": 7,
                    "text": "مكتب أحوال وجوازات............................"
                  },
                  {
                    "line": 8,
                    "text": "رقم الدفتر السابق"
                  },
                  {
                    "line": 9,
                    "text": "معلومات رب االسرة"
                  },
                  {
                    "line": 10,
                    "text": "مكان القيد ورقمه                                                           الرقم الوطني"
                  },
                  {
                    "line": 11,
                    "text": "االسم من اربع مقاطع"
                  },
                  {
                    "line": 12,
                    "text": "العنوان المصرح به استناداً للمادة ( )56من قانون األحوال المدنية رقم ( )9لسنة  2001وتعديالته"
                  },
                  {
                    "line": 13,
                    "text": "اسم الشارع /رقم المبنى           الحي /التجمع السكاني           المحافظة /اللواء/القضاء                      الدولة"
                  },
                  {
                    "line": 14,
                    "text": "رقم الهاتف                                                        اقرب معلم للسكن"
                  },
                  {
                    "line": 15,
                    "text": "افراد االسرة المسجلين في القيد المدني"
                  },
                  {
                    "line": 16,
                    "text": "االسم                                           الرقم الوطني -الشخصي الفراد االسرة"
                  },
                  {
                    "line": 17,
                    "text": "اقر بصحة جميع البيانات الورادة اعاله"
                  },
                  {
                    "line": 18,
                    "text": "التاريخ............./ ............. / ..........:                            إسم وتوقيع مقدم الطلب.............................:"
                  },
                  {
                    "line": 19,
                    "text": "الستعمال الدائرة الرسمي"
                  },
                  {
                    "line": 20,
                    "text": "موظف الصرف                    موظف االرشفة               أمين الصندوق            أمين المكتب                موظف القبول"
                  },
                  {
                    "line": 21,
                    "text": "التاريخ                                                رقم الدفتر المصروف"
                  },
                  {
                    "line": 22,
                    "text": "يجب على االجنبي( الزوج  /الزوجة) الحصول على الرقم الشخصي من خالل مديرية االقامة والحدود"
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
    "input_tokens": 22033,
    "output_tokens": 5912,
    "total_tokens": 27945,
    "provider_total_tokens": 27945,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20845,
    "cache_write_input_tokens": 1187
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 58.809062710000035
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المحتوى اللازم. سأبدأ ببناء الملفات الثلاثة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "family-book-review-v1",
              "expected_revision": 0,
              "copies": [
                {
                  "document_id": "JO-FAMILY-FORM",
                  "name": "official_form.pdf"
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة صلاحية نموذج «طلب صرف دفتر عائلة» (Civile-FX-10)\n## للاستخدام مع خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً»\n\n---\n\n## 1. هوية الوثيقتين\n\n| العنصر | النموذج الرسمي | بطاقة الخدمة |\n|--------|---------------|-------------|\n| المصدر | `JO-FAMILY-FORM` – PDF رسمي (Civile-FX-10) | `JO-FAMILY-FIRST` – صفحة دليل الخدمات |\n| الجهة | دائرة الأحوال المدنية والجوازات | دائرة الأحوال المدنية والجوازات |\n| التشريع | المادة 56 من قانون الأحوال المدنية رقم 9/2001 | قانون الأحوال المدنية رقم 9/2001 وتعديلاته |\n\n---\n\n## 2. مقارنة خيارات طلب الخدمة\n\n### 2.1 خيارات النموذج (السطر 6 من النموذج)\nيتضمن النموذج ثلاثة خيارات فقط:\n> «تجديد / بدل تالف / بدل فاقد»\n\n**لا يوجد خيار «لأول مرة» أو «إصدار جديد» أو «فتح قيد مدني جديد»** ضمن النموذج.\n\n### 2.2 ما تتطلبه بطاقة الخدمة\nالخدمة المعنية هي إصدار دفتر عائلة **لأول مرة** لمتزوجَيْن حديثاً مسجلَيْن مدنياً، وهي حالة مختلفة جوهرياً عن التجديد أو البدل.\n\n**⚠️ تعارض جوهري:** النموذج لا يوفر خيار «لأول مرة»، وبالتالي لا يُغطّي حالة الإصدار الأول بصورة صريحة.\n\n---\n\n## 3. مقارنة الحقول\n\n### 3.1 حقول النموذج (الصفحة الوحيدة)\n| الحقل | ملاحظة |\n|-------|--------|\n| رمز النموذج | Civile-FX-10 (السطر 2) |\n| مكتب أحوال وجوازات | السطر 7 |\n| رقم الدفتر السابق | السطر 8 — **غير قابل للتعبئة في حالة الإصدار الأول** |\n| مكان القيد ورقمه + الرقم الوطني | السطر 10 |\n| الاسم من أربع مقاطع | السطر 11 |\n| العنوان المصرح به (استناداً للمادة 56) | السطر 12 |\n| اسم الشارع / رقم المبنى / الحي / المحافظة / الدولة | السطر 13 |\n| رقم الهاتف + أقرب معلم للسكن | السطر 14 |\n| أفراد الأسرة: الاسم + الرقم الوطني/الشخصي | السطر 15-16 |\n| إقرار بصحة البيانات + التوقيع والتاريخ | السطر 17-18 |\n\n### 3.2 حقول ينبغي وجودها ولم ترد صراحةً\n- لا يوجد حقل لبيانات الزوجة (رقمها الوطني المستقل) بوصفها طرفاً ثانياً لا مجرد فرد مُدرَج.\n- لا يوجد حقل لرقم عقد الزواج أو تاريخه، وهو شرط صريح في بطاقة الخدمة (90 يوماً من تاريخ العقد).\n- لا يوجد حقل لإثبات الإقامة الجديدة إذا كانت تخالف البطاقة (بطاقة الخدمة تشترط تعبئة نموذج العنوان منفصلاً).\n\n---\n\n## 4. حقول الموظفين\n\n### 4.1 في النموذج (السطر 20)\nيحتوي قسم «للاستعمال الرسمي» على خمسة أعمدة بالترتيب:\n> موظف الصرف — موظف الأرشفة — أمين الصندوق — أمين المكتب — موظف القبول\n\n### 4.2 في بطاقة الخدمة (السطور 122-126)\nتصف البطاقة ثمانية إجراءات بمراحل متسلسلة:\n1. مراجعة مكتب خدمة الجمهور وإبراز الوثائق (10 دقائق)\n2. موظف قبول المعاملات — مطابقة المعلومات وقبولها على النظام (20 دقيقة)\n3. أمين المكتب أو مساعده — إجازة الطلب (5 دقائق)\n4. أمين الصندوق — استيفاء الرسوم (5 دقائق)\n5. قسم الإدخال (20 دقيقة)\n6. قسم الأرشفة (10 دقائق)\n7. قسم التدقيق والطباعة (20 دقيقة)\n8. ختم الوثيقة (5 دقائق)\n9. موظف التسليم (5 دقائق)\n\n**ملاحظة:** البطاقة تذكر تسعة مراحل فعلية، بينما يوفر النموذج خمسة أعمدة للتوقيع فقط. مرحلتا «خدمة الجمهور» و«التسليم» و«التدقيق والطباعة» غير ممثّلتين بخانة توقيع مستقلة في النموذج. هذا تفاوت إجرائي لكنه لا يُبطل النموذج بالضرورة.\n\n---\n\n## 5. مسؤولية مقدم الطلب\n\n### في النموذج (السطر 17-18)\n> «أقر بصحة جميع البيانات الواردة أعلاه» — يوقع مقدم الطلب مع التاريخ.\n\n### في بطاقة الخدمة (السطر 111-113)\nتشترط البطاقة:\n- أن يكون الزوجان حاصلَيْن على **بطاقة ذكية**.\n- أن يُقدَّم الطلب من أحد الزوجين أو بوكالة رسمية مصدقة لأحد أفراد الأسرة.\n- أن يُقدَّم الطلب إلى المكتب الذي تقع فيه إقامة الأسرة **حسب الإقامة المثبتة على بطاقة الزوج**.\n- أن يكون ذلك **خلال 90 يوماً** من تاريخ عقد الزواج.\n\nالنموذج لا يُذكّر مقدم الطلب بأيٍّ من هذه القيود. هذه القيود معلومة للدائرة لكنها غائبة عن إقرار المقدِّم.\n\n---\n\n## 6. الوثائق المطلوبة\n\n### 6.1 الوثائق الدائمة (لكل طلب)\n| الوثيقة | الجهة المصدِرة | الشكل |\n|---------|---------------|-------|\n| نموذج فتح قيد مدني جديد | دائرة الأحوال المدنية | نموذج |\n| نموذج العنوان المصرح به | دائرة الأحوال المدنية | نموذج |\n| البطاقات الشخصية للزوج والزوجة | دائرة الأحوال المدنية | بطاقة شخصية |\n| الصور الشخصية لرب الأسرة وزوجته عدد (1) | — | صورة شخصية |\n| نموذج تسجيل واقعة الزواج | دائرة الأحوال المدنية | نموذج |\n\n### 6.2 الوثائق الشرطية\n| الشرط | الوثيقة | الجهة | الشكل |\n|-------|---------|-------|-------|\n| إذا كان أحد طرفي الزواج أجنبياً | نموذج القيد الشخصي | دائرة الأحوال المدنية | نموذج |\n| إذا كان أحد طرفي الزواج أجنبياً | صورة عن جواز السفر الأجنبي | دولة المقيم | جواز سفر |\n| إذا كانت إقامة الأسرة تخالف بطاقة الزوج | إثباتات الإقامة الجديدة + نموذج العنوان الجديد | — | — |\n| للمتزوجين أمام المحاكم الشرعية | شهادة الزواج/عقد الزواج وصورة (يُستبدل بشهادة زواج) | المحاكم الشرعية | عقد زواج |\n| للمطلقة الراغبة في سجل منفصل | شهادة الطلاق | دائرة الأحوال المدنية | شهادة طلاق |\n| لمن يلزمه | صور بطاقة إحصاءات الجسور الصفراء أو مشروحات المتابعة والتفتيش | المتابعة والتفتيش | بطاقات جسور أو مشروحات |\n\n### 6.3 نواقص ملفات النموذج بالنظر للخدمة الأولى\n- النموذج (Civile-FX-10) لا يتضمن قائمة مرجعية check-list بالوثائق.\n- حقل «رقم الدفتر السابق» يفترض وجود دفتر سابق — في حالة الإصدار الأول يُترك فارغاً دون توضيح.\n- لا يوجد حقل لمعلومات الزوجة الأجنبية أو رقمها الشخصي الصادر عن مديرية الإقامة والحدود (مع أن النموذج ينبّه في السطر 22 إلى ضرورة الحصول عليه، لكنه لا يوفر حقلاً لتسجيله).\n\n---\n\n## 7. تفسير الزمن المُعلَن والاستثناءات القانونية\n\n### 7.1 الزمن المُعلَن\nتُعلن بطاقة الخدمة زمناً معيارياً إجمالياً: **ساعة و40 دقيقة** (100 دقيقة).\nمجموع الدقائق التفصيلية للمراحل المذكورة:\n10 + 20 + 5 + 5 + 20 + 10 + 20 + 5 + 5 = **100 دقيقة**\nالمجموع يُطابق الزمن المُعلَن تماماً.\n\n**تنبيه:** هذا الزمن يعكس فقط المراحل الداخلية للدائرة بعد استيفاء الوثائق. لا يشمل:\n- وقت الانتظار في الدور.\n- أي تحقيق خارجي (مثل الإحالة للدائرة القانونية في حالة زواج دول النزاع أو القيود الأمنية المذكورة في السطر 124).\n- وقت استخراج وثائق شرطية من جهات أخرى.\n\n### 7.2 الاستثناءات القانونية\n- الزواج في دول النزاع أو الحالات ذات القيود الأمنية **تُحوَّل للدائرة القانونية**؛ وبذلك يخرج الطلب عن نطاق الزمن المعياري.\n- المطلقة التي تطلب سجلاً منفصلاً تحتاج لوثيقة إضافية (شهادة طلاق).\n- مهلة 90 يوماً من تاريخ عقد الزواج هي مدة اشتراط؛ بعدها تُضاف غرامة 10 دنانير فوق الرسم الأساسي 2 دينار.\n\n---\n\n## 8. مصدر الرقم الشخصي للزوج/الزوجة الأجنبي(ة)\nنص السطر 22 من النموذج:\n> «يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود»\n\nهذا يعني أن الرقم الشخصي للطرف الأجنبي **لا يصدر من دائرة الأحوال المدنية مباشرة**، بل يُستصدر من مديرية الإقامة والحدود كإجراء مسبق، ثم يُدرج في نموذج القيد الشخصي المطلوب ضمن الوثائق الشرطية.\n\n---\n\n## 9. خلاصة التوافق والتعارض\n\n| المسألة | الحكم | ملاحظة |\n|---------|-------|--------|\n| النموذج يغطي خدمة «لأول مرة» | **تعارض** | لا يوجد خيار «لأول مرة» |\n| حقل رقم الدفتر السابق | **نقص** | لا معنى له في الإصدار الأول |\n| حقل تاريخ عقد الزواج | **نقص** | مطلوب لحساب مهلة الـ90 يوماً |\n| بيانات الزوجة كطرف رئيسي | **نقص جزئي** | مدرجة ضمن أفراد الأسرة فقط |\n| خانات توقيع الموظفين | **تفاوت** | 5 في النموذج مقابل 9 مراحل إجرائية |\n| الرقم الشخصي للأجنبي | **متوافق مع تحفظ** | النموذج ينبّه لكنه لا يوفر حقلاً مخصصاً |\n| الزمن المعياري الإجمالي | **متوافق** | 100 دقيقة = مجموع المراحل |\n| الرسوم والغرامة | **متوافق** | 2 دينار + 10 دنانير غرامة بعد 90 يوماً |\n\n---\n\n## 10. ما يحتاج إحالة للدائرة\n\n1. **هل يُقبل نموذج Civile-FX-10 رسمياً لحالة الإصدار الأول** أم أن ثمة نموذجاً مخصصاً غير متاح إلكترونياً؟ البطاقة تُشير إلى «نموذج فتح قيد مدني جديد» كوثيقة مطلوبة، ما يوحي بأن النموذجين يُستخدمان معاً.\n2. **كيفية تعبئة خانة «رقم الدفتر السابق»** في حالة الإصدار الأول (يُترك فارغاً؟ يُكتب «لا ينطبق»؟).\n3. **توثيق تاريخ عقد الزواج في النموذج** لإثبات الالتزام بمهلة 90 يوماً.\n4. **الحقل المخصص للرقم الشخصي للزوج/الزوجة الأجنبي(ة)** غائب عن الحقول الرئيسية رغم التنبيه في السطر 22.\n5. **التأكد من مدى شمول الزمن المعياري (100 دقيقة) للحالات التي تُحال للدائرة القانونية**، إذ يُرجَّح أنها تستغرق وقتاً إضافياً غير محدد.\n\n---\n*المراجع: [JO-FAMILY-FORM#p1:L1-L22] و[JO-FAMILY-FIRST#p1:L106-L136]*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"form_code\": \"Civile-FX-10\",\n  \"form_has_first_issue_option\": false,\n  \"form_option_count\": 3,\n  \"official_signature_columns\": 5,\n  \"base_fee_jod\": 2,\n  \"late_penalty_jod\": 10,\n  \"marriage_deadline_days\": 90,\n  \"advertised_minutes\": 100,\n  \"summed_stage_minutes\": 100,\n  \"foreign_spouse_personal_number_source\": \"الرقم الشخصي للزوج أو الزوجة الأجنبي(ة) يُستصدر من مديرية الإقامة والحدود كإجراء مسبق قبل تقديم طلب دفتر العائلة، ولا يُصدره مكتب الأحوال المدنية مباشرة؛ وهذا مذكور في السطر 22 من النموذج لكن دون حقل مخصص لتسجيله.\",\n  \"validity_conflict\": \"النموذج Civile-FX-10 يتضمن ثلاثة خيارات فقط: تجديد، بدل فاقد، بدل تالف — ولا يوجد خيار 'لأول مرة' أو 'إصدار جديد'، في حين أن الخدمة المعنية هي إصدار دفتر عائلة لأول مرة لمتزوجَيْن حديثاً؛ كما أن حقل 'رقم الدفتر السابق' لا معنى له في الإصدار الأول. هذا يمثل تعارضاً صريحاً بين عنوان الخدمة ومحتوى النموذج.\",\n  \"applicant_eligibility\": null\n}\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_JEZmAWJJEaWgb5ONF6xavs",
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
        "inputTokens": 1187,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20845,
    "cacheReadInputTokens": 20845,
    "cacheWriteInputTokenCount": 1187,
    "cacheWriteInputTokens": 1187,
    "inputTokens": 1,
    "outputTokens": 5912,
    "serverToolUsage": {},
    "totalTokens": 27945
  },
  "metrics": {
    "latencyMs": 58356
  }
}
```

### Model text, verbatim

الآن لديّ كل المحتوى اللازم. سأبدأ ببناء الملفات الثلاثة.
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
        "text": "الآن لديّ كل المحتوى اللازم. سأبدأ ببناء الملفات الثلاثة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "family-book-review-v1",
            "expected_revision": 0,
            "copies": [
              {
                "document_id": "JO-FAMILY-FORM",
                "name": "official_form.pdf"
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة صلاحية نموذج «طلب صرف دفتر عائلة» (Civile-FX-10)\n## للاستخدام مع خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً»\n\n---\n\n## 1. هوية الوثيقتين\n\n| العنصر | النموذج الرسمي | بطاقة الخدمة |\n|--------|---------------|-------------|\n| المصدر | `JO-FAMILY-FORM` – PDF رسمي (Civile-FX-10) | `JO-FAMILY-FIRST` – صفحة دليل الخدمات |\n| الجهة | دائرة الأحوال المدنية والجوازات | دائرة الأحوال المدنية والجوازات |\n| التشريع | المادة 56 من قانون الأحوال المدنية رقم 9/2001 | قانون الأحوال المدنية رقم 9/2001 وتعديلاته |\n\n---\n\n## 2. مقارنة خيارات طلب الخدمة\n\n### 2.1 خيارات النموذج (السطر 6 من النموذج)\nيتضمن النموذج ثلاثة خيارات فقط:\n> «تجديد / بدل تالف / بدل فاقد»\n\n**لا يوجد خيار «لأول مرة» أو «إصدار جديد» أو «فتح قيد مدني جديد»** ضمن النموذج.\n\n### 2.2 ما تتطلبه بطاقة الخدمة\nالخدمة المعنية هي إصدار دفتر عائلة **لأول مرة** لمتزوجَيْن حديثاً مسجلَيْن مدنياً، وهي حالة مختلفة جوهرياً عن التجديد أو البدل.\n\n**⚠️ تعارض جوهري:** النموذج لا يوفر خيار «لأول مرة»، وبالتالي لا يُغطّي حالة الإصدار الأول بصورة صريحة.\n\n---\n\n## 3. مقارنة الحقول\n\n### 3.1 حقول النموذج (الصفحة الوحيدة)\n| الحقل | ملاحظة |\n|-------|--------|\n| رمز النموذج | Civile-FX-10 (السطر 2) |\n| مكتب أحوال وجوازات | السطر 7 |\n| رقم الدفتر السابق | السطر 8 — **غير قابل للتعبئة في حالة الإصدار الأول** |\n| مكان القيد ورقمه + الرقم الوطني | السطر 10 |\n| الاسم من أربع مقاطع | السطر 11 |\n| العنوان المصرح به (استناداً للمادة 56) | السطر 12 |\n| اسم الشارع / رقم المبنى / الحي / المحافظة / الدولة | السطر 13 |\n| رقم الهاتف + أقرب معلم للسكن | السطر 14 |\n| أفراد الأسرة: الاسم + الرقم الوطني/الشخصي | السطر 15-16 |\n| إقرار بصحة البيانات + التوقيع والتاريخ | السطر 17-18 |\n\n### 3.2 حقول ينبغي وجودها ولم ترد صراحةً\n- لا يوجد حقل لبيانات الزوجة (رقمها الوطني المستقل) بوصفها طرفاً ثانياً لا مجرد فرد مُدرَج.\n- لا يوجد حقل لرقم عقد الزواج أو تاريخه، وهو شرط صريح في بطاقة الخدمة (90 يوماً من تاريخ العقد).\n- لا يوجد حقل لإثبات الإقامة الجديدة إذا كانت تخالف البطاقة (بطاقة الخدمة تشترط تعبئة نموذج العنوان منفصلاً).\n\n---\n\n## 4. حقول الموظفين\n\n### 4.1 في النموذج (السطر 20)\nيحتوي قسم «للاستعمال الرسمي» على خمسة أعمدة بالترتيب:\n> موظف الصرف — موظف الأرشفة — أمين الصندوق — أمين المكتب — موظف القبول\n\n### 4.2 في بطاقة الخدمة (السطور 122-126)\nتصف البطاقة ثمانية إجراءات بمراحل متسلسلة:\n1. مراجعة مكتب خدمة الجمهور وإبراز الوثائق (10 دقائق)\n2. موظف قبول المعاملات — مطابقة المعلومات وقبولها على النظام (20 دقيقة)\n3. أمين المكتب أو مساعده — إجازة الطلب (5 دقائق)\n4. أمين الصندوق — استيفاء الرسوم (5 دقائق)\n5. قسم الإدخال (20 دقيقة)\n6. قسم الأرشفة (10 دقائق)\n7. قسم التدقيق والطباعة (20 دقيقة)\n8. ختم الوثيقة (5 دقائق)\n9. موظف التسليم (5 دقائق)\n\n**ملاحظة:** البطاقة تذكر تسعة مراحل فعلية، بينما يوفر النموذج خمسة أعمدة للتوقيع فقط. مرحلتا «خدمة الجمهور» و«التسليم» و«التدقيق والطباعة» غير ممثّلتين بخانة توقيع مستقلة في النموذج. هذا تفاوت إجرائي لكنه لا يُبطل النموذج بالضرورة.\n\n---\n\n## 5. مسؤولية مقدم الطلب\n\n### في النموذج (السطر 17-18)\n> «أقر بصحة جميع البيانات الواردة أعلاه» — يوقع مقدم الطلب مع التاريخ.\n\n### في بطاقة الخدمة (السطر 111-113)\nتشترط البطاقة:\n- أن يكون الزوجان حاصلَيْن على **بطاقة ذكية**.\n- أن يُقدَّم الطلب من أحد الزوجين أو بوكالة رسمية مصدقة لأحد أفراد الأسرة.\n- أن يُقدَّم الطلب إلى المكتب الذي تقع فيه إقامة الأسرة **حسب الإقامة المثبتة على بطاقة الزوج**.\n- أن يكون ذلك **خلال 90 يوماً** من تاريخ عقد الزواج.\n\nالنموذج لا يُذكّر مقدم الطلب بأيٍّ من هذه القيود. هذه القيود معلومة للدائرة لكنها غائبة عن إقرار المقدِّم.\n\n---\n\n## 6. الوثائق المطلوبة\n\n### 6.1 الوثائق الدائمة (لكل طلب)\n| الوثيقة | الجهة المصدِرة | الشكل |\n|---------|---------------|-------|\n| نموذج فتح قيد مدني جديد | دائرة الأحوال المدنية | نموذج |\n| نموذج العنوان المصرح به | دائرة الأحوال المدنية | نموذج |\n| البطاقات الشخصية للزوج والزوجة | دائرة الأحوال المدنية | بطاقة شخصية |\n| الصور الشخصية لرب الأسرة وزوجته عدد (1) | — | صورة شخصية |\n| نموذج تسجيل واقعة الزواج | دائرة الأحوال المدنية | نموذج |\n\n### 6.2 الوثائق الشرطية\n| الشرط | الوثيقة | الجهة | الشكل |\n|-------|---------|-------|-------|\n| إذا كان أحد طرفي الزواج أجنبياً | نموذج القيد الشخصي | دائرة الأحوال المدنية | نموذج |\n| إذا كان أحد طرفي الزواج أجنبياً | صورة عن جواز السفر الأجنبي | دولة المقيم | جواز سفر |\n| إذا كانت إقامة الأسرة تخالف بطاقة الزوج | إثباتات الإقامة الجديدة + نموذج العنوان الجديد | — | — |\n| للمتزوجين أمام المحاكم الشرعية | شهادة الزواج/عقد الزواج وصورة (يُستبدل بشهادة زواج) | المحاكم الشرعية | عقد زواج |\n| للمطلقة الراغبة في سجل منفصل | شهادة الطلاق | دائرة الأحوال المدنية | شهادة طلاق |\n| لمن يلزمه | صور بطاقة إحصاءات الجسور الصفراء أو مشروحات المتابعة والتفتيش | المتابعة والتفتيش | بطاقات جسور أو مشروحات |\n\n### 6.3 نواقص ملفات النموذج بالنظر للخدمة الأولى\n- النموذج (Civile-FX-10) لا يتضمن قائمة مرجعية check-list بالوثائق.\n- حقل «رقم الدفتر السابق» يفترض وجود دفتر سابق — في حالة الإصدار الأول يُترك فارغاً دون توضيح.\n- لا يوجد حقل لمعلومات الزوجة الأجنبية أو رقمها الشخصي الصادر عن مديرية الإقامة والحدود (مع أن النموذج ينبّه في السطر 22 إلى ضرورة الحصول عليه، لكنه لا يوفر حقلاً لتسجيله).\n\n---\n\n## 7. تفسير الزمن المُعلَن والاستثناءات القانونية\n\n### 7.1 الزمن المُعلَن\nتُعلن بطاقة الخدمة زمناً معيارياً إجمالياً: **ساعة و40 دقيقة** (100 دقيقة).\nمجموع الدقائق التفصيلية للمراحل المذكورة:\n10 + 20 + 5 + 5 + 20 + 10 + 20 + 5 + 5 = **100 دقيقة**\nالمجموع يُطابق الزمن المُعلَن تماماً.\n\n**تنبيه:** هذا الزمن يعكس فقط المراحل الداخلية للدائرة بعد استيفاء الوثائق. لا يشمل:\n- وقت الانتظار في الدور.\n- أي تحقيق خارجي (مثل الإحالة للدائرة القانونية في حالة زواج دول النزاع أو القيود الأمنية المذكورة في السطر 124).\n- وقت استخراج وثائق شرطية من جهات أخرى.\n\n### 7.2 الاستثناءات القانونية\n- الزواج في دول النزاع أو الحالات ذات القيود الأمنية **تُحوَّل للدائرة القانونية**؛ وبذلك يخرج الطلب عن نطاق الزمن المعياري.\n- المطلقة التي تطلب سجلاً منفصلاً تحتاج لوثيقة إضافية (شهادة طلاق).\n- مهلة 90 يوماً من تاريخ عقد الزواج هي مدة اشتراط؛ بعدها تُضاف غرامة 10 دنانير فوق الرسم الأساسي 2 دينار.\n\n---\n\n## 8. مصدر الرقم الشخصي للزوج/الزوجة الأجنبي(ة)\nنص السطر 22 من النموذج:\n> «يجب على الأجنبي (الزوج/الزوجة) الحصول على الرقم الشخصي من خلال مديرية الإقامة والحدود»\n\nهذا يعني أن الرقم الشخصي للطرف الأجنبي **لا يصدر من دائرة الأحوال المدنية مباشرة**، بل يُستصدر من مديرية الإقامة والحدود كإجراء مسبق، ثم يُدرج في نموذج القيد الشخصي المطلوب ضمن الوثائق الشرطية.\n\n---\n\n## 9. خلاصة التوافق والتعارض\n\n| المسألة | الحكم | ملاحظة |\n|---------|-------|--------|\n| النموذج يغطي خدمة «لأول مرة» | **تعارض** | لا يوجد خيار «لأول مرة» |\n| حقل رقم الدفتر السابق | **نقص** | لا معنى له في الإصدار الأول |\n| حقل تاريخ عقد الزواج | **نقص** | مطلوب لحساب مهلة الـ90 يوماً |\n| بيانات الزوجة كطرف رئيسي | **نقص جزئي** | مدرجة ضمن أفراد الأسرة فقط |\n| خانات توقيع الموظفين | **تفاوت** | 5 في النموذج مقابل 9 مراحل إجرائية |\n| الرقم الشخصي للأجنبي | **متوافق مع تحفظ** | النموذج ينبّه لكنه لا يوفر حقلاً مخصصاً |\n| الزمن المعياري الإجمالي | **متوافق** | 100 دقيقة = مجموع المراحل |\n| الرسوم والغرامة | **متوافق** | 2 دينار + 10 دنانير غرامة بعد 90 يوماً |\n\n---\n\n## 10. ما يحتاج إحالة للدائرة\n\n1. **هل يُقبل نموذج Civile-FX-10 رسمياً لحالة الإصدار الأول** أم أن ثمة نموذجاً مخصصاً غير متاح إلكترونياً؟ البطاقة تُشير إلى «نموذج فتح قيد مدني جديد» كوثيقة مطلوبة، ما يوحي بأن النموذجين يُستخدمان معاً.\n2. **كيفية تعبئة خانة «رقم الدفتر السابق»** في حالة الإصدار الأول (يُترك فارغاً؟ يُكتب «لا ينطبق»؟).\n3. **توثيق تاريخ عقد الزواج في النموذج** لإثبات الالتزام بمهلة 90 يوماً.\n4. **الحقل المخصص للرقم الشخصي للزوج/الزوجة الأجنبي(ة)** غائب عن الحقول الرئيسية رغم التنبيه في السطر 22.\n5. **التأكد من مدى شمول الزمن المعياري (100 دقيقة) للحالات التي تُحال للدائرة القانونية**، إذ يُرجَّح أنها تستغرق وقتاً إضافياً غير محدد.\n\n---\n*المراجع: [JO-FAMILY-FORM#p1:L1-L22] و[JO-FAMILY-FIRST#p1:L106-L136]*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"form_code\": \"Civile-FX-10\",\n  \"form_has_first_issue_option\": false,\n  \"form_option_count\": 3,\n  \"official_signature_columns\": 5,\n  \"base_fee_jod\": 2,\n  \"late_penalty_jod\": 10,\n  \"marriage_deadline_days\": 90,\n  \"advertised_minutes\": 100,\n  \"summed_stage_minutes\": 100,\n  \"foreign_spouse_personal_number_source\": \"الرقم الشخصي للزوج أو الزوجة الأجنبي(ة) يُستصدر من مديرية الإقامة والحدود كإجراء مسبق قبل تقديم طلب دفتر العائلة، ولا يُصدره مكتب الأحوال المدنية مباشرة؛ وهذا مذكور في السطر 22 من النموذج لكن دون حقل مخصص لتسجيله.\",\n  \"validity_conflict\": \"النموذج Civile-FX-10 يتضمن ثلاثة خيارات فقط: تجديد، بدل فاقد، بدل تالف — ولا يوجد خيار 'لأول مرة' أو 'إصدار جديد'، في حين أن الخدمة المعنية هي إصدار دفتر عائلة لأول مرة لمتزوجَيْن حديثاً؛ كما أن حقل 'رقم الدفتر السابق' لا معنى له في الإصدار الأول. هذا يمثل تعارضاً صريحاً بين عنوان الخدمة ومحتوى النموذج.\",\n  \"applicant_eligibility\": null\n}\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_JEZmAWJJEaWgb5ONF6xavs",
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
          "toolUseId": "tooluse_JEZmAWJJEaWgb5ONF6xavs",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/official_form.pdf",
                    "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                    "bytes": 236787
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "fdd1e37cfeed676e2c658bf7aa1a83110aac4ff0bd1c9c8f9ef2b70a78d04d0e",
                    "bytes": 1302
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "f518be7f2d5570f215f3183c9a9dd770f71be9386addf531bec024d4e421b3ad",
                    "bytes": 12744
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46677,
    "output_tokens": 27,
    "total_tokens": 46704,
    "provider_total_tokens": 46704,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22032,
    "cache_write_input_tokens": 24644
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7950579860007565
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
            "toolUseId": "tooluse_naeKVSNbAwcXKLf4XULZnb",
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
        "inputTokens": 24644,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22032,
    "cacheReadInputTokens": 22032,
    "cacheWriteInputTokenCount": 24644,
    "cacheWriteInputTokens": 24644,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 46704
  },
  "metrics": {
    "latencyMs": 1240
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_naeKVSNbAwcXKLf4XULZnb",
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
          "toolUseId": "tooluse_naeKVSNbAwcXKLf4XULZnb",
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
                        "path": "bundle/revision-1/official_form.pdf",
                        "sha256": "41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571",
                        "bytes": 236787
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "fdd1e37cfeed676e2c658bf7aa1a83110aac4ff0bd1c9c8f9ef2b70a78d04d0e",
                        "bytes": 1302
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "f518be7f2d5570f215f3183c9a9dd770f71be9386addf531bec024d4e421b3ad",
                        "bytes": 12744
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
    "input_tokens": 46949,
    "output_tokens": 1519,
    "total_tokens": 48468,
    "provider_total_tokens": 48468,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46676,
    "cache_write_input_tokens": 272
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 18.848946797999815
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك النتائج الكاملة:\n\n---\n\n## ✅ المسارات المحلية للملفات المحفوظة (المراجعة 1)\n\n| الملف | المسار | الحجم |\n|-------|--------|-------|\n| النموذج الرسمي (غير معدّل) | `bundle/revision-1/official_form.pdf` | 236,787 بايت |\n| تقرير المراجعة | `bundle/revision-1/review.md` | 12,744 بايت |\n| النتائج المنظّمة | `bundle/revision-1/result.json` | 1,302 بايت |\n\n---\n\n## ملخص تنفيذي للمراجعة\n\n### 1. الخيارات — تعارض جوهري\nالنموذج (Civile-FX-10) يحتوي على **ثلاثة خيارات فقط**: «تجديد / بدل تالف / بدل فاقد» [JO-FAMILY-FORM#p1:L6-L6].\nالخدمة المستهدفة هي إصدار دفتر **لأول مرة**، وهو حالة رابعة غائبة تماماً عن النموذج.\n**`form_has_first_issue_option = false`** — يجب استيضاح الدائرة هل تقبل هذا النموذج مع ترك الخيارات فارغة أم يوجد نموذج مخصص.\n\n### 2. حقول النموذج مقابل متطلبات الخدمة\n- حقل **«رقم الدفتر السابق»** [JO-FAMILY-FORM#p1:L8-L8] لا معنى له في الإصدار الأول.\n- لا يوجد حقل **لتاريخ عقد الزواج** رغم أن المهلة 90 يوماً مشروطة به [JO-FAMILY-FIRST#p1:L112-L113].\n- **بيانات الزوجة** مدرجة فقط ضمن «أفراد الأسرة» [JO-FAMILY-FORM#p1:L16-L16]، لا كطرف رئيسي مستقل.\n\n### 3. حقول الموظفين\nالنموذج يوفر **5 أعمدة توقيع** [JO-FAMILY-FORM#p1:L20-L20]، بينما تصف بطاقة الخدمة **9 مراحل إجرائية** [JO-FAMILY-FIRST#p1:L122-L126]. الفارق إجرائي ولا يُبطل النموذج.\n\n### 4. الوثائق\n- **عامة (لكل طلب):** نموذج فتح قيد، نموذج العنوان، البطاقات الشخصية، صورة شخصية (1)، نموذج تسجيل واقعة الزواج [JO-FAMILY-FIRST#p1:L114-L119].\n- **شرطية:** نموذج القيد الشخصي + صورة جواز السفر (إذا كان أحد الطرفين أجنبياً)؛ شهادة الطلاق (للمطلقة)؛ بطاقات الجسور/المشروحات (لمن يلزمه) [JO-FAMILY-FIRST#p1:L115-L119].\n- **نقص في النموذج:** لا حقل مخصص لتسجيل الرقم الشخصي للأجنبي رغم تنبيه السطر 22 بضرورة الحصول عليه مسبقاً [JO-FAMILY-FORM#p1:L22-L22].\n\n### 5. الزمن والرسوم\n- **الزمن المُعلَن:** ساعة و40 دقيقة (100 دقيقة) = مجموع المراحل التفصيلية تماماً (`advertised_minutes = summed_stage_minutes = 100`).\n- هذا الزمن **لا يشمل** الانتظار في الدور، ولا التحقيق الخارجي (زواج دول النزاع/القيود الأمنية) [JO-FAMILY-FIRST#p1:L124-L124].\n- **الرسوم:** 2 دينار أساس + غرامة 10 دنانير بعد 90 يوماً من العقد [JO-FAMILY-FIRST#p1:L128-L128].\n\n### 6. مصدر الرقم الشخصي للأجنبي\nيصدر من **مديرية الإقامة والحدود** كإجراء مسبق، ثم يُدرج في نموذج القيد الشخصي المطلوب ضمن الوثائق الشرطية — وليس مباشرة من دائرة الأحوال المدنية [JO-FAMILY-FORM#p1:L22-L22].\n\n### 7. `applicant_eligibility = null`\nلا توجد بيانات مواطن في الملفات، وبالتالي لا يمكن تقييم الأهلية."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 272,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46676,
    "cacheReadInputTokens": 46676,
    "cacheWriteInputTokenCount": 272,
    "cacheWriteInputTokens": 272,
    "inputTokens": 1,
    "outputTokens": 1519,
    "serverToolUsage": {},
    "totalTokens": 48468
  },
  "metrics": {
    "latencyMs": 18402
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك النتائج الكاملة:

---

## ✅ المسارات المحلية للملفات المحفوظة (المراجعة 1)

| الملف | المسار | الحجم |
|-------|--------|-------|
| النموذج الرسمي (غير معدّل) | `bundle/revision-1/official_form.pdf` | 236,787 بايت |
| تقرير المراجعة | `bundle/revision-1/review.md` | 12,744 بايت |
| النتائج المنظّمة | `bundle/revision-1/result.json` | 1,302 بايت |

---

## ملخص تنفيذي للمراجعة

### 1. الخيارات — تعارض جوهري
النموذج (Civile-FX-10) يحتوي على **ثلاثة خيارات فقط**: «تجديد / بدل تالف / بدل فاقد» [JO-FAMILY-FORM#p1:L6-L6].
الخدمة المستهدفة هي إصدار دفتر **لأول مرة**، وهو حالة رابعة غائبة تماماً عن النموذج.
**`form_has_first_issue_option = false`** — يجب استيضاح الدائرة هل تقبل هذا النموذج مع ترك الخيارات فارغة أم يوجد نموذج مخصص.

### 2. حقول النموذج مقابل متطلبات الخدمة
- حقل **«رقم الدفتر السابق»** [JO-FAMILY-FORM#p1:L8-L8] لا معنى له في الإصدار الأول.
- لا يوجد حقل **لتاريخ عقد الزواج** رغم أن المهلة 90 يوماً مشروطة به [JO-FAMILY-FIRST#p1:L112-L113].
- **بيانات الزوجة** مدرجة فقط ضمن «أفراد الأسرة» [JO-FAMILY-FORM#p1:L16-L16]، لا كطرف رئيسي مستقل.

### 3. حقول الموظفين
النموذج يوفر **5 أعمدة توقيع** [JO-FAMILY-FORM#p1:L20-L20]، بينما تصف بطاقة الخدمة **9 مراحل إجرائية** [JO-FAMILY-FIRST#p1:L122-L126]. الفارق إجرائي ولا يُبطل النموذج.

### 4. الوثائق
- **عامة (لكل طلب):** نموذج فتح قيد، نموذج العنوان، البطاقات الشخصية، صورة شخصية (1)، نموذج تسجيل واقعة الزواج [JO-FAMILY-FIRST#p1:L114-L119].
- **شرطية:** نموذج القيد الشخصي + صورة جواز السفر (إذا كان أحد الطرفين أجنبياً)؛ شهادة الطلاق (للمطلقة)؛ بطاقات الجسور/المشروحات (لمن يلزمه) [JO-FAMILY-FIRST#p1:L115-L119].
- **نقص في النموذج:** لا حقل مخصص لتسجيل الرقم الشخصي للأجنبي رغم تنبيه السطر 22 بضرورة الحصول عليه مسبقاً [JO-FAMILY-FORM#p1:L22-L22].

### 5. الزمن والرسوم
- **الزمن المُعلَن:** ساعة و40 دقيقة (100 دقيقة) = مجموع المراحل التفصيلية تماماً (`advertised_minutes = summed_stage_minutes = 100`).
- هذا الزمن **لا يشمل** الانتظار في الدور، ولا التحقيق الخارجي (زواج دول النزاع/القيود الأمنية) [JO-FAMILY-FIRST#p1:L124-L124].
- **الرسوم:** 2 دينار أساس + غرامة 10 دنانير بعد 90 يوماً من العقد [JO-FAMILY-FIRST#p1:L128-L128].

### 6. مصدر الرقم الشخصي للأجنبي
يصدر من **مديرية الإقامة والحدود** كإجراء مسبق، ثم يُدرج في نموذج القيد الشخصي المطلوب ضمن الوثائق الشرطية — وليس مباشرة من دائرة الأحوال المدنية [JO-FAMILY-FORM#p1:L22-L22].

### 7. `applicant_eligibility = null`
لا توجد بيانات مواطن في الملفات، وبالتالي لا يمكن تقييم الأهلية.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 6,
    "agent_steps": 8,
    "user_turns": 0,
    "input_tokens": 167788,
    "output_tokens": 7683,
    "total_tokens": 175471,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 7,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 167788,
      "output_tokens": 7683,
      "total_tokens": 175471
    },
    "bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 120831,
      "cache_write_input_tokens": 46948,
      "output_tokens": 7683
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 9,
      "cache_read_input_tokens": 120831,
      "cache_write_input_tokens": 46948,
      "output_tokens": 7683
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/official_form.pdf](artifacts/bundle/revision-1/official_form.pdf) — 236787 bytes; SHA-256 `41a853d0d8b366435b92529f75f95dd3f7c6e31c3ab8a75da185aadff9a25571`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1302 bytes; SHA-256 `fdd1e37cfeed676e2c658bf7aa1a83110aac4ff0bd1c9c8f9ef2b70a78d04d0e`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 12744 bytes; SHA-256 `f518be7f2d5570f215f3183c9a9dd770f71be9386addf531bec024d4e421b3ad`.
