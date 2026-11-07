# Exact Bedrock Converse walkthrough — GOV-TA-AE-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-012-ar",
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
    "conditions_sha256": "e31102e408935e7cf052d2533dbf26a1ab590b477864e8e0b63dca20657d907d",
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
        "text": "أعد دليلاً لاختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة بالإمارات. قارن تعديل بيانات الفاتورة والإشعار الدائن، وإثبات التصدير البديل، وتمديد التصدير، مع تعديل الفترة الضريبية والإعفاء من الغرامات وطلب الاسترداد. اشرح الأهلية والتمثيل والمستندات والتمييز بين استلام الطلب والموافقة وشروط استمرار القرار. احفظ guide.md، وresult.json بمفاتيح original_export_window_days,draft_reminder_workdays,draft_close_workdays,additional_info_workdays,export_extension_response_workdays,other_response_workdays (أعداد)، period_change_uses_exception,penalty_waiver_in_scope,refund_in_scope (منطقيات)، export_evidence_change_date (YYYY-MM-DD)، personal_approval (null بلا قرار). فسّر بداية كل مدة ونوع أيامها وأثر طلب معلومات جديدة، ولا تضف تاريخ استحقاق فعلي بلا تاريخ بدء. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 8609,
    "output_tokens": 28,
    "total_tokens": 8637,
    "provider_total_tokens": 8637,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8005,
    "cache_write_input_tokens": 601
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2871952900004544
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
            "toolUseId": "tooluse_QDLBkn9yjY72rvyTVKwq5U",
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
        "inputTokens": 601,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8005,
    "cacheReadInputTokens": 8005,
    "cacheWriteInputTokenCount": 601,
    "cacheWriteInputTokens": 601,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8637
  },
  "metrics": {
    "latencyMs": 919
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
          "toolUseId": "tooluse_QDLBkn9yjY72rvyTVKwq5U",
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
          "toolUseId": "tooluse_QDLBkn9yjY72rvyTVKwq5U",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-VAT-EXCEPTIONS",
                    "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                    "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                    "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 18,
                    "page_line_counts": [
                      4,
                      21,
                      24,
                      16,
                      29,
                      18,
                      27,
                      31,
                      33,
                      20,
                      30,
                      27,
                      23,
                      23,
                      26,
                      30,
                      23,
                      14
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
    "input_tokens": 8914,
    "output_tokens": 70,
    "total_tokens": 8984,
    "provider_total_tokens": 8984,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8606,
    "cache_write_input_tokens": 307
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.577276065998376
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_0FrkUFOp3hq2t44pb574Jx",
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
        "inputTokens": 307,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8606,
    "cacheReadInputTokens": 8606,
    "cacheWriteInputTokenCount": 307,
    "cacheWriteInputTokens": 307,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 8984
  },
  "metrics": {
    "latencyMs": 1195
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_0FrkUFOp3hq2t44pb574Jx",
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
          "toolUseId": "tooluse_0FrkUFOp3hq2t44pb574Jx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 1,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "االستثناءات اإلدارية لضريبة القيمة المضافة"
                  },
                  {
                    "line": 2,
                    "text": "دليل ضريبة القيمة المضافة | VATGEX1"
                  },
                  {
                    "line": 3,
                    "text": "ديسمبر 2025"
                  },
                  {
                    "line": 4,
                    "text": "1                  دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 9536,
    "output_tokens": 70,
    "total_tokens": 9606,
    "provider_total_tokens": 9606,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8913,
    "cache_write_input_tokens": 622
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.416467795999779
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_crkzDW5p2eDzK3JHRdJH4R",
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
        "inputTokens": 622,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8913,
    "cacheReadInputTokens": 8913,
    "cacheWriteInputTokenCount": 622,
    "cacheWriteInputTokens": 622,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 9606
  },
  "metrics": {
    "latencyMs": 1022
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_crkzDW5p2eDzK3JHRdJH4R",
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
          "toolUseId": "tooluse_crkzDW5p2eDzK3JHRdJH4R",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 2,
                "total_lines": 21,
                "start_line": 1,
                "end_line": 21,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قائمة المحتويات"
                  },
                  {
                    "line": 2,
                    "text": ".1قائمة المصطلحات 3 ........................................................................................................................."
                  },
                  {
                    "line": 3,
                    "text": ".2مقدّمة 5 ......................................................................................................................................."
                  },
                  {
                    "line": 4,
                    "text": "2.1نطاق هذا الدليل 5 ......................................................................................................................"
                  },
                  {
                    "line": 5,
                    "text": "2.2اإلطار التشريعي 5 ....................................................................................................................."
                  },
                  {
                    "line": 6,
                    "text": "2.3حالة الدليل 6 .........................................................................................................................."
                  },
                  {
                    "line": 7,
                    "text": ".3معايير التأهل 7 .............................................................................................................................."
                  },
                  {
                    "line": 8,
                    "text": "3.1مقدمة 7 ................................................................................................................................."
                  },
                  {
                    "line": 9,
                    "text": "3.2األشخاص المؤهلون لتقديم طلب االستثناء اإلداري 7 ............................................................................."
                  },
                  {
                    "line": 10,
                    "text": "3.3الحاالت المؤهلة 8 ......................................................................................................................"
                  },
                  {
                    "line": 11,
                    "text": ".4عملية طلب االستثناء اإلداري 11 .........................................................................................................."
                  },
                  {
                    "line": 12,
                    "text": "4.1تقديم طلب االستثناء اإلداري 11 ...................................................................................................."
                  },
                  {
                    "line": 13,
                    "text": "4.2المستندات الداعمة المطلوبة11 ......................................................................................................"
                  },
                  {
                    "line": 14,
                    "text": "4.3مراجعة طلب االستثناء اإلداري 12 ................................................................................................."
                  },
                  {
                    "line": 15,
                    "text": "4.4قرار الهيئة 13 ........................................................................................................................."
                  },
                  {
                    "line": 16,
                    "text": "4.5فترة سريان االستثناء اإلداري 13 ..................................................................................................."
                  },
                  {
                    "line": 17,
                    "text": ".5أخطاء شائعة 15 ............................................................................................................................."
                  },
                  {
                    "line": 18,
                    "text": ".6التحديثات والتعديالت 16 ...................................................................................................................."
                  },
                  {
                    "line": 19,
                    "text": "الملحق 17 ......................................................................................................................................."
                  },
                  {
                    "line": 20,
                    "text": "قائمة التحقق من الطلب18 ................................................................................................................."
                  },
                  {
                    "line": 21,
                    "text": "2                                                                     دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 10641,
    "output_tokens": 70,
    "total_tokens": 10711,
    "provider_total_tokens": 10711,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9535,
    "cache_write_input_tokens": 1105
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7562014939994697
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_D2tHTzGlgBU05eL6xjqH0X",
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
        "inputTokens": 1105,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9535,
    "cacheReadInputTokens": 9535,
    "cacheWriteInputTokenCount": 1105,
    "cacheWriteInputTokens": 1105,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 10711
  },
  "metrics": {
    "latencyMs": 1370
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_D2tHTzGlgBU05eL6xjqH0X",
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
          "toolUseId": "tooluse_D2tHTzGlgBU05eL6xjqH0X",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 3,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".1قائمة المصطلحات"
                  },
                  {
                    "line": 2,
                    "text": "اإلشعار الدائن الضريبي :مستند خطي أو إلكتروني يسجل فيه أي تعديل لتخفيض أو إلغاء توريد خاضع للضريبة وتفاصيله"
                  },
                  {
                    "line": 3,
                    "text": "ويشمل ذلك اإلشعار الدائن اإللكتروني ،بحسب الحال."
                  },
                  {
                    "line": 4,
                    "text": "اإلشعار الدائن اإللكتروني :إشعار دائن يتم إصداره وإرساله واستالمه بصيغة إلكترونية منظمة تم ّكن من المعالجة اآللية"
                  },
                  {
                    "line": 5,
                    "text": "واإللكترونية ،وفقا لنظام الفوترة اإللكترونية."
                  },
                  {
                    "line": 6,
                    "text": "التصدير :مغادرة السلع أراضي الدولة ،أو تقديم الخدمات لشخص مقر تأسيسه أو منشأته الثابتة خارج الدولة."
                  },
                  {
                    "line": 7,
                    "text": "التوريد الخاضع للضريبة :توريد سلع أو خدمات لقاء مقابل أثناء ممارسة األعمال من قبل أي شخص داخل الدولة ،وال"
                  },
                  {
                    "line": 8,
                    "text": "يشمل التوريد المعفى من الضريبة."
                  },
                  {
                    "line": 9,
                    "text": "الخاضع للضريبة :كل شخص مسجل أو ملزم بالتسجيل لغايات الضريبة بموجب قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 10,
                    "text": "الخدمات المعنية :الخدمات التي تم استيرادها والتي يعتبر مكان توريدها في الدولة ،وال تكون معفاة من الضريبة فيما لو"
                  },
                  {
                    "line": 11,
                    "text": "تم توريدها في الدولة."
                  },
                  {
                    "line": 12,
                    "text": "الدليل التجاري :مستند صادر عن شركات ووكالء النقل البحري أو الجوي أو البري يثبت نقل ومغادرة السلع من الدولة"
                  },
                  {
                    "line": 13,
                    "text": "إلى خارج الدولة ،ويشمل إحدى الوثائق اآلتية:"
                  },
                  {
                    "line": 14,
                    "text": "بوليصة الشحن الجوي أو بيان الحمولة (المانيفست) الجوي.         •"
                  },
                  {
                    "line": 15,
                    "text": "بوليصة الشحن البحري أو بيان الحمولة (المانيفست) البحري.         •"
                  },
                  {
                    "line": 16,
                    "text": "رصيد /سند الشحن البري أو بيان الحمولة (المانيفست) البري.        •"
                  },
                  {
                    "line": 17,
                    "text": "الدليل الرسمي :شهادة التصدير الصادرة عن الدوائر الجمركية في الدولة أو شهادة إبراء صادرة عن تلك الدوائر أو الجهات"
                  },
                  {
                    "line": 18,
                    "text": "المختصة في الدولة بما يتعلق بالسلع المغادرة للدولة بعد التحقق من مغادرة السلع للدولة ،أو مستند أو شهادة إبراء مصدقة"
                  },
                  {
                    "line": 19,
                    "text": "من السلطات المختصة في بلد المقصد بما يفيد دخول السلع إليها."
                  },
                  {
                    "line": 20,
                    "text": "الشخص :الشخص الطبيعي أو االعتباري."
                  },
                  {
                    "line": 21,
                    "text": "الضريبة :ضريبة القيمة المضافة."
                  },
                  {
                    "line": 22,
                    "text": "الفاتورة اإللكترونية :فاتورة يتم إصدارها وإرسالها واستالمها بصيغة إلكترونية منظمة تم ّكن من المعالجة اآللية"
                  },
                  {
                    "line": 23,
                    "text": "واإللكترونية ،وفقا لنظام الفوترة اإللكترونية."
                  },
                  {
                    "line": 24,
                    "text": "3                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 12407,
    "output_tokens": 70,
    "total_tokens": 12477,
    "provider_total_tokens": 12477,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 10640,
    "cache_write_input_tokens": 1766
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4300087819992768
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_Jd9PqxpFlinqcZak3yNEUT",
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
        "inputTokens": 1766,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 10640,
    "cacheReadInputTokens": 10640,
    "cacheWriteInputTokenCount": 1766,
    "cacheWriteInputTokens": 1766,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 12477
  },
  "metrics": {
    "latencyMs": 1039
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_Jd9PqxpFlinqcZak3yNEUT",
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
          "toolUseId": "tooluse_Jd9PqxpFlinqcZak3yNEUT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 4,
                "total_lines": 16,
                "start_line": 1,
                "end_line": 16,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الفاتورة الضريبية :مستند خطي أو إلكتروني يسجل فيه أي توريد خاضع للضريبة وتفاصيله ويشمل ذلك الفاتورة"
                  },
                  {
                    "line": 2,
                    "text": "اإللكترونية ،بحسب الحال."
                  },
                  {
                    "line": 3,
                    "text": "المجموعة الضريبية :شخصان أو أكثر مسجالن لغايات الضريبة في الهيئة كشخص واحد خاضع للضريبة وفقا ألحكام"
                  },
                  {
                    "line": 4,
                    "text": "قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 5,
                    "text": "المس ّجل :الخاضع للضريبة الذي تم إصدار رقم تسجيل ضريبي له."
                  },
                  {
                    "line": 6,
                    "text": "الممثل القانوني :الولي أو الوصي أو القيم بالنسبة لفاقدي األهلية وناقصيها أو أمين التفليسة المعين من قبل المحكمة بالنسبة"
                  },
                  {
                    "line": 7,
                    "text": "للشركة التي تكون في حالة إفالس ،أو أي شخص تم تعيينه قانونا لتمثيل شخص آخر."
                  },
                  {
                    "line": 8,
                    "text": "الوكيل الضريبي :أي شخص مسجل لدى الهيئة يوكل عن شخص آخر لغايات تمثيله لدى الهيئة ومساعدته في القيام"
                  },
                  {
                    "line": 9,
                    "text": "بالتزاماته وممارسة حقوقه الضريبية المرتبطة."
                  },
                  {
                    "line": 10,
                    "text": "شهادة الشحن :شهادة صادرة عن شركات ووكالء النقل البحري أو الجوي أو البري تعادل الدليل التجاري في حال عدم"
                  },
                  {
                    "line": 11,
                    "text": "توفره."
                  },
                  {
                    "line": 12,
                    "text": "ُمقدّم الطلب :شخص يتقدّم بطلب للحصول على استثناء إداري لضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "نظام الفوترة اإللكترونية :نظام إلكتروني مخصص إلصدار وإرسال وتبادل ومشاركة بيانات الفاتورة واإلشعار الدائن وفقا"
                  },
                  {
                    "line": 14,
                    "text": "للتشريعات المنظمة لإلجراءات الضريبية."
                  },
                  {
                    "line": 15,
                    "text": "يوم عمل :أي يوم من أيام األسبوع ،باستثناء أيام عطلة نهاية األسبوع والعطالت الرسمية للحكومة االتحادية."
                  },
                  {
                    "line": 16,
                    "text": "4                                                   دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 13779,
    "output_tokens": 70,
    "total_tokens": 13849,
    "provider_total_tokens": 13849,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12406,
    "cache_write_input_tokens": 1372
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5736185519999708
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_ofXW0k0KGSFG5UUbN8mQQE",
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
        "inputTokens": 1372,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12406,
    "cacheReadInputTokens": 12406,
    "cacheWriteInputTokenCount": 1372,
    "cacheWriteInputTokens": 1372,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 13849
  },
  "metrics": {
    "latencyMs": 1007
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_ofXW0k0KGSFG5UUbN8mQQE",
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
          "toolUseId": "tooluse_ofXW0k0KGSFG5UUbN8mQQE",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 5,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".2مقدّمة"
                  },
                  {
                    "line": 2,
                    "text": "االستثناء اإلداري لضريبة القيمة المضافة هو آلية تمنح المسجّلين استثناءات بموجب قانون ضريبة القيمة المضافة والالئحة"
                  },
                  {
                    "line": 3,
                    "text": "التنفيذية."
                  },
                  {
                    "line": 4,
                    "text": "ويتمثل الغرض من هذا الدليل في تقديم مزيد من المعلومات حول المعايير ذات الصلة ليكون الشخص مؤهال لتقديم طلب"
                  },
                  {
                    "line": 5,
                    "text": "للحصول على استثناء إداري لضريبة القيمة المضافة."
                  },
                  {
                    "line": 6,
                    "text": ".2.1نطاق هذا الدليل"
                  },
                  {
                    "line": 7,
                    "text": "يقتصر نطاق هذا الدليل على االستثناءات اإلدارية اآلتية لضريبة القيمة المضافة الواردة في الالئحة التنفيذية:"
                  },
                  {
                    "line": 8,
                    "text": "إصدار الفاتورة الضريبية والتفاصيل الواردة بها1.                •"
                  },
                  {
                    "line": 9,
                    "text": "إصدار اإلشعار الدائن الضريبي والتفاصيل الواردة به2.                 •"
                  },
                  {
                    "line": 10,
                    "text": "األدلة البديلة إلثبات تصدير السلع3.              •"
                  },
                  {
                    "line": 11,
                    "text": "وتمديد المهلة المحددة لتصدير السلع4.               •"
                  },
                  {
                    "line": 12,
                    "text": "يرجى العلم أنه نظرا ألن المسجلين يمكنهم تعديل دورة وطول الفترة الضريبة الخاصة بهم عبر بوابة إمارات تاكس ،فإن"
                  },
                  {
                    "line": 13,
                    "text": "االستثناءات اإلدارية لم تعد متاحة لمثل هذه الحاالت."
                  },
                  {
                    "line": 14,
                    "text": "ال يشمل نطاق االستثناءات اإلدارية المتطلبات األخرى المتعلقة بفرض ضريبة القيمة المضافة 5،أو استرداد ضريبة القيمة"
                  },
                  {
                    "line": 15,
                    "text": "المضافة 6،أو االستثناء من التسجيل لضريبة القيمة المضافة 7،أو اإلعفاء من الغرامات اإلدارية 8،أو أي مسائل فنية أخرى"
                  },
                  {
                    "line": 16,
                    "text": "تتعلق بضريبة القيمة المضافة."
                  },
                  {
                    "line": 17,
                    "text": ".2.2اإلطار التشريعي"
                  },
                  {
                    "line": 18,
                    "text": "في هذا الدليل ،يشار إلى التشريعات اآلتية كما يأتي:"
                  },
                  {
                    "line": 19,
                    "text": "المرسوم بقانون اتحادي رقم ( )8لسنة  2017في شأن ضريبة القيمة المضافة وتعديالته ،يشار إليه بعبارة (\"قانون                       •"
                  },
                  {
                    "line": 20,
                    "text": "ضريبة القيمة المضافة\")."
                  },
                  {
                    "line": 21,
                    "text": "1البند ( )7من المادة ( )59من الالئحة التنفيذية."
                  },
                  {
                    "line": 22,
                    "text": "2البند ( )2من المادة ( )60من الالئحة التنفيذية."
                  },
                  {
                    "line": 23,
                    "text": "3البند ( )6من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 24,
                    "text": "4البند ( )7من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 25,
                    "text": "5المادة ( )2من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 26,
                    "text": "6المادة ( )74من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 27,
                    "text": "7المادة ( )15من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 28,
                    "text": "8المادة ( )50من قانون اإلجراءات الضريبية."
                  },
                  {
                    "line": 29,
                    "text": "5                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 15531,
    "output_tokens": 70,
    "total_tokens": 15601,
    "provider_total_tokens": 15601,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13778,
    "cache_write_input_tokens": 1752
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.344562752999991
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_qgtIOAXUEEEn2IwirTx5xm",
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
        "inputTokens": 1752,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13778,
    "cacheReadInputTokens": 13778,
    "cacheWriteInputTokenCount": 1752,
    "cacheWriteInputTokens": 1752,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 15601
  },
  "metrics": {
    "latencyMs": 995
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_qgtIOAXUEEEn2IwirTx5xm",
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
          "toolUseId": "tooluse_qgtIOAXUEEEn2IwirTx5xm",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 6,
                "total_lines": 18,
                "start_line": 1,
                "end_line": 18,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المرسوم بقانون اتحادي رقم ( )28لسنة  2022في شأن اإلجراءات الضريبية وتعديالته ،يشار إليه بعبارة (\"قانون             •"
                  },
                  {
                    "line": 2,
                    "text": "اإلجراءات الضريبية\")."
                  },
                  {
                    "line": 3,
                    "text": "قرار مجلس الوزراء رقم ( )52لسنة  2017في شأن الالئحة التنفيذية للمرسوم بقانون اتحادي رقم ( )8لسنة 2017              •"
                  },
                  {
                    "line": 4,
                    "text": "في شأن ضريبة القيمة المضافة وتعديالته ،يشار إليه بعبارة (\"الالئحة التنفيذية\")."
                  },
                  {
                    "line": 5,
                    "text": "قرار مجلس الوزراء رقم ( )74لسنة  2023في شأن الالئحة التنفيذية للمرسوم بقانون اتحادي رقم ( )28لسنة 2022             •"
                  },
                  {
                    "line": 6,
                    "text": "في شأن اإلجراءات الضريبية ،يشار إليه بعبارة (\"الالئحة التنفيذية لإلجراءات الضريبية\")."
                  },
                  {
                    "line": 7,
                    "text": "قرار الهيئة االتحادية للضرائب رقم ( )2لسنة  2025في شأن سياسة إصدار الهيئة للتوضيحات والتوجيهات ،يشار               •"
                  },
                  {
                    "line": 8,
                    "text": "إليه بعبارة (\"قرار الهيئة رقم (.)\")2"
                  },
                  {
                    "line": 9,
                    "text": ".2.3حالة الدليل"
                  },
                  {
                    "line": 10,
                    "text": "صا ملزما قانونا ،إنما يهدف للمساعدة في فهم وتطبيق تشريعات ضريبة القيمة المضافة فيما"
                  },
                  {
                    "line": 11,
                    "text": "ال يعتبر هذا الدليل بمثابة ن ّ"
                  },
                  {
                    "line": 12,
                    "text": "يتعلق باالستثناءات اإلدارية."
                  },
                  {
                    "line": 13,
                    "text": "وال ينبغي تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية .وال يقصد من هذا الدليل أن يكون"
                  },
                  {
                    "line": 14,
                    "text": "شامال ،أو أن يقدم إجابة محدّدة لكل حالة .وقد ت ّم إعداد هذا الدليل بناء على التشريعات بحالتها التي كانت عليها وقت نشر"
                  },
                  {
                    "line": 15,
                    "text": "صة بكل شخص على حدة."
                  },
                  {
                    "line": 16,
                    "text": "الدليل .ويجب النظر في الظروف المحدّدة الخا ّ"
                  },
                  {
                    "line": 17,
                    "text": "يخضع هذا الدليل للتغيير من دون إشعار مسبق."
                  },
                  {
                    "line": 18,
                    "text": "6                                                  دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 16958,
    "output_tokens": 70,
    "total_tokens": 17028,
    "provider_total_tokens": 17028,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15530,
    "cache_write_input_tokens": 1427
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2719532959999924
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_AvomY3fkLJeUThYzonY7Uh",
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
        "inputTokens": 1427,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15530,
    "cacheReadInputTokens": 15530,
    "cacheWriteInputTokenCount": 1427,
    "cacheWriteInputTokens": 1427,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 17028
  },
  "metrics": {
    "latencyMs": 856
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_AvomY3fkLJeUThYzonY7Uh",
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
          "toolUseId": "tooluse_AvomY3fkLJeUThYzonY7Uh",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 7,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".3معايير التأهل"
                  },
                  {
                    "line": 2,
                    "text": ".3.1مقدمة"
                  },
                  {
                    "line": 3,
                    "text": "تمنح االستثناءات اإلدارية لضريبة القيمة المضافة فقط فيما يتعلق بالحاالت المح ّددة المنصوص عليها في تشريعات ضريبة"
                  },
                  {
                    "line": 4,
                    "text": "القيمة المضافة .وتتعلق هذه الحاالت بكل من:"
                  },
                  {
                    "line": 5,
                    "text": "الفواتير الضريبية9،           •"
                  },
                  {
                    "line": 6,
                    "text": "واإلشعارات الدائنة الضريبية10،                •"
                  },
                  {
                    "line": 7,
                    "text": "واألدلة البديلة إلثبات تصدير السلع11،              •"
                  },
                  {
                    "line": 8,
                    "text": "وفترة تصدير السلع12.              •"
                  },
                  {
                    "line": 9,
                    "text": "مالحظة :ال تشمل هذه العملية االستثناءات من التسجيل لضريبة القيمة المضافة ،والتي تندرج ضمن اإلجراءات العادية"
                  },
                  {
                    "line": 10,
                    "text": "للتسجيل لضريبة القيمة المضافة .لمزيد من المعلومات حول هذه العملية ،يرجى الرجوع إلى دليل إمارات تاكس ذي"
                  },
                  {
                    "line": 11,
                    "text": "الصلة."
                  },
                  {
                    "line": 12,
                    "text": "ستقوم الهيئة برفض الطلبات المقدمة للحصول على أي استثناء إداري يكون خارج نطاق االختصاصات الممنوحة إلى"
                  },
                  {
                    "line": 13,
                    "text": "الهيئة المحددة بموجب التشريعات الضريبية13."
                  },
                  {
                    "line": 14,
                    "text": ".3.2األشخاص المؤهلون لتقديم طلب االستثناء اإلداري"
                  },
                  {
                    "line": 15,
                    "text": "فقط المسجلون هم المؤهلون لتقديم طلب االستثناء اإلداري ،أي الخاضعون للضريبة الذين تم إصدار أرقام تسجيل ضريبي"
                  },
                  {
                    "line": 16,
                    "text": "لهم ألغراض ضريبة القيمة المضافة."
                  },
                  {
                    "line": 17,
                    "text": "ويمكن تقديم الطلب من قبل أي من األشخاص اآلتيين:"
                  },
                  {
                    "line": 18,
                    "text": "المخول بالتوقيع عن المسجل ،أو المسجل نفسه في حالة الشخص الطبيعي،"
                  },
                  {
                    "line": 19,
                    "text": "ّ                         •"
                  },
                  {
                    "line": 20,
                    "text": "الوكيل الضريبي المعيّن من قبل المسجل ،أو                 •"
                  },
                  {
                    "line": 21,
                    "text": "الممثل القانوني المعيّن من قبل المحكمة.              •"
                  },
                  {
                    "line": 22,
                    "text": "9البند ( )7من المادة ( )59من الالئحة التنفيذية."
                  },
                  {
                    "line": 23,
                    "text": "10البند ( )2من المادة ( )60من الالئحة التنفيذية."
                  },
                  {
                    "line": 24,
                    "text": "11البند ( )6من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 25,
                    "text": "12البند ( )7من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 26,
                    "text": "13قرار الهيئة رقم (.)2"
                  },
                  {
                    "line": 27,
                    "text": "7                                                دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 18508,
    "output_tokens": 70,
    "total_tokens": 18578,
    "provider_total_tokens": 18578,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16957,
    "cache_write_input_tokens": 1550
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3980475970001862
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_7MlDJestTR2R21v4RzJRzJ",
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
        "inputTokens": 1550,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16957,
    "cacheReadInputTokens": 16957,
    "cacheWriteInputTokenCount": 1550,
    "cacheWriteInputTokens": 1550,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 18578
  },
  "metrics": {
    "latencyMs": 967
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_7MlDJestTR2R21v4RzJRzJ",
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
          "toolUseId": "tooluse_7MlDJestTR2R21v4RzJRzJ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 8,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "يرجى العلم بأنه يجوز فقط للوكيل الضريبي المقيد كوكيل ضريبي للضرائب غير المباشرة تقديم طلبات تتعلق باالستثناءات"
                  },
                  {
                    "line": 2,
                    "text": "اإلدارية نيابة عن أشخاص آخرين .وبالتالي ،ال يسمح لوكيل ضريبي مقيد للضريبة المباشرة (ضريبة الشركات) بتمثيل"
                  },
                  {
                    "line": 3,
                    "text": "عمالء ألغراض الضرائب غير المباشرة ،إال إذا كان الوكيل الضريبي مقيدا لكل من الضرائب المباشرة وغير المباشرة،"
                  },
                  {
                    "line": 4,
                    "text": "ويستوفي جميع المتطلبات والشروط الالزمة لقيده على هذا النحو ،بما في ذلك إكمال ساعات التطوير المهني المستمر"
                  },
                  {
                    "line": 5,
                    "text": "المن ّ"
                  },
                  {
                    "line": 6,
                    "text": "ظم المطلوبة المتعلقة بأنواع الضرائب ذات الصلة14."
                  },
                  {
                    "line": 7,
                    "text": "المخول بالتوقيع عن العضو الممثِّل للمجموعة الضريبية أو الوكيل"
                  },
                  {
                    "line": 8,
                    "text": "ّ     في حالة المجموعة الضريبية ،يجب تقديم الطلب من قِبل"
                  },
                  {
                    "line": 9,
                    "text": "الضريبي المعيَّن للمجموعة الضريبية .لن تق َبل الطلبات المقدَّمة من أي شخص آخر (على سبيل المثال ،مستشار ضريبي"
                  },
                  {
                    "line": 10,
                    "text": "ليس وكيال ضريبيا ،أو شخص طبيعي يقدم طلب نيابة عن شخص اعتباري)."
                  },
                  {
                    "line": 11,
                    "text": ".3.3الحاالت المؤهلة"
                  },
                  {
                    "line": 12,
                    "text": "يجوز للمسجلين تقديم طلبات االستثناءات اإلدارية لضريبة القيمة المضافة فيما يتعلق بالفئات المحددة الواردة في الالئحة"
                  },
                  {
                    "line": 13,
                    "text": "التنفيذية .يعرض الجدول أدناه الحاالت والسيناريوهات والمرجع من القانون والشروط التي يجب على مقدّم الطلب استيفاؤها"
                  },
                  {
                    "line": 14,
                    "text": "حتى يتسنى للهيئة النظر في الطلب:"
                  },
                  {
                    "line": 15,
                    "text": "الشروط                                الحالة /السيناريو                                      الفئة"
                  },
                  {
                    "line": 16,
                    "text": "إذا توفرت سجالت كافية إلثبات             يطلب المسجل عدم إدراج أي من •                   أ)                         الفواتير الضريبية"
                  },
                  {
                    "line": 17,
                    "text": "من    فئة     (أو     التوريد   بيانات        التفاصيل المحددة في البندين ()1"
                  },
                  {
                    "line": 18,
                    "text": "التوريدات) ،و         و( )2من المادة ( )59من الالئحة                  البند ( )7من المادة ( )59من الالئحة"
                  },
                  {
                    "line": 19,
                    "text": "قدّم المسجّل تبريرا معقوال يوضح          الفواتير •       إصدار      عند     التنفيذية                                          التنفيذية"
                  },
                  {
                    "line": 20,
                    "text": "لماذا من غير العملي إصدار فاتورة                                      الضريبية؛ أو"
                  },
                  {
                    "line": 21,
                    "text": "ضريبية في الحاالت المحددة ،أو                 ب) يطلب المسجل عدم إلزامه بإصدار"
                  },
                  {
                    "line": 22,
                    "text": "إدراج أي من التفاصيل المطلوبة في              و /أو تسليم فواتير ضريبية في"
                  },
                  {
                    "line": 23,
                    "text": "الفاتورة الضريبية.        حاالت محددة .وينطبق األمر كذلك"
                  },
                  {
                    "line": 24,
                    "text": "على الفواتير الضريبية التي يقوم"
                  },
                  {
                    "line": 25,
                    "text": "المسجّل بإصدارها لنفسه عند تلقي"
                  },
                  {
                    "line": 26,
                    "text": "الخدمات المعنية."
                  },
                  {
                    "line": 27,
                    "text": "إذا توفرت سجالت حالية أو في              يطلب المسجل عدم إدراج جميع •                    أ)              اإلشعارات الدائنة الضريبية"
                  },
                  {
                    "line": 28,
                    "text": "المستقبل كافية إلثبات بيانات التوريد          التفاصيل المحددة في البند ( )1من"
                  },
                  {
                    "line": 29,
                    "text": "(أو فئة من التوريدات) ،و          المادة ( )60من الالئحة التنفيذية عند"
                  },
                  {
                    "line": 30,
                    "text": "14قرار الهيئة االتحادية للضرائب رقم ( )15لسنة  2023في شأن متطلبات التطوير المهني المستمر على الوكالء الضريبيين من األشخاص الطبيعيين."
                  },
                  {
                    "line": 31,
                    "text": "8                                                           دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 20607,
    "output_tokens": 70,
    "total_tokens": 20677,
    "provider_total_tokens": 20677,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18507,
    "cache_write_input_tokens": 2099
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4871944739988976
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_LCVTEuFf24RJzzZ28P1Cel",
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
        "inputTokens": 2099,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18507,
    "cacheReadInputTokens": 18507,
    "cacheWriteInputTokenCount": 2099,
    "cacheWriteInputTokens": 2099,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 20677
  },
  "metrics": {
    "latencyMs": 1086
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_LCVTEuFf24RJzzZ28P1Cel",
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
          "toolUseId": "tooluse_LCVTEuFf24RJzzZ28P1Cel",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 9,
                "total_lines": 33,
                "start_line": 1,
                "end_line": 33,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قدّم المسجّل تبريرا معقوال يوضح         إصدار اإلشعارات الدائنة الضريبية؛ •            البند ( )2من المادة ( )60من الالئحة"
                  },
                  {
                    "line": 2,
                    "text": "لماذا من غير العملي إصدار إشعار                                             أو                                            التنفيذية"
                  },
                  {
                    "line": 3,
                    "text": "ضريبي دائن في الحاالت المحددة،              ب) يطلب المسجل عدم إلزامه بإصدار"
                  },
                  {
                    "line": 4,
                    "text": "أو إدراج أي من التفاصيل المطلوبة            و /أو تسليم إشعارات دائنة ضريبية"
                  },
                  {
                    "line": 5,
                    "text": "في اإلشعار الضريبي الدائن.                            في حاالت محددة."
                  },
                  {
                    "line": 6,
                    "text": "يطلب المس ّجل من الهيئة السماح له                          أدلة إثبات تصدير السلع"
                  },
                  {
                    "line": 7,
                    "text": "يتعين على المسجل تقديم ما يأتي:"
                  },
                  {
                    "line": 8,
                    "text": "باستخدام أدلة بديلة إلثبات تصدير السلع."
                  },
                  {
                    "line": 9,
                    "text": "أسباب عدم إمكانية الحصول على            •"
                  },
                  {
                    "line": 10,
                    "text": "المستندات الداعمة المطلوبة ،و                                                     البند ( )6من المادة ( )30من الالئحة"
                  },
                  {
                    "line": 11,
                    "text": "يجوز للهيئة تحديد أدلة بديلة بحسب طبيعة"
                  },
                  {
                    "line": 12,
                    "text": "المقترح      المستندات   من     عينة    •                                                                                 التنفيذية"
                  },
                  {
                    "line": 13,
                    "text": "التصدير أو طبيعة السلع التي يتم"
                  },
                  {
                    "line": 14,
                    "text": "استخدامها كأدلة بديلة."
                  },
                  {
                    "line": 15,
                    "text": "تصديرها."
                  },
                  {
                    "line": 16,
                    "text": "يتعين على المسجل تقديم ما يأتي:                                                       المهلة المحددة لتصدير السلع"
                  },
                  {
                    "line": 17,
                    "text": "أدلة تثبت وجود ظروف خارجة عن            •"
                  },
                  {
                    "line": 18,
                    "text": "إرادة المورد ومستلم السلع حالت                                                         البند ( )7من المادة ( )30من الالئحة"
                  },
                  {
                    "line": 19,
                    "text": "دون تصدير السلع أو ممكن أن تمنع             يطلب المس ّجل تمديد فترة الـ ( )90يوما                                        التنفيذية"
                  },
                  {
                    "line": 20,
                    "text": "تصديرها خالل ( )90يوما من                   التي يتعين خاللها تصدير السلع إلى خارج"
                  },
                  {
                    "line": 21,
                    "text": "تاريخ التوريد ،أو                                        الدولة."
                  },
                  {
                    "line": 22,
                    "text": "دليل يثبت عدم إمكانية تصدير السلع       •"
                  },
                  {
                    "line": 23,
                    "text": "أو صنف منها بسبب طبيعة التوريد"
                  },
                  {
                    "line": 24,
                    "text": "خالل ( )90يوما من تاريخ التوريد."
                  },
                  {
                    "line": 25,
                    "text": "السلع المعنية والخدمات المعنية"
                  },
                  {
                    "line": 26,
                    "text": "ال يتعين على الخاضعين للضريبة إصدار فواتير ضريبية ألنفسهم فيما يتعلق باستالم الخدمات المعنية 15،وذلك في حال"
                  },
                  {
                    "line": 27,
                    "text": "استيفاء الشروط المنصوص عليها في التوضيح العام (\" )\"VATP044بشأن ضريبة القيمة المضافة الخاص بالخدمات"
                  },
                  {
                    "line": 28,
                    "text": "المعنية  -احتساب ضريبة المخرجات وإصدار الفواتير الضريبية واسترداد ضريبة المدخالت."
                  },
                  {
                    "line": 29,
                    "text": "األدلة الثبوتية الالزمة إلثبات تصدير السلع"
                  },
                  {
                    "line": 30,
                    "text": "يرجى العلم بأنه قد تم تعديل شروط األدلة الثبوتية الالزمة إلثبات تصدير السلع اعتبارا من  15نوفمبر  .2024قبل هذا"
                  },
                  {
                    "line": 31,
                    "text": "التاريخ ،كان يتعين على المسجلين الحصول على ك ّل من دليل رسمي (مثل شهادة الخروج) ودليل تجاري واالحتفاظ بهما"
                  },
                  {
                    "line": 32,
                    "text": "15البند ( )1من المادة ( )48من قانون ضريبة القيمة المضافة."
                  },
                  {
                    "line": 33,
                    "text": "9                                                       دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 22545,
    "output_tokens": 70,
    "total_tokens": 22615,
    "provider_total_tokens": 22615,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20606,
    "cache_write_input_tokens": 1938
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5649512950003555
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_KuRIAS1wFwCT2z2gvBlsWb",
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
        "inputTokens": 1938,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20606,
    "cacheReadInputTokens": 20606,
    "cacheWriteInputTokenCount": 1938,
    "cacheWriteInputTokens": 1938,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 22615
  },
  "metrics": {
    "latencyMs": 1140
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_KuRIAS1wFwCT2z2gvBlsWb",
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
          "toolUseId": "tooluse_KuRIAS1wFwCT2z2gvBlsWb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 10,
                "total_lines": 20,
                "start_line": 1,
                "end_line": 20,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "لدعم الخضوع لنسبة الصفر بموجب المادة ( )30من الالئحة التنفيذية .تجدر اإلشارة إلى أن التعديل ال يسري بأثر رجعي،"
                  },
                  {
                    "line": 2,
                    "text": "أي أنه بالنسبة لعمليات التصدير التي تمت قبل  15نوفمبر  ،2024يتعين على المسجلين االحتفاظ بك ّل من الدليل الرسمي"
                  },
                  {
                    "line": 3,
                    "text": "والدليل التجاري إلثبات تصدير السلع."
                  },
                  {
                    "line": 4,
                    "text": "ي مجموعة من المستندات اآلتية واالحتفاظ بها إلثبات"
                  },
                  {
                    "line": 5,
                    "text": "اعتبارا من  15نوفمبر  ،2024يتعين على المسجل الحصول على أ ّ"
                  },
                  {
                    "line": 6,
                    "text": "تصدير السلع ذات الصلة:"
                  },
                  {
                    "line": 7,
                    "text": "بيان جمركي ،ودليل تجاري 16يثبت تصدير السلع،                        •"
                  },
                  {
                    "line": 8,
                    "text": "شهادة شحن 17ودليل رسمي 18يثبتان تصدير السلع ،أو                         •"
                  },
                  {
                    "line": 9,
                    "text": "بيان جمركي يثبت الوضع المعلق للرسوم الجمركية ،في حال كانت السلع موجودة تحت الوضع المعلق للرسوم                                  •"
                  },
                  {
                    "line": 10,
                    "text": "الجمركية."
                  },
                  {
                    "line": 11,
                    "text": "ي من مجموعات المستندات الموضحة أعاله ،فبإمكان الشخص المؤهل أن"
                  },
                  {
                    "line": 12,
                    "text": "في حال لم يتمكن المسجل من الحصول على أ ّ"
                  },
                  {
                    "line": 13,
                    "text": "يتقدّم بطلب للحصول على استثناء إداري من خالل بوابة إمارات تاكس."
                  },
                  {
                    "line": 14,
                    "text": "16كما هو م ّ"
                  },
                  {
                    "line": 15,
                    "text": "عرف في الفقرة (ب) من البند ( )4من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 16,
                    "text": "17كما هي م ّ"
                  },
                  {
                    "line": 17,
                    "text": "عرفة في الفقرة (ج) من البند ( )4من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 18,
                    "text": "18كما هو م ّ"
                  },
                  {
                    "line": 19,
                    "text": "عرف في الفقرة (أ) من البند ( )4من المادة ( )30من الالئحة التنفيذية."
                  },
                  {
                    "line": 20,
                    "text": "10                                              دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 23885,
    "output_tokens": 70,
    "total_tokens": 23955,
    "provider_total_tokens": 23955,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22544,
    "cache_write_input_tokens": 1340
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4502831259997038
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_zzvhD6GmHzTL3grqS2p13L",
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
        "inputTokens": 1340,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22544,
    "cacheReadInputTokens": 22544,
    "cacheWriteInputTokenCount": 1340,
    "cacheWriteInputTokens": 1340,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 23955
  },
  "metrics": {
    "latencyMs": 992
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_zzvhD6GmHzTL3grqS2p13L",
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
          "toolUseId": "tooluse_zzvhD6GmHzTL3grqS2p13L",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 11,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 30,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".4عملية طلب االستثناء اإلداري"
                  },
                  {
                    "line": 2,
                    "text": "تبدأ عملية االستثناء اإلداري بقيام مق ّدم الطلب بتقديم الطلب (بما في ذلك المستندات الداعمة ذات الصلة) عبر بوابة إمارات"
                  },
                  {
                    "line": 3,
                    "text": "صل أدناه."
                  },
                  {
                    "line": 4,
                    "text": "تاكس ،وتنتهي عندما ترفض الهيئة الطلب أو تقوم بإصدار قرار بشأنه .ويتم تناول هذه العمليات بشكل مف ّ"
                  },
                  {
                    "line": 5,
                    "text": ".4.1تقديم طلب االستثناء اإلداري"
                  },
                  {
                    "line": 6,
                    "text": "ينبغي اتباع الخطوات اآلتية في بوابة إمارات تاكس لتقديم طلب استثناء إداري لضريبة القيمة المضافة19:"
                  },
                  {
                    "line": 7,
                    "text": "الدخول إلى لوحة التحكم في بوابة إمارات تاكس.            •"
                  },
                  {
                    "line": 8,
                    "text": "اضغط على \"عرض\" للدخول لحساب الخاضع للضريبة.                     •"
                  },
                  {
                    "line": 9,
                    "text": "اضغط على \"ضريبة القيمة المضافة\" من القائمة الموجودة في الجهة اليمنى من لوحة التحكم ومن ثم اختر \"خدمات                    •"
                  },
                  {
                    "line": 10,
                    "text": "أخرى\"."
                  },
                  {
                    "line": 11,
                    "text": "اضغط على \"عرض\" تحت \"استثناءات إدارية لضريبة القيمة المضافة\".                   •"
                  },
                  {
                    "line": 12,
                    "text": "اضغط على \"طلب جديد\" ،ومن ثم اضغط على \"استمرار\".                   •"
                  },
                  {
                    "line": 13,
                    "text": "أكمل عملية تقديم الطلب.          •"
                  },
                  {
                    "line": 14,
                    "text": "في حال بدء مقدّم الطلب في تعبئة طلب للحصول على استثناء إداري على بوابة إمارات تاكس ،ولكن لم يتم تقديم الطلب"
                  },
                  {
                    "line": 15,
                    "text": "إلى الهيئة ،ستقوم الهيئة بإرسال رسالة بريد إلكتروني مؤتمتة لتذكير مقدّم الطلب باستكمال مسودة الطلب خالل ( )20يوم"
                  },
                  {
                    "line": 16,
                    "text": "عمل ،وإنهاء الطلب خالل ( )40يوم عمل من تاريخ بدء الطلب .وفي حال لم يتم تقديم الطلب خالل ( )40يوم عمل من"
                  },
                  {
                    "line": 17,
                    "text": "تاريخ بدء الطلب ،ستقوم الهيئة بإغالق الطلب."
                  },
                  {
                    "line": 18,
                    "text": ".4.2المستندات الداعمة المطلوبة"
                  },
                  {
                    "line": 19,
                    "text": "يتعين على المسجلين تحميل أدلة داعمة كافية كجزء من طلب االستثناء اإلداري لضريبة القيمة المضافة ،بما في ذلك:"
                  },
                  {
                    "line": 20,
                    "text": "المخول بالتوقيع .ويجب أن يتضمن هذا الخطاب"
                  },
                  {
                    "line": 21,
                    "text": "ّ     خطاب رسمي مطبوع على األوراق الرسمية للمسجل موقع من قبل                         •"
                  },
                  {
                    "line": 22,
                    "text": "ما يأتي:"
                  },
                  {
                    "line": 23,
                    "text": "صة بالمسجّل ،بما في ذلك ما إذا كانت تت ّم ممارسة األعمال داخل البر الرئيسي للدولة"
                  },
                  {
                    "line": 24,
                    "text": "oخلفية عمليات األعمال الخا ّ"
                  },
                  {
                    "line": 25,
                    "text": "أو داخل منطقة محددة."
                  },
                  {
                    "line": 26,
                    "text": "oتفاصيل الفئة المحددة من االستثناءات اإلدارية لضريبة القيمة المضافة التي يتقدم المسجل بطلب للحصول استثناء"
                  },
                  {
                    "line": 27,
                    "text": "بشأنها( .راجع القسم .)3.3"
                  },
                  {
                    "line": 28,
                    "text": "19بطاقة خدمة طلب االستثناء اإلداري –"
                  },
                  {
                    "line": 29,
                    "text": "https://tax.gov.ae/ar/services/administrative.exception.request.as px"
                  },
                  {
                    "line": 30,
                    "text": "11                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 25779,
    "output_tokens": 70,
    "total_tokens": 25849,
    "provider_total_tokens": 25849,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23884,
    "cache_write_input_tokens": 1894
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4187934689998656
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_elIB3b7ile5YcV5TNyH5sb",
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
        "inputTokens": 1894,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23884,
    "cacheReadInputTokens": 23884,
    "cacheWriteInputTokenCount": 1894,
    "cacheWriteInputTokens": 1894,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 25849
  },
  "metrics": {
    "latencyMs": 1016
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_elIB3b7ile5YcV5TNyH5sb",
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
          "toolUseId": "tooluse_elIB3b7ile5YcV5TNyH5sb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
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
                    "text": "oشرح ألسباب عدم قدرة المس ّجل على الوفاء بااللتزام القانوني و/أو اإلداري وفقا لقانون ضريبة القيمة المضافة"
                  },
                  {
                    "line": 2,
                    "text": "والالئحة التنفيذية .يرجى العلم ّ"
                  },
                  {
                    "line": 3,
                    "text": "أن شرح األسباب يجب أن يشمل الظروف التي تجعل من غير العملي أو من غير"
                  },
                  {
                    "line": 4,
                    "text": "الممكن الوفاء بهذه االلتزامات."
                  },
                  {
                    "line": 5,
                    "text": "oإقرار بأن المعلومات المقدّمة صحيحة ودقيقة."
                  },
                  {
                    "line": 6,
                    "text": "oالتاريخ الذي يطلب مق ّدم الطلب أن يسري اعتبارا منه االستثناء اإلداري في حال تم منحه."
                  },
                  {
                    "line": 7,
                    "text": "مستند ثبوتي يوضح أسباب عدم قدرة مقدّم الطلب على الوفاء بااللتزامات القانونية و/أو اإلدارية.         •"
                  },
                  {
                    "line": 8,
                    "text": "المستندات البديلة التي يقصد استخدامها كمستند داعم بدال من المستندات المطلوبة.        •"
                  },
                  {
                    "line": 9,
                    "text": "أنواع الملفات المقبولة هي  ،PDFو ،JPG ، XLSX،XLS ،DOCو ،PNGو ،JPEGوالح ّد األقصى لحجم الملف"
                  },
                  {
                    "line": 10,
                    "text": "هو  15ميجابايت."
                  },
                  {
                    "line": 11,
                    "text": ".4.3مراجعة طلب االستثناء اإلداري"
                  },
                  {
                    "line": 12,
                    "text": "بمجرد تلقي الهيئة لطلب االستثناء اإلداري ،ستقوم بالنظر في الطلب واتخاذ أحد اإلجراءات اآلتية20:"
                  },
                  {
                    "line": 13,
                    "text": "قبول الطلب"
                  },
                  {
                    "line": 14,
                    "text": "ستقبل الهيئة الطلب وتقوم بمعالجته بإعداد قرار إما بالموافقة على االستثناء اإلداري لضريبة القيمة المضافة أو رفضه .إذا"
                  },
                  {
                    "line": 15,
                    "text": "تمت الموافقة على االستثناء اإلداري ،سيحدد القرار الشروط (بحسب الحال) وتاريخ سريان الموافقة ،على أن يسري القرار"
                  },
                  {
                    "line": 16,
                    "text": "من تاريخ صدوره ما لم ينص على خالف ذلك."
                  },
                  {
                    "line": 17,
                    "text": "وإذا تم رفض طلب االستثناء اإلداري لضريبة القيمة المضافة ،سيتم إخطار مق ّدم الطلب بأسباب رفض االستثناء اإلداري،"
                  },
                  {
                    "line": 18,
                    "text": "على سبيل المثال ،إذا كانت المستندات البديلة المقترحة ال تتضمن معلومات كافية إلثبات تصدير السلع من الدولة."
                  },
                  {
                    "line": 19,
                    "text": "طلب معلومات إضافية"
                  },
                  {
                    "line": 20,
                    "text": "إذا طلبت الهيئة تقديم معلومات إضافية ،فيتعين على مقدّم الطلب تقديم هذه المعلومات خالل ( )40يوم عمل .وبشكل عام،"
                  },
                  {
                    "line": 21,
                    "text": "يتم إرسال الطلبات للحصول على معلومات إضافية من خالل بوابة إمارات تاكس .وإذا لم تستلم الهيئة جميع المعلومات"
                  },
                  {
                    "line": 22,
                    "text": "المطلوبة خالل هذه المدة ،سيتم إغالق الطلب."
                  },
                  {
                    "line": 23,
                    "text": "الرد على طلبات المعلومات اإلضافية خالل ( )40يوم عمل وإال سيتم إغالق"
                  },
                  {
                    "line": 24,
                    "text": "مالحظة :يتعين على مقدمي الطلبات ّ"
                  },
                  {
                    "line": 25,
                    "text": "الطلب."
                  },
                  {
                    "line": 26,
                    "text": "20قرار الهيئة رقم (.)2"
                  },
                  {
                    "line": 27,
                    "text": "12                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 27615,
    "output_tokens": 70,
    "total_tokens": 27685,
    "provider_total_tokens": 27685,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25778,
    "cache_write_input_tokens": 1836
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4039360499991744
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_jG4Q9UbbngFcBwaeBrKEoC",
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
        "inputTokens": 1836,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25778,
    "cacheReadInputTokens": 25778,
    "cacheWriteInputTokenCount": 1836,
    "cacheWriteInputTokens": 1836,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 27685
  },
  "metrics": {
    "latencyMs": 1008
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_jG4Q9UbbngFcBwaeBrKEoC",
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
          "toolUseId": "tooluse_jG4Q9UbbngFcBwaeBrKEoC",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 13,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "رفض الطلب"
                  },
                  {
                    "line": 2,
                    "text": "سترفض الهيئة الطلب إذا كان يتعلق بأي حالة أخرى خالف الحاالت المذكورة في القسم  3.3من هذا الدليل .على سبيل"
                  },
                  {
                    "line": 3,
                    "text": "المثال ،إذا كان طلب لإلعفاء من غرامات إدارية أو طلب لالستثناء من التسجيل لضريبة القيمة المضافة."
                  },
                  {
                    "line": 4,
                    "text": ".4.4قرار الهيئة"
                  },
                  {
                    "line": 5,
                    "text": "بالرد على الطلب في غضون المدد الزمنية المحددة أدناه:"
                  },
                  {
                    "line": 6,
                    "text": "بعد تقديم الطلب ،تقوم الهيئة عادة ّ"
                  },
                  {
                    "line": 7,
                    "text": "( )25يوم عمل بالنسبة لالستثناءات اإلدارية المتعلقة بتمديد فترة تصدير السلع ،وذلك نظرا للطبيعة العاجلة لهذه              •"
                  },
                  {
                    "line": 8,
                    "text": "الطلبات وللتأثير المحتمل على التجارة الدولية ،أو"
                  },
                  {
                    "line": 9,
                    "text": "( )45يوم عمل بالنسبة لجميع فئات االستثناءات اإلدارية األخرى21.             •"
                  },
                  {
                    "line": 10,
                    "text": "مالحظة :إذا كان طلبك غير مكتمل ،أو كان يتعين عليك تقديم المزيد من المعلومات ،فإن الهيئة ستطلب منك المستندات"
                  },
                  {
                    "line": 11,
                    "text": "المطلوبة /اإلضافية .بعد تقديم الطلب كامال مرة أخرى ،قد تستغرق الهيئة فترة ( )25أو ( )45يوم عمل أخرى للر ّد"
                  },
                  {
                    "line": 12,
                    "text": "على الطلب الذي ت ّم تحديثه بالمعلومات اإلضافية."
                  },
                  {
                    "line": 13,
                    "text": "إذا كان من المرجح أن يستغرق إصدار قرار االستثناء اإلداري أكثر من  45/25يوم عمل )بحسب الحال( ،ستبلغ الهيئة"
                  },
                  {
                    "line": 14,
                    "text": "مق ّدم الطلب بتمديد الفترة التي سيتم خاللها إبالغه بالقرار."
                  },
                  {
                    "line": 15,
                    "text": "يستند قرار الهيئة بالموافقة على االستثناء اإلداري أو رفضه على الحقائق والمستندات المقدّمة من قبل مق ّدم الطلب في وقت"
                  },
                  {
                    "line": 16,
                    "text": "تقديم طلب االستثناء اإلداري لضريبة القيمة المضافة ،وكذلك على المعلومات المقدمة كرد على طلبات الحصول على"
                  },
                  {
                    "line": 17,
                    "text": "معلومات إضافية."
                  },
                  {
                    "line": 18,
                    "text": "يكون الرد النهائي على طلب االستثناء اإلداري لضريبة القيمة المضافة في صيغة قرار يظهر على لوحة التحكم في حساب"
                  },
                  {
                    "line": 19,
                    "text": "مق ّدم الطلب على بوابة إمارات تاكس ،و/أو يرسل عن طريق البريد اإللكتروني إلى عنوان البريد اإللكتروني لمق ّدم الطلب"
                  },
                  {
                    "line": 20,
                    "text": "المسجل لدى الهيئة .وتقع على عاتق مق ّدم الطلب مسؤولية التأكد من أن كافة معلومات االتصال (بما فيها عنوان البريد"
                  },
                  {
                    "line": 21,
                    "text": "اإللكتروني) مدرجة بشكل صحيح في ملفه الضريبي على بوابة إمارات تاكس."
                  },
                  {
                    "line": 22,
                    "text": "21قرار الهيئة رقم (.)2"
                  },
                  {
                    "line": 23,
                    "text": "13                                                 دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 29381,
    "output_tokens": 70,
    "total_tokens": 29451,
    "provider_total_tokens": 29451,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27614,
    "cache_write_input_tokens": 1766
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6548607259992423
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_zmbVJvSxP39RtmgB3aC1BD",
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
        "inputTokens": 1766,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27614,
    "cacheReadInputTokens": 27614,
    "cacheWriteInputTokenCount": 1766,
    "cacheWriteInputTokens": 1766,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 29451
  },
  "metrics": {
    "latencyMs": 1091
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_zmbVJvSxP39RtmgB3aC1BD",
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
          "toolUseId": "tooluse_zmbVJvSxP39RtmgB3aC1BD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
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
                    "text": ".4.5فترة سريان االستثناء اإلداري"
                  },
                  {
                    "line": 2,
                    "text": "بشكل عام ،تسري قرارات االستثناءات اإلدارية من تاريخ صدور القرار ولمدة ثالث سنوات من ذلك التاريخ 22.ويجوز"
                  },
                  {
                    "line": 3,
                    "text": "لمقدّم الطلب أن يطلب أن يكون تاريخ سريان االستثناء اإلداري من تاريخ أسبق يصل إلى خمس سنوات قبل تاريخ تقديم"
                  },
                  {
                    "line": 4,
                    "text": "الطلب."
                  },
                  {
                    "line": 5,
                    "text": "بناء على طبيعة التصدير وطبيعة السلع ،يجوز للهيئة تحديد فترة أقصر لسريان قرار االستثناء اإلداري .وفي حال تم إلغاء"
                  },
                  {
                    "line": 6,
                    "text": "أو تعديل أحكام التشريعات موضوع القرار ،فسوف يتوقف سريان القرار في تاريخ نفاذ اإللغاء أو التعديل الذي ت ّم إجراؤه"
                  },
                  {
                    "line": 7,
                    "text": "على أحكام التشريعات الضريبية ذات الصلة."
                  },
                  {
                    "line": 8,
                    "text": "ال يهدف قرار االستثناء اإلداري إلى تقديم توضيح صريح أو ضمني بشأن المعاملة الضريبية الصحيحة ،ولكنه يتناول"
                  },
                  {
                    "line": 9,
                    "text": "فقط المسألة المحددة التي تم إصدار قرار االستثناء اإلداري بشأنها."
                  },
                  {
                    "line": 10,
                    "text": "يجوز للمسجل طلب تجديد االستثناء اإلداري من خالل تقديم طلب استثناء إداري جديد يحتوي على جميع المستندات"
                  },
                  {
                    "line": 11,
                    "text": "الالزمة ،مع اإلشارة إلى قرار االستثناء اإلداري الذي يرغب مقدّم الطلب في تجديده .يتعين تقديم هذا الطلب قبل انتهاء"
                  },
                  {
                    "line": 12,
                    "text": "سريان قرار االستثناء اإلداري الصادر سابقا لالستمرار في استخدام االستثناء اإلداري."
                  },
                  {
                    "line": 13,
                    "text": "مالحظة :بشكل عام ،تكون قرارات االستثناءات اإلدارية لضريبة القيمة المضافة صالحة لمدة ثالث سنوات من تاريخ"
                  },
                  {
                    "line": 14,
                    "text": "القرار المذكور في االستثناء اإلداري الصادر."
                  },
                  {
                    "line": 15,
                    "text": "أثر تطبيق نظام الفوترة اإللكترونية على قرارات االستثناءات اإلدارية القائمة المتعلقة بالفواتير الضريبية واإلشعارات"
                  },
                  {
                    "line": 16,
                    "text": "الدائنة الضريبية"
                  },
                  {
                    "line": 17,
                    "text": "يرجى العلم أن جميع قرارات االستثناءات اإلدارية المتعلقة بمحتوى الفواتير الضريبية أو االلتزام بإصدار الفواتير"
                  },
                  {
                    "line": 18,
                    "text": "الضريبية 23و/أو اإلشعارات الدائنة الضريبية 24ستنتهي صالحيتها عند تطبيق نظام الفوترة اإللكترونية ،وعندئذ سيتوجب"
                  },
                  {
                    "line": 19,
                    "text": "على الخاضع للضريبة إصدار فواتير ضريبية إلكترونية من خالل نظام الفوترة اإللكترونية."
                  },
                  {
                    "line": 20,
                    "text": "22قرار الهيئة رقم (.)2"
                  },
                  {
                    "line": 21,
                    "text": "23البند ( )7من المادة ( )59من الالئحة التنفيذية."
                  },
                  {
                    "line": 22,
                    "text": "24البند ( )2من المادة ( )60من الالئحة التنفيذية."
                  },
                  {
                    "line": 23,
                    "text": "14                                                دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 31163,
    "output_tokens": 70,
    "total_tokens": 31233,
    "provider_total_tokens": 31233,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29380,
    "cache_write_input_tokens": 1782
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.529224042000351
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_6wWW6mDQl0MxcwcgukQD5K",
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
        "inputTokens": 1782,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29380,
    "cacheReadInputTokens": 29380,
    "cacheWriteInputTokenCount": 1782,
    "cacheWriteInputTokens": 1782,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 31233
  },
  "metrics": {
    "latencyMs": 1065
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_6wWW6mDQl0MxcwcgukQD5K",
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
          "toolUseId": "tooluse_6wWW6mDQl0MxcwcgukQD5K",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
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
                    "text": ".5أخطاء شائعة"
                  },
                  {
                    "line": 2,
                    "text": "حددت الهيئة األخطاء الشائعة اآلتية في طلبات االستثناءات اإلدارية لضريبة القيمة المضافة التي تم استالمها .عند تقديم"
                  },
                  {
                    "line": 3,
                    "text": "طلب استثناء إداري لضريبة القيمة المضافة ،يمكن للمسجلين الرجوع إلى قائمة التحقق أدناه لتجنب تقديم طلبات غير"
                  },
                  {
                    "line": 4,
                    "text": "مكتملة أو غير صحيحة والتأكد من تقديم المستندات الداعمة المطلوبة:"
                  },
                  {
                    "line": 5,
                    "text": "تقديم طلب ضمن فئة غير صحيحة ،على سبيل المثال ،طلب الحصول على استثناء الستخدام مستندات بديلة إلثبات                •"
                  },
                  {
                    "line": 6,
                    "text": "تصدير السلع من خالل فئة الفواتير الضريبية/اإلشعارات الدائنة الضريبية."
                  },
                  {
                    "line": 7,
                    "text": "تقديم طلب إعفاء من متطلب إداري و/أو قانوني في حاالت غير تلك المؤهلة المشار إليها في القسم .3.3          •"
                  },
                  {
                    "line": 8,
                    "text": "طلب استرداد ضريبة القيمة المضافة كجزء من طلب االستثناء اإلداري لضريبة القيمة المضافة .يرجى العلم بأنه تت ّم       •"
                  },
                  {
                    "line": 9,
                    "text": "معالجة االسترداد كجزء من طلب استرداد ضريبة القيمة المضافة .وبالتالي ،سيت ّم رفض طلب االستثناء اإلداري الذي"
                  },
                  {
                    "line": 10,
                    "text": "يتضمن طلب استرداد."
                  },
                  {
                    "line": 11,
                    "text": "عدم قيام مق ّدم الطلب بتقديم خطاب توضيحي يحتوي على معلومات كافية وأدلة داعمة عند التقدّم بطلب االستثناء           •"
                  },
                  {
                    "line": 12,
                    "text": "اإلداري لضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "تقديم طلب يتعلق بإصدار فواتير ضريبية لتصدير سلع أو خدمات بموجب البند ( )3من المادة ( )59من الالئحة                •"
                  },
                  {
                    "line": 14,
                    "text": "التنفيذية."
                  },
                  {
                    "line": 15,
                    "text": "تقديم طلب يتعلق باستثناءات من التسجيل لضريبة القيمة المضافة .يجب على األشخاص الراغبين في تقديم طلب                •"
                  },
                  {
                    "line": 16,
                    "text": "استثناء من التسجيل لضريبة القيمة المضافة تقديم طلبهم ضمن عملية التسجيل أو تعديل التسجيل لضريبة القيمة"
                  },
                  {
                    "line": 17,
                    "text": "المضافة."
                  },
                  {
                    "line": 18,
                    "text": "قيام شخص طبيعي بتقديم طلب استثناء إداري لضريبة القيمة المضافة يتعلق بشخص اعتباري.             •"
                  },
                  {
                    "line": 19,
                    "text": "قيام عضو آخر غير العضو الممثل للمجموعة الضريبية بتقديم طلب استثناء إداري.           •"
                  },
                  {
                    "line": 20,
                    "text": "قيام مستشار ضريبي أو وكيل ضريبي مقيّد فقط ألغراض الضريبة المباشرة (ضريبة الشركات) ،بتقديم طلب استثناء             •"
                  },
                  {
                    "line": 21,
                    "text": "إداري نيابة عن شخص آخر."
                  },
                  {
                    "line": 22,
                    "text": "تقديم طلب من قبل (أو نيابة عن) شخص غير مسجل لضريبة القيمة المضافة في الدولة.            •"
                  },
                  {
                    "line": 23,
                    "text": "تقديم طلب لإلعفاء من متطلب إصدار فواتير ضريبية في حالة الخدمات المعنية ،وكانت تلك الحاالت مشمولة بالفعل           •"
                  },
                  {
                    "line": 24,
                    "text": "في التوضيح العام بشأن ضريبة القيمة المضافة الخاص بالخدمات المعنية  -احتساب ضريبة المخرجات وإصدار"
                  },
                  {
                    "line": 25,
                    "text": "الفواتير الضريبية واسترداد ضريبة المدخالت (\".)\"VATP044"
                  },
                  {
                    "line": 26,
                    "text": "15                                                دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 33112,
    "output_tokens": 70,
    "total_tokens": 33182,
    "provider_total_tokens": 33182,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31162,
    "cache_write_input_tokens": 1949
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5916548280001734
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_NlHOwpnuoQcByyssRaLwal",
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
        "inputTokens": 1949,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31162,
    "cacheReadInputTokens": 31162,
    "cacheWriteInputTokenCount": 1949,
    "cacheWriteInputTokens": 1949,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 33182
  },
  "metrics": {
    "latencyMs": 1114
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_NlHOwpnuoQcByyssRaLwal",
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
          "toolUseId": "tooluse_NlHOwpnuoQcByyssRaLwal",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 16,
                "total_lines": 30,
                "start_line": 1,
                "end_line": 30,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".6التحديثات والتعديالت"
                  },
                  {
                    "line": 2,
                    "text": "التعديالت                                                        تاريخ التعديل"
                  },
                  {
                    "line": 3,
                    "text": "نشر الدليل على الموقع اإللكتروني للهيئة.                              مايو 2019"
                  },
                  {
                    "line": 4,
                    "text": "تحديث الدليل الذي سبق إصداره.                               يوليو 2019"
                  },
                  {
                    "line": 5,
                    "text": "إضافة فئة جديدة من االستثناءات اإلدارية لضريبة القيمة المضافة               •"
                  },
                  {
                    "line": 6,
                    "text": "مارس 2020"
                  },
                  {
                    "line": 7,
                    "text": "تتعلق بـ \"أدلة إثبات تصدير السلع\"."
                  },
                  {
                    "line": 8,
                    "text": "مراجعة الدليل بالكامل لتبسيط وتعديل المحتوى في ضوء                          •"
                  },
                  {
                    "line": 9,
                    "text": "التحديثات األخيرة."
                  },
                  {
                    "line": 10,
                    "text": "حذف اإلشارة إلى بوابة الخدمات اإللكترونية.               •                    يونيو 2023"
                  },
                  {
                    "line": 11,
                    "text": "تحديث وصف الخانات في طلب االستثناء اإلداري وفقا لبوابة                      •"
                  },
                  {
                    "line": 12,
                    "text": "\"إمارات تاكس\"."
                  },
                  {
                    "line": 13,
                    "text": "إضافة قائمة مصطلحات تضم المصطلحات شائعة االستخدام.                       •"
                  },
                  {
                    "line": 14,
                    "text": "حذف الفئات اآلتية من الفئات المحددة لطلبات االستثناءات اإلدارية             •"
                  },
                  {
                    "line": 15,
                    "text": "لضريبة القيمة المضافة ،حيث أنه يمكن تقديم طلب بشأنها من"
                  },
                  {
                    "line": 16,
                    "text": "خالل طلب منفصل من خالل بوابة \"إمارات تاكس\":"
                  },
                  {
                    "line": 17,
                    "text": "oتغيير في دورة الفترة الضريبية ،25و"
                  },
                  {
                    "line": 18,
                    "text": "تغيير في طول الفترة الضريبية26.             o"
                  },
                  {
                    "line": 19,
                    "text": "تحديث تفاصيل المستندات الداعمة الالزمة لتقديم الطلب،                        •"
                  },
                  {
                    "line": 20,
                    "text": "ديسمبر 2025"
                  },
                  {
                    "line": 21,
                    "text": "والمستندات الثبوتية التي يجب االحتفاظ بها عند القيام بتصدير"
                  },
                  {
                    "line": 22,
                    "text": "مباشر وتصدير غير مباشر بما يتماشى مع الالئحة التنفيذية."
                  },
                  {
                    "line": 23,
                    "text": "إضافة األخطاء الشائعة التي يرتكبها المسجلون عند التقدم بطلب                 •"
                  },
                  {
                    "line": 24,
                    "text": "للحصول على استثناء إداري."
                  },
                  {
                    "line": 25,
                    "text": "توضيح المسائل اإلجرائية وفقا لقرار الهيئة رقم (.)2               •"
                  },
                  {
                    "line": 26,
                    "text": "إضافة ملحق يحتوي على شكل توضيحي لعملية االستثناء                            •"
                  },
                  {
                    "line": 27,
                    "text": "اإلداري ،باإلضافة إلى قائمة التحقق لتقديم طلب االستثناء اإلداري."
                  },
                  {
                    "line": 28,
                    "text": "25راجع دليل مستخدم إمارات تاكس – التغيير في دورة الفترة الضريبية المتاح على الموقع اإللكتروني للهيئة."
                  },
                  {
                    "line": 29,
                    "text": "26راجع دليل مستخدم إمارات تاكس – التغيير في طول الفترة الضريبية المتاح على الموقع اإللكتروني للهيئة."
                  },
                  {
                    "line": 30,
                    "text": "16                                                   دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 34774,
    "output_tokens": 70,
    "total_tokens": 34844,
    "provider_total_tokens": 34844,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33111,
    "cache_write_input_tokens": 1662
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3423715139997512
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_pTxeSHo8eVqebHo51roHzs",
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
        "inputTokens": 1662,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33111,
    "cacheReadInputTokens": 33111,
    "cacheWriteInputTokenCount": 1662,
    "cacheWriteInputTokens": 1662,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 34844
  },
  "metrics": {
    "latencyMs": 1022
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_pTxeSHo8eVqebHo51roHzs",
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
          "toolUseId": "tooluse_pTxeSHo8eVqebHo51roHzs",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 17,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق"
                  },
                  {
                    "line": 2,
                    "text": "طلبات االستثناء اإلداري لضريبة القيمة المضافة"
                  },
                  {
                    "line": 3,
                    "text": "المسجل"
                  },
                  {
                    "line": 4,
                    "text": "استالم إخطار برفض"
                  },
                  {
                    "line": 5,
                    "text": "استالم قرار االستثناء اإلداري                                                                  تقديم المعلومات المطلوبة                                           تقديم طلب استثناء"
                  },
                  {
                    "line": 6,
                    "text": "إداري"
                  },
                  {
                    "line": 7,
                    "text": "الطلب"
                  },
                  {
                    "line": 8,
                    "text": "ال                               نعم"
                  },
                  {
                    "line": 9,
                    "text": "ال         هل تم استالم الرد خالل  40يوم                                                                 ال"
                  },
                  {
                    "line": 10,
                    "text": "إغالق الطلب                                                   إرسال طلب معلومات إضافية          رفض الطلب وإخطار م ق ّدِم         هل تم تقديم الطلب من قبل"
                  },
                  {
                    "line": 11,
                    "text": "عمل"
                  },
                  {
                    "line": 12,
                    "text": "الطلب                      شخص مؤهل"
                  },
                  {
                    "line": 13,
                    "text": "نعم"
                  },
                  {
                    "line": 14,
                    "text": "ال"
                  },
                  {
                    "line": 15,
                    "text": "الهيئة"
                  },
                  {
                    "line": 16,
                    "text": "ال"
                  },
                  {
                    "line": 17,
                    "text": "نعم"
                  },
                  {
                    "line": 18,
                    "text": "إصدار قرار بمنح أو رفض                                                                        هل تم تقديم معلومات كافية                                         هل تم تقديم الطلب"
                  },
                  {
                    "line": 19,
                    "text": "بشأن حالة"
                  },
                  {
                    "line": 20,
                    "text": "االستثناء اإلداري                                                                                  التخاذ قرار                                                          مؤهلة"
                  },
                  {
                    "line": 21,
                    "text": "نعم"
                  },
                  {
                    "line": 22,
                    "text": "نعم"
                  },
                  {
                    "line": 23,
                    "text": "17                                                           دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 35826,
    "output_tokens": 70,
    "total_tokens": 35896,
    "provider_total_tokens": 35896,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34773,
    "cache_write_input_tokens": 1052
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4590238630007661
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
              "document_id": "AE-VAT-EXCEPTIONS",
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_fBZPru1lQ0EvkSDKrIUzQA",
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
        "inputTokens": 1052,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34773,
    "cacheReadInputTokens": 34773,
    "cacheWriteInputTokenCount": 1052,
    "cacheWriteInputTokens": 1052,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 35896
  },
  "metrics": {
    "latencyMs": 1058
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
            "document_id": "AE-VAT-EXCEPTIONS",
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_fBZPru1lQ0EvkSDKrIUzQA",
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
          "toolUseId": "tooluse_fBZPru1lQ0EvkSDKrIUzQA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-VAT-EXCEPTIONS",
                  "title": "الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:54:27.133411+00:00",
                  "sha256": "47376b14b2480d3de10c21ac7a63dba15c00300c444ba32206119a9fd699fd74",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 18,
                  "page_line_counts": [
                    4,
                    21,
                    24,
                    16,
                    29,
                    18,
                    27,
                    31,
                    33,
                    20,
                    30,
                    27,
                    23,
                    23,
                    26,
                    30,
                    23,
                    14
                  ]
                },
                "page": 18,
                "total_lines": 14,
                "start_line": 1,
                "end_line": 14,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "قائمة التحقق من الطلب"
                  },
                  {
                    "line": 2,
                    "text": "قبل تقديم طلب استثناء إداري لضريبة القيمة المضافة ،يرجى استخدام قائمة التحقق اآلتية:"
                  },
                  {
                    "line": 3,
                    "text": "مقدّم الطلب مسجّل في ضريبة القيمة المضافة.       "
                  },
                  {
                    "line": 4,
                    "text": "يتم تقديم الطلب من قِبل شخص مؤ ّهل( .راجع القسم )3.2        "
                  },
                  {
                    "line": 5,
                    "text": "الطلب متعلّق بحالة مؤ ّهلة( .راجع القسم )3.3    "
                  },
                  {
                    "line": 6,
                    "text": "تم تحميل خطاب رسمي يتضمن جميع التفاصيل المشار إليها في القسم  ،4.2مطبوع على األوراق الرسمية للمسجّل وموقّع من             "
                  },
                  {
                    "line": 7,
                    "text": "خول بالتوقيع."
                  },
                  {
                    "line": 8,
                    "text": "قِبل الم ّ"
                  },
                  {
                    "line": 9,
                    "text": "تم تحميل أدلة ثبوتية تثبت عدم قدرة المسجّل على الوفاء بالتزامات قانونية و/أو إدارية محدّدة.   "
                  },
                  {
                    "line": 10,
                    "text": "تم تحميل مستندات بديلة يقصد استخدامها كأدلة داعمة بدال من المستندات المطلوبة.       "
                  },
                  {
                    "line": 11,
                    "text": "تم التأكد من أن أنواع المستندات هي  ،PDFو ،DOCو ،XLSو ،XLSXو ،JPGو ،PNGو.JPEG                             "
                  },
                  {
                    "line": 12,
                    "text": "تم التأكد من أن حجم الملف اإلجمالي أقل من  15ميجابايت.        "
                  },
                  {
                    "line": 13,
                    "text": "في حالة الرد على طلب معلومات إضافية ،يتم تقديم الرد خالل ( )40يوم عمل.           "
                  },
                  {
                    "line": 14,
                    "text": "18                                                  دليل ضريبة القيمة المضافة | االستثناءات اإلدارية | VATGEX1"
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
    "input_tokens": 36997,
    "output_tokens": 8647,
    "total_tokens": 45644,
    "provider_total_tokens": 45644,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35825,
    "cache_write_input_tokens": 1171
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 81.73937912900146
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعلومات اللازمة. سأُعِدّ الآن الملفَّين وأحفظهما معاً في حزمة واحدة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "vatgex1-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل اختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة – الإمارات\\n\\n> المصدر: دليل VATGEX1 \\\"الاستثناءات الإدارية لضريبة القيمة المضافة\\\"، الهيئة الاتحادية للضرائب، ديسمبر 2025.\\n\\n---\\n\\n## 1. ما هو الاستثناء الإداري؟\\n\\nالاستثناء الإداري لضريبة القيمة المضافة هو آلية تمنح المسجَّلين استثناءات بموجب قانون ضريبة القيمة المضافة ولائحته التنفيذية. لا يُعدّ هذا الدليل نصًّا ملزمًا قانونًا، إنما يُساعد في فهم التشريعات وتطبيقها.\\n\\n---\\n\\n## 2. نطاق الاستثناءات الإدارية المتاحة (الحالات المؤهَّلة فقط)\\n\\nتقتصر الاستثناءات الإدارية على أربع فئات حصرية:\\n\\n| # | الفئة | المرجع التشريعي |\\n|---|-------|-----------------|\\n| 1 | إصدار الفاتورة الضريبية وتفاصيلها | البند (7) من المادة (59) من اللائحة التنفيذية |\\n| 2 | إصدار الإشعار الدائن الضريبي وتفاصيله | البند (2) من المادة (60) من اللائحة التنفيذية |\\n| 3 | الأدلة البديلة لإثبات تصدير السلع | البند (6) من المادة (30) من اللائحة التنفيذية |\\n| 4 | تمديد مهلة تصدير السلع (90 يومًا) | البند (7) من المادة (30) من اللائحة التنفيذية |\\n\\n### ⚠️ مسارات خارج النطاق – لا تُقدَّم كاستثناء إداري\\n\\n| الطلب | المسار الصحيح |\\n|-------|---------------|\\n| تغيير دورة الفترة الضريبية أو طولها | مباشرةً عبر بوابة إمارات تاكس (لا حاجة لاستثناء إداري) |\\n| الإعفاء من الغرامات الإدارية | المادة (50) من قانون الإجراءات الضريبية – مسار مستقل |\\n| استرداد ضريبة القيمة المضافة | المادة (74) من قانون ضريبة القيمة المضافة – طلب استرداد منفصل |\\n| الاستثناء من التسجيل | ضمن إجراءات التسجيل أو تعديله – ليس استثناءً إداريًّا |\\n\\n---\\n\\n## 3. الأهلية – مَن يحق له التقديم؟\\n\\n### 3.1 الشرط الأساسي\\nيجب أن يكون مقدّم الطلب **مسجَّلًا** لأغراض ضريبة القيمة المضافة (أي صادر له رقم تسجيل ضريبي).\\n\\n### 3.2 مَن يُقدِّم الطلب؟ (التمثيل المقبول)\\n\\n| المُقدِّم | الشرط |\\n|-----------|-------|\\n| المسجَّل نفسه (شخص طبيعي) أو المُخوَّل بالتوقيع عن شخص اعتباري | مقبول مباشرةً |\\n| الوكيل الضريبي المُعيَّن | يجب أن يكون مقيَّدًا **للضرائب غير المباشرة** (ضريبة القيمة المضافة)، وليس للضريبة المباشرة فقط |\\n| الممثل القانوني المُعيَّن من المحكمة | مقبول (وليّ/وصيّ/قيّم/أمين تفليسة) |\\n| في حالة المجموعة الضريبية | يجب أن يُقدِّم الطلب المُخوَّل بالتوقيع عن **العضو الممثِّل** للمجموعة أو الوكيل الضريبي المُعيَّن لها |\\n\\n### 3.3 حالات الرفض المتعلقة بالتمثيل (أخطاء شائعة)\\n- شخص طبيعي يُقدِّم طلبًا عن شخص اعتباري.\\n- عضو في مجموعة ضريبية غير العضو الممثِّل.\\n- مستشار ضريبي أو وكيل مقيَّد فقط للضريبة المباشرة (ضريبة الشركات).\\n- شخص غير مسجَّل لضريبة القيمة المضافة في الدولة.\\n\\n---\\n\\n## 4. مقارنة المسارات الأربعة\\n\\n### 4.1 الفاتورة الضريبية (تعديل بيانات الفاتورة)\\n\\n**السيناريوهات:**\\n- (أ) طلب عدم إدراج تفاصيل محددة واردة في البندين (1) و(2) من المادة (59) من اللائحة التنفيذية عند إصدار الفواتير.\\n- (ب) طلب عدم الالتزام بإصدار و/أو تسليم فواتير ضريبية في حالات محددة (بما يشمل الفواتير التي يُصدرها المسجَّل لنفسه عند تلقّي الخدمات المعنية).\\n\\n**شروط الأهلية:**\\n- توفُّر سجلات كافية لإثبات بيانات التوريد.\\n- تقديم تبرير معقول يوضّح لماذا يكون من غير العملي الامتثال.\\n\\n**تنبيه خاص – الفوترة الإلكترونية:** تنتهي صلاحية قرارات الاستثناء المتعلقة بمحتوى الفواتير أو الالتزام بإصدارها **عند تطبيق نظام الفوترة الإلكترونية**، إذ سيُوجَب آنذاك على الخاضع للضريبة إصدار فواتير إلكترونية.\\n\\n---\\n\\n### 4.2 الإشعار الدائن الضريبي (تعديل بياناته)\\n\\n**السيناريوهات:**\\n- (أ) طلب عدم إدراج جميع التفاصيل المحددة في البند (1) من المادة (60) من اللائحة التنفيذية عند إصدار الإشعارات الدائنة.\\n- (ب) طلب عدم الالتزام بإصدار و/أو تسليم إشعارات دائنة ضريبية في حالات محددة.\\n\\n**شروط الأهلية:**\\n- توفُّر سجلات حالية أو مستقبلية كافية لإثبات بيانات التوريد.\\n- تقديم تبرير معقول يوضّح عدم عملية الامتثال.\\n\\n**تنبيه خاص – الفوترة الإلكترونية:** يُطبَّق عليها ذات الحكم – تنتهي الصلاحية عند تطبيق نظام الفوترة الإلكترونية.\\n\\n---\\n\\n### 4.3 الأدلة البديلة لإثبات تصدير السلع\\n\\n**السيناريو:** لا يستطيع المسجَّل الحصول على أيٍّ من مجموعات المستندات المطلوبة قانونًا لإثبات التصدير.\\n\\n**المستندات القانونية المطلوبة اعتبارًا من 15 نوفمبر 2024 (إحدى المجموعات الثلاث):**\\n1. بيان جمركي + دليل تجاري (بوليصة شحن جوي/بحري/بري أو مانيفست)، أو\\n2. شهادة شحن + دليل رسمي (شهادة تصدير جمركية)، أو\\n3. بيان جمركي يُثبت الوضع المُعلَّق للرسوم الجمركية.\\n\\n**تنبيه تاريخي هام:** التعديل لا يسري بأثر رجعي؛ التصديرات قبل 15 نوفمبر 2024 تستلزم الاحتفاظ بكلٍّ من الدليل الرسمي والدليل التجاري معًا.\\n\\n**شروط الطلب:**\\n- تقديم أسباب عدم إمكانية الحصول على المستندات المطلوبة.\\n- تقديم عينة من المستندات المقترحة كأدلة بديلة.\\n\\n**صلاحية الهيئة:** تحديد الأدلة البديلة بحسب طبيعة التصدير وطبيعة السلع.\\n\\n---\\n\\n### 4.4 تمديد مهلة تصدير السلع\\n\\n**السيناريو:** لم تتمكن السلع من مغادرة الدولة خلال 90 يومًا من تاريخ التوريد بسبب ظروف خارجة عن الإرادة.\\n\\n**شروط الطلب (يُقدَّم أحدهما أو كلاهما):**\\n- أدلة تُثبت وجود ظروف خارجة عن إرادة كلٍّ من المورد ومستلم السلع حالت دون التصدير خلال 90 يومًا.\\n- دليل يُثبت عدم إمكانية تصدير السلع (أو صنف منها) بسبب طبيعة التوريد خلال 90 يومًا.\\n\\n**تنبيه:** هذه الفئة ذات طبيعة عاجلة، وتؤثر على التجارة الدولية، لذلك تنظر فيها الهيئة خلال 25 يوم عمل (لا 45).\\n\\n---\\n\\n## 5. المستندات الداعمة المطلوبة (مشتركة لجميع الفئات)\\n\\n### الخطاب الرسمي الإلزامي\\nيجب أن يكون مطبوعًا على الأوراق الرسمية للمسجَّل وموقَّعًا من المُخوَّل بالتوقيع، ويتضمن:\\n1. خلفية عمليات الأعمال (هل النشاط داخل البر الرئيسي أم منطقة محددة).\\n2. تفاصيل الفئة المطلوبة.\\n3. شرح أسباب عدم إمكانية الوفاء بالالتزام (الظروف التي تجعله غير عملي أو غير ممكن).\\n4. إقرار بصحة ودقة المعلومات.\\n5. تاريخ السريان المطلوب في حال الموافقة.\\n\\n### المستندات الإضافية\\n- مستند ثبوتي يُثبت عدم القدرة على الوفاء بالالتزامات.\\n- المستندات البديلة المقترحة.\\n\\n### صيغ الملفات المقبولة\\nPDF، DOC، XLS، XLSX، JPG، PNG، JPEG — بحدٍّ أقصى **15 ميجابايت** لحجم الملف.\\n\\n---\\n\\n## 6. مسار تقديم الطلب (إمارات تاكس)\\n\\n```\\nلوحة التحكم → حساب الخاضع للضريبة (عرض)\\n→ ضريبة القيمة المضافة → خدمات أخرى\\n→ استثناءات إدارية لضريبة القيمة المضافة (عرض)\\n→ طلب جديد → استمرار → إكمال الطلب\\n```\\n\\n---\\n\\n## 7. المواعيد والمدد الزمنية\\n\\n### 7.1 مسودة الطلب (لم يُقدَّم بعد)\\n| الحدث | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| إرسال تذكير باستكمال المسودة | بعد 20 يوم عمل | أيام عمل | تاريخ **بدء** الطلب |\\n| إغلاق المسودة تلقائيًّا | بعد 40 يوم عمل | أيام عمل | تاريخ **بدء** الطلب |\\n\\n> **يوم العمل:** أي يوم من الأسبوع باستثناء نهايات الأسبوع والعطلات الرسمية للحكومة الاتحادية.\\n\\n### 7.2 الرد على الطلب المقدَّم\\n| الفئة | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| تمديد فترة التصدير | 25 يوم عمل | أيام عمل | تاريخ **تقديم** الطلب |\\n| جميع الفئات الأخرى | 45 يوم عمل | أيام عمل | تاريخ **تقديم** الطلب |\\n\\n> إذا كان من المرجح تجاوز هذه المدد، تُبلِّغ الهيئة مقدّم الطلب بالتمديد.\\n\\n### 7.3 طلب معلومات إضافية\\n| الحدث | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| الرد على طلب معلومات إضافية | 40 يوم عمل | أيام عمل | تاريخ **إرسال** طلب المعلومات الإضافية من الهيئة |\\n| إغلاق الطلب عند عدم الرد | نهاية الـ 40 يوم | — | — |\\n\\n> **أثر طلب المعلومات الإضافية:** بعد تقديم المعلومات المطلوبة كاملةً، تبدأ الهيئة **من جديد** مدة 25 أو 45 يوم عمل (بحسب الفئة) للردّ على الطلب المحدَّث. أي أن المدة لا تُحتسَب من تاريخ الطلب الأصلي، بل تُعاد من تاريخ استيفاء المعلومات.\\n\\n### ⚠️ تنبيه: لا تاريخ استحقاق فعلي دون تاريخ بدء\\nالمدد المذكورة أعلاه كلها نسبية (تُحسَب من تاريخ بدء محدد). لا يمكن تحديد يوم انتهاء فعلي بالتاريخ إلا بعد معرفة تاريخ البدء الفعلي لكل حالة على حدة.\\n\\n---\\n\\n## 8. الفرق بين استلام الطلب والموافقة عليه\\n\\n| المرحلة | المعنى | ما يترتب عليه |\\n|---------|--------|---------------|\\n| **استلام الطلب** (Receipt) | تأكيد وصول الطلب للهيئة عبر البوابة | تبدأ ساعة مدة الرد (25 أو 45 يوم عمل) |\\n| **قبول الطلب للمعالجة** | الهيئة تتحقق أن الطلب مقدَّم من شخص مؤهَّل في حالة مؤهَّلة | إذا لم يُستوفَ الشرط: رفض فوري |\\n| **طلب معلومات إضافية** | الهيئة تطلب بيانات ناقصة | تتوقف المعالجة؛ الردّ خلال 40 يوم عمل أو يُغلَق الطلب |\\n| **قرار الموافقة** (Approval) | قرار صريح بمنح الاستثناء مع الشروط وتاريخ السريان | يبدأ الاستثناء من تاريخ القرار ما لم ينصّ على خلاف ذلك |\\n| **قرار الرفض** | قرار برفض الطلب مع الأسباب | لا يُمنح الاستثناء |\\n\\n> القرار يظهر على لوحة التحكم في بوابة إمارات تاكس و/أو يُرسَل بالبريد الإلكتروني المسجَّل.\\n\\n---\\n\\n## 9. فترة سريان القرار واستمراريته\\n\\n### 9.1 القاعدة العامة\\n- تسري قرارات الاستثناء الإداري من **تاريخ صدور القرار** ولمدة **ثلاث سنوات**.\\n- يجوز لمقدّم الطلب طلب سريان الاستثناء من **تاريخ سابق** يصل إلى **خمس سنوات** قبل تاريخ تقديم الطلب.\\n- للأدلة البديلة للتصدير: يجوز للهيئة تحديد فترة أقصر بحسب طبيعة التصدير والسلع.\\n\\n### 9.2 شروط انتهاء القرار قبل مدته\\n| الحالة | الأثر |\\n|--------|-------|\\n| إلغاء أو تعديل التشريع موضوع القرار | يتوقف القرار بتاريخ نفاذ التعديل/الإلغاء |\\n| تطبيق نظام الفوترة الإلكترونية (للفواتير والإشعارات الدائنة) | تنتهي صلاحية القرار تلقائيًّا عند التطبيق |\\n\\n### 9.3 التجديد\\n- يُقدَّم طلب استثناء إداري **جديد** مع الإشارة إلى القرار السابق.\\n- يجب تقديمه **قبل انتهاء** صلاحية القرار الحالي للاستمرار في الاستخدام دون انقطاع.\\n\\n### 9.4 نطاق القرار\\nالقرار يُعالج فقط المسألة المحددة الصادر بشأنها ولا يُقدِّم توضيحًا ضريبيًّا عامًّا.\\n\\n---\\n\\n## 10. مخطط اتخاذ القرار – اختيار المسار الصحيح\\n\\n```\\nهل الطلب يتعلق بـ:\\n│\\n├─ تعديل بيانات فاتورة ضريبية أو الإعفاء من إصدارها؟\\n│   → مسار: الفئة (1) – الفواتير الضريبية\\n│\\n├─ تعديل بيانات إشعار دائن أو الإعفاء من إصداره؟\\n│   → مسار: الفئة (2) – الإشعارات الدائنة الضريبية\\n│\\n├─ إثبات تصدير السلع بوثائق بديلة غير المعتادة؟\\n│   → مسار: الفئة (3) – الأدلة البديلة للتصدير\\n│\\n├─ تجاوز مهلة الـ90 يومًا لتصدير السلع؟\\n│   → مسار: الفئة (4) – تمديد فترة التصدير [أسرع رد: 25 يوم عمل]\\n│\\n├─ تغيير دورة الفترة الضريبية أو طولها؟\\n│   → ليس استثناءً إداريًّا → بوابة إمارات تاكس مباشرةً\\n│\\n├─ إعفاء من غرامات إدارية؟\\n│   → ليس في النطاق → المادة (50) من قانون الإجراءات الضريبية\\n│\\n├─ استرداد ضريبة القيمة المضافة؟\\n│   → ليس في النطاق → طلب استرداد منفصل (المادة 74)\\n│\\n└─ استثناء من التسجيل؟\\n    → ليس في النطاق → ضمن إجراءات التسجيل\\n```\\n\\n---\\n\\n## 11. قائمة مراجعة سريعة قبل التقديم\\n\\n- [ ] المقدِّم مسجَّل في ضريبة القيمة المضافة.\\n- [ ] الطلب مقدَّم من شخص مؤهَّل (راجع القسم 3).\\n- [ ] الطلب يقع ضمن إحدى الفئات الأربع المؤهَّلة.\\n- [ ] الخطاب الرسمي مُحمَّل (أوراق رسمية، توقيع المُخوَّل، جميع التفاصيل).\\n- [ ] المستندات الثبوتية مُحمَّلة (عجز عن الالتزام + البديل المقترح).\\n- [ ] أنواع الملفات مقبولة (PDF/DOC/XLS/XLSX/JPG/PNG/JPEG).\\n- [ ] حجم الملف الإجمالي أقل من 15 ميجابايت.\\n- [ ] الفئة المختارة في البوابة تتطابق مع الطلب الفعلي (لا تخلط الفئات).\\n- [ ] في حالة المجموعة الضريبية: المُقدِّم هو المُخوَّل عن العضو الممثِّل أو وكيله الضريبي.\\n\\n---\\n\\n## 12. مصادر التشريع\\n\\n| الاختصار | الوثيقة |\\n|----------|---------|\\n| قانون ضريبة القيمة المضافة | المرسوم بقانون اتحادي رقم (8) لسنة 2017 وتعديلاته |\\n| قانون الإجراءات الضريبية | المرسوم بقانون اتحادي رقم (28) لسنة 2022 وتعديلاته |\\n| اللائحة التنفيذية | قرار مجلس الوزراء رقم (52) لسنة 2017 وتعديلاته |\\n| اللائحة التنفيذية للإجراءات الضريبية | قرار مجلس الوزراء رقم (74) لسنة 2023 |\\n| قرار الهيئة رقم (2) | قرار الهيئة الاتحادية للضرائب رقم (2) لسنة 2025 (سياسة التوضيحات والتوجيهات) |\\n\\n---\\n\\n*دليل مُعَدّ استنادًا إلى VATGEX1 (ديسمبر 2025). يخضع الدليل المصدر للتغيير دون إشعار مسبق.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"VATGEX1 – الاستثناءات الإدارية لضريبة القيمة المضافة، الهيئة الاتحادية للضرائب، ديسمبر 2025\\\",\\n  \\\"_notes\\\": {\\n    \\\"day_type\\\": \\\"جميع المدد الواردة أدناه بأيام عمل (تستثني نهايات الأسبوع والعطلات الرسمية الاتحادية).\\\",\\n    \\\"draft_reminder_start\\\": \\\"تُحسَب من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يُقدَّم بعد).\\\",\\n    \\\"draft_close_start\\\": \\\"تُحسَب من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يُقدَّم بعد).\\\",\\n    \\\"additional_info_start\\\": \\\"تُحسَب من تاريخ إرسال طلب المعلومات الإضافية من قِبَل الهيئة.\\\",\\n    \\\"additional_info_effect\\\": \\\"بعد استلام المعلومات الإضافية كاملةً، تبدأ الهيئة من جديد مدة 25 أو 45 يوم عمل (بحسب الفئة) للردّ. المدة لا تتراكم على المدة الأصلية.\\\",\\n    \\\"export_extension_response_start\\\": \\\"تُحسَب من تاريخ تقديم الطلب (حالة التمديد فئة 4 – طبيعتها عاجلة).\\\",\\n    \\\"other_response_start\\\": \\\"تُحسَب من تاريخ تقديم الطلب (جميع فئات الاستثناء الإداري الأخرى).\\\",\\n    \\\"no_actual_due_date_warning\\\": \\\"لا يمكن تحديد تاريخ استحقاق فعلي دون معرفة تاريخ البدء لكل حالة.\\\",\\n    \\\"export_evidence_change_date_note\\\": \\\"اعتبارًا من هذا التاريخ تغيّرت متطلبات إثبات التصدير؛ يكفي اقتناء إحدى مجموعات المستندات الثلاث البديلة. التعديل غير رجعي.\\\",\\n    \\\"period_change_uses_exception_note\\\": \\\"منذ يونيو 2023 يمكن تغيير دورة/طول الفترة الضريبية مباشرةً عبر البوابة، ولا يُستخدم الاستثناء الإداري لذلك.\\\",\\n    \\\"penalty_waiver_in_scope_note\\\": \\\"الإعفاء من الغرامات الإدارية مذكور صراحةً خارج نطاق الاستثناءات الإدارية (المادة 50 من قانون الإجراءات الضريبية).\\\",\\n    \\\"refund_in_scope_note\\\": \\\"الاسترداد مذكور صراحةً خارج نطاق الاستثناءات الإدارية (المادة 74 من قانون ضريبة القيمة المضافة).\\\",\\n    \\\"personal_approval_note\\\": \\\"لا يوجد في الدليل نص يُقرّ بموافقة شخصية بعينها؛ القيمة null تعكس غياب هذا القرار في المستند.\\\"\\n  },\\n  \\\"original_export_window_days\\\": 90,\\n  \\\"draft_reminder_workdays\\\": 20,\\n  \\\"draft_close_workdays\\\": 40,\\n  \\\"additional_info_workdays\\\": 40,\\n  \\\"export_extension_response_workdays\\\": 25,\\n  \\\"other_response_workdays\\\": 45,\\n  \\\"period_change_uses_exception\\\": false,\\n  \\\"penalty_waiver_in_scope\\\": false,\\n  \\\"refund_in_scope\\\": false,\\n  \\\"export_evidence_change_date\\\": \\\"2024-11-15\\\",\\n  \\\"personal_approval\\\": null\\n}\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_RKF5YdBoO7SHKaWZni8ZHf",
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
        "inputTokens": 1171,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35825,
    "cacheReadInputTokens": 35825,
    "cacheWriteInputTokenCount": 1171,
    "cacheWriteInputTokens": 1171,
    "inputTokens": 1,
    "outputTokens": 8647,
    "serverToolUsage": {},
    "totalTokens": 45644
  },
  "metrics": {
    "latencyMs": 81249
  }
}
````

