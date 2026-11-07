# Exact Bedrock Converse walkthrough — GOV-TA-JO-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-008-ar",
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
    "conditions_sha256": "3c7d40b34f7d54dc34ab7ffa07de54620a3a342195a8127a11e367bd8799a2e3",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "أنشئ نموذج تكلفة ومسارات لاستبدال جواز السفر الأردني العادي عند التلف أو الفقد، يوضح أثر الفقد المتكرر ومكان الفقد والتلف المتعمد. ليس المطلوب جواز الاستثمار ولا جوازاً مؤقتاً، ولا يوجد ملف شخصي. احفظ calculations.csv بالأعمدة route,issue_fee_jod,increment_vs_damaged_jod والصفوف damaged,first_loss,repeat_loss؛ احسب الفرق عن رسم بدل التالف بالدينار دون إضافة كفالة مفترضة. احفظ result.json بمفاتيح damaged,lost,guarantee_model,conditional_documents,nodes,unknown_inputs. damaged يحتوي issue_fee_jod,published_minutes أعداداً وintentional_damage_investigation قيمة منطقية. lost يحتوي first_issue_fee_jod,repeat_issue_fee_jod,guarantee_min_jod,guarantee_max_jod,previous_guarantee_collection_below_years,published_minutes أعداداً. guarantee_model يميز رسم الإصدار من الكفالة التي تعينها اللجنة ومن استيفاء السابقة، مع صيغة التكلفة المشروطة. unknown_inputs يحتوي loss_count,previous_loss_date,previous_guarantee,committee_guarantee,intentional_damage,location,applicant_age بقيم null. اشرح حدود المدّة والوثائق المشروطة والبدائل في review.md. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus=\"planned\". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8772,
    "output_tokens": 77,
    "total_tokens": 8849,
    "provider_total_tokens": 8849,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7565,
    "cache_write_input_tokens": 1204
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5509895750000169
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالبحث في الوثائق المتاحة للحصول على المعلومات الدقيقة قبل بناء النماذج."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_JR0kRazk8ngR5DjA3gtpN4",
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
        "inputTokens": 1204,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7565,
    "cacheReadInputTokens": 7565,
    "cacheWriteInputTokenCount": 1204,
    "cacheWriteInputTokens": 1204,
    "inputTokens": 3,
    "outputTokens": 77,
    "serverToolUsage": {},
    "totalTokens": 8849
  },
  "metrics": {
    "latencyMs": 1179
  }
}
```

### Model text, verbatim

سأبدأ بالبحث في الوثائق المتاحة للحصول على المعلومات الدقيقة قبل بناء النماذج.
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
        "text": "سأبدأ بالبحث في الوثائق المتاحة للحصول على المعلومات الدقيقة قبل بناء النماذج."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_JR0kRazk8ngR5DjA3gtpN4",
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
          "toolUseId": "tooluse_JR0kRazk8ngR5DjA3gtpN4",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-PASSPORT-LOST",
                    "title": "جواز سفر بدل فاقد",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:08:32.694707+00:00",
                    "sha256": "e247d1a89724739e926acf356a5f47716487444b256718d8e469cac0d0ed340d",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      207
                    ]
                  },
                  {
                    "document_id": "JO-PASSPORT-DAMAGED",
                    "title": "جواز سفر بدل تالف",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:13:05.325630+00:00",
                    "sha256": "18e5b38ee05a82a3c57a6494847ab459ad0498b00e6f6c79543f1dbab6241124",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      195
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
    "input_tokens": 9321,
    "output_tokens": 53,
    "total_tokens": 9374,
    "provider_total_tokens": 9374,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8769,
    "cache_write_input_tokens": 551
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3339639219999526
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
              "document_id": "JO-PASSPORT-DAMAGED"
            },
            "name": "read_document",
            "toolUseId": "tooluse_IXZPFZvQPuqWltzSBuHJWT",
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
        "inputTokens": 551,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8769,
    "cacheReadInputTokens": 8769,
    "cacheWriteInputTokenCount": 551,
    "cacheWriteInputTokens": 551,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 9374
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
            "document_id": "JO-PASSPORT-DAMAGED"
          },
          "name": "read_document",
          "toolUseId": "tooluse_IXZPFZvQPuqWltzSBuHJWT",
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
          "toolUseId": "tooluse_IXZPFZvQPuqWltzSBuHJWT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-DAMAGED",
                  "title": "جواز سفر بدل تالف",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:13:05.325630+00:00",
                  "sha256": "18e5b38ee05a82a3c57a6494847ab459ad0498b00e6f6c79543f1dbab6241124",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    195
                  ]
                },
                "page": 1,
                "total_lines": 195,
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
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 13564,
    "output_tokens": 91,
    "total_tokens": 13655,
    "provider_total_tokens": 13655,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9320,
    "cache_write_input_tokens": 4243
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9228968099999975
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
              "document_id": "JO-PASSPORT-DAMAGED",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_62zd1bdhmg7aKwP8UzHp48",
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
        "inputTokens": 4243,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9320,
    "cacheReadInputTokens": 9320,
    "cacheWriteInputTokenCount": 4243,
    "cacheWriteInputTokens": 4243,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 13655
  },
  "metrics": {
    "latencyMs": 1403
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
            "document_id": "JO-PASSPORT-DAMAGED",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_62zd1bdhmg7aKwP8UzHp48",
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
          "toolUseId": "tooluse_62zd1bdhmg7aKwP8UzHp48",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-DAMAGED",
                  "title": "جواز سفر بدل تالف",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:13:05.325630+00:00",
                  "sha256": "18e5b38ee05a82a3c57a6494847ab459ad0498b00e6f6c79543f1dbab6241124",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    195
                  ]
                },
                "page": 1,
                "total_lines": 195,
                "start_line": 81,
                "end_line": 195,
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
                    "text": "جواز سفر بدل تالف"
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
                    "text": "<tr><td colspan=\"2\">جواز سفر بدل تالف</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>المواطنون الأردنيون</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الأردنية والقنصليات في الخارج.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. احضار حجة وصاية /ولاية لغايات تجديد جواز سفر لمن يلزمهم ذلك.</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3.لولي الأمر (الأب /الأم) الحق في تقديم طلب تجديد جواز سفر لأبنائه القاصرين</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. أن يكون حاصل على بطاقة شخصية لمن أتم سن السادسة عشر</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. يحق للزوجة تجديد جواز السفر لها دون موافقة زوجها.</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"8\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. البطاقة الشخصية لمتلقي الخدمة</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. جواز السفر التالف</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. دفتر خدمة العلم وقد تم تأجيله أو شهادة إنهاء الخدمة بالنسبة للذكور من المواليد المطلوبة لخدمة العلم.</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>4. بطاقات الجسور الصفراء والبطاقة الفلسطينية الإسرائيلية لمن يحملها أو مشروحات المتابعة والتفتيش.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>5. كتاب الموافقة من القيادة العامة للعسكرين وزوجاتهم (في حال عدم وجود اسم الزوج على الجواز). او كتاب شؤون الأفراد او الضباط لمنتسبي الأمن العام و الدفاع المدني"
                  },
                  {
                    "line": 120,
                    "text": "والدرك.</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td>6. حجة الوصاية او ولاية لمن يلزمهم ذلك لغايات اصدار جواز سفر لقاصر.</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td>7. كفالة مالية او تعهد شخصي بالمحافظة على الجواز</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td>8. صور شخصية ملونة عدد 2.</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لقبول الطلب على النظام حسب الأصولوسحب الصورة والمرفقات.</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب.</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية .</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td colspan=\"2\">5. تحويل الطلب إلى قسم الطباعة لطباعة الوثيقة</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td colspan=\"2\">6. تغليف الجواز وقراءته الياً</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td colspan=\"2\">7. تسليم الوثيقة لمتلفي الخدمة بعد تسليم الوصل إلى موظف التسليم.</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>مديرية التعبئة والتجنيد (مشروحات التأجيل أو انهاء الخدمة)</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>دائرة المتابعة والتفتيش (مشروحات بطاقات الجسور)</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td>القيادة العامة (كتاب موافقة للعسكريين موقع ومختوم)</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>دائرة قاضي القضاة</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>المخابرات العامة /للموافقات الأمنية لمن يلزمهم ذلك</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>ملاحظات</td><td>إذا ثبت إن التلف متعمد تحول المعاملة إلى لجنة التحقيق لاتخاذ الإجراءات القانونية والحصول على الموافقات الامنية اللازمة</td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td>الرسوم</td><td>100 دينار</td></tr>"
                  },
                  {
                    "line": 140,
                    "text": "</table>"
                  },
                  {
                    "line": 141,
                    "text": "الخدمات"
                  },
                  {
                    "line": 142,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 143,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 144,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 145,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 146,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 147,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 148,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 149,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 150,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 151,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 152,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 153,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 154,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 155,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 156,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33>"
                  },
                  {
                    "line": 157,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 158,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33>"
                  },
                  {
                    "line": 159,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 160,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 161,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 162,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 163,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 164,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 165,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 166,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 167,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 168,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 169,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 170,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33>"
                  },
                  {
                    "line": 171,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 172,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33>"
                  },
                  {
                    "line": 173,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 174,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 175,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 176,
                    "text": "عدد زوار الموقع: 11949718"
                  },
                  {
                    "line": 177,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 178,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 179,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 180,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 181,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 182,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 183,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 184,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 185,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 186,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 187,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 188,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 189,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 190,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 191,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 192,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 193,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 194,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 195,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 20242,
    "output_tokens": 113,
    "total_tokens": 20355,
    "provider_total_tokens": 20355,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13563,
    "cache_write_input_tokens": 6678
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.288887470000077
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ وثيقة بدل فاقد:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-PASSPORT-LOST",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_0pszNywzjAf7mGkNqUGcJ0",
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
        "inputTokens": 6678,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13563,
    "cacheReadInputTokens": 13563,
    "cacheWriteInputTokenCount": 6678,
    "cacheWriteInputTokens": 6678,
    "inputTokens": 1,
    "outputTokens": 113,
    "serverToolUsage": {},
    "totalTokens": 20355
  },
  "metrics": {
    "latencyMs": 1920
  }
}
```

