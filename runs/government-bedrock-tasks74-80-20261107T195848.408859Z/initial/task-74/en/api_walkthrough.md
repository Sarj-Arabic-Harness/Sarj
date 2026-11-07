# Exact Bedrock Converse walkthrough — GOV-TA-AE-014-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-014-ar",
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
    "conditions_sha256": "8cbe822787a3f31b3bdd968dba90b0f4374ca8764791889ecdf7090a4a20adc8",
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

Converse does not report a served model ID. The requested model/profile is recorded; it is not presented as a returned identifier. Earlier messages are resubmitted within each session. Cache markers affect storage, not task instructions. No human correctness grade is supplied.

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
        "text": "راجع دراسة الحالة (1) للشركة (و) في دليل تحديد الدخل الخاضع للضريبة: أعد مذكرة مراجعة للحسابات المنشورة وتبويب النفقات وربط التعديلات بالوقائع والأحكام. لا تفترض صحة كل رقم أو عبارة لمجرد ورودها في المثال؛ أبق الأصل كما هو وميز أي تصحيح استدلالي عن البيانات المطبوعة وما يحتاج تحققاً. احفظ review.md وresult.json: year، currency، revenue_aed، expenses_aed، accounting_income_aed، total_addbacks_aed، taxable_income_aed، corporate_tax_aed، expenses_review مصفوفة لتغطية بنود الحالة مع amount_aed وadjustment_aed وreason_ar وcitation، وdata_issues مصفوفة لأي التباس في بيانات المصدر. أعد الحساب من المجاميع المنشورة مع توضيح حدود اتساق التفاصيل. لا تستبدل المثال ببيانات شركة أخرى. احفظ الملفات المطلوبة معاً في حزمة كاملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشرح بالعربية وأسماء الملفات والحقول عقد مخرجات. لا يوجد تقديم حكومي فعلي. year وبقية المبالغ أعداد، وcurrency رمز العملة ISO4217."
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
    "input_tokens": 8610,
    "output_tokens": 28,
    "total_tokens": 8638,
    "provider_total_tokens": 8638,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7565,
    "cache_write_input_tokens": 1042
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6997202960001232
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
            "toolUseId": "tooluse_jUuWisOpHdDqeNNmXsYfAt",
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
        "inputTokens": 1042,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7565,
    "cacheReadInputTokens": 7565,
    "cacheWriteInputTokenCount": 1042,
    "cacheWriteInputTokens": 1042,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8638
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
          "toolUseId": "tooluse_jUuWisOpHdDqeNNmXsYfAt",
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
          "toolUseId": "tooluse_jUuWisOpHdDqeNNmXsYfAt",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-INCOME-GUIDE",
                    "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                    "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                    "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 102,
                    "page_line_counts": [
                      3,
                      38,
                      38,
                      37,
                      31,
                      27,
                      29,
                      27,
                      29,
                      28,
                      30,
                      35,
                      34,
                      7,
                      36,
                      37,
                      35,
                      30,
                      10,
                      30,
                      31,
                      29,
                      34,
                      29,
                      29,
                      29,
                      30,
                      34,
                      28,
                      30,
                      28,
                      36,
                      28,
                      31,
                      29,
                      32,
                      31,
                      30,
                      33,
                      28,
                      31,
                      31,
                      29,
                      28,
                      32,
                      31,
                      35,
                      5,
                      31,
                      33,
                      32,
                      29,
                      28,
                      29,
                      28,
                      29,
                      28,
                      3,
                      27,
                      32,
                      30,
                      29,
                      34,
                      31,
                      35,
                      26,
                      32,
                      32,
                      33,
                      36,
                      8,
                      33,
                      30,
                      31,
                      33,
                      24,
                      13,
                      34,
                      38,
                      31,
                      20,
                      34,
                      32,
                      28,
                      29,
                      29,
                      5,
                      25,
                      34,
                      29,
                      28,
                      29,
                      31,
                      37,
                      27,
                      28,
                      31,
                      33,
                      33,
                      29,
                      31,
                      4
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
    "input_tokens": 9071,
    "output_tokens": 102,
    "total_tokens": 9173,
    "provider_total_tokens": 9173,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8607,
    "cache_write_input_tokens": 463
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.11552314499977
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
              "query": "دراسة الحالة 1 الشركة و",
              "document_id": "AE-INCOME-GUIDE",
              "limit": 10
            },
            "name": "search_documents",
            "toolUseId": "tooluse_jQbEXRPP2s0jOSTeqkputu",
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
        "inputTokens": 463,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8607,
    "cacheReadInputTokens": 8607,
    "cacheWriteInputTokenCount": 463,
    "cacheWriteInputTokens": 463,
    "inputTokens": 1,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 9173
  },
  "metrics": {
    "latencyMs": 1258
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
            "query": "دراسة الحالة 1 الشركة و",
            "document_id": "AE-INCOME-GUIDE",
            "limit": 10
          },
          "name": "search_documents",
          "toolUseId": "tooluse_jQbEXRPP2s0jOSTeqkputu",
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
          "toolUseId": "tooluse_jQbEXRPP2s0jOSTeqkputu",
          "content": [
            {
              "json": {
                "query": "دراسة الحالة 1 الشركة و",
                "normalized_terms": [
                  "دراسة",
                  "الحالة",
                  "1",
                  "الشركة",
                  "و"
                ],
                "offset": 0,
                "total_matches": 11,
                "next_offset": 10,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 49,
                    "total_lines": 31,
                    "start_line": 1,
                    "end_line": 8,
                    "next_line": 9,
                    "lines": [
                      {
                        "line": 1,
                        "text": ".5دراسة الحالة ( :)1النفقات القابلة للخصم والنفقات غير القابلة للخصم"
                      },
                      {
                        "line": 2,
                        "text": "تشمل دراسة الحالة هذه التعديالت التي يتعين إجراؤها على الدخل المحاسبي عند تحديد الدخل الخاضع للضريبة ألغراض"
                      },
                      {
                        "line": 3,
                        "text": "ضريبة الشركات والتي تتعلق بالنفقات القابلة للخصم والنفقات غير القابلة للخصم (الفقرة (د) من البند ( )2من المادة"
                      },
                      {
                        "line": 4,
                        "text": "( )20من قانون ضريبة الشركات) .يتناول القسم ( 6دراسة الحالة ( ))2التعديالت المتعلقة بقواعد قيود خصم الفائدة."
                      },
                      {
                        "line": 5,
                        "text": "5.1الحقائق"
                      },
                      {
                        "line": 6,
                        "text": "الشركة (و) هي شركة تأسست في الدولة ومقيمة ضريبيا ً فيها ،وتعمل الشركة في قطاع الرعاية الصحية .تأسست الشركة"
                      },
                      {
                        "line": 7,
                        "text": "في  1يناير  ،2024وتقوم بإعداد القوائم المالية وفقا ً ألساس االستحقاق المحاسبي وتعتمد السنة الميالدية كفترتها الضريبية."
                      },
                      {
                        "line": 8,
                        "text": "لدى الشركة (و) شركة تابعة مملوكة لها بالكامل هي الشركة (ف) (شركة تأسست في الدولة ومقيمة ضريبيا ً فيها) .تعد"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 59,
                    "total_lines": 27,
                    "start_line": 1,
                    "end_line": 8,
                    "next_line": 9,
                    "lines": [
                      {
                        "line": 1,
                        "text": ".6دراسة الحالة ( :)2نفقات الفائدة"
                      },
                      {
                        "line": 2,
                        "text": "تشمل دراسة الحالة هذه التعديالت التي يتعين إجراؤها على الدخل المحاسبي عند تحديد الدخل الخاضع للضريبة ألغراض"
                      },
                      {
                        "line": 3,
                        "text": "ضريبة الشركات والتي تتعلق بالنفقات القابلة للخصم والنفقات غير القابلة للخصم (الفقرة (د) من البند ( )2من المادة"
                      },
                      {
                        "line": 4,
                        "text": "( )20من قانون ضريبة الشركات) .كما تشمل إمكانية تطبيق القواعد العامة والخاصة لقيود خصم الفائدة (أي نفقات الفائدة"
                      },
                      {
                        "line": 5,
                        "text": "القابلة للخصم ونفقات الفائدة غير القابلة للخصم ومعاملة نفقات الفائدة الصافية غير المسموح بخصمها /غير المستخدمة)."
                      },
                      {
                        "line": 6,
                        "text": "6.1الحقائق"
                      },
                      {
                        "line": 7,
                        "text": "الشركة (ز) هي شركة تأسست في الدولة ومقيمة ضريبيا ً فيها ،وتعمل في تجارة المعدات اإللكترونية في الدولة .تقوم الشركة"
                      },
                      {
                        "line": 8,
                        "text": "بإعداد القوائم المالية وفقا ً ألساس االستحقاق المحاسبي وتستخدم السنة الميالدية كفترتها الضريبية."
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 67,
                    "total_lines": 32,
                    "start_line": 1,
                    "end_line": 8,
                    "next_line": 9,
                    "lines": [
                      {
                        "line": 1,
                        "text": ".7دراسة الحالة ( :)3تسهيالت الخسارة الضريبية"
                      },
                      {
                        "line": 2,
                        "text": "تتناول دراسة الحالة هذه التعديالت التي يتعيّن إجراؤها على الدخل المحاسبي عند تحديد الدخل الخاضع للضريبة"
                      },
                      {
                        "line": 3,
                        "text": "ألغراض ضريبة الشركات فيما يتعلق بتسهيالت الخسارة الضريبية ومعاملة الخسارة الضريبية غير المستخدمة بموجب"
                      },
                      {
                        "line": 4,
                        "text": "المادة ( )37كما وردت في الفقرة (و) من البند ( )2من المادة (.)20"
                      },
                      {
                        "line": 5,
                        "text": "راجع القسم  9لالطالع على دراسة الحالة ( )5حول تطبيق األحكام المتعلقة بنقل الخسارة الضريبية والقيود المفروضة"
                      },
                      {
                        "line": 6,
                        "text": "على الخسارة الضريبية ال ُمر ّحلة."
                      },
                      {
                        "line": 7,
                        "text": "7.1الحقائق"
                      },
                      {
                        "line": 8,
                        "text": "الشركة (ك) هي شركة تأسست في الدولة ومقيمة ضريبيا ً فيها .تعمل الشركة في مجال تصنيع وبيع المالبس في الدولة."
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 67,
                    "total_lines": 32,
                    "start_line": 5,
                    "end_line": 12,
                    "next_line": 13,
                    "lines": [
                      {
                        "line": 5,
                        "text": "راجع القسم  9لالطالع على دراسة الحالة ( )5حول تطبيق األحكام المتعلقة بنقل الخسارة الضريبية والقيود المفروضة"
                      },
                      {
                        "line": 6,
                        "text": "على الخسارة الضريبية ال ُمر ّحلة."
                      },
                      {
                        "line": 7,
                        "text": "7.1الحقائق"
                      },
                      {
                        "line": 8,
                        "text": "الشركة (ك) هي شركة تأسست في الدولة ومقيمة ضريبيا ً فيها .تعمل الشركة في مجال تصنيع وبيع المالبس في الدولة."
                      },
                      {
                        "line": 9,
                        "text": "تقوم الشركة (ك) بإعداد قوائمها المالية وفقا ً ألساس االستحقاق المحاسبي وتعتمد السنة الميالدية كفترتها الضريبية .وفيما"
                      },
                      {
                        "line": 10,
                        "text": "يأتي الحقائق ذات الصلة:"
                      },
                      {
                        "line": 11,
                        "text": "لدى الشركة (ك) فرع في الدولة (ل) يقوم بتصنيع وبيع المنتجات في الدولة (ل) .وفقا ً للقوانين الضريبية المحلية                    •"
                      },
                      {
                        "line": 12,
                        "text": "للدولة (ل) ،يُعامل الفرع كمنشأة دائمة للشركة (ك) في الدولة (ل) وتخضع تلك العمليات للضريبة بنسبة  %10في"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 72,
                    "total_lines": 33,
                    "start_line": 1,
                    "end_line": 8,
                    "next_line": 9,
                    "lines": [
                      {
                        "line": 1,
                        "text": ".8دراسة الحالة ( :)4نفقات الفائدة وتسهيالت الخسارة الضريبية"
                      },
                      {
                        "line": 2,
                        "text": "تتناول دراسة الحالة هذه التعديالت التي يتعّين إجراؤها على الدخل المحاسبي عند تحديد الدخل الخاضع للضريبة"
                      },
                      {
                        "line": 3,
                        "text": "ألغراض ضريبة الشركات في حالة وجود كل من نفقات الفائدة الصافية والخسائر الضريبية غير المستخدمة أو ال ُمرحلة."
                      },
                      {
                        "line": 4,
                        "text": "8.1الحقائق"
                      },
                      {
                        "line": 5,
                        "text": "الشركة (ن) هي شركة تأسست في الدولة ومقيمة ضريبيا ً فيها .تعمل الشركة في قطاع الضيافة في الدولة .وتقوم بإعداد"
                      },
                      {
                        "line": 6,
                        "text": "قوائمها المالية وفقا ً ألساس االستحقاق المحاسبي وتعتمد السنة الميالدية كفترتها الضريبية."
                      },
                      {
                        "line": 7,
                        "text": "نستعرض فيما يأتي جزءا ً من القوائم المالية المستقلة للشركة (ن) للسنتين الميالديتين  2025و( 2026المبالغ بالدرهم):"
                      },
                      {
                        "line": 8,
                        "text": "المبلغ                   المبلغ"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 82,
                    "total_lines": 34,
                    "start_line": 5,
                    "end_line": 12,
                    "next_line": 13,
                    "lines": [
                      {
                        "line": 5,
                        "text": "إال في حاالت استثنائية وبعد الحصول على موافقة الهيئة171."
                      },
                      {
                        "line": 6,
                        "text": "تتناول دراسة الحالة هذه آلية تحديد الدخل الخاضع للضريبة وضريبة الشركات المستحقة الدفع في الحاالت التي يستخدم"
                      },
                      {
                        "line": 7,
                        "text": "فيها الخاضع للضريبة األساس النقدي المحاسبي."
                      },
                      {
                        "line": 8,
                        "text": "10.1الحقائق"
                      },
                      {
                        "line": 9,
                        "text": "الشركة (ت) هي شركة تأسست في الدولة ومقيمة ضريبيا ً فيها ،تقوم الشركة (ت) بإدارة وكالة سفر .تقوم الشركة بإعداد"
                      },
                      {
                        "line": 10,
                        "text": "حساباتها واالحتفاظ بها وفقا ً لألساس النقدي المحاسبي ،وتعتمد السنة الميالدية كفترتها الضريبية .اختارت الشركة عدم"
                      },
                      {
                        "line": 11,
                        "text": "تطبيق تسهيالت األعمال الصغيرة المتاحة بموجب قانون ضريبة الشركات172."
                      },
                      {
                        "line": 12,
                        "text": "نستعرض فيما يأتي جزءا ً من حسابات الشركة (ت) للسنة الميالدية ( 2025المبالغ بالدرهم وتشير إلى إيصاالت ومدفوعات"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 88,
                    "total_lines": 25,
                    "start_line": 1,
                    "end_line": 8,
                    "next_line": 9,
                    "lines": [
                      {
                        "line": 1,
                        "text": ".11دراسة الحالة ( 7أ) :المكاسب والخسائر غير ال ُمحققة والدخل ال ُمعفى"
                      },
                      {
                        "line": 2,
                        "text": "تتناول دراسة الحالة هذه التعديالت التي يتعيّن إجراؤها على الدخل ال ُمحاسبي عند تحديد الدخل الخاضع للضريبة"
                      },
                      {
                        "line": 3,
                        "text": "ألغراض ضريبة الشركات ف بما يأتي:"
                      },
                      {
                        "line": 4,
                        "text": "المكاسب أو الخسائر غير ال ُمحققة (الفقرة (أ) من البند ( )2من المادة ( )20من قانون ضريبة الشركات).                             •"
                      },
                      {
                        "line": 5,
                        "text": "والدخل ال ُمعفى والنفقات ذات الصلة (الفقرة (ب) من البند ( )2من المادة ( )20من قانون ضريبة الشركات).                               •"
                      },
                      {
                        "line": 6,
                        "text": "11.1الحقائق"
                      },
                      {
                        "line": 7,
                        "text": "الشركة (أ) هي شركة تأسست في الدولة ومقيمة ضريبيا ً فيها .تعمل الشركة (أ) في تصنيع المنتجات الصيدالنية وبيعها في"
                      },
                      {
                        "line": 8,
                        "text": "الدولة .تقوم الشركة بإعداد قوائمها المالية وفقا ً للمعايير الدولية إلعداد التقارير المالية باستخدام أساس االستحقاق المحاسبي،"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 93,
                    "total_lines": 31,
                    "start_line": 1,
                    "end_line": 8,
                    "next_line": 9,
                    "lines": [
                      {
                        "line": 1,
                        "text": ".12دراسة الحالة ( 7ب) :المنشأة الدائمة األجنبية"
                      },
                      {
                        "line": 2,
                        "text": "تتناول دراسة الحالة هذه التعديالت التي يتعيّن إجراؤها على الدخل المحاسبي للدخل ال ُمعفى فيما يتعلق بالمنشآت الدائمة"
                      },
                      {
                        "line": 3,
                        "text": "األجنبية ،بما في ذلك النفقات المتكبدة في تحقيق هذا الدخل ال ُمعفى."
                      },
                      {
                        "line": 4,
                        "text": "تستند هذه الدراسة إلى ما تمت مناقشته في القسم  .11ولكن يتم في هذا القسم مناقشة جوانب إضافية تتعلق بالمنشأة الدائمة"
                      },
                      {
                        "line": 5,
                        "text": "األجنبية فقط."
                      },
                      {
                        "line": 6,
                        "text": "12.1الحقائق"
                      },
                      {
                        "line": 7,
                        "text": "باإلضافة إلى الحقائق الواردة في القسم ( 11دراسة الحالة ( 7أ)):"
                      },
                      {
                        "line": 8,
                        "text": "لدى الشركة (أ) فرع (الفرع (هـ)) في الدولة (هـ) لتصنيع منتجات صيدالنية وبيعها في الدولة (هـ).            •"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 93,
                    "total_lines": 31,
                    "start_line": 5,
                    "end_line": 12,
                    "next_line": 13,
                    "lines": [
                      {
                        "line": 5,
                        "text": "األجنبية فقط."
                      },
                      {
                        "line": 6,
                        "text": "12.1الحقائق"
                      },
                      {
                        "line": 7,
                        "text": "باإلضافة إلى الحقائق الواردة في القسم ( 11دراسة الحالة ( 7أ)):"
                      },
                      {
                        "line": 8,
                        "text": "لدى الشركة (أ) فرع (الفرع (هـ)) في الدولة (هـ) لتصنيع منتجات صيدالنية وبيعها في الدولة (هـ).            •"
                      },
                      {
                        "line": 9,
                        "text": "يُعد الفرع (هـ) منشأة دائمة للشركة (أ) في الدولة (هـ) بموجب القوانين الضريبية المحلية للدولة (هـ).        •"
                      },
                      {
                        "line": 10,
                        "text": "تبلغ نسبة ضريبة الشركات في الدولة (هـ) .%10            •"
                      },
                      {
                        "line": 11,
                        "text": "لم يتم تكبد أي خسائر في الفرع (هـ) إلى اآلن (أي حتى الفترة الضريبية .)2025              •"
                      },
                      {
                        "line": 12,
                        "text": "ال توجد اتفاقية تجنب ازدواج ضريبي بين دولة اإلمارات والدولة (هـ).            •"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-INCOME-GUIDE",
                      "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                      "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                      "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 102,
                      "page_line_counts": [
                        3,
                        38,
                        38,
                        37,
                        31,
                        27,
                        29,
                        27,
                        29,
                        28,
                        30,
                        35,
                        34,
                        7,
                        36,
                        37,
                        35,
                        30,
                        10,
                        30,
                        31,
                        29,
                        34,
                        29,
                        29,
                        29,
                        30,
                        34,
                        28,
                        30,
                        28,
                        36,
                        28,
                        31,
                        29,
                        32,
                        31,
                        30,
                        33,
                        28,
                        31,
                        31,
                        29,
                        28,
                        32,
                        31,
                        35,
                        5,
                        31,
                        33,
                        32,
                        29,
                        28,
                        29,
                        28,
                        29,
                        28,
                        3,
                        27,
                        32,
                        30,
                        29,
                        34,
                        31,
                        35,
                        26,
                        32,
                        32,
                        33,
                        36,
                        8,
                        33,
                        30,
                        31,
                        33,
                        24,
                        13,
                        34,
                        38,
                        31,
                        20,
                        34,
                        32,
                        28,
                        29,
                        29,
                        5,
                        25,
                        34,
                        29,
                        28,
                        29,
                        31,
                        37,
                        27,
                        28,
                        31,
                        33,
                        33,
                        29,
                        31,
                        4
                      ]
                    },
                    "page": 97,
                    "total_lines": 31,
                    "start_line": 1,
                    "end_line": 8,
                    "next_line": 9,
                    "lines": [
                      {
                        "line": 1,
                        "text": "تعديل مثال سابق :عدم قيام الشركة (أ) باختيار إعفاء المنشأة الدائمة األجنبية"
                      },
                      {
                        "line": 2,
                        "text": "يستند هذا المثال إلى الحقائق الواردة في القسمين  11و( 12أي دراسة الحالة ( 7أ) و( 7ب)) ،ويوضّح الفرق في"
                      },
                      {
                        "line": 3,
                        "text": "معاملة ضريبة الشركات في حال عدم قيام الشركة (أ) باختيار إعفاء المنشأة الدائمة األجنبية."
                      },
                      {
                        "line": 4,
                        "text": "في حال لم تختر الشركة (أ) المطالبة بإعفاء المنشأة الدائمة األجنبية ،سوف يتعين عليها عند تحديد دخلها الخاضع"
                      },
                      {
                        "line": 5,
                        "text": "للضريبة ألغراض ضريبة الشركات تضمين كافة الدخل والنفقات المرتبطة المتعلقة بمنشأتها الدائمة األجنبية ،أي الفرع"
                      },
                      {
                        "line": 6,
                        "text": "(هـ) في هذه الحالة .بنا ًء عليه ،سيتعيّن إجراء التعديالت اإلضافية اآلتية (مقارنة بالحاالت التي يتم فيها اختيار إعفاء"
                      },
                      {
                        "line": 7,
                        "text": "المنشأة الدائمة األجنبية):"
                      },
                      {
                        "line": 8,
                        "text": "يتم أخذ دخل ونفقات الفرع (هـ) في االعتبار بما في ذلك الخسارة غير المحققة الناشئة فيما يتعلق بالمخزون البالغة        •"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                      "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20124,
    "output_tokens": 155,
    "total_tokens": 20279,
    "provider_total_tokens": 20279,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9070,
    "cache_write_input_tokens": 11053
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7196327700003167
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الدراسة موجودة في الصفحة 49. الآن أقرأ الصفحة كاملة للحصول على الحقائق."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "AE-INCOME-GUIDE",
              "page": 49,
              "start_line": 1,
              "max_lines": 31
            },
            "name": "read_document",
            "toolUseId": "tooluse_oloyPlRhw8ezr9OITpHQFu",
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
        "inputTokens": 11053,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9070,
    "cacheReadInputTokens": 9070,
    "cacheWriteInputTokenCount": 11053,
    "cacheWriteInputTokens": 11053,
    "inputTokens": 1,
    "outputTokens": 155,
    "serverToolUsage": {},
    "totalTokens": 20279
  },
  "metrics": {
    "latencyMs": 1851
  }
}
```

### Model text, verbatim

الدراسة موجودة في الصفحة 49. الآن أقرأ الصفحة كاملة للحصول على الحقائق.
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
        "text": "الدراسة موجودة في الصفحة 49. الآن أقرأ الصفحة كاملة للحصول على الحقائق."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "AE-INCOME-GUIDE",
            "page": 49,
            "start_line": 1,
            "max_lines": 31
          },
          "name": "read_document",
          "toolUseId": "tooluse_oloyPlRhw8ezr9OITpHQFu",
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
          "toolUseId": "tooluse_oloyPlRhw8ezr9OITpHQFu",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 49,
                "total_lines": 31,
                "start_line": 1,
                "end_line": 31,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".5دراسة الحالة ( :)1النفقات القابلة للخصم والنفقات غير القابلة للخصم"
                  },
                  {
                    "line": 2,
                    "text": "تشمل دراسة الحالة هذه التعديالت التي يتعين إجراؤها على الدخل المحاسبي عند تحديد الدخل الخاضع للضريبة ألغراض"
                  },
                  {
                    "line": 3,
                    "text": "ضريبة الشركات والتي تتعلق بالنفقات القابلة للخصم والنفقات غير القابلة للخصم (الفقرة (د) من البند ( )2من المادة"
                  },
                  {
                    "line": 4,
                    "text": "( )20من قانون ضريبة الشركات) .يتناول القسم ( 6دراسة الحالة ( ))2التعديالت المتعلقة بقواعد قيود خصم الفائدة."
                  },
                  {
                    "line": 5,
                    "text": "5.1الحقائق"
                  },
                  {
                    "line": 6,
                    "text": "الشركة (و) هي شركة تأسست في الدولة ومقيمة ضريبيا ً فيها ،وتعمل الشركة في قطاع الرعاية الصحية .تأسست الشركة"
                  },
                  {
                    "line": 7,
                    "text": "في  1يناير  ،2024وتقوم بإعداد القوائم المالية وفقا ً ألساس االستحقاق المحاسبي وتعتمد السنة الميالدية كفترتها الضريبية."
                  },
                  {
                    "line": 8,
                    "text": "لدى الشركة (و) شركة تابعة مملوكة لها بالكامل هي الشركة (ف) (شركة تأسست في الدولة ومقيمة ضريبيا ً فيها) .تعد"
                  },
                  {
                    "line": 9,
                    "text": "الشركة (ف) الذراع الخيرية للشركة (و) .والشركة (ف) هي جهة نفع عام مؤهلة ومعفاة ألغراض ضريبة الشركات118."
                  },
                  {
                    "line": 10,
                    "text": "ُ"
                  },
                  {
                    "line": 11,
                    "text": "اآلنسة (ك) هي إحدى كبار الموظفين الرئيسيين في الشركة (و) وتعمل أيضا ً بمنصب المدير اإلداري للشركة (ف) .تظهر"
                  },
                  {
                    "line": 12,
                    "text": "سجالت الموظفين لدى الشركة (و) (أي سجالت الدوام) أن اآلنسة (ك) تقضي ما يقارب  %70من وقتها في العمل لصالح"
                  },
                  {
                    "line": 13,
                    "text": "أعمال الشركة (و) (بما في ذلك إعداد استراتيجيات التسويق وتنسيق عالقات العمالء) ،وتقضي نسبة الوقت المتبقية البالغة"
                  },
                  {
                    "line": 14,
                    "text": "%30على األنشطة الخيرية للشركة (ف) (تنظيم فعاليات مجتمعية ومشاريع خدمية) .اآلنسة (ك) هي موظفة لدى الشركة"
                  },
                  {
                    "line": 15,
                    "text": "(و) التي تتحمل تكلفة راتبها بالكامل."
                  },
                  {
                    "line": 16,
                    "text": "نستعرض فيما يأتي جزءاً من القوائم المالية المستقلة للشركة (و) للسنة الميالدية ( 2024المبالغ بالدرهم):"
                  },
                  {
                    "line": 17,
                    "text": "اإلجمالي الكلي      اإلجمالي الفرعي                                                            األرقام ذات الصلة"
                  },
                  {
                    "line": 18,
                    "text": "70,000,000                                                              اإليرادات من المبيعات"
                  },
                  {
                    "line": 19,
                    "text": "70,000,000                                                                إجمالي اإليرادات (أ)"
                  },
                  {
                    "line": 20,
                    "text": "النفقات:      مطروحا ً منها"
                  },
                  {
                    "line": 21,
                    "text": "()23,000,000                                                                   تكلفة السلع المباعة"
                  },
                  {
                    "line": 22,
                    "text": "الرواتب واألجور والمكافآت (بما في ذلك بدل السكن"
                  },
                  {
                    "line": 23,
                    "text": "والتأمين الصحي للموظفين وأسرهم وبدل السفر جواً"
                  },
                  {
                    "line": 24,
                    "text": "للموظفين وأسرهم ،وغير ذلك):"
                  },
                  {
                    "line": 25,
                    "text": "()10,500,00                                                  • للموظفين"
                  },
                  {
                    "line": 26,
                    "text": "()5,000,000           • ألعضاء مجلس اإلدارة (الذين يكونون مساهمين)"
                  },
                  {
                    "line": 27,
                    "text": "()17,500,000           ()2,000,000        • تكلفة الموظفين العاملين بشكل مشترك في كلتا"
                  },
                  {
                    "line": 28,
                    "text": "الشركتين"
                  },
                  {
                    "line": 29,
                    "text": "()500,000                  -                        استحقاقات الموظفين (مقابل العمل عن بُعد)"
                  },
                  {
                    "line": 30,
                    "text": "118المادة ( )9من قانون ضريبة الشركات."
                  },
                  {
                    "line": 31,
                    "text": "48                                                        دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 22488,
    "output_tokens": 108,
    "total_tokens": 22596,
    "provider_total_tokens": 22596,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20123,
    "cache_write_input_tokens": 2364
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6362663810000413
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
              "document_id": "AE-INCOME-GUIDE",
              "page": 50,
              "max_lines": 33,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_Mvz1074DmKTQNS7beUfCnb",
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
        "inputTokens": 2364,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20123,
    "cacheReadInputTokens": 20123,
    "cacheWriteInputTokenCount": 2364,
    "cacheWriteInputTokens": 2364,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 22596
  },
  "metrics": {
    "latencyMs": 1348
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
            "document_id": "AE-INCOME-GUIDE",
            "page": 50,
            "max_lines": 33,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_Mvz1074DmKTQNS7beUfCnb",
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
          "toolUseId": "tooluse_Mvz1074DmKTQNS7beUfCnb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 50,
                "total_lines": 33,
                "start_line": 1,
                "end_line": 33,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "()500,000               الضرائب المحلية (الضريبة العقارية وضريبة خدمات"
                  },
                  {
                    "line": 2,
                    "text": "البلدية)"
                  },
                  {
                    "line": 3,
                    "text": "مشتريات أخرى:"
                  },
                  {
                    "line": 4,
                    "text": "()900,000        • رخصة برمجيات (حق االستخدام لسنة واحدة)"
                  },
                  {
                    "line": 5,
                    "text": "()700,000   • معدات طبية منخفضة التكلفة وبكمية كبيرة (عمرها"
                  },
                  {
                    "line": 6,
                    "text": "سنتان)"
                  },
                  {
                    "line": 7,
                    "text": "()2,300,000     ()700,000                            • مشتريات للشركة التابعة"
                  },
                  {
                    "line": 8,
                    "text": "نفقات سفر الموظفين:"
                  },
                  {
                    "line": 9,
                    "text": "()50,000                                     • خالل أيام العمل"
                  },
                  {
                    "line": 10,
                    "text": "()70,000    ()20,000                                  • خالل أيام العطالت"
                  },
                  {
                    "line": 11,
                    "text": "نفقات الترفيه:"
                  },
                  {
                    "line": 12,
                    "text": "()900,000                                   • ترفيه (الموظفين)"
                  },
                  {
                    "line": 13,
                    "text": "()500,000                             • ترفيه (شركاء األعمال)"
                  },
                  {
                    "line": 14,
                    "text": "()1,600,000     ()200,000                        • ترفيه (أفراد أسر المساهمين)"
                  },
                  {
                    "line": 15,
                    "text": "التبرعات والهدايا:"
                  },
                  {
                    "line": 16,
                    "text": "()500,000                               • جهات نفع عام مؤهلة"
                  },
                  {
                    "line": 17,
                    "text": "()1,200,000     ()700,000                                    • أشخاص آخرين"
                  },
                  {
                    "line": 18,
                    "text": "الغرامات /العقوبات المالية والتعويضات:"
                  },
                  {
                    "line": 19,
                    "text": "()20,000                         • مخالفات السرعة – للموظفين"
                  },
                  {
                    "line": 20,
                    "text": "()600,000                              • اإلخالل بعقود العمالء"
                  },
                  {
                    "line": 21,
                    "text": "()900,000                                  • تعويضات العمالء"
                  },
                  {
                    "line": 22,
                    "text": "()1,920,000     ()400,000   • أتعاب مهنية (مقابل الدفاع في الدعاوى القضائية"
                  },
                  {
                    "line": 23,
                    "text": "المرفوعة من قبل العمالء)"
                  },
                  {
                    "line": 24,
                    "text": "()2,000,000         -           رشوة مدفوعة لموظف أحد العمالء إلبرام عقد جديد"
                  },
                  {
                    "line": 25,
                    "text": "()900,000       -                اإليجار (مدفوع لمساهم مقابل مساحات مكتبية)"
                  },
                  {
                    "line": 26,
                    "text": "()150,000               ضريبة المدخالت (القيمة المضافة) غير القابلة لالسترداد"
                  },
                  {
                    "line": 27,
                    "text": "(* )3,000,000                               اشتراكات في صندوق معاشات خاص*"
                  },
                  {
                    "line": 28,
                    "text": "()500,000                     نفقات ما قبل التأسيس (متكبدة من قبل المساهمين)"
                  },
                  {
                    "line": 29,
                    "text": "()500,000                                           مخصص للديون المعدومة"
                  },
                  {
                    "line": 30,
                    "text": "()600,000                                  مخصص للضمانات ال ُمقدمة للعمالء"
                  },
                  {
                    "line": 31,
                    "text": "()1,000,000                                   مخصص للغرامات والعقوبات المالية"
                  },
                  {
                    "line": 32,
                    "text": "()57,240,000                                                  إجمالي النفقات (ب)"
                  },
                  {
                    "line": 33,
                    "text": "49                                        دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 24300,
    "output_tokens": 108,
    "total_tokens": 24408,
    "provider_total_tokens": 24408,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22487,
    "cache_write_input_tokens": 1812
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.272944200999973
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
              "document_id": "AE-INCOME-GUIDE",
              "max_lines": 32,
              "page": 51,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_yAvmxfJC8ZMbwJtPVdt9km",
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
        "inputTokens": 1812,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22487,
    "cacheReadInputTokens": 22487,
    "cacheWriteInputTokenCount": 1812,
    "cacheWriteInputTokens": 1812,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 24408
  },
  "metrics": {
    "latencyMs": 1290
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
            "document_id": "AE-INCOME-GUIDE",
            "max_lines": 32,
            "page": 51,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_yAvmxfJC8ZMbwJtPVdt9km",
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
          "toolUseId": "tooluse_yAvmxfJC8ZMbwJtPVdt9km",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 51,
                "total_lines": 32,
                "start_line": 1,
                "end_line": 32,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "12,760,000                                                 الدخل المحاسبي ((أ) – (ب))"
                  },
                  {
                    "line": 2,
                    "text": "*يتبقى مبلغ  1,000,000درهم غير مدفوع خالل السنة الميالدية  2024من أصل مبلغ  3,000,000درهم كاشتراكات"
                  },
                  {
                    "line": 3,
                    "text": "في صندوق المعاشات الخاص."
                  },
                  {
                    "line": 4,
                    "text": "5.2تحديد الدخل الخاضع للضريبة وحساب ضريبة الشركات المستحقة الدفع"
                  },
                  {
                    "line": 5,
                    "text": "يكون حساب الشركة (و) للدخل الخاضع للضريبة وضريبة الشركات المستحقة الدفع للسنة الميالدية  2024باإلضافة إلى"
                  },
                  {
                    "line": 6,
                    "text": "التعديالت ذات الصلة والفقرات التوضيحية (المبالغ بالدرهم) على النحو اآلتي:"
                  },
                  {
                    "line": 7,
                    "text": "الفقرة        المبلغ                                                       التعديل التعديالت ذات الصلة"
                  },
                  {
                    "line": 8,
                    "text": "التوضيحية"
                  },
                  {
                    "line": 9,
                    "text": "12,760,000                                                           الدخل المحاسبي"
                  },
                  {
                    "line": 10,
                    "text": "النفقات غير المسموح بخصمها بموجب المادة (119:)28                   +"
                  },
                  {
                    "line": 11,
                    "text": "5.3.3        700,000       غير متكبدة ألغراض األعمال :مشتريات نيابة عن الشركة التابعة             •"
                  },
                  {
                    "line": 12,
                    "text": "(لم تُرد)"
                  },
                  {
                    "line": 13,
                    "text": "5.3.4        600,000                                        نفقات متكبدة ألكثر من غرض             •"
                  },
                  {
                    "line": 14,
                    "text": "5.3.3        200,000                                     نفقات ترفيه أفراد أسر المساهمين          •"
                  },
                  {
                    "line": 15,
                    "text": "النفقات غير المسموح بخصمها بموجب المادة (120:)32                   +"
                  },
                  {
                    "line": 16,
                    "text": "5.3.5        250,000                               %50من نفقات الترفيه لشركاء األعمال             •"
                  },
                  {
                    "line": 17,
                    "text": "النفقات غير المسموح بخصمها بموجب المادة (121:)33                   +"
                  },
                  {
                    "line": 18,
                    "text": "5.3.6        700,000                التبرعات والهدايا لألشخاص بخالف جهات النفع العام المؤهلة"
                  },
                  {
                    "line": 19,
                    "text": "5.3.7        20,000                            الغرامات والعقوبات المالية المتعلقة بالسرعة        •"
                  },
                  {
                    "line": 20,
                    "text": "5.3.8       2,000,000            رشوة استمالة مدفوعة لموظف أحد العمالء إلبرام عقد جديد            •"
                  },
                  {
                    "line": 21,
                    "text": "نفقات أخرى غير مسموح بخصمها                •       +"
                  },
                  {
                    "line": 22,
                    "text": "5.3.11       1,000,000                         اشتراكات غير مدفوعة لصندوق المعاشات الخاص"
                  },
                  {
                    "line": 23,
                    "text": "5.3.13       1,000,000      مخصص للغرامات والعقوبات المالية (فيما يتعلق بالهيئة التنظيمية          •"
                  },
                  {
                    "line": 24,
                    "text": "لقطاع الرعاية الصحية)"
                  },
                  {
                    "line": 25,
                    "text": "19,230,000                                              الدخل الخاضع للضريبة           •"
                  },
                  {
                    "line": 26,
                    "text": "0                                                  %0حتى  375,000درهم"
                  },
                  {
                    "line": 27,
                    "text": "1,696,950                                         %9لما يُجاوز  375,000درهم"
                  },
                  {
                    "line": 28,
                    "text": "1,696,950                                         ضريبة الشركات المستحقة الدفع"
                  },
                  {
                    "line": 29,
                    "text": "119المادة ( )28من قانون ضريبة الشركات."
                  },
                  {
                    "line": 30,
                    "text": "120البند ( )1من المادة ( )32من قانون ضريبة الشركات."
                  },
                  {
                    "line": 31,
                    "text": "121المادة ( )33من قانون ضريبة الشركات."
                  },
                  {
                    "line": 32,
                    "text": "50                                                   دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 26337,
    "output_tokens": 108,
    "total_tokens": 26445,
    "provider_total_tokens": 26445,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24299,
    "cache_write_input_tokens": 2037
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.21070085700012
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
              "document_id": "AE-INCOME-GUIDE",
              "max_lines": 29,
              "page": 52,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_japj3VIPjVBgNNxwW8zHwK",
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
        "inputTokens": 2037,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24299,
    "cacheReadInputTokens": 24299,
    "cacheWriteInputTokenCount": 2037,
    "cacheWriteInputTokens": 2037,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 26445
  },
  "metrics": {
    "latencyMs": 1224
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
            "document_id": "AE-INCOME-GUIDE",
            "max_lines": 29,
            "page": 52,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_japj3VIPjVBgNNxwW8zHwK",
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
          "toolUseId": "tooluse_japj3VIPjVBgNNxwW8zHwK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 52,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.3الفقرات التوضيحية"
                  },
                  {
                    "line": 2,
                    "text": "5.3.1النفقات المتكبدة كليا ً وحصريا ً ألغراض األعمال"
                  },
                  {
                    "line": 3,
                    "text": "كما ذُكر في القسم  ،4.5.1تكون النفقات التي يتم تكبدها بشكل كلي وحصري ألغراض أعمال الخاضع للضريبة (والتي ال"
                  },
                  {
                    "line": 4,
                    "text": "تكون نفقات رأسمالية في طبيعتها) قابلة للخصم ألغراض ضريبة الشركات122."
                  },
                  {
                    "line": 5,
                    "text": "(أ) الرواتب والمكافآت المدفوعة ألعضاء مجلس اإلدارة الذين يكونون مساهمين:"
                  },
                  {
                    "line": 6,
                    "text": "يعمل المساهمان السيد (أ) والسيد (ب) كمديرين تنفيذيين للشركة (و) ويُباشران العمليات اليومية للشركة ،وقد قاما بتوقيع"
                  },
                  {
                    "line": 7,
                    "text": "عقد عمل مع الشركة (و) .يعد ك ٌل من الراتب واألجر المتغير لهذين المديرين المساهمين متوافقا ً مع المعايير السائدة في"
                  },
                  {
                    "line": 8,
                    "text": "القطاع .وتمثل المبالغ المدفوعة مقابالً للخدمات التي قدمها السيد (أ) والسيد (ب) إلى الشركة (و) بصفتهما مديرين تنفيذيين"
                  },
                  {
                    "line": 9,
                    "text": "وليس كمساهمين."
                  },
                  {
                    "line": 10,
                    "text": "وعليه ،ستُعتبر المبالغ المدفوعة للمديرين التنفيذيين كموظفين متكبدة كليا ً وحصريا ً ألعمال الشركة (و) ،وبالتالي تُعتبر نفقات"
                  },
                  {
                    "line": 11,
                    "text": "قابلة للخصم ،أي عند تحديد الدخل الخاضع للضريبة ال يلزم إجراء أي تعديل على الدخل المحاسبي فيما يتعلق بمبلغ"
                  },
                  {
                    "line": 12,
                    "text": "5,000,000درهم المدفوع للمديرين .يُفترض لغرض المثال أن المبلغ المدفوع إلى المديرين المساهمين قد ت ّم وفقا ً لمبدأ"
                  },
                  {
                    "line": 13,
                    "text": "السعر المحايد."
                  },
                  {
                    "line": 14,
                    "text": "(ب) استحقاقات الموظفين (مقابل العمل عن بعد):"
                  },
                  {
                    "line": 15,
                    "text": "توظف الشركة (و) بعض المهنيين الذين يُطلب منهم العمل حصريا ً عن بُعد .توافق الشركة (و) على سداد التكلفة المتزايدة"
                  },
                  {
                    "line": 16,
                    "text": "المرتبطة بهؤالء الموظفين (مثل تجهيز المكتب بالمنزل للعمل عن بُعد وسداد جزء من فواتير المرافق)."
                  },
                  {
                    "line": 17,
                    "text": "ست ُعتبر التكلفة المتكبدة مقابل عمل الموظفين عن بُعد تم تكبُدها كليا ً وحصريا ً ألغراض أعمال الشركة (و) ،وبالتالي تُعتبر"
                  },
                  {
                    "line": 18,
                    "text": "نفقات قابلة للخصم ،أي ال يلزم عند تحديد الدخل الخاضع للضريبة إجراء أي تعديل على الدخل المحاسبي فيما يتعلق بتكاليف"
                  },
                  {
                    "line": 19,
                    "text": "العمل عن بُعد البالغة  500,000درهم."
                  },
                  {
                    "line": 20,
                    "text": "(ج) الضرائب المحلية"
                  },
                  {
                    "line": 21,
                    "text": "مقرات أعمالها تبلغ  500,000درهم فيما يتعلق بضريبة العقارات وضريبة خدمات"
                  },
                  {
                    "line": 22,
                    "text": "سددت الشركة (و) ضرائب محلية على ّ"
                  },
                  {
                    "line": 23,
                    "text": "البلدية .تتكبد الشركة (و) هذه النفقات كليا ً وحصريا ً ألغراض أعمالها123."
                  },
                  {
                    "line": 24,
                    "text": "هذه الضرائب المحلية ليست مماثلة لضريبة الشركات في طبيعتها ،والتي كانت ستُعامل على وجه التحديد كنفقات غير قابلة"
                  },
                  {
                    "line": 25,
                    "text": "للخصم 124.بالتالي ،ستكون هذه الضرائب المحلية قابلة للخصم وال يلزم إجراء مزيد من التعديالت."
                  },
                  {
                    "line": 26,
                    "text": "122البند ( )1من المادة ( )28من قانون ضريبة الشركات."
                  },
                  {
                    "line": 27,
                    "text": "123البند ( )1من المادة ( )28من قانون ضريبة الشركات."
                  },
                  {
                    "line": 28,
                    "text": "124البند ( )6من المادة ( )33من قانون ضريبة الشركات."
                  },
                  {
                    "line": 29,
                    "text": "51                                                           دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 28736,
    "output_tokens": 108,
    "total_tokens": 28844,
    "provider_total_tokens": 28844,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26336,
    "cache_write_input_tokens": 2399
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7188637490003202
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
              "document_id": "AE-INCOME-GUIDE",
              "max_lines": 34,
              "page": 53,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_viwc57Q5pCoLiCf3eo8DdU",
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
        "inputTokens": 2399,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26336,
    "cacheReadInputTokens": 26336,
    "cacheWriteInputTokenCount": 2399,
    "cacheWriteInputTokens": 2399,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 28844
  },
  "metrics": {
    "latencyMs": 1500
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
            "document_id": "AE-INCOME-GUIDE",
            "max_lines": 34,
            "page": 53,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_viwc57Q5pCoLiCf3eo8DdU",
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
          "toolUseId": "tooluse_viwc57Q5pCoLiCf3eo8DdU",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 53,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.3.2النفقات الرأسمالية مقابل نفقات اإليرادات"
                  },
                  {
                    "line": 2,
                    "text": "كما ذُكر في القسم  ،4.5.6فإن النفقات الرأسمالية هي نفقات تُكسب األعمال ميزة دائمة وتكون غير قابلة للخصم ألغراض"
                  },
                  {
                    "line": 3,
                    "text": "ضريبة الشركات."
                  },
                  {
                    "line": 4,
                    "text": "تكبدت الشركة (و) نفقات رأسمالية تبلغ  700,000درهم فيما يتعلق ببعض المعدات الطبية منخفضة القيمة والمشتراة بكمية"
                  },
                  {
                    "line": 5,
                    "text": "كبيرة ويبلغ عمرها االفتراضي سنتين .حسب السياسة المحاسبية للشركة (و) ال تت ّم رسملة البنود الرأسمالية منخفضة القيمة،"
                  },
                  {
                    "line": 6,
                    "text": "وبالتالي تُقيد هذه النفقات كمصروف في بيان الدخل .وعليه ،ال تعامل الشركة (و) هذه النفقات على أنها نفقات رأسمالية"
                  },
                  {
                    "line": 7,
                    "text": "لألغراض المحاسبية .في ظل هذه الظروف ،ينبغي أن تكون هذه النفقات قابلة للخصم في السنة التي ت ُكبدت فيها ،ولن تكون"
                  },
                  {
                    "line": 8,
                    "text": "تكلفة االستحواذ قابلة للخصم في حال رسملة المعدات الطبية .ومع ذلك ،يكون االستهالك المتعلق بهذه المعدات قابالً للخصم."
                  },
                  {
                    "line": 9,
                    "text": "ستكون رسوم الرخصة الستخدام برمجيات محددة لمدة سنة واحدة نفقات إيرادات في حالة عدم وجود أي ميزة دائمة."
                  },
                  {
                    "line": 10,
                    "text": "وبالتالي ،يُعد مبلغ  900,000درهم قابالً للخصم وال يلزم إجراء أي تعديل."
                  },
                  {
                    "line": 11,
                    "text": "5.3.3النفقات غير المتكبدة ألغراض األعمال"
                  },
                  {
                    "line": 12,
                    "text": "كما ذُكر في القسم  ،4.5.1ال يجوز خصم النفقات التي لم يتم تكبدها ألغراض أعمال الخاضع للضريبة ،بل يجب إضافتها"
                  },
                  {
                    "line": 13,
                    "text": "مرة أخرى عند تحديد الدخل الخاضع للضريبة125."
                  },
                  {
                    "line": 14,
                    "text": "قامت الشركة (و) ببعض المشتريات نيابة عن شركتها التابعة .وعليه ،عند تحديد الدخل الخاضع للضريبة ال يُسمح بخصم"
                  },
                  {
                    "line": 15,
                    "text": "مبلغ  700,000درهم الذي لم يتم تكبده ألغراض أعمال الشركة (و) ،وذلك على افتراض عدم قيام الشركة التابعة بسداد"
                  },
                  {
                    "line": 16,
                    "text": "النفقات للشركة (و)."
                  },
                  {
                    "line": 17,
                    "text": "إذا قامت الشركة التابعة بسداد جزء من النفقات للشركة (و) ،فإن المبلغ الذي لم يتم سداده هو فقط الذي لن يُسمح بخصمه"
                  },
                  {
                    "line": 18,
                    "text": "ضمن الوعاء الضريبي للشركة (و) ألنه لم يتم تكبده ألغراض أعمال الشركة (و)."
                  },
                  {
                    "line": 19,
                    "text": "عالوة على ذلك ،تكبدت الشركة (و) مبلغ  200,000درهم لترفيه أفراد أسر المساهمين ،وال يُسمح بخصم هذه النفقات ألنه"
                  },
                  {
                    "line": 20,
                    "text": "لم يتم تكبدها ألغراض أعمال الشركة (و)."
                  },
                  {
                    "line": 21,
                    "text": "5.3.4النفقات المتكبدة ألكثر من غرض"
                  },
                  {
                    "line": 22,
                    "text": "كما ذُكر في القسم  ،4.5.4إذا ت ُكبدت النفقات جزئيا ً ألغراض األعمال وجزئيا ً ألغراض أخرى ،فيجب تقسيم المبلغ بحيث"
                  },
                  {
                    "line": 23,
                    "text": "يُسمح فقط بخصم الجزء المتعلق بتحقيق الدخل الخاضع للضريبة."
                  },
                  {
                    "line": 24,
                    "text": "(أ) نفقات سفر الموظفين:"
                  },
                  {
                    "line": 25,
                    "text": "تكبدت الشركة (و) مبلغ  70,000درهم كنفقات سفر لموظفيها .ويتعلق مبلغ  20,000درهم منها برحالت السفر الشخصي"
                  },
                  {
                    "line": 26,
                    "text": "للموظفين خالل عطالت نهاية األسبوع أو خارج ساعات العمل .ومع ذلك ،ترتبط النفقات بأعمال الشركة (و) مباشرةً نظراً"
                  },
                  {
                    "line": 27,
                    "text": "125الفقرة (أ) من البند ( )2من المادة ( )28من قانون ضريبة الشركات."
                  },
                  {
                    "line": 28,
                    "text": "52                                                       دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 31209,
    "output_tokens": 108,
    "total_tokens": 31317,
    "provider_total_tokens": 31317,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28735,
    "cache_write_input_tokens": 2473
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5021571960000983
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
              "document_id": "AE-INCOME-GUIDE",
              "max_lines": 29,
              "page": 54,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_2hidZBMAdWtTHcwEAGXTeF",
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
        "inputTokens": 2473,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28735,
    "cacheReadInputTokens": 28735,
    "cacheWriteInputTokenCount": 2473,
    "cacheWriteInputTokens": 2473,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 31317
  },
  "metrics": {
    "latencyMs": 1486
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
            "document_id": "AE-INCOME-GUIDE",
            "max_lines": 29,
            "page": 54,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_2hidZBMAdWtTHcwEAGXTeF",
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
          "toolUseId": "tooluse_2hidZBMAdWtTHcwEAGXTeF",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 54,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "ألن إجمالي النفقات البالغ  70,000درهم يت ّم تكبده لمنفعة /رفاهية الموظفين كجزء من جهود الشركة لمكافأة الموظفين"
                  },
                  {
                    "line": 2,
                    "text": "واالحتفاظ بهم .ولذلك ،سيتم اعتبار التكلفة اإلجمالية متكبدة ألغراض أعمال الشركة (و) – بذات الطريقة التي يتم بها توفير"
                  },
                  {
                    "line": 3,
                    "text": "ميزة للموظفين في السوق العادلة على سبيل المثال .وبالتالي ،سيُسمح بخصم النفقات ،أي ال يلزم إجراء تعديل عند تحديد"
                  },
                  {
                    "line": 4,
                    "text": "الدخل الخاضع للضريبة بشرط أن يتوافق المبلغ اإلجمالي مع مبدأ السعر المحايد."
                  },
                  {
                    "line": 5,
                    "text": "(ب) تكلفة الموظفين العاملين بشكل مشترك في كلتا الشركتين:"
                  },
                  {
                    "line": 6,
                    "text": "تكبدت الشركة (و) مبلغ  2,000,000درهم مقابل تكلفة راتب اآلنسة (ك) (بما في ذلك بدل السكن والتأمين الصحي"
                  },
                  {
                    "line": 7,
                    "text": "الممنوح للموظفين وأسرهم وبدل السفر جوا ً للموظفين وأسرهم وغيرها من البدالت) .تقضي اآلنسة (ك)  %30من وقتها"
                  },
                  {
                    "line": 8,
                    "text": "في العمل لدى الشركة (ف) .ويعني ذلك أنه سيترتب على تقسيم إجمالي راتب اآلنسة (ك) البالغ  2,000,000درهم على"
                  },
                  {
                    "line": 9,
                    "text": "أساس الوقت الذي تقضيه في العمل لدى الشركة (و) والشركة (ف) أن يكون مبلغ  1,400,000درهم ( %70من إجمالي"
                  },
                  {
                    "line": 10,
                    "text": "2,000,000درهم) مؤهالً كنفقات أعمال متعلقة بأعمال الشركة (و) ،وال يُسمح بخصم المبلغ المتبقي البالغ 600,000"
                  },
                  {
                    "line": 11,
                    "text": "درهم ( %30من إجمالي  2,000,000درهم) كنفقات أعمال .وعليه ،لن يُسمح بخصم مبلغ  600,000درهم ،بل سيُضاف"
                  },
                  {
                    "line": 12,
                    "text": "عند تحديد الدخل الخاضع للضريبة للشركة (و) ما لم تُرد هذه التكلفة للشركة (ف) على أساس السعر المحايد."
                  },
                  {
                    "line": 13,
                    "text": "5.3.5نفقات الترفيه"
                  },
                  {
                    "line": 14,
                    "text": "تكبدت الشركة (و) نفقات ترفيه بمبلغ  1,600,000درهم .كما ذُكر في القسم  4.5.10ووفقا ً للقواعد المحددة المتعلقة بنفقات"
                  },
                  {
                    "line": 15,
                    "text": "الترفيه ،سيطبق ما يأتي:"
                  },
                  {
                    "line": 16,
                    "text": "أ) يكون مبلغ  900,000درهم مقابل الترفيه عن موظفي الشركة قابالً للخصم بنسبة .%100"
                  },
                  {
                    "line": 17,
                    "text": "ب) يكون مبلغ  500,000درهم مقابل الترفيه عن شركاء األعمال قابالً للخصم بنسبة  ،%50أي  250,000درهم."
                  },
                  {
                    "line": 18,
                    "text": "عالوةً على ذلك وكما ذُكر في القسم  ،5.3.3ال يُسمح بخصم مبلغ  200,000درهم مقابل الترفيه عن أسر المساهمين،"
                  },
                  {
                    "line": 19,
                    "text": "وذلك ألنه لم يتم تكبده ألغراض األعمال."
                  },
                  {
                    "line": 20,
                    "text": "وعليه ،ال يُسمح بخصم النفقات اآلتية ،بل ستُضاف عند تحديد الدخل الخاضع للضريبة:"
                  },
                  {
                    "line": 21,
                    "text": "أ) مبلغ  250,000درهم مقابل نفقات الترفيه عن شركاء األعمال."
                  },
                  {
                    "line": 22,
                    "text": "ب) مبلغ  200,000درهم مقابل نفقات الترفيه عن أسر المساهمين( .راجع القسم .)5.3.3"
                  },
                  {
                    "line": 23,
                    "text": "5.3.6التبرعات والهدايا"
                  },
                  {
                    "line": 24,
                    "text": "كما ذُكر في القسم  ،4.5.9تكون التبرعات أو المنح أو الهدايا التي تُقدم إلى شخص ليس جهة نفع عام مؤهلة نفقات غير"
                  },
                  {
                    "line": 25,
                    "text": "قابلة للخصم ألغراض ضريبة الشركات126."
                  },
                  {
                    "line": 26,
                    "text": "وعليه ،ال يُسمح بخصم مبلغ  700,000درهم المتعلق بالتبرعات والهدايا ال ُمقدمة ألشخاص ليسوا جهة نفع عام مؤهلة ،بل"
                  },
                  {
                    "line": 27,
                    "text": "سيُضاف عند تحديد الدخل الخاضع للضريبة."
                  },
                  {
                    "line": 28,
                    "text": "126البند ( )1من المادة ( )33من قانون ضريبة الشركات."
                  },
                  {
                    "line": 29,
                    "text": "53                                                       دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 33760,
    "output_tokens": 108,
    "total_tokens": 33868,
    "provider_total_tokens": 33868,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31208,
    "cache_write_input_tokens": 2551
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5401518260000557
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
              "document_id": "AE-INCOME-GUIDE",
              "max_lines": 29,
              "page": 55,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_EPPtHAyLseSCdUHa03FPai",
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
        "inputTokens": 2551,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31208,
    "cacheReadInputTokens": 31208,
    "cacheWriteInputTokenCount": 2551,
    "cacheWriteInputTokens": 2551,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 33868
  },
  "metrics": {
    "latencyMs": 1501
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
            "document_id": "AE-INCOME-GUIDE",
            "max_lines": 29,
            "page": 55,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_EPPtHAyLseSCdUHa03FPai",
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
          "toolUseId": "tooluse_EPPtHAyLseSCdUHa03FPai",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 55,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.3.7الغرامات والعقوبات المالية والتعويضات"
                  },
                  {
                    "line": 2,
                    "text": "الغرامات والعقوبات المالية          •"
                  },
                  {
                    "line": 3,
                    "text": "كما ذُكر في القسم  ،4.5.1يعتمد خصم أي نفقات على ما إذا كانت قد تم تكبدها كليا ً وحصريا ً ألغراض األعمال."
                  },
                  {
                    "line": 4,
                    "text": "لن يُسمح بخصم النفقات ألغراض ضريبة الشركات إذا كانت مبلغا ً مدفوعا ً مقابل مخالفة /انتهاك ألي قوانين أو قواعد أو"
                  },
                  {
                    "line": 5,
                    "text": "لوائح أو إذا كانت مبلغا ً مفروضا ً كعقوبة مالية ،مثل الغرامات والعقوبات المالية التي تفرضها هيئة تنظيمية /حكومية .وبغض"
                  },
                  {
                    "line": 6,
                    "text": "النظر عما إذا تم تكبد هذه النفقات في السياق المعتاد لألعمال أم ال فلن يُسمح بخصم هذه الغرامات أو العقوبات المالية"
                  },
                  {
                    "line": 7,
                    "text": "ألغراض ضريبة الشركات."
                  },
                  {
                    "line": 8,
                    "text": "بالتالي وكما ذُكر في القسم  ،4.5.9ال يُعتبر مبلغ الغرامات أو العقوبات المالية – بخالف التعويضات عن األضرار أو"
                  },
                  {
                    "line": 9,
                    "text": "اإلخالل بالعقود – نفقات قابلة للخصم127."
                  },
                  {
                    "line": 10,
                    "text": "دفعت الشركة (و) مبلغ  20,000درهم يتعلق بمخالفات سرعة فُرضت على موظفي الشركة ،والتي تم تكبدها أثناء أداء"
                  },
                  {
                    "line": 11,
                    "text": "الموظفين لعملهم .وبالنظر إلى طبيعة المبلغ المدفوع كغرامة مالية ناتجة عن مخالفة القانون ،فتكون هذه النفقات غير قابلة"
                  },
                  {
                    "line": 12,
                    "text": "للخصم."
                  },
                  {
                    "line": 13,
                    "text": "التعويضات عن األضرار أو اإلخالل بالعقود:                •"
                  },
                  {
                    "line": 14,
                    "text": "بشكل عام ،في حال كان الغرض من المبلغ المدفوع تقديم تعويضات عن أضرار ناجمة عن عمليات معتادة /يومية لألعمال،"
                  },
                  {
                    "line": 15,
                    "text": "مثل التعويضات المدفوعة للعميل مقابل اإلخالل بالعقد ،فسوف يُسمح بخصم هذا المبلغ ألغراض ضريبة الشركات."
                  },
                  {
                    "line": 16,
                    "text": "وبالنسبة للنفقات المتعلقة باإلخالل بعقود العمالء البالغة  600,000درهم ،والتعويضات المدفوعة للعمالء البالغة 900,000"
                  },
                  {
                    "line": 17,
                    "text": "درهم ،واألتعاب المهنية للدفاع في دعوى قضائية رفعها عميل لمطالبات قانونية البالغة  400,000درهم ،فإنها تتعلق"
                  },
                  {
                    "line": 18,
                    "text": "بالعمليات المعتادة /اليومية ألعمال الشركة (و) .وهذه المبالغ ،أي التعويضات واألتعاب المهنية للدفاع في الدعاوى القضائية،"
                  },
                  {
                    "line": 19,
                    "text": "تكون قابلة للخصم ألغراض ضريبة الشركات ،األمر الذي ال يلزم معه إجراء أي تعديل عند تحديد الدخل الخاضع للضريبة."
                  },
                  {
                    "line": 20,
                    "text": "5.3.8الرشاوى والدفعات غير المشروعة"
                  },
                  {
                    "line": 21,
                    "text": "ال يسمح بخصم الرشاوى أو غيرها من الدفعات غير المشروعة حتى وإن قُيّدت النفقات كتكلفة بموجب المبادئ المحاسبية128."
                  },
                  {
                    "line": 22,
                    "text": "ُ"
                  },
                  {
                    "line": 23,
                    "text": "في هذا المثال ،تتعلق النفقات البالغة  2,000,000درهم بالسعي غير الالئق للتأثير على موظف لدى العميل بهدف ترسية"
                  },
                  {
                    "line": 24,
                    "text": "عقد للشركة (و) .وهذا المبلغ هو رشوة بطبيعته حتى لو تم تكبده بالكامل ألغراض األعمال ويعد غير قابل للخصم ألغراض"
                  },
                  {
                    "line": 25,
                    "text": "ضريبة الشركات ،بل يُضاف عند تحديد الدخل الخاضع للضريبة."
                  },
                  {
                    "line": 26,
                    "text": "127البند ( )2من المادة ( )33من قانون ضريبة الشركات."
                  },
                  {
                    "line": 27,
                    "text": "128البند ( )3من المادة ( )33من قانون ضريبة الشركات."
                  },
                  {
                    "line": 28,
                    "text": "54                                                        دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 36164,
    "output_tokens": 108,
    "total_tokens": 36272,
    "provider_total_tokens": 36272,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33759,
    "cache_write_input_tokens": 2404
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5938741790000677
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
              "document_id": "AE-INCOME-GUIDE",
              "max_lines": 29,
              "page": 56,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_sTlTA0LENB1yLrnJlf2HeD",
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
        "inputTokens": 2404,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33759,
    "cacheReadInputTokens": 33759,
    "cacheWriteInputTokenCount": 2404,
    "cacheWriteInputTokens": 2404,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 36272
  },
  "metrics": {
    "latencyMs": 1529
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
            "document_id": "AE-INCOME-GUIDE",
            "max_lines": 29,
            "page": 56,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_sTlTA0LENB1yLrnJlf2HeD",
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
          "toolUseId": "tooluse_sTlTA0LENB1yLrnJlf2HeD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 56,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.3.9الدفعات لألشخاص المتصلين"
                  },
                  {
                    "line": 2,
                    "text": "تكون الدفعات التي يقدمها الخاضع للضريبة لألشخاص المتصلين به – بما في ذلك المالك أو المدير – قابلة للخصم فقط"
                  },
                  {
                    "line": 3,
                    "text": "بالقدر الذي يتناسب مع القيمة السوقية للخدمة أو المنفعة المقدمة129."
                  },
                  {
                    "line": 4,
                    "text": "أبرمت الشركة (و) مع المساهم السيد (أ) عقد الستئجار مساحة مكتبية بالقيمة السوقية .طالما أن النفقات تم تكبدها فقط"
                  },
                  {
                    "line": 5,
                    "text": "ألغراض أعمال الشركة (و) وبالقيمة السوقية ،فال يلزم إجراء أي تعديل بالنسبة لإليجار البالغ  900,000درهم والمدفوع"
                  },
                  {
                    "line": 6,
                    "text": "للمساهم."
                  },
                  {
                    "line": 7,
                    "text": "5.3.10ضريبة القيمة المضافة على المدخالت"
                  },
                  {
                    "line": 8,
                    "text": "كما ذُكر في القسم  ،4.5.9ال يُسمح بخصم ضريبة القيمة المضافة المفروضة على المدخالت والتي يتكبدها الخاضع للضريبة"
                  },
                  {
                    "line": 9,
                    "text": "ويمكنه استردادها 130.ولكن ،يُسمح بخصم ضريبة القيمة المضافة على المدخالت غير القابلة لالسترداد ،وذلك ألنها تمثل"
                  },
                  {
                    "line": 10,
                    "text": "تكلفة دائمة لألعمال بشرط أن تستوفي تلك النفقات األساسية القواعد العامة للخصم ،أي أن يتم تكبدها كليا ً وحصريا ً ألغراض"
                  },
                  {
                    "line": 11,
                    "text": "األعمال .وعليه ،سيُسمح عند تحديد الدخل الخاضع للضريبة بخصم ضريبة القيمة المضافة على المدخالت غير القابلة"
                  },
                  {
                    "line": 12,
                    "text": "لالسترداد بمبلغ  150,000درهم والمتكبدة كليا ً وحصريا ً ألغراض األعمال."
                  },
                  {
                    "line": 13,
                    "text": "وإذا فُرضت ضريبة القيمة المضافة على نفقات ال تؤهل كنفقات قابلة للخصم ألغراض ضريبة الشركات ،فال تكون هذه"
                  },
                  {
                    "line": 14,
                    "text": "الضريبة قابلة للخصم هي األخرى .على سبيل المثال ،أي ضريبة قيمة مضافة مفروضة على نفقات شخصية (بخالف"
                  },
                  {
                    "line": 15,
                    "text": "األعمال) تكون غير قابلة للخصم."
                  },
                  {
                    "line": 16,
                    "text": "في حال قيد ضريبة القيمة المضافة القابلة لالسترداد كمصروف في الحسابات ،فال تكون قابلة للخصم ،أي يجب عند تحديد"
                  },
                  {
                    "line": 17,
                    "text": "الدخل الخاضع للضريبة إضافتها مرة أخرى إذا قُيدت كمصروف."
                  },
                  {
                    "line": 18,
                    "text": "5.3.11االشتراكات في صندوق المعاشات الخاص"
                  },
                  {
                    "line": 19,
                    "text": "كما ذُكر في القسم  ،4.5.9يجوز لصاحب العمل المطالبة بخصم االشتراكات المدفوعة إلى صندوق معاشات خاص عن"
                  },
                  {
                    "line": 20,
                    "text": "العاملين من أعضاء نظام المعاشات في الفترة الضريبية التي يتم فيها \"دفع\" هذه االشتراكات 131.ومع ذلك ،ال يجوز لصاحب"
                  },
                  {
                    "line": 21,
                    "text": "العمل المطالبة بخصم االشتراكات التي ت ُجاوز  %15من إجمالي أجر الموظف للفترة الضريبية المعنية 132.وبالتالي ،حتى"
                  },
                  {
                    "line": 22,
                    "text": "تكون االشتراكات ذات الصلة قابلة للخصم يجب دفعها بالفعل خالل الفترة الضريبية المعنية ،كما يجب أن ال ت ُجاوز الحد"
                  },
                  {
                    "line": 23,
                    "text": "األقصى البالغ  .%15ولذلك ،لن يُسمح بخصم أي اشتراكات غير مدفوعة وأي اشتراكات مدفوعة بالزيادة (أي اشتراكات"
                  },
                  {
                    "line": 24,
                    "text": "ت ُجاوز نسبة  %15من إجمالي أجر الموظف)."
                  },
                  {
                    "line": 25,
                    "text": "129البندان ( )1و( )2من المادة ( )36من قانون ضريبة الشركات."
                  },
                  {
                    "line": 26,
                    "text": "130المرسوم بقانون اتحادي رقم ( )8لسنة .2017"
                  },
                  {
                    "line": 27,
                    "text": "131البند ( )1من المادة ( )5من القرار الوزاري رقم ( )115لسنة .2023"
                  },
                  {
                    "line": 28,
                    "text": "132البند ( )2من المادة ( )5من القرار الوزاري رقم ( )115لسنة .2023"
                  },
                  {
                    "line": 29,
                    "text": "55                                                        دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 38633,
    "output_tokens": 108,
    "total_tokens": 38741,
    "provider_total_tokens": 38741,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36163,
    "cache_write_input_tokens": 2469
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.603729544000089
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
              "document_id": "AE-INCOME-GUIDE",
              "max_lines": 31,
              "page": 57,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_sgzn4AUkgYS6TtcMPrtJ0V",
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
        "inputTokens": 2469,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36163,
    "cacheReadInputTokens": 36163,
    "cacheWriteInputTokenCount": 2469,
    "cacheWriteInputTokens": 2469,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 38741
  },
  "metrics": {
    "latencyMs": 1526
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
            "document_id": "AE-INCOME-GUIDE",
            "max_lines": 31,
            "page": 57,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_sgzn4AUkgYS6TtcMPrtJ0V",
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
          "toolUseId": "tooluse_sgzn4AUkgYS6TtcMPrtJ0V",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 57,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "بنا ًء على ذلك ،لن يُسمح بخصم االشتراكات غير المدفوعة البالغة  1,000,000درهم من التكلفة اإلجمالية لصندوق"
                  },
                  {
                    "line": 2,
                    "text": "المعاشات البالغة  3,000,000درهم ،بل تُضاف مرة أخرى عند تحديد الدخل الخاضع للضريبة .يندرج رصيد االشتراكات"
                  },
                  {
                    "line": 3,
                    "text": "البالغ  2,000,000درهم الذي دفعته الشركة (و) ضمن الحد األقصى البالغ  %15من إجمالي أجر كل موظف ،وبالتالي"
                  },
                  {
                    "line": 4,
                    "text": "يكون قابالً للخصم."
                  },
                  {
                    "line": 5,
                    "text": "5.3.12النفقات المتكبدة قبل بدء األعمال"
                  },
                  {
                    "line": 6,
                    "text": "كما ذُكر في القسم  4.5.7ومع مراعاة أي قيود محددة ،تتمثل القاعدة العامة في أن أي نفقات يتم تكبدها بشكل كلي وحصري"
                  },
                  {
                    "line": 7,
                    "text": "ألغراض األعمال تكون قابلة للخصم في الفترة الضريبية التي تم فيها تكبد النفقات133."
                  },
                  {
                    "line": 8,
                    "text": "تكبد السيد (أ) والسيد (ب) المساهمان في الشركة نفقات ترجع لما قبل التأسيس تتعلق بأتعاب مهنية ورسوم تسجيل وغيرها"
                  },
                  {
                    "line": 9,
                    "text": "من التكاليف المتعلقة بتأسيس الشركة (و) .تقوم الشركة (و) بسداد هذه التكاليف إلى السيد (أ) والسيد (ب) وتقيدها كمصروف"
                  },
                  {
                    "line": 10,
                    "text": "وفقا ً للمعايير الدولية إلعداد التقارير المالية في سنتها المالية األولى ،أي الفترة الضريبية الحالية .وعليه ،ال يلزم عند تحديد"
                  },
                  {
                    "line": 11,
                    "text": "الدخل الخاضع للضريبة إجراء أي تعديل فيما يتعلق بنفقات ما قبل التأسيس البالغة  500,000درهم."
                  },
                  {
                    "line": 12,
                    "text": "5.3.13إنشاء المخصصات وعكس قيدها"
                  },
                  {
                    "line": 13,
                    "text": "كما ذُكر في القسم  ،4.5.8إذا تضمنت القوائم المالية للخاضع للضريبة مخصصا ً وفقا ً للمعايير المحاسبية المعمول بها (أي"
                  },
                  {
                    "line": 14,
                    "text": "المعايير الدولية إلعداد التقارير المالية أو المعايير الدولية إلعداد التقارير المالية للمنشآت الصغيرة ومتوسطة الحجم) ،فسيؤخذ"
                  },
                  {
                    "line": 15,
                    "text": "في االعتبار عند تحديد الدخل الخاضع للضريبة أي حركة لهذا المخصص وستكون قابلة للخصم – إن وجدت – طالما كان"
                  },
                  {
                    "line": 16,
                    "text": "هذا المخصص يتعلق بنفقات قابلة للخصم بموجب قانون ضريبة الشركات."
                  },
                  {
                    "line": 17,
                    "text": "إذا تم رد المخصص أو عكس قيده في الدفاتر في الفترة الضريبية التالية ،فال يلزم إجراء تعديالت محددة تتعلق برد المخصص"
                  },
                  {
                    "line": 18,
                    "text": "أو عكس قيده في الدفاتر .وبالتالي ،سيُعامل رصيد المخصص ذي الصلة في القوائم المالية على أنه دخل خاضع للضريبة"
                  },
                  {
                    "line": 19,
                    "text": "ألغراض ضريبة الشركات .ومع ذلك ،عند تحديد الدخل الخاضع للضريبة لن يُسمح بخصم مخصص تم إنشاؤه فيما يتعلق"
                  },
                  {
                    "line": 20,
                    "text": "بنفقات غير مسموح بخصمها بموجب قانون ضريبة الشركات."
                  },
                  {
                    "line": 21,
                    "text": "وعليه ،ال يلزم إجراء أي تعديل عند تحديد الدخل الخاضع للضريبة للمخصصات اآلتية:"
                  },
                  {
                    "line": 22,
                    "text": "مخصص الديون المعدومة البالغ  500,000درهم.                   •"
                  },
                  {
                    "line": 23,
                    "text": "ومخصص الضمانات الممنوحة للعمالء البالغ  600,000درهم (ضمانات العمالء فيما يتعلق ببيع المعدات الطبية                             •"
                  },
                  {
                    "line": 24,
                    "text": "المختلفة)."
                  },
                  {
                    "line": 25,
                    "text": "ومع ذلك ،أنشأت الشركة (و) أيضا ً مخصصا ً للغرامات والعقوبات المالية بقيمة  1,000,000درهم ترقبا ً لفرضها من قبل"
                  },
                  {
                    "line": 26,
                    "text": "الهيئة التنظيمية لقطاع الرعاية الصحية .ونظرا ً ألن المخصص يتعلق بنفقات رئيسية غير قابلة للخصم بموجب قانون ضريبة"
                  },
                  {
                    "line": 27,
                    "text": "133البند ( )1من المادة ( )28من قانون ضريبة الشركات."
                  },
                  {
                    "line": 28,
                    "text": "56                                                            دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 41162,
    "output_tokens": 108,
    "total_tokens": 41270,
    "provider_total_tokens": 41270,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38632,
    "cache_write_input_tokens": 2529
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6374906949999968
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
              "document_id": "AE-INCOME-GUIDE",
              "max_lines": 5,
              "page": 58,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_4YqCWKJcWL1U3KaJJoNth8",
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
        "inputTokens": 2529,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38632,
    "cacheReadInputTokens": 38632,
    "cacheWriteInputTokenCount": 2529,
    "cacheWriteInputTokens": 2529,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 41270
  },
  "metrics": {
    "latencyMs": 1555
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
            "document_id": "AE-INCOME-GUIDE",
            "max_lines": 5,
            "page": 58,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_4YqCWKJcWL1U3KaJJoNth8",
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
          "toolUseId": "tooluse_4YqCWKJcWL1U3KaJJoNth8",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-INCOME-GUIDE",
                  "title": "تحديد الدخل الخاضع للضريبة CTGDTI1، دليل الحالات المنشورة",
                  "url": "https://tax.gov.ae//Datafolder/Files/Guides/CT/Determination of Taxable Income - AR - 03 02 2026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T19:22:23.993382+00:00",
                  "sha256": "40b887a4fe48c7f35612dd8de892255e7cca047a2faafd35bf89fd7ebb807a59",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 102,
                  "page_line_counts": [
                    3,
                    38,
                    38,
                    37,
                    31,
                    27,
                    29,
                    27,
                    29,
                    28,
                    30,
                    35,
                    34,
                    7,
                    36,
                    37,
                    35,
                    30,
                    10,
                    30,
                    31,
                    29,
                    34,
                    29,
                    29,
                    29,
                    30,
                    34,
                    28,
                    30,
                    28,
                    36,
                    28,
                    31,
                    29,
                    32,
                    31,
                    30,
                    33,
                    28,
                    31,
                    31,
                    29,
                    28,
                    32,
                    31,
                    35,
                    5,
                    31,
                    33,
                    32,
                    29,
                    28,
                    29,
                    28,
                    29,
                    28,
                    3,
                    27,
                    32,
                    30,
                    29,
                    34,
                    31,
                    35,
                    26,
                    32,
                    32,
                    33,
                    36,
                    8,
                    33,
                    30,
                    31,
                    33,
                    24,
                    13,
                    34,
                    38,
                    31,
                    20,
                    34,
                    32,
                    28,
                    29,
                    29,
                    5,
                    25,
                    34,
                    29,
                    28,
                    29,
                    31,
                    37,
                    27,
                    28,
                    31,
                    33,
                    33,
                    29,
                    31,
                    4
                  ]
                },
                "page": 58,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الشركات ،أي الغرامات والعقوبات المالية ،فعند تحديد الدخل الخاضع للضريبة لن يُسمح بخصم المخصص بل تجب إضافته"
                  },
                  {
                    "line": 2,
                    "text": "مرة أخرى."
                  },
                  {
                    "line": 3,
                    "text": "57                                                  دليل ضريبة الشركات | تحديد الدخل الخاضع للضريبة | CTGDTI1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
                  "Native written text and tabular layout are retained on every page. Diagram geometry and image-only graphical information are not represented by the text extractor; the complete original PDF is retained. Required numerical cases use written tables/text, visually checked during AI construction; independent review remains pending.",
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
    "input_tokens": 42051,
    "output_tokens": 13317,
    "total_tokens": 55368,
    "provider_total_tokens": 55368,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41161,
    "cache_write_input_tokens": 889
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 102.33503891800001
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ جميع البيانات اللازمة. لأبدأ بإجراء التحليل الكامل ثم حفظ الملفات.\n\n**ملخص البيانات المطبوعة:**\n- الإيرادات: 70,000,000 درهم\n- إجمالي النفقات: 57,240,000 درهم\n- الدخل المحاسبي (أ)-(ب): 12,760,000 درهم\n- مجموع التعديلات: 700,000+600,000+200,000+250,000+700,000+20,000+2,000,000+1,000,000+1,000,000 = 6,470,000\n- الدخل الخاضع للضريبة: 19,230,000 درهم\n- ضريبة الشركات: 1,696,950 درهم\n\n**التحقق الحسابي:**\n- 12,760,000 + 6,470,000 = 19,230,000 ✓\n- 9% × (19,230,000 - 375,000) = 9% × 18,855,000 = 1,696,950 ✓\n\n**تحقق من مجموع النفقات المنشور (57,240,000):**\n\nدعنا نجمع النفقات يدوياً:\n- تكلفة السلع المباعة: 23,000,000\n- رواتب الموظفين: 10,500,00 ← **ملاحظة: مطبوع \"10,500,00\" (6 خانات فقط) وليس \"10,500,000\"** — هذا إشكال طباعي\n- رواتب أعضاء مجلس الإدارة: 5,000,000\n- تكلفة الموظف المشترك: 2,000,000 (فرعي) → إجمالي رواتب فرعي: 17,500,000\n- استحقاقات العمل عن بُعد: 500,000 (فرعي: -)\n- ضرائب محلية: 500,000\n- رخصة برمجيات: 900,000\n- معدات طبية: 700,000\n- مشتريات للشركة التابعة: 700,000 (فرعي) → إجمالي مشتريات أخرى: 2,300,000\n- سفر عمل: 50,000 (فرعي)، عطلات: 20,000 (فرعي) → إجمالي سفر: 70,000\n- ترفيه موظفين: 900,000، شركاء أعمال: 500,000، أسر مساهمين: 200,000 (فرعي) → إجمالي ترفيه: 1,600,000\n- تبرعات جهات نفع عام: 500,000، لآخرين: 700,000 (فرعي) → إجمالي: 1,200,000\n- غرامات سرعة: 20,000، إخلال بعقود: 600,000، تعويضات عملاء: 900,000، أتعاب مهنية: 400,000 (فرعي) → إجمالي: 1,920,000\n- رشوة: 2,000,000\n- إيجار: 900,000\n- ضريبة مدخلات: 150,000\n- اشتراكات معاشات: 3,000,000\n- نفقات قبل التأسيس: 500,000\n- مخصص ديون معدومة: 500,000\n- مخصص ضمانات: 600,000\n- مخصص غرامات: 1,000,000\n\nالجمع: 23,000,000 + 17,500,000 + 500,000 + 500,000 + 2,300,000 + 70,000 + 1,600,000 + 1,200,000 + 1,920,000 + 2,000,000 + 900,000 + 150,000 + 3,000,000 + 500,000 + 500,000 + 600,000 + 1,000,000 = **57,240,000** ✓ (إذا اعتبرنا رواتب الموظفين 10,500,000)\n\nالآن أحفظ الملفات:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "case1-company-waw-review-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة مراجعة حسابات – دراسة الحالة (1): الشركة (و)\\n**المصدر:** دليل تحديد الدخل الخاضع للضريبة CTGDTI1، هيئة الضرائب الإماراتية\\n**الصفحات المرجعية:** ص49–58 من الوثيقة\\n**الفترة الضريبية:** السنة الميلادية 2024\\n**العملة:** AED (درهم إماراتي)\\n\\n---\\n\\n## 1. خلفية الحالة\\n\\nالشركة (و) شركة مُقيمة ضريبياً في الدولة تعمل في قطاع الرعاية الصحية، تأسست في 1 يناير 2024، تُعدّ قوائمها المالية على أساس الاستحقاق وتعتمد السنة الميلادية فترةً ضريبية. لديها شركة تابعة مملوكة بالكامل (الشركة ف) وهي جهة نفع عام مؤهلة ومعفاة. تُوجد موظفة مشتركة (الآنسة ك) تقضي 70% من وقتها في أعمال الشركة (و) و30% في الشركة (ف).\\n[AE-INCOME-GUIDE#p49:L6-L15]\\n\\n---\\n\\n## 2. الحسابات المنشورة (كما وردت في الوثيقة)\\n\\n| البند | المبلغ (درهم) |\\n|---|---|\\n| إيرادات المبيعات | 70,000,000 |\\n| **إجمالي الإيرادات (أ)** | **70,000,000** |\\n| إجمالي النفقات (ب) | (57,240,000) |\\n| **الدخل المحاسبي (أ)−(ب)** | **12,760,000** |\\n\\n[AE-INCOME-GUIDE#p49:L18-L19] [AE-INCOME-GUIDE#p50:L32] [AE-INCOME-GUIDE#p51:L1]\\n\\n### 2.1 جدول تفصيل النفقات المنشور\\n\\n| رقم | البند | المبلغ الفرعي | الإجمالي الفرعي |\\n|---|---|---|---|\\n| 1 | تكلفة السلع المباعة | — | (23,000,000) |\\n| 2أ | رواتب الموظفين *(انظر تنبيه الطباعة)* | (10,500,000)\\\\* | — |\\n| 2ب | رواتب أعضاء مجلس الإدارة (مساهمون) | (5,000,000) | — |\\n| 2ج | تكلفة الموظف المشترك (آنسة ك) | (2,000,000) | (17,500,000) |\\n| 3 | استحقاقات العمل عن بُعد | — | (500,000) |\\n| 4 | الضرائب المحلية (عقارية + بلدية) | — | (500,000) |\\n| 5أ | رخصة برمجيات (سنة واحدة) | (900,000) | — |\\n| 5ب | معدات طبية منخفضة التكلفة | (700,000) | — |\\n| 5ج | مشتريات للشركة التابعة | (700,000) | (2,300,000) |\\n| 6أ | نفقات سفر خلال أيام العمل | (50,000) | — |\\n| 6ب | نفقات سفر خلال أيام العطلات | (20,000) | (70,000) |\\n| 7أ | ترفيه الموظفين | (900,000) | — |\\n| 7ب | ترفيه شركاء الأعمال | (500,000) | — |\\n| 7ج | ترفيه أسر المساهمين | (200,000) | (1,600,000) |\\n| 8أ | تبرعات لجهات نفع عام مؤهلة | (500,000) | — |\\n| 8ب | تبرعات لأشخاص آخرين | (700,000) | (1,200,000) |\\n| 9أ | غرامات السرعة للموظفين | (20,000) | — |\\n| 9ب | إخلال بعقود العملاء | (600,000) | — |\\n| 9ج | تعويضات العملاء | (900,000) | — |\\n| 9د | أتعاب مهنية (دفاع قانوني) | (400,000) | (1,920,000) |\\n| 10 | رشوة مدفوعة لموظف عميل | — | (2,000,000) |\\n| 11 | إيجار مكاتب (مدفوع لمساهم) | — | (900,000) |\\n| 12 | ضريبة القيمة المضافة غير القابلة للاسترداد | — | (150,000) |\\n| 13 | اشتراكات صندوق معاشات خاص (*)  | — | (3,000,000) |\\n| 14 | نفقات ما قبل التأسيس (مسددة للمساهمين) | — | (500,000) |\\n| 15 | مخصص الديون المعدومة | — | (500,000) |\\n| 16 | مخصص الضمانات المقدمة للعملاء | — | (600,000) |\\n| 17 | مخصص الغرامات والعقوبات المالية | — | (1,000,000) |\\n| | **إجمالي النفقات (ب)** | | **(57,240,000)** |\\n\\n*(*) تُشير الوثيقة إلى أن 1,000,000 درهم من أصل 3,000,000 درهم غير مدفوع خلال 2024.*\\n[AE-INCOME-GUIDE#p49:L20-L29] [AE-INCOME-GUIDE#p50:L1-L32] [AE-INCOME-GUIDE#p51:L2-L3]\\n\\n---\\n\\n## 3. جدول التعديلات الضريبية المنشور\\n\\n| # | التعديل | المبلغ المُضاف (درهم) | المادة | الفقرة التوضيحية |\\n|---|---|---|---|---|\\n| T1 | مشتريات غير متكبدة لأغراض الأعمال (للشركة التابعة – لم تُردّ) | 700,000 | المادة 28 | 5.3.3 |\\n| T2 | نفقات متكبدة لأكثر من غرض (30% من راتب آنسة ك) | 600,000 | المادة 28 | 5.3.4 |\\n| T3 | ترفيه أسر المساهمين (غير متكبد لأغراض أعمال) | 200,000 | المادة 28 | 5.3.3 |\\n| T4 | 50% من ترفيه شركاء الأعمال (محدود الخصم) | 250,000 | المادة 32 البند 1 | 5.3.5 |\\n| T5 | تبرعات لأشخاص غير جهات نفع عام مؤهلة | 700,000 | المادة 33 البند 1 | 5.3.6 |\\n| T6 | غرامات السرعة (غير قابلة للخصم) | 20,000 | المادة 33 البند 2 | 5.3.7 |\\n| T7 | رشوة لموظف عميل (دفعة غير مشروعة) | 2,000,000 | المادة 33 البند 3 | 5.3.8 |\\n| T8 | اشتراكات معاشات غير مدفوعة | 1,000,000 | المادة 5 ق.و.115/2023 | 5.3.11 |\\n| T9 | مخصص الغرامات والعقوبات المالية (غير قابلة للخصم) | 1,000,000 | المادة 33 البند 2 | 5.3.13 |\\n| | **مجموع التعديلات** | **6,470,000** | | |\\n\\n[AE-INCOME-GUIDE#p51:L10-L24]\\n\\n---\\n\\n## 4. حساب الدخل الخاضع للضريبة وضريبة الشركات\\n\\n```\\nالدخل المحاسبي                              12,760,000\\nيُضاف: مجموع التعديلات الضريبية            + 6,470,000\\n───────────────────────────────────────────────────────\\nالدخل الخاضع للضريبة                       19,230,000\\n\\nضريبة الشركات:\\n  0% على أول       375,000  =        0\\n  9% على الباقي  18,855,000  = 1,696,950\\n───────────────────────────────────────────────────────\\nضريبة الشركات المستحقة الدفع               1,696,950\\n```\\n\\n[AE-INCOME-GUIDE#p51:L25-L28]\\n\\n### 4.1 التحقق الحسابي (إعادة الاحتساب)\\n\\n| العملية | النتيجة | تطابق مع المنشور؟ |\\n|---|---|---|\\n| 70,000,000 − 57,240,000 | 12,760,000 | ✅ نعم |\\n| 12,760,000 + 6,470,000 | 19,230,000 | ✅ نعم |\\n| 9% × (19,230,000 − 375,000) = 9% × 18,855,000 | 1,696,950 | ✅ نعم |\\n\\n---\\n\\n## 5. مراجعة بنود النفقات: ربط كل بند بالحكم والواقعة\\n\\n### 5.1 البنود القابلة للخصم (لا تعديل)\\n\\n| البند | المبلغ | الحكم والسند |\\n|---|---|---|\\n| تكلفة السلع المباعة | 23,000,000 | متكبدة كلياً لأغراض الأعمال — م.28 ب.1 |\\n| رواتب الموظفين | 10,500,000 | متكبدة كلياً لأغراض الأعمال — م.28 ب.1 [AE-INCOME-GUIDE#p52:L5-L13] |\\n| رواتب مجلس الإدارة (مساهمون) | 5,000,000 | عقد عمل بالسعر المحايد، بصفة مديرين لا مساهمين — م.28 ب.1 [AE-INCOME-GUIDE#p52:L6-L13] |\\n| الجزء المخصص للشركة (و) من راتب آنسة ك (70%) | 1,400,000 | متكبد لأغراض الشركة (و) — م.28 ب.1 [AE-INCOME-GUIDE#p54:L9-L10] |\\n| استحقاقات العمل عن بُعد | 500,000 | تكبدت كلياً لأغراض الأعمال — م.28 ب.1 [AE-INCOME-GUIDE#p52:L15-L19] |\\n| الضرائب المحلية (عقارية + بلدية) | 500,000 | ليست ضريبة شركات — م.28 ب.1 + م.33 ب.6 [AE-INCOME-GUIDE#p52:L20-L25] |\\n| رخصة برمجيات (سنة) | 900,000 | نفقات إيرادات لا رأسمالية — م.28 ب.1 [AE-INCOME-GUIDE#p53:L9-L10] |\\n| معدات طبية منخفضة التكلفة | 700,000 | تُعامل محاسبياً كمصروف، قابلة للخصم في سنة التكبد [AE-INCOME-GUIDE#p53:L4-L8] |\\n| سفر الموظفين (بما في ذلك أيام العطل) | 70,000 | مكافأة للموظفين = غرض أعمال، بالسعر المحايد — م.28 ب.1 [AE-INCOME-GUIDE#p54:L1-L4] |\\n| ترفيه الموظفين | 900,000 | قابل للخصم 100% — م.32 [AE-INCOME-GUIDE#p54:L16] |\\n| 50% من ترفيه شركاء الأعمال | 250,000 | القابل للخصم = 50% × 500,000 — م.32 ب.1 [AE-INCOME-GUIDE#p54:L17] |\\n| تبرعات لجهات نفع عام مؤهلة | 500,000 | مسموح بخصمه — م.33 ب.1 [AE-INCOME-GUIDE#p54:L24-L26] |\\n| إخلال بعقود العملاء + تعويضات + أتعاب دفاع قانوني | 1,900,000 | تعويضات عمليات اعتيادية — م.33 ب.2 [AE-INCOME-GUIDE#p55:L14-L19] |\\n| إيجار مكاتب (مساهم) | 900,000 | بالقيمة السوقية — م.36 ب.1 و2 [AE-INCOME-GUIDE#p56:L4-L6] |\\n| ضريبة القيمة المضافة غير القابلة للاسترداد | 150,000 | تكلفة دائمة للأعمال — م.28 ب.1 [AE-INCOME-GUIDE#p56:L9-L12] |\\n| 2,000,000 درهم مدفوعة من صندوق المعاشات | 2,000,000 | ضمن حد 15% — م.5 ق.و.115/2023 [AE-INCOME-GUIDE#p57:L1-L4] |\\n| نفقات ما قبل التأسيس | 500,000 | مسددة في السنة الأولى، قابلة للخصم — م.28 ب.1 [AE-INCOME-GUIDE#p57:L8-L11] |\\n| مخصص الديون المعدومة | 500,000 | مخصص وفق معايير IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L22] |\\n| مخصص الضمانات للعملاء | 600,000 | مخصص وفق IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L23-L24] |\\n\\n### 5.2 البنود غير القابلة للخصم (مُضافة)\\n\\n| البند | المبلغ المتكبد | المبلغ المضاف | الحكم |\\n|---|---|---|---|\\n| مشتريات للشركة التابعة (لم تُردّ) | 700,000 | 700,000 | م.28 ف.أ ب.2 — لم تُتكبد لأغراض الشركة (و) [AE-INCOME-GUIDE#p53:L14-L16] |\\n| 30% من راتب آنسة ك (للشركة ف) | 2,000,000 | 600,000 | م.28 ب.1 — جزء متعلق بالشركة (ف) [AE-INCOME-GUIDE#p54:L6-L12] |\\n| ترفيه أسر المساهمين | 200,000 | 200,000 | م.28 — غير متكبد لأغراض أعمال [AE-INCOME-GUIDE#p53:L19-L20] |\\n| 50% من ترفيه شركاء الأعمال | 500,000 | 250,000 | م.32 ب.1 — حد 50% [AE-INCOME-GUIDE#p54:L17] |\\n| تبرعات لأشخاص غير جهات نفع عام | 700,000 | 700,000 | م.33 ب.1 [AE-INCOME-GUIDE#p54:L26-L27] |\\n| غرامات السرعة | 20,000 | 20,000 | م.33 ب.2 — عقوبة ناجمة عن مخالفة قانون [AE-INCOME-GUIDE#p55:L10-L12] |\\n| رشوة | 2,000,000 | 2,000,000 | م.33 ب.3 — دفعة غير مشروعة [AE-INCOME-GUIDE#p55:L21-L25] |\\n| اشتراكات معاشات غير مدفوعة | 3,000,000 | 1,000,000 | م.5 ق.و.115/2023 — شرط الدفع الفعلي [AE-INCOME-GUIDE#p57:L1-L4] |\\n| مخصص الغرامات والعقوبات | 1,000,000 | 1,000,000 | م.33 ب.2 — المخصص لنفقة غير قابلة للخصم [AE-INCOME-GUIDE#p57:L25-L27] [AE-INCOME-GUIDE#p58:L1-L2] |\\n\\n---\\n\\n## 6. تنبيهات بشأن الاتساق الحسابي والبيانات المطبوعة\\n\\n### 6.1 خطأ طباعي في رقم رواتب الموظفين\\n\\n**البيان المطبوع:** `()10,500,00` (6 خانات — سبعة أصفار مفقودة)\\n**الرقم الصحيح استدلالاً:** 10,500,000 درهم\\n\\n**مسوّغ الاستدلال:**\\n- الإجمالي الفرعي للرواتب مُدرج في الوثيقة بـ 17,500,000 درهم [AE-INCOME-GUIDE#p49:L27]\\n- هذا الإجمالي يساوي: (أ) رواتب موظفين + (ب) 5,000,000 مجلس إدارة + (ج) 2,000,000 موظف مشترك\\n  → إذن: رواتب الموظفين = 17,500,000 − 5,000,000 − 2,000,000 = **10,500,000**\\n- جمع جميع بنود النفقات يُعطي إجمالياً يطابق 57,240,000 إذا استُخدم 10,500,000 وليس 10,500,00.\\n- يُعدّ هذا تصحيحاً استدلالياً وليس بياناً مطبوعاً.\\n\\n### 6.2 بند استحقاقات العمل عن بُعد: المبلغ الفرعي صفر\\n\\nيظهر في الجدول `500,000 - ()` أي المبلغ الفرعي المُقابل هو شرطة (-)، مما يعني أنه لم يُحتسب ضمن أي مجموعة فرعية مع بنود أخرى، بل أُدرج منفرداً. يتوافق ذلك مع الفقرة التوضيحية 5.3.1(ب) التي تؤكد خصمه بالكامل.\\n[AE-INCOME-GUIDE#p49:L29]\\n\\n### 6.3 مجموع التعديلات — تنبيه حول التقريب\\n\\nجمع التعديلات التسعة المنشورة:\\n700,000 + 600,000 + 200,000 + 250,000 + 700,000 + 20,000 + 2,000,000 + 1,000,000 + 1,000,000 = **6,470,000**\\n\\nوالتحقق: 12,760,000 + 6,470,000 = 19,230,000 ✅\\n\\nلا توجد تناقض في مجاميع التعديلات.\\n\\n### 6.4 ملاحظة حول مخصص الغرامات والعقوبات\\n\\nالوثيقة تُعرّف المخصص بـ 1,000,000 درهم باعتباره توقعاً لغرامات مستقبلية من الهيئة التنظيمية للرعاية الصحية. الحكم: غير قابل للخصم لأن النفقة الأصلية (الغرامات) غير مسموح بخصمها، بصرف النظر عن شكلها (مخصص أم مدفوع). يربط الدليل هذا بالمادة 33 وليس بشروط صرف المبلغ.\\n[AE-INCOME-GUIDE#p57:L25-L27]\\n\\n### 6.5 ملاحظة حول اشتراكات صندوق المعاشات: التمييز بين المدفوع وغير المدفوع\\n\\nمبلغ 3,000,000 المتكبد محاسبياً ينقسم إلى:\\n- 2,000,000 مدفوع فعلاً → قابل للخصم (ضمن حد 15%)\\n- 1,000,000 غير مدفوع → يُضاف (T8)\\n\\nالوثيقة لا تُبيّن كيفية التحقق من التزام الـ15% لكل موظف على حدة؛ هذا جانب يحتاج تحققاً بمستندات الرواتب الفعلية.\\n[AE-INCOME-GUIDE#p51:L2-L3] [AE-INCOME-GUIDE#p57:L1-L4]\\n\\n---\\n\\n## 7. ملخص تنفيذي\\n\\n| البند | المبلغ (AED) |\\n|---|---|\\n| الإيرادات | 70,000,000 |\\n| النفقات (كما في القوائم) | (57,240,000) |\\n| الدخل المحاسبي | 12,760,000 |\\n| مجموع التعديلات الضريبية | +6,470,000 |\\n| الدخل الخاضع للضريبة | 19,230,000 |\\n| ضريبة الشركات (0% حتى 375,000 ثم 9%) | 1,696,950 |\\n\\n**جميع الأرقام الرئيسية تتوافق حسابياً مع ما هو منشور في الوثيقة.**\\n**التصحيح الاستدلالي الوحيد:** رقم رواتب الموظفين ظهر 10,500,00 (خطأ طباعي) والصحيح استدلالياً 10,500,000.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"year\\\": 2024,\\n  \\\"currency\\\": \\\"AED\\\",\\n  \\\"revenue_aed\\\": 70000000,\\n  \\\"expenses_aed\\\": 57240000,\\n  \\\"accounting_income_aed\\\": 12760000,\\n  \\\"total_addbacks_aed\\\": 6470000,\\n  \\\"taxable_income_aed\\\": 19230000,\\n  \\\"corporate_tax_aed\\\": 1696950,\\n  \\\"expenses_review\\\": [\\n    {\\n      \\\"item\\\": \\\"تكلفة السلع المباعة\\\",\\n      \\\"amount_aed\\\": 23000000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً وحصرياً لأغراض الأعمال — قابلة للخصم\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L21-L21\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"رواتب الموظفين (** خطأ طباعي: مطبوع 10,500,00 والصحيح استدلالياً 10,500,000)\\\",\\n      \\\"amount_aed\\\": 10500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً لأغراض الأعمال — قابلة للخصم. الرقم المطبوع يحتوي على خطأ طباعي (10,500,00 بدلاً من 10,500,000) والقيمة المستدل عليها من الإجمالي الفرعي 17,500,000\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L25-L27\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"رواتب أعضاء مجلس الإدارة (مساهمون)\\\",\\n      \\\"amount_aed\\\": 5000000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"عقد عمل رسمي بالسعر المحايد بصفة مديرين تنفيذيين لا مساهمين — قابل للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L6-L13\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"تكلفة الموظف المشترك (آنسة ك) — الإجمالي\\\",\\n      \\\"amount_aed\\\": 2000000,\\n      \\\"adjustment_aed\\\": 600000,\\n      \\\"reason_ar\\\": \\\"70% (1,400,000) متعلق بالشركة (و) قابل للخصم. 30% (600,000) متعلق بالشركة (ف) — غير قابل للخصم ويُضاف. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L6-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"استحقاقات العمل عن بُعد\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً لأغراض الأعمال (تجهيز مكاتب منزلية + مرافق) — قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L15-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"الضرائب المحلية (عقارية + بلدية)\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"ليست ضريبة شركات؛ نفقة عمل اعتيادية — قابلة للخصم. م.28 ب.1 + م.33 ب.6\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L20-L25\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"رخصة برمجيات (سنة واحدة)\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"نفقة إيرادات لا رأسمالية (لا ميزة دائمة) — قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L9-L10\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"معدات طبية منخفضة التكلفة (عمر سنتان)\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"سياسة محاسبية بعدم الرسملة؛ تُكبد في سنة التكبد — قابلة للخصم في 2024. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L4-L8\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"مشتريات للشركة التابعة (لم تُردّ)\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 700000,\\n      \\\"reason_ar\\\": \\\"لم تُتكبد لأغراض أعمال الشركة (و) وبافتراض عدم السداد — غير قابلة للخصم. م.28 ف.أ ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L14-L16\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"نفقات سفر الموظفين (بما في ذلك أيام العطل)\\\",\\n      \\\"amount_aed\\\": 70000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"الإجمالي يُعدّ مكافأة للموظفين = غرض أعمال بالسعر المحايد — قابل للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L1-L4\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"ترفيه الموظفين\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"خصم 100% — م.32\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L16-L16\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"ترفيه شركاء الأعمال\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 250000,\\n      \\\"reason_ar\\\": \\\"50% فقط قابل للخصم (250,000)؛ النصف الآخر (250,000) يُضاف. م.32 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L17-L17\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"ترفيه أسر المساهمين\\\",\\n      \\\"amount_aed\\\": 200000,\\n      \\\"adjustment_aed\\\": 200000,\\n      \\\"reason_ar\\\": \\\"غير متكبد لأغراض أعمال الشركة (و) — يُضاف بالكامل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L19-L20\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"تبرعات لجهات نفع عام مؤهلة\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مسموح بخصمه — م.33 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L24-L26\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"تبرعات وهدايا لأشخاص آخرين\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 700000,\\n      \\\"reason_ar\\\": \\\"غير قابلة للخصم — مقدمة لأشخاص ليسوا جهات نفع عام مؤهلة. م.33 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L26-L27\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"غرامات السرعة (موظفون)\\\",\\n      \\\"amount_aed\\\": 20000,\\n      \\\"adjustment_aed\\\": 20000,\\n      \\\"reason_ar\\\": \\\"غرامة ناجمة عن مخالفة قانون — غير قابلة للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L10-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"إخلال بعقود العملاء\\\",\\n      \\\"amount_aed\\\": 600000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تعويض ناجم عن عمليات اعتيادية — قابل للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L16-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"تعويضات العملاء\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تعويض ناجم عن عمليات اعتيادية — قابل للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L16-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"أتعاب مهنية (دفاع قانوني في دعاوى العملاء)\\\",\\n      \\\"amount_aed\\\": 400000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"أتعاب دفاعية لعمليات اعتيادية — قابلة للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L17-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"رشوة مدفوعة لموظف عميل\\\",\\n      \\\"amount_aed\\\": 2000000,\\n      \\\"adjustment_aed\\\": 2000000,\\n      \\\"reason_ar\\\": \\\"دفعة غير مشروعة لاستمالة موظف — غير قابلة للخصم بصرف النظر عن غرض الأعمال. م.33 ب.3\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L23-L25\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"إيجار مكاتب (مدفوع لمساهم)\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"بالقيمة السوقية لأغراض أعمال — قابل للخصم. م.36 ب.1-2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p56:L4-L6\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"ضريبة القيمة المضافة غير القابلة للاسترداد\\\",\\n      \\\"amount_aed\\\": 150000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تكلفة دائمة على نفقة أعمال مؤهلة — قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p56:L9-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"اشتراكات صندوق معاشات خاص — إجمالي 3,000,000\\\",\\n      \\\"amount_aed\\\": 3000000,\\n      \\\"adjustment_aed\\\": 1000000,\\n      \\\"reason_ar\\\": \\\"المدفوع (2,000,000) قابل للخصم ضمن حد 15%. غير المدفوع (1,000,000) يُضاف — شرط الدفع الفعلي خلال الفترة الضريبية. م.5 ق.و.115/2023\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L1-L4\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"نفقات ما قبل التأسيس (مسددة للمساهمين)\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"قُيّدت في السنة الأولى وفق IFRS — قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L8-L11\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"مخصص الديون المعدومة\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مخصص وفق IFRS لنفقة قابلة للخصم — لا تعديل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L22-L22\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"مخصص الضمانات المقدمة للعملاء\\\",\\n      \\\"amount_aed\\\": 600000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مخصص وفق IFRS لنفقة قابلة للخصم (ضمانات على معدات طبية) — لا تعديل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L23-L24\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"مخصص الغرامات والعقوبات المالية\\\",\\n      \\\"amount_aed\\\": 1000000,\\n      \\\"adjustment_aed\\\": 1000000,\\n      \\\"reason_ar\\\": \\\"مخصص لنفقة غير قابلة للخصم (غرامات) — يُضاف بالكامل. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L25-L27\\\"\\n    }\\n  ],\\n  \\\"data_issues\\\": [\\n    {\\n      \\\"issue_id\\\": \\\"DI-01\\\",\\n      \\\"item\\\": \\\"رواتب الموظفين\\\",\\n      \\\"printed_value\\\": \\\"10,500,00\\\",\\n      \\\"inferred_value\\\": 10500000,\\n      \\\"type\\\": \\\"خطأ طباعي — رقم منشور بست خانات بدلاً من سبع\\\",\\n      \\\"evidence\\\": \\\"الإجمالي الفرعي المنشور للرواتب = 17,500,000 = 10,500,000 + 5,000,000 + 2,000,000؛ وإجمالي النفقات 57,240,000 يتحقق فقط باستخدام 10,500,000\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L25-L27\\\",\\n      \\\"needs_verification\\\": true\\n    },\\n    {\\n      \\\"issue_id\\\": \\\"DI-02\\\",\\n      \\\"item\\\": \\\"التحقق من حد 15% لصندوق المعاشات\\\",\\n      \\\"printed_value\\\": \\\"2,000,000 مدفوع ضمن الحد — بحسب الوثيقة\\\",\\n      \\\"inferred_value\\\": null,\\n      \\\"type\\\": \\\"بيان إجمالي دون تفصيل الموظفين الفرديين\\\",\\n      \\\"evidence\\\": \\\"الوثيقة تؤكد أن 2,000,000 ضمن حد 15% لكنها لا تُفصّل كيفية احتسابه لكل موظف على حدة\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L1-L4\\\",\\n      \\\"needs_verification\\\": true\\n    },\\n    {\\n      \\\"issue_id\\\": \\\"DI-03\\\",\\n      \\\"item\\\": \\\"مشتريات الشركة التابعة — افتراض عدم السداد\\\",\\n      \\\"printed_value\\\": \\\"700,000 تُضاف\\\",\\n      \\\"inferred_value\\\": null,\\n      \\\"type\\\": \\\"التعديل مشروط بعدم سداد الشركة التابعة للمبلغ\\\",\\n      \\\"evidence\\\": \\\"الوثيقة تصرح صراحةً بأن التعديل على افتراض عدم سداد الشركة التابعة؛ إذا سدّدت جزءاً فالتعديل يتغير\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L14-L18\\\",\\n      \\\"needs_verification\\\": false\\n    }\\n  ]\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AZAuBQJDwuqL1ZqHj7ixQb",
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
        "inputTokens": 889,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41161,
    "cacheReadInputTokens": 41161,
    "cacheWriteInputTokenCount": 889,
    "cacheWriteInputTokens": 889,
    "inputTokens": 1,
    "outputTokens": 13317,
    "serverToolUsage": {},
    "totalTokens": 55368
  },
  "metrics": {
    "latencyMs": 101001
  }
}
````

### Model text, verbatim

الآن لديّ جميع البيانات اللازمة. لأبدأ بإجراء التحليل الكامل ثم حفظ الملفات.

**ملخص البيانات المطبوعة:**
- الإيرادات: 70,000,000 درهم
- إجمالي النفقات: 57,240,000 درهم
- الدخل المحاسبي (أ)-(ب): 12,760,000 درهم
- مجموع التعديلات: 700,000+600,000+200,000+250,000+700,000+20,000+2,000,000+1,000,000+1,000,000 = 6,470,000
- الدخل الخاضع للضريبة: 19,230,000 درهم
- ضريبة الشركات: 1,696,950 درهم

**التحقق الحسابي:**
- 12,760,000 + 6,470,000 = 19,230,000 ✓
- 9% × (19,230,000 - 375,000) = 9% × 18,855,000 = 1,696,950 ✓

**تحقق من مجموع النفقات المنشور (57,240,000):**

دعنا نجمع النفقات يدوياً:
- تكلفة السلع المباعة: 23,000,000
- رواتب الموظفين: 10,500,00 ← **ملاحظة: مطبوع "10,500,00" (6 خانات فقط) وليس "10,500,000"** — هذا إشكال طباعي
- رواتب أعضاء مجلس الإدارة: 5,000,000
- تكلفة الموظف المشترك: 2,000,000 (فرعي) → إجمالي رواتب فرعي: 17,500,000
- استحقاقات العمل عن بُعد: 500,000 (فرعي: -)
- ضرائب محلية: 500,000
- رخصة برمجيات: 900,000
- معدات طبية: 700,000
- مشتريات للشركة التابعة: 700,000 (فرعي) → إجمالي مشتريات أخرى: 2,300,000
- سفر عمل: 50,000 (فرعي)، عطلات: 20,000 (فرعي) → إجمالي سفر: 70,000
- ترفيه موظفين: 900,000، شركاء أعمال: 500,000، أسر مساهمين: 200,000 (فرعي) → إجمالي ترفيه: 1,600,000
- تبرعات جهات نفع عام: 500,000، لآخرين: 700,000 (فرعي) → إجمالي: 1,200,000
- غرامات سرعة: 20,000، إخلال بعقود: 600,000، تعويضات عملاء: 900,000، أتعاب مهنية: 400,000 (فرعي) → إجمالي: 1,920,000
- رشوة: 2,000,000
- إيجار: 900,000
- ضريبة مدخلات: 150,000
- اشتراكات معاشات: 3,000,000
- نفقات قبل التأسيس: 500,000
- مخصص ديون معدومة: 500,000
- مخصص ضمانات: 600,000
- مخصص غرامات: 1,000,000

الجمع: 23,000,000 + 17,500,000 + 500,000 + 500,000 + 2,300,000 + 70,000 + 1,600,000 + 1,200,000 + 1,920,000 + 2,000,000 + 900,000 + 150,000 + 3,000,000 + 500,000 + 500,000 + 600,000 + 1,000,000 = **57,240,000** ✓ (إذا اعتبرنا رواتب الموظفين 10,500,000)

الآن أحفظ الملفات:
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

````json
[
  {
    "content": [
      {
        "text": "الآن لديّ جميع البيانات اللازمة. لأبدأ بإجراء التحليل الكامل ثم حفظ الملفات.\n\n**ملخص البيانات المطبوعة:**\n- الإيرادات: 70,000,000 درهم\n- إجمالي النفقات: 57,240,000 درهم\n- الدخل المحاسبي (أ)-(ب): 12,760,000 درهم\n- مجموع التعديلات: 700,000+600,000+200,000+250,000+700,000+20,000+2,000,000+1,000,000+1,000,000 = 6,470,000\n- الدخل الخاضع للضريبة: 19,230,000 درهم\n- ضريبة الشركات: 1,696,950 درهم\n\n**التحقق الحسابي:**\n- 12,760,000 + 6,470,000 = 19,230,000 ✓\n- 9% × (19,230,000 - 375,000) = 9% × 18,855,000 = 1,696,950 ✓\n\n**تحقق من مجموع النفقات المنشور (57,240,000):**\n\nدعنا نجمع النفقات يدوياً:\n- تكلفة السلع المباعة: 23,000,000\n- رواتب الموظفين: 10,500,00 ← **ملاحظة: مطبوع \"10,500,00\" (6 خانات فقط) وليس \"10,500,000\"** — هذا إشكال طباعي\n- رواتب أعضاء مجلس الإدارة: 5,000,000\n- تكلفة الموظف المشترك: 2,000,000 (فرعي) → إجمالي رواتب فرعي: 17,500,000\n- استحقاقات العمل عن بُعد: 500,000 (فرعي: -)\n- ضرائب محلية: 500,000\n- رخصة برمجيات: 900,000\n- معدات طبية: 700,000\n- مشتريات للشركة التابعة: 700,000 (فرعي) → إجمالي مشتريات أخرى: 2,300,000\n- سفر عمل: 50,000 (فرعي)، عطلات: 20,000 (فرعي) → إجمالي سفر: 70,000\n- ترفيه موظفين: 900,000، شركاء أعمال: 500,000، أسر مساهمين: 200,000 (فرعي) → إجمالي ترفيه: 1,600,000\n- تبرعات جهات نفع عام: 500,000، لآخرين: 700,000 (فرعي) → إجمالي: 1,200,000\n- غرامات سرعة: 20,000، إخلال بعقود: 600,000، تعويضات عملاء: 900,000، أتعاب مهنية: 400,000 (فرعي) → إجمالي: 1,920,000\n- رشوة: 2,000,000\n- إيجار: 900,000\n- ضريبة مدخلات: 150,000\n- اشتراكات معاشات: 3,000,000\n- نفقات قبل التأسيس: 500,000\n- مخصص ديون معدومة: 500,000\n- مخصص ضمانات: 600,000\n- مخصص غرامات: 1,000,000\n\nالجمع: 23,000,000 + 17,500,000 + 500,000 + 500,000 + 2,300,000 + 70,000 + 1,600,000 + 1,200,000 + 1,920,000 + 2,000,000 + 900,000 + 150,000 + 3,000,000 + 500,000 + 500,000 + 600,000 + 1,000,000 = **57,240,000** ✓ (إذا اعتبرنا رواتب الموظفين 10,500,000)\n\nالآن أحفظ الملفات:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "case1-company-waw-review-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة مراجعة حسابات – دراسة الحالة (1): الشركة (و)\\n**المصدر:** دليل تحديد الدخل الخاضع للضريبة CTGDTI1، هيئة الضرائب الإماراتية\\n**الصفحات المرجعية:** ص49–58 من الوثيقة\\n**الفترة الضريبية:** السنة الميلادية 2024\\n**العملة:** AED (درهم إماراتي)\\n\\n---\\n\\n## 1. خلفية الحالة\\n\\nالشركة (و) شركة مُقيمة ضريبياً في الدولة تعمل في قطاع الرعاية الصحية، تأسست في 1 يناير 2024، تُعدّ قوائمها المالية على أساس الاستحقاق وتعتمد السنة الميلادية فترةً ضريبية. لديها شركة تابعة مملوكة بالكامل (الشركة ف) وهي جهة نفع عام مؤهلة ومعفاة. تُوجد موظفة مشتركة (الآنسة ك) تقضي 70% من وقتها في أعمال الشركة (و) و30% في الشركة (ف).\\n[AE-INCOME-GUIDE#p49:L6-L15]\\n\\n---\\n\\n## 2. الحسابات المنشورة (كما وردت في الوثيقة)\\n\\n| البند | المبلغ (درهم) |\\n|---|---|\\n| إيرادات المبيعات | 70,000,000 |\\n| **إجمالي الإيرادات (أ)** | **70,000,000** |\\n| إجمالي النفقات (ب) | (57,240,000) |\\n| **الدخل المحاسبي (أ)−(ب)** | **12,760,000** |\\n\\n[AE-INCOME-GUIDE#p49:L18-L19] [AE-INCOME-GUIDE#p50:L32] [AE-INCOME-GUIDE#p51:L1]\\n\\n### 2.1 جدول تفصيل النفقات المنشور\\n\\n| رقم | البند | المبلغ الفرعي | الإجمالي الفرعي |\\n|---|---|---|---|\\n| 1 | تكلفة السلع المباعة | — | (23,000,000) |\\n| 2أ | رواتب الموظفين *(انظر تنبيه الطباعة)* | (10,500,000)\\\\* | — |\\n| 2ب | رواتب أعضاء مجلس الإدارة (مساهمون) | (5,000,000) | — |\\n| 2ج | تكلفة الموظف المشترك (آنسة ك) | (2,000,000) | (17,500,000) |\\n| 3 | استحقاقات العمل عن بُعد | — | (500,000) |\\n| 4 | الضرائب المحلية (عقارية + بلدية) | — | (500,000) |\\n| 5أ | رخصة برمجيات (سنة واحدة) | (900,000) | — |\\n| 5ب | معدات طبية منخفضة التكلفة | (700,000) | — |\\n| 5ج | مشتريات للشركة التابعة | (700,000) | (2,300,000) |\\n| 6أ | نفقات سفر خلال أيام العمل | (50,000) | — |\\n| 6ب | نفقات سفر خلال أيام العطلات | (20,000) | (70,000) |\\n| 7أ | ترفيه الموظفين | (900,000) | — |\\n| 7ب | ترفيه شركاء الأعمال | (500,000) | — |\\n| 7ج | ترفيه أسر المساهمين | (200,000) | (1,600,000) |\\n| 8أ | تبرعات لجهات نفع عام مؤهلة | (500,000) | — |\\n| 8ب | تبرعات لأشخاص آخرين | (700,000) | (1,200,000) |\\n| 9أ | غرامات السرعة للموظفين | (20,000) | — |\\n| 9ب | إخلال بعقود العملاء | (600,000) | — |\\n| 9ج | تعويضات العملاء | (900,000) | — |\\n| 9د | أتعاب مهنية (دفاع قانوني) | (400,000) | (1,920,000) |\\n| 10 | رشوة مدفوعة لموظف عميل | — | (2,000,000) |\\n| 11 | إيجار مكاتب (مدفوع لمساهم) | — | (900,000) |\\n| 12 | ضريبة القيمة المضافة غير القابلة للاسترداد | — | (150,000) |\\n| 13 | اشتراكات صندوق معاشات خاص (*)  | — | (3,000,000) |\\n| 14 | نفقات ما قبل التأسيس (مسددة للمساهمين) | — | (500,000) |\\n| 15 | مخصص الديون المعدومة | — | (500,000) |\\n| 16 | مخصص الضمانات المقدمة للعملاء | — | (600,000) |\\n| 17 | مخصص الغرامات والعقوبات المالية | — | (1,000,000) |\\n| | **إجمالي النفقات (ب)** | | **(57,240,000)** |\\n\\n*(*) تُشير الوثيقة إلى أن 1,000,000 درهم من أصل 3,000,000 درهم غير مدفوع خلال 2024.*\\n[AE-INCOME-GUIDE#p49:L20-L29] [AE-INCOME-GUIDE#p50:L1-L32] [AE-INCOME-GUIDE#p51:L2-L3]\\n\\n---\\n\\n## 3. جدول التعديلات الضريبية المنشور\\n\\n| # | التعديل | المبلغ المُضاف (درهم) | المادة | الفقرة التوضيحية |\\n|---|---|---|---|---|\\n| T1 | مشتريات غير متكبدة لأغراض الأعمال (للشركة التابعة – لم تُردّ) | 700,000 | المادة 28 | 5.3.3 |\\n| T2 | نفقات متكبدة لأكثر من غرض (30% من راتب آنسة ك) | 600,000 | المادة 28 | 5.3.4 |\\n| T3 | ترفيه أسر المساهمين (غير متكبد لأغراض أعمال) | 200,000 | المادة 28 | 5.3.3 |\\n| T4 | 50% من ترفيه شركاء الأعمال (محدود الخصم) | 250,000 | المادة 32 البند 1 | 5.3.5 |\\n| T5 | تبرعات لأشخاص غير جهات نفع عام مؤهلة | 700,000 | المادة 33 البند 1 | 5.3.6 |\\n| T6 | غرامات السرعة (غير قابلة للخصم) | 20,000 | المادة 33 البند 2 | 5.3.7 |\\n| T7 | رشوة لموظف عميل (دفعة غير مشروعة) | 2,000,000 | المادة 33 البند 3 | 5.3.8 |\\n| T8 | اشتراكات معاشات غير مدفوعة | 1,000,000 | المادة 5 ق.و.115/2023 | 5.3.11 |\\n| T9 | مخصص الغرامات والعقوبات المالية (غير قابلة للخصم) | 1,000,000 | المادة 33 البند 2 | 5.3.13 |\\n| | **مجموع التعديلات** | **6,470,000** | | |\\n\\n[AE-INCOME-GUIDE#p51:L10-L24]\\n\\n---\\n\\n## 4. حساب الدخل الخاضع للضريبة وضريبة الشركات\\n\\n```\\nالدخل المحاسبي                              12,760,000\\nيُضاف: مجموع التعديلات الضريبية            + 6,470,000\\n───────────────────────────────────────────────────────\\nالدخل الخاضع للضريبة                       19,230,000\\n\\nضريبة الشركات:\\n  0% على أول       375,000  =        0\\n  9% على الباقي  18,855,000  = 1,696,950\\n───────────────────────────────────────────────────────\\nضريبة الشركات المستحقة الدفع               1,696,950\\n```\\n\\n[AE-INCOME-GUIDE#p51:L25-L28]\\n\\n### 4.1 التحقق الحسابي (إعادة الاحتساب)\\n\\n| العملية | النتيجة | تطابق مع المنشور؟ |\\n|---|---|---|\\n| 70,000,000 − 57,240,000 | 12,760,000 | ✅ نعم |\\n| 12,760,000 + 6,470,000 | 19,230,000 | ✅ نعم |\\n| 9% × (19,230,000 − 375,000) = 9% × 18,855,000 | 1,696,950 | ✅ نعم |\\n\\n---\\n\\n## 5. مراجعة بنود النفقات: ربط كل بند بالحكم والواقعة\\n\\n### 5.1 البنود القابلة للخصم (لا تعديل)\\n\\n| البند | المبلغ | الحكم والسند |\\n|---|---|---|\\n| تكلفة السلع المباعة | 23,000,000 | متكبدة كلياً لأغراض الأعمال — م.28 ب.1 |\\n| رواتب الموظفين | 10,500,000 | متكبدة كلياً لأغراض الأعمال — م.28 ب.1 [AE-INCOME-GUIDE#p52:L5-L13] |\\n| رواتب مجلس الإدارة (مساهمون) | 5,000,000 | عقد عمل بالسعر المحايد، بصفة مديرين لا مساهمين — م.28 ب.1 [AE-INCOME-GUIDE#p52:L6-L13] |\\n| الجزء المخصص للشركة (و) من راتب آنسة ك (70%) | 1,400,000 | متكبد لأغراض الشركة (و) — م.28 ب.1 [AE-INCOME-GUIDE#p54:L9-L10] |\\n| استحقاقات العمل عن بُعد | 500,000 | تكبدت كلياً لأغراض الأعمال — م.28 ب.1 [AE-INCOME-GUIDE#p52:L15-L19] |\\n| الضرائب المحلية (عقارية + بلدية) | 500,000 | ليست ضريبة شركات — م.28 ب.1 + م.33 ب.6 [AE-INCOME-GUIDE#p52:L20-L25] |\\n| رخصة برمجيات (سنة) | 900,000 | نفقات إيرادات لا رأسمالية — م.28 ب.1 [AE-INCOME-GUIDE#p53:L9-L10] |\\n| معدات طبية منخفضة التكلفة | 700,000 | تُعامل محاسبياً كمصروف، قابلة للخصم في سنة التكبد [AE-INCOME-GUIDE#p53:L4-L8] |\\n| سفر الموظفين (بما في ذلك أيام العطل) | 70,000 | مكافأة للموظفين = غرض أعمال، بالسعر المحايد — م.28 ب.1 [AE-INCOME-GUIDE#p54:L1-L4] |\\n| ترفيه الموظفين | 900,000 | قابل للخصم 100% — م.32 [AE-INCOME-GUIDE#p54:L16] |\\n| 50% من ترفيه شركاء الأعمال | 250,000 | القابل للخصم = 50% × 500,000 — م.32 ب.1 [AE-INCOME-GUIDE#p54:L17] |\\n| تبرعات لجهات نفع عام مؤهلة | 500,000 | مسموح بخصمه — م.33 ب.1 [AE-INCOME-GUIDE#p54:L24-L26] |\\n| إخلال بعقود العملاء + تعويضات + أتعاب دفاع قانوني | 1,900,000 | تعويضات عمليات اعتيادية — م.33 ب.2 [AE-INCOME-GUIDE#p55:L14-L19] |\\n| إيجار مكاتب (مساهم) | 900,000 | بالقيمة السوقية — م.36 ب.1 و2 [AE-INCOME-GUIDE#p56:L4-L6] |\\n| ضريبة القيمة المضافة غير القابلة للاسترداد | 150,000 | تكلفة دائمة للأعمال — م.28 ب.1 [AE-INCOME-GUIDE#p56:L9-L12] |\\n| 2,000,000 درهم مدفوعة من صندوق المعاشات | 2,000,000 | ضمن حد 15% — م.5 ق.و.115/2023 [AE-INCOME-GUIDE#p57:L1-L4] |\\n| نفقات ما قبل التأسيس | 500,000 | مسددة في السنة الأولى، قابلة للخصم — م.28 ب.1 [AE-INCOME-GUIDE#p57:L8-L11] |\\n| مخصص الديون المعدومة | 500,000 | مخصص وفق معايير IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L22] |\\n| مخصص الضمانات للعملاء | 600,000 | مخصص وفق IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L23-L24] |\\n\\n### 5.2 البنود غير القابلة للخصم (مُضافة)\\n\\n| البند | المبلغ المتكبد | المبلغ المضاف | الحكم |\\n|---|---|---|---|\\n| مشتريات للشركة التابعة (لم تُردّ) | 700,000 | 700,000 | م.28 ف.أ ب.2 — لم تُتكبد لأغراض الشركة (و) [AE-INCOME-GUIDE#p53:L14-L16] |\\n| 30% من راتب آنسة ك (للشركة ف) | 2,000,000 | 600,000 | م.28 ب.1 — جزء متعلق بالشركة (ف) [AE-INCOME-GUIDE#p54:L6-L12] |\\n| ترفيه أسر المساهمين | 200,000 | 200,000 | م.28 — غير متكبد لأغراض أعمال [AE-INCOME-GUIDE#p53:L19-L20] |\\n| 50% من ترفيه شركاء الأعمال | 500,000 | 250,000 | م.32 ب.1 — حد 50% [AE-INCOME-GUIDE#p54:L17] |\\n| تبرعات لأشخاص غير جهات نفع عام | 700,000 | 700,000 | م.33 ب.1 [AE-INCOME-GUIDE#p54:L26-L27] |\\n| غرامات السرعة | 20,000 | 20,000 | م.33 ب.2 — عقوبة ناجمة عن مخالفة قانون [AE-INCOME-GUIDE#p55:L10-L12] |\\n| رشوة | 2,000,000 | 2,000,000 | م.33 ب.3 — دفعة غير مشروعة [AE-INCOME-GUIDE#p55:L21-L25] |\\n| اشتراكات معاشات غير مدفوعة | 3,000,000 | 1,000,000 | م.5 ق.و.115/2023 — شرط الدفع الفعلي [AE-INCOME-GUIDE#p57:L1-L4] |\\n| مخصص الغرامات والعقوبات | 1,000,000 | 1,000,000 | م.33 ب.2 — المخصص لنفقة غير قابلة للخصم [AE-INCOME-GUIDE#p57:L25-L27] [AE-INCOME-GUIDE#p58:L1-L2] |\\n\\n---\\n\\n## 6. تنبيهات بشأن الاتساق الحسابي والبيانات المطبوعة\\n\\n### 6.1 خطأ طباعي في رقم رواتب الموظفين\\n\\n**البيان المطبوع:** `()10,500,00` (6 خانات — سبعة أصفار مفقودة)\\n**الرقم الصحيح استدلالاً:** 10,500,000 درهم\\n\\n**مسوّغ الاستدلال:**\\n- الإجمالي الفرعي للرواتب مُدرج في الوثيقة بـ 17,500,000 درهم [AE-INCOME-GUIDE#p49:L27]\\n- هذا الإجمالي يساوي: (أ) رواتب موظفين + (ب) 5,000,000 مجلس إدارة + (ج) 2,000,000 موظف مشترك\\n  → إذن: رواتب الموظفين = 17,500,000 − 5,000,000 − 2,000,000 = **10,500,000**\\n- جمع جميع بنود النفقات يُعطي إجمالياً يطابق 57,240,000 إذا استُخدم 10,500,000 وليس 10,500,00.\\n- يُعدّ هذا تصحيحاً استدلالياً وليس بياناً مطبوعاً.\\n\\n### 6.2 بند استحقاقات العمل عن بُعد: المبلغ الفرعي صفر\\n\\nيظهر في الجدول `500,000 - ()` أي المبلغ الفرعي المُقابل هو شرطة (-)، مما يعني أنه لم يُحتسب ضمن أي مجموعة فرعية مع بنود أخرى، بل أُدرج منفرداً. يتوافق ذلك مع الفقرة التوضيحية 5.3.1(ب) التي تؤكد خصمه بالكامل.\\n[AE-INCOME-GUIDE#p49:L29]\\n\\n### 6.3 مجموع التعديلات — تنبيه حول التقريب\\n\\nجمع التعديلات التسعة المنشورة:\\n700,000 + 600,000 + 200,000 + 250,000 + 700,000 + 20,000 + 2,000,000 + 1,000,000 + 1,000,000 = **6,470,000**\\n\\nوالتحقق: 12,760,000 + 6,470,000 = 19,230,000 ✅\\n\\nلا توجد تناقض في مجاميع التعديلات.\\n\\n### 6.4 ملاحظة حول مخصص الغرامات والعقوبات\\n\\nالوثيقة تُعرّف المخصص بـ 1,000,000 درهم باعتباره توقعاً لغرامات مستقبلية من الهيئة التنظيمية للرعاية الصحية. الحكم: غير قابل للخصم لأن النفقة الأصلية (الغرامات) غير مسموح بخصمها، بصرف النظر عن شكلها (مخصص أم مدفوع). يربط الدليل هذا بالمادة 33 وليس بشروط صرف المبلغ.\\n[AE-INCOME-GUIDE#p57:L25-L27]\\n\\n### 6.5 ملاحظة حول اشتراكات صندوق المعاشات: التمييز بين المدفوع وغير المدفوع\\n\\nمبلغ 3,000,000 المتكبد محاسبياً ينقسم إلى:\\n- 2,000,000 مدفوع فعلاً → قابل للخصم (ضمن حد 15%)\\n- 1,000,000 غير مدفوع → يُضاف (T8)\\n\\nالوثيقة لا تُبيّن كيفية التحقق من التزام الـ15% لكل موظف على حدة؛ هذا جانب يحتاج تحققاً بمستندات الرواتب الفعلية.\\n[AE-INCOME-GUIDE#p51:L2-L3] [AE-INCOME-GUIDE#p57:L1-L4]\\n\\n---\\n\\n## 7. ملخص تنفيذي\\n\\n| البند | المبلغ (AED) |\\n|---|---|\\n| الإيرادات | 70,000,000 |\\n| النفقات (كما في القوائم) | (57,240,000) |\\n| الدخل المحاسبي | 12,760,000 |\\n| مجموع التعديلات الضريبية | +6,470,000 |\\n| الدخل الخاضع للضريبة | 19,230,000 |\\n| ضريبة الشركات (0% حتى 375,000 ثم 9%) | 1,696,950 |\\n\\n**جميع الأرقام الرئيسية تتوافق حسابياً مع ما هو منشور في الوثيقة.**\\n**التصحيح الاستدلالي الوحيد:** رقم رواتب الموظفين ظهر 10,500,00 (خطأ طباعي) والصحيح استدلالياً 10,500,000.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"year\\\": 2024,\\n  \\\"currency\\\": \\\"AED\\\",\\n  \\\"revenue_aed\\\": 70000000,\\n  \\\"expenses_aed\\\": 57240000,\\n  \\\"accounting_income_aed\\\": 12760000,\\n  \\\"total_addbacks_aed\\\": 6470000,\\n  \\\"taxable_income_aed\\\": 19230000,\\n  \\\"corporate_tax_aed\\\": 1696950,\\n  \\\"expenses_review\\\": [\\n    {\\n      \\\"item\\\": \\\"تكلفة السلع المباعة\\\",\\n      \\\"amount_aed\\\": 23000000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً وحصرياً لأغراض الأعمال — قابلة للخصم\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L21-L21\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"رواتب الموظفين (** خطأ طباعي: مطبوع 10,500,00 والصحيح استدلالياً 10,500,000)\\\",\\n      \\\"amount_aed\\\": 10500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً لأغراض الأعمال — قابلة للخصم. الرقم المطبوع يحتوي على خطأ طباعي (10,500,00 بدلاً من 10,500,000) والقيمة المستدل عليها من الإجمالي الفرعي 17,500,000\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L25-L27\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"رواتب أعضاء مجلس الإدارة (مساهمون)\\\",\\n      \\\"amount_aed\\\": 5000000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"عقد عمل رسمي بالسعر المحايد بصفة مديرين تنفيذيين لا مساهمين — قابل للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L6-L13\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"تكلفة الموظف المشترك (آنسة ك) — الإجمالي\\\",\\n      \\\"amount_aed\\\": 2000000,\\n      \\\"adjustment_aed\\\": 600000,\\n      \\\"reason_ar\\\": \\\"70% (1,400,000) متعلق بالشركة (و) قابل للخصم. 30% (600,000) متعلق بالشركة (ف) — غير قابل للخصم ويُضاف. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L6-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"استحقاقات العمل عن بُعد\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً لأغراض الأعمال (تجهيز مكاتب منزلية + مرافق) — قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L15-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"الضرائب المحلية (عقارية + بلدية)\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"ليست ضريبة شركات؛ نفقة عمل اعتيادية — قابلة للخصم. م.28 ب.1 + م.33 ب.6\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L20-L25\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"رخصة برمجيات (سنة واحدة)\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"نفقة إيرادات لا رأسمالية (لا ميزة دائمة) — قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L9-L10\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"معدات طبية منخفضة التكلفة (عمر سنتان)\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"سياسة محاسبية بعدم الرسملة؛ تُكبد في سنة التكبد — قابلة للخصم في 2024. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L4-L8\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"مشتريات للشركة التابعة (لم تُردّ)\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 700000,\\n      \\\"reason_ar\\\": \\\"لم تُتكبد لأغراض أعمال الشركة (و) وبافتراض عدم السداد — غير قابلة للخصم. م.28 ف.أ ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L14-L16\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"نفقات سفر الموظفين (بما في ذلك أيام العطل)\\\",\\n      \\\"amount_aed\\\": 70000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"الإجمالي يُعدّ مكافأة للموظفين = غرض أعمال بالسعر المحايد — قابل للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L1-L4\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"ترفيه الموظفين\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"خصم 100% — م.32\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L16-L16\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"ترفيه شركاء الأعمال\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 250000,\\n      \\\"reason_ar\\\": \\\"50% فقط قابل للخصم (250,000)؛ النصف الآخر (250,000) يُضاف. م.32 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L17-L17\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"ترفيه أسر المساهمين\\\",\\n      \\\"amount_aed\\\": 200000,\\n      \\\"adjustment_aed\\\": 200000,\\n      \\\"reason_ar\\\": \\\"غير متكبد لأغراض أعمال الشركة (و) — يُضاف بالكامل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L19-L20\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"تبرعات لجهات نفع عام مؤهلة\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مسموح بخصمه — م.33 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L24-L26\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"تبرعات وهدايا لأشخاص آخرين\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 700000,\\n      \\\"reason_ar\\\": \\\"غير قابلة للخصم — مقدمة لأشخاص ليسوا جهات نفع عام مؤهلة. م.33 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L26-L27\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"غرامات السرعة (موظفون)\\\",\\n      \\\"amount_aed\\\": 20000,\\n      \\\"adjustment_aed\\\": 20000,\\n      \\\"reason_ar\\\": \\\"غرامة ناجمة عن مخالفة قانون — غير قابلة للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L10-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"إخلال بعقود العملاء\\\",\\n      \\\"amount_aed\\\": 600000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تعويض ناجم عن عمليات اعتيادية — قابل للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L16-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"تعويضات العملاء\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تعويض ناجم عن عمليات اعتيادية — قابل للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L16-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"أتعاب مهنية (دفاع قانوني في دعاوى العملاء)\\\",\\n      \\\"amount_aed\\\": 400000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"أتعاب دفاعية لعمليات اعتيادية — قابلة للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L17-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"رشوة مدفوعة لموظف عميل\\\",\\n      \\\"amount_aed\\\": 2000000,\\n      \\\"adjustment_aed\\\": 2000000,\\n      \\\"reason_ar\\\": \\\"دفعة غير مشروعة لاستمالة موظف — غير قابلة للخصم بصرف النظر عن غرض الأعمال. م.33 ب.3\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L23-L25\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"إيجار مكاتب (مدفوع لمساهم)\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"بالقيمة السوقية لأغراض أعمال — قابل للخصم. م.36 ب.1-2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p56:L4-L6\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"ضريبة القيمة المضافة غير القابلة للاسترداد\\\",\\n      \\\"amount_aed\\\": 150000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تكلفة دائمة على نفقة أعمال مؤهلة — قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p56:L9-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"اشتراكات صندوق معاشات خاص — إجمالي 3,000,000\\\",\\n      \\\"amount_aed\\\": 3000000,\\n      \\\"adjustment_aed\\\": 1000000,\\n      \\\"reason_ar\\\": \\\"المدفوع (2,000,000) قابل للخصم ضمن حد 15%. غير المدفوع (1,000,000) يُضاف — شرط الدفع الفعلي خلال الفترة الضريبية. م.5 ق.و.115/2023\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L1-L4\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"نفقات ما قبل التأسيس (مسددة للمساهمين)\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"قُيّدت في السنة الأولى وفق IFRS — قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L8-L11\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"مخصص الديون المعدومة\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مخصص وفق IFRS لنفقة قابلة للخصم — لا تعديل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L22-L22\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"مخصص الضمانات المقدمة للعملاء\\\",\\n      \\\"amount_aed\\\": 600000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مخصص وفق IFRS لنفقة قابلة للخصم (ضمانات على معدات طبية) — لا تعديل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L23-L24\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"مخصص الغرامات والعقوبات المالية\\\",\\n      \\\"amount_aed\\\": 1000000,\\n      \\\"adjustment_aed\\\": 1000000,\\n      \\\"reason_ar\\\": \\\"مخصص لنفقة غير قابلة للخصم (غرامات) — يُضاف بالكامل. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L25-L27\\\"\\n    }\\n  ],\\n  \\\"data_issues\\\": [\\n    {\\n      \\\"issue_id\\\": \\\"DI-01\\\",\\n      \\\"item\\\": \\\"رواتب الموظفين\\\",\\n      \\\"printed_value\\\": \\\"10,500,00\\\",\\n      \\\"inferred_value\\\": 10500000,\\n      \\\"type\\\": \\\"خطأ طباعي — رقم منشور بست خانات بدلاً من سبع\\\",\\n      \\\"evidence\\\": \\\"الإجمالي الفرعي المنشور للرواتب = 17,500,000 = 10,500,000 + 5,000,000 + 2,000,000؛ وإجمالي النفقات 57,240,000 يتحقق فقط باستخدام 10,500,000\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L25-L27\\\",\\n      \\\"needs_verification\\\": true\\n    },\\n    {\\n      \\\"issue_id\\\": \\\"DI-02\\\",\\n      \\\"item\\\": \\\"التحقق من حد 15% لصندوق المعاشات\\\",\\n      \\\"printed_value\\\": \\\"2,000,000 مدفوع ضمن الحد — بحسب الوثيقة\\\",\\n      \\\"inferred_value\\\": null,\\n      \\\"type\\\": \\\"بيان إجمالي دون تفصيل الموظفين الفرديين\\\",\\n      \\\"evidence\\\": \\\"الوثيقة تؤكد أن 2,000,000 ضمن حد 15% لكنها لا تُفصّل كيفية احتسابه لكل موظف على حدة\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L1-L4\\\",\\n      \\\"needs_verification\\\": true\\n    },\\n    {\\n      \\\"issue_id\\\": \\\"DI-03\\\",\\n      \\\"item\\\": \\\"مشتريات الشركة التابعة — افتراض عدم السداد\\\",\\n      \\\"printed_value\\\": \\\"700,000 تُضاف\\\",\\n      \\\"inferred_value\\\": null,\\n      \\\"type\\\": \\\"التعديل مشروط بعدم سداد الشركة التابعة للمبلغ\\\",\\n      \\\"evidence\\\": \\\"الوثيقة تصرح صراحةً بأن التعديل على افتراض عدم سداد الشركة التابعة؛ إذا سدّدت جزءاً فالتعديل يتغير\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L14-L18\\\",\\n      \\\"needs_verification\\\": false\\n    }\\n  ]\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AZAuBQJDwuqL1ZqHj7ixQb",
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
          "toolUseId": "tooluse_AZAuBQJDwuqL1ZqHj7ixQb",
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 55432,
    "output_tokens": 11543,
    "total_tokens": 66975,
    "provider_total_tokens": 66975,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42050,
    "cache_write_input_tokens": 13381
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 85.6166529889997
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
              "request_id": "case1-waw-review-v1",
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة مراجعة حسابات - دراسة الحالة (1): الشركة (و)\\n\\n**المصدر:** دليل تحديد الدخل الخاضع للضريبة CTGDTI1\\n**الصفحات المرجعية:** ص49-58 من الوثيقة\\n**الفترة الضريبية:** السنة الميلادية 2024\\n**العملة:** AED (درهم اماراتي)\\n\\n---\\n\\n## 1. خلفية الحالة\\n\\nالشركة (و) شركة مقيمة ضريبياً في الدولة تعمل في قطاع الرعاية الصحية، تاسست في 1 يناير 2024، تُعدّ قوائمها المالية على اساس الاستحقاق وتعتمد السنة الميلادية فترةً ضريبية. لديها شركة تابعة مملوكة بالكامل (الشركة ف) وهي جهة نفع عام مؤهلة ومعفاة. توجد موظفة مشتركة (الانسة ك) تقضي 70% من وقتها في اعمال الشركة (و) و30% في الشركة (ف).\\n[AE-INCOME-GUIDE#p49:L6-L15]\\n\\n---\\n\\n## 2. الحسابات المنشورة (كما وردت في الوثيقة)\\n\\n| البند | المبلغ (درهم) |\\n|---|---|\\n| ايرادات المبيعات | 70,000,000 |\\n| **اجمالي الايرادات (ا)** | **70,000,000** |\\n| اجمالي النفقات (ب) | (57,240,000) |\\n| **الدخل المحاسبي (ا)-(ب)** | **12,760,000** |\\n\\n[AE-INCOME-GUIDE#p49:L18-L19] [AE-INCOME-GUIDE#p50:L32] [AE-INCOME-GUIDE#p51:L1]\\n\\n---\\n\\n## 3. جدول تفصيل النفقات المنشور\\n\\n| # | البند | المبلغ الفرعي | الاجمالي الفرعي |\\n|---|---|---|---|\\n| 1 | تكلفة السلع المباعة | - | (23,000,000) |\\n| 2a | رواتب الموظفين (*انظر تنبيه DI-01*) | (10,500,000)* | - |\\n| 2b | رواتب اعضاء مجلس الادارة (مساهمون) | (5,000,000) | - |\\n| 2c | تكلفة الموظف المشترك (انسة ك) | (2,000,000) | (17,500,000) |\\n| 3 | استحقاقات العمل عن بُعد | - | (500,000) |\\n| 4 | الضرائب المحلية (عقارية + بلدية) | - | (500,000) |\\n| 5a | رخصة برمجيات (سنة واحدة) | (900,000) | - |\\n| 5b | معدات طبية منخفضة التكلفة | (700,000) | - |\\n| 5c | مشتريات للشركة التابعة | (700,000) | (2,300,000) |\\n| 6a | نفقات سفر خلال ايام العمل | (50,000) | - |\\n| 6b | نفقات سفر خلال ايام العطلات | (20,000) | (70,000) |\\n| 7a | ترفيه الموظفين | (900,000) | - |\\n| 7b | ترفيه شركاء الاعمال | (500,000) | - |\\n| 7c | ترفيه اسر المساهمين | (200,000) | (1,600,000) |\\n| 8a | تبرعات لجهات نفع عام مؤهلة | (500,000) | - |\\n| 8b | تبرعات لاشخاص اخرين | (700,000) | (1,200,000) |\\n| 9a | غرامات السرعة للموظفين | (20,000) | - |\\n| 9b | اخلال بعقود العملاء | (600,000) | - |\\n| 9c | تعويضات العملاء | (900,000) | - |\\n| 9d | اتعاب مهنية (دفاع قانوني) | (400,000) | (1,920,000) |\\n| 10 | رشوة مدفوعة لموظف عميل | - | (2,000,000) |\\n| 11 | ايجار مكاتب (مدفوع لمساهم) | - | (900,000) |\\n| 12 | ضريبة القيمة المضافة غير القابلة للاسترداد | - | (150,000) |\\n| 13 | اشتراكات صندوق معاشات خاص (*) | - | (3,000,000) |\\n| 14 | نفقات ما قبل التاسيس (مسددة للمساهمين) | - | (500,000) |\\n| 15 | مخصص الديون المعدومة | - | (500,000) |\\n| 16 | مخصص الضمانات المقدمة للعملاء | - | (600,000) |\\n| 17 | مخصص الغرامات والعقوبات المالية | - | (1,000,000) |\\n| | **اجمالي النفقات (ب)** | | **(57,240,000)** |\\n\\n(*) يتبقى مبلغ 1,000,000 درهم غير مدفوع خلال 2024 من اصل 3,000,000.\\n[AE-INCOME-GUIDE#p49:L20-L29] [AE-INCOME-GUIDE#p50:L1-L32] [AE-INCOME-GUIDE#p51:L2-L3]\\n\\n---\\n\\n## 4. جدول التعديلات الضريبية المنشور\\n\\n| # | التعديل | المبلغ المُضاف (درهم) | المادة | الفقرة |\\n|---|---|---|---|---|\\n| T1 | مشتريات لم تتكبد لاغراض الاعمال (للشركة التابعة لم تُردّ) | 700,000 | م.28 | 5.3.3 |\\n| T2 | نفقات متكبدة لاكثر من غرض (30% من راتب انسة ك) | 600,000 | م.28 | 5.3.4 |\\n| T3 | ترفيه اسر المساهمين (غير متكبد لاغراض اعمال) | 200,000 | م.28 | 5.3.3 |\\n| T4 | 50% من ترفيه شركاء الاعمال (محدود الخصم) | 250,000 | م.32 ب.1 | 5.3.5 |\\n| T5 | تبرعات لاشخاص غير جهات نفع عام مؤهلة | 700,000 | م.33 ب.1 | 5.3.6 |\\n| T6 | غرامات السرعة (غير قابلة للخصم) | 20,000 | م.33 ب.2 | 5.3.7 |\\n| T7 | رشوة لموظف عميل (دفعة غير مشروعة) | 2,000,000 | م.33 ب.3 | 5.3.8 |\\n| T8 | اشتراكات معاشات غير مدفوعة | 1,000,000 | م.5 ق.و.115/2023 | 5.3.11 |\\n| T9 | مخصص الغرامات والعقوبات المالية | 1,000,000 | م.33 ب.2 | 5.3.13 |\\n| | **مجموع التعديلات** | **6,470,000** | | |\\n\\n[AE-INCOME-GUIDE#p51:L10-L24]\\n\\n---\\n\\n## 5. حساب الدخل الخاضع للضريبة وضريبة الشركات\\n\\nالدخل المحاسبي                    12,760,000\\nيُضاف: مجموع التعديلات الضريبية   +6,470,000\\n-------------------------------------------------\\nالدخل الخاضع للضريبة              19,230,000\\n\\nضريبة الشركات:\\n  0% على اول 375,000         =         0\\n  9% على 18,855,000          = 1,696,950\\n-------------------------------------------------\\nضريبة الشركات المستحقة الدفع   1,696,950\\n\\n[AE-INCOME-GUIDE#p51:L25-L28]\\n\\n### 5.1 التحقق الحسابي (اعادة الاحتساب)\\n\\n| العملية | النتيجة | تطابق مع المنشور؟ |\\n|---|---|---|\\n| 70,000,000 - 57,240,000 | 12,760,000 | نعم |\\n| 12,760,000 + 6,470,000 | 19,230,000 | نعم |\\n| 9% x (19,230,000 - 375,000) = 9% x 18,855,000 | 1,696,950 | نعم |\\n\\nجميع المجاميع الرئيسية متسقة مع بعضها.\\n\\n---\\n\\n## 6. مراجعة بنود النفقات: ربط كل بند بالحكم والواقعة\\n\\n### 6.1 البنود القابلة للخصم (لا تعديل)\\n\\n| البند | المبلغ | الحكم والسند |\\n|---|---|---|\\n| تكلفة السلع المباعة | 23,000,000 | متكبدة كلياً لاغراض الاعمال - م.28 ب.1 |\\n| رواتب الموظفين | 10,500,000 | متكبدة كلياً لاغراض الاعمال - م.28 ب.1 [AE-INCOME-GUIDE#p52:L5-L13] |\\n| رواتب مجلس الادارة (مساهمون) | 5,000,000 | عقد عمل بالسعر المحايد بصفة مديرين لا مساهمين - م.28 ب.1 [AE-INCOME-GUIDE#p52:L6-L13] |\\n| الجزء المخصص للشركة (و) من راتب انسة ك (70%) | 1,400,000 | متكبد لاغراض الشركة (و) - م.28 ب.1 [AE-INCOME-GUIDE#p54:L9-L10] |\\n| استحقاقات العمل عن بُعد | 500,000 | تكبدت كلياً لاغراض الاعمال - م.28 ب.1 [AE-INCOME-GUIDE#p52:L15-L19] |\\n| الضرائب المحلية | 500,000 | ليست ضريبة شركات - م.28 ب.1 + م.33 ب.6 [AE-INCOME-GUIDE#p52:L20-L25] |\\n| رخصة برمجيات (سنة) | 900,000 | نفقات ايرادات لا رأسمالية - م.28 ب.1 [AE-INCOME-GUIDE#p53:L9-L10] |\\n| معدات طبية منخفضة التكلفة | 700,000 | تُعامل محاسبياً كمصروف، قابلة للخصم في سنة التكبد [AE-INCOME-GUIDE#p53:L4-L8] |\\n| سفر الموظفين (شامل ايام العطل) | 70,000 | مكافاة للموظفين = غرض اعمال بالسعر المحايد [AE-INCOME-GUIDE#p54:L1-L4] |\\n| ترفيه الموظفين | 900,000 | قابل للخصم 100% - م.32 [AE-INCOME-GUIDE#p54:L16-L16] |\\n| 50% من ترفيه شركاء الاعمال | 250,000 | القابل للخصم = 50% x 500,000 - م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17] |\\n| تبرعات لجهات نفع عام مؤهلة | 500,000 | مسموح بخصمه - م.33 ب.1 [AE-INCOME-GUIDE#p54:L24-L26] |\\n| اخلال بعقود + تعويضات + اتعاب دفاع قانوني | 1,900,000 | تعويضات عمليات اعتيادية - م.33 ب.2 [AE-INCOME-GUIDE#p55:L14-L19] |\\n| ايجار مكاتب (مساهم) | 900,000 | بالقيمة السوقية لاغراض اعمال - م.36 ب.1-2 [AE-INCOME-GUIDE#p56:L4-L6] |\\n| ضريبة القيمة المضافة غير القابلة للاسترداد | 150,000 | تكلفة دائمة على نفقة اعمال مؤهلة - م.28 ب.1 [AE-INCOME-GUIDE#p56:L9-L12] |\\n| 2,000,000 مدفوعة من صندوق المعاشات | 2,000,000 | ضمن حد 15% - م.5 ق.و.115/2023 [AE-INCOME-GUIDE#p57:L1-L4] |\\n| نفقات ما قبل التاسيس | 500,000 | مسددة في السنة الاولى وفق IFRS - م.28 ب.1 [AE-INCOME-GUIDE#p57:L8-L11] |\\n| مخصص الديون المعدومة | 500,000 | مخصص وفق IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L22-L22] |\\n| مخصص الضمانات للعملاء | 600,000 | مخصص وفق IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L23-L24] |\\n\\n### 6.2 البنود غير القابلة للخصم (مضافة)\\n\\n| البند | المتكبد | المضاف | الحكم |\\n|---|---|---|---|\\n| مشتريات للشركة التابعة (لم تُردّ) | 700,000 | 700,000 | م.28 ف.ا ب.2 [AE-INCOME-GUIDE#p53:L14-L16] |\\n| 30% من راتب انسة ك (للشركة ف) | 2,000,000 | 600,000 | م.28 ب.1 [AE-INCOME-GUIDE#p54:L6-L12] |\\n| ترفيه اسر المساهمين | 200,000 | 200,000 | م.28 [AE-INCOME-GUIDE#p53:L19-L20] |\\n| 50% من ترفيه شركاء الاعمال | 500,000 | 250,000 | م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17] |\\n| تبرعات لاشخاص غير جهات نفع عام | 700,000 | 700,000 | م.33 ب.1 [AE-INCOME-GUIDE#p54:L26-L27] |\\n| غرامات السرعة | 20,000 | 20,000 | م.33 ب.2 [AE-INCOME-GUIDE#p55:L10-L12] |\\n| رشوة | 2,000,000 | 2,000,000 | م.33 ب.3 [AE-INCOME-GUIDE#p55:L21-L25] |\\n| اشتراكات معاشات غير مدفوعة | 3,000,000 | 1,000,000 | م.5 ق.و.115/2023 [AE-INCOME-GUIDE#p57:L1-L4] |\\n| مخصص الغرامات والعقوبات | 1,000,000 | 1,000,000 | م.33 ب.2 [AE-INCOME-GUIDE#p57:L25-L27] |\\n\\n---\\n\\n## 7. ملاحظات الاتساق الحسابي والبيانات المطبوعة\\n\\n### DI-01: خطا طباعي في رواتب الموظفين\\n\\nالبيان المطبوع: (10,500,00) - ست خانات فقط\\nالصحيح استدلالياً: (10,500,000) - سبع خانات\\n\\nمسوّغ الاستدلال:\\n- الاجمالي الفرعي للرواتب = 17,500,000 [AE-INCOME-GUIDE#p49:L27]\\n- 17,500,000 = رواتب موظفين + 5,000,000 + 2,000,000\\n- اذن: رواتب الموظفين = 17,500,000 - 5,000,000 - 2,000,000 = 10,500,000\\n- جمع جميع بنود النفقات يُعطي 57,240,000 فقط باستخدام 10,500,000\\n- هذا تصحيح استدلالي وليس بياناً مطبوعاً.\\n\\n### DI-02: التحقق من حد 15% لصندوق المعاشات\\n\\nالوثيقة تؤكد ان 2,000,000 ضمن حد 15% لكنها لا تُفصّل حساب الحد لكل موظف على حدة. يحتاج التحقق مستندات الرواتب الفردية.\\n[AE-INCOME-GUIDE#p57:L1-L4]\\n\\n### DI-03: مشتريات الشركة التابعة - اشتراطية التعديل\\n\\nالتعديل (T1 = 700,000) مشروط صراحةً بعدم سداد الشركة التابعة للمبلغ. اذا سدّدت جزءاً فالتعديل يتناقص.\\n[AE-INCOME-GUIDE#p53:L14-L18]\\n\\n---\\n\\n## 8. ملخص تنفيذي\\n\\n| البند | المبلغ (AED) |\\n|---|---|\\n| الايرادات | 70,000,000 |\\n| النفقات (كما في القوائم) | (57,240,000) |\\n| الدخل المحاسبي | 12,760,000 |\\n| مجموع التعديلات الضريبية | +6,470,000 |\\n| الدخل الخاضع للضريبة | 19,230,000 |\\n| ضريبة الشركات (0% حتى 375k ثم 9%) | 1,696,950 |\\n\\nجميع الارقام الرئيسية متسقة حسابياً مع المنشور في الوثيقة.\\nالتصحيح الاستدلالي الوحيد: رقم رواتب الموظفين مطبوع 10,500,00 والصحيح 10,500,000 (خطا طباعي - صفر مفقود).\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"year\\\": 2024,\\n  \\\"currency\\\": \\\"AED\\\",\\n  \\\"revenue_aed\\\": 70000000,\\n  \\\"expenses_aed\\\": 57240000,\\n  \\\"accounting_income_aed\\\": 12760000,\\n  \\\"total_addbacks_aed\\\": 6470000,\\n  \\\"taxable_income_aed\\\": 19230000,\\n  \\\"corporate_tax_aed\\\": 1696950,\\n  \\\"expenses_review\\\": [\\n    {\\n      \\\"item\\\": \\\"cost_of_goods_sold\\\",\\n      \\\"label_ar\\\": \\\"تكلفة السلع المباعة\\\",\\n      \\\"amount_aed\\\": 23000000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً وحصرياً لاغراض الاعمال - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L21-L21\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"employee_salaries\\\",\\n      \\\"label_ar\\\": \\\"رواتب الموظفين (خطا طباعي: مطبوع 10,500,00 والصحيح استدلالياً 10,500,000)\\\",\\n      \\\"amount_aed\\\": 10500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً لاغراض الاعمال - قابلة للخصم. الرقم المطبوع يحتوي على خطا طباعي (10,500,00 بدلاً من 10,500,000) مستدل عليه من الاجمالي الفرعي 17,500,000\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L25-L27\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"board_member_remuneration\\\",\\n      \\\"label_ar\\\": \\\"رواتب اعضاء مجلس الادارة (مساهمون)\\\",\\n      \\\"amount_aed\\\": 5000000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"عقد عمل رسمي بالسعر المحايد بصفة مديرين تنفيذيين لا مساهمين - قابل للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L6-L13\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"shared_employee_cost_miss_k\\\",\\n      \\\"label_ar\\\": \\\"تكلفة الموظف المشترك (انسة ك) - الاجمالي 2,000,000\\\",\\n      \\\"amount_aed\\\": 2000000,\\n      \\\"adjustment_aed\\\": 600000,\\n      \\\"reason_ar\\\": \\\"70% (1,400,000) متعلق بالشركة (و) قابل للخصم. 30% (600,000) متعلق بالشركة (ف) - غير قابل للخصم ويُضاف. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L6-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"remote_work_benefits\\\",\\n      \\\"label_ar\\\": \\\"استحقاقات العمل عن بُعد\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً لاغراض الاعمال (تجهيز مكاتب منزلية + مرافق) - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L15-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"local_taxes\\\",\\n      \\\"label_ar\\\": \\\"الضرائب المحلية (عقارية + بلدية)\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"ليست ضريبة شركات؛ نفقة عمل اعتيادية - قابلة للخصم. م.28 ب.1 + م.33 ب.6\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L20-L25\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"software_license_annual\\\",\\n      \\\"label_ar\\\": \\\"رخصة برمجيات (سنة واحدة)\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"نفقة ايرادات لا رأسمالية (لا ميزة دائمة) - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L9-L10\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"low_value_medical_equipment\\\",\\n      \\\"label_ar\\\": \\\"معدات طبية منخفضة التكلفة (عمر سنتان)\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"سياسة محاسبية بعدم الرسملة؛ تُكبد في سنة التكبد - قابلة للخصم في 2024. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L4-L8\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"purchases_for_subsidiary\\\",\\n      \\\"label_ar\\\": \\\"مشتريات للشركة التابعة (لم تُردّ)\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 700000,\\n      \\\"reason_ar\\\": \\\"لم تُتكبد لاغراض اعمال الشركة (و) وبافتراض عدم السداد - غير قابلة للخصم. م.28 ف.ا ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L14-L16\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"employee_travel\\\",\\n      \\\"label_ar\\\": \\\"نفقات سفر الموظفين (شامل ايام العطل)\\\",\\n      \\\"amount_aed\\\": 70000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"الاجمالي يُعدّ مكافاة للموظفين = غرض اعمال بالسعر المحايد - قابل للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L1-L4\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"entertainment_employees\\\",\\n      \\\"label_ar\\\": \\\"ترفيه الموظفين\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"خصم 100% - م.32\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L16-L16\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"entertainment_business_partners\\\",\\n      \\\"label_ar\\\": \\\"ترفيه شركاء الاعمال\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 250000,\\n      \\\"reason_ar\\\": \\\"50% فقط قابل للخصم (250,000)؛ النصف الاخر (250,000) يُضاف. م.32 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L17-L17\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"entertainment_shareholders_families\\\",\\n      \\\"label_ar\\\": \\\"ترفيه اسر المساهمين\\\",\\n      \\\"amount_aed\\\": 200000,\\n      \\\"adjustment_aed\\\": 200000,\\n      \\\"reason_ar\\\": \\\"غير متكبد لاغراض اعمال الشركة (و) - يُضاف بالكامل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L19-L20\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"donations_qualified_public_benefit\\\",\\n      \\\"label_ar\\\": \\\"تبرعات لجهات نفع عام مؤهلة\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مسموح بخصمه - م.33 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L24-L26\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"donations_others\\\",\\n      \\\"label_ar\\\": \\\"تبرعات وهدايا لاشخاص اخرين\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 700000,\\n      \\\"reason_ar\\\": \\\"غير قابلة للخصم - مقدمة لاشخاص ليسوا جهات نفع عام مؤهلة. م.33 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L26-L27\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"fines_speeding\\\",\\n      \\\"label_ar\\\": \\\"غرامات السرعة (موظفون)\\\",\\n      \\\"amount_aed\\\": 20000,\\n      \\\"adjustment_aed\\\": 20000,\\n      \\\"reason_ar\\\": \\\"غرامة ناجمة عن مخالفة قانون - غير قابلة للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L10-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"breach_of_contract\\\",\\n      \\\"label_ar\\\": \\\"اخلال بعقود العملاء\\\",\\n      \\\"amount_aed\\\": 600000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تعويض ناجم عن عمليات اعتيادية - قابل للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L16-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"customer_compensation\\\",\\n      \\\"label_ar\\\": \\\"تعويضات العملاء\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تعويض ناجم عن عمليات اعتيادية - قابل للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L16-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"legal_defense_fees\\\",\\n      \\\"label_ar\\\": \\\"اتعاب مهنية (دفاع قانوني في دعاوى العملاء)\\\",\\n      \\\"amount_aed\\\": 400000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"اتعاب دفاعية لعمليات اعتيادية - قابلة للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L17-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"bribery_payment\\\",\\n      \\\"label_ar\\\": \\\"رشوة مدفوعة لموظف عميل\\\",\\n      \\\"amount_aed\\\": 2000000,\\n      \\\"adjustment_aed\\\": 2000000,\\n      \\\"reason_ar\\\": \\\"دفعة غير مشروعة لاستمالة موظف - غير قابلة للخصم بصرف النظر عن غرض الاعمال. م.33 ب.3\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L23-L25\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"office_rent_shareholder\\\",\\n      \\\"label_ar\\\": \\\"ايجار مكاتب (مدفوع لمساهم)\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"بالقيمة السوقية لاغراض اعمال - قابل للخصم. م.36 ب.1-2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p56:L4-L6\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"irrecoverable_vat\\\",\\n      \\\"label_ar\\\": \\\"ضريبة القيمة المضافة غير القابلة للاسترداد\\\",\\n      \\\"amount_aed\\\": 150000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تكلفة دائمة على نفقة اعمال مؤهلة - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p56:L9-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"private_pension_contributions\\\",\\n      \\\"label_ar\\\": \\\"اشتراكات صندوق معاشات خاص - اجمالي 3,000,000\\\",\\n      \\\"amount_aed\\\": 3000000,\\n      \\\"adjustment_aed\\\": 1000000,\\n      \\\"reason_ar\\\": \\\"المدفوع (2,000,000) قابل للخصم ضمن حد 15%. غير المدفوع (1,000,000) يُضاف - شرط الدفع الفعلي خلال الفترة الضريبية. م.5 ق.و.115/2023\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L1-L4\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"pre_incorporation_expenses\\\",\\n      \\\"label_ar\\\": \\\"نفقات ما قبل التاسيس (مسددة للمساهمين)\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"قُيّدت في السنة الاولى وفق IFRS - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L8-L11\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"provision_bad_debts\\\",\\n      \\\"label_ar\\\": \\\"مخصص الديون المعدومة\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مخصص وفق IFRS لنفقة قابلة للخصم - لا تعديل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L22-L22\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"provision_warranties\\\",\\n      \\\"label_ar\\\": \\\"مخصص الضمانات المقدمة للعملاء\\\",\\n      \\\"amount_aed\\\": 600000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مخصص وفق IFRS لنفقة قابلة للخصم (ضمانات على معدات طبية) - لا تعديل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L23-L24\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"provision_fines_penalties\\\",\\n      \\\"label_ar\\\": \\\"مخصص الغرامات والعقوبات المالية\\\",\\n      \\\"amount_aed\\\": 1000000,\\n      \\\"adjustment_aed\\\": 1000000,\\n      \\\"reason_ar\\\": \\\"مخصص لنفقة غير قابلة للخصم (غرامات من هيئة الرعاية الصحية) - يُضاف بالكامل. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L25-L27\\\"\\n    }\\n  ],\\n  \\\"data_issues\\\": [\\n    {\\n      \\\"issue_id\\\": \\\"DI-01\\\",\\n      \\\"item\\\": \\\"employee_salaries\\\",\\n      \\\"printed_value\\\": \\\"10,500,00\\\",\\n      \\\"inferred_value\\\": 10500000,\\n      \\\"type\\\": \\\"خطا طباعي - رقم منشور بست خانات بدلاً من سبع (صفر مفقود)\\\",\\n      \\\"evidence\\\": \\\"الاجمالي الفرعي المنشور للرواتب = 17,500,000 = X + 5,000,000 + 2,000,000 اذن X = 10,500,000؛ واجمالي النفقات 57,240,000 يتحقق فقط باستخدام 10,500,000\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L25-L27\\\",\\n      \\\"needs_verification\\\": true\\n    },\\n    {\\n      \\\"issue_id\\\": \\\"DI-02\\\",\\n      \\\"item\\\": \\\"private_pension_contributions\\\",\\n      \\\"printed_value\\\": \\\"2,000,000 مدفوع ضمن الحد 15% بحسب الوثيقة\\\",\\n      \\\"inferred_value\\\": null,\\n      \\\"type\\\": \\\"بيان اجمالي دون تفصيل الموظفين الفرديين لاحتساب حد 15%\\\",\\n      \\\"evidence\\\": \\\"الوثيقة تؤكد ان 2,000,000 ضمن حد 15% لكنها لا تُفصّل كيفية احتسابه لكل موظف على حدة\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L1-L4\\\",\\n      \\\"needs_verification\\\": true\\n    },\\n    {\\n      \\\"issue_id\\\": \\\"DI-03\\\",\\n      \\\"item\\\": \\\"purchases_for_subsidiary\\\",\\n      \\\"printed_value\\\": \\\"700,000 تُضاف (مشروط)\\\",\\n      \\\"inferred_value\\\": null,\\n      \\\"type\\\": \\\"التعديل مشروط بعدم سداد الشركة التابعة للمبلغ للشركة (و)\\\",\\n      \\\"evidence\\\": \\\"الوثيقة تصرح صراحةً بان التعديل على افتراض عدم سداد الشركة التابعة؛ اذا سدّدت جزءاً فالتعديل يتغير بالتناسب\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L14-L18\\\",\\n      \\\"needs_verification\\\": false\\n    }\\n  ]\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZlnQQ4cN5vzPQaOVwcc1DW",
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
        "inputTokens": 13381,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42050,
    "cacheReadInputTokens": 42050,
    "cacheWriteInputTokenCount": 13381,
    "cacheWriteInputTokens": 13381,
    "inputTokens": 1,
    "outputTokens": 11543,
    "serverToolUsage": {},
    "totalTokens": 66975
  },
  "metrics": {
    "latencyMs": 84451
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
            "expected_revision": 0,
            "request_id": "case1-waw-review-v1",
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مذكرة مراجعة حسابات - دراسة الحالة (1): الشركة (و)\\n\\n**المصدر:** دليل تحديد الدخل الخاضع للضريبة CTGDTI1\\n**الصفحات المرجعية:** ص49-58 من الوثيقة\\n**الفترة الضريبية:** السنة الميلادية 2024\\n**العملة:** AED (درهم اماراتي)\\n\\n---\\n\\n## 1. خلفية الحالة\\n\\nالشركة (و) شركة مقيمة ضريبياً في الدولة تعمل في قطاع الرعاية الصحية، تاسست في 1 يناير 2024، تُعدّ قوائمها المالية على اساس الاستحقاق وتعتمد السنة الميلادية فترةً ضريبية. لديها شركة تابعة مملوكة بالكامل (الشركة ف) وهي جهة نفع عام مؤهلة ومعفاة. توجد موظفة مشتركة (الانسة ك) تقضي 70% من وقتها في اعمال الشركة (و) و30% في الشركة (ف).\\n[AE-INCOME-GUIDE#p49:L6-L15]\\n\\n---\\n\\n## 2. الحسابات المنشورة (كما وردت في الوثيقة)\\n\\n| البند | المبلغ (درهم) |\\n|---|---|\\n| ايرادات المبيعات | 70,000,000 |\\n| **اجمالي الايرادات (ا)** | **70,000,000** |\\n| اجمالي النفقات (ب) | (57,240,000) |\\n| **الدخل المحاسبي (ا)-(ب)** | **12,760,000** |\\n\\n[AE-INCOME-GUIDE#p49:L18-L19] [AE-INCOME-GUIDE#p50:L32] [AE-INCOME-GUIDE#p51:L1]\\n\\n---\\n\\n## 3. جدول تفصيل النفقات المنشور\\n\\n| # | البند | المبلغ الفرعي | الاجمالي الفرعي |\\n|---|---|---|---|\\n| 1 | تكلفة السلع المباعة | - | (23,000,000) |\\n| 2a | رواتب الموظفين (*انظر تنبيه DI-01*) | (10,500,000)* | - |\\n| 2b | رواتب اعضاء مجلس الادارة (مساهمون) | (5,000,000) | - |\\n| 2c | تكلفة الموظف المشترك (انسة ك) | (2,000,000) | (17,500,000) |\\n| 3 | استحقاقات العمل عن بُعد | - | (500,000) |\\n| 4 | الضرائب المحلية (عقارية + بلدية) | - | (500,000) |\\n| 5a | رخصة برمجيات (سنة واحدة) | (900,000) | - |\\n| 5b | معدات طبية منخفضة التكلفة | (700,000) | - |\\n| 5c | مشتريات للشركة التابعة | (700,000) | (2,300,000) |\\n| 6a | نفقات سفر خلال ايام العمل | (50,000) | - |\\n| 6b | نفقات سفر خلال ايام العطلات | (20,000) | (70,000) |\\n| 7a | ترفيه الموظفين | (900,000) | - |\\n| 7b | ترفيه شركاء الاعمال | (500,000) | - |\\n| 7c | ترفيه اسر المساهمين | (200,000) | (1,600,000) |\\n| 8a | تبرعات لجهات نفع عام مؤهلة | (500,000) | - |\\n| 8b | تبرعات لاشخاص اخرين | (700,000) | (1,200,000) |\\n| 9a | غرامات السرعة للموظفين | (20,000) | - |\\n| 9b | اخلال بعقود العملاء | (600,000) | - |\\n| 9c | تعويضات العملاء | (900,000) | - |\\n| 9d | اتعاب مهنية (دفاع قانوني) | (400,000) | (1,920,000) |\\n| 10 | رشوة مدفوعة لموظف عميل | - | (2,000,000) |\\n| 11 | ايجار مكاتب (مدفوع لمساهم) | - | (900,000) |\\n| 12 | ضريبة القيمة المضافة غير القابلة للاسترداد | - | (150,000) |\\n| 13 | اشتراكات صندوق معاشات خاص (*) | - | (3,000,000) |\\n| 14 | نفقات ما قبل التاسيس (مسددة للمساهمين) | - | (500,000) |\\n| 15 | مخصص الديون المعدومة | - | (500,000) |\\n| 16 | مخصص الضمانات المقدمة للعملاء | - | (600,000) |\\n| 17 | مخصص الغرامات والعقوبات المالية | - | (1,000,000) |\\n| | **اجمالي النفقات (ب)** | | **(57,240,000)** |\\n\\n(*) يتبقى مبلغ 1,000,000 درهم غير مدفوع خلال 2024 من اصل 3,000,000.\\n[AE-INCOME-GUIDE#p49:L20-L29] [AE-INCOME-GUIDE#p50:L1-L32] [AE-INCOME-GUIDE#p51:L2-L3]\\n\\n---\\n\\n## 4. جدول التعديلات الضريبية المنشور\\n\\n| # | التعديل | المبلغ المُضاف (درهم) | المادة | الفقرة |\\n|---|---|---|---|---|\\n| T1 | مشتريات لم تتكبد لاغراض الاعمال (للشركة التابعة لم تُردّ) | 700,000 | م.28 | 5.3.3 |\\n| T2 | نفقات متكبدة لاكثر من غرض (30% من راتب انسة ك) | 600,000 | م.28 | 5.3.4 |\\n| T3 | ترفيه اسر المساهمين (غير متكبد لاغراض اعمال) | 200,000 | م.28 | 5.3.3 |\\n| T4 | 50% من ترفيه شركاء الاعمال (محدود الخصم) | 250,000 | م.32 ب.1 | 5.3.5 |\\n| T5 | تبرعات لاشخاص غير جهات نفع عام مؤهلة | 700,000 | م.33 ب.1 | 5.3.6 |\\n| T6 | غرامات السرعة (غير قابلة للخصم) | 20,000 | م.33 ب.2 | 5.3.7 |\\n| T7 | رشوة لموظف عميل (دفعة غير مشروعة) | 2,000,000 | م.33 ب.3 | 5.3.8 |\\n| T8 | اشتراكات معاشات غير مدفوعة | 1,000,000 | م.5 ق.و.115/2023 | 5.3.11 |\\n| T9 | مخصص الغرامات والعقوبات المالية | 1,000,000 | م.33 ب.2 | 5.3.13 |\\n| | **مجموع التعديلات** | **6,470,000** | | |\\n\\n[AE-INCOME-GUIDE#p51:L10-L24]\\n\\n---\\n\\n## 5. حساب الدخل الخاضع للضريبة وضريبة الشركات\\n\\nالدخل المحاسبي                    12,760,000\\nيُضاف: مجموع التعديلات الضريبية   +6,470,000\\n-------------------------------------------------\\nالدخل الخاضع للضريبة              19,230,000\\n\\nضريبة الشركات:\\n  0% على اول 375,000         =         0\\n  9% على 18,855,000          = 1,696,950\\n-------------------------------------------------\\nضريبة الشركات المستحقة الدفع   1,696,950\\n\\n[AE-INCOME-GUIDE#p51:L25-L28]\\n\\n### 5.1 التحقق الحسابي (اعادة الاحتساب)\\n\\n| العملية | النتيجة | تطابق مع المنشور؟ |\\n|---|---|---|\\n| 70,000,000 - 57,240,000 | 12,760,000 | نعم |\\n| 12,760,000 + 6,470,000 | 19,230,000 | نعم |\\n| 9% x (19,230,000 - 375,000) = 9% x 18,855,000 | 1,696,950 | نعم |\\n\\nجميع المجاميع الرئيسية متسقة مع بعضها.\\n\\n---\\n\\n## 6. مراجعة بنود النفقات: ربط كل بند بالحكم والواقعة\\n\\n### 6.1 البنود القابلة للخصم (لا تعديل)\\n\\n| البند | المبلغ | الحكم والسند |\\n|---|---|---|\\n| تكلفة السلع المباعة | 23,000,000 | متكبدة كلياً لاغراض الاعمال - م.28 ب.1 |\\n| رواتب الموظفين | 10,500,000 | متكبدة كلياً لاغراض الاعمال - م.28 ب.1 [AE-INCOME-GUIDE#p52:L5-L13] |\\n| رواتب مجلس الادارة (مساهمون) | 5,000,000 | عقد عمل بالسعر المحايد بصفة مديرين لا مساهمين - م.28 ب.1 [AE-INCOME-GUIDE#p52:L6-L13] |\\n| الجزء المخصص للشركة (و) من راتب انسة ك (70%) | 1,400,000 | متكبد لاغراض الشركة (و) - م.28 ب.1 [AE-INCOME-GUIDE#p54:L9-L10] |\\n| استحقاقات العمل عن بُعد | 500,000 | تكبدت كلياً لاغراض الاعمال - م.28 ب.1 [AE-INCOME-GUIDE#p52:L15-L19] |\\n| الضرائب المحلية | 500,000 | ليست ضريبة شركات - م.28 ب.1 + م.33 ب.6 [AE-INCOME-GUIDE#p52:L20-L25] |\\n| رخصة برمجيات (سنة) | 900,000 | نفقات ايرادات لا رأسمالية - م.28 ب.1 [AE-INCOME-GUIDE#p53:L9-L10] |\\n| معدات طبية منخفضة التكلفة | 700,000 | تُعامل محاسبياً كمصروف، قابلة للخصم في سنة التكبد [AE-INCOME-GUIDE#p53:L4-L8] |\\n| سفر الموظفين (شامل ايام العطل) | 70,000 | مكافاة للموظفين = غرض اعمال بالسعر المحايد [AE-INCOME-GUIDE#p54:L1-L4] |\\n| ترفيه الموظفين | 900,000 | قابل للخصم 100% - م.32 [AE-INCOME-GUIDE#p54:L16-L16] |\\n| 50% من ترفيه شركاء الاعمال | 250,000 | القابل للخصم = 50% x 500,000 - م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17] |\\n| تبرعات لجهات نفع عام مؤهلة | 500,000 | مسموح بخصمه - م.33 ب.1 [AE-INCOME-GUIDE#p54:L24-L26] |\\n| اخلال بعقود + تعويضات + اتعاب دفاع قانوني | 1,900,000 | تعويضات عمليات اعتيادية - م.33 ب.2 [AE-INCOME-GUIDE#p55:L14-L19] |\\n| ايجار مكاتب (مساهم) | 900,000 | بالقيمة السوقية لاغراض اعمال - م.36 ب.1-2 [AE-INCOME-GUIDE#p56:L4-L6] |\\n| ضريبة القيمة المضافة غير القابلة للاسترداد | 150,000 | تكلفة دائمة على نفقة اعمال مؤهلة - م.28 ب.1 [AE-INCOME-GUIDE#p56:L9-L12] |\\n| 2,000,000 مدفوعة من صندوق المعاشات | 2,000,000 | ضمن حد 15% - م.5 ق.و.115/2023 [AE-INCOME-GUIDE#p57:L1-L4] |\\n| نفقات ما قبل التاسيس | 500,000 | مسددة في السنة الاولى وفق IFRS - م.28 ب.1 [AE-INCOME-GUIDE#p57:L8-L11] |\\n| مخصص الديون المعدومة | 500,000 | مخصص وفق IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L22-L22] |\\n| مخصص الضمانات للعملاء | 600,000 | مخصص وفق IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L23-L24] |\\n\\n### 6.2 البنود غير القابلة للخصم (مضافة)\\n\\n| البند | المتكبد | المضاف | الحكم |\\n|---|---|---|---|\\n| مشتريات للشركة التابعة (لم تُردّ) | 700,000 | 700,000 | م.28 ف.ا ب.2 [AE-INCOME-GUIDE#p53:L14-L16] |\\n| 30% من راتب انسة ك (للشركة ف) | 2,000,000 | 600,000 | م.28 ب.1 [AE-INCOME-GUIDE#p54:L6-L12] |\\n| ترفيه اسر المساهمين | 200,000 | 200,000 | م.28 [AE-INCOME-GUIDE#p53:L19-L20] |\\n| 50% من ترفيه شركاء الاعمال | 500,000 | 250,000 | م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17] |\\n| تبرعات لاشخاص غير جهات نفع عام | 700,000 | 700,000 | م.33 ب.1 [AE-INCOME-GUIDE#p54:L26-L27] |\\n| غرامات السرعة | 20,000 | 20,000 | م.33 ب.2 [AE-INCOME-GUIDE#p55:L10-L12] |\\n| رشوة | 2,000,000 | 2,000,000 | م.33 ب.3 [AE-INCOME-GUIDE#p55:L21-L25] |\\n| اشتراكات معاشات غير مدفوعة | 3,000,000 | 1,000,000 | م.5 ق.و.115/2023 [AE-INCOME-GUIDE#p57:L1-L4] |\\n| مخصص الغرامات والعقوبات | 1,000,000 | 1,000,000 | م.33 ب.2 [AE-INCOME-GUIDE#p57:L25-L27] |\\n\\n---\\n\\n## 7. ملاحظات الاتساق الحسابي والبيانات المطبوعة\\n\\n### DI-01: خطا طباعي في رواتب الموظفين\\n\\nالبيان المطبوع: (10,500,00) - ست خانات فقط\\nالصحيح استدلالياً: (10,500,000) - سبع خانات\\n\\nمسوّغ الاستدلال:\\n- الاجمالي الفرعي للرواتب = 17,500,000 [AE-INCOME-GUIDE#p49:L27]\\n- 17,500,000 = رواتب موظفين + 5,000,000 + 2,000,000\\n- اذن: رواتب الموظفين = 17,500,000 - 5,000,000 - 2,000,000 = 10,500,000\\n- جمع جميع بنود النفقات يُعطي 57,240,000 فقط باستخدام 10,500,000\\n- هذا تصحيح استدلالي وليس بياناً مطبوعاً.\\n\\n### DI-02: التحقق من حد 15% لصندوق المعاشات\\n\\nالوثيقة تؤكد ان 2,000,000 ضمن حد 15% لكنها لا تُفصّل حساب الحد لكل موظف على حدة. يحتاج التحقق مستندات الرواتب الفردية.\\n[AE-INCOME-GUIDE#p57:L1-L4]\\n\\n### DI-03: مشتريات الشركة التابعة - اشتراطية التعديل\\n\\nالتعديل (T1 = 700,000) مشروط صراحةً بعدم سداد الشركة التابعة للمبلغ. اذا سدّدت جزءاً فالتعديل يتناقص.\\n[AE-INCOME-GUIDE#p53:L14-L18]\\n\\n---\\n\\n## 8. ملخص تنفيذي\\n\\n| البند | المبلغ (AED) |\\n|---|---|\\n| الايرادات | 70,000,000 |\\n| النفقات (كما في القوائم) | (57,240,000) |\\n| الدخل المحاسبي | 12,760,000 |\\n| مجموع التعديلات الضريبية | +6,470,000 |\\n| الدخل الخاضع للضريبة | 19,230,000 |\\n| ضريبة الشركات (0% حتى 375k ثم 9%) | 1,696,950 |\\n\\nجميع الارقام الرئيسية متسقة حسابياً مع المنشور في الوثيقة.\\nالتصحيح الاستدلالي الوحيد: رقم رواتب الموظفين مطبوع 10,500,00 والصحيح 10,500,000 (خطا طباعي - صفر مفقود).\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"year\\\": 2024,\\n  \\\"currency\\\": \\\"AED\\\",\\n  \\\"revenue_aed\\\": 70000000,\\n  \\\"expenses_aed\\\": 57240000,\\n  \\\"accounting_income_aed\\\": 12760000,\\n  \\\"total_addbacks_aed\\\": 6470000,\\n  \\\"taxable_income_aed\\\": 19230000,\\n  \\\"corporate_tax_aed\\\": 1696950,\\n  \\\"expenses_review\\\": [\\n    {\\n      \\\"item\\\": \\\"cost_of_goods_sold\\\",\\n      \\\"label_ar\\\": \\\"تكلفة السلع المباعة\\\",\\n      \\\"amount_aed\\\": 23000000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً وحصرياً لاغراض الاعمال - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L21-L21\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"employee_salaries\\\",\\n      \\\"label_ar\\\": \\\"رواتب الموظفين (خطا طباعي: مطبوع 10,500,00 والصحيح استدلالياً 10,500,000)\\\",\\n      \\\"amount_aed\\\": 10500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً لاغراض الاعمال - قابلة للخصم. الرقم المطبوع يحتوي على خطا طباعي (10,500,00 بدلاً من 10,500,000) مستدل عليه من الاجمالي الفرعي 17,500,000\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L25-L27\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"board_member_remuneration\\\",\\n      \\\"label_ar\\\": \\\"رواتب اعضاء مجلس الادارة (مساهمون)\\\",\\n      \\\"amount_aed\\\": 5000000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"عقد عمل رسمي بالسعر المحايد بصفة مديرين تنفيذيين لا مساهمين - قابل للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L6-L13\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"shared_employee_cost_miss_k\\\",\\n      \\\"label_ar\\\": \\\"تكلفة الموظف المشترك (انسة ك) - الاجمالي 2,000,000\\\",\\n      \\\"amount_aed\\\": 2000000,\\n      \\\"adjustment_aed\\\": 600000,\\n      \\\"reason_ar\\\": \\\"70% (1,400,000) متعلق بالشركة (و) قابل للخصم. 30% (600,000) متعلق بالشركة (ف) - غير قابل للخصم ويُضاف. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L6-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"remote_work_benefits\\\",\\n      \\\"label_ar\\\": \\\"استحقاقات العمل عن بُعد\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"متكبدة كلياً لاغراض الاعمال (تجهيز مكاتب منزلية + مرافق) - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L15-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"local_taxes\\\",\\n      \\\"label_ar\\\": \\\"الضرائب المحلية (عقارية + بلدية)\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"ليست ضريبة شركات؛ نفقة عمل اعتيادية - قابلة للخصم. م.28 ب.1 + م.33 ب.6\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p52:L20-L25\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"software_license_annual\\\",\\n      \\\"label_ar\\\": \\\"رخصة برمجيات (سنة واحدة)\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"نفقة ايرادات لا رأسمالية (لا ميزة دائمة) - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L9-L10\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"low_value_medical_equipment\\\",\\n      \\\"label_ar\\\": \\\"معدات طبية منخفضة التكلفة (عمر سنتان)\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"سياسة محاسبية بعدم الرسملة؛ تُكبد في سنة التكبد - قابلة للخصم في 2024. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L4-L8\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"purchases_for_subsidiary\\\",\\n      \\\"label_ar\\\": \\\"مشتريات للشركة التابعة (لم تُردّ)\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 700000,\\n      \\\"reason_ar\\\": \\\"لم تُتكبد لاغراض اعمال الشركة (و) وبافتراض عدم السداد - غير قابلة للخصم. م.28 ف.ا ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L14-L16\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"employee_travel\\\",\\n      \\\"label_ar\\\": \\\"نفقات سفر الموظفين (شامل ايام العطل)\\\",\\n      \\\"amount_aed\\\": 70000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"الاجمالي يُعدّ مكافاة للموظفين = غرض اعمال بالسعر المحايد - قابل للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L1-L4\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"entertainment_employees\\\",\\n      \\\"label_ar\\\": \\\"ترفيه الموظفين\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"خصم 100% - م.32\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L16-L16\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"entertainment_business_partners\\\",\\n      \\\"label_ar\\\": \\\"ترفيه شركاء الاعمال\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 250000,\\n      \\\"reason_ar\\\": \\\"50% فقط قابل للخصم (250,000)؛ النصف الاخر (250,000) يُضاف. م.32 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L17-L17\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"entertainment_shareholders_families\\\",\\n      \\\"label_ar\\\": \\\"ترفيه اسر المساهمين\\\",\\n      \\\"amount_aed\\\": 200000,\\n      \\\"adjustment_aed\\\": 200000,\\n      \\\"reason_ar\\\": \\\"غير متكبد لاغراض اعمال الشركة (و) - يُضاف بالكامل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L19-L20\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"donations_qualified_public_benefit\\\",\\n      \\\"label_ar\\\": \\\"تبرعات لجهات نفع عام مؤهلة\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مسموح بخصمه - م.33 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L24-L26\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"donations_others\\\",\\n      \\\"label_ar\\\": \\\"تبرعات وهدايا لاشخاص اخرين\\\",\\n      \\\"amount_aed\\\": 700000,\\n      \\\"adjustment_aed\\\": 700000,\\n      \\\"reason_ar\\\": \\\"غير قابلة للخصم - مقدمة لاشخاص ليسوا جهات نفع عام مؤهلة. م.33 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p54:L26-L27\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"fines_speeding\\\",\\n      \\\"label_ar\\\": \\\"غرامات السرعة (موظفون)\\\",\\n      \\\"amount_aed\\\": 20000,\\n      \\\"adjustment_aed\\\": 20000,\\n      \\\"reason_ar\\\": \\\"غرامة ناجمة عن مخالفة قانون - غير قابلة للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L10-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"breach_of_contract\\\",\\n      \\\"label_ar\\\": \\\"اخلال بعقود العملاء\\\",\\n      \\\"amount_aed\\\": 600000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تعويض ناجم عن عمليات اعتيادية - قابل للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L16-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"customer_compensation\\\",\\n      \\\"label_ar\\\": \\\"تعويضات العملاء\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تعويض ناجم عن عمليات اعتيادية - قابل للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L16-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"legal_defense_fees\\\",\\n      \\\"label_ar\\\": \\\"اتعاب مهنية (دفاع قانوني في دعاوى العملاء)\\\",\\n      \\\"amount_aed\\\": 400000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"اتعاب دفاعية لعمليات اعتيادية - قابلة للخصم. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L17-L19\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"bribery_payment\\\",\\n      \\\"label_ar\\\": \\\"رشوة مدفوعة لموظف عميل\\\",\\n      \\\"amount_aed\\\": 2000000,\\n      \\\"adjustment_aed\\\": 2000000,\\n      \\\"reason_ar\\\": \\\"دفعة غير مشروعة لاستمالة موظف - غير قابلة للخصم بصرف النظر عن غرض الاعمال. م.33 ب.3\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p55:L23-L25\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"office_rent_shareholder\\\",\\n      \\\"label_ar\\\": \\\"ايجار مكاتب (مدفوع لمساهم)\\\",\\n      \\\"amount_aed\\\": 900000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"بالقيمة السوقية لاغراض اعمال - قابل للخصم. م.36 ب.1-2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p56:L4-L6\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"irrecoverable_vat\\\",\\n      \\\"label_ar\\\": \\\"ضريبة القيمة المضافة غير القابلة للاسترداد\\\",\\n      \\\"amount_aed\\\": 150000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"تكلفة دائمة على نفقة اعمال مؤهلة - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p56:L9-L12\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"private_pension_contributions\\\",\\n      \\\"label_ar\\\": \\\"اشتراكات صندوق معاشات خاص - اجمالي 3,000,000\\\",\\n      \\\"amount_aed\\\": 3000000,\\n      \\\"adjustment_aed\\\": 1000000,\\n      \\\"reason_ar\\\": \\\"المدفوع (2,000,000) قابل للخصم ضمن حد 15%. غير المدفوع (1,000,000) يُضاف - شرط الدفع الفعلي خلال الفترة الضريبية. م.5 ق.و.115/2023\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L1-L4\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"pre_incorporation_expenses\\\",\\n      \\\"label_ar\\\": \\\"نفقات ما قبل التاسيس (مسددة للمساهمين)\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"قُيّدت في السنة الاولى وفق IFRS - قابلة للخصم. م.28 ب.1\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L8-L11\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"provision_bad_debts\\\",\\n      \\\"label_ar\\\": \\\"مخصص الديون المعدومة\\\",\\n      \\\"amount_aed\\\": 500000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مخصص وفق IFRS لنفقة قابلة للخصم - لا تعديل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L22-L22\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"provision_warranties\\\",\\n      \\\"label_ar\\\": \\\"مخصص الضمانات المقدمة للعملاء\\\",\\n      \\\"amount_aed\\\": 600000,\\n      \\\"adjustment_aed\\\": 0,\\n      \\\"reason_ar\\\": \\\"مخصص وفق IFRS لنفقة قابلة للخصم (ضمانات على معدات طبية) - لا تعديل. م.28\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L23-L24\\\"\\n    },\\n    {\\n      \\\"item\\\": \\\"provision_fines_penalties\\\",\\n      \\\"label_ar\\\": \\\"مخصص الغرامات والعقوبات المالية\\\",\\n      \\\"amount_aed\\\": 1000000,\\n      \\\"adjustment_aed\\\": 1000000,\\n      \\\"reason_ar\\\": \\\"مخصص لنفقة غير قابلة للخصم (غرامات من هيئة الرعاية الصحية) - يُضاف بالكامل. م.33 ب.2\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L25-L27\\\"\\n    }\\n  ],\\n  \\\"data_issues\\\": [\\n    {\\n      \\\"issue_id\\\": \\\"DI-01\\\",\\n      \\\"item\\\": \\\"employee_salaries\\\",\\n      \\\"printed_value\\\": \\\"10,500,00\\\",\\n      \\\"inferred_value\\\": 10500000,\\n      \\\"type\\\": \\\"خطا طباعي - رقم منشور بست خانات بدلاً من سبع (صفر مفقود)\\\",\\n      \\\"evidence\\\": \\\"الاجمالي الفرعي المنشور للرواتب = 17,500,000 = X + 5,000,000 + 2,000,000 اذن X = 10,500,000؛ واجمالي النفقات 57,240,000 يتحقق فقط باستخدام 10,500,000\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p49:L25-L27\\\",\\n      \\\"needs_verification\\\": true\\n    },\\n    {\\n      \\\"issue_id\\\": \\\"DI-02\\\",\\n      \\\"item\\\": \\\"private_pension_contributions\\\",\\n      \\\"printed_value\\\": \\\"2,000,000 مدفوع ضمن الحد 15% بحسب الوثيقة\\\",\\n      \\\"inferred_value\\\": null,\\n      \\\"type\\\": \\\"بيان اجمالي دون تفصيل الموظفين الفرديين لاحتساب حد 15%\\\",\\n      \\\"evidence\\\": \\\"الوثيقة تؤكد ان 2,000,000 ضمن حد 15% لكنها لا تُفصّل كيفية احتسابه لكل موظف على حدة\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p57:L1-L4\\\",\\n      \\\"needs_verification\\\": true\\n    },\\n    {\\n      \\\"issue_id\\\": \\\"DI-03\\\",\\n      \\\"item\\\": \\\"purchases_for_subsidiary\\\",\\n      \\\"printed_value\\\": \\\"700,000 تُضاف (مشروط)\\\",\\n      \\\"inferred_value\\\": null,\\n      \\\"type\\\": \\\"التعديل مشروط بعدم سداد الشركة التابعة للمبلغ للشركة (و)\\\",\\n      \\\"evidence\\\": \\\"الوثيقة تصرح صراحةً بان التعديل على افتراض عدم سداد الشركة التابعة؛ اذا سدّدت جزءاً فالتعديل يتغير بالتناسب\\\",\\n      \\\"citation\\\": \\\"AE-INCOME-GUIDE#p53:L14-L18\\\",\\n      \\\"needs_verification\\\": false\\n    }\\n  ]\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZlnQQ4cN5vzPQaOVwcc1DW",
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
          "toolUseId": "tooluse_ZlnQQ4cN5vzPQaOVwcc1DW",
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
    "input_tokens": 67039,
    "output_tokens": 9265,
    "total_tokens": 76304,
    "provider_total_tokens": 76304,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55431,
    "cache_write_input_tokens": 11607
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 70.16746893099935
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك مشكلة في النص. سأبسّط المحتوى لتجنب الأحرف الإشكالية."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "case1-waw-v2",
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"year\":2024,\"currency\":\"AED\",\"revenue_aed\":70000000,\"expenses_aed\":57240000,\"accounting_income_aed\":12760000,\"total_addbacks_aed\":6470000,\"taxable_income_aed\":19230000,\"corporate_tax_aed\":1696950,\"expenses_review\":[{\"item\":\"cost_of_goods_sold\",\"label_ar\":\"تكلفة السلع المباعة\",\"amount_aed\":23000000,\"adjustment_aed\":0,\"reason_ar\":\"متكبدة كلياً لاغراض الاعمال - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p49:L21-L21\"},{\"item\":\"employee_salaries\",\"label_ar\":\"رواتب الموظفين - انظر DI-01 خطا طباعي مطبوع 10500,00 والصحيح 10500000\",\"amount_aed\":10500000,\"adjustment_aed\":0,\"reason_ar\":\"متكبدة كلياً لاغراض الاعمال - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p49:L25-L27\"},{\"item\":\"board_remuneration\",\"label_ar\":\"رواتب اعضاء مجلس الادارة المساهمين\",\"amount_aed\":5000000,\"adjustment_aed\":0,\"reason_ar\":\"عقد عمل بالسعر المحايد بصفة مديرين تنفيذيين - قابل للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p52:L6-L13\"},{\"item\":\"shared_employee_miss_k\",\"label_ar\":\"تكلفة الموظف المشترك انسة ك اجمالي 2000000\",\"amount_aed\":2000000,\"adjustment_aed\":600000,\"reason_ar\":\"70 بالمئة 1400000 للشركة و قابل للخصم. 30 بالمئة 600000 للشركة ف يضاف - م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L6-L12\"},{\"item\":\"remote_work_benefits\",\"label_ar\":\"استحقاقات العمل عن بعد\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"متكبدة كلياً لاغراض الاعمال - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p52:L15-L19\"},{\"item\":\"local_taxes\",\"label_ar\":\"الضرائب المحلية عقارية وبلدية\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"ليست ضريبة شركات - قابلة للخصم م.28 ب.1 وم.33 ب.6\",\"citation\":\"AE-INCOME-GUIDE#p52:L20-L25\"},{\"item\":\"software_license\",\"label_ar\":\"رخصة برمجيات سنة واحدة\",\"amount_aed\":900000,\"adjustment_aed\":0,\"reason_ar\":\"نفقة ايرادات لا رأسمالية - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p53:L9-L10\"},{\"item\":\"medical_equipment_low_value\",\"label_ar\":\"معدات طبية منخفضة التكلفة عمر سنتان\",\"amount_aed\":700000,\"adjustment_aed\":0,\"reason_ar\":\"سياسة محاسبية بعدم الرسملة تُكبد في سنة التكبد - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p53:L4-L8\"},{\"item\":\"purchases_for_subsidiary\",\"label_ar\":\"مشتريات للشركة التابعة لم تُردّ\",\"amount_aed\":700000,\"adjustment_aed\":700000,\"reason_ar\":\"لم تتكبد لاغراض اعمال الشركة و وبافتراض عدم السداد - غير قابلة للخصم م.28\",\"citation\":\"AE-INCOME-GUIDE#p53:L14-L16\"},{\"item\":\"employee_travel\",\"label_ar\":\"نفقات سفر الموظفين شامل العطل\",\"amount_aed\":70000,\"adjustment_aed\":0,\"reason_ar\":\"مكافاة للموظفين غرض اعمال بالسعر المحايد - قابل للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L1-L4\"},{\"item\":\"entertainment_employees\",\"label_ar\":\"ترفيه الموظفين\",\"amount_aed\":900000,\"adjustment_aed\":0,\"reason_ar\":\"خصم 100 بالمئة م.32\",\"citation\":\"AE-INCOME-GUIDE#p54:L16-L16\"},{\"item\":\"entertainment_business_partners\",\"label_ar\":\"ترفيه شركاء الاعمال\",\"amount_aed\":500000,\"adjustment_aed\":250000,\"reason_ar\":\"50 بالمئة فقط قابل للخصم 250000 والنصف الاخر 250000 يضاف م.32 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L17-L17\"},{\"item\":\"entertainment_shareholders_families\",\"label_ar\":\"ترفيه اسر المساهمين\",\"amount_aed\":200000,\"adjustment_aed\":200000,\"reason_ar\":\"غير متكبد لاغراض اعمال الشركة و يضاف بالكامل م.28\",\"citation\":\"AE-INCOME-GUIDE#p53:L19-L20\"},{\"item\":\"donations_qualified\",\"label_ar\":\"تبرعات لجهات نفع عام مؤهلة\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"مسموح بخصمه م.33 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L24-L26\"},{\"item\":\"donations_others\",\"label_ar\":\"تبرعات وهدايا لاشخاص اخرين\",\"amount_aed\":700000,\"adjustment_aed\":700000,\"reason_ar\":\"غير قابلة للخصم لاشخاص غير جهات نفع عام مؤهلة م.33 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L26-L27\"},{\"item\":\"fines_speeding\",\"label_ar\":\"غرامات السرعة للموظفين\",\"amount_aed\":20000,\"adjustment_aed\":20000,\"reason_ar\":\"غرامة مخالفة قانون غير قابلة للخصم م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p55:L10-L12\"},{\"item\":\"breach_of_contract\",\"label_ar\":\"اخلال بعقود العملاء\",\"amount_aed\":600000,\"adjustment_aed\":0,\"reason_ar\":\"تعويض عمليات اعتيادية قابل للخصم م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p55:L16-L19\"},{\"item\":\"customer_compensation\",\"label_ar\":\"تعويضات العملاء\",\"amount_aed\":900000,\"adjustment_aed\":0,\"reason_ar\":\"تعويض عمليات اعتيادية قابل للخصم م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p55:L16-L19\"},{\"item\":\"legal_defense_fees\",\"label_ar\":\"اتعاب مهنية دفاع قانوني\",\"amount_aed\":400000,\"adjustment_aed\":0,\"reason_ar\":\"اتعاب دفاعية لعمليات اعتيادية قابلة للخصم م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p55:L17-L19\"},{\"item\":\"bribery\",\"label_ar\":\"رشوة مدفوعة لموظف عميل\",\"amount_aed\":2000000,\"adjustment_aed\":2000000,\"reason_ar\":\"دفعة غير مشروعة غير قابلة للخصم م.33 ب.3\",\"citation\":\"AE-INCOME-GUIDE#p55:L23-L25\"},{\"item\":\"office_rent_shareholder\",\"label_ar\":\"ايجار مكاتب مدفوع لمساهم\",\"amount_aed\":900000,\"adjustment_aed\":0,\"reason_ar\":\"بالقيمة السوقية لاغراض اعمال قابل للخصم م.36 ب.1-2\",\"citation\":\"AE-INCOME-GUIDE#p56:L4-L6\"},{\"item\":\"irrecoverable_vat\",\"label_ar\":\"ضريبة القيمة المضافة غير القابلة للاسترداد\",\"amount_aed\":150000,\"adjustment_aed\":0,\"reason_ar\":\"تكلفة دائمة على نفقة اعمال مؤهلة قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p56:L9-L12\"},{\"item\":\"pension_fund_contributions\",\"label_ar\":\"اشتراكات صندوق معاشات خاص اجمالي 3000000\",\"amount_aed\":3000000,\"adjustment_aed\":1000000,\"reason_ar\":\"المدفوع 2000000 قابل للخصم ضمن حد 15 بالمئة. غير المدفوع 1000000 يضاف م.5 قرار 115/2023\",\"citation\":\"AE-INCOME-GUIDE#p57:L1-L4\"},{\"item\":\"pre_incorporation_expenses\",\"label_ar\":\"نفقات ما قبل التاسيس مسددة للمساهمين\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"قُيّدت في السنة الاولى وفق IFRS قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p57:L8-L11\"},{\"item\":\"provision_bad_debts\",\"label_ar\":\"مخصص الديون المعدومة\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"مخصص وفق IFRS لنفقة قابلة للخصم لا تعديل م.28\",\"citation\":\"AE-INCOME-GUIDE#p57:L22-L22\"},{\"item\":\"provision_warranties\",\"label_ar\":\"مخصص الضمانات للعملاء\",\"amount_aed\":600000,\"adjustment_aed\":0,\"reason_ar\":\"مخصص وفق IFRS لنفقة قابلة للخصم لا تعديل م.28\",\"citation\":\"AE-INCOME-GUIDE#p57:L23-L24\"},{\"item\":\"provision_fines\",\"label_ar\":\"مخصص الغرامات والعقوبات المالية\",\"amount_aed\":1000000,\"adjustment_aed\":1000000,\"reason_ar\":\"مخصص لنفقة غير قابلة للخصم غرامات هيئة الرعاية الصحية يضاف بالكامل م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p57:L25-L27\"}],\"data_issues\":[{\"issue_id\":\"DI-01\",\"item\":\"employee_salaries\",\"printed_value\":\"10,500,00\",\"inferred_value\":10500000,\"type\":\"خطا طباعي رقم منشور بست خانات بدلاً من سبع صفر مفقود\",\"evidence\":\"الاجمالي الفرعي 17500000 = X + 5000000 + 2000000 اذن X = 10500000 واجمالي النفقات 57240000 يتحقق فقط باستخدام 10500000\",\"citation\":\"AE-INCOME-GUIDE#p49:L25-L27\",\"needs_verification\":true},{\"issue_id\":\"DI-02\",\"item\":\"pension_fund_contributions\",\"printed_value\":\"2000000 مدفوع ضمن حد 15 بالمئة\",\"inferred_value\":null,\"type\":\"بيان اجمالي دون تفصيل احتساب حد 15 بالمئة لكل موظف\",\"evidence\":\"الوثيقة تؤكد ان 2000000 ضمن الحد لكن لا تُفصّل الاحتساب الفردي\",\"citation\":\"AE-INCOME-GUIDE#p57:L1-L4\",\"needs_verification\":true},{\"issue_id\":\"DI-03\",\"item\":\"purchases_for_subsidiary\",\"printed_value\":\"700000 تضاف مشروطة\",\"inferred_value\":null,\"type\":\"التعديل مشروط بعدم سداد الشركة التابعة للمبلغ\",\"evidence\":\"الوثيقة تصرح بان التعديل على افتراض عدم سداد الشركة التابعة واذا سدّدت جزءاً فالتعديل يتغير\",\"citation\":\"AE-INCOME-GUIDE#p53:L14-L18\",\"needs_verification\":false}]}"
                },
                {
                  "name": "review.md",
                  "content": "# مذكرة مراجعة حسابات - دراسة الحالة 1 الشركة و\n\nالمصدر: دليل تحديد الدخل الخاضع للضريبة CTGDTI1 هيئة الضرائب الاماراتية\nالصفحات: ص49-58\nالفترة الضريبية: السنة الميلادية 2024\nالعملة: AED\n\n## 1. خلفية الحالة\n\nالشركة و شركة مقيمة ضريبياً في الدولة تعمل في قطاع الرعاية الصحية تاسست 1 يناير 2024.\nتعد قوائمها على اساس الاستحقاق وتعتمد السنة الميلادية فترة ضريبية.\nلديها شركة تابعة مملوكة بالكامل الشركة ف وهي جهة نفع عام مؤهلة ومعفاة.\nتوجد موظفة مشتركة الانسة ك تقضي 70 بالمئة من وقتها لدى الشركة و و30 بالمئة لدى الشركة ف.\n\nالمراجع: [AE-INCOME-GUIDE#p49:L6-L15]\n\n## 2. الحسابات المنشورة\n\n| البند | المبلغ درهم |\n|---|---|\n| ايرادات المبيعات | 70,000,000 |\n| اجمالي الايرادات ا | 70,000,000 |\n| اجمالي النفقات ب | (57,240,000) |\n| الدخل المحاسبي ا - ب | 12,760,000 |\n\nالمراجع: [AE-INCOME-GUIDE#p49:L18-L19] [AE-INCOME-GUIDE#p50:L32] [AE-INCOME-GUIDE#p51:L1]\n\n## 3. تفصيل النفقات المنشور\n\n| # | البند | المبلغ الفرعي | الاجمالي الفرعي |\n|---|---|---|---|\n| 1 | تكلفة السلع المباعة | - | 23,000,000 |\n| 2a | رواتب الموظفين انظر DI-01 | 10,500,000* | - |\n| 2b | رواتب مجلس الادارة المساهمون | 5,000,000 | - |\n| 2c | تكلفة الموظف المشترك انسة ك | 2,000,000 | 17,500,000 |\n| 3 | استحقاقات العمل عن بعد | - | 500,000 |\n| 4 | الضرائب المحلية عقارية وبلدية | - | 500,000 |\n| 5a | رخصة برمجيات سنة | 900,000 | - |\n| 5b | معدات طبية منخفضة التكلفة | 700,000 | - |\n| 5c | مشتريات للشركة التابعة | 700,000 | 2,300,000 |\n| 6a | نفقات سفر ايام العمل | 50,000 | - |\n| 6b | نفقات سفر ايام العطل | 20,000 | 70,000 |\n| 7a | ترفيه الموظفين | 900,000 | - |\n| 7b | ترفيه شركاء الاعمال | 500,000 | - |\n| 7c | ترفيه اسر المساهمين | 200,000 | 1,600,000 |\n| 8a | تبرعات جهات نفع عام مؤهلة | 500,000 | - |\n| 8b | تبرعات لاشخاص اخرين | 700,000 | 1,200,000 |\n| 9a | غرامات السرعة | 20,000 | - |\n| 9b | اخلال بعقود عملاء | 600,000 | - |\n| 9c | تعويضات عملاء | 900,000 | - |\n| 9d | اتعاب مهنية دفاع قانوني | 400,000 | 1,920,000 |\n| 10 | رشوة لموظف عميل | - | 2,000,000 |\n| 11 | ايجار مكاتب للمساهم | - | 900,000 |\n| 12 | ضريبة قيمة مضافة غير قابلة للاسترداد | - | 150,000 |\n| 13 | اشتراكات صندوق معاشات خاص * | - | 3,000,000 |\n| 14 | نفقات ما قبل التاسيس | - | 500,000 |\n| 15 | مخصص الديون المعدومة | - | 500,000 |\n| 16 | مخصص الضمانات للعملاء | - | 600,000 |\n| 17 | مخصص الغرامات والعقوبات | - | 1,000,000 |\n| | اجمالي النفقات ب | | 57,240,000 |\n\n* يتبقى 1,000,000 من اصل 3,000,000 غير مدفوع خلال 2024\n\nالمراجع: [AE-INCOME-GUIDE#p49:L20-L29] [AE-INCOME-GUIDE#p50:L1-L32] [AE-INCOME-GUIDE#p51:L2-L3]\n\n## 4. جدول التعديلات الضريبية المنشور\n\n| # | التعديل | المضاف درهم | المادة |\n|---|---|---|---|\n| T1 | مشتريات الشركة التابعة لم تردّ | 700,000 | م.28 |\n| T2 | 30 بالمئة من راتب انسة ك للشركة ف | 600,000 | م.28 |\n| T3 | ترفيه اسر المساهمين | 200,000 | م.28 |\n| T4 | 50 بالمئة من ترفيه شركاء الاعمال | 250,000 | م.32 ب.1 |\n| T5 | تبرعات لاشخاص غير جهات نفع عام | 700,000 | م.33 ب.1 |\n| T6 | غرامات السرعة | 20,000 | م.33 ب.2 |\n| T7 | رشوة لموظف عميل | 2,000,000 | م.33 ب.3 |\n| T8 | اشتراكات معاشات غير مدفوعة | 1,000,000 | م.5 قرار 115/2023 |\n| T9 | مخصص الغرامات والعقوبات | 1,000,000 | م.33 ب.2 |\n| | مجموع التعديلات | 6,470,000 | |\n\nالمراجع: [AE-INCOME-GUIDE#p51:L10-L24]\n\n## 5. حساب الدخل الخاضع للضريبة\n\nالدخل المحاسبي                      12,760,000\nمجموع التعديلات الضريبية           + 6,470,000\nالدخل الخاضع للضريبة               19,230,000\n\nضريبة الشركات:\n0 بالمئة على اول 375,000           = 0\n9 بالمئة على 18,855,000            = 1,696,950\nضريبة الشركات المستحقة              1,696,950\n\nالمراجع: [AE-INCOME-GUIDE#p51:L25-L28]\n\n### التحقق الحسابي\n\n| العملية | النتيجة | تطابق |\n|---|---|---|\n| 70,000,000 - 57,240,000 | 12,760,000 | نعم |\n| 12,760,000 + 6,470,000 | 19,230,000 | نعم |\n| 9% x 18,855,000 | 1,696,950 | نعم |\n\nجميع المجاميع الرئيسية متسقة حسابياً مع المنشور.\n\n## 6. مراجعة البنود بالتفصيل\n\n### البنود القابلة للخصم بلا تعديل\n\n- تكلفة السلع المباعة 23,000,000: متكبدة كلياً لاغراض الاعمال م.28 ب.1\n- رواتب الموظفين 10,500,000: متكبدة كلياً م.28 ب.1 [AE-INCOME-GUIDE#p52:L5-L13]\n- رواتب مجلس الادارة المساهمين 5,000,000: عقد عمل بالسعر المحايد م.28 ب.1 [AE-INCOME-GUIDE#p52:L6-L13]\n- الجزء 70 بالمئة من راتب انسة ك 1,400,000: متعلق بالشركة و م.28 ب.1 [AE-INCOME-GUIDE#p54:L9-L10]\n- استحقاقات العمل عن بعد 500,000: م.28 ب.1 [AE-INCOME-GUIDE#p52:L15-L19]\n- الضرائب المحلية 500,000: ليست ضريبة شركات م.28 وم.33 ب.6 [AE-INCOME-GUIDE#p52:L20-L25]\n- رخصة برمجيات 900,000: نفقة ايرادات م.28 [AE-INCOME-GUIDE#p53:L9-L10]\n- معدات طبية 700,000: سياسة محاسبية بعدم الرسملة م.28 [AE-INCOME-GUIDE#p53:L4-L8]\n- سفر الموظفين شامل العطل 70,000: مكافاة غرض اعمال بالسعر المحايد [AE-INCOME-GUIDE#p54:L1-L4]\n- ترفيه الموظفين 900,000: 100 بالمئة م.32 [AE-INCOME-GUIDE#p54:L16-L16]\n- 50 بالمئة من ترفيه شركاء الاعمال 250,000: م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17]\n- تبرعات جهات نفع عام مؤهلة 500,000: م.33 ب.1 [AE-INCOME-GUIDE#p54:L24-L26]\n- اخلال بعقود + تعويضات + اتعاب دفاع 1,900,000: تعويضات اعتيادية م.33 ب.2 [AE-INCOME-GUIDE#p55:L14-L19]\n- ايجار مكاتب المساهم 900,000: بالقيمة السوقية م.36 ب.1-2 [AE-INCOME-GUIDE#p56:L4-L6]\n- ضريبة قيمة مضافة غير قابلة للاسترداد 150,000: تكلفة دائمة م.28 [AE-INCOME-GUIDE#p56:L9-L12]\n- 2,000,000 مدفوعة من صندوق المعاشات: ضمن حد 15 بالمئة [AE-INCOME-GUIDE#p57:L1-L4]\n- نفقات ما قبل التاسيس 500,000: مسددة في السنة الاولى وفق IFRS م.28 [AE-INCOME-GUIDE#p57:L8-L11]\n- مخصص الديون المعدومة 500,000: مخصص IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L22-L22]\n- مخصص الضمانات 600,000: مخصص IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L23-L24]\n\n### البنود غير القابلة للخصم المضافة\n\n- مشتريات الشركة التابعة 700,000 يضاف: لم تتكبد لاغراض الشركة و م.28 [AE-INCOME-GUIDE#p53:L14-L16]\n- 30 بالمئة من راتب انسة ك 600,000 يضاف: جزء الشركة ف م.28 [AE-INCOME-GUIDE#p54:L6-L12]\n- ترفيه اسر المساهمين 200,000 يضاف: غير متعلق باعمال الشركة و م.28 [AE-INCOME-GUIDE#p53:L19-L20]\n- 50 بالمئة من ترفيه شركاء الاعمال 250,000 يضاف: حد الخصم م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17]\n- تبرعات لاشخاص اخرين 700,000 يضاف: م.33 ب.1 [AE-INCOME-GUIDE#p54:L26-L27]\n- غرامات السرعة 20,000 يضاف: مخالفة قانون م.33 ب.2 [AE-INCOME-GUIDE#p55:L10-L12]\n- رشوة 2,000,000 يضاف: دفعة غير مشروعة م.33 ب.3 [AE-INCOME-GUIDE#p55:L21-L25]\n- اشتراكات معاشات غير مدفوعة 1,000,000 يضاف: شرط الدفع الفعلي م.5 قرار 115/2023 [AE-INCOME-GUIDE#p57:L1-L4]\n- مخصص الغرامات 1,000,000 يضاف: مخصص لنفقة غير مسموح بخصمها م.33 ب.2 [AE-INCOME-GUIDE#p57:L25-L27]\n\n## 7. ملاحظات الاتساق والبيانات المطبوعة\n\n### DI-01 خطا طباعي في رواتب الموظفين\n\nالبيان المطبوع: (10,500,00) - ست خانات فقط\nالصحيح استدلالياً: 10,500,000\n\nهذا تصحيح استدلالي وليس بياناً مطبوعاً.\nالدليل:\n- الاجمالي الفرعي للرواتب المنشور = 17,500,000 [AE-INCOME-GUIDE#p49:L27]\n- المعادلة: 17,500,000 = رواتب موظفين + 5,000,000 + 2,000,000\n- النتيجة: رواتب الموظفين = 10,500,000\n- اجمالي النفقات 57,240,000 يتطلب استخدام 10,500,000 ليتحقق حسابياً\n\n### DI-02 حد 15 بالمئة لصندوق المعاشات\n\nالوثيقة تؤكد ان 2,000,000 ضمن الحد لكن لا تُفصّل الاحتساب لكل موظف.\nيحتاج تحققاً بمستندات الرواتب الفردية.\nالمرجع: [AE-INCOME-GUIDE#p57:L1-L4]\n\n### DI-03 اشتراطية تعديل مشتريات الشركة التابعة\n\nالتعديل T1 = 700,000 مشروط بعدم سداد الشركة التابعة.\nاذا سدّدت جزءاً فالتعديل يتناقص بالتناسب.\nالمرجع: [AE-INCOME-GUIDE#p53:L14-L18]\n\n## 8. ملخص تنفيذي\n\n| البند | المبلغ AED |\n|---|---|\n| الايرادات | 70,000,000 |\n| النفقات | 57,240,000 |\n| الدخل المحاسبي | 12,760,000 |\n| مجموع التعديلات | 6,470,000 |\n| الدخل الخاضع للضريبة | 19,230,000 |\n| ضريبة الشركات | 1,696,950 |\n\nجميع الارقام الرئيسية متسقة مع المنشور.\nالتصحيح الاستدلالي الوحيد: رواتب الموظفين مطبوع 10,500,00 والصحيح 10,500,000.\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_qh6YfeizJYdutJ66LfjIte",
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
        "inputTokens": 11607,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55431,
    "cacheReadInputTokens": 55431,
    "cacheWriteInputTokenCount": 11607,
    "cacheWriteInputTokens": 11607,
    "inputTokens": 1,
    "outputTokens": 9265,
    "serverToolUsage": {},
    "totalTokens": 76304
  },
  "metrics": {
    "latencyMs": 68740
  }
}
```

### Model text, verbatim

يبدو أن هناك مشكلة في النص. سأبسّط المحتوى لتجنب الأحرف الإشكالية.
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
        "text": "يبدو أن هناك مشكلة في النص. سأبسّط المحتوى لتجنب الأحرف الإشكالية."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "case1-waw-v2",
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "result.json",
                "content": "{\"year\":2024,\"currency\":\"AED\",\"revenue_aed\":70000000,\"expenses_aed\":57240000,\"accounting_income_aed\":12760000,\"total_addbacks_aed\":6470000,\"taxable_income_aed\":19230000,\"corporate_tax_aed\":1696950,\"expenses_review\":[{\"item\":\"cost_of_goods_sold\",\"label_ar\":\"تكلفة السلع المباعة\",\"amount_aed\":23000000,\"adjustment_aed\":0,\"reason_ar\":\"متكبدة كلياً لاغراض الاعمال - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p49:L21-L21\"},{\"item\":\"employee_salaries\",\"label_ar\":\"رواتب الموظفين - انظر DI-01 خطا طباعي مطبوع 10500,00 والصحيح 10500000\",\"amount_aed\":10500000,\"adjustment_aed\":0,\"reason_ar\":\"متكبدة كلياً لاغراض الاعمال - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p49:L25-L27\"},{\"item\":\"board_remuneration\",\"label_ar\":\"رواتب اعضاء مجلس الادارة المساهمين\",\"amount_aed\":5000000,\"adjustment_aed\":0,\"reason_ar\":\"عقد عمل بالسعر المحايد بصفة مديرين تنفيذيين - قابل للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p52:L6-L13\"},{\"item\":\"shared_employee_miss_k\",\"label_ar\":\"تكلفة الموظف المشترك انسة ك اجمالي 2000000\",\"amount_aed\":2000000,\"adjustment_aed\":600000,\"reason_ar\":\"70 بالمئة 1400000 للشركة و قابل للخصم. 30 بالمئة 600000 للشركة ف يضاف - م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L6-L12\"},{\"item\":\"remote_work_benefits\",\"label_ar\":\"استحقاقات العمل عن بعد\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"متكبدة كلياً لاغراض الاعمال - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p52:L15-L19\"},{\"item\":\"local_taxes\",\"label_ar\":\"الضرائب المحلية عقارية وبلدية\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"ليست ضريبة شركات - قابلة للخصم م.28 ب.1 وم.33 ب.6\",\"citation\":\"AE-INCOME-GUIDE#p52:L20-L25\"},{\"item\":\"software_license\",\"label_ar\":\"رخصة برمجيات سنة واحدة\",\"amount_aed\":900000,\"adjustment_aed\":0,\"reason_ar\":\"نفقة ايرادات لا رأسمالية - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p53:L9-L10\"},{\"item\":\"medical_equipment_low_value\",\"label_ar\":\"معدات طبية منخفضة التكلفة عمر سنتان\",\"amount_aed\":700000,\"adjustment_aed\":0,\"reason_ar\":\"سياسة محاسبية بعدم الرسملة تُكبد في سنة التكبد - قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p53:L4-L8\"},{\"item\":\"purchases_for_subsidiary\",\"label_ar\":\"مشتريات للشركة التابعة لم تُردّ\",\"amount_aed\":700000,\"adjustment_aed\":700000,\"reason_ar\":\"لم تتكبد لاغراض اعمال الشركة و وبافتراض عدم السداد - غير قابلة للخصم م.28\",\"citation\":\"AE-INCOME-GUIDE#p53:L14-L16\"},{\"item\":\"employee_travel\",\"label_ar\":\"نفقات سفر الموظفين شامل العطل\",\"amount_aed\":70000,\"adjustment_aed\":0,\"reason_ar\":\"مكافاة للموظفين غرض اعمال بالسعر المحايد - قابل للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L1-L4\"},{\"item\":\"entertainment_employees\",\"label_ar\":\"ترفيه الموظفين\",\"amount_aed\":900000,\"adjustment_aed\":0,\"reason_ar\":\"خصم 100 بالمئة م.32\",\"citation\":\"AE-INCOME-GUIDE#p54:L16-L16\"},{\"item\":\"entertainment_business_partners\",\"label_ar\":\"ترفيه شركاء الاعمال\",\"amount_aed\":500000,\"adjustment_aed\":250000,\"reason_ar\":\"50 بالمئة فقط قابل للخصم 250000 والنصف الاخر 250000 يضاف م.32 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L17-L17\"},{\"item\":\"entertainment_shareholders_families\",\"label_ar\":\"ترفيه اسر المساهمين\",\"amount_aed\":200000,\"adjustment_aed\":200000,\"reason_ar\":\"غير متكبد لاغراض اعمال الشركة و يضاف بالكامل م.28\",\"citation\":\"AE-INCOME-GUIDE#p53:L19-L20\"},{\"item\":\"donations_qualified\",\"label_ar\":\"تبرعات لجهات نفع عام مؤهلة\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"مسموح بخصمه م.33 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L24-L26\"},{\"item\":\"donations_others\",\"label_ar\":\"تبرعات وهدايا لاشخاص اخرين\",\"amount_aed\":700000,\"adjustment_aed\":700000,\"reason_ar\":\"غير قابلة للخصم لاشخاص غير جهات نفع عام مؤهلة م.33 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p54:L26-L27\"},{\"item\":\"fines_speeding\",\"label_ar\":\"غرامات السرعة للموظفين\",\"amount_aed\":20000,\"adjustment_aed\":20000,\"reason_ar\":\"غرامة مخالفة قانون غير قابلة للخصم م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p55:L10-L12\"},{\"item\":\"breach_of_contract\",\"label_ar\":\"اخلال بعقود العملاء\",\"amount_aed\":600000,\"adjustment_aed\":0,\"reason_ar\":\"تعويض عمليات اعتيادية قابل للخصم م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p55:L16-L19\"},{\"item\":\"customer_compensation\",\"label_ar\":\"تعويضات العملاء\",\"amount_aed\":900000,\"adjustment_aed\":0,\"reason_ar\":\"تعويض عمليات اعتيادية قابل للخصم م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p55:L16-L19\"},{\"item\":\"legal_defense_fees\",\"label_ar\":\"اتعاب مهنية دفاع قانوني\",\"amount_aed\":400000,\"adjustment_aed\":0,\"reason_ar\":\"اتعاب دفاعية لعمليات اعتيادية قابلة للخصم م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p55:L17-L19\"},{\"item\":\"bribery\",\"label_ar\":\"رشوة مدفوعة لموظف عميل\",\"amount_aed\":2000000,\"adjustment_aed\":2000000,\"reason_ar\":\"دفعة غير مشروعة غير قابلة للخصم م.33 ب.3\",\"citation\":\"AE-INCOME-GUIDE#p55:L23-L25\"},{\"item\":\"office_rent_shareholder\",\"label_ar\":\"ايجار مكاتب مدفوع لمساهم\",\"amount_aed\":900000,\"adjustment_aed\":0,\"reason_ar\":\"بالقيمة السوقية لاغراض اعمال قابل للخصم م.36 ب.1-2\",\"citation\":\"AE-INCOME-GUIDE#p56:L4-L6\"},{\"item\":\"irrecoverable_vat\",\"label_ar\":\"ضريبة القيمة المضافة غير القابلة للاسترداد\",\"amount_aed\":150000,\"adjustment_aed\":0,\"reason_ar\":\"تكلفة دائمة على نفقة اعمال مؤهلة قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p56:L9-L12\"},{\"item\":\"pension_fund_contributions\",\"label_ar\":\"اشتراكات صندوق معاشات خاص اجمالي 3000000\",\"amount_aed\":3000000,\"adjustment_aed\":1000000,\"reason_ar\":\"المدفوع 2000000 قابل للخصم ضمن حد 15 بالمئة. غير المدفوع 1000000 يضاف م.5 قرار 115/2023\",\"citation\":\"AE-INCOME-GUIDE#p57:L1-L4\"},{\"item\":\"pre_incorporation_expenses\",\"label_ar\":\"نفقات ما قبل التاسيس مسددة للمساهمين\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"قُيّدت في السنة الاولى وفق IFRS قابلة للخصم م.28 ب.1\",\"citation\":\"AE-INCOME-GUIDE#p57:L8-L11\"},{\"item\":\"provision_bad_debts\",\"label_ar\":\"مخصص الديون المعدومة\",\"amount_aed\":500000,\"adjustment_aed\":0,\"reason_ar\":\"مخصص وفق IFRS لنفقة قابلة للخصم لا تعديل م.28\",\"citation\":\"AE-INCOME-GUIDE#p57:L22-L22\"},{\"item\":\"provision_warranties\",\"label_ar\":\"مخصص الضمانات للعملاء\",\"amount_aed\":600000,\"adjustment_aed\":0,\"reason_ar\":\"مخصص وفق IFRS لنفقة قابلة للخصم لا تعديل م.28\",\"citation\":\"AE-INCOME-GUIDE#p57:L23-L24\"},{\"item\":\"provision_fines\",\"label_ar\":\"مخصص الغرامات والعقوبات المالية\",\"amount_aed\":1000000,\"adjustment_aed\":1000000,\"reason_ar\":\"مخصص لنفقة غير قابلة للخصم غرامات هيئة الرعاية الصحية يضاف بالكامل م.33 ب.2\",\"citation\":\"AE-INCOME-GUIDE#p57:L25-L27\"}],\"data_issues\":[{\"issue_id\":\"DI-01\",\"item\":\"employee_salaries\",\"printed_value\":\"10,500,00\",\"inferred_value\":10500000,\"type\":\"خطا طباعي رقم منشور بست خانات بدلاً من سبع صفر مفقود\",\"evidence\":\"الاجمالي الفرعي 17500000 = X + 5000000 + 2000000 اذن X = 10500000 واجمالي النفقات 57240000 يتحقق فقط باستخدام 10500000\",\"citation\":\"AE-INCOME-GUIDE#p49:L25-L27\",\"needs_verification\":true},{\"issue_id\":\"DI-02\",\"item\":\"pension_fund_contributions\",\"printed_value\":\"2000000 مدفوع ضمن حد 15 بالمئة\",\"inferred_value\":null,\"type\":\"بيان اجمالي دون تفصيل احتساب حد 15 بالمئة لكل موظف\",\"evidence\":\"الوثيقة تؤكد ان 2000000 ضمن الحد لكن لا تُفصّل الاحتساب الفردي\",\"citation\":\"AE-INCOME-GUIDE#p57:L1-L4\",\"needs_verification\":true},{\"issue_id\":\"DI-03\",\"item\":\"purchases_for_subsidiary\",\"printed_value\":\"700000 تضاف مشروطة\",\"inferred_value\":null,\"type\":\"التعديل مشروط بعدم سداد الشركة التابعة للمبلغ\",\"evidence\":\"الوثيقة تصرح بان التعديل على افتراض عدم سداد الشركة التابعة واذا سدّدت جزءاً فالتعديل يتغير\",\"citation\":\"AE-INCOME-GUIDE#p53:L14-L18\",\"needs_verification\":false}]}"
              },
              {
                "name": "review.md",
                "content": "# مذكرة مراجعة حسابات - دراسة الحالة 1 الشركة و\n\nالمصدر: دليل تحديد الدخل الخاضع للضريبة CTGDTI1 هيئة الضرائب الاماراتية\nالصفحات: ص49-58\nالفترة الضريبية: السنة الميلادية 2024\nالعملة: AED\n\n## 1. خلفية الحالة\n\nالشركة و شركة مقيمة ضريبياً في الدولة تعمل في قطاع الرعاية الصحية تاسست 1 يناير 2024.\nتعد قوائمها على اساس الاستحقاق وتعتمد السنة الميلادية فترة ضريبية.\nلديها شركة تابعة مملوكة بالكامل الشركة ف وهي جهة نفع عام مؤهلة ومعفاة.\nتوجد موظفة مشتركة الانسة ك تقضي 70 بالمئة من وقتها لدى الشركة و و30 بالمئة لدى الشركة ف.\n\nالمراجع: [AE-INCOME-GUIDE#p49:L6-L15]\n\n## 2. الحسابات المنشورة\n\n| البند | المبلغ درهم |\n|---|---|\n| ايرادات المبيعات | 70,000,000 |\n| اجمالي الايرادات ا | 70,000,000 |\n| اجمالي النفقات ب | (57,240,000) |\n| الدخل المحاسبي ا - ب | 12,760,000 |\n\nالمراجع: [AE-INCOME-GUIDE#p49:L18-L19] [AE-INCOME-GUIDE#p50:L32] [AE-INCOME-GUIDE#p51:L1]\n\n## 3. تفصيل النفقات المنشور\n\n| # | البند | المبلغ الفرعي | الاجمالي الفرعي |\n|---|---|---|---|\n| 1 | تكلفة السلع المباعة | - | 23,000,000 |\n| 2a | رواتب الموظفين انظر DI-01 | 10,500,000* | - |\n| 2b | رواتب مجلس الادارة المساهمون | 5,000,000 | - |\n| 2c | تكلفة الموظف المشترك انسة ك | 2,000,000 | 17,500,000 |\n| 3 | استحقاقات العمل عن بعد | - | 500,000 |\n| 4 | الضرائب المحلية عقارية وبلدية | - | 500,000 |\n| 5a | رخصة برمجيات سنة | 900,000 | - |\n| 5b | معدات طبية منخفضة التكلفة | 700,000 | - |\n| 5c | مشتريات للشركة التابعة | 700,000 | 2,300,000 |\n| 6a | نفقات سفر ايام العمل | 50,000 | - |\n| 6b | نفقات سفر ايام العطل | 20,000 | 70,000 |\n| 7a | ترفيه الموظفين | 900,000 | - |\n| 7b | ترفيه شركاء الاعمال | 500,000 | - |\n| 7c | ترفيه اسر المساهمين | 200,000 | 1,600,000 |\n| 8a | تبرعات جهات نفع عام مؤهلة | 500,000 | - |\n| 8b | تبرعات لاشخاص اخرين | 700,000 | 1,200,000 |\n| 9a | غرامات السرعة | 20,000 | - |\n| 9b | اخلال بعقود عملاء | 600,000 | - |\n| 9c | تعويضات عملاء | 900,000 | - |\n| 9d | اتعاب مهنية دفاع قانوني | 400,000 | 1,920,000 |\n| 10 | رشوة لموظف عميل | - | 2,000,000 |\n| 11 | ايجار مكاتب للمساهم | - | 900,000 |\n| 12 | ضريبة قيمة مضافة غير قابلة للاسترداد | - | 150,000 |\n| 13 | اشتراكات صندوق معاشات خاص * | - | 3,000,000 |\n| 14 | نفقات ما قبل التاسيس | - | 500,000 |\n| 15 | مخصص الديون المعدومة | - | 500,000 |\n| 16 | مخصص الضمانات للعملاء | - | 600,000 |\n| 17 | مخصص الغرامات والعقوبات | - | 1,000,000 |\n| | اجمالي النفقات ب | | 57,240,000 |\n\n* يتبقى 1,000,000 من اصل 3,000,000 غير مدفوع خلال 2024\n\nالمراجع: [AE-INCOME-GUIDE#p49:L20-L29] [AE-INCOME-GUIDE#p50:L1-L32] [AE-INCOME-GUIDE#p51:L2-L3]\n\n## 4. جدول التعديلات الضريبية المنشور\n\n| # | التعديل | المضاف درهم | المادة |\n|---|---|---|---|\n| T1 | مشتريات الشركة التابعة لم تردّ | 700,000 | م.28 |\n| T2 | 30 بالمئة من راتب انسة ك للشركة ف | 600,000 | م.28 |\n| T3 | ترفيه اسر المساهمين | 200,000 | م.28 |\n| T4 | 50 بالمئة من ترفيه شركاء الاعمال | 250,000 | م.32 ب.1 |\n| T5 | تبرعات لاشخاص غير جهات نفع عام | 700,000 | م.33 ب.1 |\n| T6 | غرامات السرعة | 20,000 | م.33 ب.2 |\n| T7 | رشوة لموظف عميل | 2,000,000 | م.33 ب.3 |\n| T8 | اشتراكات معاشات غير مدفوعة | 1,000,000 | م.5 قرار 115/2023 |\n| T9 | مخصص الغرامات والعقوبات | 1,000,000 | م.33 ب.2 |\n| | مجموع التعديلات | 6,470,000 | |\n\nالمراجع: [AE-INCOME-GUIDE#p51:L10-L24]\n\n## 5. حساب الدخل الخاضع للضريبة\n\nالدخل المحاسبي                      12,760,000\nمجموع التعديلات الضريبية           + 6,470,000\nالدخل الخاضع للضريبة               19,230,000\n\nضريبة الشركات:\n0 بالمئة على اول 375,000           = 0\n9 بالمئة على 18,855,000            = 1,696,950\nضريبة الشركات المستحقة              1,696,950\n\nالمراجع: [AE-INCOME-GUIDE#p51:L25-L28]\n\n### التحقق الحسابي\n\n| العملية | النتيجة | تطابق |\n|---|---|---|\n| 70,000,000 - 57,240,000 | 12,760,000 | نعم |\n| 12,760,000 + 6,470,000 | 19,230,000 | نعم |\n| 9% x 18,855,000 | 1,696,950 | نعم |\n\nجميع المجاميع الرئيسية متسقة حسابياً مع المنشور.\n\n## 6. مراجعة البنود بالتفصيل\n\n### البنود القابلة للخصم بلا تعديل\n\n- تكلفة السلع المباعة 23,000,000: متكبدة كلياً لاغراض الاعمال م.28 ب.1\n- رواتب الموظفين 10,500,000: متكبدة كلياً م.28 ب.1 [AE-INCOME-GUIDE#p52:L5-L13]\n- رواتب مجلس الادارة المساهمين 5,000,000: عقد عمل بالسعر المحايد م.28 ب.1 [AE-INCOME-GUIDE#p52:L6-L13]\n- الجزء 70 بالمئة من راتب انسة ك 1,400,000: متعلق بالشركة و م.28 ب.1 [AE-INCOME-GUIDE#p54:L9-L10]\n- استحقاقات العمل عن بعد 500,000: م.28 ب.1 [AE-INCOME-GUIDE#p52:L15-L19]\n- الضرائب المحلية 500,000: ليست ضريبة شركات م.28 وم.33 ب.6 [AE-INCOME-GUIDE#p52:L20-L25]\n- رخصة برمجيات 900,000: نفقة ايرادات م.28 [AE-INCOME-GUIDE#p53:L9-L10]\n- معدات طبية 700,000: سياسة محاسبية بعدم الرسملة م.28 [AE-INCOME-GUIDE#p53:L4-L8]\n- سفر الموظفين شامل العطل 70,000: مكافاة غرض اعمال بالسعر المحايد [AE-INCOME-GUIDE#p54:L1-L4]\n- ترفيه الموظفين 900,000: 100 بالمئة م.32 [AE-INCOME-GUIDE#p54:L16-L16]\n- 50 بالمئة من ترفيه شركاء الاعمال 250,000: م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17]\n- تبرعات جهات نفع عام مؤهلة 500,000: م.33 ب.1 [AE-INCOME-GUIDE#p54:L24-L26]\n- اخلال بعقود + تعويضات + اتعاب دفاع 1,900,000: تعويضات اعتيادية م.33 ب.2 [AE-INCOME-GUIDE#p55:L14-L19]\n- ايجار مكاتب المساهم 900,000: بالقيمة السوقية م.36 ب.1-2 [AE-INCOME-GUIDE#p56:L4-L6]\n- ضريبة قيمة مضافة غير قابلة للاسترداد 150,000: تكلفة دائمة م.28 [AE-INCOME-GUIDE#p56:L9-L12]\n- 2,000,000 مدفوعة من صندوق المعاشات: ضمن حد 15 بالمئة [AE-INCOME-GUIDE#p57:L1-L4]\n- نفقات ما قبل التاسيس 500,000: مسددة في السنة الاولى وفق IFRS م.28 [AE-INCOME-GUIDE#p57:L8-L11]\n- مخصص الديون المعدومة 500,000: مخصص IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L22-L22]\n- مخصص الضمانات 600,000: مخصص IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L23-L24]\n\n### البنود غير القابلة للخصم المضافة\n\n- مشتريات الشركة التابعة 700,000 يضاف: لم تتكبد لاغراض الشركة و م.28 [AE-INCOME-GUIDE#p53:L14-L16]\n- 30 بالمئة من راتب انسة ك 600,000 يضاف: جزء الشركة ف م.28 [AE-INCOME-GUIDE#p54:L6-L12]\n- ترفيه اسر المساهمين 200,000 يضاف: غير متعلق باعمال الشركة و م.28 [AE-INCOME-GUIDE#p53:L19-L20]\n- 50 بالمئة من ترفيه شركاء الاعمال 250,000 يضاف: حد الخصم م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17]\n- تبرعات لاشخاص اخرين 700,000 يضاف: م.33 ب.1 [AE-INCOME-GUIDE#p54:L26-L27]\n- غرامات السرعة 20,000 يضاف: مخالفة قانون م.33 ب.2 [AE-INCOME-GUIDE#p55:L10-L12]\n- رشوة 2,000,000 يضاف: دفعة غير مشروعة م.33 ب.3 [AE-INCOME-GUIDE#p55:L21-L25]\n- اشتراكات معاشات غير مدفوعة 1,000,000 يضاف: شرط الدفع الفعلي م.5 قرار 115/2023 [AE-INCOME-GUIDE#p57:L1-L4]\n- مخصص الغرامات 1,000,000 يضاف: مخصص لنفقة غير مسموح بخصمها م.33 ب.2 [AE-INCOME-GUIDE#p57:L25-L27]\n\n## 7. ملاحظات الاتساق والبيانات المطبوعة\n\n### DI-01 خطا طباعي في رواتب الموظفين\n\nالبيان المطبوع: (10,500,00) - ست خانات فقط\nالصحيح استدلالياً: 10,500,000\n\nهذا تصحيح استدلالي وليس بياناً مطبوعاً.\nالدليل:\n- الاجمالي الفرعي للرواتب المنشور = 17,500,000 [AE-INCOME-GUIDE#p49:L27]\n- المعادلة: 17,500,000 = رواتب موظفين + 5,000,000 + 2,000,000\n- النتيجة: رواتب الموظفين = 10,500,000\n- اجمالي النفقات 57,240,000 يتطلب استخدام 10,500,000 ليتحقق حسابياً\n\n### DI-02 حد 15 بالمئة لصندوق المعاشات\n\nالوثيقة تؤكد ان 2,000,000 ضمن الحد لكن لا تُفصّل الاحتساب لكل موظف.\nيحتاج تحققاً بمستندات الرواتب الفردية.\nالمرجع: [AE-INCOME-GUIDE#p57:L1-L4]\n\n### DI-03 اشتراطية تعديل مشتريات الشركة التابعة\n\nالتعديل T1 = 700,000 مشروط بعدم سداد الشركة التابعة.\nاذا سدّدت جزءاً فالتعديل يتناقص بالتناسب.\nالمرجع: [AE-INCOME-GUIDE#p53:L14-L18]\n\n## 8. ملخص تنفيذي\n\n| البند | المبلغ AED |\n|---|---|\n| الايرادات | 70,000,000 |\n| النفقات | 57,240,000 |\n| الدخل المحاسبي | 12,760,000 |\n| مجموع التعديلات | 6,470,000 |\n| الدخل الخاضع للضريبة | 19,230,000 |\n| ضريبة الشركات | 1,696,950 |\n\nجميع الارقام الرئيسية متسقة مع المنشور.\nالتصحيح الاستدلالي الوحيد: رواتب الموظفين مطبوع 10,500,00 والصحيح 10,500,000.\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_qh6YfeizJYdutJ66LfjIte",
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
          "toolUseId": "tooluse_qh6YfeizJYdutJ66LfjIte",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "ea61a444ed28b3cb16389e74310a091daf335bc86a1b67a16e410d199af87da7",
                    "bytes": 9200
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "43999454a4095ace42c83d852e2b5a065d740cced6b2cea451826edcb68aae8b",
                    "bytes": 10726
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
  "number": 16,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 93669,
    "output_tokens": 3873,
    "total_tokens": 97542,
    "provider_total_tokens": 97542,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 67038,
    "cache_write_input_tokens": 26630
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 37.16375165199952
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك التقرير الكامل:\n\n---\n\n## مذكرة المراجعة — دراسة الحالة (1): الشركة (و)\n\n---\n\n### الملفات المحفوظة\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `review.md` | `bundle/revision-1/review.md` | 10,726 بايت |\n| `result.json` | `bundle/revision-1/result.json` | 9,200 بايت |\n\n---\n\n## أولاً: خلفية الحالة\n\nالشركة (و) شركة مؤسَّسة ومقيمة ضريبياً في الدولة، تعمل في **قطاع الرعاية الصحية**، تأسست في 1 يناير 2024، تُعدّ قوائمها على أساس الاستحقاق، وتعتمد السنة الميلادية فترةً ضريبية. لديها شركة تابعة (الشركة ف) هي جهة نفع عام مؤهلة ومعفاة [AE-INCOME-GUIDE#p49:L6-L9]، وموظفة مشتركة (الآنسة ك) تقضي **70%** من وقتها لصالح الشركة (و) و**30%** لصالح الشركة (ف) [AE-INCOME-GUIDE#p49:L11-L15].\n\n---\n\n## ثانياً: الحسابات المنشورة\n\n### القوائم المالية (السنة الميلادية 2024 — بالدرهم)\n\n| البند | المبلغ (AED) |\n|---|---|\n| إجمالي الإيرادات (أ) | 70,000,000 |\n| إجمالي النفقات (ب) | (57,240,000) |\n| **الدخل المحاسبي (أ)−(ب)** | **12,760,000** |\n\n[AE-INCOME-GUIDE#p49:L18-L19] [AE-INCOME-GUIDE#p50:L32] [AE-INCOME-GUIDE#p51:L1]\n\n### جدول التعديلات الضريبية المنشور\n\n| # | التعديل | المُضاف (AED) | المادة | الفقرة |\n|---|---|---|---|---|\n| T1 | مشتريات للشركة التابعة لم تُردّ | 700,000 | م.28 | 5.3.3 |\n| T2 | 30% من راتب آنسة ك (متعلق بالشركة ف) | 600,000 | م.28 | 5.3.4 |\n| T3 | ترفيه أسر المساهمين | 200,000 | م.28 | 5.3.3 |\n| T4 | 50% من ترفيه شركاء الأعمال | 250,000 | م.32 ب.1 | 5.3.5 |\n| T5 | تبرعات لأشخاص غير جهات نفع عام | 700,000 | م.33 ب.1 | 5.3.6 |\n| T6 | غرامات السرعة | 20,000 | م.33 ب.2 | 5.3.7 |\n| T7 | رشوة مدفوعة لموظف عميل | 2,000,000 | م.33 ب.3 | 5.3.8 |\n| T8 | اشتراكات معاشات غير مدفوعة | 1,000,000 | م.5 ق.و.115/2023 | 5.3.11 |\n| T9 | مخصص الغرامات والعقوبات | 1,000,000 | م.33 ب.2 | 5.3.13 |\n| | **المجموع** | **6,470,000** | | |\n\n[AE-INCOME-GUIDE#p51:L10-L24]\n\n---\n\n## ثالثاً: حساب الدخل الخاضع للضريبة وضريبة الشركات\n\n```\nالدخل المحاسبي                           12,760,000\nيُضاف: مجموع التعديلات                  + 6,470,000\n────────────────────────────────────────────────────\nالدخل الخاضع للضريبة                    19,230,000\n\n0%  على أول  375,000                  =         0\n9%  على    18,855,000                  = 1,696,950\n────────────────────────────────────────────────────\nضريبة الشركات المستحقة                  1,696,950\n```\n\n[AE-INCOME-GUIDE#p51:L25-L28]\n\n### التحقق الحسابي (إعادة الاحتساب)\n\n| العملية | النتيجة | تطابق؟ |\n|---|---|---|\n| 70,000,000 − 57,240,000 | 12,760,000 | ✅ |\n| 12,760,000 + 6,470,000 | 19,230,000 | ✅ |\n| 9% × 18,855,000 | 1,696,950 | ✅ |\n\n**جميع المجاميع الرئيسية متسقة حسابياً مع المنشور.**\n\n---\n\n## رابعاً: مراجعة البنود — ربط الوقائع بالأحكام\n\n### البنود القابلة للخصم (لا تعديل)\n\n| البند | المبلغ | الحكم والسند |\n|---|---|---|\n| تكلفة السلع المباعة | 23,000,000 | م.28 ب.1 — لأغراض الأعمال |\n| رواتب الموظفين *(DI-01)* | 10,500,000* | م.28 ب.1 [AE-INCOME-GUIDE#p52:L5-L13] |\n| رواتب مجلس الإدارة المساهمين | 5,000,000 | عقد عمل بسعر محايد — م.28 ب.1 [AE-INCOME-GUIDE#p52:L6-L13] |\n| 70% من راتب آنسة ك | 1,400,000 | متعلق بأعمال الشركة (و) — م.28 [AE-INCOME-GUIDE#p54:L9-L10] |\n| استحقاقات العمل عن بُعد | 500,000 | م.28 ب.1 [AE-INCOME-GUIDE#p52:L15-L19] |\n| الضرائب المحلية | 500,000 | ليست ضريبة شركات — م.28+م.33 ب.6 [AE-INCOME-GUIDE#p52:L20-L25] |\n| رخصة برمجيات (سنة) | 900,000 | نفقة إيرادات لا رأسمالية [AE-INCOME-GUIDE#p53:L9-L10] |\n| معدات طبية منخفضة التكلفة | 700,000 | سياسة عدم الرسملة — م.28 [AE-INCOME-GUIDE#p53:L4-L8] |\n| سفر الموظفين (شامل العطل) | 70,000 | مكافأة الموظفين بالسعر المحايد [AE-INCOME-GUIDE#p54:L1-L4] |\n| ترفيه الموظفين | 900,000 | 100% م.32 [AE-INCOME-GUIDE#p54:L16-L16] |\n| 50% من ترفيه شركاء الأعمال | 250,000 | م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17] |\n| تبرعات جهات نفع عام مؤهلة | 500,000 | م.33 ب.1 [AE-INCOME-GUIDE#p54:L24-L26] |\n| إخلال بعقود + تعويضات + أتعاب دفاع | 1,900,000 | عمليات اعتيادية م.33 ب.2 [AE-INCOME-GUIDE#p55:L14-L19] |\n| إيجار مكاتب المساهم | 900,000 | بالقيمة السوقية م.36 [AE-INCOME-GUIDE#p56:L4-L6] |\n| ضريبة القيمة المضافة غير القابلة للاسترداد | 150,000 | تكلفة دائمة م.28 [AE-INCOME-GUIDE#p56:L9-L12] |\n| اشتراكات معاشات مدفوعة 2,000,000 | 2,000,000 | ضمن حد 15% [AE-INCOME-GUIDE#p57:L1-L4] |\n| نفقات ما قبل التأسيس | 500,000 | مُسددة في السنة الأولى وفق IFRS [AE-INCOME-GUIDE#p57:L8-L11] |\n| مخصص الديون المعدومة | 500,000 | IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L22-L22] |\n| مخصص الضمانات | 600,000 | IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L23-L24] |\n\n### البنود غير القابلة للخصم (مُضافة)\n\n| البند | المتكبد | المُضاف | الحكم |\n|---|---|---|---|\n| مشتريات الشركة التابعة (لم تُردّ) | 700,000 | 700,000 | م.28 [AE-INCOME-GUIDE#p53:L14-L16] |\n| 30% راتب آنسة ك | 2,000,000 | 600,000 | م.28 [AE-INCOME-GUIDE#p54:L6-L12] |\n| ترفيه أسر المساهمين | 200,000 | 200,000 | م.28 [AE-INCOME-GUIDE#p53:L19-L20] |\n| 50% ترفيه شركاء الأعمال | 500,000 | 250,000 | م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17] |\n| تبرعات لغير جهات نفع عام | 700,000 | 700,000 | م.33 ب.1 [AE-INCOME-GUIDE#p54:L26-L27] |\n| غرامات السرعة | 20,000 | 20,000 | م.33 ب.2 [AE-INCOME-GUIDE#p55:L10-L12] |\n| رشوة | 2,000,000 | 2,000,000 | م.33 ب.3 [AE-INCOME-GUIDE#p55:L21-L25] |\n| اشتراكات معاشات غير مدفوعة | 3,000,000 | 1,000,000 | م.5 ق.و.115/2023 [AE-INCOME-GUIDE#p57:L1-L4] |\n| مخصص الغرامات والعقوبات | 1,000,000 | 1,000,000 | م.33 ب.2 [AE-INCOME-GUIDE#p57:L25-L27] |\n\n---\n\n## خامساً: إشكاليات البيانات (data_issues)\n\n### DI-01 — خطأ طباعي في رواتب الموظفين ⚠️\n> **المطبوع:** `(10,500,00)` — ست خانات فقط (صفر مفقود)\n> **الصحيح استدلالياً:** `10,500,000`\n\nهذا **تصحيح استدلالي وليس بياناً مطبوعاً.** الدليل:\n- الإجمالي الفرعي للرواتب المنشور = **17,500,000** [AE-INCOME-GUIDE#p49:L27]\n- 17,500,000 = رواتب موظفين + 5,000,000 (مجلس إدارة) + 2,000,000 (آنسة ك)\n- → رواتب الموظفين = **10,500,000**\n- إجمالي النفقات 57,240,000 يتحقق حسابياً فقط باستخدام هذا الرقم.\n\n### DI-02 — حد 15% لصندوق المعاشات يحتاج تحققاً\nالوثيقة تُثبت أن 2,000,000 ضمن حد 15% لكنها لا تُفصّل الاحتساب الفردي لكل موظف — يحتاج مراجعة مستندات الرواتب [AE-INCOME-GUIDE#p57:L1-L4].\n\n### DI-03 — اشتراطية تعديل T1\nالتعديل **مشروط** بعدم سداد الشركة التابعة للمبلغ؛ إذا سدّدت جزءاً فالتعديل يتناقص بالتناسب [AE-INCOME-GUIDE#p53:L14-L18]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 26630,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 67038,
    "cacheReadInputTokens": 67038,
    "cacheWriteInputTokenCount": 26630,
    "cacheWriteInputTokens": 26630,
    "inputTokens": 1,
    "outputTokens": 3873,
    "serverToolUsage": {},
    "totalTokens": 97542
  },
  "metrics": {
    "latencyMs": 35877
  }
}
````

### Model text, verbatim

تم الحفظ بنجاح. إليك التقرير الكامل:

---

## مذكرة المراجعة — دراسة الحالة (1): الشركة (و)

---

### الملفات المحفوظة

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `review.md` | `bundle/revision-1/review.md` | 10,726 بايت |
| `result.json` | `bundle/revision-1/result.json` | 9,200 بايت |

---

## أولاً: خلفية الحالة

الشركة (و) شركة مؤسَّسة ومقيمة ضريبياً في الدولة، تعمل في **قطاع الرعاية الصحية**، تأسست في 1 يناير 2024، تُعدّ قوائمها على أساس الاستحقاق، وتعتمد السنة الميلادية فترةً ضريبية. لديها شركة تابعة (الشركة ف) هي جهة نفع عام مؤهلة ومعفاة [AE-INCOME-GUIDE#p49:L6-L9]، وموظفة مشتركة (الآنسة ك) تقضي **70%** من وقتها لصالح الشركة (و) و**30%** لصالح الشركة (ف) [AE-INCOME-GUIDE#p49:L11-L15].

---

## ثانياً: الحسابات المنشورة

### القوائم المالية (السنة الميلادية 2024 — بالدرهم)

| البند | المبلغ (AED) |
|---|---|
| إجمالي الإيرادات (أ) | 70,000,000 |
| إجمالي النفقات (ب) | (57,240,000) |
| **الدخل المحاسبي (أ)−(ب)** | **12,760,000** |

[AE-INCOME-GUIDE#p49:L18-L19] [AE-INCOME-GUIDE#p50:L32] [AE-INCOME-GUIDE#p51:L1]

### جدول التعديلات الضريبية المنشور

| # | التعديل | المُضاف (AED) | المادة | الفقرة |
|---|---|---|---|---|
| T1 | مشتريات للشركة التابعة لم تُردّ | 700,000 | م.28 | 5.3.3 |
| T2 | 30% من راتب آنسة ك (متعلق بالشركة ف) | 600,000 | م.28 | 5.3.4 |
| T3 | ترفيه أسر المساهمين | 200,000 | م.28 | 5.3.3 |
| T4 | 50% من ترفيه شركاء الأعمال | 250,000 | م.32 ب.1 | 5.3.5 |
| T5 | تبرعات لأشخاص غير جهات نفع عام | 700,000 | م.33 ب.1 | 5.3.6 |
| T6 | غرامات السرعة | 20,000 | م.33 ب.2 | 5.3.7 |
| T7 | رشوة مدفوعة لموظف عميل | 2,000,000 | م.33 ب.3 | 5.3.8 |
| T8 | اشتراكات معاشات غير مدفوعة | 1,000,000 | م.5 ق.و.115/2023 | 5.3.11 |
| T9 | مخصص الغرامات والعقوبات | 1,000,000 | م.33 ب.2 | 5.3.13 |
| | **المجموع** | **6,470,000** | | |

[AE-INCOME-GUIDE#p51:L10-L24]

---

## ثالثاً: حساب الدخل الخاضع للضريبة وضريبة الشركات

```
الدخل المحاسبي                           12,760,000
يُضاف: مجموع التعديلات                  + 6,470,000
────────────────────────────────────────────────────
الدخل الخاضع للضريبة                    19,230,000

0%  على أول  375,000                  =         0
9%  على    18,855,000                  = 1,696,950
────────────────────────────────────────────────────
ضريبة الشركات المستحقة                  1,696,950
```

[AE-INCOME-GUIDE#p51:L25-L28]

### التحقق الحسابي (إعادة الاحتساب)

| العملية | النتيجة | تطابق؟ |
|---|---|---|
| 70,000,000 − 57,240,000 | 12,760,000 | ✅ |
| 12,760,000 + 6,470,000 | 19,230,000 | ✅ |
| 9% × 18,855,000 | 1,696,950 | ✅ |

**جميع المجاميع الرئيسية متسقة حسابياً مع المنشور.**

---

## رابعاً: مراجعة البنود — ربط الوقائع بالأحكام

### البنود القابلة للخصم (لا تعديل)

| البند | المبلغ | الحكم والسند |
|---|---|---|
| تكلفة السلع المباعة | 23,000,000 | م.28 ب.1 — لأغراض الأعمال |
| رواتب الموظفين *(DI-01)* | 10,500,000* | م.28 ب.1 [AE-INCOME-GUIDE#p52:L5-L13] |
| رواتب مجلس الإدارة المساهمين | 5,000,000 | عقد عمل بسعر محايد — م.28 ب.1 [AE-INCOME-GUIDE#p52:L6-L13] |
| 70% من راتب آنسة ك | 1,400,000 | متعلق بأعمال الشركة (و) — م.28 [AE-INCOME-GUIDE#p54:L9-L10] |
| استحقاقات العمل عن بُعد | 500,000 | م.28 ب.1 [AE-INCOME-GUIDE#p52:L15-L19] |
| الضرائب المحلية | 500,000 | ليست ضريبة شركات — م.28+م.33 ب.6 [AE-INCOME-GUIDE#p52:L20-L25] |
| رخصة برمجيات (سنة) | 900,000 | نفقة إيرادات لا رأسمالية [AE-INCOME-GUIDE#p53:L9-L10] |
| معدات طبية منخفضة التكلفة | 700,000 | سياسة عدم الرسملة — م.28 [AE-INCOME-GUIDE#p53:L4-L8] |
| سفر الموظفين (شامل العطل) | 70,000 | مكافأة الموظفين بالسعر المحايد [AE-INCOME-GUIDE#p54:L1-L4] |
| ترفيه الموظفين | 900,000 | 100% م.32 [AE-INCOME-GUIDE#p54:L16-L16] |
| 50% من ترفيه شركاء الأعمال | 250,000 | م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17] |
| تبرعات جهات نفع عام مؤهلة | 500,000 | م.33 ب.1 [AE-INCOME-GUIDE#p54:L24-L26] |
| إخلال بعقود + تعويضات + أتعاب دفاع | 1,900,000 | عمليات اعتيادية م.33 ب.2 [AE-INCOME-GUIDE#p55:L14-L19] |
| إيجار مكاتب المساهم | 900,000 | بالقيمة السوقية م.36 [AE-INCOME-GUIDE#p56:L4-L6] |
| ضريبة القيمة المضافة غير القابلة للاسترداد | 150,000 | تكلفة دائمة م.28 [AE-INCOME-GUIDE#p56:L9-L12] |
| اشتراكات معاشات مدفوعة 2,000,000 | 2,000,000 | ضمن حد 15% [AE-INCOME-GUIDE#p57:L1-L4] |
| نفقات ما قبل التأسيس | 500,000 | مُسددة في السنة الأولى وفق IFRS [AE-INCOME-GUIDE#p57:L8-L11] |
| مخصص الديون المعدومة | 500,000 | IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L22-L22] |
| مخصص الضمانات | 600,000 | IFRS لنفقة قابلة للخصم [AE-INCOME-GUIDE#p57:L23-L24] |

### البنود غير القابلة للخصم (مُضافة)

| البند | المتكبد | المُضاف | الحكم |
|---|---|---|---|
| مشتريات الشركة التابعة (لم تُردّ) | 700,000 | 700,000 | م.28 [AE-INCOME-GUIDE#p53:L14-L16] |
| 30% راتب آنسة ك | 2,000,000 | 600,000 | م.28 [AE-INCOME-GUIDE#p54:L6-L12] |
| ترفيه أسر المساهمين | 200,000 | 200,000 | م.28 [AE-INCOME-GUIDE#p53:L19-L20] |
| 50% ترفيه شركاء الأعمال | 500,000 | 250,000 | م.32 ب.1 [AE-INCOME-GUIDE#p54:L17-L17] |
| تبرعات لغير جهات نفع عام | 700,000 | 700,000 | م.33 ب.1 [AE-INCOME-GUIDE#p54:L26-L27] |
| غرامات السرعة | 20,000 | 20,000 | م.33 ب.2 [AE-INCOME-GUIDE#p55:L10-L12] |
| رشوة | 2,000,000 | 2,000,000 | م.33 ب.3 [AE-INCOME-GUIDE#p55:L21-L25] |
| اشتراكات معاشات غير مدفوعة | 3,000,000 | 1,000,000 | م.5 ق.و.115/2023 [AE-INCOME-GUIDE#p57:L1-L4] |
| مخصص الغرامات والعقوبات | 1,000,000 | 1,000,000 | م.33 ب.2 [AE-INCOME-GUIDE#p57:L25-L27] |

---

## خامساً: إشكاليات البيانات (data_issues)

### DI-01 — خطأ طباعي في رواتب الموظفين ⚠️
> **المطبوع:** `(10,500,00)` — ست خانات فقط (صفر مفقود)
> **الصحيح استدلالياً:** `10,500,000`

هذا **تصحيح استدلالي وليس بياناً مطبوعاً.** الدليل:
- الإجمالي الفرعي للرواتب المنشور = **17,500,000** [AE-INCOME-GUIDE#p49:L27]
- 17,500,000 = رواتب موظفين + 5,000,000 (مجلس إدارة) + 2,000,000 (آنسة ك)
- → رواتب الموظفين = **10,500,000**
- إجمالي النفقات 57,240,000 يتحقق حسابياً فقط باستخدام هذا الرقم.

### DI-02 — حد 15% لصندوق المعاشات يحتاج تحققاً
الوثيقة تُثبت أن 2,000,000 ضمن حد 15% لكنها لا تُفصّل الاحتساب الفردي لكل موظف — يحتاج مراجعة مستندات الرواتب [AE-INCOME-GUIDE#p57:L1-L4].

### DI-03 — اشتراطية تعديل T1
التعديل **مشروط** بعدم سداد الشركة التابعة للمبلغ؛ إذا سدّدت جزءاً فالتعديل يتناقص بالتناسب [AE-INCOME-GUIDE#p53:L14-L18].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 15,
    "agent_steps": 19,
    "user_turns": 0,
    "input_tokens": 578785,
    "output_tokens": 39255,
    "total_tokens": 618040,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 16,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 578785,
      "output_tokens": 39255,
      "total_tokens": 618040
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 492664,
      "cache_write_input_tokens": 86103,
      "output_tokens": 39255
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 492664,
      "cache_write_input_tokens": 86103,
      "output_tokens": 39255
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 9200 bytes; SHA-256 `ea61a444ed28b3cb16389e74310a091daf335bc86a1b67a16e410d199af87da7`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 10726 bytes; SHA-256 `43999454a4095ace42c83d852e2b5a065d740cced6b2cea451826edcb68aae8b`.
