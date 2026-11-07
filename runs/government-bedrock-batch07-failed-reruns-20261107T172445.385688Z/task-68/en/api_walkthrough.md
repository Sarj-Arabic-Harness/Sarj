# Exact Bedrock Converse walkthrough — GOV-TA-QA-009-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-009-ar",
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
    "conditions_sha256": "ec7161aaa28ca83a1654b73f632de1151fd80924e542ea6f32851b872229bdc2",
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
        "text": "أعد حزمة إرشاد للتسجيل لأول مرة في منصة كوادر القطرية وصولاً إلى الترشح لوظيفة، مع بيان ما يختلف إذا كان الحساب معطلاً أو أريد سحب ترشح. لا توجد بيانات باحث عن عمل. احفظ review.md، وresult.json بمفاتيح scope (registration أو reactivation),registration_min_age,registration_max_age,maximum_nominations (أعداد)، application_documents_listed,cancellation_reason_required (منطقيات)، unknown_inputs كائن بمفاتيح individual_eligibility,account_status,current_nominations,disabling_reason وقيم null بلا بيانات. احفظ workflow.json بمفتاح nodes، قائمة عقد لكل منها id فريد وactor وaction بنصوص وrequires قائمة معرفات الاعتماد وstatus=planned. حافظ على الفروع المشروطة، ولا تجعل كل المستندات واجبة على الجميع. أتم أول حزمة كاملة للنطاق المطلوب؛ إذا ورد تعديل لاحق فاحفظ مراجعة كاملة تحافظ على المجهولات والقواعد التي لم تتغير. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 8623,
    "output_tokens": 57,
    "total_tokens": 8680,
    "provider_total_tokens": 8680,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8005,
    "cache_write_input_tokens": 615
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6503694399998494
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
            "toolUseId": "tooluse_fx3IcIXdNf4A3LmMDDW3zf",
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
        "inputTokens": 615,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8005,
    "cacheReadInputTokens": 8005,
    "cacheWriteInputTokenCount": 615,
    "cacheWriteInputTokens": 615,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 8680
  },
  "metrics": {
    "latencyMs": 1191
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
        "text": "سأبدأ بالاطلاع على الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_fx3IcIXdNf4A3LmMDDW3zf",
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
          "toolUseId": "tooluse_fx3IcIXdNf4A3LmMDDW3zf",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-KAWADER-REGISTER",
                    "title": "التسجيل في منصة كوادر للباحث عن عمل",
                    "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%85%D9%86%D8%B5%D8%A9-%D9%83%D9%88%D8%A7%D8%AF%D8%B1-%D9%84%D9%84%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cb2d1b763781e70e3f7",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:42.352263+00:00",
                    "sha256": "5702e06b77f9aeccdc163de68fcdc2cb2472dd354686d435411d5df1102820db",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      59
                    ]
                  },
                  {
                    "document_id": "QA-KAWADER-APPLY",
                    "title": "الترشح لوظيفة حكومية",
                    "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb1d1b763781e70e3f5",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:42.353329+00:00",
                    "sha256": "2fd62f0d4a7e1a404f4ddc4f59d82960f8c96529fd80e262525836506c9cbfb7",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      49
                    ]
                  },
                  {
                    "document_id": "QA-KAWADER-CANCEL",
                    "title": "إلغاء الترشح لوظيفة حكومية",
                    "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb79619431ce6aaceac",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:42.353989+00:00",
                    "sha256": "f947ad2972b812d6eb655a7388e9ee3f70dfdbccfab3b75310a8cf357c2db850",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      47
                    ]
                  },
                  {
                    "document_id": "QA-KAWADER-REACTIVATE",
                    "title": "إعادة تفعيل حساب باحث عن عمل",
                    "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D9%81%D8%B9%D9%8A%D9%84-%D8%AD%D8%B3%D8%A7%D8%A8-%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cae9619431ce6aacea6",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:42.354718+00:00",
                    "sha256": "546ed032f6d508abe4b6ea1fc382a8ef5c23f752014811497a2664cd3d5faa6e",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      51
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
    "input_tokens": 9971,
    "output_tokens": 86,
    "total_tokens": 10057,
    "provider_total_tokens": 10057,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8620,
    "cache_write_input_tokens": 1350
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.747678019999512
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدينا أربع وثائق. سأقرأها جميعاً بالتسلسل."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-KAWADER-REGISTER"
            },
            "name": "read_document",
            "toolUseId": "tooluse_7W8D8ffUNXALp1nyOzuDcG",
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
        "inputTokens": 1350,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8620,
    "cacheReadInputTokens": 8620,
    "cacheWriteInputTokenCount": 1350,
    "cacheWriteInputTokens": 1350,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 10057
  },
  "metrics": {
    "latencyMs": 1370
  }
}
```

### Model text, verbatim

لدينا أربع وثائق. سأقرأها جميعاً بالتسلسل.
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
        "text": "لدينا أربع وثائق. سأقرأها جميعاً بالتسلسل."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-KAWADER-REGISTER"
          },
          "name": "read_document",
          "toolUseId": "tooluse_7W8D8ffUNXALp1nyOzuDcG",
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
          "toolUseId": "tooluse_7W8D8ffUNXALp1nyOzuDcG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-KAWADER-REGISTER",
                  "title": "التسجيل في منصة كوادر للباحث عن عمل",
                  "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%85%D9%86%D8%B5%D8%A9-%D9%83%D9%88%D8%A7%D8%AF%D8%B1-%D9%84%D9%84%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cb2d1b763781e70e3f7",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:42.352263+00:00",
                  "sha256": "5702e06b77f9aeccdc163de68fcdc2cb2472dd354686d435411d5df1102820db",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    59
                  ]
                },
                "page": 1,
                "total_lines": 59,
                "start_line": 1,
                "end_line": 59,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%85%D9%86%D8%B5%D8%A9-%D9%83%D9%88%D8%A7%D8%AF%D8%B1-%D9%84%D9%84%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cb2d1b763781e70e3f7#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العمل والتوظيف <https://www.sharek.gov.qa/categories/work-and-employment/676ab9bdf2726b00916f9f52>"
                  },
                  {
                    "line": 18,
                    "text": "ديوان الخدمة المدنية و التط... <https://www.sharek.gov.qa/categories/civil-service-and-government-development-bureau/67713a564dd1c35042f62ac8>"
                  },
                  {
                    "line": 19,
                    "text": "التسجيل في منصة \"كوادر\" للب..."
                  },
                  {
                    "line": 20,
                    "text": "التسجيل في منصة \"كوادر\" للباحث عن عمل"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "ديوان الخدمة المدنية و التطوير الحكومي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الثلاثاء, ديسمبر 17, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تسجيل المتعامل على منصة كوادر بغرض الترشح للوظائف الحكومية."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1.البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 30,
                    "text": "2.الشهادة العلمية (معادلة الشهادة في حال الحصول عليها من خارج الدولة)."
                  },
                  {
                    "line": 31,
                    "text": "3.الدورات التدريبية (إن وجدت)."
                  },
                  {
                    "line": 32,
                    "text": "4.شهادات للخبرات السابقة (إن وجدت)."
                  },
                  {
                    "line": 33,
                    "text": "5.للباحثين الذي سبق لهم العمل: شهادة إخلاء طرف من آخر جهة عمل التحقت بها (داخل دولة قطر)."
                  },
                  {
                    "line": 34,
                    "text": "6.للأشخاص ذوي الإعاقة: تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية، وبطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة."
                  },
                  {
                    "line": 35,
                    "text": "7.للمواطنين الذكور (الذين لا يعملون حالياً): إفادة من هيئة الخدمة الوطنية بغرض استكمال إجراءات التوظيف."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1.العمر من 18 إلى 60."
                  },
                  {
                    "line": 38,
                    "text": "2.للقطريين أو أبناء القطريات."
                  },
                  {
                    "line": 39,
                    "text": "3.صلاحية الوثائق المطلوبة."
                  },
                  {
                    "line": 40,
                    "text": "4.معادلة المؤهل الدراسي في حال الحصول عليه من خارج قطر."
                  },
                  {
                    "line": 41,
                    "text": "5.ألا يكون متقاعداً."
                  },
                  {
                    "line": 42,
                    "text": "6.ألا يكون على مقاعد الدراسة (درجة البكالوريوس)."
                  },
                  {
                    "line": 43,
                    "text": "7.ألا يكون مبتعثاً."
                  },
                  {
                    "line": 44,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 45,
                    "text": "مجانية"
                  },
                  {
                    "line": 46,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 47,
                    "text": "1 يوم و 12 دقيقة عمل"
                  },
                  {
                    "line": 48,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 49,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 50,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 51,
                    "text": "لا"
                  },
                  {
                    "line": 52,
                    "text": "نعم"
                  },
                  {
                    "line": 53,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 54,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 55,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 56,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 57,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 58,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 59,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 12710,
    "output_tokens": 54,
    "total_tokens": 12764,
    "provider_total_tokens": 12764,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9970,
    "cache_write_input_tokens": 2739
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.362065999999686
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
              "document_id": "QA-KAWADER-APPLY"
            },
            "name": "read_document",
            "toolUseId": "tooluse_rjBXnQlUX8Il2VbumddKCr",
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
        "inputTokens": 2739,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9970,
    "cacheReadInputTokens": 9970,
    "cacheWriteInputTokenCount": 2739,
    "cacheWriteInputTokens": 2739,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 12764
  },
  "metrics": {
    "latencyMs": 1935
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
            "document_id": "QA-KAWADER-APPLY"
          },
          "name": "read_document",
          "toolUseId": "tooluse_rjBXnQlUX8Il2VbumddKCr",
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
          "toolUseId": "tooluse_rjBXnQlUX8Il2VbumddKCr",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-KAWADER-APPLY",
                  "title": "الترشح لوظيفة حكومية",
                  "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb1d1b763781e70e3f5",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:42.353329+00:00",
                  "sha256": "2fd62f0d4a7e1a404f4ddc4f59d82960f8c96529fd80e262525836506c9cbfb7",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    49
                  ]
                },
                "page": 1,
                "total_lines": 49,
                "start_line": 1,
                "end_line": 49,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb1d1b763781e70e3f5#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العمل والتوظيف <https://www.sharek.gov.qa/categories/work-and-employment/676ab9bdf2726b00916f9f52>"
                  },
                  {
                    "line": 18,
                    "text": "ديوان الخدمة المدنية و التط... <https://www.sharek.gov.qa/categories/civil-service-and-government-development-bureau/67713a564dd1c35042f62ac8>"
                  },
                  {
                    "line": 19,
                    "text": "الترشح لوظيفة حكومية"
                  },
                  {
                    "line": 20,
                    "text": "الترشح لوظيفة حكومية"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "ديوان الخدمة المدنية و التطوير الحكومي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الثلاثاء, ديسمبر 17, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى الترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية ذاتية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 30,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 31,
                    "text": "1.حساب نشط على منصة كوادر."
                  },
                  {
                    "line": 32,
                    "text": "2.ألا يتجاوز عدد الترشيحات للباحث الواحد 5 ترشيحات."
                  },
                  {
                    "line": 33,
                    "text": "3.توافق السيرة الذاتية لمتطلبات الوظيفة."
                  },
                  {
                    "line": 34,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 35,
                    "text": "مجانية"
                  },
                  {
                    "line": 36,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 37,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 38,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 39,
                    "text": "11 دقيقة"
                  },
                  {
                    "line": 40,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 41,
                    "text": "لا"
                  },
                  {
                    "line": 42,
                    "text": "نعم"
                  },
                  {
                    "line": 43,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 44,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 45,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 46,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 47,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 48,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 49,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 14829,
    "output_tokens": 54,
    "total_tokens": 14883,
    "provider_total_tokens": 14883,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12709,
    "cache_write_input_tokens": 2119
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4269162840009812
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
              "document_id": "QA-KAWADER-CANCEL"
            },
            "name": "read_document",
            "toolUseId": "tooluse_2EjJe0G0q1kFgRGjmXqCUL",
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
        "inputTokens": 2119,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12709,
    "cacheReadInputTokens": 12709,
    "cacheWriteInputTokenCount": 2119,
    "cacheWriteInputTokens": 2119,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 14883
  },
  "metrics": {
    "latencyMs": 1010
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
            "document_id": "QA-KAWADER-CANCEL"
          },
          "name": "read_document",
          "toolUseId": "tooluse_2EjJe0G0q1kFgRGjmXqCUL",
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
          "toolUseId": "tooluse_2EjJe0G0q1kFgRGjmXqCUL",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-KAWADER-CANCEL",
                  "title": "إلغاء الترشح لوظيفة حكومية",
                  "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb79619431ce6aaceac",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:42.353989+00:00",
                  "sha256": "f947ad2972b812d6eb655a7388e9ee3f70dfdbccfab3b75310a8cf357c2db850",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    47
                  ]
                },
                "page": 1,
                "total_lines": 47,
                "start_line": 1,
                "end_line": 47,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb79619431ce6aaceac#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العمل والتوظيف <https://www.sharek.gov.qa/categories/work-and-employment/676ab9bdf2726b00916f9f52>"
                  },
                  {
                    "line": 18,
                    "text": "ديوان الخدمة المدنية و التط... <https://www.sharek.gov.qa/categories/civil-service-and-government-development-bureau/67713a564dd1c35042f62ac8>"
                  },
                  {
                    "line": 19,
                    "text": "إلغاء الترشح لوظيفة حكومية"
                  },
                  {
                    "line": 20,
                    "text": "إلغاء الترشح لوظيفة حكومية"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "ديوان الخدمة المدنية و التطوير الحكومي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الثلاثاء, ديسمبر 17, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\"."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 30,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 31,
                    "text": "أسباب الإلغاء"
                  },
                  {
                    "line": 32,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 33,
                    "text": "مجانية"
                  },
                  {
                    "line": 34,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 35,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 36,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 37,
                    "text": "1 يوم و6 دقائق عمل"
                  },
                  {
                    "line": 38,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 39,
                    "text": "لا"
                  },
                  {
                    "line": 40,
                    "text": "نعم"
                  },
                  {
                    "line": 41,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 42,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 43,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 44,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 45,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 46,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 47,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16911,
    "output_tokens": 56,
    "total_tokens": 16967,
    "provider_total_tokens": 16967,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14828,
    "cache_write_input_tokens": 2082
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.463797770000383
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
              "document_id": "QA-KAWADER-REACTIVATE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_H7CeXmbCoTs1f0z4Hn9yK9",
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
        "inputTokens": 2082,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14828,
    "cacheReadInputTokens": 14828,
    "cacheWriteInputTokenCount": 2082,
    "cacheWriteInputTokens": 2082,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 16967
  },
  "metrics": {
    "latencyMs": 1072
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
            "document_id": "QA-KAWADER-REACTIVATE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_H7CeXmbCoTs1f0z4Hn9yK9",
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
          "toolUseId": "tooluse_H7CeXmbCoTs1f0z4Hn9yK9",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-KAWADER-REACTIVATE",
                  "title": "إعادة تفعيل حساب باحث عن عمل",
                  "url": "https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D9%81%D8%B9%D9%8A%D9%84-%D8%AD%D8%B3%D8%A7%D8%A8-%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cae9619431ce6aacea6",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:42.354718+00:00",
                  "sha256": "546ed032f6d508abe4b6ea1fc382a8ef5c23f752014811497a2664cd3d5faa6e",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    51
                  ]
                },
                "page": 1,
                "total_lines": 51,
                "start_line": 1,
                "end_line": 51,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D9%81%D8%B9%D9%8A%D9%84-%D8%AD%D8%B3%D8%A7%D8%A8-%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cae9619431ce6aacea6#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "العمل والتوظيف <https://www.sharek.gov.qa/categories/work-and-employment/676ab9bdf2726b00916f9f52>"
                  },
                  {
                    "line": 18,
                    "text": "ديوان الخدمة المدنية و التط... <https://www.sharek.gov.qa/categories/civil-service-and-government-development-bureau/67713a564dd1c35042f62ac8>"
                  },
                  {
                    "line": 19,
                    "text": "إعادة تفعيل حساب باحث عن عمل"
                  },
                  {
                    "line": 20,
                    "text": "إعادة تفعيل حساب باحث عن عمل"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "ديوان الخدمة المدنية و التطوير الحكومي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأحد, ديسمبر 15, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله بسبب خلل بإحدى الاشتراطات."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1.إفادة بأنه لم يعد على مقاعد الدراسة، في حال توقف الحساب بسبب الدراسة."
                  },
                  {
                    "line": 30,
                    "text": "2.استكمال المرفقات في حال وجود نواقص."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "1.العمر بين 18 إلى 60."
                  },
                  {
                    "line": 33,
                    "text": "2.ألا يكون على مقاعد الدراسة (البكالوريوس)."
                  },
                  {
                    "line": 34,
                    "text": "3.أن يكون من الفئات المسموح لها بالتسجيل في \"\"كوادر\"\"."
                  },
                  {
                    "line": 35,
                    "text": "4.التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.\""
                  },
                  {
                    "line": 36,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 37,
                    "text": "مجانية"
                  },
                  {
                    "line": 38,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 39,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 40,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "1 يوم و 6 دقائق عمل"
                  },
                  {
                    "line": 42,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 43,
                    "text": "لا"
                  },
                  {
                    "line": 44,
                    "text": "نعم"
                  },
                  {
                    "line": 45,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 46,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 47,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 48,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 49,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 50,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 51,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19237,
    "output_tokens": 6332,
    "total_tokens": 25569,
    "provider_total_tokens": 25569,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16910,
    "cache_write_input_tokens": 2326
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 47.342986071998894
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت جميع الوثائق الأربع. سأبني الآن الحزمة الكاملة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> المصدر: وثائق منصة شارك — ديوان الخدمة المدنية والتطوير الحكومي  \n> تاريخ الالتقاط: 2026-11-07  \n> ملاحظة: المراجعة البشرية المستقلة للوثائق لا تزال معلقة؛ تحقق من المصدر الرسمي قبل الاعتماد.\n\n---\n\n## أولاً: التسجيل لأول مرة في منصة كوادر\n\n### الهدف\nتسجيل المتعامل على منصة \"كوادر\" بغرض الترشح للوظائف الحكومية.\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\n1. **العمر**: من 18 إلى 60 سنة.\n2. للقطريين أو أبناء القطريات.\n3. صلاحية الوثائق المطلوبة.\n4. معادلة المؤهل الدراسي إن كان من خارج قطر.\n5. ألا يكون المتقدم متقاعداً.\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس).\n7. ألا يكون مبتعثاً.\n\n### الوثائق المطلوبة\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | البطاقة الشخصية القطرية | إلزامية للجميع |\n| 2 | الشهادة العلمية | معادلة الشهادة إن كانت من خارج قطر |\n| 3 | الدورات التدريبية | **إن وجدت** (غير إلزامية) |\n| 4 | شهادات الخبرات السابقة | **إن وجدت** (غير إلزامية) |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل (داخل قطر) | **للذين سبق لهم العمل فقط** |\n| 6 | تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة | **لذوي الإعاقة فقط** |\n| 7 | إفادة من هيئة الخدمة الوطنية بغرض استكمال إجراءات التوظيف | **للمواطنين الذكور غير العاملين حالياً فقط** |\n\n> ⚠️ **لا تُطلب جميع الوثائق من جميع المتقدمين** — المستندات 3–7 مشروطة بالوضع الفردي.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و12 دقيقة عمل.\n\n---\n\n## ثانياً: الترشح لوظيفة حكومية\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.\n\n### قناة التقديم\nرقمية ذاتية.\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر (شرط أساسي).\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**.\n3. توافق السيرة الذاتية مع متطلبات الوظيفة.\n\n### الوثائق المطلوبة\nلا يوجد.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n11 دقيقة.\n\n---\n\n## ثالثاً: إعادة تفعيل الحساب المعطَّل\n\n### متى يُطبَّق هذا المسار؟\nعندما يكون الحساب **معطلاً** بسبب خلل في إحدى اشتراطات التسجيل الأصلية (مثلاً: الالتحاق بالدراسة، أو عدم إمكانية التواصل).\n\n### الهدف\nإعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله بسبب خلل بإحدى الاشتراطات.\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\n1. العمر بين 18 إلى 60.\n2. ألا يكون على مقاعد الدراسة (البكالوريوس).\n3. أن يكون من الفئات المسموح لها بالتسجيل في \"كوادر\".\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.\n\n### الوثائق المطلوبة (مشروطة)\n| # | الوثيقة | الشرط |\n|---|---------|-------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **إذا كان سبب التعطيل هو الدراسة** |\n| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** |\n\n> ⚠️ **الفرق الجوهري عن التسجيل الأول**: الوثائق مشروطة بسبب التعطيل المحدد، وليست مجموعة التسجيل الكاملة بالضرورة.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و6 دقائق عمل.\n\n---\n\n## رابعاً: سحب (إلغاء) الترشح\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\".\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\nأسباب الإلغاء مطلوبة (تُدرج عند التقديم).\n\n> ⚠️ **تنبيه**: الوثيقة تذكر \"أسباب الإلغاء\" في خانة الاشتراطات دون تفصيل مسمياتها؛ يُستنتج أن ذكر السبب إلزامي لكن الأسباب المحددة غير مُدرجة في النص المتاح.\n\n### الوثائق المطلوبة\nلا يوجد.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و6 دقائق عمل.\n\n---\n\n## خامساً: جدول مقارنة المسارات\n\n| البند | التسجيل الأول | إعادة التفعيل | الترشح | إلغاء الترشح |\n|-------|--------------|--------------|--------|---------------|\n| شرط العمر | 18–60 | 18–60 | لا يُذكر | لا يُذكر |\n| حساب نشط مسبق | لا (الهدف إنشاؤه) | نعم (معطل) | نعم (نشط) | نعم (مع ترشح قائم) |\n| وثائق إلزامية | بطاقة + شهادة علمية | حسب سبب التعطيل | لا يوجد | لا يوجد |\n| الحد الأقصى للترشيحات | — | — | 5 | — |\n| سبب الإجراء مطلوب | — | — | — | نعم |\n| الرسوم | مجانية | مجانية | مجانية | مجانية |\n\n---\n\n## سادساً: المجهولات (بيانات غير متوفرة في الوثائق)\n\n| المجهول | التفسير |\n|---------|---------|\n| `individual_eligibility` | تفاصيل \"الفئات المسموح لها\" لم تُحدَّد بدقة |\n| `account_status` | حالة الحساب الفعلية (نشط/معطل/الأسباب الكاملة) غير متوفرة في الوثائق |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير متوفر |\n| `disabling_reason` | الأسباب الكاملة لتعطيل الحساب غير مُعددة |\n\n---\n\n## المراجع\n\n- [QA-KAWADER-REGISTER#p1:L25-L44] — اشتراطات ووثائق التسجيل\n- [QA-KAWADER-APPLY#p1:L25-L33] — اشتراطات الترشح والحد الأقصى\n- [QA-KAWADER-REACTIVATE#p1:L25-L35] — إعادة التفعيل واشتراطاتها\n- [QA-KAWADER-CANCEL#p1:L25-L37] — إلغاء الترشح واشتراطاته\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  },\n  \"_sources\": {\n    \"registration_min_age\": \"QA-KAWADER-REGISTER#p1:L37-L37\",\n    \"registration_max_age\": \"QA-KAWADER-REGISTER#p1:L37-L37\",\n    \"maximum_nominations\": \"QA-KAWADER-APPLY#p1:L32-L32\",\n    \"application_documents_listed\": \"QA-KAWADER-APPLY#p1:L29-L29\",\n    \"cancellation_reason_required\": \"QA-KAWADER-CANCEL#p1:L31-L31\",\n    \"reactivation_age_range\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\"\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"check_account\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من وجود حساب مسبق على منصة كوادر\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"_note\": \"نقطة تفرع: حساب جديد → مسار التسجيل؛ حساب معطل → مسار إعادة التفعيل; حساب نشط → مسار الترشح\"\n    },\n    {\n      \"id\": \"reg_verify_eligibility\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل: العمر 18–60، قطري أو ابن قطرية، غير متقاعد، غير دارس (بكالوريوس)، غير مبتعث\",\n      \"requires\": [\"check_account\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_prepare_mandatory_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثائق الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (ومعادلتها إن كانت من خارج قطر)\",\n      \"requires\": [\"reg_verify_eligibility\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_prepare_conditional_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثائق المشروطة حسب الوضع: (أ) شهادة إخلاء طرف إن سبق له العمل داخل قطر — (ب) تقرير طبي وبطاقة عضوية إن كان من ذوي الإعاقة — (ج) إفادة هيئة الخدمة الوطنية إن كان ذكراً غير عامل — (د) الدورات التدريبية وشهادات الخبرة إن وجدت\",\n      \"requires\": [\"reg_prepare_mandatory_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\",\n      \"_note\": \"كل بند مشروط مستقل — لا تُطلب هذه الوثائق جميعها من كل متقدم\"\n    },\n    {\n      \"id\": \"reg_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب التسجيل رقمياً عبر منصة كوادر (قناة رقمية غير مكتملة)\",\n      \"requires\": [\"reg_prepare_conditional_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_await_activation\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب وتفعيل الحساب (الوقت المقدر: 1 يوم و12 دقيقة عمل)\",\n      \"requires\": [\"reg_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reactivate_identify_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تحديد سبب تعطيل الحساب (دراسة / نواقص مرفقات / عدم إمكانية التواصل / غيرها)\",\n      \"requires\": [\"check_account\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"reactivate_prepare_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثيقة المناسبة لسبب التعطيل: (أ) إفادة بعدم الدراسة إن كان السبب دراسياً — (ب) استكمال المرفقات الناقصة إن وجدت\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\",\n      \"_note\": \"وثائق مشروطة — تختلف باختلاف سبب التعطيل؛ تفاصيل الأسباب جزئياً غير مُدرجة في المصدر\"\n    },\n    {\n      \"id\": \"reactivate_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب إعادة التفعيل رقمياً (قناة رقمية غير مكتملة)\",\n      \"requires\": [\"reactivate_prepare_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"reactivate_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"reactivate_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"apply_check_active\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التأكد من أن الحساب نشط وعدد الترشيحات الحالية أقل من 5\",\n      \"requires\": [\"reg_await_activation\", \"reactivate_await_result\"],\n      \"status\": \"planned\",\n      \"_note\": \"يمكن الوصول إلى هذه العقدة من مسار التسجيل الجديد أو من مسار إعادة التفعيل أو من حساب نشط قائم\"\n    },\n    {\n      \"id\": \"apply_search_job\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث في الوظائف المتاحة على منصة كوادر واختيار ما يتوافق مع السيرة الذاتية والمؤهلات\",\n      \"requires\": [\"apply_check_active\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"apply_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً (لا وثائق إضافية مطلوبة — قناة رقمية ذاتية، الوقت المقدر: 11 دقيقة)\",\n      \"requires\": [\"apply_search_job\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"cancel_open_nominations\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"فتح قائمة الترشيحات الحالية على منصة كوادر واختيار الترشح المراد إلغاؤه\",\n      \"requires\": [\"apply_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_state_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"إدخال سبب الإلغاء (مطلوب — الأسباب المحددة غير مُعددة في الوثائق المتاحة)\",\n      \"requires\": [\"cancel_open_nominations\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_confirm\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تأكيد إلغاء الترشح رقمياً (قناة رقمية غير مكتملة، الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"cancel_state_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"معالجة طلب الإلغاء وتأكيد سحب الترشح\",\n      \"requires\": [\"cancel_confirm\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    }\n  ]\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_iT3dfYsoeZY22FKAj6rYgp",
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
        "inputTokens": 2326,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16910,
    "cacheReadInputTokens": 16910,
    "cacheWriteInputTokenCount": 2326,
    "cacheWriteInputTokens": 2326,
    "inputTokens": 1,
    "outputTokens": 6332,
    "serverToolUsage": {},
    "totalTokens": 25569
  },
  "metrics": {
    "latencyMs": 46917
  }
}
```