### Model text, verbatim

الآن أقرأ وثيقة بدل فاقد:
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
        "text": "الآن أقرأ وثيقة بدل فاقد:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-PASSPORT-LOST",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_0pszNywzjAf7mGkNqUGcJ0",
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
          "toolUseId": "tooluse_0pszNywzjAf7mGkNqUGcJ0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-LOST",
                  "title": "جواز سفر بدل فاقد",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:08:32.694707+00:00",
                  "sha256": "e247d1a89724739e926acf356a5f47716487444b256718d8e469cac0d0ed340d",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    207
                  ]
                },
                "page": 1,
                "total_lines": 207,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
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
                    "text": "جواز سفر بدل فاقد"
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
                    "text": "<tr><td colspan=\"2\">جواز سفر بدل فاقد</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>المواطنون الأردنيون</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الأردنية والقنصليات في الخارج.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"5\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن أتم الثامنة عشر</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. احضار حجة وصاية /ولاية لغايات تجديد جواز سفر لمن يلزمهم ذلك.</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3.لولي الأمر (الأب /الأم)الحق في تقديم طلب اصدار بدل فاقد جواز سفر لأبنائه القاصرين.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. أن يكون حاصل على بطاقة شخصية لمن أتم سن السادسة عشر</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. يحق للزوجة ان تحصل على جواز سفر لها دون موافقة زوجها.</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td rowspan=\"14\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. البطاقة الشخصية لمتلقي الخدمة</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>2. موافقة لجنة التحقيق</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>3. دفتر خدمة العلم مؤجل أو شهادة إنهاء الخدمة للمواليد المطلوبة</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>4. بطاقات الجسور والبطاقة الفلسطينية الإسرائيلية أو مشروحات المتابعة والتفتيش.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>5. كتاب الموافقة من القيادة العامة او كتاب شؤون الأفراد/الضباط لمنتسبي الأمن العام و الدفاع المدني والدرك.</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>6. حجة الوصاية او ولاية لمن يلزمهم ذلك لغايات اصدار جواز سفر للقاصر.</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td>7. كفالة مالية من 50-500 دينار</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td>8. بلاغ الفقدان في المركز الأمني</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td>9. الموافقة الامنية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td>10. صور شخصية ملونة عدد 2.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td>11. اذا حدث الفقدان خارج البلاد وقدم من صاحب العلاقة يجب احضار :</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td>- بلاغ الفقدان وترجمته من مركز ترجمه معتمد اذا كان بغير اللغة العربية</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td>- وثيقة سفر اضطرارية اذا قدم الطلب من صاحب العلاقة</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td>- جواز سفر الأجنبي يبين دخوله إلى المملكة</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور تعبئة نموذج طلب الحصول على جواز سفر والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لقبول الطلب على النظام حسب الأصول وسحب الصورة والمرفقات</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td colspan=\"2\">3. تقوم لجنة التحقيق بمخاطبة الجهات الامنية وتحديد قيمة الكفالة المالية</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td colspan=\"2\">4. عند ورود الموافقة يتم اصدار كتاب من لجنة التحقيق وتحول المعاملة لمكتب الجواز</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td colspan=\"2\">5. مراجعة موظف القبول لتخزين حركة التدقيق</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td colspan=\"2\">6. مراجعة أمين المكتب أو مساعده لإجازة الطلب.</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td colspan=\"2\">7. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td colspan=\"2\">8تحويل الطلب إلى قسم الطباعة لطباعة الوثيقة</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>9.تسليم الجواز وقراءته الياً</td><td></td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td colspan=\"2\">10.تسليم الوثيقة لمتلقي الخدمة بعد تسليم الوصل إلى موظف التسليم.</td></tr>"
                  },
                  {
                    "line": 140,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45دقيقة</td></tr>"
                  },
                  {
                    "line": 141,
                    "text": "<tr><td rowspan=\"7\">شركاء الخدمة</td><td>مديرية التعبئة والتجنيد (مشروحات تأجيل او انهاء خدمة العمل)</td></tr>"
                  },
                  {
                    "line": 142,
                    "text": "<tr><td>دائرة المتابعة والتفتيش (مشروحات بطاقات الجسور)</td></tr>"
                  },
                  {
                    "line": 143,
                    "text": "<tr><td>القيادة العامة (كتاب موافقة للعسكريين موقع ومختوم)</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "<tr><td>وزارة العدل (كفالة مالية)</td></tr>"
                  },
                  {
                    "line": 145,
                    "text": "<tr><td>المركز الامني (تعميم بالفقدان)</td></tr>"
                  },
                  {
                    "line": 146,
                    "text": "<tr><td>المخابرات العامة (الموافقة الامنية )</td></tr>"
                  },
                  {
                    "line": 147,
                    "text": "<tr><td>دائرة قاضي القضاة</td></tr>"
                  },
                  {
                    "line": 148,
                    "text": "<tr><td>ملاحظات</td><td>اذا فقد الجواز او الوثيقة الصادرة بعد تقديم الكفالة فلا يصرف الجواز او الوثيقة بدلا من المفقود ما لم تدفع الكفالة وتقديم كفالة جديدة (مدة استحقاق الكفالة هي"
                  },
                  {
                    "line": 149,
                    "text": "المدة القانونية للجواز).</td></tr>"
                  },
                  {
                    "line": 150,
                    "text": "<tr><td rowspan=\"2\">الرسوم</td><td>125 دينار للمرة الاولى</td></tr>"
                  },
                  {
                    "line": 151,
                    "text": "<tr><td>250دينار لاي مرة تلي المرة الأولى وتحصل قيمة الكفالة السابقة اذا مضى عن الفقدان السابق اقل من 5 سنوات.</td></tr>"
                  },
                  {
                    "line": 152,
                    "text": "</table>"
                  },
                  {
                    "line": 153,
                    "text": "الخدمات"
                  },
                  {
                    "line": 154,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 155,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 156,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 157,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 158,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 159,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 160,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 161,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 162,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 163,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 164,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 165,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 166,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 167,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 168,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35>"
                  },
                  {
                    "line": 169,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 170,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35>"
                  },
                  {
                    "line": 171,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 172,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 173,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 174,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 175,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 176,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 177,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 178,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 179,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 180,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 181,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 182,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35>"
                  },
                  {
                    "line": 183,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 184,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35>"
                  },
                  {
                    "line": 185,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 186,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 187,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 188,
                    "text": "عدد زوار الموقع: 11949698"
                  },
                  {
                    "line": 189,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 190,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 191,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 192,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 193,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 194,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 195,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 196,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 197,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 198,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 199,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 200,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 27302,
    "output_tokens": 5780,
    "total_tokens": 33082,
    "provider_total_tokens": 33082,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20241,
    "cache_write_input_tokens": 7060
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 55.325245478000056
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استخلصت كل المعلومات. الآن أبني الملفات الثلاثة وأحفظها معاً:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "jo-passport-cost-model-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "calculations.csv",
                  "content": "route,issue_fee_jod,increment_vs_damaged_jod\ndamaged,100,0\nfirst_loss,125,25\nrepeat_loss,250,150\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"damaged\": {\n    \"issue_fee_jod\": 100,\n    \"published_minutes\": 45,\n    \"intentional_damage_investigation\": true\n  },\n  \"lost\": {\n    \"first_issue_fee_jod\": 125,\n    \"repeat_issue_fee_jod\": 250,\n    \"guarantee_min_jod\": 50,\n    \"guarantee_max_jod\": 500,\n    \"previous_guarantee_collection_below_years\": 5,\n    \"published_minutes\": 45\n  },\n  \"guarantee_model\": {\n    \"description\": \"الكفالة المالية منفصلة تماماً عن رسم الإصدار. رسم الإصدار (125 أو 250 د.أ) يُسدَّد لأمين الصندوق كرسم حكومي ثابت. الكفالة المالية يحدد قيمتها قرار لجنة التحقيق في نطاق 50-500 دينار، وتُودَع لدى وزارة العدل بوصفها ضماناً لمدة المفعول القانوني للجواز. في حالة الفقد المتكرر: إذا مضى على الفقدان السابق أقل من 5 سنوات، تُحصَّل قيمة الكفالة السابقة قبل إصدار الجواز الجديد فضلاً عن رسم الإصدار المضاعف (250 د.أ) وكفالة جديدة تحددها اللجنة.\",\n    \"issue_fee_formula\": \"رسم_الإصدار = 125 إذا كانت المرة الأولى؛ 250 لأي مرة تالية\",\n    \"guarantee_formula\": \"كفالة_جديدة = قرار_اللجنة (50-500 د.أ)؛ وإذا [الفقدان_السابق < 5 سنوات] → استيفاء_الكفالة_السابقة أيضاً\",\n    \"guarantee_duration\": \"مدة الكفالة = المدة القانونية للجواز\",\n    \"guarantee_custodian\": \"وزارة العدل\"\n  },\n  \"conditional_documents\": {\n    \"loss_abroad\": [\n      \"بلاغ الفقدان مترجَم بلغة عربية من مترجم معتمد إذا كان بغير العربية\",\n      \"وثيقة سفر اضطرارية إذا قدَّم صاحب العلاقة الطلب بنفسه من الخارج\",\n      \"جواز السفر الأجنبي المثبِت لدخوله إلى المملكة\"\n    ],\n    \"minors\": [\n      \"حجة وصاية أو ولاية لمن يلزمهم ذلك\"\n    ],\n    \"military_security\": [\n      \"كتاب موافقة القيادة العامة أو كتاب شؤون الأفراد/الضباط لمنتسبي الأمن العام والدفاع المدني والدرك\"\n    ],\n    \"bridge_cards\": [\n      \"بطاقات الجسور والبطاقة الفلسطينية الإسرائيلية أو مشروحات المتابعة والتفتيش\"\n    ],\n    \"males_conscription\": [\n      \"دفتر خدمة العلم مؤجَّل أو شهادة إنهاء الخدمة للمواليد المطلوبة\"\n    ],\n    \"damaged_only_guarantee\": [\n      \"كفالة مالية أو تعهد شخصي بالمحافظة على الجواز (مذكورة في وثائق بدل تالف)\"\n    ]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"موظف قبول المعاملات\",\n      \"action\": \"قبول الطلب على النظام وسحب الصورة والمرفقات\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03_LOSS\",\n      \"actor\": \"لجنة التحقيق\",\n      \"action\": \"مخاطبة الجهات الأمنية وتحديد قيمة الكفالة المالية (مسار الفقد فقط)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03_DAMAGE_CHECK\",\n      \"actor\": \"الموظف المختص\",\n      \"action\": \"فحص الجواز التالف لتقرير ما إذا كان التلف متعمداً أم لا (مسار التلف فقط)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04_DAMAGE_INTENTIONAL\",\n      \"actor\": \"لجنة التحقيق\",\n      \"action\": \"إحالة المعاملة إلى لجنة التحقيق واتخاذ الإجراءات القانونية والحصول على الموافقات الأمنية إذا ثبت أن التلف متعمد\",\n      \"requires\": [\"N03_DAMAGE_CHECK\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04_SECURITY\",\n      \"actor\": \"الجهات الأمنية / المخابرات العامة\",\n      \"action\": \"ورود الموافقة الأمنية وإصدار كتاب من لجنة التحقيق وإحالة المعاملة لمكتب الجواز (مسار الفقد)\",\n      \"requires\": [\"N03_LOSS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"أمين المكتب أو مساعده\",\n      \"action\": \"إجازة الطلب\",\n      \"requires\": [\"N04_SECURITY\", \"N03_DAMAGE_CHECK\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"أمين الصندوق\",\n      \"action\": \"استيفاء الرسوم القانونية (100 د.أ تالف / 125 د.أ أول فقد / 250 د.أ فقد متكرر) وكذلك استيفاء الكفالة السابقة إن لزم\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"قسم الطباعة\",\n      \"action\": \"طباعة الجواز\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"موظف التسليم\",\n      \"action\": \"تغليف الجواز وقراءته آلياً ثم تسليمه لمتلقي الخدمة بعد استلام الوصل\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"loss_count\": null,\n    \"previous_loss_date\": null,\n    \"previous_guarantee\": null,\n    \"committee_guarantee\": null,\n    \"intentional_damage\": null,\n    \"location\": null,\n    \"applicant_age\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة نموذج تكلفة جواز السفر الأردني العادي — بدل تالف وبدل فاقد\n\n> **مصادر الوثائق:** دليل خدمة «جواز سفر بدل تالف» [JO-PASSPORT-DAMAGED] ودليل خدمة «جواز سفر بدل فاقد» [JO-PASSPORT-LOST] — دائرة الأحوال المدنية والجوازات. تاريخ الالتقاط: نوفمبر 2026. لا تاريخ نفاذ مُثبَّت، ومراجعة إنسانية مستقلة معلقة.\n\n---\n\n## 1. الرسوم المنشورة\n\n| المسار | رسم الإصدار (د.أ) | المصدر |\n|---|---|---|\n| بدل تالف | **100** | [JO-PASSPORT-DAMAGED#p1:L139-L139] |\n| بدل فاقد — المرة الأولى | **125** | [JO-PASSPORT-LOST#p1:L150-L150] |\n| بدل فاقد — أي مرة تالية | **250** | [JO-PASSPORT-LOST#p1:L151-L151] |\n\n### حساب الفوارق في calculations.csv\nالمرجع هو رسم بدل التالف (100 د.أ):\n- أول فقد: فارق = 125 − 100 = **25 د.أ**\n- فقد متكرر: فارق = 250 − 100 = **150 د.أ**\n\n---\n\n## 2. الكفالة المالية — نموذج منفصل عن رسم الإصدار\n\n- **النطاق المنشور:** 50–500 دينار أردني [JO-PASSPORT-LOST#p1:L121-L121]\n- **جهة تحديدها:** لجنة التحقيق، وهي تخاطب الجهات الأمنية أولاً [JO-PASSPORT-LOST#p1:L132-L132]\n- **جهة الإيداع:** وزارة العدل [JO-PASSPORT-LOST#p1:L144-L144]\n- **مدة الكفالة:** المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149]\n- **استيفاء الكفالة السابقة:** إذا مضى على الفقدان السابق **أقل من 5 سنوات** تُحصَّل قيمة الكفالة السابقة قبل إصدار الجواز الجديد [JO-PASSPORT-LOST#p1:L151-L151]\n- **الكفالة في مسار التالف:** مذكورة بصيغة «كفالة مالية أو تعهد شخصي» [JO-PASSPORT-DAMAGED#p1:L122-L122]، بدون نطاق رقمي منشور في تلك الصفحة.\n\n> **تنبيه نمذجة:** القيمة الفعلية للكفالة في أي معاملة تحددها اللجنة ولا يمكن حسابها مسبقاً؛ لذا تم إبقاؤها في `unknown_inputs.committee_guarantee = null`.\n\n---\n\n## 3. أثر الفقد المتكرر\n\nتتفاعل ثلاثة مكونات عند الفقد المتكرر:\n1. **مضاعفة رسم الإصدار:** من 125 إلى 250 د.أ (ثابت).\n2. **استيفاء الكفالة السابقة** إن كان الفاصل الزمني < 5 سنوات (متغير بحسب قرار اللجنة السابق).\n3. **كفالة جديدة** يحددها قرار اللجنة الجديدة (50–500 د.أ).\n\nالتكلفة الإجمالية للفقد المتكرر (سيناريو أسوأ حالة):\n> 250 (رسم) + 500 (كفالة سابقة) + 500 (كفالة جديدة) = **1,250 د.أ** (حد أعلى نظري)\n\n---\n\n## 4. أثر مكان الفقد — الفقد خارج المملكة\n\nوثائق إضافية مطلوبة إذا ضاع الجواز خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]:\n- بلاغ الفقدان مترجَم (من مترجم معتمد إن لم يكن بالعربية)\n- وثيقة سفر اضطرارية إذا قدَّم صاحب العلاقة الطلب بنفسه\n- جواز السفر الأجنبي المثبِت للدخول إلى المملكة\n\nلا يوجد في الوثيقتين نص يحدد رسماً مختلفاً بسبب مكان الفقد؛ الرسوم تبقى 125/250 بصرف النظر عن المكان.\n\n---\n\n## 5. التلف المتعمد\n\nإذا ثبت أن التلف متعمد تُحال المعاملة إلى لجنة التحقيق لاتخاذ الإجراءات القانونية والحصول على الموافقات الأمنية [JO-PASSPORT-DAMAGED#p1:L138-L138]. الوثيقة لا تُحدد رسماً إضافياً بالأرقام لهذا المسار ولا المدة الزمنية؛ لذا يُعدّ `intentional_damage` من المدخلات المجهولة الأثر على الرسوم (`unknown_inputs.intentional_damage = null`).\n\n---\n\n## 6. حدود المدة\n\n- الزمن المنشور لكلا المسارين: **45 دقيقة** [JO-PASSPORT-DAMAGED#p1:L132-L132] و[JO-PASSPORT-LOST#p1:L140-L140]\n- هذا الزمن يصف وقت المعالجة داخل المكتب بعد اكتمال الأوراق، ولا يشمل:\n  - وقت انتظار موافقة لجنة التحقيق والجهات الأمنية (مسار الفقد)\n  - وقت الإجراءات القانونية عند التلف المتعمد\n  - وقت استحصال الوثائق الشرطية (مشروحات التجنيد، كتاب القيادة، حجة الولاية…)\n\n---\n\n## 7. الوثائق المشروطة الرئيسية\n\n| الشرط | الوثيقة المطلوبة | المسار |\n|---|---|---|\n| ذكور من المواليد المطلوبة | دفتر خدمة العلم مؤجل/شهادة إنهاء | تالف [L117] + فاقد [L117] |\n| يحمل بطاقة جسور/فلسطينية | بطاقات الجسور أو مشروحات المتابعة | تالف [L118] + فاقد [L118] |\n| عسكريون/زوجاتهم (بدون اسم زوج بالجواز) | كتاب موافقة القيادة العامة | تالف [L119] + فاقد [L119] |\n| قاصر | حجة وصاية/ولاية | تالف [L121] + فاقد [L120] |\n| فقدان خارج المملكة | بلاغ مترجم + وثيقة اضطرارية + جواز أجنبي | فاقد [L125-L128] |\n| بدل فاقد (دائماً) | موافقة لجنة التحقيق + بلاغ أمني + موافقة أمنية | فاقد [L116, L122, L123] |\n\n---\n\n## 8. المدخلات المجهولة وأثرها\n\n| المتغير | الأثر عند معرفته |\n|---|---|\n| `loss_count` | تحديد الرسم: 125 أم 250 |\n| `previous_loss_date` | هل تُحصَّل الكفالة السابقة؟ (< 5 سنوات) |\n| `previous_guarantee` | مبلغ الكفالة السابقة المستحق إن انطبق الشرط |\n| `committee_guarantee` | القيمة الفعلية للكفالة الجديدة (50–500) |\n| `intentional_damage` | هل تُحال إلى لجنة التحقيق؟ (يُطيل المسار) |\n| `location` | هل يتطلب وثائق إضافية للفقد في الخارج؟ |\n| `applicant_age` | هل يشترط البطاقة الشخصية (≥ 16)؟ حضور شخصي (≥ 18 للفقد)؟ |\n\n---\n\n## 9. ما لا تكفي الأدلة لتحديده\n\n- **رسم أو غرامة إضافية عند التلف المتعمد:** الوثيقة تذكر الإجراء القانوني لكنها لا تُرقّم غرامة منفصلة.\n- **القيمة الفعلية للكفالة في مسار التالف:** الوثيقة تذكر «كفالة مالية أو تعهد شخصي» دون نطاق رقمي.\n- **مدة انتظار الموافقة الأمنية ولجنة التحقيق:** غير منشورة في دليل الخدمة.\n- **رسوم السفارات والقنصليات:** يُشار إليها مكاناً للتقديم لكن جدول الرسوم الخارجية غير موجود في الوثيقتين.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_fiBWjcCAhKls3GJfiWVqIU",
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
        "inputTokens": 7060,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20241,
    "cacheReadInputTokens": 20241,
    "cacheWriteInputTokenCount": 7060,
    "cacheWriteInputTokens": 7060,
    "inputTokens": 1,
    "outputTokens": 5780,
    "serverToolUsage": {},
    "totalTokens": 33082
  },
  "metrics": {
    "latencyMs": 54895
  }
}
```

### Model text, verbatim

استخلصت كل المعلومات. الآن أبني الملفات الثلاثة وأحفظها معاً:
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
        "text": "استخلصت كل المعلومات. الآن أبني الملفات الثلاثة وأحفظها معاً:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "jo-passport-cost-model-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "calculations.csv",
                "content": "route,issue_fee_jod,increment_vs_damaged_jod\ndamaged,100,0\nfirst_loss,125,25\nrepeat_loss,250,150\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"damaged\": {\n    \"issue_fee_jod\": 100,\n    \"published_minutes\": 45,\n    \"intentional_damage_investigation\": true\n  },\n  \"lost\": {\n    \"first_issue_fee_jod\": 125,\n    \"repeat_issue_fee_jod\": 250,\n    \"guarantee_min_jod\": 50,\n    \"guarantee_max_jod\": 500,\n    \"previous_guarantee_collection_below_years\": 5,\n    \"published_minutes\": 45\n  },\n  \"guarantee_model\": {\n    \"description\": \"الكفالة المالية منفصلة تماماً عن رسم الإصدار. رسم الإصدار (125 أو 250 د.أ) يُسدَّد لأمين الصندوق كرسم حكومي ثابت. الكفالة المالية يحدد قيمتها قرار لجنة التحقيق في نطاق 50-500 دينار، وتُودَع لدى وزارة العدل بوصفها ضماناً لمدة المفعول القانوني للجواز. في حالة الفقد المتكرر: إذا مضى على الفقدان السابق أقل من 5 سنوات، تُحصَّل قيمة الكفالة السابقة قبل إصدار الجواز الجديد فضلاً عن رسم الإصدار المضاعف (250 د.أ) وكفالة جديدة تحددها اللجنة.\",\n    \"issue_fee_formula\": \"رسم_الإصدار = 125 إذا كانت المرة الأولى؛ 250 لأي مرة تالية\",\n    \"guarantee_formula\": \"كفالة_جديدة = قرار_اللجنة (50-500 د.أ)؛ وإذا [الفقدان_السابق < 5 سنوات] → استيفاء_الكفالة_السابقة أيضاً\",\n    \"guarantee_duration\": \"مدة الكفالة = المدة القانونية للجواز\",\n    \"guarantee_custodian\": \"وزارة العدل\"\n  },\n  \"conditional_documents\": {\n    \"loss_abroad\": [\n      \"بلاغ الفقدان مترجَم بلغة عربية من مترجم معتمد إذا كان بغير العربية\",\n      \"وثيقة سفر اضطرارية إذا قدَّم صاحب العلاقة الطلب بنفسه من الخارج\",\n      \"جواز السفر الأجنبي المثبِت لدخوله إلى المملكة\"\n    ],\n    \"minors\": [\n      \"حجة وصاية أو ولاية لمن يلزمهم ذلك\"\n    ],\n    \"military_security\": [\n      \"كتاب موافقة القيادة العامة أو كتاب شؤون الأفراد/الضباط لمنتسبي الأمن العام والدفاع المدني والدرك\"\n    ],\n    \"bridge_cards\": [\n      \"بطاقات الجسور والبطاقة الفلسطينية الإسرائيلية أو مشروحات المتابعة والتفتيش\"\n    ],\n    \"males_conscription\": [\n      \"دفتر خدمة العلم مؤجَّل أو شهادة إنهاء الخدمة للمواليد المطلوبة\"\n    ],\n    \"damaged_only_guarantee\": [\n      \"كفالة مالية أو تعهد شخصي بالمحافظة على الجواز (مذكورة في وثائق بدل تالف)\"\n    ]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"مقدم الطلب\",\n      \"action\": \"مراجعة مكتب خدمة الجمهور وتعبئة نموذج الطلب والحصول على رقم الدور\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"موظف قبول المعاملات\",\n      \"action\": \"قبول الطلب على النظام وسحب الصورة والمرفقات\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03_LOSS\",\n      \"actor\": \"لجنة التحقيق\",\n      \"action\": \"مخاطبة الجهات الأمنية وتحديد قيمة الكفالة المالية (مسار الفقد فقط)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03_DAMAGE_CHECK\",\n      \"actor\": \"الموظف المختص\",\n      \"action\": \"فحص الجواز التالف لتقرير ما إذا كان التلف متعمداً أم لا (مسار التلف فقط)\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04_DAMAGE_INTENTIONAL\",\n      \"actor\": \"لجنة التحقيق\",\n      \"action\": \"إحالة المعاملة إلى لجنة التحقيق واتخاذ الإجراءات القانونية والحصول على الموافقات الأمنية إذا ثبت أن التلف متعمد\",\n      \"requires\": [\"N03_DAMAGE_CHECK\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04_SECURITY\",\n      \"actor\": \"الجهات الأمنية / المخابرات العامة\",\n      \"action\": \"ورود الموافقة الأمنية وإصدار كتاب من لجنة التحقيق وإحالة المعاملة لمكتب الجواز (مسار الفقد)\",\n      \"requires\": [\"N03_LOSS\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"أمين المكتب أو مساعده\",\n      \"action\": \"إجازة الطلب\",\n      \"requires\": [\"N04_SECURITY\", \"N03_DAMAGE_CHECK\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"أمين الصندوق\",\n      \"action\": \"استيفاء الرسوم القانونية (100 د.أ تالف / 125 د.أ أول فقد / 250 د.أ فقد متكرر) وكذلك استيفاء الكفالة السابقة إن لزم\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"قسم الطباعة\",\n      \"action\": \"طباعة الجواز\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"موظف التسليم\",\n      \"action\": \"تغليف الجواز وقراءته آلياً ثم تسليمه لمتلقي الخدمة بعد استلام الوصل\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"loss_count\": null,\n    \"previous_loss_date\": null,\n    \"previous_guarantee\": null,\n    \"committee_guarantee\": null,\n    \"intentional_damage\": null,\n    \"location\": null,\n    \"applicant_age\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة نموذج تكلفة جواز السفر الأردني العادي — بدل تالف وبدل فاقد\n\n> **مصادر الوثائق:** دليل خدمة «جواز سفر بدل تالف» [JO-PASSPORT-DAMAGED] ودليل خدمة «جواز سفر بدل فاقد» [JO-PASSPORT-LOST] — دائرة الأحوال المدنية والجوازات. تاريخ الالتقاط: نوفمبر 2026. لا تاريخ نفاذ مُثبَّت، ومراجعة إنسانية مستقلة معلقة.\n\n---\n\n## 1. الرسوم المنشورة\n\n| المسار | رسم الإصدار (د.أ) | المصدر |\n|---|---|---|\n| بدل تالف | **100** | [JO-PASSPORT-DAMAGED#p1:L139-L139] |\n| بدل فاقد — المرة الأولى | **125** | [JO-PASSPORT-LOST#p1:L150-L150] |\n| بدل فاقد — أي مرة تالية | **250** | [JO-PASSPORT-LOST#p1:L151-L151] |\n\n### حساب الفوارق في calculations.csv\nالمرجع هو رسم بدل التالف (100 د.أ):\n- أول فقد: فارق = 125 − 100 = **25 د.أ**\n- فقد متكرر: فارق = 250 − 100 = **150 د.أ**\n\n---\n\n## 2. الكفالة المالية — نموذج منفصل عن رسم الإصدار\n\n- **النطاق المنشور:** 50–500 دينار أردني [JO-PASSPORT-LOST#p1:L121-L121]\n- **جهة تحديدها:** لجنة التحقيق، وهي تخاطب الجهات الأمنية أولاً [JO-PASSPORT-LOST#p1:L132-L132]\n- **جهة الإيداع:** وزارة العدل [JO-PASSPORT-LOST#p1:L144-L144]\n- **مدة الكفالة:** المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149]\n- **استيفاء الكفالة السابقة:** إذا مضى على الفقدان السابق **أقل من 5 سنوات** تُحصَّل قيمة الكفالة السابقة قبل إصدار الجواز الجديد [JO-PASSPORT-LOST#p1:L151-L151]\n- **الكفالة في مسار التالف:** مذكورة بصيغة «كفالة مالية أو تعهد شخصي» [JO-PASSPORT-DAMAGED#p1:L122-L122]، بدون نطاق رقمي منشور في تلك الصفحة.\n\n> **تنبيه نمذجة:** القيمة الفعلية للكفالة في أي معاملة تحددها اللجنة ولا يمكن حسابها مسبقاً؛ لذا تم إبقاؤها في `unknown_inputs.committee_guarantee = null`.\n\n---\n\n## 3. أثر الفقد المتكرر\n\nتتفاعل ثلاثة مكونات عند الفقد المتكرر:\n1. **مضاعفة رسم الإصدار:** من 125 إلى 250 د.أ (ثابت).\n2. **استيفاء الكفالة السابقة** إن كان الفاصل الزمني < 5 سنوات (متغير بحسب قرار اللجنة السابق).\n3. **كفالة جديدة** يحددها قرار اللجنة الجديدة (50–500 د.أ).\n\nالتكلفة الإجمالية للفقد المتكرر (سيناريو أسوأ حالة):\n> 250 (رسم) + 500 (كفالة سابقة) + 500 (كفالة جديدة) = **1,250 د.أ** (حد أعلى نظري)\n\n---\n\n## 4. أثر مكان الفقد — الفقد خارج المملكة\n\nوثائق إضافية مطلوبة إذا ضاع الجواز خارج البلاد [JO-PASSPORT-LOST#p1:L125-L128]:\n- بلاغ الفقدان مترجَم (من مترجم معتمد إن لم يكن بالعربية)\n- وثيقة سفر اضطرارية إذا قدَّم صاحب العلاقة الطلب بنفسه\n- جواز السفر الأجنبي المثبِت للدخول إلى المملكة\n\nلا يوجد في الوثيقتين نص يحدد رسماً مختلفاً بسبب مكان الفقد؛ الرسوم تبقى 125/250 بصرف النظر عن المكان.\n\n---\n\n## 5. التلف المتعمد\n\nإذا ثبت أن التلف متعمد تُحال المعاملة إلى لجنة التحقيق لاتخاذ الإجراءات القانونية والحصول على الموافقات الأمنية [JO-PASSPORT-DAMAGED#p1:L138-L138]. الوثيقة لا تُحدد رسماً إضافياً بالأرقام لهذا المسار ولا المدة الزمنية؛ لذا يُعدّ `intentional_damage` من المدخلات المجهولة الأثر على الرسوم (`unknown_inputs.intentional_damage = null`).\n\n---\n\n## 6. حدود المدة\n\n- الزمن المنشور لكلا المسارين: **45 دقيقة** [JO-PASSPORT-DAMAGED#p1:L132-L132] و[JO-PASSPORT-LOST#p1:L140-L140]\n- هذا الزمن يصف وقت المعالجة داخل المكتب بعد اكتمال الأوراق، ولا يشمل:\n  - وقت انتظار موافقة لجنة التحقيق والجهات الأمنية (مسار الفقد)\n  - وقت الإجراءات القانونية عند التلف المتعمد\n  - وقت استحصال الوثائق الشرطية (مشروحات التجنيد، كتاب القيادة، حجة الولاية…)\n\n---\n\n## 7. الوثائق المشروطة الرئيسية\n\n| الشرط | الوثيقة المطلوبة | المسار |\n|---|---|---|\n| ذكور من المواليد المطلوبة | دفتر خدمة العلم مؤجل/شهادة إنهاء | تالف [L117] + فاقد [L117] |\n| يحمل بطاقة جسور/فلسطينية | بطاقات الجسور أو مشروحات المتابعة | تالف [L118] + فاقد [L118] |\n| عسكريون/زوجاتهم (بدون اسم زوج بالجواز) | كتاب موافقة القيادة العامة | تالف [L119] + فاقد [L119] |\n| قاصر | حجة وصاية/ولاية | تالف [L121] + فاقد [L120] |\n| فقدان خارج المملكة | بلاغ مترجم + وثيقة اضطرارية + جواز أجنبي | فاقد [L125-L128] |\n| بدل فاقد (دائماً) | موافقة لجنة التحقيق + بلاغ أمني + موافقة أمنية | فاقد [L116, L122, L123] |\n\n---\n\n## 8. المدخلات المجهولة وأثرها\n\n| المتغير | الأثر عند معرفته |\n|---|---|\n| `loss_count` | تحديد الرسم: 125 أم 250 |\n| `previous_loss_date` | هل تُحصَّل الكفالة السابقة؟ (< 5 سنوات) |\n| `previous_guarantee` | مبلغ الكفالة السابقة المستحق إن انطبق الشرط |\n| `committee_guarantee` | القيمة الفعلية للكفالة الجديدة (50–500) |\n| `intentional_damage` | هل تُحال إلى لجنة التحقيق؟ (يُطيل المسار) |\n| `location` | هل يتطلب وثائق إضافية للفقد في الخارج؟ |\n| `applicant_age` | هل يشترط البطاقة الشخصية (≥ 16)؟ حضور شخصي (≥ 18 للفقد)؟ |\n\n---\n\n## 9. ما لا تكفي الأدلة لتحديده\n\n- **رسم أو غرامة إضافية عند التلف المتعمد:** الوثيقة تذكر الإجراء القانوني لكنها لا تُرقّم غرامة منفصلة.\n- **القيمة الفعلية للكفالة في مسار التالف:** الوثيقة تذكر «كفالة مالية أو تعهد شخصي» دون نطاق رقمي.\n- **مدة انتظار الموافقة الأمنية ولجنة التحقيق:** غير منشورة في دليل الخدمة.\n- **رسوم السفارات والقنصليات:** يُشار إليها مكاناً للتقديم لكن جدول الرسوم الخارجية غير موجود في الوثيقتين.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_fiBWjcCAhKls3GJfiWVqIU",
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
          "toolUseId": "tooluse_fiBWjcCAhKls3GJfiWVqIU",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/calculations.csv",
                    "sha256": "b705b1de6ae6610500e557987b51a6bb6944e8b247cdb66b1ed5e11ed3d65a53",
                    "bytes": 97
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "f1ec255da4ce5ed9eb68e161c76aa304ee42d6041a1938c10189858f3ec965c4",
                    "bytes": 5933
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "5387521e9b89c5443b5448fe408b1d25e5b7365bc55cb6e99fecd223af2c9cfe",
                    "bytes": 7414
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
    "input_tokens": 47570,
    "output_tokens": 1353,
    "total_tokens": 48923,
    "provider_total_tokens": 48923,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27301,
    "cache_write_input_tokens": 20268
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 16.176747580999972
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة بنجاح في المراجعة 1. إليك التقرير الكامل:\n\n---\n\n## ✅ تأكيد الحفظ\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `calculations.csv` | `bundle/revision-1/calculations.csv` | 97 بايت |\n| `result.json` | `bundle/revision-1/result.json` | 5,933 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 7,414 بايت |\n\n---\n\n## 📊 نموذج التكلفة والمسارات\n\n### الأرقام المنشورة من الوثيقتين\n\n| المسار | رسم الإصدار | الفارق عن بدل التالف |\n|---|---|---|\n| **بدل تالف** | **100 د.أ** | — |\n| **بدل فاقد — المرة الأولى** | **125 د.أ** | +25 د.أ |\n| **بدل فاقد — أي مرة تالية** | **250 د.أ** | +150 د.أ |\n\n**المصادر:** رسم 100 د.أ [JO-PASSPORT-DAMAGED#p1:L139-L139] · رسم 125 د.أ [JO-PASSPORT-LOST#p1:L150-L150] · رسم 250 د.أ [JO-PASSPORT-LOST#p1:L151-L151]\n\n---\n\n### نموذج الكفالة المالية (منفصلة عن رسم الإصدار)\n\nالكفالة **ليست رسماً حكومياً ثابتاً** بل وديعة تحددها لجنة التحقيق في نطاق **50–500 دينار** وتودع لدى وزارة العدل [JO-PASSPORT-LOST#p1:L121-L121] [JO-PASSPORT-LOST#p1:L144-L144].\n\n**آلية الاستيفاء عند الفقد المتكرر:** إذا مضى على الفقدان السابق **أقل من 5 سنوات** تُحصَّل قيمة الكفالة السابقة قبل إصدار الجواز الجديد، فضلاً عن الرسم المضاعف (250 د.أ) وكفالة جديدة تقررها اللجنة [JO-PASSPORT-LOST#p1:L151-L151]. مدة الكفالة = المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149].\n\n**أسوأ سيناريو محاسبي للفقد المتكرر (خلال 5 سنوات):**\n> 250 (رسم) + 500 (كفالة سابقة قصوى) + 500 (كفالة جديدة قصوى) = **1,250 د.أ**\n\n---\n\n### التلف المتعمد\n\nإذا ثبتت العمدية تُحال المعاملة إلى لجنة التحقيق للإجراءات القانونية والموافقات الأمنية [JO-PASSPORT-DAMAGED#p1:L138-L138]. الوثيقة لا تُحدد رسماً إضافياً بالأرقام لهذا المسار → `intentional_damage_investigation: true` في النموذج مع الإبقاء على المدخل `intentional_damage = null`.\n\n---\n\n### الوثائق الإضافية عند الفقد خارج المملكة\n\nبلاغ مترجَم + وثيقة سفر اضطرارية + جواز أجنبي مثبِت للدخول [JO-PASSPORT-LOST#p1:L125-L128].\n\n---\n\n### المدخلات المجهولة (`unknown_inputs`)\n\n| المتغير | سبب الجهالة |\n|---|---|\n| `loss_count` | يحدد الرسم 125 أم 250 |\n| `previous_loss_date` | يحدد هل تُحصَّل الكفالة السابقة |\n| `previous_guarantee` | مبلغها غير معلوم مسبقاً |\n| `committee_guarantee` | تقررها اللجنة وقت المعاملة |\n| `intentional_damage` | يُطيل المسار بشكل غير محدد المدة |\n| `location` | يُضيف وثائق عند الفقد في الخارج |\n| `applicant_age` | يحدد اشتراط الحضور الشخصي وبطاقة الهوية |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 20268,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27301,
    "cacheReadInputTokens": 27301,
    "cacheWriteInputTokenCount": 20268,
    "cacheWriteInputTokens": 20268,
    "inputTokens": 1,
    "outputTokens": 1353,
    "serverToolUsage": {},
    "totalTokens": 48923
  },
  "metrics": {
    "latencyMs": 15718
  }
}
```

