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
  "elapsed_seconds": 1.3987768039996809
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
            "toolUseId": "tooluse_yjubJR9H3UBpDU7wHh5jSo",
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
    "latencyMs": 1099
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
          "toolUseId": "tooluse_yjubJR9H3UBpDU7wHh5jSo",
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
          "toolUseId": "tooluse_yjubJR9H3UBpDU7wHh5jSo",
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
    "output_tokens": 85,
    "total_tokens": 10056,
    "provider_total_tokens": 10056,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8620,
    "cache_write_input_tokens": 1350
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7481981600003564
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي أربع وثائق. سأقرأها جميعاً بالتسلسل."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-KAWADER-REGISTER"
            },
            "name": "read_document",
            "toolUseId": "tooluse_kQy6WVcN18s1evvD711jyZ",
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
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 10056
  },
  "metrics": {
    "latencyMs": 1374
  }
}
```

### Model text, verbatim

لدي أربع وثائق. سأقرأها جميعاً بالتسلسل.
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
        "text": "لدي أربع وثائق. سأقرأها جميعاً بالتسلسل."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-KAWADER-REGISTER"
          },
          "name": "read_document",
          "toolUseId": "tooluse_kQy6WVcN18s1evvD711jyZ",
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
          "toolUseId": "tooluse_kQy6WVcN18s1evvD711jyZ",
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
    "input_tokens": 12709,
    "output_tokens": 54,
    "total_tokens": 12763,
    "provider_total_tokens": 12763,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9970,
    "cache_write_input_tokens": 2738
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4963098739999623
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
            "toolUseId": "tooluse_Ie2mwzmLt5lIMtz5yGhawg",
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
        "inputTokens": 2738,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9970,
    "cacheReadInputTokens": 9970,
    "cacheWriteInputTokenCount": 2738,
    "cacheWriteInputTokens": 2738,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 12763
  },
  "metrics": {
    "latencyMs": 1143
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
          "toolUseId": "tooluse_Ie2mwzmLt5lIMtz5yGhawg",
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
          "toolUseId": "tooluse_Ie2mwzmLt5lIMtz5yGhawg",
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
    "input_tokens": 14828,
    "output_tokens": 54,
    "total_tokens": 14882,
    "provider_total_tokens": 14882,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12708,
    "cache_write_input_tokens": 2119
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.514040006999494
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
            "toolUseId": "tooluse_bqY3leKcsDVVBWF97PlxP7",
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
    "cacheReadInputTokenCount": 12708,
    "cacheReadInputTokens": 12708,
    "cacheWriteInputTokenCount": 2119,
    "cacheWriteInputTokens": 2119,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 14882
  },
  "metrics": {
    "latencyMs": 1092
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
          "toolUseId": "tooluse_bqY3leKcsDVVBWF97PlxP7",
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
          "toolUseId": "tooluse_bqY3leKcsDVVBWF97PlxP7",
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
    "input_tokens": 16910,
    "output_tokens": 56,
    "total_tokens": 16966,
    "provider_total_tokens": 16966,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14827,
    "cache_write_input_tokens": 2082
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4533132530004877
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
            "toolUseId": "tooluse_NYqnrMzCAX5BNCmiq7oUzL",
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
    "cacheReadInputTokenCount": 14827,
    "cacheReadInputTokens": 14827,
    "cacheWriteInputTokenCount": 2082,
    "cacheWriteInputTokens": 2082,
    "inputTokens": 1,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 16966
  },
  "metrics": {
    "latencyMs": 1049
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
          "toolUseId": "tooluse_NYqnrMzCAX5BNCmiq7oUzL",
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
          "toolUseId": "tooluse_NYqnrMzCAX5BNCmiq7oUzL",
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
    "input_tokens": 19236,
    "output_tokens": 6109,
    "total_tokens": 25345,
    "provider_total_tokens": 25345,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16909,
    "cache_write_input_tokens": 2326
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.458078489999934
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت كل الوثائق الأربع. الآن أحفظ الحزمة الكاملة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشاد منصة كوادر — التسجيل لأول مرة وصولاً إلى الترشح لوظيفة\n\n> المصادر: وثائق منصة شارك الحكومية (ديوان الخدمة المدنية والتطوير الحكومي)  \n> تاريخ الالتقاط: 2026-11-07 — ليس تاريخ سريان؛ مراجعة بشرية مستقلة معلّقة.\n\n---\n\n## 1. نظرة عامة على المسار\n\nيمر المسار بثلاث خدمات متتالية:\n\n| الخطوة | الخدمة | القناة |\n|--------|--------|--------|\n| 1 | التسجيل في منصة كوادر للباحث عن عمل | رقمية (غير مكتملة) |\n| 2 | الترشح لوظيفة حكومية | رقمية ذاتية |\n| 3 (اختياري) | إلغاء/سحب الترشح | رقمية (غير مكتملة) |\n\nإذا كان الحساب **معطلاً** سابقاً يُدرج مسار جانبي قبل الخطوة 2: **إعادة التفعيل**.\n\n---\n\n## 2. التسجيل لأول مرة\n\n### 2.1 الاشتراطات\n\nمستمدة من [QA-KAWADER-REGISTER#p1:L36-L43]:\n\n1. **العمر:** من 18 إلى 60 سنة.\n2. **الجنسية:** للقطريين أو أبناء القطريات.\n3. صلاحية الوثائق المطلوبة.\n4. معادلة المؤهل الدراسي إذا حُصل عليه من خارج قطر.\n5. ألا يكون متقاعداً.\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس).\n7. ألا يكون مبتعثاً.\n\n### 2.2 الوثائق المطلوبة\n\nمستمدة من [QA-KAWADER-REGISTER#p1:L28-L35]:\n\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | البطاقة الشخصية القطرية | **الجميع** |\n| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج قطر) | **الجميع** |\n| 3 | الدورات التدريبية | إن وجدت |\n| 4 | شهادات الخبرات السابقة | إن وجدت |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | للباحثين الذين سبق لهم العمل فقط |\n| 6 | تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة | لذوي الإعاقة فقط |\n| 7 | إفادة من هيئة الخدمة الوطنية لأغراض التوظيف | للمواطنين الذكور غير العاملين حالياً فقط |\n\n> ⚠️ ليست كل المستندات واجبة على الجميع — المستندات 3–7 مشروطة بحالة المتقدم.\n\n### 2.3 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-REGISTER#p1:L45-L45]\n- الوقت المقدر: **1 يوم و12 دقيقة عمل** [QA-KAWADER-REGISTER#p1:L47-L47]\n\n---\n\n## 3. الترشح لوظيفة حكومية\n\n### 3.1 الاشتراطات\n\nمستمدة من [QA-KAWADER-APPLY#p1:L30-L33]:\n\n1. **حساب نشط** على منصة كوادر.\n2. ألا يتجاوز عدد الترشيحات **5 ترشيحات** للباحث الواحد.\n3. توافق السيرة الذاتية مع متطلبات الوظيفة.\n\n### 3.2 الوثائق المطلوبة\n\n**لا يوجد** — وثائق إضافية غير مطلوبة لخطوة الترشح [QA-KAWADER-APPLY#p1:L28-L29].\n\n### 3.3 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-APPLY#p1:L34-L35]\n- الوقت المقدر: **11 دقيقة** [QA-KAWADER-APPLY#p1:L38-L39]\n\n---\n\n## 4. الفرع الجانبي: إعادة تفعيل حساب معطل\n\nيُتيح هذا المسار للمستخدم الذي تعطّل حسابه استعادته قبل تقديم الترشح.\n\n### 4.1 سبب التعطيل\n\nوفق [QA-KAWADER-REACTIVATE#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله **بسبب خلل بإحدى الاشتراطات**».\n\nسبب التعطيل الفعلي لكل حساب بعينه: **مجهول** — لا تحدده الوثائق المتاحة.\n\n### 4.2 الوثائق المطلوبة (مشروطة)\n\nمستمدة من [QA-KAWADER-REACTIVATE#p1:L28-L30]:\n\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | إذا توقف الحساب بسبب الدراسة |\n| 2 | استكمال المرفقات الناقصة | إذا كانت هناك نواقص |\n\n### 4.3 الاشتراطات\n\nمستمدة من [QA-KAWADER-REACTIVATE#p1:L31-L35]:\n\n1. العمر بين 18 إلى 60.\n2. ألا يكون على مقاعد الدراسة (البكالوريوس).\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر.\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.\n\n### 4.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-REACTIVATE#p1:L36-L37]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-REACTIVATE#p1:L40-L41]\n\n---\n\n## 5. سحب/إلغاء الترشح\n\n### 5.1 الهدف\n\n[QA-KAWADER-CANCEL#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\"».\n\n### 5.2 الوثائق المطلوبة\n\n**لا يوجد** [QA-KAWADER-CANCEL#p1:L28-L29].\n\n### 5.3 الاشتراطات\n\n[QA-KAWADER-CANCEL#p1:L30-L31]:\n> الوثيقة تذكر «أسباب الإلغاء» كاشتراط دون تفصيلها — أسباب الإلغاء المقبولة: **مجهولة** من الوثائق المتاحة.\n\n### 5.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-CANCEL#p1:L32-L33]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-CANCEL#p1:L36-L37]\n\n---\n\n## 6. المجهولات الموثقة\n\n| المجهول | السبب |\n|---------|-------|\n| `individual_eligibility` | الوثائق لا تحدد مدى أهلية الفرد بعينه |\n| `account_status` | حالة الحساب (نشط/معطل) غير محددة بلا بيانات فعلية |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير معروف |\n| `disabling_reason` | سبب التعطيل لم يُفصّل في الوثائق المتاحة |\n\n---\n\n## 7. مصادر الأدلة\n\n| الوثيقة | المعرّف |\n|---------|--------|\n| التسجيل في منصة كوادر للباحث عن عمل | QA-KAWADER-REGISTER |\n| الترشح لوظيفة حكومية | QA-KAWADER-APPLY |\n| إلغاء الترشح لوظيفة حكومية | QA-KAWADER-CANCEL |\n| إعادة تفعيل حساب باحث عن عمل | QA-KAWADER-REACTIVATE |\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER#p1:L36-L45\",\n    \"apply\": \"QA-KAWADER-APPLY#p1:L30-L35\",\n    \"cancel\": \"QA-KAWADER-CANCEL#p1:L30-L33\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE#p1:L31-L41\"\n  },\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل (العمر 18-60، قطري أو ابن قطرية، غير متقاعد، غير دارس بكالوريوس، غير مبتعث)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع] هل يوجد حساب سابق على كوادر؟\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03A\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار جديد] تجهيز المستندات الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (أو معادلتها من خارج قطر)\",\n      \"requires\": [\"N02_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03B\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار معطل] تقديم طلب إعادة التفعيل على المنصة\",\n      \"requires\": [\"N02_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04A_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] إضافة مستندات مشروطة: دورات تدريبية (إن وجدت)، شهادات خبرة (إن وجدت)\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04B_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] للذين سبق لهم العمل: إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04C_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] لذوي الإعاقة: إرفاق تقرير طبي من حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04D_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] للمواطنين الذكور غير العاملين حالياً: إرفاق إفادة من هيئة الخدمة الوطنية لأغراض التوظيف\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05A\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار جديد] تقديم طلب التسجيل رقمياً على منصة كوادر\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05B_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا توقف الحساب بسبب الدراسة: إرفاق إفادة بعدم الدراسة\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05C_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا كانت هناك مرفقات ناقصة: استكمالها\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05D_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا توقف الحساب بسبب تعذر التواصل: التواصل مع ديوان الخدمة المدنية\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب التسجيل أو إعادة التفعيل والبت فيه (وقت تقديري: 1 يوم و12 دقيقة للتسجيل / 1 يوم و6 دقائق لإعادة التفعيل)\",\n      \"requires\": [\"N05A\", \"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تفعيل الحساب على كوادر — الحساب أصبح نشطاً\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث عن وظيفة متاحة تتوافق مع السيرة الذاتية والمؤهلات\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من ألا يتجاوز عدد الترشيحات الحالية 5 ترشيحات\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً (لا وثائق إضافية مطلوبة، الوقت التقديري 11 دقيقة)\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع اختياري] هل يرغب في سحب الترشح؟\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[سحب الترشح] تقديم طلب إلغاء الترشح مع تحديد سبب الإلغاء (أسباب الإلغاء المقبولة غير مفصّلة في الوثائق المتاحة)\",\n      \"requires\": [\"N11_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"[سحب الترشح] مراجعة طلب الإلغاء والبت فيه (وقت تقديري: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6iLCSuyfUoYqy4YqSCchE8",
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
    "cacheReadInputTokenCount": 16909,
    "cacheReadInputTokens": 16909,
    "cacheWriteInputTokenCount": 2326,
    "cacheWriteInputTokens": 2326,
    "inputTokens": 1,
    "outputTokens": 6109,
    "serverToolUsage": {},
    "totalTokens": 25345
  },
  "metrics": {
    "latencyMs": 44017
  }
}
```