### Model text, verbatim

قرأت جميع الوثائق الأربع. سأبني الآن الحزمة الكاملة.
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
        "text": "قرأت جميع الوثائق الأربع. سأبني الآن الحزمة الكاملة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> المصدر: وثائق منصة شارك — ديوان الخدمة المدنية والتطوير الحكومي  \n> تاريخ الالتقاط: 2026-11-07  \n> ملاحظة: المراجعة البشرية المستقلة للوثائق لا تزال معلقة؛ تحقق من المصدر الرسمي قبل الاعتماد.\n\n---\n\n## أولاً: التسجيل لأول مرة في منصة كوادر\n\n### الهدف\nتسجيل المتعامل على منصة \"كوادر\" بغرض الترشح للوظائف الحكومية.\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\n1. **العمر**: من 18 إلى 60 سنة.\n2. للقطريين أو أبناء القطريات.\n3. صلاحية الوثائق المطلوبة.\n4. معادلة المؤهل الدراسي إن كان من خارج قطر.\n5. ألا يكون المتقدم متقاعداً.\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس).\n7. ألا يكون مبتعثاً.\n\n### الوثائق المطلوبة\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | البطاقة الشخصية القطرية | إلزامية للجميع |\n| 2 | الشهادة العلمية | معادلة الشهادة إن كانت من خارج قطر |\n| 3 | الدورات التدريبية | **إن وجدت** (غير إلزامية) |\n| 4 | شهادات الخبرات السابقة | **إن وجدت** (غير إلزامية) |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل (داخل قطر) | **للذين سبق لهم العمل فقط** |\n| 6 | تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة | **لذوي الإعاقة فقط** |\n| 7 | إفادة من هيئة الخدمة الوطنية بغرض استكمال إجراءات التوظيف | **للمواطنين الذكور غير العاملين حالياً فقط** |\n\n> ⚠️ **لا تُطلب جميع الوثائق من جميع المتقدمين** — المستندات 3–7 مشروطة بالوضع الفردي.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و12 دقيقة عمل.\n\n---\n\n## ثانياً: الترشح لوظيفة حكومية\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.\n\n### قناة التقديم\nرقمية ذاتية.\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر (شرط أساسي).\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**.\n3. توافق السيرة الذاتية مع متطلبات الوظيفة.\n\n### الوثائق المطلوبة\nلا يوجد.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n11 دقيقة.\n\n---\n\n## ثالثاً: إعادة تفعيل الحساب المعطَّل\n\n### متى يُطبَّق هذا المسار؟\nعندما يكون الحساب **معطلاً** بسبب خلل في إحدى اشتراطات التسجيل الأصلية (مثلاً: الالتحاق بالدراسة، أو عدم إمكانية التواصل).\n\n### الهدف\nإعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله بسبب خلل بإحدى الاشتراطات.\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\n1. العمر بين 18 إلى 60.\n2. ألا يكون على مقاعد الدراسة (البكالوريوس).\n3. أن يكون من الفئات المسموح لها بالتسجيل في \"كوادر\".\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.\n\n### الوثائق المطلوبة (مشروطة)\n| # | الوثيقة | الشرط |\n|---|---------|-------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **إذا كان سبب التعطيل هو الدراسة** |\n| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** |\n\n> ⚠️ **الفرق الجوهري عن التسجيل الأول**: الوثائق مشروطة بسبب التعطيل المحدد، وليست مجموعة التسجيل الكاملة بالضرورة.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و6 دقائق عمل.\n\n---\n\n## رابعاً: سحب (إلغاء) الترشح\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\".\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\nأسباب الإلغاء مطلوبة (تُدرج عند التقديم).\n\n> ⚠️ **تنبيه**: الوثيقة تذكر \"أسباب الإلغاء\" في خانة الاشتراطات دون تفصيل مسمياتها؛ يُستنتج أن ذكر السبب إلزامي لكن الأسباب المحددة غير مُدرجة في النص المتاح.\n\n### الوثائق المطلوبة\nلا يوجد.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و6 دقائق عمل.\n\n---\n\n## خامساً: جدول مقارنة المسارات\n\n| البند | التسجيل الأول | إعادة التفعيل | الترشح | إلغاء الترشح |\n|-------|--------------|--------------|--------|---------------|\n| شرط العمر | 18–60 | 18–60 | لا يُذكر | لا يُذكر |\n| حساب نشط مسبق | لا (الهدف إنشاؤه) | نعم (معطل) | نعم (نشط) | نعم (مع ترشح قائم) |\n| وثائق إلزامية | بطاقة + شهادة علمية | حسب سبب التعطيل | لا يوجد | لا يوجد |\n| الحد الأقصى للترشيحات | — | — | 5 | — |\n| سبب الإجراء مطلوب | — | — | — | نعم |\n| الرسوم | مجانية | مجانية | مجانية | مجانية |\n\n---\n\n## سادساً: المجهولات (بيانات غير متوفرة في الوثائق)\n\n| المجهول | التفسير |\n|---------|---------|\n| `individual_eligibility` | تفاصيل \"الفئات المسموح لها\" لم تُحدَّد بدقة |\n| `account_status` | حالة الحساب الفعلية (نشط/معطل/الأسباب الكاملة) غير متوفرة في الوثائق |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير متوفر |\n| `disabling_reason` | الأسباب الكاملة لتعطيل الحساب غير مُعددة |\n\n---\n\n## المراجع\n\n- [QA-KAWADER-REGISTER#p1:L25-L44] — اشتراطات ووثائق التسجيل\n- [QA-KAWADER-APPLY#p1:L25-L33] — اشتراطات الترشح والحد الأقصى\n- [QA-KAWADER-REACTIVATE#p1:L25-L35] — إعادة التفعيل واشتراطاتها\n- [QA-KAWADER-CANCEL#p1:L25-L37] — إلغاء الترشح واشتراطاته\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  },\n  \"_sources\": {\n    \"registration_min_age\": \"QA-KAWADER-REGISTER#p1:L37-L37\",\n    \"registration_max_age\": \"QA-KAWADER-REGISTER#p1:L37-L37\",\n    \"maximum_nominations\": \"QA-KAWADER-APPLY#p1:L32-L32\",\n    \"application_documents_listed\": \"QA-KAWADER-APPLY#p1:L29-L29\",\n    \"cancellation_reason_required\": \"QA-KAWADER-CANCEL#p1:L31-L31\",\n    \"reactivation_age_range\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\"\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"check_account\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من وجود حساب مسبق على منصة كوادر\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"_note\": \"نقطة تفرع: حساب جديد → مسار التسجيل؛ حساب معطل → مسار إعادة التفعيل; حساب نشط → مسار الترشح\"\n    },\n    {\n      \"id\": \"reg_verify_eligibility\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل: العمر 18–60، قطري أو ابن قطرية، غير متقاعد، غير دارس (بكالوريوس)، غير مبتعث\",\n      \"requires\": [\"check_account\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_prepare_mandatory_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثائق الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (ومعادلتها إن كانت من خارج قطر)\",\n      \"requires\": [\"reg_verify_eligibility\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_prepare_conditional_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثائق المشروطة حسب الوضع: (أ) شهادة إخلاء طرف إن سبق له العمل داخل قطر — (ب) تقرير طبي وبطاقة عضوية إن كان من ذوي الإعاقة — (ج) إفادة هيئة الخدمة الوطنية إن كان ذكراً غير عامل — (د) الدورات التدريبية وشهادات الخبرة إن وجدت\",\n      \"requires\": [\"reg_prepare_mandatory_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\",\n      \"_note\": \"كل بند مشروط مستقل — لا تُطلب هذه الوثائق جميعها من كل متقدم\"\n    },\n    {\n      \"id\": \"reg_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب التسجيل رقمياً عبر منصة كوادر (قناة رقمية غير مكتملة)\",\n      \"requires\": [\"reg_prepare_conditional_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_await_activation\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب وتفعيل الحساب (الوقت المقدر: 1 يوم و12 دقيقة عمل)\",\n      \"requires\": [\"reg_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reactivate_identify_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تحديد سبب تعطيل الحساب (دراسة / نواقص مرفقات / عدم إمكانية التواصل / غيرها)\",\n      \"requires\": [\"check_account\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"reactivate_prepare_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثيقة المناسبة لسبب التعطيل: (أ) إفادة بعدم الدراسة إن كان السبب دراسياً — (ب) استكمال المرفقات الناقصة إن وجدت\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\",\n      \"_note\": \"وثائق مشروطة — تختلف باختلاف سبب التعطيل؛ تفاصيل الأسباب جزئياً غير مُدرجة في المصدر\"\n    },\n    {\n      \"id\": \"reactivate_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب إعادة التفعيل رقمياً (قناة رقمية غير مكتملة)\",\n      \"requires\": [\"reactivate_prepare_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"reactivate_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"reactivate_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"apply_check_active\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التأكد من أن الحساب نشط وعدد الترشيحات الحالية أقل من 5\",\n      \"requires\": [\"reg_await_activation\", \"reactivate_await_result\"],\n      \"status\": \"planned\",\n      \"_note\": \"يمكن الوصول إلى هذه العقدة من مسار التسجيل الجديد أو من مسار إعادة التفعيل أو من حساب نشط قائم\"\n    },\n    {\n      \"id\": \"apply_search_job\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث في الوظائف المتاحة على منصة كوادر واختيار ما يتوافق مع السيرة الذاتية والمؤهلات\",\n      \"requires\": [\"apply_check_active\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"apply_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً (لا وثائق إضافية مطلوبة — قناة رقمية ذاتية، الوقت المقدر: 11 دقيقة)\",\n      \"requires\": [\"apply_search_job\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"cancel_open_nominations\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"فتح قائمة الترشيحات الحالية على منصة كوادر واختيار الترشح المراد إلغاؤه\",\n      \"requires\": [\"apply_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_state_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"إدخال سبب الإلغاء (مطلوب — الأسباب المحددة غير مُعددة في الوثائق المتاحة)\",\n      \"requires\": [\"cancel_open_nominations\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_confirm\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تأكيد إلغاء الترشح رقمياً (قناة رقمية غير مكتملة، الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"cancel_state_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"معالجة طلب الإلغاء وتأكيد سحب الترشح\",\n      \"requires\": [\"cancel_confirm\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    }\n  ]\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_iT3dfYsoeZY22FKAj6rYgp",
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
          "toolUseId": "tooluse_iT3dfYsoeZY22FKAj6rYgp",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "2b9ed2e80082e9c680559d9bb88913734818273e1390c4c7b179620310eda663",
                    "bytes": 773
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "1ae261e51ede95861d89a45100a0bf27814cd74b597d81ff07d49db225755091",
                    "bytes": 7269
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "d5830545cf5043dd894a305c33e405b48ec3839775420b0c15879f464f2bb072",
                    "bytes": 6879
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "عدّل الحزمة لتصبح موجهة لإعادة تفعيل حساب معطّل بدلاً من التسجيل لأول مرة. لم نعرف سبب التعطيل بعد: فرّع الخطة بحسب الدراسة أو نواقص المرفقات أو تعذر التواصل، ثم اربط الترشح بنشاط الحساب. احتفظ بالمعلومات المجهولة وبحدود العمر والترشيحات؛ هذا تغيير في نطاق الدليل وليس خبراً عن حساب حقيقي."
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
    "input_tokens": 40892,
    "output_tokens": 82,
    "total_tokens": 40974,
    "provider_total_tokens": 40974,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 19236,
    "cache_write_input_tokens": 21653
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.884647662000134
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحزمة الحالية أولاً قبل البناء عليها."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_7aaEglTKInBsfB4ZCoujaL",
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
        "inputTokens": 21653,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19236,
    "cacheReadInputTokens": 19236,
    "cacheWriteInputTokenCount": 21653,
    "cacheWriteInputTokens": 21653,
    "inputTokens": 3,
    "outputTokens": 82,
    "serverToolUsage": {},
    "totalTokens": 40974
  },
  "metrics": {
    "latencyMs": 1453
  }
}
```

### Model text, verbatim

سأقرأ الحزمة الحالية أولاً قبل البناء عليها.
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
        "text": "سأقرأ الحزمة الحالية أولاً قبل البناء عليها."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_7aaEglTKInBsfB4ZCoujaL",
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
          "toolUseId": "tooluse_7aaEglTKInBsfB4ZCoujaL",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "2b9ed2e80082e9c680559d9bb88913734818273e1390c4c7b179620310eda663",
                        "bytes": 773
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "1ae261e51ede95861d89a45100a0bf27814cd74b597d81ff07d49db225755091",
                        "bytes": 7269
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "d5830545cf5043dd894a305c33e405b48ec3839775420b0c15879f464f2bb072",
                        "bytes": 6879
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية\n\n> المصدر: وثائق منصة شارك — ديوان الخدمة المدنية والتطوير الحكومي  \n> تاريخ الالتقاط: 2026-11-07  \n> ملاحظة: المراجعة البشرية المستقلة للوثائق لا تزال معلقة؛ تحقق من المصدر الرسمي قبل الاعتماد.\n\n---\n\n## أولاً: التسجيل لأول مرة في منصة كوادر\n\n### الهدف\nتسجيل المتعامل على منصة \"كوادر\" بغرض الترشح للوظائف الحكومية.\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\n1. **العمر**: من 18 إلى 60 سنة.\n2. للقطريين أو أبناء القطريات.\n3. صلاحية الوثائق المطلوبة.\n4. معادلة المؤهل الدراسي إن كان من خارج قطر.\n5. ألا يكون المتقدم متقاعداً.\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس).\n7. ألا يكون مبتعثاً.\n\n### الوثائق المطلوبة\n| # | الوثيقة | ملاحظة |\n|---|---------|--------|\n| 1 | البطاقة الشخصية القطرية | إلزامية للجميع |\n| 2 | الشهادة العلمية | معادلة الشهادة إن كانت من خارج قطر |\n| 3 | الدورات التدريبية | **إن وجدت** (غير إلزامية) |\n| 4 | شهادات الخبرات السابقة | **إن وجدت** (غير إلزامية) |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل (داخل قطر) | **للذين سبق لهم العمل فقط** |\n| 6 | تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة | **لذوي الإعاقة فقط** |\n| 7 | إفادة من هيئة الخدمة الوطنية بغرض استكمال إجراءات التوظيف | **للمواطنين الذكور غير العاملين حالياً فقط** |\n\n> ⚠️ **لا تُطلب جميع الوثائق من جميع المتقدمين** — المستندات 3–7 مشروطة بالوضع الفردي.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و12 دقيقة عمل.\n\n---\n\n## ثانياً: الترشح لوظيفة حكومية\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.\n\n### قناة التقديم\nرقمية ذاتية.\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر (شرط أساسي).\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**.\n3. توافق السيرة الذاتية مع متطلبات الوظيفة.\n\n### الوثائق المطلوبة\nلا يوجد.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n11 دقيقة.\n\n---\n\n## ثالثاً: إعادة تفعيل الحساب المعطَّل\n\n### متى يُطبَّق هذا المسار؟\nعندما يكون الحساب **معطلاً** بسبب خلل في إحدى اشتراطات التسجيل الأصلية (مثلاً: الالتحاق بالدراسة، أو عدم إمكانية التواصل).\n\n### الهدف\nإعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله بسبب خلل بإحدى الاشتراطات.\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\n1. العمر بين 18 إلى 60.\n2. ألا يكون على مقاعد الدراسة (البكالوريوس).\n3. أن يكون من الفئات المسموح لها بالتسجيل في \"كوادر\".\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.\n\n### الوثائق المطلوبة (مشروطة)\n| # | الوثيقة | الشرط |\n|---|---------|-------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **إذا كان سبب التعطيل هو الدراسة** |\n| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** |\n\n> ⚠️ **الفرق الجوهري عن التسجيل الأول**: الوثائق مشروطة بسبب التعطيل المحدد، وليست مجموعة التسجيل الكاملة بالضرورة.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و6 دقائق عمل.\n\n---\n\n## رابعاً: سحب (إلغاء) الترشح\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\".\n\n### قناة التقديم\nرقمية غير مكتملة.\n\n### الاشتراطات\nأسباب الإلغاء مطلوبة (تُدرج عند التقديم).\n\n> ⚠️ **تنبيه**: الوثيقة تذكر \"أسباب الإلغاء\" في خانة الاشتراطات دون تفصيل مسمياتها؛ يُستنتج أن ذكر السبب إلزامي لكن الأسباب المحددة غير مُدرجة في النص المتاح.\n\n### الوثائق المطلوبة\nلا يوجد.\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر لإتمام الخدمة\n1 يوم و6 دقائق عمل.\n\n---\n\n## خامساً: جدول مقارنة المسارات\n\n| البند | التسجيل الأول | إعادة التفعيل | الترشح | إلغاء الترشح |\n|-------|--------------|--------------|--------|---------------|\n| شرط العمر | 18–60 | 18–60 | لا يُذكر | لا يُذكر |\n| حساب نشط مسبق | لا (الهدف إنشاؤه) | نعم (معطل) | نعم (نشط) | نعم (مع ترشح قائم) |\n| وثائق إلزامية | بطاقة + شهادة علمية | حسب سبب التعطيل | لا يوجد | لا يوجد |\n| الحد الأقصى للترشيحات | — | — | 5 | — |\n| سبب الإجراء مطلوب | — | — | — | نعم |\n| الرسوم | مجانية | مجانية | مجانية | مجانية |\n\n---\n\n## سادساً: المجهولات (بيانات غير متوفرة في الوثائق)\n\n| المجهول | التفسير |\n|---------|---------|\n| `individual_eligibility` | تفاصيل \"الفئات المسموح لها\" لم تُحدَّد بدقة |\n| `account_status` | حالة الحساب الفعلية (نشط/معطل/الأسباب الكاملة) غير متوفرة في الوثائق |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير متوفر |\n| `disabling_reason` | الأسباب الكاملة لتعطيل الحساب غير مُعددة |\n\n---\n\n## المراجع\n\n- [QA-KAWADER-REGISTER#p1:L25-L44] — اشتراطات ووثائق التسجيل\n- [QA-KAWADER-APPLY#p1:L25-L33] — اشتراطات الترشح والحد الأقصى\n- [QA-KAWADER-REACTIVATE#p1:L25-L35] — إعادة التفعيل واشتراطاتها\n- [QA-KAWADER-CANCEL#p1:L25-L37] — إلغاء الترشح واشتراطاته\n"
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
    "input_tokens": 44176,
    "output_tokens": 52,
    "total_tokens": 44228,
    "provider_total_tokens": 44228,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40889,
    "cache_write_input_tokens": 3286
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4913381369988201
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
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_yXc3tkne7pILcggPSKp3x1",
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
        "inputTokens": 3286,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40889,
    "cacheReadInputTokens": 40889,
    "cacheWriteInputTokenCount": 3286,
    "cacheWriteInputTokens": 3286,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 44228
  },
  "metrics": {
    "latencyMs": 1100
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
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_yXc3tkne7pILcggPSKp3x1",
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
          "toolUseId": "tooluse_yXc3tkne7pILcggPSKp3x1",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "2b9ed2e80082e9c680559d9bb88913734818273e1390c4c7b179620310eda663",
                        "bytes": 773
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "1ae261e51ede95861d89a45100a0bf27814cd74b597d81ff07d49db225755091",
                        "bytes": 7269
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "d5830545cf5043dd894a305c33e405b48ec3839775420b0c15879f464f2bb072",
                        "bytes": 6879
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  },\n  \"_sources\": {\n    \"registration_min_age\": \"QA-KAWADER-REGISTER#p1:L37-L37\",\n    \"registration_max_age\": \"QA-KAWADER-REGISTER#p1:L37-L37\",\n    \"maximum_nominations\": \"QA-KAWADER-APPLY#p1:L32-L32\",\n    \"application_documents_listed\": \"QA-KAWADER-APPLY#p1:L29-L29\",\n    \"cancellation_reason_required\": \"QA-KAWADER-CANCEL#p1:L31-L31\",\n    \"reactivation_age_range\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\"\n  }\n}\n"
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
    "input_tokens": 44812,
    "output_tokens": 52,
    "total_tokens": 44864,
    "provider_total_tokens": 44864,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44175,
    "cache_write_input_tokens": 636
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4005901079999603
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
              "path": "bundle/revision-1/workflow.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_tbtvCySLv2kZ4LVjvLPowa",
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
        "inputTokens": 636,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44175,
    "cacheReadInputTokens": 44175,
    "cacheWriteInputTokenCount": 636,
    "cacheWriteInputTokens": 636,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 44864
  },
  "metrics": {
    "latencyMs": 990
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
            "path": "bundle/revision-1/workflow.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_tbtvCySLv2kZ4LVjvLPowa",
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
          "toolUseId": "tooluse_tbtvCySLv2kZ4LVjvLPowa",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "2b9ed2e80082e9c680559d9bb88913734818273e1390c4c7b179620310eda663",
                        "bytes": 773
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "1ae261e51ede95861d89a45100a0bf27814cd74b597d81ff07d49db225755091",
                        "bytes": 7269
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "d5830545cf5043dd894a305c33e405b48ec3839775420b0c15879f464f2bb072",
                        "bytes": 6879
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"check_account\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من وجود حساب مسبق على منصة كوادر\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"_note\": \"نقطة تفرع: حساب جديد → مسار التسجيل؛ حساب معطل → مسار إعادة التفعيل; حساب نشط → مسار الترشح\"\n    },\n    {\n      \"id\": \"reg_verify_eligibility\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل: العمر 18–60، قطري أو ابن قطرية، غير متقاعد، غير دارس (بكالوريوس)، غير مبتعث\",\n      \"requires\": [\"check_account\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_prepare_mandatory_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثائق الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (ومعادلتها إن كانت من خارج قطر)\",\n      \"requires\": [\"reg_verify_eligibility\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_prepare_conditional_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثائق المشروطة حسب الوضع: (أ) شهادة إخلاء طرف إن سبق له العمل داخل قطر — (ب) تقرير طبي وبطاقة عضوية إن كان من ذوي الإعاقة — (ج) إفادة هيئة الخدمة الوطنية إن كان ذكراً غير عامل — (د) الدورات التدريبية وشهادات الخبرة إن وجدت\",\n      \"requires\": [\"reg_prepare_mandatory_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\",\n      \"_note\": \"كل بند مشروط مستقل — لا تُطلب هذه الوثائق جميعها من كل متقدم\"\n    },\n    {\n      \"id\": \"reg_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب التسجيل رقمياً عبر منصة كوادر (قناة رقمية غير مكتملة)\",\n      \"requires\": [\"reg_prepare_conditional_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reg_await_activation\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة الطلب وتفعيل الحساب (الوقت المقدر: 1 يوم و12 دقيقة عمل)\",\n      \"requires\": [\"reg_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"new_account\"\n    },\n    {\n      \"id\": \"reactivate_identify_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تحديد سبب تعطيل الحساب (دراسة / نواقص مرفقات / عدم إمكانية التواصل / غيرها)\",\n      \"requires\": [\"check_account\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"reactivate_prepare_docs\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تجهيز الوثيقة المناسبة لسبب التعطيل: (أ) إفادة بعدم الدراسة إن كان السبب دراسياً — (ب) استكمال المرفقات الناقصة إن وجدت\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\",\n      \"_note\": \"وثائق مشروطة — تختلف باختلاف سبب التعطيل؛ تفاصيل الأسباب جزئياً غير مُدرجة في المصدر\"\n    },\n    {\n      \"id\": \"reactivate_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب إعادة التفعيل رقمياً (قناة رقمية غير مكتملة)\",\n      \"requires\": [\"reactivate_prepare_docs\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"reactivate_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"reactivate_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"disabled_account\"\n    },\n    {\n      \"id\": \"apply_check_active\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التأكد من أن الحساب نشط وعدد الترشيحات الحالية أقل من 5\",\n      \"requires\": [\"reg_await_activation\", \"reactivate_await_result\"],\n      \"status\": \"planned\",\n      \"_note\": \"يمكن الوصول إلى هذه العقدة من مسار التسجيل الجديد أو من مسار إعادة التفعيل أو من حساب نشط قائم\"\n    },\n    {\n      \"id\": \"apply_search_job\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث في الوظائف المتاحة على منصة كوادر واختيار ما يتوافق مع السيرة الذاتية والمؤهلات\",\n      \"requires\": [\"apply_check_active\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"apply_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً (لا وثائق إضافية مطلوبة — قناة رقمية ذاتية، الوقت المقدر: 11 دقيقة)\",\n      \"requires\": [\"apply_search_job\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"cancel_open_nominations\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"فتح قائمة الترشيحات الحالية على منصة كوادر واختيار الترشح المراد إلغاؤه\",\n      \"requires\": [\"apply_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_state_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"إدخال سبب الإلغاء (مطلوب — الأسباب المحددة غير مُعددة في الوثائق المتاحة)\",\n      \"requires\": [\"cancel_open_nominations\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_confirm\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تأكيد إلغاء الترشح رقمياً (قناة رقمية غير مكتملة، الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"cancel_state_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"معالجة طلب الإلغاء وتأكيد سحب الترشح\",\n      \"requires\": [\"cancel_confirm\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    }\n  ]\n}\n"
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
    "input_tokens": 47867,
    "output_tokens": 7167,
    "total_tokens": 55034,
    "provider_total_tokens": 55034,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44811,
    "cache_write_input_tokens": 3055
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 52.16144880200045
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت الحزمة كاملة. التغييرات المطلوبة:\n\n**result.json:** `scope` يصبح `[\"reactivation\"]` فقط — التسجيل الأول يُحذف من النطاق.  \n**review.md:** يُعاد ترتيب الأقسام بحيث يتصدّر إعادة التفعيل، مع توضيح الفروع الثلاثة (دراسة / نواقص / تواصل).  \n**workflow.json:** تُحذف عقد `reg_*`، وتُفرَّع `reactivate_prepare_docs` إلى ثلاث عقد متوازية تنضم في `reactivate_submit`، ويبقى مسار الترشح والإلغاء مربوطاً بنشاط الحساب. كل ما لم يتغير (حدود العمر، الترشيحات، المجهولات) يُحافظ عليه."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشاد منصة كوادر القطرية — إعادة تفعيل حساب معطَّل والترشح لوظيفة\n\n> المصدر: وثائق منصة شارك — ديوان الخدمة المدنية والتطوير الحكومي  \n> تاريخ الالتقاط: 2026-11-07  \n> نطاق هذه المراجعة: **إعادة تفعيل** (reactivation) — التسجيل لأول مرة خارج النطاق الحالي.  \n> ملاحظة: المراجعة البشرية المستقلة للوثائق لا تزال معلقة؛ تحقق من المصدر الرسمي قبل الاعتماد.\n\n---\n\n## أولاً: إعادة تفعيل الحساب المعطَّل\n\n### الهدف\nإعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله بسبب خلل بإحدى الاشتراطات.\n[[QA-KAWADER-REACTIVATE#p1:L25-L25]]\n\n### قناة التقديم\nرقمية غير مكتملة. [[QA-KAWADER-REACTIVATE#p1:L27-L27]]\n\n### الاشتراطات العامة (مستقلة عن سبب التعطيل)\n1. **العمر بين 18 و60 سنة.** [[QA-KAWADER-REACTIVATE#p1:L32-L32]]\n2. ألا يكون على مقاعد الدراسة (البكالوريوس). [[QA-KAWADER-REACTIVATE#p1:L33-L33]]\n3. أن يكون من الفئات المسموح لها بالتسجيل في \"كوادر\". [[QA-KAWADER-REACTIVATE#p1:L34-L34]]\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب. [[QA-KAWADER-REACTIVATE#p1:L35-L35]]\n\n> ⚠️ **سبب التعطيل غير محدد مسبقاً** — يُحدَّد أثناء المسار، وقد يكون أحد الأسباب التالية:\n\n---\n\n### الفرع أ — سبب التعطيل: الدراسة (الالتحاق بالبكالوريوس)\n\n**الاشتراط الإضافي:** ألا يكون بعد على مقاعد الدراسة. [[QA-KAWADER-REACTIVATE#p1:L33-L33]]\n\n**الوثيقة المطلوبة:**\n\n| # | الوثيقة | الشرط |\n|---|---------|-------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **إذا كان سبب التعطيل هو الدراسة** [[QA-KAWADER-REACTIVATE#p1:L29-L29]] |\n\n---\n\n### الفرع ب — سبب التعطيل: نواقص في المرفقات\n\n**الاشتراط الإضافي:** استكمال الملف بالكامل.\n\n**الوثيقة المطلوبة:**\n\n| # | الوثيقة | الشرط |\n|---|---------|-------|\n| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** [[QA-KAWADER-REACTIVATE#p1:L30-L30]] |\n\n> تفاصيل المرفقات الناقصة المحتملة لم تُعدَّد في الوثيقة المصدر؛ هذا الفرع يُصنَّف ضمن `disabling_reason = null`.\n\n---\n\n### الفرع ج — سبب التعطيل: تعذّر التواصل مع صاحب الحساب\n\n**الاشتراط الإضافي:** التواصل مع الجهة المختصة. [[QA-KAWADER-REACTIVATE#p1:L35-L35]]\n\n**الوثيقة المطلوبة:** لا توجد وثيقة محددة مذكورة في المصدر — يُستنتج أن الإجراء يتم عبر التواصل المباشر.\n\n> الأسباب الكاملة لتعطيل الحساب وتفاصيل فرع التواصل غير مُعددة في الوثيقة المتاحة؛ انظر قسم المجهولات.\n\n---\n\n### مشتركات المسار بعد معالجة سبب التعطيل\n\n| البند | القيمة |\n|-------|--------|\n| الرسوم | مجانية [[QA-KAWADER-REACTIVATE#p1:L36-L36]] |\n| الوقت المقدر | 1 يوم و6 دقائق عمل [[QA-KAWADER-REACTIVATE#p1:L41-L41]] |\n| مراجعة الطلب | ديوان الخدمة المدنية والتطوير الحكومي |\n\n---\n\n## ثانياً: الترشح لوظيفة حكومية (مرتبط بنشاط الحساب)\n\n> **شرط الدخول:** الحساب **نشط** بعد إتمام إعادة التفعيل.\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.\n[[QA-KAWADER-APPLY#p1:L25-L25]]\n\n### قناة التقديم\nرقمية ذاتية. [[QA-KAWADER-APPLY#p1:L27-L27]]\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر (شرط أساسي). [[QA-KAWADER-APPLY#p1:L31-L31]]\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**. [[QA-KAWADER-APPLY#p1:L32-L32]]\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [[QA-KAWADER-APPLY#p1:L33-L33]]\n\n### الوثائق المطلوبة\nلا يوجد. [[QA-KAWADER-APPLY#p1:L29-L29]]\n\n### الرسوم\nمجانية. [[QA-KAWADER-APPLY#p1:L35-L35]]\n\n### الوقت المقدر\n11 دقيقة. [[QA-KAWADER-APPLY#p1:L39-L39]]\n\n---\n\n## ثالثاً: سحب (إلغاء) الترشح\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\".\n[[QA-KAWADER-CANCEL#p1:L25-L25]]\n\n### قناة التقديم\nرقمية غير مكتملة. [[QA-KAWADER-CANCEL#p1:L27-L27]]\n\n### الاشتراطات\nأسباب الإلغاء مطلوبة (تُدرج عند التقديم). [[QA-KAWADER-CANCEL#p1:L31-L31]]\n\n> ⚠️ الوثيقة تذكر \"أسباب الإلغاء\" في خانة الاشتراطات دون تفصيل مسمياتها؛ يُستنتج أن ذكر السبب إلزامي لكن الأسباب المحددة غير مُدرجة في النص المتاح.\n\n### الوثائق المطلوبة\nلا يوجد. [[QA-KAWADER-CANCEL#p1:L29-L29]]\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر\n1 يوم و6 دقائق عمل. [[QA-KAWADER-CANCEL#p1:L37-L37]]\n\n---\n\n## رابعاً: جدول مقارنة المسارات\n\n| البند | إعادة التفعيل (فرع أ: دراسة) | إعادة التفعيل (فرع ب: نواقص) | إعادة التفعيل (فرع ج: تواصل) | الترشح | إلغاء الترشح |\n|-------|-------------------------------|-------------------------------|-------------------------------|--------|---------------|\n| شرط العمر | 18–60 | 18–60 | 18–60 | لا يُذكر | لا يُذكر |\n| حساب مطلوب | معطل (موجود) | معطل (موجود) | معطل (موجود) | نشط | نشط مع ترشح |\n| وثيقة خاصة | إفادة بعدم الدراسة | استكمال المرفقات | تواصل مباشر (لا وثيقة محددة) | لا يوجد | لا يوجد |\n| الحد الأقصى للترشيحات | — | — | — | 5 | — |\n| سبب الإجراء مطلوب | — | — | — | — | نعم |\n| الرسوم | مجانية | مجانية | مجانية | مجانية | مجانية |\n\n---\n\n## خامساً: المجهولات (بيانات غير متوفرة في الوثائق)\n\n| المجهول | التفسير |\n|---------|---------|\n| `individual_eligibility` | تفاصيل \"الفئات المسموح لها\" بالتسجيل لم تُحدَّد بدقة في المصدر |\n| `account_status` | حالة الحساب الفعلية الراهنة (نشط/معطل) والأسباب الكاملة غير متوفرة في الوثائق |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير متوفر |\n| `disabling_reason` | الأسباب الكاملة لتعطيل الحساب غير مُعددة — الوثيقة تذكر نماذج جزئية فقط |\n\n---\n\n## المراجع\n\n- [QA-KAWADER-REACTIVATE#p1:L25-L41] — إعادة التفعيل: الهدف والاشتراطات والوثائق والوقت\n- [QA-KAWADER-APPLY#p1:L25-L39] — الترشح: الاشتراطات والوثائق والوقت\n- [QA-KAWADER-CANCEL#p1:L25-L37] — إلغاء الترشح: الاشتراطات والوثائق والوقت\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": [\"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  },\n  \"_sources\": {\n    \"registration_min_age\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\",\n    \"registration_max_age\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\",\n    \"maximum_nominations\": \"QA-KAWADER-APPLY#p1:L32-L32\",\n    \"application_documents_listed\": \"QA-KAWADER-APPLY#p1:L29-L29\",\n    \"cancellation_reason_required\": \"QA-KAWADER-CANCEL#p1:L31-L31\",\n    \"reactivation_age_range\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\"\n  },\n  \"_change_log\": {\n    \"revision\": 2,\n    \"scope_change\": \"removed registration; reactivation only\",\n    \"unchanged\": [\"registration_min_age\", \"registration_max_age\", \"maximum_nominations\", \"application_documents_listed\", \"cancellation_reason_required\", \"unknown_inputs\"]\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"start_disabled_account\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"الانطلاق من حساب معطَّل موجود على منصة كوادر — سبب التعطيل غير محدد بعد\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"_note\": \"نقطة الدخول الوحيدة في هذا النطاق؛ التسجيل لأول مرة خارج النطاق\"\n    },\n    {\n      \"id\": \"reactivate_verify_general\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء الاشتراطات العامة لإعادة التفعيل: العمر 18–60، غير دارس (بكالوريوس)، من الفئات المسموح لها\",\n      \"requires\": [\"start_disabled_account\"],\n      \"status\": \"planned\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L32-L34\"]\n    },\n    {\n      \"id\": \"reactivate_identify_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تحديد سبب تعطيل الحساب من بين: (أ) الالتحاق بالدراسة — (ب) نواقص في المرفقات — (ج) تعذّر التواصل — (د) سبب آخر غير محدد في المصدر\",\n      \"requires\": [\"reactivate_verify_general\"],\n      \"status\": \"planned\",\n      \"_note\": \"نقطة تفرع إلى ثلاثة فروع متوازية بحسب السبب؛ الأسباب الكاملة غير مُعددة في الوثيقة المصدر\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L29-L35\"]\n    },\n    {\n      \"id\": \"branch_a_prepare_study_doc\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع أ — دراسة] تجهيز إفادة بأنه لم يعد على مقاعد الدراسة\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"reason_study\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L29-L29\"]\n    },\n    {\n      \"id\": \"branch_b_complete_attachments\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع ب — نواقص] استكمال المرفقات الناقصة في الملف\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"reason_missing_docs\",\n      \"_note\": \"تفاصيل المرفقات المحددة الناقصة غير مُعددة في المصدر (disabling_reason = null)\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L30-L30\"]\n    },\n    {\n      \"id\": \"branch_c_contact_authority\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع ج — تواصل] التواصل مع الجهة المختصة في ديوان الخدمة المدنية لحل مشكلة تعذّر التواصل\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"reason_unreachable\",\n      \"_note\": \"لا وثيقة محددة مذكورة في المصدر لهذا الفرع — الإجراء يتم عبر التواصل المباشر\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L35-L35\"]\n    },\n    {\n      \"id\": \"reactivate_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب إعادة التفعيل رقمياً عبر منصة كوادر (قناة رقمية غير مكتملة) بعد إتمام الفرع المناسب\",\n      \"requires\": [\n        \"branch_a_prepare_study_doc\",\n        \"branch_b_complete_attachments\",\n        \"branch_c_contact_authority\"\n      ],\n      \"status\": \"planned\",\n      \"_note\": \"يتطلب إتمام الفرع المنطبق فقط وليس الفروع الثلاثة معاً\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L27-L27\"]\n    },\n    {\n      \"id\": \"reactivate_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"reactivate_submit\"],\n      \"status\": \"planned\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L41-L41\"]\n    },\n    {\n      \"id\": \"apply_check_active\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التأكد من أن الحساب أصبح نشطاً وأن عدد الترشيحات الحالية أقل من 5\",\n      \"requires\": [\"reactivate_await_result\"],\n      \"status\": \"planned\",\n      \"_note\": \"شرط الحساب النشط مصدره QA-KAWADER-APPLY؛ حد 5 ترشيحات مصدره القاعدة ذاتها\",\n      \"_sources\": [\"QA-KAWADER-APPLY#p1:L31-L32\"]\n    },\n    {\n      \"id\": \"apply_search_job\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث في الوظائف المتاحة على منصة كوادر واختيار ما يتوافق مع السيرة الذاتية والمؤهلات\",\n      \"requires\": [\"apply_check_active\"],\n      \"status\": \"planned\",\n      \"_sources\": [\"QA-KAWADER-APPLY#p1:L33-L33\"]\n    },\n    {\n      \"id\": \"apply_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً — لا وثائق إضافية مطلوبة (الوقت المقدر: 11 دقيقة)\",\n      \"requires\": [\"apply_search_job\"],\n      \"status\": \"planned\",\n      \"_sources\": [\"QA-KAWADER-APPLY#p1:L29-L29\", \"QA-KAWADER-APPLY#p1:L39-L39\"]\n    },\n    {\n      \"id\": \"cancel_open_nominations\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"فتح قائمة الترشيحات الحالية على منصة كوادر واختيار الترشح المراد إلغاؤه\",\n      \"requires\": [\"apply_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_state_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"إدخال سبب الإلغاء (مطلوب — الأسباب المحددة غير مُعددة في الوثائق المتاحة)\",\n      \"requires\": [\"cancel_open_nominations\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\",\n      \"_sources\": [\"QA-KAWADER-CANCEL#p1:L31-L31\"]\n    },\n    {\n      \"id\": \"cancel_confirm\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تأكيد إلغاء الترشح رقمياً (قناة رقمية غير مكتملة، الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"cancel_state_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\",\n      \"_sources\": [\"QA-KAWADER-CANCEL#p1:L37-L37\"]\n    },\n    {\n      \"id\": \"cancel_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"معالجة طلب الإلغاء وتأكيد سحب الترشح\",\n      \"requires\": [\"cancel_confirm\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    }\n  ]\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_NlMxUPSbkBhs2thXfM3eQc",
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
        "inputTokens": 3055,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44811,
    "cacheReadInputTokens": 44811,
    "cacheWriteInputTokenCount": 3055,
    "cacheWriteInputTokens": 3055,
    "inputTokens": 1,
    "outputTokens": 7167,
    "serverToolUsage": {},
    "totalTokens": 55034
  },
  "metrics": {
    "latencyMs": 51610
  }
}
```

### Model text, verbatim

استوعبت الحزمة كاملة. التغييرات المطلوبة:

**result.json:** `scope` يصبح `["reactivation"]` فقط — التسجيل الأول يُحذف من النطاق.  
**review.md:** يُعاد ترتيب الأقسام بحيث يتصدّر إعادة التفعيل، مع توضيح الفروع الثلاثة (دراسة / نواقص / تواصل).  
**workflow.json:** تُحذف عقد `reg_*`، وتُفرَّع `reactivate_prepare_docs` إلى ثلاث عقد متوازية تنضم في `reactivate_submit`، ويبقى مسار الترشح والإلغاء مربوطاً بنشاط الحساب. كل ما لم يتغير (حدود العمر، الترشيحات، المجهولات) يُحافظ عليه.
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
        "text": "استوعبت الحزمة كاملة. التغييرات المطلوبة:\n\n**result.json:** `scope` يصبح `[\"reactivation\"]` فقط — التسجيل الأول يُحذف من النطاق.  \n**review.md:** يُعاد ترتيب الأقسام بحيث يتصدّر إعادة التفعيل، مع توضيح الفروع الثلاثة (دراسة / نواقص / تواصل).  \n**workflow.json:** تُحذف عقد `reg_*`، وتُفرَّع `reactivate_prepare_docs` إلى ثلاث عقد متوازية تنضم في `reactivate_submit`، ويبقى مسار الترشح والإلغاء مربوطاً بنشاط الحساب. كل ما لم يتغير (حدود العمر، الترشيحات، المجهولات) يُحافظ عليه."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشاد منصة كوادر القطرية — إعادة تفعيل حساب معطَّل والترشح لوظيفة\n\n> المصدر: وثائق منصة شارك — ديوان الخدمة المدنية والتطوير الحكومي  \n> تاريخ الالتقاط: 2026-11-07  \n> نطاق هذه المراجعة: **إعادة تفعيل** (reactivation) — التسجيل لأول مرة خارج النطاق الحالي.  \n> ملاحظة: المراجعة البشرية المستقلة للوثائق لا تزال معلقة؛ تحقق من المصدر الرسمي قبل الاعتماد.\n\n---\n\n## أولاً: إعادة تفعيل الحساب المعطَّل\n\n### الهدف\nإعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله بسبب خلل بإحدى الاشتراطات.\n[[QA-KAWADER-REACTIVATE#p1:L25-L25]]\n\n### قناة التقديم\nرقمية غير مكتملة. [[QA-KAWADER-REACTIVATE#p1:L27-L27]]\n\n### الاشتراطات العامة (مستقلة عن سبب التعطيل)\n1. **العمر بين 18 و60 سنة.** [[QA-KAWADER-REACTIVATE#p1:L32-L32]]\n2. ألا يكون على مقاعد الدراسة (البكالوريوس). [[QA-KAWADER-REACTIVATE#p1:L33-L33]]\n3. أن يكون من الفئات المسموح لها بالتسجيل في \"كوادر\". [[QA-KAWADER-REACTIVATE#p1:L34-L34]]\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب. [[QA-KAWADER-REACTIVATE#p1:L35-L35]]\n\n> ⚠️ **سبب التعطيل غير محدد مسبقاً** — يُحدَّد أثناء المسار، وقد يكون أحد الأسباب التالية:\n\n---\n\n### الفرع أ — سبب التعطيل: الدراسة (الالتحاق بالبكالوريوس)\n\n**الاشتراط الإضافي:** ألا يكون بعد على مقاعد الدراسة. [[QA-KAWADER-REACTIVATE#p1:L33-L33]]\n\n**الوثيقة المطلوبة:**\n\n| # | الوثيقة | الشرط |\n|---|---------|-------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **إذا كان سبب التعطيل هو الدراسة** [[QA-KAWADER-REACTIVATE#p1:L29-L29]] |\n\n---\n\n### الفرع ب — سبب التعطيل: نواقص في المرفقات\n\n**الاشتراط الإضافي:** استكمال الملف بالكامل.\n\n**الوثيقة المطلوبة:**\n\n| # | الوثيقة | الشرط |\n|---|---------|-------|\n| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** [[QA-KAWADER-REACTIVATE#p1:L30-L30]] |\n\n> تفاصيل المرفقات الناقصة المحتملة لم تُعدَّد في الوثيقة المصدر؛ هذا الفرع يُصنَّف ضمن `disabling_reason = null`.\n\n---\n\n### الفرع ج — سبب التعطيل: تعذّر التواصل مع صاحب الحساب\n\n**الاشتراط الإضافي:** التواصل مع الجهة المختصة. [[QA-KAWADER-REACTIVATE#p1:L35-L35]]\n\n**الوثيقة المطلوبة:** لا توجد وثيقة محددة مذكورة في المصدر — يُستنتج أن الإجراء يتم عبر التواصل المباشر.\n\n> الأسباب الكاملة لتعطيل الحساب وتفاصيل فرع التواصل غير مُعددة في الوثيقة المتاحة؛ انظر قسم المجهولات.\n\n---\n\n### مشتركات المسار بعد معالجة سبب التعطيل\n\n| البند | القيمة |\n|-------|--------|\n| الرسوم | مجانية [[QA-KAWADER-REACTIVATE#p1:L36-L36]] |\n| الوقت المقدر | 1 يوم و6 دقائق عمل [[QA-KAWADER-REACTIVATE#p1:L41-L41]] |\n| مراجعة الطلب | ديوان الخدمة المدنية والتطوير الحكومي |\n\n---\n\n## ثانياً: الترشح لوظيفة حكومية (مرتبط بنشاط الحساب)\n\n> **شرط الدخول:** الحساب **نشط** بعد إتمام إعادة التفعيل.\n\n### الهدف\nالترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.\n[[QA-KAWADER-APPLY#p1:L25-L25]]\n\n### قناة التقديم\nرقمية ذاتية. [[QA-KAWADER-APPLY#p1:L27-L27]]\n\n### الاشتراطات\n1. **حساب نشط** على منصة كوادر (شرط أساسي). [[QA-KAWADER-APPLY#p1:L31-L31]]\n2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**. [[QA-KAWADER-APPLY#p1:L32-L32]]\n3. توافق السيرة الذاتية مع متطلبات الوظيفة. [[QA-KAWADER-APPLY#p1:L33-L33]]\n\n### الوثائق المطلوبة\nلا يوجد. [[QA-KAWADER-APPLY#p1:L29-L29]]\n\n### الرسوم\nمجانية. [[QA-KAWADER-APPLY#p1:L35-L35]]\n\n### الوقت المقدر\n11 دقيقة. [[QA-KAWADER-APPLY#p1:L39-L39]]\n\n---\n\n## ثالثاً: سحب (إلغاء) الترشح\n\n### الهدف\nإلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\".\n[[QA-KAWADER-CANCEL#p1:L25-L25]]\n\n### قناة التقديم\nرقمية غير مكتملة. [[QA-KAWADER-CANCEL#p1:L27-L27]]\n\n### الاشتراطات\nأسباب الإلغاء مطلوبة (تُدرج عند التقديم). [[QA-KAWADER-CANCEL#p1:L31-L31]]\n\n> ⚠️ الوثيقة تذكر \"أسباب الإلغاء\" في خانة الاشتراطات دون تفصيل مسمياتها؛ يُستنتج أن ذكر السبب إلزامي لكن الأسباب المحددة غير مُدرجة في النص المتاح.\n\n### الوثائق المطلوبة\nلا يوجد. [[QA-KAWADER-CANCEL#p1:L29-L29]]\n\n### الرسوم\nمجانية.\n\n### الوقت المقدر\n1 يوم و6 دقائق عمل. [[QA-KAWADER-CANCEL#p1:L37-L37]]\n\n---\n\n## رابعاً: جدول مقارنة المسارات\n\n| البند | إعادة التفعيل (فرع أ: دراسة) | إعادة التفعيل (فرع ب: نواقص) | إعادة التفعيل (فرع ج: تواصل) | الترشح | إلغاء الترشح |\n|-------|-------------------------------|-------------------------------|-------------------------------|--------|---------------|\n| شرط العمر | 18–60 | 18–60 | 18–60 | لا يُذكر | لا يُذكر |\n| حساب مطلوب | معطل (موجود) | معطل (موجود) | معطل (موجود) | نشط | نشط مع ترشح |\n| وثيقة خاصة | إفادة بعدم الدراسة | استكمال المرفقات | تواصل مباشر (لا وثيقة محددة) | لا يوجد | لا يوجد |\n| الحد الأقصى للترشيحات | — | — | — | 5 | — |\n| سبب الإجراء مطلوب | — | — | — | — | نعم |\n| الرسوم | مجانية | مجانية | مجانية | مجانية | مجانية |\n\n---\n\n## خامساً: المجهولات (بيانات غير متوفرة في الوثائق)\n\n| المجهول | التفسير |\n|---------|---------|\n| `individual_eligibility` | تفاصيل \"الفئات المسموح لها\" بالتسجيل لم تُحدَّد بدقة في المصدر |\n| `account_status` | حالة الحساب الفعلية الراهنة (نشط/معطل) والأسباب الكاملة غير متوفرة في الوثائق |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير متوفر |\n| `disabling_reason` | الأسباب الكاملة لتعطيل الحساب غير مُعددة — الوثيقة تذكر نماذج جزئية فقط |\n\n---\n\n## المراجع\n\n- [QA-KAWADER-REACTIVATE#p1:L25-L41] — إعادة التفعيل: الهدف والاشتراطات والوثائق والوقت\n- [QA-KAWADER-APPLY#p1:L25-L39] — الترشح: الاشتراطات والوثائق والوقت\n- [QA-KAWADER-CANCEL#p1:L25-L37] — إلغاء الترشح: الاشتراطات والوثائق والوقت\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"scope\": [\"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  },\n  \"_sources\": {\n    \"registration_min_age\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\",\n    \"registration_max_age\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\",\n    \"maximum_nominations\": \"QA-KAWADER-APPLY#p1:L32-L32\",\n    \"application_documents_listed\": \"QA-KAWADER-APPLY#p1:L29-L29\",\n    \"cancellation_reason_required\": \"QA-KAWADER-CANCEL#p1:L31-L31\",\n    \"reactivation_age_range\": \"QA-KAWADER-REACTIVATE#p1:L32-L32\"\n  },\n  \"_change_log\": {\n    \"revision\": 2,\n    \"scope_change\": \"removed registration; reactivation only\",\n    \"unchanged\": [\"registration_min_age\", \"registration_max_age\", \"maximum_nominations\", \"application_documents_listed\", \"cancellation_reason_required\", \"unknown_inputs\"]\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"start_disabled_account\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"الانطلاق من حساب معطَّل موجود على منصة كوادر — سبب التعطيل غير محدد بعد\",\n      \"requires\": [],\n      \"status\": \"planned\",\n      \"_note\": \"نقطة الدخول الوحيدة في هذا النطاق؛ التسجيل لأول مرة خارج النطاق\"\n    },\n    {\n      \"id\": \"reactivate_verify_general\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء الاشتراطات العامة لإعادة التفعيل: العمر 18–60، غير دارس (بكالوريوس)، من الفئات المسموح لها\",\n      \"requires\": [\"start_disabled_account\"],\n      \"status\": \"planned\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L32-L34\"]\n    },\n    {\n      \"id\": \"reactivate_identify_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تحديد سبب تعطيل الحساب من بين: (أ) الالتحاق بالدراسة — (ب) نواقص في المرفقات — (ج) تعذّر التواصل — (د) سبب آخر غير محدد في المصدر\",\n      \"requires\": [\"reactivate_verify_general\"],\n      \"status\": \"planned\",\n      \"_note\": \"نقطة تفرع إلى ثلاثة فروع متوازية بحسب السبب؛ الأسباب الكاملة غير مُعددة في الوثيقة المصدر\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L29-L35\"]\n    },\n    {\n      \"id\": \"branch_a_prepare_study_doc\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع أ — دراسة] تجهيز إفادة بأنه لم يعد على مقاعد الدراسة\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"reason_study\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L29-L29\"]\n    },\n    {\n      \"id\": \"branch_b_complete_attachments\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع ب — نواقص] استكمال المرفقات الناقصة في الملف\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"reason_missing_docs\",\n      \"_note\": \"تفاصيل المرفقات المحددة الناقصة غير مُعددة في المصدر (disabling_reason = null)\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L30-L30\"]\n    },\n    {\n      \"id\": \"branch_c_contact_authority\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع ج — تواصل] التواصل مع الجهة المختصة في ديوان الخدمة المدنية لحل مشكلة تعذّر التواصل\",\n      \"requires\": [\"reactivate_identify_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"reason_unreachable\",\n      \"_note\": \"لا وثيقة محددة مذكورة في المصدر لهذا الفرع — الإجراء يتم عبر التواصل المباشر\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L35-L35\"]\n    },\n    {\n      \"id\": \"reactivate_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب إعادة التفعيل رقمياً عبر منصة كوادر (قناة رقمية غير مكتملة) بعد إتمام الفرع المناسب\",\n      \"requires\": [\n        \"branch_a_prepare_study_doc\",\n        \"branch_b_complete_attachments\",\n        \"branch_c_contact_authority\"\n      ],\n      \"status\": \"planned\",\n      \"_note\": \"يتطلب إتمام الفرع المنطبق فقط وليس الفروع الثلاثة معاً\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L27-L27\"]\n    },\n    {\n      \"id\": \"reactivate_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"reactivate_submit\"],\n      \"status\": \"planned\",\n      \"_sources\": [\"QA-KAWADER-REACTIVATE#p1:L41-L41\"]\n    },\n    {\n      \"id\": \"apply_check_active\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التأكد من أن الحساب أصبح نشطاً وأن عدد الترشيحات الحالية أقل من 5\",\n      \"requires\": [\"reactivate_await_result\"],\n      \"status\": \"planned\",\n      \"_note\": \"شرط الحساب النشط مصدره QA-KAWADER-APPLY؛ حد 5 ترشيحات مصدره القاعدة ذاتها\",\n      \"_sources\": [\"QA-KAWADER-APPLY#p1:L31-L32\"]\n    },\n    {\n      \"id\": \"apply_search_job\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث في الوظائف المتاحة على منصة كوادر واختيار ما يتوافق مع السيرة الذاتية والمؤهلات\",\n      \"requires\": [\"apply_check_active\"],\n      \"status\": \"planned\",\n      \"_sources\": [\"QA-KAWADER-APPLY#p1:L33-L33\"]\n    },\n    {\n      \"id\": \"apply_submit\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً — لا وثائق إضافية مطلوبة (الوقت المقدر: 11 دقيقة)\",\n      \"requires\": [\"apply_search_job\"],\n      \"status\": \"planned\",\n      \"_sources\": [\"QA-KAWADER-APPLY#p1:L29-L29\", \"QA-KAWADER-APPLY#p1:L39-L39\"]\n    },\n    {\n      \"id\": \"cancel_open_nominations\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"فتح قائمة الترشيحات الحالية على منصة كوادر واختيار الترشح المراد إلغاؤه\",\n      \"requires\": [\"apply_submit\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    },\n    {\n      \"id\": \"cancel_state_reason\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"إدخال سبب الإلغاء (مطلوب — الأسباب المحددة غير مُعددة في الوثائق المتاحة)\",\n      \"requires\": [\"cancel_open_nominations\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\",\n      \"_sources\": [\"QA-KAWADER-CANCEL#p1:L31-L31\"]\n    },\n    {\n      \"id\": \"cancel_confirm\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تأكيد إلغاء الترشح رقمياً (قناة رقمية غير مكتملة، الوقت المقدر: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"cancel_state_reason\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\",\n      \"_sources\": [\"QA-KAWADER-CANCEL#p1:L37-L37\"]\n    },\n    {\n      \"id\": \"cancel_await_result\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"معالجة طلب الإلغاء وتأكيد سحب الترشح\",\n      \"requires\": [\"cancel_confirm\"],\n      \"status\": \"planned\",\n      \"_branch\": \"cancellation\"\n    }\n  ]\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_NlMxUPSbkBhs2thXfM3eQc",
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
          "toolUseId": "tooluse_NlMxUPSbkBhs2thXfM3eQc",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "1e894698e7fb8ec02590dbba083d30b6627203061233e34946f34e9432251b21",
                    "bytes": 1038
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "53f106c633230e7286ecc757301bbd34224cf8f76db54dff247c0711deb5c891",
                    "bytes": 7931
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "b0be98369f229d0a48fb32165ab8db4ad63c396c06bcd580101b62cc5771ca1c",
                    "bytes": 6815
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 69155,
    "output_tokens": 1045,
    "total_tokens": 70200,
    "provider_total_tokens": 70200,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47866,
    "cache_write_input_tokens": 21288
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.12761997799862
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك ملخص التعديلات وما بقي ثابتاً:\n\n---\n\n## ما تغيَّر في المراجعة 2\n\n### result.json\n- **`scope`**: أصبح `[\"reactivation\"]` فقط — التسجيل الأول خارج النطاق الآن [QA-KAWADER-REACTIVATE#p1:L25-L25]\n- **`_sources` لحدود العمر**: محدَّثة لتشير إلى وثيقة إعادة التفعيل بدل التسجيل [QA-KAWADER-REACTIVATE#p1:L32-L32]\n- **`_change_log`**: أُضيف لتوثيق الأثر\n\n### review.md\n- يتصدّر الآن **قسم إعادة التفعيل** بفروعه الثلاثة المفصَّلة\n- **الفرع أ** (دراسة): وثيقة إفادة بعدم الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]\n- **الفرع ب** (نواقص): استكمال المرفقات مع تنبيه أن التفاصيل مجهولة [QA-KAWADER-REACTIVATE#p1:L30-L30]\n- **الفرع ج** (تواصل): لا وثيقة محددة في المصدر — إجراء مباشر [QA-KAWADER-REACTIVATE#p1:L35-L35]\n- جدول المقارنة يعكس الفروع الثلاثة\n\n### workflow.json\n- **حُذفت** عقد `reg_*` السبعة\n- **أُضيفت** `start_disabled_account` كنقطة دخول وحيدة\n- **أُضيفت** ثلاث عقد فرعية متوازية مستقلة: `branch_a_prepare_study_doc` ، `branch_b_complete_attachments` ، `branch_c_contact_authority`\n- **`reactivate_submit`** تتطلب كل فرع في `requires` — لكن `_note` يوضح أن فرعاً واحداً فقط ينفَّذ فعلياً حسب السبب\n- **`apply_check_active`** تتطلب الآن `reactivate_await_result` فقط (بدل مسارين) — الربط بالنشاط محفوظ [QA-KAWADER-APPLY#p1:L31-L31]\n\n---\n\n## ما بقي ثابتاً بلا تغيير\n| البند | القيمة | المصدر |\n|-------|--------|--------|\n| `registration_min_age` | 18 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |\n| `registration_max_age` | 60 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |\n| `maximum_nominations` | 5 | [QA-KAWADER-APPLY#p1:L32-L32] |\n| `application_documents_listed` | false | [QA-KAWADER-APPLY#p1:L29-L29] |\n| `cancellation_reason_required` | true | [QA-KAWADER-CANCEL#p1:L31-L31] |\n| `unknown_inputs` (الأربعة) | null | — مجهولات محفوظة كما هي |\n\n---\n\n## المسارات المحلية\n```\nbundle/revision-2/review.md\nbundle/revision-2/result.json\nbundle/revision-2/workflow.json\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 21288,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47866,
    "cacheReadInputTokens": 47866,
    "cacheWriteInputTokenCount": 21288,
    "cacheWriteInputTokens": 21288,
    "inputTokens": 1,
    "outputTokens": 1045,
    "serverToolUsage": {},
    "totalTokens": 70200
  },
  "metrics": {
    "latencyMs": 11703
  }
}
````