### Model text, verbatim

الحزمة محفوظة بنجاح في المراجعة 1. إليك التقرير الكامل:

---

## ✅ تأكيد الحفظ

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `calculations.csv` | `bundle/revision-1/calculations.csv` | 97 بايت |
| `result.json` | `bundle/revision-1/result.json` | 5,933 بايت |
| `review.md` | `bundle/revision-1/review.md` | 7,414 بايت |

---

## 📊 نموذج التكلفة والمسارات

### الأرقام المنشورة من الوثيقتين

| المسار | رسم الإصدار | الفارق عن بدل التالف |
|---|---|---|
| **بدل تالف** | **100 د.أ** | — |
| **بدل فاقد — المرة الأولى** | **125 د.أ** | +25 د.أ |
| **بدل فاقد — أي مرة تالية** | **250 د.أ** | +150 د.أ |

**المصادر:** رسم 100 د.أ [JO-PASSPORT-DAMAGED#p1:L139-L139] · رسم 125 د.أ [JO-PASSPORT-LOST#p1:L150-L150] · رسم 250 د.أ [JO-PASSPORT-LOST#p1:L151-L151]

---

### نموذج الكفالة المالية (منفصلة عن رسم الإصدار)

الكفالة **ليست رسماً حكومياً ثابتاً** بل وديعة تحددها لجنة التحقيق في نطاق **50–500 دينار** وتودع لدى وزارة العدل [JO-PASSPORT-LOST#p1:L121-L121] [JO-PASSPORT-LOST#p1:L144-L144].

**آلية الاستيفاء عند الفقد المتكرر:** إذا مضى على الفقدان السابق **أقل من 5 سنوات** تُحصَّل قيمة الكفالة السابقة قبل إصدار الجواز الجديد، فضلاً عن الرسم المضاعف (250 د.أ) وكفالة جديدة تقررها اللجنة [JO-PASSPORT-LOST#p1:L151-L151]. مدة الكفالة = المدة القانونية للجواز [JO-PASSPORT-LOST#p1:L148-L149].

**أسوأ سيناريو محاسبي للفقد المتكرر (خلال 5 سنوات):**
> 250 (رسم) + 500 (كفالة سابقة قصوى) + 500 (كفالة جديدة قصوى) = **1,250 د.أ**

---

### التلف المتعمد

إذا ثبتت العمدية تُحال المعاملة إلى لجنة التحقيق للإجراءات القانونية والموافقات الأمنية [JO-PASSPORT-DAMAGED#p1:L138-L138]. الوثيقة لا تُحدد رسماً إضافياً بالأرقام لهذا المسار → `intentional_damage_investigation: true` في النموذج مع الإبقاء على المدخل `intentional_damage = null`.

---

### الوثائق الإضافية عند الفقد خارج المملكة

بلاغ مترجَم + وثيقة سفر اضطرارية + جواز أجنبي مثبِت للدخول [JO-PASSPORT-LOST#p1:L125-L128].

---

### المدخلات المجهولة (`unknown_inputs`)

| المتغير | سبب الجهالة |
|---|---|
| `loss_count` | يحدد الرسم 125 أم 250 |
| `previous_loss_date` | يحدد هل تُحصَّل الكفالة السابقة |
| `previous_guarantee` | مبلغها غير معلوم مسبقاً |
| `committee_guarantee` | تقررها اللجنة وقت المعاملة |
| `intentional_damage` | يُطيل المسار بشكل غير محدد المدة |
| `location` | يُضيف وثائق عند الفقد في الخارج |
| `applicant_age` | يحدد اشتراط الحضور الشخصي وبطاقة الهوية |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 5,
    "agent_steps": 9,
    "user_turns": 0,
    "input_tokens": 126771,
    "output_tokens": 7467,
    "total_tokens": 134238,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 6,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 126771,
      "output_tokens": 7467,
      "total_tokens": 134238
    },
    "bedrock_usage": {
      "uncached_input_tokens": 8,
      "cache_read_input_tokens": 86759,
      "cache_write_input_tokens": 40004,
      "output_tokens": 7467
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 8,
      "cache_read_input_tokens": 86759,
      "cache_write_input_tokens": 40004,
      "output_tokens": 7467
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/calculations.csv](artifacts/bundle/revision-1/calculations.csv) — 97 bytes; SHA-256 `b705b1de6ae6610500e557987b51a6bb6944e8b247cdb66b1ed5e11ed3d65a53`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 5933 bytes; SHA-256 `f1ec255da4ce5ed9eb68e161c76aa304ee42d6041a1938c10189858f3ec965c4`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7414 bytes; SHA-256 `5387521e9b89c5443b5448fe408b1d25e5b7365bc55cb6e99fecd223af2c9cfe`.