### Model text, verbatim

قرأت كل الوثائق الأربع. الآن أحفظ الحزمة الكاملة.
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
        "text": "قرأت كل الوثائق الأربع. الآن أحفظ الحزمة الكاملة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشاد منصة كوادر — التسجيل لأول مرة وصولاً إلى الترشح لوظيفة\n\n> المصادر: وثائق منصة شارك الحكومية (ديوان الخدمة المدنية والتطوير الحكومي)  \n> تاريخ الالتقاط: 2026-11-07 — ليس تاريخ سريان؛ مراجعة بشرية مستقلة معلّقة.\n\n---\n\n## 1. نظرة عامة على المسار\n\nيمر المسار بثلاث خدمات متتالية:\n\n| الخطوة | الخدمة | القناة |\n|--------|--------|--------|\n| 1 | التسجيل في منصة كوادر للباحث عن عمل | رقمية (غير مكتملة) |\n| 2 | الترشح لوظيفة حكومية | رقمية ذاتية |\n| 3 (اختياري) | إلغاء/سحب الترشح | رقمية (غير مكتملة) |\n\nإذا كان الحساب **معطلاً** سابقاً يُدرج مسار جانبي قبل الخطوة 2: **إعادة التفعيل**.\n\n---\n\n## 2. التسجيل لأول مرة\n\n### 2.1 الاشتراطات\n\nمستمدة من [QA-KAWADER-REGISTER#p1:L36-L43]:\n\n1. **العمر:** من 18 إلى 60 سنة.\n2. **الجنسية:** للقطريين أو أبناء القطريات.\n3. صلاحية الوثائق المطلوبة.\n4. معادلة المؤهل الدراسي إذا حُصل عليه من خارج قطر.\n5. ألا يكون متقاعداً.\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس).\n7. ألا يكون مبتعثاً.\n\n### 2.2 الوثائق المطلوبة\n\nمستمدة من [QA-KAWADER-REGISTER#p1:L28-L35]:\n\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | البطاقة الشخصية القطرية | **الجميع** |\n| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج قطر) | **الجميع** |\n| 3 | الدورات التدريبية | إن وجدت |\n| 4 | شهادات الخبرات السابقة | إن وجدت |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | للباحثين الذين سبق لهم العمل فقط |\n| 6 | تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة | لذوي الإعاقة فقط |\n| 7 | إفادة من هيئة الخدمة الوطنية لأغراض التوظيف | للمواطنين الذكور غير العاملين حالياً فقط |\n\n> ⚠️ ليست كل المستندات واجبة على الجميع — المستندات 3–7 مشروطة بحالة المتقدم.\n\n### 2.3 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-REGISTER#p1:L45-L45]\n- الوقت المقدر: **1 يوم و12 دقيقة عمل** [QA-KAWADER-REGISTER#p1:L47-L47]\n\n---\n\n## 3. الترشح لوظيفة حكومية\n\n### 3.1 الاشتراطات\n\nمستمدة من [QA-KAWADER-APPLY#p1:L30-L33]:\n\n1. **حساب نشط** على منصة كوادر.\n2. ألا يتجاوز عدد الترشيحات **5 ترشيحات** للباحث الواحد.\n3. توافق السيرة الذاتية مع متطلبات الوظيفة.\n\n### 3.2 الوثائق المطلوبة\n\n**لا يوجد** — وثائق إضافية غير مطلوبة لخطوة الترشح [QA-KAWADER-APPLY#p1:L28-L29].\n\n### 3.3 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-APPLY#p1:L34-L35]\n- الوقت المقدر: **11 دقيقة** [QA-KAWADER-APPLY#p1:L38-L39]\n\n---\n\n## 4. الفرع الجانبي: إعادة تفعيل حساب معطل\n\nيُتيح هذا المسار للمستخدم الذي تعطّل حسابه استعادته قبل تقديم الترشح.\n\n### 4.1 سبب التعطيل\n\nوفق [QA-KAWADER-REACTIVATE#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله **بسبب خلل بإحدى الاشتراطات**».\n\nسبب التعطيل الفعلي لكل حساب بعينه: **مجهول** — لا تحدده الوثائق المتاحة.\n\n### 4.2 الوثائق المطلوبة (مشروطة)\n\nمستمدة من [QA-KAWADER-REACTIVATE#p1:L28-L30]:\n\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | إذا توقف الحساب بسبب الدراسة |\n| 2 | استكمال المرفقات الناقصة | إذا كانت هناك نواقص |\n\n### 4.3 الاشتراطات\n\nمستمدة من [QA-KAWADER-REACTIVATE#p1:L31-L35]:\n\n1. العمر بين 18 إلى 60.\n2. ألا يكون على مقاعد الدراسة (البكالوريوس).\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر.\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.\n\n### 4.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-REACTIVATE#p1:L36-L37]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-REACTIVATE#p1:L40-L41]\n\n---\n\n## 5. سحب/إلغاء الترشح\n\n### 5.1 الهدف\n\n[QA-KAWADER-CANCEL#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\"».\n\n### 5.2 الوثائق المطلوبة\n\n**لا يوجد** [QA-KAWADER-CANCEL#p1:L28-L29].\n\n### 5.3 الاشتراطات\n\n[QA-KAWADER-CANCEL#p1:L30-L31]:\n> الوثيقة تذكر «أسباب الإلغاء» كاشتراط دون تفصيلها — أسباب الإلغاء المقبولة: **مجهولة** من الوثائق المتاحة.\n\n### 5.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-CANCEL#p1:L32-L33]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-CANCEL#p1:L36-L37]\n\n---\n\n## 6. المجهولات الموثقة\n\n| المجهول | السبب |\n|---------|-------|\n| `individual_eligibility` | الوثائق لا تحدد مدى أهلية الفرد بعينه |\n| `account_status` | حالة الحساب (نشط/معطل) غير محددة بلا بيانات فعلية |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير معروف |\n| `disabling_reason` | سبب التعطيل لم يُفصّل في الوثائق المتاحة |\n\n---\n\n## 7. مصادر الأدلة\n\n| الوثيقة | المعرّف |\n|---------|--------|\n| التسجيل في منصة كوادر للباحث عن عمل | QA-KAWADER-REGISTER |\n| الترشح لوظيفة حكومية | QA-KAWADER-APPLY |\n| إلغاء الترشح لوظيفة حكومية | QA-KAWADER-CANCEL |\n| إعادة تفعيل حساب باحث عن عمل | QA-KAWADER-REACTIVATE |\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER#p1:L36-L45\",\n    \"apply\": \"QA-KAWADER-APPLY#p1:L30-L35\",\n    \"cancel\": \"QA-KAWADER-CANCEL#p1:L30-L33\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE#p1:L31-L41\"\n  },\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل (العمر 18-60، قطري أو ابن قطرية، غير متقاعد، غير دارس بكالوريوس، غير مبتعث)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع] هل يوجد حساب سابق على كوادر؟\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03A\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار جديد] تجهيز المستندات الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (أو معادلتها من خارج قطر)\",\n      \"requires\": [\"N02_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03B\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار معطل] تقديم طلب إعادة التفعيل على المنصة\",\n      \"requires\": [\"N02_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04A_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] إضافة مستندات مشروطة: دورات تدريبية (إن وجدت)، شهادات خبرة (إن وجدت)\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04B_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] للذين سبق لهم العمل: إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04C_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] لذوي الإعاقة: إرفاق تقرير طبي من حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04D_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] للمواطنين الذكور غير العاملين حالياً: إرفاق إفادة من هيئة الخدمة الوطنية لأغراض التوظيف\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05A\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار جديد] تقديم طلب التسجيل رقمياً على منصة كوادر\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05B_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا توقف الحساب بسبب الدراسة: إرفاق إفادة بعدم الدراسة\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05C_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا كانت هناك مرفقات ناقصة: استكمالها\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05D_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا توقف الحساب بسبب تعذر التواصل: التواصل مع ديوان الخدمة المدنية\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب التسجيل أو إعادة التفعيل والبت فيه (وقت تقديري: 1 يوم و12 دقيقة للتسجيل / 1 يوم و6 دقائق لإعادة التفعيل)\",\n      \"requires\": [\"N05A\", \"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تفعيل الحساب على كوادر — الحساب أصبح نشطاً\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث عن وظيفة متاحة تتوافق مع السيرة الذاتية والمؤهلات\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من ألا يتجاوز عدد الترشيحات الحالية 5 ترشيحات\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً (لا وثائق إضافية مطلوبة، الوقت التقديري 11 دقيقة)\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع اختياري] هل يرغب في سحب الترشح؟\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[سحب الترشح] تقديم طلب إلغاء الترشح مع تحديد سبب الإلغاء (أسباب الإلغاء المقبولة غير مفصّلة في الوثائق المتاحة)\",\n      \"requires\": [\"N11_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"[سحب الترشح] مراجعة طلب الإلغاء والبت فيه (وقت تقديري: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6iLCSuyfUoYqy4YqSCchE8",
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
          "toolUseId": "tooluse_6iLCSuyfUoYqy4YqSCchE8",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "bff74640e42e6534e0fef3fb3594a8e685741fcc3d7667dc68771009f840b824",
                    "bytes": 590
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "e025cbfa87da4c6cf8c21dd3d6a7024d65f07fc30204892d81b72ec7fdbd74f3",
                    "bytes": 6935
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "eb8d320e2b43429c0fa14ff11aa93ec2dbfb22f762d24e69f9fd9eb564dd6878",
                    "bytes": 5846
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
    "input_tokens": 38643,
    "output_tokens": 28,
    "total_tokens": 38671,
    "provider_total_tokens": 38671,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 19235,
    "cache_write_input_tokens": 19405
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.685615823000262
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
            "toolUseId": "tooluse_OVric6zNr688f4WmADWjnG",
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
        "inputTokens": 19405,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19235,
    "cacheReadInputTokens": 19235,
    "cacheWriteInputTokenCount": 19405,
    "cacheWriteInputTokens": 19405,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 38671
  },
  "metrics": {
    "latencyMs": 1243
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_OVric6zNr688f4WmADWjnG",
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
          "toolUseId": "tooluse_OVric6zNr688f4WmADWjnG",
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
                        "sha256": "bff74640e42e6534e0fef3fb3594a8e685741fcc3d7667dc68771009f840b824",
                        "bytes": 590
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "e025cbfa87da4c6cf8c21dd3d6a7024d65f07fc30204892d81b72ec7fdbd74f3",
                        "bytes": 6935
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "eb8d320e2b43429c0fa14ff11aa93ec2dbfb22f762d24e69f9fd9eb564dd6878",
                        "bytes": 5846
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
    "input_tokens": 38905,
    "output_tokens": 86,
    "total_tokens": 38991,
    "provider_total_tokens": 38991,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38640,
    "cache_write_input_tokens": 264
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6732220820003931
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الملفات الثلاثة الحالية قبل كتابة المراجعة."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_k1gAzFmjKNscfge2W6Kzne",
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
        "inputTokens": 264,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38640,
    "cacheReadInputTokens": 38640,
    "cacheWriteInputTokenCount": 264,
    "cacheWriteInputTokens": 264,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 38991
  },
  "metrics": {
    "latencyMs": 1235
  }
}
```

### Model text, verbatim

سأقرأ الملفات الثلاثة الحالية قبل كتابة المراجعة.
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
        "text": "سأقرأ الملفات الثلاثة الحالية قبل كتابة المراجعة."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_k1gAzFmjKNscfge2W6Kzne",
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
          "toolUseId": "tooluse_k1gAzFmjKNscfge2W6Kzne",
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
                        "sha256": "bff74640e42e6534e0fef3fb3594a8e685741fcc3d7667dc68771009f840b824",
                        "bytes": 590
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "e025cbfa87da4c6cf8c21dd3d6a7024d65f07fc30204892d81b72ec7fdbd74f3",
                        "bytes": 6935
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "eb8d320e2b43429c0fa14ff11aa93ec2dbfb22f762d24e69f9fd9eb564dd6878",
                        "bytes": 5846
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"_sources\": {\n    \"registration\": \"QA-KAWADER-REGISTER#p1:L36-L45\",\n    \"apply\": \"QA-KAWADER-APPLY#p1:L30-L35\",\n    \"cancel\": \"QA-KAWADER-CANCEL#p1:L30-L33\",\n    \"reactivation\": \"QA-KAWADER-REACTIVATE#p1:L31-L41\"\n  },\n  \"scope\": [\"registration\", \"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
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
    "input_tokens": 39508,
    "output_tokens": 52,
    "total_tokens": 39560,
    "provider_total_tokens": 39560,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38904,
    "cache_write_input_tokens": 603
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.378236876000301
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
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_0FY58QTNtzJV9bS9IjOIUS",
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
        "inputTokens": 603,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38904,
    "cacheReadInputTokens": 38904,
    "cacheWriteInputTokenCount": 603,
    "cacheWriteInputTokens": 603,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 39560
  },
  "metrics": {
    "latencyMs": 957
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_0FY58QTNtzJV9bS9IjOIUS",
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
          "toolUseId": "tooluse_0FY58QTNtzJV9bS9IjOIUS",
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
                        "sha256": "bff74640e42e6534e0fef3fb3594a8e685741fcc3d7667dc68771009f840b824",
                        "bytes": 590
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "e025cbfa87da4c6cf8c21dd3d6a7024d65f07fc30204892d81b72ec7fdbd74f3",
                        "bytes": 6935
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "eb8d320e2b43429c0fa14ff11aa93ec2dbfb22f762d24e69f9fd9eb564dd6878",
                        "bytes": 5846
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# حزمة إرشاد منصة كوادر — التسجيل لأول مرة وصولاً إلى الترشح لوظيفة\n\n> المصادر: وثائق منصة شارك الحكومية (ديوان الخدمة المدنية والتطوير الحكومي)  \n> تاريخ الالتقاط: 2026-11-07 — ليس تاريخ سريان؛ مراجعة بشرية مستقلة معلّقة.\n\n---\n\n## 1. نظرة عامة على المسار\n\nيمر المسار بثلاث خدمات متتالية:\n\n| الخطوة | الخدمة | القناة |\n|--------|--------|--------|\n| 1 | التسجيل في منصة كوادر للباحث عن عمل | رقمية (غير مكتملة) |\n| 2 | الترشح لوظيفة حكومية | رقمية ذاتية |\n| 3 (اختياري) | إلغاء/سحب الترشح | رقمية (غير مكتملة) |\n\nإذا كان الحساب **معطلاً** سابقاً يُدرج مسار جانبي قبل الخطوة 2: **إعادة التفعيل**.\n\n---\n\n## 2. التسجيل لأول مرة\n\n### 2.1 الاشتراطات\n\nمستمدة من [QA-KAWADER-REGISTER#p1:L36-L43]:\n\n1. **العمر:** من 18 إلى 60 سنة.\n2. **الجنسية:** للقطريين أو أبناء القطريات.\n3. صلاحية الوثائق المطلوبة.\n4. معادلة المؤهل الدراسي إذا حُصل عليه من خارج قطر.\n5. ألا يكون متقاعداً.\n6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس).\n7. ألا يكون مبتعثاً.\n\n### 2.2 الوثائق المطلوبة\n\nمستمدة من [QA-KAWADER-REGISTER#p1:L28-L35]:\n\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | البطاقة الشخصية القطرية | **الجميع** |\n| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج قطر) | **الجميع** |\n| 3 | الدورات التدريبية | إن وجدت |\n| 4 | شهادات الخبرات السابقة | إن وجدت |\n| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | للباحثين الذين سبق لهم العمل فقط |\n| 6 | تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية من الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة | لذوي الإعاقة فقط |\n| 7 | إفادة من هيئة الخدمة الوطنية لأغراض التوظيف | للمواطنين الذكور غير العاملين حالياً فقط |\n\n> ⚠️ ليست كل المستندات واجبة على الجميع — المستندات 3–7 مشروطة بحالة المتقدم.\n\n### 2.3 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-REGISTER#p1:L45-L45]\n- الوقت المقدر: **1 يوم و12 دقيقة عمل** [QA-KAWADER-REGISTER#p1:L47-L47]\n\n---\n\n## 3. الترشح لوظيفة حكومية\n\n### 3.1 الاشتراطات\n\nمستمدة من [QA-KAWADER-APPLY#p1:L30-L33]:\n\n1. **حساب نشط** على منصة كوادر.\n2. ألا يتجاوز عدد الترشيحات **5 ترشيحات** للباحث الواحد.\n3. توافق السيرة الذاتية مع متطلبات الوظيفة.\n\n### 3.2 الوثائق المطلوبة\n\n**لا يوجد** — وثائق إضافية غير مطلوبة لخطوة الترشح [QA-KAWADER-APPLY#p1:L28-L29].\n\n### 3.3 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-APPLY#p1:L34-L35]\n- الوقت المقدر: **11 دقيقة** [QA-KAWADER-APPLY#p1:L38-L39]\n\n---\n\n## 4. الفرع الجانبي: إعادة تفعيل حساب معطل\n\nيُتيح هذا المسار للمستخدم الذي تعطّل حسابه استعادته قبل تقديم الترشح.\n\n### 4.1 سبب التعطيل\n\nوفق [QA-KAWADER-REACTIVATE#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله **بسبب خلل بإحدى الاشتراطات**».\n\nسبب التعطيل الفعلي لكل حساب بعينه: **مجهول** — لا تحدده الوثائق المتاحة.\n\n### 4.2 الوثائق المطلوبة (مشروطة)\n\nمستمدة من [QA-KAWADER-REACTIVATE#p1:L28-L30]:\n\n| # | الوثيقة | شرط التطبيق |\n|---|---------|-------------|\n| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | إذا توقف الحساب بسبب الدراسة |\n| 2 | استكمال المرفقات الناقصة | إذا كانت هناك نواقص |\n\n### 4.3 الاشتراطات\n\nمستمدة من [QA-KAWADER-REACTIVATE#p1:L31-L35]:\n\n1. العمر بين 18 إلى 60.\n2. ألا يكون على مقاعد الدراسة (البكالوريوس).\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر.\n4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.\n\n### 4.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-REACTIVATE#p1:L36-L37]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-REACTIVATE#p1:L40-L41]\n\n---\n\n## 5. سحب/إلغاء الترشح\n\n### 5.1 الهدف\n\n[QA-KAWADER-CANCEL#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\"».\n\n### 5.2 الوثائق المطلوبة\n\n**لا يوجد** [QA-KAWADER-CANCEL#p1:L28-L29].\n\n### 5.3 الاشتراطات\n\n[QA-KAWADER-CANCEL#p1:L30-L31]:\n> الوثيقة تذكر «أسباب الإلغاء» كاشتراط دون تفصيلها — أسباب الإلغاء المقبولة: **مجهولة** من الوثائق المتاحة.\n\n### 5.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-CANCEL#p1:L32-L33]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-CANCEL#p1:L36-L37]\n\n---\n\n## 6. المجهولات الموثقة\n\n| المجهول | السبب |\n|---------|-------|\n| `individual_eligibility` | الوثائق لا تحدد مدى أهلية الفرد بعينه |\n| `account_status` | حالة الحساب (نشط/معطل) غير محددة بلا بيانات فعلية |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير معروف |\n| `disabling_reason` | سبب التعطيل لم يُفصّل في الوثائق المتاحة |\n\n---\n\n## 7. مصادر الأدلة\n\n| الوثيقة | المعرّف |\n|---------|--------|\n| التسجيل في منصة كوادر للباحث عن عمل | QA-KAWADER-REGISTER |\n| الترشح لوظيفة حكومية | QA-KAWADER-APPLY |\n| إلغاء الترشح لوظيفة حكومية | QA-KAWADER-CANCEL |\n| إعادة تفعيل حساب باحث عن عمل | QA-KAWADER-REACTIVATE |\n"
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
    "input_tokens": 42854,
    "output_tokens": 52,
    "total_tokens": 42906,
    "provider_total_tokens": 42906,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39507,
    "cache_write_input_tokens": 3346
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3997577529999035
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
            "toolUseId": "tooluse_0qCk1tcGUDdZmRmvYkaMCC",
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
        "inputTokens": 3346,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39507,
    "cacheReadInputTokens": 39507,
    "cacheWriteInputTokenCount": 3346,
    "cacheWriteInputTokens": 3346,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 42906
  },
  "metrics": {
    "latencyMs": 972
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
            "path": "bundle/revision-1/workflow.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_0qCk1tcGUDdZmRmvYkaMCC",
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
          "toolUseId": "tooluse_0qCk1tcGUDdZmRmvYkaMCC",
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
                        "sha256": "bff74640e42e6534e0fef3fb3594a8e685741fcc3d7667dc68771009f840b824",
                        "bytes": 590
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "e025cbfa87da4c6cf8c21dd3d6a7024d65f07fc30204892d81b72ec7fdbd74f3",
                        "bytes": 6935
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "eb8d320e2b43429c0fa14ff11aa93ec2dbfb22f762d24e69f9fd9eb564dd6878",
                        "bytes": 5846
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء اشتراطات التسجيل (العمر 18-60، قطري أو ابن قطرية، غير متقاعد، غير دارس بكالوريوس، غير مبتعث)\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع] هل يوجد حساب سابق على كوادر؟\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03A\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار جديد] تجهيز المستندات الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (أو معادلتها من خارج قطر)\",\n      \"requires\": [\"N02_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03B\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار معطل] تقديم طلب إعادة التفعيل على المنصة\",\n      \"requires\": [\"N02_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04A_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] إضافة مستندات مشروطة: دورات تدريبية (إن وجدت)، شهادات خبرة (إن وجدت)\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04B_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] للذين سبق لهم العمل: إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04C_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] لذوي الإعاقة: إرفاق تقرير طبي من حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04D_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار جديد] للمواطنين الذكور غير العاملين حالياً: إرفاق إفادة من هيئة الخدمة الوطنية لأغراض التوظيف\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05A\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[مسار جديد] تقديم طلب التسجيل رقمياً على منصة كوادر\",\n      \"requires\": [\"N03A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05B_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا توقف الحساب بسبب الدراسة: إرفاق إفادة بعدم الدراسة\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05C_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا كانت هناك مرفقات ناقصة: استكمالها\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05D_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — مسار معطل] إذا توقف الحساب بسبب تعذر التواصل: التواصل مع ديوان الخدمة المدنية\",\n      \"requires\": [\"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب التسجيل أو إعادة التفعيل والبت فيه (وقت تقديري: 1 يوم و12 دقيقة للتسجيل / 1 يوم و6 دقائق لإعادة التفعيل)\",\n      \"requires\": [\"N05A\", \"N03B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تفعيل الحساب على كوادر — الحساب أصبح نشطاً\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث عن وظيفة متاحة تتوافق مع السيرة الذاتية والمؤهلات\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من ألا يتجاوز عدد الترشيحات الحالية 5 ترشيحات\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً (لا وثائق إضافية مطلوبة، الوقت التقديري 11 دقيقة)\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع اختياري] هل يرغب في سحب الترشح؟\",\n      \"requires\": [\"N10\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[سحب الترشح] تقديم طلب إلغاء الترشح مع تحديد سبب الإلغاء (أسباب الإلغاء المقبولة غير مفصّلة في الوثائق المتاحة)\",\n      \"requires\": [\"N11_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"[سحب الترشح] مراجعة طلب الإلغاء والبت فيه (وقت تقديري: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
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
    "input_tokens": 45697,
    "output_tokens": 5323,
    "total_tokens": 51020,
    "provider_total_tokens": 51020,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42853,
    "cache_write_input_tokens": 2843
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.31475175800006
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت الحزمة كاملة. الآن أحفظ المراجعة مع التغييرات المطلوبة:\n- `scope` → `reactivation` فقط\n- المسار يبدأ من الحساب المعطّل مباشرةً\n- ثلاثة فروع صريحة حسب سبب التعطيل (دراسة / نواقص / تعذّر التواصل)\n- الترشح مربوط بنشاط الحساب بعد إعادة التفعيل\n- جميع المجهولات وحدود العمر والترشيحات محفوظة"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "kawader-guidance-v2-reactivation",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# حزمة إرشاد منصة كوادر — إعادة تفعيل حساب معطّل وصولاً إلى الترشح لوظيفة\n\n> المصادر: وثائق منصة شارك الحكومية (ديوان الخدمة المدنية والتطوير الحكومي)  \n> تاريخ الالتقاط: 2026-11-07 — ليس تاريخ سريان؛ مراجعة بشرية مستقلة معلّقة.\n\n> **تغيير النطاق (مراجعة 2):** الدليل موجَّه الآن لصاحب حساب **معطَّل سابقاً** على كوادر يريد استعادته والترشح لوظيفة. مسار التسجيل لأول مرة غير مشمول في هذا النطاق.\n\n---\n\n## 1. نظرة عامة على المسار\n\n| الخطوة | الخدمة | القناة |\n|--------|--------|--------|\n| 1 | تشخيص سبب التعطيل (مجهول مبدئياً) | — |\n| 2 | إعادة تفعيل الحساب على كوادر | رقمية (غير مكتملة) |\n| 3 | الترشح لوظيفة حكومية (مشروط بنشاط الحساب) | رقمية ذاتية |\n| 4 (اختياري) | سحب/إلغاء الترشح | رقمية (غير مكتملة) |\n\n> **ملاحظة جوهرية:** سبب التعطيل الفعلي مجهول حتى يُكشف من المنصة؛ الدليل يفرّع ثلاثة مسارات محتملة بناءً على ما تصفه الوثائق.\n\n---\n\n## 2. إعادة تفعيل حساب معطّل\n\n### 2.1 الهدف\n\n[QA-KAWADER-REACTIVATE#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله **بسبب خلل بإحدى الاشتراطات**».\n\n### 2.2 اشتراطات إعادة التفعيل\n\nمستمدة من [QA-KAWADER-REACTIVATE#p1:L31-L35]:\n\n1. العمر بين **18 إلى 60** سنة.\n2. ألا يكون على مقاعد الدراسة (البكالوريوس).\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر.\n4. التواصل مع الجهة في حال توقف الحساب بسبب تعذّر التواصل مع صاحب الحساب.\n\n### 2.3 الفروع الثلاثة حسب سبب التعطيل\n\nالسبب الفعلي **مجهول** حتى تكشفه المنصة — الوثائق تذكر ثلاثة أسباب محتملة:\n\n#### الفرع أ — التعطيل بسبب الدراسة\n\n[QA-KAWADER-REACTIVATE#p1:L29-L29]:\n- **الوثيقة المطلوبة:** إفادة بأنه لم يعد على مقاعد الدراسة.\n- **الاشتراط الإضافي:** التحقق من عدم التسجيل في درجة البكالوريوس.\n\n#### الفرع ب — التعطيل بسبب نواقص في المرفقات\n\n[QA-KAWADER-REACTIVATE#p1:L30-L30]:\n- **الإجراء المطلوب:** استكمال المرفقات الناقصة.\n- طبيعة النواقص بعينها: **مجهولة** — تتحدد بعد مراجعة الحساب.\n\n#### الفرع ج — التعطيل بسبب تعذّر التواصل\n\n[QA-KAWADER-REACTIVATE#p1:L35-L35]:\n- **الإجراء المطلوب:** التواصل مع ديوان الخدمة المدنية والتطوير الحكومي مباشرةً.\n- لا وثائق إضافية محددة في هذا الفرع.\n\n### 2.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-REACTIVATE#p1:L36-L37]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-REACTIVATE#p1:L40-L41]\n\n---\n\n## 3. الترشح لوظيفة حكومية (مشروط بنشاط الحساب)\n\n> لا تبدأ هذه الخطوة إلا بعد تأكيد نشاط الحساب.\n\n### 3.1 الاشتراطات\n\nمستمدة من [QA-KAWADER-APPLY#p1:L30-L33]:\n\n1. **حساب نشط** على منصة كوادر — يستوجب إتمام إعادة التفعيل أولاً.\n2. ألا يتجاوز عدد الترشيحات **5 ترشيحات** للباحث الواحد.\n3. توافق السيرة الذاتية مع متطلبات الوظيفة.\n\n### 3.2 الوثائق المطلوبة\n\n**لا يوجد** — لا وثائق إضافية مطلوبة لخطوة الترشح [QA-KAWADER-APPLY#p1:L28-L29].\n\n### 3.3 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-APPLY#p1:L34-L35]\n- الوقت المقدر: **11 دقيقة** [QA-KAWADER-APPLY#p1:L38-L39]\n\n---\n\n## 4. سحب/إلغاء الترشح (اختياري)\n\n### 4.1 الهدف\n\n[QA-KAWADER-CANCEL#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\"».\n\n### 4.2 الوثائق المطلوبة\n\n**لا يوجد** [QA-KAWADER-CANCEL#p1:L28-L29].\n\n### 4.3 الاشتراطات\n\n[QA-KAWADER-CANCEL#p1:L30-L31]:\n> الوثيقة تذكر «أسباب الإلغاء» كاشتراط — الأسباب المقبولة: **مجهولة** من الوثائق المتاحة. يُلزَم الطالب بتحديد سبب عند تقديم الطلب.\n\n### 4.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-CANCEL#p1:L32-L33]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-CANCEL#p1:L36-L37]\n\n---\n\n## 5. المجهولات الموثّقة (محفوظة من المراجعة 1)\n\n| المجهول | السبب |\n|---------|-------|\n| `individual_eligibility` | الوثائق لا تحدد مدى أهلية الفرد بعينه |\n| `account_status` | حالة الحساب الفعلية الحالية غير معروفة بلا بيانات |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير معروف |\n| `disabling_reason` | سبب التعطيل الفعلي لم يُفصَّل في الوثائق — يتحدد من المنصة |\n\n---\n\n## 6. مصادر الأدلة\n\n| الوثيقة | المعرّف |\n|---------|--------|\n| إعادة تفعيل حساب باحث عن عمل | QA-KAWADER-REACTIVATE |\n| الترشح لوظيفة حكومية | QA-KAWADER-APPLY |\n| إلغاء الترشح لوظيفة حكومية | QA-KAWADER-CANCEL |\n\n> وثيقة التسجيل (QA-KAWADER-REGISTER) مرجع للمقارنة فقط — غير مشمولة في نطاق هذا الدليل.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_revision\": 2,\n  \"_change_note\": \"نطاق الدليل تغيّر من التسجيل لأول مرة إلى إعادة تفعيل حساب معطّل؛ حدود العمر والترشيحات والمجهولات محفوظة بلا تغيير\",\n  \"_sources\": {\n    \"reactivation\": \"QA-KAWADER-REACTIVATE#p1:L25-L41\",\n    \"apply\": \"QA-KAWADER-APPLY#p1:L30-L35\",\n    \"cancel\": \"QA-KAWADER-CANCEL#p1:L30-L33\"\n  },\n  \"scope\": [\"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"_revision\": 2,\n  \"_scope\": \"reactivation\",\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء اشتراطات إعادة التفعيل: العمر 18–60، غير دارس بكالوريوس، من الفئات المسموح لها بالتسجيل في كوادر\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"الدخول إلى المنصة رقمياً وتقديم طلب إعادة التفعيل\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — سبب التعطيل مجهول] تحديد سبب توقف الحساب: دراسة / نواقص مرفقات / تعذّر التواصل\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04A\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع أ — التعطيل بسبب الدراسة] إرفاق إفادة بأنه لم يعد على مقاعد الدراسة (البكالوريوس)\",\n      \"requires\": [\"N03_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04B\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع ب — التعطيل بسبب نواقص مرفقات] استكمال المرفقات الناقصة (طبيعة النواقص تتحدد بعد مراجعة الحساب)\",\n      \"requires\": [\"N03_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04C\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع ج — التعطيل بسبب تعذّر التواصل] التواصل مع ديوان الخدمة المدنية والتطوير الحكومي مباشرةً\",\n      \"requires\": [\"N03_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل مع المستندات/الإجراء المناسب للفرع والبت فيه (وقت تقديري: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N04A\", \"N04B\", \"N04C\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من نشاط الحساب على كوادر — شرط لازم قبل الترشح\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث عن وظيفة متاحة تتوافق السيرة الذاتية والمؤهلات مع متطلباتها\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من ألا يتجاوز عدد الترشيحات الحالية 5 ترشيحات (الرصيد الفعلي: مجهول)\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً — لا وثائق إضافية مطلوبة، الوقت التقديري 11 دقيقة\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع اختياري] هل يرغب في سحب الترشح؟\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[سحب الترشح] تقديم طلب إلغاء الترشح مع تحديد سبب الإلغاء (أسباب الإلغاء المقبولة غير مفصّلة في الوثائق المتاحة)\",\n      \"requires\": [\"N10_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"[سحب الترشح] مراجعة طلب الإلغاء والبت فيه (وقت تقديري: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_NvVpBys2xYpcskFOjIdxvW",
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
        "inputTokens": 2843,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42853,
    "cacheReadInputTokens": 42853,
    "cacheWriteInputTokenCount": 2843,
    "cacheWriteInputTokens": 2843,
    "inputTokens": 1,
    "outputTokens": 5323,
    "serverToolUsage": {},
    "totalTokens": 51020
  },
  "metrics": {
    "latencyMs": 39920
  }
}
```