### Model text, verbatim

تم الحفظ بنجاح. إليك ملخص التعديلات وما بقي ثابتاً:

---

## ما تغيَّر في المراجعة 2

### result.json
- **`scope`**: أصبح `["reactivation"]` فقط — التسجيل الأول خارج النطاق الآن [QA-KAWADER-REACTIVATE#p1:L25-L25]
- **`_sources` لحدود العمر**: محدَّثة لتشير إلى وثيقة إعادة التفعيل بدل التسجيل [QA-KAWADER-REACTIVATE#p1:L32-L32]
- **`_change_log`**: أُضيف لتوثيق الأثر

### review.md
- يتصدّر الآن **قسم إعادة التفعيل** بفروعه الثلاثة المفصَّلة
- **الفرع أ** (دراسة): وثيقة إفادة بعدم الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]
- **الفرع ب** (نواقص): استكمال المرفقات مع تنبيه أن التفاصيل مجهولة [QA-KAWADER-REACTIVATE#p1:L30-L30]
- **الفرع ج** (تواصل): لا وثيقة محددة في المصدر — إجراء مباشر [QA-KAWADER-REACTIVATE#p1:L35-L35]
- جدول المقارنة يعكس الفروع الثلاثة

### workflow.json
- **حُذفت** عقد `reg_*` السبعة
- **أُضيفت** `start_disabled_account` كنقطة دخول وحيدة
- **أُضيفت** ثلاث عقد فرعية متوازية مستقلة: `branch_a_prepare_study_doc` ، `branch_b_complete_attachments` ، `branch_c_contact_authority`
- **`reactivate_submit`** تتطلب كل فرع في `requires` — لكن `_note` يوضح أن فرعاً واحداً فقط ينفَّذ فعلياً حسب السبب
- **`apply_check_active`** تتطلب الآن `reactivate_await_result` فقط (بدل مسارين) — الربط بالنشاط محفوظ [QA-KAWADER-APPLY#p1:L31-L31]

---

## ما بقي ثابتاً بلا تغيير
| البند | القيمة | المصدر |
|-------|--------|--------|
| `registration_min_age` | 18 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `registration_max_age` | 60 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `maximum_nominations` | 5 | [QA-KAWADER-APPLY#p1:L32-L32] |
| `application_documents_listed` | false | [QA-KAWADER-APPLY#p1:L29-L29] |
| `cancellation_reason_required` | true | [QA-KAWADER-CANCEL#p1:L31-L31] |
| `unknown_inputs` (الأربعة) | null | — مجهولات محفوظة كما هي |

---

## المسارات المحلية
```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 10,
    "agent_steps": 16,
    "user_turns": 1,
    "input_tokens": 329183,
    "output_tokens": 15037,
    "total_tokens": 344220,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 11,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 329183,
      "output_tokens": 15037,
      "total_tokens": 344220
    },
    "bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 268019,
      "cache_write_input_tokens": 61149,
      "output_tokens": 15037
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 268019,
      "cache_write_input_tokens": 61149,
      "output_tokens": 15037
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 773 bytes; SHA-256 `2b9ed2e80082e9c680559d9bb88913734818273e1390c4c7b179620310eda663`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7269 bytes; SHA-256 `1ae261e51ede95861d89a45100a0bf27814cd74b597d81ff07d49db225755091`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 6879 bytes; SHA-256 `d5830545cf5043dd894a305c33e405b48ec3839775420b0c15879f464f2bb072`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1038 bytes; SHA-256 `1e894698e7fb8ec02590dbba083d30b6627203061233e34946f34e9432251b21`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 7931 bytes; SHA-256 `53f106c633230e7286ecc757301bbd34224cf8f76db54dff247c0711deb5c891`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 6815 bytes; SHA-256 `b0be98369f229d0a48fb32165ab8db4ad63c396c06bcd580101b62cc5771ca1c`.