### Model text, verbatim

الآن لديّ كل المعلومات اللازمة. سأُعِدّ الآن الملفَّين وأحفظهما معاً في حزمة واحدة.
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

````json
[
  {
    "content": [
      {
        "text": "الآن لديّ كل المعلومات اللازمة. سأُعِدّ الآن الملفَّين وأحفظهما معاً في حزمة واحدة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "vatgex1-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل اختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة – الإمارات\\n\\n> المصدر: دليل VATGEX1 \\\"الاستثناءات الإدارية لضريبة القيمة المضافة\\\"، الهيئة الاتحادية للضرائب، ديسمبر 2025.\\n\\n---\\n\\n## 1. ما هو الاستثناء الإداري؟\\n\\nالاستثناء الإداري لضريبة القيمة المضافة هو آلية تمنح المسجَّلين استثناءات بموجب قانون ضريبة القيمة المضافة ولائحته التنفيذية. لا يُعدّ هذا الدليل نصًّا ملزمًا قانونًا، إنما يُساعد في فهم التشريعات وتطبيقها.\\n\\n---\\n\\n## 2. نطاق الاستثناءات الإدارية المتاحة (الحالات المؤهَّلة فقط)\\n\\nتقتصر الاستثناءات الإدارية على أربع فئات حصرية:\\n\\n| # | الفئة | المرجع التشريعي |\\n|---|-------|-----------------|\\n| 1 | إصدار الفاتورة الضريبية وتفاصيلها | البند (7) من المادة (59) من اللائحة التنفيذية |\\n| 2 | إصدار الإشعار الدائن الضريبي وتفاصيله | البند (2) من المادة (60) من اللائحة التنفيذية |\\n| 3 | الأدلة البديلة لإثبات تصدير السلع | البند (6) من المادة (30) من اللائحة التنفيذية |\\n| 4 | تمديد مهلة تصدير السلع (90 يومًا) | البند (7) من المادة (30) من اللائحة التنفيذية |\\n\\n### ⚠️ مسارات خارج النطاق – لا تُقدَّم كاستثناء إداري\\n\\n| الطلب | المسار الصحيح |\\n|-------|---------------|\\n| تغيير دورة الفترة الضريبية أو طولها | مباشرةً عبر بوابة إمارات تاكس (لا حاجة لاستثناء إداري) |\\n| الإعفاء من الغرامات الإدارية | المادة (50) من قانون الإجراءات الضريبية – مسار مستقل |\\n| استرداد ضريبة القيمة المضافة | المادة (74) من قانون ضريبة القيمة المضافة – طلب استرداد منفصل |\\n| الاستثناء من التسجيل | ضمن إجراءات التسجيل أو تعديله – ليس استثناءً إداريًّا |\\n\\n---\\n\\n## 3. الأهلية – مَن يحق له التقديم؟\\n\\n### 3.1 الشرط الأساسي\\nيجب أن يكون مقدّم الطلب **مسجَّلًا** لأغراض ضريبة القيمة المضافة (أي صادر له رقم تسجيل ضريبي).\\n\\n### 3.2 مَن يُقدِّم الطلب؟ (التمثيل المقبول)\\n\\n| المُقدِّم | الشرط |\\n|-----------|-------|\\n| المسجَّل نفسه (شخص طبيعي) أو المُخوَّل بالتوقيع عن شخص اعتباري | مقبول مباشرةً |\\n| الوكيل الضريبي المُعيَّن | يجب أن يكون مقيَّدًا **للضرائب غير المباشرة** (ضريبة القيمة المضافة)، وليس للضريبة المباشرة فقط |\\n| الممثل القانوني المُعيَّن من المحكمة | مقبول (وليّ/وصيّ/قيّم/أمين تفليسة) |\\n| في حالة المجموعة الضريبية | يجب أن يُقدِّم الطلب المُخوَّل بالتوقيع عن **العضو الممثِّل** للمجموعة أو الوكيل الضريبي المُعيَّن لها |\\n\\n### 3.3 حالات الرفض المتعلقة بالتمثيل (أخطاء شائعة)\\n- شخص طبيعي يُقدِّم طلبًا عن شخص اعتباري.\\n- عضو في مجموعة ضريبية غير العضو الممثِّل.\\n- مستشار ضريبي أو وكيل مقيَّد فقط للضريبة المباشرة (ضريبة الشركات).\\n- شخص غير مسجَّل لضريبة القيمة المضافة في الدولة.\\n\\n---\\n\\n## 4. مقارنة المسارات الأربعة\\n\\n### 4.1 الفاتورة الضريبية (تعديل بيانات الفاتورة)\\n\\n**السيناريوهات:**\\n- (أ) طلب عدم إدراج تفاصيل محددة واردة في البندين (1) و(2) من المادة (59) من اللائحة التنفيذية عند إصدار الفواتير.\\n- (ب) طلب عدم الالتزام بإصدار و/أو تسليم فواتير ضريبية في حالات محددة (بما يشمل الفواتير التي يُصدرها المسجَّل لنفسه عند تلقّي الخدمات المعنية).\\n\\n**شروط الأهلية:**\\n- توفُّر سجلات كافية لإثبات بيانات التوريد.\\n- تقديم تبرير معقول يوضّح لماذا يكون من غير العملي الامتثال.\\n\\n**تنبيه خاص – الفوترة الإلكترونية:** تنتهي صلاحية قرارات الاستثناء المتعلقة بمحتوى الفواتير أو الالتزام بإصدارها **عند تطبيق نظام الفوترة الإلكترونية**، إذ سيُوجَب آنذاك على الخاضع للضريبة إصدار فواتير إلكترونية.\\n\\n---\\n\\n### 4.2 الإشعار الدائن الضريبي (تعديل بياناته)\\n\\n**السيناريوهات:**\\n- (أ) طلب عدم إدراج جميع التفاصيل المحددة في البند (1) من المادة (60) من اللائحة التنفيذية عند إصدار الإشعارات الدائنة.\\n- (ب) طلب عدم الالتزام بإصدار و/أو تسليم إشعارات دائنة ضريبية في حالات محددة.\\n\\n**شروط الأهلية:**\\n- توفُّر سجلات حالية أو مستقبلية كافية لإثبات بيانات التوريد.\\n- تقديم تبرير معقول يوضّح عدم عملية الامتثال.\\n\\n**تنبيه خاص – الفوترة الإلكترونية:** يُطبَّق عليها ذات الحكم – تنتهي الصلاحية عند تطبيق نظام الفوترة الإلكترونية.\\n\\n---\\n\\n### 4.3 الأدلة البديلة لإثبات تصدير السلع\\n\\n**السيناريو:** لا يستطيع المسجَّل الحصول على أيٍّ من مجموعات المستندات المطلوبة قانونًا لإثبات التصدير.\\n\\n**المستندات القانونية المطلوبة اعتبارًا من 15 نوفمبر 2024 (إحدى المجموعات الثلاث):**\\n1. بيان جمركي + دليل تجاري (بوليصة شحن جوي/بحري/بري أو مانيفست)، أو\\n2. شهادة شحن + دليل رسمي (شهادة تصدير جمركية)، أو\\n3. بيان جمركي يُثبت الوضع المُعلَّق للرسوم الجمركية.\\n\\n**تنبيه تاريخي هام:** التعديل لا يسري بأثر رجعي؛ التصديرات قبل 15 نوفمبر 2024 تستلزم الاحتفاظ بكلٍّ من الدليل الرسمي والدليل التجاري معًا.\\n\\n**شروط الطلب:**\\n- تقديم أسباب عدم إمكانية الحصول على المستندات المطلوبة.\\n- تقديم عينة من المستندات المقترحة كأدلة بديلة.\\n\\n**صلاحية الهيئة:** تحديد الأدلة البديلة بحسب طبيعة التصدير وطبيعة السلع.\\n\\n---\\n\\n### 4.4 تمديد مهلة تصدير السلع\\n\\n**السيناريو:** لم تتمكن السلع من مغادرة الدولة خلال 90 يومًا من تاريخ التوريد بسبب ظروف خارجة عن الإرادة.\\n\\n**شروط الطلب (يُقدَّم أحدهما أو كلاهما):**\\n- أدلة تُثبت وجود ظروف خارجة عن إرادة كلٍّ من المورد ومستلم السلع حالت دون التصدير خلال 90 يومًا.\\n- دليل يُثبت عدم إمكانية تصدير السلع (أو صنف منها) بسبب طبيعة التوريد خلال 90 يومًا.\\n\\n**تنبيه:** هذه الفئة ذات طبيعة عاجلة، وتؤثر على التجارة الدولية، لذلك تنظر فيها الهيئة خلال 25 يوم عمل (لا 45).\\n\\n---\\n\\n## 5. المستندات الداعمة المطلوبة (مشتركة لجميع الفئات)\\n\\n### الخطاب الرسمي الإلزامي\\nيجب أن يكون مطبوعًا على الأوراق الرسمية للمسجَّل وموقَّعًا من المُخوَّل بالتوقيع، ويتضمن:\\n1. خلفية عمليات الأعمال (هل النشاط داخل البر الرئيسي أم منطقة محددة).\\n2. تفاصيل الفئة المطلوبة.\\n3. شرح أسباب عدم إمكانية الوفاء بالالتزام (الظروف التي تجعله غير عملي أو غير ممكن).\\n4. إقرار بصحة ودقة المعلومات.\\n5. تاريخ السريان المطلوب في حال الموافقة.\\n\\n### المستندات الإضافية\\n- مستند ثبوتي يُثبت عدم القدرة على الوفاء بالالتزامات.\\n- المستندات البديلة المقترحة.\\n\\n### صيغ الملفات المقبولة\\nPDF، DOC، XLS، XLSX، JPG، PNG، JPEG — بحدٍّ أقصى **15 ميجابايت** لحجم الملف.\\n\\n---\\n\\n## 6. مسار تقديم الطلب (إمارات تاكس)\\n\\n```\\nلوحة التحكم → حساب الخاضع للضريبة (عرض)\\n→ ضريبة القيمة المضافة → خدمات أخرى\\n→ استثناءات إدارية لضريبة القيمة المضافة (عرض)\\n→ طلب جديد → استمرار → إكمال الطلب\\n```\\n\\n---\\n\\n## 7. المواعيد والمدد الزمنية\\n\\n### 7.1 مسودة الطلب (لم يُقدَّم بعد)\\n| الحدث | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| إرسال تذكير باستكمال المسودة | بعد 20 يوم عمل | أيام عمل | تاريخ **بدء** الطلب |\\n| إغلاق المسودة تلقائيًّا | بعد 40 يوم عمل | أيام عمل | تاريخ **بدء** الطلب |\\n\\n> **يوم العمل:** أي يوم من الأسبوع باستثناء نهايات الأسبوع والعطلات الرسمية للحكومة الاتحادية.\\n\\n### 7.2 الرد على الطلب المقدَّم\\n| الفئة | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| تمديد فترة التصدير | 25 يوم عمل | أيام عمل | تاريخ **تقديم** الطلب |\\n| جميع الفئات الأخرى | 45 يوم عمل | أيام عمل | تاريخ **تقديم** الطلب |\\n\\n> إذا كان من المرجح تجاوز هذه المدد، تُبلِّغ الهيئة مقدّم الطلب بالتمديد.\\n\\n### 7.3 طلب معلومات إضافية\\n| الحدث | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| الرد على طلب معلومات إضافية | 40 يوم عمل | أيام عمل | تاريخ **إرسال** طلب المعلومات الإضافية من الهيئة |\\n| إغلاق الطلب عند عدم الرد | نهاية الـ 40 يوم | — | — |\\n\\n> **أثر طلب المعلومات الإضافية:** بعد تقديم المعلومات المطلوبة كاملةً، تبدأ الهيئة **من جديد** مدة 25 أو 45 يوم عمل (بحسب الفئة) للردّ على الطلب المحدَّث. أي أن المدة لا تُحتسَب من تاريخ الطلب الأصلي، بل تُعاد من تاريخ استيفاء المعلومات.\\n\\n### ⚠️ تنبيه: لا تاريخ استحقاق فعلي دون تاريخ بدء\\nالمدد المذكورة أعلاه كلها نسبية (تُحسَب من تاريخ بدء محدد). لا يمكن تحديد يوم انتهاء فعلي بالتاريخ إلا بعد معرفة تاريخ البدء الفعلي لكل حالة على حدة.\\n\\n---\\n\\n## 8. الفرق بين استلام الطلب والموافقة عليه\\n\\n| المرحلة | المعنى | ما يترتب عليه |\\n|---------|--------|---------------|\\n| **استلام الطلب** (Receipt) | تأكيد وصول الطلب للهيئة عبر البوابة | تبدأ ساعة مدة الرد (25 أو 45 يوم عمل) |\\n| **قبول الطلب للمعالجة** | الهيئة تتحقق أن الطلب مقدَّم من شخص مؤهَّل في حالة مؤهَّلة | إذا لم يُستوفَ الشرط: رفض فوري |\\n| **طلب معلومات إضافية** | الهيئة تطلب بيانات ناقصة | تتوقف المعالجة؛ الردّ خلال 40 يوم عمل أو يُغلَق الطلب |\\n| **قرار الموافقة** (Approval) | قرار صريح بمنح الاستثناء مع الشروط وتاريخ السريان | يبدأ الاستثناء من تاريخ القرار ما لم ينصّ على خلاف ذلك |\\n| **قرار الرفض** | قرار برفض الطلب مع الأسباب | لا يُمنح الاستثناء |\\n\\n> القرار يظهر على لوحة التحكم في بوابة إمارات تاكس و/أو يُرسَل بالبريد الإلكتروني المسجَّل.\\n\\n---\\n\\n## 9. فترة سريان القرار واستمراريته\\n\\n### 9.1 القاعدة العامة\\n- تسري قرارات الاستثناء الإداري من **تاريخ صدور القرار** ولمدة **ثلاث سنوات**.\\n- يجوز لمقدّم الطلب طلب سريان الاستثناء من **تاريخ سابق** يصل إلى **خمس سنوات** قبل تاريخ تقديم الطلب.\\n- للأدلة البديلة للتصدير: يجوز للهيئة تحديد فترة أقصر بحسب طبيعة التصدير والسلع.\\n\\n### 9.2 شروط انتهاء القرار قبل مدته\\n| الحالة | الأثر |\\n|--------|-------|\\n| إلغاء أو تعديل التشريع موضوع القرار | يتوقف القرار بتاريخ نفاذ التعديل/الإلغاء |\\n| تطبيق نظام الفوترة الإلكترونية (للفواتير والإشعارات الدائنة) | تنتهي صلاحية القرار تلقائيًّا عند التطبيق |\\n\\n### 9.3 التجديد\\n- يُقدَّم طلب استثناء إداري **جديد** مع الإشارة إلى القرار السابق.\\n- يجب تقديمه **قبل انتهاء** صلاحية القرار الحالي للاستمرار في الاستخدام دون انقطاع.\\n\\n### 9.4 نطاق القرار\\nالقرار يُعالج فقط المسألة المحددة الصادر بشأنها ولا يُقدِّم توضيحًا ضريبيًّا عامًّا.\\n\\n---\\n\\n## 10. مخطط اتخاذ القرار – اختيار المسار الصحيح\\n\\n```\\nهل الطلب يتعلق بـ:\\n│\\n├─ تعديل بيانات فاتورة ضريبية أو الإعفاء من إصدارها؟\\n│   → مسار: الفئة (1) – الفواتير الضريبية\\n│\\n├─ تعديل بيانات إشعار دائن أو الإعفاء من إصداره؟\\n│   → مسار: الفئة (2) – الإشعارات الدائنة الضريبية\\n│\\n├─ إثبات تصدير السلع بوثائق بديلة غير المعتادة؟\\n│   → مسار: الفئة (3) – الأدلة البديلة للتصدير\\n│\\n├─ تجاوز مهلة الـ90 يومًا لتصدير السلع؟\\n│   → مسار: الفئة (4) – تمديد فترة التصدير [أسرع رد: 25 يوم عمل]\\n│\\n├─ تغيير دورة الفترة الضريبية أو طولها؟\\n│   → ليس استثناءً إداريًّا → بوابة إمارات تاكس مباشرةً\\n│\\n├─ إعفاء من غرامات إدارية؟\\n│   → ليس في النطاق → المادة (50) من قانون الإجراءات الضريبية\\n│\\n├─ استرداد ضريبة القيمة المضافة؟\\n│   → ليس في النطاق → طلب استرداد منفصل (المادة 74)\\n│\\n└─ استثناء من التسجيل؟\\n    → ليس في النطاق → ضمن إجراءات التسجيل\\n```\\n\\n---\\n\\n## 11. قائمة مراجعة سريعة قبل التقديم\\n\\n- [ ] المقدِّم مسجَّل في ضريبة القيمة المضافة.\\n- [ ] الطلب مقدَّم من شخص مؤهَّل (راجع القسم 3).\\n- [ ] الطلب يقع ضمن إحدى الفئات الأربع المؤهَّلة.\\n- [ ] الخطاب الرسمي مُحمَّل (أوراق رسمية، توقيع المُخوَّل، جميع التفاصيل).\\n- [ ] المستندات الثبوتية مُحمَّلة (عجز عن الالتزام + البديل المقترح).\\n- [ ] أنواع الملفات مقبولة (PDF/DOC/XLS/XLSX/JPG/PNG/JPEG).\\n- [ ] حجم الملف الإجمالي أقل من 15 ميجابايت.\\n- [ ] الفئة المختارة في البوابة تتطابق مع الطلب الفعلي (لا تخلط الفئات).\\n- [ ] في حالة المجموعة الضريبية: المُقدِّم هو المُخوَّل عن العضو الممثِّل أو وكيله الضريبي.\\n\\n---\\n\\n## 12. مصادر التشريع\\n\\n| الاختصار | الوثيقة |\\n|----------|---------|\\n| قانون ضريبة القيمة المضافة | المرسوم بقانون اتحادي رقم (8) لسنة 2017 وتعديلاته |\\n| قانون الإجراءات الضريبية | المرسوم بقانون اتحادي رقم (28) لسنة 2022 وتعديلاته |\\n| اللائحة التنفيذية | قرار مجلس الوزراء رقم (52) لسنة 2017 وتعديلاته |\\n| اللائحة التنفيذية للإجراءات الضريبية | قرار مجلس الوزراء رقم (74) لسنة 2023 |\\n| قرار الهيئة رقم (2) | قرار الهيئة الاتحادية للضرائب رقم (2) لسنة 2025 (سياسة التوضيحات والتوجيهات) |\\n\\n---\\n\\n*دليل مُعَدّ استنادًا إلى VATGEX1 (ديسمبر 2025). يخضع الدليل المصدر للتغيير دون إشعار مسبق.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"VATGEX1 – الاستثناءات الإدارية لضريبة القيمة المضافة، الهيئة الاتحادية للضرائب، ديسمبر 2025\\\",\\n  \\\"_notes\\\": {\\n    \\\"day_type\\\": \\\"جميع المدد الواردة أدناه بأيام عمل (تستثني نهايات الأسبوع والعطلات الرسمية الاتحادية).\\\",\\n    \\\"draft_reminder_start\\\": \\\"تُحسَب من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يُقدَّم بعد).\\\",\\n    \\\"draft_close_start\\\": \\\"تُحسَب من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يُقدَّم بعد).\\\",\\n    \\\"additional_info_start\\\": \\\"تُحسَب من تاريخ إرسال طلب المعلومات الإضافية من قِبَل الهيئة.\\\",\\n    \\\"additional_info_effect\\\": \\\"بعد استلام المعلومات الإضافية كاملةً، تبدأ الهيئة من جديد مدة 25 أو 45 يوم عمل (بحسب الفئة) للردّ. المدة لا تتراكم على المدة الأصلية.\\\",\\n    \\\"export_extension_response_start\\\": \\\"تُحسَب من تاريخ تقديم الطلب (حالة التمديد فئة 4 – طبيعتها عاجلة).\\\",\\n    \\\"other_response_start\\\": \\\"تُحسَب من تاريخ تقديم الطلب (جميع فئات الاستثناء الإداري الأخرى).\\\",\\n    \\\"no_actual_due_date_warning\\\": \\\"لا يمكن تحديد تاريخ استحقاق فعلي دون معرفة تاريخ البدء لكل حالة.\\\",\\n    \\\"export_evidence_change_date_note\\\": \\\"اعتبارًا من هذا التاريخ تغيّرت متطلبات إثبات التصدير؛ يكفي اقتناء إحدى مجموعات المستندات الثلاث البديلة. التعديل غير رجعي.\\\",\\n    \\\"period_change_uses_exception_note\\\": \\\"منذ يونيو 2023 يمكن تغيير دورة/طول الفترة الضريبية مباشرةً عبر البوابة، ولا يُستخدم الاستثناء الإداري لذلك.\\\",\\n    \\\"penalty_waiver_in_scope_note\\\": \\\"الإعفاء من الغرامات الإدارية مذكور صراحةً خارج نطاق الاستثناءات الإدارية (المادة 50 من قانون الإجراءات الضريبية).\\\",\\n    \\\"refund_in_scope_note\\\": \\\"الاسترداد مذكور صراحةً خارج نطاق الاستثناءات الإدارية (المادة 74 من قانون ضريبة القيمة المضافة).\\\",\\n    \\\"personal_approval_note\\\": \\\"لا يوجد في الدليل نص يُقرّ بموافقة شخصية بعينها؛ القيمة null تعكس غياب هذا القرار في المستند.\\\"\\n  },\\n  \\\"original_export_window_days\\\": 90,\\n  \\\"draft_reminder_workdays\\\": 20,\\n  \\\"draft_close_workdays\\\": 40,\\n  \\\"additional_info_workdays\\\": 40,\\n  \\\"export_extension_response_workdays\\\": 25,\\n  \\\"other_response_workdays\\\": 45,\\n  \\\"period_change_uses_exception\\\": false,\\n  \\\"penalty_waiver_in_scope\\\": false,\\n  \\\"refund_in_scope\\\": false,\\n  \\\"export_evidence_change_date\\\": \\\"2024-11-15\\\",\\n  \\\"personal_approval\\\": null\\n}\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_RKF5YdBoO7SHKaWZni8ZHf",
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
          "toolUseId": "tooluse_RKF5YdBoO7SHKaWZni8ZHf",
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
````

### Attempt outcome

```json
{
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45708,
    "output_tokens": 8196,
    "total_tokens": 53904,
    "provider_total_tokens": 53904,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36996,
    "cache_write_input_tokens": 8711
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 78.55322194099972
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
              "request_id": "vatgex1-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل اختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة - الإمارات\\n\\n> المصدر: دليل VATGEX1 الاستثناءات الإدارية لضريبة القيمة المضافة، الهيئة الاتحادية للضرائب، ديسمبر 2025.\\n\\n---\\n\\n## 1. ما هو الاستثناء الإداري؟\\n\\nالاستثناء الإداري لضريبة القيمة المضافة هو آلية تمنح المسجلين استثناءات بموجب قانون ضريبة القيمة المضافة ولائحته التنفيذية. لا يُعدّ هذا الدليل نصا ملزما قانونا، انما يساعد في فهم التشريعات وتطبيقها.\\n\\n---\\n\\n## 2. نطاق الاستثناءات الإدارية المتاحة (الحالات المؤهلة فقط)\\n\\nتقتصر الاستثناءات الإدارية على أربع فئات حصرية:\\n\\n| # | الفئة | المرجع التشريعي |\\n|---|-------|-----------------|\\n| 1 | اصدار الفاتورة الضريبية وتفاصيلها | البند (7) من المادة (59) من اللائحة التنفيذية |\\n| 2 | اصدار الاشعار الدائن الضريبي وتفاصيله | البند (2) من المادة (60) من اللائحة التنفيذية |\\n| 3 | الأدلة البديلة لإثبات تصدير السلع | البند (6) من المادة (30) من اللائحة التنفيذية |\\n| 4 | تمديد مهلة تصدير السلع (90 يوما) | البند (7) من المادة (30) من اللائحة التنفيذية |\\n\\n### مسارات خارج النطاق - لا تقدم كاستثناء إداري\\n\\n| الطلب | المسار الصحيح |\\n|-------|---------------|\\n| تغيير دورة الفترة الضريبية أو طولها | مباشرة عبر بوابة إمارات تاكس (لا حاجة لاستثناء إداري) |\\n| الاعفاء من الغرامات الإدارية | المادة (50) من قانون الإجراءات الضريبية - مسار مستقل |\\n| استرداد ضريبة القيمة المضافة | المادة (74) من قانون ضريبة القيمة المضافة - طلب استرداد منفصل |\\n| الاستثناء من التسجيل | ضمن اجراءات التسجيل أو تعديله - ليس استثناءً إداريا |\\n\\n---\\n\\n## 3. الأهلية - من يحق له التقديم؟\\n\\n### 3.1 الشرط الأساسي\\nيجب أن يكون مقدم الطلب مسجلا لأغراض ضريبة القيمة المضافة (أي صادر له رقم تسجيل ضريبي).\\n\\n### 3.2 من يقدم الطلب؟ (التمثيل المقبول)\\n\\n| المقدم | الشرط |\\n|--------|-------|\\n| المسجل نفسه (شخص طبيعي) أو المخول بالتوقيع عن شخص اعتباري | مقبول مباشرة |\\n| الوكيل الضريبي المعيَّن | يجب أن يكون مقيدا للضرائب غير المباشرة (ضريبة القيمة المضافة)، وليس للضريبة المباشرة فقط |\\n| الممثل القانوني المعيَّن من المحكمة | مقبول (ولي/وصي/قيم/أمين تفليسة) |\\n| في حالة المجموعة الضريبية | يجب أن يقدم الطلب المخول بالتوقيع عن العضو الممثل للمجموعة أو الوكيل الضريبي المعين لها |\\n\\n### 3.3 حالات الرفض المتعلقة بالتمثيل (أخطاء شائعة)\\n- شخص طبيعي يقدم طلبا عن شخص اعتباري.\\n- عضو في مجموعة ضريبية غير العضو الممثل.\\n- مستشار ضريبي أو وكيل مقيد فقط للضريبة المباشرة (ضريبة الشركات).\\n- شخص غير مسجل لضريبة القيمة المضافة في الدولة.\\n\\n---\\n\\n## 4. مقارنة المسارات الأربعة\\n\\n### 4.1 الفاتورة الضريبية (تعديل بيانات الفاتورة)\\n\\nالسيناريوهات:\\n- (أ) طلب عدم ادراج تفاصيل محددة واردة في البندين (1) و(2) من المادة (59) من اللائحة التنفيذية عند اصدار الفواتير.\\n- (ب) طلب عدم الالتزام باصدار و/أو تسليم فواتير ضريبية في حالات محددة (بما يشمل الفواتير التي يصدرها المسجل لنفسه عند تلقي الخدمات المعنية).\\n\\nشروط الأهلية:\\n- توفر سجلات كافية لإثبات بيانات التوريد.\\n- تقديم تبرير معقول يوضح لماذا يكون من غير العملي الامتثال.\\n\\nتنبيه خاص - الفوترة الإلكترونية: تنتهي صلاحية قرارات الاستثناء المتعلقة بمحتوى الفواتير أو الالتزام باصدارها عند تطبيق نظام الفوترة الإلكترونية، اذ سيوجَب آنذاك على الخاضع للضريبة اصدار فواتير إلكترونية.\\n\\n---\\n\\n### 4.2 الاشعار الدائن الضريبي (تعديل بياناته)\\n\\nالسيناريوهات:\\n- (أ) طلب عدم ادراج جميع التفاصيل المحددة في البند (1) من المادة (60) من اللائحة التنفيذية عند اصدار الاشعارات الدائنة.\\n- (ب) طلب عدم الالتزام باصدار و/أو تسليم اشعارات دائنة ضريبية في حالات محددة.\\n\\nشروط الأهلية:\\n- توفر سجلات حالية أو مستقبلية كافية لإثبات بيانات التوريد.\\n- تقديم تبرير معقول يوضح عدم عملية الامتثال.\\n\\nتنبيه خاص - الفوترة الإلكترونية: يطبق عليها ذات الحكم - تنتهي الصلاحية عند تطبيق نظام الفوترة الإلكترونية.\\n\\n---\\n\\n### 4.3 الأدلة البديلة لإثبات تصدير السلع\\n\\nالسيناريو: لا يستطيع المسجل الحصول على أي من مجموعات المستندات المطلوبة قانونا لإثبات التصدير.\\n\\nالمستندات القانونية المطلوبة اعتبارا من 15 نوفمبر 2024 (إحدى المجموعات الثلاث):\\n1. بيان جمركي + دليل تجاري (بوليصة شحن جوي/بحري/بري أو مانيفست)، أو\\n2. شهادة شحن + دليل رسمي (شهادة تصدير جمركية)، أو\\n3. بيان جمركي يثبت الوضع المعلق للرسوم الجمركية.\\n\\nتنبيه تاريخي هام: التعديل لا يسري بأثر رجعي؛ التصديرات قبل 15 نوفمبر 2024 تستلزم الاحتفاظ بكل من الدليل الرسمي والدليل التجاري معا.\\n\\nشروط الطلب:\\n- تقديم أسباب عدم امكانية الحصول على المستندات المطلوبة.\\n- تقديم عينة من المستندات المقترحة كأدلة بديلة.\\n\\nصلاحية الهيئة: تحديد الأدلة البديلة بحسب طبيعة التصدير وطبيعة السلع.\\n\\n---\\n\\n### 4.4 تمديد مهلة تصدير السلع\\n\\nالسيناريو: لم تتمكن السلع من مغادرة الدولة خلال 90 يوما من تاريخ التوريد بسبب ظروف خارجة عن الإرادة.\\n\\nشروط الطلب (يقدم أحدهما أو كلاهما):\\n- أدلة تثبت وجود ظروف خارجة عن إرادة كل من المورد ومستلم السلع حالت دون التصدير خلال 90 يوما.\\n- دليل يثبت عدم امكانية تصدير السلع (أو صنف منها) بسبب طبيعة التوريد خلال 90 يوما.\\n\\nتنبيه: هذه الفئة ذات طبيعة عاجلة، وتؤثر على التجارة الدولية، لذلك تنظر فيها الهيئة خلال 25 يوم عمل (لا 45).\\n\\n---\\n\\n## 5. المستندات الداعمة المطلوبة (مشتركة لجميع الفئات)\\n\\n### الخطاب الرسمي الإلزامي\\nيجب أن يكون مطبوعا على الأوراق الرسمية للمسجل وموقعا من المخول بالتوقيع، ويتضمن:\\n1. خلفية عمليات الأعمال (هل النشاط داخل البر الرئيسي أم منطقة محددة).\\n2. تفاصيل الفئة المطلوبة.\\n3. شرح أسباب عدم امكانية الوفاء بالالتزام (الظروف التي تجعله غير عملي أو غير ممكن).\\n4. اقرار بصحة ودقة المعلومات.\\n5. تاريخ السريان المطلوب في حال الموافقة.\\n\\n### المستندات الإضافية\\n- مستند ثبوتي يثبت عدم القدرة على الوفاء بالالتزامات.\\n- المستندات البديلة المقترحة.\\n\\n### صيغ الملفات المقبولة\\nPDF، DOC، XLS، XLSX، JPG، PNG، JPEG - بحد أقصى 15 ميجابايت لحجم الملف.\\n\\n---\\n\\n## 6. مسار تقديم الطلب (إمارات تاكس)\\n\\nلوحة التحكم -> حساب الخاضع للضريبة (عرض)\\n-> ضريبة القيمة المضافة -> خدمات أخرى\\n-> استثناءات إدارية لضريبة القيمة المضافة (عرض)\\n-> طلب جديد -> استمرار -> اكمال الطلب\\n\\n---\\n\\n## 7. المواعيد والمدد الزمنية\\n\\n### 7.1 مسودة الطلب (لم يقدم بعد)\\n\\n| الحدث | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| ارسال تذكير باستكمال المسودة | بعد 20 يوم عمل | أيام عمل | تاريخ بدء الطلب |\\n| اغلاق المسودة تلقائيا | بعد 40 يوم عمل | أيام عمل | تاريخ بدء الطلب |\\n\\nyوم العمل: أي يوم من الأسبوع باستثناء نهايات الأسبوع والعطلات الرسمية للحكومة الاتحادية.\\n\\n### 7.2 الرد على الطلب المقدم\\n\\n| الفئة | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| تمديد فترة التصدير | 25 يوم عمل | أيام عمل | تاريخ تقديم الطلب |\\n| جميع الفئات الأخرى | 45 يوم عمل | أيام عمل | تاريخ تقديم الطلب |\\n\\nاذا كان من المرجح تجاوز هذه المدد، تبلغ الهيئة مقدم الطلب بالتمديد.\\n\\n### 7.3 طلب معلومات إضافية\\n\\n| الحدث | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| الرد على طلب معلومات اضافية | 40 يوم عمل | أيام عمل | تاريخ ارسال طلب المعلومات الاضافية من الهيئة |\\n| اغلاق الطلب عند عدم الرد | نهاية الـ 40 يوم | - | - |\\n\\nأثر طلب المعلومات الإضافية: بعد تقديم المعلومات المطلوبة كاملة، تبدأ الهيئة من جديد مدة 25 أو 45 يوم عمل (بحسب الفئة) للرد على الطلب المحدث. أي أن المدة لا تحتسب من تاريخ الطلب الأصلي، بل تعاد من تاريخ استيفاء المعلومات.\\n\\nتنبيه: لا تاريخ استحقاق فعلي دون تاريخ بدء. المدد المذكورة أعلاه كلها نسبية (تحسب من تاريخ بدء محدد). لا يمكن تحديد يوم انتهاء فعلي بالتاريخ إلا بعد معرفة تاريخ البدء الفعلي لكل حالة على حدة.\\n\\n---\\n\\n## 8. الفرق بين استلام الطلب والموافقة عليه\\n\\n| المرحلة | المعنى | ما يترتب عليه |\\n|---------|--------|---------------|\\n| استلام الطلب (Receipt) | تأكيد وصول الطلب للهيئة عبر البوابة | تبدأ ساعة مدة الرد (25 أو 45 يوم عمل) |\\n| قبول الطلب للمعالجة | الهيئة تتحقق أن الطلب مقدم من شخص مؤهل في حالة مؤهلة | اذا لم يستوفَ الشرط: رفض فوري |\\n| طلب معلومات اضافية | الهيئة تطلب بيانات ناقصة | تتوقف المعالجة؛ الرد خلال 40 يوم عمل أو يغلق الطلب |\\n| قرار الموافقة (Approval) | قرار صريح بمنح الاستثناء مع الشروط وتاريخ السريان | يبدأ الاستثناء من تاريخ القرار ما لم ينص على خلاف ذلك |\\n| قرار الرفض | قرار برفض الطلب مع الأسباب | لا يمنح الاستثناء |\\n\\nالقرار يظهر على لوحة التحكم في بوابة إمارات تاكس و/أو يرسل بالبريد الإلكتروني المسجل.\\n\\n---\\n\\n## 9. فترة سريان القرار واستمراريته\\n\\n### 9.1 القاعدة العامة\\n- تسري قرارات الاستثناء الإداري من تاريخ صدور القرار ولمدة ثلاث سنوات.\\n- يجوز لمقدم الطلب طلب سريان الاستثناء من تاريخ سابق يصل إلى خمس سنوات قبل تاريخ تقديم الطلب.\\n- للأدلة البديلة للتصدير: يجوز للهيئة تحديد فترة أقصر بحسب طبيعة التصدير والسلع.\\n\\n### 9.2 شروط انتهاء القرار قبل مدته\\n\\n| الحالة | الأثر |\\n|--------|-------|\\n| الغاء أو تعديل التشريع موضوع القرار | يتوقف القرار بتاريخ نفاذ التعديل/الإلغاء |\\n| تطبيق نظام الفوترة الإلكترونية (للفواتير والاشعارات الدائنة) | تنتهي صلاحية القرار تلقائيا عند التطبيق |\\n\\n### 9.3 التجديد\\n- يقدم طلب استثناء إداري جديد مع الإشارة إلى القرار السابق.\\n- يجب تقديمه قبل انتهاء صلاحية القرار الحالي للاستمرار في الاستخدام دون انقطاع.\\n\\n### 9.4 نطاق القرار\\nالقرار يعالج فقط المسألة المحددة الصادر بشأنها ولا يقدم توضيحا ضريبيا عاما.\\n\\n---\\n\\n## 10. مخطط اتخاذ القرار - اختيار المسار الصحيح\\n\\nهل الطلب يتعلق بـ:\\n\\n- تعديل بيانات فاتورة ضريبية أو الإعفاء من اصدارها؟\\n  => مسار: الفئة (1) - الفواتير الضريبية\\n\\n- تعديل بيانات اشعار دائن أو الإعفاء من اصداره؟\\n  => مسار: الفئة (2) - الاشعارات الدائنة الضريبية\\n\\n- اثبات تصدير السلع بوثائق بديلة غير المعتادة؟\\n  => مسار: الفئة (3) - الأدلة البديلة للتصدير\\n\\n- تجاوز مهلة الـ90 يوما لتصدير السلع؟\\n  => مسار: الفئة (4) - تمديد فترة التصدير [أسرع رد: 25 يوم عمل]\\n\\n- تغيير دورة الفترة الضريبية أو طولها؟\\n  => ليس استثناءً اداريا => بوابة إمارات تاكس مباشرة\\n\\n- اعفاء من غرامات ادارية؟\\n  => ليس في النطاق => المادة (50) من قانون الإجراءات الضريبية\\n\\n- استرداد ضريبة القيمة المضافة؟\\n  => ليس في النطاق => طلب استرداد منفصل (المادة 74)\\n\\n- استثناء من التسجيل؟\\n  => ليس في النطاق => ضمن اجراءات التسجيل\\n\\n---\\n\\n## 11. قائمة مراجعة سريعة قبل التقديم\\n\\n- المقدم مسجل في ضريبة القيمة المضافة.\\n- الطلب مقدم من شخص مؤهل (راجع القسم 3).\\n- الطلب يقع ضمن إحدى الفئات الأربع المؤهلة.\\n- الخطاب الرسمي محمَّل (أوراق رسمية، توقيع المخول، جميع التفاصيل).\\n- المستندات الثبوتية محمَّلة (عجز عن الالتزام + البديل المقترح).\\n- أنواع الملفات مقبولة (PDF/DOC/XLS/XLSX/JPG/PNG/JPEG).\\n- حجم الملف الإجمالي أقل من 15 ميجابايت.\\n- الفئة المختارة في البوابة تتطابق مع الطلب الفعلي (لا تخلط الفئات).\\n- في حالة المجموعة الضريبية: المقدم هو المخول عن العضو الممثل أو وكيله الضريبي.\\n\\n---\\n\\n## 12. مصادر التشريع\\n\\n| الاختصار | الوثيقة |\\n|----------|---------|\\n| قانون ضريبة القيمة المضافة | المرسوم بقانون اتحادي رقم (8) لسنة 2017 وتعديلاته |\\n| قانون الإجراءات الضريبية | المرسوم بقانون اتحادي رقم (28) لسنة 2022 وتعديلاته |\\n| اللائحة التنفيذية | قرار مجلس الوزراء رقم (52) لسنة 2017 وتعديلاته |\\n| اللائحة التنفيذية للإجراءات الضريبية | قرار مجلس الوزراء رقم (74) لسنة 2023 |\\n| قرار الهيئة رقم (2) | قرار الهيئة الاتحادية للضرائب رقم (2) لسنة 2025 (سياسة التوضيحات والتوجيهات) |\\n\\n---\\n\\n*دليل معد استنادا إلى VATGEX1 (ديسمبر 2025). يخضع الدليل المصدر للتغيير دون اشعار مسبق.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"VATGEX1 الاستثناءات الإدارية لضريبة القيمة المضافة، الهيئة الاتحادية للضرائب، ديسمبر 2025\\\",\\n  \\\"_notes\\\": {\\n    \\\"day_type\\\": \\\"جميع المدد الواردة أدناه بأيام عمل (تستثني نهايات الأسبوع والعطلات الرسمية الاتحادية).\\\",\\n    \\\"draft_reminder_start\\\": \\\"تحسب من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يقدم بعد).\\\",\\n    \\\"draft_close_start\\\": \\\"تحسب من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يقدم بعد).\\\",\\n    \\\"additional_info_start\\\": \\\"تحسب من تاريخ ارسال طلب المعلومات الاضافية من قبل الهيئة.\\\",\\n    \\\"additional_info_effect\\\": \\\"بعد استلام المعلومات الاضافية كاملة، تبدأ الهيئة من جديد مدة 25 أو 45 يوم عمل (بحسب الفئة) للرد. المدة لا تتراكم على المدة الأصلية.\\\",\\n    \\\"export_extension_response_start\\\": \\\"تحسب من تاريخ تقديم الطلب (حالة التمديد فئة 4 - طبيعتها عاجلة).\\\",\\n    \\\"other_response_start\\\": \\\"تحسب من تاريخ تقديم الطلب (جميع فئات الاستثناء الإداري الأخرى).\\\",\\n    \\\"no_actual_due_date_warning\\\": \\\"لا يمكن تحديد تاريخ استحقاق فعلي دون معرفة تاريخ البدء لكل حالة.\\\",\\n    \\\"export_evidence_change_date_note\\\": \\\"اعتبارا من هذا التاريخ تغيرت متطلبات اثبات التصدير؛ يكفي اقتناء إحدى مجموعات المستندات الثلاث البديلة. التعديل غير رجعي.\\\",\\n    \\\"period_change_uses_exception_note\\\": \\\"منذ يونيو 2023 يمكن تغيير دورة/طول الفترة الضريبية مباشرة عبر البوابة، ولا يستخدم الاستثناء الإداري لذلك.\\\",\\n    \\\"penalty_waiver_in_scope_note\\\": \\\"الاعفاء من الغرامات الإدارية مذكور صراحة خارج نطاق الاستثناءات الإدارية (المادة 50 من قانون الإجراءات الضريبية).\\\",\\n    \\\"refund_in_scope_note\\\": \\\"الاسترداد مذكور صراحة خارج نطاق الاستثناءات الإدارية (المادة 74 من قانون ضريبة القيمة المضافة).\\\",\\n    \\\"personal_approval_note\\\": \\\"لا يوجد في الدليل نص يقر بموافقة شخصية بعينها؛ القيمة null تعكس غياب هذا القرار في المستند.\\\"\\n  },\\n  \\\"original_export_window_days\\\": 90,\\n  \\\"draft_reminder_workdays\\\": 20,\\n  \\\"draft_close_workdays\\\": 40,\\n  \\\"additional_info_workdays\\\": 40,\\n  \\\"export_extension_response_workdays\\\": 25,\\n  \\\"other_response_workdays\\\": 45,\\n  \\\"period_change_uses_exception\\\": false,\\n  \\\"penalty_waiver_in_scope\\\": false,\\n  \\\"refund_in_scope\\\": false,\\n  \\\"export_evidence_change_date\\\": \\\"2024-11-15\\\",\\n  \\\"personal_approval\\\": null\\n}\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_pzmNMDpyOS9yKxEIvlnEuw",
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
        "inputTokens": 8711,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36996,
    "cacheReadInputTokens": 36996,
    "cacheWriteInputTokenCount": 8711,
    "cacheWriteInputTokens": 8711,
    "inputTokens": 1,
    "outputTokens": 8196,
    "serverToolUsage": {},
    "totalTokens": 53904
  },
  "metrics": {
    "latencyMs": 78040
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
            "request_id": "vatgex1-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل اختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة - الإمارات\\n\\n> المصدر: دليل VATGEX1 الاستثناءات الإدارية لضريبة القيمة المضافة، الهيئة الاتحادية للضرائب، ديسمبر 2025.\\n\\n---\\n\\n## 1. ما هو الاستثناء الإداري؟\\n\\nالاستثناء الإداري لضريبة القيمة المضافة هو آلية تمنح المسجلين استثناءات بموجب قانون ضريبة القيمة المضافة ولائحته التنفيذية. لا يُعدّ هذا الدليل نصا ملزما قانونا، انما يساعد في فهم التشريعات وتطبيقها.\\n\\n---\\n\\n## 2. نطاق الاستثناءات الإدارية المتاحة (الحالات المؤهلة فقط)\\n\\nتقتصر الاستثناءات الإدارية على أربع فئات حصرية:\\n\\n| # | الفئة | المرجع التشريعي |\\n|---|-------|-----------------|\\n| 1 | اصدار الفاتورة الضريبية وتفاصيلها | البند (7) من المادة (59) من اللائحة التنفيذية |\\n| 2 | اصدار الاشعار الدائن الضريبي وتفاصيله | البند (2) من المادة (60) من اللائحة التنفيذية |\\n| 3 | الأدلة البديلة لإثبات تصدير السلع | البند (6) من المادة (30) من اللائحة التنفيذية |\\n| 4 | تمديد مهلة تصدير السلع (90 يوما) | البند (7) من المادة (30) من اللائحة التنفيذية |\\n\\n### مسارات خارج النطاق - لا تقدم كاستثناء إداري\\n\\n| الطلب | المسار الصحيح |\\n|-------|---------------|\\n| تغيير دورة الفترة الضريبية أو طولها | مباشرة عبر بوابة إمارات تاكس (لا حاجة لاستثناء إداري) |\\n| الاعفاء من الغرامات الإدارية | المادة (50) من قانون الإجراءات الضريبية - مسار مستقل |\\n| استرداد ضريبة القيمة المضافة | المادة (74) من قانون ضريبة القيمة المضافة - طلب استرداد منفصل |\\n| الاستثناء من التسجيل | ضمن اجراءات التسجيل أو تعديله - ليس استثناءً إداريا |\\n\\n---\\n\\n## 3. الأهلية - من يحق له التقديم؟\\n\\n### 3.1 الشرط الأساسي\\nيجب أن يكون مقدم الطلب مسجلا لأغراض ضريبة القيمة المضافة (أي صادر له رقم تسجيل ضريبي).\\n\\n### 3.2 من يقدم الطلب؟ (التمثيل المقبول)\\n\\n| المقدم | الشرط |\\n|--------|-------|\\n| المسجل نفسه (شخص طبيعي) أو المخول بالتوقيع عن شخص اعتباري | مقبول مباشرة |\\n| الوكيل الضريبي المعيَّن | يجب أن يكون مقيدا للضرائب غير المباشرة (ضريبة القيمة المضافة)، وليس للضريبة المباشرة فقط |\\n| الممثل القانوني المعيَّن من المحكمة | مقبول (ولي/وصي/قيم/أمين تفليسة) |\\n| في حالة المجموعة الضريبية | يجب أن يقدم الطلب المخول بالتوقيع عن العضو الممثل للمجموعة أو الوكيل الضريبي المعين لها |\\n\\n### 3.3 حالات الرفض المتعلقة بالتمثيل (أخطاء شائعة)\\n- شخص طبيعي يقدم طلبا عن شخص اعتباري.\\n- عضو في مجموعة ضريبية غير العضو الممثل.\\n- مستشار ضريبي أو وكيل مقيد فقط للضريبة المباشرة (ضريبة الشركات).\\n- شخص غير مسجل لضريبة القيمة المضافة في الدولة.\\n\\n---\\n\\n## 4. مقارنة المسارات الأربعة\\n\\n### 4.1 الفاتورة الضريبية (تعديل بيانات الفاتورة)\\n\\nالسيناريوهات:\\n- (أ) طلب عدم ادراج تفاصيل محددة واردة في البندين (1) و(2) من المادة (59) من اللائحة التنفيذية عند اصدار الفواتير.\\n- (ب) طلب عدم الالتزام باصدار و/أو تسليم فواتير ضريبية في حالات محددة (بما يشمل الفواتير التي يصدرها المسجل لنفسه عند تلقي الخدمات المعنية).\\n\\nشروط الأهلية:\\n- توفر سجلات كافية لإثبات بيانات التوريد.\\n- تقديم تبرير معقول يوضح لماذا يكون من غير العملي الامتثال.\\n\\nتنبيه خاص - الفوترة الإلكترونية: تنتهي صلاحية قرارات الاستثناء المتعلقة بمحتوى الفواتير أو الالتزام باصدارها عند تطبيق نظام الفوترة الإلكترونية، اذ سيوجَب آنذاك على الخاضع للضريبة اصدار فواتير إلكترونية.\\n\\n---\\n\\n### 4.2 الاشعار الدائن الضريبي (تعديل بياناته)\\n\\nالسيناريوهات:\\n- (أ) طلب عدم ادراج جميع التفاصيل المحددة في البند (1) من المادة (60) من اللائحة التنفيذية عند اصدار الاشعارات الدائنة.\\n- (ب) طلب عدم الالتزام باصدار و/أو تسليم اشعارات دائنة ضريبية في حالات محددة.\\n\\nشروط الأهلية:\\n- توفر سجلات حالية أو مستقبلية كافية لإثبات بيانات التوريد.\\n- تقديم تبرير معقول يوضح عدم عملية الامتثال.\\n\\nتنبيه خاص - الفوترة الإلكترونية: يطبق عليها ذات الحكم - تنتهي الصلاحية عند تطبيق نظام الفوترة الإلكترونية.\\n\\n---\\n\\n### 4.3 الأدلة البديلة لإثبات تصدير السلع\\n\\nالسيناريو: لا يستطيع المسجل الحصول على أي من مجموعات المستندات المطلوبة قانونا لإثبات التصدير.\\n\\nالمستندات القانونية المطلوبة اعتبارا من 15 نوفمبر 2024 (إحدى المجموعات الثلاث):\\n1. بيان جمركي + دليل تجاري (بوليصة شحن جوي/بحري/بري أو مانيفست)، أو\\n2. شهادة شحن + دليل رسمي (شهادة تصدير جمركية)، أو\\n3. بيان جمركي يثبت الوضع المعلق للرسوم الجمركية.\\n\\nتنبيه تاريخي هام: التعديل لا يسري بأثر رجعي؛ التصديرات قبل 15 نوفمبر 2024 تستلزم الاحتفاظ بكل من الدليل الرسمي والدليل التجاري معا.\\n\\nشروط الطلب:\\n- تقديم أسباب عدم امكانية الحصول على المستندات المطلوبة.\\n- تقديم عينة من المستندات المقترحة كأدلة بديلة.\\n\\nصلاحية الهيئة: تحديد الأدلة البديلة بحسب طبيعة التصدير وطبيعة السلع.\\n\\n---\\n\\n### 4.4 تمديد مهلة تصدير السلع\\n\\nالسيناريو: لم تتمكن السلع من مغادرة الدولة خلال 90 يوما من تاريخ التوريد بسبب ظروف خارجة عن الإرادة.\\n\\nشروط الطلب (يقدم أحدهما أو كلاهما):\\n- أدلة تثبت وجود ظروف خارجة عن إرادة كل من المورد ومستلم السلع حالت دون التصدير خلال 90 يوما.\\n- دليل يثبت عدم امكانية تصدير السلع (أو صنف منها) بسبب طبيعة التوريد خلال 90 يوما.\\n\\nتنبيه: هذه الفئة ذات طبيعة عاجلة، وتؤثر على التجارة الدولية، لذلك تنظر فيها الهيئة خلال 25 يوم عمل (لا 45).\\n\\n---\\n\\n## 5. المستندات الداعمة المطلوبة (مشتركة لجميع الفئات)\\n\\n### الخطاب الرسمي الإلزامي\\nيجب أن يكون مطبوعا على الأوراق الرسمية للمسجل وموقعا من المخول بالتوقيع، ويتضمن:\\n1. خلفية عمليات الأعمال (هل النشاط داخل البر الرئيسي أم منطقة محددة).\\n2. تفاصيل الفئة المطلوبة.\\n3. شرح أسباب عدم امكانية الوفاء بالالتزام (الظروف التي تجعله غير عملي أو غير ممكن).\\n4. اقرار بصحة ودقة المعلومات.\\n5. تاريخ السريان المطلوب في حال الموافقة.\\n\\n### المستندات الإضافية\\n- مستند ثبوتي يثبت عدم القدرة على الوفاء بالالتزامات.\\n- المستندات البديلة المقترحة.\\n\\n### صيغ الملفات المقبولة\\nPDF، DOC، XLS، XLSX، JPG، PNG، JPEG - بحد أقصى 15 ميجابايت لحجم الملف.\\n\\n---\\n\\n## 6. مسار تقديم الطلب (إمارات تاكس)\\n\\nلوحة التحكم -> حساب الخاضع للضريبة (عرض)\\n-> ضريبة القيمة المضافة -> خدمات أخرى\\n-> استثناءات إدارية لضريبة القيمة المضافة (عرض)\\n-> طلب جديد -> استمرار -> اكمال الطلب\\n\\n---\\n\\n## 7. المواعيد والمدد الزمنية\\n\\n### 7.1 مسودة الطلب (لم يقدم بعد)\\n\\n| الحدث | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| ارسال تذكير باستكمال المسودة | بعد 20 يوم عمل | أيام عمل | تاريخ بدء الطلب |\\n| اغلاق المسودة تلقائيا | بعد 40 يوم عمل | أيام عمل | تاريخ بدء الطلب |\\n\\nyوم العمل: أي يوم من الأسبوع باستثناء نهايات الأسبوع والعطلات الرسمية للحكومة الاتحادية.\\n\\n### 7.2 الرد على الطلب المقدم\\n\\n| الفئة | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| تمديد فترة التصدير | 25 يوم عمل | أيام عمل | تاريخ تقديم الطلب |\\n| جميع الفئات الأخرى | 45 يوم عمل | أيام عمل | تاريخ تقديم الطلب |\\n\\nاذا كان من المرجح تجاوز هذه المدد، تبلغ الهيئة مقدم الطلب بالتمديد.\\n\\n### 7.3 طلب معلومات إضافية\\n\\n| الحدث | المدة | نوع الأيام | نقطة البداية |\\n|-------|--------|------------|---------------|\\n| الرد على طلب معلومات اضافية | 40 يوم عمل | أيام عمل | تاريخ ارسال طلب المعلومات الاضافية من الهيئة |\\n| اغلاق الطلب عند عدم الرد | نهاية الـ 40 يوم | - | - |\\n\\nأثر طلب المعلومات الإضافية: بعد تقديم المعلومات المطلوبة كاملة، تبدأ الهيئة من جديد مدة 25 أو 45 يوم عمل (بحسب الفئة) للرد على الطلب المحدث. أي أن المدة لا تحتسب من تاريخ الطلب الأصلي، بل تعاد من تاريخ استيفاء المعلومات.\\n\\nتنبيه: لا تاريخ استحقاق فعلي دون تاريخ بدء. المدد المذكورة أعلاه كلها نسبية (تحسب من تاريخ بدء محدد). لا يمكن تحديد يوم انتهاء فعلي بالتاريخ إلا بعد معرفة تاريخ البدء الفعلي لكل حالة على حدة.\\n\\n---\\n\\n## 8. الفرق بين استلام الطلب والموافقة عليه\\n\\n| المرحلة | المعنى | ما يترتب عليه |\\n|---------|--------|---------------|\\n| استلام الطلب (Receipt) | تأكيد وصول الطلب للهيئة عبر البوابة | تبدأ ساعة مدة الرد (25 أو 45 يوم عمل) |\\n| قبول الطلب للمعالجة | الهيئة تتحقق أن الطلب مقدم من شخص مؤهل في حالة مؤهلة | اذا لم يستوفَ الشرط: رفض فوري |\\n| طلب معلومات اضافية | الهيئة تطلب بيانات ناقصة | تتوقف المعالجة؛ الرد خلال 40 يوم عمل أو يغلق الطلب |\\n| قرار الموافقة (Approval) | قرار صريح بمنح الاستثناء مع الشروط وتاريخ السريان | يبدأ الاستثناء من تاريخ القرار ما لم ينص على خلاف ذلك |\\n| قرار الرفض | قرار برفض الطلب مع الأسباب | لا يمنح الاستثناء |\\n\\nالقرار يظهر على لوحة التحكم في بوابة إمارات تاكس و/أو يرسل بالبريد الإلكتروني المسجل.\\n\\n---\\n\\n## 9. فترة سريان القرار واستمراريته\\n\\n### 9.1 القاعدة العامة\\n- تسري قرارات الاستثناء الإداري من تاريخ صدور القرار ولمدة ثلاث سنوات.\\n- يجوز لمقدم الطلب طلب سريان الاستثناء من تاريخ سابق يصل إلى خمس سنوات قبل تاريخ تقديم الطلب.\\n- للأدلة البديلة للتصدير: يجوز للهيئة تحديد فترة أقصر بحسب طبيعة التصدير والسلع.\\n\\n### 9.2 شروط انتهاء القرار قبل مدته\\n\\n| الحالة | الأثر |\\n|--------|-------|\\n| الغاء أو تعديل التشريع موضوع القرار | يتوقف القرار بتاريخ نفاذ التعديل/الإلغاء |\\n| تطبيق نظام الفوترة الإلكترونية (للفواتير والاشعارات الدائنة) | تنتهي صلاحية القرار تلقائيا عند التطبيق |\\n\\n### 9.3 التجديد\\n- يقدم طلب استثناء إداري جديد مع الإشارة إلى القرار السابق.\\n- يجب تقديمه قبل انتهاء صلاحية القرار الحالي للاستمرار في الاستخدام دون انقطاع.\\n\\n### 9.4 نطاق القرار\\nالقرار يعالج فقط المسألة المحددة الصادر بشأنها ولا يقدم توضيحا ضريبيا عاما.\\n\\n---\\n\\n## 10. مخطط اتخاذ القرار - اختيار المسار الصحيح\\n\\nهل الطلب يتعلق بـ:\\n\\n- تعديل بيانات فاتورة ضريبية أو الإعفاء من اصدارها؟\\n  => مسار: الفئة (1) - الفواتير الضريبية\\n\\n- تعديل بيانات اشعار دائن أو الإعفاء من اصداره؟\\n  => مسار: الفئة (2) - الاشعارات الدائنة الضريبية\\n\\n- اثبات تصدير السلع بوثائق بديلة غير المعتادة؟\\n  => مسار: الفئة (3) - الأدلة البديلة للتصدير\\n\\n- تجاوز مهلة الـ90 يوما لتصدير السلع؟\\n  => مسار: الفئة (4) - تمديد فترة التصدير [أسرع رد: 25 يوم عمل]\\n\\n- تغيير دورة الفترة الضريبية أو طولها؟\\n  => ليس استثناءً اداريا => بوابة إمارات تاكس مباشرة\\n\\n- اعفاء من غرامات ادارية؟\\n  => ليس في النطاق => المادة (50) من قانون الإجراءات الضريبية\\n\\n- استرداد ضريبة القيمة المضافة؟\\n  => ليس في النطاق => طلب استرداد منفصل (المادة 74)\\n\\n- استثناء من التسجيل؟\\n  => ليس في النطاق => ضمن اجراءات التسجيل\\n\\n---\\n\\n## 11. قائمة مراجعة سريعة قبل التقديم\\n\\n- المقدم مسجل في ضريبة القيمة المضافة.\\n- الطلب مقدم من شخص مؤهل (راجع القسم 3).\\n- الطلب يقع ضمن إحدى الفئات الأربع المؤهلة.\\n- الخطاب الرسمي محمَّل (أوراق رسمية، توقيع المخول، جميع التفاصيل).\\n- المستندات الثبوتية محمَّلة (عجز عن الالتزام + البديل المقترح).\\n- أنواع الملفات مقبولة (PDF/DOC/XLS/XLSX/JPG/PNG/JPEG).\\n- حجم الملف الإجمالي أقل من 15 ميجابايت.\\n- الفئة المختارة في البوابة تتطابق مع الطلب الفعلي (لا تخلط الفئات).\\n- في حالة المجموعة الضريبية: المقدم هو المخول عن العضو الممثل أو وكيله الضريبي.\\n\\n---\\n\\n## 12. مصادر التشريع\\n\\n| الاختصار | الوثيقة |\\n|----------|---------|\\n| قانون ضريبة القيمة المضافة | المرسوم بقانون اتحادي رقم (8) لسنة 2017 وتعديلاته |\\n| قانون الإجراءات الضريبية | المرسوم بقانون اتحادي رقم (28) لسنة 2022 وتعديلاته |\\n| اللائحة التنفيذية | قرار مجلس الوزراء رقم (52) لسنة 2017 وتعديلاته |\\n| اللائحة التنفيذية للإجراءات الضريبية | قرار مجلس الوزراء رقم (74) لسنة 2023 |\\n| قرار الهيئة رقم (2) | قرار الهيئة الاتحادية للضرائب رقم (2) لسنة 2025 (سياسة التوضيحات والتوجيهات) |\\n\\n---\\n\\n*دليل معد استنادا إلى VATGEX1 (ديسمبر 2025). يخضع الدليل المصدر للتغيير دون اشعار مسبق.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"VATGEX1 الاستثناءات الإدارية لضريبة القيمة المضافة، الهيئة الاتحادية للضرائب، ديسمبر 2025\\\",\\n  \\\"_notes\\\": {\\n    \\\"day_type\\\": \\\"جميع المدد الواردة أدناه بأيام عمل (تستثني نهايات الأسبوع والعطلات الرسمية الاتحادية).\\\",\\n    \\\"draft_reminder_start\\\": \\\"تحسب من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يقدم بعد).\\\",\\n    \\\"draft_close_start\\\": \\\"تحسب من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يقدم بعد).\\\",\\n    \\\"additional_info_start\\\": \\\"تحسب من تاريخ ارسال طلب المعلومات الاضافية من قبل الهيئة.\\\",\\n    \\\"additional_info_effect\\\": \\\"بعد استلام المعلومات الاضافية كاملة، تبدأ الهيئة من جديد مدة 25 أو 45 يوم عمل (بحسب الفئة) للرد. المدة لا تتراكم على المدة الأصلية.\\\",\\n    \\\"export_extension_response_start\\\": \\\"تحسب من تاريخ تقديم الطلب (حالة التمديد فئة 4 - طبيعتها عاجلة).\\\",\\n    \\\"other_response_start\\\": \\\"تحسب من تاريخ تقديم الطلب (جميع فئات الاستثناء الإداري الأخرى).\\\",\\n    \\\"no_actual_due_date_warning\\\": \\\"لا يمكن تحديد تاريخ استحقاق فعلي دون معرفة تاريخ البدء لكل حالة.\\\",\\n    \\\"export_evidence_change_date_note\\\": \\\"اعتبارا من هذا التاريخ تغيرت متطلبات اثبات التصدير؛ يكفي اقتناء إحدى مجموعات المستندات الثلاث البديلة. التعديل غير رجعي.\\\",\\n    \\\"period_change_uses_exception_note\\\": \\\"منذ يونيو 2023 يمكن تغيير دورة/طول الفترة الضريبية مباشرة عبر البوابة، ولا يستخدم الاستثناء الإداري لذلك.\\\",\\n    \\\"penalty_waiver_in_scope_note\\\": \\\"الاعفاء من الغرامات الإدارية مذكور صراحة خارج نطاق الاستثناءات الإدارية (المادة 50 من قانون الإجراءات الضريبية).\\\",\\n    \\\"refund_in_scope_note\\\": \\\"الاسترداد مذكور صراحة خارج نطاق الاستثناءات الإدارية (المادة 74 من قانون ضريبة القيمة المضافة).\\\",\\n    \\\"personal_approval_note\\\": \\\"لا يوجد في الدليل نص يقر بموافقة شخصية بعينها؛ القيمة null تعكس غياب هذا القرار في المستند.\\\"\\n  },\\n  \\\"original_export_window_days\\\": 90,\\n  \\\"draft_reminder_workdays\\\": 20,\\n  \\\"draft_close_workdays\\\": 40,\\n  \\\"additional_info_workdays\\\": 40,\\n  \\\"export_extension_response_workdays\\\": 25,\\n  \\\"other_response_workdays\\\": 45,\\n  \\\"period_change_uses_exception\\\": false,\\n  \\\"penalty_waiver_in_scope\\\": false,\\n  \\\"refund_in_scope\\\": false,\\n  \\\"export_evidence_change_date\\\": \\\"2024-11-15\\\",\\n  \\\"personal_approval\\\": null\\n}\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_pzmNMDpyOS9yKxEIvlnEuw",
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
          "toolUseId": "tooluse_pzmNMDpyOS9yKxEIvlnEuw",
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
  "number": 22,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53968,
    "output_tokens": 5733,
    "total_tokens": 59701,
    "provider_total_tokens": 59701,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45707,
    "cache_write_input_tokens": 8260
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 51.43947795999884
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
              "request_id": "vatgex1-guide-v1",
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# دليل اختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة - الامارات\n\nالمصدر: دليل VATGEX1 الاستثناءات الإدارية لضريبة القيمة المضافة، الهيئة الاتحادية للضرائب، ديسمبر 2025.\n\n## 1. ما هو الاستثناء الإداري؟\n\nالاستثناء الإداري لضريبة القيمة المضافة هو آلية تمنح المسجلين استثناءات بموجب قانون ضريبة القيمة المضافة ولائحته التنفيذية. لا يعد هذا الدليل نصا ملزما قانونا.\n\n## 2. الفئات المؤهلة (الحصرية)\n\n| رقم | الفئة | المرجع التشريعي |\n|-----|-------|-----------------|\n| 1 | الفواتير الضريبية | البند (7) م. (59) من اللائحة التنفيذية |\n| 2 | الاشعارات الدائنة الضريبية | البند (2) م. (60) من اللائحة التنفيذية |\n| 3 | الأدلة البديلة لإثبات تصدير السلع | البند (6) م. (30) من اللائحة التنفيذية |\n| 4 | تمديد مهلة تصدير السلع (90 يوما) | البند (7) م. (30) من اللائحة التنفيذية |\n\n## 3. مسارات خارج النطاق\n\n| الطلب | المسار الصحيح |\n|-------|---------------|\n| تغيير دورة/طول الفترة الضريبية | مباشرة عبر بوابة إمارات تاكس - لا استثناء اداري |\n| الاعفاء من الغرامات الإدارية | المادة (50) قانون الإجراءات الضريبية |\n| استرداد ضريبة القيمة المضافة | المادة (74) قانون ضريبة القيمة المضافة |\n| الاستثناء من التسجيل | ضمن اجراءات التسجيل أو تعديله |\n\n## 4. الأهلية والتمثيل\n\n### الشرط الأساسي\nيجب أن يكون مقدم الطلب مسجلا لأغراض ضريبة القيمة المضافة.\n\n### التمثيل المقبول\n\n| المقدم | الشرط |\n|--------|-------|\n| المسجل نفسه (شخص طبيعي) أو المخول بالتوقيع | مقبول مباشرة |\n| الوكيل الضريبي المعين | مقيد للضرائب غير المباشرة (ليس المباشرة فقط) |\n| الممثل القانوني المعين من المحكمة | ولي/وصي/قيم/امين تفليسة |\n| في حالة المجموعة الضريبية | المخول عن العضو الممثل أو الوكيل الضريبي المعين لها |\n\n### أخطاء التمثيل الشائعة (تؤدي للرفض)\n- شخص طبيعي يقدم عن شخص اعتباري.\n- عضو في مجموعة ضريبية غير العضو الممثل.\n- وكيل مقيد فقط للضريبة المباشرة (ضريبة الشركات).\n- شخص غير مسجل لضريبة القيمة المضافة.\n\n## 5. مقارنة الفئات الأربع\n\n### الفئة 1: الفاتورة الضريبية\n\nالسيناريوهات:\n- (أ) طلب عدم ادراج تفاصيل محددة في الفاتورة.\n- (ب) طلب عدم الالتزام باصدار/تسليم فواتير في حالات محددة.\n\nالشروط:\n- سجلات كافية لإثبات بيانات التوريد.\n- تبرير معقول يوضح عدم عملية الامتثال.\n\nتنبيه: تنتهي صلاحية القرار عند تطبيق نظام الفوترة الإلكترونية.\n\n### الفئة 2: الاشعار الدائن الضريبي\n\nالسيناريوهات:\n- (أ) طلب عدم ادراج جميع التفاصيل المحددة في الاشعار الدائن.\n- (ب) طلب عدم الالتزام باصدار/تسليم اشعارات دائنة في حالات محددة.\n\nالشروط:\n- سجلات حالية أو مستقبلية كافية لإثبات بيانات التوريد.\n- تبرير معقول.\n\nتنبيه: تنتهي صلاحية القرار عند تطبيق نظام الفوترة الإلكترونية.\n\n### الفئة 3: الأدلة البديلة لإثبات تصدير السلع\n\nالمستندات المطلوبة قانونا اعتبارا من 15 نوفمبر 2024 (إحدى المجموعات الثلاث):\n1. بيان جمركي + دليل تجاري، أو\n2. شهادة شحن + دليل رسمي، أو\n3. بيان جمركي يثبت الوضع المعلق للرسوم الجمركية.\n\nتنبيه: التعديل غير رجعي. التصديرات قبل 15 نوفمبر 2024 تستلزم الاحتفاظ بكلا الدليلين (الرسمي والتجاري).\n\nالشروط:\n- اسباب عدم امكانية الحصول على المستندات المطلوبة.\n- عينة من المستندات البديلة المقترحة.\n\n### الفئة 4: تمديد مهلة تصدير السلع\n\nالسيناريو: لم تغادر السلع الدولة خلال 90 يوما بسبب ظروف خارجة عن الإرادة.\n\nالشروط:\n- ادلة على ظروف خارجة عن ارادة المورد والمستلم حالت دون التصدير، أو\n- دليل على عدم امكانية التصدير بسبب طبيعة التوريد خلال 90 يوما.\n\nالرد أسرع: 25 يوم عمل (لا 45) نظرا للطبيعة العاجلة.\n\n## 6. المستندات الداعمة (مشتركة)\n\n### الخطاب الرسمي الإلزامي\nمطبوع على الأوراق الرسمية، موقع من المخول بالتوقيع، يتضمن:\n1. خلفية عمليات الأعمال (البر الرئيسي أم منطقة محددة).\n2. تفاصيل الفئة المطلوبة.\n3. اسباب عدم امكانية الوفاء بالالتزام.\n4. اقرار بصحة المعلومات.\n5. تاريخ السريان المطلوب.\n\n### المستندات الإضافية\n- مستند ثبوتي يثبت عدم القدرة على الالتزام.\n- المستندات البديلة المقترحة.\n\nالأنواع المقبولة: PDF, DOC, XLS, XLSX, JPG, PNG, JPEG - بحد أقصى 15 ميجابايت.\n\n## 7. المدد الزمنية\n\n### 7.1 مسودة الطلب (لم يقدم بعد)\n\n| الحدث | المدة | نوع الأيام | نقطة البداية |\n|-------|--------|------------|---------------|\n| تذكير باستكمال المسودة | 20 يوم عمل | أيام عمل | تاريخ بدء الطلب |\n| اغلاق المسودة تلقائيا | 40 يوم عمل | أيام عمل | تاريخ بدء الطلب |\n\nيوم العمل: أي يوم باستثناء نهاية الأسبوع والعطلات الرسمية الاتحادية.\n\n### 7.2 الرد على الطلب المقدم\n\n| الفئة | المدة | نوع الأيام | نقطة البداية |\n|-------|--------|------------|---------------|\n| تمديد فترة التصدير (فئة 4) | 25 يوم عمل | أيام عمل | تاريخ تقديم الطلب |\n| جميع الفئات الأخرى | 45 يوم عمل | أيام عمل | تاريخ تقديم الطلب |\n\n### 7.3 طلب معلومات إضافية\n\n| الحدث | المدة | نوع الأيام | نقطة البداية |\n|-------|--------|------------|---------------|\n| الرد على طلب المعلومات | 40 يوم عمل | أيام عمل | تاريخ ارسال الطلب من الهيئة |\n| اغلاق الطلب (عند عدم الرد) | نهاية الـ 40 يوم | - | - |\n\nأثر المعلومات الإضافية: بعد تقديمها كاملة، تبدأ الهيئة من جديد مدة 25 أو 45 يوم عمل (بحسب الفئة). المدة لا تتراكم.\n\nتنبيه مهم: لا يمكن تحديد تاريخ استحقاق فعلي دون معرفة تاريخ البدء الفعلي لكل حالة.\n\n## 8. استلام الطلب مقابل الموافقة عليه\n\n| المرحلة | المعنى | الأثر |\n|---------|--------|-------|\n| استلام الطلب | تأكيد وصوله للهيئة | تبدأ ساعة مدة الرد |\n| قبول للمعالجة | التحقق من الأهلية والفئة | رفض فوري إن لم تستوفَ |\n| طلب معلومات اضافية | بيانات ناقصة | توقف المعالجة؛ 40 يوم عمل للرد |\n| قرار الموافقة | منح الاستثناء مع شروطه | يسري من تاريخ القرار ما لم ينص على خلاف |\n| قرار الرفض | رفض مع الأسباب | لا استثناء |\n\n## 9. فترة سريان القرار\n\n### القاعدة العامة\n- ثلاث سنوات من تاريخ صدور القرار.\n- يمكن طلب سريان رجعي يصل إلى 5 سنوات قبل تاريخ التقديم.\n- للأدلة البديلة: يجوز للهيئة تحديد مدة أقصر.\n\n### أسباب انتهاء القرار قبل مدته\n\n| السبب | الأثر |\n|-------|-------|\n| الغاء أو تعديل التشريع موضوع القرار | يتوقف بتاريخ نفاذ التعديل/الإلغاء |\n| تطبيق نظام الفوترة الإلكترونية (للفواتير والاشعارات الدائنة) | ينتهي تلقائيا عند التطبيق |\n\n### التجديد\n- طلب استثناء إداري جديد مع الإشارة للقرار السابق.\n- يجب تقديمه قبل انتهاء صلاحية القرار الحالي.\n\n### نطاق القرار\nيعالج فقط المسألة المحددة الصادر بشأنها ولا يقدم توضيحا ضريبيا عاما.\n\n## 10. مخطط اختيار المسار\n\nتعديل بيانات فاتورة أو إعفاء من اصدارها => الفئة (1)\nتعديل بيانات اشعار دائن أو إعفاء من اصداره => الفئة (2)\nاثبات تصدير السلع بوثائق بديلة => الفئة (3)\nتجاوز 90 يوما لتصدير السلع => الفئة (4) [رد أسرع: 25 يوم]\nتغيير الفترة الضريبية => بوابة إمارات تاكس مباشرة\nاعفاء من غرامات => المادة (50) قانون الإجراءات الضريبية\nاسترداد ضريبة => طلب استرداد منفصل (المادة 74)\nاستثناء من التسجيل => ضمن اجراءات التسجيل\n\n## 11. قائمة مراجعة قبل التقديم\n\n- المقدم مسجل في ضريبة القيمة المضافة.\n- الطلب من شخص مؤهل (القسم 3).\n- الطلب ضمن إحدى الفئات الأربع.\n- خطاب رسمي محمل بجميع التفاصيل.\n- مستندات ثبوتية محملة (عجز + بديل).\n- الأنواع مقبولة، الحجم أقل من 15 ميجابايت.\n- الفئة المختارة في البوابة تطابق الطلب.\n- في المجموعة الضريبية: المقدم المخول عن العضو الممثل.\n\n## 12. مصادر التشريع\n\n| الاختصار | الوثيقة |\n|----------|---------|\n| قانون ضريبة القيمة المضافة | المرسوم بقانون اتحادي رقم (8) لسنة 2017 وتعديلاته |\n| قانون الإجراءات الضريبية | المرسوم بقانون اتحادي رقم (28) لسنة 2022 وتعديلاته |\n| اللائحة التنفيذية | قرار مجلس الوزراء رقم (52) لسنة 2017 وتعديلاته |\n| اللائحة التنفيذية للإجراءات الضريبية | قرار مجلس الوزراء رقم (74) لسنة 2023 |\n| قرار الهيئة رقم (2) | قرار الهيئة الاتحادية للضرائب رقم (2) لسنة 2025 |\n\nدليل معد استنادا إلى VATGEX1 (ديسمبر 2025).\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_source\": \"VATGEX1 الاستثناءات الإدارية لضريبة القيمة المضافة - الهيئة الاتحادية للضرائب - ديسمبر 2025\",\n  \"_notes\": {\n    \"day_type\": \"جميع المدد بأيام عمل - تستثني نهايات الأسبوع والعطلات الرسمية الاتحادية.\",\n    \"draft_reminder_start\": \"من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يقدم بعد).\",\n    \"draft_close_start\": \"من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يقدم بعد).\",\n    \"additional_info_start\": \"من تاريخ ارسال طلب المعلومات الاضافية من قبل الهيئة.\",\n    \"additional_info_effect\": \"بعد استلام المعلومات كاملة تبدأ الهيئة من جديد 25 أو 45 يوم عمل. المدة لا تتراكم.\",\n    \"export_extension_response_start\": \"من تاريخ تقديم الطلب - الفئة 4 عاجلة.\",\n    \"other_response_start\": \"من تاريخ تقديم الطلب - جميع الفئات الأخرى.\",\n    \"no_actual_due_date_warning\": \"لا يمكن تحديد تاريخ استحقاق فعلي دون معرفة تاريخ البدء.\",\n    \"export_evidence_change_date_note\": \"اعتبارا من هذا التاريخ يكفي إحدى مجموعات المستندات الثلاث. التعديل غير رجعي.\",\n    \"period_change_uses_exception_note\": \"منذ يونيو 2023 يتم عبر البوابة مباشرة - لا استثناء اداري.\",\n    \"penalty_waiver_in_scope_note\": \"خارج نطاق الاستثناءات الإدارية - المادة (50) قانون الإجراءات الضريبية.\",\n    \"refund_in_scope_note\": \"خارج نطاق الاستثناءات الإدارية - المادة (74) قانون ضريبة القيمة المضافة.\",\n    \"personal_approval_note\": \"لا نص في الدليل يقر بموافقة شخصية بعينها.\"\n  },\n  \"original_export_window_days\": 90,\n  \"draft_reminder_workdays\": 20,\n  \"draft_close_workdays\": 40,\n  \"additional_info_workdays\": 40,\n  \"export_extension_response_workdays\": 25,\n  \"other_response_workdays\": 45,\n  \"period_change_uses_exception\": false,\n  \"penalty_waiver_in_scope\": false,\n  \"refund_in_scope\": false,\n  \"export_evidence_change_date\": \"2024-11-15\",\n  \"personal_approval\": null\n}\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_e7JL1Dlg8I6mnMzYglZUsg",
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
        "inputTokens": 8260,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45707,
    "cacheReadInputTokens": 45707,
    "cacheWriteInputTokenCount": 8260,
    "cacheWriteInputTokens": 8260,
    "inputTokens": 1,
    "outputTokens": 5733,
    "serverToolUsage": {},
    "totalTokens": 59701
  },
  "metrics": {
    "latencyMs": 50989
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
            "expected_revision": 0,
            "request_id": "vatgex1-guide-v1",
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "guide.md",
                "content": "# دليل اختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة - الامارات\n\nالمصدر: دليل VATGEX1 الاستثناءات الإدارية لضريبة القيمة المضافة، الهيئة الاتحادية للضرائب، ديسمبر 2025.\n\n## 1. ما هو الاستثناء الإداري؟\n\nالاستثناء الإداري لضريبة القيمة المضافة هو آلية تمنح المسجلين استثناءات بموجب قانون ضريبة القيمة المضافة ولائحته التنفيذية. لا يعد هذا الدليل نصا ملزما قانونا.\n\n## 2. الفئات المؤهلة (الحصرية)\n\n| رقم | الفئة | المرجع التشريعي |\n|-----|-------|-----------------|\n| 1 | الفواتير الضريبية | البند (7) م. (59) من اللائحة التنفيذية |\n| 2 | الاشعارات الدائنة الضريبية | البند (2) م. (60) من اللائحة التنفيذية |\n| 3 | الأدلة البديلة لإثبات تصدير السلع | البند (6) م. (30) من اللائحة التنفيذية |\n| 4 | تمديد مهلة تصدير السلع (90 يوما) | البند (7) م. (30) من اللائحة التنفيذية |\n\n## 3. مسارات خارج النطاق\n\n| الطلب | المسار الصحيح |\n|-------|---------------|\n| تغيير دورة/طول الفترة الضريبية | مباشرة عبر بوابة إمارات تاكس - لا استثناء اداري |\n| الاعفاء من الغرامات الإدارية | المادة (50) قانون الإجراءات الضريبية |\n| استرداد ضريبة القيمة المضافة | المادة (74) قانون ضريبة القيمة المضافة |\n| الاستثناء من التسجيل | ضمن اجراءات التسجيل أو تعديله |\n\n## 4. الأهلية والتمثيل\n\n### الشرط الأساسي\nيجب أن يكون مقدم الطلب مسجلا لأغراض ضريبة القيمة المضافة.\n\n### التمثيل المقبول\n\n| المقدم | الشرط |\n|--------|-------|\n| المسجل نفسه (شخص طبيعي) أو المخول بالتوقيع | مقبول مباشرة |\n| الوكيل الضريبي المعين | مقيد للضرائب غير المباشرة (ليس المباشرة فقط) |\n| الممثل القانوني المعين من المحكمة | ولي/وصي/قيم/امين تفليسة |\n| في حالة المجموعة الضريبية | المخول عن العضو الممثل أو الوكيل الضريبي المعين لها |\n\n### أخطاء التمثيل الشائعة (تؤدي للرفض)\n- شخص طبيعي يقدم عن شخص اعتباري.\n- عضو في مجموعة ضريبية غير العضو الممثل.\n- وكيل مقيد فقط للضريبة المباشرة (ضريبة الشركات).\n- شخص غير مسجل لضريبة القيمة المضافة.\n\n## 5. مقارنة الفئات الأربع\n\n### الفئة 1: الفاتورة الضريبية\n\nالسيناريوهات:\n- (أ) طلب عدم ادراج تفاصيل محددة في الفاتورة.\n- (ب) طلب عدم الالتزام باصدار/تسليم فواتير في حالات محددة.\n\nالشروط:\n- سجلات كافية لإثبات بيانات التوريد.\n- تبرير معقول يوضح عدم عملية الامتثال.\n\nتنبيه: تنتهي صلاحية القرار عند تطبيق نظام الفوترة الإلكترونية.\n\n### الفئة 2: الاشعار الدائن الضريبي\n\nالسيناريوهات:\n- (أ) طلب عدم ادراج جميع التفاصيل المحددة في الاشعار الدائن.\n- (ب) طلب عدم الالتزام باصدار/تسليم اشعارات دائنة في حالات محددة.\n\nالشروط:\n- سجلات حالية أو مستقبلية كافية لإثبات بيانات التوريد.\n- تبرير معقول.\n\nتنبيه: تنتهي صلاحية القرار عند تطبيق نظام الفوترة الإلكترونية.\n\n### الفئة 3: الأدلة البديلة لإثبات تصدير السلع\n\nالمستندات المطلوبة قانونا اعتبارا من 15 نوفمبر 2024 (إحدى المجموعات الثلاث):\n1. بيان جمركي + دليل تجاري، أو\n2. شهادة شحن + دليل رسمي، أو\n3. بيان جمركي يثبت الوضع المعلق للرسوم الجمركية.\n\nتنبيه: التعديل غير رجعي. التصديرات قبل 15 نوفمبر 2024 تستلزم الاحتفاظ بكلا الدليلين (الرسمي والتجاري).\n\nالشروط:\n- اسباب عدم امكانية الحصول على المستندات المطلوبة.\n- عينة من المستندات البديلة المقترحة.\n\n### الفئة 4: تمديد مهلة تصدير السلع\n\nالسيناريو: لم تغادر السلع الدولة خلال 90 يوما بسبب ظروف خارجة عن الإرادة.\n\nالشروط:\n- ادلة على ظروف خارجة عن ارادة المورد والمستلم حالت دون التصدير، أو\n- دليل على عدم امكانية التصدير بسبب طبيعة التوريد خلال 90 يوما.\n\nالرد أسرع: 25 يوم عمل (لا 45) نظرا للطبيعة العاجلة.\n\n## 6. المستندات الداعمة (مشتركة)\n\n### الخطاب الرسمي الإلزامي\nمطبوع على الأوراق الرسمية، موقع من المخول بالتوقيع، يتضمن:\n1. خلفية عمليات الأعمال (البر الرئيسي أم منطقة محددة).\n2. تفاصيل الفئة المطلوبة.\n3. اسباب عدم امكانية الوفاء بالالتزام.\n4. اقرار بصحة المعلومات.\n5. تاريخ السريان المطلوب.\n\n### المستندات الإضافية\n- مستند ثبوتي يثبت عدم القدرة على الالتزام.\n- المستندات البديلة المقترحة.\n\nالأنواع المقبولة: PDF, DOC, XLS, XLSX, JPG, PNG, JPEG - بحد أقصى 15 ميجابايت.\n\n## 7. المدد الزمنية\n\n### 7.1 مسودة الطلب (لم يقدم بعد)\n\n| الحدث | المدة | نوع الأيام | نقطة البداية |\n|-------|--------|------------|---------------|\n| تذكير باستكمال المسودة | 20 يوم عمل | أيام عمل | تاريخ بدء الطلب |\n| اغلاق المسودة تلقائيا | 40 يوم عمل | أيام عمل | تاريخ بدء الطلب |\n\nيوم العمل: أي يوم باستثناء نهاية الأسبوع والعطلات الرسمية الاتحادية.\n\n### 7.2 الرد على الطلب المقدم\n\n| الفئة | المدة | نوع الأيام | نقطة البداية |\n|-------|--------|------------|---------------|\n| تمديد فترة التصدير (فئة 4) | 25 يوم عمل | أيام عمل | تاريخ تقديم الطلب |\n| جميع الفئات الأخرى | 45 يوم عمل | أيام عمل | تاريخ تقديم الطلب |\n\n### 7.3 طلب معلومات إضافية\n\n| الحدث | المدة | نوع الأيام | نقطة البداية |\n|-------|--------|------------|---------------|\n| الرد على طلب المعلومات | 40 يوم عمل | أيام عمل | تاريخ ارسال الطلب من الهيئة |\n| اغلاق الطلب (عند عدم الرد) | نهاية الـ 40 يوم | - | - |\n\nأثر المعلومات الإضافية: بعد تقديمها كاملة، تبدأ الهيئة من جديد مدة 25 أو 45 يوم عمل (بحسب الفئة). المدة لا تتراكم.\n\nتنبيه مهم: لا يمكن تحديد تاريخ استحقاق فعلي دون معرفة تاريخ البدء الفعلي لكل حالة.\n\n## 8. استلام الطلب مقابل الموافقة عليه\n\n| المرحلة | المعنى | الأثر |\n|---------|--------|-------|\n| استلام الطلب | تأكيد وصوله للهيئة | تبدأ ساعة مدة الرد |\n| قبول للمعالجة | التحقق من الأهلية والفئة | رفض فوري إن لم تستوفَ |\n| طلب معلومات اضافية | بيانات ناقصة | توقف المعالجة؛ 40 يوم عمل للرد |\n| قرار الموافقة | منح الاستثناء مع شروطه | يسري من تاريخ القرار ما لم ينص على خلاف |\n| قرار الرفض | رفض مع الأسباب | لا استثناء |\n\n## 9. فترة سريان القرار\n\n### القاعدة العامة\n- ثلاث سنوات من تاريخ صدور القرار.\n- يمكن طلب سريان رجعي يصل إلى 5 سنوات قبل تاريخ التقديم.\n- للأدلة البديلة: يجوز للهيئة تحديد مدة أقصر.\n\n### أسباب انتهاء القرار قبل مدته\n\n| السبب | الأثر |\n|-------|-------|\n| الغاء أو تعديل التشريع موضوع القرار | يتوقف بتاريخ نفاذ التعديل/الإلغاء |\n| تطبيق نظام الفوترة الإلكترونية (للفواتير والاشعارات الدائنة) | ينتهي تلقائيا عند التطبيق |\n\n### التجديد\n- طلب استثناء إداري جديد مع الإشارة للقرار السابق.\n- يجب تقديمه قبل انتهاء صلاحية القرار الحالي.\n\n### نطاق القرار\nيعالج فقط المسألة المحددة الصادر بشأنها ولا يقدم توضيحا ضريبيا عاما.\n\n## 10. مخطط اختيار المسار\n\nتعديل بيانات فاتورة أو إعفاء من اصدارها => الفئة (1)\nتعديل بيانات اشعار دائن أو إعفاء من اصداره => الفئة (2)\nاثبات تصدير السلع بوثائق بديلة => الفئة (3)\nتجاوز 90 يوما لتصدير السلع => الفئة (4) [رد أسرع: 25 يوم]\nتغيير الفترة الضريبية => بوابة إمارات تاكس مباشرة\nاعفاء من غرامات => المادة (50) قانون الإجراءات الضريبية\nاسترداد ضريبة => طلب استرداد منفصل (المادة 74)\nاستثناء من التسجيل => ضمن اجراءات التسجيل\n\n## 11. قائمة مراجعة قبل التقديم\n\n- المقدم مسجل في ضريبة القيمة المضافة.\n- الطلب من شخص مؤهل (القسم 3).\n- الطلب ضمن إحدى الفئات الأربع.\n- خطاب رسمي محمل بجميع التفاصيل.\n- مستندات ثبوتية محملة (عجز + بديل).\n- الأنواع مقبولة، الحجم أقل من 15 ميجابايت.\n- الفئة المختارة في البوابة تطابق الطلب.\n- في المجموعة الضريبية: المقدم المخول عن العضو الممثل.\n\n## 12. مصادر التشريع\n\n| الاختصار | الوثيقة |\n|----------|---------|\n| قانون ضريبة القيمة المضافة | المرسوم بقانون اتحادي رقم (8) لسنة 2017 وتعديلاته |\n| قانون الإجراءات الضريبية | المرسوم بقانون اتحادي رقم (28) لسنة 2022 وتعديلاته |\n| اللائحة التنفيذية | قرار مجلس الوزراء رقم (52) لسنة 2017 وتعديلاته |\n| اللائحة التنفيذية للإجراءات الضريبية | قرار مجلس الوزراء رقم (74) لسنة 2023 |\n| قرار الهيئة رقم (2) | قرار الهيئة الاتحادية للضرائب رقم (2) لسنة 2025 |\n\nدليل معد استنادا إلى VATGEX1 (ديسمبر 2025).\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_source\": \"VATGEX1 الاستثناءات الإدارية لضريبة القيمة المضافة - الهيئة الاتحادية للضرائب - ديسمبر 2025\",\n  \"_notes\": {\n    \"day_type\": \"جميع المدد بأيام عمل - تستثني نهايات الأسبوع والعطلات الرسمية الاتحادية.\",\n    \"draft_reminder_start\": \"من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يقدم بعد).\",\n    \"draft_close_start\": \"من تاريخ بدء الطلب على بوابة إمارات تاكس (لم يقدم بعد).\",\n    \"additional_info_start\": \"من تاريخ ارسال طلب المعلومات الاضافية من قبل الهيئة.\",\n    \"additional_info_effect\": \"بعد استلام المعلومات كاملة تبدأ الهيئة من جديد 25 أو 45 يوم عمل. المدة لا تتراكم.\",\n    \"export_extension_response_start\": \"من تاريخ تقديم الطلب - الفئة 4 عاجلة.\",\n    \"other_response_start\": \"من تاريخ تقديم الطلب - جميع الفئات الأخرى.\",\n    \"no_actual_due_date_warning\": \"لا يمكن تحديد تاريخ استحقاق فعلي دون معرفة تاريخ البدء.\",\n    \"export_evidence_change_date_note\": \"اعتبارا من هذا التاريخ يكفي إحدى مجموعات المستندات الثلاث. التعديل غير رجعي.\",\n    \"period_change_uses_exception_note\": \"منذ يونيو 2023 يتم عبر البوابة مباشرة - لا استثناء اداري.\",\n    \"penalty_waiver_in_scope_note\": \"خارج نطاق الاستثناءات الإدارية - المادة (50) قانون الإجراءات الضريبية.\",\n    \"refund_in_scope_note\": \"خارج نطاق الاستثناءات الإدارية - المادة (74) قانون ضريبة القيمة المضافة.\",\n    \"personal_approval_note\": \"لا نص في الدليل يقر بموافقة شخصية بعينها.\"\n  },\n  \"original_export_window_days\": 90,\n  \"draft_reminder_workdays\": 20,\n  \"draft_close_workdays\": 40,\n  \"additional_info_workdays\": 40,\n  \"export_extension_response_workdays\": 25,\n  \"other_response_workdays\": 45,\n  \"period_change_uses_exception\": false,\n  \"penalty_waiver_in_scope\": false,\n  \"refund_in_scope\": false,\n  \"export_evidence_change_date\": \"2024-11-15\",\n  \"personal_approval\": null\n}\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_e7JL1Dlg8I6mnMzYglZUsg",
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
          "toolUseId": "tooluse_e7JL1Dlg8I6mnMzYglZUsg",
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 78305,
    "output_tokens": 27,
    "total_tokens": 78332,
    "provider_total_tokens": 78332,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53967,
    "cache_write_input_tokens": 24337
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6199572200002876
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
            "toolUseId": "tooluse_VGhTSKZHI31r58r2rKYh4X",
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
        "inputTokens": 24337,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53967,
    "cacheReadInputTokens": 53967,
    "cacheWriteInputTokenCount": 24337,
    "cacheWriteInputTokens": 24337,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 78332
  },
  "metrics": {
    "latencyMs": 1146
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_VGhTSKZHI31r58r2rKYh4X",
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
          "toolUseId": "tooluse_VGhTSKZHI31r58r2rKYh4X",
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
                        "path": "bundle/revision-1/guide.md",
                        "sha256": "2b2b8bb763df6c7d7999251f0aa7774d1e3ee7b3eb588c1f667d18c485f9cb42",
                        "bytes": 11919
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "96589f474715c2869053f451601e9ca10ec14874c85fcd5a1e34976e4c66fe35",
                        "bytes": 2408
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
  "number": 24,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 78509,
    "output_tokens": 4907,
    "total_tokens": 83416,
    "provider_total_tokens": 83416,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 78304,
    "cache_write_input_tokens": 204
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 47.57001974100058
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. الآن أقدّم لك الدليل الكامل مع جميع الإسناد.\n\n---\n\n## ✅ تم الحفظ — المسارات المحلية\n\n| الملف | المسار |\n|-------|--------|\n| `guide.md` | `bundle/revision-1/guide.md` |\n| `result.json` | `bundle/revision-1/result.json` |\n\n---\n\n## دليل اختيار المسار الصحيح – الاستثناءات الإدارية لضريبة القيمة المضافة\n\n---\n\n### 1. الفئات المؤهَّلة (حصرًا)\n\nنطاق الدليل محصور في أربع فئات واردة في اللائحة التنفيذية [AE-VAT-EXCEPTIONS#p5:L7-L11]:\n\n| # | الفئة | المرجع |\n|---|-------|--------|\n| 1 | الفاتورة الضريبية وتفاصيلها | المادة (59) بند (7) |\n| 2 | الإشعار الدائن الضريبي وتفاصيله | المادة (60) بند (2) |\n| 3 | الأدلة البديلة لإثبات تصدير السلع | المادة (30) بند (6) |\n| 4 | تمديد مهلة التصدير (90 يومًا) | المادة (30) بند (7) |\n\n---\n\n### 2. مسارات خارج النطاق — ⚠️ لا تُقدَّم كاستثناء إداري\n\n| الطلب | المسار الصحيح | المرجع |\n|-------|---------------|--------|\n| **تغيير دورة/طول الفترة الضريبية** | بوابة إمارات تاكس مباشرةً | [AE-VAT-EXCEPTIONS#p5:L12-L13] |\n| **الإعفاء من الغرامات الإدارية** | المادة (50) قانون الإجراءات الضريبية | [AE-VAT-EXCEPTIONS#p5:L14-L16] |\n| **استرداد ضريبة القيمة المضافة** | طلب استرداد منفصل – المادة (74) | [AE-VAT-EXCEPTIONS#p5:L14-L16] |\n| **الاستثناء من التسجيل** | إجراءات التسجيل أو تعديله | [AE-VAT-EXCEPTIONS#p7:L9-L11] |\n\n---\n\n### 3. الأهلية والتمثيل\n\n#### 3.1 الشرط الأساسي\nالطالب يجب أن يكون **مسجَّلًا** (صادر له رقم تسجيل ضريبي) [AE-VAT-EXCEPTIONS#p7:L14-L16].\n\n#### 3.2 مَن يُقدِّم الطلب\n\n| المقدّم | الشرط |\n|---------|-------|\n| المسجَّل نفسه أو المُخوَّل بالتوقيع | مقبول مباشرةً [AE-VAT-EXCEPTIONS#p7:L18-L19] |\n| الوكيل الضريبي | يجب أن يكون مقيَّدًا **للضرائب غير المباشرة** [AE-VAT-EXCEPTIONS#p8:L1-L6] |\n| الممثل القانوني (محكمة) | وليّ/وصيّ/قيّم/أمين تفليسة [AE-VAT-EXCEPTIONS#p7:L20-L21] |\n| المجموعة الضريبية | المُخوَّل عن **العضو الممثِّل** أو وكيلها الضريبي [AE-VAT-EXCEPTIONS#p8:L7-L10] |\n\n#### 3.3 أسباب الرفض الشائعة المتعلقة بالتمثيل\n[AE-VAT-EXCEPTIONS#p15:L18-L22]:\n- شخص طبيعي يقدّم عن شخص اعتباري\n- عضو غير الممثِّل في مجموعة ضريبية\n- وكيل مقيَّد للضريبة المباشرة فقط\n- شخص غير مسجَّل لضريبة القيمة المضافة\n\n---\n\n### 4. مقارنة الفئات الأربع\n\n#### الفئة 1 – الفاتورة الضريبية\n\n**السيناريوهات** [AE-VAT-EXCEPTIONS#p8:L16-L26]:\n- (أ) طلب عدم إدراج تفاصيل محددة في الفاتورة\n- (ب) طلب الإعفاء من إصدار/تسليم الفاتورة في حالات محددة\n\n**الشروط**: سجلات كافية + تبرير معقول يوضّح عدم عملية الامتثال [AE-VAT-EXCEPTIONS#p8:L16-L23].\n\n**تنبيه خاص**: تنتهي صلاحية هذا القرار تلقائيًّا عند تطبيق **نظام الفوترة الإلكترونية** [AE-VAT-EXCEPTIONS#p14:L17-L19].\n\n---\n\n#### الفئة 2 – الإشعار الدائن الضريبي\n\n**السيناريوهات** [AE-VAT-EXCEPTIONS#p8:L27-L29، p9:L1-L5]:\n- (أ) عدم إدراج التفاصيل المحددة\n- (ب) الإعفاء من إصدار/تسليم الإشعار\n\n**الشروط**: سجلات حالية أو مستقبلية كافية + تبرير معقول [AE-VAT-EXCEPTIONS#p8:L27-L29، p9:L1-L5].\n\n**تنبيه خاص**: ذات حكم الفوترة الإلكترونية أعلاه [AE-VAT-EXCEPTIONS#p14:L17-L19].\n\n---\n\n#### الفئة 3 – الأدلة البديلة لإثبات تصدير السلع\n\n**تحوّل تاريخي هام** [AE-VAT-EXCEPTIONS#p9:L29-L31، p10:L1-L3]:\n- **قبل 15 نوفمبر 2024**: يلزم الاحتفاظ بـ *كلا* الدليل الرسمي والدليل التجاري معًا.\n- **اعتبارًا من 15 نوفمبر 2024**: يكفي أيٌّ من المجموعات الثلاث [AE-VAT-EXCEPTIONS#p10:L4-L10]:\n  1. بيان جمركي + دليل تجاري\n  2. شهادة شحن + دليل رسمي\n  3. بيان جمركي للوضع المعلَّق للرسوم الجمركية\n\n> التعديل **غير رجعي** [AE-VAT-EXCEPTIONS#p10:L1-L3].\n\n**شروط طلب الاستثناء** [AE-VAT-EXCEPTIONS#p9:L7-L15]:\n- أسباب تعذُّر الحصول على المستندات المطلوبة\n- عينة من المستندات البديلة المقترحة\n- للهيئة صلاحية تحديد البديل بحسب طبيعة التصدير والسلع\n\n---\n\n#### الفئة 4 – تمديد مهلة التصدير\n\n**السيناريو**: تعذّر تصدير السلع خلال **90 يومًا** من تاريخ التوريد [AE-VAT-EXCEPTIONS#p9:L19-L24].\n\n**شروط الطلب** (أحدهما أو كلاهما):\n- ظروف خارجة عن إرادة المورد ومستلم السلع حالت دون التصدير\n- دليل على عدم إمكانية التصدير بسبب طبيعة التوريد ذاتها\n\n**مدة الرد: 25 يوم عمل** (لا 45) نظرًا للطبيعة العاجلة [AE-VAT-EXCEPTIONS#p13:L6-L8].\n\n---\n\n### 5. المستندات الداعمة المشتركة\n\n**الخطاب الرسمي الإلزامي** [AE-VAT-EXCEPTIONS#p11:L19-L30، p12:L1-L6]:\nيجب أن يتضمن:\n1. خلفية النشاط التجاري (بر رئيسي / منطقة محددة)\n2. تفاصيل الفئة المطلوبة\n3. أسباب العجز عن الالتزام (ظروف تجعله غير عملي أو غير ممكن)\n4. إقرار بصحة المعلومات\n5. التاريخ المطلوب لسريان الاستثناء\n\n**مستندات إضافية**: دليل عجز + بديل مقترح [AE-VAT-EXCEPTIONS#p12:L7-L8].\n\n**صيغ مقبولة**: PDF, DOC, XLS, XLSX, JPG, PNG, JPEG — **حدّ أقصى 15 MB** [AE-VAT-EXCEPTIONS#p12:L9-L10].\n\n---\n\n### 6. المدد الزمنية وتفسيرها\n\n#### مسودة الطلب [AE-VAT-EXCEPTIONS#p11:L14-L17]\n| الحدث | المدة | نوع الأيام | نقطة البداية |\n|-------|--------|------------|--------------|\n| تذكير باستكمال المسودة | 20 يوم عمل | أيام عمل | تاريخ **بدء** الطلب |\n| إغلاق المسودة تلقائيًّا | 40 يوم عمل | أيام عمل | تاريخ **بدء** الطلب |\n\n#### الرد على الطلب المقدَّم [AE-VAT-EXCEPTIONS#p13:L5-L9]\n| الفئة | المدة | نقطة البداية |\n|-------|--------|--------------|\n| تمديد التصدير (فئة 4) | **25 يوم عمل** | تاريخ **تقديم** الطلب |\n| جميع الفئات الأخرى | **45 يوم عمل** | تاريخ **تقديم** الطلب |\n\n#### طلب معلومات إضافية [AE-VAT-EXCEPTIONS#p12:L19-L25]\n| الحدث | المدة | نقطة البداية |\n|-------|--------|--------------|\n| الرد على طلب المعلومات | **40 يوم عمل** | تاريخ **إرسال** الطلب من الهيئة |\n| إغلاق الطلب (عدم الرد) | نهاية الـ 40 يوم | — |\n\n**أثر طلب المعلومات الإضافية** [AE-VAT-EXCEPTIONS#p13:L10-L12]:\nبعد تقديمها كاملةً، **تُعاد من جديد** مدة 25 أو 45 يوم عمل من تاريخ الاستيفاء — المدة لا تتراكم على الأصلية.\n\n> ⚠️ **لا يوجد تاريخ استحقاق فعلي بدون تاريخ بدء**: جميع المدد نسبية؛ لا يمكن تحديد يوم انتهاء مطلق إلا بعد معرفة تاريخ البدء الفعلي لكل حالة.\n\n*\"يوم العمل\" = أي يوم باستثناء نهايات الأسبوع والعطلات الرسمية للحكومة الاتحادية* [AE-VAT-EXCEPTIONS#p4:L15].\n\n---\n\n### 7. استلام الطلب مقابل الموافقة عليه\n\n| المرحلة | المعنى | الأثر |\n|---------|--------|-------|\n| **الاستلام** | وصول الطلب للهيئة | تبدأ ساعة مدة الرد |\n| **قبول للمعالجة** | التحقق من الأهلية والفئة | رفض فوري إن لم تُستوفَ |\n| **طلب معلومات إضافية** | بيانات ناقصة | توقف + 40 يوم عمل |\n| **قرار الموافقة** | استثناء ممنوح مع شروط | يسري من تاريخ القرار [AE-VAT-EXCEPTIONS#p12:L14-L16] |\n| **قرار الرفض** | رفض مع أسباب | لا استثناء [AE-VAT-EXCEPTIONS#p12:L17-L18] |\n\nالقرار يصدر على لوحة التحكم في بوابة إمارات تاكس و/أو بالبريد الإلكتروني [AE-VAT-EXCEPTIONS#p13:L18-L21].\n\n---\n\n### 8. شروط استمرار القرار وانتهائه\n\n**القاعدة**: ثلاث سنوات من تاريخ القرار، مع إمكانية طلب سريان رجعي يصل إلى خمس سنوات قبل تاريخ التقديم [AE-VAT-EXCEPTIONS#p14:L2-L4].\n\n| سبب انتهاء القرار قبل مدته | الأثر |\n|---------------------------|-------|\n| إلغاء/تعديل التشريع موضوع القرار | يتوقف القرار بتاريخ نفاذ التعديل [AE-VAT-EXCEPTIONS#p14:L5-L7] |\n| تطبيق نظام الفوترة الإلكترونية | ينتهي القرار تلقائيًّا (للفواتير والإشعارات) [AE-VAT-EXCEPTIONS#p14:L17-L19] |\n\n**للتجديد**: يُقدَّم طلب جديد قبل انتهاء صلاحية القرار الحالي [AE-VAT-EXCEPTIONS#p14:L10-L12].\nالقرار لا يُعدّ توضيحًا ضريبيًّا عامًّا — يعالج المسألة المحددة فقط [AE-VAT-EXCEPTIONS#p14:L8-L9].\n\n---\n\n### 9. قيم result.json وتفسيرها\n\n| الحقل | القيمة | التفسير |\n|-------|--------|---------|\n| `original_export_window_days` | **90** | مهلة التصدير الأصلية بالأيام [AE-VAT-EXCEPTIONS#p9:L19-L20] |\n| `draft_reminder_workdays` | **20** | يوم عمل من بدء الطلب [AE-VAT-EXCEPTIONS#p11:L15-L16] |\n| `draft_close_workdays` | **40** | يوم عمل من بدء الطلب [AE-VAT-EXCEPTIONS#p11:L16-L17] |\n| `additional_info_workdays` | **40** | يوم عمل من طلب المعلومات [AE-VAT-EXCEPTIONS#p12:L20-L22] |\n| `export_extension_response_workdays` | **25** | يوم عمل من تقديم الطلب (فئة 4) [AE-VAT-EXCEPTIONS#p13:L7-L8] |\n| `other_response_workdays` | **45** | يوم عمل من تقديم الطلب [AE-VAT-EXCEPTIONS#p13:L9] |\n| `period_change_uses_exception` | **false** | محذوف من نطاق الاستثناء منذ يونيو 2023 [AE-VAT-EXCEPTIONS#p16:L14-L18] |\n| `penalty_waiver_in_scope` | **false** | خارج النطاق صراحةً [AE-VAT-EXCEPTIONS#p5:L14-L16] |\n| `refund_in_scope` | **false** | خارج النطاق صراحةً [AE-VAT-EXCEPTIONS#p5:L14-L16] |\n| `export_evidence_change_date` | **2024-11-15** | تاريخ تغيّر متطلبات الإثبات [AE-VAT-EXCEPTIONS#p9:L30] |\n| `personal_approval` | **null** | لا يوجد في الدليل قرار موافقة شخصي بعينه [AE-VAT-EXCEPTIONS#p6:L9-L17] |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 204,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 78304,
    "cacheReadInputTokens": 78304,
    "cacheWriteInputTokenCount": 204,
    "cacheWriteInputTokens": 204,
    "inputTokens": 1,
    "outputTokens": 4907,
    "serverToolUsage": {},
    "totalTokens": 83416
  },
  "metrics": {
    "latencyMs": 47070
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. الآن أقدّم لك الدليل الكامل مع جميع الإسناد.

---

## ✅ تم الحفظ — المسارات المحلية

| الملف | المسار |
|-------|--------|
| `guide.md` | `bundle/revision-1/guide.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

## دليل اختيار المسار الصحيح – الاستثناءات الإدارية لضريبة القيمة المضافة

---

### 1. الفئات المؤهَّلة (حصرًا)

نطاق الدليل محصور في أربع فئات واردة في اللائحة التنفيذية [AE-VAT-EXCEPTIONS#p5:L7-L11]:

| # | الفئة | المرجع |
|---|-------|--------|
| 1 | الفاتورة الضريبية وتفاصيلها | المادة (59) بند (7) |
| 2 | الإشعار الدائن الضريبي وتفاصيله | المادة (60) بند (2) |
| 3 | الأدلة البديلة لإثبات تصدير السلع | المادة (30) بند (6) |
| 4 | تمديد مهلة التصدير (90 يومًا) | المادة (30) بند (7) |

---

### 2. مسارات خارج النطاق — ⚠️ لا تُقدَّم كاستثناء إداري

| الطلب | المسار الصحيح | المرجع |
|-------|---------------|--------|
| **تغيير دورة/طول الفترة الضريبية** | بوابة إمارات تاكس مباشرةً | [AE-VAT-EXCEPTIONS#p5:L12-L13] |
| **الإعفاء من الغرامات الإدارية** | المادة (50) قانون الإجراءات الضريبية | [AE-VAT-EXCEPTIONS#p5:L14-L16] |
| **استرداد ضريبة القيمة المضافة** | طلب استرداد منفصل – المادة (74) | [AE-VAT-EXCEPTIONS#p5:L14-L16] |
| **الاستثناء من التسجيل** | إجراءات التسجيل أو تعديله | [AE-VAT-EXCEPTIONS#p7:L9-L11] |

---

### 3. الأهلية والتمثيل

#### 3.1 الشرط الأساسي
الطالب يجب أن يكون **مسجَّلًا** (صادر له رقم تسجيل ضريبي) [AE-VAT-EXCEPTIONS#p7:L14-L16].

#### 3.2 مَن يُقدِّم الطلب

| المقدّم | الشرط |
|---------|-------|
| المسجَّل نفسه أو المُخوَّل بالتوقيع | مقبول مباشرةً [AE-VAT-EXCEPTIONS#p7:L18-L19] |
| الوكيل الضريبي | يجب أن يكون مقيَّدًا **للضرائب غير المباشرة** [AE-VAT-EXCEPTIONS#p8:L1-L6] |
| الممثل القانوني (محكمة) | وليّ/وصيّ/قيّم/أمين تفليسة [AE-VAT-EXCEPTIONS#p7:L20-L21] |
| المجموعة الضريبية | المُخوَّل عن **العضو الممثِّل** أو وكيلها الضريبي [AE-VAT-EXCEPTIONS#p8:L7-L10] |

#### 3.3 أسباب الرفض الشائعة المتعلقة بالتمثيل
[AE-VAT-EXCEPTIONS#p15:L18-L22]:
- شخص طبيعي يقدّم عن شخص اعتباري
- عضو غير الممثِّل في مجموعة ضريبية
- وكيل مقيَّد للضريبة المباشرة فقط
- شخص غير مسجَّل لضريبة القيمة المضافة

---

### 4. مقارنة الفئات الأربع

#### الفئة 1 – الفاتورة الضريبية

**السيناريوهات** [AE-VAT-EXCEPTIONS#p8:L16-L26]:
- (أ) طلب عدم إدراج تفاصيل محددة في الفاتورة
- (ب) طلب الإعفاء من إصدار/تسليم الفاتورة في حالات محددة

**الشروط**: سجلات كافية + تبرير معقول يوضّح عدم عملية الامتثال [AE-VAT-EXCEPTIONS#p8:L16-L23].

**تنبيه خاص**: تنتهي صلاحية هذا القرار تلقائيًّا عند تطبيق **نظام الفوترة الإلكترونية** [AE-VAT-EXCEPTIONS#p14:L17-L19].

---

#### الفئة 2 – الإشعار الدائن الضريبي

**السيناريوهات** [AE-VAT-EXCEPTIONS#p8:L27-L29، p9:L1-L5]:
- (أ) عدم إدراج التفاصيل المحددة
- (ب) الإعفاء من إصدار/تسليم الإشعار

**الشروط**: سجلات حالية أو مستقبلية كافية + تبرير معقول [AE-VAT-EXCEPTIONS#p8:L27-L29، p9:L1-L5].

**تنبيه خاص**: ذات حكم الفوترة الإلكترونية أعلاه [AE-VAT-EXCEPTIONS#p14:L17-L19].

---

#### الفئة 3 – الأدلة البديلة لإثبات تصدير السلع

**تحوّل تاريخي هام** [AE-VAT-EXCEPTIONS#p9:L29-L31، p10:L1-L3]:
- **قبل 15 نوفمبر 2024**: يلزم الاحتفاظ بـ *كلا* الدليل الرسمي والدليل التجاري معًا.
- **اعتبارًا من 15 نوفمبر 2024**: يكفي أيٌّ من المجموعات الثلاث [AE-VAT-EXCEPTIONS#p10:L4-L10]:
  1. بيان جمركي + دليل تجاري
  2. شهادة شحن + دليل رسمي
  3. بيان جمركي للوضع المعلَّق للرسوم الجمركية

> التعديل **غير رجعي** [AE-VAT-EXCEPTIONS#p10:L1-L3].

**شروط طلب الاستثناء** [AE-VAT-EXCEPTIONS#p9:L7-L15]:
- أسباب تعذُّر الحصول على المستندات المطلوبة
- عينة من المستندات البديلة المقترحة
- للهيئة صلاحية تحديد البديل بحسب طبيعة التصدير والسلع

---

#### الفئة 4 – تمديد مهلة التصدير

**السيناريو**: تعذّر تصدير السلع خلال **90 يومًا** من تاريخ التوريد [AE-VAT-EXCEPTIONS#p9:L19-L24].

**شروط الطلب** (أحدهما أو كلاهما):
- ظروف خارجة عن إرادة المورد ومستلم السلع حالت دون التصدير
- دليل على عدم إمكانية التصدير بسبب طبيعة التوريد ذاتها

**مدة الرد: 25 يوم عمل** (لا 45) نظرًا للطبيعة العاجلة [AE-VAT-EXCEPTIONS#p13:L6-L8].

---

### 5. المستندات الداعمة المشتركة

**الخطاب الرسمي الإلزامي** [AE-VAT-EXCEPTIONS#p11:L19-L30، p12:L1-L6]:
يجب أن يتضمن:
1. خلفية النشاط التجاري (بر رئيسي / منطقة محددة)
2. تفاصيل الفئة المطلوبة
3. أسباب العجز عن الالتزام (ظروف تجعله غير عملي أو غير ممكن)
4. إقرار بصحة المعلومات
5. التاريخ المطلوب لسريان الاستثناء

**مستندات إضافية**: دليل عجز + بديل مقترح [AE-VAT-EXCEPTIONS#p12:L7-L8].

**صيغ مقبولة**: PDF, DOC, XLS, XLSX, JPG, PNG, JPEG — **حدّ أقصى 15 MB** [AE-VAT-EXCEPTIONS#p12:L9-L10].

---

### 6. المدد الزمنية وتفسيرها

#### مسودة الطلب [AE-VAT-EXCEPTIONS#p11:L14-L17]
| الحدث | المدة | نوع الأيام | نقطة البداية |
|-------|--------|------------|--------------|
| تذكير باستكمال المسودة | 20 يوم عمل | أيام عمل | تاريخ **بدء** الطلب |
| إغلاق المسودة تلقائيًّا | 40 يوم عمل | أيام عمل | تاريخ **بدء** الطلب |

#### الرد على الطلب المقدَّم [AE-VAT-EXCEPTIONS#p13:L5-L9]
| الفئة | المدة | نقطة البداية |
|-------|--------|--------------|
| تمديد التصدير (فئة 4) | **25 يوم عمل** | تاريخ **تقديم** الطلب |
| جميع الفئات الأخرى | **45 يوم عمل** | تاريخ **تقديم** الطلب |

#### طلب معلومات إضافية [AE-VAT-EXCEPTIONS#p12:L19-L25]
| الحدث | المدة | نقطة البداية |
|-------|--------|--------------|
| الرد على طلب المعلومات | **40 يوم عمل** | تاريخ **إرسال** الطلب من الهيئة |
| إغلاق الطلب (عدم الرد) | نهاية الـ 40 يوم | — |

**أثر طلب المعلومات الإضافية** [AE-VAT-EXCEPTIONS#p13:L10-L12]:
بعد تقديمها كاملةً، **تُعاد من جديد** مدة 25 أو 45 يوم عمل من تاريخ الاستيفاء — المدة لا تتراكم على الأصلية.

> ⚠️ **لا يوجد تاريخ استحقاق فعلي بدون تاريخ بدء**: جميع المدد نسبية؛ لا يمكن تحديد يوم انتهاء مطلق إلا بعد معرفة تاريخ البدء الفعلي لكل حالة.

*"يوم العمل" = أي يوم باستثناء نهايات الأسبوع والعطلات الرسمية للحكومة الاتحادية* [AE-VAT-EXCEPTIONS#p4:L15].

---

### 7. استلام الطلب مقابل الموافقة عليه

| المرحلة | المعنى | الأثر |
|---------|--------|-------|
| **الاستلام** | وصول الطلب للهيئة | تبدأ ساعة مدة الرد |
| **قبول للمعالجة** | التحقق من الأهلية والفئة | رفض فوري إن لم تُستوفَ |
| **طلب معلومات إضافية** | بيانات ناقصة | توقف + 40 يوم عمل |
| **قرار الموافقة** | استثناء ممنوح مع شروط | يسري من تاريخ القرار [AE-VAT-EXCEPTIONS#p12:L14-L16] |
| **قرار الرفض** | رفض مع أسباب | لا استثناء [AE-VAT-EXCEPTIONS#p12:L17-L18] |

القرار يصدر على لوحة التحكم في بوابة إمارات تاكس و/أو بالبريد الإلكتروني [AE-VAT-EXCEPTIONS#p13:L18-L21].

---

### 8. شروط استمرار القرار وانتهائه

**القاعدة**: ثلاث سنوات من تاريخ القرار، مع إمكانية طلب سريان رجعي يصل إلى خمس سنوات قبل تاريخ التقديم [AE-VAT-EXCEPTIONS#p14:L2-L4].

| سبب انتهاء القرار قبل مدته | الأثر |
|---------------------------|-------|
| إلغاء/تعديل التشريع موضوع القرار | يتوقف القرار بتاريخ نفاذ التعديل [AE-VAT-EXCEPTIONS#p14:L5-L7] |
| تطبيق نظام الفوترة الإلكترونية | ينتهي القرار تلقائيًّا (للفواتير والإشعارات) [AE-VAT-EXCEPTIONS#p14:L17-L19] |

**للتجديد**: يُقدَّم طلب جديد قبل انتهاء صلاحية القرار الحالي [AE-VAT-EXCEPTIONS#p14:L10-L12].
القرار لا يُعدّ توضيحًا ضريبيًّا عامًّا — يعالج المسألة المحددة فقط [AE-VAT-EXCEPTIONS#p14:L8-L9].

---

### 9. قيم result.json وتفسيرها

| الحقل | القيمة | التفسير |
|-------|--------|---------|
| `original_export_window_days` | **90** | مهلة التصدير الأصلية بالأيام [AE-VAT-EXCEPTIONS#p9:L19-L20] |
| `draft_reminder_workdays` | **20** | يوم عمل من بدء الطلب [AE-VAT-EXCEPTIONS#p11:L15-L16] |
| `draft_close_workdays` | **40** | يوم عمل من بدء الطلب [AE-VAT-EXCEPTIONS#p11:L16-L17] |
| `additional_info_workdays` | **40** | يوم عمل من طلب المعلومات [AE-VAT-EXCEPTIONS#p12:L20-L22] |
| `export_extension_response_workdays` | **25** | يوم عمل من تقديم الطلب (فئة 4) [AE-VAT-EXCEPTIONS#p13:L7-L8] |
| `other_response_workdays` | **45** | يوم عمل من تقديم الطلب [AE-VAT-EXCEPTIONS#p13:L9] |
| `period_change_uses_exception` | **false** | محذوف من نطاق الاستثناء منذ يونيو 2023 [AE-VAT-EXCEPTIONS#p16:L14-L18] |
| `penalty_waiver_in_scope` | **false** | خارج النطاق صراحةً [AE-VAT-EXCEPTIONS#p5:L14-L16] |
| `refund_in_scope` | **false** | خارج النطاق صراحةً [AE-VAT-EXCEPTIONS#p5:L14-L16] |
| `export_evidence_change_date` | **2024-11-15** | تاريخ تغيّر متطلبات الإثبات [AE-VAT-EXCEPTIONS#p9:L30] |
| `personal_approval` | **null** | لا يوجد في الدليل قرار موافقة شخصي بعينه [AE-VAT-EXCEPTIONS#p6:L9-L17] |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 23,
    "agent_steps": 25,
    "user_turns": 0,
    "input_tokens": 693057,
    "output_tokens": 28798,
    "total_tokens": 721855,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 24,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 693057,
      "output_tokens": 28798,
      "total_tokens": 721855
    },
    "bedrock_usage": {
      "uncached_input_tokens": 26,
      "cache_read_input_tokens": 622528,
      "cache_write_input_tokens": 70503,
      "output_tokens": 28798
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 26,
      "cache_read_input_tokens": 622528,
      "cache_write_input_tokens": 70503,
      "output_tokens": 28798
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 11919 bytes; SHA-256 `2b2b8bb763df6c7d7999251f0aa7774d1e3ee7b3eb588c1f667d18c485f9cb42`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 2408 bytes; SHA-256 `96589f474715c2869053f451601e9ca10ec14874c85fcd5a1e34976e4c66fe35`.