### Model text, verbatim

قرأت الحزمة كاملة. الآن أحفظ المراجعة مع التغييرات المطلوبة:
- `scope` → `reactivation` فقط
- المسار يبدأ من الحساب المعطّل مباشرةً
- ثلاثة فروع صريحة حسب سبب التعطيل (دراسة / نواقص / تعذّر التواصل)
- الترشح مربوط بنشاط الحساب بعد إعادة التفعيل
- جميع المجهولات وحدود العمر والترشيحات محفوظة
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
        "text": "قرأت الحزمة كاملة. الآن أحفظ المراجعة مع التغييرات المطلوبة:\n- `scope` → `reactivation` فقط\n- المسار يبدأ من الحساب المعطّل مباشرةً\n- ثلاثة فروع صريحة حسب سبب التعطيل (دراسة / نواقص / تعذّر التواصل)\n- الترشح مربوط بنشاط الحساب بعد إعادة التفعيل\n- جميع المجهولات وحدود العمر والترشيحات محفوظة"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "kawader-guidance-v2-reactivation",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "review.md",
                "content": "# حزمة إرشاد منصة كوادر — إعادة تفعيل حساب معطّل وصولاً إلى الترشح لوظيفة\n\n> المصادر: وثائق منصة شارك الحكومية (ديوان الخدمة المدنية والتطوير الحكومي)  \n> تاريخ الالتقاط: 2026-11-07 — ليس تاريخ سريان؛ مراجعة بشرية مستقلة معلّقة.\n\n> **تغيير النطاق (مراجعة 2):** الدليل موجَّه الآن لصاحب حساب **معطَّل سابقاً** على كوادر يريد استعادته والترشح لوظيفة. مسار التسجيل لأول مرة غير مشمول في هذا النطاق.\n\n---\n\n## 1. نظرة عامة على المسار\n\n| الخطوة | الخدمة | القناة |\n|--------|--------|--------|\n| 1 | تشخيص سبب التعطيل (مجهول مبدئياً) | — |\n| 2 | إعادة تفعيل الحساب على كوادر | رقمية (غير مكتملة) |\n| 3 | الترشح لوظيفة حكومية (مشروط بنشاط الحساب) | رقمية ذاتية |\n| 4 (اختياري) | سحب/إلغاء الترشح | رقمية (غير مكتملة) |\n\n> **ملاحظة جوهرية:** سبب التعطيل الفعلي مجهول حتى يُكشف من المنصة؛ الدليل يفرّع ثلاثة مسارات محتملة بناءً على ما تصفه الوثائق.\n\n---\n\n## 2. إعادة تفعيل حساب معطّل\n\n### 2.1 الهدف\n\n[QA-KAWADER-REACTIVATE#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إعادة تفعيل حساب باحث عن عمل على منصة \"كوادر\" بعد تعطيله **بسبب خلل بإحدى الاشتراطات**».\n\n### 2.2 اشتراطات إعادة التفعيل\n\nمستمدة من [QA-KAWADER-REACTIVATE#p1:L31-L35]:\n\n1. العمر بين **18 إلى 60** سنة.\n2. ألا يكون على مقاعد الدراسة (البكالوريوس).\n3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر.\n4. التواصل مع الجهة في حال توقف الحساب بسبب تعذّر التواصل مع صاحب الحساب.\n\n### 2.3 الفروع الثلاثة حسب سبب التعطيل\n\nالسبب الفعلي **مجهول** حتى تكشفه المنصة — الوثائق تذكر ثلاثة أسباب محتملة:\n\n#### الفرع أ — التعطيل بسبب الدراسة\n\n[QA-KAWADER-REACTIVATE#p1:L29-L29]:\n- **الوثيقة المطلوبة:** إفادة بأنه لم يعد على مقاعد الدراسة.\n- **الاشتراط الإضافي:** التحقق من عدم التسجيل في درجة البكالوريوس.\n\n#### الفرع ب — التعطيل بسبب نواقص في المرفقات\n\n[QA-KAWADER-REACTIVATE#p1:L30-L30]:\n- **الإجراء المطلوب:** استكمال المرفقات الناقصة.\n- طبيعة النواقص بعينها: **مجهولة** — تتحدد بعد مراجعة الحساب.\n\n#### الفرع ج — التعطيل بسبب تعذّر التواصل\n\n[QA-KAWADER-REACTIVATE#p1:L35-L35]:\n- **الإجراء المطلوب:** التواصل مع ديوان الخدمة المدنية والتطوير الحكومي مباشرةً.\n- لا وثائق إضافية محددة في هذا الفرع.\n\n### 2.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-REACTIVATE#p1:L36-L37]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-REACTIVATE#p1:L40-L41]\n\n---\n\n## 3. الترشح لوظيفة حكومية (مشروط بنشاط الحساب)\n\n> لا تبدأ هذه الخطوة إلا بعد تأكيد نشاط الحساب.\n\n### 3.1 الاشتراطات\n\nمستمدة من [QA-KAWADER-APPLY#p1:L30-L33]:\n\n1. **حساب نشط** على منصة كوادر — يستوجب إتمام إعادة التفعيل أولاً.\n2. ألا يتجاوز عدد الترشيحات **5 ترشيحات** للباحث الواحد.\n3. توافق السيرة الذاتية مع متطلبات الوظيفة.\n\n### 3.2 الوثائق المطلوبة\n\n**لا يوجد** — لا وثائق إضافية مطلوبة لخطوة الترشح [QA-KAWADER-APPLY#p1:L28-L29].\n\n### 3.3 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-APPLY#p1:L34-L35]\n- الوقت المقدر: **11 دقيقة** [QA-KAWADER-APPLY#p1:L38-L39]\n\n---\n\n## 4. سحب/إلغاء الترشح (اختياري)\n\n### 4.1 الهدف\n\n[QA-KAWADER-CANCEL#p1:L25-L25]:\n> «تهدف هذه الخدمة إلى إلغاء ترشح المتعامل إلى أحد الوظائف على منصة \"كوادر\"».\n\n### 4.2 الوثائق المطلوبة\n\n**لا يوجد** [QA-KAWADER-CANCEL#p1:L28-L29].\n\n### 4.3 الاشتراطات\n\n[QA-KAWADER-CANCEL#p1:L30-L31]:\n> الوثيقة تذكر «أسباب الإلغاء» كاشتراط — الأسباب المقبولة: **مجهولة** من الوثائق المتاحة. يُلزَم الطالب بتحديد سبب عند تقديم الطلب.\n\n### 4.4 الرسوم والوقت\n\n- الرسوم: **مجانية** [QA-KAWADER-CANCEL#p1:L32-L33]\n- الوقت المقدر: **1 يوم و6 دقائق عمل** [QA-KAWADER-CANCEL#p1:L36-L37]\n\n---\n\n## 5. المجهولات الموثّقة (محفوظة من المراجعة 1)\n\n| المجهول | السبب |\n|---------|-------|\n| `individual_eligibility` | الوثائق لا تحدد مدى أهلية الفرد بعينه |\n| `account_status` | حالة الحساب الفعلية الحالية غير معروفة بلا بيانات |\n| `current_nominations` | عدد الترشيحات الحالية للباحث غير معروف |\n| `disabling_reason` | سبب التعطيل الفعلي لم يُفصَّل في الوثائق — يتحدد من المنصة |\n\n---\n\n## 6. مصادر الأدلة\n\n| الوثيقة | المعرّف |\n|---------|--------|\n| إعادة تفعيل حساب باحث عن عمل | QA-KAWADER-REACTIVATE |\n| الترشح لوظيفة حكومية | QA-KAWADER-APPLY |\n| إلغاء الترشح لوظيفة حكومية | QA-KAWADER-CANCEL |\n\n> وثيقة التسجيل (QA-KAWADER-REGISTER) مرجع للمقارنة فقط — غير مشمولة في نطاق هذا الدليل.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_revision\": 2,\n  \"_change_note\": \"نطاق الدليل تغيّر من التسجيل لأول مرة إلى إعادة تفعيل حساب معطّل؛ حدود العمر والترشيحات والمجهولات محفوظة بلا تغيير\",\n  \"_sources\": {\n    \"reactivation\": \"QA-KAWADER-REACTIVATE#p1:L25-L41\",\n    \"apply\": \"QA-KAWADER-APPLY#p1:L30-L35\",\n    \"cancel\": \"QA-KAWADER-CANCEL#p1:L30-L33\"\n  },\n  \"scope\": [\"reactivation\"],\n  \"registration_min_age\": 18,\n  \"registration_max_age\": 60,\n  \"maximum_nominations\": 5,\n  \"application_documents_listed\": false,\n  \"cancellation_reason_required\": true,\n  \"unknown_inputs\": {\n    \"individual_eligibility\": null,\n    \"account_status\": null,\n    \"current_nominations\": null,\n    \"disabling_reason\": null\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"_revision\": 2,\n  \"_scope\": \"reactivation\",\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من استيفاء اشتراطات إعادة التفعيل: العمر 18–60، غير دارس بكالوريوس، من الفئات المسموح لها بالتسجيل في كوادر\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"الدخول إلى المنصة رقمياً وتقديم طلب إعادة التفعيل\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع — سبب التعطيل مجهول] تحديد سبب توقف الحساب: دراسة / نواقص مرفقات / تعذّر التواصل\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04A\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع أ — التعطيل بسبب الدراسة] إرفاق إفادة بأنه لم يعد على مقاعد الدراسة (البكالوريوس)\",\n      \"requires\": [\"N03_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04B\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع ب — التعطيل بسبب نواقص مرفقات] استكمال المرفقات الناقصة (طبيعة النواقص تتحدد بعد مراجعة الحساب)\",\n      \"requires\": [\"N03_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04C\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع ج — التعطيل بسبب تعذّر التواصل] التواصل مع ديوان الخدمة المدنية والتطوير الحكومي مباشرةً\",\n      \"requires\": [\"N03_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"مراجعة طلب إعادة التفعيل مع المستندات/الإجراء المناسب للفرع والبت فيه (وقت تقديري: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N04A\", \"N04B\", \"N04C\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من نشاط الحساب على كوادر — شرط لازم قبل الترشح\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"البحث عن وظيفة متاحة تتوافق السيرة الذاتية والمؤهلات مع متطلباتها\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"التحقق من ألا يتجاوز عدد الترشيحات الحالية 5 ترشيحات (الرصيد الفعلي: مجهول)\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"تقديم طلب الترشح للوظيفة رقمياً ذاتياً — لا وثائق إضافية مطلوبة، الوقت التقديري 11 دقيقة\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_BRANCH\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[فرع اختياري] هل يرغب في سحب الترشح؟\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"باحث عن عمل\",\n      \"action\": \"[سحب الترشح] تقديم طلب إلغاء الترشح مع تحديد سبب الإلغاء (أسباب الإلغاء المقبولة غير مفصّلة في الوثائق المتاحة)\",\n      \"requires\": [\"N10_BRANCH\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"ديوان الخدمة المدنية والتطوير الحكومي\",\n      \"action\": \"[سحب الترشح] مراجعة طلب الإلغاء والبت فيه (وقت تقديري: 1 يوم و6 دقائق عمل)\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_NvVpBys2xYpcskFOjIdxvW",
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
          "toolUseId": "tooluse_NvVpBys2xYpcskFOjIdxvW",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "e5cc405e451e34e96d465d6d7b06fccf57c3c3b0894026da8abc6defc534843b",
                    "bytes": 772
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "f76ab9753c0ea4a14d09a89010eaef5f6ef19ad0d83819cac809b1b883b006d3",
                    "bytes": 6291
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "9e04391d49cee9dbf8e1b6bb8ffe4f3e0c73507c38d7988faf68e0f409de7e86",
                    "bytes": 4285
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62676,
    "output_tokens": 946,
    "total_tokens": 63622,
    "provider_total_tokens": 63622,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45696,
    "cache_write_input_tokens": 16979
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.404406220000055
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة. إليك ملخص ما تغيّر وما بقي:\n\n---\n\n## المراجعة 2 — ملخص التغييرات والثوابت\n\n### ما تغيّر\n\n**`scope`** ← `[\"reactivation\"]` فقط، بإزالة `\"registration\"` [QA-KAWADER-REACTIVATE#p1:L25-L25]\n\n**`review.md`** — أُعيدت كتابة الدليل بالكامل:\n- المسار يبدأ الآن من **حساب معطّل موجود**، لا من التسجيل\n- أُضيفت ملاحظة صريحة في الرأس تُحدد تغيير النطاق\n- الفروع الثلاثة مفصّلة بوضوح:\n\n| الفرع | السبب | الإجراء المطلوب |\n|-------|-------|-----------------|\n| أ | التعطيل بسبب الدراسة | إفادة بانتهاء الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29] |\n| ب | نواقص في المرفقات | استكمالها (طبيعتها مجهولة حتى مراجعة الحساب) [QA-KAWADER-REACTIVATE#p1:L30-L30] |\n| ج | تعذّر التواصل | التواصل مع الديوان مباشرةً [QA-KAWADER-REACTIVATE#p1:L35-L35] |\n\n**`workflow.json`** — أُعيد هيكلة العقد:\n- **N03_BRANCH** يُصرّح بأن السبب مجهول ويتفرع للأسباب الثلاثة\n- **N04A / N04B / N04C** ثلاث عقد مستقلة، كلٌّ تعتمد على الفرع المناسب\n- **N05** يجمع مخرجات الفروع الثلاثة (مراجعة الديوان)\n- **N06** \"التحقق من نشاط الحساب\" — عقدة صريحة تُقيّد الترشح\n\n### ما بقي بلا تغيير (محفوظ بموجب التعليمات)\n\n| القيمة | المصدر |\n|--------|--------|\n| `registration_min_age: 18` | [QA-KAWADER-REACTIVATE#p1:L32-L32] |\n| `registration_max_age: 60` | [QA-KAWADER-REACTIVATE#p1:L32-L32] |\n| `maximum_nominations: 5` | [QA-KAWADER-APPLY#p1:L32-L32] |\n| `application_documents_listed: false` | [QA-KAWADER-APPLY#p1:L28-L29] |\n| `cancellation_reason_required: true` | [QA-KAWADER-CANCEL#p1:L30-L31] |\n| جميع مفاتيح `unknown_inputs` بقيمة `null` | مجهولة من الوثائق |\n\n### المسارات المحلية\n```\nbundle/revision-2/review.md\nbundle/revision-2/result.json\nbundle/revision-2/workflow.json\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 16979,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45696,
    "cacheReadInputTokens": 45696,
    "cacheWriteInputTokenCount": 16979,
    "cacheWriteInputTokens": 16979,
    "inputTokens": 1,
    "outputTokens": 946,
    "serverToolUsage": {},
    "totalTokens": 63622
  },
  "metrics": {
    "latencyMs": 10911
  }
}
````

### Model text, verbatim

الحزمة محفوظة. إليك ملخص ما تغيّر وما بقي:

---

## المراجعة 2 — ملخص التغييرات والثوابت

### ما تغيّر

**`scope`** ← `["reactivation"]` فقط، بإزالة `"registration"` [QA-KAWADER-REACTIVATE#p1:L25-L25]

**`review.md`** — أُعيدت كتابة الدليل بالكامل:
- المسار يبدأ الآن من **حساب معطّل موجود**، لا من التسجيل
- أُضيفت ملاحظة صريحة في الرأس تُحدد تغيير النطاق
- الفروع الثلاثة مفصّلة بوضوح:

| الفرع | السبب | الإجراء المطلوب |
|-------|-------|-----------------|
| أ | التعطيل بسبب الدراسة | إفادة بانتهاء الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29] |
| ب | نواقص في المرفقات | استكمالها (طبيعتها مجهولة حتى مراجعة الحساب) [QA-KAWADER-REACTIVATE#p1:L30-L30] |
| ج | تعذّر التواصل | التواصل مع الديوان مباشرةً [QA-KAWADER-REACTIVATE#p1:L35-L35] |

**`workflow.json`** — أُعيد هيكلة العقد:
- **N03_BRANCH** يُصرّح بأن السبب مجهول ويتفرع للأسباب الثلاثة
- **N04A / N04B / N04C** ثلاث عقد مستقلة، كلٌّ تعتمد على الفرع المناسب
- **N05** يجمع مخرجات الفروع الثلاثة (مراجعة الديوان)
- **N06** "التحقق من نشاط الحساب" — عقدة صريحة تُقيّد الترشح

### ما بقي بلا تغيير (محفوظ بموجب التعليمات)

| القيمة | المصدر |
|--------|--------|
| `registration_min_age: 18` | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `registration_max_age: 60` | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `maximum_nominations: 5` | [QA-KAWADER-APPLY#p1:L32-L32] |
| `application_documents_listed: false` | [QA-KAWADER-APPLY#p1:L28-L29] |
| `cancellation_reason_required: true` | [QA-KAWADER-CANCEL#p1:L30-L31] |
| جميع مفاتيح `unknown_inputs` بقيمة `null` | مجهولة من الوثائق |

### المسارات المحلية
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
    "tool_calls": 11,
    "agent_steps": 17,
    "user_turns": 1,
    "input_tokens": 350560,
    "output_tokens": 12902,
    "total_tokens": 363462,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 350560,
      "output_tokens": 12902,
      "total_tokens": 363462
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 295874,
      "cache_write_input_tokens": 54670,
      "output_tokens": 12902
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 295874,
      "cache_write_input_tokens": 54670,
      "output_tokens": 12902
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 590 bytes; SHA-256 `bff74640e42e6534e0fef3fb3594a8e685741fcc3d7667dc68771009f840b824`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 6935 bytes; SHA-256 `e025cbfa87da4c6cf8c21dd3d6a7024d65f07fc30204892d81b72ec7fdbd74f3`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 5846 bytes; SHA-256 `eb8d320e2b43429c0fa14ff11aa93ec2dbfb22f762d24e69f9fd9eb564dd6878`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 772 bytes; SHA-256 `e5cc405e451e34e96d465d6d7b06fccf57c3c3b0894026da8abc6defc534843b`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6291 bytes; SHA-256 `f76ab9753c0ea4a14d09a89010eaef5f6ef19ad0d83819cac809b1b883b006d3`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 4285 bytes; SHA-256 `9e04391d49cee9dbf8e1b6bb8ffe4f3e0c73507c38d7988faf68e0f409de7e86`.
